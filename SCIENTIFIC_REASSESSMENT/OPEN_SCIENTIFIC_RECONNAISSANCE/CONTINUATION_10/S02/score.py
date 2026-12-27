"""python -B score.py pack.txt 1.zip readings.txt"""
import re,csv,sys,ast,hashlib
from strips import cuts,order,scans
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
texts=b.decode().split('===== BEGIN SOURCE: ')
def opportunities(t):
 for r,raw in re.findall(r'^<(f[36][rv]\.\d+),.P0>[ \t]+(.+)',t,re.M):
    for segment in raw.replace('<%>','').replace('<$>','').split('<->'):
        fields=segment.split('.')
        for i in range(len(fields)-2):
            clean=[]
            for a in fields[i:]:
                if not re.fullmatch('[a-z]+',a):break
                clean.append(a)
            if len(clean)>=3:yield r,clean,raw
with open('counts.csv','w') as f,open('windows.csv','w') as w:
 cw=csv.writer(f,lineterminator='\n'); rw=csv.writer(w,lineterminator='\n')
 cw.writerow(['file','leaf','minimum_following','windows','m_initial_group_end'])
 rw.writerow(['file','row','clean_from_start','raw_row'])
 for j in [1,2,3,5]:
    name=texts[j].split()[0]
    rows=list(opportunities(texts[j]))
    for leaf in ['f3','f6']:
        for k in [2,3]:
            a=[g for r,g,_ in rows if r.startswith(leaf) and len(g)>k]
            cw.writerow([name,leaf,k,len(a),sum(g[0].endswith('m') for g in a)])
    hits=[(r,g) for r,g,raw in rows if g[0].endswith('m')]
    for r,g,raw in rows:
        if g[0].endswith('m'):rw.writerow([name,r,'.'.join(g),raw])
    if j==1:
        assert [(r,'.'.join(g[:3])) for r,g in hits]==ast.literal_eval(Path(sys.argv[3]).read_text().splitlines()[5].strip())
        assert [(r,g[0]) for r,g in hits]==[(r,g) for r,g,_,_ in cuts[:16]]
        assert len(rows)==180 and sum(len(g)>3 for _,g,_ in rows)==120
        zl=hits
readers=[{int(r['id']):r for r in csv.DictReader(open('reader'+k+'_S.csv'))} for k in 'AB']
with open('results.csv','w') as f:
 cw=csv.writer(f,lineterminator='\n')
 cw.writerow('strip row before_cut x y clean_following endA endB edgeA edgeB both120 both240'.split())
 for i,(row,g,x,y) in enumerate(cuts):
    k=order.index(i)+1
    a,b=[reader[k] for reader in readers]
    heard=all(s['near']=='n' and s['reach']=='y' for s in [a,b])
    cw.writerow([k,row,g,x,y,len(zl[i][1])-1 if i<16 else 'control',a['end'],b['end'],a['edge'],b['edge'],
        *[int(heard and min(int(a['end']),int(b['end']))>=t) for t in (120,240)]])
pages=scans(sys.argv[2])
plate=Image.new('RGB',(1120,1100),'#f7f5ec');d=ImageDraw.Draw(plate)
for j,i in enumerate([13,14,15,0,16]):
    r,g,x,y=cuts[i]
    y0=220*j
    page=pages[r.split('.')[0]]
    plate.paste(page.crop((x-400,y-80,x+660,y+80)),(30,y0+45))
    d.text((30,y0+9),f"{r}   ·   {g}    /    strip {order.index(i)+1}",font=ImageFont.truetype('DejaVuSans-Bold.ttf',21),fill='#153d53')
    d.text((580,y0+10),'drawing boundary check' if j==4 else ('f3 comparison' if j==3 else 'f6 target'),font=ImageFont.truetype('DejaVuSans.ttf',20),fill='#153d53')
    for dx,c in [(0,'#bb3522'),(120,'#29606d'),(240,'#29606d')]:
        u=430+dx
        d.polygon([(u,y0+45),(u-6,y0+33),(u+6,y0+33)],fill=c)
        d.polygon([(u,y0+204),(u-6,y0+216),(u+6,y0+216)],fill=c)
plate.save('lanes.jpg',quality=93)
