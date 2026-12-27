"""Reprint the five native r157 comparisons with their opportunity counts.

Use Python 3.10+ with assertions enabled. No windows or shared phrases are scored.
"""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

if len(sys.argv) != 4 or not __debug__:
    raise SystemExit("python3 check_transitions.py mix.json Step4A.jsonl Pack.txt")
mix, step, pack = map(Path, sys.argv[1:])
for path, digest in [
    (mix, "dea3fc1c3e38529077b8ac489de896d27a123ba14bbf15b898a1e468f2c6b31c"),
    (step, "1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b"),
    (pack, "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52"),
]:
    assert sha256(path.read_bytes()).hexdigest() == digest
saved = json.loads(mix.read_bytes())["architectural_transition_comparator"]
assert saved["n_pages"] == 3 and len(saved["results"]) == 5
wanted = set()


def indexes(text):
    first, last = map(int, text.removeprefix("lines ").split("-"))
    return range(first, last + 1)


for k, v in saved["results"].items():
    p = k.split("_")[0]
    for field in ("source", "target"):
        wanted.update((p, i) for i in indexes(v[field]))

rows = {}
with step.open(encoding="utf-8") as f:
    for line in f:
        row = json.loads(line)
        key = row["page_id"], row["line_index_on_page"]
        if key in wanted:
            assert key not in rows
            rows[key] = row
assert set(rows) == wanted

# The saved ZL annotations immediately precede their IVTFF loci here.
zl = pack.read_text(encoding="utf-8").split("BEGIN SOURCE: ZL3b-n.txt")[1].split("END SOURCE: ZL3b-n.txt")[0]
stars = set()
prev = ""
for line in zl.splitlines():
    m = re.match(r"^<([^.]+)\.(\d+),", line)
    if m and (m[1], int(m[2])) in wanted and "star" in prev.lower():
        stars.add((m[1], int(m[2])))
    prev = line


def sizes(page, ids):
    counts = [rows[page, i]["token_count"] for i in ids]
    return len(ids), sum(counts), sum(max(0, n-1) for n in counts)


print("window last_star source(lines,tokens,pairs) target(lines,tokens,pairs) saved_shared saved_rare")
for k, v in saved["results"].items():
    p = k.split("_")[0]
    a, b = indexes(v["source"]), indexes(v["target"])
    assert a.stop == b.start and rows[p, b.start]["paragraph_start"]
    starts = [i for i in a if (p, i) in stars]
    assert len(starts) == 10 and all((p, i) not in stars for i in b)
    print(k, starts[-1], sizes(p, a), sizes(p, b), v["shared_bigrams"], v["rare_shared_bigrams_le15"])
