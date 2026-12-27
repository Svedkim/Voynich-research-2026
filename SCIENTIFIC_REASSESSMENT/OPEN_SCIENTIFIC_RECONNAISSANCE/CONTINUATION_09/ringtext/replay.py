from pathlib import Path
from collections import Counter, defaultdict
import re, hashlib, sys, csv, math

pack = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
panels = 'f70v2 f70v1 f71r f71v f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 f73r f73v'.split()

def clean(s, block):
    s = re.sub(r'<!\d\d:\d\d[^>]*>|<%>|<\$>', '', s)
    s = re.sub(r'\[([^:\]]*):[^\]]*\]', '?' if block else r'\1', s)
    s = re.sub(r'@\d+;|<[^>]+>', '?', s)
    return re.sub('[^a-zA-Z0-9.,]', '?', s.strip().replace('{','').replace('}',''))

def csvout(name, header, data):
    with open(name+'.csv','w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(data)

def read(raw,block=False,split=False):
    d={}
    for l,t in raw.items():
        words=clean(t,block).replace(',','.' if split else '').split('.')
        d[l]=[(a,b) for a,b in zip(words,words[1:]) if a.isalnum() and b and b[0].isalnum()]
    return d

def trial(rows,test,stage):
    observed=exp=var=cnt=controls=pos=plus=minus=moves=0
    byleaf=defaultdict(float)
    for l,edges in rows.items():
        sub=[(a,b) for a,b in edges if test(a)!=None and (stage=='a' or (b.startswith('a') and b[:len(tail)].isalnum()))]
        n=len(sub)
        if not n:continue
        left=[test(a) for a,b in sub]
        right=[b.startswith('a' if stage=='a' else tail) for a,b in sub]
        k=sum(left); m=sum(right); x=sum(i*j for i,j in zip(left,right))
        obs=x; expected=k*m/n
        observed+=obs;exp+=expected;cnt+=k;controls+=n-k;pos+=m-x
        if k and k<n and 0<m<n:
            var+=k*(n-k)*m*(n-m)/n**2/(n-1)
            plus+=obs>expected;minus+=obs<expected;moves+=1
            byleaf[re.match(r'f(?:\d+|Ros)',l).group()]+=obs-expected
    return [cnt,observed,controls,pos,round(exp,2),round((observed-exp)/math.sqrt(var),2) if var else '-',moves,plus,minus,sum(x>1e-6 for x in byleaf.values()),sum(x< -1e-6 for x in byleaf.values())]
def leaf(l):
    return re.match(r'f(?:\d+|Ros)',l).group()

def detail(rows):
    # Windows retain the separators for later checks, even though matching ignores them.
    records=[]
    for l,t in rows.items():
        x=clean(t,False)
        ix=[i for i,c in enumerate(x) if c not in '.,']
        s=''.join(x[i] for i in ix)
        for i in range(2,len(s)):
            stem=s[i-2:i+1]
            if stem[0] not in 'oa' or stem[1] not in rl or stem[2]!='a':continue
            end=i+len(tail)
            # Discard missing/illegible tails, even where an earlier mismatch is evident.
            if end>len(s) or not s[i:end].isalnum():continue
            marks=x[ix[i-2]:ix[end-1]+1]
            junction=x[ix[i-1]+1:ix[i]]
            records.append((l,leaf(l),i-1,stem[0],stem[1],junction or '_',marks,int(s[i:end]==tail)))
    return records

def compare(r,sep=False):
    groups=defaultdict(lambda:[0,0,0,0])
    for l,folio,start,first,middle,gap,marks,hit in r:
        idx=(folio,middle,gap if sep else '')
        k=0 if first=='o' else 2
        groups[idx][k]+=1
        groups[idx][k+1]+=hit
    plus=minus=ties=0
    u=defaultdict(float)
    for (folio,middle,gap),(n,x,m,y) in groups.items():
        if n*m:
            u[folio]+=(x*m-y*n)/(n+m)
    return [sum(y>1e-8 for y in u.values()),sum(y< -1e-8 for y in u.values()),sum(abs(y)<=1e-8 for y in u.values()),round(sum(u.values()),3)]

def count(r):
    return [v for c in 'oa' for v in (sum(x[-1] for x in r if x[3]==c),sum(x[3]==c for x in r))]

within=[]; whole=[]; trials=[]; bands=[]; evidence=[]; windows=[]; pairs=[]; joins=[]
for part in pack.decode().split('===== BEGIN SOURCE: ')[1:6]:
    v=part.split()[0].split('.')[0]
    key,other,tail,rl=('okcos','ohcos','am','ye') if v.startswith('GC') else ('oteos','okeos','aiin','rl')
    raw={l:t for l,t in re.findall(r'^<(f[^,\n>]+),.Cc>[ \t]+(.+)',part,re.M) if l.split('.')[0] in panels}
    assert len(raw)==36
    prose={l:t for l,t in re.findall(r'^<(f[^,\n>]+),.P0>[ \t]+(.+)',part,re.M) if l.split('.')[0] not in panels and not l.startswith('f107')}
    nonz={l:t for l,t in re.findall(r'^<(f[^,\n>]+),.Cc>[ \t]+(.+)',part,re.M) if l.split('.')[0] not in panels}
    labels={l:t for l,t in re.findall(r'^<(f[^,\n>]+),.Lz>[ \t]+(.+)',part,re.M) if l.split('.')[0] in panels}
    for group,inp in [('rings',raw),('P0',prose),('other_Cc',nonz),('Lz',labels)]:
        rec=detail(inp)
        for mid in (*rl,'both'):
            r=[x for x in rec if mid=='both' or x[4]==mid]
            for subset,a in [
                ('all',r),('no_Cancer',[x for x in r if not x[0].startswith('f72r3.')]),
                ('no_gaps',[x for x in r if x[-2].isalnum()]),
                ('dot_before_a',[x for x in r if x[5]=='.']),
                ('no_f72',[x for x in r if x[1]!='f72'])]:
                if subset.startswith('no_') and subset!='no_gaps' and group!='rings':continue
                windows.append([v,group,mid,subset,*count(a),*compare(a),*compare(a,True)])
        if v.startswith('ZL'):
            evidence.extend([[group,*x] for x in rec])
        if group not in ('rings','P0'):continue
        for block,split in [(False,False),(True,False),(False,True)]:
            rows=read(inp,block,split)
            tests={'s':lambda a: None if a.endswith((key,other)) else a.endswith('s'),
                'min2_s':lambda a: None if len(a)<2 or a.endswith((key,other)) else a.endswith('s'),
                'min5_s':lambda a: None if len(a)<5 or a.endswith((key,other)) else a.endswith('s'),
                's_vs_rl':lambda a:None if a.endswith((key,other)) or a[-1] not in 's'+rl else a.endswith('s'),
                'target_vs_s':lambda a:None if not a.endswith('s') else a==key,
                'target_vs_all':lambda a:a==key,
                's_vs_r':lambda a:None if a.endswith((key,other)) or a[-1] not in 's'+rl[0] else a.endswith('s'),
                's_vs_l':lambda a:None if a.endswith((key,other)) or a[-1] not in 's'+rl[1] else a.endswith('s')}
            for name,fn in tests.items():
                for stage in ('a','aiin'):
                    trials.append([v,group,int(block),int(split),name,stage,*trial(rows,fn,stage)])
            if block or split: continue
            if group=='rings':
                for p in panels:
                    ls=[l for l in rows if l.startswith(p+'.')]
                    result=[]
                    for l in (ls[0],ls[-1]):
                        good=[b for a,b in rows[l] if not a.endswith((key,other)) and b.startswith('a') and b[:len(tail)].isalnum()]
                        result.extend([sum(x.startswith(tail) for x in good),len(good)])
                    x,n,y,m=result
                    bands.append([v,p,ls[0],ls[-1],*result,'NA' if not n*m else ('inner' if y*n>x*m else 'outer' if y*n<x*m else 'tie')])
                for l,edges in rows.items():
                    if any(a==key for a,b in edges):
                        pairs.append([v,l,' '.join(a+'.'+b for a,b in edges if a.endswith('s'))])
        rows=read(inp)
        for m in rl:
            for mode in ('all','exact','prefix','all_starts','omit_ar_al'):
                r=[]
                for l,pairs_here in rows.items():
                    for a,b in pairs_here:
                        if (mode!='all_starts' and not b.startswith('a')) or not b.isalnum():continue
                        if len(a)<2 or a[-1]!=m or a[-2] not in 'ao':continue
                        if mode=='exact' and len(a)!=2:continue
                        if mode=='omit_ar_al' and len(b)>1 and b[1] in rl:continue
                        r.append((l,leaf(l),0,a[-2],a[:-2] if mode=='prefix' else m,'_',a+'.'+b,int(b==tail)))
                whole.append([v,group,m,mode,*count(r),*compare(r)])
                if mode=='all':
                    choices=defaultdict(set)
                    for row in r:
                        choices[row[0]].add(row[3])
                    both=[(x[0],x[0],*x[2:]) for x in r if len(choices[x[0]])==2]
                    within.append([v,group,m,*count(both),*compare(both)])
        tot=defaultdict(Counter)
        for l,t in inp.items():
            s=clean(t,False)
            stripped=''
            for i,c in enumerate(s):
                if c in '.,':continue
                stripped+=c
                if not c.isalnum() or stripped.endswith((key,other)):continue
                if not v.startswith('GC') and s.startswith('sh',i):continue
                j=i+1
                while j<len(s) and s[j] in '.,':j+=1
                if j>=len(s) or not s[j].isalnum(): continue
                for k in (c if c in 's'+rl else 'other',stripped[-2:] if stripped[-2:] in ['o'+rl[1],'a'+rl[1]] else ''):
                    if k:tot[k][int(s[j]=='a')]+=1
        for k,d in tot.items():joins.append([v,group,k,d[1],sum(d.values())])
csvout('starts','reading corpus block_brackets split_commas left outcome eligible observed rival_eligible rival_observed within_row_expected standardized movable_rows above below leaves_above leaves_below',trials)
csvout('bands','reading panel outer inner out_hits out_a in_hits in_a higher',bands)
csvout('openings','reading row final_s_pairs_in_order',pairs)
csvout('stems','reading corpus middle subset o_hits o_n a_hits a_n leaves_up leaves_down leaves_tied excess_o matched_up matched_down matched_tied matched_excess_o',windows)
csvout('sites','corpus row leaf index first middle gap window hit',evidence)
csvout('undivided','reading corpus left next_a eligible',joins)
csvout('within','reading corpus last o_hits o_n a_hits a_n rows_up rows_down rows_tied excess_o',within)
csvout('complete','reading corpus last subset o_hits o_n a_hits a_n leaves_up leaves_down leaves_tied excess_o',whole)

# Restrict to rows where each reading has exactly one eligible pair.
def unique(part):
    name=part.split()[0]
    gc=name.startswith('GC')
    d={}
    prose={l:t for l,t in re.findall(r'^<(f[^,\n>]+),.P0>[ \t]+(.+)',part,re.M) if l.split('.')[0] not in panels and not l.startswith('f107')}
    for l,edges in read(prose).items():
        q=[(a[-2],int(b==('am' if gc else 'aiin')),a+'.'+b) for a,b in edges
           if b.isalnum() and b.startswith('a') and a.endswith(('oy','ay') if gc else ('or','ar'))]
        if len(q)==1:d[l]=q[0]
    return d

views=[unique(part) for part in pack.decode().split('===== BEGIN SOURCE: ')[1:6]]
common=[]
for l,x in views[0].items():
    if all(l in d and d[l][:2]==x[:2] for d in views):
        common.append([l,*x[:2],*[d[l][-1] for d in views]])
csvout('shared','row prior hit ZL RF_e RF_er GC IT',common)
print('Shared row counts', Counter((x[1],x[2]) for x in common))
