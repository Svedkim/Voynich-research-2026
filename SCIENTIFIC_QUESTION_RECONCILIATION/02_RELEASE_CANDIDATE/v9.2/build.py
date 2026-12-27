"""Rebuild from the approved v9.1 JSON or ZIP. Run in a copy of this folder."""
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
    with zipfile.ZipFile(p) as z:b=z.read('voynich_project_compendium_v9.1_CANDIDATE.json')
else:b=p.read_bytes()
assert h(b)=='8dfdab25d11d2ad2ac929ab5780416c69ded9788d768f1db8ba970d4833a37b0'
d=json.loads(b,object_pairs_hook=pairs)
assert len(d)==683 and buf(d)==b
sources=json.loads(text('Sources.json'),object_pairs_hook=pairs)
s=sources['commit']
prefix='https://github.com/Svedkim/Voynich-Research/blob/'+s+'/'
records={}
lines=['# Research crosswalk · v9.2 candidate','','[Scientific assessment](SYNTHESIS.md) · [Machine records](Reconciliation.json) · [Pinned register]('+prefix+'00_AI_NAVIGATION/RESEARCH_REGISTER.json)','','Eight investigations and one linked observation. Source links point to the frozen revision before consolidation. The original return-window queue was completed in 09.','','| Source ID | Role | Candidate treatment | Read with |','| --- | --- | --- | --- |']
for row in text('Treatment.tsv').splitlines():
    k,kind,result,rel=row.split('\t')
    assert k not in records
    src=sources['records'][k]
    url=prefix+quote(src['entry'].get('path','00_AI_NAVIGATION/RESEARCH_REGISTER.json'),safe='/')
    refs=[] if rel=='-' else rel.split(',')
    assert set(refs)<=sources['records'].keys()
    records[k]=dict(role=kind,treatment=result,read_with=refs,link=url,**src)
    lines.append(f"| [{k}]({url}) | {kind} | {result} | {', '.join(refs) or '—'} |")
assert set(records)==set(sources['records']) and len(records)==9
(here/'CROSSWALK.md').write_bytes(('\n'.join(lines)+'\n').encode())
name='voynich_project_compendium_v9.2_CANDIDATE.json'
status='RELEASE_CANDIDATE_PENDING_AUTHOR_APPROVAL'
date='2026-12-20'
keys=dict(view='senior_v9_2_scientific_supplement_v0_1',studies='senior_post_v9_1_reconciliation_v0_1',review='senior_v9_2_independent_review_v0_1',dependencies='senior_v9_2_shared_evidence_v0_1',readings='senior_v9_2_reading_register_v0_1',sheets='senior_v9_2_physical_bifolios_v0_1',integrity='integrity_v9_2_v0_1',manifest='v9_2_release_manifest_v0_1',validation='v9_2_validation_v0_1',registry='root_object_registry_v1_55')
R=keys['registry']
prior='root_object_registry_v1_54'
q='scientific_question_reconciliation_v1_3'
oldview='senior_postfreeze_current_scientific_view_v0_5'
held=['Character-sequence search across presumed group boundaries','Dedicated Quire M follow-up','Option A','Experiment 01','25,140-pair design']
supplement='senior_v9_1_scientific_supplement_v0_1'
nav=dict(held=held,closed=['Physical Boundary'],junior_independent=True,investigations=sources['completed'],linked_observation=sources['observation'],active_receipt=sources['activation'],parent=sources['parent'],scope='The v9.1 activation receipt governs the frozen parent despite its original candidate labels. Later author instructions released 37/57/43 for 06. This candidate has no activation authority.',read_order=[oldview,supplement,keys['view']],version='v9.2',status=status,active='v9.1',corpus=name,candidate_only=True,author_approval=False,installed=False,roots=keys,baseline=dict(supplement=supplement,questions=q,claims='senior_open_scientific_reconnaissance_v1_0',view=oldview,state='active_research_state_v1_80'),source_commit=s,authority=sources['authority'])
def make(key,title,**values):
    rid=keys[key]
    assert rid not in d
    md=dict(project='Voynich Manuscript Research Project',title=title,study_id=rid,created=date,version='1.55' if rid==R else '0.1',status=status,authoritative_role='COMPLETE_CANDIDATE_INDEX' if rid==R else 'CANDIDATE_'+key.upper())
    d[rid]=dict(artifact_metadata=md,status=status,candidate_only=True,automatic_successor_authorized=False,junior_independent=True,**values)
