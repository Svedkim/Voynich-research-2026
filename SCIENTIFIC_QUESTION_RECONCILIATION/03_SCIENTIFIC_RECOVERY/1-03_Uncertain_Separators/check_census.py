"""Retrospective readback from saved results only. Pass the original Roles ZIP.
Print CSV on stdout. No tokenization, window search or randomization.
"""
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile

if not __debug__:
    raise SystemExit("Run without -O")
src = Path(sys.argv[1])
assert sha256(src.read_bytes()).hexdigest() == "0a06a3467bec5c8800cbfc87a04f3fd9a3f40cc6235e16221f3d916e6ddd4b35"
with ZipFile(src) as z:
    def read(name):
        return json.loads(z.read("roleround_nov24/" + name + ".json"))
    zl = read("spacing/observed")
    it = read("spacing/it_sensitivity")
    null = read("spacing/null_results")
    offsets = read("spacing/independent_offset_check")
    verify = read("evidence/spacing_verification")

assert zl["discovery_sheets"] == ["M-1", "M-5"]
assert (zl["clear_atoms"], zl["off_sheet_atoms"], zl["null_exchangeable_positions"]) == (28455, 26076, 24341)
assert (it["clear_groups"], it["P0_rows"]) == (33381, 3884)
assert offsets["confirmed_all_eight_strata_for_both_populations"]
assert it["fixed_width_counts_checked_by_independent_gap_offset_algorithm"]
opp = offsets["opportunity"]
assert (opp["physical_anchor_pairs"], opp["distinct_fused_spellings"]) == (11963, 509)
assert null["n"] == 199 and null["seed"] == 752431
off = "off_discovery_sheets"
out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow("transcription population intact_groups split_groups layout join oriented_pairs legal_offsets hits saved_draws draws_with_hits max_draw_hits plus_one_upper_rank".split())
for edition, result in (("ZL3b", zl["data"]), ("IT2a", it["result"])):
    for pop in (off, "all"):
        for n in ("4", "3"):
            obj = result[pop][n]
            primary = edition == "ZL3b"
            coverage = obj["coverage" if primary else "eligible"]
            for layout in ("within", "turn"):
                pairs = coverage["distinct_cross_sheet_ordered_window_pairs"][layout]
                for join in ("flanked", "edge"):
                    key = layout + "/" + join
                    legal = coverage["legal_join_offset_comparisons"][key]
                    if primary:
                        hits = obj["matches"][key]["pairs"]
                        assert hits == verify[pop + "/" + n]["agreements"][key]
                    else:
                        hits = obj["pairs"].get(key, 0)  # IT stores only nonzero cells.
                    controls = [""] * 4
                    if primary and pop == off:
                        draws = null["counts_by_draw"][n][key]
                        test = null["test"][n][key]
                        assert len(draws) == 199 and test["observed"] == hits == 0
                        rank = (1 + sum(v >= hits for v in draws)) / 200
                        assert rank == test["p_upper_plus_one"] and max(draws) == test["maximum"]
                        if n == "4":
                            assert not any(draws)
                        controls = [len(draws), sum(v > 0 for v in draws), max(draws), rank]
                    out.writerow([edition, pop, n, int(n)+1, layout, join, pairs, legal, hits, *controls])
