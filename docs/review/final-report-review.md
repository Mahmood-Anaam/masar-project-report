# Final report review

Reviewed on 22 November 2026. Base branch: `main`, starting commit `b12865d`. Working branch: `final`.

## Deliverable and scope

The complete report is `docs/reports/masar-final.pdf`. It contains 52 physical PDF pages: the cover, eight preliminary pages, and 43 numbered body/reference pages. The two previously empty chapters are complete. The introduction is unchanged. Changes to the literature review remove two course-stage references without changing its substantive argument or bibliography. The title page, PDF metadata, bilingual abstracts, and symbol list are aligned with the completed report.

The report specifies a method and application design. It does not claim that Masar has been implemented, that participants were recruited, or that empirical recovery improvements were measured.

## University format checks

| Requirement | Evidence in the compiled report |
| --- | --- |
| Title page and abstract | Cover, English abstract on i, Arabic abstract on ii |
| Introduction | Chapter 1, pages 1–7; existing motivation, scope, problem, importance, objectives |
| Literature review: 20–30 pages | Chapter 2, pages 8–27: 20 pages |
| Discussion and anticipated applications: 5–10 pages | Chapter 3, pages 28–37: 10 pages |
| Conclusion and future work: 2–3 pages | Chapter 4, pages 38–40: 3 pages |
| References: 20–30 | 29 bibliography entries, pages 41–43 |
| Only the two requested additional chapters | Four chapters overall; no extra methodology or implementation chapter |
| No citations in the new chapters | No citation commands in `discussion.tex` or `conclusion.tex` |
| No course codes in report content | Verified in included LaTeX sources and extracted PDF text |

## Content coverage

| Focus | Report location |
| --- | --- |
| Research method and bounded contribution | 3.1 Research Approach |
| Executable interpretation of continuity concepts | 3.2 Recovery Rules |
| Temporal impact, ordinal severity, missing evidence | 3.3 Impact Analysis |
| Candidate versus approved MTPD, RTO validation and capability gaps | 3.4 Recovery Requirements |
| Criticality, priority groups, ties, and direct dependency inheritance | 3.5 Recovery Prioritization and Dependencies |
| Evidence provenance and synthetic demonstration | 3.6 Explainability and Worked Example |
| System architecture, authorization, persistence, internal domain boundaries | 3.7 System Architecture and 3.7.1 Application Components |
| Versioned entities and controlled integration | 3.8 Information Model and Data Integration |
| Screen contents, permitted operations, dashboard interpretation | 3.9 Web System and Dashboard |
| Anticipated applications, prospective evaluation and limitations | 3.10 Anticipated Applications and Evaluation |
| Contribution, limitations and staged future work | Chapter 4 |

## Production verification

- Rebuilt the Arabic abstract with XeLaTeX and the main report with pdfLaTeX, BibTeX, and latexmk.
- Ran `scripts/build_report.sh` successfully using the prepared TeX environment; the main build stabilized.
- Ran `scripts/check_report.py`: all structural, page-range, reference-count, citation, and overflow checks passed.
- No undefined citations or cross-references, missing glyphs, or overfull boxes in the final main-document log.
- Inspected rendered pages, including both architecture diagrams, the example table, information model, screen specifications, conclusion, bilingual front matter, and references.
- Verified that all PDF fonts are embedded and internal PDF destinations point to existing pages.
- Independently recalculated the synthetic example: A precedes the tied B/C group, D is unresolved, and the platform supporting A/B inherits class 3. This is a check of the illustrative arithmetic, not evaluation of implemented software.
- Confirmed that the introduction and bibliography are unchanged and `git diff --check` passes.

## Figures and reproducibility

The two architecture figures now use native TikZ sources under `figures/`, with a shared style and icon definition file. The report compiles both directly through `\input`; there are no pre-rendered architecture PDFs or SVGs to become stale. Named component anchors and orthogonal connectors keep relationships explicit. The earlier SVG generator and its exports were removed. The literature-review figures remain unchanged.

After the TikZ conversion, the main report was rebuilt, the architecture pages were rendered and visually inspected, and the structural checks were rerun. Chapter lengths remain 20, 10, and 3 pages; the complete report remains 52 pages. The updated production check also verifies that the LaTeX recorder includes both TikZ source files. No diagram renderer or shell escape is required.

The local TeX installation initially lacked generated format/font-map configuration and some packages. Local setup supplied the missing bibliography style and bidi package and initialized formats and font maps. These environment repairs do not alter the report sources; the repository build script targets a normally configured TeX Live installation with the dependencies listed in the README.
