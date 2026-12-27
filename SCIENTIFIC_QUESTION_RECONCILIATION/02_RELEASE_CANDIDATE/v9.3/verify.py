"""Verify without an external checkout. Python 3.10+, assertions enabled."""
import csv,hashlib,json,zipfile,gzip,graphlib
from pathlib import Path
if not __debug__:raise SystemExit('Assertions must be enabled')
D=Path(__file__).resolve().parent
def pairs(items):
 d=dict(items);assert len(d)==len(items)
 return d
def load(path):return json.loads((D/path).read_bytes(),object_pairs_hook=pairs)
def txt(path):return (D/path).read_text(encoding='utf8')
def rows(p):return list(csv.DictReader((D/p).open(encoding='utf-8-sig',newline='')))
def digest(b):return hashlib.sha256(b).hexdigest()
def canonical(o):return (json.dumps(o,indent=2,ensure_ascii=False)+'\n').encode()
receipt=load('Validation.json');name=receipt['filename'];zfile=D/(name+'.zip')
assert digest(zfile.read_bytes())==receipt['zip_sha256']
with zipfile.ZipFile(zfile)as z:
 assert z.namelist()==[name]
 b=z.read(name)
assert digest(b)==receipt['sha256'] and len(b)==receipt['bytes']
d=json.loads(b,object_pairs_hook=pairs);assert len(d)==704==receipt['root_count'] and b==canonical(d)
nav=load('Candidate_Navigation.json');ids=nav['roots'];R=ids['registry'];r=d[R]
assert nav['active']=='v9.2' and not nav['author_approval'] and not nav['installed'] and nav['candidate_only']
assert nav==r['candidate_navigation']==d['project_metadata']['current_scope']['candidate_navigation']==d[ids['manifest']]['navigation']
assert nav['source_commit']==receipt['source_commit']==load('Sources.json')['commit']
assert list(d)[-11:]==list(ids.values()) and all(d[i]['candidate_only'] and d[i]['junior_independent'] and not d[i]['automatic_successor_authorized'] for i in ids.values())
assert all(d[i]['artifact_metadata']['study_id']==i for i in ids.values())
parent={k:v for k,v in d.items() if k not in ids.values()}
parent['project_metadata']=d[ids['integrity']]['parent_metadata']
assert len(parent)==693 and digest(canonical(parent))==receipt['parent_sha256']=='ac9a194331fba24a95d0d48c6a21b279e01954d68cf8ff47155f7185e395d52e'
assert d['project_metadata']['current_scope']['root_object_registry']==R and r['live_root_registry']==r['live_root_object_registry']==R
live={k:v for k,v in r.items()if k.startswith('live_')}
assert all(v in d for v in live.values())
o={x['object_id']:x for x in r['objects']};assert set(o)==set(d) and len(o)==len(r['objects'])==r['object_count']
edges={(x['predecessor'],x['successor']) for x in r['supersession_edges']}
assert len(edges)==len(r['supersession_edges'])==257 and edges=={(k,v)for k,x in o.items()for v in x['declared_successors']}
assert all(a in o and b in o for a,b in edges)
assert len(tuple(graphlib.TopologicalSorter({k:x['declared_successors']for k,x in o.items()}).static_order()))==len(o)
assert o[r['supersedes']]['successor']==R
view=load('Scientific_View_v9.3_CANDIDATE.json')
assert [d[k] for k in nav['read_order']]==view['ordered_views'] and d[ids['view']]['markdown']==txt('SYNTHESIS.md')
assert d[ids['review']]['primary']==txt('science/Reassessment.md') and d[ids['review']]['challenge']==txt('critique/Challenges.md')
src=load('Sources.json')
assert src==d[ids['studies']]['sources'] and len(src['studies'])==11
for archive in load('evidence/Archives.json'):
 a=src['studies'][archive['study']]
 assert a['joined_sha256']==archive['sha256'] and all(p in [v['path']for v in a['objects']] for p in a['parts'])
x=load('reconcile/Crosswalk.json')
assert x==d[ids['crosswalk']]['crosswalk']and len(x['questions'])==398 and len(x['claims'])==56 and x['summary']['dispositions_changed']==0
for key,filename in [('questions','Question_Register'),('claims','Reconnaissance')]:
 original=json.loads(gzip.decompress((D/('reconcile/input/'+filename+'.json.gz')).read_bytes()))
 assert d[nav['baseline'][key]]==original
 for row in x[key].values():
  assert set(row['finding_ids'])<=x['findings'].keys() and set(row['study_ids'])<=src['studies'].keys()
dep=d[ids['dependencies']];link=load('Shared_Evidence.json')
assert dep['register']==load('evidence/Shared_Evidence.json') and dep['lines']==load('evidence/Lines.json') and len(dep['lines'])==3986
assert dep['by_study']==link['by_study'] and list(dep['by_study'])==list(src['studies'])
for path,sha in dep['external_detail_sha256'].items():assert digest((D/path).read_bytes())==sha
for key,file,col,ref in [('photographs','Photographic_Observations','observation_id','photographs'),('negatives','Negative_Results','finding_id','negative_results')]:
 a=rows('photoneg/'+file+'.csv')
 assert a==d[ids[key]]['records']and len(set(i[col]for i in a))==len(a)
 assert set(i['study_id']for i in a)<=src['studies'].keys()
 for study,t in dep['by_study'].items():assert t[ref]==[i[col]for i in a if i['study_id']==study]
print('Verified',len(parent),'parent roots,',len(d),'candidate roots,',len(live),'live pointers,',len(edges),'edges, 398 questions, 56 claims and',len(a),'negative results')
print('Candidate only. Senior v9.2 remains active.')
