"""Run python -B after.py PACK from this directory. Python 3.10+, standard library."""
import re, sys, csv, hashlib
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations

raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
sources = raw.decode().split('===== BEGIN SOURCE: ')[1:6]
meta = {l[1:l.index('>')]: dict(re.findall(r'\$(\w)=(\w)',l))
        for l in sources[0].splitlines() if l.startswith('<f') and '$Q=' in l}
def sheet(p):
    return meta[p]['Q'] + meta[p]['B']

def save(name, header, rows):
    with open(name+'.csv','w',newline='',encoding='utf8') as f:
        w = csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)

def lcs(a,b):
    """One longest shared subsequence, repeated groups allowed. Prefer skipping
    from a when the two skips are tied and end groups do not match."""
    old = [()]*(len(b)+1)
    for x in a:
        cur = [()]
        for j,y in enumerate(b):
            cur.append(old[j]+(x,) if x==y else max(old[j+1],cur[j],key=len))
        old = cur
    return old[-1]

def page_rows(b):
    lines = defaultdict(dict)
    for p,n,t in re.findall(r'^<(f[^,\n]+)\.(\d+),.P0>[ \t]+(.+)',b,re.M):
        assert int(n) not in lines[p]
        lines[p][int(n)] = t
    return lines

def fields(t):
    return re.split(r'\.|<->',t.replace('<%>','').replace('<$>',''))

def clean(g):
    return g.isascii() and g.isalnum()

def positions(d,lo=0,hi=10000):
    out=[]
    for n in sorted(d):
        if lo<=n<=hi:
            out.extend((n,j,g) for j,g in enumerate(fields(d[n]),1))
    return out

def where(p,n,j):
    return f'{p}.{n}#{j}'

# Count rare anchors that begin a matched subsequence of length at least 3.
# Require three distinct types to avoid a triple of one recurring token.
def starts3(a,b,shared):
    s = set()
    for i,g in enumerate(a):
        if g in s or g not in shared: continue
        k = b.index(g)
        suffix = b[k+1:]
        for j,h in enumerate(a[i+1:],i+1):
            if h==g or h not in suffix: continue
            if set(a[j+1:]).intersection(suffix[suffix.index(h)+1:]) - {g,h}:
                s.add(g)
                break
    return s

def trace(p,positions_,seq):
    i=-1
    indices=[]
    for x in seq:
        i=next(j for j in range(i+1,len(positions_)) if positions_[j][2]==x)
        indices.append(i)
    return [' '.join(where(p,*positions_[i][:2]) for i in indices),
            ' '.join(str(j-i-1) for i,j in zip(indices,indices[1:]))]

pair = ('f18v','f21v')
details=[]; summary=[]; anchors=[]; locations=[]; traces=[]; eligible=[]
for b in sources:
    v=b.split()[0]
    rows=page_rows(b)
    P={p:positions(d) for p,d in rows.items()}
    freq=Counter(g for d in P.values() for _,_,g in d if clean(g))
    q3=[p for p in P if meta[p]['Q']=='C']
    herbal=[p for p in P if meta[p].get('I')=='H' and meta[p].get('L')=='A']
    triple=('9h1o','ok19','s') if v.startswith('GC') else ('ykcho','otchy','s')
    for g in (*triple,'ohoe' if v.startswith('GC') else 'okol'):
        holders=[p for p in P if any(z==g for n,j,z in P[p])]
        local=[p for p in holders if p in q3]
        anchors.append([v,g,freq[g],len(holders),len(q3),len(local),' '.join(local)])
    for p in P:
        for n,j,g in P[p]:
            if g==triple[0] or (v.startswith('ZL') and (p,n,j) in [('f27v',7,2),('f51r',6,3),('f56r',6,1)]):
                locations.append([v,where(p,n,j),sheet(p),int(g==triple[0]),rows[p][n]])
    for p in pair:
        pr=positions(rows[p],3,8)
        traces.append([v,p,*trace(p,pr,triple), ' '.join(g for n,j,g in pr if clean(g))])
    for scope,pages,hi in [('Q3',q3,8),('Q3_full',q3,10000),('Herbal_A',herbal,8)]:
        selected=[p for p in pages if all(n in rows[p] for n in range(1,9))]
        eligible.append([v,scope,' '.join(selected),' '.join(p for p in pages if p not in selected)])
        for policy in ['strict','multi']:
            seq={p:[g for n,j,g in positions(rows[p],3,hi)
                    if clean(g) and (policy=='strict' or len(g)>1)] for p in selected}
            results=[]
            for u,w in combinations(selected,2):
                if sheet(u)==sheet(w):continue
                shared=set(seq[u]).intersection(seq[w])
                a=[g for g in seq[u] if g in shared]
                d=[g for g in seq[w] if g in shared]
                path=lcs(a,d)
                init=starts3(a,d,shared)
                count=min((freq[g] for g in shared),default=None)
                first=min((freq[g] for g in init),default=None)
                shortest=' '.join(sorted(g for g in init if freq[g]==first))
                results.append((u,w,len(seq[u]),len(seq[w]),len(shared),len(path),
                                count,first,shortest,' '.join(a),' '.join(d),' '.join(path)))
            focal=next(r for r in results if r[:2]==pair)
            limit=freq[triple[0]]
            rare=[r for r in results if r[6] and r[6]<=limit]
            rare3=[r for r in rare if r[7] and r[7]<=limit]
            longer=[r for r in results if r[5]>focal[5]]
            ties=[r for r in results if r[5]==focal[5]]
            summary.append([v,scope,policy,len(selected),len(results),focal[5],len(longer),len(ties),
                            sum(r[7]!=None for r in results),limit,len(rare),len(rare3),
                            ' '.join(f'{r[0]}/{r[1]}' for r in rare3)])
            for r in results:
                if (v.startswith('ZL') and scope=='Q3' and policy=='strict') or r[:2]==pair or (
                        r[7] and r[7]<=limit and policy=='strict' ):
                    details.append([v,scope,policy,*r])

