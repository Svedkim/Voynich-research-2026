#!/usr/bin/env python3
"""Reproduce Recovery 1-02 with Python 3.10+ standard library.
python run_L06_XTR1.py BANK.zip PACK.txt --out replay
The two inputs are the original ZIP and project pack named in source_manifest.json.
Optional --step4a FILE --step4b FILE repeat the ancillary frozen source checks.
The ZIP is pinned before use. Only the original verified executor is run.
Outputs are plain UTF-8. Offsets are zero-based and end-exclusive in each
normalized continuous line. Reserved status columns are empty for reasons
when a line is scorable. Input changes fail closed rather than changing rules.
"""
from pathlib import Path
from collections import Counter
import argparse, csv, hashlib, json, re, runpy, subprocess, sys, tempfile, zipfile

BANK='VOYNICH_L06_TREASURE_CHEST_BANK_v0.1.zip'
PACK='voynich_transliteration_corpus_pack_v1.txt'
BANK_SHA='bb77166a0a69de0fef5fca4e81f37c580ecfe26a6172b5beb2b5566a1e6415a2'
SUMS=BANK[:-4]+'_SHA256SUMS.txt'
ROSTER='voynich_L06_frozen_occurrence_roster_v0.1.json'
DESIGN='voynich_L06_XTR1_cross_transcription_lock_design_v0.1.json'
PREFLIGHT='voynich_L06_XTR1_engineering_preflight_v0.1.json'
EXEC='voynich_L06_XTR1_executor_gate_v0.1.py'
E,V='EXACT_ECHO','VARIED_MEMBER'
def check(ok, context):
    if not ok: raise ValueError(context)
def sha(data): return hashlib.sha256(data).hexdigest()
def emit_csv(out,name,rows):
    with (out/name).open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
def emit_json(out,name,obj):
    (out/name).write_bytes((json.dumps(obj,indent=2,ensure_ascii=False)+'\n').encode())
def classify(forms):
    check(len(forms)>=2 and all(forms),'missing projected forms')
    return E if len(set(forms))==1 else V

def unpack(args,tmp):
    check(sha(args.bank.read_bytes())==BANK_SHA,'wrong bank ZIP')
    with zipfile.ZipFile(args.bank) as z:
        sums={p:h for h,p in (s.split(None,1) for s in z.read(SUMS).decode().splitlines())}
        check(len(sums)==12 and set(z.namelist())==set(sums)|{SUMS},'archive members')
        for p,h in sums.items():
            raw=z.read(p)
            check(sha(raw)==h,p)
            if p in (ROSTER,EXEC,PREFLIGHT,DESIGN): (tmp/p).write_bytes(raw)
    design,roster,pf=[json.loads((tmp/p).read_bytes()) for p in (DESIGN,ROSTER,PREFLIGHT)]
    fi=design['frozen_inputs']
    for item in (fi['occurrence_roster'],design['executor_gate'],
                 design['engineering_preflight']['executor_preflight_artifact']):
        check(sums[item['filename']]==item['sha256'],item['filename'])
    check(sha(args.pack.read_bytes())==fi['transliteration_pack']['sha256'],PACK)
    pack=args.pack.read_text(encoding='utf-8')
    x=runpy.run_path(str(tmp/EXEC))
    specs=fi['primary_alternate_sources']+[fi['sensitivity_only_source']]
    check([s['name'] for s in specs]==x['PRIMARY']+x['SENSITIVITY'],'source roles')
    check(pf['line_edit_gate']==x['LINE_EDIT_GATE']==.10,'edit gate')
    loci={}
    for spec in specs:
        name=spec['name']
        raw,digest,n=x['extract_source'](pack,name)
        saved=pf['source_preflight'][name]
        # Pack separators are outside the source bytes. Do not alter the executor input.
        check(sha(raw.encode()[:n])==digest==spec['embedded_sha256']==saved['embedded_sha256']
              and n==saved['embedded_bytes'],name)
        loci[name]=x['parse_loci'](raw)
    return x,roster,pf['source_preflight'],loci

