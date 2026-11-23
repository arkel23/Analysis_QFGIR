"""Re-derive every macro and table cell of the paper from data/ and fail on any mismatch.

Run from the repo root: python -m codebase.verify.verify_paper_numbers. Imports nothing from codebase/.
"""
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
# Setup parameters and names that may appear as literal digits in prose.
ALLOWED = re.compile(r'CIFAR-10|INT8|RQ\d|16-bit|ViT-B/16|BEiTv2-B|BEiTv2|FP16|W\d(\.\d+)?/G\d+|\b(1\.58|1|2|3|4|5|6|8|15|17|32|128|512|224)\b')
errors = []


def r(value, dp):
    text = str(Decimal(str(round(float(value), 6))).quantize(Decimal(1).scaleb(-dp), rounding=ROUND_HALF_UP))
    return '$-$' + text[1:] if text.startswith('-') and Decimal(text) != 0 else text.lstrip('-')


def p_text(value):
    return '$<$0.01' if round(float(value), 6) < 0.005 else r(value, 2)


def spearman(x, y):
    a, b = rankdata(x), rankdata(y)
    rho = np.corrcoef(a, b)[0, 1]
    n = len(a)
    stat = rho * np.sqrt((n - 2) / (1 - rho ** 2))
    return rho, 2 * student_t.sf(abs(stat), n - 2)


def expect(where, got, want):
    if got != want:
        errors.append(f'{where}: paper {got!r}, derived {want!r}')


def derive():
    grid = pd.read_csv(ROOT / 'data/hqq_grid.csv')
    assert len(grid) == 4896, len(grid)
    grid['leaf'] = grid.dataset_name.isin(LEAF)
    ckpt = grid.drop_duplicates(['dataset_name', 'model_name', 'ckpt_kind'])
    assert len(ckpt) == 153

    def ratio(frame):
        fp, q = frame.fp32_top1.mean(), frame.hqq_top1.mean()
        return fp, 100 * (fp - q) / fp, fp - q

    per = {}
    for (d, b, g), cell in grid.groupby(['dataset_name', 'hqq_nbits', 'hqq_group_size']):
        per[d, b, g] = ratio(cell)

    def group(leaf, b, g, frame=None):
        frame = grid if frame is None else frame
        members = sorted(set(frame[frame.leaf == leaf].dataset_name))
        rows = [ratio(frame[(frame.dataset_name == d) & (frame.hqq_nbits == b) & (frame.hqq_group_size == g)])
                for d in members]
        fp = np.mean([x[0] for x in rows])
        q = np.mean([x[0] - x[2] for x in rows])
        return fp, 100 * (fp - q) / fp, fp - q

    stats = pd.read_csv(ROOT / 'data/dataset_stats.csv').set_index('dataset_name')
    return grid, ckpt, per, group, stats


