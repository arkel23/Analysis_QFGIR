# Outputs

| File | Written by | Holds |
|---|---|---|
| `results_all/checkpoints.csv` | `accuracy_drop` | every evaluation with its baseline, quantized top-1, absolute and relative drop |
| `results_all/datasets.csv` | `accuracy_drop` | the drop per dataset and configuration (mean over nine checkpoints) |
| `results_all/groups.csv` | `accuracy_drop` | the drop of the leaf and other datasets per configuration |
| `results_all/groups_no_low_baseline.csv` | `accuracy_drop` | the same without checkpoints below 15% before quantization |
| `results_all/pairs.csv` | `accuracy_drop` | the drop per backbone, strategy, group and configuration |
| `results_all/properties.csv` | `accuracy_drop` | baseline, training images, classes, images per class and RIC per dataset |
| `results_all/correlations.csv` | `accuracy_drop` | Spearman ρ and p of each property with the drop, per configuration, over 17 and 12 datasets |
| `results_all/overlap.csv` | `accuracy_drop` | the overlap check (not printed) |
| `results_all/numbers.csv` | `accuracy_drop` | every number the prose prints, 6 dp, with its print precision |
| `results_all/plots/drop_bits.{pdf,png}` | `figures` | Fig. 1 |
| `paper/tables/macros.tex`, `tab_datasets.tex`, `tab_pairs.tex`, `tab_correlations.tex` | `build_numbers` | the macros and Tab. 1, 2 and 3 |
| `paper/main.pdf` | `paper/build.sh` | the paper |
