#!/usr/bin/env bash
# Rebuild every result, figure, table, macro and the paper from the frozen data/, then run the checks.
# Run from the repo root on server-3090: bash plotter.sh
set -eu
cd "$(dirname "$0")"
source /mnt/ssd2tb/miniconda3/etc/profile.d/conda.sh && conda activate asr
export MPLBACKEND=Agg

# 1. analyses
python -m codebase.analyses.accuracy_drop

# 2. figure
python -m codebase.plots.figures
cp results_all/plots/drop_bits.pdf results_all/plots/margin_damage.pdf paper/figures/

# 3. macros and tables
python -m codebase.build.build_numbers

# 4. paper
bash paper/build.sh

# 5. checks
python -m codebase.verify.verify_paper_numbers
python -m codebase.verify.provenance
python -m codebase.verify.layout
bash verify_checker_negative.sh
