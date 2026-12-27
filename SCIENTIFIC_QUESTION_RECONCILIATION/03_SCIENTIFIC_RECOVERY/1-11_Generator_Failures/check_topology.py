"""Read only the named historic registers in the supplied v8.8.49 JSON.
python3 check_topology.py COMPENDIUM.json [--csv]
Without --csv, compare with outcome_index.csv beside this script.
No pair discovery, case recoding, prevalence estimation or test.
"""
from collections import Counter
import csv
from io import StringIO
import json
from pathlib import Path
import sys


if not __debug__ or sys.argv[2:] not in ([], ["--csv"]) or len(sys.argv) < 2:
    raise SystemExit(__doc__)
with open(sys.argv[1], encoding="utf-8") as f:
    corpus = json.load(f)
audit = corpus["global_failure_topology_audit_v0_1"]
inventory = corpus["closed_nonpromotable_recalibration_registry_v1_0"]
earlier = corpus["governance_outcome_registry_v1_0"]
later = corpus["governance_outcome_registry_v1_1"]
pairs = [row["pair_id"] for row in audit["illustrative_claim_boundary_pairs"]]
assert len(pairs) == len(set(pairs)) == 17
categories = {row["id"]: row["category"] for row in inventory["inventory"]}
assert len(categories) == len(inventory["inventory"]) == 41
assert not inventory["phaseC_capability_items_included"]
exclusions = inventory["explicit_clean_or_no_positive_exclusions"]
assert len(exclusions) == 8

def index(registry):
    rows = registry["records"]
    by_id = {row["canonical_outcome_id"]: row for row in rows}
    assert len(by_id) == len(rows) == registry["record_count"]
    assert {k for k,v in by_id.items() if v["recalibration_eligible"]} == set(categories)
    return by_id


old, new = index(earlier), index(later)
assert len(old) == 58 and len(new) == 63
assert set(old) < set(new)
assert all(k.startswith("CLOSEOUT-MECH") for k in new.keys() - old.keys())
totals = Counter(row["promotion_decision"] for row in old.values())
assert sorted(totals.values()) == [1,1,15,41]
buf = StringIO()
writer = csv.writer(buf, lineterminator="\n")
writer.writerow(["v1_1_zero_based_index", "canonical_outcome_id", "in_v1_0",
                 "historical_recalibration_category", "evidence_class", "promotion_decision",
                 "lifecycle_status", "frozen_status"])
for i,(k,row) in enumerate(new.items()):
    writer.writerow([i,k,int(k in old),categories.get(k,""),row["evidence_class"],
                     row["promotion_decision"],row["lifecycle_status"],row["frozen_status"]])
if sys.argv[2:]:
    sys.stdout.write(buf.getvalue())
else:
    assert buf.getvalue() == Path(__file__).with_name("outcome_index.csv").read_text(encoding="utf-8")
    print("v1.0", totals)
    print("Added in v1.1", sorted(new.keys()-old.keys()))
    print("Separate exclusion entries", [row["id"] for row in exclusions])
    print("Original illustrations", pairs)
