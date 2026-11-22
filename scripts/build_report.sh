#!/usr/bin/env bash
# Build both abstracts and the complete report with a configured TeX Live installation.
set -euo pipefail
report_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$report_root"
mkdir -p output/arabic output/pdf docs/reports
xelatex -interaction=nonstopmode -halt-on-error -output-directory=output/arabic arabicabstract.tex
cp output/arabic/arabicabstract.pdf arabicabstract.pdf
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=output/pdf main.tex
python3 scripts/check_report.py
cp output/pdf/main.pdf docs/reports/masar-final.pdf
