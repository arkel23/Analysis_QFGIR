"""Re-derive every macro and table cell of the paper from data/, check the qualitative claims of the prose,
and fail on any mismatch. Run from the repo root: python -m codebase.verify.verify_paper_numbers.
Imports nothing from codebase/."""
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, t as student_t

ROOT = Path(__file__).resolve().parents[2]
PAPER = ROOT / 'paper'
LEAF = {'soyageing', 'soygene', 'soyglobal', 'soylocal', 'cotton'}
NAMES = {'aircraft': 'Aircraft', 'cars': 'Cars', 'cub': 'CUB', 'dafb': 'DAFB', 'dogs': 'Dogs',
         'flowers': 'Flowers', 'food': 'Food', 'inat17': 'iNat17', 'moe': 'Moe', 'nabirds': 'NABirds',
         'pets': 'Pets', 'vegfru': 'VegFru', 'soyageing': 'SoyAgeing', 'soygene': 'SoyGene',
         'soyglobal': 'SoyGlobal', 'soylocal': 'SoyLocal', 'cotton': 'Cotton'}
BACKBONES = {'ViT-B/16': 'vit_b16', 'Swin-B': 'swin_base_patch4_window7_224_in22k',
             'BEiTv2-B': 'beitv2_base_patch16_224_in22k'}
EXPORT = {'vit_b16': 'vit_b16', 'swin_base_patch4_window7_224_in22k': 'swin_base_patch4_window7_224_in22k',
          'beitv2_base_patch16_224': 'beitv2_base_patch16_224_in22k'}
# Setup parameters and names that may appear as literal digits in prose.
ALLOWED = re.compile(r'CIFAR-10|INT8|RQ\d|16-bit|ViT-B/16|BEiTv2-B|BEiTv2|FP16|W\d(\.\d+)?/G\d+|'
                     r'\b(1\.58|1|2|3|4|5|6|8|32|128|512|224|0\.25|0\.5)\b')
errors = []


def r(value, dp):
    text = str(Decimal(str(round(float(value), 6))).quantize(Decimal(1).scaleb(-dp), rounding=ROUND_HALF_UP))
    return '$-$' + text[1:] if text.startswith('-') and Decimal(text) != 0 else text.lstrip('-')


def thousands(value):
    return f'{int(value):,}'.replace(',', '{,}')


def spearman(x, y):
    a, b = rankdata(x), rankdata(y)
    rho = np.corrcoef(a, b)[0, 1]
    n = len(a)
    stat = rho * np.sqrt((n - 2) / (1 - rho ** 2))
    return rho, 2 * student_t.sf(abs(stat), n - 2)


def rho_text(x, y):
    rho, p = spearman(x, y)
    return f'\\textbf{{{r(rho, 2)}}}' if p < 0.05 else r(rho, 2)


def expect(where, got, want):
    if got != want:
        errors.append(f'{where}: paper {got!r}, derived {want!r}')


def table_rows(name):
    text = (PAPER / 'tables' / name).read_text()
    body = text.split('\\midrule', 1)[1].split('\\bottomrule')[0]
    return [[c.strip() for c in line.split('&')] for line in body.replace('\\midrule', '').split('\\\\')
            if line.strip()]


