"""Python 3.10+. Run python Levels.py [path/to/project_sources]. Standard library only."""
from collections import Counter, defaultdict
from pathlib import Path
import csv, hashlib, json, re, sys

OUT = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]) if len(sys.argv)>1 else OUT.parent.parent/'project_sources'
def source(prefix, digest):
    path, = ROOT.glob(prefix+'-*')
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    return path.read_text(encoding='utf-8-sig').splitlines()

lines = list(map(json.loads,source('01','1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b')))
types = list(csv.DictReader(source('02','d36b27bfe4536775a4550c5db71899573ee484148c28cf943c5ba3a1ebddee9a')))
pack = source('04','8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52')
raw = pack[:next(i for i,x in enumerate(pack) if x.startswith('===== END SOURCE:'))]
stars = {n[1:n.index('>')] for s,n in zip(raw,raw[1:]) if re.match(r'^# (Dark|Light)(ish)? star',s) and n.startswith('<f')}
q20 = [r for r in lines if r['quire_code']=='T']
assert len(stars)==322 and stars.issubset({r['locus_id'] for r in q20})
assert all(r['currier_language']=='B' for r in q20)
assert Counter(w for r in lines for w in r['tokens'])==Counter({r['token']:int(r['count']) for r in types})
parts={r['token']:tuple((k,r[k]) for k in ('prefix','midfix','suffix','unifix') if r[k]) for r in types if r['soft_hard_valid']=='True'}
assert all(''.join(t for k,t in ss)==w for w,ss in parts.items())

