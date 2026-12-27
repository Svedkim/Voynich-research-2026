from plates import *
def records():
    r=[v for n in ['controls','prospects'] for v in read(n+'.csv') if v['curtain']]
    r.sort(key=lambda v:hashlib.sha256(('stalk9'+v['id']).encode()).hexdigest())
    for i,v in enumerate(r):v['panel']=f'U{i+1:02}'
    return r
def geom(im,r,yy):
    # All bands stay shut except a single guarded left approach.
    x,y=int(r['curtain']),int(r['y'])
    b=mask(im,yy)
    b.paste(im.crop((0,y-76,x,y+77)),(0,y-76))
    b=b.crop((x-400,y-150,min(im.width,x+1550),y+151))
    d=ImageDraw.Draw(b)
    for u in range(-390,b.width-400,10):
        j=u+400
        if u%50==0:
            d.text((j,16),str(u),font=font(14),fill='white',anchor='mb',stroke_width=1,stroke_fill='black')
            if u>0: d.text((j,125),str(u),font=font(14),fill='white',anchor='mm')
        d.line((j,17,j,23+5*(u%50==0)),fill='teal')
        if u>=0:
            for t in [-1,1]:d.line((j,150+t*76,j,150+t*(70-8*(u%50==0))),fill='white')
    for dy in range(-120,121,10):
        for j in [0,400]:
            d.line((j,150+dy,j+8+7*(dy%50==0),150+dy),fill='yellow' if dy!=0 else 'red',width=2)
        if dy%50==0:d.text((17,150+dy),str(dy),font=font(12),fill='white',anchor='lm',stroke_width=1,stroke_fill='black')
    d.text((437,154),r['panel'],anchor='lm',font=font(21),fill='white')
    return b
def generate():
    Path('geom').mkdir(exist_ok=True)
    r=records()
    write('key.csv',[{k:v[k] for k in ['panel','id','page','y','curtain']} for v in r])
    for p,im,m in pages():
        a=[v for v in r if v['page']==p]
        if not a:continue
        yy=[int(v['y']) for v in (read('bands.csv')+read('controls.csv')) if v['page']==p]
        for v in a:
            geom(im,v,yy).save('geom/'+v['panel']+'.png',compress_level=1)
    for i in range(0,len(r),4):
        group=[Image.open('geom/'+v['panel']+'.png') for v in r[i:i+4]]
        page=Image.new('RGB',(max(v.width for v in group),310*len(group)),'white')
        for j,a in enumerate(group):page.paste(a,(0,j*310))
        page.save(f'geom/G{1+i//4}.jpg',quality=95)
if __name__=='__main__':generate()
