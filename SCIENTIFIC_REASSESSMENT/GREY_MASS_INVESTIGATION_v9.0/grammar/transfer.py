"""Test anonymous cross-side transfer. Run python transfer.py STEP4A.jsonl REFERENCES_DIR [OUTPUT_DIR]."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
from collections import defaultdict,Counter
import csv,json,sys,hashlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from itertools import combinations

REPS,PERMS=5,99
def loadrows(src,short):
    rows=list(map(json.loads,src.read_text().splitlines()))
    if short:
        pages=list(dict.fromkeys(z['page_id'] for z in rows))[1::3]
        ok=[]; length=0
        for z in rows:
            if z['page_id'] in pages:
                if length+z['token_count']>10000: break
                length+=z['token_count']; ok.append(z)
        rows=ok
    return rows

def triples(rows,words):
    out=[]; offset=0; ids={}
    for i,z in enumerate(rows):
        n=z['token_count']
        seq=z['tokens'] if words is None else words[offset:offset+n]
        assert len(seq)==n
        offset+=n
        seq=[ids.setdefault(w,len(ids)) for w in seq]
        cuts={0,n}|{b['token_index_after_boundary'] for b in z['drawing_boundaries']}
        for j in range(1,n-1):
            if j not in cuts and j+1 not in cuts:
                out.append((z['physical_bifolio'],z['page_id'],i,(j==1,j==n-2),seq[j],seq[j-1],seq[j+1],j))
    return out

def freqbin(x):return int(x).bit_length()-1
def matrix(data,centers,d,index):
    M=np.zeros((len(centers),len(index)))
    for it in data:
        i=centers.get(it[4]); j=index.get(it[d])
        if i is not None and j is not None: M[i,j]+=1
    return M
def norm(M):
    return np.sqrt(M/np.maximum(1,M.sum(1,keepdims=True)))
def idx(seq): return {v:i for i,v in enumerate(seq)}

def evaluate(tris):
    # Each partition is common to all corpora with this stencil.
    sheets=sorted({x[0] for x in tris})
    # total pairs, supported, decisive, win credit per permutation
    sums=defaultdict(lambda:np.zeros(PERMS+4))
    types=defaultdict(set); pages=defaultdict(set); unique=defaultdict(set)
    for rep in range(REPS):
        rng=np.random.default_rng(7753+rep)
        # Shuffle within size batches. Distribute the longest sheets across folds.
        sizes=Counter(t[0] for t in tris)
        order=sorted(sheets,key=lambda s:(-sizes[s],s))
        assign={}
        for i in range(0,len(order),5):
            assign.update(zip(order[i:i+5],rng.permutation(5)))
        side=rng.integers(2,size=max(t[4] for t in tris)+1)
        for fold in range(5):
            test=[t for t in tris if assign[t[0]]==fold]
            source=[t for t in tris if (assign[t[0]]-fold)%5 in (1,2)]
            train=[t for t in tris if (assign[t[0]]-fold)%5 in (3,4)]
            sc=Counter(t[4] for t in source); tc=Counter(t[4] for t in train)
            for h in range(2):
                queries=idx(k for k,v in sc.items() if v>=4 and side[k]==h)
                anchors=idx(k for k,v in tc.items() if v>=4 and side[k]!=h)
                bykey=defaultdict(list)
                for t in test:
                    if t[4] in queries: bykey[(t[0],t[1],t[3],freqbin(sc[t[4]]))].append(t)
                pairs=[(a,b) for vs in bykey.values() for a,b in combinations(vs,2) if a[2]!=b[2] and a[4]!=b[4]]
                if not pairs: continue
                assert queries.keys().isdisjoint(anchors)
                sheet_ids=np.array([a[0] for a,b in pairs])
                groups={s:np.where(sheet_ids==s)[0] for s in set(sheet_ids)}
                qx,qy=np.array([(queries[a[4]],queries[b[4]]) for a,b in pairs]).T
                for a,b in pairs:
                    types[a[0]].update([a[4],b[4]]); pages[a[0]].add(a[1])
                    unique[a[0]].add((a[2],a[7],b[2],b[7]))
                bins=defaultdict(list)
                for k,i in anchors.items(): bins[freqbin(tc[k])].append(i)
                perm=np.tile(np.arange(len(anchors)),(PERMS+1,1))
                prng=np.random.default_rng([32,rep,fold,h])
                for p in perm[1:]:
                    for v in bins.values(): p[v]=prng.permutation(v)
                sims={}; targets={}
                for d in [5,6]:
                    counts=Counter(t[d] for t in train if t[4] in anchors)
                    top=idx(k for k,c in counts.most_common(128))
                    Q=norm(matrix(source,queries,d,top))
                    A=norm(matrix(train,anchors,d,top))
                    sims[d]=(Q@A.T, Q.sum(1)>0)
                    target=idx(k for k,v in counts.items() if v>=3)
                    # Reserve a zero column for unsupported targets.
                    target[-1]=len(target)
                    M=matrix(train,anchors,d,target)
                    T=M/np.maximum(1,M.sum(0,keepdims=True))
                    u,v=np.array([(target.get(a[d],target[-1]),target.get(b[d],target[-1])) for a,b in pairs]).T
                    targets[d]=(T,u,v,(u!=target[-1]) & (v!=target[-1]))
                for src,tgt,key in [(5,6,'LR'),(6,5,'RL'),(5,5,'LL'),(6,6,'RR')]:
                    sim,valid=sims[src]; T,u,v,ok=targets[tgt]
                    support=ok & valid[qx] & valid[qy]
                    wins=np.empty((len(perm),len(pairs)))
                    for i,p in enumerate(perm):
                        score=sim[:,p]@T
                        gap=(score[qx,u]-score[qy,u])-(score[qx,v]-score[qy,v])
                        wins[i]=0.5+0.5*((gap>1e-12)*1.-(gap< -1e-12)*1.)*support
                    for sh,ix in groups.items():
                        sums[sh,key]+=np.r_[len(ix),support[ix].sum(),(wins[0,ix]!=.5).sum(),wins[:,ix].sum(1)]
    blocks=sorted(types)
    assert blocks
    report=[]; sheetrows=[]
    for name,dirs in [('cross',['LR','RL']),('LR',['LR']),('RL',['RL']),('same',['LL','RR']),('LL',['LL']),('RR',['RR'])]:
        D=np.vstack([sum(sums[s,d] for d in dirs) for s in blocks])
        rates=D[:,3:]/D[:,:1]; acc=rates.mean(0)
        boot=np.random.default_rng(763).integers(len(blocks),size=(4999,len(blocks)))
        low,hi=np.quantile(rates[boot,0].mean(1),[.025,.975])
        r=D.sum(0)
        report.append(dict(task=name,sheets=len(blocks),pages=sum(map(len,pages.values())),centres=len(set.union(*types.values())),
            unique_pairs=sum(map(len,unique.values())),pair_trials=int(r[0]),supported=int(r[1]),decisive=int(r[2]),
            accuracy=acc[0],lo=low,hi=hi,scramble_mean=acc[1:].mean(),scramble_lo=np.quantile(acc[1:],.025),scramble_hi=np.quantile(acc[1:],.975),
            pooled=r[3]/r[0],supported_accuracy=.5+(r[3]-.5*r[0])/max(1,r[1]),decisive_accuracy=.5+(r[3]-.5*r[0])/max(1,r[2])))
        for sh,line,rate in zip(blocks,D,rates):
            sheetrows.append(dict(task=name,sheet=sh,pair_trials=int(line[0]),supported=int(line[1]),decisive=int(line[2]),accuracy=rate[0],scramble_mean=rate[1:].mean()))
    return report,sheetrows

def save(path,rows):
    with path.open('w',newline='') as file:
        w=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows: w.writerow({k:(f'{v:.7f}' if isinstance(v,float) else v) for k,v in row.items()})

def one(study):
    vm,path,short=study
    rows=loadrows(vm,short); n=sum(t['token_count'] for t in rows)
    words=None if path==vm else path.read_text(encoding='utf-8-sig').split()
    if words is not None and len(words)<n: return [],[]
    tripleset=triples(rows,words)
    base=dict(text='Voynich' if path==vm else path.stem,words=n,triples=len(tripleset),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    out,more=evaluate(tripleset)
    print(base['text'],n,[(x['task'],float(round(x['accuracy'],4)),float(round(x['scramble_mean'],4))) for x in out],out[0]['unique_pairs'],out[0]['centres'],flush=True)
    return [{**base,**x} for x in out],[{**base,**x} for x in more]

def main():
    vm=Path(sys.argv[1]); root=Path(sys.argv[2]); dest=Path(sys.argv[3]) if len(sys.argv)>3 else Path(__file__).parent
    dest.mkdir(exist_ok=True)
    totals=[]; details=[]
    with ProcessPoolExecutor(max_workers=4) as pool:
        for summary,individual in pool.map(one,[(vm,path,short) for short in (False,True) for path in [vm]+sorted(root.glob("*.txt"))]):
            totals.extend(summary); details.extend(individual)
            save(dest/'Transfer.csv',totals); save(dest/'TransferBySheet.csv',details)
if __name__=='__main__': main()
