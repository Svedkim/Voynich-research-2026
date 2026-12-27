"""Summarize saved r371 scores. No model, donor sampling or resampling.
Usage: python3 check_masked.py Voynich_Masked_Groups_Reproducibility.zip
"""
import json
import sys
from math import isclose
from statistics import fmean
from zipfile import ZipFile

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit(__doc__)

with ZipFile(sys.argv[1]) as z:
    rows = [json.loads(s) for s in z.read("distant/predictions.jsonl").splitlines()]
    summary = json.loads(z.read("distant/results.json"))
    coverage = json.loads(z.read("distant/context_support.json"))
    review = json.loads(z.read("review/distal_scores.json"))["sheet_contrasts"]


def same(x, y):
    assert isclose(x, y, abs_tol=1e-11, rel_tol=0), (x, y)


assert len(rows) == len({(r["locus"], r["index0"]) for r in rows}) == 2634
assert [len({r[key] for r in rows}) for key in ("sheet", "page", "locus")] == [15, 54, 732]
assert not {r["page"] for r in rows}.intersection(summary["excluded_pages"])
assert sum(1 - r["in_training"] for r in rows) == 390
assert (coverage["test"]["AB"], coverage["test"]["ABL"], coverage["dev"]["ABL"]) == (184, 1, 0)
assert [sum(r[k] for r in rows) for k in ("local_top1", "extended_top1",
        "local_top5", "extended_top5")] == [75, 79, 397, 377]
matched = [r for r in rows if "real_minus_wrong" in r]
assert len(matched) == 2630
for row in rows:
    same(row["local_bits"] - row["extended_bits"], row["bits_gain"])
    assert row["literal"] == (row["target"] in row["opening"])
for row in matched:
    same(row["bits_gain"] - row["wrong_opening_gain"], row["real_minus_wrong"])


def check(sample, record, field, reviewed=False):
    mean = fmean(r[field] for r in sample)
    assert len(sample) == record["n"]
    same(mean, record["pooled"])
    if reviewed:
        for observed, saved in zip([mean, *record["ci95"]], review[field]):
            same(observed, saved)
    print(field, len(sample), mean, "archived CI", record["ci95"])


for k in ("local_bits", "extended_bits", "bits_gain", "cond_only_gain", "delta_top1", "delta_top5"):
    check(rows, summary["all"][k], k, k in review)
by_sheet = [fmean(r["bits_gain"] for r in rows if r["sheet"] == s) for s in sorted({r["sheet"] for r in rows})]
same(fmean(by_sheet), summary["all"]["bits_gain"]["equal_sheet_mean"])
assert sum(g > 0 for g in by_sheet) == 9
print("Equal-sheet gain", fmean(by_sheet))
for k in ("bits_gain", "wrong_opening_gain", "real_minus_wrong"):
    check(matched, summary["matched"][k], k, k == "real_minus_wrong")
for literal, n in ((1, 71), (0, 2563)):
    subset = [r for r in rows if r["literal"] == literal]
    assert len(subset) == n
    check(subset, summary["literal"][str(literal)]["bits_gain"], "bits_gain")
