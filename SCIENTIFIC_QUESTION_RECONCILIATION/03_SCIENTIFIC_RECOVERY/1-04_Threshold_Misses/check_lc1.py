"""Read LC1's saved summaries and check the registered contrasts using Python 3.
Arguments are the original LC1 ZIP and Step 4A v0.6 line records JSONL.
The only added comparison is the requested r141 tabulation on the existing H4 risk set.
No model, resampling, new matching rule or subgroup selection.
"""
from collections import defaultdict
from csv import DictReader
from hashlib import sha256
from json import loads
from math import isclose
from pathlib import Path
from statistics import mean
from sys import argv
from zipfile import ZipFile

if not __debug__ or len(argv) != 3:
    raise SystemExit("Run without -O: python check_lc1.py LC1.zip line_records.jsonl")
archive, step4a = map(Path, argv[1:])
assert sha256(archive.read_bytes()).hexdigest() == "061736b7105d8aafba89bc381a22c201a4b738169547dda487a87b178b79cb17"
records = step4a.read_bytes()
assert sha256(records).hexdigest() == "1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b"
with ZipFile(archive) as bundle:
    def read(name):
        return bundle.read("voynich_LC1_" + name + "_v0.1.json")
    def table(name):
        return list(DictReader(bundle.read("voynich_LC1_" + name + "_v0.1.csv").decode().splitlines()))
    result = loads(read("line_completion_results"))
    sparse = loads(read("post_result_diagnostics"))["sparse_exact_repeat_length_bins"]
    rf = loads(read("RF_cross_source_replication_results"))
    h4 = table("line_length_overlap_events")
    deep = table("deep_progression_lines")
    assert len(deep) == result["H2_deep_interior_progression"]["lines"]
    deep_delta = mean(float(d["last_deep_score"]) - float(d["first_deep_score"]) for d in deep)
    assert isclose(deep_delta, result["H2_deep_interior_progression"]["paired_difference"], abs_tol=1e-12)
    print("ZL progression", len(deep), deep_delta)
    for pos in ["antepenultimate", "penultimate", "final"]:
        rows = table(pos + "_matched_cells")
        ref = result["matched_position_results"][pos]
        nt = sum(int(d["target_count"]) for d in rows)
        nc = sum(int(d["control_count"]) for d in rows)
        assert (nt, nc, len(rows)) == (ref["targets"], ref["controls"], ref["cells"])
        estimate = sum(int(d["target_count"]) * (float(d["target_mean"]) - float(d["control_mean"])) for d in rows) / nt
        assert isclose(estimate, ref["difference"], abs_tol=1e-12)
        print("ZL", pos, nt, nc, len(rows), estimate, ref["ci95"])
    for key in ("ZL_literal_only", "RF_literal_only"):
        print(key, rf[key]["deep_progression"], rf[key]["matched"])

lines = [loads(row) for row in records.splitlines() if row.strip()]
by_id = {r["locus_id"]: r for r in lines}
by_page = defaultdict(list)
for row in lines:
    by_page[row["page_id"]].append(row)
# Restricted to the original archived H4 events. Recreate the archived candidate
# pool verbatim, validate the membership endpoint, then use only the last token.
by_length = defaultdict(list)
for event in h4:
    prev, nxt = (by_id[event[k]] for k in ("previous_locus", "next_locus"))
    assert prev["page_id"] == nxt["page_id"] == event["page_id"]
    assert prev["paragraph_index"] == nxt["paragraph_index"]
    assert prev["line_in_paragraph"] + 1 == nxt["line_in_paragraph"]
    assert prev["token_count"] == int(event["previous_line_length"])
    openings = [x["first_token"] for x in by_page[event["page_id"]]
                if x["locus_id"] != nxt["locus_id"] and not x["paragraph_start"]
                and x["locus_type"] == nxt["locus_type"]]
    assert len(openings) == int(event["candidate_openings"]) >= 3
    first, last = nxt["first_token"], prev["last_token"]
    tokens = set(prev["tokens"])
    assert (first in tokens) == float(event["actual_overlap"])
    assert isclose(mean(c in tokens for c in openings), float(event["page_local_expected_overlap"]), abs_tol=1e-12)
    by_length[event["length_bin"]].append((first == last, mean(c == last for c in openings),
                                          first in tokens, float(event["page_local_expected_overlap"])))
ref = result["H4_line_length_overlap_exploratory"]
assert len(h4) == ref["boundaries"] == 3229
print("length, all exact/all n, eligible exact/eligible n, expected exact count, expected exact rate, whole-line hits, expected whole-line rate")
for k, rows in by_length.items():
    exact, expected, overlap, expected_overlap = zip(*rows)
    b = ref["length_bins"][k]
    assert len(rows) == b["boundaries"]
    assert isclose(mean(overlap), b["actual_overlap_rate"])
    assert isclose(mean(expected_overlap), b["expected_overlap_rate"])
    print(k, sparse[k]["cross_exact_repeats"], sparse[k]["cross_boundaries"],
          sum(exact), len(rows), sum(expected), mean(expected), sum(overlap), mean(expected_overlap))
print("Total eligible", [sum(x) for x in zip(*(row for rows in by_length.values() for row in rows))])
print("Original H4 slope and interval", ref["residual_slope_per_token"], ref["slope_ci95"])
