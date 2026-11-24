# Data

Frozen copies of the inputs; `MANIFEST.json` gives each source path with the SHA-256 of the source and the copy.

| File | Rows | One row | Source |
|---|---|---|---|
| `hqq_grid.csv` | 4,896 | one checkpoint (dataset, backbone, strategy) at one bit width and group size: HQQ top-1 and FP16 top-1 | `quant_analysis/data/grid.csv` without the checkpoint-path and run-bookkeeping columns |
| `dataset_stats.csv` | 17 | one dataset: classes, training images, RIC, image category, test images | `BackbonesAnalysis/data/stats/stats_datasets.csv`; test images from `quant_analysis/data/dataset_sizes.csv` (evaluation configs) |
| `ckpt_accuracy.tsv` | 153 | one checkpoint: the accuracy stored in it (8 missing) | `quant_analysis/data/ckpt_accuracy.tsv` without the path column |
| `wandb_stage2_seeded_runs.csv` | 531 | one stage-2 training run of the Backbones study for the three backbones | `BackbonesAnalysis/data/wandb/wandb_stage2_seeded_runs.csv`, nine columns |
| `margin_damage.csv` | 2,295 | one checkpoint, FP16 margin range and competitor count: baseline-correct images and how many W3/G128 turns wrong | `quant_analysis/data/margin_damage.csv` (per-image exports of serial 20004) |
| `margin_cohorts.csv` | 153 | one checkpoint: test images and baseline-correct images in the exports | `quant_analysis/data/margin_cohorts.csv`, five columns |
| `exports_w3g128.csv` | 153 | one checkpoint: FP16 and W3/G128 accuracy of the export run, as fractions | `quant_analysis/data/dataset_master.csv`, five columns |

`paper/figures/datasets.png` is a frozen copy of `BackbonesAnalysis/paper/figures/datasets.png` (Fig. 2), made by
the same snapshot and recorded in `MANIFEST.json`.
