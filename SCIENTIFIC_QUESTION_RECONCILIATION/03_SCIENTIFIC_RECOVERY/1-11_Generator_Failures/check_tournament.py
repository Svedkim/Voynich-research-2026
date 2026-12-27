"""Join published Step 4D tables. No scoring, reranking or simulation.
python3 check_tournament.py DIRECTORY_WITH_NATIVE_CSV_FILES [--csv]
"""
import csv
import io
from pathlib import Path
import sys

if not __debug__ or len(sys.argv) not in (2,3) or sys.argv[2:] not in ([],["--csv"]):
    raise SystemExit(__doc__)

def load(name):
    path = Path(sys.argv[1]) / ("voynich_step4d_" + name + "_v0.9.csv")
    with path.open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))

number = {m:i for i,m in enumerate((
    "global_unigram", "page_unigram", "regime_position", "token_bigram",
    "independent_slot", "dependent_slot", "self_citation", "hierarchical_local",
    "pitman_yor_slot", "boundary_kernel", "boundary_bigram"),1)}
rank = {r["model"]:i for i,r in enumerate(load("model_summary"),1)}
rows = load("signature_matrix")
metrics = {(r["model"],r["metric"]):r for r in load("metric_results")}
assert number.keys()==rank.keys() and len(rows)==88 and len(metrics)==176
joined = []
for r in sorted(rows,key=lambda r:number[r["model"]]):
    model=r["model"]
    for key in r["metrics"].split(" | "):
        metric=metrics.pop((model,key))
        joined.append(dict(number=number[model],published_rank=rank[model],model=model,
                           family=r["family"],status=r["status"],normalized_error=r["normalized_error"],
                           tolerance_rule=r["tolerance_rule"],**{k:v for k,v in metric.items() if k!="model"}))
assert not metrics
dest = io.StringIO()
out = csv.DictWriter(dest,fieldnames=list(joined[0]),lineterminator="\n")
out.writeheader()
out.writerows(joined)
if sys.argv[2:]:
    sys.stdout.write(dest.getvalue())
else:
    assert dest.getvalue()==Path(__file__).with_name("comparisons.csv").read_text(encoding="utf-8")
    for model in number:
        calls={r["family"]:r["status"] for r in rows if r["model"]==model}
        assert len(calls)==8
        assert "fail" in (calls["Vocabulary productivity"],calls["Local priming + paragraph reset"])
        passes=sum(r["pass95"]=="True" for r in joined if r["model"]==model)
        print(number[model],model,rank[model],"".join(s[0].upper() for s in calls.values()),passes)
