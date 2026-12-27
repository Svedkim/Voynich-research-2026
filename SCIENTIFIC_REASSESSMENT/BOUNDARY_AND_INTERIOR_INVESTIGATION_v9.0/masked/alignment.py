"""Sensitivity after blended classifiers. Run after mask.py with the same arguments."""
from mask import *
# Retain the target's own base features in both models. Change the left and right context together.
def worker(h):
 frames=defaultdict(list)
 for d in records:frames[d[0]].append(d)
 out=[]
 for frame,data in sorted(frames.items()):
  tr=[i for i,d in enumerate(data) if d[6]!=h]
  te=[i for i,d in enumerate(data) if d[6]==h]
  ct=Counter(data[i][1] for i in tr); C=sorted(ct,key=lambda x:(-ct[x],x));ids={w:i for i,w in enumerate(C)}
  if not te or len(C)<2:continue
  Y=np.array([ids[data[i][1]]for i in tr])
  def fitm(m):
   x=makeX(data,m)
   W,L=fit(x[tr],Y,np.array([ct[w]for w in C]))
   return x,W,L
  X,U,pr=fitm('base')
  A,W,_=fitm('near')
  lens=np.array([len(data[i][7]) for i in te])
  assert min(lens)==max(lens)
  # Disjoint feature keys for metadata vs neighbour features
  assert not ({f for d in data for f in d[7]} & {f for d in data for z in d[8:10] for f in z})
  B=A[te].copy()
  assert (np.diff(B.indptr)==lens+12).all()
  # Construct from insertion order in makeX instead of column index order
  dic={}
  for d in data:
   for key in d[7]+d[8]+d[9]:dic.setdefault(key,len(dic))
  assert len(dic)==A.shape[1]
  meta=W.copy()
  meta[[dic[key] for key in {f for d in data for z in d[8:10] for f in z}]]=0
  z0=X[te]@U+pr;m=B@meta+pr;u=B@(W-meta)
  assert np.allclose(m+u,B@W+pr)
  page=defaultdict(list)
  for k,j in enumerate(te):page[data[j][4]].append(k)
  for k,j in enumerate(te):
   f,w,s,row,p,*_=data[j]
   if w not in ids:continue
   partners=[l for l in page[p] if data[te[l]][3]!=row]
   if not partners:continue
   z=m[k]+u[[k]+partners]
   a=ids[w]
   base=np.exp(z0[k,a])/np.exp(z0[k]).sum()
   ratio=(np.exp(z[:,a])/np.exp(z).sum(axis=1))/base
   for alpha in (.1,.5,1):
    gain=np.log2(1-alpha+alpha*ratio)
    out.append((s,alpha,gain[0],gain[1:].mean()))
 return out
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4)as pool:obs=sum(pool.map(worker,range(5)),[])
 out=[]
 for sample in ('all','Q20','other'):
  for alpha in (.1,.5,1):
   sums=defaultdict(lambda:np.zeros(3))
   for s,a,x,y in obs:
    if a==alpha and (sample=='all' or (sample=='Q20')==s.startswith('T-')):sums[s]+=np.array([1,x,y])
   R=np.array(list(sums.values()));n,x,y=R.sum(0);N=len(R)
   W=np.random.default_rng(1826).multinomial(N,np.ones(N)/N,size=9999)
   lo,hi=np.quantile((W@(R[:,1]-R[:,2]))/(W@R[:,0]),[.025,.975])
   out.append(dict(subset=sample,weight=alpha,known=int(n),sheets=N,actual=round(x/n,7),displaced=round(y/n,7),
    difference=round((x-y)/n,7),lower=round(lo,7),upper=round(hi,7),positive_sheets=(R[:,1]>R[:,2]).sum()))
 write('Alignment.csv',out)