make('view','Structural evidence since v9.1',read_with=[oldview,supplement],markdown=text('SYNTHESIS.md'),relative_link_base='SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.2/',held=held,closed=['Physical Boundary'],scientific_vote=False)
make('studies','Records and dispositions',source={k:v for k,v in sources.items() if k!='records'},records=records,independent_study_count_inferred=False)
make('review','Independent reviews for v9.2',scope='Four parallel AI reviews of records, controls and shared observations. No independent manuscript replication or vote.',reports={f.stem:f.read_text(encoding='utf8') for f in sorted((here/'reviews').glob('*.md'))})
x=json.loads(text('Extract.json'),object_pairs_hook=pairs)
notes={
'r37':'Exact triples sometimes stop despite two available flanks. Approximate extensions answer a separate question.',
'r70':'Assigned sheet pairs are compared directly. Paragraph retrieval is untested here.',
'r71':'No page prediction within a known sheet was attempted.',
'r72':'The T-6 examples depend on selection. There is no fresh held-out sheet test.',
'r73':'The raw sheet count and the opportunity-normalised rank differ. Mechanism unresolved.',
'r74':'Preserving adjacent pairs in the midpoint comparison does not test balanced sheet identification.',
'r147':'Local crops constrain selected endings. Decisions on the f75v spaces remain open.',
'r242':'Aligned changed forms can preserve a match. Correspondence to the underlying strokes remains uncertain.',
'r347':'Approximate five-group matches do not establish the diagnostic value of verbatim repeats.',
'r365':'Distinguish literal survival, changes passing the rule, failures and uncertain alignment.',
'r368':'An edit midpoint is a triple at equal distance from two endpoints. It does not predict a hidden middle from flanks.'}
anchors={k:dict(question=d[q]['records'][k]['question'],comment=v) for k,v in notes.items()}
make('dependencies','Shared material across studies',historical_register=q,anchors=anchors,reclassifications=0,identical_inputs=x['identical_inputs'],
    convention='One-based main addresses. Catalogue IDs refer to input/pairs.csv. MP denotes Midpoints. T6 denotes the physical bifolio study. Selected overlaps are evidence dependencies, never independent votes.',
    witnesses=[
    dict(id='M5',sites=['f79r.7:5-10','f80r.35:5-10'],prefix_ids=[15886,15887,15888],main_costs=[1,2,0,1,0,2],IT_costs=[1,2,1,1,0,3],all_pass=[False,True,False],maximal_id=15888,uses={'03':'Gradual/longer.csv, has198=0 and has_gradual=0','06':'P06/chains/physical_extensions.csv, direct extension of 15886 in the 57. Gradual triples use other partners.','08':'O08/audit/whole_maximal.csv, offset overlap with 12910','09':'R09/partners/comparison.csv, return at groups 3–8 shares 5–8','10':'Photo10/scores.csv, both short forms needed','11':'T11/offsets_links.csv and T11/longer/aligned.csv, IT passes only the five of these prefixes','MP':'Midpoints/cat/overlaps.csv, overlapping matches','T6':'across/direct_cases.csv, only six in assigned M. The five is nested.'}),
    dict(id='bridges',sites=['f103r.19','f103v.6'],ids=[22987,22993],whole=22988,studies=['06','07','09'],evidence='P06/paired_shifts.csv and R09/choice/opposite_links.csv. The bridges overlap. Removing 22987 breaks the opposite pairing while retaining both returns.'),
    dict(id='T6a',sites=['f111v.38:7','f103r.50:5','f103v.17:2','f79v.24:6','f116r.17:2'],ids=[23249,23557],studies=['07','08','MP','T6'],evidence='S07/line38.csv, O08/audit/whole_maximal.csv, Midpoints/var/seed_sites.csv, streak/links.csv. Whole 23249 also supplies midpoint evidence. Link 23557 turns to line 39 outside 11.'),
    dict(id='T6b',sites=['f84r.22','f83r.7','f84v.8','f108r.48'],ids=[19744,20596],studies=['ASTRA','08','MP','T6'],evidence='Midpoints/cat/overlaps.csv and T6 prior/README.md. The two overlap IDs are distinct from the whole match to f108r.48. The ASTRA comparison reuses material.'),
    dict(id='spaces',sites=['f75v.41','f75v.44'],studies=['11'],evidence='T11/boundary/individual.csv and T11/new_doubles.csv. Alternative individual group divisions can join members of two components. Joined endpoint pairs reuse the same intermediate sites.')])
