"""Alternate centres from two independent image-only readings and original scan coordinates."""
from outer import *
from scipy.optimize import least_squares
import scipy.ndimage as nd
src=parse()
original=Image.open(next(Path(sys.argv[1]).glob('*1006203.tif')))
# Rule locations: image-only reader A. Inner border on the first two, outer on Cancer.
rules=[]
for x,x0,y0,r in [(3200,382,348,240),(5150,338,370,222),(7000,378,413,182)]:
 im=np.array(original.crop((x-350,1050,x+350,1750))).astype(float)[:,:,:3]
 a=np.average(im,axis=-1)
 a=nd.gaussian_filter(a,0.8)-nd.gaussian_filter(a,5)
 t=np.arange(1440)/720*np.pi
 rad=np.arange(r-40,r+80)[:,None]
 P=nd.map_coordinates(a,[y0+rad*np.sin(t),x0+rad*np.cos(t)],order=1)
 from scipy.optimize import least_squares
 for name,offset in zip(['inner','outer'],{3200:[2,38],5150:[0,57],7000:[-21,36]}[x]):
  angles=np.arange(0,360,15)
  rr=np.arange(40+offset-6,40+offset+7)
  Ps=nd.gaussian_filter(P,(0.75,9),mode='wrap')[rr][:,angles*4]
  z=np.argmin(Ps,axis=0)
  R=rr[z]-40+r
  score=-np.min(Ps,axis=0)
  valid=(score>1.15)&(z!=0)&(z!=12)
  xx=x0+x-350+R*np.cos(np.deg2rad(angles))
  yy=y0+1050+R*np.sin(np.deg2rad(angles))
  def fit(use):
   return least_squares(lambda params: np.hypot(xx[use]-params[0],yy[use]-params[1])-params[2],[x0+x-350,y0+1050,r+offset],loss='soft_l1')
  f=fit(valid)
  leave=np.array([fit(valid&(((angles-j)%360)>75)).x for j in range(0,360,15)])
  if (x==7000)==(name=='outer'):
   rules.append(f.x[:2])
   print('rule',x,name,f.x,'leave 90 max displacement per axis',np.max(abs(leave-f.x),axis=0)[:2])
# Image-only reader B, approximate mid-bodies in local coordinates.
bodies=[]
pts=[
[(238,59),(267,47),(296,45),(319,42),(334,39),(356,43),(402,50),(421,60),(439,66),(454,71),(471,81),(529,135),(547,156),(555,175),(570,207),(580,243),(589,265),(589,290),(586,318),(586,343),(572,393),(561,416),(542,443),(527,467),(503,495),(478,516),(458,524),(431,541),(386,550),(348,556),(332,553),(315,552),(287,553),(251,540),(218,525),(196,516),(158,490),(134,463),(119,452),(99,410),(91,389),(88,366),(82,346),(76,326),(75,313),(77,273),(76,250),(92,220),(98,199),(103,175),(126,148),(147,116),(156,97),(174,95),(191,86)],
[(297,77),(319,74),(338,72),(364,74),(382,71),(429,89),(462,103),(479,119),(501,132),(536,182),(558,222),(563,242),(570,271),(577,297),(579,329),(574,347),(570,380),(566,403),(554,422),(543,470),(522,497),(505,501),(479,535),(458,543),(443,561),(409,562),(381,564),(352,568),(330,569),(316,563),(260,550),(222,544),(203,528),(176,508),(142,468),(126,453),(121,437),(105,413),(94,398),(93,359),(89,331),(97,288),(100,265),(109,245),(119,225),(120,203),(147,179),(158,159),(169,133),(195,123),(211,107),(230,98),(251,91)],
[(267,186),(284,179),(305,177),(318,176),(341,174),(382,180),(407,183),(422,198),(436,212),(449,220),(461,225),(478,261),(492,284),(502,299),(506,319),(509,335),(511,353),(511,370),(508,398),(512,418),(505,433),(485,464),(467,479),(454,490),(429,511),(407,526),(387,530),(348,548),(325,554),(296,541),(280,540),(257,538),(230,510),(207,495),(179,475),(147,458),(154,438),(145,424),(142,401),(141,350),(140,320),(155,302),(159,289),(165,264),(196,240),(218,219),(237,200)]
]
for k,P in enumerate(pts):
 x,y=np.array(P).T
 def resid(p):
  a,b,r,s,t=p
  return (np.sqrt(((x-a)/r)**2+((y-b)/s)**2+t*2*(x-a)*(y-b)/r/s)-1)*(r+s)/2
 def f(p):return resid((p[0],p[1],p[2],p[2],0))
 q=least_squares(f,[325,320,235],loss='soft_l1',f_scale=5).x
 p=least_squares(resid,[*q,q[2],0],loss='soft_l1',f_scale=5).x
 ang=np.arctan2(y-p[1],x-p[0])
 L=[]
 for j in range(12):
  mask=np.abs(np.angle(np.exp(1j*(ang-2*np.pi*j/12))))>np.pi/6 
  L.append(least_squares(lambda par:resid(par)[mask],p,loss='soft_l1',f_scale=5).x[:2])
 bodies.append(p[:2]+[2900+1900*k,1100])
 print('text',k,bodies[-1],'leave 60 max displacement per axis',np.max(abs(L-p[:2]),axis=0))
