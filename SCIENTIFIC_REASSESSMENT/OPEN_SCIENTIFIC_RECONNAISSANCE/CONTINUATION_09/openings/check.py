"""Run with a folder containing the six original Yale scans named *[Yale ID].tif."""
import numpy as np, csv, hashlib, itertools, sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont
from pathlib import Path
# locus, image, y, split or None, following gap, o reference rectangle
spec=[
('f1r.20',1006076,2260,719,891,(806,2243,838,2277)),
('f68r1.1',1006196,454,519,597,(899,412,929,449)),
('f101r.4',1006249,2067,None,3432,(3324,2057,3349,2090)),
('f104r.9',1006256,770,None,600,(514,758,541,793)),
('f102v2.32',1006252,2531,814,1007,(913,2516,939,2546)),
('f76r.30',1006210,1533,437,552,(648,1516,672,1541))]
panel=Image.new('RGB',(720,6*147),'#f8f7f3')
d=ImageDraw.Draw(panel)
font=ImageFont.truetype('DejaVuSans.ttf',17)
results=[]
for idx,(name,n,y,i,j,box) in enumerate(spec):
    path=next(Path(sys.argv[1]).glob(f'*{n}.tif'))
    print(hashlib.sha256(path.read_bytes()).hexdigest(),n)
    im=Image.open(path)
    top=147*idx
    panel.paste(im.crop((j-355,y-61,j+185,y+70)),(165,top+7))
    d.text((15,top+43),name,fill='#14283c',font=font)
    for x,col in [(i,'#105f95'),(j,'#a13227')]:
        if x is not None:
            a=520+x-j
            d.rectangle((a-2,top+112,a+2,top+132),fill=col)
    im=im.convert('L')
    tile=im.crop((j-200,y-23,j+140,y+24))
    bg=int(np.percentile(tile,80))
    for med,cut,k,dy in itertools.product([0,3],[135,145,155,165,'bg25','bg35','bg45'],[2,3],[-4,0,4]):
        actual=cut if isinstance(cut,int) else bg-int(cut[2:])
        def arr(box):
            a=im.crop(box)
            if med:a=a.filter(ImageFilter.MedianFilter(med))
            return np.array(a)<=actual
        def gap(x,r=45):
            if x is None:return ''
            a=np.where(arr((x-r,y-15+dy,x+r,y+10+dy)).sum(0)>=k)[0]
            if not np.any(a<r) or not np.any(a>=r):return ''
            return int(min(a[a>=r])-max(a[a<r])-1)
        h=np.where(arr(box).sum(1)>=k)[0]
        height=int(np.ptp(h))+1 if len(h)>0 else 0
        b=gap(j)
        ext=gap(j,80)
        results.append([name,med,cut,k,dy,bg,actual,gap(i),b,ext,height,round(ext/height,3) if height and ext!='' else ''])
panel.save('following.jpg',quality=92)
with open('gaps.csv','w') as f:
    csv.writer(f,lineterminator='\n').writerows([['locus','median','cut','minimum','shift','p80','threshold','internal','following','wider_window','o_height','scaled_wider']]+results)
for a,b in zip(spec[::2],spec[1::2]):
    pairs=list(zip(*[[r for r in results if r[0]==s[0]] for s in [a,b]]))
    import collections
    for p,q in pairs:
        if p[1:5]==[0,155,3,0]: print(p,q,file=sys.stderr)
    for rel,shift in [(False,False),(False,True),(True,True)]:
        sub=[(u,v) for u,v in pairs if (type(u[2])==str)==rel and (shift or not u[4])]
        print(a[0],rel,shift,*[dict(collections.Counter('NA' if '' in [u[t],v[t]] else '+' if v[t]>u[t] else '-' if v[t]<u[t] else '=' for u,v in sub)) for t in (8,9,11)],file=sys.stderr)
