"""Known-answer tests only. Reads metadata CSVs, never the transcriptions or token tables.
Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. See DESIGN.md.
"""
import csv, json, math, argparse
from pathlib import Path
from statistics import NormalDist
import numpy as np
from scipy.stats import t

K, N, BATCH, DELTA = 182, 20000, 400, 0.005
POOLS = ['primary','six_unrestricted_length','agreed_length','both_long',
         'illustrative','all_candidates']
METHODS = ['training','boundary_only','role_only','sustained','diffuse','heterogeneous']
SEED = 202612140

def read(path):
    with path.open(encoding='utf8') as f:
        return list(csv.DictReader(f))

def indices(cases):
    def pick(fn):return [i for i,r in enumerate(cases) if fn(r)]
    def compat(r):return r['full_agreement']==r['usable_lengths']=='1'
    use=[pick(lambda r:r['primary']=='1'),pick(lambda r:r['symmetric_roles']=='1'),
         pick(compat),pick(lambda r:compat(r) and min(int(r[k]) for k in ['old','new'])>6),
         pick(lambda r:r['raw_illustration']=='1'),list(range(len(cases)))]
    return dict(zip(POOLS,use))

def rows(cases,meta):
    # Preserve paragraph identities, reused lines, and sheets across all nested panels.
    lines={}
    for c in cases:
        r=meta[c['id']]
        for l,j in zip('ABCD',[0,3,6,9]):
            n=int(c['old' if j<4 else 'new'])
            i=int(c[l+'_row'])
            role='second' if i==2 else 'penult' if i==n-1 else 'middle'
            index=int(r['old_index'])+int(j>4)
            key=c[l]
            assert key==r['L'+str(j)] and 2<=i<=n-1
            info=(int(c[l+'_usable']),role,index%2,c['bifolio'])
            if key in lines:assert lines[key]==info
            lines[key]=info
    assert not {r[k] for r in meta.values() if int(r['stage'])>=4 for k in ['L4','L5']}.intersection(lines)
    return lines

def simulate(rows,mode,rng,scales):
    # All codes are invented. Each line has its own private code, never matching
    # a different line. Matches within a single line are never scored.
    size=10 if mode=='diffuse' else 2
    data={}
    for ix,(key,(m,role,par,sheet)) in enumerate(rows.items()):
        h=(BATCH,m)
        r=rng.random(h)
        x=rng.integers(K,size=h,dtype=np.int32)
        private=1000+ix
        x[r>=.8]=private
        if mode not in ('training','boundary_only'):
            branch=rng.integers(size,size=h,dtype=np.int32)+K
            if mode=='role_only':
                # V on penultimate rows, W on second rows, both in the middle.
                if role!='second':
                    msk=(r>=.8)&(r<.9)
                    x[msk]=branch[msk]
                if role!='penult':
                    msk=r>=.9
                    x[msk]=branch[msk]+size
            else:
                p=.1 if mode!='heterogeneous' else .1*scales[sheet]
                msk=(r>=.8)&(r<(.8+p))
                x[msk]=branch[msk]+size*par
        data[key]=x
    return data

def rate(x,y):
    return (x[:,:,None]==y[:,None,:]).sum(axis=(1,2))/(x.shape[1]*y.shape[1])

def score(ten):
    a,b,c,d=[ten[k] for k in (0,3,6,9)]
    return (rate(a,b)+rate(c,d))/2-rate(b,c)

def generate(cases,meta,mode,seed):
    rng=np.random.Generator(np.random.PCG64(seed))
    lines=rows(cases,meta)
    sheets=sorted({c['bifolio'] for c in cases})
    result=np.empty((N,len(cases)))
    for start in range(0,N,BATCH):
        scales={}
        if mode=='heterogeneous':
            scales={s:np.sqrt(rng.choice([.5,1.5],size=(BATCH,1))) for s in sheets}
        fake=simulate(lines,mode,rng,scales)
        for k,c in enumerate(cases):
            row=meta[c['id']]
            ten=[fake.get(row['L'+str(j)]) for j in range(10)]
            if mode=='boundary_only':
                # Counterfactually change every omitted boundary position,
                # keeping the selected rows identical.
                ten[4]=ten[5]=np.full((BATCH,8),-1)
                before=score(ten)
                ten[4]=np.full((BATCH,8),-2)
                ten[5]=np.full((BATCH,8),-3)
                after=score(ten)
                assert np.array_equal(before,after)
                value=after
            else:
                value=score(ten)
            result[start:start+BATCH,k]=value
    return result

