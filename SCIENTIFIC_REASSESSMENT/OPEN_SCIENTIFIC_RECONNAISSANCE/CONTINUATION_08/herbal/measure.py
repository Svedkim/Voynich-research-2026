"""Usage: python measure.py folder_with_Yale_tifs native_pack.txt. Writes to current directory."""
from pathlib import Path
from PIL import Image,ImageFilter
import csv,itertools,hashlib,sys,re,numpy as np
base=Path(sys.argv[1])
def emit(file,rows):
    with open(file+'.csv','w',newline='') as stream:
        csv.writer(stream,lineterminator='\n').writerows(rows)
ims={}
for n in (1006109,1006115,1006114,1006108,1006104,1006261):
    path=next(base.glob(f'*{n}.tif'))
    print(n,hashlib.sha256(path.read_bytes()).hexdigest())
    ims[n]=Image.open(path).convert('L')
# body centres, internal split, following split, nearby o reference box in full image
spec=[
 ('f18r.6',1006108,842,456,630,(875,827,910,860)),
 ('f16r.2',1006104,588,542,681,(706,580,738,620)),
 ('f18r.10',1006108,1129,453,600,(650,1117,686,1154)),
 ('f106v.19',1006261,1459,651,753,(771,1445,804,1480)),
 ('f18v.1',1006109,513,1593,1735,(1961,495,1996,535)),
 ('f21v.1',1006115,562,986,1103,(1185,545,1222,582)),
 ('f18v.2',1006109,586,1613,1686,(1694,567,1728,605)),
 ('f21v.2',1006115,646,988,1074,(1126,625,1162,669))]
rows=[['median','cutoff','minimum','locus','internal','next','o_height','internal_scaled','next_scaled']]
for median,cutoff,k in itertools.product([0,3],[135,145,155,165],[2,3]):
    for name,n,y,i,j,box in spec:
        def arr(b):
            crop=ims[n].crop(b)
            if median:crop=crop.filter(ImageFilter.MedianFilter(median))
            return np.asarray(crop)<=cutoff
        def gap(x):
            c=np.where(arr((x-45,y-15,x+45,y+10)).sum(0)>=k)[0]
            return min(c[c>=45])-max(c[c<45])-1
        h=np.ptp(np.where(arr(box).sum(1)>=k)[0])+1
        a,b=gap(i),gap(j)
        rows.append([median,cutoff,k,name,a,b,h,round(a/h,2),round(b/h,2)])
emit('gaps',rows)
for i in range(8):
    a=np.array([r[4:] for r in rows[1+i::8]])
    print(spec[i][0],a.min(0),a.max(0),a[5])
ends=[['locus','above','median','cutoff','minimum','y_s_gap']]
for name,n,x,y in [('f18v.2',1006109,2577,581),('f21r.9',1006114,1831,1415)]:
    for top,median,cutoff,k in itertools.product([20,45],[0,3],[135,145,155,165],[2,3]):
        b=ims[n].crop((x-35,y-top,x+45,y+15))
        if median:b=b.filter(ImageFilter.MedianFilter(median))
        c=np.where((np.array(b)<=cutoff).sum(0)>=k)[0]
        ends.append([name,top,median,cutoff,k,min(c[c>=35])-max(c[c<35])-1])
emit('endings',ends)
pack=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
txt=pack.decode().split('===== BEGIN SOURCE: ')[1:6]
data={}
for t in txt:
    name=t.split()[0]
    d=data[name]={}
    for row in t.splitlines():
        m=re.match(r'<(f\w+\.\d+),.P0>\s+(.+)',row)
        if m:d[m[1]]=m[2].strip().removeprefix('<%>').removesuffix('<$>')
d=next(iter(data.values()))
obs=[['file','locus','native']]
for name,dd in data.items():
    for l in ('f18r.6','f16r.2','f18r.10','f106v.19','f18v.1','f18v.2','f21v.1','f21v.2','f21r.9','f23r.6','f23v.6'):
        obs.append([name,l,dd.get(l)])
emit('readings',obs)
# Find split A.B where B ends r and joined AB' where B' ends y (or or->y).
# Exact beginning. Optional removal of an initial q before o from the split side.
def starts(d):
    for l,v in d.items():
        fields=v.split('<->')[0].split('.')
        if re.fullmatch('[a-z]+',fields[0]):yield l,fields
