#!/usr/bin/env bash
# Proves verify_paper_numbers.py can fail: perturbs one input at a time, asserts the checker goes red,
# restores it, and asserts green and byte-identical. Run from the repo root: bash verify_checker_negative.sh
set -eu
source /mnt/ssd2tb/miniconda3/etc/profile.d/conda.sh && conda activate asr

FILES="paper/tables/macros.tex paper/tables/tab_datasets.tex paper/tables/tab_pairs.tex paper/sec/3_results.tex data/hqq_grid.csv"
BAK=$(mktemp -d)
trap 'for f in $FILES; do cp -f "$BAK/$(basename $f)" "$f"; done; rm -rf "$BAK"' EXIT
for f in $FILES; do cp "$f" "$BAK/"; done
SUMS=$(sha256sum $FILES)

expect_red() {
    if python -m codebase.verify.verify_paper_numbers > /dev/null 2>&1; then
        echo "NEGATIVE TEST FAILED: checker stayed green after: $1"
        exit 1
    fi
    echo "  red as expected: $1"
    for f in $FILES; do cp -f "$BAK/$(basename $f)" "$f"; done
}

python -m codebase.verify.verify_paper_numbers > /dev/null
echo "  green before perturbing"

sed -i 's/V@relLeaf_w4g128\\endcsname{\([0-9.]*\)}/V@relLeaf_w4g128\\endcsname{99.9}/' paper/tables/macros.tex
grep -q 'relLeaf_w4g128\\endcsname{99.9}' paper/tables/macros.tex
expect_red "a macro value changed"

sed -i '0,/^Cars & /s/^Cars & \([^&]*\)&/Cars \& 197 \&/' paper/tables/tab_datasets.tex
grep -q '^Cars & 197' paper/tables/tab_datasets.tex
expect_red "a dataset table cell changed"

sed -i '0,/^ViT-B\/16 & FZ & /s/^ViT-B\/16 & FZ & \([^&]*\)& \([^&]*\)&/ViT-B\/16 \& FZ \& \2\& \1\&/' paper/tables/tab_pairs.tex
! cmp -s paper/tables/tab_pairs.tex "$BAK/tab_pairs.tex"
expect_red "two cells of the pair table swapped"

echo 'The drop exceeds 42 points on one dataset.' >> paper/sec/3_results.tex
expect_red "a hand-typed number in the prose"

python - <<'PY'
import pandas as pd
grid = pd.read_csv('data/hqq_grid.csv')
hit = (grid.dataset_name == 'soylocal') & (grid.hqq_nbits == 4.0) & (grid.hqq_group_size == 128)
assert hit.sum() == 9
grid.loc[hit[hit].index[0], 'hqq_top1'] -= 5
grid.to_csv('data/hqq_grid.csv', index=False)
PY
expect_red "a grid accuracy behind the 4-bit numbers changed"

python -m codebase.verify.verify_paper_numbers > /dev/null
[ "$SUMS" = "$(sha256sum $FILES)" ]
echo "  green and byte-identical after restoring"
