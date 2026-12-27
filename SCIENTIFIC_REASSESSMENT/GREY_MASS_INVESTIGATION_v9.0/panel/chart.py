"""Regenerate the summary SVG from unsplit reference results."""
import csv
from pathlib import Path
p=Path(__file__).resolve().parent
t={(r['text'],r['rule']):float(r['pct']) for r in csv.DictReader((p/'Edges.csv').open()) if r['unit']=='pool' and r['sample']=='all'}
s=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="582" viewBox="0 0 980 582" role="img"><title>Which order fits better? Percent correct on each sample, ties get half credit.</title><rect width="980" height="582" fill="#fffdf8"/>']
ink='#152c41'; blue='#006992'; red='#af431c'
def label(x,y,txt,size=17,color=ink,bold=400,align='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" text-anchor="{align}" font-weight="{bold}" fill="{color}">{txt}</text>')
def line(x,y,a,b,c,w):
 s.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{w}"/>')
def shape(x,y,i):
 if i==0:s.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{blue}"/>')
 else:s.append(f'<path d="M{x} {y-9}l9 9 -9 9 -9 -9z" fill="{red}"/>')
label(24,36,'Which order fits better?',27,ink,700)
label(24,65,'Recorded order versus one equal-length swap within a line. Higher scores favor the recorded order.',17)
for i,(x,txt) in enumerate([(34,'Last character to next first character'),(433,'Whole group to next whole group')]):
 shape(x,96,i);label(x+17,102,txt,17,[blue,red][i],600)
s.append('<rect x="12" y="151" width="952" height="43" rx="8" fill="#dceef0"/>')
def scale(v):return round(228+12*(v-50),2)
for v in range(50,100,10):
 x=scale(v);line(x,149,x,514,'#bac6cb',1);label(x,140,str(v)+'%',15,ink,400,'middle')
label(866,140,'Letters',15,blue,700,'middle');label(931,140,'Groups',15,red,700,'middle')
for j,(k,name) in enumerate([('Stars','Star pages'),('Latin','Gallic War'),('Finnish','Kalevala'),('Emma','Emma'),('melville-moby_dick','Moby-Dick'),('Cury','The Forme of Cury'),('Viandier','Le Viandier'),('May','The Accomplisht Cook')]):
 y=173+45*j
 a,b=[t[k,r] for r in ('end_start','whole')]
 label(24,y+6,name,17,ink,700 if not j else 400)
 line(scale(a),y,scale(b),y,'#9caeb6',3)
 for i,v in enumerate([a,b]):
  shape(scale(v),y,i)
  label(866+65*i,y+6,f'{v:.1f}',17,[blue,red][i],700,'middle')
label(24,545,'Each text has 10,093 positions. Both rules use the same swaps within a text. Ties earn half credit.',16)
label(24,568,'Reference texts follow the star pages’ line lengths. Seven of fourteen comparison texts are shown.',16)
(p/'Comparison.svg').write_text('\n'.join(s+['</svg>'])+'\n')
