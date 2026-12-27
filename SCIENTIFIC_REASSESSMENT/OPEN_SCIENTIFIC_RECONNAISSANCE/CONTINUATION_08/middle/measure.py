"""Python 3.10+, NumPy, Pillow. Supply the directory of unzipped Yale TIFFs."""
from pathlib import Path
from PIL import Image,ImageFilter
import sys,csv,numpy as np
root=Path(sys.argv[1])
# Native crop origin. Local o box. Gap centers (x,y). Half-open masks of strokes from adjacent rows.
cases={
 'f75v.46':(1006209,(1980,2380),(284,63,320,100),[(347,80)],[]),
 'f80v.31p':(1006219,(1240,2300),(102,40,134,82),[(170,63)],[]),
 'f75v.47a':(1006209,(470,2480),(232,14,264,55),[(208,35),(292,35),(415,42)],[(193,211)]),
 'f80v.31':(1006219,(1540,2294),(280,44,307,81),[(255,65),(333,64),(449,59)],[(232,273)]),
 'f75v.47b':(1006209,(470,2480),(773,46,808,78),[(846,62),(1013,64),(1258,62)],[]),
 'f84r.22':(1006226,(790,1310),(62,50,90,89),[(121,71),(258,72),(446,70)],[(114,127)])}
results=[]
for loc,(oid,(ox,oy),box,gaps,masks) in cases.items():
    img=Image.open(next(root.glob(f'*{oid}.tif'))).crop((ox,oy,ox+1400,oy+120)).convert('L')
    for med in (0,1):
        a=np.asarray(img.filter(ImageFilter.MedianFilter(3)) if med else img)
        for threshold in (115,125,135):
            for dots in (2,3):
                ink=a<threshold
                x0,y0,x1,y1=box
                h=np.count_nonzero(ink[y0:y1,x0:x1].sum(1)>=dots)
                for masked in (0,1):
                    for r in (7,10):
                        b=[]
                        for x,y in gaps:
                            col=ink[y-r:y+r+1].sum(0)>=dots
                            if masked:
                                for low,high in masks: col[low:high]=False
                            lft=np.where(col[:x])[0][-1]
                            right=np.where(col[x:])[0][0]+x
                            b.append(right-lft-1)
                        b += [np.nan]*(3-len(b))
                        results.append([loc,masked,med,threshold,dots,r,h,*b,*[round(k/h,3) for k in b]])
with open('widths.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('site masked median cutoff min_ink radius o_height gap1 gap2 gap3 g1_per_o g2_per_o g3_per_o'.split())
    w.writerows(results)
for loc in cases:
    a=np.array([r[6:] for r in results if r[0]==loc and r[1]==1])
    print(loc,'min',a.min(0),'max',a.max(0),'reference',a[4])
