"""Deterministic v9.0 reconstruction. Python 3.10+, standard library.
python build.py REPOSITORY OUTPUT_DIRECTORY   (use --staged for short source paths)
Reads the exact base inputs listed in Sources.json. Writes no live repository path.
"""
from pathlib import Path
import sys, json, csv, re, hashlib, copy, io, zipfile, argparse
from collections import defaultdict, Counter
if not __debug__: raise RuntimeError('Checks require assertions')
args=argparse.ArgumentParser(description=__doc__)
args.add_argument('source',type=Path)
args.add_argument('out',type=Path)
args.add_argument('--staged',action='store_true')
opt=args.parse_args()
here=Path(__file__).resolve().parent
out=opt.out.resolve()
if out==here or out==opt.source.resolve() or 'CURRENT' in out.parts: raise ValueError('Use a separate output directory')
out.mkdir(exist_ok=True,parents=True)
def plain(o):return (json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode()
def write(n,o): (out/n).write_bytes(plain(o))
def h(b):return hashlib.sha256(b).hexdigest()
def oid(b):return hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
def unique(pairs):
    d=dict(pairs)
    if len(d)!=len(pairs):raise ValueError('duplicate key')
    return d
def read(b):return json.loads(b,object_pairs_hook=unique)
S=read((here/'Sources.json').read_bytes())
ed=read((here/'Editorial.json').read_bytes())
raw={}
for k,info in S['inputs'].items():
    b=(opt.source/(k if opt.staged else info['path'])).read_bytes()
    assert (len(b),oid(b),h(b))==(info['bytes'],info['git_blob_sha1'],info['sha256']),k
    raw[k]=b
def table(k):return list(csv.DictReader(io.StringIO(raw[k].decode('utf-8-sig'))))
def keyed(k):
    t=table(k)
    z={r['id']:r for r in t}
    assert len(z)==len(t)
    return z
for line in raw['elder/SHA256SUMS'].decode().splitlines():
    sha,filename=line.split('  ',1)
    if 'elder/'+filename in raw:assert h(raw['elder/'+filename])==sha
base=read(raw['parent.json'])
assert h(raw['parent.json'])=='9ad1c31c2a4c1bcc567c865dfb2b78fb8b3da3d8e3517cd33f0c13783d773ce6'
assert len(base)==665
auth=read(raw['nav/CURRENT_AUTHORITY_v1.9_2026-12-14.json'])['current_authority']
nav=read(raw['nav/START_HERE.json'])
assert auth==nav['CURRENT_RELEASE'] and auth['version']=='v8.8.50'
assert auth['git_blob_sha1']==oid(raw['parent.json'])
parent={k:auth[k] for k in ['version','repository','authoritative_corpus','sha256','git_blob_sha1','bytes','root_count']}
previous=nav['CURRENT_SCIENTIFIC_ROOTS']
v0,q0,a0,r0=[previous[k] for k in ['current_view','question_register','active_state','root_registry']]
assert base[v0]==read(raw['old/Candidate_Scientific_View.json'])
assert base[q0]==read(raw['old/Question_Register.json'])
assert base[q0]['recovery']==read(raw['old/Recovery_Register.json'])
date='2026-12-16'
status='RELEASE_CANDIDATE_PENDING_AUTHOR_APPROVAL'
pause='PAUSED_PENDING_NEW_EVIDENCE'
fn='voynich_project_compendium_v9.0.json'
title='v9.0 — Open Scientific Reconnaissance and independent reassessment'
E='senior_open_scientific_reconnaissance_v1_0'
I='senior_independent_reassessment_before_v9_0_v1_0'
F='senior_historical_equivalence_by_task_v0_1'
Q='scientific_question_reconciliation_v1_3'
V='senior_postfreeze_current_scientific_view_v0_5'
A='active_research_state_v1_80'
J='integrity_v9_0_reconnaissance_v0_1'
L='v9_0_reconnaissance_release_manifest_v0_1'
T='reconnaissance_validation_v9_0_v0_1'
R='root_object_registry_v1_53'
added=[E,I,F,Q,V,A,J,L,T,R]
replace={q0:Q,v0:V,a0:A,base[r0]['live_integrity_record']:J,base[r0]['live_release_manifest']:L,base[r0]['live_release_validation_trace']:T,r0:R}
prior={v:k for k,v in replace.items()}
assert not set(base)&set(added)
def meta(k,v,label,role):
    a=dict(project='Voynich Manuscript Research Project',title=label,study_id=k,created=date,version=v,status=status,authoritative_role=role)
    if k in prior:a['supersedes']=prior[k]
    return a
def rec(k,v,label,role):
    return dict(artifact_metadata=meta(k,v,label,role),status=status,candidate_only=True,senior_status=pause,junior_independent=True,automatic_successor_authorized=False)
def rel(s):
    for old,new in replace.items():
        if s==old or s.startswith(old+'.'):return new+s[len(old):]
    return s
def reroute(x):
    if isinstance(x,str):return rel(x)
    if isinstance(x,list):return [reroute(y) for y in x]
    if isinstance(x,dict):return {k:reroute(y) for k,y in x.items()}
    return x
d=dict(base)
orig=keyed('synth/CLAIMS.csv')
elder=keyed('elder/Reconciliation_56.csv')
dec=keyed('c10/DECISIONS.csv')
six=keyed('elder/Continuation_10_Review.csv')
routes=keyed('synth/ROUTES.csv')
assert set(orig)==set(elder)==set(dec)==set(ed['cases']) and len(elder)==56
assert set(six)=={k for k,x in orig.items() if x['actionable']=='True'}=={'H02','S02','T04','T07','T09','Z07'}
assert set(routes)=={x['id'] for x in base[q0]['recovery']['routes']} and len(routes)==28
ranks=table('elder/Strongest_Findings.csv')
relations=keyed('elder/Relationships.csv')
assert len(ranks)==8 and len(relations)==16
links=set()
def targets(url):
    prefix='https://github.com/'+S['repository']+'/blob/'+S['research_commit']+'/'
    urls=[t.strip() for t in url.split(';') if t.strip()]
    for t in urls:
        assert t.startswith(prefix),t
        links.add(t[len(prefix):].split('#')[0])
    return urls
for x in ranks+list(relations.values())+list(six.values()):targets(x['source'])
ref=defaultdict(list)
cases={}
for k,p in orig.items():
    e,b=elder[k],dec[k]
    assert e['consolidation_assessment']==p['assessment']==b['parent_assessment_09']
    assert e['consolidation_result']==p['result']
    assert e['related_prior_questions']==p['related_questions']==b['related_senior']
    assert set(ed['cases'][k])=={'witness','finding','limit','alternative'} and all(ed['cases'][k].values())
    qids=re.findall(r'r\d+',p['related_questions'])
    for qid in qids:ref[qid].append(k)
    case=dict(topic=p['topic'],heading=ed['headings'].get(k,p['claim']),
        **ed['cases'][k],review_judgment=e['independent_judgment'],action=e['recommended_action'],dependencies=e['dependencies'],
        related_questions=qids,sources=targets(e['pinned_sources']),extend_if=b['reopen_or_extend_if'] if k in six else e['next_discriminator'],
        prior_disposition=p['assessment'],review_record=I+'.claims.'+k)
    if k in six:
        case.update(comparison_10=b['comparison_10'],closure=six[k]['independent_disposition'],scope=six[k]['correction_and_remaining_question'])
        case['sources']=list(dict.fromkeys(case['sources']+[six[k]['source']]))
    prefix='https://github.com/'+S['repository']+'/blob/'+S['research_commit']+'/SCIENTIFIC_REASSESSMENT/OPEN_SCIENTIFIC_RECONNAISSANCE/'
    case['sources']=list(dict.fromkeys(case['sources']+[prefix+ref_path for ref_path in p['sources'].split(', ')]))
    cases[k]=case
assert links==set(S['linked_sources']) and len(links)==88
all_targets={url.split(S['research_commit']+'/')[1].split('#')[0] for item in cases.values() for url in item['sources']}
assert all_targets|links==links|set(S['supplemental_links']) and len(all_targets|links)==95
assert len(ref)==54 and sum(map(len,ref.values()))==85 and set(ref)<=set(base[q0]['records'])
assert sum(bool(x['related_questions']) for x in cases.values())==44
witnesses=[]
for line in raw['synth/DEPENDENCIES.md'].decode().splitlines():
    if line.startswith('## Additional'):break
    if line.startswith('| ['):
        cell,uses,note=[s.strip() for s in line.strip('|').split('|')]
        ids=re.findall(r'\b[HSPRZT]\d\d\b',uses)
        assert set(ids)<=cases.keys()
        witnesses.append(dict(witness=cell.split(']')[0][1:],claims=ids,original_uses=uses,historical_note=note))
root='SCIENTIFIC_REASSESSMENT/OPEN_SCIENTIFIC_RECONNAISSANCE/'
reports=[root+'README.md']+[root+f'CONTINUATION_{i:02}/README.md' for i in range(1,11)]
manifest={x['repository_path']:x for x in table('elder/Source_Manifest.csv')}
assert len(manifest)==400 and all(p in manifest for p in reports)
assert all(manifest[p]['git_blob_sha1']==S['linked_sources'][p] for p in links&manifest.keys())
assert len(links&manifest.keys())==86
d[E]=rec(E,'1.0','Open Scientific Reconnaissance through Continuation 10','SOURCE_LINKED_EXPLORATORY_EVIDENCE')
d[E].update(source_commit=S['research_commit'],reports=[manifest[p] for p in reports],review_root=I,
    scope='The 56 entries are overlapping claims and controls. The six C10 comparisons are nested. Use each finding with its limits and alternatives. Source settings and transcriptions can describe the same ink.',
    claims=cases,comparisons={k:dec[k] for k in six},prior_claim_register=orig,prior_worklist_status='Historical through 09. All six comparisons were attempted in 10. Use claims[*].extend_if for subsequent opportunities.',
    shared_witnesses_through_09=witnesses,shared_supports_10=table('c10/shared.csv'),route_context_through_09=routes,
    dependency_rule='An observed association across tasks does not supply an additional independent witness. Route links and direct question links are separate editorial mappings. Use the six C10 limits before earlier route notes.',
    new_experiment_by_integration=False,independent_scientific_vote_by_integration=False)
d[I]=rec(I,'1.0','Independent scientific reassessment before v9.0','INDEPENDENT_INTERPRETATION_AND_VERIFICATION_RECORD')
d[I].update(review_commit=S['base_commit'],reviewed_commit=S['research_commit'],source=S['inputs']['elder/README.md'],
    scope='Preserved AI review, including original titles and older discriminator wording. The six through-09 comparisons have since been attempted. Review files supply interpretation and bounded verification of existing evidence.',
    claims=elder,continuation_10=six,ranked_findings=ranks,relationships=relations,
    recommendation='Qualified consolidation as an evidence base. Multiple local connections survive. A universal coordinating mechanism remains unproved.',
    verification=S['inputs']['elder/Methods_and_Verification.md'],original_manifest=S['inputs']['elder/Source_Manifest.csv'],
    human_palaeographic_validation=False,inputs=S['inputs'],linked_source_blobs={**S['linked_sources'],**S['supplemental_links']})
d[F]=rec(F,'0.1','Which differences are tolerable for which task?','SCIENTIFIC_QUESTION_REFINEMENT_AND_UNCOMMISSIONED_OPPORTUNITIES')
d[F].update(**ed['framework'],discussion_basis=base['project_metadata']['current_scope']['historical_equivalence_red_thread'],
    route='3-06',new_audit_rows=0,execution_authorized=False,earlier_priorities=nav['CURRENT_RESEARCH_PRIORITIES']['order'],
    order_scope='Five proposals in review order. No change to inherited route priority or activation. Occupied extent is distinct from available room.',
    source=S['inputs']['elder/Unresolved_Opportunities.md'])
q=d[Q]=copy.deepcopy(base[q0])
q.update(artifact_metadata=meta(Q,'1.3','Scientific questions with reconnaissance links','RETROSPECTIVE_SCOPE_AND_QUESTION_INDEX'),previous_register=q0,
    reading_order=reroute(q['reading_order']),reconnaissance=dict(root=E,review=I,framework=F,
    rule='Topical links only. No audit verdict, dated answer or execution status is changed. The six new dispositions apply to the narrower comparisons. Route-level associations have separate scope.',
    direct_questions=dict(ref),route_claims={k:re.findall(r'\b[HSPRZT]\d\d\b',x['related_entries']) for k,x in routes.items()},
    unlinked_claims=[k for k,x in cases.items() if not x['related_questions']]))
for k,values in ref.items():q['records'][k]['related_reconnaissance_claims']=values
q['reading_order'].insert(1,E+'.claims')
q['dependency_review']['reconnaissance_overlay']=dict(root=E,shared_cases='shared_witnesses_through_09',paired_supports='shared_supports_10',relationships=I+'.relationships',propagation='No inferred edges or changes to the inherited graph. Review direct links and reused physical sites before drawing downstream conclusions.')
v=d[V]=copy.deepcopy(base[v0])
v.update(artifact_metadata=meta(V,'0.5','Scientific reading through Continuation 10 and independent review','SCIENTIFIC_INTERPRETATION_CANDIDATE'),previous_scientific_view=v0,question_register=Q,
    reading_precedence='Read each inherited result with its treatment and v9_review. Use the current claim readings with their alternatives. Earlier thresholds and historical verdicts stand. Repeated analyses have no extra evidential weight.',
    reconnaissance=E,independent_review=I,task_question=F,ranked_evidence=ranks,working_accounts=ed['framework']['models'],
    boundary='A change of spacing is compatible with repeated order. Neither semantic equivalence nor a shared encoding operation follows. No study family has been promoted by this merge.')
for x in v['summary']:
    x['v9_review']=ed['topics'][x['id']]
    assert set(x['v9_review']['related_claims'])<=cases.keys()
a=d[A]=copy.deepcopy(base[a0])
a.update(artifact_metadata=meta(A,'1.80','Candidate navigation for v9.0','CANDIDATE_NAVIGATION'),version='1.80',supersedes=a0,
    authority='Candidate only. The detached GitHub authority for v8.8.50 remains live pending separate approval and verified activation.',
    authority_rule='For v9.0 read the task-specific scope and claim limits together with the dated scientific view. '+a['authority_rule'],
    current_scientific_view=V,scientific_question_reconciliation=Q,open_reconnaissance=E,independent_review=I,equivalence_by_task=F,
    question_navigation=reroute(a['question_navigation']),postfreeze_evidence_navigation=reroute(a['postfreeze_evidence_navigation']),
    question_closeout_note='All 398 assessments and 49 dated answers remain. The 85 topical links to 54 questions are navigation. Three C10 comparisons answered narrow questions. Z07 remains partial, H02 undecided before ch and the T04 finite screen exhausted.',
    research_priorities=F+'.earlier_priorities',proposals=F+'.opportunities')
a['question_navigation'].update(read_first=[V,E,Q,I,F]+a['recovery_batches'],equivalence_anchors=ed['framework']['anchors'])
a['postfreeze_evidence_navigation'].update(date_through=date,review_date=date,installation_condition=a['authority'],reconnaissance=E,independent_reassessment=I,equivalence_by_task=F)
d[J]=rec(J,'0.1','Source and preservation record','RELEASE_PROVENANCE')
d[J].update(parent=parent,source_commit=S['base_commit'],editorial_sha256=h((here/'Editorial.json').read_bytes()),sources_sha256=h((here/'Sources.json').read_bytes()),new_root_ids=added,
    preservation_rule='Only project_metadata changes among inherited roots. All 106 inherited merge entries remain. The original dependency graph, prior recovery studies and prior interpretations stay in place.',
    supersession=replace,canonical_installation=False)
d[L]=rec(L,'0.1','v9.0 candidate release manifest','RELEASE_PROVENANCE')
d[L].update(parent=parent,release=dict(version='9.0',filename=fn,title=title,root_count=len(base)+len(added)),new_root_ids=added,
    integrity_record=J,validation_trace=T,author_approval=False,canonical_installation=False,new_experiment=False,new_independent_vote_from_merge=False)
checks=['Parent bytes, Git identity and authority','All versioned input files','Unchanged inherited roots and merge records','All 398 rows, 49 dated updates and 28 routes','56 case treatments and 85 topical links','Six C10 scope decisions and eight clusters','16 prior topics and 16 relationships','Registry coverage and navigation','Graph and graphical navigation unchanged','Pause, nonactivation and five uncommissioned proposals','JSON roundtrip and ZIP member']
d[T]=rec(T,'0.1','Mechanical validation scope for v9.0','RELEASE_PROVENANCE')
d[T].update(checks=checks,receipt=fn[:-5]+'_validation.json',full_semantic_linter_run=False,whole_semantic_linter_pass_claimed=False,scientific_rerun=False,canonical_installation=False)
reg=d[R]=copy.deepcopy(base[r0])
reg.update(artifact_metadata=meta(R,'1.53','Root registry for v9.0','COMPLETE_CANDIDATE_INDEX'),supersedes=r0,version='1.53',object_count=len(d),
    formal_decision=f'{len(d)} roots indexed for candidate review. Candidate pointers have no external activation effect.',
    live_open_reconnaissance=E,live_independent_reassessment=I,live_task_equivalence=F)
for k,x in list(reg.items()):
    if k.startswith('live_'):reg[k]=rel(x)
reg['routing_policy']['v9_0_note']='Earlier version notes describe their original builds. The candidate routes to the 0.5 scientific view, 1.3 question register and 1.80 navigation. At build time v8.8.50 remains externally active.'
objs={x['object_id']:x for x in reg['objects']}
objs['project_metadata']['version']='9.0'
for old,new in replace.items():
    row=objs[old]
    assert row['declared_successors']==[]
    row.update(registry_view_status='HISTORICAL_SUPERSEDED',authority_class='HISTORICAL_IMMUTABLE',role='HISTORICAL_SUPERSEDED_OBJECT',declared_successors=[new],successor=new)
    reg['supersession_edges'].append(dict(predecessor=old,successor=new))
for k in added:
    md=d[k]['artifact_metadata']
    objs[k]=dict(object_id=k,version=md['version'],status=status,registry_view_status='CANDIDATE_ONLY',retention_state='RETAIN',role=md['authoritative_role'],authority_class='CANDIDATE_ONLY',successor=None,declared_successors=[])
reg['objects']=[objs[k] for k in sorted(objs)]
m=d['project_metadata']=copy.deepcopy(base['project_metadata'])
m.update(version='9.0',milestone=title+' candidate',revised=date,purpose='Integrate the reconnaissance through 10 and its independent reassessment while preserving the original evidence, decisions, dependencies and scientific pause.',
    upload_recommendation_text='Review candidate only. Retain the activated v8.8.50 corpus pending a separate decision.')
m['upload_recommendation'].update(authoritative_live_compendium=Path(auth['authoritative_corpus']).name,candidate=fn,required_companion_files=[fn+'.sha256',fn[:-5]+'_validation.json'])
m['authoritative_rules'].append('Within this candidate use the v9.0 review with the earlier dated treatments. Earlier release notes and activation statements retain their historical scope. Detached GitHub authority governs installation.')
c=m['current_scope']
for k,x in list(c.items()):
    if isinstance(x,str):c[k]=rel(x)
c.update(milestone=m['milestone'],external_authoritative_version='8.8.50',open_reconnaissance=E,independent_reassessment=I,equivalence_by_task=F,
    postfreeze_evidence_roots=[previous[x] for x in ['october_evidence','november_corrections','later_research','external_evidence_reconciliation','december_08_research_evidence','recovery_batch1','recovery_batch2']]+[E,I,F,V,Q])
m['merge_history'].append(dict(date=date,from_version='8.8.50',to_version='9.0',integration_type='OPEN_SCIENTIFIC_RECONNAISSANCE_THROUGH_10_AND_INDEPENDENT_REASSESSMENT',
    formal_decision=status,objects_added=added,parent_compendium_sha256=parent['sha256'],parent_root_count=len(base),no_new_experiment=True,senior_pause_retained=True,junior_independent=True,
    release_review_scope='Author authorized candidate construction. Activation, release approval and further research remain separate.'))
assert len(d)==675 and list(d)[-10:]==added
assert len(m['merge_history'])==107 and m['merge_history'][:-1]==base['project_metadata']['merge_history']
assert set(objs)==set(d) and all(x in d for k,x in reg.items() if k.startswith('live_'))
assert reg['live_root_registry']==reg['live_root_object_registry']==R
assert c['integrity_record']==J and c['release_manifest']==L and c['validation_trace']==T and c['active_research_state']==A and c['root_object_registry']==R
assert c['postfreeze_current_scientific_view']==reg['live_postfreeze_current_scientific_view']==a['current_scientific_view']==V
assert c['scientific_question_reconciliation']==reg['live_scientific_question_reconciliation']==a['scientific_question_reconciliation']==Q
assert a['graphical_navigation']==base[a0]['graphical_navigation'] and a['specific_experiment_activated']==False
assert all(d[k]['senior_status']==pause and d[k]['automatic_successor_authorized']==False for k in [E,I,F,V,Q,A,L])
assert q['records'].keys()==base[q0]['records'].keys() and len(q['records'])==398
assert all({n:y for n,y in x.items() if n!='related_reconnaissance_claims'}==base[q0]['records'][k] for k,x in q['records'].items())
assert sum('current_recovery' in x for x in q['records'].values())==49 and q['recovery']==base[q0]['recovery']
assert all(set(x['links'])<=cases.keys() for x in d[F]['tasks'])
assert all(set(x['witnesses'])<=cases.keys() for x in d[F]['opportunities'])
assert all(set(x)<=cases.keys() for x in q['reconnaissance']['route_claims'].values())
assert len(v['summary'])==16 and len(d[F]['opportunities'])==5 and not d[F]['execution_authorized']
assert all(x in q['records'] for x in d[F]['anchors'])
assert len(d[E]['shared_supports_10'])==14
graph=d[previous['dependency_graph']]
assert len(graph['nodes'])==97 and len(graph['edges'])==134
buf=plain(d)
j=read(buf)
assert j==d and all(j[k]==base[k] for k in base if k!='project_metadata')
del j
(out/fn).write_bytes(buf)
(out/(fn+'.sha256')).write_text(h(buf)+'  '+fn+'\n',encoding='utf8')
z=out/(fn+'.zip')
member=zipfile.ZipInfo(fn,(2026,12,16,0,0,0))
member.create_system=3
member.external_attr=0o100644<<16
with zipfile.ZipFile(z,'w') as zp:zp.writestr(member,buf,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
with zipfile.ZipFile(z) as zp:assert zp.namelist()==[fn] and zp.read(fn)==buf
for n,record in [('Candidate_Scientific_View',v),('Question_Register',q),('Recovery_Register',q['recovery']),('Research_Opportunities',d[F]),('Reconnaissance',d[E]),('Independent_Review',d[I])]:
    write(n+'.json',record)
write('Candidate_Navigation.json',dict(version='v9.0',status=status,live_at_build='v8.8.50',corpus=fn,senior_status=pause,junior_independent=True,authorization='Candidate construction only',roots=dict(view=V,active_state=A,registry=R,claims=E,independent_review=I,equivalence=F,questions=Q,recovery=Q+'.recovery',dependency_notes=Q+'.dependency_review',graph=previous['dependency_graph'],graphical_navigation=A+'.graphical_navigation',integrity=J,release=L,validation=T),read_first=a['question_navigation']['read_first']))
receipt=dict(filename=fn,bytes=len(buf),sha256=h(buf),git_blob_sha1=oid(buf),root_count=len(d),parent=parent,
    source_commit=S['base_commit'],new_roots=added,unchanged_nonmetadata_roots=len(base)-1,historical_merge_history_rows_preserved=len(m['merge_history'])-1,
    status='PASS_SCOPED_MECHANICAL_CHECKS_ONLY',release=status,senior_status=pause,junior_independent=True,canonical_installation=False,scientific_rerun=False,full_semantic_linter_run=False,
    checks=[dict(check=k,result='PASS') for k in checks],scope='Identity, coverage, reference, preservation and serialization checks. No new manuscript scoring, historical adjudication, human palaeographic validation or full semantic linter pass.')
write(fn[:-5]+'_validation.json',receipt)
print(len(buf),h(buf),oid(buf),len(d),'roots, ZIP bytes',z.stat().st_size)
