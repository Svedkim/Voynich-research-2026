"""Check the downloaded candidate folder in place. Optional argument is the original v8.8.50 JSON."""
from pathlib import Path
import json, hashlib, sys, zipfile
if not __debug__:raise RuntimeError("Run with assertions enabled")
p=Path(__file__).resolve().parent
def h(b):return hashlib.sha256(b).hexdigest()
def oid(b):return hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
def pairs(seq):
    data=dict(seq)
    assert len(data)==len(seq)
    return data
def read(b):return json.loads(b,object_pairs_hook=pairs)
def js(name):return read((p/(name+'.json')).read_bytes())
for line in (p/'SHA256SUMS').read_text().splitlines():
    sha,f=line.split('  ')
    assert h((p/f).read_bytes())==sha,f
v=js('voynich_project_compendium_v9.0_validation')
n=js('Candidate_Navigation')
fn=v['filename']
assert fn==n['corpus']=='voynich_project_compendium_v9.0.json'
with zipfile.ZipFile(p/(fn+'.zip')) as z:
    assert z.namelist()==[fn]
    buf=z.read(fn)
assert h(buf)==v['sha256']==(p/(fn+'.sha256')).read_text().split()[0]
assert oid(buf)==v['git_blob_sha1'] and len(buf)==v['bytes']
d=read(buf)
roots=n['roots']
def at(path):
    x=d
    for k in path.split('.'):x=x[k]
    return x
for k in roots.values():at(k)
for file,label in [('Reconnaissance','claims'),('Question_Register','questions'),('Candidate_Scientific_View','view'),('Research_Opportunities','equivalence'),('Independent_Review','independent_review'),('Recovery_Register','recovery')]:
    assert js(file)==at(roots[label]),file
r=at(roots['registry'])
a=at(roots['active_state'])
q=at(roots['questions'])
e=at(roots['claims'])
reg={x['object_id']:x for x in r['objects']}
assert len(d)==v['root_count']==len(r['objects'])==len(reg)==r['object_count']==675 and set(reg)==set(d)
for edge in r['supersession_edges'][-7:]:
    assert edge['successor'] in reg[edge['predecessor']]['declared_successors']
    assert at(edge['successor'])['artifact_metadata']['supersedes']==edge['predecessor']
assert all(at(k)['artifact_metadata']['study_id']==k for k in v['new_roots'])
assert all(at(k)['artifact_metadata']['status']==v['release'] for k in v['new_roots'])
assert n['status']==v['release']=='RELEASE_CANDIDATE_PENDING_AUTHOR_APPROVAL'
assert n['live_at_build']=='v8.8.50' and d['project_metadata']['version']=='9.0'
assert a['senior_status']=='PAUSED_PENDING_NEW_EVIDENCE' and a['junior_independent']
assert not a['automatic_successor_authorized'] and not a['specific_experiment_activated']
assert not at(roots['release'])['author_approval'] and not at(roots['equivalence'])['execution_authorized']
assert len(e['claims'])==56 and len(e['comparisons'])==6 and len(q['records'])==398
assert len(q['recovery']['routes'])==28 and sum('current_recovery' in x for x in q['records'].values())==49
assert len(q['reconnaissance']['direct_questions'])==54
index=(p/'Review_Index.html').read_text(encoding='utf8')
payload=read(index.split('id="data">')[1].split('</script>')[0])
items=payload[0]
byid={x['id']:x for x in items}
assert len(byid)==len(items)==462
for k,x in e['claims'].items():
    y=byid[k]
    assert (y['obs'],y['dep'],y['limit'],y['alternative'],y['refs'])==(x['finding'],x['dependencies'],x['limit'],x['alternative'],x['related_questions']),k
    assert set(y['sources'])==set(x['sources'])
    for t in x['related_questions']:assert k in q['records'][t]['related_reconnaissance_claims']
for k,x in q['records'].items():
    assert byid[k]['q']=={i:j for i,j in x.items() if i!='related_reconnaissance_claims'}
if len(sys.argv)>1:
    old=Path(sys.argv[1]).read_bytes()
    assert h(old)==v['parent']['sha256']
    base=read(old)
    assert set(d)-set(base)==set(v['new_roots'])
    assert all(d[k]==base[k] for k in base if k!='project_metadata')
    assert d['project_metadata']['merge_history'][:-1]==base['project_metadata']['merge_history']
    print('Verified parent, all 664 inherited nonmetadata objects and 106 prior merge entries.')
print('Verified package, ZIP, internal references, extracts, reader records and candidate status.')
print(fn,len(buf),h(buf))
