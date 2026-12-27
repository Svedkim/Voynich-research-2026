"""Render the frozen LC1 score contrasts from the designated ZIP. No fitting.
Usage: python draw_profile.py /path/to/voynich_LC1_complete_bundle_v0.1.zip > profile.svg
"""
import hashlib
import json
import sys
from html import escape
from pathlib import Path
from zipfile import ZipFile

archive = Path(sys.argv[1])
if hashlib.sha256(archive.read_bytes()).hexdigest() != "061736b7105d8aafba89bc381a22c201a4b738169547dda487a87b178b79cb17":
    raise ValueError("Expected designated LC1 archive")
with ZipFile(archive) as z:
    raw = json.loads(z.read("voynich_LC1_line_completion_closeout_synthesis_v0.1.json"))
pattern = raw["replicated_observed_pattern"]
streams = ["ZL_primary_structural_scorer", "ZL_literal_only_replication", "RF_literal_only_replication"]
labels = ["ZL structural", "ZL literal", "RF literal"]
cols = ["#106361", "#345899", "#A75219"]
dark, muted, grid = "#152D40", "#4A6073", "#D6E0E4"
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1220 884" width="1220" height="884" role="img" aria-labelledby="title desc">',
       '<title id="title">LC1 contrasts in terminal-form score</title>',
       '<desc id="desc">Across all three readings, a small positive interior contrast, a near-zero penultimate contrast and a large final contrast. These are separate estimates.</desc>',
       '<rect width="1220" height="884" fill="#FFFFFF"/>',
       '<g font-family="Arial, Helvetica, sans-serif">']

def text(x, y, value, size=18, color=dark, weight=400, anchor="start"):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>')

def line(x, y, end, bottom, color=grid, width=1):
    svg.append(f'<line x1="{x}" y1="{y}" x2="{end}" y2="{bottom}" stroke="{color}" stroke-width="{width}"/>')

def x(v):
    return round(336 + 1370*v, 3)

def number(v):
    return f"{v:+.4f}".replace('-', '−')

text(38, 40, "VOYNICH     /     SCIENTIFIC RECOVERY  1-04                                      LC1     •     SAVED ESTIMATES", 16, cols[0], 700)
text(38, 91, "The largest shift occurs at the final token", 37, dark, 700)
text(38, 127, "Dots show mean score differences. Bars show the original page-clustered 95% intervals.", 21, muted)
line(38, 152, 1180, 152, dark, 2)
text(38, 186, "Reading and scorer", 18, muted, 700)
text(895, 186, "Estimate", 17, muted, 700, "middle")
text(1080, 186, "95% interval", 17, muted, 700, "middle")
for tick in (0, .1, .2, .3):
    text(x(tick), 186, "0" if not tick else f"+{tick:.1f}", 17, muted, 700, "middle")
blocks = [
    ("Interior progression", "Position L−3 minus position 2 within the same line", "deep"),
    ("Third from last", "Matched contrast at position L−2", "antepenultimate"),
    ("Penultimate", "Matched contrast at position L−1", "penultimate"),
    ("Final", "Matched contrast at position L", "final")]
for b, (title, detail, key) in enumerate(blocks):
    y = 205 + 145*b
    svg.append(f'<rect x="38" y="{y}" width="1142" height="36" rx="4" fill="#EAF2F4"/>')
    text(48, y+25, title, 19, dark, 700)
    text(321, y+25, detail, 17, muted)
    for tick in (0, .1, .2, .3):
        line(x(tick), y+39, x(tick), y+136, "#80909E" if not tick else grid, 1.6 if not tick else 1)
    for i, stream in enumerate(streams):
        obj = pattern[stream]
        if key == "deep":
            stat = obj["deep_progression" if i else "deep_interior_progression"]
        else:
            stat = obj["matched"][key] if i else obj[key + "_matched_difference"]
        v = stat.get("difference", stat.get("paired_difference"))
        lo, hi = stat["ci95"]
        row = y+56+32*i
        col = cols[i]
        text(48, row+6, labels[i], 18, col, 700)
        line(x(lo), row, x(hi), row, col, 3)
        for bound in (lo, hi):
            line(x(bound), row-5, x(bound), row+5, col, 2)
        svg.append(f'<circle cx="{x(v)}" cy="{row}" r="6" fill="{col}" stroke="white" stroke-width="1"/>')
        text(895, row+6, number(v), 18, dark, 700, "middle")
        text(1080, row+6, number(lo)+" to "+number(hi), 17, dark, 400, "middle")
line(38, 791, 1180, 791, dark)
text(38, 822, "L is line length. Matched contrasts compare a target with interior tokens at the same ordinal on other lines.", 18)
text(38, 853, "These are separate comparisons. The score measures resemblance to a final form. It does not predict when to stop.", 18, muted)
svg.append("</g></svg>")
sys.stdout.buffer.write(("\n".join(svg)+"\n").encode())
