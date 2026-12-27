"""Rebuild figure from checksummed TIFFs in archive 12."""
from measure import *
root=Path(sys.argv[1])
plate=Image.new('RGB',(1160,650),'#fcfbf7')
d=ImageDraw.Draw(plate)
def line(x,y,s,size=21,b=False,col='#193646'):
    d.text((x,y),s,col,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size))
line(30,18,'What happens to the apparent opening inside otal?',31,True)
line(30,66,'qokal.otal.otam     •     Green ticks enclose the middle group. Red marks the adjusted o–t guide.')
for x,loc,k,y,xs in [(30,'f106v.12',1006261,972,[2147,2191,2292]),(595,'f107r.41',1006262,2647,[1080,1123,1245])]:
    digest,f=next(r.split() for r in Path('TIFFS.sha256').read_text().splitlines() if str(k) in r)
    data=zipfile.ZipFile(root/'12.zip').read(f)
    assert hashlib.sha256(data).hexdigest()==digest
    im=Image.open(io.BytesIO(data))
    if x==30: ref=im.convert('L')
    l=(xs[0]+xs[2])//2-267
    line(x,112,loc,23,True)
    plate.paste(im.crop((l,y-70,l+535,y+58)),(x,150))
    for j,v in enumerate(xs):
        u=x+v-l
        d.line((u,251,u,284),['#006252','#b02d21','#006252'][j],3)
line(30,310,'f106v.12   /   One band, three cutoffs',25,True)
line(30,354,'Dark bars show occupied columns. The red line spans the measured opening. Details enlarged 3×.',20)
band=ref.crop((2057,957,2382,988)).filter(ImageFilter.MedianFilter(3))
for t,x in [(125,30),(140,405),(155,780)]:
    lab,_=label(np.asarray(band)<t,np.ones((3,3)))
    keep=(lab>0)&(np.bincount(lab.ravel())[lab]>=12)
    xs=apply(band,t,3)+2057
    _,a,b,g=list(widths(xs,[2057,2147,2191,2225,2261,2292,2382]))[1]
    line(x,402,f'Below {t}    ·    {g} columns',20,True)
    tile=np.full((38,114,3),232,dtype=np.uint8)
    tile[:31][keep[:,87:201]]=[42,55,57]
    tile[33:,keep[:,87:201].sum(0)>=3]=[28,58,76]
    plate.paste(Image.fromarray(tile).resize((342,114),Image.Resampling.NEAREST),(x,445))
    d.line((int(x+3*(a+1-2144)),569,int(x+3*(b-2144)-1),569),'#b02d21',5)
line(30,598,'The darkest cutoff drops most of the oval and a stem. The 45-column opening fails this check.',21)
plate.save('example.jpg',subsampling=0,quality=92)
