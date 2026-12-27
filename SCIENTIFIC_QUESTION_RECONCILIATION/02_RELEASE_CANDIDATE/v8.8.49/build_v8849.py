#!/usr/bin/env python3
"""Deterministically build the additive v8.8.49 review candidate from the exact v8.8.48 corpus and Recovery_Batch_I.json. No scientific scoring or live activation."""
import argparse, copy, hashlib, json, pathlib

STATUS='RELEASE_CANDIDATE_PENDING_AUTHOR_APPROVAL'
PAUSE='PAUSED_PENDING_NEW_EVIDENCE'
E='senior_scientific_recovery_batch1_evidence_v0_1'
Q='scientific_question_reconciliation_v1_1'
V='senior_postfreeze_current_scientific_view_v0_3'
A='active_research_state_v1_78'
I='integrity_v8_8_49_scientific_recovery_batch1_v0_1'
M='v8_8_49_scientific_recovery_batch1_release_manifest_v0_1'
C='scientific_recovery_batch1_validation_v8_8_49_v0_1'
R='root_object_registry_v1_51'
NEW=[E,Q,V,A,I,M,C,R]
SUC={'scientific_question_reconciliation_v1_0':Q,'senior_postfreeze_current_scientific_view_v0_2':V,'active_research_state_v1_77':A,'integrity_v8_8_48_question_reconciliation_v0_1':I,'v8_8_48_scientific_question_reconciliation_release_manifest_v0_1':M,'scientific_question_reconciliation_validation_v8_8_48_v0_1':C,'root_object_registry_v1_50':R}
ROLES={E:'SOURCE_LINKED_RECOVERY_EVIDENCE',Q:'RETROSPECTIVE_SCOPE_AND_QUESTION_INDEX',V:'SCIENTIFIC_INTERPRETATION_CANDIDATE',A:'CANDIDATE_NAVIGATION',I:'RELEASE_PROVENANCE',M:'RELEASE_PROVENANCE',C:'RELEASE_PROVENANCE',R:'COMPLETE_CANDIDATE_INDEX'}
VERS={E:'0.1',Q:'1.1',V:'0.3',A:'1.78',I:'0.1',M:'0.1',C:'0.1',R:'1.51'}
FILENAME='voynich_project_compendium_v8.8.49.json'
DATE='2026-12-13'

