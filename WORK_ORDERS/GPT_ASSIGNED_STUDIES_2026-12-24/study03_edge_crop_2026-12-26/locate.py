"""Anonymous offline worker. Input is a directory of verified original scan bytes only."""
import ctypes as C,hashlib,json
from pathlib import Path
import numpy as np
lib=C.CDLL('/lib/native.so')
lib.decode.argtypes=[C.c_char_p,C.c_void_p,C.c_void_p]
lib.clean.argtypes=[C.c_void_p,C.c_int,C.c_int]
def runs(a):
    ix=np.flatnonzero(np.diff(np.r_[False,a,False])).tolist()
    return list(zip(ix[::2],ix[1::2]))
def dark(y,p,k):
    a=np.pad((y<=p-k).astype(np.uint8),1)
    assert lib.clean(a.ctypes.data,a.shape[1],a.size)==0
    return a[1:-1,1:-1]!=0
def cuts(m):
    w=m.shape[1]
    return [(l+r)//2 for l,r in runs(~m.any(0)) if l>0 and r<w and (r-l)*1000>=35*w]
def boxes(m):
    spans=[]
    for t,b in runs(m.any(1)):
        if spans and t-spans[-1][1]<=2:spans[-1][1]=b
        else:spans.append([t,b])
    result=[]
    for t,b in spans:
        xs=np.flatnonzero(m[t:b].any(0))
        result.append([int(xs[0]),t,int(xs[-1]+1),b])
    return result
def join(a,b):
    if not a or len(a)!=len(b):return []
    out=[]
    for i,(v,w) in enumerate(zip(a,b)):
        if i and (v[1]<b[i-1][3] or w[1]<a[i-1][3]):return []
        u=[min(v[0],w[0]),min(v[1],w[1]),max(v[2],w[2]),max(v[3],w[3])]
        for j,pct in [(0,90),(1,85)]:
            if 100*(min(v[j+2],w[j+2])-max(v[j],w[j]))<pct*(u[j+2]-u[j]):return []
        out.append(u)
    return out
def point(mask,l,r,t,b):
    h=b-t
    lo=t+(h+1)//4
    hi=t+(3*h+1)//4
    y,x=np.nonzero(mask[lo:hi,l:r])
    if 25*len(y)<h*h:return None
    x+=l;y+=lo
    j=np.argmin((2*x+1-l-r)**2+(2*y+1-t-b)**2)
    return [2*int(x[j])+1,2*int(y[j])+1]
def slots(a,b,rects):
    result=[]
    height,width=a.shape
    common=a&b
    for i,box in enumerate(rects):
        l,t,r,z=box
        h=z-t
        good=(8<=h<=512 and r-l>=8*h and l>0 and r<width
              and 4*(t-(rects[i-1][3] if i else 0))>=h
              and 4*((rects[i+1][1] if i+1<len(rects) else height)-z)>=h)
        pts=[]
        if good:
            div=[l+j*(r-l)//3 for j in range(4)]
            pts=[point(common,x,y,t,z) for x,y in zip(div,div[1:])]
            good=all(pts)
        result.append([box,pts,good])
    return result
def inset(y,p):
    # Each row runs from this edge inward. Limit the search to its outer sixth.
    depth=y.shape[1]//6
    k=min(24,depth)
    if not k:return np.zeros(len(y),dtype=np.int32)
    bright=y[:,:depth]>p-45
    c=np.pad(np.cumsum(bright,axis=1,dtype=np.int32),((0,0),(1,0)))
    ok=8*(c[:,k:]-c[:,:-k])>=7*k
    start=np.where(ok.any(1),ok.argmax(1),depth)
    window=np.lib.stride_tricks.sliding_window_view(np.pad(start,15,mode='edge'),31)
    return np.partition(window,15,axis=1)[:,15]
def interior(y,p):
    h,w=y.shape
    guard=(6*min(h,w)+999)//1000
    r,c=np.ogrid[:h,:w]
    keep=(c>=inset(y,p)[:,None]+guard)
    keep&=c<w-inset(y[:,::-1],p)[:,None]-guard
    keep&=r>=inset(y.T,p)[None,:]+guard
    keep&=r<h-inset(y.T[:,::-1],p)[None,:]-guard
    return keep
def process(path):
    tags=(C.c_uint32*10)()
    name=bytes(path)
    rc=lib.decode(name,tags,None)
    result={'tags':list(tags),'frame':['format',[]],'ncol':None}
    if rc<0:raise ValueError(('decode',rc))
    if rc:return result
    w,h=tags[0:2]
    a=np.empty((h,w),np.uint8)
    assert lib.decode(name,tags,a.ctypes.data)==0
    y=[a,a[:,::-1],a[::-1,::-1],a[::-1],a.T,a.T[:,::-1],a.T[::-1,::-1],a.T[::-1]][tags[7]-1]
    return locate(y,result,path)
def locate(y,result,path=None):
    n=y.size
    p=int(np.partition(y.ravel(),(9*n-1)//10)[(9*n-1)//10])
    result['P']=p
    if p<100:
        result['frame']=['paper',[]]
        return result
    inside=interior(y,p)
    result['interior_pixels']=int(inside.sum())
    y=np.where(inside,y,np.uint8(255))
    lo,hi=[dark(y,p,k) for k in (45,65)]
    result['mask_digests']=[hashlib.sha256(np.packbits(m).tobytes()).hexdigest() for m in (lo,hi)]
    # Raw projection counts are diagnostics only, even if gutters are unresolved.
    x1,x2=boxes(lo),boxes(hi)
    result['raw_counts']=[len(x1),len(x2)]
    gates=[cuts(m) for m in (lo,hi)]
    result['cuts']=gates
    if gates[0]!=gates[1]:
        result['frame']=['unresolved_gutter',[]]
        return result
    edges=[0,*gates[0],y.shape[1]]
    if any(10*(v-u)<y.shape[1] for u,v in zip(edges,edges[1:])):
        result['frame']=['unresolved_gutter',[]]
        return result
    result['ncol']=len(edges)-1
    if result['ncol']>1:
        result['frame']=['side_by_side',[]]
        return result
    result['bounds']=[x1,x2]
    rects=join(x1,x2)
    if not rects:
        result['frame']=['no_unique_bands',[]]
    else:
        result['frame']=['mapped',slots(lo,hi,rects)]
    # Keep unassigned foreground as a restricted binary mask, including removed specks.
    residual=(y<=p-45)
    for l,t,r,z in rects:
        residual[t:z,l:r]&=~lo[t:z,l:r]
    payload=np.packbits(residual).tobytes()
    result['unassigned_sha256']=hashlib.sha256(payload).hexdigest()
    if path is not None:
        with open('/out/'+path.name+'.bits','xb') as f:f.write(payload)
    return result
if __name__=='__main__':
    for path in sorted(Path('/images').iterdir()):
        with open('/out/'+path.name+'.json','x') as f:
            f.write(json.dumps(process(path),sort_keys=True,separators=(',',':'))+'\n')
