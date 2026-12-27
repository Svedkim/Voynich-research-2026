from pathlib import Path
import json
import hashlib

root = Path(__file__).resolve().parent / "06_TERMINAL_SCIENTIFIC_CLOSEOUT"
parts = sorted((root / "joint_reveal_parts").glob("part_*.txt"))
assert [p.name for p in parts] == [f"part_{i:02d}.txt" for i in range(19)]
data = b"".join(p.read_bytes() for p in parts)
assert len(data) == 4665409
obj = json.loads(data)
assert obj["study_id"] == "URT-0" and obj["attempt_id"] == 4
assert obj["overall_disposition"] == "MIXED_UNIT_SENSITIVITY"
assert {k: v["disposition"] for k, v in obj["arm_adjudications"].items()} == {"U1":"FAIL","U2":"FAIL","U3":"PASS"}
out = root / "joint_reveal_bundle.json"
out.write_bytes(data)
print(out, hashlib.sha256(data).hexdigest())
