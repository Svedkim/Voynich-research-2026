"""Search IPR-1 references and shared main-reading addresses in the selected register."""
from build import HOME,load,csvrows,overlap,intervals
import argparse,csv,json,sys
from collections import Counter
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--at',help='Line f108v.52, group f108v.52:3, or character interval f108v.52@10-35')
p.add_argument('--record',help='Unique series-row ID such as BLANK-8784 or IPR-901')
p.add_argument('--reuse',help='Show the same full set of spans as a given record, ignoring order')
p.add_argument('--source-id',help='Original identifier. Use with --series to fix its namespace')
p.add_argument('--series',help='Series code or comma-separated list, such as QM,M16')
p.add_argument('--study',help='Full navigation ID')
p.add_argument('--edge',type=int,help='IPR edge ID between 1 and 1196')
p.add_argument('--level',choices=('exact','covered','touch'),default='exact',help='Two endpoints equal, two contained, or any character in common')
p.add_argument('--limit',type=int,default=15,help='Maximum printed records, 0 for all')
p.add_argument('--json',action='store_true',help='Machine-readable results')
p.add_argument('--photos',type=str,help='Optional path to Photographic_Observations.csv, returns same-line references with --at')
a=p.parse_args()
if a.photos and not a.at:p.error('--photos needs a line in --at')
if a.limit<0:p.error('limit must be nonnegative')
src={d['code']:d for d in load('Sources')}; archive={d['study']:d for d in load('Archives')}
series=a.series.split(',') if a.series else list(src)
if set(series)-set(src):p.error('Unknown series. Choose from '+', '.join(src))
if a.study and a.study not in archive:p.error('Unknown study ID')
loc=None;phot=[]
if a.at:
 if ':' in a.at:
  g=next((r for r in csvrows('Groups')if r['address']==a.at),None)
  if not g:p.error('Unknown main group')
  loc=g['line'],int(g['start']),int(g['end'])
 elif '@' in a.at:
  line,s=a.at.split('@');lo,hi=map(int,s.split('-'))
  if lo<0 or lo>=hi:p.error('Use a positive-width half-open interval')
  loc=line,lo,hi
 else:loc=a.at,0,1000000
 if loc[0]not in load('Lines'):p.error('Unknown retained line')
 if a.photos:
  with open(a.photos,encoding='utf-8-sig',newline='')as f:
   phot=[r['observation_id']for r in csv.DictReader(f)if r['line']==loc[0]]
if a.reuse:
 d=next((r for r in csvrows('Dependencies')if r['record']==a.reuse),None)
 if not d:p.error('No record named '+a.reuse)
 rep=d['same_locations']
e=None
if a.edge!=None:
 e=next((r for r in csvrows('Edges')if int(r['id'])==a.edge),None)
 if not e:p.error('IPR edge out of range')
found=[];counts=Counter()
for r,d in zip(csvrows('Records'),csvrows('Dependencies'),strict=True):
 assert r['record']==d['record']
 if r['series']not in series or (a.study and r['study']!=a.study):continue
 if a.source_id and r['source_id']!=a.source_id:continue
 if a.record and r['record']!=a.record:continue
 if loc and not overlap(r,*loc):continue
 if e and e['id']not in d[a.level+'_edges'].split():continue
 if a.reuse and d['same_locations']!=rep:continue
 counts[r['series']]+=1
 if not a.limit or len(found)<a.limit:
  found.append(dict(**r,archive=archive[r['study']]['archive'],source=src[r['series']]['source'],dependency=d))
summary=dict(total=sum(counts.values()),shown=len(found),series=counts,edge=e,records=found)
if a.photos:summary['same_line_only']=phot
if a.json:print(json.dumps(summary,indent=2,ensure_ascii=False))
else:
 print(sum(counts.values()),'selected rows,',len(found),'shown.',dict(counts))
 if e:print('IPR edge',a.edge,e['first'],e['second'],e['kind'],'family',e['family'],'part',e['part'],'block',e['block'])
 for x in found:
  d=x['dependency']
  print(x['record'],x['spans'],'|',x['scope'],'|',x['source'],'row',x['row'],'| IPR same locations',d['exact_edges']or '—','| total uses',d['uses'])
 if a.photos:print('Photographs sharing this line only',*phot)
