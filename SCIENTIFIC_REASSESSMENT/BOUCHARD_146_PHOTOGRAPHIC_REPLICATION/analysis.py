"""From locked photo readings to descriptive and within-side permutation results."""
from pathlib import Path
import numpy as np
import pandas as pd
import itertools, json, math
R=Path('results')
def read(s):return pd.read_csv(R/(s+'.csv'))
def save(df,name):df.to_csv(R/(name+'.csv'),index=False,float_format='%.9g')
def zone(d,h=60):return (d>=h).astype(int)-(d<=-h).astype(int)
def snapshot():
    l=pd.read_csv('input/lines.csv')
    ll=l.sample(frac=1,random_state=14651).reset_index(drop=True)
    ll['line_id']=ll.index+1
    endpoints=read('endpoints')
    assert sorted(endpoints.line_id)==list(range(1,187))
    ll=ll.merge(endpoints,on='line_id').sort_values(['page','top_y'])
    ll.loc[ll.confidence=='reject','end_read']=np.nan
    ob=pd.read_csv('input/obs.csv')
    ss=pd.read_csv('input/sites.csv').sample(frac=1,random_state=14652).reset_index(drop=True)
    ss['id']=ss.index+1
    ss=ss.merge(ll[['loc','line_id','end','end_read','confidence']],on='loc')
    for m in [read('reader_a'),read('reader_b'),pd.concat([read('ruler1'),read('ruler2')]),read('height')[['id','bridge']]]:
        assert sorted(m.id)==list(range(1,950))
        ss=ss.merge(m,on='id',validate='1:1')
    ss['a']=ss.read_a.map(dict(k=0,t=0,D=0,f=1,p=1,S=1))
    ss['b']=ss.read_b.map(dict(D=0,S=1))
    ss['form']=ss.a.where(ss.a==ss.b)
    ss['class']=ss.read_a.where(ss.form.notna() & ss.read_a.isin(list('ktpf')))
    ss['visual']=ss.total.where(ss['class'].notna() & ss.total.gt(0))
    ss['cross']=ss.bridge.where(ss['class'].isin(['k','t']))
    ss=ss.merge(ob[['word_id','glyph','height','side']],on='word_id',validate='1:1')
    ss['reference']=ss.glyph.isin(['p','f']).astype(int)
    ss['checked_zone']=zone(ss.x-ss.end_read).where(ss.end_read.notna())
    assert len(ss)==949 and len(ll)==186
    return ss,ll
