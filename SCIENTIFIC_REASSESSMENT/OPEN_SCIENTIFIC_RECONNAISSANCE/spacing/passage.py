"""Replay the exploration in passage.md with Python 3.10+.

python passage.py LINES.jsonl PACK.txt [folder_of_Yale_TIFFs]
The optional image check requires Pillow. No data are changed.
"""
import itertools
import json
import re
import sys
from pathlib import Path

# Input identity and narrow scope. No marker, pilot, graphic or prediction records.
lines, pack = map(Path, sys.argv[1:3])
def key(r):
    return r["locus_id"].split(",")[0]
meta = {key(r): r for r in map(json.loads, lines.open(encoding="utf-8-sig"))
        if r["locus_type"] == "P0" and r["illustration_code"] != "S"}
words = {k: r["tokens"] for k, r in meta.items()}
texts = {k: "".join(w) for k, w in words.items()}
assert len(meta) == 2726
focus = ["f78r.12", "f79v.8", "f81r.11", "f81r.12", "f81v.2", "f81v.3", "f81v.4",
         "f20v.7", "f20v.9", "f20v.10", "f75v.41", "f101v.19"]
near = {k for k, r in meta.items() if r["physical_bifolio"] in {"M-4", "M-5"}}
def follows(k, l):
    a, b = meta[k], meta[l]
    return (a["page_id"] == b["page_id"] and not a["paragraph_end"]
            and not b["paragraph_start"]
            and int(l.split(".")[1]) == int(k.split(".")[1]) + 1)
turns = [(k, l) for k, l in itertools.pairwise(meta) if follows(k, l)]

def nested(x, y):
    """Can y lose at most two contiguous stretches to give x?
    Keep a common prefix and suffix. Either may be empty. Extending each
    greedily can only shorten the middle required inside remaining y.
    """
    if len(x) > len(y):
        return False
    a = 0
    while a < len(x) and x[a] == y[a]:
        a += 1
    b = 0
    while b < len(x) - a and x[-b-1] == y[-b-1]:
        b += 1
    return x[a:len(x)-b] in y[a:len(y)-b]

def ranking():
    pairs = hits = 0
    top = []
    for k, x in texts.items():
        for l, y in texts.items():
            if k == l or len(x) > len(y):
                continue
            pairs += 1
            if nested(x, y):
                n = len(x)
            elif nested(x[:-1], y):
                n = len(x)-1
            else:
                continue
            if n >= 18:
                top.append((n, k, l))
            if n >= 27:
                hits += 1
    print("Length-compatible directed comparisons, >=27 and all >=18", pairs, hits, sorted(top, reverse=True))

def orders(k, whole):
    w = words[k]
    if whole:
        w = w[:1] + ["tedyol", "sheedy", "qokeey"] + w[-1:] if k == "f81r.12" else w
    return [w[0] + "".join(z) + w[-1] for z in itertools.permutations(w[1:-1])]

def inventory(w):
    types = {x for row in w.values() for x in row}
    pairs = {p for row in w.values() for p in itertools.pairwise(row)}
    return sorted((a, b) for a, b in pairs if min(len(a), len(b)) >= 2 and a < b
                  and (b, a) in pairs and a+b in types and b+a in types)

def tandems(w):
    return [(k,i+1,a,b,c) for k,v in w.items()
            for i,(a,b,c) in enumerate(zip(v,v[1:],v[2:]))
            if (a+b == c or a == b+c) and all(re.fullmatch("[a-z]+",x) for x in (a,b,c))]

def report(name, w):
    local = {k: v for k, v in w.items() if k in near}
    local_sets = inventory(local)
    eligible = [(k,l) for k,l in turns if k in w and l in w]
    found = []
    for k, l in eligible:
        for i, x in enumerate(w[k]):
            for a, b in itertools.pairwise(w[l]):
                if a != b and min(len(a), len(b)) >= 2 and x == b+a:
                    found.append((k, l, i == len(w[k])-1, b, a))
    print(name, "rows", len(w), len(local), "four forms", len(inventory(w)), local_sets,
          "turns", len(eligible), "reversals", len(found), "final", [f for f in found if f[2]])
    if name == "Step4a":
        print("Three consecutive groups", tandems(w))
        print("All four-form sets", inventory(w))
        print("All reversals", found)
        for s in ("ol.tedy","oltedy","tedy.ol","tedyol"):
            print(s, [k for k, row in w.items() if "."+s+"." in "."+".".join(row)+"."])

# Denominator without requiring three groups. Match any two adjacent stretches
# of whole groups with identical undotted strings. Overlaps count separately.
copies = []
for k, row in words.items():
    for a,b,c in itertools.combinations(range(len(row)+1),3):
        left, right = row[a:b], row[b:c]
        if "".join(left) == "".join(right):
            copies.append((k,left,right))
