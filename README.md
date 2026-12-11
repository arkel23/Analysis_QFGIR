# Analysis_QFGIR

Analysis repo for a 4-page workshop paper, "How Does the Dataset Affect Post-Training Quantization in Fine-Grained
Image Recognition?" (Data4VFM, WACV 2027; submitted as v4, rejected; reviews in `reviews/review_qfgir.md`), on how the accuracy drop of a quantized,
frozen vision backbone depends on the fine-grained dataset. Three pretrained backbones (ViT-B/16, Swin-B,
BEiTv2-B), each with a classifier trained per dataset on top of the frozen backbone (FZ) for 17 FGIR datasets,
are quantized with HQQ at 8 bit widths and 4 group sizes. The quantized backbone is the same for every dataset,
yet the five leaf cultivar datasets drop an order of magnitude more than the other twelve. Accuracy before
quantization orders the drop, because low-accuracy datasets have more correct images with a small margin between
the top two classes. Fine-tuned checkpoints (FT, CAL) are in the appendix.

## Running it

    bash plotter.sh

from the repo root in the `asr` conda env. It rebuilds every result in `results_all/`, the figures, the macros
and tables in `paper/tables/`, `paper/main.pdf`, and runs four checks: the number checker, the checkpoint
provenance check, the layout check and the checker's negative test. `paper/REPRODUCE.md` lists the commands.

## Layout

| Path | Holds |
|---|---|
| `plotter.sh` | the driver |
| `data/` | the frozen input tables; `data/README.md` lists each and its source |
| `codebase/registry.py` | datasets, groups, backbones, strategies and configurations, in print order |
| `codebase/analyses/accuracy_drop.py` | the drop per checkpoint and group, the property correlations and the margin rates |
| `codebase/plots/figures.py` | Fig. 1 and Fig. 3 |
| `codebase/build/build_numbers.py` | `paper/tables/macros.tex` and the three tables |
| `codebase/verify/` | the number checker, the provenance check and the layout check |
| `codebase/ingest/snapshot.py` | the one-off copy of the inputs into `data/` |
| `verify_checker_negative.sh` | proves the number checker goes red on perturbed inputs |
| `results_all/` | the CSVs and the figures `plotter.sh` writes |
| `deprecated/` | retired files; `deprecated/README.md` lists each |
| `paper/` | `main.tex`, `sec/`, the bibliography, the WACV 2027 style files and the generated tables and figures |
| `drafts/` | one PDF per paper version; `drafts/README.md` lists them |
| `reviews/` | the author's annotated drafts (v12 of the earlier paper, v2 of this one), the v1 citation audit, and the Data4VFM decision and reviews (`review_qfgir.md`) |
| `docs/` | `FINDINGS.md`, `SERIALS.md`, `NEXT_STEPS.md`, `OUTPUTS.md`, `CLAUDE_CHANGES.md`, `SUBMISSION.md` (keywords and TL;DR), `RERUN_PROTOCOL.md` (draft protocol for redoing the experiments), `sessions/` |
| `claude_process.sh` | one-off commands, commented out once spent |
