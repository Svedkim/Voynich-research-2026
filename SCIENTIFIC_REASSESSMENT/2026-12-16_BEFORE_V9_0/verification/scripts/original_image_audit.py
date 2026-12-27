"""Bounded original-to-plate and pixel-diagnostic audit of C10 S02/T07."""
from pathlib import Path
from itertools import product
import csv, hashlib, json
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.ndimage import label

HERE=Path(__file__).resolve().parent
SOURCE=HERE/'source'
ORIGINALS=HERE.parents[1]/'originals'
OUT=HERE/'original_checks'
OUT.mkdir(exist_ok=True)
def rows(p):return list(csv.DictReader((SOURCE/p).open()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(page,number,expected):
    path=ORIGINALS/(str(number)+'.tif');assert sha(path)==expected
    return Image.open(path).convert('RGB')

images={}
for r in rows('CONTINUATION_10/T07/sources.csv'):
    p=r['name'].split('_')[1]
    if p in ('f108v','f111r'):
        number=r['name'].split('_')[-1].removesuffix('.tif')
        images[p]=verify(p,number,r['sha256'])
key=rows('CONTINUATION_10/T07/key.csv')
comparisons=[]
for stem,group in [('set1',key[:16]),('set2',key[16:])]:
    plate=Image.new('RGB',(1200,760),'#f8f6ef');d=ImageDraw.Draw(plate)
    for i,r in enumerate(group):
        x,y=int(r['x']),int(r['y']);a,b=i%4*300,i//4*190
        crop=images[r['page']].crop((x-34,y-18,x+34,y+18))
        plate.paste(crop.resize((272,144),Image.Resampling.LANCZOS),(a+14,b+36))
        d.text((a+150,b+16),r['tile'],fill='#1c383c',font=ImageFont.truetype('DejaVuSans.ttf',22),anchor='mm')
    path=OUT/(stem+'_from_originals.jpg');plate.save(path,quality=95,subsampling=0)
    original=SOURCE/'CONTINUATION_10/T07'/(stem+'.jpg')
    comparisons.append(dict(plate='T07/'+stem,same_bytes=sha(path)==sha(original),recreated_sha256=sha(path),source_sha256=sha(original)))

# Alternative algorithm: label thresholded images at successive unique levels.
# The source algorithm uses minimax paths. Both return the first STRICT threshold.
published={r['tile']:r for r in rows('CONTINUATION_10/T07/bridge.csv') if r['tile']!='guide'}
bridge=[]
for r in key:
    x,y=int(r['x']),int(r['y']);grey=images[r['page']].convert('L')
    result=dict(tile=r['tile'],page=r['page'],context=r['context'],code=r['class'])
    for half in (7,9,11):
        a=np.asarray(grey.crop((x-half,y-14,x+half+1,y+15)))
        for value in np.unique(a):
            labels,n=label(a<=value,structure=np.ones((3,3),dtype=int))
            common=set(labels[:,0]).intersection(labels[:,-1])-{0}
            if common:
                threshold=int(value)+1;break
        result['first_below_'+str(half)]=threshold
        assert threshold==int(published[r['tile']]['first_below_'+str(half)]),(r['tile'],half,threshold)
    bridge.append(result)
pair_counts=[]
for page,context,half in product(('f108v','f111r'),('7','8'),(7,9,11)):
    a=[r for r in bridge if r['page']==page and r['context']==context and r['code']=='C']
    b=[r for r in bridge if r['page']==page and r['context']==context and r['code']=='cc']
    k='first_below_'+str(half);delta=[q[k]-p[k] for p,q in product(a,b)]
    pair_counts.append(dict(page=page,context=context,half_width=half,C_darker=sum(v>0 for v in delta),tied=sum(v==0 for v in delta),cc_darker=sum(v<0 for v in delta)))
expected=rows('CONTINUATION_10/T07/comparisons.csv')
assert [{k:str(v) for k,v in r.items()} for r in pair_counts]==expected

s02_specs=[('f3r',1006080,'2ee349a0c17d8bcedb34ebbd2ea34b59cabefcb4f33d725eb747c7a01dbe7ae0'),
('f3v',1006081,'f8a540c964ccb64747284956ac5e90aa90089e32976aefc4e044e00c98522f7a'),
('f6r',1006086,'e576b9c5986c018b7528d076756d1d5e1b9649693aac303f8767a60cfc61ab40'),
('f6v',1006087,'8308577e766d5d919f92f6f50de68d92cb5799333fb6b1527f76e6cc37dc7add')]
for page,number,digest in s02_specs:images[page]=verify(page,number,digest)
s02={r['row']+':'+r['before_cut']:r for r in rows('CONTINUATION_10/S02/results.csv')}
plate=Image.new('RGB',(1120,1100),'#f7f5ec');d=ImageDraw.Draw(plate)
for i,identity in enumerate(['f6r.6:ckham','f6r.12:cthom','f6v.5:dam','f3r.2:dam','f6r.4:otcham']):
    r=s02[identity];x,y=int(r['x']),int(r['y']);y0=220*i
    plate.paste(images[r['row'].split('.')[0]].crop((x-400,y-80,x+660,y+80)),(30,y0+45))
    d.text((30,y0+9),f"{r['row']}   ·   {r['before_cut']}    /    strip {r['strip']}",font=ImageFont.truetype('DejaVuSans-Bold.ttf',21),fill='#153d53')
    d.text((580,y0+10),'drawing boundary check' if i==4 else ('f3 comparison' if i==3 else 'f6 target'),font=ImageFont.truetype('DejaVuSans.ttf',20),fill='#153d53')
    for dx,c in [(0,'#bb3522'),(120,'#29606d'),(240,'#29606d')]:
        u=430+dx;d.polygon([(u,y0+45),(u-6,y0+33),(u+6,y0+33)],fill=c);d.polygon([(u,y0+204),(u-6,y0+216),(u+6,y0+216)],fill=c)
path=OUT/'S02_lanes_from_originals.jpg';plate.save(path,quality=93)
original=SOURCE/'CONTINUATION_10/S02/lanes.jpg'
comparisons.append(dict(plate='S02/lanes',same_bytes=sha(path)==sha(original),recreated_sha256=sha(path),source_sha256=sha(original)))
output=dict(original_to_plate=comparisons,T07_independently_recomputed_pixel_thresholds=bridge,T07_pair_counts=pair_counts,
 note='Pixel thresholds are algorithmic checks on original scans, not evidence of pen chronology or historical sign identity. The 32 cases are reused by the reader and pixel analyses.')
(OUT/'original_image_audit.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps(comparisons,indent=2));print('PASS: all 96 T07 test-site threshold values agree, all 12 pair-count rows agree.')
