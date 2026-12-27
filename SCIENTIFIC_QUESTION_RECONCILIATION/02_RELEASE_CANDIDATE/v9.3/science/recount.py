"""Second reading of published tables only. See Reassessment.md. No primary study code is imported."""
from pathlib import Path
from collections import Counter,defaultdict
from statistics import median,mean
from hashlib import sha256
import csv,io,sys,zipfile,math,json
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
inventories={}
def fetch(p):
    f=root/p
    if p.startswith('IPR/') and not f.is_file():f=root/'IPR-1'/p[4:]
    if f.is_file():return f.read_bytes()
    if p.startswith('Quire_M/'):
        with zipfile.ZipFile(root/'qm16/Voynich_Quire_M_Evidence.zip') as z:return z.read(p)
    raise FileNotFoundError(f)
def load(p):return list(csv.DictReader(io.StringIO(fetch(p).decode('utf-8-sig'))))
studies='quire-m 12 13 14 15 16 f108 missing-fourth local-placement m1-f108'.split()
for row in load('IPR/history/PROVENANCE.csv'):
    p=row['member']
    if row['study'] in studies and p.endswith(('.csv','.tsv')):
        inventories[p]=row['sha256']
for row in fetch('IPR/MANIFEST.sha256').decode().splitlines():
    h,p=row.split(None,1)
    if p.endswith(('.csv','.tsv')):inventories['IPR/'+p]=h
for p,h in inventories.items():assert sha256(fetch(p)).hexdigest()==h,p
res={'distinct inventory paths checked':len(inventories)}
def rows(file,**kw):
    return [r for r in load(file+'.csv') if all(r[k]==str(v)for k,v in kw.items())]
def count(rr,k):return sum(int(r[k]) for r in rr)
def unit(rr,k):return len({r[k] for r in rr})
def check(key,got,expected):
    assert got==expected,(key,got,expected)
    res[key]=got
x=rows('Quire_M/main/assignments',mode='primary',drop=0,reference='opposite')
a=next(r for r in x if r['actual']=='1')
y=rows('Quire_M/controls/coverage',panel='combined050')
check('QM assignments, disjoint, >= actual, combinations with 2+ controls, sheets passing',
      [len(x),int(a['disjoint']),sum(float(r['score'])>=float(a['score']) for r in x),sum(int(r[k])>=2 for r in y for k in ('OO','OE','EO','EE')),count(y,'full')],[120,28,11,2,0])
pair=lambda r:tuple(sorted([r['line1'],r['line2']]))
x=[r for r in rows('Study12/outputs/long')if int(r['width'])>=30 and r['pair_rank']=='1']
u={pair(r) for r in rows('Study12/outputs/whole')if int(r['width'])>=30}
old=[r for r in x if r['prior_line_links']=='0']
forced=[r for r in old if pair(r)not in u]
check('12 long, no whole match, no prior, no prior or whole match, all readings cross-face',
      [len(x),sum(pair(r)not in u for r in x),len(old),len(forced),sum(r['both_unique_all']==r['cross_page']=='1' for r in forced)],[92,71,44,36,14])
medians=[median(int(r['distinct_lines'])for r in rows('Study12/control/'+f,rule='qualifying',minimum=30)if r['draw']!='observed')for f in ('draws','euler_draws')]
check('12 median shuffled and adjacent-pair controls',medians,[9,87.5])
w=rows('Study13/analysis/comparison')
check('13 interior ends, shorter centrally, shorter always',[len(w),sum(int(r['clip'])<int(r['reference']) for r in w),sum(int(r['shorter'])==27 for r in w)],[40,39,38])
s=rows('Study13/analysis/local_olchedy')
for key in [k for k in s[0]if k.startswith('t')]:
    assert min(int(r[key])for r in s if r['main_division']=='1')>max(int(r[key])for r in s if r['main_division']=='0')
check('13 olchedy occurrences, recorded divisions',[len(s),count(s,'main_division')],[12,5])
w=rows('Study14/exact/trim_different_or_long',category='shift1',strict_all_readings=1)
q=rows('Study14/control_edited/main_pairs')
check('14 strict shift pairs, strings, edited comparison n, observed adjacent, flat and contextual sums',
      [len(w),unit(w,'text'),len(q),count(q,'d1')]+[round(sum(float(r[k])for r in q),1)for k in ('any_flat_d1','any_ctx8_d1')],[19,15,283,216,34.0,215.5])
