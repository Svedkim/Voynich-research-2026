import json, pathlib, io, csv, hashlib, zipfile, gzip, graphlib, collections, sys
if not __debug__:sys.exit("Run without -O")
# Pass the candidate package directory. The optional second argument is
# a clean checkout of the pinned scientific source revision.
C=pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parents[1]
repo=pathlib.Path(sys.argv[2]).resolve() if len(sys.argv)>2 else None
def sha(b):return hashlib.sha256(b).hexdigest()
def git(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def uniq(p):
 a=dict(p);assert len(a)==len(p)
 return a
def strict(b):
 def bad(c):raise ValueError(c)
 return json.loads(b.decode('utf8'),object_pairs_hook=uniq,parse_constant=bad)
def read(p):return strict((C/p).read_bytes())
def compact(d):return json.dumps(d,separators=(',',':'),ensure_ascii=False,sort_keys=True).encode()
def serial(d):return (json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode()
def distinct(a):
 assert len(a)==len(set(a))
 return set(a)
for line in pathlib.Path(__file__).with_suffix('.sha256').read_text().splitlines():
 digest,path=line.split('  ',1)
 assert sha((C/path).read_bytes())==digest,path
auth=dict(sha256='ac9a194331fba24a95d0d48c6a21b279e01954d68cf8ff47155f7185e395d52e',bytes=48568762,git_blob_sha1='13accffa3654e4e9b0f144eb122bd520b1d9cbf5',authoritative_corpus='01_CANONICAL_CORPUS/CURRENT/voynich_project_compendium_v9.2.json.zip',member='voynich_project_compendium_v9.2_CANDIDATE.json',activation_receipt='01_CANONICAL_CORPUS/VALIDATIONS_AND_MERGES/VOYNICH_v9.2_ACTIVATION_RECEIPT_2026-12-20.json')
name='voynich_project_compendium_v9.3_CANDIDATE.json'
b=(C/(name+'.zip')).read_bytes()
print('ZIP',len(b),sha(b),git(b))
with zipfile.ZipFile(io.BytesIO(b))as z:
 assert len(z.infolist())==1 and z.namelist()==[name] and z.testzip()==None
 f=z.infolist()[0]
 assert f.header_offset==0 and f.flag_bits&1==0 and not f.is_dir() and not z.comment and b[-22:-18]==b'PK\x05\x06'
 data=z.read(name)
print('JSON',len(data),sha(data),git(data))
d=strict(data);assert data==serial(d)
recv=read('Validation.json')
assert (recv['filename'],recv['zip_sha256'],recv['sha256'],recv['bytes'],recv['root_count'],recv['activation'])==(name,sha(b),sha(data),len(data),len(d),False)
assert sha(b)=='9b83c2852ac0e8452f36925eb85473d494b3049660095732b9983665c428654d'
assert sha(data)=='680bac8a6d00cb8eaf0921c19c1862eb4d74d1043f9ef9c5dd5bf62cb8e40e79'
p=dict(list(d.items())[:693])
p['project_metadata']=d['integrity_v9_3_v0_1']['parent_metadata']
parent=serial(p)
if repo:
 with zipfile.ZipFile(repo/auth['authoritative_corpus']) as parent_zip:
  assert parent_zip.read(auth['member'])==parent
assert sha(parent)==auth['sha256']=='ac9a194331fba24a95d0d48c6a21b279e01954d68cf8ff47155f7185e395d52e'
assert len(parent)==auth['bytes']==48568762 and git(parent)==auth['git_blob_sha1']
p=strict(parent)
assert list(d)[:693]==list(p) and len(d)==704 and len(p)==693
assert [k for k in p if serial(d[k])!=serial(p[k])]==['project_metadata']
old='root_object_registry_v1_55';new='root_object_registry_v1_56'
m=d['project_metadata'];scope=m['current_scope']
for z in [m,scope]:
 t=p['project_metadata'];t=t if z==m else t['current_scope']
 print('metadata changes',sorted(k for k in set(t)|set(z)if t.get(k)!=z.get(k)))
nav=read('Candidate_Navigation.json')
ids=nav['roots']
assert list(ids.values())==list(d)[693:] and new==ids['registry']
r=d[new];pr=p[old]
man=d[ids['manifest']]
assert nav==scope['candidate_navigation']==man['navigation']==r['candidate_navigation']
assert nav['corpus']==name and nav['active']==nav['parent']=='v9.2' and nav['version']=='v9.3'
assert nav['authority']==read('Sources.json')['authority']['path'] and nav['active_receipt']==auth['activation_receipt']
assert scope['senior_status']=='ACTIVE' and scope['external_authoritative_version']=='9.2' and scope['candidate_only'] and not scope['automatic_successor_authorized']
up=m['upload_recommendation']
assert up['authoritative_live_compendium']==auth['authoritative_corpus'] and up['authoritative_member']==auth['member']
assert not nav['author_approval'] and not nav['installed'] and nav['candidate_only'] and nav['junior_independent']
assert nav['closed']==['Physical Boundary'] and nav['held']==['Study 17','Another reconstruction investigation','Successive-line investigation','Separate olchedy census','Wider spacing design','Option A','Experiment 01','25,140-pair design']
assert nav['read_order']==pr['candidate_navigation']['read_order']+[ids['view']]
assert read('Scientific_View_v9.3_CANDIDATE.json')['ordered_views']==[d[k]for k in nav['read_order']]
assert d[ids['view']]['held']==nav['held'] and d[ids['view']]['markdown'].encode()==(C/'SYNTHESIS.md').read_bytes()
assert not any(man[k] for k in ('author_approval','canonical_installation','new_experiment','independent_scientific_vote'))
assert all(d[k]['candidate_only']and d[k]['junior_independent'] and not d[k]['automatic_successor_authorized'] and d[k]['artifact_metadata']['study_id']==k and d[k]['status']==d[k]['artifact_metadata']['status']=='RELEASE_CANDIDATE_PENDING_AUTHOR_APPROVAL'for k in ids.values())
restored=dict(list(d.items())[:693]);integ=d[ids['integrity']];restored['project_metadata']=integ['parent_metadata']
assert serial(restored)==parent and (integ['parent_bytes'],integ['parent_sha256'],integ['parent_roots'])==(len(parent),sha(parent),len(p))
assert m['merge_history'][:-1]==p['project_metadata']['merge_history']
def routes(r):return {k:v for k,v in r.items() if k.startswith('live_')}
assert set(routes(r))==set(routes(pr))and set(routes(r).values())<=set(d)
changed={k:v for k,v in routes(r).items()if v!=pr[k]}
assert changed==dict(live_root_registry=new,live_root_object_registry=new,live_release_manifest=ids['manifest'],live_integrity_record=ids['integrity'],live_release_validation_trace=ids['validation'],live_validation_trace=ids['validation'])
for k,v in [('root_object_registry',new),('release_manifest',ids['manifest']),('integrity_record',ids['integrity']),('validation_trace',ids['validation'])]:assert scope[k]==v
o=uniq([(v['object_id'],v) for v in r['objects']]);assert set(o)==set(d) and len(o)==r['object_count']
updated=[v['object_id']for v in pr['objects']if o[v['object_id']]!=v]
assert set(updated)==set(pr['candidate_navigation']['roots'].values())|{'project_metadata'}
for k in ids.values():assert o[k]['registry_view_status']=='CANDIDATE_ONLY'and o[k]['version']==d[k]['artifact_metadata']['version']
edges=distinct([(u['predecessor'],u['successor']) for u in r['supersession_edges']])
assert r['supersession_edges'][:-1]==pr['supersession_edges'] and r['supersession_edges'][-1]==dict(predecessor=old,successor=new)
assert len(edges)==257 and edges=={(k,s) for k,v in o.items() for s in distinct(v['declared_successors'])}
assert set(graphlib.TopologicalSorter({k:v['declared_successors']for k,v in o.items()}).static_order())==set(d)
assert all((not v['declared_successors'] and v['successor']==None)or v['successor']in v['declared_successors']for v in o.values())
assert r['supersedes']==r['artifact_metadata']['supersedes']==old and o[old]['successor']==new
print('routes, distinct, changed, edges, rows updated',len(routes(r)),len(set(routes(r).values())),len(changed),len(edges),len(updated))
cross=d[ids['crosswalk']]['crosswalk'];assert cross==read('reconcile/Crosswalk.json')
src=read('Sources.json');ss=src['studies'];fs=cross['findings']
assert src==d[ids['studies']]['sources'] and set(ss)==set(cross['studies'])==distinct(nav['completed_after_parent'])
assert src['commit']==nav['source_commit']==recv['source_commit']==man['source_commit']=='d0c63c6713ed9441f9643a6dbae8650b55a1f6ed'
for kind,key,reverse,count in [('questions','records','question_ids',398),('claims','claims','claim_ids',56)]:
 raw=p[nav['baseline'][kind]]
 assert sha(compact(raw))==cross['metadata'][kind[:-1]+'_root_sha256']
 oldrows=raw[key];rows=cross[kind];assert set(oldrows)==set(rows) and len(rows)==count
 if kind=='questions':assert collections.Counter(v['audit_verdict'] for v in oldrows.values())==cross['summary']['historical_audit']
 for k,w in rows.items():
  a=oldrows[k];assert k==w['id'] and w['source_sha256']==sha(compact(a))
  assert w['disposition']==a.get('audit_verdict',a.get('review_judgment')) and w['interpretation']==a.get('current_reading',a.get('answer_and_limit',a.get('action')))
  assert w['title']==a.get('question',a.get('heading'))
  assert all(a[f]==w[f]for f in a.keys()&w.keys())
  assert (w['treatment']=='outside_scope')==(not w['finding_ids'])
  assert distinct(w['study_ids'])=={fs[f]['study_id']for f in distinct(w['finding_ids'])}
 for tab,key in [(fs,'finding_ids'),(cross['studies'],'study_ids')]:
  for k,w in tab.items():assert distinct(w[reverse])=={a for a,x in rows.items() if k in x[key]}
 counts=collections.Counter(w['treatment']for w in rows.values())
 assert counts==cross['summary'][kind[:-1]+'_treatments']
 print(kind,counts)
assert cross['summary']['dispositions_changed']==0
dep=d[ids['dependencies']]
assert dep['register']==read('evidence/Shared_Evidence.json')and dep['lines']==read('evidence/Lines.json')
for path,digest in dep['external_detail_sha256'].items():assert sha((C/path).read_bytes())==digest
assert set(dep['by_study'])==set(ss)
for k,w in dep['by_study'].items():
 assert distinct(w['findings'])=={f for f in fs if fs[f]['study_id']==k}==distinct(cross['studies'][k]['finding_ids'])
 assert distinct(w['series'])=={s['code']for s in dep['register']['series']if s['study']==k}
for kind,file,key,index in [('photographs','Photographic_Observations','observation_id','photographs'),('negatives','Negative_Results','finding_id','negative_results')]:
 rows=d[ids[kind]]['records']
 assert rows==list(csv.DictReader((C/('photoneg/'+file+'.csv')).open(encoding='utf-8-sig',newline='')))
 assert distinct([w[key]for w in rows])==distinct([i for t in dep['by_study'].values()for i in t[index]])
 for k,w in dep['by_study'].items():assert set(w[index])=={a[key] for a in rows if a['study_id']==k}
 print(kind,len(rows))
print('Root, route, parent and crosswalk checks passed')
import io,csv,collections,zipfile,pathlib,gzip,json

P=C/'photoneg'
Z=zipfile.ZipFile(P/'Sources.zip')
def readcsv(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
sources={}
for r in readcsv(P/'Sources.csv'):
 n=r['source_member']
 f=Z.read(n).decode('utf-8-sig')
 rows=list(csv.DictReader(io.StringIO(f),delimiter='\t' if n.endswith('.tsv')else ','))
 assert len(rows)==int(r['records']) and n not in sources
 sources[n]=(r['study_id'],len(rows))
def check(k,p,a):
 assert sources[p][0]==k,(k,p)
 for arg in a.split(','):
  v=list(map(int,arg.split('-')))
  assert 1<=v[0]<=v[-1]<=sources[p][1],(p,arg)
for f in ['Photographic_Observations','Negative_Results']:
 rows=readcsv(P/(f+'.csv'))
 total=0
 for r in rows:
  check(r['study_id'],r['source_member'],r.get('source_row',r.get('source_rows')))
  for t in r['related_sources'].split():
   p,a=t.rsplit('#',1);check(r['study_id'],p,a);total+=1
 print(f,len(rows),total)
E=C/'evidence'
def table(file):return csv.DictReader(gzip.open(E/(file+'.csv.gz'),'rt',encoding='utf-8-sig',newline=''))
lines=json.loads((E/'Lines.json').read_bytes());reg=json.loads((E/'Shared_Evidence.json').read_bytes());series={s['code']:s for s in reg['series']}
gaddr={};end=collections.Counter()
for g in table('Groups'):
 l=g['line'];addr=g['address'];a,b=int(g['start']),int(g['end'])
 assert addr==l+':'+g['group'] and addr not in gaddr and 0<=a<b and end[l]<=a and b-a==len(g['reading'])
 gaddr[addr]=g;end[l]=b
assert set(end)==set(lines)
scount=collections.Counter();lc=collections.defaultdict(collections.Counter);foot=collections.defaultdict(list)
records={}
for r in table('Records'):
 s=r['series'];sr=series[s]
 assert 1<=int(r['row'])<=sr['source_rows'] and r['study']==sr['study'] and r['record']==s+'-'+r['row'] and r['record']not in records
 records[r['record']]=r;scount[s]+=1
 touched=set()
 for span in r['spans'].replace('+',' ').split():
  l,bounds=span.split('@');a,b=map(int,bounds.split('-'))
  assert 0<=a<b<=end[l],(span,r)
  touched.add(l)
 for l in touched:lc[l][s]+=1
 foot[tuple(sorted(r['spans'].split()))].append(r['record'])
assert scount=={s:row['records']for s,row in series.items()}
assert all(lc[k]==l['series']and sum(lc[k].values())==l['records']for k,l in lines.items())
print('Records, lines, groups (total), footprints',len(records),sum(bool(x)for x in lc.values()),len(gaddr),len(foot))
edges={e['id']for e in table('Edges')}
deps=set()
for d in table('Dependencies'):
 k=d['record'];assert k not in deps and k in records
 deps.add(k)
 assert set(d['groups'].split())<=gaddr.keys()
 for field in ('exact_edges','covered_edges','touch_edges'):assert set(d[field].split())<=edges
 occ=foot[tuple(sorted(records[k]['spans'].split()))]
 assert len(occ)==int(d['uses']) and len(set(records[ii]['study']for ii in occ))==int(d['studies']) and d['same_locations']in occ
assert deps==records.keys()
print('Dependency rows, edges',len(deps),len(edges))
position={};touch=collections.defaultdict(set);edge_pairs={};anchor=collections.defaultdict(set)
for address,g in gaddr.items():
 for j in range(int(g['start']),int(g['end'])):
  key=g['line'],j
  assert key not in position
  position[key]=address
for r in table('Edges'):
 def endpoint(col):
  l,first=r[col].split(':');sg=[gaddr[l+':'+str(i)]for i in range(int(first),int(first)+4)]
  assert len({g['run']for g in sg})==1
  return frozenset((l,j)for g in sg for j in range(int(g['start']),int(g['end'])))
 a,b=endpoint('first'),endpoint('second');eid=r['id']
 edge_pairs[eid]=a,b
 for pos in a|b:touch[pos].add(eid)
 anchor[frozenset([a,b])].add(eid)
active=set();count=collections.Counter()
def positions(span):
 points=set()
 for part in span.split('+'):
  line,interval=part.split('@');a,b=map(int,interval.split('-'))
  points.update((line,i)for i in range(a,b))
 return frozenset(points)
for d in table('Dependencies'):
 r=records[d['record']]
 spans=[positions(s) for s in r['spans'].split()]
 points=set.union(set(),*spans)
 active|=points
 assert set(d['groups'].split())=={position[pos] for pos in points}
 exact=anchor[frozenset(spans)] if len(spans)==2 else set()
 touched=set().union(*(touch[p]for p in points))
 covered=set()
 for eid in touched:
  a,b=edge_pairs[eid]
  if any(i!=j and a<=u and b<=v for i,u in enumerate(spans)for j,v in enumerate(spans)):covered.add(eid)
 assert set(d['exact_edges'].split())==exact,(r['record'],exact)
 assert set(d['covered_edges'].split())==covered
 assert set(d['touch_edges'].split())==touched
 count['exact']+=len(exact);count['covered']+=len(covered);count['touched']+=len(touched)
print('Recomputed edge memberships',len(active),len({position[p] for p in active}),count)

assert (len(active), len({position[p]for p in active}),len(foot),len(deps))==(130639,25304,54890,58615)
assert count==dict(exact=1897,covered=2647,touched=322710)
if not repo:
 print('PASS for package and pinned parent digest. External source checkout omitted.')
 sys.exit(0)
def git(b):
 return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b):
 return hashlib.sha256(b).hexdigest()
def check(b):
 return json.loads(b.read_bytes())
def csvfile(p):
 return list(csv.DictReader((C/p).open(encoding='utf-8-sig',newline='')))
import subprocess
revision='d0c63c6713ed9441f9643a6dbae8650b55a1f6ed'
tree={}
for item in subprocess.check_output(['git','-C',str(repo),'ls-tree','-r','-z',revision]).split(b'\0'):
 if item:
  details,path=item.decode().split('\t',1)
  mode,kind,oid=details.split()
  tree[path]=mode+' '+oid

src=check(C/'Sources.json')
for k in ('parent','authority','receipt','register'):
 f=src[k];assert tree[f['path']]=='100644 '+f['git_blob']
reg=repo/src['register']['path']
assert git(reg.read_bytes())==src['register']['git_blob']
rs={r['id']:r for r in check(reg)['entries'] if r['section'].startswith('Research after v9.2')}
assert rs=={k:r['entry'] for k,r in src['studies'].items()}
v=check(C/'reconcile/Crosswalk.json')
for f,a in v['metadata']['source_files'].items():
 b=gzip.decompress((C/('reconcile/input/'+f+'.gz')).read_bytes())
 assert git(b)==a['git_blob']==tree[a['path']].split()[-1] and sha(b)==a['sha256']
ev=check(C/'evidence/Sources.json')
archives={i['study']:i for i in check(C/'evidence/Archives.json')}
photo=csvfile('photoneg/Sources.csv')
obs=check(C/'reconcile/input/observations.json')
cnt=collections.Counter()
with zipfile.ZipFile(C/'reconcile/input/observations.zip') as oz,zipfile.ZipFile(C/'photoneg/Sources.zip') as pz:
 assert sorted(oz.namelist())==sorted(obs)==sorted({p for f in v['findings'].values() for p in f['sources']})
 assert sorted(pz.namelist())==sorted(i['source_member'] for i in photo)
 for k,st in src['studies'].items():
  e=st['entry'];scope=e['scope'];all_paths=sorted(p for p in tree if p.startswith(scope))
  assert e['path'] in all_paths and set(e['related'])<=set(all_paths)
  assert st['objects']==[dict(path=p,git_blob=tree[p].split()[-1])for p in all_paths]
  cnt['tree']+=len(all_paths)
  archive=archives[k];assert scope+st['archive']==archive['archive']
  assert st['parts']==([archive['archive']] if archive['archive'] in all_paths else [archive['archive']+'.%03d'%(i+1)for i in range(len(st['parts']))])
  assert [p for p in all_paths if p.startswith(archive['archive'])]==st['parts']
  data=io.BytesIO()
  for p in st['parts']:
   b=(repo/p).read_bytes();assert git(b)==tree[p].split()[-1]
   data.write(b)
   cnt['parts']+=1
  assert sha(data.getbuffer())==st['joined_sha256']==archive['sha256']
  cnt['zips']+=1
  with zipfile.ZipFile(data) as z:
   assert len(set(z.namelist()))==len(z.namelist())
   for x in photo:
    if x['study_id']!=k:continue
    p=x['source_member'];a=z.read(p);assert sha(a)==x['sha256'] and pz.read(p)==a
    assert x['archive_sha256']==st['joined_sha256'] and x['archive']==st['archive']
    cnt['photos']+=1
   for p,x in obs.items():
    if x['source_archive'].split('/')[-1]!=st['archive']: continue
    a=z.read(p);assert sha(a)==x['member_sha256'] and oz.read(p)==a
    assert x['source_archive']==archive['archive'] and x.get('archive_study_id',x['study_id'])==k
    cnt['obs']+=1
   for x in ev:
    if x['study']!=k:continue
    p=x['source'];a=z.read(p);a=gzip.decompress(a) if p.endswith('.gz')else a
    assert sha(a)==x['expanded_sha256'],(k,p)
    cnt['series']+=1
  print(k,len(all_paths),len(st['parts']),len(data.getbuffer()),flush=True)
assert (cnt['photos'],cnt['obs'],cnt['series'])==(len(photo),len(obs),len(ev))
print(cnt)
print('PASS with source checkout')