def grouped(z,group):
    return np.column_stack([z[:,group[s]].mean(axis=1) for s in sorted(group)])

def wilson(prob):
    # One-sided 95% Wilson bounds, used individually.
    z=NormalDist().inv_cdf(.95)
    den=1+z*z/N
    half=z*math.sqrt(prob*(1-prob)/N+z*z/(4*N*N))
    return ((prob+z*z/(2*N)-half)/den,(prob+z*z/(2*N)+half)/den)

def collapse(r):return {k:round(float(v),10) if isinstance(v,(float,np.floating)) else v for k,v in r.items()}

def upper_bound(eligible):
    # Independent rows under the two planted challenges. At least one hit in
    # AB or CD is necessary even for a positive point estimate.
    pairs=[]
    keys=[]
    for r in eligible:
        for a,b in ['AB','CD']:
            pairs.append(sorted([int(r[i+'_usable']) for i in [a,b]]))
            keys.extend([r[a],r[b]])
    assert len(keys)==len(set(keys))
    return {str(d):1-math.prod((1-n*(.64/K+d))**m for n,m in pairs) for d in [.005,.001]}

def study(root):
    meta={x['id']:x for x in read(root/'roster.csv')}
    cases=read(root/'comparisons.csv')
    ix=indices(cases)
    eligible=read(root/'eligible.csv')
    assert eligible==[cases[i] for i in ix['primary']]
    assert len(cases)==44 and len(eligible)==2 and N%BATCH==0
    known={'boundary_only':0.,'sustained':DELTA,'diffuse':.001,'heterogeneous':DELTA}
    cutoff={}
    trials=[]
    for idx,mode in enumerate(METHODS):
        all_d=generate(cases,meta,mode,SEED+idx)
        for pool,ids in ix.items():
            group={}
            for j in ids:group.setdefault(cases[j]['bifolio'],[]).append(j)
            s=len(group)
            effects=grouped(all_d,group)
            mean=effects.mean(axis=1)
            if mode=='training':
                cutoff[pool]=np.sort(mean.round(14))[math.ceil(.95*N)-1]
                continue
            sd=effects.std(axis=1,ddof=1)
            critical=t.ppf(.975,s-1)
            half=critical*sd/math.sqrt(s)
            informative=np.ptp(effects,axis=1)>1e-14
            detect=informative & (mean-half>1e-14)
            exclude=informative & (mean+half<DELTA-1e-14)
            # Each long side contributes half of the two-form role-only contrast.
            fraction=np.array([((int(c['old'])>6)+(int(c['new'])>6))/2 for c in cases])
            expected=known[mode] if mode in known else DELTA*grouped(fraction[None,:],group).mean()
            ref=mean.round(14)>cutoff[pool]
            dl,du=wilson(detect.mean())
            el,eu=wilson(exclude.mean())
            row=dict(pool=pool,scenario=mode,seed=SEED+idx,breaks=len(ids),sheets=s,replicates=N,
                     expected_mean=expected,observed_sim_mean=mean.mean(),sd=mean.std(ddof=1),
                     zero_dispersion_rate=(~informative).mean(),
                     positive_point_rate=(mean>1e-14).mean(),
                     lower_above_zero_rate=detect.mean(),detection_L95=dl,detection_U95=du,
                     upper_below_delta_rate=exclude.mean(),exclusion_L95=el,exclusion_U95=eu,
                     reference_cut=cutoff[pool],above_reference_rate=ref.mean())
            trials.append(collapse(row))
            assert abs(mean.mean()-expected)<6*mean.std(ddof=1)/math.sqrt(N)
    with (root/'calibration.csv').open('w',encoding='utf8',newline='') as fp:
        w=csv.DictWriter(fp,list(trials[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(trials)
    primary={x['scenario']:x for x in trials if x['pool']=='primary'}
    conditions={
      'sustained_detection':primary['sustained']['detection_L95']>=.80,
      'boundary_only_exclusion':primary['boundary_only']['exclusion_L95']>=.80,
      'boundary_only_specificity':primary['boundary_only']['detection_U95']<=.05,
      'role_only_specificity':primary['role_only']['detection_U95']<=.05}
    result={'primary_checks':conditions,'adequate':all(conditions.values()),
            'decision':'ELIGIBLE_FOR_SCORING' if all(conditions.values()) else 'STOP_BEFORE_TARGET_SCORING',
            'planted_positive_point_rate_ceiling':upper_bound(eligible),
            'boundary_row_invariance':True,'real_spelling_scores_computed':False}
    (root/'decision.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('table_directory',type=Path)
    study(cli.parse_args().table_directory)

