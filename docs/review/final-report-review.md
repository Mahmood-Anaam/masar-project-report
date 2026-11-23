# Final report review

Reviewed on 23 November 2026. Base branch: `main`, starting commit `b12865d`. Working branch: `final`.

## Deliverables and scope

`docs/reports/masar-final.pdf` contains 52 physical pages: the cover, eight preliminary pages, and 43 numbered body/reference pages. Chapter 3 is **Methodology**, with an opening paragraph and a closing **Chapter Summary**. Chapter 4 is **Conclusion and Future Work**. The introduction and bibliography remain unchanged. The earlier literature-review edit only removed two course-stage references.

The research specifies a method and application design. Implementation, practitioner studies, and empirical recovery benefits are not presented as completed work.

`masar-project-report.docx` contains the same final chapter 3 and 4 text, table contents, equations, and architecture diagrams. The existing Word template is retained. Only the chapter replacement interval and its empty entry spacers are changed; the earlier chapter content, references, front matter, styles, headers, footers, and section settings are preserved.

## University format and requested structure

| Requirement | Evidence |
| --- | --- |
| Title and bilingual abstracts | Completed in the LaTeX PDF |
| Introduction | Chapter 1, pages 1–7 |
| Literature review: 20–30 pages | Chapter 2, pages 8–27: 20 pages |
| Methodology, discussion and anticipated applications: 5–10 pages | Chapter 3, pages 28–37: 10 pages; title updated at the author's request |
| Conclusion and future work: 2–3 pages | Chapter 4, pages 38–40: 3 pages |
| References: 20–30 entries | 29 entries, pages 41–43 |
| Only two additional chapters | Four chapters overall |
| No citations in chapters 3 and 4 | Checked in `methodology.tex` and `conclusion.tex` |
| Methodology opening and summary | Opening before 3.1; final section 3.6 Chapter Summary |
| No course-stage codes | Checked in included LaTeX sources and PDF text |

## Editorial and technical review

The chapter now progresses through research design, a single ordered methodological sequence, a worked example, system architecture, evaluation, and summary. Policy validation, impact analysis, recovery requirements, priorities, dependencies, and explanations are grouped under the method rather than scattered across unrelated top-level sections. Architecture, information objects, integration, screens, and anticipated uses follow the method. The conclusion separates the completed contribution, limitations, and future work.

The impact threshold produces a discrete candidate, not an automatically approved tolerance. The temporal bracket is explicitly conditional on non-decreasing impact; sampled observations cannot exclude an earlier unobserved crossing otherwise. Criticality is derived from approved MTPD, so a refined tolerance requires recalculation. RTO validation remains distinct from demonstrated recovery capability. Candidate analysis and publication use separate approval states. Equal ordering keys remain ties, unresolved services are not classified as low priority, and direct dependency inheritance is not a restoration schedule.

The example was checked independently: service A precedes tied services B/C; D remains unresolved. A platform directly supporting A/B inherits class 3, determined by A. Linking unresolved D marks coverage incomplete. The example demonstrates declared rules, not empirical system performance.

## LaTeX production verification

- Main PDF rebuilt with pdfLaTeX, BibTeX, and latexmk; references stabilized.
- The unchanged Arabic abstract was compiled and reviewed in the preceding report build.
- `scripts/check_report.py` passes chapter, page-range, bibliography, citation, opening/summary, overflow, missing-glyph, reference-resolution, and TikZ inclusion checks.
- All 13 revised chapter pages were rendered and visually inspected, including equations, three tables, both diagrams, and chapter transitions.
- The report has no undefined references/citations or overfull boxes in its final build log.
- Both architecture figures compile directly from native TikZ, with shared vector icons and short component labels. Their Word copies are 300-dpi renders of the same sources.
- `git diff --check` passes. PDF fonts are embedded.

## Word synchronization and verification

`scripts/sync_word_chapters.py` converts the two LaTeX sources through Pandoc and merges only their body elements into the existing document. It resolves cross-references from the final LaTeX `.aux`, converts equations into editable Office Math, uses the existing Calibri body and Heading 1–3/Caption styles, and matches the earlier chapter's table style. It creates a separate chapter-numbering instance beginning at 3 without changing previous numbering definitions.

The transfer contains 83 paragraph/table body elements, 28 native math objects, three tables, and two architecture figures. All converted prose and mathematical content is checked before and after formatting; table cell content is checked independently. Nineteen empty paragraphs immediately before chapter 3 were removed as chapter-entry spacers and replaced by the chapter heading's page break. This prevents an extra blank page without editing the preceding literature-summary text.

The prefix and suffix outside the replacement interval are compared using canonical XML. Existing package parts other than `document.xml`, its relationship list, and `numbering.xml` remain byte-identical. Only the two architecture image parts are added. Styles, headers, footers, section geometry, original media, and reference entries remain unchanged. The generated verification manifest is recorded alongside this review.

The isolated revised chapters rendered successfully to 13 pages using the original styles and geometry; every page was inspected. A contextual preview including the preceding literature summary and following references was also rendered to check chapter boundaries and pagination. The local LibreOffice exporter terminates with exit 137 when converting the complete original Word file, and likewise the complete updated file; both direct and ODT fallback were attempted. Therefore whole-file Word pagination has not been certified. The changed chapters and their boundary context were verified through the successful scoped renders.

## Remaining Word front-matter work outside the requested edit

The original Word file contains placeholder text in its English/Arabic abstracts, acknowledgements, and abbreviation instructions, plus cached contents/list fields. These were deliberately preserved under the instruction to edit chapters 3 and 4 only. The entire Word file must not be described as submission-ready until those pre-existing front-matter items are finalized and its fields are refreshed. The delivered LaTeX PDF has completed front matter and current contents.

## Reproducibility

Use a configured TeX Live installation and `scripts/build_report.sh`. For Word synchronization, compile LaTeX first, then run `scripts/sync_word_chapters.py` with a baseline template; Pandoc, lxml and PyMuPDF are required in addition to pdfLaTeX/TikZ. Local temporary TeX format/font-map repairs are environment setup, not repository content. Render and review after any content or layout changes.
