"""Verify NOV26-R117 using saved Step 4C rows. Python 3.10+, standard library.
Use the November 19 reproduction ZIP. No edit scoring, matching or resampling.
"""
from csv import DictReader
from hashlib import sha256
from io import BytesIO, TextIOWrapper
from json import loads
from math import isclose
from statistics import mean
from sys import argv
from zipfile import ZipFile


def check(path):
    stem = "voynich_step4c_reproduction_v0.8r1"
    with ZipFile(path) as outer:
        raw = outer.read(f"audit/native/{stem}.zip")
        audit = loads(outer.read("audit/package/grammar_local/local-results.json"))
        summary = outer.read("audit/native/step4c_summary_v0.8r1.json")
    assert sha256(raw).hexdigest() == "30b0811abc83c282bb03fa281a90725130f20d245ef7f166c43fc265108a57be"
    with ZipFile(BytesIO(raw)) as native:
        base = stem + "/outputs/step4c_"
        assert native.read(base + "summary_v0.8r1.json") == summary
        result = loads(summary)
        adjacent = {"True": [], "False": []}
        with native.open(base + "line_pair_metrics_v0.8r1.csv") as f:
            for n, row in enumerate(DictReader(TextIOWrapper(f, encoding="utf-8-sig")), 1):
                if int(row["line_gap"]) == 1:
                    adjacent[row["same_paragraph"]].append(float(row["edit1_carryover_rate"]))
        with native.open(base + "matched_target_deltas_v0.8r1.csv") as f:
            targets = list(DictReader(TextIOWrapper(f, encoding="utf-8-sig")))
    assert n == result["method"]["directed_same_page_line_pairs"] == audit["pairs"] == 56603
    m = audit["matched"]
    assert len(targets) == len({r["target_locus_id"] for r in targets}) == m["targets"] == 3254
    assert len({r["page_id"] for r in targets}) == m["eligible_pages"] == 203
    assert sum(int(r["control_count"]) for r in targets) == m["pair_mean_reuses_all_matched_controls"] == 25129
    print("directed pairs", n, "matched targets", len(targets), "control uses", m["pair_mean_reuses_all_matched_controls"])
    for key, where in (("True", "within"), ("False", "across")):
        vals = adjacent[key]
        a = audit["adjacent_paragraph_comparison"][where]
        b = result["paragraph_boundary"][where + "_paragraph_adjacent"]
        assert len(vals) == a["pairs"] == b["pairs"]
        assert isclose(mean(vals), a["D1"], abs_tol=1e-12, rel_tol=0)
        assert isclose(mean(vals), b["edit1_carryover_rate"], abs_tol=1e-12, rel_tol=0)
        print(where, len(vals), mean(vals))
    print("metric, targets, previous, mean older, difference")
    for metric in ("exact_carryover_rate", "modified_edit1_rate", "edit1_carryover_rate",
                   "fuzzy_lcs1_rate", "slot_family_rate"):
        eligible = [r for r in targets if r["delta_" + metric]]
        prev, older, delta = [mean(float(r[p + metric]) for r in eligible)
                              for p in ("previous_", "control_mean_", "delta_")]
        assert abs(prev - older - delta) < 1e-12
        assert abs(delta - result["paired_length_matched_delta"][metric]) < 1e-12
        assert abs(delta - audit["native_other_matched_metrics_reconstructed_from_per_target_rows"]["delta_" + metric]) < 1e-12
        print(metric, len(eligible), prev, older, delta)
    for policy, rec in result["robustness"].items():
        print(policy, rec["lines"], rec["tokens"], rec["matched_targets"], rec["paired_delta"]["edit1_carryover_rate"])
    for block, rec in audit["intervals"].items():
        print(block, rec["group_count"], rec["percentiles"])


if __name__ == "__main__":
    if not __debug__ or len(argv) != 2:
        raise SystemExit("Run python3 check_november.py NOV.zip with assertions enabled")
    check(argv[1])
