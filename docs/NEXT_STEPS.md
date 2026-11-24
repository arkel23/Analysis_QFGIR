# Next steps

Open items only.

## Decisions for the author

1. **Writing-rules items still open.** Items 1 (abstract over 180 words), 10 (colon chain in Sec. 3.1), 11 (Tab. 2
   caption over 40 words), the verb "cost more accuracy" beside the noun "drop", the short form "leaf datasets",
   "downstream", and the two-range openers of Sec. 3.1 and 3.2. Before and after for each are in the session
   report of 2026-11-24.
2. **Remote.** The repo is local on `main`. Create `github.com/arkel23/Analysis_QFGIR` (private) and push.

## Items for other repos (not edited from here)

3. **VegFru test size in BackbonesAnalysis.** `data/stats/stats_datasets.csv` gives 116,391; the evaluation
   configs and the official split (160,731 − 43,800) give 116,931. The paper prints no test sizes.
4. **quant_analysis.** Superseded by this repo for the workshop paper; its owner decides whether to retire it.

## Not verified

5. Two TGDA commits behind some serials, `927ce72` (`tonyhsu0110/TGDA`, private) and `e6694a2` (never pushed),
   cannot be read. Their console logs show the same quantization path as every other serial.
6. The margin mechanism is measured at W3/G128 only, where the per-image predictions were saved. The paper's
   headline is W4/G128. Exporting per-image predictions at W4/G128 would test it there.
7. The fields of `rios_evaluating_2026` (OpenReview was not reachable) and the year of the Kaggle Moe source
   (`oneill2018tagged`, taken from the Backbones bibliography).
