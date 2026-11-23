#!/usr/bin/env bash
# Build paper/main.pdf with pdflatex and bibtex; LaTeX output goes to main.log.
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=0 FORCE_SOURCE_DATE=1
export PATH=/mnt/hdd10tb/edwin/texlive/2026/bin/x86_64-linux:$PATH
pdflatex -interaction=nonstopmode -halt-on-error main.tex > /dev/null
bibtex main > /dev/null
pdflatex -interaction=nonstopmode -halt-on-error main.tex > /dev/null
pdflatex -interaction=nonstopmode -halt-on-error main.tex > /dev/null
