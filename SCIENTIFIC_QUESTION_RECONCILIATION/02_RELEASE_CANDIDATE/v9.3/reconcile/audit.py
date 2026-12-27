"""Verify inherited fields, all reciprocal links and numeric anchors without rerunning an experiment."""
from pathlib import Path
from collections import Counter
import csv,gzip,io,hashlib,json,zipfile
R=Path(__file__).resolve().parent
x=json.loads((R/'Crosswalk.json').read_bytes())
def digest(b):return hashlib.sha256(b).hexdigest()
def canonical(y):return digest(json.dumps(y,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())
def old(file):return json.loads(gzip.decompress((R/'input'/(file+'.json.gz')).read_bytes()))
q=old('Question_Register')['records'];c=old('Reconnaissance')['claims']
fs=x['findings'];ss=x['studies'];meta=x['metadata']
assert len(q)==398 and len(c)==56 and len(fs)==17 and len(ss)==11
for raw,kind,reverse in [(q,'questions','question_ids'),(c,'claims','claim_ids')]:
 assert set(x[kind])==set(raw)
 for i,a in raw.items():
  b=x[kind][i]
  assert b['id']==i and canonical(a)==b['source_sha256']
  assert b['disposition']==a.get('audit_verdict',a.get('review_judgment'))
  assert b['interpretation']==(a.get('current_reading',a.get('answer_and_limit')) if i in q else a['action'])
  assert b['title']==a.get('question',a.get('heading'))
  assert b['reason'] and (b['treatment']=='outside_scope')==(b['finding_ids']==[])
  assert b['treatment'] in meta['categories']
  assert set(b['finding_ids'])=={f for f in fs if i in fs[f][reverse]}
  assert set(b['study_ids'])=={fs[f]['study_id'] for f in b['finding_ids']}=={k for k,r in ss.items() if i in r[reverse]}
  for k in 'comparison_10 closure scope current_recovery recovery_route prior_disposition'.split():
   if k in a:assert b[k]==a[k]
 assert Counter(r['treatment']for r in x[kind].values())==x['summary'][kind[:-1]+'_treatments']
 for tab in (fs,ss):
  assert all(set(row[reverse])<=set(raw) for row in tab.values())
archive=zipfile.ZipFile(R/'input'/'observations.zip')
source=json.loads((R/'input'/'observations.json').read_bytes())
assert set(source)==set(archive.namelist())=={p for f in fs.values() for p in f['sources']}
for p,a in source.items():
 assert digest(archive.read(p))==a['member_sha256']
 assert {f['study_id'] for f in fs.values() if p in f['sources']}=={a['study_id']}
def rows(p,**cond):
 a=csv.DictReader(io.StringIO(archive.read(p).decode('utf-8-sig')))
 return [r for r in a if all(r[k]==str(v) for k,v in cond.items())]
def one(p,**cond):
 a,=rows(p,**cond);return a
def ints(r,keys):return tuple(int(r[t])for t in keys.split())
qm='Quire_M/main/summary.csv'
assert [int(one(qm,mode=m,drop=0,reference='opposite')['disjoint'])for m in ('primary','strict')]==[28,14]
assert ints(one('Study12/outputs/longest_per_pair.csv',minimum=30),'line_pairs without_prior any_end_inside')==(92,44,81)
assert ints(one('Study12/outputs/thresholds.csv',minimum=30,version='main',cap=6),'line_pairs unseen_line_pairs')==(92,44)
a=rows('Study13/analysis/local_olchedy.csv')
assert {r['main_division'] for r in a if r['line']=='f75v.44'}=={'0','1'}
for d,target in [('1',(5,18,27)),('0',(7,4,9))]:
 z=[int(r['width']) for r in a if r['main_division']==d]
 assert (len(z),min(z),max(z))==target
a=rows('Study13/analysis/comparison.csv')
assert len(a)==40 and sum(int(r['clip'])<int(r['reference'])for r in a)==39 and sum(int(r['clip'])==int(r['reference'])for r in a)==1
assert ints(one('Study14/exact/summary.csv',scope='all',minimum=7,version='main'),'pairs different stable_different')==(1194223,93706,33905)
assert [round(float(one('Study14/control_edited/references.csv',version='main',subset='all',condition=k,model=m,n=283)['d1']),1)for k,m in [('observed','observed'),('any','ctx8'),('any','flat')]]==[216,215.5,34]
z=[r for r in rows('Study15/analysis/pairs.csv')if r['id'].startswith('X')]
assert (len(z),sum(r['standard']=='+'for r in z),sum(r['positive27']=='27'for r in z))==(19,17,11)
z=rows('Study16/network/local_exact.csv',a='f75v.47',b='f84r.22',start1=21,start2=19)
assert {r['version']:r['width']for r in z}==dict(IT='23',RF='22',main='22',ZL_split='22')
assert len(rows('Study16/network/shift.csv',start1='f75v.47:5',start2='f84r.22:4',costs='0 0 0 0'))==4
assert rows('Study16/network/highlights.csv',version='main',mode='groups',line1='f84r.22',line2='f84r.15',overlap1=18,width=5,edits=1)
assert 'two of the four' in c['T06']['finding']and 'GC distinguishes three' in c['T06']['finding']
assert ints(one('F108/census/summary.csv',version='main',scope='within',measure='char30',side='all'),'line_ranges maximum')==(39,13)
z=rows('F108/census/rectangles.csv',version='main',minimum=30)
assert len(set(i['focal_edges']for i in z))>1
assert [ints(one('Combo/direct/totals.csv',version='main',scope='within',target=k),'windows triples')for k in 'ABCD']==[(22408,1)]*3+[(22408,0)]
a,b=({r['page']for r in rows('Combo/direct/pairs.csv',version='main',scope='within',pair=k)}for k in ['qokeedy chedy','chedy qokeedy'])
assert (len(a),len(b))==(7,9)and a.isdisjoint(b)
assert one('Combo/support/missing.csv',reading='main',missing='qokeedy chedy qokeedy')['page']=='0'
z=one('Place/predict/contrasts.csv',reading='main',letter='d',baseline='B',candidate='PN')
assert ints(z,'n positive sheets')==(2948,8,16)and round(float(z['gain']),6)==.000273 and float(z['lo'])<0<float(z['hi'])
assert [int(one('Bridge/recovery/conditional.csv',reading='main',donors=a,restriction=b)['solutions'])for a,b in [('33_then_38','any'),('33_then_38','known_groups'),('33_then_38','known_pairs'),('38_then_33','any')]]==[12,3,1,0]
assert [int(one('IPR-1/custody/prior_counts.csv',question='concealed donors '+k,unit='distinct outputs')['count'])for k in ['arbitrary','mixed_shared']]==[47,10]
a=rows('Bridge/recovery/facewide.csv',clean=1);b=[r for r in a if r['n']=='1']
assert len(a)==11008 and len(b)==731 and not any(int(r['contains'])for r in b)
assert [r['line']for r in a if int(r['contains'])]==['f108v.52']
for k,n in [(3,13962),(4,11011)]:
 a=one('Bridge/recovery/summary.csv',k=k,subset='clean')
 assert ints(a,'windows A_complete B_complete C_complete D_complete')==(n,0,0,0,0)
for k,n,u,v in [('strict',76,1,4),('other_sheet',64,0,1)]:
 assert [ints(one('IPR-1/results/summary.csv',arm=a,aggregation='directed',cohort=k),'N top100')for a in ['ABCDE','Z']]==[(n,u),(n,v)]
s=json.loads(archive.read('IPR-1/verify/split_check.json'))
assert (s['strict'],s['strict_blocks'],s['physical_merges']['sheet'],len(s['max_disjoint_ids']))==(38,32,[38],12)
assert ints(one('IPR-1/network/counts.csv',cohort='primary'),'edges same_parity merged')==(38,16,5)
n=one('IPR-1/network/tests.csv',cohort='primary',baseline='geo')
assert (round(float(n['observed'])*100,2),round(float(n['expected'])*100,2),float(n['tail']))==(11.81,11.31,.551)
assert all(t in archive.read('IPR-1/network/README.md')for t in [b'| 591 |',b'| 1053 |'])
assert ints(one('IPR-1/custody/dependencies.csv',rule='also shared groups'),'blocks largest_edges')==(109,1047)
edges=rows('IPR-1/custody/edges.csv')
assert len(edges)==1196 and sum(int(r['overlap'])for r in edges)==1110
print('Verified all 398 question and 56 claim matches, study links,',len(source),'archived members and numeric anchors in 17 findings.')
