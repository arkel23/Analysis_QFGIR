# Next steps

Open items only.

## Decisions for the author

1. **Submission.** `paper/main.pdf` (v1) is the candidate for the Data4VFM deadline. The body ends near the top of
   page 4 with two tables and one figure; nothing was added to fill the page.
2. **RIC column.** RIC passes the inclusion rule only narrowly at 4 bits (|ρ| 0.60 against 0.55 for images per
   class) and would fail at 3 bits (0.36 against 0.53). Options: keep it (current), or drop the column and its
   sentence. Recommendation: drop it if a reviewer finds it redundant with images per class.
3. **Overlap check.** At similar baselines (41–76%) the leaf checkpoints have a higher median 4-bit drop (12.5%
   against 3.0%) but a similar mean (`docs/FINDINGS.md`). It is not in the paper. Options: leave it out
   (current), or add it as a Tab. 2 row with the median named. Recommendation: leave it out.
4. **Title.** "Evaluating the Impact of the Dataset on Post-Training Quantization for Fine-Grained Image
   Recognition"; two alternatives are comments in `paper/main.tex`, one of them the provisional title in
   `SUBMISSIONS.md`.
5. **Track option.** `paper/main.tex` uses the review `algorithms` option of `wacv.sty`, which prints
   "Algorithms Track" in the header; confirm what the workshop expects.
6. **Remote.** The repo is local on `main`. Create `github.com/arkel23/Analysis_QFGIR` (private) and push.

## Items for other repos (not edited from here)

7. **VegFru test size in BackbonesAnalysis.** `data/stats/stats_datasets.csv` gives 116,391; the evaluation
   configs and the official split (160,731 − 43,800) give 116,931. The paper prints no test sizes.
8. **quant_analysis.** Superseded by this repo for the workshop paper; its owner decides whether to retire it.

## Not verified

9. Which HQQ entry point and argument defaults produced the grid (scale and zero-point quantization differ
   between the two in the evaluation code), so the paper states no storage cost per configuration.
10. The fields of `rios_evaluating_2026` and `sarker2026hsi` (OpenReview and the CVGIP proceedings were not
    reachable), and the venue of `bouguerra2025less` (cited as an arXiv preprint).
