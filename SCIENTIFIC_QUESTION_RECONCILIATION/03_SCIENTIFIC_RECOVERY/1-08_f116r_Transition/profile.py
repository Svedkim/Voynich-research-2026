"""Recover only named comparisons. Usage: python3 profile.py INPUT_DIR OUTPUT_DIR.
Inputs are Step4A.jsonl, specific.json, mix.json and bench.json. No new ranks or tests.
"""
from collections import defaultdict
import csv, hashlib, json, math, sys
from pathlib import Path

if len(sys.argv) != 3 or not __debug__:
    raise SystemExit(__doc__)
src, dest = map(Path, sys.argv[1:])
dest.mkdir(exist_ok=True, parents=True)


def checked(name, digest):
    data = (src / name).read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest
    return data


sp = json.loads(checked("specific.json", "68963f717c8ca745c5c9b6e1c39ccc9ff2cebbf091b404677774dfbdcf5225b4"))
mx = json.loads(checked("mix.json", "dea3fc1c3e38529077b8ac489de896d27a123ba14bbf15b898a1e468f2c6b31c"))
bm = json.loads(checked("bench.json", "eb70f757ace4a20460dc120ddd5ffd53f982fe92536d46e1fe652effaf1e5735"))
raw = checked("Step4A.jsonl", sp["sources"]["step4a_sha256"])
# Named reference spans only. The first two are the saved S competitors,
# both also among the original L1 ten-entry comparisons.
S = "f116r.1-30"
A, B = "f103v.1-32", "f111v.1-25"
C, D, E = "f111v.16-39", "f111v.13-36", "f111v.11-33"
limits = {"f116r":50, "f103v":32, "f111v":39}
pairs = {}
for line in raw.splitlines():
    rec = json.loads(line)
    pg, n = rec["page_id"], rec["line_index_on_page"]
    if pg not in limits or n > limits[pg]:
        continue
    assert rec["locus_id"].split(",")[0] == f"{pg}.{n}"
    ts = rec["tokens"]
    pairs[pg,n] = [" ".join(z) for z in zip(ts,ts[1:])]

refs = {}
for ref in [A,B,C,D,E,S]:
    pg, interval = ref.split(".")
    first, last = map(int, interval.split("-"))
    positions = defaultdict(list)
    for n in range(first, last+1):
        for i, pair in enumerate(pairs[pg,n],1):
            positions[pair].append(f"{n}:{i}")
    refs[ref] = positions
    print(ref, "pair positions", sum(map(len,positions.values())), "types", len(positions))

hits, details = {}, []
for n in range(1,51):
    for ref in ([A,B] if n<=30 else [A,B,C,D,E,S] if n<=45 else [S]):
        hits[ref,n] = []
        for j,pair in enumerate(pairs["f116r",n],1):
            if pair in refs[ref]:
                hits[ref,n].append(pair)
                details.append([n,j,pair,ref," ".join(refs[ref][pair])])


def types(ref,lo,hi):
    return {v for k in range(lo,hi+1) for v in hits[ref,k]}


assert [len(types(ref,1,30)) for ref in [A,B]] == [11,9]
assert [len(types(ref,31,45)) for ref in [A,B,C,D,E,S]] == [2,5,6,7,7,8]
assert not types(S,46,50)
assert types(A,31,45) == {"qokeey qokain", "shedy qokeey"}
assert types(D,31,45) == types(E,31,45) == types(C,31,45) | {"okaiin shckhy"}
assert all(hits[D,k]==hits[E,k] for k in range(31,46))
assert {str(k):len(hits[S,k]) for k in range(31,51) if hits[S,k]} == mx["phrase_decay"]["own_register_rare_bridge_hits_by_line_31_50"]

# Check all nonzero locations against the original trace. Reproduce the
# two exclusive weighted centres only, without resampling.
trace = {r["line"]:r for r in sp["bridge_specificity"]["L1_line_distribution"]}
exclusive = defaultdict(list)
for n in range(31,46):
    for ref, field, other in [(S,"own_register_bridges",C),(C,"f111v_rival_bridges",S)]:
        rows = trace.get(n,{}).get(field,[])
        assert sorted(v["bigram"] for v in rows)==sorted(hits[ref,n])
        for item in rows:
            if item["bigram"] not in refs[other]:
                exclusive[ref].append((n,math.log(28067/(1+item["global_count"]))))
for ref,k in [(S,"own_only"),(C,"f111v_only")]:
    v = exclusive[ref]
    center = sum(n*w for n,w in v)/sum(w for _,w in v)
    assert math.isclose(center,mx["spatial_order_diagnostic"][k+"_weight_center_line"])
    print(k,len(v),center)
