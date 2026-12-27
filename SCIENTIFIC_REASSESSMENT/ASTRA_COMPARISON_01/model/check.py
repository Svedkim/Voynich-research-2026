"""Recount 501-503 and sum two conditional null distributions. Standard Python 3.10+."""
from collections import Counter, defaultdict
import csv, hashlib, math, re, sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
expected = {'ZL3b':'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc',
            'IT2a':'7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5'}
def source(pack, version):
    raw = pack.split(f'===== BEGIN SOURCE: {version}-n.txt ====='.encode())[1]
    head, content = raw.split(b'\n\n',1)
    content = content[:int(head.split(b'BYTES: ')[1])]
    assert hashlib.sha256(content).hexdigest() == expected[version]
    return content.decode().splitlines()

def parse(lines, mode):
    for row in lines:
        if re.match(r'^<f\w+>', row):
            keys = dict(re.findall(r'\$(.)=(\w)', row))
            group = keys.get('L')
            hand = keys.get('H', '?')
            sheet = keys.get('Q','?') + keys.get('B','?')
        if not (match := re.match(r'^<(f\w+\.\d+),.P.>\s*(.*)', row)):
            continue
        addr, raw = match.groups()
        if change := re.search(r'<@H=(\d)>',raw):
            hand = change[1]
        if group not in ('A','B'):
            continue
        line = re.sub('<[^>]*>', '', raw.replace('<->', '.?.'))
        if mode=='join':
            line=line.replace(',','')
        if mode=='break':
            line=line.replace(',','.?.')
        tokens = tuple(s if re.fullmatch('[a-z]+',s) else '?' for s in re.split(r'[.,]',line) if s)
        yield group, sheet, hand, addr, tokens

def middle_ok(s):
    return int(s in ('qokain','qokaiin','okain','okaiin'))

def hyper(n,k,m):
    """Distribution of successes among m draws with k successes out of n."""
    denom=math.comb(n,m)
    return {i:math.comb(k,i)*math.comb(n-k,m-i)/denom for i in range(max(0,m+k-n),min(k,m)+1)}

def merge(p,q,cap=None):
    out = Counter()
    for i,x in p.items():
        for j,y in q.items():
            k=i+j if cap is None else min(i+j,cap)
            out[k] += x*y
    return out

def scan(rows, fix_sheet):
    # Strata within each final form. Test the minimum two-sided Fisher value over endings.
    data = defaultdict(lambda:defaultdict(Counter))
    for (a,b,c),sheet,h,addr,start in rows:
        if a in ('shey','chey') and h in ('2','3'):
            data[c][(h,sheet if fix_sheet else '*')][a,middle_ok(b)] += 1
    probs = {}
    for c,bins in data.items():
        obs = Counter()
        dist = {0:1}
        movable=0
        for counts in bins.values():
            obs.update(counts)
            m=counts['shey',0]+counts['shey',1]
            v=hyper(counts.total(),counts['shey',1]+counts['chey',1],m)
            if len(v)>1:
                movable+=counts.total()
            dist=merge(dist,v)
        n=obs.total()
        l=obs['shey',0]+obs['shey',1]
        if not 0<l<n:
            continue
        pmf=hyper(n,obs['shey',1]+obs['chey',1],l)
        fisher={x:sum(y for y in pmf.values() if y<=u+1e-14) for x,u in pmf.items()}
        probs[c]=fisher[obs['shey',1]],dist,fisher,movable
    threshold = probs['chedy'][0]
    tails = {k:sum(p for x,p in d.items() if f[x]<=threshold+1e-14) for k,(_,d,f,_) in probs.items()}
    return [len(probs),min(probs,key=lambda c:probs[c][0]),probs['chedy'][-1],round(threshold,9),
            round(tails['chedy'],9), round(1-math.prod(1-v for v in tails.values()),9)]

def expected_frequent(rows):
    # Under shuffling right tokens by (page,middle), each triple's count on a page
    # is hypergeometric. Convolve across pages and sum marginal P(count >= 3).
    bins = defaultdict(list)
    lc,rc = Counter(),Counter()
    for (a,b,c),sheet,h,addr,start in rows:
        bins[addr.split('.')[0],b].append((a,c))
        lc[a,b]+=1
        rc[b,c]+=1
    marginals = {}
    for (_,b),pairs in bins.items():
        left,right=map(Counter,zip(*pairs))
        for a,m in left.items():
            if lc[a,b]<3:
                continue
            for c,k in right.items():
                if rc[b,c]>=3:
                    current=marginals.get((a,b,c),{0:1})
                    marginals[a,b,c]=merge(current,hyper(len(pairs),k,m),cap=3)
    return round(math.fsum(d.get(3,0) for d in marginals.values()),7)

def write(name,header,rows):
    with (OUT/(name+'.tsv')).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

