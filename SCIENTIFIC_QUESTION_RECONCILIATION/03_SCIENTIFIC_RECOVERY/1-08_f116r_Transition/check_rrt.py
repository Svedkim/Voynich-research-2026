"""Check saved RRT window counts and labels. No passage construction or scoring."""
from collections import Counter, defaultdict
from csv import DictReader
from hashlib import sha256
from io import StringIO
from json import loads
from math import isclose, log
from pathlib import Path
from sys import argv
from zipfile import ZipFile

if len(argv) != 4 or not __debug__:
    raise SystemExit("Run python3 check_rrt.py RRT1.zip RRT2.zip diffusion.json with assertions enabled.")
a, b, d = map(Path, argv[1:])
assert sha256(a.read_bytes()).hexdigest() == "36c9dd8a61b5325e4e4ec9bea97a93ee0aaee042ddee85ff5fed4b9ee8b99bc6"
assert sha256(b.read_bytes()).hexdigest() == "70d1a17e8464f134716717a8c1dae8a33bc978f6d91580d09aa7241df6f96f3f"
assert sha256(d.read_bytes()).hexdigest() == "b10e413c4fa8086beebe5250baa66195db5e57042722a1fe4c51024935b9b3db"


def read(z, fragment):
    name, = (name for name in z.namelist() if fragment in name)
    text = z.read(name).decode("utf-8-sig")
    return loads(text) if name.endswith(".json") else list(DictReader(StringIO(text)))


with ZipFile(a) as z:
    first, *controls = read(z, "f80r_primary_windows")
    report = read(z, "closeout")["f80r"]
    variants = read(z, "cross_transcription_exact_hit_check")
assert first["kind"] == "TARGET" and first["hit_tokens"] == "olky"
assert [int(x["start_locus_num"]) for x in controls] == list(range(28,38))
assert all(int(x["end_locus_num"]) - int(x["start_locus_num"]) == 16 for x in [first]+controls)
score = float(first["weighted_coverage"])
assert score == report["target_score"]["weighted_coverage"]
better = sum(float(x["weighted_coverage"]) > score for x in controls)
ties = sum(float(x["weighted_coverage"]) == score for x in controls)
assert (better, ties) == (4, 6)
assert better + 1 == report["rank_among_target_plus_controls"]
assert (len(controls) - better - ties/2)/len(controls) == report["matched_superiority_vs_controls"]
print("f80r controls above, tied", better, ties, "hits", {k:v["target_exact_hits"] for k,v in variants.items()})

with ZipFile(b) as z:
    strict = read(z, "ordinary_immediate")
    later = read(z, "generous_any_later")
    sources = read(z, "source_internal")
    stats = read(z, "closeout")
assert len(sources) == 92 and len(strict) == 22 and len(later) == 109
assert sum(int(x["source_repeated_bigram_types_across_entries"]) > 4 for x in sources) == 3
assert all(x in later for x in strict)
assert len({(x["page"], x["source_entry_start"]) for x in later}) == 22
assert len({x["page"] for x in strict}) == 9
cols = ["shared_exact_bigram_types_all", "rare_shared_bigram_types_le15", "source_entries_represented",
        "target_lines_hit", "multi_source_target_lines", "shared_token_types", "target_type_coverage", "rarity_weighted_overlap"]
for rows, key in [(strict, "strict_ordinary_continuation_comparison"), (later, "generous_any_later_block_comparison")]:
    s = stats[key]
    assert len(rows) == s["n"]
    limits = [s["max_" + k] for k in ["shared_exact_bigrams_all","rare_shared_bigrams_le15",*cols[2:]]]
    assert [max(float(x[k]) for x in rows) for k in cols] == limits
    print(key, "maxima", limits)
    print("positive rare, multi", [sum(int(x[k]) > 0 for x in rows) for k in cols[1:5:3]])
    nums = [int(x["target_bigrams_n"]) for x in rows]
    print("target bigram slots", min(nums), max(nums))

diff = loads(d.read_bytes())
ref = stats["f116r_reference"]
assert isclose(diff["comparison"]["f116r_exact_metrics"]["rarity_bi"] * log(2), ref["rarity_weighted_overlap"])
links = defaultdict(dict)
for bridge in diff["f116r_exact_diffusion"]["shared_exact_bigrams"]:
    for loc in bridge["lower_occurrences_f116r_L1"].split(";"):
        links[loc.split(":")[0]][bridge["bigram"]] = bridge["source_entries"]
multi = {k:v for k,v in links.items() if len(set(",".join(v.values()).split(","))) > 1}
assert len(links) == ref["target_lines_hit"] and len(multi) == ref["multi_source_target_lines"]
print("f116r lines linked to multiple entries", multi)