class Data:
    def __init__(self):
        grid = pd.read_csv(ROOT / 'data/hqq_grid.csv')
        assert len(grid) == 4896, len(grid)
        self.grid = grid
        self.stats = pd.read_csv(ROOT / 'data/dataset_stats.csv').set_index('dataset_name')
        self.damage = pd.read_csv(ROOT / 'data/margin_damage.csv')
        self.damage['model_name'] = self.damage.model.map(EXPORT)

    def cell(self, strategy, model, bits, gs):
        g = self.grid
        c = g[(g.ckpt_kind == strategy) & (g.model_name == model) & (g.hqq_nbits == bits) & (g.hqq_group_size == gs)]
        c = c.set_index('dataset_name')
        assert len(c) == 17
        return c

    def drop(self, strategy, model, bits, gs):
        c = self.cell(strategy, model, bits, gs)
        return 100 * (c.fp32_top1 - c.hqq_top1) / c.fp32_top1

    def group(self, strategy, model, bits, gs, leaf):
        c = self.cell(strategy, model, bits, gs)
        c = c[c.index.isin(LEAF) == leaf]
        fp, q = c.fp32_top1.mean(), c.hqq_top1.mean()
        return fp, 100 * (fp - q) / fp, fp - q

    def prop(self, name):
        s = self.stats
        return {'num_train': s.num_train, 'classes': s.classes, 'ipc': s.num_train / s.classes,
                'ric': s.num_train / s.classes ** 2}[name]

    def bits_needed(self, strategy, model):
        target = self.group(strategy, model, 4.0, 128, False)[1]
        return min(b for b in [4.0, 5.0, 6.0, 8.0] if self.group(strategy, model, b, 128, True)[1] <= target)

    def rates(self, model, group=None):
        d = self.damage[(self.damage['mode'] == 'fz') & (self.damage.model_name == model)]
        if group is not None:
            d = d[d.dataset.isin(LEAF) == (group == 'leaf')]
        s = d.groupby('margin_low')[['n_correct', 'n_damaged']].sum()
        return 100 * s.n_damaged / s.n_correct, s.n_correct

    def small_share(self, model):
        d = self.damage[(self.damage['mode'] == 'fz') & (self.damage.model_name == model)]
        total = d.groupby('dataset').n_correct.sum()
        small = d[d.margin_high <= 0.5].groupby('dataset').n_correct.sum()
        return 100 * small / total


def check_macros(D):
    macros = dict(re.findall(r'\\csname V@(\S+?)\\endcsname\{(.*)\}', (PAPER / 'tables/macros.tex').read_text()))
    want = {'nDatasets': '17', 'nLeaf': '5', 'nOther': '12', 'nFineTunedPairs': '6'}
    fz = D.grid[D.grid.ckpt_kind == 'fz'].drop_duplicates(['dataset_name', 'model_name'])
    want['fpLeaf'] = r(fz[fz.dataset_name.isin(LEAF)].fp32_top1.mean(), 1)
    want['fpOther'] = r(fz[~fz.dataset_name.isin(LEAF)].fp32_top1.mean(), 1)
    for leaf, label in [(True, 'Leaf'), (False, 'Other')]:
        rel = [D.group('fz', m, 4.0, 128, leaf)[1] for m in BACKBONES.values()]
        want[f'rel{label}Min'], want[f'rel{label}Max'] = r(min(rel), 1), r(max(rel), 1)
    for key, members in [('rhoFz', list(NAMES)), ('rhoFzOther', [d for d in NAMES if d not in LEAF])]:
        rho = []
        for m in BACKBONES.values():
            c = D.cell('fz', m, 4.0, 128).loc[members]
            rho.append(spearman(c.fp32_top1, D.drop('fz', m, 4.0, 128).loc[members])[0])
        want[f'{key}Min'], want[f'{key}Max'] = r(min(rho), 2), r(max(rho), 2)
    needed = [D.bits_needed('fz', m) for m in BACKBONES.values()]
    want['bitsLeafMin'], want['bitsLeafMax'] = str(int(min(needed))), str(int(max(needed)))
    ft_rho = [spearman(D.cell(s, m, 4.0, 128).fp32_top1, D.drop(s, m, 4.0, 128))[0]
              for s in ('ft', 'cal') for m in BACKBONES.values()]
    want['rhoFtMin'], want['rhoFtMax'] = r(min(ft_rho), 2), r(max(ft_rho), 2)

    for key in sorted(macros):
        if key not in want:
            errors.append(f'macro {key}: no derivation in the checker')
        else:
            expect(f'macro {key}', macros[key], want[key])
    return macros