for w in mx["within_L1_sliding5_trajectory"]:
    a,b = map(int,w["target"].split("-"))
    assert len(types(S,a,b)) == w["own_rare"]
# Previously saved preceding-30 comparison, a different baseline from S.
assert len(bm["starless_paragraph_comparators"])>0
assert (set(p for i in range(16,46) for p in pairs["f116r",i]) &
        set(p for i in range(46,51) for p in pairs["f116r",i])) == {"chey qol"}
assert all("chey qol" in pairs["f116r",i] for i in [44,49])


def output(name,header,rows):
    with (dest/name).open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


saved_counts = {}
for row in trace.values():
    for pair in row["own_register_bridges"] + row["f111v_rival_bridges"]:
        assert saved_counts.setdefault(pair["bigram"],pair["global_count"]) == pair["global_count"]
assert len(saved_counts)==12
output("occurrences.csv",["f116r_line","start_token","pair","reference","reference_line_token","corpus_count_in_L1_trace"],
       [row+[saved_counts.get(row[2],"")] for row in details])
output("profile.csv",["line","region","pair_positions",*refs],
       [[n,("S" if n<=30 else "L1" if n<=45 else "L2"),len(pairs["f116r",n]),
         *(len(hits[r,n]) if (r,n) in hits else "" for r in refs)] for n in range(1,51)])
windows=mx["within_L1_sliding5_trajectory"]
output("windows.csv",list(windows[0]),[list(w.values()) for w in windows])

# One square per line / comparison. Leave unsupported combinations blank.
ink, paper, grey = "#132f40", "#faf9f6", "#465e68"
colors = {A:"#99421f", B:"#475495", C:"#475495", D:"#475495", S:"#006758"}
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="622" viewBox="0 0 1160 622" role="img" aria-labelledby="title desc">',
       '<title id="title">Exact pair matches along f116r</title>',
       '<desc id="desc">Register matches reach line 42. Several later lines also match f111v. The f103v hits in L1 occur together on 35. External comparisons stop at 45.</desc>']


def box(x,y,w,h,color):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" rx="3"/>')


def label(x,y,text,size=15,color=ink,bold=False,center=False):
    align = "middle" if center else "start"
    weight = 700 if bold else 400
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{align}" font-weight="{weight}" font-family="DejaVu Sans, sans-serif">{text}</text>')


box(0,0,1160,622,paper)
label(25,38,"Exact two-token matches along f116r",27,ink,True)
label(25,67,"Numbers count matching positions on each line. A pair can match several references. Counts across rows overlap.",16,grey)
for start,end,top,step,tracks in [(1,30,101,30,[A,B]),(31,50,302,45,[S,A,B,C,D])]:
    if start==1:
        label(25,top,"Starred entries",19,ink,True)
        label(235,top,"1–30    ·    Ten entries",16,ink,True)
    else:
        label(25,top,"Running text",19,ink,True)
        label(235,top,"31–45    ·    First paragraph",16,ink,True)
        label(911,top,"46–50    ·    Second",16,ink,True)
    for y,s in [(top+28,"Line"),(top+49,"Available pairs")]:
        label(25,y,s,14,grey)
    for j,ref in enumerate(tracks):
        y=top+60+j*35
        name = ref.replace("-","–") if ref != D else "f111v.13–36 or 11–33"
        label(25,y+21,name,16,colors[ref],True)
        for i in range(start,end+1):
            x=235+step*(i-start)
            if j==0:
                label(x+step/2,top+28,i,14,ink,True,True)
                label(x+step/2,top+49,len(pairs["f116r",i]),13,grey,False,True)
            if (ref,i) not in hits:
                continue
            count=len(hits[ref,i])
            box(x+1,y,step-2,31,colors[ref] if count else "#e4e9eb")
            if count:
                label(x+step/2,y+22,count,17,"#ffffff",True,True)
box(910,397,223,136,"#f2eee4")
label(1022,457,"External profiles",15,grey,False,True)
label(1022,478,"unavailable for L2",15,grey,False,True)
box(25,554,21,20,"#e4e9eb")
label(56,570,"Zero matches",15)
label(235,570,"The last row shows two overlapping f111v passages with identical matches. Each gives the count shown.",15)
label(25,603,"Only the upper register is compared with both lower paragraphs. All references were selected during the original investigation.",15,grey)
(dest/"profile.svg").write_text("\n".join(svg+["</svg>"])+"\n", encoding="utf-8")