def angle(pt,c):
    dx,dy=np.subtract(pt,c)
    return round(math.degrees(math.atan2(dx,-dy))%360,2)
ls=['f72r1.18','f72r2.32','f72r3.34']
picks=[[(3286,1649),(3152,1642)],[(5209,1661),(5059,1651)],[(7047,1647),(6932,1611)]]
forms=['oteos.aiin','otchey.okaiin','oteos.aiin,koly']
for i,l in enumerate(ls):assert forms[i] in src[0][l]
with open('positions.csv','w') as f:
 w=csv.writer(f);w.writerow('row ZL centre_method centre_x centre_y first_x first_y next_x next_y first_deg next_deg change_deg'.split())
 for k,cs in [('panel',centres[4:7]),('rule',rules),('bodies',bodies)]:
    for l,s,c,pp in zip(ls,forms,cs,picks):
        a,b=[angle(p,c) for p in pp]
        w.writerow([l,s,k,*np.round(c,2),*pp[0],*pp[1],a,b,round(b-a,2)])
with open('crosscheck.csv','w') as f:
 w=csv.writer(f);w.writerow(['row','ZL','RF expanded','RF reduced','GC','IT'])
 for l in ls+['f71r.2','f71r.12','f72r1.1','f72r2.6','f70v1.12','f70v2.32']:
    w.writerow([l,*[item[l] for item in src]])
im=Image.new('RGB',(1560,1150),paper);d=ImageDraw.Draw(im)
label(d,36,24,'Three neighbouring medallions on the same foldout',37,ink,True)
label(d,36,86,'Original scan orientation above. The lower arcs are turned 180° below, keeping the same scale and vertical crop.',23,gray)
for i,(c,pp,l,form) in enumerate(zip(bodies,picks,ls,forms)):
 x0=30+505*i;xc=round(c[0]);yc=round(c[1]);x,y=pp[0];u,v=pp[1]
 label(d,x0,152,names[i+4]+'   /   '+l,23,ink,True)
 im.paste(original.crop((xc-360,1070,xc+360,1790)).resize((480,480),Image.Resampling.LANCZOS),(x0,205))
 X=x0+240+round((x-xc)*2/3);Y=205+round((y-1070)*2/3)
 d.ellipse((X-11,Y-11,X+11,Y+11),outline=green,width=3)
 label(d,x0,718,form,25,green if i!=1 else ink,True)
 im.paste(original.crop((xc-200,1550,xc+200,1750)).rotate(180).resize((480,240)),(x0,766))
 for (px,py),col in zip(pp,[green,rust]):
    X=x0+240+round((xc-px)*1.2);Y=766+round((1750-py)*1.2)
    d.line([(X,Y+18),(X,1006)],fill=col,width=2)
    d.polygon([(X,Y+13),(X-5,Y+22),(X+5,Y+22)],fill=col)
    label(d,X,1029,f'{angle((px,py),c):.1f}°',21,col,True,'mm')
label(d,30,1081,'Yale 1006203    /    Green marks the first o. Rust locates the next group. Bearings use a centre fitted to each band of writing.',21,gray)
im.save('lower.jpg',quality=94,subsampling=0)
for tag,c in [('reference',centres[6]),('rule',rules[2]),('body',bodies[2])]:
    print('Cancer outer with alternative centres',tag,angle((6133,813),c))