def check500(raw,v):
    """Read both ASTRA 500 selection rules for observed baselines only."""
    bypage = defaultdict(list)
    for g,sheet,h,addr,t in parse(raw,'split'):
        if sheet!='G2' and any(w!='?' for w in t):
            bypage[g,addr.split('.')[0]].append(t)
    methods=[('500v1',bypage)]
    if v=='ZL3b':
        pages = defaultdict(list)
        for row in raw:
            if re.match(r'^<f\w+>\s+<!',row):
                m=re.search(r'\$L=(\w)',row)
                g=m[1] if m else '?'
            if g not in ('A','B') or not (m:=re.match(r'^<(f\w+)\.\d+\w*,.P[^>]*>\s*(.*)',row)):
                continue
            txt=re.sub(r'<![^>]*>','',m[2])
            txt=re.sub(r'<[^>]*>',' ',txt)
            txt=re.sub(r'\[([^:\]]*):[^\]]*\]',r'\1',txt)
            txt=re.sub(r'@\d+;?', '?',txt.translate(str.maketrans('','','{}')))
            tokens=[]
            for x in re.split(r'[.,\s]+',txt):
                x=x.replace('!','').replace('%','')
                if x:
                    tokens.append(x if re.fullmatch('[a-z]+',x) else '?')
            if tokens:
                pages[g,m[1]].append(tokens)
        methods.append(('500v6',pages))
    for name,pages in methods:
        for g in 'AB':
            eligible = [ls for (group,_),ls in pages.items() if group==g and len(ls)>=2]
            counts=Counter()
            for lines in eligible:
                for line in lines:
                    for a,b in zip(line,line[1:]):
                        if a[-1] in 'nl' and re.fullmatch(r'(o|qo)?[ktl][a-z]+',b):
                            counts[a[-1],b.startswith(('o','qo'))]+=1
            n,l = [(counts[x,True],counts[x,True]+counts[x,False]) for x in 'nl']
            yield [v,name,g,len(eligible),sum(map(len,eligible)),*n,*l,round(100*(n[0]/n[1]-l[0]/l[1]),6)]

def check(path):
    pack=Path(path).read_bytes()
    prefix, totals, byframe, tests, contexts = [],[],[],[],[]
    index={}
    old=[]
    lines={}
    for v in expected:
        raw=source(pack,v)
        old.extend(check500(raw,v))
        for mode in ('split','join','break'):
            groups = defaultdict(list)
            pref=defaultdict(Counter)
            lines[v,mode]={}
            for g,sheet,h,addr,t in parse(raw,mode):
                lines[v,mode][addr]=t
                for a,b in zip(t,t[1:]):
                    m = re.fullmatch('(qo|o)?[ktl][a-z]+',b)
                    if a[-1] in 'nl' and m:
                        pref[g,a[-1]][m[1] or '-']+=1
                for i,pattern in enumerate(zip(t,t[1:],t[2:]),1):
                    if '?' not in pattern:
                        groups[g].append((pattern,sheet,h,addr,i))
            for g in ('A','B'):
                n,l=pref[g,'n'],pref[g,'l']
                def delta(keys):
                    return round(100*sum(n[k]/n.total()-l[k]/l.total() for k in keys),5)
                prefix.append([v,mode,g,*[c[k] for c in (n,l) for k in ('-','o','qo')],delta(['o']),delta(['qo']),delta(['o','qo'])])
            groups['all']=groups['A']+groups['B']
            shared=set(row[0] for row in groups['A']) & set(row[0] for row in groups['B'])
            for h in '23':
                groups['B'+h]=[r for r in groups['B'] if r[2]==h]
            for g,rows in groups.items():
                counter=Counter(row[0] for row in rows)
                totals.append([v,mode,g,len(rows),sum(c for c in counter.values() if c>=2),
                        sum(counter[a] for a in shared),sum(c>=3 for c in counter.values()),
                        expected_frequent(rows) if g in ('A','B') else ''])
            rows=groups['B']
            index[v,mode]=rows
            for op in ('shey','chey'):
                sel=[r for r in rows if r[0][0]==op and r[0][2]=='chedy' and r[2] in ('2','3')]
                byframe.append([v,mode,op,len(sel),sum(middle_ok(r[0][1]) for r in sel),
                    ' | '.join(f'{r[3]}:{r[4]} {r[0][1]}' for r in sel)])
            for fix in (False,True):
                tests.append([v,mode,'hand+sheet' if fix else 'hand',*scan(rows,fix)])
    frequent=Counter(r[0] for r in index['ZL3b','split'])
    for pattern,sheet,h,addr,i in sorted(index['ZL3b','split']):
        if frequent[pattern]<3:
            continue
        zl=lines['ZL3b','split'][addr]
        it=lines['IT2a','split'].get(addr,())
        def where(t):
            return ','.join(str(z) for z,p in enumerate(zip(t,t[1:],t[2:]),1) if p==pattern)
        contexts.append([' '.join(pattern),sheet,h,addr,i,where(it),int(''.join(pattern) in ''.join(it)),
            where(lines['ZL3b','join'][addr]),where(lines['ZL3b','break'][addr]),
            ' '.join(zl),' '.join(it)])
    assert len(contexts)==42 and sum(bool(r[5]) for r in contexts)==32 and sum(r[6] for r in contexts)==41
    triple_counts=[]
    for pattern in sorted(p for p in frequent if frequent[p]>=3):
        selected = [r for r in contexts if r[0]==' '.join(pattern)]
        triple_counts.append([' '.join(pattern),len(selected),sum(row[0]==pattern for row in index['IT2a','split']),
            sum(bool(row[5]) for row in selected), sum(row[6] for row in selected),
            sum(bool(row[7]) for row in selected),sum(bool(row[8]) for row in selected)])
    write('triples','triple zl_occurrences it_occurrences it_same_address it_letters zl_join_same_address zl_break_same_address',triple_counts)
    write('prefix' ,'source commas group n_none n_o n_qo l_none l_o l_qo delta_o_pp delta_qo_pp delta_any_pp',prefix)
    write('totals','source commas group windows repeated_occurrences also_in_other_Currier frequent_types expected_frequent_types_page_pairs',totals)
    write('frames','source commas opening total ok_family addr_start_middle',byframe)
    write('exact_scan','source commas condition endings best movable_chedy_rows raw_fisher fixed_chedy_tail scan_tail',tests)
    write('baseline500','source parser group pages lines n_any n_total l_any l_total delta_any_pp',old)
    write('windows','triple sheet hand address zl_start it_starts it_substring zl_join_starts zl_break_starts zl_line it_line',contexts)
if __name__=='__main__':
    check(sys.argv[1])
