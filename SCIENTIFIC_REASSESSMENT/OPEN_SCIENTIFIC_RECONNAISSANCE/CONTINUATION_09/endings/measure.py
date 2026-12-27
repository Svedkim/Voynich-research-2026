"""Run python measure.py TIFF_DIRECTORY PACK.txt in this directory."""
from pathlib import Path
import sys, csv, re, hashlib, itertools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

def emit(name, rows):
    with open(name+'.csv','w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(rows)

base=Path(sys.argv[1])
pack=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
sources={}
for t in pack.decode().split('===== BEGIN SOURCE: ')[1:6]:
    d=sources[t.split()[0]]={}
    for row in t.splitlines():
        if m:=re.match(r'<(f\w+)\.(\d+),.P0>\s+(.+)',row):
            d[m[1],int(m[2])]=m[3].strip()
def clean(txt):
    return re.sub(r'<!.*?>|<\$>|<%>','',txt).strip()
def fields(txt):
    return re.split(r'\.|<->',txt)
def pen(txt):
    return (['']+fields(txt))[-2]
zl=next(iter(sources.values()))
D={k:clean(v) for k,v in zl.items()}
assert len(D)==3885
table=[['sheet','page','row','interruptions','ZL_g_or_m',*sources]]
for (p,n),s in D.items():
    if re.fullmatch('f(18|20|21|23)[rv]',p):
        table.append(['C2' if p[1:3] in ('18','23') else 'C4',p,n,s.count('<->'),
                      s[-1] if s.endswith(('g','m')) else '',*(d.get((p,n)) for d in sources.values())])
emit('sheets',table)
for sheet in ['C2','C4']:
    for gap in [False,True]:
        rows=[r for r in table[1:] if r[0]==sheet and bool(r[3])==gap]
        print(sheet,gap,len(rows),sum(r[4]=='g' for r in rows),sum(bool(r[4]) for r in rows))
for tag,pat in [('g','g$'),('lg','lg$'),('gm','[gm]$'),('lgm','l[gm]$')]:
    hits=[(p,n,s) for (p,n),s in D.items() if re.search(pat,s)]
    print(tag,len(hits),sum(pen(s)=='daiin' for p,n,s in hits))
    if tag=='lgm':
        emit('wide',[['page','row','penultimate','ZL']]+[[p,n,pen(s),s] for p,n,s in hits])
emit('next',[['page','row','opening_line','immediate_successor']]+
     [[p,n,s,D.get((p,n+1))] for (p,n),s in D.items() if fields(s)[0]=='tshol'])
pairs=[['leaf','shared_P0_rows','g_both','g_or_m_both','lg_both','daiin_penultimate_both','any_same_lc_penultimate_and_final_two']]
def match(fn):
    return ' '.join(str(n) for n,r,v in rv if fn(r,v))
for f in range(1,117):
    stem='f'+str(f)
    rv=[(n,r,D[stem+'v',n]) for (p,n),r in D.items() if p==stem+'r' and (stem+'v',n) in D]
    if rv:
        pairs.append([stem,len(rv),*[match(lambda r,v:r.endswith(e) and v.endswith(e)) for e in ('g',('g','m'),'lg')],
                      match(lambda r,v:pen(r)==pen(v)=='daiin'),
                      match(lambda r,v:pen(r)==pen(v) and re.fullmatch('[a-z]+',pen(r)) and
                            fields(r)[-1][-2:]==fields(v)[-1][-2:] and re.fullmatch('[a-z]{2}',fields(r)[-1][-2:]))])
emit('pairs',pairs)
print('paired',len(pairs)-1,sum(r[1] for r in pairs[1:]))
for i in (2,4,5,6):
    print(pairs[0][i], [(r[0],r[i]) for r in pairs[1:] if r[i]])
# Change reading, displacement and comma handling while retaining the broad paired rule.
variants=[["source","comma_split","verso_offset","paired_rows","eligible_both","same_penultimate_and_suffix"]]
for src,reading in sources.items():
    if src.startswith("GC"):continue
    for comma,offset in itertools.product([0,1],range(-2,3)):
        rec=[]
        total=eligible=0
        for (p,n),r in reading.items():
            if not re.fullmatch(r"f\d+r",p) or (p[:-1]+"v",n+offset) not in reading:continue
            total+=1
            def signature(s):
                t=clean(s)
                if comma:t=t.replace(",",".")
                suffix=fields(t)[-1][-2:]
                if re.fullmatch("[a-z]+",pen(t)) and re.fullmatch("[a-z]{2}",suffix):return (pen(t),suffix)
            A,B=signature(r),signature(reading[p[:-1]+"v",n+offset])
            if A and B:
                eligible+=1
                if A==B:rec.append(p+"."+str(n))
        variants.append([src,comma,offset,total,eligible," ".join(rec)])
emit("variants",variants)
for p in ['f23r','f23v']:
    print(p, [n for (q,n),s in D.items() if q==p and s.endswith('g')])
print('overlap by offset', [sum(D['f23v',1+(n-1+j)%12].endswith('g') for n in (2,3,7)) for j in range(12)])
# Raw Yale pixel positions. First and second cut x, then centre y, then crop.
spec=[('f23r.7',1006118,1807,1959,876,(1670,848,2100,932)),
      ('f23v.7',1006119,2103,2274,952,(1979,917,2409,1001))]
plate=Image.new('RGB',(900,468),'#faf8f3')
draw=ImageDraw.Draw(plate)
font=ImageFont.truetype('DejaVuSans.ttf',24)
gaps=[['locus','vertical_offset','median','cutoff','min_pixels','before','daiin_span','after','sum_gaps']]
for i,(loc,id,x1,x2,y,box) in enumerate(spec):
    path=next(base.glob(f'*{id}.tif'))
    print(id,hashlib.sha256(path.read_bytes()).hexdigest())
    im=Image.open(path)
    plate.paste(im.crop(box).resize((860,168),Image.Resampling.LANCZOS),(20,i*228+52))
    for x in (x1,x2):
        xp=20+2*(x-box[0])
        draw.polygon([(xp-7,i*228+43),(xp+7,i*228+43),(xp,i*228+52)],fill='#a63c22')
    a=np.asarray(im.convert('L'))
    for med in [0,3]:
        A=np.asarray(Image.fromarray(a).filter(ImageFilter.MedianFilter(3))) if med else a
        for offset,cut,k in itertools.product([0,-8,8],[135,145,155,165],[2,3]):
            ink=np.flatnonzero((A[y-12+offset:y+13+offset]<=cut).sum(0)>=k)
            l,r=max(ink[ink<x1]),min(ink[ink>=x1])
            u,v=max(ink[ink<x2]),min(ink[ink>=x2])
            before,span,after=r-l-1,u-r+1,v-u-1
            gaps.append([loc,offset,med,cut,k,before,span,after,before+after])
            if (med,offset,cut,k)==(0,0,155,3):
                draw.text((20,i*228+10),loc+'      '+['ol.daiin.alg','sol.daiin.ylg'][i]+
                           f'       Gaps around daiin     {before}  /  {after} px',font=font,fill='#19353b')
emit('gaps',gaps)
plate.save('tails.jpg',quality=94,subsampling=0)
for delta in (0,-8,8):
    R,V=[np.array([r[5:] for r in gaps[1:] if r[0]==loc and r[1]==delta]) for loc,*_ in spec]
    print(delta, (V-R).min(0),(V-R).max(0),R[5],V[5], np.sum((V[:,0]<R[:,0])&(V[:,2]>R[:,2])))
