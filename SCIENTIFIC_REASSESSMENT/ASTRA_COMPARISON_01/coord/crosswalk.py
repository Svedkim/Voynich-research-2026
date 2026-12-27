"""Join ASTRA addresses to the stored nodes and routes. Preserve repeated window use."""
import csv,hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
x=(root/'explorer.html').read_bytes()
assert hashlib.sha1(b'blob %d\0'%len(x)+x).hexdigest()=='dfe5a8299c08e1436607836d0879c6f7ecdebb7c'
n,r,*_=json.loads(next(s for s in x.decode().splitlines() if s.startswith('const [N,R')).split('=',1)[1])
assert (len(n),len(r))==(198,341)
def write(fn,h,rows):
 with (root/fn).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
def routes(nodes):return ','.join(str(p['n']) for p in r if set(nodes)<=set(p['v']))
rows=[]
for t in csv.DictReader((root.parent/'model/windows.tsv').open(),delimiter='\t'):
 site=t['address'];tr=t['triple']
 hits=[k for k,(u,a,_) in n.items() if u.split(':')[0]==site and any(' '.join(a[i:i+3])==tr for i in [0,1])]
 assert t['zl_line'].count(tr)==1
 rows.append([tr,site,t['zl_start'],t['it_starts'],len(hits),','.join(n[k][0] for k in hits)])
assert len(rows)==42 and sum(bool(z[-1]) for z in rows)==11
write('network.tsv','triple address ASTRA_ZL_start IT_starts containing_nodes PN03_ZL_nodes',rows)
lookup={v[0]:int(k) for k,v in n.items()}
groups=[('542',['f76v.11:6','f84v.12:2']),('542_shift',['f76v.11:5','f84v.12:1']),('568_recto',['f84r.22:6','f108r.48:9']),('568_verso',['f84r.22:6','f108v.52:3']),('503',['f112v.16:5','f103r.53:5'])]
write('routes.tsv','study node1 text1 node2 text2 common_routes',[[kind,a,' '.join(n[str(lookup[a])][1]),b,' '.join(n[str(lookup[b])][1]),routes([lookup[a],lookup[b]])] for kind,(a,b) in groups])
print('Containing nodes and distinct matched lines',sum(z[4] for z in rows),len({z[1] for z in rows if z[4]}))
