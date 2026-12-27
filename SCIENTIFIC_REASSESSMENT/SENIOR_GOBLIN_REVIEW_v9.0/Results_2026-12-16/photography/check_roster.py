"""Read only. Pass execution ZIP, Step 4a JSONL, Step 4b CSV and corpus pack, in order."""
import csv, hashlib, io, json, re, sys, zipfile
from pathlib import Path
from statistics import mean

archive, lines, types, pack = map(Path, sys.argv[1:])
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
assert digest(archive) == '561da6b3a0401734f5e708fe6039218c075f821b52e5ae85245a408b68be379e'
z = zipfile.ZipFile(archive)
def read(part):
    name, = [name for name in z.namelist() if part in name]
    return z.read(name).decode('utf-8-sig')
def table(part):
    return list(csv.DictReader(io.StringIO(read(part))))
source = json.loads(read('core_feasibility_closeout'))['source_integrity']
for path, key in zip([lines,types,pack],['step4a','step4b','transliteration_pack']):
    assert digest(path) == source[key+'_sha256']
manifest = json.loads(read('frozen_hashes'))
for name, h in manifest.items():
    assert hashlib.sha256(z.read(next(n for n in z.namelist() if n.endswith(name)))).hexdigest() == h
valid = {r['token'] for r in csv.DictReader(types.open(encoding='utf-8-sig')) if r['three_layer_valid']=='True'}
raw = pack.read_text(encoding='utf-8-sig').split('===== END SOURCE:')[0].splitlines()
stars = {n[1:n.index('>')] for l,n in zip(raw,raw[1:]) if re.match(r'^# (Dark|Light)(ish)? star',l) and n.startswith('<f')}
rows = {r['locus_id']:r for r in map(json.loads,lines.open(encoding='utf-8-sig')) if r['quire_code']=='T' and r['page_id'] not in ('f103r','f104v','f112r','f115v','f116r')}
def pairs(marked, diagnostic):
    def eligible(r):
        return r['locus_type'] in ('P0','P1') and r['token_count']>=5 and r['first_token'] in valid
    result=set()
    for k,r in rows.items():
        if not eligible(r) or (k in marked,r['paragraph_start'])!=(not diagnostic,diagnostic):
            continue
        for j,s in rows.items():
            if s['page_id']==r['page_id'] and s['token_count']==r['token_count'] and eligible(s) and j not in marked and not s['paragraph_start']:
                result.add((k,j))
    return result
def locus_pairs(file):
    return [(r['target_locus'],r['control_locus']) for r in table(file)]
for diagnostic, name in [(False,'primary'),(True,'diagnostic')]:
    frozen=locus_pairs(name+'_mapping_v0.1_FROZEN')
    scored=locus_pairs(name+'_mapping_scores')
    expected=pairs(stars,diagnostic)
    assert len(frozen)==len(scored)==len(expected) and set(frozen)==set(scored)==expected
    print(name,len(set(k for k,j in frozen)),len(frozen))
    for q in ['f104r.1,@P0','f104r.2,+P0','f106r.36,+P0','f106r.37,+P0']:
        print(q,'controls for target', [j for k,j in frozen if k==q], 'used as control',sum(j==q for k,j in frozen))
    for a,b in [('f104r.2,+P0','f104r.1,@P0'),('f106r.36,+P0','f106r.37,+P0'),(None,'f106r.7,+P0')]:
        alt=pairs((stars-{a})|{b},diagnostic)
        print('hypothetical',a,b, 'targets and pairs',len({k for k,j in alt}),len(alt),'added pairs',sorted(alt-expected))
    joint=pairs((stars-{'f104r.2,+P0','f106r.36,+P0'})|{'f104r.1,@P0','f106r.37,+P0'},diagnostic)
    print('hypothetical both shifts',len({k for k,j in joint}),len(joint))
    target_scores=table(name+'_target_scores')
    written=table(name+'_mapping_scores')
    assert all(abs(float(r['matched_start_superiority'])-mean(float(c['comparison_superiority']) for c in written if c['target_row_id']==r['target_row_id']))<1e-12 for r in target_scores)
    sheets={s:mean(float(r['matched_start_superiority']) for r in target_scores if r['physical_bifolio']==s) for s in sorted({r['physical_bifolio'] for r in target_scores})}
    print('omitting one sheet at a time', {sheet:mean(v for k,v in sheets.items() if k!=sheet) for sheet in sheets})
    print('written means',sheets,'all',mean(sheets.values()),'omit T-2',mean(v for k,v in sheets.items() if k!='T-2'))