def check_tables(D):
    seen = 0
    by_name = {v: k for k, v in NAMES.items()}
    block = None
    for cells in table_rows('tab_datasets.tex'):
        if cells[0].startswith('\\multicolumn'):
            block = 'leaf' if 'Leaf' in cells[0] else 'other'
            continue
        if cells[0] in by_name:
            d = by_name[cells[0]]
            expect(f'tab_datasets {cells[0]} block', block, 'leaf' if d in LEAF else 'other')
            s = D.stats.loc[d]
            want = [cells[0], thousands(s.classes), thousands(s.num_train), r(s.num_train / s.classes, 1),
                    r(s.num_train / s.classes ** 2, 3)]
            want += [r(D.cell('fz', m, 4.0, 128).fp32_top1[d], 1) for m in BACKBONES.values()]
            want += [r(D.drop('fz', m, 4.0, 128)[d], 1) for m in BACKBONES.values()]
            expect(f'tab_datasets {cells[0]}', cells, want)
            seen += 1
        elif cells[0] == 'Mean':
            leaf = block == 'leaf'
            want = ['Mean', '', '', '', ''] + [r(D.group('fz', m, 4.0, 128, leaf)[0], 1) for m in BACKBONES.values()]
            want += [r(D.group('fz', m, 4.0, 128, leaf)[1], 1) for m in BACKBONES.values()]
            expect(f'tab_datasets mean {block}', cells, want)
            seen += 1
    expect('tab_datasets row count', seen, 17 + 2)

    other = [d for d in NAMES if d not in LEAF]
    seen = 0
    for cells in table_rows('tab_backbones.tex'):
        if cells[0] not in BACKBONES:
            continue
        m = BACKBONES[cells[0]]
        leaf, oth = D.group('fz', m, 4.0, 128, True), D.group('fz', m, 4.0, 128, False)
        drop = D.drop('fz', m, 4.0, 128)
        fp = D.cell('fz', m, 4.0, 128).fp32_top1
        want = [cells[0], r(leaf[0], 1), r(oth[0], 1), r(leaf[1], 1), r(oth[1], 1), r(leaf[2], 1), r(oth[2], 1),
                rho_text(fp, drop), rho_text(fp.loc[other], drop.loc[other])]
        want += [rho_text(D.prop(p).loc[drop.index], drop) for p in ('num_train', 'classes', 'ipc', 'ric')]
        want += [rho_text(fp.loc[sorted(NAMES)], D.small_share(m).loc[sorted(NAMES)])]
        want += [f'{D.bits_needed("fz", m):g}']
        expect(f'tab_backbones {cells[0]}', cells, want)
        seen += 1
    expect('tab_backbones row count', seen, 3)

    seen = 0
    for cells in table_rows('tab_finetuned.tex'):
        if cells[0] not in ('FT', 'CAL'):
            continue
        s, m = cells[0].lower(), BACKBONES[cells[1]]
        leaf, oth = D.group(s, m, 4.0, 128, True), D.group(s, m, 4.0, 128, False)
        want = cells[:2] + [r(leaf[0], 1), r(oth[0], 1), r(leaf[1], 1), r(oth[1], 1), r(leaf[2], 1), r(oth[2], 1),
                            rho_text(D.cell(s, m, 4.0, 128).fp32_top1, D.drop(s, m, 4.0, 128))]
        expect(f'tab_finetuned {cells[0]} {cells[1]}', cells, want)
        seen += 1
    expect('tab_finetuned row count', seen, 6)


