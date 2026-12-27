"""Build the Senior v9.3 candidate from the approved v9.2 ZIP or exact extracted member.
Run only in a fresh copy. No network access, installation, study execution or approval."""
import sys,hashlib,json,copy,zipfile,csv,io
from pathlib import Path
if not __debug__:raise SystemExit('Assertions must be enabled')
D=Path(__file__).resolve().parent
h=lambda b:hashlib.sha256(b).hexdigest()
def enc(d):return (json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode()
def save(name,d):(D/name).write_bytes(enc(d))
def pairs(items):
 assert len(items)==len(dict(items))
 return dict(items)
def read(name):return json.loads((D/name).read_bytes(),object_pairs_hook=pairs)
def rows(name):return list(csv.DictReader((D/name).open(encoding='utf-8-sig',newline='')))
def text(name):return (D/name).read_text(encoding='utf8')
p=Path(sys.argv[1])
if zipfile.is_zipfile(p):
 with zipfile.ZipFile(p)as z:b=z.read('voynich_project_compendium_v9.2_CANDIDATE.json')
else:b=p.read_bytes()
assert h(b)=='ac9a194331fba24a95d0d48c6a21b279e01954d68cf8ff47155f7185e395d52e'
d=json.loads(b,object_pairs_hook=pairs)
assert len(d)==693 and enc(d)==b
meta=d['project_metadata'];old='root_object_registry_v1_55';reg='root_object_registry_v1_56'
status='RELEASE_CANDIDATE_PENDING_AUTHOR_APPROVAL';date='2026-12-21'
name='voynich_project_compendium_v9.3_CANDIDATE.json'
ids=dict(view='senior_v9_3_scientific_supplement_v0_1',studies='senior_post_v9_2_reconciliation_v0_1',review='senior_v9_3_independent_reassessment_v0_1',crosswalk='senior_v9_3_question_claim_crosswalk_v0_1',dependencies='senior_v9_3_shared_evidence_v0_1',photographs='senior_v9_3_photographic_observations_v0_1',negatives='senior_v9_3_negative_results_v0_1',integrity='integrity_v9_3_v0_1',manifest='v9_3_release_manifest_v0_1',validation='v9_3_validation_v0_1',registry=reg)
prior=d[old]['candidate_navigation']
src=read('Sources.json');studies=src['studies']
assert len(studies)==11 and src['commit']=='d0c63c6713ed9441f9643a6dbae8650b55a1f6ed'
hold=['Study 17','Another reconstruction investigation','Successive-line investigation','Separate olchedy census','Wider spacing design','Option A','Experiment 01','25,140-pair design']
nav=dict(version='v9.3',candidate_only=True,active='v9.2',parent='v9.2',status=status,author_approval=False,installed=False,junior_independent=True,held=hold,closed=['Physical Boundary'],completed_after_parent=list(studies),scope='All eleven investigations are complete. Earlier holds on the character search and Quire M are historical. Archived labels do not alter external authority. No study or installation is authorised by this candidate.',source_commit=src['commit'],authority=src['authority']['path'],active_receipt=src['receipt']['path'],corpus=name,roots=ids,baseline=prior['baseline'],read_order=prior['read_order']+[ids['view']],package='SCIENTIFIC_QUESTION_RECONCILIATION/02_RELEASE_CANDIDATE/v9.3/')
def add(k,title,**content):
 rid=ids[k];assert rid not in d
 md=dict(project='Voynich Manuscript Research Project',title=title,study_id=rid,created=date,version='1.56'if rid==reg else '0.1',status=status,authoritative_role='COMPLETE_CANDIDATE_INDEX' if rid==reg else 'CANDIDATE_'+k.upper())
 d[rid]=dict(artifact_metadata=md,status=status,candidate_only=True,automatic_successor_authorized=False,junior_independent=True,**content)
add('view','What repeats, and what lets us find it?',read_with=prior['read_order'],markdown=text('SYNTHESIS.md'),held=hold,closed=nav['closed'],scientific_vote=False)
add('studies','Eleven investigations since v9.2',sources=src,independent_study_count_inferred=False,source_note='Git objects are from the pre-candidate revision. A joined SHA-256 describes the archive after ordered concatenation. Earlier source notes retain their historical status.')
add('review','Independent scientific reassessment and challenge',primary=text('science/Reassessment.md'),challenge=text('critique/Challenges.md'),recount=read('science/recount.json'),scope='Separate AI reviews of archived data and inference. A later independent review of these exact candidate bytes is external to this object.')
x=read('reconcile/Crosswalk.json')
assert (len(x['questions']),len(x['claims']),x['summary']['dispositions_changed'])==(398,56,0)
add('crosswalk','Reconciliation with historical questions and treatments',crosswalk=x)
ev=read('evidence/Shared_Evidence.json')
photos=rows('photoneg/Photographic_Observations.csv');neg=rows('photoneg/Negative_Results.csv')
assert len(photos)==1572 and len(neg)>0 and ev['totals']['records']==58615
idx={k:dict(title=v['entry']['title'],series=[s['code'] for s in ev['series'] if s['study']==k],photographs=[i['observation_id']for i in photos if i['study_id']==k],negative_results=[i['finding_id']for i in neg if i['study_id']==k],findings=[i['id']for i in x['findings'].values()if i['study_id']==k])for k,v in studies.items()}
granular={str(f.relative_to(D)):h(f.read_bytes())for f in sorted((D/'evidence').glob('*.csv.gz'))}
add('dependencies','Shared material, source records and line footprint',by_study=idx,register=ev,lines=read('evidence/Lines.json'),external_detail_sha256=granular,guide=text('evidence/README.md'),reference_scope='Each series has explicit inclusion rules. No row count is an independent sample size. The 37 belongs to the 198. The 57 and 43 remain separate.')
add('photographs','Photographic observations and image reuse',records=photos,source_index=rows('photoneg/Sources.csv'),scope='Recorded observations from existing scans. Coordinates and TIFF digests support joins. No new measurements or transcription changes.')
add('negatives','Negative results and limits',records=neg,decision='IPR-1 INCONCLUSIVE. Local spacing contrasts and recognition survive. Independent passage retrieval remains unestablished.',scope='No conversion of inadequate coverage, low power or unresolved readings into evidence of absence.')
add('integrity','Exact parent reconstruction',parent_sha256=h(b),parent_bytes=len(b),parent_roots=693,parent_metadata=copy.deepcopy(meta),reconstruction='Remove the eleven appended roots, restore project_metadata with parent_metadata, serialize UTF-8 indent 2, unescaped Unicode, preserve order and append one LF.')
add('manifest','Release manifest',navigation=nav,source_commit=src['commit'],parent='v9.2',root_count=693+len(ids),new_root_ids=list(ids.values()),author_approval=False,canonical_installation=False,new_experiment=False,independent_scientific_vote=False)
add('validation','Mechanical validation scope',receipt='Validation.json',full_semantic_linter_run=False,scientific_rerun=False,canonical_installation=False)
add('registry','Root registry for the v9.3 candidate')
r=copy.deepcopy(d[old]);r.update(d[reg]);d[reg]=r
r.update(supersedes=old,version='1.56',object_count=len(d),formal_decision='Candidate only. Senior v9.2 remains active pending separate approval and verified installation.',live_root_registry=reg,live_root_object_registry=reg,live_integrity_record=ids['integrity'],live_release_manifest=ids['manifest'],live_release_validation_trace=ids['validation'],live_validation_trace=ids['validation'],candidate_navigation=nav)
r['artifact_metadata']['supersedes']=old
r['routing_policy'].update(v9_2_note='Retained approved parent, including original candidate wording. External v2.2 confirms v9.2 activation.',v9_3_note='The inherited live_navigation root describes the earlier programme, including its historical pause. The historical v8.8.48 profile does not validate this candidate. Read candidate_navigation in order. Historical pointers keep their own scope. Use the candidate register for all eleven additions. No change to Senior v9.2.')
objs={v['object_id']:v for v in r['objects']}
for rid in prior['roots'].values():
 objs[rid].update(registry_view_status='INSTALLED_PARENT_RECORD',authority_class='RETAINED_V9_2',role='V9_2_RELEASE_RECORD')
objs[old].update(registry_view_status='HISTORICAL_SUPERSEDED',authority_class='HISTORICAL_IMMUTABLE',role='HISTORICAL_SUPERSEDED_OBJECT',declared_successors=[reg],successor=reg)
r['supersession_edges'].append(dict(predecessor=old,successor=reg))
objs['project_metadata']['version']='9.3'
for rid in ids.values():
 md=d[rid]['artifact_metadata']
 objs[rid]=dict(object_id=rid,version=md['version'],status=status,registry_view_status='CANDIDATE_ONLY',retention_state='RETAIN',role=md['authoritative_role'],authority_class='CANDIDATE_ONLY',successor=None,declared_successors=[])
r['objects']=[objs[k]for k in sorted(objs)]
assert set(objs)==set(d)
rules=meta['authoritative_rules']
i,=[i for i,a in enumerate(rules)if a.startswith('Read the v9.0 baseline')]
rules[i]='Read v9.0 then the v9.1, v9.2 and proposed v9.3 supplements in order. Older rulings retain their dated scope. External authority governs activation. Senior v9.2 remains active.'
meta.update(version='9.3',milestone='Senior v9.3 release candidate',revised=date,purpose='Reconcile eleven investigations and trace overlapping passages, physical intervals and predictive limitations.',upload_recommendation_text='Preserve v9.2 pending separate author approval and verified installation.')
meta['upload_recommendation'].update(authoritative_live_compendium=src['parent']['path'],authoritative_member='voynich_project_compendium_v9.2_CANDIDATE.json',candidate=name,required_companion_files=['SHA256SUMS','Validation.json','Shared_Evidence.json','reviews/Activation.md',*granular])
meta['current_scope'].update(senior_status='ACTIVE',authority_scope='Senior v9.2 under external authority v2.2 only. Candidate v9.3 pending author approval. Earlier programme pauses and the inherited v8.8.50 navigation apply to their dated scope.',validation_profile='v9_3_candidate_inheritance_reconciliation_and_dependency_audit',external_authority_record=nav['authority'],active_research_organization='Start with external START_HERE.json, compare the active release with subsequent registered findings, then follow candidate_navigation for this proposal.',milestone=meta['milestone'],external_authoritative_version='9.2',candidate_navigation=nav,integrity_record=ids['integrity'],release_manifest=ids['manifest'],validation_trace=ids['validation'],root_object_registry=reg)
meta['merge_history'].append(dict(date=date,from_version='9.2',to_version='9.3',formal_decision=status,objects_added=list(ids.values()),parent_compendium_sha256=h(b),parent_root_count=693,no_new_experiment=True,junior_independent=True))
save('Candidate_Navigation.json',nav)
save('Scientific_View_v9.3_CANDIDATE.json',dict(version='v9.3',status=status,navigation=nav,ordered_views=[d[k] for k in nav['read_order']],held=hold,reading_note='Earlier release flags, holds and task directions are historical. The final view and candidate navigation describe the proposal.'))
save('Reconciliation.json',dict(studies=studies,summary=x['summary'],crosswalk='reconcile/Crosswalk.json',findings=x['findings'],source_commit=src['commit']))
save('Shared_Evidence.json',dict(by_study=idx,totals=ev['totals'],photographic_observations=len(photos),negative_results=len(neg),line_index='evidence/Lines.json',series='evidence/Shared_Evidence.json',photographs='photoneg/Photographic_Observations.csv',limits='photoneg/Negative_Results.csv',findings='reconcile/Crosswalk.json',detail_sha256=granular))
data=enc(d)
with zipfile.ZipFile(D/(name+'.zip'),'w')as z:
 zi=zipfile.ZipInfo(name,(2026,12,21,0,0,0));zi.create_system=3
 z.writestr(zi,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
save('Validation.json',dict(filename=name,sha256=h(data),bytes=len(data),zip_sha256=h((D/(name+'.zip')).read_bytes()),root_count=len(d),parent_sha256=h(b),unchanged_inherited_roots=692,updated_inherited_root='project_metadata',new_roots=len(ids),source_commit=src['commit'],active='v9.2',activation=False,independent_experiments=0,verification='python3 -B verify.py'))
