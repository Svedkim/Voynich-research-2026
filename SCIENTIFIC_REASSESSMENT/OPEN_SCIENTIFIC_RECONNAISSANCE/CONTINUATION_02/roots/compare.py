"""Run here with python compare.py PACK TIFF_DIR (Pillow, DejaVu Sans)."""
import re, sys, csv
from pathlib import Path
from hashlib import sha256
from PIL import Image, ImageDraw, ImageFont

def verified(path, expected):
    data=Path(path).read_bytes()
    assert sha256(data).hexdigest()==expected, path
    return data

def photos(folder):
    sha={
      109:'85738916db2410ee1a6f5c9c41cd9ff1bf39d19115de8d081c29aca192abc251',
      118:'026a7d4c704c23696a9ad9b75900be5e29184bcda4bfeed1d3abe8dc8774c50e',
      251:'da5cddbda9eb2c0b5356ad1ffb1bec1aaeb58f0397da7f56a6166af668409df5'}
    ims={}
    for n,h in sha.items():
        path=Path(folder)/f'1006{n}.tif'
        verified(path,h)
        ims[n]=Image.open(path)
    def plate(name, width, parts):
        panels=[]
        for title, n, box in parts:
            a=ims[n].crop(box).convert('RGB')
            panels.append((title,a.resize((width,round(a.height*width/a.width)),Image.Resampling.LANCZOS)))
        im=Image.new('RGB',(width, sum(54+a.height for _,a in panels)),'#faf8f1')
        d=ImageDraw.Draw(im)
        font=ImageFont.truetype('DejaVuSans.ttf',25)
        y=0
        for title, a in panels:
            d.text((16,y+11),title,fill='#17313c',font=font)
            im.paste(a,(0,y+54))
            y+=54+a.height
        im.save(name+'.jpg',quality=91,subsampling=0)
    plate('bulb',1180,[
        ('f18v    |    Large drawing',109,(830,2520,2580,3690)),
        ('f102r2    |    212 at lower left',251,(5240,2490,6820,3510))])
    plate('bar',1180,[
        ('f23r    |    Large drawing',118,(350,2400,2460,3420)),
        ('f102r2    |    213 at lower right',251,(6810,2520,7880,3350))])
    plate('context',1280,[
        ('f102r1    |    Two other long horizontal designs in the next panel to the left',251,(3030,200,5170,1620)),
        ('f102r2    |    Roots higher on the same panel, including a forked, cut example at right',251,(5480,1180,8050,1760)),
        ('f102r2    |    212 and 213 in place, photographed at the same scale',251,(5220,2460,7940,3520))])
    plate('writing',1440,[
        ('f18v    |    Lines 6 and 7',109,(1420,827,2690,1050)),
        ('f23r    |    Lines 9 and 10',118,(285,954,2120,1160)),
        ('f102r2    |    212, writing right of bulb     •     213, writing left of stalk, towards fold',251,(5820,2580,7370,2860))])
    # Main horizontal span estimated manually in the original files. The rightmost
    # fine tendril past the cut face is omitted in f23r. Retain all projections in 212.
    spans=[('f18v',109,870,2520,1500),('f23r',118,405,2305,1400),
           ('212',251,5290,6790,6500),('213',251,6850,7850,7300)]
    measures=[]
    for loc,n,l,r,x in spans:
        col=ims[n].crop((x,0,x+1,ims[n].height)).convert('L')
        ys=[i for i in range(col.height) if col.getpixel((0,i))>80]
        h=max(ys)-min(ys)
        measures.append([loc,'1006'+str(n),l,r,r-l,x,min(ys),max(ys),h,round((r-l)/h,3)])
    table('spans','drawing Yale x_left x_right span height_column y_first y_last height span_per_height',measures)
    # A second presentation at a common pixel scale with ticks outside the ink.
    img=Image.new('RGB',(1320,1310),'#faf8f1')
    draw=ImageDraw.Draw(img)
    font=ImageFont.truetype('DejaVuSans.ttf',24)
    y=0
    for (loc,n,l,r,x),top in zip(spans,[2830,2710,2770,2770]):
        x0=(l+r)//2-1320
        x0=min(max(0,x0),ims[n].width-2640)
        if n==251: x0=5520 if loc=='213' else 4420
        title=f'{loc}    |    {r-l:,} pixels'
        draw.text((24,y+6),title,font=font,fill='#17313c')
        a=ims[n].crop((x0,top,x0+2640,top+545)).resize((1320,273),Image.Resampling.LANCZOS)
        img.paste(a,(0,y+53))
        for xx in [l,r]:
            xx=(xx-x0)//2
            draw.polygon([(xx-6,y+41),(xx+6,y+41),(xx,y+52)],fill='#a74828')
        y+=326
    img.save('widths.jpg',quality=87)
    for a in ims.values(): a.close()

def table(name,header,rows):
    with open(name+'.tsv','w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
def prefix(x,y):
    return max((x[:j] for j in range(len(x)+1) if x[:j] in y),key=len)
def anywhere(x,y):
    return max((prefix(x[i:],y) for i in range(len(x))), key=len)
def compare(pack):
    data=verified(pack,'8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52')
    line_rows=[]; summary=[]; checks=[]
    for b in data.decode().split('===== BEGIN SOURCE: ')[1:6]:
        name=b.split()[0]
        rows={}; labels={}
        for line in b.splitlines():
            m=re.match(r'^<(f[^.,]+\.\d+),.([A-Za-z0-9]+)>\s+(.*)',line)
            if not m: continue
            loc,typ,s=m.groups()
            s=re.sub(r'<!.*?>|<[%$]>','',s)
            if typ=='P0':
                assert loc not in rows
                rows[loc]=s
            if loc in ['f102r2.21','f102r2.22']: labels[int(loc.split('.')[-1])+191]=s
        # Keep uncertain alternatives and extended codes opaque, so digits or letters
        # within them cannot count as literal matches. Retain letters in curved brackets
        # only insofar as the full candidate string lies within them.
        def plain(s): return re.sub(r'\[[^]]*\]|@\d+;', '#',s)
        joined={k:re.sub(r'[.,]|<->','',plain(s)) for k,s in rows.items()}
        pages=['f18v','f23r','f18r','f23v']
        for k,t in joined.items():
            if k.split('.')[0] in pages or k in ['f113r.35','f113r.36']:
                line_rows.append([name,k,rows[k],*[prefix(x,t) for x in labels.values()]])
        for num,x in labels.items():
            for page in pages:
                for mode,match,source in [('prefix',prefix,joined),('any',anywhere,joined),('prefix_keep_divisions',prefix,{k:plain(s) for k,s in rows.items()})]:
                    matches={k:match(x,t) for k,t in source.items() if k.startswith(page+'.')}
                    best=max(map(len,matches.values()))
                    hits=' '.join(k+'='+v for k,v in matches.items() if len(v)==best)
                    summary.append([name,num,x,page,mode,best,hits])
        left,right=labels.values()
        for pat in [left,right,left[:6],right[:4],right[-5:],right[:4]+'.*'+right[-5:]]:
            hits=[k for k,t in joined.items() if re.search(pat,t)]
            checks.append([name,len(rows),pat,len(hits),' '.join(hits)])
    table('lines','source locus P0 prefix212 prefix213',line_rows)
    table('peak','source fragment label page rule length best_rows',summary)
    table('check','source P0_rows pattern hits loci',checks)

if __name__=='__main__':
    compare(sys.argv[1])
    photos(sys.argv[2])
