"""Custody only. No scan decoding or content classification."""
import csv,hashlib,io,json,zipfile,collections,os,re
from pathlib import Path
def h(x):return hashlib.sha256(x).hexdigest()
def put(name,data):
    Path(name).write_text(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n')
def prepare():
    key=Path('key').read_bytes()
    assert len(key)==32
    z=zipfile.ZipFile('fms1.zip')
    def table(k):
        return list(csv.DictReader(io.TextIOWrapper(z.open('voynich_full_manuscript_'+k+'_v1.0.csv'))))
    meta={x['text_unit_id']:x for x in table('text_units')}
    components={x['component_id']:x for x in table('image_components')}
    manifest={x['yale_numeric_id']:x for x in json.load(open('manifest'))['entries']}
    index={x['yale_numeric_id']:x for x in csv.DictReader(open('yale'),delimiter='\t')}
    split=Path('design.md').read_text().split('~~~csv\n'.replace('~~~',chr(96)*3))[1].split(chr(96)*3)[0]
    assert h(split.encode())=='569715ec732691ca8bfe6645409ec08e5e1ca15fbfba18ecaedb9d43ab5d8d76'
    strata={s:t for t in csv.DictReader(io.StringIO(split)) for s in t['bifolios'].split()}
    rows=collections.defaultdict(list)
    for r in map(json.loads,open('lines')):
        rows[r['page_id']].append([r['line_index_on_page'],r['locus_id']])
    out=[]
    for s in map(json.loads,open('page_identity.jsonl')):
        if not s['candidate_sheet']:continue
        code=s['bifolio']; st=strata[code]; ident=s['panel_id']; f=meta[ident]
        assert f['physical_bifolio_id']==code
        assert f['lfd_hand_display']==st['hand'] and f['currier_language']==st['currier']
        assert f['quire_code']!='T' and ident not in ['f75v','f84r','f108r','f108v']
        assert len(rows[ident])==int(f['ordinary_line_count_step4a'])
        assert len(set(x[0] for x in rows[ident]))==len(rows[ident])
        obj=dict(sheet=code,phase=st['arm'],page=ident,side=s['physical_id'])
        out.append(obj)
        cs=[components[x['component']] for x in s['parent_candidates']]
        if f['logical_suffix'] or re.search('[rv]\\d+$',ident):
            obj['omit']='suffix';continue
        if f['illustration_code']!={'herbal':'H','biological':'B','pharmaceutical':'P'}[st['section']]:
            obj['omit']='outside_cell';continue
        if len(cs)!=1 or 'partial' in cs[0]['view_completeness']:
            obj['omit']='partial';continue
        if cs[0]['object_class']!='single_folio_view':
            obj['omit']='shared';continue
        c=cs[0]; y=c['yale_image_id']; a=manifest[y]; b=index[y]
        assert c['view_completeness']=='complete_single_page_view' and c['canonical_page_id_or_null']==ident
        assert c['image_sha256']==a['extracted_sha256']==b['extracted_sha256']==s['parent_candidates'][0]['expected_tiff_sha256']
        assert a['filename']==b['filename']==c['image_filename']==a['zip_member_name']
        assert a['archive_filename']==b['archive_filename']==re.sub(r"[(][123][)]\.zip$", ".zip",c["archive_filename"])
        assert a['archive_sha256']==c['archive_sha256'] and a['bytes']==int(b['bytes'])
        raw=ident.encode(); uid=h(key+len(raw).to_bytes(4,'big')+raw)
        obj.update(uid=uid,sha=a['extracted_sha256'],bytes=a['bytes'],name=a['filename'],lines=sorted(rows[ident]))
    assert len({x['sheet'] for x in out})==35
    live=[x for x in out if 'uid' in x]
    assert len(set(x['sha'] for x in live))==len(live)
    put('private.json',sorted(out,key=lambda x:x.get('uid',x['page'])))
    put('sources.json',sorted([dict(name=x['name'],sha=x['sha'],size=x['bytes'],phase=x['phase']) for x in live],key=lambda x:x['phase']))
    print(len(live),sum(x['bytes'] for x in live),collections.Counter(x.get('omit','admit') for x in out))
if __name__=='__main__':prepare()
