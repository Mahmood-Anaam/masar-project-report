#!/usr/bin/env python3
"""Check the compiled report's structural and publication requirements.

Uses only the Python standard library. Run after the final LaTeX pass.
This checks report production, not the future Masar implementation.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
build = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'output/pdf'
errors = []

def require(condition, message):
    if not condition:
        errors.append(message)

for path in [ROOT / 'main.tex', ROOT / 'packages.tex', ROOT / 'titlepage.tex',
             ROOT / 'abstract.tex', ROOT / 'arabicabstract.tex',
             *sorted((ROOT / 'chapters').glob('*.tex'))]:
    text = path.read_text()
    require(not re.search(r'IS\s*59[57]', text), f'Course code in {path.name}')

for name in ('methodology', 'conclusion'):
    text = (ROOT / f'chapters/{name}.tex').read_text()
    require(not re.search(r'\\(?:\w*cite\w*|nocite)\b', text), f'Citation in {name}')
    require(len(re.findall(r'\\chapter\{', text)) == 1, f'Chapter structure: {name}')

methodology = (ROOT / 'chapters/methodology.tex').read_text()
opening = methodology.split(r'\section{', 1)[0]
require(bool(re.search(r'\n\n[A-Z]', opening)), 'Methodology opening paragraph missing')
sections = re.findall(r'\\section\{([^}]+)\}', methodology)
require(sections and sections[-1] == 'Chapter Summary', 'Methodology must end with Chapter Summary')

for ext in ('pdf', 'log', 'toc', 'bbl', 'fls'):
    require((build / f'main.{ext}').exists(), f'Missing main.{ext}')
if errors:
    raise SystemExit('\n'.join(errors))

toc = (build / 'main.toc').read_text()
chapters = re.findall(r'\\contentsline \{chapter\}\{\\numberline \{(\d+)\}([^}]*)\}\{(\d+)\}', toc)
require([int(c[0]) for c in chapters] == [1, 2, 3, 4], 'Expected exactly four report chapters')
required_titles = ['Introduction', 'Literature Review', 'Methodology', 'Conclusion and Future Work']
require([c[1] for c in chapters] == required_titles, 'Unexpected chapter titles')
ref = re.search(r'\\contentsline \{chapter\}\{References\}\{(\d+)\}', toc)
require(ref is not None, 'References missing from contents')
if len(chapters) == 4 and ref:
    starts = [int(c[2]) for c in chapters] + [int(ref.group(1))]
    lengths = [starts[i+1] - starts[i] for i in range(4)]
    for title, count, lo, hi in [(required_titles[1], lengths[1], 20, 30),
                               (required_titles[2], lengths[2], 5, 10),
                               (required_titles[3], lengths[3], 2, 3)]:
        require(lo <= count <= hi, f'{title}: {count} pages outside {lo}-{hi}')
        print(f'{title}: {count} pages')

bib_count = len(re.findall(r'\\bibitem(?:\[[^\]]*\])?\{', (build / 'main.bbl').read_text()))
require(20 <= bib_count <= 30, f'{bib_count} references outside 20-30')
print(f'References: {bib_count}')
log = (build / 'main.log').read_text(errors='replace')
for pattern, description in [
    (r'Overfull \\[hv]box', 'Overfull box'),
    (r'There were undefined (?:references|citations)', 'Undefined reference or citation'),
    (r'Label\(s\) may have changed', 'Unstable references'),
    (r'Missing character:', 'Missing font glyph'),
    (r'^!', 'LaTeX error'),
]:
    require(not re.search(pattern, log, re.M), description)
require((build / 'main.pdf').read_bytes().startswith(b'%PDF-'), 'Invalid PDF header')
for name in ('system-architecture', 'decision-components'):
    require((ROOT / f'figures/{name}.tex').exists(), f'Missing TikZ figure {name}')
require((ROOT / 'figures/architecture-styles.tex').exists(), 'Missing shared TikZ styles')
fls = (build / 'main.fls').read_text()
for name in ('system-architecture', 'decision-components'):
    require(f'figures/{name}.tex' in fls, f'TikZ source not compiled: {name}')
if errors:
    raise SystemExit('\n'.join(errors))
print('Report production checks passed. Visual review remains required.')
