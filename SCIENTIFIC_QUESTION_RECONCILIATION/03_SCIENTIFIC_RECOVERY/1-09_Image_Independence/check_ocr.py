"""Read published counters and ring flags. Recheck one named agreement score.
No OCR, alignment, image access, row selection by score or new census.
Run python3 check_ocr.py DIRECTORY with the pinned atlas files in repository layout.
"""
from collections import Counter
import json
from pathlib import Path
import sys

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit(__doc__)
root = Path(sys.argv[1]) / "data"


def get(filename):
    return json.loads((root / filename).read_text(encoding="utf-8"))


def edit(a, b):
    v = list(range(len(b) + 1))
    for j, c in enumerate(a, 1):
        w = [j]
        for k, d in enumerate(b, 1):
            w.append(min(w[-1] + 1, v[k] + 1, v[k - 1] + (c != d)))
        v = w
    return v[-1]


pages = get("index.json")
counts = sum((Counter(p["rows_by_status"]) for p in pages), Counter())
assert len(pages) == 227 and sum(p["rows"] for p in pages) == 6003
assert counts == dict(agree=5507, partial=289, weak=103, no_zl=104)
ring_pages = [p for p in pages if p["rings"]]
assert len(ring_pages) == 21
rings = []
for p in ring_pages:
    items = get(f'rows/{p["image"]}.json')["rows"]
    selected = [item for item in items if item["geom"] == "ring"]
    assert len(selected) == p["rings"]
    rings.extend(selected)
assert len(rings) == 89 and all(r["dir_source"] == "manual" for r in rings)
ring_counts = Counter(r["status"] for r in rings)
assert ring_counts == dict(agree=40, partial=32, weak=16, no_zl=1)
for label, cnt in [("All", counts), ("Rings", ring_counts)]:
    print(label, cnt, cnt["agree"] / sum(cnt.values()))
r, = [r for r in rings if r["id"] == "114_0_f57v:R11"]
p, = r["pieces"]
assert p["loci"] == ["f57v.3"] and p["w"] == [[4, 67]] and p["tier"] == "silver"
assert p["how"] == ["partition"] and p["id"] == "114_0_f57v:L17"
x, y = p["reading"], p["words"].replace(" ", "")
d = edit(x, y)
assert (len(x), len(y), d) == (81, 68, 56)
sim = 1 - d / max(len(x), len(y))
assert round(sim, 3) == p["agree"] == r["agree"] == 0.309
print("R11 OCR length, ZL length, distance, similarity", len(x), len(y), d, sim)
jar, = [r for r in get("rows/182_0_f102v1.json")["rows"] if r["id"] == "182_0_f102v1:R18"]
j, = jar["pieces"]
assert (j["words"], j["reading"], j["tier"], j["agree"]) == ("d?indy", "o", "gold", 0.0)
obj, = [x for x in get("marks/182_0_f102v1.json")["objects"] if x.get("id") == "182_0_f102v1#fable4"]
assert "daraiindy" in obj["text"] and obj["status"] == "AI find, not reviewed"
print(j["id"], j["words"], j["reading"], j["agree"], obj["status"], obj["bbox"])
for row_no,locus in [(5,2),(4,3),(22,21)]:
    row, = [v for v in get("rows/182_0_f102v1.json")["rows"] if v["id"].endswith(f":R{row_no}")]
    piece, = row["pieces"]
    assert piece["loci"] == [f"f102v1.{locus}"] and "okeody" in piece["reading"]
    assert piece["words"].split()[2 if locus==21 else 0]=="okeody"
