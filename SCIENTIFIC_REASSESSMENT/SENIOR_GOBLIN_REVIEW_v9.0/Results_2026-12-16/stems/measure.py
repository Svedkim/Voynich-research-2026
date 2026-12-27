"""Run against review TIFFs in working directory, or supply source folder as first argument. Writes direct unmarked excerpts and data."""
from pathlib import Path
from PIL import Image
import hashlib,csv,sys
base=Path(sys.argv[1] if len(sys.argv)>1 else '.')
sheets=[('f26r',1006124,(880,835,1680,1220),'7–10'),('f36r',1006144,(800,790,1490,1200),'4–8'),('f93v',1006239,(1350,400,2640,930),'3–9'),('f88v',1006233,(3070,900,4230,1370),'f89r1.9–10'),('f22v',1006117,(775,1110,1925,1490),'10'),('f23r',1006118,(1060,820,2120,1170),'8')]
with open('photos.csv','w') as h:
 w=csv.writer(h);w.writerow(['folio','Yale','width','height','x1','y1','x2','y2','focus','TIFF_sha256','excerpt'])
 for sheet,id,box,focus in sheets:
  p=base/(sheet+'.tif')
  if not p.exists():p=next(base.glob('*'+str(id)+'*.tif'))
  im=Image.open(p)
  out='Yale_'+str(id)+'.png'
  w.writerow([sheet if sheet!='f88v' else 'f88v_f89r',id,*im.size,*box,focus,hashlib.sha256(p.read_bytes()).hexdigest(),out])
  im.crop(box).save(out)
  if sheet=='f26r':L=im.convert('L')
# Hand identified inner contours, manually assigned narrow windows around each.
with open('spans.csv','w') as h:
 w=csv.writer(h);w.writerow(['row','y','left_stem_inner_center','right_stem_inner_center','separation_px'])
 for row,y,a,b in [(7,940,1292,1447),(7,945,1294,1445),(7,950,1295,1442),(8,1010,1312,1414),(8,1015,1312,1413),(8,1020,1313,1411),(9,1070,1321,1398),(9,1075,1322,1397),(9,1085,1325,1396)]:
  def center(x):
   xs=[xx for xx in range(x-3,x+4) if L.getpixel((xx,y))<165]
   return (min(xs)+max(xs))/2
  l,r=center(a),center(b)
  w.writerow([row,y,l,r,r-l])
with open('scale.csv','w') as h:
 w=csv.writer(h);w.writerow(['row','form','threshold','first_y','last_y','height'])
 for row,name,x1,x2,y1,y2 in [(8,'o',1329,1364,985,1037),(9,'lower d left portion',1332,1351,1052,1111),(8,'preceding s',1236,1273,970,1030),(9,'preceding s',1235,1277,1030,1090)]:
  for th in [145,160]:
   ys=[y for y in range(y1,y2) if sum(L.getpixel((x,y))<th for x in range(x1,x2))>=3]
   w.writerow([row,name,th,min(ys),max(ys),max(ys)-min(ys)+1])
