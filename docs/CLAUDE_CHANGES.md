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

## 2026-11-24: v4, round 1: venue wording removed

- The author asked that the writing not mention the venue's focus. "Vision foundation model" removed from the
  abstract, introduction and conclusion, and from the keywords.
- RQ1 is motivated by the frozen-backbone control: the language studies evaluate one quantized model on every
  language, while in vision each dataset usually has its own fine-tuned model; a frozen backbone gives the same
  quantized weights for every dataset. The benchmark-choice argument derived from the venue was removed.
- Sec. 3.2 again notes the machine-translation parallel (lower baseline, larger degradation).
- A misread in between started a revert to v2; it was never committed and sits in `git stash` as
  "v2-rebuild detour, not wanted".

## 2026-11-24: v4, round 2: theme consistency pass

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

## 2026-11-24: v4, round 3: abstract and repo cleanup

- "As with vision foundation models in general" removed from the abstract at the author's request.
- The author's annotated v2 moved from the repo root to `reviews/main_v2_annotated.pdf` and tracked. The stash
  holding the abandoned v2-revert was dropped.

## 2026-11-24: v4, round 4: writing-rules pass

- Applied the author's approved items: "accuracy cost" nouns replaced by "accuracy drop"; "often" with the Backbones
  citation for the own-model-per-dataset claim; referents named; colon chains split; aggregation named for the
  averages; Sec. 3.1 opens with its question; grid sentence reports g = 128 with 3, 4, 5, 6 and 8 bits; the
  1.58-bit explanation removed; CAL colon split in the appendix.
- Margin: one name and one definition (class scores, logits as a reminder); "decision between two classes" and
  "class boundary" replaced; the margin paragraph quotes no rates and points to Fig. 3 and a new Margin column in
  Tab. 2 (ρ of FP16 top-1 with the share of correct images with a margin below 0.5). The five margin macros were
  removed and their statements became checker claims (58 claims).
- Number density per results paragraph measured against Marchisio 2024, Marie & Fujita 2025, Yuan 2023 and Liu
  2025 (decimal and percent values in results-section prose): this paper went from a median of 4 to 0 values per
  paragraph, 2.6 to 1.3 per 100 words.
- The layout scan missed a one-word last line ending a bold sentence; caught by reading the render.

## 2026-11-24: v4, round 5: results with fewer numbers

- The author asked for the fewer-numbers rule across Results and discussion, following the cited papers: each
  paragraph opens with its question, states the trend in words and keeps at most one highlight sentence.
- Removed from the prose and the macros: the within-other ρ range, the bits-needed range, the fine-tuned pair
  count and ρ range. Each statement that replaced a number is a checker claim (70 claims): within-other |ρ| ≥ 0.85,
  one or two more bits per backbone, only BEiTv2-B with FT not significant.
- Results paragraphs now hold 4, 0, 2, 1 and 0 values (median 1, 1.2 per 100 words).
- A draft sentence said all drops become negligible from 6 bits; single datasets still move by up to 11.9% (a gain
  on SoyLocal with BEiTv2-B), so the text states the group means instead.

## 2026-11-24: v4, round 6: abstract and sentence joins

- Abstract cut from 210 to 177 words without dropping a finding; "on average" names the group means.
- Long sentences joining two independent clauses with ", and" or ", while" split into two sentences (14 places);
  "so" and "because" links kept.
- "Leaf datasets" declared as the short form in Setup; "downstream" removed. The verb "cost more accuracy" and the
  full Tab. 2 caption kept at the author's request.
- The layout scan now follows lines across PDF text blocks within a column, since a bold run is its own block. On
  the same PDF the old scan found no short endings and the new one found the two that existed.

## 2026-11-24: v4, round 7: house plotting style and captions

- `figures.py` restyled after the sibling repos' convention (BackbonesAnalysis `plot_feature_metrics.py` `style()` and
  `save()`): seaborn whitegrid, colorblind palette, serif Times-like fonts with STIX math, grid 0.5, despined top and
  right, dpi 300, tight bounding box, a 5 x 3 in canvas scaled to the column. seaborn 0.13.2 pinned.
