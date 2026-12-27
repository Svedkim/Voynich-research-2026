"""Second Libra and Scorpio sites on the same scale. Run python other.py TIFF_DIRECTORY."""
from strips import *
paper='#FAF8F3'
ink='#192F3C'
rust='#993F13'
def font(size,bold=False):
    return ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
out=Image.new('RGB',(1240,830),paper)
d=ImageDraw.Draw(out)
d.text((36,19),'What happens on the other side of the top?',font=font(40,True),fill=ink)
d.text((36,85),'Libra has a separate group. The two Scorpio candidates depend on the division rule.',font=font(25),fill='#07636D')
for j,(page,r,angles) in enumerate([('f72v1',1160,[27.7]),('f73r',970,[18.5,37.5])]):
    y=155+j*306
    tile=band(Path(sys.argv[1]),page,0,r).crop((0,55,980,287))
    out.paste(tile,(212,y+38))
    d.text((35,y+70),pages[page][-1],font=font(32,True),fill=ink)
    d.text((35,y+125),page,font=font(26),fill=ink)
    for a in range(0,71,10):
        x=212+14*a
        d.text((x,y+11),str(a)+'°',font=font(20),fill=ink,anchor='mm')
        d.line((x,y+23,x,y+35),fill=ink,width=2)
    for a in angles:
        x=round(212+14*a)
        d.polygon([(x-11,y+29),(x+11,y+29),(x,y+48)],fill=rust)
        d.polygon([(x-11,y+281),(x+11,y+281),(x,y+262)],fill=rust)
d.text((35,777),'Beinecke MS 408   /   Yale University Library    •    Polar projection, approximate locations clockwise from scan top.',font=font(20),fill=ink)
out.save('other.jpg',quality=94,subsampling=0)
