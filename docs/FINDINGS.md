# Findings

One entry per `plotter.sh` step, in order, including results the paper does not print. The relative drop is
100 (FP − Q) / FP from mean accuracies: a group of datasets averages its datasets, per backbone and strategy.
Leaf: SoyAgeing, SoyGene, SoyGlobal, SoyLocal, Cotton. Other: the twelve remaining datasets. FZ: the classifier
is trained on the frozen pretrained backbone. FT and CAL fine-tune the whole backbone.

## Inputs

**Grid.** 4,896 evaluations: 17 datasets × 3 backbones × 3 strategies × 8 bit widths × 4 group sizes. Each
checkpoint has one baseline across its 32 configurations.

**One quantized backbone under FZ.** All 17 FZ checkpoints were compared with the pretrained files.

- Swin-B: bit-identical.
- BEiTv2-B: identical on 16 datasets; CUB differs in 17 elements by at most 3e-5.
- ViT-B/16: one attention weight stored in two copies differs in 6 elements by at most 6e-5. The class token is
  trained per dataset, but it is not a linear layer, and HQQ quantizes linear layers only.

**Quantization path.** Every serial ran `hqq==0.2.8.post1`. It ignores the `quant_zero` and `quant_scale` flags
that the evaluation code passes, and the console logs confirm it. Its default optimizer keeps the scale and zero
point in FP16 on CUDA and FP32 on CPU (`optimize.py` l.231), so GPU runs cost b + 32/g bits per weight; the stored
dtype was not recorded per run (`docs/RERUN_PROTOCOL.md` §1, §2). The logs show 72 (ViT-B/16), 99 (Swin-B) and 48 (BEiTv2-B) linear layers
quantized, with only the classifier excluded. The evaluation code is nine commits in the `tonyhsu0110/TGDA` and
`lilil0724/TGDA` forks, not `projects/TGDA`.

## `codebase.analyses.accuracy_drop`

**Drop by dataset under FZ (paper, Fig. 1 and Tab. 1).** Range over datasets of the relative drop at G128:

| Backbone | W4 leaf | W4 other | W3 leaf | W3 other | W5 leaf | W5 other |
|---|---|---|---|---|---|---|
| ViT-B/16 | 5.3–15.8 | 0.2–5.0 | 17.3–54.1 | 0.8–19.7 | −0.4–4.3 | −0.2–2.0 |
| Swin-B | 4.1–19.0 | 0.0–3.6 | 44.9–72.5 | 0.0–20.8 | 3.1–6.1 | −0.1–0.9 |
| BEiTv2-B | 46.5–79.5 | 0.8–45.6 | 95.8–99.1 | 51.2–98.2 | 1.5–16.9 | 0.1–10.1 |

At W4 every leaf dataset drops more than every other dataset with each backbone. At W3 this holds only for
Swin-B; BEiTv2-B drops by more than half on every dataset.

**Group means under FZ at G128 (paper, Tab. 2 for W4).**

| Bits | ViT leaf | ViT other | Swin leaf | Swin other | BEiT leaf | BEiT other |
|---|---|---|---|---|---|---|
| 2 | 94.1 | 90.1 | 94.9 | 78.4 | 97.6 | 98.6 |
| 3 | 37.7 | 7.3 | 62.6 | 6.5 | 97.0 | 79.5 |
| 4 | 10.4 | 1.5 | 12.5 | 1.1 | 63.9 | 13.0 |
| 5 | 3.2 | 0.4 | 4.4 | 0.3 | 10.5 | 1.6 |
| 6 | 0.6 | 0.2 | 0.4 | 0.0 | −0.6 | 0.5 |
| 8 | −0.2 | 0.0 | 0.1 | 0.0 | 0.2 | 0.1 |

The FP16 means are 25.2/78.7 (ViT), 34.4/82.8 (Swin) and 20.2/78.9 (BEiT) for leaf/other; over the three
backbones, 26.6 and 80.1. The absolute W4 drops are 2.6/1.2, 4.3/0.9 and 12.9/10.3 points.

**Bits the leaf datasets need (paper, Tab. 2 last column).** The fewest bits at G128 with which the leaf mean
drop is at most the other datasets' mean at W4/G128: 6 for ViT-B/16 and Swin-B, 5 for BEiTv2-B.

**Group size at W4 under FZ (not printed).** Leaf/other: ViT 4.1/0.5 (G8), 5.8/0.9 (G32), 10.4/1.5 (G128),
11.7/2.2 (G512); Swin 3.3/0.1, 9.8/0.2, 12.5/1.1, 26.9/1.7; BEiT 8.9/1.5, 15.4/2.5, 63.9/13.0, 44.5/10.1. Groups
of 8 at 4 bits do not bring the leaf datasets to the others' W4/G128 drop for any backbone.