def check_claims(D):
    other = [d for d in NAMES if d not in LEAF]
    claims = {}
    for label, m in BACKBONES.items():
        drop = D.drop('fz', m, 4.0, 128)
        claims[f'{label}: every leaf dataset drops more than every other at W4/G128 (FZ)'] = (
            drop.loc[sorted(LEAF)].min() > drop.loc[other].max())
        leaf, oth = D.group('fz', m, 4.0, 128, True), D.group('fz', m, 4.0, 128, False)
        claims[f'{label}: leaf absolute drop larger (FZ)'] = leaf[2] > oth[2]
        fp = D.cell('fz', m, 4.0, 128).fp32_top1
        claims[f'{label}: FZ |rho(FP16, drop)| >= 0.85'] = abs(spearman(fp, drop)[0]) >= 0.85
        claims[f'{label}: within leaf, FZ |rho| < 0.5'] = abs(spearman(fp.loc[sorted(LEAF)],
                                                                      drop.loc[sorted(LEAF)])[0]) < 0.5
        claims[f'{label}: within other, only FP16 significant (FZ)'] = (
            spearman(fp.loc[other], drop.loc[other])[1] < 0.05
            and all(spearman(D.prop(p).loc[other], drop.loc[other])[1] >= 0.05
                    for p in ('num_train', 'classes', 'ipc', 'ric')))
        claims[f'{label}: training images and classes not associated (FZ)'] = all(
            spearman(D.prop(p).loc[drop.index], drop)[1] >= 0.05 for p in ('num_train', 'classes'))
        claims[f'{label}: RIC stronger than images per class (FZ)'] = (
            abs(spearman(D.prop('ric').loc[drop.index], drop)[0]) > abs(spearman(D.prop('ipc').loc[drop.index], drop)[0]))
        claims[f'{label}: RIC and images per class weaker than FP16 (FZ)'] = all(
            abs(spearman(D.prop(p).loc[drop.index], drop)[0]) < abs(spearman(fp, drop)[0]) for p in ('ipc', 'ric'))
    for label in ('ViT-B/16', 'Swin-B'):
        m = BACKBONES[label]
        for group in ('leaf', 'other'):
            rate, n = D.rates(m, group)
            rate = rate[n >= 30]
            claims[f'{label} {group}: damage rate falls with the margin'] = bool((np.diff(rate.values) < 0).all())
        leaf, n_leaf = D.rates(m, 'leaf')
        oth, _ = D.rates(m, 'other')
        shared = n_leaf[n_leaf >= 30].index
        claims[f'{label}: at equal margin, leaf images turned wrong more often'] = bool((leaf[shared] > oth[shared]).all())
        for group in ('leaf', 'other'):
            rate, n = D.rates(m, group)
            claims[f'{label} {group}: more than half turned wrong below a margin of 0.25'] = rate.loc[0.0] > 50
            claims[f'{label} {group}: almost none (< 1%) turned wrong above a margin of 2'] = (
                n.loc[2.0] < 30 or rate.loc[2.0] < 1)
    claims['BEiTv2-B: leaf damage saturated at W3/G128 (>= 95% in every range with 30 images)'] = bool(
        (D.rates(BACKBONES['BEiTv2-B'], 'leaf')[0][D.rates(BACKBONES['BEiTv2-B'], 'leaf')[1] >= 30] >= 95).all())
    for label, m in BACKBONES.items():
        fp = D.cell('fz', m, 4.0, 128).fp32_top1
        claims[f'{label}: |rho(FP16, small-margin share)| >= 0.9'] = abs(spearman(
            fp.loc[sorted(NAMES)], D.small_share(m).loc[sorted(NAMES)])[0]) >= 0.9
    for s in ('ft', 'cal'):
        for label, m in BACKBONES.items():
            leaf, oth = D.group(s, m, 4.0, 128, True), D.group(s, m, 4.0, 128, False)
            claims[f'{s} {label}: leaf drops more, relative and absolute'] = leaf[1] > oth[1] and leaf[2] > oth[2]
    beit = BACKBONES['BEiTv2-B']
    claims['BEiTv2-B drops by more than half on every dataset at W3/G128 (FZ)'] = D.drop('fz', beit, 3.0, 128).min() > 50
    claims['BEiTv2-B turns most correct images wrong in every margin range'] = bool((D.rates(beit)[0] > 50).all())
    for label, m in BACKBONES.items():
        claims[f'{label}: from 6 bits, both groups drop by less than one percent (FZ)'] = all(
            abs(D.group('fz', m, b, 128, leaf)[1]) < 1 for b in (6.0, 8.0) for leaf in (True, False))
        leaf, n_leaf = D.rates(m, 'leaf')
        shared = n_leaf[n_leaf >= 30].index
        claims[f'{label}: at equal margin, leaf images turned wrong more often (all ranges)'] = bool(
            (leaf[shared] > D.rates(m, 'other')[0][shared]).all())
    claims['W4/G128 FZ drop spans more than an order of magnitude'] = all(
        D.drop('fz', m, 4.0, 128).max() > 10 * max(D.drop('fz', m, 4.0, 128).min(), 0.1) for m in BACKBONES.values())
    for label, m in BACKBONES.items():
        other = [d for d in NAMES if d not in LEAF]
        drop, fp = D.drop('fz', m, 4.0, 128), D.cell('fz', m, 4.0, 128).fp32_top1
        claims[f'{label}: within the other datasets, |rho(FP16, drop)| >= 0.85 (FZ)'] = (
            abs(spearman(fp.loc[other], drop.loc[other])[0]) >= 0.85)
        claims[f'{label}: leaf datasets need one or two more bits (FZ)'] = D.bits_needed('fz', m) - 4 in (1, 2)
    for s in ('ft', 'cal'):
        for label, m in BACKBONES.items():
            significant = spearman(D.cell(s, m, 4.0, 128).fp32_top1, D.drop(s, m, 4.0, 128))[1] < 0.05
            claims[f'{s} {label}: rho(FP16, drop) significant except BEiTv2-B FT'] = significant == ((s, label) != ('ft', 'BEiTv2-B'))
    claims['BEiTv2-B is the most fragile frozen backbone'] = (
        D.group('fz', BACKBONES['BEiTv2-B'], 4.0, 128, False)[1]
        > max(D.group('fz', m, 4.0, 128, False)[1] for m in ('vit_b16', 'swin_base_patch4_window7_224_in22k')))
    for claim, holds in claims.items():
        if not holds:
            errors.append(f'prose claim no longer holds: {claim}')
    return len(claims)


