"""Run python -B pairs.py PACK DIR_CONTAINING_HAND1_PY. Compare with check_pairs.py's output."""
from pathlib import Path
import csv,math,re,sys
from collections import Counter,defaultdict
from functools import cache
from itertools import product
base=Path(__file__).resolve().parent
sys.path.insert(0,sys.argv[2])
import hand1
def save(f,rows):
 with (base/(f+'.csv')).open('w',newline='') as h:
    writer=csv.DictWriter(h,fieldnames=list(rows[0]),lineterminator='\n');writer.writeheader();writer.writerows(rows)
def add(a,b,w=1):
 for k,x in b.items():a[k]+=x*w
@cache
def features(w):return Counter(zip(('^',)+w,w+('$',)))
def kind(k):return 'start' if k[0]=='^' else 'end' if k[1]=='$' else 'inside'
grid=[];totals=[];by=[];mass=[];sales=[]
def calc(name,omit='',mode='all'):
 P,S=hand1.read(name)
 P={p:v for p,v in P.items() if not omit or (S[p][0]!=omit if len(omit)==1 else S[p]!=omit)}
 W=defaultdict(Counter);Z=defaultdict(Counter);V=defaultdict(Counter);M=defaultdict(Counter);G=Counter();leaves=defaultdict(list)
 freq=Counter(w for ll in P.values() for _,ws in ll for w in ws)
 top=set(w for w,n in sorted(freq.items(),key=lambda x:(-x[1],x[0]))[:30])
 for p,ll in P.items():
    if re.fullmatch('f[0-9]+[rv]',p):leaves[int(p[1:-1])].append(p)
    for j,(start,ws) in enumerate(ll):
        pos=0 if start else 2 if j==len(ll)-1 or ll[j+1][0] else 1
        for w in ws:
            if mode=='no_final_y' and w[-1]=='y' or mode=='no_dy_ey' and w[-2:] in [('d','y'),('e','y')]:continue
            if mode=='no_final_m' and w[-1]=='m' or mode=='no_top30' and w in top:continue
            if mode=='no_d_ch_starts' and w[0] in ('d','ch'):continue
            if mode=='no_leaders' and (w[0] in ('d','ch') or w[-1]=='m' or ('ch','e') in features(w) or ('a','m') in features(w)):continue
            if mode=='one_per_page' and W[p][w]:continue
            W[p][w]+=1
            Z[pos,S[p]][w]+=1
            V[p].update(features(w));G.update(features(w));M[p][pos]+=len(w)+1
 @cache
 def bg(skip,o):
    A=Counter();B=Counter()
    for (role,s),d in Z.items():
        if role==o and s not in skip:A.update(d)
    for w,x in A.items():add(B,features(w),x)
    return A,B,sum(B.values())
 @cache
 def one(p,q):
    skip=frozenset([S[p],S[q]])
    comb=[(bg(skip,o),v) for o,v in M[q].items()]
    obs=Counter();exp=Counter();ident=Counter();prior=Counter()
    for k,v in V[p].items():
        obs[k]=v*V[q][k];exp[k]=v*sum(b[k]*t/n for (a,b,n),t in comb)
    for w,u in W[p].items():
        g=sum(a[w]*t/n for (a,b,n),t in comb)
        for k,v in features(w).items():
            ident[k]+=u*v*v*W[q][w];prior[k]+=u*v*v*g
    return obs,exp,ident,prior
 sid={a:S[l[0]] for a,l in leaves.items()}
 full=defaultdict(lambda:[Counter() for j in range(8)])
 for i,s in sid.items():
    partners=[j for j,t in sid.items() if s==t and i!=j]
    near=[j for j,t in sid.items() if t[0]==s[0] and t!=s and abs(i-j)==1]
    if not partners or abs(i-partners[0])==1 or not near:continue
    opts=[list(product(leaves[i],[p for j in group for p in leaves[j]])) for group in (partners,near)]
    amts=[sum(sum(M[q].values()) for p,q in opt) for opt in opts]
    if not min(amts):continue
    for h,opt in enumerate(opts):
        for p,q in opt:
            for z,A in enumerate(one(p,q)):add(full[s][4*h+z],A,amts[1-h]/sum(amts))
 grand=[Counter() for _ in range(8)]
 for t in full.values():
    for d,z in zip(grand,t):d.update(z)
 a,b,e,f,c,d,g,h=[sum(x/math.sqrt(G[k]) for k,x in u.items()) for u in grand]
 def part(A,k):
    x,y,i,j,z,w,u,v=(t[k]/math.sqrt(G[k]) for t in A)
    exact=((i-j)/b-(u-v)/d)/(c/d)
    plus=(x-y-i+j)/b/(c/d);minus=(z-w-u+v)/d/(c/d)
    return plus-minus,exact,plus,minus
 net=sum(part(grand,k)[0] for k in G)
 R=a*d/(b*c)
 assert abs(R-1-net-sum(part(grand,k)[1] for k in G))<1e-9
 header=dict(source=name,omit=omit,mode=mode)
 totals.append(dict(**header,sheets=len(full),R=R,other_net=net,other_only_R=(a-e)*(d-h)/((b-f)*(c-g)),positive=sum(max(0,part(grand,k)[0]) for k in G),negative=sum(min(0,part(grand,k)[0]) for k in G),**{cat:sum(part(grand,k)[0] for k in G if kind(k)==cat)/net for cat in ['start','inside','end']}))
 if mode!='all':return
 for rank,k in enumerate(sorted(G,key=lambda k:(-part(grand,k)[0],k)),1):
    v,i,t,n=part(grand,k)
    grid.append(dict(**header,rank=rank,left=k[0],right=k[1],role=kind(k),occurrences=G[k],signed_share=v/net,diff=v,identical=i,partner_excess=t,near_excess=n))
    if omit:continue
    for s,X in sorted(full.items()):
        z=part(X,k)[0]
        if abs(z)>1e-14:by.append(dict(source=name,sheet=s,left=k[0],right=k[1],diff=z))
 if not omit:
    for p in sorted(P):
        mass.append(dict(source=name,page=p,sheet=S[p],included_groups=sum(W[p].values()),final_m=V[p]['m','$'],am=V[p]['a','m'],initial_d=V[p]['^','d'],initial_ch=V[p]['^','ch'],ch_e=V[p]['ch','e']))
