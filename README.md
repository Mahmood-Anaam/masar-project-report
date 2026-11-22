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

The two architecture diagrams are native TikZ sources, compiled directly into the report:

- `figures/system-architecture.tex`: presentation, access, application, persistence, and organizational interfaces.
- `figures/decision-components.tex`: application coordination and the ordered TDRP domain stages.
- `figures/architecture-styles.tex`: shared colours, component styles, vector icons, and connectors.

Edit the `.tex` sources and rebuild `main.tex`; no SVG conversion, Inkscape, draw.io, Figma export, shell escape, or external diagram renderer is required. Components have named anchors for connector routing. The report includes the diagrams using `\input` inside its figure environments, so source edits are reflected in each build. No dashboard mock-up images are included.

## Validation scope

`scripts/check_report.py` checks chapter structure, page ranges, bibliography size, citation restrictions, course-code removal, missing glyphs, unresolved references, overflow warnings, and direct compilation of the TikZ sources. These are document-production checks, not tests of an implemented Masar system. Review the rendered PDF after changes, particularly tables, diagrams, Arabic text, and page transitions.
