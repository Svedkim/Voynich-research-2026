"""Inventory and render inner zodiac Cc records. See README.md for inputs."""
import sys, re, csv, hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.ndimage import map_coordinates

HERE=Path(__file__).resolve().parent
# First Cc line on each leaf is the excluded outer text.
outer=dict(zip("f70v2.1 f70v1.1 f71r.1 f71v.1 f72r1.1 f72r2.6 f72r3.1 f72v3.1 f72v2.1 f72v1.1 f73r.5 f73v.5".split(),
               "Pisces|Dark Aries|Light Aries|Light Taurus|Dark Taurus|Gemini|Cancer|Leo|Virgo|Libra|Scorpio|Sagittarius".split("|")))
# Hand-picked boundaries in clockwise page angle, estimated radius along text midline.
# locus: Yale image ID, center x, center y, left degree, right degree, radius in pixels
picks={
    'f70v2.32':(1006200,2015,1740,220.5,234.5,564),
    'f71r.12': (1006202,1280,1760,311.2,321.0,770),
    'f72r1.18':(1006203,3230,1380,166.5,191.5,280),
    'f72r3.14':(1006203,7015,1450,349.2,357.4,835),
    'f72r3.34':(1006203,7015,1450,168.0,200.0,205),
}
# Pixel centers of the initial o on each unannotated 540 x 118 strip
loops=[(213,68),(215,67),(217,64),(220,68),(223,65)]
def records(p):
    data=p.read_bytes()
    assert hashlib.sha256(data).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
    section=data.decode().split('===== BEGIN SOURCE: ZL3b-n.txt =====')[1].split('===== END SOURCE:')[0]
    labels=[]
    for o,panel in outer.items():
        page=o.split('.')[0]
        for line,raw in re.findall('^<('+page+r'\.\d+),.Lz>\s*([^\n]+)',section,flags=re.M):
            norm=re.sub(r'<[^>]*>','',raw)
            norm=re.sub(r'\[([^]:]+)[^]]*\]',r'\1',norm)
            tokens=norm.replace(',','').strip().strip('.').split('.')
            labels.append(dict(panel=panel,locus=line,normalized='.'.join(tokens),n_tokens=len(tokens),n_hits=tokens.count('oteos')))
    assert [l['locus'] for l in labels if l['n_hits']]==['f71r.2']
    save_csv('labels.csv',labels)
    print('labels',len(labels),sum(l['n_tokens'] for l in labels))
    rows=[]
    for o,panel in outer.items():
        page=o.split('.')[0]
        rings=re.findall('^<('+page+r'\.\d+),.Cc>\s*([^\n]+)',section,flags=re.M)
        assert rings[0][0]==o
        for band,(line,raw) in enumerate(rings[1:],2):
            norm=re.sub(r'<[^>]*>','',raw)
            norm=re.sub(r'\[([^]:]+)[^]]*\]',r'\1',norm)
            tokens=norm.replace(',','').strip().strip('.').split('.')
            assert all(tokens)
            hits=[i for i,t in enumerate(tokens) if t=='oteos']
            row=dict(panel=panel,locus=line,band_from_outer=band,n_tokens=len(tokens),n_hits=len(hits),
                     n_hits_split_commas=norm.replace(',','.').split('.').count('oteos'),
                     other_substrings='|'.join(t for t in tokens if 'oteos' in t and t!='oteos'),
                     normalized='.'.join(tokens))
            rows.append(row)
    assert len(rows)==24 and sum(r['n_hits'] for r in rows)==len(picks)
    return rows

def save_csv(name,rows):
    with (HERE/name).open("w",newline="",encoding="utf8") as out:
        w=csv.DictWriter(out,list(rows[0])); w.writeheader(); w.writerows(rows)

def strip(path,x,y,m,r):
    # 540 x 118 original pixels, uniform angle within each row at local radius r.
    t=np.deg2rad(m)+np.arange(-270,270)[None,:]/r
    rr=r-np.arange(-59,59)[:,None]
    v=y-rr*np.cos(t); u=x+rr*np.sin(t)
    x0,y0=int(u.min())-2,int(v.min())-2
    with Image.open(path) as im:
        src=np.asarray(im.crop((x0,y0,int(u.max())+3,int(v.max())+3)).convert("RGB"))
    return Image.fromarray(np.stack([map_coordinates(src[:,:,k],[v-y0,u-x0],order=1) for k in range(3)],axis=-1))