def check_prose(macros):
    text = ''.join((PAPER / 'sec' / f).read_text() for f in sorted(p.name for p in (PAPER / 'sec').glob('*.tex')))
    used = set(re.findall(r'\\V\{([^}]+)\}', text))
    for key in sorted(used - set(macros)):
        errors.append(f'prose uses undefined macro {key}')
    for key in sorted(set(macros) - used):
        errors.append(f'macro {key} is never printed')
    plain = re.sub(r'(?<!\\)%.*', '', text)
    plain = re.sub(r'\\(V|cite|citet|citep|label|ref|cref|Cref|includegraphics|input)\{[^}]*\}', ' ', plain)
    plain = re.sub(r'\$[^$]*\$', ' ', plain)
    plain = re.sub(r'\\begin\{[^}]*\}(\[[^]]*\])?|\\end\{[^}]*\}|\\[a-zA-Z]+\[[^]]*\]', ' ', plain)
    for line in plain.splitlines():
        for match in re.finditer(r'\d+(\.\d+)?', ALLOWED.sub(' ', line)):
            errors.append(f'hand-typed number in prose: {match.group(0)!r} in {line.strip()[:80]!r}')


def main():
    D = Data()
    macros = check_macros(D)
    check_tables(D)
    n_claims = check_claims(D)
    check_prose(macros)
    if errors:
        print('\n'.join(errors))
        sys.exit(f'{len(errors)} mismatches')
    print(f'checked {len(macros)} macros, the cells of 3 tables and {n_claims} claims')


if __name__ == '__main__':
    main()
