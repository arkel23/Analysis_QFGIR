# Reproduce

From the repo root on server-3090, in the `asr` env with TeX Live 2026:

    bash plotter.sh

Expected last lines:

    checked 23 macros, the cells of 3 tables and 50 claims
    checkpoint accuracy matches a stage-2 run: 145 of 145 (8 without accuracy)
    W3/G128 export accuracies match the grid: 153 of 153 (largest difference 0.413 points; grid has 153)
    References start on page 4 of 6; longest sentence 40 words
      green and byte-identical after restoring

The data snapshot was made once with:

    python -m codebase.ingest.snapshot ../quant_analysis ../BackbonesAnalysis
