"""python star.py TIFF_DIRECTORY pack.txt. Native coordinates, upper limits excluded."""
from pathlib import Path
from PIL import Image,ImageFilter
import re,numpy as np,csv,hashlib,itertools,sys
p=next(Path(sys.argv[1]).glob('*1006255.tif'))
assert hashlib.sha256(p.read_bytes()).hexdigest()=='8d3802fe18c7f981842f1be4aeafb0711f7a9d91e4c0bec74ab17a2753dcc1f4'
im=Image.open(p)
im.crop((640,2320,1570,2550)).save('star.jpg',quality=93)
with open('star.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['filter','threshold','minimum','band','ol_shey_first','before_qokain','after_qokain','ol_shey_second'])
 for m,c,k,band in itertools.product([0,3],[115,125,135,145,155,165],[2,3],[0,1]):
    gaps=[]
    for x,y in [(790,2425),(924,2434),(1158,2449),(1248,2457)]:
        a=im.crop((x-65,y-13-5*band,x+65,y+10+4*band)).convert('L')
        if m:a=a.filter(ImageFilter.MedianFilter(3))
        xs=np.flatnonzero((np.asarray(a)<c).sum(0)>=k)
        gaps.append(min(xs[xs>=65])-max(xs[xs<65])-1)
    w.writerow([m,c,k,band]+gaps)
# A bounded run may break at ol|shey, no other internal cuts, no extension past the three.
with open('frames.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('source bracket_first frame locus context'.split())
 for i,s in enumerate(Path(sys.argv[2]).read_text().split('===== BEGIN SOURCE: ')[1:6]):
    a,b=(r'oe[.,]?2c9','4ohan') if i==3 else (r'ol[.,]?shey','qokain')
    for ln in s.splitlines():
        h=re.match(r'<(f\w+\.\d+),.P0>\s+(.*)',ln)
        if not h:continue
        for resolve in (0,1):
            v=h[2].strip().removeprefix('<%>').removesuffix('<$>').replace('<->','|')
            if resolve:v=re.sub(r'\[([^:\]]+):[^\]]+\]',r'\1',v)
            for side,l,r in [('QOQ',b,a),('OQO',a,b)]:
                if re.search(r'(?:^|[.,|])'+l+r'\.'+r+r'\.'+l+r'(?=$|[.,|])',v):w.writerow([s.split()[0],resolve,side,h[1],v])
