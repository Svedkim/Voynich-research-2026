"""Static documentary audit for the A3 source lock. No native-image loader or text search.
Arguments: pinned v1.4 preflight folder, v1.4 source tree, FMS1E ZIP, Step 4A JSONL.
The known schema audit applies only to these exact source editions. New sources require
verification of their field semantics. A nonnegative schema flag is never a release.
"""
import csv,hashlib,importlib.util,io,json,sys,zipfile
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def check(p,expected):
    b=p.read_bytes()
    if sha(b)!=expected: raise ValueError('Source revision differs: '+p.name)
    return b
pf,repo,spine,lines=map(Path,sys.argv[1:])
manifest=check(pf/'manifest.json','79ae3524e32756e50563cf9992e9ace1eab57fe16cdf7d0bda8c0c73baca566b')
for n,v in json.loads(manifest)['files'].items():
    assert Path(n).name==n
    check(pf/n,v['sha256'])
spec=importlib.util.spec_from_file_location('preflight',pf/'preflight.py')
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
module.check_payload()
design=json.loads((pf/'sources.json').read_bytes())['design']
doc=check(repo/design['path'],design['sha256'])
# Reuse only static link checks. Do not invoke the superseded PDF alignment requirement.
signs=module.sign_checks(repo,doc)
pagebytes=(pf/'page_identity.jsonl').read_bytes()
roster=[r for r in map(json.loads,pagebytes.splitlines()) if r['candidate_sheet']]
linebytes=check(lines,'1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b')
# Field names only. No strings, token counts or outcomes enter the decision.
fields=set().union(*(json.loads(l).keys() for l in linebytes.splitlines() if l))
archive=check(spine,'e2377f3a4d781b49624d42f58f70356be69f6e632f4ac692b579c2e05ada0039')
z=zipfile.ZipFile(io.BytesIO(archive))
members={name:h for h,name in (s.split() for s in z.read('voynich_FMS1E_hashes_v1.0.sha256').decode().splitlines() if s.strip())}
headers=set()
for name in z.namelist():
    if name.endswith('.csv'):
        headers.update(next(csv.reader([z.open(name).readline().decode('utf-8-sig')])))
def rows(table):
    name='voynich_full_manuscript_'+table+'_v1.0.csv'
    data=z.read(name)
    assert sha(data)==members[name]
    return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'))))
units=rows('text_units')
index={x['text_unit_id']:x for x in units}
assert len(index)==len(units)
facts=rows('source_assertions')
subjects=sorted({r['subject_type'] for r in facts})
predicates={r['field_name'] for r in facts}
# Test the semantic gap identified in the source review, including alternate names.
# Step 4A ordinals use a page, and FMS text units are page sides, suffixes or systems.
# No column assignment, one-column attestation or column reading order is documented.
assert 'line_index_on_page' in fields
assert not any('column' in k.lower() for k in headers|predicates|fields)
assert set(subjects)=={'page_side','image_component','system'}
assert {x['text_unit_kind'] for x in units}=={'page_side_unit','logical_subunit','system_register'}
assert all(r['panel_id'] in index for r in roster)
def coverage(group):
    return dict(sheets=len(set(x['bifolio'] for x in group)),
                logical_ids=len(group),matched_text_units=sum(x['panel_id'] in index for x in group),
                physical_pdf_units=len(set(x['physical_id'] for x in group)),
                native_columns_kept=None,native_columns_dropped=None)
# A1 §4 and §6 stage 1. Absence across the documentary frame cannot be converted to losses.
out=dict(stage='full source lock before native processing',decision='STOP_ROW_FRAME_UNVERIFIED',
    link_specification=signs,source_sha256=dict(fms1e=sha(archive),step4a=sha(linebytes),page_inventory=sha(pagebytes),
    preflight_manifest=sha(manifest)),scope='fixed evidence editions only',
    frame_gap='No documented column membership or single-column relation for ordered transcription lines in the source frame.',
    fms_assertions=len(facts),subject_types=subjects,step4a_fields=sorted(fields),
    overall=coverage(roster),currier_b_evaluation={k:coverage([r for r in roster if r['bifolio']==k])
                                                for k in ['E-1','E-2','M-2','M-4']},
    native_scans_opened=0,turn_support_evaluated=False,screen=False,measurement=False)
print(json.dumps(out,sort_keys=True,separators=(',',':')))
