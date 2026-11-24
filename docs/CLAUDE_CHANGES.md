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

## 2026-11-24: v3, frozen backbones as the main study

- Settled before the rewrite: every serial ran `hqq==0.2.8.post1`, which ignores the `quant_zero`/`quant_scale`
  flags and stores scale and zero point in FP16; the evaluation code is the `tonyhsu0110`/`lilil0724` TGDA forks,
  not `projects/TGDA`; all 17 FZ backbones equal the pretrained weights up to < 1e-4 in two matrices.
- FZ became the main study, per backbone; FT and CAL moved to Appendix A. The margin (from quant_analysis's
  per-image W3/G128 exports, snapshotted with `margin_cohorts.csv` and the export accuracies) returned as the
  mechanism of the dataset dependence, now scoped to FZ.
- Tables: Tab. 1 per dataset with FP16 and W4 drop per FZ backbone and labeled group rows; Tab. 2 per backbone
  with group means, correlations (bold for p < 0.05, no p-values) and the bits the leaf datasets need; Tab. 3
  for FT and CAL. The pooled pair table, the separate correlation table and the low-baseline row were removed.
- The practical line changed from "5 bits or groups of 8" to "5 to 6 bits", which is what the FZ data support;
  groups of 8 at 4 bits no longer suffice for any backbone.
- Provenance now also checks the export accuracies against the grid. The checker carries 50 claims. The layout
  check allows the appendix and the term "margin".
- Title changed; the author chooses among the three in `paper/main.tex`. The 20 annotations on v2 are resolved
  in `docs/sessions/V2_ANNOTATIONS.md`.

## 2026-11-24: v4, venue wording removed

- The author asked that the writing not mention the venue's focus. "Vision foundation model" removed from the
  abstract, introduction and conclusion, and from the keywords.
- RQ1 is motivated by the frozen-backbone control: the language studies evaluate one quantized model on every
  language, while in vision each dataset usually has its own fine-tuned model; a frozen backbone gives the same
  quantized weights for every dataset. The benchmark-choice argument derived from the venue was removed.
- Sec. 3.2 again notes the machine-translation parallel (lower baseline, larger degradation).
- A misread in between started a revert to v2; it was never committed and sits in `git stash` as
  "v2-rebuild detour, not wanted".

## 2026-11-24: v5, theme consistency pass

- Author's choices: "vision foundation model" only for the practice of frozen use (with DINOv2) and for future
  work, the backbones stay "pretrained backbones"; the title names the FGIR datasets and PTQ, without the frozen
  backbone, since the appendix covers fine-tuned backbones too.
- Consistency edits: the motivation paragraph ordered languages → same-model point → vision → own model per
  dataset → frozen backbone ("removes most of this difference", since the classifier differs); the repeated
  identical-weights sentence cut from the third intro paragraph; "common FGIR benchmarks" tied to the other
  datasets wherever the bit-width consequence appears; Sec. 3.1 says the larger relative drop "is not only an
  effect of dividing by a low accuracy", so it no longer reads against Sec. 3.2; the machine-translation sentence
  moved next to the accuracy correlations; the equal-margin inference softened to "suggests"; the abstract states
  why the dataset question is open in vision.

## 2026-11-24: v6, abstract and repo cleanup

- "As with vision foundation models in general" removed from the abstract at the author's request.
- The author's annotated v2 moved from the repo root to `reviews/main_v2_annotated.pdf` and tracked. The stash
  holding the abandoned v2-revert was dropped.