def verify_zl(args,roster):
    members=set(roster['family_definition']['members'])
    check(len(members)==29 and len(roster['lines'])==76,'frozen design')
    for field in ('step4a','step4b'):
        path=getattr(args,field)
        if path: check(sha(path.read_bytes())==roster['source_bindings'][field]['sha256'],field)
    if args.step4a:
        with args.step4a.open(encoding='utf-8') as f:
            lines={r['locus_id']:r for r in map(json.loads,f)}
    if args.step4b:
        with args.step4b.open(encoding='utf-8-sig',newline='') as f:
            types={r['token']:r for r in csv.DictReader(f)}
        for member in members:
            t=types[member]
            check(t['slot_parse_count']=='1' and [int(y.split(':')[0]) for y in
                t['slot_parses'].split()]==[0,1,3,8,10],member)
    seen=set()
    cnt=Counter()
    for r in roster['lines']:
        lid,c=r['locus_id'],r['currier']
        check(lid not in seen and c in ('A','B'),lid)
        seen.add(lid)
        if args.step4a:
            check(lines[lid]['tokens']==r['line_tokens'] and lines[lid]['currier_language']==c,lid)
        frozen=r['family_occurrences']
        check(frozen==[dict(ordinal_0=i,ordinal_1=i+1,token=w) for i,w in
                        enumerate(r['line_tokens']) if w in members],lid)
        cls=classify([o['token'] for o in frozen])
        check(cls==r['l06_classification'],lid)
        cnt[c]+=1; cnt[c,'occ']+=len(frozen); cnt[c,'echo']+=int(cls==E)
    check([(cnt[c],cnt[c,'occ'],cnt[c,'echo']) for c in 'AB']==[(13,27,9),(63,136,11)],'ZL')
    return cnt['A','echo']/cnt['A']-cnt['B','echo']/cnt['B']

