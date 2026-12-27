"""Blind image measurements for paired vertical stems and their upper junction."""
import csv
import glob
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw
CX, CY = 50, 108

def crops(rows):
    for page in sorted(set(r["page"] for r in rows)):
        with Image.open(glob.glob(f"images/MS408_{page}_*.tif")[0]) as im:
            for r in rows:
                if r["page"]==page:
                    x, y = round(float(r['x'])), round(float(r['y']))
                    crop = im.crop((x-CX, y-CY, x+CX, y+22))
                    yield int(r["id"]), x, y, crop

def measure(crop):
    raw = np.array(crop, dtype='f')[:,:,1]
    raw=ndi.gaussian_filter(raw,.58)
    p, bg = np.percentile(raw[CY-70:CY+8,22:78],[3,70])
    ink = np.clip(((bg-raw)/max(bg-p,25)-.16)*1.4,0,1).astype('f')
    # Compare vertical profiles at several slants. Each slope represents
    # dx/dy, horizontal displacement in pixels per pixel of descent.
    slants=np.arange(-.4,.201,.05,dtype='f')
    profile=ndi.gaussian_filter1d(ink,1,axis=1)
    X=np.arange(100)[None,None,:]
    Y=np.arange(len(raw))[None,:,None]
    xs=X+(Y-CY+20)*slants[:,None,None]
    x0=np.floor(xs).astype(int)
    delta=(xs-x0).astype('f')
    x0=np.clip(x0,0,98)
    track=profile[Y,x0]*(1-delta)+profile[Y,x0+1]*delta
    sides=(np.roll(track,5,axis=2)+np.roll(track,-5,axis=2))/2
    energy=track-.32*sides
    integ=np.pad(energy.cumsum(axis=1),((0,0),(1,0),(0,0)))
    # The endpoint is the first background sample after a stem. Locate it
    # from the transition in the ink profile, with a weak centering prior.
    ends=np.arange(CY-14,CY+12)
    edge=(2*integ[:,ends]-integ[:,ends-6]-integ[:,ends+6])/6
    endpoint_score=edge-.014*abs(ends[None,:,None]-CY+3)+.05*integ[:,ends]
    best_end=ends[endpoint_score.argmax(axis=1)]
    axis=np.arange(100)[None,:]
    axis_s=np.arange(len(slants))[:,None]
    endval=integ[axis_s,best_end,axis]
    step=edge[axis_s,best_end-ends[0],axis]
    # A trial row is evaluated against all possible pairs of slanted
    # upright strokes. Reward sustained ink and a distinct lower edge.
    by=np.arange(7,CY-11)
    n=best_end[:,None,:]-by[None,:,None]-2
    avg=(endval[:,None,:]-integ[:,by+2,:])/np.maximum(1,n)
    upper=(integ[:,by,:]-integ[:,by-6,:])/6
    score=avg+.13*upper+.17*step[:,None,:]-.005*abs(best_end[:,None,:]-CY+3)
    score[n<8]=-1
    # Reindex at each bridge row in image coordinates.
    xx=np.arange(100)[None,None,:]-np.rint((by[None,:,None]-CY+20)*slants[:,None,None]).astype(int)
    xx=np.clip(xx,0,99)
    values=np.take_along_axis(score,xx,axis=2)
    s=values.argmax(axis=0)
    foot=best_end[s,xx[s,np.arange(len(by))[:,None],np.arange(100)]]
    strength=values.max(axis=0)
    left=np.arange(22,58)[:,None]
    right=left+np.arange(9,28)
    a,b=strength[:,left],strength[:,right]
    fa,fb=foot[:,left],foot[:,right]
    # Match a horizontal bridge inside the gap, contrasting its centre
    # with the same interval five pixels above and below.
    band=ndi.gaussian_filter1d(ink,.78,axis=0)
    cs=np.pad(band.cumsum(axis=1),((0,0),(1,0)))
    bar=(cs[:,right-3]-cs[:,left+4])/(right-left-7)
    link=bar[by]-.36*(bar[by+5]+bar[by-5])
    pos=abs((left+right)/2-CX)
    pair=a+b+.55*np.minimum(a,b)+.68*link-.014*abs(fa-fb)-.012*pos-.008*abs(right-left-15)
    # A gallows extends above its bridge at both ends. This prevents
    # spurious matches to round neighbouring signs and plain letter tops.
    reach=np.take_along_axis(upper,xx,axis=2)[s,np.arange(len(by))[:,None],np.arange(100)]
    pair+=.25*np.minimum(reach[:,left],reach[:,right])
    # Penalize body-text loops whose top lies very near the anchor.
    pair-=.16*np.maximum(0,by[:,None,None]-(CY-23))
    pair-=.20*abs(s[:,left].astype(float)-s[:,right])*.05
    i,j,k=np.unravel_index(np.argmax(pair),pair.shape)
    l=int(left[j,0]); r=int(right[j,k]); y=int(by[i])
    def bottom(x):
        slope=slants[s[i,x]]
        f=int(foot[i,x])
        return x+(f-y)*slope, f-.5
    lx,ly=bottom(l); rx,ry=bottom(r)
    baseline=(ly+ry)/2
    profile_bar=bar[y-4:y+5,j,k]
    weights=np.maximum(profile_bar-.16,0)*np.array([.25,.5,1,1,1,1,1,.5,.25])
    center=y+(weights@np.arange(-4,5))/(weights.sum()+1.e-6)
    lower=min(a[i,j,0],b[i,j,k])
    conf=pair[i,j,k]
    barink=bar[y,j,k]
    def support(x,fy):
        xx0=xx[s[i,x],i,x]
        tr=track[s[i,x],:,xx0]
        body=tr[y+2:int(fy)]
        return (np.percentile(body,15) if body.size else 0), np.mean(tr[y-6:y])
    left_support,left_top=support(l,ly)
    right_support,right_top=support(r,ry)
    support_min=min(left_support,right_support)
    top_support=min(left_top,right_top)
    good=(lower>.54 and barink>.29 and conf>2.45 and abs(ly-ry)<=11 and 5<=rx-lx<=32
          and support_min>.30 and top_support>.25)
    return dict(bridge=round(baseline-center,2) if good else '', baseline=baseline,bridge_y=round(center,2),
                left_x=l,right_x=r,left_foot_x=round(float(lx),2),right_foot_x=round(float(rx),2),
                left_foot_y=ly,right_foot_y=ry, pair_score=round(float(conf),3),weak_stem=round(float(lower),3),bar_ink=round(float(barink),3),support_min=round(float(support_min),3),top_support=round(float(top_support),3))

