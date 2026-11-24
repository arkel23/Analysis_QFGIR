# Next steps

Open items only.

## Decisions for the author

1. **Framing words.** The paper says "pretrained backbone". Option A keeps that. Option B says "vision foundation
   model" throughout, but the three backbones are Base-size ImageNet-21k models that a reviewer may not accept as
   foundation models. Option C uses "vision foundation model" only for the practice it describes: frozen use
   with a classifier per dataset [DINOv2] in the introduction, and larger foundation models as future work. The
   backbones themselves stay "pretrained backbones". Recommendation: C.
2. **Title.** Current: "Does the Downstream Dataset Change the Accuracy Cost of Quantizing a Frozen Vision
   Backbone?" It does not name FGIR. Proposed: "Evaluating the Impact of the Dataset on Post-Training Quantization
   of Frozen Backbones for Fine-Grained Image Recognition". It names the dataset, PTQ, the frozen backbone and
   FGIR, and parallels the companion ASR paper ("Evaluating the Impact of Language Resourcing on Post-Training
   Quantization for Multilingual ASR"). Recommendation: the proposed title.
3. **Consistency edits.** The proposed edits are listed in the session report of 2026-11-24 and wait for the
   author's go together with items 1 and 2.
4. **Remote.** The repo is local on `main`. Create `github.com/arkel23/Analysis_QFGIR` (private) and push.

## Items for other repos (not edited from here)

5. **VegFru test size in BackbonesAnalysis.** `data/stats/stats_datasets.csv` gives 116,391; the evaluation
   configs and the official split (160,731 − 43,800) give 116,931. The paper prints no test sizes.
6. **quant_analysis.** Superseded by this repo for the workshop paper; its owner decides whether to retire it.

## Not verified

7. Two TGDA commits behind some serials, `927ce72` (`tonyhsu0110/TGDA`, private) and `e6694a2` (never pushed),
   cannot be read. Their console logs show the same quantization path as every other serial.
8. The margin mechanism is measured at W3/G128 only, where the per-image predictions were saved. The paper's
   headline is W4/G128. Exporting per-image predictions at W4/G128 would test it there.
9. The fields of `rios_evaluating_2026` (OpenReview was not reachable) and the year of the Kaggle Moe source
   (`oneill2018tagged`, taken from the Backbones bibliography).
