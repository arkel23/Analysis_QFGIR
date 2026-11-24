# Outputs

| File | Written by | Holds |
|---|---|---|
| `results_all/checkpoints.csv` | `accuracy_drop` | every evaluation with its baseline, quantized top-1, absolute and relative drop |
| `results_all/groups.csv` | `accuracy_drop` | the drop of the leaf and other datasets per strategy, backbone and configuration |
| `results_all/properties.csv` | `accuracy_drop` | training images, classes, images per class and RIC per dataset |
| `results_all/correlations.csv` | `accuracy_drop` | Spearman ρ and p of each property with the drop, per strategy, backbone and configuration, over all 17, the 12 other and the 5 leaf datasets |
| `results_all/margin_rates.csv` | `accuracy_drop` | the share of baseline-correct images turned wrong at W3/G128 per strategy, backbone, group and margin range |
| `results_all/small_margin_share.csv` | `accuracy_drop` | per checkpoint, the share of baseline-correct images with a margin below 0.5, with its FP16 top-1 |
| `results_all/margin_share_rho.csv` | `accuracy_drop` | per frozen backbone, Spearman ρ and p of FP16 top-1 with that share (Tab. 2, Margin) |
| `results_all/numbers.csv` | `accuracy_drop` | every number the prose prints, 6 dp, with its print precision |
| `results_all/plots/drop_bits.{pdf,png}` | `figures` | Fig. 1 |
| `results_all/plots/margin_damage.{pdf,png}` | `figures` | Fig. 3 |
| `paper/tables/macros.tex`, `tab_datasets.tex`, `tab_backbones.tex`, `tab_finetuned.tex` | `build_numbers` | the macros and Tab. 1, 2 and 3 |
| `paper/main.pdf` | `paper/build.sh` | the paper |
