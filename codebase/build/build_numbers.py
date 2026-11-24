"""Write paper/tables/macros.tex, tab_datasets.tex, tab_backbones.tex and tab_finetuned.tex from results_all/."""
from decimal import ROUND_HALF_UP, Decimal

import pandas as pd

from codebase.registry import (BITS, DATASET_LABELS, FINE_TUNED, GROUPS, HEADLINE, MAIN, MODELS, PAPER, RESULTS,
                               STRATEGIES)

TABLES = PAPER / 'tables'
GROUP_TITLES = {'leaf': 'Leaf cultivar datasets', 'other': 'Other datasets'}
PROPERTY_ORDER = ['num_train', 'classes', 'ipc', 'ric']
SIGNIFICANCE = 0.05


def fmt(value, dp):
    text = str(Decimal(str(round(float(value), 6))).quantize(Decimal(1).scaleb(-int(float(dp))),
                                                             rounding=ROUND_HALF_UP))
    if text.startswith('-') and Decimal(text) != 0:
        return '$-$' + text[1:]
    return text.lstrip('-')


def thousands(value):
    return f'{int(value):,}'.replace(',', '{,}')


def rho_cell(rho, p):
    text = fmt(rho, 2)
    return f'\\textbf{{{text}}}' if p < SIGNIFICANCE else text


def write_macros():
    lines = []
    for row in pd.read_csv(RESULTS / 'numbers.csv', keep_default_na=False).itertuples():
        text = thousands(float(row.value)) if float(row.dp) == 0 else fmt(row.value, row.dp)
        lines.append(f'\\expandafter\\def\\csname V@{row.key}\\endcsname{{{text}}}')
    (TABLES / 'macros.tex').write_text('\n'.join(lines) + '\n')


def write_datasets():
    props = pd.read_csv(RESULTS / 'properties.csv', index_col=0)
    grid = pd.read_csv(RESULTS / 'checkpoints.csv')
    cell = grid[(grid.strategy == MAIN) & (grid.bits == HEADLINE[0]) & (grid.gs == HEADLINE[1])]
    fp = cell.pivot(index='dataset', columns='model', values='fp')[list(MODELS)]
    rel = cell.pivot(index='dataset', columns='model', values='rel')[list(MODELS)]
    grps = pd.read_csv(RESULTS / 'groups.csv')
    grps = grps[(grps.strategy == MAIN) & (grps.bits == HEADLINE[0]) & (grps.gs == HEADLINE[1])].set_index(
        ['group', 'model'])
    rows = []
    for group, members in GROUPS.items():
        rows.append(f'\\multicolumn{{12}}{{l}}{{\\textit{{{GROUP_TITLES[group]}}}}} \\\\')
        for dataset in fp.loc[members].mean(axis=1).sort_values(ascending=False).index:
            p = props.loc[dataset]
            cells = [DATASET_LABELS[dataset], thousands(p.classes), thousands(p.num_train), fmt(p.ipc, 1),
                     fmt(p.ric, 3)] + [fmt(v, 1) for v in fp.loc[dataset]] + [fmt(v, 1) for v in rel.loc[dataset]]
            rows.append(' & '.join(cells) + ' \\\\')
        means = [fmt(grps.fp[group, m], 1) for m in MODELS] + [fmt(grps.rel[group, m], 1) for m in MODELS]
        rows.append(' & '.join(['Mean', '', '', '', ''] + means) + ' \\\\')
        rows.append('\\midrule')
    body = '\n'.join(rows[:-1])
    heads = ' & '.join(MODELS.values())
    (TABLES / 'tab_datasets.tex').write_text(f"""\\begin{{table*}}[t]
\\centering
\\caption{{Datasets, their top-1 before quantization (FP16) and their relative accuracy drop at W4/G128 with each frozen backbone. $C$: classes. $N$: training images. RIC: $N/C^2$. Rows are sorted by FP16 top-1 averaged over the backbones. Mean rows give the drop of each group's mean accuracies.}}
\\label{{tab:datasets}}
\\footnotesize
\\setlength{{\\tabcolsep}}{{4pt}}
\\begin{{tabularx}}{{\\textwidth}}{{lRRRRRRRRRRR}}
\\toprule
 & & & & & \\multicolumn{{3}}{{c}}{{FP16 top-1 (\\%)}} & \\multicolumn{{3}}{{c}}{{Relative drop (\\%) $\\downarrow$}} \\\\
\\cmidrule(lr){{6-8}}\\cmidrule(lr){{9-11}}
Dataset & $C$ & $N$ & $N/C$ & RIC & {heads} & {heads} \\\\
\\midrule
{body}
\\bottomrule
\\end{{tabularx}}
\\end{{table*}}
""".replace('lRRRRRRRRRRR', 'lRRRRRRRRRR').replace('\\multicolumn{12}', '\\multicolumn{11}'))


