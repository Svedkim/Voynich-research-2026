#!/usr/bin/env python3
"""Build v8.8.50 from the unaltered v8.8.49 parent and Recovery_Batch_II.json.
Python 3.9+ with assertions enabled. Offline reconciliation only.
"""
import argparse, copy, hashlib, json, pathlib

if not __debug__:
    raise SystemExit('Run without -O')
DATE='2026-12-14'
STATUS='RELEASE_CANDIDATE_PENDING_AUTHOR_APPROVAL'
PAUSE='PAUSED_PENDING_NEW_EVIDENCE'
E1='senior_scientific_recovery_batch1_evidence_v0_1'
E='senior_scientific_recovery_batch2_evidence_v0_1'
Q='scientific_question_reconciliation_v1_2'
V='senior_postfreeze_current_scientific_view_v0_4'
A='active_research_state_v1_79'
I='integrity_v8_8_50_scientific_recovery_batch2_v0_1'
M='v8_8_50_scientific_recovery_batch2_release_manifest_v0_1'
C='scientific_recovery_batch2_validation_v8_8_50_v0_1'
R='root_object_registry_v1_52'
NEW=[E,Q,V,A,I,M,C,R]
OLD=['scientific_question_reconciliation_v1_1','senior_postfreeze_current_scientific_view_v0_3','active_research_state_v1_78','integrity_v8_8_49_scientific_recovery_batch1_v0_1','v8_8_49_scientific_recovery_batch1_release_manifest_v0_1','scientific_recovery_batch1_validation_v8_8_49_v0_1','root_object_registry_v1_51']
SUC=dict(zip(OLD,NEW[1:]))
ROLES=dict(zip(NEW,['SOURCE_LINKED_RECOVERY_EVIDENCE','RETROSPECTIVE_SCOPE_AND_QUESTION_INDEX','SCIENTIFIC_INTERPRETATION_CANDIDATE','CANDIDATE_NAVIGATION','RELEASE_PROVENANCE','RELEASE_PROVENANCE','RELEASE_PROVENANCE','COMPLETE_CANDIDATE_INDEX']))
VERS=dict(zip(NEW,['0.1','1.2','0.4','1.79','0.1','0.1','0.1','1.52']))
FILENAME='voynich_project_compendium_v8.8.50.json'
PARENT='3b63899d9038edbd555e91c9f0a962bbf9516582c2f841256a18688d57b7e10b'
SOURCE='37ebfe9da7467f406a0f81f5a0272267ff9d0c10'
def digest(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def dump(p,obj): p.write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode())
def meta(k,title):
 d=dict(project='Voynich Manuscript Research Project',title=title,study_id=k,created=DATE,version=VERS[k],status=STATUS,authoritative_role=ROLES[k])
 prev=next((x for x,y in SUC.items() if y==k),None)
 if prev:d['supersedes']=prev
 return d

