"""Run from the report directory with the pack and the TIFF directory."""
from read import *
from PIL import Image,ImageDraw,ImageFont
def table(file,fields):
 f=open(file+'.csv','w');w=csv.writer(f);w.writerow(fields.split());return w
summary=table('totals','version windows unique correct wrong changing_pairs changing_triples changing_quartets')
pred=table('predictions','version row ordinal_eligible_in_file quartet proposed correct left_support right_support')
moved=table('moving','version size sequence row signature')
raw=table('rows','version row sheet transcription')
series=['f15v.12','f9v.2','f19r.10','f17v.19','f21r.12','f32v.10','f28v.5','f18v.7','f89v1.6','f102r2.18','f27r.3','f32v.2','f75r.13','f79v.19']
for b in sources:
 rows=get(b);v=b.split()[0]
 for l in series:
  a,n=l.split('.')
  for j in range(int(n)-1,int(n)+2):
   u=f'{a}.{j}'
   if u in rows:raw.writerow([v,u,sheet(u),rows[u]])
 left=defaultdict(lambda:defaultdict(list));right=defaultdict(lambda:defaultdict(list))
 for l,(a,x,c),_ in walks(rows,3):
  left[a,c][x].append(l);right[x,c][a].append(l)
 q=list(walks(rows,4));hits=single=0
 for i,(l,(a,x,c,d),_) in enumerate(q,1):
  L=left[a,c];R=right[c,d]
  choices={y:[(j,k) for j in L[y] for k in R[y] if len({sheet(j),sheet(k),sheet(l)})==3] for y in L.keys()&R.keys()}
  support=[y for y in choices if choices[y]]
  if len(support)!=1:continue
  y=support[0];single+=1;hits+=int(y==x)
  pred.writerow([v,l,i,'.'.join((a,x,c,d)),y,int(y==x),' '.join(sorted({j for j,k in choices[y]})),' '.join(sorted({k for j,k in choices[y]}))])
 counts=[]
 for n in (2,3,4):
  idx=defaultdict(list)
  for l,t,p in walks(rows,n,True):idx[t].append((l,p))
  diff={t:o for t,o in idx.items() if len({p for l,p in o})>1}
  counts.append(len(diff))
  for t,o in diff.items():
   for l,p in o:moved.writerow([v,n,'.'.join(t),l,p])
 summary.writerow([v,len(q),single,hits,single-hits,*counts])
# Geometry check: compare neighboring right segments when two consecutive rows
# each have exactly one recorded interruption. Use both directions symmetrically.
rows=get(sources[0]);index=defaultdict(set)
for l,t,p in walks(rows,3):index[t].add(sheet(l))
checks=table('neighbors','left right split n_left context elsewhere')
def chunks(s):
 return [v.split('.') for v in s.replace('<%>','').replace('<$>','').split('<->')]
for l,s in rows.items():
 if s.count('<->')!=1:continue
 a,n=l.split('.')
 r=f'{a}.{int(n)+1}'
 if r not in rows or rows[r].count('<->')!=1:continue
 for h in [1,2]:
  ctx={}
  for j,k in itertools.product([l,r],repeat=2):
   t=tuple(chunks(rows[j])[0][-h:]+chunks(rows[k])[1][:3-h])
   if len(t)==3 and all(g.isascii() and g.isalnum() for g in t):ctx[j,k]=t
  if len(ctx)==4:
   for (j,k),t in ctx.items():
    checks.writerow([j,k,'recorded' if j==k else 'swapped',h,'.'.join(t),' '.join(sorted(index[t]-{sheet(j)}))])
# Counterexample, unchanged native scale
plate=Image.new('RGB',(1320,847),'#faf9f5');d=ImageDraw.Draw(plate)
ink='#162f40';teal='#006e68';rust='#9b3c19'
def tx(x,y,t,size=21,col=ink,b=False):
 d.text((x,y),t,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size),fill=col)
tx(30,21,'A unique answer can still be wrong',37,ink,True)
tx(30,83,'The two neighbouring triples point to sheey. On the herbal page the corresponding place reads chod.',23)
for j,(name,n,x,y,a,b,words) in enumerate([
 ('f89v1.6',1006234,630,1175,862,1096,'dor   sheey   qokol   cheol'),
 ('f102r2.18',1006251,6405,2326,6623,6784,'dol   sheey   qokol   daiin'),
 ('f18v.7',1006109,1560,909,1774,1900,'dor   chod   qokol   daiin')]):
 u=155+j*208;col=teal if j<2 else rust
 tx(32,u,name,27,col,True);tx(32,u+45,'Yale '+str(n),19)
 tx(304,u,words,23,ink,True)
 plate.paste(Image.open(Path(sys.argv[2])/f'{n}.tif').crop((x,y,x+970,y+129)),(304,u+40))
 d.line([(304+a-x,u+172),(304+a-x,u+182),(304+b-x,u+182),(304+b-x,u+172)],fill=col,width=4)
tx(32,794,'Brackets locate the proposed and observed groups. The green fleck on f18v is visible on the original.',20)
plate.save('miss.jpg',quality=95,subsampling=0)
