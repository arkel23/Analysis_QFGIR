# Next steps

Open items only.

## Decisions for the author

1. **Overlap check.** At similar baselines (41–76%) the leaf checkpoints have a higher median 4-bit drop (12.5%
   against 3.0%) but a similar mean (`docs/FINDINGS.md`). It is not in the paper. Options: leave it out
   (current), or add it as a Tab. 2 row with the median named. Recommendation: leave it out.
2. **Remote.** The repo is local on `main`. Create `github.com/arkel23/Analysis_QFGIR` (private) and push.

## Items for other repos (not edited from here)

3. **VegFru test size in BackbonesAnalysis.** `data/stats/stats_datasets.csv` gives 116,391; the evaluation
   configs and the official split (160,731 − 43,800) give 116,931. The paper prints no test sizes.
4. **quant_analysis.** Superseded by this repo for the workshop paper; its owner decides whether to retire it.

## Not verified

5. Which HQQ entry point and argument defaults produced the grid (scale and zero-point quantization differ
   between the two in the evaluation code), so the paper states no storage cost per configuration.
6. The fields of `rios_evaluating_2026` (OpenReview was not reachable) and the year of the Kaggle Moe source (`oneill2018tagged`, taken from the Backbones bibliography).
