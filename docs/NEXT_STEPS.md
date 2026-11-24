# Next steps

Open items only.

## Decisions for the author

1. **Remote.** The repo is local on `main`. Create `github.com/arkel23/Analysis_QFGIR` (private) and push.

## Items for other repos (not edited from here)

2. **VegFru test size in BackbonesAnalysis.** `data/stats/stats_datasets.csv` gives 116,391; the evaluation
   configs and the official split (160,731 − 43,800) give 116,931. The paper prints no test sizes.
3. **quant_analysis.** Superseded by this repo for the workshop paper; its owner decides whether to retire it.

## Not verified

4. Two TGDA commits behind some serials, `927ce72` (`tonyhsu0110/TGDA`, private) and `e6694a2` (never pushed),
   cannot be read. Their console logs show the same quantization path as every other serial.
5. The margin mechanism is measured at W3/G128 only, where the per-image predictions were recorded; the paper's
   headline is W4/G128. A 4-bit per-image run (51 frozen checkpoints, about 2.5M forward passes) is left for after
   submission; it needs the GPU driver mismatch on server-3090 resolved first.
6. The fields of `rios_evaluating_2026` (OpenReview was not reachable) and the year of the Kaggle Moe source
   (`oneill2018tagged`, taken from the Backbones bibliography).
