"""Bounded independent recalculation of C09–C10 source measurements.

This script does not call the source replay scripts and does not modify source files.
It verifies arithmetic conditional on the supplied manual marks; it does not create
independent palaeographic ground truth or a new reader experiment.
"""
from pathlib import Path
import csv, hashlib, json, math, re
from statistics import mean, median
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'source/repo/SCIENTIFIC_REASSESSMENT/OPEN_SCIENTIFIC_RECONNAISSANCE'
OUT = Path(__file__).resolve().parent
PACK = ROOT.parent/'project_sources/04-voynich_transliteration_corpus_pack_v1.txt'

def csvread(path):
    return list(csv.DictReader(path.open()))

def csvwrite(path, rows):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def clock_angle(row, name):
    return 90*int(row['strip']) + float(row[name])/16

picks = csvread(SRC/'CONTINUATION_09/zodiac/picks.csv')
reader_a = csvread(SRC/'CONTINUATION_10/Z07/readerA_Z.csv')
reader_b = csvread(SRC/'CONTINUATION_10/Z07/readerB_Z.csv')
visible = {r['strip']+'.'+r['figure']:r for r in csvread(SRC/'CONTINUATION_10/Z07/open.csv')}

def column(row, which):
    if not row[which]: return None
    return (int(row['strip'][1])-1)*1440 - {'A':110,'B':85}[row['strip'][0]] + float(row[which])

calculated=[]
for folio, panel, bottom in [('f73r','A',426),('f73v','B',418)]:
    p = [r for r in picks if r['folio']==folio]
    a = sorted([r for r in reader_a if r['strip'].startswith(panel)], key=lambda r:(r['strip'],int(r['figure'])))
    b = sorted([r for r in reader_b if r['strip'].startswith(panel)], key=lambda r:(r['strip'],int(r['figure'])))
    for i, row in enumerate(p):
        j=(i+1)%16
        eyes=(clock_angle(row,'face')+clock_angle(p[j],'face')+(360 if j==0 else 0))/2
        reader_ends=[]
        for reader in [a,b]:
            vals=[]
            for height in ['upper','lower']:
                l=column(reader[i],height+'R')
                r=column(reader[j],height+'L')
                if r is not None and j==0:r+=5760
                vals.extend([l,r])
            reader_ends.append(vals)
        missing=sum(v is None for vals in reader_ends for v in vals)
        delta=None if missing else max(abs(x-y) for x,y in zip(*reader_ends))
        key=a[i]['strip']+'.'+a[i]['figure']; nextkey=a[j]['strip']+'.'+a[j]['figure']
        r={'folio':folio,'id':row['id'],'figure':key,'next_figure':nextkey,'missing':missing,'max_diff_px':delta,
           'gate':'missing' if missing else 'disagree','separated':None,'eye':eyes}
        for name in ['p340','p360','p380','readerA','readerB','precedingR','followingL']:r[name]=None
        if delta is not None and delta<=50:
            estimates={}
            for y in [340,360,380]:
                t=(y-281)/(bottom-281)
                estimates[y]=[[(vals[k]+t*(vals[k+2]-vals[k]))/16 for k in (0,1)] for vals in reader_ends]
            if all(v[0]<v[1] for vv in estimates.values() for v in vv):
                r['gate']='primary' if delta<=25 else 'looser_only'
                for y in estimates:r['p'+str(y)]=mean(sum(estimates[y],[]))
                r['readerA'],r['readerB']=[mean(v) for v in estimates[360]]
                r['precedingR'],r['followingL']=[mean(v[k] for v in estimates[360]) for k in [0,1]]
                r['separated']=int(all(v<eyes-1.5 for v in [r['readerA'],r['readerB']]) or all(v>eyes+1.5 for v in [r['readerA'],r['readerB']]))
            else:r['gate']='closed'
        r['ink']=(clock_angle(row,'left')+clock_angle(row,'right'))/2
        r['ink_y']=int(row['ink_y'])
        l=column(visible[key],'R');rr=column(visible[nextkey],'L')
        if rr is not None and j==0:rr+=5760
        r['visible']=None if l is None or rr is None else (l+rr)/32
        r['motivating_secure_span_miss']=f'{folio}.{row["id"]}' in ['f73r.17','f73v.8','f73v.9']
        calculated.append(r)

source_pred=csvread(SRC/'CONTINUATION_10/Z07/predictions.csv')
source_results=csvread(SRC/'CONTINUATION_10/Z07/results.csv')
assert len(calculated)==len(source_pred)==32
checked=0;max_residual=0
for calc, pred, result in zip(calculated,source_pred,source_results):
    assert (calc['folio'],calc['id'])==(pred['folio'],pred['id'])==(result['folio'],result['id'])
    for col,v in pred.items():
        got=calc[col]
        if got is None: assert v=='',(col,got,v)
        elif isinstance(got,(float,int)):
            diff=abs(float(v)-got);max_residual=max(max_residual,diff);assert diff<=0.0000051,(col,got,v)
        else:assert got==v,(col,got,v)
        checked+=1
    for col in ['ink','ink_y','visible']:
        if calc[col] is None: assert not result[col]
        else: assert abs(float(result[col])-calc[col])<0.0000051

for r in calculated:
    if r['gate']=='primary':
        peers=[v for v in calculated if v['gate']=='primary' and v['folio']==r['folio'] and v is not r]
        r['common_lean']=r['eye']+mean(v['p360']-v['eye'] for v in peers)
    else:r['common_lean']=None