zl=dict(starts(d))
from collections import defaultdict
idx=defaultdict(list)
for locus,f in zl.items():idx[f[0]].append(locus)
twins=[['source','target','split','joined','removed','target_suffix']]
for loc,f in zl.items():
    if len(f)<2 or not re.fullmatch('[a-z]+r',f[1]):continue
    for a in ([f[0],f[0][1:]] if f[0].startswith('qo') else [f[0]]):
        for removed in ('r','or'):
            if not f[1].endswith(removed):continue
            stem=a+f[1][:-len(removed)]
            if len(stem)<5:continue
            for suff in 'abcdefghijklmnopqrstuvwxyz':
                for hit in idx.get(stem+suff,[]):
                    if hit.split('.')[0]==loc.split('.')[0]:continue
                    twins.append([loc,hit,'.'.join(f[:2]),stem+suff,('q+' if a!=f[0] else '')+removed,suff])
emit('twins',twins)
hs=[['locus','opening','okol_before_break','row']]
for loc,v in d.items():
    start=v.split('<->')[0].split('.')
    if 'tshol' in re.split(r'\.|<->',v):
        hs.append([loc,int(start[0]=='tshol'),int(start[0]=='tshol' and 'okol' in start[1:]),v])
emit('tshol',hs)
print(len(d),len(zl),len(twins)-1)
sensitivity=[['min_stem','source_candidates','comparisons','y_comparisons','y_distinct_sources','y_split_f18','y_other']]
for cut in (3,4,5,6,7):
    candidates=set()
    hits=set()
    for loc,f in zl.items():
        if len(f)<2 or not re.fullmatch('[a-z]+r',f[1]):continue
        for a in ([f[0],f[0][1:]] if f[0].startswith('qo') else [f[0]]):
            for removed in ('r','or'):
                if not f[1].endswith(removed):continue
                stem=a+f[1][:-len(removed)]
                if len(stem)<cut:continue
                candidates.add(loc)
                for suff in 'abcdefghijklmnopqrstuvwxyz':
                    for target in idx.get(stem+suff,[]):
                        if loc.split('.')[0]!=target.split('.')[0]:
                            hits.add((loc,target,suff))
    y=[x for x in hits if x[-1]=='y']
    src=set(x[0] for x in y)
    local=[x for x in src if x.startswith(('f18r.','f18v.'))]
    sensitivity.append([cut,len(candidates),len(hits),len(y),len(src),len(local),len(src)-len(local)])
emit('sensitivity',sensitivity)
print(sensitivity)
print('starts w second shor',[(l,f[:2]) for l,f in zl.items() if len(f)>1 and f[1]=='shor'])
emit('shor',[['locus','first','second','fused_y_elsewhere']]+[[l,*f[:2],';'.join(other for other in idx.get(f[0]+'shy',[]) if l.split('.')[0]!=other.split('.')[0])] for l,f in zl.items() if len(f)>1 and f[1]=='shor'])
print('H05',[(l,f[:2]) for l,f in zl.items() if l.startswith(('f18r.','f18v.','f23r.','f23v.')) and len(f)>1 and f[1].endswith('or')])
# Replace r by any other final, keeping same two suffix lengths, and allow all positions.
anywhere=defaultdict(set)
for loc,v in d.items():
    for field in re.split(r'\.|<->',v):anywhere[field].add(loc)
rows2=[['final','qualifying_rows','f18_qualifying','with_y','f18_with_y','y_any_position','f18_any_position','y_no_q_removal','f18_no_q','without_shor','f18_without_shor']]
for final in sorted({f[1][-1] for f in zl.values() if len(f)>1 and re.fullmatch('[a-z]{2,}',f[1])}):
    cands,hit,anyp,noq,nosh=[set() for _ in range(5)]
    for loc,f in zl.items():
        if len(f)<2 or not re.fullmatch('[a-z]+'+final,f[1]):continue
        for a in ([f[0],f[0][1:]] if f[0].startswith('qo') else [f[0]]):
            for removed in (final,'o'+final):
                if not f[1].endswith(removed):continue
                stem=a+f[1][:-len(removed)]
                if len(stem)<5:continue
                cands.add(loc)
                def elsewhere(items):return any(t.split('.')[0]!=loc.split('.')[0] for t in items)
                if elsewhere(anywhere[stem+'y']):anyp.add(loc)
                if elsewhere(idx.get(stem+'y',[])):
                    hit.add(loc)
                    if a==f[0]:noq.add(loc)
                    if f[1]!='shor':nosh.add(loc)
    def pair(S):return [len(S),sum(x.startswith(('f18r.','f18v.')) for x in S)]
    rows2.append([final,*pair(cands),*pair(hit),*pair(anyp),*pair(noq),*pair(nosh)])
