"""Optional audit from the eleven original evidence ZIPs. See README.md."""
import csv,gzip,hashlib,io,json,re,sys,zipfile
from pathlib import Path
from collections import defaultdict
HOME=Path(__file__).resolve().parent
ARCH=json.loads((HOME/'Archives.json').read_text())
BASE=Path(sys.argv[1]); F=[]
for doc in ARCH:
 p=BASE/doc['archive']; n=p.name
 if not p.exists():
  p=BASE/n
 if not p.exists():p=next(BASE.glob('*/'+n))
 with open(p,'rb') as stream: assert hashlib.sha256(stream.read()).hexdigest()==doc['sha256'],p
 F.append(zipfile.ZipFile(p))
def get(i,fn):
 b=F[i].read(fn)
 if fn.endswith('.gz'):b=gzip.decompress(b)
 return b
def csvread(b):return csv.DictReader(io.TextIOWrapper(io.BytesIO(b),encoding='utf-8-sig',newline=''))
def gzsave(name,rows):
 out=io.StringIO(newline='');w=csv.DictWriter(out,rows[0].keys(),lineterminator='\n')
 w.writeheader();w.writerows(rows)
 with (HOME/(name+'.csv.gz')).open('wb')as raw:
  with gzip.GzipFile(filename='',fileobj=raw,mode='wb',mtime=0)as dst:dst.write(out.getvalue().encode())
g=list(csvread(get(10,'IPR-1/input/groups.csv')))
main={k.split(',')[0]:a[0] for k,a in json.loads(get(10,'IPR-1/input/versions.json'))['main'].items()}
letters={k:''.join(w)for k,w in main.items()}
G=[];M={};index={}
for row in g:
 if int(row['nonprose']): continue
 l=row['locus'].split(',')[0];a=int(row['group'])-1;w=main[l][a]
 assert w==row['reading'] and w, row
 i=sum(map(len,main[l][:a]))
 k=l+':'+str(a+1)
 d=dict(address=k,line=l,group=a+1,start=i,end=i+len(w),index=int(row['index']),run=row['run'],sheet=row['sheet'],hand=row['hand'],reading=w)
 G.append(d); M[k]=d;index[d['index']]=d
assert len(G)==31830 and len(main)==3986 and sum(len(x['reading']) for x in G)==170817
gzsave('Groups',G)
def simple(l,a,b):
 a=int(a);b=int(b)
 assert 0<=a<b<=len(letters[l]),(l,a,b,letters[l])
 return f'{l}@{a}-{b}'
def window(s,n=4):
 a=M[s];b=index[a['index']+int(n)-1]
 assert a['line']==b['line'] and a['run']==b['run'],(s,n)
 return simple(a['line'],a['start'],b['end'])
def as_span(l,a,m,b):
 if l==m:return simple(l,a,b)
 # Consecutive retained prose lines in source order
 x=order[l];y=order[m]
 assert x<y,(l,m)
 return '+'.join([simple(l,a,len(letters[l]))]+[simple(u,0,len(letters[u]))for u in names[x+1:y]]+[simple(m,0,b)])
names=list(main);order={l:i for i,l in enumerate(names)}
def parse(t):
 x,y=t.split('–');l,a=x.split('@');m,b=y.split('@') if '@' in y else(l,y)
 return as_span(l,a,m,b)
def reading(t):
 return ''.join(letters[l][int(a):int(b)]for s in t.split('+')for l,ab in[s.split('@')]for a,b in[ab.split('-')])
def clean(t):return re.sub(r'[ /|]','',t)
out=[];meta=[]
def source(i,code,fn,desc):
 b=get(i,fn)
 global current
 current=dict(study=ARCH[i]['study'],code=code,source=fn,selection=desc,expanded_sha256=hashlib.sha256(b).hexdigest(),source_rows=0)
 meta.append(current)
 for j,d in enumerate(csvread(b),1):
  current['source_rows']=j
  yield j,d
def emit(j,r,sp,status='',label='',texts=()):
 assert sp
 for t,w in zip(sp,texts,strict=bool(texts)):
  assert reading(t)==clean(w),(current['code'],j,t,w,reading(t))
 out.append(dict(record=current['code']+'-'+str(j),study=current['study'],series=current['code'],row=j,source_id=label,scope=status,spans=' '.join(sp)))
