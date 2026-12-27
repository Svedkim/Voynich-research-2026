"""python compare.py TIFF_DIRECTORY. Inputs are canonical unaltered Yale files."""
from pathlib import Path
from hashlib import sha256
import sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.ndimage import label
from scipy.spatial.distance import cdist
imgs={}
for key,oid,checksum in [(75,'1006209','fddea36e4b932714a70d8b542a37ba7ed56a06c696fa19644e8678d6e7346ec5'),
                         (84,'1006226','013e6128d569ae63bd5d0f759b6b47c81f457db1a489053bb1ace57e5ca27e77')]:
    path=next(Path(sys.argv[1]).glob('*'+oid+'.tif'))
    assert sha256(path.read_bytes()).hexdigest()==checksum
    imgs[key]=Image.open(path).convert('RGB')
gray={k: np.asarray(im.convert('L')) for k,im in imgs.items()}
gaps={
75:[(1187,2504,1220,2553,1246,2520,1278,2554),(1276,2510,1308,2555,1323,2522,1357,2554),
    (1433,2527,1478,2571,1499,2521,1538,2565),(1685,2526,1723,2561,1740,2521,1777,2563),
    (1946,2522,1965,2558,1979,2508,2025,2548)],
84:[(817,1359,847,1399,852,1370,875,1399),(884,1357,905,1396,916,1369,940,1396),
    (1016,1372,1043,1397,1052,1362,1092,1396),(1205,1369,1233,1402,1240,1361,1277,1395),
    (1400,1363,1433,1397,1452,1361,1494,1400)]}
def points(k,box,t):
    x,y,a,b=box
    cm,n=label(gray[k][y:b,x:a]<t,np.ones((3,3)))
    ok=np.bincount(cm.ravel())>=7
    ok[0]=False
    return np.argwhere(ok[cm])[:,::-1]+[x,y]
for k in gaps:
    for j,g in enumerate(gaps[k]):
        for t in [115,125,135]:
            a,b=[points(k,box,t) for box in (g[:4],g[4:])]
            ds=cdist(a,b)
            u,v=np.unravel_index(ds.argmin(),ds.shape)
            print(k,'gap',j,t,round(ds.min(),1),a[u],b[v])
# Upper interior of each two-loop sign. Maximum enclosed four-connected pale area.
for k,x,y in [(75,1675,2525),(75,1918,2520),(84,1197,1369),(84,1387,1363),(84,1607,1365),(84,786,1468)]:
    for t in [115,125,135]:
        sample=gray[k][y-12:y+10,x-17:x+17]
        m,n=label(sample>=t)
        border=set(np.r_[m[0],m[-1],m[:,0],m[:,-1]])
        print(k,'head',x,y,t,max([0]+[int(np.sum(m==i)) for i in range(1,n+1) if i not in border]))
for t in [115,125,135]:
    comp,n=label(gray[84][1385:1442,1054:1094]<t,np.ones((3,3)))
    print('f84r.22 q to f84r.23 loop',t,bool((set(comp[4:13,21:33].flat)&set(comp[33:48,3:17].flat))-{0}))
    for a,b in [(1345,1359),(1390,1406)]:
        print('f84r.22 clear rows across x1180..1204',t,[y for y in range(a,b) if gray[84][y,1180:1205].min()>=t])
paper='#faf8f1'
im=Image.new('RGB',(1460,1270),paper)
pen=ImageDraw.Draw(im)
def txt(x,y,s,size=24,col='#1c3b40'):
    pen.text((x,y),s,font=ImageFont.truetype('DejaVuSans.ttf',size),fill=col,anchor='lt')
def crop(k,box,x,y,scale=1):
    tile=imgs[k].crop(box)
    if scale>1: tile=tile.resize((tile.width*scale,tile.height*scale),Image.Resampling.NEAREST)
    im.paste(tile,(x,y))
txt(36,28,'The four groups in context',36)
for k,name,x,y,top in [(75,'f75v.47',948,2435,93),(84,'f84r.22',553,1275,420)]:
    txt(36,top,name+'     /     second row, native pixels')
    crop(k,(x,y,x+1388,y+224),36,top+55)
    for i,g in enumerate(gaps[k]):
        a=36+(g[2]+g[4])//2-x
        pen.polygon([(a-7,top+38),(a+7,top+38),(a,top+52)],fill='#a24e2b')
    for i,nm in enumerate(['ol','shedy','qokedy','qokeedy']):
        a=36+(gaps[k][i][4]+gaps[k][i+1][2])//2-x
        txt(a-6*len(nm),top+288,nm,21)
txt(36,758,'The short echo on f84r.24 and the descending stroke on f84r.22',29)
crop(84,(470,1425,870,1585),36,820,2)
crop(84,(1040,1330,1230,1450),856,820,3)
txt(36,1155,'f84r.24   /   shedy,qokedy   (2×)',21)
txt(856,1194,'f84r.22–23   /   q meets the loop below (3×)',20)
txt(36,1228,'Beinecke Rare Book and Manuscript Library, Yale University    •    MS 408    •    1006209 and 1006226',20)
im.save('echo.jpg',quality=91,subsampling=0)
im=Image.new('RGB',(1360,557),paper)
pen=ImageDraw.Draw(im)
txt(24,24,'On f84r the fourth group changes',32)
for row,x,y,top,mid in [(15,540,900,89,1238),(22,850,1270,312,1568)]:
    txt(24,top,'f84r.'+str(row)+'   /   shedy  qokedy  qokeedy  '+('qokedy' if row==15 else 'qokeedy')+'  chedy')
    crop(84,(x,y,x+1050,y+170),24,top+39)
    crop(84,(mid-35,y+84,mid+35,y+141),1100,top+39,3)
    a=24+mid-x
    pen.polygon([(a-7,top+22),(a+7,top+22),(a,top+36)],fill='#a24e2b')
txt(1100,top,'low curves  (3×)',21)
im.save('five.jpg',quality=90)
