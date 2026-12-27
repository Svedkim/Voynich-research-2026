"""Verify saved field-level reliability. No images, page keys or sequence data.
Usage: python3 check_reliability.py DP1.zip DP2.json D4.csv E4.csv > check.csv
"""
from collections import Counter
from csv import DictReader, writer
from hashlib import sha256
from io import StringIO
from json import loads
from math import sqrt
from pathlib import Path
from statistics import NormalDist
import sys
from zipfile import ZipFile


def csv_rows(b):
    return list(DictReader(StringIO(b.decode("utf-8-sig"))))


def check(table, saved, left, right):
    n = sum(table.values())
    assert n == saved["total_n"] == sum(left.values()) == sum(right.values())
    assert Counter({a: sum(cnt for (i, _), cnt in table.items() if i == a)
                    for a, _ in table}) == left
    assert Counter({b: sum(cnt for (_, j), cnt in table.items() if j == b)
                    for _, b in table}) == right
    agree = sum(cnt for (i, j), cnt in table.items() if i == j)
    assert agree == saved["exact_agreement_n"]
    p = agree / n
    chance = sum(left[i] * right[i] for i in left) / n**2
    assert abs(p - saved["exact_agreement_fraction"]) < 1e-12
    assert abs((p - chance) / (1 - chance) - saved["cohen_kappa"]) < 1e-12
    z = NormalDist().inv_cdf(0.975)
    for sign, target in zip((-1, 1), saved["wilson_ci95"]):
        t = (p + z*z/(2*n) + sign*z*sqrt(p*(1-p)/n + z*z/(4*n*n))) / (1 + z*z/n)
        assert abs(t - target) < 1e-12


def unroll(matrix):
    return Counter({(a, b): n for a, row in matrix.items() for b, n in row.items()})


def recover(dp1, result, d4, e4):
    with ZipFile(dp1) as z:
        for line in z.read('voynich_DP1_v0.1.3_hashes.sha256').decode().splitlines():
            expected, member = line.split(maxsplit=1)
            assert sha256(z.read(member)).hexdigest() == expected
        a = loads(z.read("voynich_DP1_B3_C3_agreement_results_v0.1.3.json"))
        paired = csv_rows(z.read("voynich_DP1_B3_C3_mapped_comparison_v0.1.3.csv"))
        assert len({r["image_region_sha256"] for r in paired}) == len(paired) == 322
        reviews = {}
        for tag in ("B3", "C3"):
            rows = csv_rows(z.read(a["inputs"][tag + "_csv"]["filename"]))
            reviews[tag] = {r["review_id"]: r for r in rows}
            assert len(rows) == len(reviews[tag]) == 322
            assert set(reviews[tag]) == {r[tag + "_review_id"] for r in paired}

    for field, saved in a["agreement_by_field"].items():
        for tag in ("B3", "C3"):
            assert all(r[field + "_" + tag] == reviews[tag][r[tag + "_review_id"]][field]
                       for r in paired)
        table = Counter((r[field + "_B3"], r[field + "_C3"]) for r in paired)
        check(table, saved, *(Counter(r[field] for r in reviews[t].values()) for t in ("B3","C3")))
        if field + "_confusion" in a:
            assert table == unroll(a[field + "_confusion"])
        yield "DP1", field, saved

    # D4 and E4 were independently randomized. Never zip their rows by index.
    b = loads(result.read_bytes())
    returns = [csv_rows(f.read_bytes()) for f in (d4, e4)]
    for rows in returns:
        assert len(rows) == len({r["review_id"] for r in rows}) == 30
    for field, saved in b["agreement_by_field"].items():
        margins = [Counter(r[field] for r in rows) for rows in returns]
        for tag, counts in zip(("D4", "E4"), margins):
            assert counts == b["reviewer_counts"][tag][field] == saved[tag + "_counts"]
        check(unroll(saved["confusion"]), saved, *margins)
        yield "DP2-M1", field, saved


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 5:
        raise SystemExit(__doc__)
    output = writer(sys.stdout, lineterminator="\n")
    output.writerow(["study", "field", "agree", "total", "fraction", "wilson95_low",
                     "wilson95_high", "cohen_kappa"])
    for study, key, v in recover(*map(Path, sys.argv[1:])):
        output.writerow([study, key, v["exact_agreement_n"], v["total_n"],
                         v["exact_agreement_fraction"], *v["wilson_ci95"], v["cohen_kappa"]])
