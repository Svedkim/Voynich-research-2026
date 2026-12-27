"""Exploratory analysis. Run from this directory."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import pandas as pd,numpy as np,re
from scipy.optimize import nnls
from collections import Counter
def load(n):return pd.read_csv(n+'.csv',keep_default_na=False)
def save(d,n):d.to_csv(n+'.csv',index=False,float_format='%.6f')
d=load('eligible'); interior=load('interiors')
assert d.locus.is_unique and not d.duplicated(['page','xml_last']).any()
assert (d.following_y>0).all() and (d.gap>=0).all()
assert set(d.sheet.str[0]).isdisjoint('T') and not set(d.page)&{'f75v','f84r','f108r','f108v'}
assert np.allclose(d.room,d.wall-d.prev_right)
assert np.allclose(d.room,d.wall-d.right+d.width+d.gap)
d['id']=d.page+'_'+d.hand.astype(str)
d['len']=d.word.str.len()
d['m']=(d.end=='m').astype(int)
d['zl_curl']=d.zl_last.str.endswith(('m','g')).astype(int)
d['short']=(d.len<=3).astype(int)
d['other_short']=d.short*(1-d.curl)
# Estimate stem width without measuring the actual last group or training on its sheet.
def features(word):return Counter(re.findall('c[ktpf]h|ch|sh|.',word))
alphabet=sorted(set(x for word in interior.word for x in features(word)))
def mat(words):return np.array([[v[x] for x in alphabet] for v in map(features,words)],float)
A=mat(interior.word);B=mat(d.stem);C=mat(d.prev)
coefs=[]
for sheet in sorted(d.sheet.unique()):
    tr=(interior.sheet!=sheet).to_numpy();te=(d.sheet==sheet).to_numpy()
    beta=nnls(A[tr],interior.width.to_numpy()[tr])[0]
    coefs.append(dict(sheet=sheet,**dict(zip(alphabet,beta))))
    d.loc[te,'stem_px']=B[te]@beta
    d.loc[te,'expected_prev']=C[te]@beta
save(pd.DataFrame(coefs),'width_model')
d['reserve']=d.room-d.stem_px
d['proxy']=d.wall-d.prev_left-d.expected_prev
no=d.draw.eq(0);same=d.pair_agree.eq(1)
primary=d[no&same].copy()
# Physical sheet bootstrap, resampling sheet totals with replacement.
def interval(num,den):
    a=np.asarray(num);b=np.asarray(den);n=len(a)
    if n<2:return [np.nan]*4
    weights=np.random.default_rng(26122026).multinomial(n,[1/n]*n,size=10000)
    lo,hi=np.percentile((weights@a)/(weights@b),[2.5,97.5])
    drops=(a.sum()-a)/(b.sum()-b)
    return lo,hi,drops.min(),drops.max()
def tertiles(data,x='room',rule='right'):
    sizes=data.groupby('id')[x].transform('size')
    r=data[sizes>=3].copy()
    r['q']=(r.groupby('id')[x].rank(method='average')-.5)/sizes.loc[r.index]
    r['tier']=np.ceil(3*r.q).astype(int)
    if rule!='right':
        r['tier']=np.where(r.q<1/3,1,np.where(r.q>2/3,3,2)) if rule=='strict' else np.where(r.q<=1/3,1,np.where(r.q>=2/3,3,2))
    return r[r.groupby('id').tier.transform('nunique')==3].copy()
profiles=[];contrasts=[]
def contrast(data,name,x='room',outcome='curl',rule='right'):
    r=tertiles(data,x,rule)
    if r.empty:return
    rates=r.groupby(['sheet','id','tier'])[outcome].agg(['sum','size','mean'])
    u=rates['mean'].unstack();c=rates['size'].unstack()
    weights=2/(1/c[1]+1/c[3])
    for tier,v in r.groupby('tier'):
        profiles.append(dict(arm=name,tier=tier,n=len(v),hits=v[outcome].sum(),rate_pct=100*v[outcome].mean(),
          mean_room=v.room.mean(),mean_width=v.width.mean(),mean_len=v.len.mean(),mean_stem_px=v.stem_px.mean(),
          mean_gap=v.gap.mean(),mean_overhang=(v.right-v.wall).mean(),median_x=v[x].median()))
    for label,diff,w in [('tight-roomy',u[1]-u[3],weights),('middle-vs-outer',u[2]-(u[1]+u[3])/2,weights),
                          ('tight-roomy-equal',u[1]-u[3],weights*0+1)]:
        a=(100*w*diff).groupby(level=0).sum();b=w.groupby(level=0).sum()
        low,high,dropmin,dropmax=interval(a,b)
        contrasts.append(dict(arm=name,contrast=label,n=len(r),pages=len(u),sheets=len(b),estimate=a.sum()/b.sum(),
           low=low,high=high,drop_min=dropmin,drop_max=dropmax))
    if name=='primary':
        save(r,'primary'); save(rates.reset_index(),'by_page')
    return r
p=contrast(primary,'primary')
contrast(primary,'inclusive',rule='inclusive');contrast(primary,'strict',rule='strict')
for label,t in [('all_boxes',d),('unmarked',d[no]),('unmarked_final_agrees',d[no&d.final_agree.eq(1)]),
                ('drawings',d[~no]),('exact_including_drawings',d[same]),('strict_counts',primary[primary.n==primary.zl_n]),
                ('no_tops',primary[primary.top==0]),('same_stream',primary[primary.similarity==1]),
                ('regular_edge',primary[primary.groupby('id').right.transform('std')<=30]),
                ('nonM',primary[~primary.sheet.str.startswith('M-')]),('M',primary[primary.sheet.str.startswith('M-')]),
                ('small_gap',primary[primary.gap<=25])]:
    contrast(t,label)
for hand,t in primary.groupby('hand'):contrast(t,'hand_'+str(hand))
contrast(d[no],'unmarked_zl',outcome='zl_curl')
for out in ['m','short','other_short']:contrast(primary,out,outcome=out)
contrast(primary,'predicted_prev','proxy')
contrast(primary,'after_stem','reserve')
contrast(d[no],'after_stem_unmarked','reserve')
save(pd.DataFrame(profiles),'profiles')
con=pd.DataFrame(contrasts);save(con,'contrasts')
print(con[(con.contrast=='tight-roomy')|(con.arm=='primary')].round(2).to_string(index=False))


# Post-inspection checks. Keep the original runs, plus variants discussed in the review.
extras=[]
for arm,data in [('primary',p),('unmarked',tertiles(d[no])),('all',tertiles(d))]:
    # Within page x hand, control stem size plus pre-existing page/line factors.
    # Linear probability contrasts. Physical-bifolio sandwich intervals, not trial p-values.
    enc=pd.get_dummies(data.len.clip(upper=8),drop_first=True,dtype=float)
    prev=pd.get_dummies(data.prev.str[-1],drop_first=True,dtype=float)
    for model,ctrl in [('plain',[]),('adjusted',[enc,data[['stem_px','top','prev_med_width','n','draw']],prev])]:
        T=(data.tier==1).astype(float);M=(data.tier==2).astype(float)
        for form,Z in [('linear',[1-data.q]),('tier',[T,M])]:
            X=pd.concat(Z+ctrl,axis=1).astype(float)
            X.columns=range(X.shape[1])
            X=(X-X.groupby(data.id).transform('mean')).to_numpy()
            Y=100*(data.curl-data.groupby('id').curl.transform('mean')).to_numpy()
            inv=np.linalg.pinv(X.T@X)
            beta=inv@X.T@Y
            infl=pd.DataFrame(X*(Y-X@beta)[:,None]).groupby(data.sheet.to_numpy()).sum().to_numpy()@inv
            corr=len(infl)/(len(infl)-1)
            for lab,vec in ([('rank_75_to_25',[.5])] if form=='linear' else [('tight-roomy',[1,0]),('middle-vs-outer',[-.5,1])]):
                v=np.zeros(len(beta));v[:len(vec)]=vec
                se=np.sqrt(corr*((infl@v)**2).sum())
                extras.append(dict(arm=arm,model=model,metric=lab,estimate=beta@v,lo=beta@v-1.96*se,hi=beta@v+1.96*se))
save(pd.DataFrame(extras),'adjusted')
# Exact matching and the published cut points. A stratum counts once, not once per pair.
pairs=[]
for arm,base in [('exact',primary),('unmarked',d[no])]:
    for label,t,keys,target in [('m-r',base[base.end.isin(['m','r'])],['id','stem'],'m'),
     ('curl-other',base,['id','stem'],'curl'),('length',base,['id','len'],'curl'),
     ('threshold',base[(base.room<=90)|(base.room>160)].assign(tight=lambda x:(x.room<=90).astype(int)),['id'],'tight')]:
        for k,v in t.groupby(keys):
            a=v[v[target]==1];b=v[v[target]==0]
            if a.empty or b.empty:continue
            pairs.append(dict(arm=arm,match=label,sheet=v.sheet.iloc[0],key=str(k),a=len(a),b=len(b),
              first=' '.join(a.locus),second=' '.join(b.locus),**{col:a[col].mean()-b[col].mean()
               for col in ['room','gap','width','right','curl']}))
pa=pd.DataFrame(pairs);save(pa,'matched')
print(pa.groupby(['arm','match']).agg({'sheet':'nunique','key':'size','room':'mean','gap':'mean','width':'mean','right':'mean','curl':'mean'}).round(3).to_string())
# Page shape screens independently suggested during audit. Post-treatment descriptions only.
extra=[]
for rule in ['strict','inclusive','right']:
    # Include tied pages missing a bin to preserve preliminary raw frequencies.
    s=primary[primary.groupby('id').room.transform('size')>=3].copy()
    g=s.groupby('id').room
    q=(g.rank()-.5)/g.transform('size')
    s['tier']=np.ceil(q*3) if rule=='right' else (np.where(q<1/3,1,np.where(q>2/3,3,2)) if rule=='strict' else np.where(q<=1/3,1,np.where(q>=2/3,3,2)))
    z=s.groupby('id').right
    spread=z.transform('quantile',q=.9)-z.transform('quantile',q=.1)
    for lower,upper in [(-1,1000),(-1,60),(60,100),(100,150),(150,1000),(-1,100),(100,1000)]:
        for t,v in s[(spread>lower)&(spread<=upper)].groupby('tier'):
            extra.append(dict(ties=rule,lower=lower,upper=upper,tier=int(t),n=len(v),hits=v.curl.sum(),mean_width=v.width.mean()))
save(pd.DataFrame(extra),'edge_screens')
# Neighbouring word boxes in the identical retained lines, as a descriptive position check.
print('penultimate / final curls',p.prev.str.endswith(('m','g')).sum(),p.curl.sum(),len(p))
print(pd.DataFrame(extras).round(2).to_string(index=False))

# Post hoc specificity check. Different lines, same page, hand and EVA length.
# Greedy closest available pair, no reuse of a line in either role per caliper.
o=p.merge(load('offsets'),on='locus',validate='one_to_one')
matches=[]
for cap in [5,10,20]:
    for key,v in o.groupby('id'):
        local=list(v.itertuples())
        choices=sorted((abs(f.room-b.prev_room),f.locus,b.locus,f.curl,int(b.prev.endswith(('m','g'))))
          for f in local for b in local if f.locus!=b.locus and len(f.word)==len(b.prev))
        seen=set()
        for delta,i,j,y,z in choices:
            if i in seen or j in seen or delta>cap:continue
            seen.update([i,j])
            matches.append(dict(caliper=cap,page_hand=key,sheet=v.sheet.iloc[0],final=i,penultimate=j,
                delta=delta,final_curl=y,prior_curl=z))
ma=pd.DataFrame(matches);save(ma,'position_check')
print(ma.groupby('caliper').agg({'sheet':'nunique','final':'size','final_curl':'sum','prior_curl':'sum'}))
# Record support and XML continuity for reader verification.
a=load('audit'); z=d.set_index('locus')
follow=[]; prim_loci=set(p.locus)
for i,r in a.iloc[:-1].iterrows():
    if r.locus not in z.index: continue
    nxt=a.iloc[i+1].locus
    follow.append(dict(locus=r.locus,in_primary=int(r.locus in prim_loci),next_locus=nxt,
      skipped_boxes=int(z.at[nxt,'xml_first']-z.at[r.locus,'xml_last']-1) if nxt in z.index else ''))
save(pd.DataFrame(follow),'next_line')

