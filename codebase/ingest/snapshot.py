"""Copy the frozen input tables into data/ and record their sources in data/MANIFEST.json.

Run once from the repo root: python -m codebase.ingest.snapshot <quant_analysis repo> <BackbonesAnalysis repo>
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / 'data'
MODELS = ['vit_b16', 'swin_base_patch4_window7_224_in22k', 'beitv2_base_patch16_224_in22k']


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main(quant, backbones):
    quant, backbones = Path(quant), Path(backbones)
    sources = {
        'hqq_grid.csv': quant / 'data/grid.csv',
        'dataset_stats.csv': backbones / 'data/stats/stats_datasets.csv',
        'ckpt_accuracy.tsv': quant / 'data/ckpt_accuracy.tsv',
        'wandb_stage2_seeded_runs.csv': backbones / 'data/wandb/wandb_stage2_seeded_runs.csv',
    }
    sizes = quant / 'data/dataset_sizes.csv'

    grid = pd.read_csv(sources['hqq_grid.csv'])
    grid = grid[['dataset_name', 'model_name', 'ckpt_kind', 'hqq_nbits', 'hqq_group_size', 'hqq_top1', 'fp32_top1']]
    grid.to_csv(DATA / 'hqq_grid.csv', index=False)

    stats = pd.read_csv(sources['dataset_stats.csv'])
    stats = stats[stats.dataset_name.isin(grid.dataset_name.unique())]
    stats = stats[['dataset_name', 'classes', 'num_train', 'ric', 'cat']]
    test = pd.read_csv(sizes)[['dataset_name', 'num_images_test']].rename(columns={'num_images_test': 'num_test'})
    stats = stats.merge(test, on='dataset_name', validate='one_to_one')
    assert len(stats) == grid.dataset_name.nunique() == 17
    stats.to_csv(DATA / 'dataset_stats.csv', index=False)

    ckpt = pd.read_csv(sources['ckpt_accuracy.tsv'], sep='\t').drop(columns='checkpoint')
    ckpt.to_csv(DATA / 'ckpt_accuracy.tsv', sep='\t', index=False)

    runs = pd.read_csv(sources['wandb_stage2_seeded_runs.csv'])
    runs = runs[runs.model_name.isin(MODELS)]
    runs = runs[['dataset_name', 'model_name', 'freeze_backbone', 'selector', 'cal_cm', 'image_size', 'serial', 'seed',
                 'val_acc']]
    runs.to_csv(DATA / 'wandb_stage2_seeded_runs.csv', index=False)

    margins = {'margin_damage.csv': quant / 'data/margin_damage.csv', 'margin_cohorts.csv': quant / 'data/margin_cohorts.csv',
               'exports_w3g128.csv': quant / 'data/dataset_master.csv'}
    pd.read_csv(margins['margin_damage.csv']).to_csv(DATA / 'margin_damage.csv', index=False)
    pd.read_csv(margins['margin_cohorts.csv'])[['dataset', 'model', 'mode', 'n', 'fp_correct_n']].to_csv(
        DATA / 'margin_cohorts.csv', index=False)
    exports = pd.read_csv(margins['exports_w3g128.csv'])
    exports[['dataset', 'model', 'mode', 'fp_accuracy', 'accuracy']].to_csv(DATA / 'exports_w3g128.csv', index=False)
    sources.update(margins)

    figure = backbones / 'paper/figures/datasets.png'
    shutil.copyfile(figure, DATA.parent / 'paper/figures/datasets.png')

    manifest = {name: {'source': str(src), 'source_sha256': sha256(src), 'sha256': sha256(DATA / name)}
                for name, src in sources.items()}
    manifest['../paper/figures/datasets.png'] = {'source': str(figure), 'sha256': sha256(figure)}
    manifest['dataset_stats.csv']['num_test_source'] = str(sizes)
    manifest['dataset_stats.csv']['num_test_source_sha256'] = sha256(sizes)
    (DATA / 'MANIFEST.json').write_text(json.dumps(manifest, indent=2) + '\n')


if __name__ == '__main__':
    main(*sys.argv[1:3])