def pair(j,d):
 sp=[simple(d['line'+u],d['start'+u],d['end'+u])for u in '12']
 if 'category'in d:status=d['category']
 else:status='edits='+d['edits']
 emit(j,d,sp,status,d.get('id',d.get('main_id','')),[d['text']]*2 if 'text'in d else [d['text1'],d['text2']])
def turn(j,d):
 sp=[as_span(d['line'+u],d['offset'+u],d['last_line'+u],d['end_offset'+u])for u in '12']
 emit(j,d,sp,'edits='+d['edits'],'',[d['text1'],d['text2']])
for j,d in source(0,'QM','Quire_M/main/maximal.csv','Primary and strict maximal comparisons, with assignment and packing flags'):
 if d['mode'] in ('primary','strict'):
  emit(j,d,[window(d['start'+u],d['length'])for u in '12'],d['mode']+' assigned='+d['assigned']+' packed='+d['packed'],d['id'],[d['text1'],d['text2']])
for k,fn,desc in [('X12','exact_crosswalk','Exact main placements at 16+ characters'),('L12','long','Long main representatives'),('S12','shortlist','Selected long pairs')]:
 for j,d in source(1,k,'Study12/outputs/'+fn+'.csv',desc):pair(j,d)
for j,d in source(1,'T12','Study12/turns/maximal.csv','Turn diagnostics, shorter span at least 25 characters'):
 if int(d['shorter'])>=25:turn(j,d)
for j,d in source(2,'S13','Study13/records/shortlist.csv','Photographed shortlist'):pair(j,d)
for j,d in source(2,'T13','Study13/records/turn.csv','Selected turn'):turn(j,d)
for j,d in source(2,'O13','Study13/analysis/local_olchedy.csv','Photographed olchedy examples'):
 emit(j,d,[simple(d['line'],d['start'],int(d['start'])+7)],'width_px='+d['width'],texts=['olchedy'])
for j,d in source(3,'O14','Study14/types/olchedy.csv','Every main olchedy occurrence'):
 if d['version']=='main':emit(j,d,[simple(d['line'],d['start'],int(d['start'])+7)],'break_after_ol='+d['break_after_ol'],texts=['olchedy'])
for j,d in source(3,'X14','Study14/exact/main.csv.gz','All main exact placements from 12 characters, shorter same-line and shorter differing cuts on both sides'):
 if int(d['length'])>=12 or int(d['same_line'])or d['category'] not in ('same','one_side'):pair(j,d)
for j,d in source(3,'E14','Study14/edits/main_best.csv.gz','All main edited winners'):
 if d['winner']=='1':pair(j,d)
for j,d in source(4,'P15','Study15/records/sites.csv','All site probes with repeated placements retained'):
 emit(j,d,[simple(d['line'],d['start'],int(d['start'])+len(clean(d['main'])))],d['location'],d['id']+'/'+d['side']+'/'+d['probe'],[d['main']])
for j,d in source(4,'E15','Study15/records/edited.csv','Edited comparison series'):pair(j,d)
for j,d in source(5,'M16','Study16/sheets/M1_sites.csv','Primary and strict M-1 links'):
 emit(j,d,[window(d['start'+u])for u in '12'],d['mode']+' selected='+d['selected'],d['id'],[d['text1'],d['text2']])
for i,k,fn,desc in [(5,'N16','Study16/network/representatives.csv','Main representatives in the M-1 search'),(6,'N108','F108/census/all_links.csv.gz','Main comparisons in all modes except approximate character modes below 30 characters')]:
 for j,d in source(i,k,fn,desc):
  if d['version']!='main' or (i==6 and d['mode'].endswith('chars') and int(d['width'])<30):continue
  emit(j,d,[parse(d[u])for u in 'ab'],d['mode']+' width='+d['width'],'',[d['text1'],d['text2']])
for j,d in source(6,'F108','F108/flanks/double_pairs.csv','Main double with left and right flanks'):
 if d['version']=='main':emit(j,d,[window(index[M[d[k]]['index']-1]['address'])for k in ('site1','site2')])
