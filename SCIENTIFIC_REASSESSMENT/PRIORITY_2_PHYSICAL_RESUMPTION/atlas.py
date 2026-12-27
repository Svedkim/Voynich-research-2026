"""Render the observer photographs and control registration note. Pilot masks stay in place."""
from plates import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.colors import HexColor
from reportlab import rl_config
from reportlab.pdfbase.pdfmetrics import stringWidth
rl_config.useA85=0
c=Canvas('Atlas.pdf',pagesize=(640,820),invariant=1,pageCompression=1)
c.setTitle("At the stem | MS 408 photographic feasibility atlas")
c.setAuthor("Voynich Research | Scientific reassessment")
navy='#132e45'; ink='#283b4b'; muted='#465e72'; green='#006d6a'; rust='#a43c28'
def line(y,x=32,x2=608):
    c.setStrokeColor(HexColor('#c0cfd2'));c.setLineWidth(.55);c.line(x,y,x2,y)
def label(x,y,s,n=10,col=ink,b=False,w=None):
    f='Helvetica-Bold' if b else 'Helvetica'
    if w:n=min(n,n*w/max(1,stringWidth(s,f,n)))
    c.setFillColor(HexColor(col));c.setFont(f,n);c.drawString(x,y,s)
    assert x+stringWidth(s,f,n)<630,(s,n)
def pic(im,x,top,w,h,quality=78):
    im=im.convert('RGB');scale=min(w/im.width,h/im.height)
    img=io.BytesIO();im.save(img,'JPEG',quality=quality,optimize=True);img.seek(0)
    c.drawImage(ImageReader(img),x,top-scale*im.height,scale*im.width,scale*im.height)
def head(title,subtitle,group):
    c.bookmarkPage(str(c.getPageNumber()))
    c.addOutlineEntry(title,str(c.getPageNumber()))
    label(32,787,'MS 408    /    PHYSICAL RESUMPTION                                      14 DECEMBER 2026',9,green,True)
    label(495,787,group,9,green,True,113)
    label(32,754,title,23,navy,True)
    label(32,733,subtitle,10,muted,w=571)
    line(720);line(42)
    label(32,24,'Photographs courtesy of the Beinecke Rare Book and Manuscript Library, Yale University, MS 408.',8,muted)
    label(565,24,f'{c.getPageNumber():02}   /   12',8,navy,True)
def photo(p):return Image.open('geom/'+p+'.png')
K={r['id']:r for r in read('key.csv')}
M={r['page']:r for r in read('sources.csv')}
A,B=[{r['panel']:r for r in read(f'geometry_{x}.csv')} for x in 'AB']
head('Where could the writing resume?','Feasibility stopped before any pilot entrance was scored. Two details show why the approach and the corridor must coincide.','FIELD GUIDE')
for i,(site,title,body) in enumerate([('P07','A clear approach without a secure far limit','Both readers saw an approaching row. The opposing contour could not be projected across the covered band.'),('P10','A measurable chord without a clear split','Ink reaches the mask. Even the longer reading gives just 39 pixels of room. The protected entrance needs 73.')]):
    r=K[site];y=695-194*i
    label(32,y,f"{site}   /   {r['page']}     {title}",13,navy,True)
    pic(photo(r['panel']),32,y-11,576,125,86)
    label(32,y-149,body,10,ink,w=575)
    line(y-166)
label(32,302,'How to read the photographs',15,green,True)
for i,s in enumerate(['Left of the grey area, the red tick is the nominated row centre. Tick spacing is ten native pixels.',
'The grey area starts at horizontal zero. Trace the stalk in the exposed strips above and below it.',
'Do not infer where a line ends from the edge of the mask. The writing may continue underneath it.',
'Pages 2 and 3 show the eight selected controls. The entrance insets show the detector views.',
'Pages 4 to 10 preserve all 28 detailed pilot masks. The final pages show 23 earlier screen exclusions.']):
    label(32,276-19*i,s,10)
label(32,158,'Control K5    /    f7r',12,rust,True)
label(32,139,'The preset far edge missed the stalk by 100 pixels. The mask left about 13 pixels of the true entrance visible.',10)
label(32,122,'The onset readers saw a different empty patch. The inset on page 3 preserves that mistake.',10)
label(32,89,'All coordinates are native TIFF pixels. Views are scaled for display. The accompanying tables retain both readings.',9,muted)
c.showPage()
C=read('calibration.csv')
why=['Both readers doubted the contours.','Both readers accepted the geometry.','Faint edge and oblique leaf. Both readers uncertain.','Both readers accepted the geometry.',
     'Invalid reference. Both placed the far edge at 1500.','Both called the limit an edge. The key records a gutter.',
     'Same edge and gutter classification conflict as K6.','One reader doubted the registration.']
for j in range(2):
    head(['Shorter reference chords','Longer reference chords'][j],'Left shows masked geometry. Right shows the separate fixed entrance between cyan and orange ticks. White ticks bound the row.','CONTROLS')
    for i in range(4):
        t=i+4*j; r=C[t];v=K[r['id']];y=696-i*165
        label(32,y,f"{r['id']}   /   {v['page']}    y {v['y']}    {v['panel']} + {r['view']}",12,navy,True)
        label(385,y,'KEY   '+r['key'].upper(),9,green,True)
        label(475,y,'GEOMETRY   '+('PASS' if r['geometry']=='1' else 'FAIL'),9,green if r['geometry']=='1' else rust,True)
        pic(photo(v['panel']),32,y-12,434,100,82)
        pic(Image.open('entrance/'+r['view']+'.png'),480,y-12,124,103,89)
        label(32,y-132,why[t],10,rust if t==4 else ink,b=t==4)
        label(377,y-132,'Both entrance readers matched the preset key.',9,muted)
        line(y-145)
    c.showPage()
data=read('admission.csv')
for j in range(7):
    part=data[4*j:4*j+4]
    head('Masked approaches   /   '+part[0]['id']+' to '+part[-1]['id'],'The two judgments below each crop give outline quality and approach status, respectively. No pilot onset was read.','PILOT')
    for i,r in enumerate(part):
        v=r['panel'];y=696-i*165
        label(32,y,f"{r['id']}   /   {r['page']}    {r['sheet']}     {v}",12,navy,True)
        label(240,y,f"y {r['y']}    curtain x {r['curtain']}",10,muted)
        label(490,y,r['status'].upper(),10,rust,True)
        pic(photo(v),32,y-9,576,107,77)
        label(32,y-133,'     '.join(f"{k}    {u[v]['geometry']} / {u[v]['approach']}" for k,u in [('A',A),('B',B)]),9,ink,True,w=280)
        label(328,y-133,r['reason'].replace(' | ',' + '),9,muted,w=277)
        line(y-145)
    c.showPage()
early=[r for r in read('prospects.csv') if not r['curtain']]
for j in range(2):
    head('Guide exclusions   /   '+str(j+1),'These guide strips were rejected before a detailed approach view was made. The centre label gives index, side and y.','SCREEN')
    for i,r in enumerate(early[j*12:j*12+12]):
        idx=int(r['index'])-1
        im=Image.open(f'screen/guide{idx//24}.jpg')
        a,b=idx%4*357,idx%24//4*256
        x=32+i%3*194;y=697-i//3*165
        label(x,y,r['id']+'    '+r['screen_reason'],9,navy,True,w=181)
        pic(im.crop((a,b,a+350,b+253)),x,y-9,181,133,78)
    c.showPage()
c.save()
