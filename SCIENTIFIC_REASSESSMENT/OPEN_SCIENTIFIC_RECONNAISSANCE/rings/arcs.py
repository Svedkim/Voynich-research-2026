"""A common angular scale for the five selected sectors. Run python arcs.py TIFF_DIRECTORY.
Two candidate interruptions in the writing are picked out for inspection.
Uses strips.py and sector.py. No alteration of tones or ink.
"""
from strips import band, Image, ImageDraw, ImageFont, Path, sys, pages, hits, bearing
def font(size,bold=False):
    return ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
paper='#FAF8F3'
ink='#192F3C'
blue='#07636D'
rust='#993F13'
w=1680
out=Image.new('RGB',(w,1700),paper)
d=ImageDraw.Draw(out)
d.text((32,20),'Does the same group mark a break in the writing?',font=font(45,True),fill=ink)
d.text((35,89),'One scale for all five arcs. Teal marks the first loop. Rust marks two possible breaks judged without the key.',font=font(27),fill=blue)
for j,(item,radius) in enumerate(zip(hits[:5],[875,1140,1120,1160,970])):
    page=item[0].split('.')[0]
    y=161+292*j
    name=pages[page][-1]
    tile=band(Path(sys.argv[1]),page,250,radius).crop((0,23,1400,254))
    out.paste(tile,(237,y+38))
    d.text((35,y+59),name,font=font(33,True),fill=ink)
    d.text((35,y+116),item[0],font=font(29),fill=blue)
    for a in range(250,351,10):
        x=237+(a-250)*14
        d.text((x,y+11),str(a)+'°',font=font(20),fill=ink,anchor='mm')
        d.line((x,y+23,x,y+35),fill=ink,width=2)
    for a,color in [(bearing(item),blue),({1:261,4:323}.get(j),rust)]:
        if a is None:continue
        x=round(237+14*(a-250))
        d.polygon([(x-11,y+27),(x+11,y+27),(x,y+46)],fill=color)
        d.polygon([(x-11,y+271),(x+11,y+271),(x,y+252)],fill=color)
d.text((35,1642),'Beinecke MS 408   /   Yale University Library     •     Polar projection, 250° to 350° clockwise from scan top. See full strips for all readings.',font=font(22),fill=ink)
out.save('arcs.jpg',quality=94,subsampling=0)
