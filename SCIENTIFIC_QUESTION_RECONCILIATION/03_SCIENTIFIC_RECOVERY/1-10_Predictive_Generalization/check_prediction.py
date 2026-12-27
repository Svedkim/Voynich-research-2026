"""Read only the two existing results ZIPs. No fitting, scoring or resampling.
python3 check_prediction.py PREDICTIVE_REPRODUCIBILITY.zip FORENSIC_TABLES_AND_CODE.zip
"""
import csv
import gzip
import io
import json
import sys
from collections import Counter, defaultdict
from math import fsum, isclose
from statistics import mean
from zipfile import ZipFile

if not __debug__ or len(sys.argv) != 3:
    raise SystemExit(__doc__)


def rows(z, name):
    with z.open(name) as f:
        data = gzip.GzipFile(fileobj=f) if name.endswith(".gz") else f
        with io.TextIOWrapper(data, encoding="utf-8-sig", newline="") as txt:
            yield from csv.DictReader(txt)


def key(row):
    return row["page_id"], row["locus_id"]


def confirm(a, b):
    assert isclose(a, b, rel_tol=0, abs_tol=1e-11), (a,b)


with ZipFile(sys.argv[1]) as z:
    roster = list(rows(z, "manifests/alignment_and_gaps.csv"))
    fit = [r for r in roster if r["partition"] != "evaluation"]
    evaluation = [r for r in roster if r["partition"] == "evaluation"]
    assert (len(fit),len(evaluation)) == (2649,1337)
    assert len(set(map(key,roster))) == len(roster)
    support = json.loads(z.read("manifests/fitted_support.json"))
    saved = json.loads(z.read("results/estimates.json"))
    loci = {}
    primary_targets = {}
    for rep in ("primary","raw_zl","it"):
        print(rep)
        starts, length = rep+"_start", rep+"_chars"
        e = saved[rep]
        for part, records in (("fit",fit),("evaluation",evaluation)):
            admitted = [r for r in records if r[starts] != "EXCLUDED"]
            totals = (len({r["page_id"] for r in admitted}),len(admitted),
                      sum(int(r[length]) for r in admitted),sum(r[starts]=="GAP" for r in admitted))
            print(part, "pages, loci, characters, gap resets", totals)
            if part=="fit":
                assert (totals[0],totals[2]) == (support[rep]["pages"],support[rep]["characters"])
            else:
                assert totals == (e["pages"],e["loci"],e["events"],e["gap_resets"])
                if rep!="primary":
                    print("Eligibility", Counter(r[rep+"_reason"] for r in records))
        loci[rep] = {key(r):r for r in admitted}
        confirm(len(admitted)/len(evaluation),e["locus_coverage"])
        logs = defaultdict(lambda: defaultdict(list))
        counts = Counter()
        for r in rows(z,"results/"+rep+"_event_log2p.csv.gz"):
            k = key(r)
            m = loci[rep][k]
            g = r["physical_bifolio"]
            assert g==m["physical_bifolio"] and r["quire_code"]==m["quire_code"]
            i = int(r["offset_0"])
            assert i==counts[k]
            counts[k]+=1
            if rep=="primary":
                primary_targets[k,i] = r["target_index"]
            if rep=="raw_zl":
                assert r["target_index"] == primary_targets[k,i]
            for model in ("B","C","Cminus"):
                logs[model][g].append(-float(r["log2p_"+model]))
        assert counts=={k:int(m[length]) for k,m in loci[rep].items()}
        assert len(logs["B"])==15 and len({r["quire_code"] for r in admitted})==10
        loss = {}
        for model, groups in logs.items():
            macro = mean(mean(a) for a in groups.values())
            micro = fsum(fsum(a) for a in groups.values())/sum(counts.values())
            loss[model] = (macro,micro)
            confirm(macro,e["model_losses"][model]["equal_bifolio"])
            confirm(micro,e["model_losses"][model]["event_weighted"])
            print(model,"loss by sheet, by event",macro,micro)
        for comp in ("B","Cminus"):
            c = e[comp+"_minus_C"]
            for g in logs[comp]:
                confirm(mean(logs[comp][g])-mean(logs["C"][g]),c["by_group"][g])
            assert sum(d>0 for d in c["by_group"].values())==c["positive_groups"]
            confirm(loss[comp][0]-loss["C"][0],c["delta"])
            confirm(loss[comp][1]-loss["C"][1],c["event_weighted_delta"])
            print(comp,"minus C, sheets favoring C, original bifolio and quire intervals",
                  c["delta"],c["positive_groups"],c["bifolio_interval"],c["quire_interval"])
        for b,c,m in zip(loss["B"],loss["C"],loss["Cminus"]):
            print("C-minus gain, retained fraction",b-m,(b-m)/(b-c))
    common = loci["raw_zl"].keys() & loci["it"].keys()
    assert len(common)==592
    print("Evaluation loci common to both masks",len(common),"/",len(evaluation))

with ZipFile(sys.argv[2]) as z:
    segments = list(rows(z,"tables/primary_segment_states.csv"))
    pairs = [(r["minus_onset_last_leader"],r["minus_continuation_last_leader"]) for r in segments]
    assert all(a and b for a,b in pairs) and len(pairs)==68
    assert sum(a!=b for a,b in pairs)==61
    print("Different final role leaders on 61 of 68 segments")
