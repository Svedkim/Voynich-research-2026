"""Read-only hidden truth opened only after bit-identical prediction replay."""
import json
from collections import Counter
def read(path):
    out={}
    with open(path) as f:
        for line in f:
            k,v=json.loads(line)
            assert k not in out
            out[k]=v
    return out
def on_ink(pt,row):
    x,y=pt
    t,b,r=row
    return 2*t<=y<2*b and any(2*l<=x<2*z for l,z in r)
def intersect(box,row):
    l,t,r,b=box
    return t<row[1] and b>row[0] and any(l<z and r>a for a,z in row[2])
def complete(box,row):
    l,t,r,b=box
    return t<=row[0] and b>=row[1] and l<=row[2][0][0] and r>=row[2][-1][1]
truth=read('/truth')
pred=read('/predictions')
assert set(pred)==set(truth) and len(pred)==4000
cells={}
examples={}
traces={}
for uid in sorted(truth):
    mode,h,rep,name,rows=truth[uid]
    key=f'{mode}/{h}/{name}'
    c=cells.setdefault(key,Counter(dict(columns=0,equal=0,count_drop=0,other_drop=0,
               fully_supported=0,bad_columns=0,usable=0,masked=0,correct=0,
               wrong=0,displaced_intact=0,complete_correct_columns=0)))
    state,n,slots=pred[uid]
    c['columns']+=1
    c[{'equal':'equal','count':'count_drop'}.get(state,'other_drop')]+=1
    wrong=[]
    mask=[]
    demo=[]
    for k,box,anchors,ok in slots:
        hits=[j for j,row in enumerate(rows,1) if intersect(box,row)]
        own=(len(hits)==1 and complete(box,rows[hits[0]-1]) and
             (mode=='mock' or (len(anchors)==3 and all(p and on_ink(p,rows[hits[0]-1]) for p in anchors))))
        if not ok:
            mask.append(k)
            c['masked']+=1
        else:
            c['usable']+=1
            if own and hits==[k]:
                c['correct']+=1
            else:
                c['wrong']+=1
                wrong.append(k)
                if own and hits!=[k]: c['displaced_intact']+=1
        demo.append(dict(assigned=k,box=box,actual=hits,whole=bool(own),supported=ok))
    if wrong: c['bad_columns']+=1
    if state=='equal' and not mask:
        c['fully_supported']+=1
        if not wrong: c['complete_correct_columns']+=1
        if wrong and (key not in examples or rep<examples[key]['replicate']):
            examples[key]=dict(replicate=rep,uid=uid,assignments=demo)
    # One compact record per base, in increasing replicate order, retained for audit.
    traces.setdefault(key,{})[rep]=['E' if state=='equal' else 'C' if state=='count' else 'X',
        n,sum(1<<(k-1) for k in mask),sum(1<<(k-1) for k in wrong)]
assert len(cells)==20
failed=[]
for key,c in sorted(cells.items()):
    assert c['columns']==200 and set(traces[key])==set(range(1,201))
    name=key.split('/')[-1]
    assert c['usable']==c['correct']+c['wrong']
    if name=='clean':
        ok=(c['usable']>0 and 100*c['correct']>=98*c['usable'] and
            100*c['correct']>=95*2000 and not c['wrong'])
    elif name in ('split','merge'):
        ok=c['count_drop']==200 and not c['usable']
    else:
        ok=not c['wrong']
    if not ok: failed.append(key)
result=dict(gate='MAP-0 family 5 / count and order',decision='STOP_MAP_CONTROL' if failed else 'PASS',
            failed=failed,cells=cells)
for name,obj in [('result.json',result),('examples.json',examples),
                 ('trace.json',{k:[v[j] for j in range(1,201)] for k,v in traces.items()})]:
    with open('/out/'+name,'x') as f:
        f.write(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n')