def check_macros(grid, ckpt, per, group, stats):
    macros = dict(re.findall(r'\\csname V@(\S+?)\\endcsname\{(.*)\}', (PAPER / 'tables/macros.tex').read_text()))
    want = {}
    datasets = sorted(NAMES)
    leaf = [d for d in datasets if d in LEAF]
    other = [d for d in datasets if d not in LEAF]
    want.update(nDatasets='17', nLeaf='5', nOther='12', nCheckpoints='153', nPairs='9', nBits='8',
                nGroupSizes='4', nEvaluations='4{,}896', nLowBaseline=str(int((ckpt.fp32_top1 < 15).sum())))
    want['fpLeaf'] = r(group(True, 4.0, 128)[0], 1)
    want['fpOther'] = r(group(False, 4.0, 128)[0], 1)
    for b, t in [(4.0, 'w4g128'), (3.0, 'w3g128')]:
        rel = {d: per[d, b, 128][1] for d in datasets}
        assert min(rel[d] for d in leaf) > max(rel[d] for d in other)
        for name, members, pick in [('LeafMin', leaf, min), ('LeafMax', leaf, max),
                                    ('OtherMin', other, min), ('OtherMax', other, max)]:
            d = pick(members, key=rel.get)
            want[f'rel{name}_{t}'] = r(rel[d], 1)
            want[f'rel{name}Name_{t}'] = NAMES[d]
        for is_leaf, label in [(True, 'Leaf'), (False, 'Other')]:
            _, rel_g, abs_g = group(is_leaf, b, 128)
            want[f'rel{label}_{t}'] = r(rel_g, 1)
            want[f'abs{label}_{t}'] = r(abs_g, 1)
    leaf_fp = {d: per[d, 4.0, 128][0] for d in leaf}
    by_drop = sorted(leaf, key=lambda d: -per[d, 4.0, 128][1])
    if max(leaf_fp, key=leaf_fp.get) != 'soyageing' or by_drop.index('soyageing') != 1:
        errors.append('prose: SoyAgeing is no longer the most accurate leaf dataset with the second-largest drop')
    higher_rel = higher_abs = 0
    pair_rel = {}
    for (m, s), part in grid[(grid.hqq_nbits == 4.0) & (grid.hqq_group_size == 128)].groupby(
            ['model_name', 'ckpt_kind']):
        res = {}
        for is_leaf in [True, False]:
            sub = part[part.leaf == is_leaf].groupby('dataset_name')[['fp32_top1', 'hqq_top1']].mean()
            fp, q = sub.fp32_top1.mean(), sub.hqq_top1.mean()
            res[is_leaf] = (100 * (fp - q) / fp, fp - q)
        higher_rel += res[True][0] > res[False][0]
        higher_abs += res[True][1] > res[False][1]
        pair_rel[m, s] = res
    want['pairsRelLeafHigher'] = str(higher_rel)
    want['pairsAbsLeafHigher'] = str(higher_abs)
    worst = max(pair_rel, key=lambda k: pair_rel[k][True][0])
    want['relLeafWorstPair'] = r(pair_rel[worst][True][0], 1)
    want['relOtherWorstPair'] = r(pair_rel[worst][False][0], 1)
    want['relLeaf_w5g128'] = r(group(True, 5.0, 128)[1], 1)
    want['relLeaf_w4g8'] = r(group(True, 4.0, 8)[1], 1)
    kept = grid[grid.fp32_top1 >= 15]
    want['relLeafNoLow'] = r(group(True, 4.0, 128, kept)[1], 1)
    want['relOtherNoLow'] = r(group(False, 4.0, 128, kept)[1], 1)

    props = property_table(ckpt, stats)
    rel4 = pd.Series({d: per[d, 4.0, 128][1] for d in datasets})
    rel3 = pd.Series({d: per[d, 3.0, 128][1] for d in datasets})
    for population, members in [('all', datasets), ('other', other)]:
        for prop in props.columns:
            rho, p = spearman(props.loc[members, prop], rel4.loc[members])
            want[f'rho_{prop}_{population}'] = r(rho, 2)
            want[f'p_{prop}_{population}'] = p_text(p)
            rho, p = spearman(props.loc[members, prop], rel3.loc[members])
            want[f'rho_{prop}_{population}_w3'] = r(rho, 2)
            want[f'p_{prop}_{population}_w3'] = p_text(p)

    # Qualitative claims the prose makes in place of numbers.
    rho4 = {prop: spearman(props.loc[datasets, prop], rel4.loc[datasets]) for prop in props.columns}
    rho4_other = {prop: spearman(props.loc[other, prop], rel4.loc[other]) for prop in props.columns}
    rel3 = pd.Series({d: per[d, 3.0, 128][1] for d in datasets})
    claims = {
        'every leaf dataset drops more than every other at W4 and W3':
            all(min(per[d, b, 128][1] for d in leaf) > max(per[d, b, 128][1] for d in other) for b in (4.0, 3.0)),
        'leaf drops more in every pair, relative and absolute': higher_rel == 9 and higher_abs == 9,
        'largest pair drop is BEiTv2-B FZ': worst == ('beitv2_base_patch16_224_in22k', 'fz'),
        'smaller groups reduce the drop of both sets': all(
            group(is_leaf, 4.0, g1)[1] < group(is_leaf, 4.0, g2)[1]
            for is_leaf in (True, False) for g1, g2 in [(8, 32), (32, 128), (128, 512)]),
        'leaf W5/G128 and W4/G8 within 1 point of other W4/G128': all(
            abs(group(True, b, g)[1] - group(False, 4.0, 128)[1]) < 1 for b, g in [(5.0, 128), (4.0, 8)]),
        'baseline has the strongest correlation': max(rho4, key=lambda k: abs(rho4[k][0])) == 'fp',
        'images per class and RIC significant, training images and classes not':
            rho4['ipc'][1] < 0.05 and rho4['ric'][1] < 0.05 and rho4['num_train'][1] > 0.05
            and rho4['classes'][1] > 0.05,
        'RIC only slightly stronger than images per class':
            0 < abs(rho4['ric'][0]) - abs(rho4['ipc'][0]) < 0.1,
        'within other, only baseline significant at W4':
            rho4_other['fp'][1] < 0.05 and all(rho4_other[k][1] > 0.05 for k in rho4_other if k != 'fp'),
        'within other, no property significant at W3':
            all(spearman(props.loc[other, k], rel3.loc[other])[1] > 0.05 for k in props.columns),
        'W4/G128 drop spans more than an order of magnitude across datasets':
            max(per[d, 4.0, 128][1] for d in datasets) > 10 * min(per[d, 4.0, 128][1] for d in datasets),
        'excluding baselines below 15% changes the leaf drop by under 1.5 points':
            abs(group(True, 4.0, 128, kept)[1] - group(True, 4.0, 128)[1]) < 1.5,
    }
    for claim, holds in claims.items():
        if not holds:
            errors.append(f'prose claim no longer holds: {claim}')

    for key in sorted(macros):
        if key not in want:
            errors.append(f'macro {key}: no derivation in the checker')
        else:
            expect(f'macro {key}', macros[key], want[key])
    return macros, props, rel4


