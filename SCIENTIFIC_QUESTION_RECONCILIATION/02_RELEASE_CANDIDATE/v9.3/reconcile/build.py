"""Reconstruct the candidate crosswalk. All scientific links are explicit editorial choices."""
from pathlib import Path
from collections import Counter
import json, csv, io, gzip, hashlib
root=Path(__file__).resolve().parent
src=root/'input'
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(x):return sha(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
def save(name,obj):(root/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
files=json.loads((src/'pinned.json').read_bytes())
sources={}
def snapshot(name):
 p=next(k for k in files if k.endswith('/'+name))
 b=gzip.decompress((src/(name+'.gz')).read_bytes())
 blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
 assert files[p]=='100644 '+blob
 sources[name]=dict(path=p,git_blob=blob,sha256=sha(b))
 return json.loads(b)
v=snapshot('Scientific_View_v9.2.json')
qr=snapshot('Question_Register.json');cr=snapshot('Reconnaissance.json')
q=qr['records'];cl=cr['claims']
assert len(q)==398 and len(cl)==56
assert v['scientific_navigation']['question_register']==qr['artifact_metadata']['study_id']
assert v['scientific_navigation']['claims']==cr['artifact_metadata']['study_id']
ids='passage-quire-m passage-networks-12 passage-networks-13 passage-networks-14 passage-networks-15 passage-networks-16 passage-f108 passage-missing-fourth passage-local-placement passage-m1-f108 passage-ipr-1'.split()
findings={}
def finding(i,study,title,fact,limit,paths):
 key=f'F{i:02d}'
 assert key not in findings
 findings[key]=dict(id=key,study_id=ids[study-1],title=title,finding=fact,limit=limit,sources=paths.split(),question_ids=[],claim_ids=[])
finding(1,1,'Quire M changes under stricter comparison','The primary within-line comparison with four readings has 28 disjoint matches, falling to 14 under the stricter rule.','No sheet met every matching requirement. Text availability, vocabulary and distance remain confounded.','Quire_M/main/summary.csv')
finding(2,2,'Continuous characters reach beyond whole groups','Of 92 main line pairs reaching 30 characters at cost at most six, 44 had no previous direct link and 81 had at least one endpoint inside a group.','These are approximate character intervals. Do not add them to whole-group counts or call them literal passages.','Study12/outputs/longest_per_pair.csv Study12/outputs/thresholds.csv')
finding(3,3,'Visible joins and divisions in the same sequence','In twelve selected olchedy occurrences, the five divisions measured 18–27 px and the seven joins 4–9 px. Both occur on f75v.44.','The selected photographs can support local differences. The transcriptions already used these visual cues.','Study13/analysis/local_olchedy.csv')
finding(4,3,'Character endpoints can fall inside visible writing','Among 40 endpoints inside groups, 39 were narrower than the selected nearby division and one tied at the standard setting.','A character match can cut through a written form. A cut is an analytical endpoint.','Study13/analysis/comparison.csv')
finding(5,4,'Different cuts of exact character sequences','At the seven-character floor, 93,706 of 1,194,223 main pairs had different cuts. The same directed differences survived in all four treatments for 33,905 pairs.','Overlapping comparisons reuse positions. These counts depend on length, transcription and the definition of a placement.','Study14/exact/summary.csv')
finding(6,4,'Local preferences reproduce adjacent displacements','Of 283 uniquely aligned substitution-only comparisons with one exclusive break per side, 216 had exclusive breaks one character apart. The eight-character context model expected 215.5.','The flat comparison expected 34.0. An apparent excess over a weak control gives little support to a special operation.','Study14/control_edited/references.csv')
finding(7,5,'Physical layout at selected exact comparisons','17 of 19 exact comparisons gave the recorded ordering under the standard setting. Eleven retained it at all 27 settings.','Placement was guided by transcription. Other readings and the choice of imaging parameters matter.','Study15/analysis/pairs.csv')
finding(8,6,'The M-1 quartet depends on representation','The aligned f75v.47 and f84r.22 starts agree on four groups and at least 22 unspaced characters in all four Study 16 treatments. Only IT reaches 23.','The older expanded RF and GC evidence in T06 distinguishes two and three groups respectively. Preserve both results at their own resolution.','Study16/network/local_exact.csv Study16/network/shift.csv')
finding(9,6,'Two matches share focal material','The four-group match with f75v.47 and the one-edit five with f84r.15 reuse 18 characters at f84r.22.','Report two relationships while preserving dependence. A one-group shift also changes the allowable neighbour set.','Study16/network/shift.csv Study16/network/highlights.csv')
finding(10,7,'Concentration on a familiar leaf','Of 92 long main line pairs, 39 involve f108. A maximum of 13 of these 39 coexist without reusing characters.','Illustrative only. Changing the endpoint requirement changes which multi-line configurations exist.','F108/census/summary.csv F108/census/rectangles.csv')
finding(11,8,'The missing fourth is constrained by pair availability','In 22,408 main within-line triples, each of A, B and C occurs once, D never. The two directed pairs required by D appear on disjoint sets of faces.','Face-specific preservation of adjacent pairs forces this absence. No independent prohibition follows.','Combo/direct/totals.csv Combo/direct/pairs.csv Combo/support/missing.csv')
finding(12,9,'Testing d immediately before final y','On 2,948 reserved main examples, adding position and neighbours to the baseline reduced mean loss by 0.000273, with a positive gain on eight of 16 sheets.','The interval spans zero. This tests a particular variation and conditions on the available shorter partner.','Place/predict/contrasts.csv')
finding(13,10,'Conditional completion depends on the supplied clues','Supplying f108v.33 then .38 gives 12 outputs, three with attested forms, one with attested adjacent pairs. Reversing order gives zero even before these filters. Removing donor addresses on the known face leaves 47, or ten with the extra shared-change condition.','The source locations and edit rule need independent justification. The order was supplied, but the reverse gives nothing, so its necessity was never established.','Bridge/recovery/conditional.csv IPR-1/custody/prior_counts.csv')
finding(14,10,'Recovery fails beyond the motivating case','The only inclusion among 11,008 eligible blanks was f108v.52. All 731 singleton lists missed. The separate sheet test gave no complete predictions across 13,962 triples and 11,011 fours.','Keep the two denominators and T09’s 64 retrospective masks separate. Windows can reuse training support.','Bridge/recovery/facewide.csv Bridge/recovery/summary.csv')
finding(15,11,'Finding a concealed partner','Of 76 directed targets the combined method retrieved one in the top 100, against four for the comparator. On 64 different-sheet targets the counts were zero and one.','Retrospective known-positive queries only. The 38 pairs give 32 line blocks, one component via shared sheets, and at most 12 disjoint selections. Verdict INCONCLUSIVE.','IPR-1/results/summary.csv IPR-1/verify/split_check.json')
finding(16,11,'Face retrieval and passage retrieval differ','The graph covered 16 of 38 pairs. Fractional top-five face recovery per panel was 11.81% against 11.31% under the constrained control. Its upper-tail fraction was .551.','Three panels cost up to 15 inspections. An eligible face score cannot resolve competing starts there. The only positive path used support from 43 and 198.','IPR-1/network/counts.csv IPR-1/network/tests.csv IPR-1/network/README.md')
finding(17,11,'Dependencies among repeatedly reported relationships','Of 1,196 four-group links, 1,110 reuse groups. A single shared-group component contains 1,047 links.','A connected component is a dependence warning. It is neither an independent event count nor proof of a historical relationship. Preserve 37, 57 and 43 separately.','IPR-1/custody/dependencies.csv IPR-1/custody/edges.csv')
# Explicitly scoped human reconciliation. No inference from string matching or adjacency.
links={}
def tag(rows,why,ref='',direct=False):
 for r in rows.split():
  if r[0].isdigit():
   lo,hi=(map(int,r.split('-')) if '-'in r else (int(r),int(r)))
   assert 0<lo<=hi<=398
   keys=[f'r{i}' for i in range(lo,hi+1)]
  else:
   assert r in cl
   keys=[r]
  refs=[f'F{int(f):02d}'for f in ref.split()]
  assert refs or not direct
  for key in keys:
   assert key not in links,key
   links[key]=dict(treatment='scope_update' if direct else 'methodological_context' if refs else 'outside_scope',reason=why,finding_ids=refs,study_ids=list(dict.fromkeys(findings[f]['study_id']for f in refs)))
   for f in refs:findings[f]['question_ids' if key in q else 'claim_ids'].append(key)
tag('1 41 92 243 260 350','Conditional matches and failed partner retrieval cannot distinguish language, notation, memory aids or other proposed functions.','13 15')
tag('2 44 47-57 205 206','The later passage searches do not use blind visual-component assignments as the target or comparator.')
tag('3 20-22 337','The new work uses existing page identities and corpus joins. It does not independently revalidate the original inventory or parser.')
tag('4-7 129-132 148-154','No new independent assignment of marginal or star markers to text, entry roles or causal outcomes is supplied.')
tag('8 9','No validation of VoynichDuctus coordinates or exported links was added.')
tag('10 12','The principal new masks concern prose. They cannot transfer a display or ring rule into that population.')
tag('11','Supplying the position and recovering the content are distinct. Later masks test known positive prose spans with different rules, leaving the diagram contrast and forecast history intact.','13 14 15')
tag('13 14 114 115','The new inventories have no matched comparison by star centre, count or order.')
tag('15 112 113','No new attachment between a pharmaceutical vessel and an entry band was assessed.')
tag('16 17','The position model estimates a specific local alternation. It does not extend the earlier directional renewal rule to other readings or transformations.','12')
tag('18 70 72-75','The new unit is a related start or pair of leaves. Successful bifolio classification and its increment over length cannot be inferred from these searches.','1 15')
tag('19','A visible change of division can accompany repeated letters. Neither that pattern nor conditional completion supplies historical equivalence.','3 7 13')
tag('23-25 28 69 234 338 345','Using hand, section or quire as context supplies no new test of the named classifications, regime separation or projection.')
tag('26 33 86 87 125-128 140 171 245 261 262 339','The new d-before-y comparison narrows attention to a single local contrast. It cannot generalise to all opening, interior, ending or spelling effects.','12')
tag('27 141 340','Allowing line turns changes search eligibility. No new estimate compares immediate exact repetition at versus across a break.','2')
tag('29 142 143-145 170 175 264 265','Measurements of gaps or pair positions do not test available space, line stopping, progress or anticipation at a margin.','3 7')
tag('30 117-123 172-174 185-187 341','The passage census uses unbroken fragments. Local Placement compared initial and post-drawing positions for one-edit forms (60/98 favoured longer forms at starts, Place/edit/README.md). It did not reproduce these specific classifiers, obstacle assignments, eligibility rules or strata.')
tag('31 32 34 224-226 289-294 300 343 344','The later comparisons use recorded groups and character alignments. No specific slot parser, exception class, R1 rule or inherited parser denominator was retested.')
tag('35 82 249 266 346','Local resemblance and constrained adjacent pairs can coexist without telling us which way material travelled. Earlier directional comparisons stand.','6 9 11')
tag('36 85 138 139','The later examples do not estimate inheritance across a paragraph break or a preference for predecessor over successor.')
tag('37','The exact four anchors one literal recurrence under the later within-line rule. Separate it from the much broader approximate character census.','2 8 9',True)
tag('38 39 169 176-182 273 274 282 283','Local pair-preserving controls benchmark particular counts. The earlier generators and their joint feature criteria were not submitted to a new tournament.')
tag('40 352-358 360-364','Address ranking and local conditional variation are different tasks from held-out sequence modelling. Their scores cannot be compared on the same numerical scale.','12 15')
tag('42 62 64 146 359','The new retrieval target is a documented partner. Identifying a source page, paragraph, suffix or corrupted page requires a different key.','15 16')
tag('43 158 246 323 389','The common benchmark uses retained prose and gives no fresh comparison between label text and page prose.')
tag('45 46','No pigment classifier or largest-gap interruption detector was evaluated.')
tag('58 65 66','Local success on the known sheet and weak transfer across sheets caution against extending a role or page effect to a different task. The earlier adversarial procedure remains separate.','1 15')
tag('59-61 68 94-107 211-216 220-223 318 381 382 385','The occupied positions, bearings, pairings and predictions in the named diagram or external reference were not rescored.')
tag('63','The later conditional and blind comparisons sharpen the difference between supplying flanks and finding sources. They do not compare paragraph context against the same hidden line.','13 14')
tag('67 93','Neither historical use nor a trained reader was observed in these tests.')
tag('76','Quire M gives a separate, criterion-sensitive leaf comparison. IPR-1 cannot identify the earlier prespecified opposite-leaf effect because it targets a documented partner.','1 15',True)
tag('77 78','Removing copied triples and fours is relevant to inheritance. It changes the test population and does not recover the family-versus-exact contrast.','15')
tag('79-81 83 84 124 163','An immediately preceding line supports each end of the sole positive graph path. One selected pathway gives no estimate of previous-line copying, hidden state or incremental transfer.','16')
tag('88','Local Placement did compare one-edit forms at drawing restarts and line starts (Place/edit/README.md). It did not reproduce this earlier restricted assignment task.','12')
tag('89','Longer approximate character matches can include partial groups. They supply no positive result under the earlier conservative normalization criterion.','2 4 8',True)
tag('90 91 313-315','No historical system or proposed historical mechanism was newly evaluated.')
tag('108-111 161','The later selected passages are not a fresh inventory of visual conventions, physical design elements or order of execution.')
tag('116 190 191 311 388','Selected spans can be located and measured under guidance. Sensitivity and shared cues preclude a new claim of original planar geometry or independent reader accuracy.','3 4 7')
tag('133-137 328 384','Variant readings and spacing do not establish that a physical correction took place, identify a prior inscription or supply a correction denominator.')
tag('147 195 196 199','Character-level endpoints and shifting divisions motivate keeping both coordinate systems. They do not establish a unique unit, historical identity or a preferred length scale.','2 3 4 5 7',True)
tag('155-157 159 160 324','The new inventories do not rerun the prescribed starred-entry, source-switch, integration or paragraph-assignment controls.')
tag('162 165 166 167','Merging by line or sheet drastically changes dependence counts. This limits how the new material can be counted and does not reopen old procedural decisions or validate a universal failure pattern.','10 17')
tag('164 168 183 198 227 228 272 301 302 333 348 349','A later replay of a different computation cannot verify the named earlier input, implementation, calibration, identification or procedural dispute.')
tag('184 188 242 342','Later readings can conserve a broad contrast while changing exact membership. Keep the original fixed-span denominator and its recovery result distinct.','5 8')
tag('189','The four-group comparisons do not test label and prose role effects across representations.')
tag('192-194','The selected photographs do not constitute the earlier reserved-page confirmation or a causal corridor measurement.','7')
tag('197 200','Separator-sensitive recurrence is a useful comparison, but learned boundary crossing and token-edge information were not rescored.','5 6')
tag('201-204 207-210 257 383','There is no new blinded plant pairing, component attribution, species evidence or label forecast in these eleven investigations.')
tag('217 218 269 378 379','Even the concealed search starts with examples selected for similarity. No external identity label says which two inscriptions counted as the same item to a user.','8 13 15',True)
tag('219 267 268 270','These comparisons do not establish a chronology, quantity system, shared value or policy for omitted defaults.')
tag('229-232 380','A known external system or language provides a different target and identity criterion from the manuscript register.')
tag('233','Order and position vary across recorded character sequences. The separate inventory of graphical atoms has not been recoded.','12')
tag('235-241','The new d and e contrasts do not retest the named L-series edge statistics, restricted token families or matched regime comparisons.')
tag('244 247 250','The later local prediction and comparator illustrate the need to condition on repertoire. They give no general estimate for long paragraphs or role transfer across families.','12 15')
tag('248','The comparator includes visible vocabulary alongside metadata. A visual-layout intervention was never the retrieval treatment.','15')
tag('251-256 258 259 275 277-281 284-288 295-299','No historical donor, analyst task, cost comparison, earlier screening rule or external corpus was added to those evaluations.')
tag('263 271 276','A model that depends on externally supplied reference positions has to explain how these positions could be obtained. The tests do not classify the abilities of a trained historical reader.','13 14 15')
tag('303-307 386 387 390 391','The historical and musical comparators, calibration standards and spatial conventions remain outside the scope of prose address retrieval.')
tag('308 310 329 332 335','The later reports supply no new spectral, naming, archival, material-sequence or language-source evidence.')
tag('309','Measured joins among recurring written forms do not compare ordinary endings with matched drawing interruptions.','3 7')
tag('312','The later images concern selected divisions. They do not establish the earlier proposed physical form association.','7')
tag('316 317 319','The photographed olchedy cases include the corrected f80v.31 site and f75v.46. Local gap contrasts persist without settling the status of longer, differently read parallels.','3 5 7',True)
tag('320 321 322 325 327','The sequence search gives no new independent attachment, paragraph, reading-order or drawing-interruption assignment for these cases.')
tag('326','Different links can occupy the same ink. This constrains interpretation of the f77r example without rechecking those three readings.','9 17')
tag('330 331','Guided measurements of selected contrasts enrich the gap record without replacing the earlier uncertainty classifier or estimating its error rate.','3 7',True)
tag('334','A local distribution of physical intervals cannot identify the historical function of a gap.','3 5 7')
tag('336','The quire comparison describes modern sheet assignments and overlaps. It does not optimise, date or reconstruct a historical ordering.','1')
tag('347','A five-group near-match costs one edit. It cannot be counted as an exact repeated five or as a new generator test.','9')
tag('351','Neither entropy by corpus nor source ordering for that historic estimate was recalculated.')
tag('365','Distinguish the specific quartet robust within four aligned readings from exact identities that disappear under finer distinctions.','5 8',True)
tag('366','Prior predictions remain as dated. Later masked tests are retrospective and provide no new blind forecast on previously unknown folios.','14 15')
tag('367 368 371','The ordered donor and facewide controls separate successful supplied-clue completion from selecting a missing form. They neither replace the old neighbour baselines nor cancel their limited effects.','13 14',True)
tag('369 370','Locating another passage and predicting a specific literal return are different endpoints. Counterpart rankings change neither earlier coverage nor same-page opportunities.','13 15')
tag('372','The two f84r positions also take part in the M-1 overlap. A selected local configuration has multiple descriptions but supplies no additional independent rarity trial.','8 9 17',True)
tag('373','A single alternation prediction is related to contextual predictability but uses a different outcome and unseen-type policy.','12')
tag('374','Evidence on relationships between ordinary prose rows gives no further sample of right-aligned rows.')
tag('375','Wider continuous comparisons and photographs enlarge the inventory of boundary differences. Preserve the earlier exclusions and its zero count for the narrow four-versus-five test.','2 3 5 7',True)
tag('376 377','Interrupted or artificially split line reconnection requires a distinct key. The present retrieval excludes starts spanning a turn.','2 15')
tag('392-398','No new scoring of leg, loop or bench states or of the associated clearance comparisons was undertaken.')
tag('71','Ranking the documented face from other faces is separate from classifying a paragraph among pages on a supplied bifolio. The 12 same-sheet hits are six bidirectional pairs.','15 16',True)
assert set(q)<=set(links),sorted(set(q)-set(links))
tag('H01','The earlier remaining-group counts can stand even though equivalent ordinal placement need not imply equivalent visible spacing. The new measurements were on other placements.','3 7')
tag('H02','The C10 forecast remains closed. The later context-preserving comparison reinforces the need to test changes in spacing against a strong baseline.','6')
tag('H03','The later observations distinguish repetition from constant spacing. No new measurement of these two herbal rows was made.','3')
tag('H04','The broader inventory illustrates why similarity of a short form must be separated from continuation through a longer passage.','2')
tag('H05','The later graph has a selected preceding-row clue. It cannot establish transfer of this two-row herbal parallel.','16')
tag('H06','A masked retrospective hit cannot erase any of the three failed exact-row forecasts.','15')
tag('S01 S02','Quire M provides an additional example of sheet effects with unmatched circumstances. Its leaves cannot decide the earlier C2/C4 contrast or A3 uniformity.','1')
tag('S03','There are no new measurements of the cap set by the edge of the preceding line.')
tag('S04','Recurring letters and shifting boundaries need separate records. New data say nothing about a rule for resuming after a stalk.','3 5')
tag('S05 S06','No new independent mark attribution, clearance measurement or correction evidence was collected for these marks.')
tag('S07','Photographic studies of spacing supply no new material evidence for the proposed transfer of paint.')
tag('S08','Comparability across sheets remains a specific limitation. The later sheet search gives no controlled causal comparison of these endings.','1')
tag('P01 P03 P04','No botanical source, root component or paired illustration was newly matched or redrawn.')
tag('P02','Fixed position depends on grouping. The new variable-cut census illustrates that risk and gives no new test of this herbal rank.','5')
tag('P05','No labels were retested against the plant prose. Partial characters inside a group do not reinstate whole-label returns.','4')
tag('P06','A single physical span can support several analyses. The later overlap ledger illustrates why a second use does not constitute a second witness.','9 17')
tag('P07','Gap variability before the same letters has additional analogues in prose. No catchword interpretation or reclassification of dom follows.','3 7')
tag('T01','Local contraction is compatible with context-dependent spacing. No new olkain measurement on this row is implied.','3 6')
tag('T02','Later spacing contrasts are compatible with the old counterexamples. A universal direction of change is still unsupported.','3 7')
tag('T03','The f75v comparisons include different cuts within a single line. Preserve the local observations and keep the separate, longer edited match conditional.','3 4 8',True)
tag('T04','Later guided comparisons use different lengths, cuts and eligibility rules. They can document internal contrasts elsewhere without reversing the bounded 46-comparison result.','3 5 7',True)
tag('T05','Variable visible intervals are relevant to the scale assumption. No new geometric fit was made to f33r and f39v.','3')
tag('T06','This is the same M-1 quartet. The four later aligned readings agree in their common representation. Expanded RF distinguishes two groups and GC three. Report the resolution and the overlapping five together.','8 9',True)
tag('T07','The leaf is shared. Tests of graphical recognition on guided crops and retrieval of overlapping passages use different labels.','10')
tag('T08','The larger comparison separates observable gap variation from function. No new frequency or interpretation for these five bounded runs is licensed.','5 7')
tag('T09','Keep 7/64 with three groups supplied and 6/64 for pooling. The later four-group blanks gave 0/731 correct singleton lists. IPR-1 ranks locations. These different targets cannot be pooled or read as a contradiction.','13 14 15',True)
tag('T10','The earlier tagged right-aligned search remains exhausted. No eligible extension to its definition has been shown.')
tag('T11','The old IT reversal rules out the universal wider-gap rule. Guided ordering in 17 of 19 later cases can coexist with that counterexample.','7',True)
tag('T12','The opening form varies locally. The later predictive outcome is a d before final y and cannot determine whether the opening loop is functionally significant.','12')
tag('R01','A stem interruption differs from a changed transcription cut. The prose census cannot replace the earlier interrupted-versus-uninterrupted comparison.','5')
tag('R02 R03 R04 R05 R07 R08','The new work supplies no independent visual assignment, list ordering, label forecast or reader adjudication for this case.')
tag('R06','A repeated display of the same evidence adds no validation. No new comparison of alternative flattenings was commissioned.','17')
tag('Z01 Z02 Z03 Z04 Z05 Z06 Z07 Z08 Z11 Z12 Z13 Z14','No new zodiac alignments, visual roles, pose predictions, seams or alternative bearings were measured. Prose results cannot decide the panel-specific claim.')
tag('Z09 Z10','Stripping boundaries can alter what recurs in prose too. Panel counts, ring breaks and leaf counts remain specific to the original zodiac comparison.','2 5')
tag('Z15','The new work confirms the importance of stating the representation. It cannot join scattered prose echoes or support both wheel links in a single reading.','5 8')
assert set(links)==set(q)|set(cl) and not (set(q)&set(cl))
def entry(k,x,is_claim=False):
 keys=['comparison_10','closure','scope','prior_disposition','related_questions'] if is_claim else ['investigation','current_recovery','recovery_route','related_reconnaissance_claims']
 return dict(id=k,title=x['heading' if is_claim else 'question'],disposition=x['review_judgment' if is_claim else 'audit_verdict'],interpretation=x['action'] if is_claim else x.get('current_reading',x['answer_and_limit']),source_sha256=digest(x),**{field:x[field] for field in keys if field in x},**links[k])
questions={k:entry(k,x)for k,x in q.items()}
claims={k:entry(k,x,True)for k,x in cl.items()}
def counts(rows):return dict(Counter(r['treatment']for r in rows.values()))
for f in findings.values():
 f['question_ids'].sort(key=lambda i:int(i[1:]));f['claim_ids'].sort()
 assert f['question_ids'] or f['claim_ids']
assert {f['study_id'] for f in findings.values()}==set(ids)
assert sum('comparison_10'in v for v in claims.values())==6
assert dict(Counter(v['disposition']for v in questions.values()))==qr['summary']['outcomes']
study_index={}
for sid in ids:
 ff=[k for k,r in findings.items()if r['study_id']==sid]
 study_index[sid]=dict(finding_ids=ff,question_ids=[k for k,r in questions.items() if sid in r['study_ids']],claim_ids=[k for k,r in claims.items()if sid in r['study_ids']])
summary=dict(questions=len(questions),claims=len(claims),studies=len(ids),finding_cards=len(findings),historical_audit=qr['summary']['outcomes'],question_treatments=counts(questions),claim_treatments=counts(claims),dispositions_changed=0)
metadata=dict(version='v9.3',candidate_only=True,automatic_successor_authorized=False,scientific_vote='NONE',source_commit='218bbbdc4b9763941bcfe100d649508e0c13b990',source_files=sources,active_v92_parent_sha256='ac9a194331fba24a95d0d48c6a21b279e01954d68cf8ff47155f7185e395d52e',question_root=qr['artifact_metadata']['study_id'],claim_root=cr['artifact_metadata']['study_id'],question_root_sha256=digest(qr),claim_root_sha256=digest(cr),categories={'scope_update':'The later evidence adds a bounded observation or interpretive qualification to this question or witness. Original disposition unchanged.','methodological_context':'A related control, task or limitation bears on interpretation. No new decision on the historical comparison.','outside_scope':'No relevant new assessment of the named operation, target or population.'})
# Optional verification of both complete source roots against the active parent.
import sys
if len(sys.argv)>1:
 b=Path(sys.argv[1]).read_bytes();assert sha(b)==metadata['active_v92_parent_sha256']
 parent=json.loads(b);assert len(parent)==693 and parent[metadata['question_root']]==qr and parent[metadata['claim_root']]==cr
 print('Both complete roots equal the corresponding authoritative parent objects.')
save('Crosswalk.json',dict(metadata=metadata,summary=summary,questions=questions,claims=claims,findings=findings,studies=study_index))
print(summary)
