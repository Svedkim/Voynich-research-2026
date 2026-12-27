"""Python 3.10+, NumPy and Pillow. Usage: python replay.py SOURCE.tif [output_dir]
Input observations are frozen manual readings and small source extracts. All
joins, measurements and contrasts are rebuilt without network access."""
import csv, hashlib, json, sys
from pathlib import Path
from collections import Counter
from statistics import mean, median
from itertools import groupby,product
from PIL import Image,ImageDraw
import numpy as np
root=Path(__file__).resolve().parent
obs=root/'observations'
out=Path(sys.argv[2] if len(sys.argv)>2 else 'replayed')
out.mkdir(exist_ok=True,parents=True)
def read(file):
    with (obs/(file+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(name,rows):
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for r in rows:w.writerow({k:round(v,5) if isinstance(v,float) else v for k,v in r.items()})
def avg(a,b,k):return (float(a[k])+float(b[k]))/2
path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()=='f8d7578469431eb6bcb2b4e398213b9871d469d85ca0a666b631b9d43f0f9cbd'
im=Image.open(path).convert('RGB')
green=np.asarray(im)[:,:,1]
qa=im.copy()
pen=ImageDraw.Draw(qa,'RGBA')
l1,l2=read('proseread'),read('secondlines')
m1,m2=[[x for x in read(s) if x['kind']=='mark'] for s in ('markread','secondmarks')]
zl=json.loads((obs/'zl.json').read_text(encoding='utf8'))
prior=read('prior')
mr=read('marginal_readings')
n=len(l1)
assert n==len(l2)==len(zl)==len(prior) and len(m1)==len(m2)
forms=[r['tokens'] for r in zl]
vocab=Counter(t for line in forms for t in set(line))
start,end=[Counter(t[i] for t in forms) for i in (0,-1)]
rows={}
for i,(p,q,r) in enumerate(zip(l1,l2,zl),1):
    assert int(p['row'])==int(q['row'])==i
    x0,x1=[avg(p,q,k) for k in ('x0','x1')]
    yl,yr=float(p['y_left']),float(p['y_right'])
    y=avg(p,q,'y_left')
    w=x1-x0
    a=dict(row=i,role='opening' if i==1 else 'closing' if i==n else 'interior',
       near_end=min(i-1,n-i),left_body_y=y,
       advance_px=y-rows[i-1]['left_body_y'] if i>1 else None,
       x0=x0,x1=x1,span_px=w,chord_px=(w*w+(yr-yl)**2)**.5,
       span1_px=float(p['x1'])-float(p['x0']),span2_px=float(q['x1'])-float(q['x0']),
       runway_px=2500-x0,right_free_px=2500-x1,
       decorated=int(i==1),obstacle=0)
    X=np.arange(round(x0),round(x1)+1)
    Y=np.rint(np.linspace(yl,yr,len(X))).astype(int)
    band=green[Y[:,None]+np.arange(-16,17),X[:,None]]
    for t in (135,120,150):
        dark=(band<t).sum(axis=1)>=2
        idx=np.flatnonzero(dark)
        j=int(np.argmax(np.diff(idx)))
        a['ink_columns_'+str(t)]=len(idx)
        a['max_gap_'+str(t)]=int(idx[j+1]-idx[j]-1)
        if t==135:
            a['gap_x0']=int(X[idx[j]]+1)
            a['gap_end_exclusive']=int(X[idx[j+1]])
            for k in (-16,16):pen.line((X[0],Y[0]+k,X[-1],Y[-1]+k),fill=(0,80,200,160),width=2)
            pen.line((X[idx[j]],Y[idx[j]],X[idx[j+1]],Y[idx[j+1]]),fill=(255,0,0,200),width=5)
    a.update(photo_opening=p['opening'],photo_closing=p['closing'],photo_features=p['features'],
             photo_interruption=p['interruption'],photo_confidence=p['confidence'],second_read=q['remarks'])
    toks=forms[i-1];count=len(toks)
    neighbors=set(t for j in (i-1,i+1) if 1<=j<=n for t in forms[j-1])
    length=sum(map(len,toks))
    a.update(locus=r['locus_id'],zl_raw=r['raw'],step4a=' '.join(toks),tokens=count,chars=length,
       mean_len=length/count,first=toks[0],last=toks[-1],first_len=len(toks[0]),last_len=len(toks[-1]),
       first_recurrent=int(start[toks[0]]>1),last_recurrent=int(end[toks[-1]]>1),
       distinct=len(set(toks)),extra_repeats=count-len(set(toks)),
       line_only_share=sum(vocab[t]==1 for t in toks)/count,
       neighbor_share=sum(t in neighbors for t in toks)/count,
       repeated=' '.join(t+'*'+str(v) for t,v in Counter(toks).items() if v>1),
       shared_with_neighbor=' '.join(t for t in toks if t in neighbors))
    rows[i]=a
qa.crop((250,125,2420,1895)).resize((1302,1062)).save(out/'spacing_check.jpg',quality=86)
C=[]
for j,(a,b) in enumerate(zip(m1,m2),1):
    assert a['id']==b['id']
    y=avg(a,b,'y_anchor')
    dist=lambda i:abs(y-rows[i]['left_body_y'])
    first,second=sorted(rows,key=dist)[:2]
    votes=[min(rows,key=lambda i:abs(float(m['y_anchor'])-float(l[i-1]['y_left']))) for m in (a,b) for l in (l1,l2)]
    advantage=dist(second)-dist(first)
    uncertain=len(set(votes))>1 or advantage<10
    readings={t['source']:t['entry'] for t in mr if int(t['number_within_register'])==j}
    box={k:f(int(a[k]),int(b[k])) for k,f in [('x0',min),('y0',min),('x1',max),('y1',max)]}
    C.append(dict(mark=a['id'],**box,anchor=y,row=first,role=rows[first]['role'],body_y=rows[first]['left_body_y'],
         mark_minus_body_y=y-rows[first]['left_body_y'],next_row=second,next_distance=dist(second),distance_advantage=advantage,
         reader_pairs=' '.join(map(str,votes)),confidence='ambiguous' if uncertain else 'high' if advantage>=20 else 'moderate',
         approx_clearance_px=rows[first]['x0']-box['x1'],shape=a['shape'],tone=a['tone'],notes=a['notes'],second_read=b['remarks'],
         prior_row=int([p for p in prior if p['prior_marked']=='1'][j-1]['prior_text_row_1based']),
         marginal_locus=next(t['locus'] for t in mr if int(t['number_within_register'])==j and t['source']=='ZL3b-n.txt'),
         prose_locus=rows[first]['locus'],**readings))
save('crosswalk',C)
print([(c['mark'],c['row'],c['next_row'],c['distance_advantage'],c['confidence']) for c in C])
ids=[c['row'] for c in C]
assert ids==sorted(set(ids))
cases={'nearest':ids}
for c in C:
    if c['confidence']=='ambiguous':
        alt=[v if v!=c['row'] else c['next_row'] for v in ids]
        if alt==sorted(set(alt)):cases[c['mark']+'_to_'+str(c['next_row'])]=alt
for i,r in rows.items():
    mark=next((c for c in C if c['row']==i),None)
    r.update(mark=mark['mark'] if mark else '',confidence=mark['confidence'] if mark else '',
             alternate_candidate=' '.join(c['mark'] for c in C if c['confidence']=='ambiguous' and c['next_row']==i),
             prior_marked=prior[i-1]['prior_marked'])
    assert r['locus'].split(',')[0]==prior[i-1]['prior_ZL_text_locus']
save('lines',list(rows.values()))
keys=['row','near_end','advance_px','span_px','chord_px','span1_px','span2_px','runway_px','right_free_px',
      'ink_columns_135','max_gap_135','ink_columns_120','max_gap_120','ink_columns_150','max_gap_150',
      'decorated','obstacle','tokens','chars','mean_len','first_len','last_len','first_recurrent','last_recurrent',
      'distinct','extra_repeats','line_only_share','neighbor_share']
def split(sel,k,interior=False):
    return [[r[k] for i,r in rows.items() if (i in sel)==flag and r[k] is not None
             and (not interior or i not in (1,n))] for flag in (True,False)]
def diff(a,b):return mean(a)-mean(b)
def pooled(sel):
    return Counter(t for i in sel for t in forms[i-1])
comparisons=[]; offsets=[]; edge=[]; pool=[]; local=[]
for label,selected in cases.items():
    M=set(selected);U=set(rows)-M
    placements={d:{i+d for i in M} for d in range(1-min(M),n-max(M)+1)}
    for d,g in placements.items():
        offsets.append(dict(assignment=label,offset=d,marked_rows=' '.join(map(str,sorted(g))),
                            **{k:diff(*split(g,k)) for k in keys}))
    for k in keys:
        a,b=split(M,k)
        v=diff(a,b); deltas=[diff(*split(g,k)) for g in placements.values()]
        contrasts=[]
        for i in selected:
            ns=[j for j in (i-1,i+1) if j in U and rows[j][k]!=None]
            if ns and rows[i][k]!=None:
                delta=rows[i][k]-mean(rows[j][k] for j in ns)
                contrasts.append(delta)
                local.append(dict(assignment=label,metric=k,row=i,neighbors=' '.join(map(str,ns)),difference=delta))
        mid=split(M,k,True)
        comparisons.append(dict(assignment=label,metric=k,n_M=len(a),n_U=len(b),mean_M=mean(a),mean_U=mean(b),
            M_minus_U=v,median_M=median(a),median_U=median(b),min_M=min(a),max_M=max(a),min_U=min(b),max_U=max(b),
            disjoint_ranges=int(max(a)<min(b) or max(b)<min(a)),local_difference=mean(contrasts),
            local_positive=sum(x>0 for x in contrasts),local_zero=contrasts.count(0),local_negative=sum(x<0 for x in contrasts),
            interior_difference=diff(*mid),interior_n_M=len(mid[0]),interior_n_U=len(mid[1]),
            as_large_absolute=sum(abs(d)>=abs(v)-1e-10 for d in deltas),placements=len(placements),
            shift_low=min(deltas),shift_high=max(deltas)))
    for field in ('first','last'):
        for t in sorted({r[field] for r in rows.values()}):
            edge.append(dict(assignment=label,field=field,form=t,marked=sum(rows[i][field]==t for i in M),
                    unmarked=sum(rows[i][field]==t for i in U),rows=' '.join(str(i) for i in rows if rows[i][field]==t)))
    pm,pu=pooled(M),pooled(U)
    pool.append(dict(assignment=label,marked_tokens=pm.total(),unmarked_tokens=pu.total(),marked_types=len(pm),
        unmarked_types=len(pu),common_types=len(pm.keys() & pu.keys()),marked_only_types=len(pm.keys()-pu.keys()),
        unmarked_only_types=len(pu.keys()-pm.keys())))
for name,rr in [('comparison',comparisons),('shifts',offsets),('edge_forms',edge),('vocabulary',pool),('local',local)]:
    save(name,rr)
