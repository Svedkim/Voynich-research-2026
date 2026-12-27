"""Check recorded MU1 and GM1 effects. Usage: python3 check_mu_gm.py MU.zip GM.zip

Read archived data only. No scoring, matching, bootstrap or hypothesis testing.
"""
import csv
from hashlib import sha256
from io import StringIO
import json
from math import fsum
from pathlib import Path
import sys
from zipfile import ZipFile


def extract(path, expected, stem, score_file):
    assert sha256(Path(path).read_bytes()).hexdigest() == expected
    with ZipFile(path) as archive:
        manifest, = [s for s in archive.namelist() if s.endswith(".sha256")]
        for line in archive.read(manifest).decode().splitlines():
            digest, name = line.split(maxsplit=1)
            assert sha256(archive.read(name)).hexdigest() == digest, name
        result = json.loads(archive.read(stem + ".json"))
        scores = list(csv.DictReader(StringIO(archive.read(score_file).decode("utf-8-sig"))))
    return result, scores


def check(label, value, stored):
    assert abs(value - stored) < 1e-12, (label, value, stored)
    print(label, value)


def verify_mu(path):
    data, scores = extract(path, "285dbadab75560a83463a5a896f86534a8c53d65493d04f06a67ab2554b8ed7d",
                           "voynich_MU1_execution_results_v0.2", "voynich_MU1_target_scores_v0.2.csv")
    assert len(scores) == len({s["target_locus_id"] for s in scores}) == 1096
    assert len({s["page_id"] for s in scores}) == 164
    assert len({(s["page_id"], s["paragraph_index"]) for s in scores}) == 280
    summary = data["primary"]["summary"]
    for key, record in [("All", summary["primary"]), *summary["by_currier"].items()]:
        rows = [s for s in scores if key == "All" or s["currier_language"] == key]
        if key != "All":
            assert len(rows) == record["targets"]
        means = []
        for direction in ("past", "future"):
            count, field = direction + "_matched_pairs", direction + "_advantage"
            n = sum(int(r[count]) for r in rows)
            assert n == record[direction + "_pairs"]
            value = fsum(float(r[field]) * int(r[count]) for r in rows) / n
            check("MU1 " + key + " " + direction, value, record[field])
            means.append(value)
        check("MU1 " + key + " past minus future", means[0] - means[1], record["score"])
    print(data["gate_evaluation"]["formal_outcome"])


def verify_gm(path):
    data, scores = extract(path, "0167aa377101b5241c2c2dd92836276102dc5224ea952cf78095fa8c85bda28b",
                           "voynich_gm1_execution_results_v0.1", "voynich_gm1_event_scores_v0.1.csv")
    assert len(scores) == len({s["event_id"] for s in scores}) == 411
    assert len({s["page_id"] for s in scores}) == 118
    reset = data["reset_specificity"]
    baseline = reset["within_paragraph_adjacent_baseline"]["mean"]
    for field, record in [
        ("ed1_renewal_advantage", data["primary"]["ed1_renewal_advantage"]),
        ("exact_renewal_advantage", data["secondary"]["exact_renewal_advantage"]),
        ("ed1_v_shape", data["secondary"]["ed1_v_shape"]),
        ("incoming_ed1_density", reset["incoming_density"]),
        ("outgoing_ed1_density", reset["outgoing_density"]),
    ]:
        value = fsum(float(s[field]) for s in scores) / len(scores)
        check("GM1 " + field, value, record["mean"])
        if field.endswith("_density"):
            key = field.split("_")[0] + "_minus_baseline"
            check("GM1 " + key, value - baseline, reset[key]["mean_difference"])
    print(data["formal_outcome"])


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit("Run python3 check_mu_gm.py MU.zip GM.zip with assertions enabled")
    verify_mu(sys.argv[1])
    verify_gm(sys.argv[2])