def digest(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def dump(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def meta(k,title):
 d=dict(project='Voynich Manuscript Research Project',title=title,study_id=k,created=DATE,version=VERS[k],status=STATUS,authoritative_role=ROLES[k])
 prev=next((x for x,y in SUC.items() if y==k),None)
 if prev:d['supersedes']=prev
 return d

def build(parent_path,patch_path,out):
 parent_bytes=parent_path.read_bytes(); patch_bytes=patch_path.read_bytes(); p=json.loads(patch_bytes); par=p['parent']; parent=json.loads(parent_bytes)
 assert len(parent_bytes)==par['bytes'] and digest(parent_bytes)==par['sha256'] and blob(parent_bytes)==par['git_blob_sha1']
 assert len(parent)==par['root_count']==649 and parent['project_metadata']['version']=='8.8.48'
 assert len(p['studies'])==5 and len(p['question_updates'])==16 and len(p['dependency_note_updates'])==12
 assert not set(NEW)&set(parent)
 checks=['parent_exact_identity']
 d=copy.deepcopy(parent); idx={x['id']:x for x in p['studies']}; oldq=parent['scientific_question_reconciliation_v1_0']; graph=parent['evidence_dependency_graph_v0_21']; nodes={x['id'] for x in graph['nodes']}
 assert set(idx)=={'1-01','1-02','2-01','3-01','3-02'}
 assert set(p['question_updates'])=={r for s in idx.values() for r in s['question_rows']}
 for s in idx.values():
  assert set(s['dependency_context']['parent_roots'])<=set(parent)
  assert set(s['dependency_context']['graph_nodes'])<=nodes
  assert not s['dependency_context']['independent_replication']
  assert all(len(h)==40 for h in s['source_git_blobs'].values())
  assert all(oldq['records'][r]['recovery_route']==s['id'] for r in s['question_rows'])
 checks.append('five_studies_16_rows_and_existing_dependency_references')
 e={'artifact_metadata':meta(E,'Scientific Recovery Batch I — five completed recovery records'), 'status':STATUS, **p, 'record_count':5,'new_scientific_execution_by_merge':False,'new_independent_vote_from_merge':False,'senior_status':PAUSE,'junior_independent':True,'automatic_successor_authorized':False,'dependency_overlay':{'parent_graph':'evidence_dependency_graph_v0_21','parent_nodes':97,'parent_edges':134,'rule':'Consult each study dependency_context alongside immutable graph. No duplicate vote for shared targets, editions, readers, or copies. Graph nodes/edges unchanged; new contextual links are source-root references, not newly classified historical graph edges.'}}
 d[E]=e
 q=copy.deepcopy(oldq);q['artifact_metadata']=meta(Q,'Scientific question reconciliation — Batch I dated recovery overlay');q['status']=STATUS;q['previous_register']='scientific_question_reconciliation_v1_0';q['batch1_evidence']=E;q['reading_order']=[V,'current_recovery','current_reading','post_recovery_dependency_notes','historical question fields','native sources']
 for rid,(sid,disposition,answer) in p['question_updates'].items():
  rr=q['records'][rid];rr['current_recovery']={'date':DATE,'study_id':sid,'evidence_root':E,'disposition':disposition,'answer_and_limit':answer,'historical_audit_verdict_preserved':rr['audit_verdict']}
  rr['current_reading']=rr.get('current_reading',rr['answer_and_limit'])+' | 13 December 2026 recovery '+sid+': '+answer
 for nid,note in p['dependency_note_updates'].items():
  q['dependency_review']['notes'][nid]['post_recovery']={'date':DATE,'evidence_root':E,'current_treatment':note}
 q['dependency_review']['post_recovery_precedence']='The dated post_recovery treatments supersede any earlier statement that a completed recovery comparison remains unexecuted. Historical graph, measured results and original decisions remain intact.'
 q['summary']['historical_audit_counts_unchanged']=True;q['summary']['batch1']={'completed_procedures':5,'directly_touched_rows':16,'downstream_notes_updated':12,'bounded_answers_recovered_or_omitted_comparison_completed':['1-01','1-02','2-01'],'unresolved_photographic_pilots':['3-01','3-02'],'note':'Historical counts are not reclassified or treated as independent experiments. Current dispositions are separately keyed by question.'}
 rec=q['recovery'];rec['historical_priority_order']=copy.deepcopy(rec['priority_order']);rec['batch1_status']={s['id']:{'procedure':'COMPLETE','disposition':s['formal_disposition'],'evidence_root':E,'remaining_question':s['remaining_question'],'automatic_successor_authorized':False} for s in idx.values()};rec['priority_order']=[];rec['priority_order_scope']='Historical first-five order preserved above; all five procedures complete. No newly authorized or ranked execution queue.'
 for route in rec['routes']:
  if route['id'] in idx:route['batch1_current_disposition']=rec['batch1_status'][route['id']]
 rec['other_routes_not_reassessed']=[x['id'] for x in rec['routes'] if x['id'] not in idx and x['category'] in ['1','2','3']];rec['historical_class_counts_unchanged']=True
 d[Q]=q
 # The original data and audit fields remain immutable, including prior graph edge positions.
 for rid,old in oldq['records'].items():
  rr=q['records'][rid]
  for k,x in old.items():
   if k!='current_reading' or rid not in p['question_updates']: assert rr[k]==x
  if rid not in p['question_updates']:assert rr==old
 assert q['summary']['outcomes']==oldq['summary']['outcomes'] and len(q['records'])==398
 checks.append('all_398_historical_question_fields_and_counts_preserved_16_dated_updates')
 for k,n in oldq['dependency_review']['notes'].items():assert all(q['dependency_review']['notes'][k][a]==b for a,b in n.items())
 checks.append('12_downstream_notes_augmented_historical_graph_and_notes_preserved')
 view=copy.deepcopy(parent['senior_postfreeze_current_scientific_view_v0_2']);view['artifact_metadata']=meta(V,'Current scientific reading after Recovery Batch I');view['status']=STATUS;view['previous_scientific_view']='senior_postfreeze_current_scientific_view_v0_2';view['question_register']=Q;view['recovery_batch']=E;view['reading_precedence']='Use the latest dated recovery treatments in this view and the question overlay before older summaries. Native historical study decisions remain controlling within their original scope. This candidate incorporates five completed procedures, not five broad resolved questions.'
 for item in view['summary']:
  if item['id'] in p['current_view_updates']:
   item['batch1_treatment']=p['current_view_updates'][item['id']];item['treatment']+=' | 13 December 2026: '+item['batch1_treatment']
 view['summary'].append({'id':'CV-13','topic':'L06 exact-echo transcription stability','result':idx['1-02']['observations'],'treatment':idx['1-02']['claim_ceiling'],'source_root':E,'recovery_id':'1-02','scope_notes':['B07']})
 d[V]=view
 a=copy.deepcopy(parent['active_research_state_v1_77']);a['artifact_metadata']=meta(A,'Active research state — recovery batch I navigation candidate');a['version']='1.78';a['supersedes']='active_research_state_v1_77';a['authority']='Candidate only; live v8.8.48 and detached GitHub authority remain unchanged pending explicit release approval.';a['scientific_question_reconciliation']=Q;a['current_scientific_view']=V;a['recovery_batch']=E;a['candidate_only']=True;a['senior_status']=PAUSE;a['automatic_successor_authorized']=False;a['authority_rule']='Read the Batch I dated current view and question dispositions before inherited summaries. '+a['authority_rule'];a['active_experiment_queue']['L06_XTR1_status']='EXECUTED_STRONG_FROZEN_SCOPE_NO_AUTOMATIC_SUCCESSOR';a['active_experiment_queue']['currently_executing']=[];a['active_experiment_queue']['automatic_successor_authorized']=False;a['active_experiment_queue']['next_priority_candidate']=None;a['active_experiment_queue']['recovery_batch1']='FIVE_PROCEDURES_COMPLETE_NO_AUTOMATIC_SUCCESSOR';a['question_navigation'].update(read_first=[V,Q,E],source_fields='Original audit verdicts and measurements are historical. Read current_recovery and dated post_recovery scope notes before earlier summaries.',recovery='Five completed procedures; remaining questions retained, no new queue.');a['question_navigation']['anchors']['L06-XTR1']=['r242'];a['question_navigation']['anchors']['physical geometry']=['r29','r142','r145','r174','r193','r309','r312','r377','r396','r398'];a['question_navigation']['anchors']['grouping']=list(dict.fromkeys(a['question_navigation']['anchors']['grouping']+['r269','r378']));a['postfreeze_evidence_navigation'].update(current_scientific_view=V,correction_precedence=V,question_reconciliation=Q,question_recovery_list=Q+'.recovery',recovery_batch=E,date_through=DATE,review_date=DATE,installation_condition='Pending separate author approval and verified installation; v8.8.48 is live.')
 d[A]=a
 d[I]={'artifact_metadata':meta(I,'Recovery Batch I integrity and preservation'), 'parent':par,'source_commit':p['source_commit'],'patch_sha256':digest(patch_bytes),'new_root_ids':NEW,'preservation_rule':'All 648 inherited nonmetadata roots retained value-identically. Only project_metadata advances. No historical scientific object or graph edited.','supersession':SUC,'limitations':p['verification_scope'],'candidate_only':True,'canonical_installation':False}
 d[M]={'artifact_metadata':meta(M,'v8.8.49 Scientific Recovery — Batch I candidate manifest'),'status':STATUS,'parent':par,'release':{'filename':FILENAME,'version':'8.8.49','root_count':len(parent)+len(NEW)},'added_roots':NEW,'new_root_ids':NEW,'integrity_record':I,'validation_trace':C,'candidate_only':True,'author_approval':False,'canonical_installation':False,'senior_status':PAUSE,'new_experiment':False,'new_independent_vote_from_merge':False,'automatic_successor_authorized':False}
 d[C]={'artifact_metadata':meta(C,'Recovery Batch I scoped validation'),'status':'PASS_SCOPED_MECHANICAL_CHECKS_ONLY','full_semantic_linter_run':False,'whole_semantic_linter_pass_claimed':False,'scientific_rerun':False,'canonical_installation':False,'checks':[],'receipt':FILENAME.replace('.json','_validation.json')}
 registry=copy.deepcopy(parent['root_object_registry_v1_50']);registry['artifact_metadata']=meta(R,'Root Object Registry — v8.8.49 candidate');registry['version']='1.51';registry['supersedes']='root_object_registry_v1_50';registry['object_count']=len(parent)+len(NEW)
 for k,v in list(registry.items()):
  if k.startswith('live_') and isinstance(v,str) and v in SUC:registry[k]=SUC[v]
 registry['live_scientific_recovery_batch1']=E
 for ob in registry['objects']:
  k=ob['object_id']
  if k in SUC:ob.update(registry_view_status='HISTORICAL_SUPERSEDED',authority_class='HISTORICAL_IMMUTABLE',role='HISTORICAL_SUPERSEDED_OBJECT',successor=SUC[k],declared_successors=list(dict.fromkeys(ob.get('declared_successors',[])+[SUC[k]])))
  elif k=='project_metadata':ob.update(version='8.8.49',status=STATUS)
 for k in NEW:registry['objects'].append(dict(object_id=k,version=VERS[k],status=STATUS,registry_view_status='CANDIDATE_ONLY',retention_state='RETAIN',role=ROLES[k],authority_class='CANDIDATE_ONLY',successor=None,declared_successors=[]))
 registry['objects'].sort(key=lambda x:x['object_id']);registry['supersession_edges'] += [dict(predecessor=k,successor=v) for k,v in SUC.items()];registry['routing_policy']['v8_8_49_note']='Dated Batch I answers route through '+E+', '+Q+' and '+V+'. No automatic new research; v8.8.48 remains external authority until verified activation.'
 d[R]=registry
 m=d['project_metadata'];m['version']='8.8.49';m['revised']=DATE;m['milestone']='v8.8.49 — Scientific Recovery Batch I • release candidate';m['purpose']='Integrate five authorized completed recovery procedures, preserving all historical decisions. Candidate for review; Senior remains paused.';m['upload_recommendation']={'authoritative_live_compendium':'voynich_project_compendium_v8.8.48.json','candidate_only':True,'candidate':FILENAME,'replace':None,'required_companion_files':[FILENAME+'.sha256',FILENAME.replace('.json','_validation.json')],'activation_condition':'Await explicit author approval of this candidate; verify file identity and live navigation readback.'};m['upload_recommendation_text']='Review candidate only; retain v8.8.48 live.'
 scope=m['current_scope'];scope.update(active_research_state=A,root_object_registry=R,postfreeze_current_scientific_view=V,scientific_question_reconciliation=Q,scientific_recovery_list=Q+'.recovery',scientific_recovery_batch1=E,release_manifest=M,validation_trace=C,integrity_record=I,release_status=STATUS,external_authoritative_version='8.8.48',candidate_only=True,milestone=m['milestone'],active_research_organization='Read the Batch I current view, question dispositions and native records first. No new experiments or automatic successor.');scope['l06_xtr1_cross_transcription_lock']={'execution_activated':False,'execution_completed':True,'independent_replication_vote':0,'object':'l06_cross_transcription_lock_test_design_v0_1','result_root':E,'result_id':'1-02','status':'EXECUTED_STRONG_FROZEN_SCOPE_NO_AUTOMATIC_SUCCESSOR'};scope['next_operation']='Review v8.8.49 candidate; Senior remains paused. No new investigation scheduled.';m['authoritative_rules'].append('v8.8.49 Batch I candidate: read dated recovery dispositions and current view before older summaries. Preserve original verdicts, no independent vote from merge, no automatic successor. The detached GitHub authority controls installation.');m['merge_history'].append(dict(date=DATE,from_version='8.8.48',to_version='8.8.49',integration_type='SCIENTIFIC_RECOVERY_BATCH_I',formal_decision=STATUS,objects_added=NEW,parent_compendium_sha256=par['sha256'],parent_root_count=len(parent),no_new_experiment=True,senior_pause_retained=True,junior_independent=True,release_review_scope='Five completed procedures, 16 dated question treatments, 12 downstream scope notes; no activation.'))
 assert set(d)==set(parent)|set(NEW) and len(d)==657
 assert all(d[k]==v for k,v in parent.items() if k!='project_metadata')
 assert m['merge_history'][:-1]==parent['project_metadata']['merge_history']
 assert {o['object_id'] for o in registry['objects']}==set(d) and len(registry['objects'])==len(d)
 assert all(v in d for k,v in registry.items() if k.startswith('live_') and isinstance(v,str))
 assert all(x['predecessor'] in d and x['successor'] in d for x in registry['supersession_edges'])
 assert registry['supersession_edges'][:len(parent[R.replace('1_51','1_50')]['supersession_edges'])]==parent[R.replace('1_51','1_50')]['supersession_edges']
 assert d['evidence_dependency_graph_v0_21']==graph and graph['node_count']==97 and graph['edge_count']==134
 assert not a['active_experiment_queue']['currently_executing'] and a['senior_status']==PAUSE and not a['automatic_successor_authorized']
 assert not d[M]['author_approval'] and not d[M]['canonical_installation']
 checks+=['all_648_inherited_nonmetadata_roots_value_identical','historical_merge_rows_preserved','registry_exact_and_live_references_resolve','graph_97_nodes_134_edges_unchanged','candidate_no_live_activation_no_new_execution']
 checks.append('JSON_roundtrip')
 d[C]['checks']=[{'id':k,'status':'PASS'} for k in checks]
 out.mkdir(parents=True,exist_ok=True); f=out/FILENAME; dump(f,d); raw=f.read_bytes(); assert json.loads(raw)==d
 sha=digest(raw); sha1=blob(raw)
 (out/(FILENAME+'.sha256')).write_text(f'{sha}  {FILENAME}\n')
 val={'status':'PASS_SCOPED_MECHANICAL_CHECKS_ONLY','release':STATUS,'filename':FILENAME,'sha256':sha,'git_blob_sha1':sha1,'bytes':len(raw),'root_count':len(d),'parent':par,'unchanged_nonmetadata_roots':len(parent)-1,'historical_merge_history_rows_preserved':len(parent['project_metadata']['merge_history']),'new_roots':NEW,'checks':d[C]['checks'],'source_commit':p['source_commit'],'patch_sha256':digest(patch_bytes),'verification_scope':p['verification_scope'],'full_semantic_linter_run':False,'new_scientific_runs':0,'installed':False,'senior_status':PAUSE}
 dump(out/FILENAME.replace('.json','_validation.json'),val)
 dump(out/'START_HERE_CANDIDATE.json',{'title':'v8.8.49 — Scientific Recovery Batch I','status':STATUS,'live_version':'8.8.48','author_approval':False,'installation':False,'senior_status':PAUSE,'filename':FILENAME,'sha256':sha,'git_blob_sha1':sha1,'bytes':len(raw),'root_count':len(d),'scientific_view':V,'register':Q,'recovery_evidence':E,'navigation':A,'registry':R,'recovery':Q+'.recovery','downstream':Q+'.dependency_review','on_review':'Candidate routing only; live authority unchanged until approved and verified.'})
 dump(out/'Candidate_Scientific_View.json',view)
 dump(out/'Question_Recovery_Updates.json',{'historical_register':oldq['artifact_metadata']['study_id'],'current_register':Q,'original_audit_counts':oldq['summary']['outcomes'],'current_question_updates':{k:q['records'][k]['current_recovery'] for k in p['question_updates']},'downstream_treatments':{k:q['dependency_review']['notes'][k]['post_recovery'] for k in p['dependency_note_updates']},'recovery_status':rec['batch1_status'],'other_routes_not_reassessed':rec['other_routes_not_reassessed']})
 print(json.dumps({k:val[k] for k in ('status','filename','sha256','git_blob_sha1','bytes','root_count','unchanged_nonmetadata_roots','historical_merge_history_rows_preserved','patch_sha256')},indent=2))
 return val
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--parent',type=pathlib.Path,required=True);ap.add_argument('--patch',type=pathlib.Path,default=pathlib.Path(__file__).with_name('Recovery_Batch_I.json'));ap.add_argument('--out',type=pathlib.Path,default=pathlib.Path(__file__).parent);args=ap.parse_args();build(args.parent,args.patch,args.out)
