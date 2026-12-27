"""Replay with Python 3.10+ and the v1 native transliteration pack."""
import csv, hashlib, re, sys
from collections import Counter, defaultdict
from pathlib import Path

pack = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
panels = 'f70v2 f70v1 f71r f71v f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 f73r f73v'.split()
bands = ('outer','middle','last')

def clean(t):
    # Follow the assessment's principal, unwrapped reading. Preserve divisions for checks.
    t = re.sub(r'<![^>]*>', lambda m: '' if re.fullmatch(r'<![0-9]{2}:[0-9]{2}[^>]*>',m[0]) else '?', t)
    t = re.sub(r'\[([^:\]]*):[^\]]*\]', r'\1', t)
    t = re.sub(r'@[0-9]+;|<[^>]+>', '?', t)
    return re.sub('[^a-zA-Z0-9.,]', '?', t.replace('{','').replace('}','').strip())

def emit(name, header, rows):
    with open(name+'.csv','w',newline='',encoding='utf8') as f:
        w = csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)

def joined(xs):
    return ' '.join(sorted(set(xs)))

def coverage(rows, col):
    counts = Counter(len({x[col] for x in xs}) for xs in rows.values())
    return max(counts), counts[max(counts)]

prefixes, matched, compare, rivals, census, detail = [], [], [], [], [], []
controls, broader, policies, omissions = [], [], [], []
for part in pack.decode().split('===== BEGIN SOURCE: ')[1:6]:
    version = part.split()[0]
    gc = version.startswith('GC')
    key, alt, tail = ('okcos','ohcos','am') if gc else ('oteos','okeos','aiin')
    n = len(key+tail)
    texts = {l:clean(t) for l,t in re.findall(r'^<(f[^,\n>]+),.Cc>[ \t]+(.+)', part, re.M)
             if l.split('.')[0] in panels}
    assert len(texts) == 36
    pairs = defaultdict(list)
    runs = defaultdict(list)
    strict = defaultdict(list)
    all_windows = []
    for loc, t in texts.items():
        p = loc.split('.')[0]
        face = p.rstrip('123')
        leaf = face[:-1]
        ring = [l for l in texts if l.split('.')[0]==p]
        band = 'outer' if loc==ring[0] else 'last' if loc==ring[-1] else 'middle'
        row = (leaf,face,p,band,loc)
        s = t.replace(',','').replace('.','')
        ix = [i for i,c in enumerate(t) if c not in '.,']
        cuts = t.replace(',','').split('.')
        for a,b in zip(cuts,cuts[1:]):
            if a.isalnum() and b.isalnum():
                pairs[a+'.'+b].append(row)
            if len(a)==5 and len(b)==n-5 and a.isalnum() and b.isalnum():
                strict[a+b].append(row)
        windows = []
        for i in range(len(s)-n+1):
            word = s[i:i+n]
            if '?' in word:
                continue
            runs[word].append(row)
            base,follow = word[:5],word[5:]
            left = t[:ix[i]].replace(',','')
            mid = t[ix[i+4]+1:ix[i+5]]
            right = t[ix[i+n-1]+1:].replace(',','')
            whole_base = (not left or left.endswith('.')) and '.' in mid and '.' not in t[ix[i]:ix[i+4]+1]
            whole_pair = whole_base and (not right or right.startswith('.')) and '.' not in t[ix[i+5]:ix[i+n-1]+1]
            ctx = t[max(0,ix[i]-7):ix[i+n-1]+13]
            win = (*row,base,follow,whole_base,whole_pair)
            windows.append(win)
            if base in (key,alt):
                prefixes.append([version,*row,i+1,base,follow,int(whole_base),int(whole_pair),ctx])
            if p=='f72r3' and base in (key,alt):
                # Distance from end of the prefix to the next start of tail in the same readable segment
                distance = s[i+5:].split('?')[0].find(tail)
                detail.append([version,loc,band,base,ctx,distance])
        all_windows.extend(windows)
    for comma in ('join', 'split', 'exclude'):
        for wrap in (False,True):
            trial = defaultdict(set)
            for loc,t in texts.items():
                cuts = t.replace(',',{'join':'','split':'.','exclude':','}[comma]).split('.')
                for a,b in zip(cuts,cuts[1:]+cuts[:int(wrap)]):
                    if a.isalnum() and b.isalnum():
                        trial[a+'.'+b].add(loc.split('.')[0])
            target = key+'.'+tail
            best = max(len(rows) for w,rows in trial.items() if w!=target)
            policies.append([version,comma,int(wrap),len(trial),len(trial.get(target,[])),best,
                             joined(w for w,rows in trial.items() if w!=target and len(rows)==best)])
    for p in panels:
        compare_rows = [w for w in all_windows if w[2]==p and w[7]]
        stems = set(x[5] for x in compare_rows if x[3]=='last') & set(x[5] for x in compare_rows if x[3]!='last')
        for stem in sorted(stems):
            def starts(last):
                return ' '.join(x[4]+'='+x[6] for x in compare_rows if (x[3]=='last')==last and x[5]==stem)
            controls.append([version,p,stem,starts(False),starts(True)])
    for pair, rows in sorted(pairs.items()):
        if len({x[2] for x in rows})>=2:
            broader.append([version,pair,len(rows),*[len({x[j] for x in rows}) for j in (2,1,0)], joined(x[4] for x in rows)])
    for policy, table in [('letters',runs), ('whole_pair',strict), ('any_pair', pairs)]:
        target = key+'.'+tail if policy=='any_pair' else key+tail
        xs = table.get(target,[])
        if policy in ('any_pair','letters'):
            for col,unit in ((1,'f70v'),(1,'f72r'),(1,'f72v'),(0,'f70'),(0,'f72')):
                counts = {w:len({r[2] for r in rs if r[col]!=unit}) for w,rs in table.items()}
                best = max(counts[w] for w in counts if w!=target)
                omissions.append([version,policy,unit,counts[target],best,
                                  sum(n==best for w,n in counts.items() if w!=target)])
        census.append([version,policy,sum(map(len,table.values())),len(table),len(xs),
                       *[len({x[i] for x in xs}) for i in (2,1,0)],
                       *[v for i in (2,1,0) for v in coverage(table,i)]])
        for w, rs in sorted(table.items()):
            if len({r[2] for r in rs})>=3 or w==target:
                rivals.append([version,policy,w,len(rs),*[len({r[i] for r in rs}) for i in (2,1,0)],
                               *[joined(r[4] for r in rs if r[3]==b) for b in bands]])
    for policy in ('letters','whole_prefix','whole_pair'):
        # For whole_pair, require a complete five-character prefix followed by a dot.
        # Success also requires a complete second group. Other readable continuations are retained.
        available = [w for w in all_windows if policy=='letters' or w[7]]
        def success(x):
            return x[6]==tail and (policy!='whole_pair' or x[8])
        for base in (key,alt):
            subset = [x for x in available if x[5]==base]
            for level, col in [('all',None), ('face',1), ('panel',2)]:
                for band in ('outer','middle'):
                    if col is None:
                        common = {'all'}
                    else:
                        common = {x[col] for x in subset if x[3]==band} & {x[col] for x in subset if x[3]=='last'}
                    by = [[x for x in subset if x[3]==b and (col is None or x[col] in common)] for b in (band,'last')]
                    matched.append([version,policy,base,level,band,joined(common),
                                    *[v for group in by for v in (sum(map(success,group)),len(group),joined(x[4] for x in group))]])
        if policy=='letters':
            for layer in bands:
                for select in ('all','f70v+f72r','Cancer','outside Cancer'):
                    for group in ('target','alternate','other'):
                        def wanted(x):
                            return ('target' if x[5]==key else 'alternate' if x[5]==alt else 'other')==group
                        sub=[x for x in available if wanted(x) and x[3]==layer and
                             (select=='all' or select=='f70v+f72r' and x[1] in ('f70v','f72r')
                              or select=='Cancer' and x[2]=='f72r3' or select=='outside Cancer' and x[2]!='f72r3')]
                        compare.append([version,select,layer,group, sum(map(success,sub)),len(sub),
                                        joined(x[4] for x in sub if success(x))])
emit('prefixes','file leaf face panel ring row start prefix next complete_prefix complete_pair context',prefixes)
emit('matched','file policy prefix scope comparison shared_units successes starts loci last_successes last_starts last_loci',matched)
emit('tail','file scope ring prefix_set tail_hits eligible_starts tail_loci',compare)
emit('rivals','file policy run occurrences panels faces leaves outer_loci middle_loci last_loci',rivals)
emit('census','file policy starts types target_occurrences target_panels target_faces target_leaves max_panels n_best_panels max_faces n_best_faces max_leaves n_best_leaves',census)
emit('cancer','file row ring prefix context characters_until_tail',detail)
emit('controls','file panel complete_prefix earlier_windows last_windows',controls)
emit('pairs','file pair occurrences panels faces leaves loci',broader)
emit('sensitivity','file comma wrap distinct_pairs target_panels best_other_panels best_other_pairs',policies)
emit('omissions','file policy omitted target_panels best_other_panels n_best_others',omissions)
