"""Run python plates.py TIFF_DIRECTORY [CORPUS_PACK]. Requires Pillow. No edits to inputs."""
import csv, re, sys
from pathlib import Path
from PIL import Image, ImageFont, ImageDraw
out=Path(__file__).resolve().parent
# ZL row, Yale ID suffix, estimated target baseline y and shared span x, caption
a=[
 ('f15v.12',103,1600,1100,1450,'The four groups fill the last line. A gap remains before the green blade.'),
 ('f19r.10',110,1168,575,909,'Same opening three groups. Two more follow before the stem.'),
 ('f9v.2',93,662,1194,1468,'The last three recur inside a line. The flower interrupts the line later, after dy.'),
 ('f17v.19',107,2144,1352,1691,'The writing stops by a leaf. The bar ends inside ZL cholchom.')]
b=[
 ('f21r.12',114,1667,1266,1549,'The last four groups end the paragraph. Parchment is clear to their right.'),
 ('f32v.10',137,1741,1198,1514,'The first three recur. More writing follows, with ar across the stem.'),
 ('f28v.5',129,883,1080,1368,'The last three recur. Two of them appear again on the short row below.')]
def crop(n,box):
    with Image.open(Path(sys.argv[1])/f'1006{n:03}.tif') as im:
        return im.crop(box).convert('RGB')
def font(size,bold=False):
    return ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
def make(size,title,sub):
    im=Image.new('RGB',size,'#f8f7f3')
    d=ImageDraw.Draw(im)
    d.text((40,18),title,fill='#13323e',font=font(36,True))
    d.text((41,72),sub,fill='#395460',font=font(22))
    return im,d
def save(name,im,d):
    d.text((40,im.height-40),'Beinecke Library, Yale University   /   MS 408      •      Continuation 05      /      Photographic surroundings',fill='#395460',font=font(18))
    im.save(out/(name+'.jpg'),quality=94,subsampling=0)
def write(file,rows):
    with (out/(file+'.tsv')).open('w',newline='') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
coords=[['plate','row','yale','crop_x0','crop_y0','crop_x1','crop_y1','target_y_approx','span_left_approx','span_right_approx','span']]
for name,rows,title,span in [('A',a,'Where daiin.cthor.chol.chor breaks apart','cthor.chol'),('B',b,'Where chor.chol.daiin.chkaiin breaks apart','chol.daiin')]:
    im,d=make((1520,len(rows)*426+158),title,'Side ticks locate the row. The top bar spans '+span+' approximately. All windows use 60% of native pixel size.')
    for i,(r,n,y,l,h,detail) in enumerate(rows):
        top=110+i*426
        d.text((40,top),r,fill='#096c67',font=font(24,True))
        d.text((204,top+1),detail,fill='#193d4b',font=font(22))
        top+=50
        box=(210,y-300,2610,y+300)
        coords.append([name,r,'1006%03d'%n,*box,y,l,h,span])
        im.paste(crop(n,box).resize((1440,360),Image.Resampling.LANCZOS),(40,top))
        d.rectangle((40+(l-210)*.6,top-8,40+(h-210)*.6,top-2),fill='#096c67')
        for x in (40,1480):
            s=1 if x==40 else -1
            d.polygon([(x-20*s,top+168),(x-20*s,top+186),(x,top+177)],fill='#096c67')
    save(name,im,d)
im,d=make((1520,1110),'Three placements of daiin.chkaiin','Each window begins 96 scan pixels before the estimated opening of daiin. All three use the same twofold enlargement.')
for i,(r,n,y,l,h,detail) in enumerate([
 ('f21r.12',114,1667,1410,1784,'At the end of a longer line'),
 ('f28v.5',129,883,1226,1582,'Inside a longer line'),
 ('f28v.6',129,965,2097,2497,'Alone at the right')]):
    t=120+i*313
    box=(l-96,y-100,l+624,y+32)
    coords.append(['pair',r,'1006%03d'%n,*box,y,l,h,'daiin.chkaiin'])
    d.text((40,t),r,fill='#096c67',font=font(24,True))
    d.text((204,t),detail,fill='#193d4b',font=font(22))
    im.paste(crop(n,box).resize((1440,264),Image.Resampling.LANCZOS),(40,t+40))
    d.rectangle((232,t+32,232+2*(h-l),t+38),fill='#096c67')
save('pair',im,d)
write('coordinates',coords)
if len(sys.argv)>2:
    parts=Path(sys.argv[2]).read_text().split('===== BEGIN SOURCE: ')[1:6]
    matches=[['source','row','class','reading']]
    controls=[['ZL_row','previous_P_row','previous','current','shared_adjacent_pairs']]
    for i,part in enumerate(parts):
        src=part.split()[0]
        pattern=r'8am[.,]1,?ham' if src.startswith('GC') else r'daiin[.,]chkaiin'
        prior=prev=''
        for r,kind,s in re.findall(r'^<(f[^,\n]+),.(P.)>[ \t]+(.+)',part,re.M):
            clean=re.sub(r'<(?!->)[^>]*>','',s).strip()
            if re.search(r'(?:^|[.,]|<->)'+pattern+r'(?=$|[.,]|<->)',clean):
                matches.append([src,r,kind,s])
            if i==0 and kind=='Pr':
                def pairs(v):
                    tokens=re.split(r'[.,]|<->',v)
                    return {u+'.'+w for u,w in zip(tokens,tokens[1:]) if u.isalpha() and w.isalpha()}
                controls.append([r,prior,prev,clean,','.join(sorted(pairs(clean)&pairs(prev)))])
            prior,prev=r,clean
    write('matches',matches)
    write('controls',controls)
