"""Write paper/tables/macros.tex, tab_datasets.tex and tab_pairs.tex from results_all/."""
from decimal import ROUND_HALF_UP, Decimal

import pandas as pd

from codebase.registry import (DATASET_LABELS, GROUP_LABELS, GROUP_SIZES, GROUPS, HEADLINE, MODELS, PAIRS, PAPER,
                               PROPERTIES, RESULTS, STRATEGIES, STRESS)

TABLES = PAPER / 'tables'
PROPERTY_COLUMNS = ['classes', 'num_train', 'ipc', 'ric', 'fp']


def fmt(value, dp):
    text = str(Decimal(str(round(float(value), 6))).quantize(Decimal(1).scaleb(-int(float(dp))), rounding=ROUND_HALF_UP))
    if text.startswith('-') and Decimal(text) != 0:
        return '$-$' + text[1:]
    return text.lstrip('-')


def fmt_p(value):
    return '$<$0.01' if round(float(value), 6) < 0.005 else fmt(value, 2)


def thousands(value):
    return f'{int(value):,}'.replace(',', '{,}')


def write_macros():
    lines = []
    for row in pd.read_csv(RESULTS / 'numbers.csv', keep_default_na=False).itertuples():
        if row.dp == '':
            text = row.value
        elif row.key.startswith('p_'):
            text = fmt_p(row.value)
        elif float(row.dp) == 0:
            text = thousands(float(row.value))
        else:
            text = fmt(row.value, row.dp)
        lines.append(f'\\expandafter\\def\\csname V@{row.key}\\endcsname{{{text}}}')
    (TABLES / 'macros.tex').write_text('\n'.join(lines) + '\n')


def drop_cells(cell):
    return [fmt(cell[('rel', b)], 1) for b in [5.0, HEADLINE[0], STRESS[0]]] + [fmt(cell[('abs', HEADLINE[0])], 1)]


def write_datasets():
    props = pd.read_csv(RESULTS / 'properties.csv', index_col=0)
    datasets = pd.read_csv(RESULTS / 'datasets.csv')
    groups = pd.read_csv(RESULTS / 'groups.csv')
    corr = pd.read_csv(RESULTS / 'correlations.csv')
    gs = HEADLINE[1]
    wide = datasets[datasets.gs == gs].pivot_table(index='dataset', columns='bits', values=['rel', 'abs'])
    group_wide = groups[groups.gs == gs].pivot_table(index='group', columns='bits', values=['rel', 'abs'])
    rows = []
    for group, members in GROUPS.items():
        order = wide.loc[members].sort_values(('rel', HEADLINE[0]), ascending=False).index
        for dataset in order:
            p = props.loc[dataset]
            cells = [DATASET_LABELS[dataset], thousands(p.classes), thousands(p.num_train), fmt(p.ipc, 1),
                     fmt(p.ric, 3), fmt(p.fp, 1)] + drop_cells(wide.loc[dataset])
            rows.append(' & '.join(cells) + ' \\\\')
        fp = groups[(groups.group == group) & (groups.gs == gs)].fp.iloc[0]
        cells = [f'{GROUP_LABELS[group]} mean', '', '', '', '', fmt(fp, 1)] + drop_cells(group_wide.loc[group])
        rows.append('\\midrule\n' + ' & '.join(cells) + ' \\\\\n\\midrule')
    for bits in [HEADLINE[0], STRESS[0]]:
        c = corr[(corr.bits == bits) & (corr.gs == gs)].set_index(['population', 'property'])
        for population, label in [('all', 'all 17'), ('other', 'other 12')]:
            rho = [fmt(c.rho[population, prop], 2) for prop in PROPERTY_COLUMNS]
            p = [fmt_p(c.p[population, prop]) for prop in PROPERTY_COLUMNS]
            rows.append(' & '.join([f'$\\rho$, W{bits:g}, {label}'] + rho + ['', '', '', '']) + ' \\\\')
            rows.append(' & '.join([f'$p$, W{bits:g}, {label}'] + p + ['', '', '', '']) + ' \\\\')
    body = '\n'.join(rows)
    (TABLES / 'tab_datasets.tex').write_text(f"""\\begin{{table*}}[t]
\\centering
\\caption{{Dataset properties and accuracy drop at 5, 4 and 3 bits, group size 128, averaged over nine checkpoints. $C$: classes. $N$: training images. RIC: $N/C^2$. FP16: top-1 before quantization. Bottom: Spearman $\\rho$ and $p$ with the 4-bit (W4) and 3-bit (W3) relative drop.}}
\\label{{tab:datasets}}
\\footnotesize
\\setlength{{\\tabcolsep}}{{4pt}}
\\begin{{tabularx}}{{\\textwidth}}{{lRRRRRRRRR}}
\\toprule
 & & & & & & \\multicolumn{{3}}{{c}}{{Relative drop (\\%) $\\downarrow$}} & \\multicolumn{{1}}{{r}}{{Abs. drop $\\downarrow$}} \\\\
\\cmidrule(lr){{7-9}}\\cmidrule(lr){{10-10}}
Dataset & $C$ & $N$ & $N/C$ & RIC & FP16 (\\%) & W5 & W4 & W3 & W4 \\\\
\\midrule
{body}
\\bottomrule
\\end{{tabularx}}
\\end{{table*}}
""")