def run(args,tmp):
    out=args.out
    out.mkdir(parents=True,exist_ok=True)
    x,roster,pf,loci=unpack(args,tmp)
    baseline=verify_zl(args,roster)
    # Execute the unmodified archive program. It reports grades and flips,
    # omitting retained rows. Export every row below via its own functions.
    rawfile=tmp/'native.json'
    subprocess.run([sys.executable,str(tmp/EXEC),'--roster',str(tmp/ROSTER),
                    '--pack',str(args.pack),'--execute','--output',str(rawfile)],check=True)
    native=json.loads(rawfile.read_bytes())
    check(native['mode']=='EXECUTION','mode')
    lines=[]; occurrences=[]; flips={n:[] for n in loci}
    for r in roster['lines']:
        lid,c,zl=r['locus_id'],r['currier'],r['l06_classification']
        occ=r['family_occurrences']
        ords=[o['ordinal_0'] for o in occ]
        ref,spans=x['ref_and_spans'](r['line_tokens'])
        base=dict(currier=c,page_id=r['page_id'],locus_id=lid)
        row=dict(**base,n_occurrences=len(occ),ZL_class=zl,
                 ZL_forms=' | '.join(o['token'] for o in occ),ZL_normalized_line=ref)
        part=[]
        for j,o in enumerate(occ):
            a,b=spans[ords[j]]
            check(ref[a:b]==o['token'],lid)
            part.append(dict(**base,occurrence_id=len(occurrences)+j+1,family_index_1=j+1,
                ZL_token_ordinal_1=ords[j]+1,ZL_start_0=a,ZL_end_exclusive=b,
                ZL_form=ref[a:b],ZL_class=zl))
        for name,source in loci.items():
            tag=name[:-4]+'_'
            # No recovery by ordinal. Ordinals locate only the frozen ZL spans.
            check(lid in source,(name,lid,'missing locus'))
            alt=x['norm_alt'](source[lid])
            dist,cols=x['global_align'](ref,alt)
            ratio=dist/max(len(ref),len(alt),1)
            check(ratio<=x['LINE_EDIT_GATE'],(name,lid,'edit gate'))
            forms=x['project_target_spans'](alt,cols,spans,ords)
            check(len(forms)==len(ords) and all(forms),(name,lid,'unprojectable span'))
            # Reuse the very same owner assignment on position labels to report
            # offsets. These labels never enter the alignment or the decision.
            idx=x['project_target_spans'](''.join(map(chr,range(len(alt)))),cols,spans,ords)
            cls=classify(forms)
            common={'status':'SCORABLE','reason':'','class':cls,'preserved':int(cls==zl),
                    'transition':zl+' -> '+cls,'normalized_edit':ratio}
            row.update({tag+k:v for k,v in dict(**common,forms=' | '.join(forms),
                        normalized_line=alt,edit_count=dist).items()})
            for rec,word,indices in zip(part,forms,idx):
                left,right=ord(indices[0]),ord(indices[-1])+1
                check(alt[left:right]==word and right-left==len(indices),lid)
                rec.update({tag+k:v for k,v in dict(**common,form=word,start_0=left,
                            end_exclusive=right).items()})
            if cls!=zl:
                flips[name].append(dict(currier=c,locus_id=lid,inherited=zl,alternate=cls,
                                    mapped_spans=forms,normalized_line_edit=ratio))
        lines.append(row)
        occurrences.extend(part)
    check(len(occurrences)==163 and len(lines)==76,'coverage')
    trans=[]; summary=[]
    for name in loci:
        tag=name[:-4]+'_'
        role='primary' if name in x['PRIMARY'] else 'sensitivity_only'
        result=native['source_results'][name]
        check(flips[name]==result['classification_flips'],name)
        for scope in ('ALL','A','B'):
            group=[r for r in lines if scope=='ALL' or r['currier']==scope]
            counts=Counter((r['ZL_class'],r[tag+'class']) for r in group)
            n=len(group); same=counts[E,E]+counts[V,V]
            for old in (E,V):
                trans.append(dict(source=name,role=role,currier=scope,ZL_class=old,
                    alt_EXACT_ECHO=counts[old,E],alt_VARIED_MEMBER=counts[old,V],
                    unscorable=0,row_total=counts[old,E]+counts[old,V]))
            if scope=='ALL':
                check((n,same,same/n)==(result['mapped_lines'],result['agreement_lines'],
                                      result['agreement_rate']),name)
            else:
                b=result['by_currier'][scope]
                check((n,same,same/n,counts[E,E]+counts[V,E])==
                      (b['mapped'],b['agree'],b['agreement_rate'],b['echo']),name)
                p=pf[name]['by_currier'][scope]
                check(n==p['eligible_lines']==p['locus_present']==p['quality_gate_pass_lines']
                    and sum(r['n_occurrences'] for r in group)==p['projected_target_occurrences']
                    and max(r[tag+'normalized_edit'] for r in group)==p['max_normalized_line_edit'],name)
        a,b=[result['by_currier'][c] for c in 'AB']
        d=a['echo']/a['mapped']-b['echo']/b['mapped']
        check(d==result['D_echo_alt'],name)
        summary.append(dict(source=name,role=role,scored_lines=len(lines),unscorable_lines=0,
          projected_occurrences=len(occurrences),agree=result['agreement_lines'],
          agreement=result['agreement_rate'],A_agree=a['agree'],A_n=a['mapped'],
          A_agreement=a['agreement_rate'],B_agree=b['agree'],B_n=b['mapped'],
          B_agreement=b['agreement_rate'],A_echo=a['echo'],B_echo=b['echo'],
          ZL_D_echo=baseline,alternate_D_echo=d,change_D_echo=d-baseline,
          max_normalized_edit=max(r[tag+'normalized_edit'] for r in lines)))
    check(x['robustness_grade'](native['source_results'])==native['robustness_grade'],'grade')
    emit_json(out,'L06-XTR1_native.json',native)
    for filename,rows in [('occurrences',occurrences),('lines',lines),('transitions',trans),('summary',summary)]:
        emit_csv(out,'L06-XTR1_'+filename+'.csv',rows)
    print(native['robustness_grade'],len(lines),'lines,',len(occurrences),'occurrences per source')
    for row in summary: print(row['source'],row['agree'],row['alternate_D_echo'],row['change_D_echo'])

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('bank',type=Path)
    ap.add_argument('pack',type=Path)
    ap.add_argument('--step4a',type=Path)
    ap.add_argument('--step4b',type=Path)
    ap.add_argument('--out',type=Path,default=Path('replay'))
    with tempfile.TemporaryDirectory() as d: run(ap.parse_args(),Path(d))
