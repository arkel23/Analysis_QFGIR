# Next steps

Open items only, in order. The submitted version is v4 (`drafts/main_v4.pdf`, tag `submitted-data4vfm`).

## Before any new experiment

1. **Code provenance.** For serials 10000–10017 and 20004, settle the exact TGDA commit, HQQ commit, compute dtype,
   batch size and test transform from the W&B run metadata. Check each against `arkel23/TGDA`, `lilil0724/TGDA` and
   `tonyhsu0110/TGDA`.
   - `927ce72` and `e6694a2` are in no local clone. Fetch them read-only from `tonyhsu0110/TGDA`, without changing any
     TGDA repo.
   - Record one table in `docs/SERIALS.md`.
   - Known so far: the grid and the per-image exports used different batch sizes and test transforms
     (`docs/RERUN_PROTOCOL.md` §1).
2. **Redo the main experiments under one protocol** (`docs/RERUN_PROTOCOL.md`):
   - the full HQQ grid for ViT-B/16, Swin-B and BEiTv2-B (bits 2–8, four group sizes, FZ, FT and CAL);
   - the six convolutional backbones of the Backbones zoo with quanto;
   - logits saved at the headline settings, so the drops and the margins come from the same runs.

   It needs the merged `arkel23/TGDA` with `--save_logits`, and the GPU driver mismatch on server-3090 fixed, or
   nano4.

## Paper

3. **Abstract and introduction.** Open on a frozen backbone shared by many datasets, and drop the contrast with
   per-dataset fine-tuning from the abstract. It links two practices and still reads as confusing. Özdemir et al.'s
   per-dataset models stay in the introduction only.

## Follow-up experiments

Both are cheap, because only the head trains on a frozen backbone. Both are measured by FP16 top-1, the 4-bit drop and
the share of correct images with a small margin.

4. **A richer head (preferred).**
   - IFA (ISCAS 2022) concatenates the [CLS] token of every layer into an FC–ReLU–LayerNorm–FC head. CLCA's CLA head
     (ICASSP 2025) aggregates them with BatchNorm, a depth-wise and a point-wise convolution. Both were trained on
     fine-tuned backbones.
   - On a frozen backbone this is the ILA setting (ECCV 2024 EFM), which already covers the leaf datasets.
   - Higher accuracy before quantization predicts a smaller drop.
5. **A margin-enlarging head loss.**
   - The margin is normalized by the spread of the class scores, so a temperature cannot raise it.
   - Use a cosine classifier with an additive margin (CosFace or ArcFace style), with label smoothing as the opposite
     control.
   - The gain is likely partial, since at equal margin leaf images still flip more.

## Decisions for the author

6. **Remote.** The repo is local on `main`. Create `github.com/arkel23/Analysis_QFGIR` (private) and push.

## Items for other repos (not edited from here)

7. **VegFru test size in BackbonesAnalysis.** `data/stats/stats_datasets.csv` gives 116,391; the evaluation configs
   and the official split (160,731 − 43,800) give 116,931. The paper prints no test sizes.
8. **TransFG reference in ILA_SAW_Analysis and ICASSP25_CLCA_Analysis.** These keep the "First MiniCon Conference"
   venue as legacy, by the author's decision. The Zotero record is fixed.

## Not verified

9. The fields of `rios_evaluating_2026` (OpenReview was not reachable) and the year of the Kaggle Moe source
   (`oneill2018tagged`, taken from the Backbones bibliography).
