from pathlib import Path
import pandas as pd, numpy as np
from PIL import Image,ImageDraw
import hashlib,random
Path('work').mkdir(exist_ok=True)
Path('results').mkdir(exist_ok=True)
pages=pd.read_csv('input/pages.csv')
l=pd.read_csv('input/lines.csv').sample(frac=1,random_state=14651).reset_index(drop=True)
l['line_id']=l.index+1
l[['line_id','page','top_y','start']].to_csv('work/upper.csv',index=False)
s=pd.read_csv('input/sites.csv').merge(pd.read_csv('input/obs.csv')[['word_id','y1']],on='word_id',validate='1:1').sample(frac=1,random_state=14652).reset_index(drop=True)
s['id']=s.index+1
s['y']=s.y1
s[['id','page','x','y']].to_csv('work/anchors.csv',index=False)
s.merge(l[['loc','line_id']],on='loc').to_csv('work/link.csv',index=False)
im={}
rows=[]
for p in pages.itertuples():
 f=next(Path('images').glob('*_'+p.page+'_*.tif'))
 im[p.page]=Image.open(f).convert('RGB')
 assert im[p.page].size==(p.width,p.height)
 rows.append([p.page,p.oid,f.name,p.width,p.height,hashlib.sha256(f.read_bytes()).hexdigest()])
pd.DataFrame(rows,columns=['page','oid','file','width','height','tiff_sha256']).to_csv('results/images.csv',index=False)
for i in range(0,len(s),80):
 out=Image.new('RGB',(10*148,8*188),'#efefef')
 d=ImageDraw.Draw(out)
 for r in s.iloc[i:i+80].itertuples():
  x,y=round(r.x),round(r.y)
  a,b=148*((r.id-1)%10),188*(((r.id-1)%80)//10)
  patch=im[r.page].crop((x-35,y-76,x+35,y+8)).resize((140,168))
  out.paste(patch,(a+4,b+16))
  d.text((a+8,b+1),str(r.id),fill='black',font_size=13)
  d.polygon([(a+69,b+9),(a+79,b+9),(a+74,b+15)],fill='blue')
  d.line((a+74,b+184,a+74,b+187),fill='blue')
 out.save('work/plate%02d.jpg'%(i//80+1),quality=94)
# Physical-height plates. Labels on the rulers indicate native pixels above anchor.
for i in range(0,len(s),50):
 out=Image.new('RGB',(10*154,5*280),'#f7f7f7')
 d=ImageDraw.Draw(out)
 for r in s.iloc[i:i+50].itertuples():
  x,y=round(r.x),round(r.y)
  a,b=154*((r.id-1)%10),280*(((r.id-1)%50)//10)
  out.paste(im[r.page].crop((x-30,y-117,x+30,y+11)).resize((120,256)),(a+29,b+20))
  d.text((a+33,b+1),str(r.id),fill='black',font_size=14)
  d.polygon([(a+84,b+9),(a+94,b+9),(a+89,b+18)],fill='blue')
  for u in range(-5,116,5):
   v=b+254-2*u
   if u%10==0:d.text((a+18,v),str(u),anchor='rm',font_size=11,fill='#073e70')
   d.line((a+19 if u%10==0 else a+25,v,a+29,v),fill='#073e70')
   d.line((a+148,v,a+153 if u%10==0 else a+150,v),fill='#073e70')
 out.save('work/ruler%02d.jpg'%(i//50+1),quality=95)
