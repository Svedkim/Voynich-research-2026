"""Build all shared-evidence outputs from the compact tables in this directory. Python 3.10+."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
import csv,gzip,json,hashlib,io
HOME=Path(__file__).resolve().parent
def load(f):return json.loads((HOME/(f+'.json')).read_text())
def dump(f,x,small=False):
 s=json.dumps(x,ensure_ascii=False,indent=None if small else 2,separators=(',',':')if small else None)
 (HOME/(f+'.json')).write_text(s+'\n')
def csvrows(name):
 with gzip.open(HOME/(name+'.csv.gz'),'rt',encoding='utf-8',newline='') as f:yield from csv.DictReader(f)
def gzsave(name,rows):
 with (HOME/(name+'.csv.gz')).open('wb')as raw,gzip.GzipFile(filename='',fileobj=raw,mode='wb',mtime=0)as gz,io.TextIOWrapper(gz,encoding='utf-8',newline='')as dst:
  w=csv.DictWriter(dst,rows[0].keys(),lineterminator='\n');w.writeheader();w.writerows(rows)
def singles(span):
 for piece in span.split('+'):
  line,ab=piece.split('@');a,b=map(int,ab.split('-'));yield line,a,b
def intervals(entry):
 for s in entry['spans'].split():yield from singles(s)
def canon(rec):return tuple(sorted(rec['spans'].split()))
def join(s):return ' '.join(map(str,sorted(s)))
def overlap(rec,line,lo,hi):
 return any(line==l and a<hi and lo<b for l,a,b in intervals(rec))
def footprints():
 maps={};indices={};meta={};pos=0
 for r in csvrows('Groups'):
  i=int(r['index']);indices[i]=r['address'];l=r['line']
  meta[l]=r['sheet'],r['hand']
  for x in range(int(r['start']),int(r['end'])):
   assert(l,x)not in maps
   maps[l,x]=(pos,i);pos+=1
 assert len(maps)==170817 and len(indices)==31830 and len(meta)==3986
 return maps,indices,meta
def gen():
 arch=load('Archives');sources=load('Sources')
 src={v['code']:v for v in sources};studies={v['study']:v for v in arch}
 assert len(studies)==11 and len(src)==30
 ordered=list(studies)
 maps,indices,meta=footprints()
 def chars(span):
  return frozenset(maps[l,x][0]for l,a,b in singles(span)for x in range(a,b))
 edges={int(e['id']):e for e in csvrows('Edges')};records=list(csvrows('Records'))
 assert len(edges)==1196 and len(records)==len({d['record']for d in records})==58615
 bykey=defaultdict(list);point=defaultdict(set);spans={};edge_exact={}
 for d in records:
  assert d['study']==src[d['series']]['study'] and int(d['row'])<=src[d['series']]['source_rows']
  bykey[canon(d)].append((d['record'],d['study']))
  if d['series']=='IPR':
   j=int(d['row']);assert j==int(d['source_id'])
   a,b=spans[j]=[chars(t)for t in d['spans'].split()]
   assert not (a&b) and all([a,b])
   for u in a|b:point[u].add(j)
   edge_exact[canon(d)]=j
 assert len(edge_exact)==1196
 def blank():return {x:set()for x in ['lines','groups','characters','exact_edges','covered_edges','touch_edges','footprints','pairs']}
 agg=defaultdict(blank);counts=Counter();line_obs=defaultdict(Counter)
 line_g=defaultdict(set);line_c=defaultdict(set);line_direct=defaultdict(set)
 result=[]; union=set();used=Counter();eligible=Counter()
 for d in records:
  combined=canon(d); series=d['series']; study=d['study']; repeated=bykey[combined]
  parts=[chars(t)for t in combined]; material=set().union(*parts)
  identity=combined in edge_exact
  matched={edge_exact[combined]} if identity else set()
  touched=set().union(*(point.get(x,())for x in material))
  covered=set()
  if len(parts)>=2:
   for j in touched:
    a,b=spans[j]
    if any(a<=p and b<=q and u!=v for u,p in enumerate(parts) for v,q in enumerate(parts)):
     covered.add(j)
  assert matched<=covered<=touched
  if series in {'M16','TEST'}:assert identity,(series,d)
  relation={'lines':set(),'groups':set(),'characters':material,'exact_edges':matched,'covered_edges':covered,'touch_edges':touched,'footprints':{combined},'pairs':{combined} if len(parts)==2 else set()}
  for l,a,b in intervals(d):
   relation['lines'].add(l)
   assert a<b
   for x in range(a,b):
    pos,i=maps[l,x];line_c[l].add(pos);line_g[l].add(i);relation['groups'].add(i)
   if identity:line_direct[l]|=matched
  for l in relation['lines']:line_obs[l][series]+=1
  for k in [series,study,'all']:
   counts[k]+=1
   for key,v in relation.items():agg[k][key].update(v)
  other={s for _,s in repeated if s!=study}
  if other:used[study]+=1
  if identity and series in {'M16','QM'}:eligible[series]+=int(edges[next(iter(matched))]['kind']=='exact')
  result.append(dict(record=d['record'],groups=' '.join(indices[g]for g in sorted(relation['groups'])),same_locations=repeated[0][0],uses=len(repeated),studies=len({s for _,s in repeated}),exact_edges=join(matched),covered_edges=join(covered),touch_edges=join(touched)))
 assert counts['S12']==counts['S13']==14 and agg['S12']['pairs']==agg['S13']['pairs']<=agg['L12']['pairs']<=agg['E14']['pairs']
 assert agg['X12']['pairs']<=agg['X14']['pairs'] and agg['O13']['footprints']<=agg['O14']['footprints']
 assert agg['E15']['pairs']<=agg['E14']['pairs']
 assert counts['TEST']==76 and len(agg['TEST']['exact_edges'])==38
 assert len(agg['REG']['exact_edges'])==36
 assert agg['FIVE']['pairs']<=agg['LOC']['pairs']
 gzsave('Dependencies',result)
 def summary(k):
  a=agg[k]
  return dict(records=counts[k],**{key:len(v)for key,v in a.items()})
 def line_info(l):
  c=line_obs[l];sh,h=meta[l]
  return dict(line=l,sheet=sh,hand=h,studies=[k for k in ordered if any(src[s]['study']==k for s in c)],records=sum(c.values()),series=dict(c),groups=len(line_g[l]),characters=len(line_c[l]),edges=sorted(line_direct[l]))
 lines={l:line_info(l)for l in meta}
 dump('Lines',lines,True)
 pairwise=[]
 for left,right in combinations(ordered,2):
  a=agg[left];b=agg[right]
  pairwise.append(dict(left=left,right=right,**{k:len(a[k]&b[k])for k in a}))
 focus='f75v.44 f75v.45 f75v.46 f75v.47 f83v.14 f80v.31 f84r.22 f108r.48 f108r.49 f108v.33 f108v.35 f108v.38 f108v.46 f108v.52 f107v.48 f113v.48 f113v.49 f78r.40 f78r.24 f82v.8 f82v.9 f51r.15 f54r.9 f106r.25 f8v.16 f101r.8'.split()
 info=dict(schema='Senior v9.3 shared evidence • 1',scope='Selected main-reading observations, reference inventories, comparison tests and eligibility records. Repeated measurements, membership and testing can share a single manuscript location. Overlap is based on transliteration addresses, not stroke boundaries or independent events.',unit='A record is a row from one selected table. Each study covers only the source rows listed in series. Counts include repeated use.',totals=summary('all'),studies=[dict(**v,**summary(v['study']),reused_records=used[v['study']],series=[s['code']for s in sources if s['study']==v['study']])for v in arch],series=[dict(**v,**summary(v['code']))for v in sources],pairwise=pairwise,sites=[lines[l]for l in focus])
 dump('Shared_Evidence',info)
 print(info['totals'])
 print('Coverage by series',[(s['code'],s['records'],s['exact_edges'])for s in info['series']])
if __name__=='__main__':gen()