- Fig. 1 caption names both groups ("five datasets of soybean and cotton leaf cultivars", "the twelve other datasets of
  Tab. 1"); the "not shown" notes of Fig. 1 and Fig. 3 removed at the author's request.
- "As with vision foundation models" removed from the introduction; the term remains only in future work.

## 2026-11-24: v4, round 8: introduction wording; versions consolidated

- Introduction: "FGIR systems build on modern backbones pretrained on large datasets [23]. These backbones are generic
  feature extractors that can be employed frozen, where only a small classifier is trained for each dataset [17]."
- The seven comment rounds after v3 had each been saved as a new version (v4 to v10). They are one version, v4: rounds
  fold into the current version, and only a review-sized batch starts the next. The round PDFs moved to
  `deprecated/drafts_v4_rounds/`.

## 2026-11-24: v4, round 9: citations for the backbone statements

- Introduction paragraph 1, wording unchanged. "FGIR systems build on modern backbones pretrained on large datasets"
  now cites TransFG (AAAI 2022, ViT-B/16 pretrained on ImageNet-21k), the Plug-in Module (arXiv 2202.03822, Swin-T
  pretrained on ImageNet-22K) and the Backbones study. "These backbones are generic feature extractors that can be
  employed frozen…" now cites DINO, DINOv2, Battle of the Backbones and Prompt-CAM (CVPR 2025, "the whole ViT is
  frozen"). Each claim was read in the paper itself; FGIR papers come from Survey_FGIR (TRENDS.md finding 6).
- IELT was considered and left out: no local PDF to confirm its pretraining. The TransFG entry in the ILA_SAW, TGDA and ICASSP25
  CLCA bibs has a wrong venue ("First MiniCon Conference"); the entry here is built from the AAAI-22 PDF (pages
  852–860).
- The short-ending scan stops at the References heading; reference entries are not paragraphs.

## 2026-11-24: v4, round 10: repetition in introduction paragraph 1

- Removed "The quantized backbone is then shared by every dataset.", which repeated "One backbone then serves many
  datasets." two sentences earlier. Found by the author, missed in the page readings.

## 2026-11-24: v4, round 11: one reading pass, applied by judgement

- HQQ named only in Setup: removed from the abstract and the Fig. 1 caption.
- From one plain reading pass (not a reviewer persona), the points that held were applied without a decision round:
  Özdemir et al. cited for "each dataset often has its own fine-tuned model" (their models are "fine-tuned end-to-end
  for each task"); the one-use abbreviation FZ removed from Setup; Tab. 1 caption states the row order and that mean
  rows are the drop of mean accuracies; "stand apart" became "drop the most" (BEiTv2-B: Cotton 46.5% vs DAFB 45.6%);
  "and only when the leaf datasets are included" removed (Tab. 2 does not show the within-12 values); Tab. 2 caption's
  bold rule moved out of the Margin parenthesis, with a pointer to the margin's definition.
- The v12 margin complaints checked against v4: coined names, unmotivated entry, borrowed mechanism and repeated
  margin analyses are gone; the margin answers RQ2 and is measured directly (Fig. 3).

## 2026-11-24: v4, round 12: the two ways a backbone is used

- The abstract said a backbone is "often employed frozen" and then that "each dataset often has its own fine-tuned
  model", which read as a contradiction. Both are practices: fine-tuning per dataset, or a frozen backbone shared
  with a classifier per dataset. The abstract now names both and says the earlier cross-dataset comparison used
  per-dataset fine-tuned models; the introduction says the same of Özdemir et al. ("There, each dataset had its own
  fine-tuned model").

## 2026-11-24: v4, round 13: internal-audit sentences removed

- Removed the checkpoint-identity sentence from Setup ("We checked that the backbone weights of every frozen
  checkpoint equal the pretrained weights..."); the fact stays in FINDINGS.
- "We saved the prediction of every test image at W3/G128, the only configuration with per-image predictions"
  became "Figure 3 shows, at W3/G128, the share of correct images...". The bold answer in Sec. 3.2 reworded to avoid
  a one-word last line.
- Commits bb18757..644ac79 included one built with a failing layout check; fixed here.

## 2026-11-24: v4, round 14: fine-tuned backbones only in the appendix

- Setup no longer mentions the fine-tuned checkpoints, and contribution 1 no longer says "frozen or fine-tuned"; the
  main text does not discuss them. Appendix A introduces them itself.
- Future work said "measure the margins at 4 bits"; margins are measured before quantization, so it now says "measure
  at 4 bits which images quantization turns wrong".

## 2026-11-24: v4, round 15: Sec. 3.1 heading

- "One quantized backbone, very different drops" became "The drop depends on the dataset".

## 2026-11-24: v4, round 16: why Fig. 3 uses 3 bits

- Round 13 removed the only sentence explaining why Fig. 3 uses W3/G128. Restored as what the analysis needs: "This
  analysis needs the prediction of every test image before and after quantization, which we recorded at W3/G128."
  No 4-bit recompute before submission (author decision).

## 2026-11-24: after submission

- Submitted as v4 to Data4VFM (WACV 2027 workshop); tag `submitted-data4vfm` at ebfde2e.
- `deprecated/drafts_v4_rounds/` and `deprecated/results_v2/` moved to
  `/mnt/hdd10tb/edwin/deprecated/analysis_qfgir_20261124/` (both stay in git history).
- `docs/RERUN_PROTOCOL.md` (draft): how TGDA, HQQ and quanto work, read from the code; pre-flight checks; the
  `--save_logits` writer to port; the full grid with the six convolutional backbones through quanto. A code-survey
  claim that the pinned HQQ honors the scale/zero quantization flags was checked and is wrong: `HQQLinear.initialize()`
  drops them. The stored scale/zero dtype follows the optimizer's device (FP16 on CUDA, FP32 on CPU).
- NEXT_STEPS reordered: provenance, then the rerun, then the abstract's motivation, then the head experiments.

## 2026-11-25: checks closed, remote added

- VegFru: the split files hold 116,931 test images, matching the published split; BackbonesAnalysis's stats CSV
  and Tab. 1 print 116,391 (open item for that repo).
- `rios_evaluating_2026` checked against the author's bib, publication list, PDF and the MultilingualQASR source;
  `oneill2018tagged` against the DAF:re paper ("The moeImouto dataset was obtained from Kaggle", mylesoneill) and the
  Backbones bib. Both hold.
- Remote `origin` = `arkel23/Analysis_QFGIR`.
