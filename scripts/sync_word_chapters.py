#!/usr/bin/env python3
"""Transfer chapters 3–4 from LaTeX into the existing Word template.

Requires pandoc, pdflatex, PyMuPDF and lxml. Compile main.tex first so that
cross-reference numbers come from its final .aux. No other Word body content,
styles, headers, footers, fields, or section settings are edited.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from copy import deepcopy
import argparse
import json
import re
import subprocess
import fitz
from lxml import etree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
      'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
      'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture'}
REL = 'http://schemas.openxmlformats.org/package/2006/relationships'

def q(name):
    prefix, local = name.split(':')
    return '{' + NS[prefix] + '}' + local

def element(name, **attrs):
    e = ET.Element(q(name))
    for k, v in attrs.items(): e.set(q('w:' + k), str(v))
    return e

def text_of(e):
    return ''.join(e.xpath('.//w:t/text() | .//m:t/text()', namespaces=NS))

def style(e):
    v = e.find('w:pPr/w:pStyle', NS)
    return v.get(q('w:val')) if v is not None else ''

def body_bounds(body):
    start = next(i for i,e in enumerate(body) if style(e) == 'Heading1' and
                 text_of(e) in ('Methodology', 'Discussion and Anticipated Apps',
                                'Discussion and Anticipated Applications'))
    end = next(i for i,e in enumerate(body) if i > start and
               style(e) == 'AppendicesBibliographyCoEKSU' and text_of(e) == 'References')
    # Empty spacer paragraphs belong to the chapter-entry pagination boundary.
    # Replace them with the new heading's page break; never remove prior content.
    while start > 0:
        previous = body[start-1]
        if previous.tag != q('w:p') or text_of(previous).strip(): break
        if previous.xpath('.//w:sectPr | .//w:drawing | .//w:pict | .//w:fldChar | .//w:bookmarkStart | .//w:bookmarkEnd', namespaces=NS): break
        start -= 1
    return start, end

def serial(e):
    return ET.tostring(e, method='c14n')

def run_text(value):
    r = element('w:r'); t = ET.SubElement(r, q('w:t'))
    t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve'); t.text = value
    return r

def write_zip(path, parts):
    with ZipFile(path, 'w', ZIP_DEFLATED) as z:
        for name, data in parts.items(): z.writestr(name, data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--template', type=Path, default=ROOT/'masar-project-report.docx')
    parser.add_argument('--output', type=Path, default=ROOT/'masar-project-report.docx')
    parser.add_argument('--work-dir', type=Path, default=ROOT/'tmp/word-sync')
    args = parser.parse_args(); tmp = args.work_dir.resolve(); tmp.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.template) as z: original = {n: z.read(n) for n in z.namelist()}
    # Retain an exact local baseline for scope verification and QA.
    write_zip(tmp/'baseline.docx', original)
    source = '\n'.join((ROOT/'chapters'/f'{n}.tex').read_text() for n in ('methodology','conclusion'))
    labels = dict(re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}', (ROOT/'output/pdf/main.aux').read_text()))
    source = re.sub(r'\\ref\{([^}]+)\}', lambda m: labels[m[1]], source)
    for name in ('system-architecture', 'decision-components'):
        wrapper = ('\\documentclass[tikz,border=2pt]{standalone}\n\\usepackage{setspace}\n'
                   '\\input{figures/architecture-styles.tex}\n\\begin{document}\n'
                   '\\input{figures/'+name+'.tex}\n\\end{document}\n')
        (tmp/f'{name}.tex').write_text(wrapper)
        with (tmp/f'{name}-build.log').open('w') as log:
            subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error',
                            '-output-directory='+str(tmp), str(tmp/f'{name}.tex')],
                           cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, check=True)
        with fitz.open(tmp/f'{name}.pdf') as pdf:
            pdf[0].get_pixmap(dpi=300).save(tmp/f'{name}.png')
        source = source.replace('\\resizebox{\\textwidth}{!}{\\input{figures/'+name+'.tex}}',
                                '\\includegraphics[width=15cm]{'+str(tmp/f'{name}.png')+'}')
    for before, after in [('Yccc c c c','lcccccc'), ('L{3.1cm}Y','ll'), ('L{3.0cm}YY','lll')]:
        source = source.replace('\\begin{tabularx}{\\textwidth}{'+before+'}', '\\begin{tabular}{'+after+'}')
    source = source.replace('\\end{tabularx}', '\\end{tabular}')
    source = re.sub(r'\\(?:begin|end)\{singlespace\}|\\small', '', source)
    source = re.sub(r'\\(?:setlength|renewcommand)\{[^}]+\}\{[^}]+\}', '', source)
    (tmp/'chapters.tex').write_text(source)
    subprocess.run(['pandoc', str(tmp/'chapters.tex'), '-f','latex','-t','json',
                    '-o',str(tmp/'chapters.json')], check=True)
    ast = json.loads((tmp/'chapters.json').read_text())
    def walk(x):
        if isinstance(x, dict):
            yield x
            for v in x.values(): yield from walk(v)
        elif isinstance(x, list):
            for v in x: yield from walk(v)
    assert not any(x.get('t') in ('RawBlock','RawInline') for x in walk(ast)), 'Unconverted LaTeX'
    subprocess.run(['pandoc', str(tmp/'chapters.json'), '-f','json', '-o',str(tmp/'chapters.docx'),
                    '--reference-doc='+str(tmp/'baseline.docx')], check=True)
    with ZipFile(tmp/'chapters.docx') as z: generated = {n: z.read(n) for n in z.namelist()}
    doc = ET.fromstring(original['word/document.xml']); body = doc.find('w:body', NS)
    start, end = body_bounds(body)
    spacer_count = next(i for i,e in enumerate(list(body)[start:end]) if style(e)=='Heading1')
    prefix = [serial(e) for e in list(body)[:start]]
    suffix = [serial(e) for e in list(body)[end:]]
    reference_break = deepcopy(body[end-1])
    assert reference_break.find('.//w:br[@w:type="page"]', NS) is not None
    incoming = ET.fromstring(generated['word/document.xml']).find('w:body', NS)
    nodes = [deepcopy(e) for e in incoming if e.tag in (q('w:p'),q('w:tbl'))]
    expected = [text_of(e) for e in nodes]
    expected_math = len(incoming.findall('.//m:oMath', NS))
    parts = dict(original)
    # Append a separate numbering instance; leave every existing definition intact.
    numbering = ET.fromstring(parts['word/numbering.xml'])
    num_id = max(int(e.get(q('w:numId'))) for e in numbering.findall('w:num', NS))+1
    styles = ET.fromstring(parts['word/styles.xml'])
    h = styles.find('w:style[@w:styleId="Heading1"]/w:pPr/w:numPr/w:numId', NS)
    old_num = numbering.find('w:num[@w:numId="'+h.get(q('w:val'))+'"]', NS)
    abstract_id = old_num.find('w:abstractNumId',NS).get(q('w:val'))
    num = element('w:num', numId=num_id); num.append(element('w:abstractNumId',val=abstract_id))
    override = element('w:lvlOverride',ilvl=0);override.append(element('w:startOverride',val=3));num.append(override)
    numbering.append(num)
    # Existing chapter bookmarks are preserved so cached TOC links still resolve.
    old_chapter_heads = [e for e in list(body)[start:end] if style(e)=='Heading1']
    bookmarks = [[deepcopy(x) for x in e if x.tag in (q('w:bookmarkStart'),q('w:bookmarkEnd'))] for e in old_chapter_heads]
    counters = {'Table':0,'Figure':0,'Equation':0}; heading_count = 0
    for index, p in enumerate(nodes):
        if p.tag != q('w:p'): continue
        old_style = style(p); pr = p.find('w:pPr', NS)
        if pr is not None: p.remove(pr)
        pr = element('w:pPr');p.insert(0,pr)
        if old_style.startswith('Heading'):
            level = int(old_style[-1])-1; pr.append(element('w:pStyle',val=old_style))
            np = element('w:numPr');np.append(element('w:ilvl',val=level));np.append(element('w:numId',val=num_id));pr.append(np)
            if level == 0:
                pr.append(element('w:pageBreakBefore'))
                for b in bookmarks[heading_count]:p.append(b)
                heading_count += 1
        elif old_style in ('TableCaption','ImageCaption'):
            kind = 'Table' if old_style=='TableCaption' else 'Figure';counters[kind]+=1
            pr.append(element('w:pStyle',val='Caption'))
            pr.append(element('w:ind',firstLine=0));pr.append(element('w:jc',val='center'))
            if kind=='Table':pr.append(element('w:keepNext'))
            p.insert(1,run_text(f'{kind} 3.{counters[kind]}: '))
        else:
            pr.append(element('w:pStyle',val='NormalCoEKSU'))
            pr.append(element('w:widowControl'))
            if old_style=='CaptionedFigure':
                pr.append(element('w:ind',firstLine=0));pr.append(element('w:jc',val='center'))
                pr.append(element('w:spacing',line=240,lineRule='auto'));pr.append(element('w:keepNext'))
            math_para = p.find('m:oMathPara',NS)
            if math_para is not None:
                counters['Equation']+=1
                pr.append(element('w:ind',firstLine=0));pr.append(element('w:jc',val='left'))
                pr.append(element('w:spacing',before=120,after=120,line=360,lineRule='auto'))
                tabs=element('w:tabs');tabs.append(element('w:tab',val='center',pos=4252));tabs.append(element('w:tab',val='right',pos=8504));pr.append(tabs)
                math = math_para.find('m:oMath',NS);p.remove(math_para)
                for v in ('tab', 'math', 'tab', 'number'):
                    if v=='math':p.append(math)
                    elif v=='number':p.append(run_text(f'({3}.{counters["Equation"]})'))
                    else:r=element('w:r');r.append(element('w:tab'));p.append(r)
        # Prove all source text and math survives; only caption/equation numbering is added.
        actual = text_of(p)
        if old_style in ('TableCaption','ImageCaption'):actual=re.sub(r'^(?:Table|Figure) 3\.\d+: ', '', actual)
        if p.find('w:r/w:tab',NS) is not None and counters['Equation'] and old_style not in ('CaptionedFigure',):
            actual=re.sub(r'\(3\.[12]\)$','',actual)
        assert actual == expected[index], (index,actual,expected[index])
    assert counters=={'Table':3,'Figure':2,'Equation':2} and heading_count==2
    # Match the earlier chapter's table style and keep tables within its text area.
    widths = [[2700,800,800,800,1050,1050,1304],[2100,6404],[2050,3227,3227]]
    for table, cols in zip([e for e in nodes if e.tag==q('w:tbl')], widths):
        pr=table.find('w:tblPr',NS)
        if pr is not None:table.remove(pr)
        pr=element('w:tblPr');table.insert(0,pr)
        pr.append(element('w:tblStyle',val='PlainTable2'));pr.append(element('w:tblW',w=8504,type='dxa'))
        pr.append(element('w:tblLayout',type='fixed'));pr.append(element('w:jc',val='center'))
        margins=element('w:tblCellMar')
        for side,v in [('top',70),('bottom',70),('left',90),('right',90)]:margins.append(element('w:'+side,w=v,type='dxa'))
        pr.append(margins)
        grid=table.find('w:tblGrid',NS)
        if grid is not None:table.remove(grid)
        grid=element('w:tblGrid');table.insert(1,grid)
        for width in cols:grid.append(element('w:gridCol',w=width))
        for i,row in enumerate(table.findall('w:tr',NS)):
            rp=row.find('w:trPr',NS)
            if rp is not None:row.remove(rp)
            rp=element('w:trPr');row.insert(0,rp);rp.append(element('w:cantSplit'))
            if i==0:rp.append(element('w:tblHeader'))
            for cell,width in zip(row.findall('w:tc',NS),cols):
                cp=cell.find('w:tcPr',NS)
                if cp is not None:cell.remove(cp)
                cp=element('w:tcPr');cell.insert(0,cp);cp.append(element('w:tcW',w=width,type='dxa'));cp.append(element('w:vAlign',val='center'))
                for p in cell.findall('w:p',NS):
                    pp=p.find('w:pPr',NS)
                    if pp is not None:p.remove(pp)
                    pp=element('w:pPr');p.insert(0,pp);pp.append(element('w:pStyle',val='NormalCoEKSU'))
                    pp.append(element('w:ind',firstLine=0));pp.append(element('w:jc',val='left'))
                    pp.append(element('w:spacing',before=0,after=0,line=240,lineRule='auto'))
    for node, original_text in zip(nodes, expected):
        if node.tag == q('w:tbl'):
            assert text_of(node) == original_text, 'Table content changed during formatting'
    # Import only the two new image parts; no other generated package content is adopted.
    rels=ET.fromstring(parts['word/_rels/document.xml.rels']); gen_rels=ET.fromstring(generated['word/_rels/document.xml.rels'])
    rid=max(int(e.get('Id')[3:]) for e in rels if e.get('Id','').startswith('rId'))
    mapping={}; image_names=[]
    for rel in gen_rels:
        if not rel.get('Type').endswith('/image'):continue
        rid+=1;new_id=f'rId{rid}';target=f'media/masar-chapter3-{len(mapping)+1}.png'
        parts['word/'+target]=generated['word/'+rel.get('Target')]
        ET.SubElement(rels,'{'+REL+'}Relationship',Id=new_id,Type=rel.get('Type'),Target=target)
        mapping[rel.get('Id')]=new_id;image_names.append(target)
    doc_id=max([int(e.get('id')) for e in doc.findall('.//wp:docPr',NS)]+[0])
    for node in nodes:
        for e in node.iter():
            for attr in (q('r:embed'),q('r:link')):
                if e.get(attr) in mapping:e.set(attr,mapping[e.get(attr)])
            if e.tag in (q('wp:docPr'),q('pic:cNvPr')):
                doc_id+=1;e.set('id',str(doc_id));e.set('descr','Masar architecture diagram, rendered from the report TikZ source.')
    for e in list(body)[start:end]:body.remove(e)
    for i,e in enumerate(nodes+[reference_break]):body.insert(start+i,e)
    assert [serial(e) for e in list(body)[:start]]==prefix
    assert [serial(e) for e in list(body)[start+len(nodes)+1:]]==suffix
    assert sum(len(n.findall('.//m:oMath',NS)) for n in nodes)==expected_math
    for name,root in [('word/document.xml',doc),('word/numbering.xml',numbering),('word/_rels/document.xml.rels',rels)]:
        parts[name]=ET.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
    changed=sorted(n for n in original if original[n]!=parts[n])
    assert changed==['word/_rels/document.xml.rels','word/document.xml','word/numbering.xml']
    write_zip(args.output,parts)
    # Isolate the modified chapters using the original section geometry for visual QA.
    preview=ET.fromstring(parts['word/document.xml']); pb=preview.find('w:body',NS)
    sect=deepcopy(pb.find('w:sectPr',NS))
    for e in list(pb):pb.remove(e)
    for e in nodes:pb.append(deepcopy(e))
    pb.append(sect);qa=dict(parts);qa['word/document.xml']=ET.tostring(preview)
    write_zip(tmp/'chapters-preview.docx',qa)
    report={'source_chapters':['methodology','conclusion'],'body_nodes':len(nodes),
            'native_math_objects':expected_math,'tables':3,'figures':2,
            'removed_entry_spacer_paragraphs':spacer_count,'unchanged_prefix_nodes':len(prefix),'unchanged_suffix_nodes':len(suffix),
            'modified_existing_parts':changed,'added_media':image_names,
            'styles_and_section_settings':'preserved',
            'text_math_and_table_content':'matched source conversion',
            'outside_scope':'Front matter, cached contents, earlier chapters and references preserved.'}
    (tmp/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()
