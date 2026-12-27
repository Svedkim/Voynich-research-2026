from pathlib import Path
import pandas as pd
from PIL import Image,ImageDraw
old=pd.concat([pd.read_csv(f'results/ruler{i}.csv') for i in [1,2]])
sample=pd.concat([old[old.total<0],old[old.total>0].sample(99,random_state=1825)]).sample(frac=1,random_state=901).reset_index(drop=True)
sample['no']=sample.index+1
sample=sample.merge(pd.read_csv('work/anchors.csv'),on='id',how='left')
sample[['no','id']].to_csv('work/wide_ids.csv',index=False)
im={p:Image.open(next(Path('images').glob('*_'+p+'_*.tif'))).convert('RGB') for p in set(sample.page)}
for i in range(0,len(sample),25):
 out=Image.new('RGB',(5*286,5*342),'#f7f7f7')
 d=ImageDraw.Draw(out)
 for r in sample.iloc[i:i+25].itertuples():
  x,y=round(r.x),round(r.y)
  a,b=286*((r.no-1)%5),342*(((r.no-1)%25)//5)
  out.paste(im[r.page].crop((x-61,y-142,x+65,y+16)).resize((252,316)),(a+29,b+20))
  d.text((a+33,b+1),str(r.no),fill='black',font_size=14)
  d.polygon([(a+146,b+9),(a+156,b+9),(a+151,b+18)],fill='blue')
  d.line((a+151,b+336,a+151,b+341),fill='blue',width=2)
  for u in range(-10,141,5):
   v=b+304-2*u
   if u%10==0:d.text((a+18,v),str(u),anchor='rm',font_size=11,fill='#073e70')
   d.line((a+19 if u%10==0 else a+25,v,a+29,v),fill='#073e70')
   d.line((a+280,v,a+285 if u%10==0 else a+282,v),fill='#073e70')
 out.save('work/wide%02d.jpg'%(i//25+1),quality=95)
