"""Fig. 1: relative accuracy drop of each dataset against weight bit width with each frozen backbone.
Fig. 3: share of baseline-correct images turned wrong at W3/G128 against their baseline margin."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from codebase.registry import DATASET_LABELS, HEADLINE, LEAF, MAIN, MARGIN_BINS, MODELS, OTHER, PLOT_BITS, RESULTS

MARKERS = ['o', 's', '^', 'D', 'v']
MIN_IMAGES = 30
SHORT = {'vit_b16': 'ViT-B/16', 'swin_base_patch4_window7_224_in22k': 'Swin-B',
         'beitv2_base_patch16_224_in22k': 'BEiTv2-B'}


def style(fs=(5, 3), scale=1.15):
    sns.set_theme(context='notebook', style='whitegrid', palette='colorblind',
                  font='serif', font_scale=scale, rc={'font.serif': ['Times New Roman', 'Liberation Serif', 'Nimbus Roman'],
                                                      'mathtext.fontset': 'stix', 'grid.linewidth': 0.5,
                                                      'figure.figsize': list(fs)})


def save(fig, out, name):
    sns.despine(fig=fig, top=True, right=True)
    for ext in ('pdf', 'png'):
        fig.savefig(out / f'{name}.{ext}', dpi=300, bbox_inches='tight', metadata={'CreationDate': None} if ext == 'pdf' else None)
    plt.close(fig)


def drop_bits(out):
    grid = pd.read_csv(RESULTS / 'checkpoints.csv')
    cell = grid[(grid.strategy == MAIN) & (grid.gs == HEADLINE[1]) & grid.bits.isin(PLOT_BITS)]
    colors, gray = sns.color_palette('colorblind')[:len(LEAF)], sns.color_palette('colorblind')[7]
    x = range(len(PLOT_BITS))
    fig, axes = plt.subplots(1, len(MODELS), figsize=(5, 3))
    for ax, model in zip(axes, MODELS):
        part = cell[cell.model == model]
        for i, dataset in enumerate(OTHER):
            rel = part[part.dataset == dataset].set_index('bits').rel.loc[PLOT_BITS]
            ax.plot(x, rel, color=gray, lw=0.8, label=f'Other {len(OTHER)}' if i == 0 else None, zorder=1)
        for dataset, color, marker in zip(LEAF, colors, MARKERS):
            rel = part[part.dataset == dataset].set_index('bits').rel.loc[PLOT_BITS]
            ax.plot(x, rel, color=color, lw=1.4, marker=marker, ms=3.5, label=DATASET_LABELS[dataset], zorder=2)
        ax.set_xticks(list(x), [f'{b:g}' for b in PLOT_BITS])
        ax.set_title(SHORT[model])
        ax.set_ylim(bottom=0)
    axes[0].set_ylabel('Relative drop (%)')
    axes[1].set_xlabel('Weight bit width (group size 128)')
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper center', ncol=3, frameon=False, bbox_to_anchor=(0.5, 0.02))
    fig.tight_layout()
    save(fig, out, 'drop_bits')


def margin_damage(out):
    rates = pd.read_csv(RESULTS / 'margin_rates.csv')
    rates = rates[rates.strategy == MAIN]
    colors = sns.color_palette('colorblind')
    labels = ['<.25', '.25–.5', '.5–1', '1–2', '>2']
    x = range(len(MARGIN_BINS))
    fig, axes = plt.subplots(1, len(MODELS), figsize=(5, 3), sharey=True)
    for ax, model in zip(axes, MODELS):
        for group, color, label in [('leaf', colors[0], 'Leaf cultivar'), ('other', colors[7], 'Other')]:
            r = rates[(rates.model == model) & (rates.group == group)].set_index('margin_low').reindex(MARGIN_BINS)
            r.loc[r.n_correct < MIN_IMAGES, 'rate'] = float('nan')
            ax.plot(x, r.rate, color=color, lw=1.4, marker='o', ms=3.5, label=label)
        ax.set_xticks(list(x), labels, rotation=45, ha='right')
        ax.set_title(SHORT[model])
        ax.set_ylim(0, 102)
    axes[0].set_ylabel('Turned wrong (%)')
    axes[1].set_xlabel('Margin before quantization')
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper center', ncol=2, frameon=False, bbox_to_anchor=(0.5, 0.02))
    fig.tight_layout()
    save(fig, out, 'margin_damage')


def main():
    out = RESULTS / 'plots'
    out.mkdir(exist_ok=True)
    style()
    drop_bits(out)
    margin_damage(out)


if __name__ == '__main__':
    main()
