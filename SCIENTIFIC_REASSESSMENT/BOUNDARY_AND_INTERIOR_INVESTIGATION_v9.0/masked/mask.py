"""python mask.py /path/to/project_sources/01-...jsonl [output_dir]"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
import numpy as np, sys,hashlib,json,csv
from itertools import combinations
from collections import defaultdict,Counter
from pathlib import Path
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
from concurrent.futures import ProcessPoolExecutor
src=Path(sys.argv[1]);D=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent
D.mkdir(exist_ok=True,parents=True)
assert hashlib.sha256(src.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
R=list(map(json.loads,src.read_text().splitlines()))
sh=sorted({r['physical_bifolio'] for r in R})
fold={s:i%5 for i,s in enumerate(sh)}
def write(name,rows):
 with (D/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),lineterminator='\n')
  w.writeheader();w.writerows(rows)
def features(a,side):
 if a is None:return ()
 return (side+'outer'+(a[-1] if side=='l' else a[0]),side+'far'+(a[0] if side=='l' else a[-1]),
  side+'pre'+a[:2],side+'post'+a[-2:],side+'len'+str(len(a)),side+'id'+a)
def rows():
 for j,r in enumerate(R):
  ts=r['tokens'];s=r['physical_bifolio'];p=r['page_id']
  cuts=[0]+sorted(b['token_index_after_boundary'] for b in r['drawing_boundaries'])+[len(ts)]
  for u,v in zip(cuts,cuts[1:]):
   for k in range(u+1,v-1):
    w=ts[k]
    if len(w)<3:continue
    frame=w[0]+str(len(w))+w[-1]
    base=('int','s'+r['illustration_code'],'q'+r['quire_code'],'h'+r['lfd_hand'],'c'+str(r['currier_language']),
       'p'+str(r['paragraph_start']),'t'+str(r['paragraph_end']),'at'+str(min(k,5)),'to'+str(min(len(ts)-1-k,5)),
       'len'+str(min(len(ts),14)),'part'+str(k*3//len(ts)),'cut'+str(len(cuts)>2))
    yield (frame,w,s,j,p,k,fold[s],base,features(ts[k-1],'l'),features(ts[k+1],'r'),
           features(ts[k-2] if k-2>=u else None,'l'),features(ts[k+2] if k+2<v else None,'r'))
records=list(rows())
def makeX(data,m):
 dic={};ii=[];jj=[]
 for i,d in enumerate(data):
  base,l,r,a,b=d[7:]
  tail={'base':(),'facing':l[:1]+r[:1],'left':l,'right':r,'near':l+r,'dist2':a+b}[m]
  for k in base+tail:
   ii.append(i);jj.append(dic.setdefault(k,len(dic)))
 return csr_matrix((np.ones(len(ii)),(ii,jj)),shape=(len(data),len(dic)),dtype=float)
def fit(x,y,c,pen=6.):
 # Fixed training marginal log priors, all coefficients L2-penalized including constant.
 n,q=x.shape;k=len(c);logs=np.log(c+.5)
 def fun(theta):
  z=x@theta.reshape(q,k)+logs; z-=z.max(axis=1)[:,None];p=np.exp(z)
  norm=p.sum(1); loss=(np.log(norm)-z[np.arange(n),y]).sum()+.5*pen*(theta@theta)
  p/=norm[:,None];p[np.arange(n),y]-=1
  return loss,(x.T@p).ravel()+pen*theta
 opt=minimize(fun,np.zeros(q*k),jac=True,method='L-BFGS-B',options={'ftol':1e-9,'maxiter':160})
 if not opt.success:raise RuntimeError(opt.message)
 return opt.x.reshape(q,k),logs
def task(arg):
 h,deep=arg
 modes=['base','near','dist2'] if deep else ['base','facing','left','right','near']
 frames=defaultdict(list)
 for d in records:
  if deep and not(d[-1] and d[-2]):continue
  frames[d[0]].append(d)
 out=[];partners=[];top=[]
 for frame,data in sorted(frames.items()):
  tr=[i for i,d in enumerate(data) if d[6]!=h]
  te=[i for i,d in enumerate(data) if d[6]==h]
  if not te:continue
  ct=Counter(data[i][1] for i in tr);C=sorted(ct,key=lambda x:(-ct[x],x));ids={w:i for i,w in enumerate(C)}
  Y=[ids.get(data[i][1],-1)for i in te];sc={};k=len(C)
  if k>=2:
   for m in modes:
    x=makeX(data,m)
    W,L=fit(x[tr],np.array([ids[data[i][1]]for i in tr]),np.array([ct[w]for w in C]))
    z=x[te]@W+L
    sc[m]=z-np.log(np.exp(z).sum(1))[:,None]
  pages=defaultdict(list)
  for i,(j,y) in enumerate(zip(te,Y)):
   _,word,s,idx,p,pos=data[j][:6];r=R[idx]
   rec=dict(depth=deep,fold=h,sheet=s,page=p,locus=r['locus_id'],ordinal=pos+1,frame=frame,answer=word,options=k,
    training_hits=ct[word],in_list=int(y>=0),pop='Q20' if s.startswith('T-') else 'other',near_left=r['tokens'][pos-1],near_right=r['tokens'][pos+1])
   if k>=2:
    if y>=0:pages[p].append(i)
    for m in modes:
     a=int(sc[m][i].argmax())
     rec[m+'_pick']=C[a];rec[m+'_hit']=int(a==y)
     rec[m+'_bits']=float(-sc[m][i,y]/np.log(2)) if y>=0 else None
    if y>=0:rec['gain']=rec['base_bits']-rec['near_bits']
   out.append(rec)
  for page,v in pages.items():
   for i,j in combinations(v,2):
    if Y[i]==Y[j] or data[te[i]][3]==data[te[j]][3]:continue
    scores=[]
    for m in modes:
     t=sc[m]
     a=(t[i,Y[i]]-t[i,Y[j]])+(t[j,Y[j]]-t[j,Y[i]])
     scores.append(.5 if abs(a)<1e-8 else float(a>0))
    partners.append((data[te[i]][2],page,*scores))
 return out,partners
def summarize(data,partners,deep):
 modes=['base','near','dist2'] if deep else ['base','facing','left','right','near']
 out=[]
 rows=defaultdict(list)
 for d in data:
  for key in ('all',d['pop'],d['sheet'],'frame_'+d['frame']):rows[key].append(d)
 for key,A in sorted(rows.items()):
  if key.startswith('frame_') and len(A)<100:continue
  B=[d for d in A if d['options']>=2];K=[d for d in B if d['in_list']]
  if not K:continue
  p={d['page']for d in A};P=np.array([t[2:]for t in partners if t[1] in p]) if not key.startswith('frame_') else np.array([])
  for v,m in enumerate(modes):
   o=dict(depth=deep,subset=key,model=m,all_sites=len(A),eligible=len(B),known=len(K),pages=len({d['page']for d in K}),sheets=len({d['sheet']for d in K}),
    mean_bits=round(np.mean([d[m+'_bits']for d in K]),6),gain_bits=round(np.mean([d['base_bits']-d[m+'_bits']for d in K]),6),
    wins=sum(d[m+'_hit'] and not d['base_hit'] for d in B),losses=sum(d['base_hit'] and not d[m+'_hit']for d in B),
    exact=sum(d[m+'_hit']for d in B),pct=round(100*np.mean([d[m+'_hit']for d in B]),3),cross_line_pairs=len(P),pct_assigned=round(100*np.mean(P[:,v]),3)if len(P) else '')
   out.append(o)
 return out
if __name__=='__main__':
 stats=[]
 with ProcessPoolExecutor(max_workers=4)as pool:
  for deep in (0,1):
   data=[];partners=[]
   for o,p in pool.map(task,[(h,deep) for h in range(5)]):data+=o;partners+=p
   res=summarize(data,partners,deep);stats+=res
   print([r for r in res if r['subset']=='all'],flush=True)
   if not deep:
    write('Predictions.csv',[{k:r.get(k,'')for k in ('sheet','locus','ordinal','frame','answer','options','training_hits','base_pick','near_pick','base_bits','near_bits')} for r in data])
 write('Scores.csv',stats)
