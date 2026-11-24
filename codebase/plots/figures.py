"""Fig. 1: relative accuracy drop of each dataset against weight bit width with each frozen backbone.
Fig. 3: share of baseline-correct images turned wrong at W3/G128 against their baseline margin."""
import matplotlib.pyplot as plt
import pandas as pd

from codebase.registry import DATASET_LABELS, HEADLINE, LEAF, MAIN, MARGIN_BINS, MODELS, OTHER, PLOT_BITS, RESULTS

COLORS = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4']
MARKERS = ['o', 's', '^', 'D', 'v']
GRAY = '#9a9a96'
MIN_IMAGES = 30
SHORT = {'vit_b16': 'ViT-B/16', 'swin_base_patch4_window7_224_in22k': 'Swin-B',
         'beitv2_base_patch16_224_in22k': 'BEiTv2-B'}


def style():
    plt.rcParams.update({'font.size': 7, 'axes.spines.top': False, 'axes.spines.right': False,
                         'axes.titlesize': 7})


def save(fig, out, name):
    fig.savefig(out / f'{name}.pdf', metadata={'CreationDate': None})
    fig.savefig(out / f'{name}.png', dpi=200)


def drop_bits(out):
    grid = pd.read_csv(RESULTS / 'checkpoints.csv')
    cell = grid[(grid.strategy == MAIN) & (grid.gs == HEADLINE[1]) & grid.bits.isin(PLOT_BITS)]
    x = range(len(PLOT_BITS))
    fig, axes = plt.subplots(1, len(MODELS), figsize=(3.3, 2.0), sharey=False)
    for ax, model in zip(axes, MODELS):
        part = cell[cell.model == model]
        for i, dataset in enumerate(OTHER):
            rel = part[part.dataset == dataset].set_index('bits').rel.loc[PLOT_BITS]
            ax.plot(x, rel, color=GRAY, lw=0.8, label=f'Other {len(OTHER)}' if i == 0 else None, zorder=1)
        for dataset, color, marker in zip(LEAF, COLORS, MARKERS):
            rel = part[part.dataset == dataset].set_index('bits').rel.loc[PLOT_BITS]
            ax.plot(x, rel, color=color, lw=1.2, marker=marker, ms=2.5, label=DATASET_LABELS[dataset], zorder=2)
        ax.set_xticks(list(x), [f'{b:g}' for b in PLOT_BITS])
        ax.set_title(SHORT[model])
        ax.set_ylim(bottom=0)
        ax.grid(axis='y', color='#e4e4e0', lw=0.5)
    axes[0].set_ylabel('Relative drop (%)')
    axes[1].set_xlabel('Weight bit width (group size 128)')
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='lower center', ncol=3, frameon=False, fontsize=6, handlelength=1.4,
               columnspacing=1.0, bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout(pad=0.2, rect=(0, 0.17, 1, 1))
    save(fig, out, 'drop_bits')


def margin_damage(out):
    rates = pd.read_csv(RESULTS / 'margin_rates.csv')
    rates = rates[rates.strategy == MAIN]
    labels = ['<0.25', '0.25-0.5', '0.5-1', '1-2', '>2']
    x = range(len(MARGIN_BINS))
    fig, axes = plt.subplots(1, len(MODELS), figsize=(3.3, 1.85), sharey=True)
    for ax, model in zip(axes, MODELS):
        for group, color, label in [('leaf', COLORS[0], 'Leaf cultivar'), ('other', GRAY, 'Other')]:
            r = rates[(rates.model == model) & (rates.group == group)].set_index('margin_low').reindex(MARGIN_BINS)
            r.loc[r.n_correct < MIN_IMAGES, 'rate'] = float('nan')
            ax.plot(x, r.rate, color=color, lw=1.2, marker='o', ms=2.5, label=label)
        ax.set_xticks(list(x), labels, rotation=45, ha='right')
        ax.set_title(SHORT[model])
        ax.set_ylim(0, 102)
        ax.grid(axis='y', color='#e4e4e0', lw=0.5)
    axes[0].set_ylabel('Turned wrong (%)')
    axes[1].set_xlabel('Margin before quantization')
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='lower center', ncol=2, frameon=False, fontsize=6, handlelength=1.4,
               bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout(pad=0.2, rect=(0, 0.08, 1, 1))
    save(fig, out, 'margin_damage')


def main():
    out = RESULTS / 'plots'
    out.mkdir(exist_ok=True)
    style()
    drop_bits(out)
    margin_damage(out)


if __name__ == '__main__':
    main()
