"""Draw the data plate from four Yale details at the same scale. Coordinates in pixels."""
from PIL import Image,ImageDraw,ImageFont
import pandas as pd
from pathlib import Path
df=pd.read_csv('results/joined.csv').merge(pd.read_csv('results/height.csv'),on='id').merge(pd.read_csv('work/anchors.csv'),on='id')
out=Image.new('RGB',(1260,1050),'#f9f8f3')
d=ImageDraw.Draw(out)
ink='#172c38';teal='#006256';rust='#a33718'
def label(x,y,s,size,bold=False,fill=ink):
 font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
 d.text((x,y),s,font=font,fill=fill)
label(48,28,'VOYNICH    /    QUIRE 20                                          PHOTOGRAPHIC REPLICATION    •    146',18,True,teal)
label(46,68,'How high is the crossbar?',42,True)
label(48,131,'Two occurrences of EVA k on each line, aligned at the feet of the stems.',23)
label(48,174,'WITHIN THE UPPER LINE’S SPAN',18,True)
label(657,174,'BEYOND THE UPPER LINE’S END',18,True)
for i,(line,ids) in enumerate([('f114v.20',[414,579]),('f115v.37',[377,416])]):
 yy=212+363*i
 for j,site in enumerate(ids):
  z=df[df.id==site].iloc[0]
  assert z.checked_zone==2*j-1
  page=Image.open(next(Path('images').glob('*_'+z.page+'_*.tif')))
  x,y=round(z.x),round(z.baseline)
  xx=48+609*j
  out.paste(page.crop((x-94,y-83,x+91,y+7)).resize((555,270),Image.Resampling.LANCZOS),(xx,yy))
  color=teal if i==0 else rust
  lo=yy+int(round(3*(z.baseline-y+83)));hi=yy+int(round(3*(z.bridge_y-y+83)))
  xbar=xx+180
  for h in (lo,hi):
   d.line((xbar-8,h,xbar+31,h),fill='white',width=6)
   d.line((xbar-8,h,xbar+31,h),fill=color,width=3)
  d.line((xbar,hi,xbar,lo),fill='white',width=6)
  d.line((xbar,hi,xbar,lo),fill=color,width=3)
  label(xx,yy+280,f'{line}   •   {z.bridge:.1f} px',24,True,color)
  label(xx+340,yy+285,'Site '+str(site),19,False)
d.line((48,918,1212,918),fill='#9eaca9',width=2)
label(48,936,'The first pair follows the usual trend. The second reverses it. Both were selected after scoring.',21)
label(48,982,'Beinecke Library, Yale University  •  MS 408  •  1006273 and 1006275  •  Brackets show measured heights.',18)
out.save('results/examples.jpg',quality=92,subsampling=0)
