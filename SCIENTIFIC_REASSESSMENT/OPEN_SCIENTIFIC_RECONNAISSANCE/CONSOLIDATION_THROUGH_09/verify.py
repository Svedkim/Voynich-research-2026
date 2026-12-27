"""Run in this directory. Optional argument is a repository checkout at the source revision."""
import csv, hashlib, json, re, sys
from collections import Counter
from pathlib import Path
here=Path(__file__).resolve().parent
def j(p): return json.loads(p.read_text(encoding="utf-8"))
def rows(name):
    with (here/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check_csv(name,collection):
    data=rows(name)
    assert len(data)==len(collection)
    for record,expected in zip(data,collection.values()):
        assert record=={k:(', '.join(v) if isinstance(v,list) else str(v)) for k,v in expected.items()},record['id']
x=j(here/'CONSOLIDATION.json')
q,c,r,s=[x[k] for k in ['senior_questions','discovery_claims','recovery_comparisons','senior_scope_notes']]
assert set(q)=={f'r{i}' for i in range(1,399)}
assert set(c)=={f'{a}{i:02}' for a,n in zip('HSPTRZ',[6,8,7,12,8,15]) for i in range(1,n+1)}
assert len(r)==28 and len(s)==41 and len(x['senior_view'])==16
assert sum('current_recovery' in z for z in q.values())==49
assert sum('current_reading' in z for z in q.values())==52
assert {k for k,v in c.items() if v['actionable']}=={'H02','S02','T04','T07','T09','Z07'}
assert Counter(v['assessment'] for v in c.values())=={'Established':20,'Partially resolved':14,'Rejected':12,'Awaiting evidence':4,'Exhausted':6}
assert {i for i,v in c.items() if v['original_judgment'].startswith('Closed')}=={'H06','R04','R05'}
assert all(set(v['related_questions'])<=q.keys() for v in c.values())
assert all(set(v['related_entries'])<=c.keys() for v in r.values())
assert all(set(v.get('scope_notes',[]))<=s.keys() for v in q.values())
assert sum(len(v['senior_rows']) for v in r.values())==149
for i,v in r.items():
    assert set(v['senior_rows'])=={k for k,z in q.items() if z.get('recovery_route')==i}
check_csv('CLAIMS.csv',c)
check_csv('ROUTES.csv',r)
sen=rows('SENIOR.csv')
assert len(sen)==398 and {v['id'] for v in sen}==set(q)
for row in sen:
    k=row['id']
    a=q[k]
    assert row['question']==a['question'] and row['historical_verdict']==a['audit_verdict']
    assert row['current_reading']==a.get('current_reading',a['answer_and_limit'])
    assert row['related_entries']==', '.join(i for i,v in c.items() if k in v['related_questions'])
body=(here/'Evidence_Index.html').read_text(encoding='utf-8')
assert json.loads(body.split('id="payload">')[1].split('</script>')[0])==x
for p in here.glob('*.md'):
    for obj in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        if obj.startswith(('http','../')):continue
        target,_,anchor=obj.partition('#')
        other=here/target if target else p
        assert other.is_file(),(p,obj)
        if anchor:
            headings=re.findall(r'^#+ (.+)$',other.read_text(encoding='utf-8'),re.M)
            assert anchor in [h.lower().replace(' ','-') for h in headings],(p,obj)
if len(sys.argv)>1:
    repo=Path(sys.argv[1])
    root=repo/x['metadata']['paths']['senior']
    z=j(root/'Question_Register.json')
    assert z['records']==q and z['dependency_review']['notes']==s
    assert z['recovery']==j(root/'Recovery_Register.json')
    assert j(root/'Candidate_Scientific_View.json')['summary']==x['senior_view']
    for item in z['recovery']['routes']:
        assert item['register_rows']==r[item['id']]['senior_rows']
    folder=repo/x['metadata']['paths']['reconnaissance']
    inv=(folder/'CONTINUATION_08/INVENTORY.md').read_text(encoding='utf-8')
    for k,v in c.items():
        line=next(t for t in inv.splitlines() if t.startswith('| ['+k+']'))
        assert [t.strip() for t in line.split('|')[2:4]]==[v['original_title'],v['original_judgment']]
        for path in v['sources']:
            assert (folder/path.split('#')[0]).is_file(),path
    print('Source comparison passed')
if (here/'SHA256SUMS').is_file():
    for item in (here/'SHA256SUMS').read_text().splitlines():
        digest,path=item.split('  ',1)
        assert sha(here/path)==digest,path
print('56 reviews, 398 questions, 28 routes, 41 notes, 16 topics and offline data verified')
