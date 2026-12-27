"""Re-tabulate only the historical D/P strings in the Part 12/13 survey.
Python 3.10+. Use Survey.json as the sole argument. Writes CSV to stdout.
"""
import csv
import hashlib
import json
from pathlib import Path
import sys

if len(sys.argv) != 2 or not __debug__:
    raise SystemExit("Run python3 check_order.py Survey.json with assertions enabled")
raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == "4e24968e291efc97080a55bc4d73e79eff62b9758247c5f2976a3e7f0028a3f9"
audits = {v["part_number"]: v["embedded_source_record"]
          for v in json.loads(raw)["source_part_audits"] if v["part_number"] in (12, 13)}
# Verify the embedded records against the original digests. The source
# saved a final newline on Part 13 only. No standalone files are required.
for item in json.loads(raw)["source_part_audits"][-2:]:
    n = item["part_number"]
    encoded = json.dumps(audits[n], indent=2, ensure_ascii=False)
    assert hashlib.sha256((encoded + ("\n" if n == 13 else "")).encode()).hexdigest() == item["source_sha256"]
p12 = next(f for f in audits[12]["ranked_findings"] if f["id"] == "P12-F01")
q = p12["quantification"]
p13 = audits[13]["star_marker_inventory"]
rule = next(f for f in audits[12]["new_candidates_for_part13"] if f["id"] == "P12-01")
assert "at least ten consecutive" in rule["exact_rule"]
sources = rule["source"].split("/")
assert sources == p12["scope"].split(", ")
assert len(sources) == q["perfect_alternation_pages"] == 7
rows = []


def fixed(part, page, seq):
    # Every D or P in these strings is a singleton label. Refuse new symbols.
    assert set(seq) <= {"D", "P"}
    breaks = [i for i in range(1, len(seq)) if seq[i-1] == seq[i]]
    edges = [0, *breaks, len(seq)]
    lengths = [b-a for a, b in zip(edges, edges[1:]) if b > a]
    qualifying = [v for v in lengths if v >= 10]
    pairs = max(0, len(seq)-1)
    return dict(part=part, page=page, status="saved" if seq else "no_markers",
                reported_qualifying="yes" if qualifying else ("no" if seq else "outside"),
                sequence=seq, symbols=len(seq), within_side_pairs=pairs,
                alternations=pairs-len(breaks), repeat_second_ordinal=" ".join(str(i+1) for i in breaks),
                segment_lengths=" ".join(map(str, lengths)), longest=max(lengths, default=0),
                qualifying_runs=len(qualifying), qualifying_markers=sum(qualifying))


# Use only the labels actually saved. Side-level qualification is distinct
# from having the underlying ordered sequence.
for item in sorted(audits[12]["image_inventory"], key=lambda r:r["canonical_sequence_in_part"]):
    if item["object_class"] != "single_folio_view":
        continue
    page = item["normalized_reference"]
    if page == "f105r":
        v = fixed(12, page, q["near_exact_f105r_sequence"])
        assert v["longest"] == q["near_exact_f105r_longest_run"] == 9
        rows.append(v)
    else:
        rows.append(dict(part=12, page=page, status="sequence_unavailable",
                         reported_qualifying="yes" if page in sources else "not_listed"))
assert len(rows) == 12
assert [r["page"] for r in rows if r["reported_qualifying"] == "yes"] == sources

later = []
for item in p13["page_sequences"]:
    v = fixed(13, item["page"], item["sequence"])
    assert v["symbols"] == item["markers"]
    assert v["longest"] == item["longest_alternating_run"]
    assert list(map(int, v["repeat_second_ordinal"].split())) == item["violations_at_marker"]
    assert (v["longest"] == v["symbols"] > 0) == item["full_alternation"]
    later.append(v)
rows.extend(later)
assert [v["page"] for v in later if v["qualifying_runs"]] == p13["exact_qualifying_pages"]
assert sum(v["symbols"] for v in later) == p13["total_markers"] == 153
assert sum(v["qualifying_markers"] for v in later) == p13["exact_qualifying_marker_count"] == 140
assert sum(v["qualifying_runs"] for v in later) == p13["exact_qualifying_page_count"] == 10
assert sum(v["within_side_pairs"] for v in later) == 142
assert sum(v["alternations"] for v in later) == 141
assert sum(len(v["segment_lengths"].split()) for v in later) == 12
seqs = [v["sequence"] for v in later if v["symbols"]]
assert len(seqs) == 11
assert sum(x[-1] != y[0] for x, y in zip(seqs, seqs[1:])) == 5
assert p13["part12_plus_part13"] == dict(
    qualifying_markers=q["perfect_alternation_markers"]+p13["exact_qualifying_marker_count"],
    qualifying_page_sides=len(sources)+len(p13["exact_qualifying_pages"]),
    total_markers=q["all_recipe_star_markers_part12"]+p13["total_markers"])

writer = csv.DictWriter(sys.stdout, fieldnames=list(later[0]), lineterminator="\n")
writer.writeheader()
writer.writerows(rows)
