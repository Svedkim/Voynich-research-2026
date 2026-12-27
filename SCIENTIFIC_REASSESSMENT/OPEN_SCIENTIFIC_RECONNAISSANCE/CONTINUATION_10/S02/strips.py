"""python strips.py 1.zip output_directory"""
import zipfile,io,hashlib,sys,csv
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
cuts=[
('f3r.2','dam',887,685),('f3r.7','chom',1008,1065),('f3r.9','sheoldam',968,1213),
('f3r.15','tsheoarom',738,2034),('f3r.16','qokeom',1470,2113),
('f3r.17','soeom',586,2175),('f3r.17','okeom',799,2175),('f3r.18','pcheoldom',715,2324),
('f3v.3','okom',794,641),('f3v.3','chom',1479,669),('f3v.7','otcham',1063,1026),
('f3v.8','kchom',1003,1111),('f3v.10','daiim',1444,1264),
('f6r.6','ckham',1084,792),('f6r.12','cthom',921,1272),('f6v.5','dam',1204,794),
('f6r.4','otcham',1456,648),('f6r.5','cthaiin',1430,722),('f3r.16','daiin',1865,2102),('f3r.17','sam',1575,2177)]
order=[8,17,11,13,2,5,9,16,3,14,7,0,19,10,1,15,6,18,12,4]
def scans(file):
 z=zipfile.ZipFile(file)
 pages={}
 for leaf,num in zip(['f3r','f3v','f6r','f6v'],[1006080,1006081,1006086,1006087]):
    src=z.read(next(f for f in z.namelist() if f.endswith(f'{num}.tif')))
    print(hashlib.sha256(src).hexdigest(),num)
    pages[leaf]=Image.open(io.BytesIO(src)).convert('RGB')
 return pages
if __name__=='__main__':
 pages=scans(sys.argv[1])
 out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
 for k,i in enumerate(order):
    site,word,x,y=cuts[i]
    page=pages[site.split('.')[0]]
    if k%5==0:
        plate=Image.new('RGB',(1380,1000),'#f4f3ed')
        d=ImageDraw.Draw(plate)
    y0=k%5*200
    plate.paste(page.crop((x,y-80,min(x+1300,page.width),y+80)),(60,y0+24))
    d.text((4,y0+87),str(k+1),fill='#224f6c',font=ImageFont.truetype('DejaVuSans-Bold.ttf',25))
    d.polygon([(59,y0+104),(42,y0+99),(42,y0+109)],fill='#ab3f18')
    for a in range(0,1301,50):
        d.line((60+a,y0+18,60+a,y0+23),fill='#17385e')
        d.line((60+a,y0+184,60+a,y0+190),fill='#17385e')
        d.text((60+a,y0+1),str(a),fill='#17385e',font=ImageFont.truetype('DejaVuSans.ttf',14),anchor='mt')
    if k%5==4:plate.save(out/f'{k//5+1}.jpg',quality=95)
