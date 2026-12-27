"""Yale MS 408. Run python plates.py TIFF_FOLDER in an empty directory.
Crop positions and approximate guide ticks use native pixels. Requires Pillow and DejaVu Sans.
"""
from PIL import Image, ImageFont, ImageDraw
from pathlib import Path
import sys
root=Path(sys.argv[1])
def font(n,b=False):
    return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
ink='#192F3C'
teal='#07636D'
paper='#FAF8F3'
def plate(name,head,desc,rows):
    w=1560
    out=Image.new('RGB',(w,4200),paper)
    d=ImageDraw.Draw(out)
    d.text((40,24),head,font=font(46,True),fill=ink)
    d.text((41,93),desc,font=font(26),fill=teal)
    y=158
    for oid,box,locus,reading,xs in rows:
        d.line((40,y,w-38,y),fill='#bec9c4',width=2)
        d.text((42,y+19),locus,font=font(31,True),fill=ink)
        d.text((334,y+20),reading,font=font(29),fill=teal)
        d.text((w-41,y+25),str(oid),font=font(21),fill=ink,anchor='ra')
        file,=root.glob('*'+str(oid)+'.tif')
        with Image.open(file) as tif:
            frame=tif.crop(box).convert('RGB')
        scale=(w-80)/frame.width
        frame=frame.resize((w-80,round(frame.height*scale)),Image.Resampling.LANCZOS)
        y+=83
        out.paste(frame,(40,y))
        for coord in xs:
            x=round(40+(coord-box[0])*scale)
            d.polygon([(x-10,y-16),(x+10,y-16),(x,y-1)],fill=teal)
        y+=frame.height+27
    d.text((41,y+6),'Beinecke MS 408   /   Yale University Library      •      Upright details at different scales. No contrast adjustment.',font=font(23),fill=ink)
    out.crop((0,0,w,y+69)).save(name,quality=95,subsampling=0)
plate('repeats.jpg','What changes when the same sequence repeats?',
      'The two ticks locate comparable gaps within each pair. Distances are in pixels on the original photograph.',[
 (1006221,(1610,413,2240,532),'f81v.2','ol.kain.olkain     /     31 → 10 px',[1759,2016]),
 (1006251,(890,2320,1510,2470),'f101v.19','chor.or.choror     /     66 → 8 px',[1119,1364]),
 (1006113,(790,1075,1450,1207),'f20v.7','shocthy.sho.cthy     /     8 → 22 px',[945,1182]),
 (1006209,(1200,2073,1810,2244),'f75v.41','ol,shey.ol.shey     /     19 → 27 px     /     doubtful division',[1382,1595])])
plate('turns.jpg','The order of the parts on f81r',
      'Read the last group on line 11, then the second and third groups on line 12. Compare the adjoining folios.',[
 (1006220,(417,1280,1580,1560),'f81r.11–12','… oltedy    /    ychedy.tedy.ol.sheedy.qokeey.loly',[]),
 (1006217,(995,655,2520,915),'f79v.8','… tedyol.sheedy.qokeey …',[]),
 (1006214,(315,977,1845,1140),'f78r.12','… otedy.ol.tedy …',[]),
 (1006221,(800,336,2590,738),'f81v.2–4','ol.kain.olkain    /    … oldy    /    … dy.ol,kaiin …',[]),
 (1006113,(800,1212,2050,1470),'f20v.9–10','… cho.cthy.chol …    /    … chocthy.chol …',[])])
