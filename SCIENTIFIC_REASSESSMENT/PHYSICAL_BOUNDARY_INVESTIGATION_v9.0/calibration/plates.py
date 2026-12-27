"""Reproduce comparison plates from the original reader packets. No synthesized manuscript strokes."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import csv,sys
D=Path(__file__).resolve().parent
P=Path(sys.argv[1])
def font(size,bold=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
ink='#183544';teal='#14665D';rust='#99431D';paper='#F8F7F2'
def put(a,x,y,s,size=22,b=False,col=ink):
 ImageDraw.Draw(a).text((x,y),s,font=font(size,b),fill=col)
def shot(n,view):
 im=Image.open(P/(view+str((n-1)//4+1)+'.jpg'))
 y=((n-1)%4)*277
 return im.crop((0,y,2000,y+277))
def line(a,y):ImageDraw.Draw(a).line((40,y,a.width-40,y),fill='#BCCBC9',width=2)
out=Image.new('RGB',(1430,1118),paper)
put(out,44,28,'MS 408    /    PHYSICAL BOUNDARY INVESTIGATION                                   CALIBRATION    •    QUIRE A',19,True,teal)
put(out,42,66,'Which outline reaches the row first?',42,True)
put(out,44,133,'The grey strip hides the projected row. Red marks show the edges of the 22-pixel band in the revealed crop.',22)
put(out,44,192,'MASKED VIEW',19,True,teal);put(out,744,192,'VISIBLE REFERENCE',19,True,teal)
def pair(n,l,y,top,caption,col):
 line(out,y);put(out,44,y+12,top,25,True,col)
 for x,view in [(44,'masked'),(744,'visible')]:
  a=shot(n,view).crop((85+l,0,85+l+640,277))
  out.paste(a,(x,y+62))
  if view=='visible':
   d=ImageDraw.Draw(out)
   for h in (-11,11):
    t=y+62+138+h
    d.line((x-10,t,x+8,t),fill='#CF2025',width=3);d.line((x+632,t,x+650,t),fill='#CF2025',width=3)
 put(out,44,y+349,caption,21)
pair(5,280,224,'C05   /   f8v     A continuous stem','Both masked readers placed the stem at 615 pixels from the field origin. The visible reader placed it at 612.',teal)
pair(17,440,631,'C17   /   f2v     A leaf grazes the band','Both readers withheld judgment. The visible reader identified the lower edge of the leaf before the upright stalk.',rust)
line(out,1034)
put(out,44,1050,'Distances use the original photograph scale. These examples illustrate measurement reliability only.',19)
put(out,44,1080,'Beinecke Rare Book and Manuscript Library, Yale University, MS 408    •    Yale 1006091 and 1006079',17,False,teal)
out.save(D/'Contours.jpg',quality=92,subsampling=0)
# Four sites per sheet, including all controls. Keep each row and both readers' presentation conditions.
L=list(csv.DictReader((D/'Assessment.csv').open()))
for j in range(7):
 page=Image.new('RGB',(1616,2320),paper)
 put(page,36,20,'MS 408    /    MASKED AND VISIBLE READINGS                                         CALIBRATION    •    %d / 7'%(j+1),23,True,teal)
 for k,r in enumerate(L[j*4:j*4+4]):
  y=78+k*553
  line(page,y);i=int(r['ID'][1:])
  label='row' if r['kind']=='row' else 'control'
  result='Both passed' if r['both_pass']=='1' else 'Control rejected' if label=='control' else 'Incomplete or outside tolerance'
  put(page,36,y+8,f"{r['ID']}    {r['page']}   /   y {r['centre']}   /   {label}",24,True)
  put(page,1060,y+8,result,23,True,teal if r['both_pass']=='1' else rust)
  for order,v in enumerate(['masked','visible']):
   a=shot(i,v).resize((1560,216),Image.Resampling.LANCZOS)
   page.paste(a,(28,y+48+order*219))
  def show(k):return r[k]+' '+r[k+'_x'] if r[k]=='OK' else r[k]
  put(page,38,y+493,'Cedar   '+show('cedar')+'             Pine   '+show('pine')+'             Visible   '+show('ref'),23)
 put(page,36,2288,'Yale University, Beinecke Library, MS 408   •   Top image masked, lower image revealed. Read distances from the ruler in native pixels.',18)
 page.save(D/f'Panel{j+1}.jpg',quality=83,optimize=True)
