"""Python 3. Run check.py PACK [DIRECTORY_OF_ZIPS]. Print tables and optionally extract the four endings."""
from pathlib import Path
import re,sys,hashlib,zipfile,io
pack=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
for src in pack.decode().split('===== BEGIN SOURCE: ')[1:6]:
    name=src.split('.txt')[0]
    records={}
    for line in src.splitlines():
        if re.match(r'^<f\d+[rv]\d*>\s+<!',line):
            page=dict(re.findall(r'\$(\w)=(\w+)',line))
        m=re.match(r'^<(f\d+[rv]\d*\.\d+),.P[^>]*>\s+(.+)$',line)
        if m:
            loc,row=m.groups()
            assert loc not in records
            s=re.sub(r'<[-~]>','|',row)
            s=re.sub(r'<[^>]*>|[{}]','',s)
            s=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',s)
            records[loc]=(page,s)
    print(name,len(records),'P loci')
    print('rows above the two overhangs', [(k,records[k][1].split('.')[-1]) for k in ('f50v.7','f111r.28')])
    if name=='GC2a-n':
        print('endings in GC',[(k,records[k][1].split('.')[-1]) for k in ends])
        continue
    for split in [False,True]:
        hits=[]
        for k,(h,s) in records.items():
            groups=[x for x in re.split(r'[.|]',s.replace(',','.' if split else '')) if x]
            for i,x in enumerate(groups,1):
                if x.replace("'","")=='qod':
                    hits.append((k,x,'end' if i==len(groups) else 'inside',h['I'],h['Q']+h['B'],h.get('H')))
        print('split' if split else 'join',hits)
        if name=='ZL3b-n' and not split: ends=[v[0] for v in hits if v[2]=='end']
if len(sys.argv)>2:
    from PIL import Image
    boxes={'1006117':(2150,410,2575,650),'1006173':(2500,750,2820,992),'1006256':(2270,350,2510,540),'1006266':(2025,1510,2265,1700)}
    for path in Path(sys.argv[2]).glob('*.zip'):
        with zipfile.ZipFile(path) as z:
            for item in z.namelist():
                oid=item[-11:-4]
                if oid in boxes:
                    data=z.read(item)
                    print(item,hashlib.sha256(data).hexdigest(),boxes[oid])
                    Image.open(io.BytesIO(data)).crop(boxes[oid]).save(oid+'.png')
    from PIL import ImageDraw
    plate=Image.new('RGB',(486,430),'white')
    draw=ImageDraw.Draw(plate)
    for i,(oid,x,y,loc) in enumerate([('1006117',180,10,'f22v.1'),('1006173',60,8,'f50v.8'),('1006256',0,0,'f104r.5'),('1006266',0,0,'f111r.29')]):
        a,b=(i%2)*246,(i//2)*215
        draw.text((a+6,b+4),loc+'   Yale '+oid,fill='black')
        plate.paste(Image.open(oid+'.png').crop((x,y,x+240,y+190)),(a,b+21))
    plate.save('endings.jpg',quality=45,optimize=True)
    # Test continuity of dark regions, not historical stroke sequence.
    from scipy.ndimage import label
    import numpy as np
    for oid,x,y,upper,lower in [('1006173',60,8,(175,30,195,64),(132,118,165,139)),('1006266',0,0,(164,64,176,79),(156,109,187,129))]:
        channel=np.asarray(Image.open(oid+'.png').crop((x,y,x+240,y+190)))[:,:,1]
        for t in (125,135,145,155):
            labels,_=label(channel<t,np.ones((3,3)))
            def ids(a,b,c,d):return set(labels[b:d,a:c].ravel())-{0}
            print('green',oid,t,'connected',bool(ids(*upper)&ids(*lower)))
