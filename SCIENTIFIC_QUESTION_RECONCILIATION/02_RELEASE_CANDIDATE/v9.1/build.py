"""Rebuild from the approved v9.0 JSON or ZIP. Run in a copy of this folder."""
import sys, json, hashlib, copy, zipfile
from pathlib import Path
from urllib.parse import quote
if not __debug__: raise SystemExit("Use ordinary Python with assertions enabled")
here=Path(__file__).resolve().parent
def buf(o):return (json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode()
def save(name,obj):(here/name).write_bytes(buf(obj))
def h(b):return hashlib.sha256(b).hexdigest()
def text(name):return (here/name).read_text(encoding='utf8')
def pairs(p):
    assert len(p)==len(dict(p))
    return dict(p)
p=Path(sys.argv[1])
if zipfile.is_zipfile(p):
    with zipfile.ZipFile(p) as z:b=z.read('voynich_project_compendium_v9.0.json')
else:b=p.read_bytes()
assert h(b)=='8261f56629d07811b8d8e06f9d20e85a786f345226e8d5189356b94c6d2bd979'
d=json.loads(b,object_pairs_hook=pairs)
assert len(d)==675 and buf(d)==b
sources=json.loads(text('Sources.json'),object_pairs_hook=pairs)
s=sources['commit']
prefix='https://github.com/Svedkim/Voynich-Research/blob/'+s+'/'
records={}
lines=['# Research crosswalk · v9.1 candidate','','[Scientific assessment](SYNTHESIS.md) · [Machine records](Reconciliation.json) · [Pinned register]('+prefix+'00_AI_NAVIGATION/RESEARCH_REGISTER.json)','','23 records from the section after v9.0 and three external records dated 20 December. The IDs in the last column identify related evidence and earlier designs. Multiple rows can rely on the same text. The Identity link gives the register location only.','','| Source ID | Role | Candidate treatment | Read with |','| --- | --- | --- | --- |']
for row in text('Treatment.tsv').splitlines():
    k,kind,result,rel=row.split('\t')
    assert k not in records
    src=sources['records'][k]
    url=prefix+quote(src['entry'].get('path','00_AI_NAVIGATION/RESEARCH_REGISTER.json'),safe='/')
    refs=[] if rel=='-' else rel.split(',')
    assert set(refs)<=records.keys()
    records[k]=dict(role=kind,treatment=result,read_with=refs,link=url,**src)
    lines.append(f"| [{k}]({url}) | {kind} | {result} | {', '.join(refs) or '—'} |")
assert set(records)==set(sources['records']) and len(records)==26
(here/'CROSSWALK.md').write_bytes(('\n'.join(lines)+'\n').encode())
name='voynich_project_compendium_v9.1_CANDIDATE.json'
status='RELEASE_CANDIDATE_PENDING_AUTHOR_APPROVAL'
date='2026-12-20'
keys=dict(view='senior_v9_1_scientific_supplement_v0_1',studies='senior_post_v9_0_reconciliation_v0_1',review='senior_v9_1_independent_review_v0_1',dependencies='senior_v9_1_shared_evidence_v0_1',integrity='integrity_v9_1_v0_1',manifest='v9_1_release_manifest_v0_1',validation='v9_1_validation_v0_1',registry='root_object_registry_v1_54')
R=keys['registry']
prior='root_object_registry_v1_53'
q='scientific_question_reconciliation_v1_3'
oldview='senior_postfreeze_current_scientific_view_v0_5'
nav=dict(version='v9.1',status=status,active='v9.0',corpus=name,candidate_only=True,author_approval=False,installed=False,roots=keys,baseline=dict(questions=q,claims='senior_open_scientific_reconnaissance_v1_0',view=oldview,state='active_research_state_v1_80'),source_commit=s,authority=sources['authority'])
def make(key,title,**values):
    rid=keys[key]
    assert rid not in d
    md=dict(project='Voynich Manuscript Research Project',title=title,study_id=rid,created=date,version='1.54' if rid==R else '0.1',status=status,authoritative_role='COMPLETE_CANDIDATE_INDEX' if rid==R else 'CANDIDATE_'+key.upper())
    d[rid]=dict(artifact_metadata=md,status=status,candidate_only=True,automatic_successor_authorized=False,junior_independent=True,**values)
make('view','Structural evidence since v9.0',read_with=oldview,markdown=text('SYNTHESIS.md'),relative_link_base='SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.1/',held=['Experiment 01','Option A','37/57/43','25,140-pair design'],closed=['Physical Boundary'],scientific_vote=False)
make('studies','Records and dispositions',source={k:v for k,v in sources.items() if k!='records'},records=records,independent_study_count_inferred=False)
make('review','Independent reviews for v9.1',scope='Four parallel AI reviews of records, controls and shared observations. No independent manuscript replication or vote.',reports={f.stem:f.read_text(encoding='utf8') for f in sorted((here/'reviews').glob('*.md'))})
notes={
'r1':'No new discrimination between language and notation. The map is compatible with multiple production systems.',
'r27':'Line-turn order and nearby recurrence involve different events from exact repetition across a break.',
'r34':'05 extends the neighbourhood inventory to joint changes. Its sets count different units from one-slot neighbours.',
'r37':'Scarce long verbatim runs coexist with approximate reuse. Distinguish all lines, Q20 and cross-sheet denominators.',
'r283':'The four alternative forms have two common neighbours. Adjacent groups and within-form character contexts are distinct.',
'r347':'The absence of an exact five and the presence of five approximate fives cannot identify the producer.',
'r368':'Matching two neighbours on one side does not test recovery of a hidden middle from both sides.'}
anchors={k:dict(question=d[q]['records'][k]['question'],comment=v) for k,v in notes.items()}
make('dependencies','Shared witnesses and historical questions',historical_register=q,anchors=anchors,reclassifications=0,
    overlaps=[dict(line='f108v.52',astra=[3,5],network_node=[3,6],combinations=[4,6],shared=[4,5],convention='One-based inclusive'),
    dict(lines=['f103r.53:5','f112v.16:5'],pair_count=1,shared_routes=7),
    dict(lines=['f84r.22:6','f108r.48:9'],pair_count=1,shared_routes=6),
    dict(studies=['T09','Round 8'],shared_links=7,distinct_pairs=6),
    dict(studies=['grey','interior'],same_swaps=4901),
    dict(studies=['sequence-recovery-v0.2','sequence-recovery-88-pairs-v0.1'],fours=83,fives=5,embedded_fours=10,maximal_fours=73,differing_fours=72,two_changed_groups=44)],
    shared_material='The 88 pairs, networks, comparisons and character inventory reuse transcription sites. Study 146 predates the period. The first-readings checkpoint is inside the reassessment evidence.')
m=d['project_metadata']
make('integrity','Reconstruction of the approved parent',parent_sha256=h(b),parent_bytes=len(b),parent_roots=675,parent_metadata=copy.deepcopy(m),reconstruction='Remove the eight appended roots and restore project_metadata from parent_metadata. Write UTF-8 with indent 2, unescaped Unicode, original key order and one final LF.')
make('manifest','Senior v9.1 candidate release',navigation=nav,source_commit=s,parent='v9.0',root_count=683,new_root_ids=list(keys.values()),author_approval=False,canonical_installation=False,new_experiment=False,independent_scientific_vote=False)
make('validation','Mechanical checks',receipt='Validation.json',full_semantic_linter_run=False,scientific_rerun=False,canonical_installation=False)
make('registry','Root registry for the v9.1 candidate')
r=copy.deepcopy(d[prior])
r.update(d[R])
d[R]=r
r.update(supersedes=prior,version='1.54',object_count=len(d),formal_decision='Candidate only. Active authority remains v9.0.',live_root_registry=R,live_root_object_registry=R,live_integrity_record=keys['integrity'],live_release_manifest=keys['manifest'],live_release_validation_trace=keys['validation'],live_validation_trace=keys['validation'],candidate_navigation=nav)
r['artifact_metadata']['supersedes']=prior
r['routing_policy']['v9_1_note']='Only the candidate registry and release-control routes advance here. Scientific and state pointers describe v9.0. Read the supplement through candidate_navigation. External authority remains v9.0.'
objs={v['object_id']:v for v in r['objects']}
objs[prior].update(registry_view_status='HISTORICAL_SUPERSEDED',authority_class='HISTORICAL_IMMUTABLE',role='HISTORICAL_SUPERSEDED_OBJECT',declared_successors=[R],successor=R)
r['supersession_edges'].append(dict(predecessor=prior,successor=R))
objs['project_metadata']['version']='9.1'
for k in keys.values():
    md=d[k]['artifact_metadata']
    objs[k]=dict(object_id=k,version=md['version'],status=status,registry_view_status='CANDIDATE_ONLY',retention_state='RETAIN',role=md['authoritative_role'],authority_class='CANDIDATE_ONLY',successor=None,declared_successors=[])
r['objects']=[objs[k] for k in sorted(objs)]
m.update(version='9.1',milestone='Senior v9.1 release candidate',revised=date,purpose='Consolidate structural findings and limits through Character Combinations 05.',upload_recommendation_text='Preserve active v9.0 pending separate author approval and installation.')
m['upload_recommendation'].update(authoritative_live_compendium='voynich_project_compendium_v9.0.json',candidate=name,required_companion_files=['SHA256SUMS','Validation.json'])
m['current_scope'].update(milestone=m['milestone'],external_authoritative_version='9.0',candidate_navigation=nav,integrity_record=keys['integrity'],release_manifest=keys['manifest'],validation_trace=keys['validation'],root_object_registry=R)
m['merge_history'].append(dict(date=date,from_version='9.0',to_version='9.1',formal_decision=status,objects_added=list(keys.values()),parent_compendium_sha256=h(b),parent_root_count=675,no_new_experiment=True,junior_independent=True))
save('Candidate_Navigation.json',nav)
for key,fn in [('studies','Reconciliation'),('dependencies','Shared_Evidence')]:save(fn+'.json',d[keys[key]])
data=buf(d)
with zipfile.ZipFile(here/(name+'.zip'),'w') as z:
    zi=zipfile.ZipInfo(name,(2026,12,20,0,0,0))
    zi.create_system=3
    z.writestr(zi,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
save('Validation.json',dict(filename=name,sha256=h(data),bytes=len(data),root_count=len(d),parent_sha256=h(b),unchanged_inherited_roots=674,updated_inherited_root='project_metadata',new_roots=8,source_records=len(records),review_count=4,active='v9.0',activation=False,verification='python3 verify.py'))
(here/'SHA256SUMS').write_bytes(''.join(h(f.read_bytes())+'  '+f.relative_to(here).as_posix()+'\n' for f in sorted(here.rglob('*')) if f.is_file() and f.name!='SHA256SUMS' and '__pycache__' not in f.parts).encode())
