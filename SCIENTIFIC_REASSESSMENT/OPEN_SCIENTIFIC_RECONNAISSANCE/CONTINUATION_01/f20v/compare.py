"""python compare.py PATH_TO_PACK NATIVE_TIFF_DIRECTORY [MORE_TIFF_DIRECTORIES...]
Run in this directory. Pillow, NumPy, SciPy and DejaVu Sans fonts. No resampling before measurement.
"""
import re, csv, sys
from pathlib import Path
from hashlib import sha256
import numpy as np
from scipy.spatial.distance import cdist
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw, ImageFont

# Scan suffix and inclusive left, exclusive right box pairs. Origin at top left.
# Whole little o on the left, leading ink of the bench on the right.
sites={
 'f20v.7a':(113,(914,1135,944,1162),(945,1133,974,1164)),
 'f20v.7b':(113,(1147,1135,1178,1172),(1190,1140,1222,1174)),
 'f20v.9':(113,(1278,1280,1310,1309),(1326,1285,1350,1313)),
 'f20v.10':(113,(1179,1346,1210,1370),(1211,1346,1234,1370)),
 'f21v.5':(115,(1481,895,1513,930),(1517,895,1548,933)),
 'f22v.15a':(117,(815,1675,846,1717),(879,1677,916,1719)),
 'f22v.15b':(117,(1116,1680,1146,1718),(1147,1679,1176,1718)),
 'f19v.6':(111,(1559,855,1591,890),(1592,857,1618,891)),
 'f20r.5':(112,(604,964,638,1001),(639,967,667,1005)),
 'f22r.8':(116,(1447,1679,1478,1713),(1479,1681,1505,1714)),
 'f15r.8':(102,(392,1107,426,1139),(427,1104,455,1149)),
 'f16r.5':(104,(1094,835,1125,871),(1126,834,1150,874)),
 'f5r.3':(84,(1372,758,1402,792),(1407,761,1434,797)),
 'f5r.4':(84,(1320,835,1351,865),(1352,833,1382,872))}
# Full horizontal extents up to the next group. The y tail on .9 descends
# below the box, well inside its rightmost x. Exclude ink from adjacent rows.
runs={'f20v.9':[(1210,1277,1315,1315),(1321,1248,1458,1336),(1470,1292,1604,1345)],
      'f20v.10':[(1109,1335,1207,1373),(1211,1323,1332,1398),(1351,1349,1488,1399)]}