print("All repeat windows, both one group, same split, changed split", len(copies),
      sum(len(l)==len(r)==1 for _,l,r in copies),
      sum(l==r and len(l)>1 for _,l,r in copies), sum(l!=r for _,l,r in copies))
ranking()
for retain_join in (False, True):
    small, large = [orders(k, retain_join) for k in ("f81r.12","f79v.8")]
    print("Fixed edges, keep tedy.ol together?", retain_join,
          sum(nested(x[:-1],y) for x in small for y in large), "/", len(small)*len(large))
report("Step4a", words)

# Restrict each native comparison to supplied rows on matching locators.
# Reject nonliteral rows in full rather than erasing marks across a target.
data = {}
for i, s in enumerate(pack.read_text(encoding="utf-8-sig").splitlines(), 1):
    if s.startswith("===== BEGIN SOURCE:"):
        source = s.split()[3]
        data[source] = {}
    m = re.match(r"^<([^,]+),.P0>\s+(.*)", s)
    if m and m[1] in meta:
        k, raw = m.groups()
        data[source][k] = raw.replace("<%>", "").replace("<$>", "")
        if k in focus:
            print(source, i, k, raw)
for source in ("ZL3b-n.txt", "RF1b-er.txt", "IT2a-n.txt"):
    for rule, sep in [("reject", ","), ("join", ""), ("split", ".")]:
        t = {k: s.replace(",",sep) for k,s in data[source].items()}
        w = {k: s.split(".") for k,s in t.items() if re.fullmatch(r"[a-z]+(?:\.[a-z]+)*",s)}
        report(source+" "+rule, w)
        # Also require only a literal three-group run, preserving any unrelated marks elsewhere.
        print("Literal local triples", tandems({k:s.split(".") for k,s in t.items()}))

# Manual endpoint boxes, half-open x0,y0,x1,y1. Each pair isolates opposite
# stroke edges. Compare centre distances among dark pixels across the two boxes.
if len(sys.argv) > 3:
    from PIL import Image
    windows = {
        "f78r.12": (1006214, ((1244,1050,1270,1082),(1291,1047,1322,1076)),
                               ((1324,1043,1356,1076),(1361,1029,1397,1068))),
        "f79v.8":  (1006217, ((1703,783,1731,816),(1732,781,1759,805)),
                               ((1760,770,1789,808),(1805,766,1832,805))),
        "f81r.11": (1006220, ((1171,1395,1199,1425),(1231,1395,1268,1422)),
                               ((1271,1386,1300,1417),(1290,1362,1329,1386))),
        "f81r.12": (1006220, ((789,1448,823,1484),(844,1444,876,1473)),
                               ((883,1438,915,1473),(931,1447,962,1471)))}
    windows.update({
        "f81v.2": (1006221, ((1722,470,1753,506),(1770,449,1796,501)),
                               ((1867,469,1898,499),(1948,468,1979,500)),
                               ((1987,458,2019,497),(2021,440,2038,497))),
        "f81v.3": (1006221, ((2348,505,2378,537),(2398,507,2434,536)),
                               ((2435,501,2464,537),(2465,493,2500,534))),
        "f81v.4": (1006221, ((1612,599,1649,637),(1664,600,1699,631)),
                               ((1701,595,1730,634),(1740,573,1762,626))),
        "f20v.7": (1006113, ((914,1135,944,1162),(945,1133,974,1164)),
                               ((1147,1135,1178,1172),(1190,1140,1222,1174))),
        "f20v.9–10": (1006113, ((1278,1280,1310,1309),(1326,1285,1350,1313)),
                               ((1179,1346,1210,1370),(1211,1346,1234,1370))),
        "f75v.41": (1006209, ((1343,2143,1379,2176),(1383,2151,1411,2177)),
                               ((1556,2153,1588,2193),(1603,2165,1633,2197))),
        "f101v.19": (1006251, ((1058,2385,1098,2439),(1144,2394,1186,2433)),
                               ((1330,2396,1364,2433),(1365,2394,1396,2432)))})
    def gap(im, boxes, threshold):
        def points(x,y,r,b):
            return [(i,j) for i in range(x,r) for j in range(y,b) if im[i,j] < threshold]
        left, right = (points(*box) for box in boxes)
        return round(min((x-u)**2+(y-v)**2 for x,y in left for u,v in right)**0.5,1)
    for k,(oid, *edges) in windows.items():
        files = list(Path(sys.argv[3]).glob("*"+str(oid)+".tif"))
        if not files:
            print("No TIFF",oid)
            continue
        file, = files
        with Image.open(file) as tif:
            pixels = tif.convert("L").load()
            for t in (120,125,135):
                print(k, oid, t, *(gap(pixels,edge,t) for edge in edges))
