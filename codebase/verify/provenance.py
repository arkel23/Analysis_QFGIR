"""Check that every evaluated checkpoint is a run of the cited FGIR study: its stored accuracy must equal
the validation accuracy of a stage-2 run with the same dataset, backbone and strategy within 0.01."""
import sys
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / 'data'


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
    if matched != checked:
        sys.exit('provenance check failed')


if __name__ == '__main__':
    main()
