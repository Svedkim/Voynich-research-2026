"""Independent bounded audit of published S01/S02/T07 arithmetic.

This reconstructs supplied cases from the pinned native pack and scores the
already-completed reader calls. It collects no new reader judgments and performs
no corpus-wide hypothesis search. Run from any directory with Python 3.
"""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import combinations, product
import csv, hashlib, json, re

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[2]
SOURCE = HERE / "source"
PACK = WORKSPACE / "project_sources/04-voynich_transliteration_corpus_pack_v1.txt"
STEP = WORKSPACE / "project_sources/01-voynich_step4a_line_records_v0.6.jsonl"
assert hashlib.sha256(PACK.read_bytes()).hexdigest() == "8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52"
assert hashlib.sha256(STEP.read_bytes()).hexdigest() == "1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b"

def csvrows(rel):
    return list(csv.DictReader((SOURCE / rel).open()))

sources = {}
raw_sources = {}
headers = {}
for block in PACK.read_text().split("===== BEGIN SOURCE: ")[1:]:
    name = block.splitlines()[0].split()[0]
    if not name.endswith(".txt"):
        continue
    text = block.split("===== END SOURCE:", 1)[0]
    raw_sources[name] = text
    rows = []
    for line in text.splitlines():
        m = re.match(r"<([^,>]+),([^>]+)>\s+(.+)", line)
        if m:
            locus, kind, content = m.groups()
            page, number = locus.split(".", 1)
            rows.append(dict(locus=locus, page=page, number=number, kind=kind, raw=content.strip()))
        elif name == "ZL3b-n.txt" and line.startswith("<f") and "$Q=" in line:
            page = line[1:line.index(">")]
            headers[page] = dict(re.findall(r"\$(\w)=(\w)", line))
    sources[name] = rows

def p0rows(name):
    return [r for r in sources[name] if r["kind"].endswith("P0")]

def clean(row):
    return re.sub(r"<!(?:.*?)>|<%>|<\$>", "", row).strip()

eva = [n for n in sources if n.startswith(("ZL", "RF", "IT"))]
sheet_rows = []
for name in eva:
    for sheet, pages in [("C2", {"f18r", "f18v", "f23r", "f23v"}),
                         ("C4", {"f20r", "f20v", "f21r", "f21v"})]:
        for interrupted in (False, True):
            rows = [clean(r["raw"]) for r in p0rows(name) if r["page"] in pages]
            rows = [s for s in rows if ("<->" in s) == interrupted]
            sheet_rows.append(dict(source=name, sheet=sheet, interrupted=interrupted,
                                   rows=len(rows), final_g=sum(s.endswith("g") for s in rows),
                                   final_m=sum(s.endswith("m") for s in rows),
                                   final_g_or_m=sum(s.endswith(("g", "m")) for s in rows)))
assert next(r for r in sheet_rows if r["source"]=="ZL3b-n.txt" and r["sheet"]=="C2" and not r["interrupted"])["final_g_or_m"] == 11

# Reconstruct original survey units: rows, not individual sign occurrences.
survey = []
for sheet in ("A2", "A3", "C1", "C2", "C3", "C4"):
    rows = []
    for r in p0rows("ZL3b-n.txt"):
        meta = headers.get(r["page"], {})
        if meta.get("Q", "") + meta.get("B", "") == sheet:
            s = re.sub(r"\[[^]]*\]", "?", clean(r["raw"]))
            rows.append(s)
    survey.append(dict(sheet=sheet, rows=len(rows), final_m=sum(s.endswith("m") for s in rows),
                       final_g=sum(s.endswith("g") for s in rows), rows_internal_m_dot=sum("m." in s for s in rows)))

# C10's stricter eligibility deliberately preserves uncertain source notation.
windows = []
for name in eva:
    for r in p0rows(name):
        if not re.fullmatch(r"f[36][rv]", r["page"]):
            continue
        for run in r["raw"].replace("<%>", "").replace("<$>", "").split("<->"):
            fields = run.split(".")
            for i, field in enumerate(fields):
                following = []
                for item in fields[i:]:
                    if not re.fullmatch("[a-z]+", item):
                        break
                    following.append(item)
                if len(following) >= 3:
                    windows.append(dict(source=name, row=r["locus"], leaf=r["page"][:-1],
                                        following=len(following)-1, first=field, m=field.endswith("m")))
window_counts = []
for name in eva:
    for leaf in ("f3", "f6"):
        for minimum in (2, 3):
            subset = [r for r in windows if r["source"]==name and r["leaf"]==leaf and r["following"]>=minimum]
            window_counts.append(dict(file=name, leaf=leaf, minimum_following=minimum,
                                      windows=len(subset), m_initial_group_end=sum(r["m"] for r in subset)))
expected = csvrows("CONTINUATION_10/S02/counts.csv")
assert [{k:str(v) for k,v in r.items()} for r in window_counts] == expected