for name in ['ZL3b-n','IT2a-n']:
 calc(name)
 for o in list('ABCDEG')+['A3']:calc(name,o)
 for mode in ['no_final_y','no_dy_ey','no_final_m','no_top30','no_d_ch_starts','no_leaders','one_per_page']:calc(name,mode=mode)
lookup={(z['source'],z['left'],z['right']):z for z in grid if not z['omit']}
check=list(csv.DictReader((base/'checked_pairs.csv').open()))
assert len(lookup)==len(check)==564
for r in check:
 k=r['source'],r['left'],r['right'];z=lookup[k]
 assert z['occurrences']==int(r['occurrences']) and abs(z['diff']-float(r['different_R_minus_1']))<1e-11 and abs(z['identical']-float(r['identical_R_minus_1']))<1e-11
 vals=[a['diff'] for a in grid if a['source']==k[0] and a['left']==k[1] and a['right']==k[2] and len(a['omit'])==1]
 vals+=[0.]*(6-len(vals))
 sh=[a for a in by if a['source']==k[0] and a['left']==k[1] and a['right']==k[2]]
 if sh:t=max(sh,key=lambda j:abs(j['diff']))
 sales.append(dict(**z,positive_omissions=sum(v>1e-11 for v in vals),minimum=min(vals),maximum=max(vals),largest_sheet=t['sheet'] if sh else '',largest_abs_signed=t['diff'] if sh else 0))
save('attribution',sales);save('sensitivity',totals);save('omissions',[r for r in grid if r['omit']]);save('sheet_contributions',by);save('page_counts',mass)
print('Agreement within 1e-11 on both contributions for',len(lookup),'pairs across two readings.')
