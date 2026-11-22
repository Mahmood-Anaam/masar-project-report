# Masar Research Report

**A Decision Support System for Business Continuity and Critical Service Recovery Prioritization**

This repository contains the English LaTeX report, an Arabic abstract, bibliography, and publication figures. The research specifies Time-Dependent Recovery Prioritization (TDRP) and the Masar web system design. Implementation and empirical evaluation are future work; the synthetic example is not an experimental result.

## Final report

- [Compiled PDF](docs/reports/masar-final.pdf)
- [Production and content review](docs/review/final-report-review.md)
- [University guidelines](docs/assets/Guidlines.md)

The four chapters are Introduction, Literature Review, Discussion and Anticipated Apps, and Conclusion and Future Work. The final two chapters contain no bibliographic citations.

## Build

Use a configured TeX Live installation with pdfLaTeX, XeLaTeX, BibTeX, latexmk, IEEEtran, Polyglossia, bidi, and the Noto Naskh Arabic font. Python 3 is used for production checks. On Debian/Ubuntu, the relevant packages include `texlive-latex-extra`, `texlive-fonts-recommended`, `texlive-publishers`, `texlive-xetex`, `texlive-lang-arabic`, `latexmk`, and `fonts-noto-core`.

```bash
./scripts/build_report.sh
```

The script rebuilds `arabicabstract.pdf`, compiles `main.tex` until references stabilize, checks report constraints, and writes `docs/reports/masar-final.pdf`. Intermediate files stay under the ignored `output/` directory. A normal main-document-only build can use the committed Arabic abstract:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=output/pdf main.tex
python3 scripts/check_report.py
```

## Architecture figures

Editable SVG sources and print-ready vector PDFs are stored in `figures/`. The architecture and backend component diagrams use original vector icons. Regenerate them with Python 3 and Inkscape:

```bash
python3 scripts/generate_figures.py
```

The [companion FigJam architecture](https://www.figma.com/board/GVNm9RG6qO5mgRgyMOgUHL) provides a separate editable overview. The report uses the locally generated vector figures; no dashboard mock-up images are included.

## Validation scope

`scripts/check_report.py` checks chapter structure, page ranges, bibliography size, citation restrictions, course-code removal, missing glyphs, unresolved references, and overflow warnings. These are document-production checks, not tests of an implemented Masar system. Review the rendered PDF after changes, particularly tables, diagrams, Arabic text, and page transitions.
