"""python -B index.py [path to consolidation CLAIMS.csv] from this directory."""
import csv,sys,hashlib
from collections import Counter
from pathlib import Path
def read(p):
    with open(p,newline='') as f:return list(csv.DictReader(f))
base=Path(sys.argv[1] if len(sys.argv)>1 else '../CONSOLIDATION_THROUGH_09/CLAIMS.csv')
old=read(base)
assert len(old)==len(set(r['id'] for r in old))==56
review={
'S02': ('Answered','All three f6 and all 13 f3 runs continue past 240 px. Immediate interruption alone fails.','ZL three-following 7/72 vs 0/48 depends in part on a disputed division on f6v.5.','Separate anticipatory spacing from page habit with comparable lengths and independently fixed obstacles.'),
'T07': ('Answered','Both readers recover 13/16 and 14/16 before 7 and 8 respectively on T6.','Five shared misses or disagreements are all cc read as C by at least one reader.','Transfer needs another sheet and a fixed guide. The test does not identify historical sign units.'),
'T09': ('Answered','Overlap beats ordinary neighbours 7 to 3 in 64 known masks. A comparison pooling triple frequencies gets 6.','After purging scored positions both triple-based rules recover the same five. Overlap abstains 13 times.','For generalization use genuinely unseen answers with independent support and account for coverage.'),
'Z07': ('Partial','At 12 separated gaps mean absolute error falls from 4.68 to 1.55 degrees.','A shared shift also works. All three secure earlier span misses failed primary eligibility.','Distinguish local bends from common offset with independently visible geometry and divergent predictions.'),
'H02': ('Indeterminate','Both readers put the matched following ch gap slightly narrower on the y side.','Plausible widths overlap. The other pairs reverse earlier estimates but have weaker controls.','Resolve faint edges independently or use new matched following signs with comparable letter heights.'),
'T04': ('Screen exhausted','No stable switch among 46 internal comparisons in 19 pairs.','13 comparisons incomplete. Only two pairs have any alternate split in the prior pool.','Reopen with additional legible repeated neighbours and a credible internal cut, or better evidence on the incomplete cases.')}
assert {r['id'] for r in old if r['actionable']=='True'}==set(review)
assert all(r['assessment']=='Partially resolved' for r in old if r['id'] in review)
with open('DECISIONS.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['id','parent_assessment_09','actionable_09','related_senior','comparison_10','finding_10','limit_10','reopen_or_extend_if','report_10'])
    for r in old:
        k=r['id']
        w.writerow([k,r['assessment'],r['actionable'],r['related_questions'],*review.get(k,('Outside six','','','')),k+'/README.md' if k in review else ''])
for folder,file in [('H02','stimuli.sha256'),('S02','stimuli.sha256'),('T07','before.sha256')]:
    for line in (Path(folder)/file).read_text().splitlines():
        sha,fn=line.split()
        assert hashlib.sha256((Path(folder)/fn).read_bytes()).hexdigest()==sha
h=read('H02/widths.csv')
def bounds(c):
    a=[r for r in h if r['code']==c]
    return min(int(r['lo']) for r in a),max(int(r['hi']) for r in a)
assert [bounds(c) for c in 'EBFACD']==[(44,51),(40,49),(49,54),(38,43),(51,65),(44,48)]
s=read('S02/results.csv')
assert len(s)==20 and [r['both240'] for r in s]==['1']*16+['0']*4
assert Counter(r['row'][:2] for r in s[:16] if int(r['clean_following'])>=3)=={'f3':7}
for f in ['comparisons','adjusted']:
    cuts=[r for r in read('T04/'+f+'.csv') if '|' in r['cut']]
    assert len(cuts)==46 and all(max(int(r[k]) for k in ['A_wider','B_wider'])<24 for r in cuts)
    if f=='comparisons':
        assert sum(r['valid24']=='24' for r in cuts)==33
        assert max(max(int(r[k]) for k in ['A_wider','B_wider']) for r in cuts)==6
assert [int(r['both']) for r in read('T07/counts.csv') if r['subset']=='all' and r['context'] in ('7','8')]==[13,14]
m=read('T09/masks.csv')
for group,values in [('standard',[7,3,6]),('positions',[5,2,5])]:
    q=[r for r in m if r['run']==group]
    assert len(q)==64 and [sum(int(r[k+'_credit']) for r in q) for k in ('overlap','neighbours','triples')]==values
    if group=='positions':assert all(r['overlap_credit']==r['triples_credit'] for r in q)
z=[r for r in read('Z07/results.csv') if r['gate']=='primary']
assert len(z)==15 and sum(r['separated']=='1' for r in z)==12
assert all(abs(float(r['error_eye']))>abs(float(r['error_p360'])) for r in z)
assert not {(r['folio'],r['id']) for r in z}&{('f73r','17'),('f73v','8'),('f73v','9')}
a=read('shared.csv')
assert len(a)==14 and len(set(r['pair_id'] for r in a))==13
assert Counter(r['target'] for r in a if r['measurement']!='discordant or absent')=={'f15v.12':2,'f21r.12':2,'f80v.20':1,'f103r.50':1,'f103v.6':1}
print('56 IDs and all six comparisons checked. Both original supports survive the five-file screen at f15v.12 and f21r.12.')
