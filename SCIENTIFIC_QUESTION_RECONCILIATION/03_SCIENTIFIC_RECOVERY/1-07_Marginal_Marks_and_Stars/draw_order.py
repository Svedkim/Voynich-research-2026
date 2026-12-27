"""Draw a schematic directly from the published literal survey sequences."""
import csv
from pathlib import Path

rows = list(csv.DictReader(Path(__file__).with_name("order.csv").open(encoding="utf-8")))
rows = [r for r in rows if r['sequence']]
assert len(rows) == 12 and all(set(r['sequence']) <= set("DP") for r in rows)
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="598" viewBox="0 0 960 598" role="img" aria-labelledby="title desc">',
         '<title id="title">Recorded star centres by page side</title>',
         '<desc id="desc">Dotted and plain centre labels in survey order. Repeated pairs on f105r and f115r divide each side into two short runs.</desc>',
         '<rect width="960" height="598" fill="#f9f8f4"/>']
ink, teal, rust = '#152f42','#036960','#993719'


def label(x, y, s, size=15, color=ink, weight=400):
    parts.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{s}</text>')


def mark(x, y, dot, color=teal):
    parts.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#ffffff" stroke="{color}" stroke-width="1.8"/>')
    if dot:
        parts.append(f'<circle cx="{x}" cy="{y}" r="4.7" fill="{color}"/>')


label(26,36,'Recorded star centres',25,ink,700)
mark(449,28,True)
label(465,34,'Dotted')
mark(563,28,False)
label(579,34,'Plain')
label(667,34,'Repeated pair',15,rust,700)
mark(811,28,True,rust)
mark(840,28,True,rust)
label(26,67,'Each row starts again at the top of a page side. Numbers at right give alternating run lengths.',15)
for x,s in [(26,'PART'),(90,'SIDE'),(189,'MARKER POSITION'),(819,'RUNS')]:
    label(x,101,s,13,ink,700)
for j in range(19):
    label(185+j*32-(4 if j<9 else 9),123,str(j+1),13)
for i,r in enumerate(rows):
    y=147+i*35+(9 if i else 0)
    if i % 2 == 0:
        parts.append(f'<rect x="16" y="{y-17}" width="923" height="34" fill="#e9eeed"/>')
    if i==1:
        parts.append('<path d="M16 169 H939" stroke="#76918c" stroke-width="1"/>')
    if i in (0,1):
        label(32,y+6,r["part"],16,ink,700)
    label(90,y+6,r['page'],16)
    j2=int(r['repeat_second_ordinal'] or 0)
    if j2:
        parts.append(f'<rect x="{170+32*(j2-2)}" y="{y-14}" width="62" height="28" rx="11" fill="#f7ddd1"/>')
    for j,state in enumerate(r['sequence']):
        mark(185+j*32,y,state=='D',rust if j2 and j in (j2-2,j2-1) else teal)
    label(820,y+6,str(r['segment_lengths']).replace(' ',' + '),16,rust if j2 else teal,700)
label(26,581,'Survey labels only. The eleven other marked Part 12 sides lack complete strings in the recovered record.',14)
print('\n'.join(parts+['</svg>']))
