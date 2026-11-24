#!/usr/bin/env bash
# Proves verify_paper_numbers.py can fail: perturbs one input at a time, asserts the checker goes red,
# restores it, and asserts green and byte-identical. Run from the repo root: bash verify_checker_negative.sh
set -eu
source /mnt/ssd2tb/miniconda3/etc/profile.d/conda.sh && conda activate asr

FILES="paper/tables/macros.tex paper/tables/tab_datasets.tex paper/tables/tab_backbones.tex paper/tables/tab_finetuned.tex paper/sec/3_results.tex data/hqq_grid.csv data/margin_damage.csv"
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

sed -i 's/V@relLeafMax\\endcsname{\([0-9.]*\)}/V@relLeafMax\\endcsname{99.9}/' paper/tables/macros.tex
grep -q 'relLeafMax\\endcsname{99.9}' paper/tables/macros.tex
expect_red "a macro value changed"

sed -i '0,/^Cars & /s/^Cars & \([^&]*\)&/Cars \& 197 \&/' paper/tables/tab_datasets.tex
grep -q '^Cars & 197' paper/tables/tab_datasets.tex
expect_red "a dataset table cell changed"

sed -i '0,/^ViT-B\/16 & /s/^ViT-B\/16 & \([^&]*\)& \([^&]*\)&/ViT-B\/16 \& \2\& \1\&/' paper/tables/tab_backbones.tex
! cmp -s paper/tables/tab_backbones.tex "$BAK/tab_backbones.tex"
expect_red "two cells of the backbone table swapped"

sed -i '0,/^CAL & Swin-B & /s/^CAL & Swin-B & \([^&]*\)&/CAL \& Swin-B \& 50.0 \&/' paper/tables/tab_finetuned.tex
grep -q '^CAL & Swin-B & 50.0' paper/tables/tab_finetuned.tex
expect_red "a fine-tuned table cell changed"

echo 'The drop exceeds 42 points on one dataset.' >> paper/sec/3_results.tex
expect_red "a hand-typed number in the prose"

python - <<'PY'
import pandas as pd
grid = pd.read_csv('data/hqq_grid.csv')
hit = ((grid.dataset_name == 'soylocal') & (grid.hqq_nbits == 4.0) & (grid.hqq_group_size == 128)
       & (grid.ckpt_kind == 'fz') & (grid.model_name == 'vit_b16'))
assert hit.sum() == 1
grid.loc[hit, 'hqq_top1'] -= 5
grid.to_csv('data/hqq_grid.csv', index=False)
PY
expect_red "a grid accuracy behind a table cell changed"

python - <<'PY'
import pandas as pd
damage = pd.read_csv('data/margin_damage.csv')
hit = (damage.model == 'vit_b16') & (damage['mode'] == 'fz') & (damage.margin_low == 0)
assert hit.sum() == 17 * 3
damage.loc[hit, 'n_damaged'] = 0
damage.to_csv('data/margin_damage.csv', index=False)
PY
expect_red "the margin counts behind the margin column and claims changed"

python -m codebase.verify.verify_paper_numbers > /dev/null
[ "$SUMS" = "$(sha256sum $FILES)" ]
echo "  green and byte-identical after restoring"
