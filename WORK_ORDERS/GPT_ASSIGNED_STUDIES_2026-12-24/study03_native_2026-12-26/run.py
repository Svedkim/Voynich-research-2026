"""Physical feasibility only. No glyph, gap, paragraph, spelling or screen operations."""
import sys,os,json,hashlib,platform,collections
from pathlib import Path
from isolate import worker
from runtime import sha,digest
from height import assign
from roster import put
P=Path('pack')
A=Path('admin')
V=Path('vault')
R=Path('sealed')
I=Path('image')
def seal(p,data):
    assert not p.exists()
    put(p,data); p.chmod(0o400)
    return sha(p)
def turns(slots):
    # Longest possible fragments: ignore paragraph breaks, prior exposures and sampling.
    upper=n=0
    for slot in slots+[None]:
        if slot and slot[-1]:
            n+=1
        else:
            upper+=0 if n<4 else (2 if n==4 else n-1)
            n=0
    return upper
def acquire(phase,group):
    mount=V/phase
    mount.mkdir(mode=0o700)
    for x in group:
        f=V/x['sha']
        assert f.stat().st_size==x['bytes'] and sha(f)==x['sha']
        assert f.open('rb').read(4) in [b'II*\0',b'MM\0*',b'II+\0',b'MM\0+']
        os.link(f,mount/x['uid'])
    mount.chmod(0o500)
    seals=[]
    for run in ('one','two'):
        target=R/(phase+'_'+run)
        with (R/'access.jsonl').open('a') as log:
            log.write(json.dumps([phase,run,len(group),sha(P/'locate.py')])+'\n')
        worker(I,P/'locate.py',{'images':mount},target)
        assert len(list(target.glob('*.json')))==len(group)
        seals.append(seal(R/(target.name+'.json'),{p.name:sha(p) for p in sorted(target.iterdir())}))
    assert seals[0]==seals[1]
    return seals
def readrow(x):
    data=json.loads((R/(x['phase']+'_one')/(x['uid']+'.json')).read_text())
    state,n,assigned=assign(data['frame'],x['lines'])
    return dict(state=state,columns=data['ncol'],pairs=n,true_list_length=len(x['lines']),
                at_most=turns(assigned),usable=sum(int(s[-1]) for s in assigned),tags=data['tags'],
                single_band_both=bool(data.get('bounds') and all(len(t)==1 for t in data['bounds'])),
                full_height=bool(data.get('bounds') and all(len(t)==1 and t[0][1]==0 and
                 t[0][3]==(data['tags'][1] if data['tags'][7]<5 else data['tags'][0]) for t in data['bounds'])))
def summarize(items):
    cnt=collections.Counter(x['state'] for x in items)
    scans=[x for x in items if 'tags' in x]
    k=cnt['equal']
    c=sum(x['columns'] or 0 for x in scans)
    return dict(logical=len(items),sides=len(set(x['side'] for x in items)),
                scanned=len(scans),kept=k,logical_withheld=len(items)-k,
                sides_withheld=len(set(x['side'] for x in items))-k,
                resolved_columns=c,columns_kept=k,columns_withheld=c-k,
                unresolved_scanned_sides=sum(x['columns'] is None for x in scans),
                dispositions=dict(cnt),list_lines=sum(x['true_list_length'] for x in scans),
                single_band_both=sum(x['single_band_both'] for x in scans),
                full_height_both=sum(x['full_height'] for x in scans),
                usable_lines=sum(x['usable'] for x in scans),turn_ceiling=sum(x['at_most'] for x in scans))
def main():
    assert __debug__ and sys.dont_write_bytecode
    assert sha(P/'INPUT.json')==sys.argv[1]
    lock=json.loads((P/'INPUT.json').read_bytes())
    assert sha(Path('/usr/bin/bwrap'))==lock['bwrap'] and digest(I)==lock['image']
    for root,key in [(P,'code'),(A,'inputs')]:
        for name,h in lock[key].items():assert sha(root/name)==h
    rows=json.loads((A/'private.json').read_bytes())
    R.mkdir(mode=0o700)
    proof={}
    for phase in ['calibration','evaluation']:
        proof[phase]=acquire(phase,[x for x in rows if x['phase']==phase and 'uid' in x])
    # No transcription count is consulted by either detector pass.
    for x in rows:
        if 'omit' in x:x['state']=x['omit']
        else:x.update(readrow(x))
    private=seal(R/'ledger.json',rows)
    def subset(key,value):return summarize([x for x in rows if x[key]==value])
    sheets=sorted(set(x['sheet'] for x in rows))
    b=['E-1','E-2','M-2','M-4']
    upper={s:subset('sheet',s)['turn_ceiling'] for s in sheets if any(x['sheet']==s and x['phase']=='evaluation' for x in rows)}
    classes={'A':sum(n for s,n in upper.items() if s not in b),'B':sum(upper[s] for s in b)}
    blocked=any(n<40 for n in classes.values()) or any(upper[s]<4 for s in b) or sum(n>=4 for n in upper.values())<10
    out={'all':summarize(rows),'phases':{s:subset('phase',s) for s in proof},
         'B':{s:subset('sheet',s) for s in b},'evaluation_turn_ceiling':classes,
         'sheets_with_four_possible':sum(n>=4 for n in upper.values()),
         'floor_impossible':blocked,'sha256':{'lock':sys.argv[1],'private_ledger':private,
         'phase_replays':proof,'log':sha(R/'access.jsonl')},
         'compression':dict(collections.Counter(x['tags'][8] for x in rows if 'tags' in x))}
    seal(R/'coverage.json',out)
    print(json.dumps(out,sort_keys=True))
if __name__=='__main__':main()
