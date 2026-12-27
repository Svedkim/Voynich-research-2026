"""Run python upper.py TIFF_DIRECTORY. Uses unmodified Yale originals."""
from pathlib import Path
import csv, sys
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
# locus, terminal reading, right edge before g, whole end, upper end,
# vertical focus, local layout comparison
rows=[
('f18r.3','ytcharg',2170,2213,2213,625,'both lines resume on right of flower'),
('f18r.11','chor.g',1231,1272,1131,1201,'leaf recedes above current line; poor'),
('f18v.1','ytdg',2629,2667,None,508,'first on page and paragraph'),
('f18v.2','qokchy.s.g',2613,2655,2667,585,'open to gutter'),
('f23r.2','dain,g',2026,2062,2091,548,'open to fore-edge'),
('f23r.3','cth[?:o].g',1150,1200,2062,606,'short paragraph close; poor'),
('f23r.7','alg',2034,2072,2060,873,'open to fore-edge'),
('f23v.2','otchg',2365,2402,2392,585,'resumes right of petal; above uninterrupted'),
('f23v.3','qotcholg',2338,2382,2402,663,'both resume right of petals'),
('f23v.7','ylg',2359,2404,2408,955,'both resume right of petals'),
('f23v.9','chees.g',2353,2410,2430,1099,'both resume right of plant'),
('f21r.9','cthy.s',1877,1877,1903,1415,'C4 comparison; open to fore-edge')]
plate=Image.new('RGB',(1020,1032),'#f5f2eb')
d=ImageDraw.Draw(plate)
font=ImageFont.truetype('DejaVuSans.ttf',17)
with (here/'upper.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('locus ending pre_g_right end_right extension above_right room_before_g residual_after_g TIFF crop_left crop_top layout'.split())
    for i,(k,s,a,b,p,y,note) in enumerate(rows):
        t=Path(sys.argv[1])/f"1006{106+2*(int(k[1:3])-17)+(k[3]=='v')}.tif"
        left,top=b-233,y-152
        w.writerow([k,s,a,b,b-a,p,None if p is None else p-a,None if p is None else p-b,t.name,left,top,note])
        x0=340*(i%3)+20
        y0=258*(i//3)+37
        d.text((x0,y0-28),k+'    '+s,font=font,fill='#173754')
        with Image.open(t) as im:
            plate.paste(im.crop((left,top,left+308,top+210)),(x0,y0))
        d.ellipse((x0-15,y0+148,x0-7,y0+156),fill='#a43515')
plate.save(here/'upper.jpg',quality=93,subsampling=0)

# Small overrun check. Look for the rightmost dark component with at
# least 20 pixels inside a hand-selected bounding box around each sign.
def edge(crop, threshold):
    w,h=crop.size
    dark={(x,y) for y in range(h) for x in range(w) if crop.getpixel((x,y))<threshold}
    right = -1
    while dark:
        stack=[dark.pop()]
        component=[]
        while stack:
            x,y=stack.pop()
            component.append(x)
            for i in (x-1,x,x+1):
                for j in (y-1,y,y+1):
                    if (i,j) in dark:
                        dark.remove((i,j))
                        stack.append((i,j))
        if len(component)>=20:
            right=max(right,max(component))
    return right
for n,boxes in [(118,[(2019,760,2091,840),(2038,842,2100,911)]),
                (119,[(2356,460,2420,533),(2370,541,2430,614)])]:
    with Image.open(Path(sys.argv[1])/f'1006{n}.tif') as im:
        for threshold in [150,160,170]:
            up,end=[b[0]+edge(im.crop(b).convert('L'),threshold) for b in boxes]
            print(n,threshold,up,end,end-up)