for j,d in source(6,'T108','F108/census/f108_turns.csv','All main turn alignment pairs'):
 if d['version']=='main':emit(j,d,[parse(d[u])for u in 'ab'],'','',[d['text1'],d['text2']])
for j,d in source(7,'C4','Combo/direct/matches.csv','Main observed within-line A, B and C triples. No invented D'):
 if d['version']=='main' and d['scope']=='within':emit(j,d,[window(d['positions'].split('..')[0],3)],d['target'],'',[d['groups']])
for j,d in source(7,'FRAME','Combo/families/frames.csv.gz','Observed members of main within-line partial and complete frames'):
 if d['reading']=='main' and d['scope']=='within':
  emit(j,d,[window(s,3) for u in 'ABCD'for s in d['sites'+u].split()],d['present']+' slots='+' '.join(u for u in 'ABCD'for s in d['sites'+u].split()))
for j,d in source(8,'LOC','Place/inventory/events.csv','Every main two-change inventory comparison'):
 if d['reading']=='main':emit(j,d,[window(d[k],3)for k in ('at1','at2')],d['edit1']+' '+d['edit2']+' same='+d['same_inventory']+' swap='+d['whole_swap'],'',[d['text1'],d['text2']])
for j,d in source(8,'FIVE','Place/five/pairs.csv','Five focal comparisons'):
 emit(j,d,[window(d[k],3)for k in ('first','second')],d['letter'],'',[d['text1'],d['text2']])
for j,d in source(8,'WIN','Place/windows/cases.csv','Recorded main cases from the placement windows'):
 if d['reading']=='main':emit(j,d,[window(d[k],d['width']) for k in ('line_a','line_b')],d['letter'],'',[d['text_a'],d['text_b']])
for j,d in source(9,'REG','Bridge/regions/regional.csv','Main regional pairs of width 3 to 6'):
 if d['reading']=='main':emit(j,d,[window(d['line_'+u]+':'+d['group_'+u],d['width'])for u in 'ab'],'width='+d['width'],'',[d['forms_a'],d['forms_b']])
for j,d in source(9,'COPY','Bridge/overlap/copies.csv','Main exact triple pairs on separate lines'):
 if d['reading']=='main':emit(j,d,[window(d[k],3)for k in ('at1','at2')],'','',[d['seq']]*2)
for j,d in source(9,'CHAIN','Bridge/overlap/chains.csv','Main coordinated chain in A–F order. Its three comparisons are AB, CD, EF'):
 if d['reading']=='main':emit(j,d,[window(d[u],3)for u in 'ABCDEF'],d['letters'],'',[d['text'+u]for u in 'ABCDEF'])
for j,d in source(9,'BLANK','Bridge/recovery/facewide.csv','All historical blank locations including unclean windows'):
 emit(j,d,[window(d['line']+':'+d['first'])],'clean='+d['clean']+' strict='+d['strict']+' candidates='+d['n']+' includes='+d['contains'],'',[d['truth']])
for j,d in source(9,'DONOR','Bridge/recovery/assignments.csv','Archived main donor addresses, in supplied order in each assignment. No new completion'):
 if d['reading']=='main':emit(j,d,[window(d['line'+u]+':'+d['g'+u],3)for u in '12'],'agrees='+d['agrees'],'',[d['donor1'],d['donor2']])
edges=[]
for j,d in source(10,'IPR','IPR-1/coord/split.csv','Four-group relationship key including diagnostics and exclusions'):
 assert j==int(d['id'])
 edges.append(d)
 emit(j,d,[window(d[k])for k in ('first','second')],d['part']+' strict='+d['strict'],j)
for j,d in source(10,'TEST','IPR-1/results/directions.csv','Held-out directed target ranks. Two searches per pair'):
 emit(j,d,[window(index[int(d[k])]['address'])for k in ('q','c')],'ABCDE='+str(int(float(d['ABCDE'])))+' Z='+str(int(float(d['Z'])))+' N='+d['n'],d['id'])
assert len(edges)==1196
gzsave('Edges',edges); gzsave('Records',out)
(HOME/'Sources.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
print(len(out),'records from',len(meta),'tables')
