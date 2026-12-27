"""Check published Stage 3 contrasts and December target records from saved loss columns only.
Usage: python3 check_neural.py STAGE3.zip FINAL_REVIEW_EVIDENCE.zip GROK_STEP1.zip
No network, model evaluation, resampling, new subsets or reconstruction of Grok losses.
"""
import csv
import gzip
import hashlib
import io
import json
import math
import sys
from collections import defaultdict
from statistics import fmean
from zipfile import ZipFile

if not __debug__ or len(sys.argv) != 4:
    raise SystemExit(__doc__)


def item(z, name):
    path, = (p for p in z.namelist() if p.endswith("/" + name))
    return z.read(path)


with ZipFile(sys.argv[2]) as z:
    original = json.loads(item(z, "neural_early_check/result.json"))
    verification = json.loads(item(z, "neural_early_check/id_verification.json"))
assert verification["reconstructed_Grok_IDs_match_all_official_eligible_ids"]
assert verification["ids_sha256"] == original["early"]["both_sheets"]["ids_sha256"]

seeds = (1729, 3253, 7817)
bio = {"early": {}, "whole": {}}
sheets = defaultdict(list)
loci = set()
n = known = 0
with ZipFile(sys.argv[1]) as z:
    saved = csv.DictReader(item(z, "evaluation/comparisons.csv").decode().splitlines())
    primary, = (r for r in saved if r["subset"] == "matched" and r["contrast"] == "neural_cross_gain")
    data = gzip.decompress(item(z, "evaluation/predictions.tsv.gz"))
for r in csv.DictReader(io.TextIOWrapper(io.BytesIO(data), encoding="utf8"), delimiter="\t"):
    n += 1
    if r["known"] != "1":
        continue
    known += 1
    if r["matched"] != "1":
        continue
    loci.add(r["locus_id"])
    sheet = r["sheet"]
    losses = tuple(float(r[f"{arm}_s{s}_bits"]) for arm in ("within", "cross") for s in seeds)
    sheets[sheet].append((fmean(losses[:3]), fmean(losses[3:]),
                         float(r["ngram_within_bits"]), float(r["ngram_cross_bits"])))
    if sheet in ("M-2", "M-5"):
        key = (r["locus_id"], int(r["run_index"]), int(r["unit_index"]))
        assert key not in bio["whole"]
        bio["whole"][key] = sheet, losses
        if r["previous_line"] == "1" and key[2] in (1, 2, 3):
            assert key[1] == 0
            bio["early"][key] = sheet, losses
assert (n, known, len(sheets), sum(map(len, sheets.values()))) == (70232, 70224, 15, 69380)
assert len(loci) == 1399
by_sheet = [tuple(map(fmean, zip(*rows))) for rows in sheets.values()]
assert all(x[0] < x[1] for x in by_sheet)
macro = tuple(map(fmean, zip(*by_sheet)))
micro = tuple(fmean(row[i] for group in sheets.values() for row in group) for i in range(4))
for losses, weight in [(macro, "equal_sheet"), (micro, "target_weighted")]:
    assert math.isclose(losses[0] - losses[1], float(primary["gain_bits_" + weight]), abs_tol=1e-12)
    print(weight, "within, cross, ngram within, ngram cross, delta", *losses, losses[1] - losses[0])

for name, rows in bio.items():
    for group in ("both_sheets", "M-2", "M-5"):
        expected = original[name]["both_sheets"] if group == "both_sheets" else original[name]["per_sheet"][group]
        ids = sorted(k for k, v in rows.items() if group in ("both_sheets", v[0]))
        raw = "".join(json.dumps(k, separators=(",", ":")) + "\n" for k in ids)
        assert hashlib.sha256(raw.encode()).hexdigest() == expected["ids_sha256"]
        assert len(ids) == expected["targets"] and len({k[0] for k in ids}) == expected["loci"]
        means = tuple(map(fmean, zip(*(rows[k][1] for k in ids))))
        within, cross = fmean(means[:3]), fmean(means[3:])
        for arm, value in (("within", within), ("cross", cross)):
            assert math.isclose(value, expected[arm + "_mean_bits"], abs_tol=1e-12, rel_tol=0)
        for j, seed in enumerate(seeds):
            assert math.isclose(means[j+3]-means[j], expected["seed_differences_bits"][str(seed)],
                                abs_tol=1e-12, rel_tol=0)
        print(name, group, len(ids), expected["loci"], within, cross, cross-within)

# Published Step 1 aggregate records only. No character-level Grok losses are inferred.
with ZipFile(sys.argv[3]) as z:
    assert hashlib.sha256(item(z, "src/step1.py")).hexdigest() == verification["Grok_step1_py_sha256"]
    report = json.loads(item(z, "results/eval_report.json"))
paired = report["paired_comparisons"]
grok = paired["continuity_vs_within_on_shared_69380"]
assert len(grok) == 3 and paired["exclusive_844_line_initial_continuity_only"]["n"] == 844
w, c = (fmean(t[k] for t in grok.values()) for k in ("mean_within", "mean_continuity"))
assert (round(w, 4), round(c, 4), round(c-w, 4)) == (1.7581, 1.7728, 0.0147)
print("Grok Step 1 matched aggregate", w, c, c-w)