emit('rivals',rows2)
from PIL import ImageDraw, ImageFont
paper='#faf8f2'
im=Image.new('RGB',(1040,744),paper)
draw=ImageDraw.Draw(im)
def label(x,y,s,k=20,color='#152d3c'):
    draw.text((x,y),s,font=ImageFont.truetype('DejaVuSans.ttf',k),fill=color)
label(30,12,'Four openings on f18 and their shorter counterparts',29)
label(31,53,'Ticks mark the two measured gaps. Counts use the native scan and the same body-height window.',18)
for r,(u,v) in enumerate([(4,5),(6,7),(0,1),(2,3)]):
    for side,j in enumerate([u,v]):
        loc,n,y,i,m,_=spec[j]
        x0=[292,380,306,500,1400,804,1400,804][j]
        x=32+side*508
        t=91+r*150
        fields=zl[loc][:1 if side else 2]
        g1,g2=rows[41+j][4:6]
        label(x,t,loc+'    '+'.'.join(fields))
        label(x+315,t,f'{g1}   /   {g2} px',20,'#016961')
        im.paste(Image.open(next(base.glob(f'*{n}.tif'))).crop((x0,y-61,x0+470,y+42)),(x,t+30))
        for xpos in [i,m]:draw.line((x+xpos-x0,t+133,x+xpos-x0,t+142),'#016961',width=3)
label(32,706,'Yale • Beinecke MS 408    |    ZL readings    |    cutoff 155, three qualifying pixels per column',17)
im.save('openings.jpg',quality=90,subsampling=0)
rep=[['reading','clean_starts','eligible','with_y','f18_eligible','f18_with_y','sources']]
for name,dd in data.items():
    if name.startswith('GC'):continue
    pool=dict(starts(dd))
    candidates=set()
    matched=set()
    initials=defaultdict(set)
    for loc,f in pool.items():initials[f[0]].add(loc.split('.')[0])
    for loc,f in pool.items():
        if len(f)<2 or not re.fullmatch('[a-z]+r',f[1]):continue
        for a in ([f[0],f[0][1:]] if f[0].startswith('qo') else [f[0]]):
            for rem in ['r','or']:
                if not f[1].endswith(rem):continue
                stem=a+f[1][:-len(rem)]
                if len(stem)<5:continue
                candidates.add(loc)
                if initials[stem+'y']-{loc.split('.')[0]}:matched.add(loc)
    local=lambda lst:sum(v.startswith(('f18r.','f18v.')) for v in lst)
    rep.append([name,len(pool),len(candidates),len(matched),local(candidates),local(matched),';'.join(sorted(matched))])
emit('robustness',rep)
counts=[['split_position','target_position','eligible_pairs','f18_eligible','matched_pairs','f18_matched']]
for opening,initial in itertools.product([True,False],repeat=2):
    cands=set()
    matched=set()
    for loc,v in d.items():
        for j,run in enumerate(v.split('<->')):
            f=run.split('.')
            for i,(aa,bb) in enumerate(zip(f,f[1:])):
                if (i==j==0)!=opening or not re.fullmatch('[a-z]+',aa) or not re.fullmatch('[a-z]+r',bb):continue
                for a in ([aa,aa[1:]] if aa.startswith('qo') else [aa]):
                    for rem in ['r','or']:
                        if not bb.endswith(rem):continue
                        stem=a+bb[:-len(rem)]
                        if len(stem)<5:continue
                        cands.add((loc,j,i))
                        if any(t.split('.')[0]!=loc.split('.')[0] for t in (idx if initial else anywhere).get(stem+'y',[])):matched.add((loc,j,i))
    counts.append(['first' if opening else 'later','first' if initial else 'any',len(cands),local([q[0] for q in cands]),len(matched),local([q[0] for q in matched])])
emit('position',counts)
