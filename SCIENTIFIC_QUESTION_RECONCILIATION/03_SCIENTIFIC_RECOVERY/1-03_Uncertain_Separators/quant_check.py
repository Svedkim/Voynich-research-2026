"""Retrospective checks only. Read the saved reveal and optional published CSVs.

Use Python 3.9+ without -O. From the unified repository root run
python path/to/quant_check.py [--pixels /path/to/voynich-units/data/direct_pixel]
or supply --parts /path/to/joint_reveal_parts. No fitting or resampling.
"""
import argparse
import csv
import hashlib
import json
from math import isclose
from pathlib import Path
from statistics import mean

PARTS = "GRAPHICAL_RESEARCH/05_EVA_COMPARISON/URT0/06_TERMINAL_SCIENTIFIC_CLOSEOUT/joint_reveal_parts"
DIGEST = "3fff084513c66aa3a1b379cf30646c0ce4779c29c320209595bfdbced03f4ff0"


def percentile(block, key, p, n):
    """Cross-check a stored quantile by linear interpolation of saved contrasts."""
    assert len(block["records"]) == block["replicate_count"] == n
    values = []
    for row in block["records"]:
        delta = row["x_U"] / row["n_U"] - row["x_C"] / row["n_C"]
        assert isclose(delta, float.fromhex(row["delta_hex"]), abs_tol=1e-14)
        values.append(delta)
    values.sort()
    h = (n - 1) * p
    i = int(h)
    estimate = values[i] + (h - i) * (values[i + 1] - values[i])
    saved = float.fromhex(block[key])
    assert abs(estimate - saved) < 1e-14
    return saved


def urt(parts):
    data = b"".join((parts / f"part_{i:02}.txt").read_bytes() for i in range(19))
    assert hashlib.sha256(data).hexdigest() == DIGEST, "Use original Git bytes (no CRLF conversion)"
    reveal = json.loads(data)
    assert reveal["study_id"] == "URT-0" and reveal["attempt_id"] == 4
    assert reveal["overall_disposition"] == "MIXED_UNIT_SENSITIVITY"
    assert {k: v["disposition"] for k, v in reveal["arm_adjudications"].items()} == {
        "U1": "FAIL", "U2": "FAIL", "U3": "PASS"}
    arm = reveal["arm_payloads"]["U3"]
    payload = arm["kind_payload"]
    packed = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    assert hashlib.sha256(packed).hexdigest() == arm["kind_payload_sha256"]
    record = payload["scientific_record"]
    assert record["full_model"]["merge_rule_count"] == 64
    o = record["observed"]
    for field, expected in zip(("x_C", "n_C", "x_U", "n_U"), (527, 20100, 388, 1812)):
        assert o[field] == payload["decision_inputs"][field] == expected
    c, u = o["x_C"] / o["n_C"], o["x_U"] / o["n_U"]
    assert [c, u, u-c, u/c] == [float.fromhex(x) for x in (
        o["r_C_hex"], o["r_U_hex"], o["delta_hex"], o["ratio"]["hex"])]
    lo = percentile(record["bootstrap"], "interval_lower_hex", .025, 1500)
    hi = percentile(record["bootstrap"], "interval_upper_hex", .975, 1500)
    q1, q2 = [percentile(record[k], "q95_hex", .95, 50) for k in ("null_1", "null_2")]
    assert u > c and lo > 0 and o["x_U"] * o["n_C"] >= 2 * o["x_C"] * o["n_U"] and u-c > max(q1, q2)
    print(reveal["overall_disposition"], "U1 FAIL, U2 FAIL, U3 PASS")
    print(record["cleaner"]["structural_census"])
    print(f"C {c:.6%}, U {u:.6%}, U-C {(u-c)*100:.6f} pp, U/C {u/c:.6f}")
    print(f"95% interval {100*lo:.6f} to {100*hi:.6f} pp, null q95 {100*q1:.6f}, {100*q2:.6f} pp")


def pixels(directory):
    def read(name, blob):
        data = (directory / name).read_bytes()
        assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == blob
        return list(csv.DictReader(data.decode().splitlines()))

    raw = read("results_unblinded.csv", "fb0788d339fd3486d6954357598c4c776713cbd5")
    keep = [r for r in raw if r["include"] == "True"]
    print("Blind QC", len(keep), "of", len(raw))
    print("Group, n, average pixel gap")
    for group in ("certain", "uncertain"):
        values = [float(r["gap_px"]) for r in keep if r["group"] == group]
        print(group, len(values), mean(values))
    for r in read("estimator_robustness.csv", "5bb57233b2acd6a43a39c1dd13544b93fa72e318"):
        if r["method"].startswith(("Primary", "Stress")):
            print(r)
    for r in read("threshold_sensitivity.csv", "8d4c181db12bba8baca4adf4cb60cc7f8a4b20cf"):
        if int(r["offset"]) in (-30, -25, 0):
            print(r)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O for assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parts", type=Path, default=Path(PARTS))
    parser.add_argument("--pixels", type=Path)
    args = parser.parse_args()
    urt(args.parts)
    if args.pixels:
        pixels(args.pixels)
