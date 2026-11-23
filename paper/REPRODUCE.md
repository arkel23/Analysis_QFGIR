# Reproduce

From the repo root on server-3090, in the `asr` env with TeX Live 2026:

    bash plotter.sh

Expected last lines:

    checked 41 macros and the cells of 2 tables
    checkpoint accuracy matches a stage-2 run: 145 of 145 (8 without accuracy)
    References start on page 4 of 5; longest sentence 39 words
      green and byte-identical after restoring

The data snapshot was made once with:

    python -m codebase.ingest.snapshot ../quant_analysis ../BackbonesAnalysis
