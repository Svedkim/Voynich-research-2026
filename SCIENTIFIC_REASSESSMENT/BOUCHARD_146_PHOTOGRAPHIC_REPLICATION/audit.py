"""Independent verification of Study 146 scores, draws and pairs. Run from the study folder."""
import csv, hashlib, io, math
from pathlib import Path
from collections import defaultdict
from statistics import fmean, median
import numpy as np

def read(name):
    path=Path(name+'.csv')
    raw=path.read_bytes()
    print(hashlib.sha256(raw).hexdigest(),path)
    return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
def result(name):
    return read('results/'+name)
def index(rows,key='id'):
    out={r[key]:r for r in rows}
    assert len(out)==len(rows)
    return out
def blind(rows,seed):
    return {str(i+1):rows[j] for i,j in enumerate(np.random.RandomState(seed).permutation(len(rows)))}
def group(rows,key):
    d=defaultdict(list)
    for r in rows: d[r[key]].append(r)
    return d
def ck(x,y):
    assert math.isclose(float(x),float(y),rel_tol=1e-8,abs_tol=1e-8),(x,y)
print(hashlib.sha256(Path('analysis.py').read_bytes()).hexdigest(),'analysis.py')
lines=blind(read('input/lines'),14651)
ends=index(result('endpoints'),'line_id')
assert set(lines)==set(ends)
for k,r in lines.items():
    r.update(ends[k])
    r['upper']=None if r['confidence']=='reject' or not r['end_read'] else float(r['end_read'])
targets=blind(read('input/sites'),14652)
orig=index(read('input/obs'),'word_id')
a=index(result('reader_a'))
b=index(result('reader_b'))
h=index(result('ruler1')+result('ruler2'))
c=index(result('height'))
assert set(targets)==set(a)==set(b)==set(h)==set(c)
for k,r in targets.items():
    o=orig[r['word_id']]
    assert all(o[v]==r[v] for v in r)
    u,v=a[k]['read_a'],b[k]['read_b']
    r['a']={'p':1,'f':1,'S':1,'k':0,'t':0,'D':0}.get(u)
    r['b']={'S':1,'D':0}.get(v)
    r['form']=r['a'] if r['a']==r['b'] else None
    r['type']=u if r['form'] is not None and u in ['p','f','k','t'] else None
    mag=float(h[k]['total'] or 0)
    r['visual']=mag if mag>0 and r['type'] else None
    r['cross']=float(c[k]['bridge']) if r['type'] in ['k','t'] and c[k]['bridge'] else None
    r['height']=float(o['height'])
    r['reference']=int(o['glyph'] in ['p','f'])
    r['x']=float(r['x'])
    r['glyph']=o['glyph']
ts=group(targets.values(),'loc')
ref=result('tests')
sides=result('sides')
pairs=result('pairs')
found=[]
for test in ref:
    spec,m=test['analysis'],test['outcome']
    if spec not in ('new','published_inputs','individual','buffer40','buffer80','high_only','omit_two','previous','next','exploratory_line_trend'):continue
    old=spec=='published_inputs'
    magnitude=m in ('visual','cross','height')
    radius={'buffer40':40,'buffer80':80}.get(spec,60)
    def zone(dx):return 1 if dx>=radius else -1 if dx<=-radius else 0
    chosen=[r for r in lines.values() if (old or r['upper'] is not None) and (spec!='high_only' or r['confidence']=='high') and (spec!='omit_two' or r['page'] not in ['f104r','f113r'])]
    rng=np.random.default_rng(146261215)
    null=np.zeros(19999)
    score=0
    sheets=defaultdict(float)
    z=[[],[],[]]
    locs=set()
    productive=0
    for page,rows in sorted(group(chosen,'page').items()):
        rows.sort(key=lambda r:float(r['top_y']))
        eps=np.array([float(r['end']) if old else r['upper'] for r in rows])
        if spec=='previous': eps=np.r_[eps[-1],eps[:-1]]
        if spec=='next': eps=np.r_[eps[1:],eps[0]]
        draws=rng.permuted(np.tile(eps,(len(null),1)),axis=1)
        typ='glyph' if old else 'type'
        if magnitude:
            bytype=group((t for r in rows for t in ts[r['loc']] if t[m]!=None),typ)
            means={g:fmean(math.log(t[m]) for t in rs) for g,rs in bytype.items()}
        page_score=0
        for i,r in enumerate(rows):
            valid=[t for t in ts[r['loc']] if t[m]!=None]
            if not valid:continue
            locs.add(r['loc'])
            y=[math.log(t[m])-means[t[typ]] if magnitude else t[m] for t in valid]
            res=np.subtract(y,fmean(y))
            if spec=='exploratory_line_trend' and len(valid)>1:
                x=np.array([t['x'] for t in valid]); x=x-x.mean()
                res-=x*(x@res)/(x@x)
            if np.ptp(y)>1e-10:productive+=1
            for t,u in zip(valid,res):
                x=t['x']
                expected=fmean(zone(x-e) for e in eps)
                actual=zone(x-eps[i])
                z[1+actual].append(t[m])
                if old:
                    o=orig[t['word_id']]
                    ck(o['expected'],expected); ck(o['side'],actual)
                    ck(o['height_residual' if magnitude else 'choice_residual'],u)
                page_score+=(actual-expected)*u
                delta=x-draws[:,i]
                null+=u*(np.where(delta>=radius,1,np.where(delta<=-radius,-1,0))-expected)
            if spec=='new' and magnitude:
                for g,rs in group(valid,typ).items():
                    left=[t[m] for t in rs if t['x']<=eps[i]-60]
                    right=[t[m] for t in rs if t['x']>=eps[i]+60]
                    if left and right:
                        ratio=median(right)/median(left)
                        p,=[p for p in pairs if p['loc']==r['loc'] and p['type']==g and p['measure']==m]
                        ck(p['ratio'],ratio)
                        found.append(p)
        s,=[s for s in sides if s['page']==page and s['analysis']==spec and s['outcome']==m]
        ck(s['contribution'],page_score)
        score+=page_score
        sheets[rows[0]['sheet']]+=page_score
    tail=int(np.count_nonzero(null>=score-1e-9))
    print(spec,m,round(score,8),tail,'nonconstant lines',productive)
    ck(score,test['score']); ck(tail,test['exceed']); ck((1+tail)/20000,test['p'])
    ck(len(chosen),test['pool']); ck(len(locs),test['lines']); ck(score-max(sheets.values()),test['min_leaveout'])
    ck(sum(v>1e-9 for v in sheets.values()),test['positive_sheets'])
    for vals,col in zip(z,('before','buffer','beyond')):
        ck(len(vals),test[col]);ck(median(vals) if magnitude else sum(vals),test['stat_'+col])
assert len(found)==len(pairs)
print('All tests passed')
