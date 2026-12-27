"""python -B score.py tiff_directory gaps.csv"""
from crops import spec,make,Image,ImageDraw,ImageFont
import math,csv,sys
old={(r['locus'],r['cut']):r['following'] for r in csv.DictReader(open(sys.argv[2])) if (r['median'],r['minimum'],r['shift'])==('0','3','0') and r['cut'] in ['135','155'] and r['cut']==r['threshold']}
key=dict(zip('ABCDEF',['f104r.9','f68r1.1','f102v2.32','f76r.30','f1r.20','f101r.4']))
responses=[]
for reader in 'AB':
 responses.append({r['code']:{k:int(v) for k,v in r.items() if k not in ('code','note')} for r in csv.DictReader(open('reader'+reader+'_H.csv'))})
plate=Image.new('RGB',(1200,1110),'#faf6ee')
d=ImageDraw.Draw(plate)
with open('widths.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('code locus reader old155 old135 xgap lo hi aligned'.split())
 for j,code in enumerate('EBFACD'):
    x=20+j%2*600;y=370*(j//2)
    _,n,u,v,m=spec[ord(code)-65]
    im=make(n,u,v,m).resize((560,280),Image.Resampling.BICUBIC)
    plate.paste(im,(x,y+65))
    r=key[code]
    d.text((x,y+6),code+'   '+r+'    /    '+['r','y'][j%2]+' side',font=ImageFont.truetype('DejaVuSans-Bold.ttf',22),fill='#1c364f')
    for y1 in [55,80]:
        for x1 in [x-13,x+560]:d.line((x1,y+65+y1*2,x1+12,y+65+y1*2),width=2,fill='#25547a')
    for i,read in enumerate(responses):
        a=read[code]; dx=a['xR']-a['xL'];dy=a['yR']-a['yL']
        s=(a['base200']-a['base80'])/120
        w.writerow([code,r,'AB'[i],old[r,'155'],old[r,'135'],dx-1,a['loR']-a['hiL']-1,a['hiR']-a['loL']-1,round((dx+s*dy)/math.hypot(1,s)-1,2)])
        c=['#ab3b23','#1e6b63'][i]
        d.text((x+345+i*113,y+7),f"{'AB'[i]}   {dx-1} px",font=ImageFont.truetype('DejaVuSans-Bold.ttf',19),fill=c)
        for edge in ['xL','xR']:
            u=x+a[edge]*2+1;v=y+[65,345][i]
            h=[-17,17][i]
            d.polygon([(u,v),(u-6,v+h),(u+6,v+h)],fill=c)
plate.save('edges.jpg',quality=91)