save('summary','source scope policy pages cross_sheet_pairs focal_LCS longer tied have_three_distinct rarity_limit rare_shared rare_start_three rare_start_pairs',summary)
save('pairs','source scope policy page_A page_B groups_A groups_B shared_types LCS min_global_count min_global_start3_count rarest_starts3 overlap_A overlap_B one_LCS',details)
save('anchors','source group P0_occurrences P0_pages Q3_pages Q3_with_group pages',anchors)
save('locations','source location sheet exact line',locations)
save('traces','source page matched_fields intervening_field_counts clean_groups_rows_3_to_8',traces)
save('eligible','source scope included excluded',eligible)

# The tshol rival prompted a same-leaf check. Simple page IDs only.
same=[]; counts=[]; tsh=[]; other=[]
for b in sources:
    v=b.split()[0]; rows=page_rows(b)
    marker='k2oe' if v.startswith('GC') else 'tshol'
    N=Counter(); H=Counter()
    for p,d in rows.items():
        para=0
        for n,t in sorted(d.items()):
            para+=t.startswith('<%>')
            if marker in fields(t) or (p=='f20v' and n==5) or (p=='f23v' and n==7):
                tsh.append([v,p+'.'+str(n),sheet(p),para if t.startswith('<%>') else '',t])
            q=p[:-1]+'v'
            if not re.fullmatch('f[0-9]+r',p) or n not in rows.get(q,{}): continue
            s=rows[q][n]
            x,y=fields(t)[0],fields(s)[0]
            if not (clean(x) and clean(y)): continue
            marked=t.startswith('<%>') and s.startswith('<%>')
            typ='both_marked' if marked else 'other'
            for subset in ['all', typ]+(['both_marked_after_1'] if marked and n>1 else []):
                N[subset]+=1
                H[subset]+=int(x==y)
            if x==y or marked:
                extra=sorted(g for g in set(fields(t)[1:]) & set(fields(s)[1:]) if clean(g) and g not in (x,y))
                same.append([v,p+'.'+str(n),q+'.'+str(n),x,y,typ,int(x==y),' '.join(extra),t,s])
    for subset in ['all','both_marked','both_marked_after_1']:
        counts.append([v,subset,N[subset],H[subset]])
    if v.startswith('ZL'):
        starts=defaultdict(list)
        for p,d in rows.items():
            for n,t in sorted(d.items()):
                if t.startswith('<%>') and clean(fields(t)[0]) and re.fullmatch('f[0-9]+[rv]',p):
                    starts[n].append((p,fields(t)[0]))
        for n,items in sorted(starts.items()):
            if n<=1:continue
            rv=[(x,y) for x in items for y in items if x[0].endswith('r') and y[0].endswith('v') and x[0][:-1]!=y[0][:-1]]
            other.append([n,len(rv),sum(a==b for (_,a),(_,b) in rv),' '.join(f'{p}/{q}={a}' for (p,a),(q,b) in rv if a==b)])
save('recto_verso','source scope opportunities same',counts)
save('matched_rows','source recto verso first_R first_V marks equal other_shared raw_R raw_V',same)
save('tshol','source locus sheet marked_start_number raw',tsh)
save('other_leaves','row recto_verso_pairs_on_different_leaves matches hits',other)
