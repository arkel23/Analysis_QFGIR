# Analysis_QFGIR

Analysis repo for a 4-page workshop paper (Data4VFM, WACV 2027) on how the accuracy drop of weight-only
post-training quantization depends on the dataset in fine-grained image recognition. Three backbones
(ViT-B/16, Swin-B, BEiTv2-B), each trained with three strategies (FZ, FT, CAL) on 17 FGIR datasets, are
quantized with HQQ at 8 bit widths and 4 group sizes. The five leaf cultivar datasets drop several times more
than the other twelve, and accuracy before quantization is the dataset property most associated with the drop.

## Running it

    bash plotter.sh

from the repo root in the `asr` conda env. It rebuilds every result in `results_all/`, the figure, the macros
and tables in `paper/tables/`, `paper/main.pdf`, and runs four checks: the number checker, the checkpoint
provenance check, the layout check and the checker's negative test. `paper/REPRODUCE.md` lists the commands.

## Layout

| Path | Holds |
|---|---|
| `plotter.sh` | the driver |
| `data/` | the frozen input tables; `data/README.md` lists each and its source |
| `codebase/registry.py` | datasets, groups, backbones, strategies and configurations, in print order |
| `codebase/analyses/accuracy_drop.py` | the drop per checkpoint, dataset, pair and group, and the property correlations |
| `codebase/plots/figures.py` | Fig. 1 |
| `codebase/build/build_numbers.py` | `paper/tables/macros.tex` and the three tables |
| `codebase/verify/` | the number checker, the provenance check and the layout check |
| `codebase/ingest/snapshot.py` | the one-off copy of the inputs into `data/` |
| `verify_checker_negative.sh` | proves the number checker goes red on perturbed inputs |
| `results_all/` | the CSVs and the figure `plotter.sh` writes |
| `paper/` | `main.tex`, `sec/`, the bibliography, the WACV 2027 style files and the generated tables and figure |
| `drafts/` | one PDF per paper version; `drafts/README.md` lists them |
| `reviews/` | the author's annotated v12 draft of the earlier paper |
| `docs/` | `FINDINGS.md`, `SERIALS.md`, `NEXT_STEPS.md`, `OUTPUTS.md`, `CLAUDE_CHANGES.md`, `SUBMISSION.md` (keywords and TL;DR), `sessions/` |
| `claude_process.sh` | one-off commands, commented out once spent |
