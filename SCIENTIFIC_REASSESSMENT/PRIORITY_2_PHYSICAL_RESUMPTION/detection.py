"""The frozen run has no pilot admissions. Never unmask a pilot side."""
from plates import *
def crop(im,r,wide=False):
    x,y,h,R=[float(r[f]) for f in ['F','Y','H','R']]
    b=im.crop((round(x-h),round(y-2*h),round(R if wide else x+4*h),round(y+2*h)))
    s=36 if wide else 76
    b=b.resize((round((1+(R-x)/h)*s) if wide else 5*s,4*s),Image.Resampling.LANCZOS)
    box=Image.new('RGB',(b.width,b.height+24),'#162a40')
    box.paste(b,(0,12))
    d=ImageDraw.Draw(box)
    for i,col in [(1,'cyan'),(4,'orange')]:
        for t in [0,box.height-12]:
            d.rectangle((i*s-2,t,i*s+2,t+11),fill=col)
    for i,col in [(1,'white'),(2,'red'),(3,'white')]:
        d.line((0,12+s*i,9,12+s*i),fill=col,width=3)
        d.line((box.width-10,12+s*i,box.width,12+s*i),fill=col,width=3)
    return box
def present(wide):
    dst=Path('later' if wide else 'entrance')
    dst.mkdir(exist_ok=True)
    rr=read('entrances.csv')
    assert len(rr)==8 and all(r['id'].startswith('K') for r in rr)
    for r in rr:
        m=next(a for a in read('sources.csv') if a['page']==r['page'])
        with zipfile.ZipFile(next(Path('src').glob('*part01.zip'))) as z:
            raw=z.read(m['member'])
            assert hashlib.sha256(raw).hexdigest()==m['sha256']
            im=Image.open(io.BytesIO(raw)).convert('RGB')
            b=crop(im,r,wide)
            b.save(dst/(r['view']+'.png'))
    if not wide:
        sheet=Image.new('RGB',(1600,740),'#162a40')
        d=ImageDraw.Draw(sheet)
        for i,r in enumerate(rr):
            x,y=i%4*400,i//4*370
            d.text((x+10,y),r['view'],font=font(24))
            sheet.paste(Image.open(dst/(r['view']+'.png')),(x+10,y+29))
        sheet.save(dst/'views.png')
if __name__=='__main__':present(sys.argv[1]=='wide')
