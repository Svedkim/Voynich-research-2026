from pathlib import Path
import sys,math,re,csv
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates
names='Pisces,Dark Aries,Light Aries,Light Taurus,Dark Taurus,Gemini,Cancer,Leo,Virgo,Libra,Scorpio,Sagittarius'.split(',')
ids="f70v2.1 f70v1.1 f71r.1 f71v.1 f72r1.1 f72r2.6 f72r3.1 f72v3.1 f72v2.1 f72v1.1 f73r.5 f73v.5".split()
scans=[0,1,2,3,3,3,3,4,4,5,6,7]
centres=[(2015,1740),(1670,1672),(1280,1760),(1425,1420),(3230,1380),(5158,1400),(7015,1450),(2280,1770),(4620,1780),(1645,1695),(1264,1716),(1665,1680)]
radii=[1300,1130,1180,900,900,890,1110,1220,1120,1170,970,975]
def strip(i,a,b,scale,h):
    cx,cy=centres[i]
    rad=radii[i]
    t=np.deg2rad(a+np.arange((b-a)*scale)/scale)
    r=rad+(h/2-np.arange(h)[:,None])*rad*math.pi/180/scale
    x=cx+r*np.sin(t)
    y=cy-r*np.cos(t)
    with Image.open(next(Path(sys.argv[1]).glob('*100620%d.tif'%scans[i]))) as im:
        x0,y0=int(x.min())-2,int(y.min())-2
        pix=np.asarray(im.crop((x0,y0,int(x.max())+3,int(y.max())+3)).convert('RGB'))
        return Image.fromarray(np.stack([map_coordinates(c,[y-y0,x-x0],order=1) for c in pix.transpose(2,0,1)],axis=-1))
# Approximate group starts (one-based ZL index and degrees). A ? flags fold/fade.
marks=[
[(39,277.7),(40,288.5),(41,297.7),(1,308.7),(2,315.8),(3,321.2)],
[(29,271.3),(30,283.6),(31,293.2),(32,300.0),(33,308.6),(34,314.8),(35,322.9)],
[(31,271.5),(32,280.7),(1,304.5),(2,316.8)],
[(35,273.5),(36,286.0),(1,305.8),(2,313.6)],
[(35,274.4),(36,280.2),(37,283.9),(38,290.9),(39,296.3),(40,305.3),(41,310.8),(42,319.2)],
[(36,272.4),(37,282.4),(38,290.5),(1,298.9),(2,307.3),(3,313.3)],
[(1,290.154),(2,297.5),(3,305.838),(4,311.7),(5,317.5)],
[(1,264.2),(2,277.5),(3,286.8),(4,295.4),(5,305.7),(6,312.7)],
[(1,287.9),(2,296.5),(3,301.6),(4,309.6),(5,315.4)],
[(35,269.4),(36,279.7),(1,290.9),(2,299.1),(3,307.0),(4,313.4),(5,317.9)],
[(24,264.7),(25,276.0),(26,291.6),(27,301.4),(28,310.4)],
[(30,268.0),(31,278.9),(1,289.1),(2,298.6),(3,310.1)]]
fog={(2,31),(5,37),(5,38),(7,6),(8,1),(9,35),(9,36),(9,1)}
ink='#132f3f';green='#006d62';paper='#faf9f5'; gray='#536775';rust='#a7401d'
def label(d,x,y,s,n=20,c=ink,bold=False,anchor='la'):
    d.text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',n),fill=c,anchor=anchor)
def words(raw):
    raw=re.sub('<![^>]*>','',raw).replace('<->','?')
    return re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',raw).replace('{','').replace('}','').replace(',','').split('.')
def one(s):
    t='oteos'
    if len(s)==5: return sum(a!=b for a,b in zip(s,t))==1
    if len(s)==4:s,t=t,s
    return len(s)==len(t)+1 and any(s[:i]+s[i+1:]==t for i in range(len(s)))
