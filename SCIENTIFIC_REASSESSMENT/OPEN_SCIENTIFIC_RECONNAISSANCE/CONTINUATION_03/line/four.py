"""python four.py MS408_f78r_Yale_1006214.tif PACK > runs.txt"""
from PIL import Image, ImageDraw, ImageFont
import hashlib,sys,re
from pathlib import Path
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='594cd69ecfe59c6c61b1109b8837003e45edcf4d779d15a268c83e47950f66a5'
b=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(b).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
sources=b.decode().split('===== BEGIN SOURCE: ')[1:6]
for src in sources:
 print(src.split()[0],next(x for x in src.splitlines() if x.startswith('<f78r.7,')))
print('Expanded RF P0 rows with consecutive qokedy forms. Slash separates runs.')
for line in sources[1].splitlines():
 if not re.match(r'^<f[^,]+,.P0>',line):continue
 seq=[]
 for block in line.split('>',1)[1].strip().replace('<%>','').replace('<$>','').split('<->'):
  groups=block.split('.')
  run=''
  for g in groups+['']:
   if g in ['qokedy','qoke@152;y']:run+=('d' if g=='qokedy' else 'X')
   else:
    if len(run)>1:seq.append(run)
    run=''
 if seq:print(line.split(',')[0][1:],'/'.join(seq),line)
im=Image.open(p).convert('RGB')
panel=Image.new('RGB',(1440,810),'#faf8f2')
d=ImageDraw.Draw(panel)
def label(x,y,msg,size):
 d.text((x,y),msg,font=ImageFont.truetype('DejaVuSans.ttf',size),fill='#143945')
label(20,12,'f78r.7    Two pairs on one line',36)
panel.paste(im.crop((355,646,1755,849)),(20,79))
for j,(x,y) in enumerate([(849,752),(1064,747),(1371,761),(1570,749)]):
 pos=20+x-355
 label(pos-7,49,str(j+1),20)
 d.line((pos,70,pos,78),fill='#a34021',width=3)
 panel.paste(im.crop((x-35,y-39,x+35,y+43)).resize((350,410),0),(5+360*j,300))
 label(18+360*j,723,str(j+1)+'    '+('RF d    GC 8' if j<2 else 'RF @152;    GC 7'),23)
label(18,768,'Yale, Beinecke MS 408, image 1006214   /   upper strip native scale, details 5× by pixel replication',21)
panel.save('four.jpg',quality=95,subsampling=0)
