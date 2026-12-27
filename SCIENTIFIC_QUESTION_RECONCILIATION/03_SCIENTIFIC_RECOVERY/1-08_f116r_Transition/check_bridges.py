"""Retrospective f116r checks. No other pages are tokenized or searched.

python3 check_bridges.py concord.json diffusion.json specific.json Step4A.jsonl Pack.txt > bridges.csv
"""
from collections import defaultdict
from hashlib import sha256
import csv
import json
from pathlib import Path
import re
import sys

if len(sys.argv) != 6 or not __debug__:
    raise SystemExit(__doc__)


def source(path, digest):
    data = Path(path).read_bytes()
    assert sha256(data).hexdigest() == digest
    return data.decode("utf-8-sig")


c = json.loads(source(sys.argv[1], "06f1f3a7446db7f188c5cae8ac32549c3be076a047eb43c42cc953f06f6bd5c3"))
d = json.loads(source(sys.argv[2], "b10e413c4fa8086beebe5250baa66195db5e57042722a1fe4c51024935b9b3db"))
s = json.loads(source(sys.argv[3], "68963f717c8ca745c5c9b6e1c39ccc9ff2cebbf091b404677774dfbdcf5225b4"))
step = source(sys.argv[4], c["sources"]["step4a_sha256"])
pack = source(sys.argv[5], "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52")

rows = [json.loads(line) for line in step.splitlines() if line.startswith('{"page_id": "f116r"')]
assert [r["line_index_on_page"] for r in rows] == list(range(1, 51))
tokens = {i: r["tokens"] for i, r in enumerate(rows, 1)}
zl = pack.split("===== BEGIN SOURCE: ZL3b-n.txt =====")[1].split("===== END SOURCE: ZL3b-n.txt =====")[0]
page = zl.split("<f116r>")[1].split("<f116v>")[0].splitlines()
stars, starts = [], []
for j, row in enumerate(page):
    m = re.match(r"<f116r\.(\d+),", row)
    if m:
        if page[j-1].startswith("# Light star,"):
            stars.append(int(m[1]))
        if "<%>" in row:
            starts.append(int(m[1]))
assert stars == c["page_structure"]["star_entry_starts"]
assert starts == c["page_structure"]["paragraph_starts"] == [i for i, r in enumerate(rows, 1) if r["paragraph_start"]]
assert stars == [b["line_start"] for b in c["blocks"][:10]]
blocks = {}
for b in c["blocks"]:
    lines = range(b["line_start"], b["line_end"]+1)
    flat = [w for i in lines for w in tokens[i]]
    assert len(flat) == b["token_count"] and len(set(flat)) == b["unique_token_types"]
    assert (flat[0], flat[-1]) == (b["first_token"], b["last_token"])
    for i in lines:
        blocks[i] = b["block_id"]


def index(start, end, n):
    data = defaultdict(list)
    for i in range(start, end+1):
        for j in range(len(tokens[i])-n+1):
            data[" ".join(tokens[i][j:j+n])].append((i, j+1))
    return data


for n, totals, overlaps in [
    (1, [(319,190), (155,107), (45,42), (200,133)], [46,18,52]),
    (2, [(289,284), (140,138), (40,40), (180,177)], [8,0,8]),
    (3, [(259,259), (125,125), (35,35), (160,160)], [0,0,0]),
]:
    parts = [index(a,b,n) for a,b in [(1,30),(31,45),(46,50),(31,50)]]
    assert [(sum(map(len,p.values())),len(p)) for p in parts] == totals
    assert [len(parts[0].keys() & p.keys()) for p in parts[1:]] == overlaps
upper, lower = index(1,30,2), index(31,45,2)
shared = upper.keys() & lower.keys()
f = d["f116r_exact_diffusion"]
detail = {x["bigram"]: x for x in f["shared_exact_bigrams"]}
support = {x["bigram"]: x for x in s["bridge_specificity"]["self_bridge_support_across_candidate_registers"]}
assert shared == detail.keys() == support.keys()
assert {int(blocks[i][1:]) for k in shared for i,_ in upper[k]} == set(f["source_entries_contributing_at_least_one_exact_bridge_bigram"])
assert {i for k in shared for i,_ in lower[k]} == {32,35,36,39,40,41,42}
assert " ".join(tokens[35]) == f["clear_exact_recombination_example"]["tokens"]
assert tokens[48][3] == "dainchey"


def loci(items):
    return ";".join(f"f116r.{i}:{j}" for i,j in items)


writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["bigram","corpus_count","register_entries","register_count","register_positions",
                 "L1_count","L1_positions","other_corpus_positions","register_windows_of_115","register_pages"])
for r in c["upper_vs_lower"]["L1_shared_bigrams_with_upper"]:
    k = r["bigram"]
    x, y = detail[k], support[k]
    assert len(upper[k]) == r["upper_count"] and len(lower[k]) == r["lower_L1_count"]
    assert loci(upper[k]) == x["source_occurrences_f116r"]
    assert loci(lower[k]) == x["lower_occurrences_f116r_L1"]
    assert set(x["source_entries"].split(",")) == {blocks[i] for i,_ in upper[k]}
    other = x["other_global_locations"]
    assert len(upper[k])+len(lower[k])+len(other.split(";") if other else []) == r["corpus_count"] == x["global_count"] == y["global_count"]
    writer.writerow([k,r["corpus_count"],x["source_entries"],len(upper[k]),loci(upper[k]),
                     len(lower[k]),loci(lower[k]),other,y["candidate_windows_containing"],",".join(y["candidate_pages_containing"])])