def write(name,data):
    with (OUT/name).open('w',encoding='utf8',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n')
        out.writeheader()
        out.writerows(data)

def segments(rows, boundary, marked=stars):
    # Each token carries its origin even when adjacent lines are joined.
    runs=[]
    page=entry=None
    for r in rows:
        p,l=r['page_id'],r['locus_id']
        if p!=page: entry=None
        if l in marked: entry=l
        if p!=page or boundary=='line' or (boundary=='star' and l in marked) or (boundary=='paragraph' and r['paragraph_start']):
            runs.append([])
        runs[-1].extend((w,p,l,i+1,entry) for i,w in enumerate(r['tokens']))
        page=p
    return runs

def index(runs,n):
    occ=defaultdict(list)
    for run in runs:
        for i in range(len(run)-n+1):
            span=run[i:i+n]
            occ[tuple(x[0] for x in span)].append((span[0],span[-1],len(run)-i))
    return occ

def pct(h,n):
    return round(100*h/n,5) if n else ''

levels=[]; fixed=[]; examples=[]; components=[]; entries=[]
def ladder(s,b,runs):
    previous={}
    for n in range(1,6):
        occ=index(runs,n)
        windows=sum(map(len,occ.values()))
        rep={g for g,x in occ.items() if len(x)>1}
        hits=sum(len(occ[g]) for g in rep)
        both=sum(len(x) for g,x in occ.items() if g[:-1] in previous and g[1:] in previous) if n>1 else ''
        paired_pages=sum(len(x) for x in occ.values() if len({u[1] for u,v,a in x})>1)
        bystar={g for g,x in occ.items() if len({u[4] for u,v,a in x if u[4]})>1}
        starn=sum(1 for x in occ.values() for u,v,a in x if u[4])
        starhit=sum(1 for g in bystar for u,v,a in occ[g] if u[4])
        crossline=sum(u[2]!=v[2] for x in occ.values() for u,v,a in x)
        crossstar=sum(u[4]!=v[4] for x in occ.values() for u,v,a in x)
        crosslinehits=sum(u[2]!=v[2] for g in rep for u,v,a in occ[g])
        crossstarhits=sum(u[4]!=v[4] for g in rep for u,v,a in occ[g])
        validstar=s=='Q20' and b not in ('page','paragraph')
        levels.append(dict(scope=s,limit=b,n=n,windows=windows,types=len(occ),repeated_types=len(rep),recurring_windows=hits,pct=pct(hits,windows),both_shorter_windows_recur=both,
              other_page=paired_pages,marked_windows=starn if validstar else '',other_entry=starhit if validstar else '',other_entry_types=len(bystar) if validstar else '',
              line_crossings=crossline,repeated_line_crossings=crosslinehits,star_crossings=crossstar if s=='Q20' else '',repeated_star_crossings=crossstarhits if s=='Q20' else ''))
        if n>=3 and ((s=='Q20' and b=='page') or (s=='All' and b=='line')):
            for g in sorted(rep):
                for u,v,a in occ[g]:
                    examples.append(dict(scope=s,limit=b,n=n,expression=' '.join(g),count=len(occ[g]),first_locus=u[2],start=u[3],last_locus=v[2],end=v[3],first_star=u[4] or '',last_star=v[4] or ''))
        if s=='Q20' and b=='star':
            eligible=Counter(u[4] for x in occ.values() for u,v,a in x if u[4])
            covered=Counter(u[4] for g in bystar for u,v,a in occ[g] if u[4])
            for e,w in eligible.items():
                entries.append(dict(star=e,n=n,windows=w,recur_elsewhere=covered[e],pct=pct(covered[e],w)))
        previous=rep

def anchors(s,runs):
    # Same starts for queries and possible matches at each width.
    anchors=[tuple(x[0] for x in r[i:i+4]) for r in runs for i in range(len(r)-3)]
    n=len(anchors)
    def measure(label,pred,elig=lambda w:True):
        total=sum(elig(a[0]) for a in anchors)
        hits=sum(pred(a) for a in anchors if elig(a[0]))
        fixed.append(dict(scope=s,measure=label,anchors=n,eligible=total,hits=hits,pct_eligible=pct(hits,total)))
    for k in [1,2,3]:
        def substrings(w):
            return [w[j:j+k] for j in range(len(w)-k+1)]
        source=defaultdict(set)
        for a in anchors:
            for piece in substrings(a[0]): source[piece].add(a[0])
        measure(f'all_EVA_{k}_in_other_forms',lambda a:all(len(source[p])>=2 for p in substrings(a[0])),lambda w:len(w)>=k)
    source=defaultdict(set)
    for a in anchors:
        for comp in parts.get(a[0],()): source[comp].add(a[0])
    for minimum in (1,2):
        eligible=lambda w:len(parts.get(w,()))>=minimum
        measure(f'all_parts_in_other_forms_min{minimum}',lambda a:all(len(source[p])>=2 for p in parts[a[0]]),eligible)
        singles=Counter(a[0] for a in anchors)
        measure(f'whole_form_min{minimum}',lambda a:singles[a[0]]>=2,eligible)
    for k in range(1,5):
        freq=Counter(a[:k] for a in anchors)
        measure(f'first_{k}_groups',lambda a:freq[a[:k]]>=2)
    # Conditional diagnostics among unique groups across all positions.
    counts=Counter(t[0] for run in runs for t in run)
    for label,func in [('EVA characters',tuple),('multi-part',lambda w:parts.get(w,()) if len(parts.get(w,()))>1 else ())]:
        owners=defaultdict(set)
        for w in counts:
            for p in func(w): owners[p].add(w)
        unique=[w for w,x in counts.items() if x==1]
        use=[w for w in unique if func(w)]
        hits=sum(all(len(owners[p])>=2 for p in func(w)) for w in use)
        components.append(dict(scope=s,representation=label,singleton_groups=len(unique),eligible=len(use),all_parts_elsewhere=hits,pct=pct(hits,len(use))))

for name,rows in [('All',lines),('B',[r for r in lines if r['currier_language']=='B']),('Q20',q20)]:
    runs=segments(rows,'line')
    ladder(name,'line',runs)
    anchors(name,runs)
for b in ('star','paragraph','page'):
    ladder('Q20',b,segments(q20,b))
shift=(stars-{'f104r.2,+P0','f106r.36,+P0'})|{'f104r.1,@P0','f106r.37,+P0'}
ladder('Q20','shifted_star',segments(q20,'star',shift))
write('Levels.csv',levels)
write('FixedStarts.csv',fixed)
write('Singletons.csv',components)
write('StarCoverage.csv',entries)
write('RepeatedSpans.csv',examples)

# Keep Q20 queries fixed. Let references range over Q20, outside it, or both.
# The footprint includes every position touched by a matched window exactly once.
q_runs=segments(q20,'line')
out_runs=segments([r for r in lines if r['quire_code']!='T'],'line')
comparisons=[]
for n in range(1,6):
    local=index(q_runs,n)
    outside=index(out_runs,n)
    for name,keep in [('Q20',lambda g:len(local[g])>=2),('outside_Q20',lambda g:g in outside),('either',lambda g:len(local[g])>=2 or g in outside),('both',lambda g:len(local[g])>=2 and g in outside)]:
        matches=[g for g in local if keep(g)]
        windows=sum(len(local[g]) for g in matches)
        total=sum(len(x) for x in local.values())
        positions={(u[2],p) for g in matches for u,v,a in local[g] for p in range(u[3],v[3]+1)}
        comparisons.append(dict(reference=name,n=n,query_windows=total,matching_types=len(matches),matching_windows=windows,pct=pct(windows,total),distinct_Q20_positions=len(positions),pct_of_10093=pct(len(positions),10093)))
write('SearchScope.csv',comparisons)
assert sum(1 for r in levels if r['scope']=='Q20' and r['n']==3 and (r['repeated_types'],r['recurring_windows'])==(14,29))==5
assert len([e for e in entries if e['n']==3 and e['recur_elsewhere']])==26
assert len([e for e in entries if e['n']==2 and e['recur_elsewhere']])==288
