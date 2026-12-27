"""Bounded readout of the saved Step 4C inventory and Step 4D simulation results.
python3 check_phrases.py DIRECTORY_WITH_STEP_FILES [--svg]
No source-text counting, simulation, estimated interval or new family decision.
"""
import csv
import json
from pathlib import Path
import sys

if not __debug__ or len(sys.argv) not in (2,3) or sys.argv[2:] not in ([], ["--svg"]):
    raise SystemExit(__doc__)
root = Path(sys.argv[1])


def rows(name):
    with (root / ("voynich_step4d_"+name+"_v0.9.csv")).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))


inventory = json.loads((root/"step4c_summary_v0.8r1.json").read_bytes())["exact_phrase_inventory"]
draws = json.loads((root/"voynich_step4d_simulation_raw_v0.9.json").read_bytes())
field = "repeated_fivegram_types"
stats = {r["model"]:r for r in rows("metric_results") if r["metric"] == field}
calls = {(r["model"],r["family"]):r["status"] for r in rows("signature_matrix")}
names = {
    "global_unigram":"Global token bag", "page_unigram":"Page token bag",
    "regime_position":"RZ and position", "token_bigram":"Token bigram",
    "independent_slot":"Independent slots", "dependent_slot":"Dependent slots",
    "self_citation":"Plain copy and modify", "hierarchical_local":"Hierarchical local",
    "pitman_yor_slot":"Pitman–Yor slots", "boundary_kernel":"Boundary kernel",
    "boundary_bigram":"Kernel + weak bigram"
}
columns = {
    "Vocabulary productivity":("Vocabulary","profile"), "Local priming + paragraph reset":("Local +","para."),
    "Internal token grammar":("Internal","grammar"), "Line/paragraph position":("Line +","para. pos."),
    "A/B regime separation":("A/B","distance"), "Cross-token boundary dependence":("Edge","MI"),
    "Line-break repeat barrier":("Join","repeats"), "Long-phrase profile":("Phrase","profile")
}
assert set(names)==set(draws)==set(stats)
assert inventory["5"]["occurrences"]==16383 and inventory["5"]["repeated_types"]==0
zeros = {}
for m in names:
    arr = [r[field] for r in draws[m]]
    assert len(arr)==30 and set(arr)<= {0,1,2}
    zeros[m]=arr.count(0)
    assert float(stats[m]["p025"])<=0<=float(stats[m]["p975"])
    if len(sys.argv)==2:
        print(m,"draws with 0, 1, 2 repeated five-token types",*(arr.count(x) for x in range(3)),
              "published percentiles",stats[m]["p025"],stats[m]["p975"])
assert sum(k==30 for k in zeros.values())==9
if len(sys.argv)==2:
    print("Saved exact phrase inventory",inventory)
    print("Both vocabulary and local family fail",sum(all(calls[m,k]=="fail" for k in list(columns)[:2]) for m in names))
    raise SystemExit

def label(x,y,s,size=17,color="#18354C",weight=400,anchor="start"):
    print(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
          f'text-anchor="{anchor}" font-family="DejaVu Sans, sans-serif">{s}</text>')

def box(x,y,w,h,c,r=4):
    print(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

colors={"match":("#D0EFE8","#055C51","M"),"partial":("#FFEDC3","#845509","P"),"fail":("#F7DEE0","#922C42","F")}
print('<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="786" viewBox="0 0 1280 786" role="img">')
print('<title>Each generator fails on vocabulary, local behavior or both</title>')
print('<desc>Historical family ratings, ordered to compare vocabulary and locality first. Nine models never repeated a five-token sequence in any of the thirty saved simulations.</desc>')
box(0,0,1280,786,"#F9FBFD",0)
label(31,46,"Where each generator fell short",30,weight=700)
label(32,78,"Original Step 4D decisions   ·   11 implementations   ·   30 simulated corpora each",18)
for i,(b,t,s) in enumerate(colors.values()):
    a=878+123*i
    box(a,27,32,32,b)
    label(a+16,49,s,17,t,700,"middle")
    label(a+39,49,["Match","Partial","Fail"][i],16)
box(286,105,192,578,"#E4EDF5",8)
label(32,151,"Generator",17,weight=700)
for i,lines in enumerate(list(columns.values())+[("Zero five-token","repeats")]):
    for j,word in enumerate(lines):
        label(1178 if i==8 else 334+i*96,132+21*j,word,14 if i==0 else 16,weight=700,anchor="middle")
for j,(m,name) in enumerate(names.items()):
    y=168+j*46
    label(31,y+25,f"{j+1:02}",15,"#52687C")
    label(67,y+25,name,17,weight=600)
    for i,col in enumerate(columns):
        b,t,s=colors[calls[m,col]]
        x=334+i*96
        box(x-42,y,84,37,b)
        label(x,y+25,s,18,t,700,"middle")
    label(1178,y+25,str(zeros[m])+" / 30",18,weight=600,anchor="middle")
label(31,715,"Read the first two columns together. Every row contains at least one failure there.",19,weight=700)
label(31,748,"The last column counts draws with zero repeated five-token types. The phrase rating also uses trigrams and four-grams.",17)
print("</svg>")
