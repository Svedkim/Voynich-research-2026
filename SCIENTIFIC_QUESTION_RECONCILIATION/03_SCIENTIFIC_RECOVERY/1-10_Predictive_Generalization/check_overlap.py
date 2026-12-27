"""Verify the shared evaluation roster, using original tables only.
python3 check_overlap.py PREDICT.zip STAGE3.zip GROK_SECTION.md MASKED.zip
"""
import csv
import json
from collections import Counter
from pathlib import Path
import re
import sys
from zipfile import ZipFile


def table(archive, suffix):
    name, = [p for p in archive.namelist() if p.endswith(suffix)]
    return list(csv.DictReader(archive.read(name).decode("utf-8-sig").splitlines()))


if not __debug__ or len(sys.argv) != 5:
    raise SystemExit(__doc__)
with ZipFile(sys.argv[1]) as z:
    role = {r["physical_bifolio"]: r["partition"] for r in table(z, "manifests/physical_groups.csv")}
    bc = {r["physical_bifolio"]: int(r["events"]) for r in table(z, "results/physical_group_scores.csv")
          if r["representation"] == "primary"}
with ZipFile(sys.argv[2]) as z:
    neural = {r["sheet"]: int(r["known_targets"]) for r in table(z, "evaluation/per_sheet.csv")
              if r["subset"] == "matched"}
grok = {s: int(n.replace(",", "")) for s, n in re.findall(
    r"^\| ([A-Z]-\d+) \| [^|]+ \| ([0-9,]+) \|", Path(sys.argv[3]).read_text(encoding="utf8"), re.M)}
with ZipFile(sys.argv[4]) as z:
    stage2b = {r["physical_group"]: r["partition"] for r in table(z, "group_split.csv")}
    with z.open("distant/predictions.jsonl") as stream:
        masked = Counter(json.loads(line)["sheet"] for line in stream)
assert len(role) == 50 and len(stage2b) == 52
assert stage2b.keys() - role.keys() == {"K-1", "L-1"}
assert all(stage2b[s] == ("train" if r == "training" else r) for s,r in role.items())
assert stage2b["K-1"] == stage2b["L-1"] == "train"
assert {s for s,r in role.items() if r == "evaluation"} == bc.keys() == neural.keys() == masked.keys()
assert grok == neural and len(bc) == 15
assert tuple(sum(d.values()) for d in [bc,neural,masked]) == (72026,69380,2634)
print("Sheet,Normalized_ZL_events,Stage3_matched,Grok_shared,Whole_group_masks")
for s in sorted(bc):
    print(s,bc[s],neural[s],grok[s],masked[s],sep=",")