csvwrite(OUT/'z07_recomputed_rows.csv',calculated)

stats=[]
for subset in ['all_primary','separated_primary','in_height_band','open_trace','paired_trace','looser']:
    selected=[r for r in calculated if {
        'all_primary':r['gate']=='primary',
        'separated_primary':r['gate']=='primary' and r['separated'],
        'in_height_band':r['gate']=='primary' and 340<=r['ink_y']<=380,
        'open_trace':r['visible'] is not None,
        'paired_trace':r['visible'] is not None and r['gate']=='primary',
        'looser':r['p360'] is not None}[subset]]
    for folio in ['both','f73r','f73v']:
        rows=[r for r in selected if folio=='both' or r['folio']==folio]
        for ref in ['eye','p360','common_lean','visible']:
            if not rows or any(r[ref] is None for r in rows):continue
            errs=[r['ink']-r[ref] for r in rows]
            loo=None if folio=='both' or len(errs)<2 else mean(abs(x-median(errs[:i]+errs[i+1:])) for i,x in enumerate(errs))
            stats.append(dict(subset=subset,folio=folio,reference=ref,n=len(rows),signed=mean(errs),mae=mean(abs(e) for e in errs),loo_median_corrected_mae=loo))
csvwrite(OUT/'z07_recomputed_metrics.csv',stats)

# Original C09 reversal arithmetic at the published centre. No fit to .6 itself.
aries=[r for r in picks if r['folio']=='f70v1']
target=next(r for r in aries if r['id']=='6')
others=[r for r in aries if r is not target]
left=clock_angle(target,'left'); right=clock_angle(target,'right')
star_pred=clock_angle(target,'star')+median(clock_angle(r,'left')-clock_angle(r,'star') for r in others)
face_pred=clock_angle(target,'face')+median(clock_angle(r,'left')-clock_angle(r,'face') for r in others)
idx=aries.index(target)
gap=(clock_angle(target,'face')+clock_angle(aries[idx+1],'face'))/2
reversal=dict(folio='f70v1.6',star=clock_angle(target,'star'),face=clock_angle(target,'face'),left=left,right=right,
              star_constant_offset_prediction=star_pred,star_error=left-star_pred,face_constant_offset_prediction=face_pred,
              face_error=left-face_pred,centering_with_known_span_prediction=gap-(right-left)/2,centering_error=left-(gap-(right-left)/2))

# Independent source-pack extraction of complete P0 ...or/ar to aiin.
pack=PACK.read_bytes()
assert hashlib.sha256(pack).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
panels=set('f70v2 f70v1 f71r f71v f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 f73r f73v'.split())
allpairs=[];conditional=[]
for part in pack.decode().split('===== BEGIN SOURCE: ')[1:6]:
    reading=part.split()[0].split('.')[0];gc=reading.startswith('GC');tail='am' if gc else 'aiin'; endings=('oy','ay') if gc else ('or','ar')
    selected=[]
    for line in part.splitlines():
        match=re.match(r'^<(f[^,\n>]+),.P0>[ \t]+(.+)',line)
        if not match:continue
        locus,raw=match.groups()
        if locus.split('.')[0] in panels or locus.startswith('f107'):continue
        raw=re.sub(r'<!\d\d:\d\d[^>]*>|<%>|<\$>','',raw)
        raw=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',raw)
        raw=re.sub(r'@\d+;|<[^>]+>','?',raw)
        raw=raw.strip().replace('{','').replace('}','')
        raw=re.sub('[^a-zA-Z0-9.,]','?',raw)
        words=raw.replace(',','').split('.')
        for a,b in zip(words,words[1:]):
            if not a.isalnum() or not b.isalnum() or not b.startswith('a') or not a.endswith(endings):continue
            selected.append(dict(reading=reading,locus=locus,prior=a[-2],a=a,b=b,hit=int(b==tail)))
    eligible_rows=defaultdict(set)
    for r in selected:eligible_rows[r['locus']].add(r['prior'])
    matched=[r for r in selected if len(eligible_rows[r['locus']])==2]
    for subset,rows in [('pooled',selected),('within_row',matched)]:
        ns=Counter(r['prior'] for r in rows);hits=Counter(r['prior'] for r in rows if r['hit'])
        conditional.append(dict(reading=reading,subset=subset,o_hits=hits['o'],o_n=ns['o'],a_hits=hits['a'],a_n=ns['a'],row_count=len(set(r['locus'] for r in rows))))
    allpairs.extend(selected)
csvwrite(OUT/'c09_or_ar_complete_pairs.csv',allpairs)
csvwrite(OUT/'c09_or_ar_summary.csv',conditional)

summary=dict(source_prediction_fields_checked=checked,max_rounding_residual=max_residual,
             gates=Counter(r['gate'] for r in calculated),
             all_primary_improve=sum(abs(r['ink']-r['p360'])<abs(r['ink']-r['eye']) for r in calculated if r['gate']=='primary'),
             primary_count=sum(r['gate']=='primary' for r in calculated),
             motivating_exclusions=[{k:r[k] for k in ['folio','id','gate','missing','max_diff_px']} for r in calculated if r['motivating_secure_span_miss']],
             reversal=reversal,
             paired_proxy_bias=mean(r['p360']-r['visible'] for r in calculated if r['gate']=='primary' and r['visible'] is not None),
             paired_proxy_bias_positive=sum(r['p360']>r['visible'] for r in calculated if r['gate']=='primary' and r['visible'] is not None))
(OUT/'verification_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
print(json.dumps(conditional,indent=2))
