"""Fig. 1: relative accuracy drop of each dataset against weight bit width at group size 128."""
import matplotlib.pyplot as plt
import pandas as pd

from codebase.registry import DATASET_LABELS, HEADLINE, LEAF, OTHER, PLOT_BITS, RESULTS

COLORS = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4']
MARKERS = ['o', 's', '^', 'D', 'v']
GRAY = '#9a9a96'


def main():
    out = RESULTS / 'plots'
    out.mkdir(exist_ok=True)
    datasets = pd.read_csv(RESULTS / 'datasets.csv')
    cell = datasets[(datasets.gs == HEADLINE[1]) & datasets.bits.isin(PLOT_BITS)]
    x = range(len(PLOT_BITS))
    plt.rcParams.update({'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False})
    fig, ax = plt.subplots(figsize=(3.3, 2.2))
    for i, dataset in enumerate(OTHER):
        rel = cell[cell.dataset == dataset].set_index('bits').rel.loc[PLOT_BITS]
        ax.plot(x, rel, color=GRAY, lw=1, label=f'Other {len(OTHER)} datasets' if i == 0 else None, zorder=1)
    for dataset, color, marker in zip(LEAF, COLORS, MARKERS):
        rel = cell[cell.dataset == dataset].set_index('bits').rel.loc[PLOT_BITS]
        ax.plot(x, rel, color=color, lw=1.6, marker=marker, ms=4, label=DATASET_LABELS[dataset], zorder=2)
    ax.set_xticks(list(x), [f'{b:g}' for b in PLOT_BITS])
    ax.set_xlabel('Weight bit width (group size 128)')
    ax.set_ylabel('Relative accuracy drop (%)')
    ax.set_ylim(bottom=0)
    ax.grid(axis='y', color='#e4e4e0', lw=0.6)
    ax.legend(frameon=False, fontsize=7, handlelength=1.6)
    fig.tight_layout(pad=0.2)
    fig.savefig(out / 'drop_bits.pdf', metadata={'CreationDate': None})
    fig.savefig(out / 'drop_bits.png', dpi=200)


if __name__ == '__main__':
    main()
