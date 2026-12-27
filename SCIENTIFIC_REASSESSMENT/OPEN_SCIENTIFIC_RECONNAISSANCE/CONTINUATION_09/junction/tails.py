from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, csv,sys,itertools
from pathlib import Path
# label, Yale, left and right limits for qokchy, its body centre, final group limits and body centre
sites=[
('f18v.2',1006109,2160,2380,582,2621,2680,578),
('f18v.4',1006109,1890,2140,744,2474,2600,739),
('f18v.9',1006109,1916,2148,1145,2500,2607,1134),
('f21v.2',1006115,1715,1950,646,2340,2510,636)]
panel=Image.new('RGB',(1100,4*147),'#f8f7f3')
d=ImageDraw.Draw(panel)
with open('tails.csv','w') as f:
    write=csv.writer(f,lineterminator='\n').writerow
    write(['id','median','cutoff','min','shift','start','end','last','width','after','ratio','edges_ok'])
    for j,(name,n,a,b,y,c,e,z) in enumerate(sites):
        im=Image.open(next(Path(sys.argv[1]).glob(f'*{n}.tif')))
        obs=[]
        for med,t,k,s in itertools.product([0,3],[135,145,155,165],[2,3],[-4,0,4]):
            def extent(l,r,u):
                tile=im.crop((l,u-15+s,r,u+10+s)).convert('L')
                if med:tile=tile.filter(ImageFilter.MedianFilter(med))
                hit=np.where((np.array(tile)<=t).sum(0)>=k)[0]+l
                return int(min(hit)),int(max(hit))
            x,w=extent(a,b,y)
            v=extent(c,e,z)[1]
            row=[x,w,v,w-x+1,v-w,round((v-w)/(w-x+1),3)]
            ok=(x-a<=40 and b-w<=40 and e-v<=40)
            write([name,med,t,k,s]+row+[int(ok)])
            if ok:obs.append(row)
            if (med,t,k,s)==(0,155,3,0):nom=row
        print(name,len(obs),nom,np.min(obs,axis=0),np.max(obs,axis=0))
        x,w,v=nom[:3]
        yy=147*j
        panel.paste(im.crop((x-101,y-77,min(im.width,x+820),y+61)),(171,yy+4))
        d.text((18,yy+48),name,fill='#0f2d36',font=ImageFont.truetype('DejaVuSans-Bold.ttf',21))
        d.text((18,yy+82),f'{v-w} px after',fill='#913624',font=ImageFont.truetype('DejaVuSans.ttf',18))
        for u,color in [(x,'#165983'),(w,'#165983'),(v,'#9c311f')]:
            xx=u-x+272
            d.polygon([(xx-7,yy+140),(xx+7,yy+140),(xx,yy+123)],fill=color)
panel.save('distance.jpg',quality=92)
