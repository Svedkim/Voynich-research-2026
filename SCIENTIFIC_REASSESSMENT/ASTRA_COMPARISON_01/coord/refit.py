"""Refit the exploratory adjacent pooled predictors on each blocked randomization."""
import numpy as np
from collections import defaultdict
def blocked(arr,slots,pairs):
 strata=defaultdict(list)
 for i,j in pairs:strata[slots[i][0],slots[j][0]].append((i,j))
 scores=np.zeros(len(arr));seen=0;by=[]
 for sh in sorted({slots[i][3] for i,j in pairs}):
  num=np.full(len(arr),.5);den=num.copy()
  tests=[]
  for key in sorted(strata):
   rows=strata[key]
   train=[(i,j) for i,j in rows if slots[i][3]!=sh]
   test=[(i,j) for i,j in rows if slots[i][3]==sh]
   n=len(train)
   if n<2:continue
   i,j=np.array(train).T
   x,y=arr[:,i],arr[:,j]
   a=x.sum(1);b=y.sum(1);c=(x*y).sum(1)
   num+=c*(n-a-b+c)/n
   den+=(a-c)*(b-c)/n
   if test:tests.append(((a+.5)/(n+1),(b+.5)/(n+1),test))
  k=num/den
  fold=np.zeros(len(arr))
  for px,p,test in tests:
   A=(1-px)*(k-1);B=1+(px-p)*(k-1)
   q0=2*p/(B+np.sqrt(B**2+4*A*p))
   q1=k*q0/(1+(k-1)*q0)
   for i,j in test:
    q=np.where(arr[:,i],q1,q0)
    fold+=np.log2(np.where(arr[:,j],q/p,(1-q)/(1-p)))
    seen+=1
  scores+=fold
  if tests:by.append((sh,len([1 for a,b,t in tests for x in t]),fold[0],fold[1:].mean()))
 scores/=seen
 return [seen,scores[0],scores[1:].mean(),np.quantile(scores[1:],.95),(scores>=scores[0]-1e-10).mean()],by
