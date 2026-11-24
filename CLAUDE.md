# CLAUDE.md

Analysis repo for the Data4VFM (WACV 2027) workshop paper on dataset-dependent accuracy drop under weight-only
HQQ in FGIR. It replaces the short paper in the sibling repo `quant_analysis`, whose data it froze at fork time.

## Running

- `bash plotter.sh` rebuilds everything from `data/` in the `asr` env and TeX Live 2026 (pdflatex only).
- Modules run from the repo root as `python -m codebase.<stage>.<module>`.
- `data/` is a frozen snapshot; `claude_process.sh` holds the spent command that made it.
- Before any quantization experiment, read §1 of `docs/RERUN_PROTOCOL.md` (how TGDA, HQQ and quanto work) and run
  its pre-flight checks (§2).

## Paper rules specific to this repo

- Every printed number is `\V{key}` from `results_all/numbers.csv` via `paper/tables/macros.tex`. A new number
  needs a derivation in `codebase/verify/verify_paper_numbers.py`, which imports nothing from `codebase/`.
- The checker refuses unprinted macros, so `numbers.csv` holds only what the prose prints.
- One metric: the relative accuracy drop, from mean accuracies (ratio of means), with the absolute drop beside it.
- Dataset groups are "the leaf cultivar datasets" and "the other datasets"; "group" alone means quantization
  group size. The layout check bans the earlier paper's terms (retention, difficulty, damage, UFG, CKA and others).
- The main study is FZ (frozen backbone, one quantized backbone for every dataset), reported per backbone; FT and
  CAL go to the appendix. The margin is the FP16 top-2 logit difference over the logit standard deviation;
  its per-image data exist at W3/G128 only.
- The paper is not framed around the venue. "Vision foundation model" appears only in future work; the three backbones are "pretrained backbones". RQ1 is motivated by the frozen-backbone control
  (same quantized weights for every dataset, as one model for every language). The title names the FGIR datasets
  and PTQ, not the frozen backbone.
- The checkpoints and the Backbones study and the multilingual ASR quantization study share authors with this
  paper: cite them in the third person.
- The body stays within 4 pages and may be shorter; never pad it. Appendix A (fine-tuned backbones) follows the
  references on a new page.
- A new version: copy `paper/main.pdf` to `drafts/main_vN.pdf` and add a row to `drafts/README.md`.
