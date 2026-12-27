"""Re-use the published Dark Taurus loop from Continuation 04 (positions.csv)."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys, csv, math, itertools
pts=[(3406,2124),(3286,1649),(2999,1510)]
names=['Label    /    otaiin.otain','Inner    /    oteos.aiin','Inner    /    otaiin']
def angle(i,x=0,y=0):
 u,v=pts[i]
 return math.degrees(math.atan2(u-3230-x,1380+y-v))%360
with open('alignment.csv','w') as f:
 w=csv.writer(f);w.writerow('start x y angle signed_from_label min_signed max_signed'.split())
 for i,(u,v) in enumerate(pts):
  grid=[angle(i,x,y)-angle(0,x,y) for x,y in itertools.product(range(-40,41,5),repeat=2)]
  w.writerow([names[i],u,v,*[round(x,2) for x in (angle(i),angle(i)-angle(0),min(grid),max(grid))]])
im=Image.new('RGB',(1310,805),'#faf9f5');d=ImageDraw.Draw(im)
def text(x,y,s,z=20,c='#183246',b=False):
 d.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',z),fill=c)
text(32,20,'Dark Taurus    /    Which opening lies on the same ray?',35,b=True)
text(32,82,'The nearest of these two inner openings begins with a different group. The dashed line projects the label bearing.',21)
src=Image.open(Path(sys.argv[1])/'1006203.tif')
im.paste(src.crop((2810,1320,3630,2190)).resize((574,609)),(32,146))
for r in range(0,766,21):
 a=math.radians(angle(0))
 d.line([(326+h*math.sin(a)*.7,188-h*math.cos(a)*.7)for h in (r,r+10)],'#006a65',2)
for i,(u,v) in enumerate(pts):
 c=['#006a65','#9d4614','#9d4614'][i];x=32+(u-2810)*.7;y=146+(v-1320)*.7
 d.ellipse((x-10,y-10,x+10,y+10),outline=c,width=3)
 d.ellipse((x+10,y-33,x+38,y-5),fill=c)
 text(x+18,y-30,str(i+1),17,'white',True)
 top=150+196*i
 text(641,top,f'{i+1}    {names[i]}      {angle(i):.1f}°',23,c,True)
 # Use a larger source rectangle so the complete rotated strip is available.
 crop=src.crop((u-590,v-590,u+590,v+590)).rotate(angle(i),resample=Image.Resampling.BILINEAR).crop((515,530,1120,650))
 im.paste(crop,(641,top+49));d.polygon([(708,top+38),(724,top+38),(716,top+50)],c)
text(32,766,'Yale 1006203   •   ZL readings. The inner division at the start of oteos varies by transcription. Native-scale details at right.',18)
im.save('alignment.jpg',quality=94,subsampling=0)