def main(pack,src):
    rows=records(Path(pack)); save_csv('inventory.csv',rows)
    hits=[]
    canvas=Image.new('RGB',(1200,1145),'#f8f7f3')
    d=ImageDraw.Draw(canvas)
    def label(x,y,s,size=21,bold=False,fill='#152e38'):
        f=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
        d.text((x,y),s,font=f,fill=fill)
    teal='#00756f'; rust='#b34926'; muted='#4c6165'
    label(40,30,'Where does oteos fall on the inner rings?',36,True)
    label(40,90,'Five exact readings across 24 inner text bands   /   ZL3b-n   /   Uncertain spaces joined',22,False,muted)
    label(40,149,'PANEL  /  TEXT BAND',17,True,muted)
    label(340,149,'CLOCKWISE FROM TOP',17,True,muted)
    label(620,149,'UNROLLED INK   /   TEAL BRACKET MARKS TOKEN',17,True,muted)
    for i,(line,(img,x,y,a,b,r)) in enumerate(picks.items()):
        row,=[v for v in rows if v['locus']==line]
        words=row['normalized'].split('.')
        j=words.index('oteos'); context='.'.join(words[j-1:j+2])
        m=round((a+b)/2,1)
        u,v=loops[i]
        odeg=m+np.rad2deg((u-270)/r)
        orad=r+59-v
        t=np.deg2rad(odeg)
        hit=dict(panel=row['panel'],locus=line,token_one_based=j+1,context=context,
                 yale_id=img,center_x=x,center_y=y,angle_start=a,angle_end=b,
                 angle_mid=m,reference_radius_px=r,first_o_deg=round(odeg,1),first_o_x=round(x+orad*np.sin(t)),
                 first_o_y=round(y-orad*np.cos(t)),in_sector=int(290<=odeg<=306))
        hits.append(hit)
        path,=Path(src).glob('*'+str(img)+'.tif')
        cy=265+i*175
        d.line((40,cy-79,1160,cy-79),fill='#cad3ce',width=1)
        label(40,cy-54,row['panel'],25,True)
        label(40,cy-14,line+'   /   band '+str(row['band_from_outer']),20,False,muted)
        label(40,cy+25,context,19)
        cx=400; rect=(cx-51,cy-51,cx+51,cy+51)
        d.ellipse(rect,outline='#afbebf',width=2)
        d.line((cx,cy-57,cx,cy-44),fill=muted,width=2)
        d.arc(rect,200,216,fill=rust,width=9)
        ux,uy=cx+51*np.sin(t),cy-51*np.cos(t)
        d.line((cx,cy,ux,uy),fill=teal,width=4)
        d.ellipse((ux-6,uy-6,ux+6,uy+6),fill=teal)
        label(474,cy-32,f'{odeg:.1f}°',25,True,teal)
        label(474,cy+8,f'Mid {m:.1f}°',17,False,muted)
        canvas.paste(strip(path,x,y,m,r),(620,cy-59))
        k=round(np.deg2rad((b-a)/2)*r)
        d.line([(890-k,cy+61),(890-k,cy+68),(890+k,cy+68),(890+k,cy+61)],fill=teal,width=4)
    d.line((40,1057,1160,1057),fill='#cad3ce')
    label(40,1070,'Rust marks the 290–306° comparison sector. Teal marks the first o. Mid gives the token midpoint.',21,False,rust)
    label(40,1104,'Beinecke MS 408   /   Yale images 1006200, 1006202, 1006203   /   Radius varies by band.',18,False,muted)
    canvas.save(HERE/'inner_plate.jpg',quality=94,subsampling=0)
    save_csv("locations.csv",hits)
    sectors(rows,src)
    print(len(rows),'bands',sum(v['n_tokens'] for v in rows),'tokens',len(hits),'exact hits',sum(v['n_hits_split_commas'] for v in rows),'split hits')
