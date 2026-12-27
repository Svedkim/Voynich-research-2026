"""Secondary image diagnostic on native scans, run with the same ZIP directory as plates.py."""
import heapq,io,zipfile,sys
from pathlib import Path
from score import read,write,sha
from PIL import Image,ImageDraw,ImageFont
from itertools import product

def crossing(im,x,y,d):
    # Minimum over left-to-right paths of the maximum 8-bit grey on that path.
    roi=im.crop((x-d,y-14,x+d+1,y+15))
    q=[(roi.getpixel((0,j)),0,j) for j in range(29)]
    heapq.heapify(q)
    seen=set()
    while q:
        v,i,j=heapq.heappop(q)
        if (i,j) in seen:continue
        if i==2*d:return v+1
        seen.add((i,j))
        for a in range(max(0,i-1),min(2*d+1,i+2)):
            for b in range(max(0,j-1),min(29,j+2)):
                if (a,b) not in seen:
                    heapq.heappush(q,(max(v,roi.getpixel((a,b))),a,b))
def run(folder):
    rows=[]
    panel=Image.new('RGB',(1320,480),'#f8f6ef')
    pen=ImageDraw.Draw(panel)
    font=ImageFont.truetype('DejaVuSans.ttf',26)
    title=ImageFont.truetype('DejaVuSans.ttf',29)
    for s in read('sources'):
        p=s['name'].split('_')[1]
        with zipfile.ZipFile(Path(folder)/(s['part']+'.zip')) as z:
            b=z.read(s['name'])
        assert sha(b)==s['sha256']
        im=Image.open(io.BytesIO(b)).convert('RGB').convert('L')
        if p in ('f108v','f111r'):
            n,a,m= (3,360,0) if p=='f108v' else (11,755,1)
            left=940 if not m else 335
            rowsites=[r for r in read('key') if r['page']==p and r['line']==str(n)]
            y0=240*m
            panel.paste(Image.open(io.BytesIO(b)).convert('RGB').crop((left,a-31,left+720,a+48)).resize((1260,138),Image.Resampling.LANCZOS),(30,y0+68))
            pen.text((30,y0+15),f'{p}.{n}',font=title,fill='#1c383c')
            for r in rowsites:
                x=30+1.75*(int(r['x'])-left)
                pen.text((x,y0+28),r['tile']+'   '+r['chunk'],font=font,fill='#1c383c',anchor='mm')
                pen.line((x,y0+46,x,y0+68),fill='#a54336',width=3)
        for r in read('training')+read('key'):
            if r['page']!=p:continue
            row=dict(tile=r.get('tile','guide'),page=p,line=r['line'],x=r['x'],y=r['y'],code=r['class'],context=r['context'])
            for d in (7,9,11):
                row[f'first_below_{d}']=crossing(im,int(r['x']),int(r['y']),d)
            rows.append(row)
    write('bridge',rows)
    panel.save('pairs.jpg',quality=95,subsampling=0)
    totals=[]
    for p,d in product(('f108v','f111r'),'78'):
        by_class=[[r for r in rows if r['page']==p and r['context']==d and r['code']==c] for c in ('C','cc')]
        for half in (7,9,11):
            k=f'first_below_{half}'
            differences=[b[k]-a[k] for a,b in product(*by_class)]
            totals.append(dict(page=p,context=d,half_width=half,C_darker=sum(v>0 for v in differences),
                               tied=differences.count(0),cc_darker=sum(v<0 for v in differences)))
    write('comparisons',totals)
if __name__=='__main__':run(sys.argv[1])
