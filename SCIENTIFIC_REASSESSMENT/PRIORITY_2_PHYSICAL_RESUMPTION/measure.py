"""Reconstruct admission and support from masked measurements alone."""
from plates import *
from collections import Counter
from itertools import combinations

TOL=dict(N=15,F=15,R=40,H=6,dy=15,pitch=20)
def readers():
    x=[]
    for k in 'AB':
        z=read('geometry_'+k+'.csv')
        assert len(z)==36 and set(v['panel'] for v in z)==set(v['panel'] for v in read('key.csv'))
        for a in z:
            for f in list(TOL)+['T']:a[f]=int(a[f]) if a[f] else None
        x.append({v['panel']:v for v in z})
    return x

def check(row,a,b,m):
    issues=[]
    if any(v['geometry']=='reject' for v in (a,b)):issues.append('rejected outline')
    if any(v['approach'] in ('none','short') for v in (a,b)):issues.append('absent or remote approach')
    if issues:return 'excluded',' | '.join(issues)
    if any(v['approach']=='cut' for v in (a,b)):return 'cut','contact or clipped approach'
    if any(v['geometry']!='good' for v in (a,b)): issues.append('outline uncertain')
    if any(v['approach']!='clear' for v in (a,b)):issues.append('approach uncertain')
    if a['kind']!=b['kind'] or a['kind'] not in ['plant','edge','gutter']:issues.append('limit unresolved')
    for f,d in TOL.items():
        if a[f] is None or b[f] is None:issues.append('missing '+f)
        elif abs(a[f]-b[f])>d:issues.append('disagree '+f)
    if any(v['T'] is None for v in (a,b)):issues.append('missing T')
    if issues:return 'uncertain',' | '.join(issues)
    for v in (a,b):
        if not (0<=v['N']<v['F']<v['R'] and v['T']<0):issues.append('unsafe projection')
        x=(int(row['curtain'])+(v['N']+v['F'])/2)/int(m['width'])
        if not .36<=x<=.80:issues.append('axis outside screen')
        if v['N']-v['T']>4*v['H']:issues.append('remote')
        if v['R']-v['F']<3*v['H']+10:issues.append('entrance lacks guard')
        if abs(v['dy'])>25 or v['H']>34 or v['pitch']<=0:issues.append('row or scale')
    if issues:return 'excluded',' | '.join(sorted(set(issues)))
    return 'admitted','both masked readings qualify'

def build():
    A,B=readers()
    cal={r['id']:r for r in read('controls.csv')}
    src={v['page']:v for v in read('sources.csv')}
    test=[];out=[];targets=[]
    for r in sorted(read('key.csv'),key=lambda x:x['id']):
        p=r['panel']; a,b=A[p],B[p]; k=r['id']; c=int(r['curtain']);y=int(r['y']);m=src[r['page']]
        if k in cal:
            z=cal[k]
            t=dict(id=k,panel=p,span='short' if int(z['end'])-int(z['far'])<750 else 'long',key=z['key'])
            for name,w in [('A',a),('B',b)]:
                bad=[]
                if w['geometry']!='good':bad.append(w['geometry'])
                if w['kind']!=z['kind']:bad.append('kind')
                for f,g in [('N','near'),('F','far'),('R','end'),('H','H')]:
                    err=None if w[f] is None else (0 if f=='H' else c)+w[f]-int(z[g])
                    t[name+'_'+f+'_error']=err
                    if err is None or abs(err)>TOL[f]:bad.append(f)
                t[name+'_check']=' '.join(bad) or 'ok'
            t['both_geometry']=int(t['A_check']==t['B_check']=='ok')
            test.append(t)
            F,R,h,Y=int(z['far']),int(z['end']),int(z['H']),y
        else:
            status,why=check(r,a,b,m)
            u=dict(id=k,panel=p,page=r['page'],sheet=m['sheet'],y=y,curtain=c,status=status,reason=why,limit='',N='',F='',R='',H='',center_y='',gap_H='',W_H='',pitch='')
            out.append(u)
            if status!='admitted':continue
            mean=lambda f:(a[f]+b[f])/2
            F,R,h,Y=c+mean('F'),c+mean('R'),mean('H'),y+mean('dy')
            u.update(limit=a['kind'],N=c+mean('N'),F=F,R=R,H=h,center_y=Y,gap_H=round((mean('N')-mean('T'))/h,3),W_H=round((R-F)/h,3),pitch=mean('pitch'))
        assert abs(Y-y)+h<=76 and F>=c and F+3*h<=R
        targets.append(dict(id=k,page=r['page'],F=F,R=R,H=h,Y=Y))
    targets.sort(key=lambda r:hashlib.sha256(('entrance2'+r['id']).encode()).hexdigest())
    for i,r in enumerate(targets):r['view']=f'V{i+1:02}'
    write('projection_check.csv',test);write('admission.csv',out);write('entrances.csv',targets)
    print('geometry',sum(z['both_geometry'] for z in test),'/8')
    print('pilot',Counter(r['status'] for r in out))
    print('plant-limit pair upper bound',sum(i//2 for i in Counter(r['page'] for r in out if r['limit']=='plant').values()))
    for u in out:
        if u['status']=='admitted':print(u)
if __name__=='__main__':build()