def summary_rows(strategies, with_properties):
    grps = pd.read_csv(RESULTS / 'groups.csv')
    grps = grps[(grps.bits == HEADLINE[0]) & (grps.gs == HEADLINE[1])].set_index(['strategy', 'model', 'group']).sort_index()
    corr = pd.read_csv(RESULTS / 'correlations.csv')
    corr = corr[(corr.bits == HEADLINE[0]) & (corr.gs == HEADLINE[1])].set_index(
        ['strategy', 'model', 'population', 'property'])
    allg = pd.read_csv(RESULTS / 'groups.csv')
    share = pd.read_csv(RESULTS / 'margin_share_rho.csv').set_index('model')
    rows = []
    for strategy in strategies:
        for model, label in MODELS.items():
            g = grps.loc[(strategy, model)]
            cells = ([STRATEGIES[strategy]] if not with_properties else []) + [label]
            cells += [fmt(g.fp[x], 1) for x in GROUPS] + [fmt(g.rel[x], 1) for x in GROUPS]
            cells += [fmt(g['abs'][x], 1) for x in GROUPS]
            c = corr.loc[(strategy, model)]
            cells += [rho_cell(c.rho['all', 'fp'], c.p['all', 'fp'])]
            if with_properties:
                cells += [rho_cell(c.rho['other', 'fp'], c.p['other', 'fp'])]
                cells += [rho_cell(c.rho['all', prop], c.p['all', prop]) for prop in PROPERTY_ORDER]
                cells += [rho_cell(share.rho[model], share.p[model])]
                leaf = allg[(allg.strategy == strategy) & (allg.model == model) & (allg.gs == HEADLINE[1])
                            & (allg.group == 'leaf')].set_index('bits').rel
                target = g.rel['other']
                cells += [f'{min(b for b in BITS if b >= HEADLINE[0] and leaf[b] <= target):g}']
            rows.append(' & '.join(cells) + ' \\\\')
    return '\n'.join(rows)


def write_backbones():
    body = summary_rows([MAIN], with_properties=True)
    (TABLES / 'tab_backbones.tex').write_text(f"""\\begin{{table*}}[t]
\\centering
\\caption{{Frozen backbones at W4/G128: top-1 before quantization (FP16, \\%), relative and absolute drop of the leaf (L) and other (O) datasets, Spearman $\\rho$ between each dataset property and the relative drop over all 17 datasets or the 12 other datasets, $\\rho$ between FP16 top-1 and the share of correct images with a margin below 0.5 at W3/G128 (Margin, defined in Sec.~3.2), and the fewest bits with which the leaf datasets drop no more than the other datasets at 4 bits. Bold: $p<0.05$.}}
\\label{{tab:backbones}}
\\footnotesize
\\setlength{{\\tabcolsep}}{{3pt}}
\\begin{{tabularx}}{{\\textwidth}}{{lRRRRRRRRRRRRRR}}
\\toprule
 & \\multicolumn{{2}}{{c}}{{FP16}} & \\multicolumn{{2}}{{c}}{{Rel. drop $\\downarrow$}} & \\multicolumn{{2}}{{c}}{{Abs. drop $\\downarrow$}} & \\multicolumn{{6}}{{c}}{{$\\rho$ with the relative drop}} & & \\\\
\\cmidrule(lr){{2-3}}\\cmidrule(lr){{4-5}}\\cmidrule(lr){{6-7}}\\cmidrule(lr){{8-13}}
Backbone & L & O & L & O & L & O & FP16 & FP16 (12) & $N$ & $C$ & $N/C$ & RIC & Margin & Bits \\\\
\\midrule
{body}
\\bottomrule
\\end{{tabularx}}
\\end{{table*}}
""")


def write_finetuned():
    body = summary_rows(FINE_TUNED, with_properties=False)
    (TABLES / 'tab_finetuned.tex').write_text(f"""\\begin{{table}}[t]
\\centering
\\caption{{Fine-tuned backbones at W4/G128: top-1 before quantization (FP16, \\%), relative and absolute drop of the leaf (L) and other (O) datasets, and Spearman $\\rho$ between FP16 top-1 and the relative drop over the 17 datasets (bold: $p<0.05$).}}
\\label{{tab:finetuned}}
\\footnotesize
\\setlength{{\\tabcolsep}}{{1.8pt}}
\\begin{{tabularx}}{{\\linewidth}}{{llRRRRRRR}}
\\toprule
 & & \\multicolumn{{2}}{{c}}{{FP16}} & \\multicolumn{{2}}{{c}}{{Rel. drop $\\downarrow$}} & \\multicolumn{{2}}{{c}}{{Abs. drop $\\downarrow$}} & \\\\
\\cmidrule(lr){{3-4}}\\cmidrule(lr){{5-6}}\\cmidrule(lr){{7-8}}
Strategy & Backbone & L & O & L & O & L & O & $\\rho$ \\\\
\\midrule
{body}
\\bottomrule
\\end{{tabularx}}
\\end{{table}}
""")


def main():
    TABLES.mkdir(exist_ok=True)
    for stale in ['tab_pairs.tex', 'tab_correlations.tex']:
        (TABLES / stale).unlink(missing_ok=True)
    write_macros()
    write_datasets()
    write_backbones()
    write_finetuned()


if __name__ == '__main__':
    main()