# Sector radius and approximate contextual readings by Cc band, from outside in.
groups=[
(0,2015,1740,[(945,'otar.am'),(568,'daly.oteoal')]),
(1,1670,1672,[(669,'dalals.otecheo')]),
(2,1280,1760,[(770,'divider / oteody'),(315,'okeol / gap')]),
(3,1425,1420,[(590,'okol.sheeor'),(259,'oteey')]),
(3,3230,1380,[(588,'otey.shetey'),(252,'atchor.chckhy')]),
(3,5158,1400,[(543,'aiin / oteey'),(253,'otoar.airaloy')]),
(3,7015,1450,[(829,'otey.okoey'),(520,'arary.eeerche@212;shees'),(170,'okeos')]),
(4,2280,1770,[(892,'obscured by fold'),(325,'okeseesarchkeeol ?')]),
(4,4620,1780,[(780,'oteesody'),(320,'otaiin.otshedy')]),
(5,1645,1695,[(660,'otoltopar.oteolaiin'),(244,'otalal')]),
(6,1264,1716,[(572,'dal.cheesy'),(247,'osaiin')]),
(7,1665,1680,[(591,'oteotos'),(230,'otedchor')])]
def sectors(rows,src):
    # Two plates of 12 records, with preserved local aspect and a fixed angular window.
    out=[]
    source=[]
    for suffix,x,y,positions in groups:
        for r,note in positions:
            source.append((1006200+suffix,x,y,r,note))
    source.append((1006202,1280,1760,980,'oteos.arar'))
    rows=rows+[dict(panel='Light Aries',locus='f71r.2')]
    for j in range(2):
        panels=12+j
        canvas=Image.new("RGB",(1300,205+panels*130),'#f8f7f3')
        d=ImageDraw.Draw(canvas)
        def label(x,y,s,size=21,bold=False,fill='#152e38'):
            f=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
            d.text((x,y),s,font=f,fill=fill)
        label(36,23,f'Inner rings at 290–306°    /    {j+1} of 2',34,True)
        label(36,82,'Each strip spans 275–321° clockwise. The orange bar marks the sector. Text at left gives nearby ZL readings.',20)
        label(36,118,'Beinecke MS 408   /   Angles share a panel centre. Vertical scale stays in scan pixels. Horizontal scale follows angle.',18,False,'#506064')
        for h in range(panels):
            i=h+12*j
            img,x,y,r,note=source[i]
            row=rows[i]
            locus=row['locus']
            out.append(dict(panel=row['panel'],locus=locus,kind='Cc' if i!=24 else 'Lz',yale_id=img,x=x,y=y,radius=r,nearby_context=note))
            path,=Path(src).glob('*'+str(img)+'.tif')
            # Sample 920 columns directly at 20 pixels/degree
            t=np.deg2rad(275+np.arange(920)[None,:]/20)
            rr=r-np.arange(-52,52)[:,None]
            v=y-rr*np.cos(t); u=x+rr*np.sin(t)
            x0,y0=int(u.min())-2,int(v.min())-2
            with Image.open(path) as im:
                px=np.asarray(im.crop((x0,y0,int(u.max())+3,int(v.max())+3)).convert('RGB'))
            piece=Image.fromarray(np.stack([map_coordinates(px[:,:,k],[v-y0,u-x0],order=1) for k in range(3)],axis=-1))
            top=175+130*h
            d.line((36,top-11,1264,top-11),fill='#cbd4ce',width=1)
            label(36,top+4,row['panel'] if i!=24 else 'Separate figure label',23,True)
            label(36,top+39,locus + ('   /   Lz' if i==24 else ''),19)
            label(36,top+71,note,18,False,'#006f66')
            canvas.paste(piece,(344,top))
            d.line((644,top-3,964,top-3),fill='#d25611',width=5)
            d.line((644,top+106,964,top+106),fill='#d25611',width=5)
        canvas.save(HERE/f'sector_{j+1}.jpg',quality=91,subsampling=0)
    save_csv('sectors.csv',out)
if __name__=='__main__':
    main(*sys.argv[1:])
