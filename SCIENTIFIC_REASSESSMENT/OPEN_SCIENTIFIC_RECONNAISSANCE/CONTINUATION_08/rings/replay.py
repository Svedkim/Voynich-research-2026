"""Python 3.10+, native v1 pack path as first argument. Run from this folder."""
from pathlib import Path
from itertools import combinations
import re, hashlib, sys, csv

pack = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
panels = 'f70v2 f70v1 f71r f71v f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 f73r f73v'.split()

# Replicate Continuation 07's primary alphabet. Test an alternative excluding bracketed material.
def clean(s, block):
    s = re.sub(r'<!\d\d:\d\d[^>]*>', '', s)
    s = re.sub(r'\[([^:\]]*):[^\]]*\]', '?' if block else r'\1', s)
    s = re.sub(r'@\d+;|<[^>]+>', '?', s)
    return re.sub('[^a-zA-Z0-9.,]', '?', s.strip().replace('{','').replace('}',''))

def csvout(name, header, data):
    with open(name+'.csv','w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(data)

def windows(words,n,circular):
    seq=words+words[:n-1] if circular else words
    return [seq[i:i+n] for i in range(len(seq)-n+1) if all(x.isalnum() for x in seq[i:i+n])]

def rate(s,omit,n):
    t=''.join('?' if i in omit else c for i,c in enumerate(s))
    wins=[t[i:i+n] for i in range(len(t)-n+1) if t[i:i+n].isalnum()]
    return '%d/%d'%(wins.count(tail),len(wins))

alt,matched,control=[],[],[]
for part in pack.decode().split('===== BEGIN SOURCE: ')[1:6]:
    v=part.split()[0].split('.')[0]
    key,other,tail=('okcos','ohcos','am') if v.startswith('GC') else ('oteos','okeos','aiin')
    n=len(tail)
    raw={l:t for l,t in re.findall(r'^<(f[^,\n>]+),.Cc>[ \t]+(.+)',part,re.M) if l.split('.')[0] in panels}
    assert len(raw)==36
    for block in (False,True):
        for comma in ('join','split'):
            rows={l:clean(t,block).replace(',', '' if comma=='join' else '.').split('.') for l,t in raw.items()}
            for wrap in (False,True):
                opp=same=0
                hits=[]
                for p in panels:
                    ls=[l for l in rows if l.split('.')[0]==p]
                    for l in ls:
                        for r in ls:
                            if r==l: continue
                            for a,b in windows(rows[l],2,wrap):
                                for x,m,y in windows(rows[r],3,wrap):
                                    opp+=1
                                    same+=a==x
                                    if a==x and b==y: hits.append(f'{l}>{r} {x}.{m}.{y}')
                alt.append([v,comma,int(block),int(wrap),opp,same,len(hits),' | '.join(hits)])
            if block or comma!='join': continue
            for p in panels:
                ls=[l for l in rows if l.split('.')[0]==p]
                # All complete openings with enough legible following text. Include rivals of any length.
                occ={}
                for l in ls:
                    s=''.join(rows[l])
                    d={}
                    end=0
                    for w in rows[l]:
                        end+=len(w)
                        if w.isalnum() and len(s)>=end+n and s[end:end+n].isalnum():
                            d.setdefault(w,[]).append(end)
                    occ[l]=d
                for l,r in combinations(ls,2):
                    for w in sorted(occ[l].keys() & occ[r].keys()):
                        def follows(loc):
                            s=''.join(rows[loc])
                            return [s[i:i+n] for i in occ[loc][w]]
                        a,b=follows(l),follows(r)
                        control.append([v,l,r,int(l==ls[0]),int(r==ls[-1]),w,' '.join(a),' '.join(b)])
                        if tail not in a+b or all(x==tail for x in a+b): continue
                        for loc in (l,r):
                            s=''.join(rows[loc])
                            def mask(width):
                                # Censor the answer at every copy of the compared opening in the row.
                                # On Cancer censor BOTH selected openings to avoid target reuse.
                                ws=[key,other] if p=='f72r3' else [w]
                                return {j for x in ws for i in occ[loc].get(x,[]) for j in range(i,i+width)}
                            matched.append([v,w,l,r,loc,' '.join(follows(loc)),rate(s,mask(n),n),rate(s,mask(2*n+1),n)])
csvout('alignments','reading comma block_brackets wrap pair_triple_comparisons same_start hits adjacent_to_separated',alt)
csvout('opportunities','reading earlier later from_outer to_innermost opening earlier_continuations later_continuations',control)
csvout('background','reading opening earlier later row continuations residual_tail_per_window residual_wider_mask',matched)
