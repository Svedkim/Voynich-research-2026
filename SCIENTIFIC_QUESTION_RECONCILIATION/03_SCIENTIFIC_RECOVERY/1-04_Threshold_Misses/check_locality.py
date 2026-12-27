"""Read only the original OPEN03-P1 ZIP. Reaggregate frozen scores, no resampling."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from hashlib import sha256
import io
import json
from math import isclose
from pathlib import Path
import sys
from zipfile import ZipFile

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("python check_locality.py voynich_OPEN03_P1_complete_bundle_v0.1.zip")

archive = Path(sys.argv[1])
assert sha256(archive.read_bytes()).hexdigest() == "2eb6ffe9c9d3ed111d29e96d6714fc0acffe45dcc1099cbfc36bad8b0f649754"
prefix = "voynich_OPEN03_P1_"
with ZipFile(archive) as z:
    def rows(key):
        raw = z.read(prefix + key + "_v0.1.csv")
        return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))

    results = json.loads(z.read(prefix + "execution_results_v0.1.1.json"))
    roster = {x["query_id"]: x for x in rows("candidate_roster")}
    samples = rows("occurrence_manifest")
    scores = {k: rows(k + "_pair_scores") for k in ("exact", "family")}

assert len(roster) == 178 and len(samples) == 1780
for column, n in (("page_id", 87), ("folio_id", 54), ("physical_bifolio", 33)):
    assert len({r[column] for r in roster.values()}) == n
for r in roster.values():
    assert set(r["query_line_set"].split("|")).isdisjoint(r["within_line_set"].split("|"))
for row in samples:
    assert all(len(set(row[s + "_oids"].split("|"))) == 20 for s in ("query", "within", "control"))

for kind, section in (("exact", "primary_exact_token"), ("family", "secondary_three_layer_profile")):
    for src in ("ZL", "RF"):
        result = results[section][src]
        counts = Counter()
        total = defaultdict(Fraction)
        reps = defaultdict(set)
        for row in scores[kind]:
            if row["source"] != src:
                continue
            query = row["query_id"]
            assert row["stratum_id"] == roster[query]["stratum_id"]
            w, c = float(row["within_score"]), float(row["control_score"])
            value = Fraction(row["outcome"])
            assert value == (1 if w > c else Fraction(1, 2) if w == c else 0)
            counts[value] += 1
            total[query] += value
            reps[query].add(row["replicate"])
        assert sum(counts.values()) == 890
        strata = defaultdict(list)
        for q, rec in roster.items():
            assert reps[q] == set("01234")
            strata[rec["stratum_id"]].append(total[q] / 5)
        averages = {k: sum(v) / len(v) for k, v in strata.items()}
        assert len(averages) == 4
        assert all(isclose(v, result["stratum_accuracy"][k], abs_tol=1e-14, rel_tol=0) for k, v in averages.items())
        macro = sum(averages.values()) / 4
        assert isclose(macro, result["macro_accuracy"], abs_tol=1e-14, rel_tol=0)
        print(src, kind, "wins/ties/losses", counts[1], counts[Fraction(1, 2)], counts[0])
        print("strata", {k: (len(strata[k]), str(v)) for k, v in averages.items()})
        print("macro", float(macro), "saved interval", result["bifolio_cluster_bootstrap_ci95"])
        if kind == "exact" and src == "ZL":
            print("shortfall", float(Fraction(58, 100) - macro))
        if kind == "family":
            n = sum(counts.values()) * 3 * 20
            print("mapped slots", round(results["family_mapping_coverage"][src] * n), "of", n)
print(results["formal_decision"])
