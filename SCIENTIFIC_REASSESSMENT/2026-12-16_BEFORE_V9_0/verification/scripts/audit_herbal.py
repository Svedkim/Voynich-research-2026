"""Independent bounded checks of C09 H01/H03/H05/P02, no source-code import."""
import csv
import itertools
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
text=(ROOT/'project_sources/04-voynich_transliteration_corpus_pack_v1.txt').read_text()
blocks=[]
for b in text.split('===== BEGIN SOURCE: ')[1:6]:
    name=b.split(' =====',1)[0]
    rows={}
    for line in b.splitlines():
        m=re.match(r'^<(f[^,]+),.P0>\s+(.+)',line)
        if m:rows[m[1]]=m[2].replace('<%>','').replace('<$>','')
    blocks.append((name,rows))
metadata={}
for line in text.split('===== BEGIN SOURCE: ')[1].splitlines():
    m=re.match(r'^<(f\d+[rv])>\s+(.+)',line)
    if m:
        a=dict(re.findall(r'\$(\w)=(\w)',m[2]))
        metadata[m[1]]=(a['Q'],a['Q']+a['B'])
def valid(group):return re.fullmatch('[a-zA-Z0-9]+',group) is not None
def runs(raw,mode):
    if mode=='split':raw=raw.replace(',','.')
    if mode=='join':raw=raw.replace(',','')
    return [s.split('.') for s in raw.split('<->')]
def pairs_in(raw,mode):
    ss=runs(raw,mode)
    return [(tuple(g[j:j+2]),len(g)-j-2 if i==len(ss)-1 and all(map(valid,g[j+2:])) else None)
            for i,g in enumerate(ss) for j in range(len(g)-1) if all(map(valid,g[j:j+2]))]
focus=[]
for name,rows in blocks:
    for mode in ['strict','split','join']:
        for a,b,target in [('f18v.9','f21v.2',3),('f23r.9','f21v.3',0)]:
            shared=[(p,taila,tailb) for p,taila in pairs_in(rows[a],mode)
                    for q,tailb in pairs_in(rows[b],mode) if p==q and taila==tailb==target]
            assert len(shared)==1,(name,mode,a,b,shared)
            focus.append(dict(reading=name,mode=mode,a=a,b=b,pair='.'.join(shared[0][0]),remaining=target))

name,rows=blocks[0]
q3rows={r:raw for r,raw in rows.items() if r.split('.')[0] in metadata and metadata[r.split('.')[0]][0]=='C'}
pair_index=defaultdict(list)
qokchy=[]
for row,raw in q3rows.items():
    for pair,tail in pairs_in(raw,'strict'):pair_index[pair].append((row,tail))
    ss=runs(raw,'strict')
    for i,g in enumerate(ss):
        for j,word in enumerate(g):
            if word=='qokchy':
                tail=len(g)-j-1 if i==len(ss)-1 and all(map(valid,g[j+1:])) else None
                qokchy.append(dict(row=row,segment=i+1,start=j+1,remaining=tail))
edges=[]
for pair,sites in pair_index.items():
    for (a,ra),(b,rb) in itertools.combinations(sites,2):
        if metadata[a.split('.')[0]][1]!=metadata[b.split('.')[0]][1]:
            edges.append(dict(pair='.'.join(pair),a=a,a_remaining=ra,b=b,b_remaining=rb))
countable=[e for e in edges if e['a_remaining'] is not None and e['b_remaining'] is not None]
agreements=[e for e in countable if e['a_remaining']==e['b_remaining']]
assert (len(edges),len(countable),len(agreements))==(24,10,4)
assert (len(qokchy),sum(x['remaining'] is not None for x in qokchy),sum(x['remaining']==3 for x in qokchy))==(14,10,4)

triples=0;overlap=[]
for row,raw in q3rows.items():
    folio=row.split('.')[0]; ownsheet=metadata[folio][1]
    for i,g in enumerate(runs(raw,'strict')):
        for j in range(len(g)-2):
            tri=tuple(g[j:j+3])
            if not all(map(valid,tri)):continue
            triples+=1
            hits=[]
            for a,_ in pair_index[tri[:2]]:
                for b,_ in pair_index[tri[1:]]:
                    aa,bb=a.split('.')[0],b.split('.')[0]
                    if metadata[aa][1]==metadata[bb][1]!=ownsheet and aa[:-1]!=bb[:-1]:
                        hits.append([a,b])
            if hits:overlap.append(dict(row=row,segment=i+1,start=j+1,triple='.'.join(tri),supports=hits))
assert triples==651 and len(overlap)==2
qokeees=[]
for name,rows in blocks:
    if name.startswith('GC'):continue
    for row,raw in rows.items():
        for i,run in enumerate(raw.split('<->')):
            fields=run.split('.')
            if 'qokeees' in fields:
                qokeees.append(dict(reading=name,row=row,segment=i+1,rank_dots=fields.index('qokeees')+1,
                     rank_split=re.split('[.,]',run).index('qokeees')+1,interior=0<fields.index('qokeees')<len(fields)-1))
assert len(qokeees)==12 and all(r['interior'] for r in qokeees)

lg=[]
for row,raw in blocks[0][1].items():
    fields=re.split(r'\.|<->',raw)
    if len(fields)>=2 and fields[-2]=='daiin' and re.fullmatch('[a-z]*lg',fields[-1]):
        lg.append(dict(row=row,ending='.'.join(fields[-2:])))
assert {r['row'] for r in lg}=={'f23r.7','f23v.7','f23v.3'}
with (OUT/'herbal_count_verified.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(focus[0]));w.writeheader();w.writerows(focus)
out=dict(focal_remaining_counts_verified=len(focus),q3_ZL_crosssheet_pair_comparisons=len(edges),
         countable_comparisons=len(countable),equal_remaining_count_comparisons=agreements,
         qokchy=dict(occurrences=len(qokchy),countable=10,three_remaining=[x for x in qokchy if x['remaining']==3]),
         q3_eligible_triples=triples,overlap_positions=overlap,qokeees_positions=qokeees,daiin_before_lg=lg)
(OUT/'herbal_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
