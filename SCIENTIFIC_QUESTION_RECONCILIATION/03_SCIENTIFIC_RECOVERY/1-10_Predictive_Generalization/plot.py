"""Draw archived point estimates and intervals. python3 plot.py PREDICTIVE.zip > gains.svg"""
import json
import sys
from zipfile import ZipFile

with ZipFile(sys.argv[1]) as z:
    estimates = json.loads(z.read("results/estimates.json"))
ink, grey, blue, plum, ochre = "#132E43", "#435D70", "#006E75", "#78468A", "#A25311"


def label(x, y, s, size=17, color=ink, weight=400, align="start"):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" '
          f'fill="{color}" font-weight="{weight}" text-anchor="{align}">{s}</text>')


def line(x, y, u, v, stroke, w=1, dash="none"):
    print(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{stroke}" '
          f'stroke-width="{w}" stroke-dasharray="{dash}"/>')


def x(t):
    return round(355 + t*25300, 2)


print('<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="560" viewBox="0 0 1120 560" role="img">')
print('<title>Profile gains are positive. Incremental gains from sharing remain unresolved.</title>')
print('<desc>In three versions the bifolio intervals favor C over B, while the intervals comparing C to C-minus include zero.</desc>')
print('<rect width="1120" height="560" fill="#F8FAFC"/>')
label(30, 40, "What improved the next-character forecast?", 27, ink, 700)
label(30, 71, "Equal weight per bifolio   ·   Original paired 95% bifolio intervals   ·   Positive values favor C", 18, grey)
for row, (key, title, color) in enumerate([
        ("B_minus_C", "C over B", blue), ("Cminus_minus_C", "C over C-minus", plum)]):
    y = 118 + row*202
    label(30, y, title, 21, color, 700)
    label(282, y, "Loci", 16, grey, 700, "end")
    label(1080, y, "Gain", 16, grey, 700, "end")
    for v in [0,.005,.010,.015,.020]:
        line(x(v),y+10,x(v),y+151,grey if not v else "#CEDAE2",2 if not v else 1)
        if row:
            label(x(v), y+176, "0" if not v else f"{v:.3f}", 16, grey, 400, "middle")
    if not row:
        label(x(.020), y, "0.020 practical threshold", 16, ochre, 700, "middle")
        line(x(.020),y+10,x(.020),y+151,ochre,2,"5 4")
    for i,(rep,name) in enumerate([("primary","Normalized ZL"),("raw_zl","Clean raw ZL"),("it","Matched IT")]):
        s=estimates[rep][key]
        a,b=map(x,s["bifolio_interval"])
        yr = y+36+48*i
        label(30,yr+6,name,18)
        label(282,yr+6,format(estimates[rep]["loci"],","),17,grey,400,"end")
        line(a,yr,b,yr,color,4)
        for u in (a,b):
            line(u,yr-8,u,yr+8,color,2)
        print(f'<circle cx="{x(s["delta"])}" cy="{yr}" r="8" stroke="white" stroke-width="2" fill="{color}"/>')
        label(1080,yr+6,format(s["delta"],"+.6f"),18,color,700,"end")
label(30,529,"Bits per scored character. All rows reuse 15 sheets. Clean raw ZL falls below 50% locus coverage.",17,grey)
print('</svg>')
