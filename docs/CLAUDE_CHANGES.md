# Changes

## 2026-11-23: repo created

- Created as a one-shot rewrite of the `quant_analysis` short paper (v12) after the author's 99 annotations, four
  simulated-reader reviews and a comparison with the multilingual quantization literature. The plan was the
  consensus of two planning agents (Fable and Opus) after one cross-critique round.
- Kept from v12: the HQQ grid and the per-dataset group of five leaf cultivar datasets. Dropped: margins, margin
  matching, logit perturbation, CKA, t-SNE, Kendall's W, the difficulty score, the variance split, the
  transition band, bootstrap, partial correlations and the appendix.
- Metric changed from retention (mean of per-checkpoint ratios) to the relative accuracy drop from mean
  accuracies, with the absolute drop beside it. Headline condition changed from W3/G128 to W4/G128.
- Data frozen from `quant_analysis/data/` and `BackbonesAnalysis/data/` with `codebase/ingest/snapshot.py`; the
  `ckpt_path` and `checkpoint` columns were dropped because they hold another user's cluster path.
- The overlap check was computed and left out of the paper (median and mean disagree). The within-other-datasets
  association was scoped to 4 bits after the 3-bit correlation (−0.29, p = 0.35) was found.
- Citations verified by an agent against arXiv, the ACL Anthology, PMLR, CVF and Crossref; Bouguerra et al.
  (arXiv 2509.21173) added as the closest vision study found.
- The persona reader round was skipped for the deadline.

## 2026-11-23: revision after the author's review of v1

- Prose numbers cut to the headline pair, the baseline contrast and the strongest correlation; the rest is read
  from the tables, and each qualitative claim that replaced a number is asserted in the checker.
- Setup split into Datasets, Models, Quantization, Metric and Dataset properties; RIC given its rationale.
- Conclusion retitled; limitations rewritten as future work.
- Citations audited claim by claim: HQQ no longer credited with 1–8 bits; WS-DAN cited for CAL's augmentation;
  Moe cited to its Kaggle source; the Backbones study cited only as the source of the checkpoints; Bouguerra et
  al. cited to ICML 2026; the unpublished hyperspectral study removed.
- Tables set with tabularx at full width.
- Dataset illustration (Fig. 2) reused from the Backbones paper, frozen through the snapshot.
- LLM phrasing removed: "X, not Y." endings, "It does.", vague multipliers, filler "therefore"; the layout check now flags
  these, and the new factual wordings are asserted in the number checker.
- Rewritten for flow: each sentence links to the one before and each paragraph builds to its point. The layout
  check now also flags paragraphs that end on a one- or two-word line. Keywords and TL;DR in `docs/SUBMISSION.md`.
- Property correlations moved from the bottom of Tab. 1 into their own Tab. 3, checked cell by cell.
