"""Reproduce the feasibility stop. Run from the published directory."""
from measure import *
from collections import defaultdict

def results():
    build()
    src={r['page']:r for r in read('sources.csv')}
    C={r['id']:r for r in read('controls.csv')}
    A,B=readers()
    H=[{v['view']:v for v in read(f)} for f in ['onset_A.csv','onset_B.csv','later.csv']]
    G={v['id']:v for v in read('projection_check.csv')}
    results=[]
    for r in sorted(read('entrances.csv'),key=lambda r:r['id']):
        k=r['id']; key=C[k]['key']; g=G[k]; p=g['panel']
        a,b,l=[d[r['view']] for d in H]
        u,v=A[p],B[p]
        lo=int(r['F']); hi=lo+3*int(r['H'])
        curtain=int(C[k]['curtain'])
        bad=min(u['F'],v['F'])<0
        z=dict(id=k,panel=p,view=r['view'],span=g['span'],key=key,A=a['call'],B=b['call'],
               both_correct=int(key==a['call']==b['call']),frozen_start=lo,frozen_end=hi,
               far_A=curtain+u['F'],far_B=curtain+v['F'],exposed_px=max(0,-min(u['F'],v['F'])),
               registration='invalid' if bad else 'no detected overrun',later_first_run=l['later_first_run'],
               geometry=g['both_geometry'])
        results.append(z)
    write('calibration.csv',results)
    cells=lambda vs:{(v['span'],v['key']) for v in vs}
    joint=[v for v in results if v['geometry']=='1']
    good=[v for v in results if v['both_correct']]
    correct=[sum(v[x]==v['key'] for v in results) for x in 'AB']
    over=sum(v['exposed_px']>0 for v in results)
    numeric=sum(all(v[t+'_'+f+'_error'] and abs(int(v[t+'_'+f+'_error']))<=TOL[f] for t in 'AB' for f in ['N','F','R','H']) for v in G.values())
    assert len(results)==8 and len(cells(results))==4
    print('Controls meeting coordinate tolerances:',numeric,'of 8. Lower H:',sum(int(r[a+'_H_error'])<0 for r in G.values() for a in 'AB'),'/16')
    P={(r['page'],r['y']):r for r in read('prospects.csv')}
    D={r['id']:r for r in read('admission.csv')}
    bands=read('bands.csv'); roster=[]
    for v in bands:
        p=v['page']; r=P.get((p,v['y']),{}); i=r.get('id','')
        d=D.get(i,{}); u=d.get('panel','')
        z=dict(page=p,sheet=src[p]['sheet'],stripe_y=v['y'],id=i,panel=u,
               stage=d.get('status','guide excluded' if r else 'not nominated'),
               reason=d.get('reason',r.get('screen_reason','no stalk approach nominated')),
               geometry_A='',geometry_B='',approach_A='',approach_B='',any_cut='',joint_clear='',joint_good='',outcome='not read')
        if u:
            a,b=A[u],B[u]
            z.update(geometry_A=a['geometry'],geometry_B=b['geometry'],approach_A=a['approach'],approach_B=b['approach'],
                     any_cut=int('cut' in [a['approach'],b['approach']]),joint_clear=int(a['approach']==b['approach']=='clear'),
                     joint_good=int(a['geometry']==b['geometry']=='good'))
        roster.append(z)
    write('opportunities.csv',roster)
    assert sum(bool(v['panel']) for v in roster)==len(D)==28 and sum(bool(v['id']) for v in roster)==len(P)==51
    detailed=[r for r in roster if r['panel']]
    panel_counts=Counter(r['page'] for r in detailed)
    print('Before detailed eligibility, same-side pair ceiling:',sum(n//2 for n in panel_counts.values()))
    print('Dual clear, dual good, any clipping:',[sum(r[f] for r in detailed) for f in ['joint_clear','joint_good','any_cut']])
    print('Classifications:',Counter(r['stage'] for r in roster))
    print('Missing/remote:',sum('absent' in r['reason'] for r in detailed),'rejected outlines:',sum('rejected' in r['reason'] for r in detailed))
    by=[]
    for sheet in sorted(set(r['sheet'] for r in roster)):
        q=[r for r in roster if r['sheet']==sheet]
        sub=[r for r in q if r['panel']]
        by.append(dict(sheet=sheet,sides=len(set(r['page'] for r in q)),stripes=len(q),
                       nominated=sum(bool(r['id']) for r in q),detailed=len(sub),
                       **{k:sum(r['stage']==k for r in sub) for k in ['excluded','cut','uncertain','admitted']}))
    write('sheets.csv',by)
    n=sum(r['admitted'] for r in by)
    assert n==0 # This archive ends at feasibility. No pilot outcome table exists.
    tests=[]
    def add(item,value,criterion,res):tests.append(dict(comparison=item,observed=value,criterion=criterion,disposition=res))
    add('Joint geometry',f'{len(joint)}/8 and {len(cells(joint))}/4 cells','at least 6 and all 4 cells','pass' if len(joint)>=6 and len(cells(joint))==4 else 'fail')
    add('Detection against fixed key',f'{correct[0]}/8 A and {correct[1]}/8 B and {len(cells(good))}/4 cells','at least 7 each and all 4 cells jointly','key only' if min(correct)>=7 and len(cells(good))==4 else 'fail')
    add('Masked control overrun',over,'none','fail' if over else 'none detected')
    add('Pilot admissions',n,'eligible approaches with measured corridors','no denominator')
    add('Disjoint matched pairs','0 across 0 sheets','at least 8 across at least 4 sheets','fail before matching')
    for label in ['Occupied entrances','Unoccupied entrances','Uncertain entrance calls','Discordant pairs','Physical-sheet interval']:
        add(label,'NA','pilot observations required','not evaluated')
    for label in ['Brier gain vs omission','Brier gain vs substituted widths']:
        add(label,'NA','0.01 plus direction and precision criteria','not estimated')
    write('comparisons.csv',tests)
    print('STOP before pilot outcome reading. No estimate.')
if __name__=='__main__':results()
