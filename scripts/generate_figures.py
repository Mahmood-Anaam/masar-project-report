#!/usr/bin/env python3
"""Generate publication SVGs and PDFs for the Masar architecture.

Requires Python 3 and Inkscape. Icons are original, minimal vector symbols.
The figures describe a design, not a deployed system.
"""
from pathlib import Path
from html import escape
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figures'
NAVY = '#16324f'
TEAL = '#147d86'
GRAY = '#607286'
ICONS = {
    'browser': '<rect x="2" y="3" width="28" height="23" rx="3"/><path d="M2 10h28M7 6h1m3 0h1"/>',
    'shield': '<path d="M16 2 28 7v8c0 8-12 15-12 15S4 23 4 15V7Z"/><path d="m10 16 4 4 8-9"/>',
    'server': '<rect x="3" y="3" width="26" height="11" rx="2"/><rect x="3" y="18" width="26" height="11" rx="2"/><path d="M8 8h1m4 0h10M8 23h1m4 0h10"/>',
    'database': '<ellipse cx="16" cy="6" rx="12" ry="4"/><path d="M4 6v19c0 5 24 5 24 0V6M4 15c0 5 24 5 24 0"/>',
    'folder': '<path d="M2 8h11l4 4h13v16H2ZM2 8V5h11l4 4h10v3"/>',
    'identity': '<circle cx="16" cy="9" r="5"/><path d="M5 29v-5c0-10 22-10 22 0v5Z"/>',
    'catalogue': '<rect x="5" y="2" width="22" height="28" rx="2"/><path d="M10 9h12M10 16h12M10 23h8"/>',
    'check': '<rect x="3" y="3" width="26" height="26" rx="4"/><path d="m8 16 6 6 11-13"/>',
    'chart': '<path d="M4 2v27h26M9 23v-6m8 6V9m8 14V3"/>',
    'clock': '<circle cx="16" cy="16" r="13"/><path d="M16 7v10l7 4"/>',
    'rank': '<path d="M13 7h17M13 16h12M13 25h7M5 3v26m-3-4 3 4 3-4"/>',
    'network': '<rect x="11" y="2" width="10" height="8" rx="1"/><rect x="1" y="22" width="10" height="8" rx="1"/><rect x="21" y="22" width="10" height="8" rx="1"/><path d="M16 10v7H6v5m10-5h10v5"/>',
    'trace': '<path d="M5 2h16l6 6v22H5ZM21 2v7h6M10 15h12M10 21h12M10 26h7"/>',
}

class SVG:
    def __init__(self, width, height):
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">', '<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 8 4 0 8Z" fill="#607286"/></marker></defs>',f'<rect width="{width}" height="{height}" fill="white"/>']
    def text(self, x, y, value, size=20, weight=400, color=NAVY, anchor='start'):
        self.parts.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(value)}</text>')
    def group(self, x,y,w,h,label,fill='#f5f8fb'):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="#d5dfe8" stroke-width="1.5"/>')
        self.text(x+20,y+30,label,17,600,GRAY)
    def node(self,x,y,w,h,label,icon,color=NAVY):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="white" stroke="{color}" stroke-width="2"/>')
        self.parts.append(f'<g transform="translate({x+16},{y+(h-32)/2})" fill="none" stroke="{color}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
        lines=label.split('|')
        for i,line in enumerate(lines): self.text(x+63,y+h/2+7+(i-(len(lines)-1)/2)*24,line,19,500,color)
    def arrow(self, points, dashed=False):
        self.parts.append(f'<polyline points="{points}" fill="none" stroke="{GRAY}" stroke-width="2" marker-end="url(#arrow)"'+(' stroke-dasharray="7 5"' if dashed else '')+'/>')
    def save(self,name):
        target=OUT/f'{name}.svg'
        target.write_text('\n'.join(self.parts+['</svg>']))
        subprocess.run(['inkscape',str(target),'--export-type=pdf',f'--export-filename={OUT / (name+".pdf")}'],check=True,capture_output=True)

# Deployment / access view. All edges terminate at a named component.
s=SVG(1000,600)
s.group(15,15,630,115,'PRESENTATION')
s.node(195,62,270,54,'Masar Web Client','browser')
s.group(15,155,630,115,'ACCESS')
s.node(195,202,270,54,'Reverse Proxy','shield')
s.group(15,295,630,115,'APPLICATION')
s.node(175,342,310,54,'Masar Application','server',TEAL)
s.group(15,435,630,145,'PERSISTENCE')
s.node(40,492,280,66,'Relational|Database','database')
s.node(350,492,270,66,'Document|Storage','folder')
s.group(700,155,285,425,'ORGANIZATIONAL SYSTEMS')
s.node(720,232,245,72,'Identity|Provider','identity')
s.node(720,430,245,72,'Service|Catalogue','catalogue')
s.arrow('330,116 330,202'); s.text(345,149,'HTTPS',15,color=GRAY)
s.arrow('330,256 330,342')
s.arrow('270,396 270,454 180,454 180,492')
s.arrow('390,396 390,454 485,454 485,492')
s.arrow('485,358 675,358 675,268 720,268',True)
s.arrow('485,380 665,380 665,466 720,466',True)
s.save('system-architecture')

# Internal component view: sequential computation, no implied microservices.
s=SVG(1000,610)
s.group(15,15,970,145,'APPLICATION LAYER')
s.node(50,70,280,65,'Assessment|Workflow','catalogue')
s.node(360,70,280,65,'Run|Coordinator','server')
s.node(670,70,280,65,'Review and|Publication','shield')
s.arrow('330,102 360,102'); s.arrow('640,102 670,102')
s.group(15,195,970,265,'TDRP DOMAIN',fill='#f1f8f8')
s.node(50,250,270,65,'Input|Validation','check',TEAL)
s.node(365,250,270,65,'Impact|Analysis','chart',TEAL)
s.node(680,250,270,65,'Recovery|Requirements','clock',TEAL)
s.node(680,365,270,65,'Service|Prioritization','rank',TEAL)
s.node(365,365,270,65,'Dependency|Classification','network',TEAL)
s.node(50,365,270,65,'Explanation|Builder','trace',TEAL)
s.arrow('500,160 500,178 185,178 185,250')
s.arrow('320,282 365,282'); s.arrow('635,282 680,282')
s.arrow('815,315 815,365'); s.arrow('680,397 635,397'); s.arrow('365,397 320,397')
s.group(15,495,970,100,'ADAPTERS')
s.text(50,565,'Repositories',20,500); s.text(300,565,'Identity',20,500); s.text(490,565,'Imports',20,500); s.text(690,565,'Audit and Exports',20,500)
s.save('decision-components')
print('Generated two SVG/PDF architecture figures.')
