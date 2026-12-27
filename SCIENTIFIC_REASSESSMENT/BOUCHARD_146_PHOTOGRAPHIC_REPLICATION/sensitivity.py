"""Post-plan checks. Never repair an existing numeric reading."""
from analysis import *
s,l=snapshot()
wide=read('wide').merge(pd.read_csv('work/wide_ids.csv'),on='no',validate='1:1')
s=s.merge(wide,on='id',how='left',validate='1:1')
ov=s[(s.total>0)&(s.tall>0)]
print('Rereads',len(ov),'median abs',abs(ov.total-ov.tall).median(),'max',abs(ov.total-ov.tall).max())
print('Recovered',(s.total.lt(0)&s.tall.gt(0)).sum())
s['extended']=s.visual.fillna(s.tall.where((s.total<0)&(s.tall>0)&s['class'].notna()))
s['double_only']=s.visual.where(s.form.eq(0))
print(s[s.checked_zone.notna()].groupby('form').extended.agg(['size','count']))
def score(metric,remove):
    bad=(l.end_read-l.end).abs()>40
    lines=l[l.end_read.notna()&(~bad if remove else True)]
    tmp=s[s.line_id.isin(lines.line_id)&s[metric].notna()].copy()
    tmp['res']=tmp[metric]
    if metric!='form':
        tmp['res']=np.log(tmp.res)
        tmp['res']-=tmp.groupby(['page','class']).res.transform('mean')
    tmp['res']-=tmp.groupby('loc').res.transform('mean')
    null=np.zeros(19999)
    rng=np.random.default_rng(146261215)
    obs=0; pos=0
    for page,g in lines.groupby('page'):
        ends=g.end_read.to_numpy()
        draws=rng.permuted(np.tile(ends,(19999,1)),axis=1)
        u=0
        for ix,line in enumerate(g.line_id):
            for q in tmp[tmp.line_id==line].itertuples():
                avg=zone(q.x-ends).mean()
                u+=q.res*(q.checked_zone-avg)
                null+=q.res*(zone(q.x-draws[:,ix])-avg)
        obs+=u
        pos+=int(u>1e-9)
    return [metric,remove,len(tmp),obs,(1+(null>=obs-1e-9).sum())/20000,pos]
x=pd.DataFrame([score(m,False) for m in ['extended','double_only']]+[score(m,True) for m in ['form','visual','cross']],columns='measure omit_endpoint_disagreements_over_40px n score p positive_sides'.split())
print(x.to_string(index=False))
save(x,'extra_checks')
