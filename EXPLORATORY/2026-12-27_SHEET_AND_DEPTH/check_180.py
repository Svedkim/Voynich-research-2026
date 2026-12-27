"""Arithmetic audit, no manuscript data. Usage: python check_180.py RESULTAT.json APRES_COUP.json eligibility.csv
Use the first two files at github.com/alxbouchard/voynich-research/tree/83173893bcddf8009c0e8e5cc836d74cf5a86d3b/research/2026-12-26-feuille-ou-cahier/
and eligibility.csv at github.com/Svedkim/Voynich-Research/tree/1b6b45c355b4c858f756dad60252821d30cbdceb/EXPLORATORY/2026-12-26_SHEET_COMPOSITION/
"""
import csv,json,math,sys
from pathlib import Path
from statistics import mean
main,post,local=map(Path,sys.argv[1:])
r,p=(json.loads(f.read_text(encoding="utf-8")) for f in [main,post])
ours={a["sheet"].replace("-","") for a in csv.DictReader(local.read_text(encoding="utf-8").splitlines()) if a["decision"]=="used"}
eps=.00005 # four decimal places
def ratio(x,y,z):
    assert (x-eps)/(y+eps) <= z+eps and (x+eps)/(y-eps) >= z-eps
names=['ZL','IT']
sets=[]
for t in names:
    for key,d in r[t].items():
        m,v,f=[d[k][0] for k in ('autre moitié','voisins','autre face')]
        R,lo,hi=d['rapport']
        P,w=d['pli']
        ratio(m,v,R)
        assert abs((m-1)-.5*(f-1)-P) <= 2.5*eps+1e-12
        if d['part qui passe le pli'] is not None:
            ratio(m-1,f-1,d['part qui passe le pli'][0])
        print(t,key,'R',R,'P',P)
    for a in p[t]['comprendre'].values():
        ratio(a['première'][0],a['seconde'][0],a['rapport'][0])
    omit=next(v for k,v in p[t]['casser'].items() if k.startswith('sans une feuille'))
    sets.append({k.split()[-1] for k in omit})
    n=len(omit)
    assert n==len(sets[-1])==24
    z=[math.log(x[0]) for x in omit.values()]
    w=2.069*math.sqrt((n-1)/n*sum((a-mean(z))**2 for a in z)) # Student t, 23 df
    R,lo,hi=r[t]['tous les scribes']['rapport']
    approx=(R*math.exp(-w),R*math.exp(w))
    print(t,'reconstructed 95% interval',tuple(round(v,6) for v in approx),'reported',(lo,hi))
    assert max(abs(u-v) for u,v in zip(approx,(lo,hi)))<.001
for key,decision in r['réponses'].items():
    both=[r[t][key] for t in names]
    win=all(d['rapport'][1]>1 for d in both)
    folded=all(d['pli'][0]>d['pli'][1] for d in both)
    lose=all(d['rapport'][2]<1 for d in both)
    answer='feuille par feuille' if win and folded else "la feuille l'emporte" if win else 'cahier assemblé' if lose else 'indécis'
    assert answer==decision
    print(key,answer)
theirs=sets[0]
assert theirs==sets[1]
for label,s in [('shared targets',theirs&ours),('Study 180 only',theirs-ours),('ours only',ours-theirs)]:
    print(label,len(s),' '.join(sorted(s)))