def property_table(ckpt, stats):
    fp = ckpt.groupby('dataset_name').fp32_top1.mean()
    table = pd.DataFrame({'fp': fp})
    table['num_train'] = stats.num_train
    table['classes'] = stats.classes
    table['ipc'] = stats.num_train / stats.classes
    table['ric'] = stats.num_train / stats.classes ** 2
    return table


def check_tables(grid, per, group, props, rel4):
    rows = table_rows('tab_datasets.tex')
    by_name = {NAMES[d]: d for d in NAMES}
    seen = 0
    for cells in rows:
        if cells[0] in by_name:
            d = by_name[cells[0]]
            p = props.loc[d]
            want = [cells[0], f'{int(p.classes):,}'.replace(',', '{,}'), f'{int(p.num_train):,}'.replace(',', '{,}'),
                    r(p.ipc, 1), r(p.ric, 3), r(p.fp, 1), r(per[d, 5.0, 128][1], 1), r(per[d, 4.0, 128][1], 1),
                    r(per[d, 3.0, 128][1], 1), r(per[d, 4.0, 128][2], 1)]
            expect(f'tab_datasets {cells[0]}', cells, want)
            seen += 1
        elif cells[0] in ('Leaf mean', 'Other mean'):
            is_leaf = cells[0] == 'Leaf mean'
            want = [cells[0], '', '', '', '', r(group(is_leaf, 4.0, 128)[0], 1),
                    r(group(is_leaf, 5.0, 128)[1], 1), r(group(is_leaf, 4.0, 128)[1], 1),
                    r(group(is_leaf, 3.0, 128)[1], 1), r(group(is_leaf, 4.0, 128)[2], 1)]
            expect(f'tab_datasets {cells[0]}', cells, want)
            seen += 1
    expect('tab_datasets row count', seen, 17 + 2)

    labels_prop = {'FP16 top-1': 'fp', '$N$': 'num_train', '$C$': 'classes', '$N/C$': 'ipc', 'RIC': 'ric'}
    seen = 0
    for cells in table_rows('tab_correlations.tex'):
        if cells[0] not in labels_prop:
            continue
        prop = labels_prop[cells[0]]
        want = [cells[0]]
        for bits in (4.0, 3.0):
            drop = pd.Series({d: per[d, bits, 128][1] for d in NAMES})
            for members in (sorted(NAMES), [d for d in sorted(NAMES) if d not in LEAF]):
                rho, p = spearman(props.loc[members, prop], drop.loc[members])
                want += [r(rho, 2), p_text(p)]
        expect(f'tab_correlations {cells[0]}', cells, want)
        seen += 1
    expect('tab_correlations row count', seen, 5)
    leaf_rows = [c[0] for c in rows if c[0] in by_name][:5]
    expect('tab_datasets leaf block', sorted(by_name[n] for n in leaf_rows), sorted(LEAF))

    labels = {'vit_b16': 'ViT-B/16', 'swin_base_patch4_window7_224_in22k': 'Swin-B',
              'beitv2_base_patch16_224_in22k': 'BEiTv2-B'}
    seen = 0
    for cells in table_rows('tab_pairs.tex'):
        frame, b, g = grid, 4.0, 128
        if cells[0] in labels.values():
            model = {v: k for k, v in labels.items()}[cells[0]]
            frame = grid[(grid.model_name == model) & (grid.ckpt_kind == cells[1].lower())]
            got = cells[2:]
        elif cells[0].startswith('\\multicolumn'):
            match = re.search(r'g=(\d+)', cells[0])
            g = int(match.group(1)) if match else 128
            if '15' in cells[0]:
                frame = grid[grid.fp32_top1 >= 15]
            got = cells[1:]
        else:
            continue
        res = [group(is_leaf, b, g, frame) for is_leaf in [True, False]]
        want = [r(res[0][0], 1), r(res[1][0], 1), r(res[0][1], 1), r(res[1][1], 1), r(res[0][2], 1), r(res[1][2], 1)]
        expect(f'tab_pairs {" ".join(cells[:2])}', got, want)
        seen += 1
    expect('tab_pairs row count', seen, 9 + 4 + 1)


def table_rows(name):
    text = (PAPER / 'tables' / name).read_text()
    body = text.split('\\midrule', 1)[1].split('\\bottomrule')[0]
    rows = []
    for line in body.replace('\\midrule', '').split('\\\\'):
        line = line.strip()
        if line:
            rows.append([c.strip() for c in line.split('&')])
    return rows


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
    grid, ckpt, per, group, stats = derive()
    macros, props, rel4 = check_macros(grid, ckpt, per, group, stats)
    check_tables(grid, per, group, props, rel4)
    check_prose(macros)
    if errors:
        print('\n'.join(errors))
        sys.exit(f'{len(errors)} mismatches')
    print(f'checked {len(macros)} macros and the cells of 3 tables')


if __name__ == '__main__':
    main()
