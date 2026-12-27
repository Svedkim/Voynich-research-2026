"""Check a downloaded candidate directory. Optional argument is the original JSON or ZIP."""
import json, hashlib, sys, zipfile
from pathlib import Path
if not __debug__:raise SystemExit('Run with assertions enabled')
p=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def pairs(items):
    assert len(items)==len(dict(items))
    return dict(items)
def parse(b):return json.loads(b,object_pairs_hook=pairs)
def js(name):return parse((p/(name+'.json')).read_bytes())
def txt(name):return (p/name).read_text(encoding='utf8')
for row in txt('SHA256SUMS').splitlines():
    digest,name=row.split('  ')
    assert sha((p/name).read_bytes())==digest,name
nav=js('Candidate_Navigation')
v=js('Validation')
fn=nav['corpus']
assert fn==v['filename']=='voynich_project_compendium_v9.2_CANDIDATE.json'
with zipfile.ZipFile(p/(fn+'.zip')) as z:
    assert z.namelist()==[fn] and z.testzip() is None
    raw=z.read(fn)
assert len(raw)==v['bytes'] and sha(raw)==v['sha256']
d=parse(raw)
keys=nav['roots']
a={k:d[rid] for k,rid in keys.items()}
assert len(a)==len(set(keys.values()))==10
assert nav['active']==v['active']=='v9.1' and not any([nav['installed'],nav['author_approval'],v['activation']])
assert all(x['candidate_only'] and not x['automatic_successor_authorized'] and x['status']==nav['status'] for x in a.values())
assert nav==a['manifest']['navigation']==a['registry']['candidate_navigation']==d['project_metadata']['current_scope']['candidate_navigation']
assert d['project_metadata']['version']=='9.2' and not a['manifest']['canonical_installation']
r=a['registry']
assert len(d)==v['root_count']==len(r['objects'])==r['object_count']==693
assert set(d)=={x['object_id'] for x in r['objects']}
assert {x['object_id'] for x in r['objects'] if x['authority_class']=='CANDIDATE_ONLY'}>=set(keys.values())
assert r['live_root_object_registry']==r['live_root_registry']==keys['registry']
assert all(vv in d for k,vv in r.items() if k.startswith('live_') and isinstance(vv,str))
assert a['view']['markdown']==txt('SYNTHESIS.md')
assert a['review']['reports']=={f.stem:f.read_text(encoding='utf8') for f in (p/'reviews').glob('*.md')}
assert len(a['review']['reports'])==v['review_count']==4
assert a['studies']==js('Reconciliation') and a['dependencies']==js('Shared_Evidence')
src=js('Sources')
assert a['studies']['source']=={k:v for k,v in src.items() if k!='records'}
records=a['studies']['records']
assert len(records)==v['source_records']==9 and records.keys()==src['records'].keys()
assert len(set(src['completed']))==8 and set(src['completed'])==set(records)-{src['observation']}==set(nav['investigations'])
assert sum(len(r['files']) for r in records.values())==44 and sum(len(r['deliverables_sha256']) for r in records.values())==24
assert nav['held']==a['view']['held'] and len(nav['held'])==5 and nav['junior_independent']
ex=js('Extract')
assert js('Reading_Register')==a['readings'] and js('Physical_Bifolios')==a['sheets']
assert ex['links']==a['readings']['links'] and ex['tables']==a['sheets']['tables'] and ex['identical_inputs']==a['dependencies']['identical_inputs']
from collections import Counter
assert Counter((row['width'],row['aligned'].get('overall',row['aligned'].get('all_pass'))) for row in ex['links'].values())=={(4,'literal'):716,(4,'changed_pass'):123,(4,'unresolved'):184,(4,'fails'):173,(5,'1'):51,(5,'0'):25,(6,'1'):5,(6,'0'):2}
assert [ex['links'][str(i)]['aligned']['IT'] for i in range(15886,15889)]==['fails','changed_pass','fail']
assert len(ex['tables']['inventory/sheets.csv'])==len(set(x['sheet'] for x in ex['tables']['across/links.csv']))==50
M=[r for r in ex['tables']['across/direct_cases.csv'] if r['q']=='M']
assert len(M)==68 and sum(r['scope']=='B' for r in M)==18 and [r['id'] for r in M if r['length']=='6']==['15888']
assert len([x for x in M if x['confirmed']=='1'])==35
assert len([x for x in M if int(x['length'])>=5])==7
assert len(txt('Treatment.tsv').splitlines())==9
for row in txt('Treatment.tsv').splitlines():
    k,kind,decision,refs=row.split('\t')
    x=records[k]
    assert k==x['entry']['id'] and x['role']==kind and x['treatment']==decision
    assert x['read_with']==([] if refs=='-' else refs.split(',')) and set(x['read_with'])<=records.keys()
    assert all(x[t]==val for t,val in src['records'][k].items())
    assert x['link'] in txt('CROSSWALK.md') and decision in txt('CROSSWALK.md')
    assert x['coverage']==dict(files=len(x['files']),sha256=sha(json.dumps(x['files'],ensure_ascii=False).encode()))
baseline={k:d[rid] for k,rid in nav['baseline'].items()}
questions=baseline['questions']['records']
assert len(questions)==398 and len(baseline['claims']['claims'])==56
for k,x in a['dependencies']['anchors'].items():assert x['question']==questions[k]['question']
assert set(a['manifest']['new_root_ids'])==set(keys.values())
for rid in keys.values():del d[rid]
d['project_metadata']=a['integrity']['parent_metadata']
b=(json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode()
assert len(d)==683 and len(b)==46078896 and sha(b)==a['integrity']['parent_sha256']==v['parent_sha256']=='8dfdab25d11d2ad2ac929ab5780416c69ded9788d768f1db8ba970d4833a37b0'
if len(sys.argv)>1:
    f=Path(sys.argv[1])
    if zipfile.is_zipfile(f):
        with zipfile.ZipFile(f) as z:assert b==z.read('voynich_project_compendium_v9.1_CANDIDATE.json')
    else:assert b==f.read_bytes()
print('Verified 693 roots, eight studies and one linked observation, four reviews, unchanged 398 questions and 56 claims. Exact v9.1 parent recovered. Candidate only.')
