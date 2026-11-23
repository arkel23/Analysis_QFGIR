# Findings

One entry per `plotter.sh` step, in order, including results the paper does not print. The relative drop is
100 (FP − Q) / FP from mean accuracies: a dataset averages its nine checkpoints, a group of datasets averages
its datasets. Leaf: SoyAgeing, SoyGene, SoyGlobal, SoyLocal, Cotton. Other: the twelve remaining datasets.

## `codebase.analyses.accuracy_drop`

**Grid.** 4,896 evaluations: 17 datasets × 3 backbones × 3 strategies × 8 bit widths × 4 group sizes. Each
checkpoint has one baseline across its 32 configurations.

**Drop by dataset (paper, Fig. 1 and Tab. 1).** At W4/G128 every leaf dataset drops 9.7–21.8% and every other
dataset 1.3–5.2%; at W3/G128, 41.5–63.1% against 9.3–22.2%. The group means at W4/G128 are 15.6% and 2.5%
(absolute 5.1 and 2.2 points). From 5 bits on all drops are small (largest: SoyAgeing, 5.6% at W5/G128).

**Group means by configuration (not all printed).**

| Bits | G8 leaf | G8 other | G32 leaf | G32 other | G128 leaf | G128 other | G512 leaf | G512 other |
|---|---|---|---|---|---|---|---|---|
| 2 | 45.9 | 13.2 | 81.4 | 42.9 | 94.6 | 80.3 | 98.2 | 96.0 |
| 3 | 13.1 | 1.9 | 29.1 | 5.0 | 49.4 | 16.4 | 63.5 | 23.3 |
| 4 | 2.8 | 0.4 | 6.7 | 0.8 | 15.6 | 2.5 | 21.6 | 3.2 |
| 5 | 0.4 | 0.1 | 1.7 | 0.3 | 3.0 | 0.4 | 5.2 | 0.7 |

At 1 and 1.58 bits with groups of 128 or more both groups drop above 98%.

**Backbone–strategy pairs (paper, Tab. 2).** At W4/G128 the leaf datasets drop more in all 9 pairs, in
relative and absolute terms. BEiTv2-B FZ drops the most (63.9% leaf, 13.0% other). At W3/G128 the leaf
datasets drop more in all 9 pairs in relative terms but in 7 of 9 in absolute terms (BEiTv2-B FT and FZ are
the exceptions); this is not printed.

**Low baselines (paper, Tab. 2 last row).** 7 checkpoints have baselines below 15%, all on leaf datasets.
Excluding them moves the leaf mean at W4/G128 from 15.6% to 14.7%.

**Property correlations (paper, Tab. 1 bottom).** Spearman over datasets, W4/G128: baseline −0.91 (p<0.01),
RIC −0.60 (0.01), images per class −0.55 (0.02), training images −0.25 (0.32), classes 0.20 (0.44). Within the
12 other datasets only baseline is associated (−0.83, p<0.01). At W3/G128 baseline is −0.72 over all datasets
but −0.29 (p = 0.35) within the other datasets.

**RIC rule.** RIC enters the paper only if, at W4/G128, its |ρ| over 17 datasets exceeds that of images per
class, training images and classes, and within the other 12 it is not weaker than images per class. It passes
narrowly: 0.60 against 0.55 for images per class over 17, and 0.18 against 0.08 within the 12 (neither
significant). At W3/G128 it would fail (0.36 against 0.53).

**Overlap check (not printed).** Among the 30 checkpoints whose baseline lies where both groups have checkpoints
(41.0–76.4%), the median W4/G128 relative drop is 12.5% for the 11 leaf checkpoints and 3.0% for the 19 others,
but the means are about equal (11.7% and 11.0%) because three BEiTv2-B FZ checkpoints of other datasets drop
39–46%. The paper does not print it because the result depends on the summary statistic.

**Within the leaf datasets.** SoyAgeing has the highest baseline of the five (44.2%) and the second-largest
W4/G128 drop (21.7%); the drop does not decrease with the baseline among them. The checker pins this ordering.

## `codebase.plots.figures`

Fig. 1: relative drop against bit width (3, 4, 5, 6, 8) at G128, one line per dataset.

## `codebase.build.build_numbers`

Writes 8 macros (the prose prints few numbers and points to the tables), Tab. 1 (per dataset, with the property correlations at 4 and 3 bits) and Tab. 2 (per pair and group size).

## `codebase.verify.*` and `verify_checker_negative.sh`

The number checker re-derives every macro and table cell from `data/`, fails on unprinted macros and hand-typed
numbers in prose, and asserts each qualitative claim the prose makes in place of a number (11 claims). Provenance: 145 of 145 stored checkpoint accuracies equal a stage-2 run of the
Backbones study (W&B `nycu_pcs/Backbones`) with the same dataset, backbone and strategy within 0.01; 8 checkpoints
have no stored accuracy. The layout check passes. The negative test turns the checker red for a changed macro, a
changed dataset-table cell, two swapped pair-table cells, a hand-typed number and a changed grid accuracy.
