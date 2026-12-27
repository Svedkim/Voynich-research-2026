"""Exploratory follow-up. Run python interiors.py STEP4A.jsonl [OUTPUT_DIR]."""
import transfer as t
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np

def one(seed):
    # Recalculate every role, pair and sheet score; only the observed accuracy matters.
    t.PERMS=1
    rows=t.loadrows(Path(sys.argv[1]),False)
    rng=np.random.default_rng(39370+seed)
    movable=0
    for z in rows:
        seq=z['tokens']
        cuts=sorted({0,len(seq)}|{b['token_index_after_boundary'] for b in z['drawing_boundaries']})
        for a,b in zip(cuts,cuts[1:]):
            if b-a>=4:
                movable+=b-a-2
                if seed: seq[a+1:b-1]=list(rng.permutation(seq[a+1:b-1]))
    stats,_=t.evaluate(t.triples(rows,None))
    values={r['task']:r['accuracy'] for r in stats}
    return dict(iteration=seed,movable_positions=movable,**values)

if __name__=='__main__':
    dest=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).parent
    rows=[]
    with ProcessPoolExecutor(max_workers=4) as pool:
        for result in pool.map(one,range(40)):
            rows.append(result)
            print(result['iteration'],result['cross'],flush=True)
            t.save(dest/'Interiors.csv',rows)
