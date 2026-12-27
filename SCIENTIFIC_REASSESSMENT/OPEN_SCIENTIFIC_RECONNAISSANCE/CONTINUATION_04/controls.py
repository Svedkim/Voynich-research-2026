from outer import *
import hashlib
src=parse()
# Locations of all six additional distance-one groups on the ZL outer bands.
near=[(0,17,92.0),(0,31,215.5),(4,27,215.3),(5,38,290.5),(6,3,305.838),(6,20,63.624)]
im=Image.new('RGB',(1350,1230),paper);d=ImageDraw.Draw(im)
label(d,32,25,'All six outer groups one edit away from oteos',37,ink,True)
label(d,32,86,'One insertion, omission or substitution in the transcription. The cursor shows the approximate opening sign.',21,gray)
for k,(i,j,a) in enumerate(near):
    s=words(src[0][ids[i]])[j-1];assert one(s)
    y=176+163*k
    label(d,32,y+15,names[i],24,ink,True)
    label(d,32,y+56,ids[i]+'  #'+str(j),20,gray)
    label(d,271,y+15,s,23,ink,True)
    label(d,271,y+55,f'~{a:.1f}°',20,green)
    im.paste(strip(i,a-15,a+30,20,138),(410,y))
    d.polygon([(700,y-10),(720,y-10),(710,y+2)],fill=green)
    d.polygon([(700,y+149),(720,y+149),(710,y+137)],fill=green)
label(d,32,1170,'Angles on creases are uncertain. Neither of the positions near 290° or 306° is secure to a fraction of a degree.',20,gray)
im.save('edits.jpg',quality=92,subsampling=0)
with open('hashes.txt','w') as f:
 for i in range(8):
    p=next(Path(sys.argv[1]).glob('*100620%d.tif'%i))
    print(hashlib.sha256(p.read_bytes()).hexdigest(),p.name,file=f)
# Context-only check in prose and circular text. Ignore only editorial divisions, not interruptions.
with open('sequence.csv','w') as f:
    w=csv.writer(f);w.writerow(['ZL locus','class','ZL context'])
    section=Path(sys.argv[2]).read_text().split('===== BEGIN SOURCE: ')[1]
    for l,kind,raw in re.findall(r'^<([^,>]+),.(P0|Cc)>[ \t]*(.+)$',section,re.M):
        s=re.sub(r'<(?!->)[^>]*>','',raw)
        hit=re.search(r'[.,]*'.join('oteosaiin'),s)
        if hit:w.writerow([l,kind,s[max(0,hit.start()-18):hit.end()+18]])
with open('outer.csv') as f:
    tab=list(csv.DictReader(f))
for delta in [-2,0,2]:
 for key in ('before','focus','after'):
    sub=[row['form'] for row in tab if row['panel'] not in [names[i] for i in (5,7,8,9,10)] and zone(float(row['approx_deg'])-delta)==key]
    print('Window shift',delta,key,'ot',sum(s.startswith('ot') for s in sub),'of',len(sub))