def process(rows):
    out={}
    for i,x,y,crop in crops(rows):
        m=measure(crop)
        for key in ['baseline','bridge_y','left_foot_y','right_foot_y']:
            m[key]=round(m[key]+y-CY,2)
        for key in ['left_x','right_x','left_foot_x','right_foot_x']:
            m[key]=round(m[key]+x-CX,2)
        out[i]=dict(id=i,**m)
    return out

def diagnostic(rows,out,name,ncols=12):
    canvas=Image.new('RGB',(100*ncols,(CY+22)*((len(rows)+ncols-1)//ncols)))
    order={int(v['id']):n for n,v in enumerate(rows)}
    for i,x,y,crop in crops(rows):
        m=out[i]
        d=ImageDraw.Draw(crop)
        c='#00ffff' if m['bridge']!='' else '#ff4040'
        y0=m['bridge_y']-y+CY
        d.line((m['left_x']-x+CX,y0,m['right_x']-x+CX,y0),fill=c)
        for side in ['left','right']:
            xf=m[side+'_foot_x']-x+CX; yf=m[side+'_foot_y']-y+CY
            d.line((xf-3,yf,xf+3,yf),fill=c)
        d.text((0,0),str(i),fill='black')
        label = f"{m['bridge']:.1f} px" if m['bridge']!='' else 'rejected'
        d.text((0,CY+8),label,fill='black')
        canvas.paste(crop,(order[i]%ncols*100,order[i]//ncols*(CY+22)))
    canvas.save(name)

if __name__=='__main__':
    rows=list(csv.DictReader(open('work/anchors.csv')))
    out=process(rows)
    Path("results").mkdir(exist_ok=True)
    with open("results/height.csv","w") as f:
        writer=csv.DictWriter(f,fieldnames=list(next(iter(out.values()))))
        writer.writeheader()
        writer.writerows(out[i] for i in sorted(out))
    print(len(out),sum(v["bridge"]!="" for v in out.values()))
    diagnostic(rows[::10],out,'results/height_sample.png',ncols=10)