def build(parent_path,patch_path,out):
    raw=parent_path.read_bytes()
    patch=patch_path.read_bytes()
    p=json.loads(patch)
    par=p['parent']
    assert len(raw)==par['bytes']==42203286 and digest(raw)==par['sha256']==PARENT
    assert blob(raw)==par['git_blob_sha1']=='2016ded188795419f63982d5db06b6e0d5676b63'
    parent=json.loads(raw)
    del raw
    assert len(parent)==657 and parent['project_metadata']['version']=='8.8.49'
    assert p['source_commit']==SOURCE and not set(NEW)&set(parent)
    checks=['exact_parent_sha256_git_blob_size_version_and_source_revision']
    d=dict(parent)
    d['project_metadata']=copy.deepcopy(parent['project_metadata'])
    oldq=parent[OLD[0]]
    q=copy.deepcopy(oldq)
    rec=q['recovery']
    routes={i['id']:i for i in rec['routes']}
    items={i['id']:i for i in p['studies']}
    old={i['id']:i for i in d[E1]['studies']}
    updates=p['question_updates']
    deps=p['dependency_note_updates']
    assert set(items)=={f'1-{i:02}' for i in range(3,12)} and len(p['studies'])==9
    assert set(old)=={'1-01','1-02','2-01','3-01','3-02'}
    ids=[k for s in items.values() for k in s['question_rows']]
    assert len(ids)==len(set(ids))==len(updates)==33 and set(ids)==set(updates)
    assert len(deps)==23 and set(deps)<=set(oldq['dependency_review']['notes'])
    for sid,s in items.items():
        assert s['question_rows']==routes[sid]['register_rows']
        assert s['procedure']=='COMPLETE' and not s['independent_replication_from_integration']
        assert len(s['source_tree'])==40 and s['source_directory'].split('/')[-1].startswith(sid+'_')
        assert all(len(h)==40 for h in s['source_git_blobs'].values())
        assert set(s['dependency_notes'])=={k for k,x in deps.items() if sid in x['routes']}
        for key in s['question_rows']:
            rr=q['records'][key]
            assert rr['recovery_route']==sid and 'current_recovery' not in rr
            assert all(updates[key][k] for k in ('answer','limit','missing'))
            assert set(rr.get('scope_notes',[]))<=set(deps)
            answer=updates[key]['answer']+' '+updates[key]['limit']
            rr['current_recovery']=dict(date=DATE,study_id=sid,evidence_root=E,procedure='COMPLETE',
                disposition=rr['audit_verdict'],historical_audit_verdict_preserved=rr['audit_verdict'],
                answer_and_limit=answer,missing_evidence=updates[key]['missing'],
                source=s['source_directory']+'/dispositions.md')
            rr['current_reading']=answer
    checks.append('nine_accepted_packages_exactly_33_unique_rows_and_23_dependency_treatments')
    d[E]=dict(artifact_metadata=meta(E,'Scientific Recovery Batch II'),status=STATUS,**p,
        record_count=9,previous_batch=E1,senior_status=PAUSE,junior_independent=True,
        new_scientific_execution_by_merge=False,new_independent_vote_from_merge=False,
        automatic_successor_authorized=False,dependency_overlay=dict(parent_graph='evidence_dependency_graph_v0_21',
        rule='Use dependency_note_updates with the recorded nodes and edges. Shared material, new summaries and duplicate files add no replication.'))
    q.update(artifact_metadata=meta(Q,'Scientific questions after both recovery batches'),status=STATUS,
        previous_register=OLD[0],batch2_evidence=E,reading_order=[V,'current_recovery','current_reading','dependency_review.notes.*.post_recovery','historical audit fields','native study records'])
    q['summary']['batch2']=dict(completed_procedures=9,directly_touched_rows=33,downstream_notes_updated=len(deps),
        historical_counts_reclassified=False,scope='Use dated answers for the present interpretation. Measurement, stop, answer_and_limit and audit_verdict are historical audit fields. Completion does not imply resolution.')
    q['records']['r7']['current_reading']='Recovery 2-01 completed the commissioned f76r reconstruction omitted from MRT-1. Nine marks among 29 lines gave no reliable discriminator. Assigning the final mark to row 28 or 29 reverses the width contrast. Local repetition remains descriptive. The separate hidden-form prediction failed.'
    review=q['dependency_review']
    review['post_recovery_precedence']='Use current_treatment in the dated post_recovery field first. Earlier note wording and selected paths document the original audit. The graph remains historical.'
    for nid,x in deps.items():
        note=review['notes'][nid]
        assert set(x['routes'])<=set(items)
        note['historical_note_root']=OLD[0]+'.dependency_review.notes.'+nid
        if 'post_recovery' in note:
            note['batch1_treatment']=note.pop('post_recovery')
        note['post_recovery']=dict(date=DATE,evidence_root=E,study_ids=x['routes'],current_treatment=x['current'])
        note['historical_wording']={k:note.pop(k) for k in ('preserved','correction','downstream','evidence_gap') if k in note}
        note['downstream']=x['current']
    assert q['summary']['outcomes']==oldq['summary']['outcomes'] and len(q['records'])==398
    for k,x in oldq['records'].items():
        assert all(q['records'][k][field]==value for field,value in x.items() if field!='current_reading')
        if k not in updates and k!='r7':assert q['records'][k]==x
    assert len([k for k,x in q['records'].items() if 'current_recovery' in x])==49
    assert all(q['records'][k]['current_recovery']==x['current_recovery'] for k,x in oldq['records'].items() if 'current_recovery' in x)
    checks.append('398_historical_assessments_and_16_batch_I_dispositions_preserved')
    rec['historical_priority_basis']=rec['priority']
    rec['priority']='No ranking is assigned by this release. Earlier within-class numbers record provenance only.'
    rec['priority_order_scope']='No active priority order. Both batches complete at their stated scopes.'
    rec['batch2_status']={}
    for sid,s in items.items():
        rec['batch2_status'][sid]=dict(procedure='COMPLETE',evidence_root=E,disposition=s['interpretation'],
            remaining_questions=s['question_rows'],automatic_successor_authorized=False)
    todo=[f'3-{i:02}' for i in range(3,12)]
    labels=['Marker, figure and vessel linkage','Visual components and local text','Corrections and stroke order','Historical equivalence','Local reuse and transfer','Historical processes and human usability','Alignment, tracing and reading order','Known-answer measurement validation','Historical sources and practices']
    rec['other_routes_not_reassessed']=todo
    rec['status_summary']=dict(completed_procedures=14,category_1_complete=11,category_2_complete=['2-01'],
        unresolved_completed_pilots=['3-01','3-02'],unstarted_category_3=dict(zip(todo,labels)),
        subsequently_answered=['4A-01'],infeasible_as_specified=['4B-01','4B-02','4B-03'],excluded_conditional=['H-00'],
        active_priority_order=[],execution_authorized=False,counts_scope='Historical row counts describe original routing, not current unanswered totals. Route IDs do not express priorities.')
    for sid,t in routes.items():
        if sid in items or sid in old:
            s=items.get(sid) or old[sid]
            if sid in items:t['batch2_current_disposition']=rec['batch2_status'][sid]
            t['procedure_status']='COMPLETE'
            t['current_interpretation']=s['interpretation'] if sid in items else s['observations']+' '+s['claim_ceiling']
            t['evidence_root']=E if sid in items else E1
            t['historical_route_text']={k:t.pop(k) for k in ('existing_answer_or_limit','smallest_distinction') if k in t}
            t['existing_answer_or_limit']=t['current_interpretation']
        elif sid in todo:
            t.update(procedure_status='UNSTARTED',execution_authorized=False,topic=rec['status_summary']['unstarted_category_3'][sid])
    assert {k for k,x in routes.items() if x.get('procedure_status')=='COMPLETE'}==set(items)|set(old)
    assert all(t==oldq['recovery']['routes'][i] for i,t in enumerate(rec['routes']) if t['category'] in ('4A','4B','H'))
    assert rec['priority_order']==[] and rec['batch1_status']==oldq['recovery']['batch1_status']
    assert sum(len(routes[k]['register_rows']) for k in todo)==71
    d[Q]=q
    checks.append('14_complete_including_two_unresolved_pilots_nine_unstarted_other_routes_preserved')
    view=copy.deepcopy(parent[OLD[1]])
    view.update(artifact_metadata=meta(V,'Current scientific interpretation after both recovery batches'),status=STATUS,
        previous_scientific_view=OLD[1],question_register=Q,recovery_batch=E,recovery_batches=[E1,E],
        reading_precedence='Read result and treatment together. The cited procedures reuse observations and controls. Original study decisions control at their recorded scope. Earlier views remain available for provenance.')
    cv={t['id']:t for t in view['summary']}
    for nid,x in p['current_view_updates'].items():
        if nid not in cv:
            cv[nid]=dict(id=nid,topic=x['topic'],source_roots=[E],scope_notes=[])
            view['summary'].append(cv[nid])
        t=cv[nid]
        t.update(result=x['result'],treatment=x['treatment'],batch2_routes=x['routes'],batch2_root=E)
        t['scope_notes']=list(dict.fromkeys(t['scope_notes']+x['notes']))
        if 'batch1_treatment' in t:t['batch1_source']=E1
        assert set(t['scope_notes'])<=set(review['notes'])
    assert set(sid for t in cv.values() for sid in t.get('batch2_routes',[]))==set(items)
    assert all('completed' in cv[k]['result'].lower() for k in ('CV-07','CV-12'))
    assert 'remains undocumented' not in str(view)
    d[V]=view
    a=copy.deepcopy(parent[OLD[2]])
    a.update(artifact_metadata=meta(A,'Candidate research navigation after Batch II'),version=VERS[A],supersedes=OLD[2],
        authority='Candidate only. The detached v8.8.49 authority remains live pending explicit approval and installation.',
        scientific_question_reconciliation=Q,current_scientific_view=V,recovery_batch=E,recovery_batches=[E1,E],
        graphical_navigation=p['graphical_navigation'],candidate_only=True,senior_status=PAUSE,junior_independent=True,
        automatic_successor_authorized=False,question_closeout_note='All 398 assessments retained. Current answers in 49 dated entries and current dependency notes precede historical wording. No commissioning or activation.')
    a['authority_rule']='Read the reconciled view, current_recovery, post_recovery and current_scope before earlier statements, closeouts or working hypotheses. '+a['authority_rule'].split('. ',1)[1]
    a['active_experiment_queue'].update(currently_executing=[],next_priority_candidate=None,automatic_successor_authorized=False,recovery_batch2='NINE_COMPLETE_NO_NEW_QUEUE')
    a['question_navigation'].update(read_first=[V,Q,E,E1],recovery='All Category 1 and 2 procedures complete. Both photographic pilots unresolved. Nine routes unstarted. No active ranking.',
        batch2_anchors={s:i['question_rows'] for s,i in items.items()},downstream=Q+'.dependency_review')
    a['postfreeze_evidence_navigation'].update(current_scientific_view=V,correction_precedence=V,question_reconciliation=Q,
        question_recovery_list=Q+'.recovery',recovery_batch=E,recovery_batches=[E1,E],date_through=DATE,review_date=DATE,
        installation_condition='v8.8.49 remains live. Pending author review of v8.8.50.')
    listings={t['id']:t for field in ('controlled_findings','established_observations','negative_and_closed_results','closed_or_negative_results') for t in a[field]}
    for k,text in p['active_updates'].items():
        if k.startswith('WT-03'):
            w=a['working_theory_layer']
            path=k.split('.')[1:] or ['current_interpretation']
            for key in path[:-1]:w=w[key]
            assert path[-1] in w
            w[path[-1]]=text
        else:
            t=listings[k]
            t.update(current_scope=text,scope_source=E)
            if k in ('OBS-04','FIND-04','FIND-05'):t['statement']=text
            if k=='FIND-STATE-GATING':t['limit']=text
    a['summary_scope_index']['Batch II']=list(deps)
    d[A]=a
    assert a['graphical_navigation']['import_tree']=='5e6ab9c9879a4eeda0cc654dff35b8edec8f2c64'
    checks.append('scientific_view_linkage_f76r_completion_active_summary_keys_and_graphical_navigation')
    patchhash=digest(patch)
    valname=FILENAME.replace('.json','_validation.json')
    d[I]=dict(artifact_metadata=meta(I,'Preservation and identity'),parent=par,source_commit=SOURCE,patch_sha256=patchhash,
        new_root_ids=NEW,preservation_rule='Only project_metadata advances among the inherited roots.',supersession=SUC,
        limitations=p['verification_scope'],candidate_only=True,canonical_installation=False)
    d[M]=dict(artifact_metadata=meta(M,'Batch II candidate manifest'),status=STATUS,parent=par,
        release=dict(filename=FILENAME,version='8.8.50',root_count=665),added_roots=NEW,new_root_ids=NEW,
        integrity_record=I,validation_trace=C,candidate_only=True,author_approval=False,canonical_installation=False,
        senior_status=PAUSE,junior_independent=True,new_experiment=False,new_independent_vote_from_merge=False,automatic_successor_authorized=False)
    d[C]=dict(artifact_metadata=meta(C,'Batch II validation'),status='PASS_SCOPED_MECHANICAL_CHECKS_ONLY',full_semantic_linter_run=False,
        whole_semantic_linter_pass_claimed=False,scientific_rerun=False,canonical_installation=False,checks=[],receipt=valname)
    registry=copy.deepcopy(parent[OLD[-1]])
    registry.update(artifact_metadata=meta(R,'Root registry for v8.8.50'),version=VERS[R],supersedes=OLD[-1],object_count=665)
    for k,val in list(registry.items()):
        if k.startswith('live_') and isinstance(val,str) and val in SUC:registry[k]=SUC[val]
    registry['live_scientific_recovery_batch2']=E
    for ob in registry['objects']:
        k=ob['object_id']
        if k in SUC:
            ob.update(registry_view_status='HISTORICAL_SUPERSEDED',authority_class='HISTORICAL_IMMUTABLE',
                role='HISTORICAL_SUPERSEDED_OBJECT',successor=SUC[k],declared_successors=list(dict.fromkeys(ob.get('declared_successors',[])+[SUC[k]])))
        elif k=='project_metadata':ob.update(version='8.8.50',status=STATUS)
    for k in NEW:
        registry['objects'].append(dict(object_id=k,version=VERS[k],status=STATUS,registry_view_status='CANDIDATE_ONLY',
            retention_state='RETAIN',role=ROLES[k],authority_class='CANDIDATE_ONLY',successor=None,declared_successors=[]))
    registry['objects'].sort(key=lambda x:x['object_id'])
    registry['supersession_edges'] += [dict(predecessor=k,successor=v) for k,v in SUC.items()]
    registry['routing_policy']['v8_8_50_note']='Candidate internal navigation only. Both evidence batches remain current. v8.8.49 is live.'
    d[R]=registry
    m=d['project_metadata']
    m.update(version='8.8.50',revised=DATE,milestone='v8.8.50 — Scientific Recovery Batch II candidate',
        purpose='Reconcile nine accepted packages while retaining the five prior procedures and the original evidence.',
        upload_recommendation=dict(authoritative_live_compendium='voynich_project_compendium_v8.8.49.json',candidate_only=True,
        candidate=FILENAME,replace=None,required_companion_files=[FILENAME+'.sha256',valname],activation_condition='Separate author approval and verified installation.'),
        upload_recommendation_text='For review only. Retain v8.8.49 live.')
    m['current_scope'].update(active_research_state=A,root_object_registry=R,postfreeze_current_scientific_view=V,
        scientific_question_reconciliation=Q,scientific_recovery_list=Q+'.recovery',scientific_recovery_batch2=E,
        release_manifest=M,validation_trace=C,integrity_record=I,release_status=STATUS,external_authoritative_version='8.8.49',
        candidate_only=True,milestone=m['milestone'],active_research_organization='Consult the reconciled scientific view, dated answers, two evidence batches and original decisions.',
        graphical_navigation=A+'.graphical_navigation',next_operation='Author review only. No successor authorized.')
    m['authoritative_rules'].append('v8.8.50 is a candidate. Its dated readings supersede older summaries within the candidate only. Detached GitHub authority governs activation.')
    m['merge_history'].append(dict(date=DATE,from_version='8.8.49',to_version='8.8.50',integration_type='SCIENTIFIC_RECOVERY_BATCH_II',
        formal_decision=STATUS,objects_added=NEW,parent_compendium_sha256=PARENT,parent_root_count=657,no_new_experiment=True,
        senior_pause_retained=True,junior_independent=True,release_review_scope='Nine completed procedures and 33 scoped answers. No activation.'))
    assert len(d)==665 and set(d)==set(parent)|set(NEW)
    assert all(d[k]==x for k,x in parent.items() if k!='project_metadata')
    assert m['merge_history'][:-1]==parent['project_metadata']['merge_history']
    assert {o['object_id'] for o in registry['objects']}==set(d) and len(registry['objects'])==len(d)
    assert all(val in d for k,val in registry.items() if k.startswith('live_') and isinstance(val,str))
    assert all(x['predecessor'] in d and x['successor'] in d for x in registry['supersession_edges'])
    assert registry['supersession_edges'][:-len(SUC)]==parent[OLD[-1]]['supersession_edges']
    graph=d['evidence_dependency_graph_v0_21']
    assert len(graph['nodes'])==97 and len(graph['edges'])==134
    assert not a['active_experiment_queue']['currently_executing'] and a['senior_status']==PAUSE and not a['automatic_successor_authorized']
    assert not d[M]['author_approval'] and not d[M]['canonical_installation']
    checks+=['656_inherited_nonmetadata_roots_and_merge_history_preserved','registry_exact_and_live_references_resolve',
        'graph_97_nodes_134_edges_unchanged','candidate_no_live_activation_no_new_execution','serialized_roundtrip']
    d[C]['checks']=[dict(id=k,status='PASS') for k in checks]
    out.mkdir(parents=True,exist_ok=True)
    f=out/FILENAME
    dump(f,d)
    raw=f.read_bytes()
    assert json.loads(raw)==d
    sha=digest(raw)
    identity=dict(filename=FILENAME,sha256=sha,git_blob_sha1=blob(raw),bytes=len(raw),root_count=len(d),senior_status=PAUSE,junior_independent=True)
    (out/(FILENAME+'.sha256')).write_bytes((sha+'  '+FILENAME+'\n').encode())
    val=dict(**identity,status=d[C]['status'],release=STATUS,parent=par,unchanged_nonmetadata_roots=656,
        historical_merge_history_rows_preserved=len(parent['project_metadata']['merge_history']),new_roots=NEW,checks=d[C]['checks'],
        source_commit=SOURCE,patch_sha256=patchhash,verification_scope=p['verification_scope'],full_semantic_linter_run=False,
        new_scientific_runs=0,installed=False,integration=q['summary']['batch2'])
    dump(out/valname,val)
    dump(out/'START_HERE_CANDIDATE.json',dict(**identity,title='Scientific Recovery Batch II',status=STATUS,live_version='8.8.49',
        author_approval=False,installation=False,scientific_view=V,register=Q,recovery_evidence=[E1,E],navigation=A,registry=R,
        recovery=Q+'.recovery',downstream=Q+'.dependency_review',graphical_navigation=A+'.graphical_navigation',orientation='README.md'))
    dump(out/'Candidate_Scientific_View.json',view)
    dump(out/'Recovery_Register.json',rec)
    dump(out/'Question_Register.json',q)
    dump(out/'Question_Recovery_Updates.json',dict(historical_register=OLD[0],current_register=Q,original_audit_counts=q['summary']['outcomes'],
        current_question_updates={k:q['records'][k]['current_recovery'] for k in ids},downstream_treatments={k:review['notes'][k]['post_recovery'] for k in deps}))
    print(json.dumps(identity))
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--parent',type=pathlib.Path,required=True)
    ap.add_argument('--patch',type=pathlib.Path,default=pathlib.Path(__file__).with_name('Recovery_Batch_II.json'))
    ap.add_argument('--out',type=pathlib.Path,required=True)
    args=ap.parse_args()
    build(args.parent,args.patch,args.out)