make('readings','Within-line main links by catalogue ID',source='passage-networks-11',join='Main scope A by width and unordered start pair in R09/input/pairs.csv. Nested widths kept. Original CSV fields are strings.',classification='For width 4 use overall. Unresolved takes precedence over known failure. For 5 and 6 use all_pass plus each reading status. Literal means unchanged at both sites across versions, not an exact match between partners.',links=x['links'])
make('sheets','Physical bifolios and comparators',source='passage-t6-bifolios',selection='Original CSV field values. Where mask exists retain all-mask rows only. inventory/sheets uses AB. Other scopes and policies kept separately. Assigned leaves follow metadata. No binding inspection.',interpretation='Across direct cases are maximal matches on assigned M and T pairs. B permits line turns. Literal support is stricter than an aligned approximate pass. Joint overlaps on a third leaf differ from direct comparisons. T-6 participated in selection. M follow-up held.',tables=x['tables'])
m=d['project_metadata']
make('integrity','Reconstruction of the approved parent',parent_sha256=h(b),parent_bytes=len(b),parent_roots=683,parent_metadata=copy.deepcopy(m),reconstruction='Remove the ten appended roots and restore project_metadata from parent_metadata. Write UTF-8 with indent 2, unescaped Unicode, original key order and one final LF.')
make('manifest','Senior v9.2 candidate release',navigation=nav,source_commit=s,parent='v9.1',root_count=693,new_root_ids=list(keys.values()),author_approval=False,canonical_installation=False,new_experiment=False,independent_scientific_vote=False)
make('validation','Mechanical checks',receipt='Validation.json',full_semantic_linter_run=False,scientific_rerun=False,canonical_installation=False)
make('registry','Root registry for the v9.2 candidate')
r=copy.deepcopy(d[prior])
r.update(d[R])
d[R]=r
r.update(supersedes=prior,version='1.55',object_count=len(d),formal_decision='Candidate only. Active authority remains v9.1.',live_root_registry=R,live_root_object_registry=R,live_integrity_record=keys['integrity'],live_release_manifest=keys['manifest'],live_release_validation_trace=keys['validation'],live_validation_trace=keys['validation'],candidate_navigation=nav)
r['artifact_metadata']['supersedes']=prior
r['routing_policy']['v9_1_note']='Historical v9.1 build labels are preserved. External activation receipt confirms installation of v9.1.'
r['routing_policy']['v9_2_note']='Only the candidate registry and release-control routes advance here. Baseline pointers are inherited. Read both supplements in candidate_navigation order. External authority remains v9.1.'
objs={v['object_id']:v for v in r['objects']}
for parent_id in d[prior]['candidate_navigation']['roots'].values():
    objs[parent_id].update(registry_view_status='INSTALLED_PARENT_RECORD',authority_class='RETAINED_V9_1',role='V9_1_RELEASE_RECORD')
objs[prior].update(registry_view_status='HISTORICAL_SUPERSEDED',authority_class='HISTORICAL_IMMUTABLE',role='HISTORICAL_SUPERSEDED_OBJECT',declared_successors=[R],successor=R)
r['supersession_edges'].append(dict(predecessor=prior,successor=R))
objs['project_metadata']['version']='9.2'
for k in keys.values():
    md=d[k]['artifact_metadata']
    objs[k]=dict(object_id=k,version=md['version'],status=status,registry_view_status='CANDIDATE_ONLY',retention_state='RETAIN',role=md['authoritative_role'],authority_class='CANDIDATE_ONLY',successor=None,declared_successors=[])
r['objects']=[objs[k] for k in sorted(objs)]
rules=m['authoritative_rules']
i,=[i for i,line in enumerate(rules) if line.startswith('Within this candidate use the v9.0 review')]
rules[i]='Read the v9.0 baseline and earlier dated treatments, then the v9.1 and v9.2 supplements in order. Older release statements retain their historical scope. External GitHub authority governs installation. v9.1 remains active.'
m.update(version='9.2',milestone='Senior v9.2 release candidate',revised=date,purpose='Reconcile 06–11, exact midpoints and physical bifolios across readings and shared evidence.',upload_recommendation_text='Preserve active v9.1 pending separate author approval and installation.')
m['upload_recommendation'].update(authoritative_live_compendium='voynich_project_compendium_v9.1.json',candidate=name,required_companion_files=['SHA256SUMS','Validation.json'])
m['current_scope'].update(milestone=m['milestone'],external_authoritative_version='9.1',candidate_navigation=nav,integrity_record=keys['integrity'],release_manifest=keys['manifest'],validation_trace=keys['validation'],root_object_registry=R)
m['merge_history'].append(dict(date=date,from_version='9.1',to_version='9.2',formal_decision=status,objects_added=list(keys.values()),parent_compendium_sha256=h(b),parent_root_count=683,no_new_experiment=True,junior_independent=True))
save('Candidate_Navigation.json',nav)
for key,fn in [('studies','Reconciliation'),('dependencies','Shared_Evidence'),('readings','Reading_Register'),('sheets','Physical_Bifolios')]:save(fn+'.json',d[keys[key]])
data=buf(d)
with zipfile.ZipFile(here/(name+'.zip'),'w') as z:
    zi=zipfile.ZipInfo(name,(2026,12,20,0,0,0))
    zi.create_system=3
    z.writestr(zi,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
save('Validation.json',dict(filename=name,sha256=h(data),bytes=len(data),root_count=len(d),parent_sha256=h(b),unchanged_inherited_roots=682,updated_inherited_root='project_metadata',new_roots=10,source_records=len(records),review_count=4,active='v9.1',activation=False,verification='python3 verify.py'))
(here/'SHA256SUMS').write_bytes(''.join(h(f.read_bytes())+'  '+f.relative_to(here).as_posix()+'\n' for f in sorted(here.rglob('*')) if f.is_file() and f.name!='SHA256SUMS' and '__pycache__' not in f.parts).encode())