s02_results = csvrows("CONTINUATION_10/S02/results.csv")
for r in s02_results:
    for threshold in (120, 240):
        assert int(r["both"+str(threshold)]) == int(min(int(r["endA"]),int(r["endB"])) >= threshold)
s02_hits = [r for r in windows if r["source"]=="ZL3b-n.txt" and r["m"]]
assert len(s02_hits)==16

# Independently recover the complete literal GC census, first-four choices and key.
gc_counts = defaultdict(Counter)
gc_sites = {}
for r in sources["GC2a-n.txt"]:
    for m in re.finditer(r"h(C|cc)(7|8)9", r["raw"]):
        category, digit = m.groups()
        gc_counts[r["page"]][category+digit] += 1
        rank = gc_counts[r["page"]][category+digit]
        gc_sites[r["page"], category, digit, rank] = (r["number"], m.start())
eligible = sorted(p for p,c in gc_counts.items() if min(c[k] for k in ("C7","C8","cc7","cc8"))>=4)
assert eligible == ["f108v", "f111r"]
keys = csvrows("CONTINUATION_10/T07/key.csv")
for r in keys:
    assert gc_sites[r["page"],r["class"],r["context"],int(r["rank"])] == (r["line"],int(r["offset"]))
    assert r["key"] == ("A" if r["class"]=="C" else "B")
assert {(r["page"],r["class"],r["context"],int(r["rank"])) for r in keys} == {(p,c,d,k) for p in eligible for c in ("C","cc") for d in ("7","8") for k in range(1,5)}

calls = ["".join(s.split()) for s in (SOURCE/"CONTINUATION_10/T07/calls.txt").read_text().splitlines()]
assert len(calls)==2 and all(len(s)==32 for s in calls)
responses = []
for i, r in enumerate(keys):
    responses.append(dict(r, R1=calls[0][i], R2=calls[1][i]))
assert responses == csvrows("CONTINUATION_10/T07/responses.csv")

def totals(rows):
    return dict(n=len(rows), right1=sum(r["R1"].upper()==r["key"] for r in rows),
                right2=sum(r["R2"].upper()==r["key"] for r in rows),
                agree=sum(r["R1"].upper()==r["R2"].upper()!="?" for r in rows),
                both=sum(r["R1"].upper()==r["R2"].upper()==r["key"] for r in rows),
                clear_both=sum(r["R1"]==r["R2"]==r["key"] for r in rows))

t07_scores=[]
for d in ("7","8","all"):
    for page in ("all","f108v","f111r"):
        for cls in ("all","C","cc"):
            subset=[r for r in responses if (d=="all" or r["context"]==d) and (page=="all" or r["page"]==page) and (cls=="all" or r["class"]==cls)]
            t07_scores.append(dict(context=d,page=page,category=cls,**totals(subset)))
for published in csvrows("CONTINUATION_10/T07/counts.csv"):
    value=published["subset"]
    subset=[r for r in responses if (published["context"]=="all" or r["context"]==published["context"]) and (value=="all" or r["class"]==value or r["page"]==value)]
    assert all(int(published[k])==v for k,v in totals(subset).items())

randomization=[]
for d in ("7","8"):
    dist=[]
    rows=[r for r in responses if r["context"]==d]
    for page in eligible:
        group=[r for r in rows if r["page"]==page]
        dist.append([sum(r["R1"].upper()==r["R2"].upper()==("A" if i in idx else "B") for i,r in enumerate(group)) for idx in combinations(range(8),4)])
    at_least=sum(a+b>=totals(rows)["both"] for a,b in product(*dist))
    randomization.append(dict(context=d,at_least=at_least,total=len(dist[0])*len(dist[1])))
assert [r["at_least"] for r in randomization]==[15,25]

out=dict(source_pack_sha256=hashlib.sha256(PACK.read_bytes()).hexdigest(),
         sheet_contrast=sheet_rows,original_sheet_survey=survey,s02_window_counts=window_counts,
         s02_ZL_m_windows=s02_hits,s02_photographic_response_table=s02_results,
         T07_census=dict(pages=len(gc_counts),occurrences=sum(sum(c.values()) for c in gc_counts.values()),eligible_pages=eligible),
         T07_scores=t07_scores,T07_existing_randomization=randomization,
         limitations=["Published image coordinates and reader judgments are inputs, not independent palaeographic replication.",
                      "Overlapping windows, within-line crops, page conditions and related transcription witnesses are not independent observations.",
                      "The enumerated randomization only reconstructs the published balanced-key benchmark; it does not supply a generalization probability."])
(HERE/"bounded_audit_results.json").write_text(json.dumps(out,indent=2)+"\n")
print("PASS: S01 native counts; S02 native eligible windows and reported arithmetic; T07 native census, first-four selection, key, raw calls, scores and published conditional-key enumeration.")
print("S02 f6 ZL m windows:",[(r["row"],r["first"],r["following"]) for r in s02_hits if r["leaf"]=="f6"])
print("T07 census:",out["T07_census"])
print("T07 overall:",totals(responses))