def calculate(ss,ll):
    out=[]; parts=[]; pages=[]
    def run(spec,metric,h=60,high=False,omit=(),move=0,remove_gradient=False):
        end='end' if spec=='published_inputs' else 'end_read'
        lines=ll.loc[ll[end].notna()&~ll.page.isin(omit)].copy()
        if high:lines=lines[lines.confidence=='high']
        if move:lines['end_read']=lines.groupby('page').end_read.transform(lambda v:np.roll(v,move))
        v=ss[ss[metric].notna()&ss.line_id.isin(lines.line_id)].copy()
        v['z']=zone(v.x-v.line_id.map(lines.set_index('line_id')[end]),h)
        v['outcome']=v[metric]
        if metric in ['height','visual','cross']:
            v['outcome']=np.log(v[metric])
            v['outcome']-=v.groupby(['page','glyph' if metric=='height' else 'class']).outcome.transform('mean')
        v['res']=v.outcome-v.groupby('line_id').outcome.transform('mean')
        if remove_gradient:
            dx=v.x-v.groupby('line_id').x.transform('mean')
            slope=(dx*v.res).groupby(v.line_id).transform('sum')/(dx**2).groupby(v.line_id).transform('sum').replace(0,np.nan)
            v['res']-=dx*slope.fillna(0)
        rng=np.random.default_rng(146261215)
        null=np.zeros(19999); total=0; sheets={}; pos=0
        for page,b in lines.groupby('page'):
            n=len(b); lookup={x:i for i,x in enumerate(b.line_id)}
            q=v[v.page==page]; mat=np.zeros((n,n))
            codes=zone(q.x.to_numpy()[:,None]-b[end].to_numpy()[None,:],h)
            codes=codes-codes.mean(1,keepdims=True)
            np.add.at(mat,q.line_id.map(lookup).to_numpy(dtype=int),codes*q.res.to_numpy()[:,None])
            val=mat.trace(); total+=val; pos+=int(val>1e-10)
            sheet=b.sheet.iloc[0]; sheets[sheet]=sheets.get(sheet,0)+val
            ix=rng.permuted(np.broadcast_to(np.arange(n),(len(null),n)),axis=1)
            null+=mat[np.arange(n),ix].sum(1)
            pages.append([spec,metric,sheet,page,len(b),len(q),val])
        count=int((null>=total-1.e-9).sum())
        for k,u in sorted(sheets.items()):parts.append([spec,metric,k,u,total-u])
        rates=[]
        for z in [-1,0,1]:
            a=v.loc[v.z==z,metric]
            rates.extend([len(a),a.sum() if metric in ['form','reference','a','b'] else a.median()])
        out.append([spec,metric,len(lines),len(v),v.line_id.nunique(),total,count,(count+1)/20000,pos,sum(x>0 for x in sheets.values()),total-max(sheets.values()),*rates])
    for m in ('reference','height'):run('published_inputs',m)
    for m in ('form','visual','cross'):
        run('new',m)
        for h in [40,80]:run('buffer'+str(h),m,h=h)
        run('high_only',m,high=True)
        run('omit_two',m,omit=['f104r','f113r'])
        run('previous',m,move=1);run('next',m,move=-1)
        run('exploratory_line_trend',m,remove_gradient=True)
    for m in ['a','b']:run('individual',m)
    d=pd.DataFrame(out,columns='analysis outcome pool n lines score exceed p positive_sides positive_sheets min_leaveout before stat_before buffer stat_buffer beyond stat_beyond'.split())
    save(d,'tests')
    save(pd.DataFrame(parts,columns='analysis outcome sheet contribution remaining'.split()),'sheets')
    save(pd.DataFrame(pages,columns='analysis outcome sheet page pool n contribution'.split()),'sides')
    print(d.round(5).to_string(index=False))
def pairs(s):
    rows=[]
    for m in ('visual','cross'):
        ok=s[s[m].notna()&s.checked_zone.isin([-1,1])]
        for (sheet,page,loc,c),q in ok.groupby(['sheet','page','loc','class']):
            a=q[q.checked_zone==-1][m]; b=q[q.checked_zone==1][m]
            if len(a) and len(b):
                rows.append([m,sheet,page,loc,c,len(a),len(b),a.median(),b.median(),b.median()/a.median()])
    pr=pd.DataFrame(rows,columns='measure sheet page loc type n_before n_beyond before beyond ratio'.split())
    save(pr,'pairs')
    for (m,c),x in pr.groupby(['measure','type']):
        print(m,c,len(x),sum(x.ratio>1),sum(x.ratio==1),x.ratio.median(),x['before'].median(),x['beyond'].median())
    print(pr.groupby('measure')['loc'].nunique())
def qc(s,l):
    z=l.end_read-l.end
    print('endpoint agreement',z.abs().describe(),(z.abs()<=15).sum(),(z.abs()<=30).sum(),l.confidence.value_counts())
    print(l.loc[z.abs()>40,['loc','line_id','end','end_read','confidence']])
    print(pd.crosstab(s.side,s.checked_zone,dropna=False))
    print(pd.crosstab(s.glyph,s.read_a))
    print(pd.crosstab(s.read_b,s.read_a))
    print('coverage',s[['a','b','form','visual','cross']].count())
    print('form against source',pd.crosstab(s.reference,s.form))
    print('visual vs box abs diff', (s.visual-s.height).abs().describe())
    print('visual valid by form/zone',s.groupby(['form','checked_zone']).visual.agg(['size','count','median']))
    print('bridge valid by glyph',s.groupby('class').cross.agg(['size','count','median']))
    print('bridge valid by zone',s[s['class'].isin(['k','t'])].groupby('checked_zone').cross.agg(['size','count','median']))
    save(s[['id','word_id','line_id','checked_zone','form','class','visual','cross']],'joined')
    save(l[['line_id','loc','end_read','confidence']],'lines_read')
if __name__=='__main__':
    s,l=snapshot()
    qc(s,l);pairs(s);calculate(s,l)
