"""Sealed producer. Only two intensities. Each slab lists maximal ink runs [x0,x1)."""
import hashlib,json,math
from pathlib import Path
from numpy.random import Generator,PCG64,SeedSequence
def rnd(x): return math.floor(x+0.5)
def ink_runs(rects):
    runs=[]
    for l,r in rects:
        if runs and l<=runs[-1][1]:
            runs[-1][1]=max(runs[-1][1],r)
        else: runs.append([l,r])
    return runs
def scene(h,i):
    g=Generator(PCG64(SeedSequence([20261226,30,5,h,i])))
    rows=[]
    for n in range(10):
        g.integers(0,8,size=32) # independent hidden IDs, no trim or ID tabs
        x=2.0
        rects=[]
        for j in range(32):
            rects.append([rnd(h*x),rnd(h*(x+0.60))])
            if j<31:
                mu=0.70 if g.random()<0.20 else 0.14
                gap=g.normal(mu,0.06)
                while gap<=0: gap=g.normal(mu,0.06)
                x+=0.60+gap
        y=rnd(h*(2+2.5*n+(n>=6)))
        rows.append([y,y+h,ink_runs(rects)])
    return [max(row[2][-1][1] for row in rows)+2*h,rows[-1][1]+2*h,rows]
def box(row):
    t,b,r=row
    return [r[0][0],t,r[-1][-1],b]
def variants(h,orig,split,merge):
    w,height,rows=orig
    raster=[]
    supplied=[]
    for n,row in enumerate(rows,1):
        t,b,r=row
        l,_,x,_=box(row)
        if split and n==2:
            mid=(t+b)//2
            raster.extend([[t,mid-h//8,r],[mid+h//8,b,r]])
            supplied.extend([[l,t,x,mid],[l,mid,x,b]])
        else:
            raster.append(row)
            if n==merge:
                nt,nb,nr=rows[n]
                raster.append([b,nt,[[l,l+rnd(0.10*h)]]])
                supplied.append([l,t,max(x,nr[-1][1]),nb])
            elif not merge or n!=merge+1:
                supplied.append(box(row))
    return [w,height,raster],supplied
def emit(name,table):
    with open('/out/'+name,'x',encoding='utf8') as f:
        for key in sorted(table):
            f.write(json.dumps([key,table[key]],separators=(',',':'))+'\n')
data={k:{} for k in ('pixels','mock','keys','truth')}
for h in (32,128):
    for i in range(1,201):
        original=scene(h,i)
        for name,split,merge in [('clean',0,0),('split',1,0),('merge',0,3),
                                 ('both',1,3),('apart',1,7)]:
            image,tracks=variants(h,original,split,merge)
            for mode,value in (('pixels',image),('mock',tracks)):
                uid=hashlib.sha256(f'MAP0|A2|26|{h}|{i}|{name}|{mode}'.encode()).hexdigest()
                assert uid not in data['keys']
                data[mode][uid]=value
                data['keys'][uid]=list(range(1,11))
                data['truth'][uid]=[mode,h,i,name,original[2]]
for k,v in data.items(): emit(k,v)
