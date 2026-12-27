"""Run python models.py /path/to/unzipped-approved-v9.0.json output_folder."""
import csv,hashlib,itertools,json,sys
from pathlib import Path
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='8261f56629d07811b8d8e06f9d20e85a786f345226e8d5189356b94c6d2bd979'
a=json.loads(f.read_bytes())
def save(name,headers,data):
    with (Path(sys.argv[2])/name).open('w',newline='') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow(headers.split())
        w.writerows(data)
roster=a['generative_tournament_step4d_v0_9']['signature_family_matrix']
assert len(roster)==88
D={}
for r in roster:
    v=r['normalized_error']
    assert r['status']==('match' if v<=1 else 'partial' if v<=2 else 'fail')
    D.setdefault(r['family'],{})[r['model']]=v
assert len(D)==8 and all(len(s)==11 for s in D.values())
pairs=[]
for k,j in itertools.combinations(D,2):
    best=min((max(D[k][m],D[j][m]),m) for m in D[k])
    keep=[m for m in D[k] if max(D[k][m],D[j][m])<=2]
    pairs.append([k,j,best[0],best[1],len(keep),' '.join(keep)])
save('Pairs.csv','first second smallest_worst_error model number_without_failure models_without_failure',pairs)
a1=a['mgml1_phase1_development_tuning_closeout_v0_1']['development_program']['independent_full_scorer_audit']['record']['summary']
runs=[]
for i in range(12):
    within,across,ratio,fives=[a1[name]['values'][i] for name in ['within_line_repeat_rate','cross_line_repeat_rate','repeat_suppression_ratio','repeated_fivegram_types']]
    assert abs(within/across-ratio)<1e-9
    x,y=within*28066,across*3782
    assert max(abs(x-round(x)),abs(y-round(y)))<1e-8
    runs.append([i+1,round(x),round(y),ratio,x/249,y/6,fives])
save('Repeats.csv','draw within across ratio within_multiple across_multiple repeated_fivegram_types',runs)
