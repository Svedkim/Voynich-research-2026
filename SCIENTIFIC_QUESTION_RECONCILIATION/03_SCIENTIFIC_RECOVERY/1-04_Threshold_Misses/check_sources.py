"""Verify native files and extract estimates.csv. Python 3.9+, standard library.
Arguments: corpus.json LC1.zip LC1_variant.zip LC2.zip OPEN03.zip T2.zip
Uses only saved counts, estimates and intervals. Prints checks to stderr.
"""
from collections import Counter
import csv
from hashlib import sha256
from io import StringIO
from json import loads
from math import isclose
from pathlib import Path, PurePosixPath
import sys
from zipfile import ZipFile

if not __debug__ or len(sys.argv) != 7:
    raise SystemExit(__doc__)
files = list(map(Path, sys.argv[1:]))
digests = (
    "3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b",
    "061736b7105d8aafba89bc381a22c201a4b738169547dda487a87b178b79cb17",
    "d5d1882117512af1e4e347adc57c87e248a83a6e5a55e9838cf0396920dc9e17",
    "3630893e3bd0ffd64a0163b1968e48725d3bdf3374517dc3c53d434d5f6ce146",
    "2eb6ffe9c9d3ed111d29e96d6714fc0acffe45dcc1099cbfc36bad8b0f649754",
    "5cf6227eba318ad3e4c7e9386ff0378c17d1a00b090bfed83e5b6afc2a8898d8")
for path, wanted in zip(files, digests):
    assert sha256(path.read_bytes()).hexdigest() == wanted, path
c = loads(files[0].read_bytes())

def members(path):
    with ZipFile(path) as z:
        items = [i for i in z.infolist() if not i.is_dir()]
        data = {PurePosixPath(i.filename).name: z.read(i) for i in items}
        assert len(data) == len(items)
        manifest = next(n for n in data if n.endswith(".sha256") or "output_manifest" in n)
        if manifest.endswith(".json"):
            hashes = {e["filename"]: e["sha256"] for e in loads(data[manifest])["files"]}
        else:
            hashes = {name: digest for digest, name in
                      (line.split(maxsplit=1) for line in data[manifest].decode().splitlines() if line)}
        assert hashes == {n: sha256(b).hexdigest() for n, b in data.items() if n != manifest}
        print(path.name, len(hashes), "listed hashes matched", file=sys.stderr)
        return data

a, variant, b, p, t = map(members, files[1:])
assert a == variant and len(a) == 21
lc1 = loads(a["voynich_LC1_line_completion_closeout_synthesis_v0.1.json"])
lc2 = loads(b["voynich_LC2_line_stop_trigger_closeout_synthesis_v0.1.json"])
assert lc1 == c["lc1_line_completion_vs_accumulating_state_v0_1"]
assert lc2 == c["lc2_line_stop_trigger_discriminator_v0_1"]
op = c["open03_p1_paragraph_vs_page_repertoire_concentration_v0_1"]
orig = loads(p["voynich_OPEN03_P1_closeout_v0.1.json"])
assert {k:v for k,v in op.items() if k not in ("artifact_metadata","compendium_integration")} == {
    k:v for k,v in orig.items() if k != "artifact_metadata"}
for key in ("closeout","execution","preregistration"):
    info = op["compendium_integration"]
    assert sha256(p[info["source_"+key+"_filename"]]).hexdigest() == info["source_"+key+"_sha256"]
root = c["mech1_t2_unified_extent_vs_separate_closure_hazards_v0_1"]
for k, v in root["source_provenance"]["source_files"].items():
    native = loads(t[v["filename"]])
    snapshot = dict(root["source_records"][k+"_snapshot"])
    if k == "closeout":
        assert native.pop("next_research_effect") != snapshot.pop("next_research_effect")
    assert native == snapshot, k

def records(suffix):
    return list(csv.DictReader(StringIO(t["MECH1_T2_"+suffix+".csv"].decode())))
roster = records("predictor_roster_v0.1_FROZEN")
events = records("event_scores_v0.1")
assert len(events) == len(roster) == len({r["event_id"] for r in events}) == 336
assert {r["event_id"] for r in roster} == {r["event_id"] for r in events}
assert Counter(r["closure_type"] for r in events) == {"FINAL":233,"OBSTACLE":103}
assert len({r["stratum_id"] for r in events}) == 49
assert len({r["physical_bifolio"] for r in events}) == 23
print("LC1 custody match, source and corpus checks passed", file=sys.stderr)

writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow("study reading measure unit n units confidence lower estimate upper criterion outcome".split())
def emit(study, reading, measure, unit, n, units, value, ci, rule, result, conf=95):
    writer.writerow([study,reading,measure,unit,n,units,conf if ci else "",ci[0] if ci else "",
                     value,ci[1] if ci else "",rule,result])

r = loads(p["voynich_OPEN03_P1_execution_results_v0.1.1.json"])
for name in ("primary_exact_token","secondary_three_layer_profile"):
    for src, score in r[name].items():
        rule, verdict = ("Secondary only","No rescue")
        if name.startswith("primary"):
            rule, verdict = (("Accuracy >=0.58 and lower >0.5 and 4 positive strata","Magnitude failed")
                             if src=="ZL" else ("Accuracy >0.5","Passed component"))
        emit("OPEN03-P1",src,name,"macro accuracy",score["query_count"],"queries",
             score["macro_accuracy"],score["bifolio_cluster_bootstrap_ci95"],rule,verdict)

pat = lc1["replicated_observed_pattern"]
for i, name in enumerate(("ZL_primary_structural_scorer","ZL_literal_only_replication","RF_literal_only_replication")):
    z = pat[name]
    x = z["deep_progression" if i else "deep_interior_progression"]
    emit("LC1",name,"interior","score difference",x["lines"],"lines",x.get("difference",x.get("paired_difference")),
         x["ci95"],("Positive lower and >=5% of final","Sensitivity only","RF lower >0 for replication")[i],
         ("H2 passed","Sensitivity","Passed component")[i])
    for pos in ("antepenultimate","penultimate","final"):
        x = z["matched"][pos] if i else z[pos+"_matched_difference"]
        rule = {"antepenultimate":"Secondary ordering","penultimate":"Lower >0 and >=10% of final",
                "final":"Positive lower"}[pos]
        verdict = {"antepenultimate":"Reported only","penultimate":"No H1 pass","final":"Positive"}[pos]
        emit("LC1",name,pos,"score difference",x["targets"],"target tokens",x["difference"],x["ci95"],rule,verdict)
length = lc1["line_length_clue_resolution"]
for k,x in length["sparse_exact_metric"].items():
    emit("LC1","ZL","last to opening "+k,"exact repeat rate",x["cross_boundaries"],"boundaries",
         x["cross_rate"],None,"No gate","Sparse post-result count")
x = length["dense_opportunity_adjusted_metric"]
emit("LC1","ZL","whole line H4","residual per token",x["boundaries"],"boundaries",x["residual_slope_per_token"],
     x["slope_ci95"],"Exploratory prediction <0","Opposite direction")
for src in ("ZL","RF"):
    x = lc2["LC2_primary"][src]
    emit("LC2",src,"TEXT minus ROLE","matched AUC gain",x["targets"],"targets",x["TEXT_minus_ROLE"],x["ci95"],
         "AUC >=0.56 and gain >=0.020 and lower >0",x["decision"])
    x = lc2["LC2B_mass_matched_followup"][src]
    emit("LC2B",src,"FULL minus MASS_ROLE","matched AUC gain",x["targets"],"targets",x["FULL_minus_MASS_ROLE"],
         x["ci95"],"Positive requires AUC >=0.55 and gain >=0.020 and lower >0. Upper <0.020 supports negative",x["decision"])
m = loads(t["MECH1_T2_results_v0.1.json"])
u = m["primary_model"]
delta = u["interaction_delta_obstacle_minus_final"]
assert isclose(delta,u["beta_obstacle"]-u["beta_final"])
for key, n in (("beta_final",233),("beta_obstacle",103)):
    emit("MECH1-T2","ZL",key,"STOP score per SD",n,"closures",u[key],u[key+"_ci95"],
         "S4 needs both lower bounds >0. S5 needs final lower >0","Positive sign only")
for conf in (90,95):
    emit("MECH1-T2","ZL","obstacle minus final","STOP score per SD",336,"closures",delta,u["delta_ci"+str(conf)],
         "S4 strictly inside +/-0.10" if conf==90 else "S5 delta <= -0.10 and upper <0",
         "Equivalence component only" if conf==90 else "S5 failed",conf)
assert not any(m["decision_rules_triggered"].values()) and m["formal_decision"] == "INCONCLUSIVE_MECH1_T2"
