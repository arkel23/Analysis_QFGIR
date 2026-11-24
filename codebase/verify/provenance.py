"""Check that every evaluated checkpoint is a run of the cited FGIR study: its stored accuracy must equal
the validation accuracy of a stage-2 run with the same dataset, backbone and strategy within 0.01, and the
per-image W3/G128 exports behind the margin counts must reproduce the grid's FP16 and W3/G128 accuracies."""
import sys
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / 'data'
EXPORT = {'beitv2_base_patch16_224': 'beitv2_base_patch16_224_in22k'}


def strategy(run):
    if run.freeze_backbone:
        return 'fz'
    return 'cal' if run.selector == 'cal' and str(run.cal_cm) != 'True' else 'ft'


def main():
    ckpt = pd.read_csv(DATA / 'ckpt_accuracy.tsv', sep='\t')
    ckpt['ckpt_accuracy_pct'] = pd.to_numeric(ckpt.ckpt_accuracy_pct, errors='coerce')
    runs = pd.read_csv(DATA / 'wandb_stage2_seeded_runs.csv')
    runs = runs[runs.image_size == 224].copy()
    runs['strategy'] = [strategy(r) for r in runs.itertuples()]
    matched = 0
    for row in ckpt.dropna(subset=['ckpt_accuracy_pct']).itertuples():
        cand = runs[(runs.dataset_name == row.dataset) & (runs.model_name == row.model) & (runs.strategy == row.mode)]
        matched += bool(((cand.val_acc - row.ckpt_accuracy_pct).abs() <= 0.01).any())
    checked = int(ckpt.ckpt_accuracy_pct.notna().sum())
    print(f'checkpoint accuracy matches a stage-2 run: {matched} of {checked} ({len(ckpt) - checked} without accuracy)')
    exports = pd.read_csv(DATA / 'exports_w3g128.csv').replace({'model': EXPORT})
    grid = pd.read_csv(DATA / 'hqq_grid.csv')
    grid = grid[(grid.hqq_nbits == 3.0) & (grid.hqq_group_size == 128)].rename(
        columns={'dataset_name': 'dataset', 'model_name': 'model', 'ckpt_kind': 'mode'})
    both = exports.merge(grid, on=['dataset', 'model', 'mode'], validate='one_to_one')
    test = pd.read_csv(DATA / 'dataset_stats.csv').set_index('dataset_name').num_test
    points = pd.concat([100 * both.fp_accuracy - both.fp32_top1, 100 * both.accuracy - both.hqq_top1], axis=1)
    points = points.abs().max(axis=1)
    # A separate GPU run against accuracies rounded to 0.01: allow 0.2 points or one test image, plus rounding.
    allowed = (100 / both.dataset.map(test)).clip(lower=0.2) + 0.005
    agree = int((points <= allowed).sum())
    print(f'W3/G128 export accuracies match the grid: {agree} of {len(both)} '
          f'(largest difference {points.max():.3f} points; grid has {len(grid)})')
    if matched != checked or agree != len(both) or len(both) != len(grid):
        sys.exit('provenance check failed')


if __name__ == '__main__':
    main()
