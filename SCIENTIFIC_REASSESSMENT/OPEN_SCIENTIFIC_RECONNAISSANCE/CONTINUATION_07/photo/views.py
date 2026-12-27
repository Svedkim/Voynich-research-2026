"""ImageMagick 7.1.1. Native crops and contact sheets, with headers outside the ink."""
from pathlib import Path
import subprocess as sp,sys, tempfile
root=Path(sys.argv[1])
def make(name,cols,entries):
 with tempfile.TemporaryDirectory() as tmp:
  labels=[]
  for k,(n,x,y,w,h,title) in enumerate(entries):
   p=str(Path(tmp)/('%02d.png'%k))
   sp.run(['magick',str(root/(str(n)+'.tif')),'-crop',f'{w}x{h}+{x}+{y}','+repage','-background','#163345','-gravity','north','-splice','0x48','-gravity','northwest','-font','DejaVu-Sans','-pointsize','23','-fill','white','-annotate','+15+9',title,'-strip',p],check=True)
   labels.append(p)
  sp.run(['magick','montage',*labels,'-tile',str(cols)+'x','-geometry','+4+4','-background','#faf8f2','-quality','88',name+'.jpg'],check=True)
make('leaf',1,[
 (1006118,272,715,1130,155,'f23r.6     tshol    ·    y,kor    ·    qokaiin    ·    yky    ·    dar    ·    okol'),
 (1006119,650,778,1130,155,'f23v.6     tshol    ·    shor    ·    shkshy    ·    okol    ·    daiin'),
 (1006113,775,914,1130,155,'f20v.5     tshol    ·    folchol    ·    otor    ·    shol   …')])
make('later',1,[
 (1006109,1382,676,1450,280,'f18v.4–6     ykcho on the first displayed line, otchy and s on the third'),
 (1006115,825,970,1450,169,'f21v.7     ykcho at the start, otchy and s near the flower')])
make('match',2,[
 (1037112,1080,286,550,550,'A3    ·    f88r'),
 (1006247,1520,83,550,550,'B5    ·    f99v')])
make('rivals',2,[
 (1037112,1335,190,555,690,'A4    ·    the broad divided root'),
 (1006247,553,93,555,690,'B1    ·    rootlets on both sides'),
 (1037112,1685,195,555,690,'A5    ·    the looping strands'),
 (1006247,2160,92,555,690,'B8    ·    the striped root')])
make('jar',2,[(1037112,158,195,690,926,'A    ·    first block beside jar'),(1006247,145,102,690,926,'B    ·    inscription on jar itself')])
make('cancer',2,[
 (1006203,7645,755,600,585,'Cancer    .1    ·    okeos at upper right'),
 (1006203,6685,395,600,585,'Cancer    .14    ·    oteos above star'),
 (1006203,6715,1157,600,585,'Cancer    .34    ·    okeos left, oteos below'),
 (1006201,1190,408,600,585,'Dark Aries    .1    ·    oteoshey near top')])
make('light',1,[(1006202,115,925,1100,765,'Light Aries    ·    raised star and label at left, running text at right')])
make('libra',3,[
 (1006205,371,1015,450,460,'Libra    .1    ·    291°'),
 (1006205,2038,485,450,460,'Libra    .1    ·    28°'),
 (1006205,1555,1360,450,460,'Libra    .33    ·    39°')])
