"""MAP-0 §§2.2 and 3 for two-tone, run-length encoded synthetic columns only."""
import json,math
def area(runs): return sum(b-a for a,b in runs)
def bands(slabs):
    groups=[]
    for t,b,r in slabs:
        if not groups or t-groups[-1][-1][1]>2: groups.append([])
        groups[-1].append((t,b,r))
    return [([min(s[2][0][0] for s in g),g[0][0],max(s[2][-1][1] for s in g),g[-1][1]],g) for g in groups]
def intersects(a,b): return min(a[3],b[3])>max(a[1],b[1])
def ratio(a,b,d):
    return (min(a[d+2],b[d+2])-max(a[d],b[d]))/(max(a[d+2],b[d+2])-min(a[d],b[d]))
def point(box,slabs,j):
    l,t,r,b=box
    h=b-t
    x0,x1=l+(r-l)*j//3,l+(r-l)*(j+1)//3
    # Include precisely the centres in [t+h/4,t+3h/4).
    y0,y1=t+math.ceil(h/4-0.5),t+math.ceil(3*h/4-0.5)
    count=0
    best=None
    for top,end,runs in slabs:
        u,v=max(y0,top),min(y1,end)
        if v<=u: continue
        y=min(max((t+b-1)//2,u),v-1)
        for a,z in runs:
            a,z=max(x0,a),min(x1,z)
            if z<=a: continue
            count+=(z-a)*(v-u)
            x=min(max((x0+x1-1)//2,a),z-1)
            val=((2*x+1-x0-x1)**2+(2*y+1-t-b)**2,2*y+1,2*x+1)
            best=min(best,val) if best else val
    return [best[2],best[1]] if best and count*25>=h*h else None
def detect(image):
    w,height,slabs=image
    prior=0
    for t,b,r in slabs:
        assert prior<=t<b<=height and 0<=r[0][0]<r[-1][1]<=w
        prior=b
        # Each solid run slab alone has >=9 pixels. No connected component can be smaller.
        assert all((z-a)*(b-t)>=9 for a,z in r)
        assert all(v[1]<s[0] for v,s in zip(r,r[1:]))
    total=w*height
    ink=sum((b-t)*area(r) for t,b,r in slabs)
    paper=40 if ink*10>=9*total else 230
    if paper<100: return ['paper',[]]
    masks=[[s for s in slabs if 40<=paper-cut] for cut in (45,65)]
    assert masks[0]==masks[1]
    # An independently declared complete one-panel, one-column scan.
    stripes=sorted((a,b) for _,_,runs in masks[0] for a,b in runs)
    end=0
    for a,b in stripes:
        if end and 1000*(a-end)>=35*w: return ['gutter',[]]
        end=max(end,b)
    a,b=map(bands,masks)
    result=[]
    if not a: return ['empty',[]]
    for i,(box,g) in enumerate(a):
        peers=[z for z,_ in b if intersects(box,z)]
        if len(peers)!=1 or sum(intersects(peers[0],z) for z,_ in a)!=1: return ['link',[]]
        peer=peers[0]
        if ratio(box,peer,0)<0.90 or ratio(box,peer,1)<0.85: return ['weak',[]]
        assert box==peer
        l,t,r,y=box
        h=y-t
        before=t-(a[i-1][0][3] if i else 0)
        after=(a[i+1][0][1] if i+1<len(a) else height)-y
        pts=[point(box,g,j) for j in range(3)]
        ok=(8<=h<=512 and r-l>=8*h and l>0 and r<w and
            4*min(before,after)>=h and all(pts) and len(set(map(tuple,pts)))==3)
        result.append([box,pts,ok])
    return ['mapped',result]
with open('/pixels') as source,open('/out/bands','x') as dest:
    for line in source:
        key,image=json.loads(line)
        dest.write(json.dumps([key,detect(image)],separators=(',',':'))+'\n')
