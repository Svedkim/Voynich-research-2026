"""Extract archived E5 and E6 comparisons. No manuscript scoring or resampling.

python3 extract_stage8.py Einher.zip Etrans.zip > stage8.csv
"""
import csv
import hashlib
import json
import sys
from statistics import mean
from zipfile import ZipFile


def saved(archive, suffix, sha256):
    with ZipFile(archive) as z:
        data = z.read("voynich_stage8_" + suffix + "_v0.1.json")
    assert hashlib.sha256(data).hexdigest() == sha256
    return json.loads(data)


e5 = saved(sys.argv[1], "directional_inheritance_census",
           "38b86ecf9b091c7927851006b5117a35438264c193ecf1dfb66027aec9937311")
e6 = saved(sys.argv[2], "transformed_inheritance_census",
           "309c0f6f24b45af4d77cb44a25edd469561d29fbb5b4d1feb979b8582df85af7")
paired = saved(sys.argv[2], "transformed_inheritance_directionality",
               "af0f157622fb1f27ab3374d8cf856c6918850e58f6861e12661a74d14d4440f8")
assert e5["scope"]["eligible_paragraph_count"] == e6["scope"]["eligible_paragraph_count"] == 635
assert paired["artifact_metadata"]["bootstrap_replicates"] == 2000
rows = []
for s in e5["metric_summary"]:
    row = dict(s)
    row["experiment"] = "E5"
    row["relation"] = "exact_ordered"
    row["shuffles"] = 250
    row["reverse_order"] = row.pop("reverse_order_value")
    for tag in ("mean", "95_low", "95_high"):
        row["shuffle_" + tag] = row.pop("shuffle_null_" + tag)
    metric = row["metric"]
    assert e5["overall_observed"][metric] == row["observed"]
    if metric.startswith("symmetric_"):
        unit = metric.split("_")[1]
        row["symmetric_pairs"] = e5["overall_observed"]["eligible_symmetric_" + unit + "_pairs"]
    elif not metric.startswith("private_"):
        row["source_comparisons_forward"] = e5["overall_observed"]["eligible_target_pairs"]
    rows.append(row)

by_key = {(s["relation"], s["metric"]): s for s in paired["results"]}
assert len(rows) == 8 and len(by_key) == len(e6["summary"]) == 12
for s in e6["summary"]:
    relation, metric = s["relation"], s["metric"]
    d = by_key.pop((relation, metric))
    assert s["observed"] == d["forward"] and s["reverse_order"] == d["reverse"]
    assert abs(d["forward"] - d["reverse"] - d["forward_minus_reverse"]) < 1e-14
    row = dict(s, experiment="E6", shuffles=100,
               forward_minus_reverse=d["forward_minus_reverse"],
               paired_lo95=d["bootstrap_95_low"], paired_hi95=d["bootstrap_95_high"],
               paired_nonpositive_tail=d["bootstrap_forward_not_greater_p"])
    for direction, key in (("forward", "observed"), ("reverse", "reverse")):
        x = e6[key][relation]
        assert x[metric] == d[direction]
        if metric.startswith("lag1"):
            row["lag1_opportunities_" + direction] = x["lag1_private_token_opportunities"]
            if metric == "lag1_minus_older_mean":
                older = [x[f"lag{i}_inheritance"] for i in (2, 3, 4)]
                assert abs(x["lag1_inheritance"] - mean(older) - x[metric]) < 1e-14
                for i, value in enumerate(older, 2):
                    row[f"lag{i}_" + direction] = value
        else:
            row["source_comparisons_" + direction] = x["eligible_source_comparisons"]
    rows.append(row)

fields = ("experiment relation metric observed reverse_order forward_minus_reverse "
          "paired_lo95 paired_hi95 paired_nonpositive_tail bootstrap_95_low bootstrap_95_high "
          "shuffles shuffle_mean shuffle_95_low shuffle_95_high shuffle_z shuffle_upper_p "
          "shuffle_two_sided_p lag1_opportunities_forward lag1_opportunities_reverse "
          "source_comparisons_forward source_comparisons_reverse symmetric_pairs "
          "lag2_forward lag3_forward lag4_forward lag2_reverse lag3_reverse lag4_reverse").split()
writer = csv.DictWriter(sys.stdout, fieldnames=fields, lineterminator="\n")
writer.writeheader()
writer.writerows(rows)
