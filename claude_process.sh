#!/usr/bin/env bash
# One-off commands, kept commented out once spent. Run from the repo root.
set -eu
source /mnt/ssd2tb/miniconda3/etc/profile.d/conda.sh && conda activate asr

# 2026-11-23: freeze the input tables (spent)
# python -m codebase.ingest.snapshot ../quant_analysis ../BackbonesAnalysis