**Property correlations under FZ (paper, Tab. 2).** Spearman ρ with the W4/G128 relative drop:

| Property | ViT all | Swin all | BEiT all | ViT other | Swin other | BEiT other |
|---|---|---|---|---|---|---|
| FP16 top-1 | −0.93 | −0.98 | −0.98 | −0.87 | −0.98 | −0.98 |
| N | −0.20 | −0.13 | −0.14 | 0.34 | 0.47 | 0.45 |
| C | 0.35 | 0.36 | 0.32 | 0.38 | 0.37 | 0.31 |
| N/C | −0.58 | −0.54 | −0.52 | 0.01 | 0.13 | 0.13 |
| RIC | −0.70 | −0.70 | −0.65 | −0.37 | −0.36 | −0.30 |

FP16 top-1 has p < 0.01 everywhere. Over all 17 datasets, N/C and RIC have p < 0.05 and N and C do not. Within
the 12 other datasets only FP16 top-1 is significant. RIC is stronger than N/C over 17 for every backbone. At
W3/G128 FP16 top-1 gives −0.89 to −0.97 over 17 and −0.83 to −0.95 over 12 (not printed). Within the five
leaf datasets ρ is −0.1 to −0.3 at W4.

**Margin (paper, Fig. 3 and the Margin column of Tab. 2).** The margin is the difference between the two highest
class scores (logits) divided by the standard deviation of the image's class scores, in FP16. Share of baseline-correct images that W3/G128 turns wrong, per margin
range, under FZ:

| Margin | ViT leaf | ViT other | Swin leaf | Swin other | BEiT leaf | BEiT other |
|---|---|---|---|---|---|---|
| < 0.25 | 75.9 | 54.2 | 85.3 | 54.9 | 99.7 | 95.8 |
| 0.25–0.5 | 65.7 | 38.6 | 76.4 | 41.8 | 99.1 | 94.5 |
| 0.5–1 | 50.7 | 21.2 | 64.8 | 25.1 | 99.7 | 91.9 |
| 1–2 | 33.1 | 6.1 | 43.7 | 7.7 | 100.0 | 86.0 |
| > 2 | (10 images) | 0.7 | (none) | 0.6 | (6 images) | 70.4 |

Pooled over both groups, ViT-B/16 and Swin-B fall from 56.2 and 59.8% below 0.25 to 0.7 and 0.6% above 2. At
equal margin the leaf images are turned wrong more often for every backbone. Over the 17 datasets, the share of
correct images with a margin below 0.5 correlates with FP16 top-1 at ρ −0.95 (ViT), −0.97 (Swin) and −0.96 (BEiT); it is
51–85% on the leaf datasets and 0.1–69% on the others. The per-image data exist at W3/G128 only.

**Fine-tuned backbones (paper, Appendix A, Tab. 3).** At W4/G128 the leaf datasets drop more than the others in
all 6 FT and CAL pairs, in relative and absolute terms. ρ(FP16 top-1, relative drop) over 17 datasets is −0.91
(ViT FT, Swin FT), −0.29 (BEiT FT, p ≥ 0.05), −0.87, −0.83 and −0.78 (CAL).

## `codebase.plots.figures`

Fig. 1: relative drop against bit width (3, 4, 5, 6, 8) at G128 under FZ, one panel per backbone, one line per
dataset. Fig. 3: the margin table above, ranges with fewer than 30 images left out.

## `codebase.build.build_numbers`

Writes 11 macros, Tab. 1 (per dataset under FZ), Tab. 2 (per backbone under FZ: group means, property
correlations, bits needed) and Tab. 3 (FT and CAL, in the appendix).

## `codebase.verify.*` and `verify_checker_negative.sh`

The number checker re-derives every macro and table cell from `data/`, fails on unprinted macros and hand-typed
numbers in prose, and asserts 70 qualitative claims the prose makes in place of a number. Provenance: 145 of 145
stored checkpoint accuracies equal a stage-2 run of the Backbones study (W&B `nycu_pcs/Backbones`) with the same
dataset, backbone and strategy within 0.01; 8 checkpoints have no stored accuracy. The 153 W3/G128 export runs
behind the margin counts reproduce the grid's FP16 and W3/G128 accuracies within 0.2 points or one test image
(largest difference 0.41 points, one Cotton image). The layout check passes. The negative test turns the checker
red for a changed macro, a changed cell in each of the three tables, a hand-typed number, a changed grid
accuracy and changed margin counts.
