"""Extract published tables from the eight study archives. No research runs."""
import hashlib, json, io, csv, zipfile, sys
from pathlib import Path
here=Path(__file__).resolve().parent
def tables(get):
    src=json.loads((here/'Sources.json').read_bytes())
    raw={}
    for k in src['completed']:
        a=src['records'][k]
        bundle=b''.join(get(p) for p,_ in a['files'] if '.zip' in p)
        assert hashlib.sha256(bundle).hexdigest()==next(h for n,h in a['deliverables_sha256'].items() if n.endswith('.zip'))
        raw[k.rsplit('-',1)[-1] if 'networks' in k else ('MP' if 'midpoints' in k else 'T6')]=bundle
    z={k:zipfile.ZipFile(io.BytesIO(v)) for k,v in raw.items()}
    def rows(k,p):return list(csv.DictReader(io.StringIO(z[k].read(p).decode('utf-8-sig'))))
    def member(k,n):
        if n=='archive':return raw[k]
        return z[k].read(next(p for p in z[k].namelist() if p.endswith(n)))
    ties=[]
    for names in [[(k,'input/'+f) for k in ['06','07','08','09','T6']] for f in ['pairs.csv','groups.csv']]+[[(k,'input/versions.json') for k in ['09','10','11']],[('08','archive'),('MP','cat/O08.zip')],[('MP','cat/overlaps.csv'),('T6','input/midpoint_overlaps.csv')],[('MP','alt/alternate_lines.json'),('T6','input/alternate_lines.json')]]:
        hashes={hashlib.sha256(member(*x)).hexdigest() for x in names}
        assert len(hashes)==1,names
        ties.append(dict(sha256=hashes.pop(),members=names))
    def key(w,a,b):return (w,*sorted((a,b)))
    pairs={key(r['length'],r['start1'],r['start2']):r for r in rows('09','R09/input/pairs.csv') if r['scope']=='A' and r['length'] in ('4','5','6')}
    links={}
    for f in ('offsets_links.csv','longer/aligned.csv'):
        for r in rows('11','T11/'+f):
            w=r.get('width','4')
            p=pairs[key(w,r.get('first',r.get('start1')),r.get('second',r.get('start2')))]
            assert p['map']==r['main_costs'].replace(' ','')
            assert p['id'] not in links
            links[p['id']]=dict(width=int(w),source='T11/'+f,aligned=r)
    assert len(links)==len(pairs)==1279
    sheets={}
    for n in ['inventory/sheets','across/links','across/direct_cases','across/extended_tests','across/without_M','across/permutations','map/leaf_pairs','map/pair_ranks','streak/links','streak/omit','streak/conditional']:
        filt=[r for r in rows('T6',n+'.csv') if r.get('mask','all')=='all' and (n!='inventory/sheets' or r['scope']=='AB')]
        sheets[n+'.csv']=filt
    assert len(sheets['inventory/sheets.csv'])==len(sheets['across/links.csv'])==50
    return dict(identical_inputs=ties,links=links,tables=sheets)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    print(json.dumps(tables(lambda p:(Path(sys.argv[1])/p).read_bytes()),ensure_ascii=False,indent=2))