def native(pack):
 raw=Path(pack).read_bytes()
 assert sha256(raw).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
 lines=[];match=[];twins=[]
 for b in raw.decode().split('===== BEGIN SOURCE: ')[1:6]:
    src=b.split()[0]
    for line in b.splitlines():
        m=re.match(r'^<(f[^,]+),.P0>\s+(.*)',line)
        if not m:continue
        loc,s=m.groups()
        if loc in {i.rstrip("ab") for i in sites}|{'f9r.8','f49v.4'}:
            lines.append([src,loc,s])
        rule=r'K9[.,]?[125]o[.,]?K9' if src=='GC2a-n.txt' else r"cthy[.,]?(?:[cs]h|\{ch'\})o[.,]?cthy"
        for m in re.finditer(rule,s):twins.append([src,rule,loc,m.start()+1,m[0],s])
        if src not in ('ZL3b-n.txt','RF1b-er.txt','IT2a-n.txt'):continue
        for exp in (r'sho[.,]?cthy',r'o[.,]?cthy[.,]?chol'):
            for m in re.finditer(exp,s):
                match.append([src,exp,loc,m.start()+1,m[0],s])
 for path,header,rows in [('twins','source regex locator column literal native',twins),('readings','source locator native',lines),('search','source regex locator column literal native',match)]:
    with open(path+'.tsv','w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows([header.split()]+rows)

def bounds(im,b,t):
 a,y,r,j=b
 if t>135:
    raw=np.asarray(im.crop((a-4,y-4,r+4,j+4)).convert('L'),dtype=float)
    view=gaussian_filter(raw,1.15)[4:-4,4:-4]
 else:
    view=np.asarray(im.crop(b).convert('L'))
 m=np.argwhere(view<t)[:,::-1]+[a,y]
 if b==runs['f20v.10'][1]:
    m=m[(m[:,0]>=1285)|(m[:,1]<1371)]  # avoid next row at the bottom left
 return m,m.min(0),m.max(0)
def sources(dirs,n):
 for d in dirs:
    for p in Path(d).glob('*1006%03d.tif'%n):
        return Image.open(p).convert('RGB')
 raise FileNotFoundError(n)

def main(dirs):
 measurements={}; crops={}
 with open('distances.tsv','w') as f, open('widths.tsv','w') as fw:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    ww=csv.writer(fw,delimiter='\t',lineterminator='\n')
    w.writerow("site yale cutoff o_width o_height nearest_px blank_columns nearest_per_height o_left o_right c_left".split())
    ww.writerow('site cutoff cho space1 cthy space2 chol total start_cho start_cthy start_chol end_chol'.split())
    for n in sorted(set(v[0] for v in sites.values())):
        photo=sources(dirs,n)
        for k,(scan,a,b) in sites.items():
            if scan!=n:continue
            for t in (120,125,135,140,150):
                l,lo,hi=bounds(photo,a,t)
                r,rl,rh=bounds(photo,b,t)
                gap=cdist(l,r).min()
                width,height=hi-lo+1
                blank=rl[0]-hi[0]-1
                w.writerow([k,1006000+n,t,width,height,'%.1f'%gap,blank,'%.2f'%(gap/height),lo[0],hi[0],rl[0]])
                if t==125:measurements[k]=[gap,blank,(hi[0]+rl[0])/2]
                if k in runs:
                    spans=[bounds(photo,box,t)[1:] for box in runs[k]]
                    p,q,u,v,x,y=[edge[0] for pair in spans for edge in pair]
                    ww.writerow([k,t,q-p+1,u-q-1,v-u+1,x-v-1,y-x+1,y-p+1,p,u,x,y])
            cx=int(measurements[k][2])
            cy=(a[1]+a[3])//2
            crops[k]=photo.crop((cx-160,cy-74,cx+200,cy+50))
        if n==113:crops['f20v']=photo.crop((791,1083,1641,1414))
        if n==115:crops['f21v']=photo.crop((1130,836,1980,973))
        if n==117:crops['f22v']=photo.crop((616,1623,1466,1771))
        photo.close()
 plates(crops,measurements)

def plates(c,m):
 def font(sz,b=False):return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',sz)
 ink='#172f39'; sub='#385665'; sea='#00675e'; light='#f7f5ee'
 z=Image.new('RGB',(1340,1262),light);d=ImageDraw.Draw(z)
 d.text((32,21),'Three neighboring versos',font=font(38,True),fill=ink)
 d.text((34,77),'Follow the small oval before the crossed tall sign. Pointers mark the intervals examined.',font=font(23),fill=sub)
 for k,top,x0,y0,lab,pts in [
 ('f20v',174,791,1083,'f20v.7   shocthy.sho.cthy.daiin      ·      .9   cho.cthy.chol      ·      .10   chocthy.chol',
  [('f20v.7a',1121),('f20v.7b',1125),('f20v.9',1273),('f20v.10',1330)]),
 ('f21v',739,1130,836,'f21v.5   sho,cthy.daiin      ·      uncertain space in ZL, joined in RF, separated in IT',[('f21v.5',887)]),
 ('f22v',1016,616,1623,'f22v.15   sho.cthy.chocthy      ·      same line, different opening signs',[('f22v.15a',1672),('f22v.15b',1677)])]:
    d.text((33,top-42),lab,font=font(23,True),fill=ink)
    z.paste(c[k].resize((1275,round(c[k].height*1.5)),Image.Resampling.LANCZOS),(32,top))
    for id,y in pts:
        a=32+round((m[id][2]-x0)*1.5); b=top+round((y-y0)*1.5)
        d.polygon([(a-10,b-17),(a+10,b-17),(a,b)],fill=sea,outline='white',width=1)
 z.save('versos.jpg',quality=95,subsampling=0)
 z=Image.new('RGB',(1520,2262),light);d=ImageDraw.Draw(z)
 d.text((32,22),'How far is the oval from the next stroke?',font=font(38,True),fill=ink)
 d.text((34,80),'Native pixels  /  nearest edges and blank columns at cutoff 125 in the two windows. All views at 2×.',font=font(23),fill=sub)
 for i,k in enumerate(m):
    col=i//7; row=i%7; x=28+752*col; y=174+row*298
    g,b,cx=m[k]
    d.text((x,y-39),k,font=font(24,True),fill=ink)
    d.text((x+184,y-39),'%.1f px    /    %d blank columns'%(g,b),font=font(23),fill=sub)
    z.paste(c[k].resize((720,248),Image.Resampling.LANCZOS),(x,y))
    d.polygon([(x+307,y+4),(x+333,y+4),(x+320,y+26)],fill=sea,outline='white',width=1)
 z.save('edges.jpg',quality=93,subsampling=0)
if __name__=='__main__':
 native(sys.argv[1]);main(sys.argv[2:])