def zone(v):
    return ['before','focus','after'][int((v-274)//16)] if 274<=v<322 else 'margin'
def outer(src):
    z=src[0];rows=[words(z[l]) for l in ids]
    assert [len(g) for g in rows]==[41,35,32,36,42,38,43,38,30,36,28,31]
    output=[]
    with open('edits.csv','w') as f:
        w=csv.writer(f);w.writerow(['panel','row','group','form','edits'])
        for i,g in enumerate(rows):
            for j,s in enumerate(g,1):
                if s=='oteos' or s.isalpha() and one(s):w.writerow([names[i],ids[i],j,s,int(s!='oteos')])
    W=1550; X=260
    im=Image.new('RGB',(W,12*160+236),paper);d=ImageDraw.Draw(im)
    label(d,30,22,'The same three sectors on twelve outer circles',38,ink,True)
    label(d,30,83,'Clockwise from scan top   /   dots mark approximate group starts   /   ? indicates difficult ink or uncertain placement',22,gray)
    for a,b,title in [(274,290,'Before'),(290,306,'Selected sector'),(306,322,'After')]:
        x=X+(a-266)*18
        d.rectangle((x,125,x+287,164),fill=green if a==290 else '#e0e9e8')
        label(d,x+144,145,f'{title}   {a}–{b}°',18,'white' if a==290 else ink,True,'mm')
    for i,ms in enumerate(marks):
        y=178+i*160
        label(d,30,y+34,names[i],26,ink,True)
        label(d,30,y+74,ids[i],22,gray)
        im.paste(strip(i,266,334,18,106),(X,y))
        for a in (274,290,306,322):
            x=X+(a-266)*18
            for yy in (y-5,y+106): d.line((x,yy,x,yy+5),fill=green,width=3)
        for j,v in ms:
            s=rows[i][j-1]
            tag=(i,j) in fog
            output.append([names[i],ids[i],1006200+scans[i],*centres[i],radii[i],j,s,v,zone(v),int(tag)])
            if not 266<=v<334: continue
            x=round(X+(v-266)*18)
            c=green if s=='oteos' else rust if tag else ink
            d.ellipse((x-4,y+110,x+4,y+118),fill=c)
            label(d,x-4,y+119,s+('?' if tag and '?' not in s else ''),16,c,s=='oteos')
        d.line((30,y+149,1510,y+149),fill='#c4d1d0')
    label(d,30,2106,'Beinecke MS 408   •   Yale 1006200–1006207   •   ZL first alternatives, uncertain divisions joined   •   Angles are approximate.',20,gray)
    im.save('outer.jpg',quality=94,subsampling=0)
    with open('outer.csv','w') as f:
        w=csv.writer(f);w.writerow('panel row image cx cy strip_radius group form approx_deg sector uncertain'.split());w.writerows(output)
    for filtered in [False,True]:
        for key in ['before','focus','after']:
            groups=[r[7] for r in output if r[9]==key and not(filtered and (r[0] in ['Gemini','Leo','Virgo','Libra','Scorpio']))]
            print('other seven' if filtered else 'all',key,len(groups),sum(g.startswith('ot') for g in groups),groups)
def aries():
    im=Image.new('RGB',(1540,877),paper);d=ImageDraw.Draw(im)
    label(d,30,21,'Light Aries    /    Three kinds of writing near ten o’clock',36,ink,True)
    label(d,30,78,'The label begins inside the selected sector. The second running inscription repeats the form farther clockwise.',22,gray)
    radii[2]=990
    im.paste(strip(2,266,336,18,650),(240,152))
    for t in (274,290,306,322):
        x=240+(t-266)*18
        label(d,x,131,str(t)+'°',18,green,True,'mm')
        d.line((x,142,x,151),fill=green,width=3)
    for yy in (151,803):d.line((672,yy,960,yy),fill=green,width=5)
    for y,l,t in [(298,'Outer  ·  f71r.1','olkeeody'),(487,'Label  ·  f71r.2','oteos.arar'),(709,'Inner  ·  f71r.12','oteody.oteos')]:
        label(d,24,y-32,l,20,ink,True)
        label(d,24,y+5,t,22,green)
    for x,y,w in [(240+35.7*18,532,149),(240+46*18,764,164)]:
        d.line([(x,y-8),(x,y),(x+w,y),(x+w,y-8)],fill=green,width=4)
    label(d,30,827,'Yale 1006202    /    Green brackets follow the two readings of oteos. Both patterned rectangles are present in the original.',20,gray)
    im.save('aries.jpg',quality=95,subsampling=0)
    radii[2]=1180
def parse():
    import hashlib
    pack=Path(sys.argv[2]).read_bytes()
    assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
    parts=pack.decode().split('===== BEGIN SOURCE: ')[1:6]
    return [dict(re.findall(r'^<([^,>]+),.[CL][cz]>\s+(.+)$',p,re.M)) for p in parts]
if __name__=='__main__':
    src=parse()
    outer(src);aries()
