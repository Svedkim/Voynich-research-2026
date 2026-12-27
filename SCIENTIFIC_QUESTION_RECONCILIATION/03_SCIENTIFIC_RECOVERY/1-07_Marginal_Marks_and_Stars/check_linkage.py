"""Summarize the released 48-pair A1.1 calibration audit. Python 3.10+.
Reads only the calibration stop ZIP. No image reading, mapping or rescoring.
"""
from collections import Counter
from csv import DictReader
from hashlib import sha256
from io import StringIO
from json import loads
from pathlib import Path
from sys import argv
from zipfile import ZipFile

if not __debug__ or len(argv) != 2:
    raise SystemExit("Run python3 check_linkage.py A1.zip with assertions enabled")
path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == "a84c253ce1eb47c882dc4dc66152b334b9dcb7b4679fa07e0b7a53708e038900"
with ZipFile(path) as z:
    result = loads(z.read("voynich_OPEN04_A1_calibration_gate_evaluation_v0.2.1.json"))
    audit = z.read("voynich_OPEN04_A1_calibration_pairwise_audit_v0.2.1.csv")
    for key, file in [
        ("R1", "voynich_OPEN04_A1_R1_calibration_response_v0.2.1_EXACT.csv"),
        ("R2", "OPEN04_A1_R2_calibration_responses_v0.2.1_EXACT.csv"),
    ]:
        assert sha256(z.read(file)).hexdigest() == result["input_hashes"][key + "_response_csv_sha256"]

assert sha256(audit).hexdigest() == "35d333acd2e1d34bd677b23e69c46c0922a491bda2f91718134edad233802aec"
rows = list(DictReader(StringIO(audit.decode("utf-8-sig"))))
assert len(rows) == len({r["a1_target_id"] for r in rows}) == 48
assert len({r["R1_page_side_id"] for r in rows}) == 20
assert {r["calibration_stratum"] for r in rows} == set(result["stratum_reporting"])

def count(group, field):
    values = [r[field] for r in group]
    assert set(values) <= {"TRUE", "FALSE"}
    return values.count("TRUE")

for name, saved in [("all", result["frozen_metric_engine_result"]),
                    *result["stratum_reporting"].items()]:
    group = rows if name == "all" else [r for r in rows if r["calibration_stratum"] == name]
    assert len(group) == saved["denominator"]
    for key, val in saved["counts"].items():
        field = "frozen_engine_hard_conflict" if key == "hard_conflicts" else key
        assert count(group, field) == val
    print(name, len(group), saved["counts"])

anchors = count(rows, "anchor_within_0.005")
conflicts = count(rows, "prereg_text_hard_conflict")
assert anchors == result["frozen_metric_engine_result"]["anchor_pairs_within_tolerance"]
assert conflicts == result["implementation_fidelity_note"]["hard_conflict_prereg_text_count"]
print("anchors within tolerance", anchors, "conflicts under written definition", conflicts)
for field in ("entry_visibility_exact_agreement", "agreement_tuple", "usable_unique_mapping"):
    subset = [r for r in rows if r[field] == "TRUE"]
    assert all(r["R1_entry_visibility"] == r["R2_entry_visibility"] for r in subset)
    print(field, dict(Counter(r["R1_entry_visibility"] for r in subset)))
print(result["formal_decision"])