s=rows('Study15/analysis/pairs')
for k,expected in zip('SXE',([5,5,3],[19,17,11],[12,12,9])):
    x1=[r for r in s if r['id'].startswith(k)]
    check('15 '+k+' series n, positive standard, all 27',[len(x1),sum(r['standard']=='+' for r in x1),sum(r['positive27']=='27' for r in x1)],expected)
for mode,expected in [('primary',[45,8,1]),('strict',[45,2,11])]:
    z=rows('Study16/sheets/by_pair',mask='lines',mode=mode)
    m=next(r for r in z if r['a']=='75'and r['b']=='84')
    check('16 both lines removed, '+mode+' alternatives including M-1, disjoint matches, rank',[len(z),int(m['disjoint']),1+sum(float(r['rate'])>float(m['rate'])for r in z)],expected)
f=[r for r in x if any(v.startswith('f108')for v in pair(r))]
check('f108 incident at 30, cross-leaf, recorded maximum disjoint',[len(f),sum(sum(v.startswith('f108') for v in pair(r))==1 for r in f),int(rows('F108/census/summary',version='main',scope='within',measure='char30',side='all')[0]['maximum'])],[39,29,13])
a,b=[rows('Combo/direct/pairs',version='main',scope='within',pair=v)for v in ['qokeedy chedy','chedy qokeedy']]
check('Fourth opportunities, distinct faces, intersection',[len(a),len(b),unit(a,'page'),unit(b,'page'),len({r['page']for r in a}&{r['page']for r in b})],[7,10,7,9,0])
z=rows('Combo/pairs/squares',version='main')
check('Fourth two, three, four corners per adjacent set',[sum(len(r['present'])==k for r in z)for k in (2,3,4)],[129,131,47])
x=rows('Place/predict/predictions',reading='main',letter='d')
def loss(r,k):return -math.log(float(r[k]) if r['y']=='1' else 1-float(r[k]))
d=defaultdict(list)
for r in x:d[r['sheet']].append(loss(r,'p_B')-loss(r,'p_PN'))
check('Placement ending predictions, sheets, positive, pooled gain in nats',[len(x),len(d),sum(mean(v)>0 for v in d.values()),round(mean(a for v in d.values() for a in v),8)],[2948,16,8,0.00027345])
w=rows('Place/inventory/events',reading='main')
y=[r for r in w if r['same_inventory']=='1'and all(r[k][0] in '+-' for k in ('edit1','edit2'))]
check('Placement two edits, same inventory indels, whole swaps, same face',[len(w),len(y),count(y,'whole_swap'),sum(r['at1'].split('.')[0]==r['at2'].split('.')[0]for r in y)],[2519,66,19,5])
k=[sum(int(r['any_cover'])>0 for r in rows('Bridge/cover/draws',model=m)) for m in ['face','edge','pairs_fixed','pairs_variable']]
check('Bridge four-line occurrences anywhere, 999 per model',k,[0,4,454,131])
w=rows('Bridge/recovery/facewide',clean=1)
check('Bridge clean, any output, correct in list, single output, single correct',[len(w),sum(int(r['n'])>0 for r in w),count(w,'contains'),sum(r['n']=='1' for r in w),sum(r['n']==r['contains']=='1' for r in w)],[11008,3922,1,731,0])
z=rows('IPR/results/directions')
b=defaultdict(list)
for r in z:b[r['block']].append(int(float(r['ABCDE'])<=100)-int(float(r['Z'])<=100))
check('IPR directed targets, probes, blocks, A-E and Z at 100, block mean difference',[len(z),unit(z,'q'),len(b),*[sum(float(r[k])<=100 for r in z)for k in ('ABCDE','Z')],mean(mean(v) for v in b.values())],[76,74,32,1,4,-0.046875])
s=rows('IPR/network/oriented',cohort='primary')
check('IPR graph pairs, nonzero pairs, top five path and degree rates',[unit(s,'id'),unit([r for r in s if int(r['score'])>0],'id'),*[round(mean(float(r[k]) for r in s),5)for k in ('score_top5','degree_top5')]],[16,1,0.11808,0.1136])
print(json.dumps(res,indent=2))