def write_pairs():
    pairs = pd.read_csv(RESULTS / 'pairs.csv')
    groups = pd.read_csv(RESULTS / 'groups.csv')
    kept = pd.read_csv(RESULTS / 'groups_no_low_baseline.csv')
    bits = HEADLINE[0]

    def cells(frame):
        frame = frame.set_index('group')
        return [fmt(frame.fp[g], 1) for g in GROUPS] + [fmt(frame.rel[g], 1) for g in GROUPS] + \
               [fmt(frame['abs'][g], 1) for g in GROUPS]

    rows = []
    for model, strategy in PAIRS:
        part = pairs[(pairs.model == model) & (pairs.strategy == strategy) & (pairs.bits == bits)
                     & (pairs.gs == HEADLINE[1])]
        rows.append(' & '.join([MODELS[model], STRATEGIES[strategy]] + cells(part)) + ' \\\\')
    rows.append('\\midrule')
    for gs in GROUP_SIZES:
        part = groups[(groups.bits == bits) & (groups.gs == gs)]
        rows.append(' & '.join([f'\\multicolumn{{2}}{{l}}{{Mean, $g={gs}$}}'] + cells(part)) + ' \\\\')
    part = kept[(kept.bits == bits) & (kept.gs == HEADLINE[1])]
    rows.append(' & '.join([f'\\multicolumn{{2}}{{l}}{{Mean, FP16 $\\geq$ 15\\%}}']
                           + cells(part)) + ' \\\\')
    body = '\n'.join(rows)
    (TABLES / 'tab_pairs.tex').write_text(f"""\\begin{{table}}[!t]
\\centering
\\caption{{Top-1 before quantization (FP16, \\%) and the 4-bit relative and absolute drop of the leaf (L) and other (O) datasets, with group size $g=128$ unless stated. The last row excludes checkpoints below 15\\% before quantization.}}
\\label{{tab:pairs}}
\\setlength{{\\tabcolsep}}{{2.6pt}}
\\small
\\begin{{tabularx}}{{\\linewidth}}{{llRRRRRR}}
\\toprule
 & & \\multicolumn{{2}}{{c}}{{FP16 (\\%)}} & \\multicolumn{{2}}{{c}}{{Rel. drop $\\downarrow$}} & \\multicolumn{{2}}{{c}}{{Abs. drop $\\downarrow$}} \\\\
\\cmidrule(lr){{3-4}}\\cmidrule(lr){{5-6}}\\cmidrule(lr){{7-8}}
Backbone & Strategy & L & O & L & O & L & O \\\\
\\midrule
{body}
\\bottomrule
\\end{{tabularx}}
\\end{{table}}
""")


def main():
    TABLES.mkdir(exist_ok=True)
    write_macros()
    write_datasets()
    write_pairs()


if __name__ == '__main__':
    main()
