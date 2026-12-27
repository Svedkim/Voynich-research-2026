"""Independent structural replay of the methods described on ASTRA 563."""
import csv
import hashlib
import re
import sys
from collections import defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
TRIALS = 4999
SEED = 563

def save(file, rows):
    with (HERE / file).open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerows(rows)

def parse(pack, code, mode):
    data = pack.split('===== BEGIN SOURCE: '+code+'-n.txt =====')[1].split('===== END SOURCE:')[0]
    for line in data.splitlines():
        if line.startswith('<f') and '$Q=' in line:
            tags = dict(re.findall(r'\$(\w)=([^ >]+)',line))
            continue
        match = re.match(r'<(f[^,]+),.P.>\s+(.*)',line)
        if not match:
            continue
        loc, raw = match.groups()
        hand = re.search(r'<@H=(.)>',raw)
        if hand:
            tags['H'] = hand[1]
        # In the hard mode the gap consumes one sentinel slot for indexing.
        raw = raw.replace('<->', '.!.' if 'hard' in mode else '.')
        raw = re.sub(r'<[^>]*>', '', raw).replace(',', '' if 'join' in mode else '.')
        words = [x if re.fullmatch('[a-z]+',x) else None for x in raw.strip('.').split('.')]
        yield loc, tags['H'], tags['I'], tags['Q']+tags['B'], words

def mirrors(data, label, log):
    valid = centers = rev = plus = falls = direct = dplus = dfalls = 0
    for loc, hand, section, sheet, words in data:
        for i in range(len(words)-4):
            w = words[i:i+5]
            if not all(w):
                continue
            valid += 1
            centers += int(w[2]=='qokain' and hand in ('2','3'))
            norm = [re.sub('e+','e',x) for x in w]
            for typ, right in [('mirror',[4,3]), ('parallel',[3,4])]:
                if norm[:2] != [norm[j] for j in right]:
                    continue
                delta = [len(w[j]) - len(w[k]) for k,j in enumerate(right)]
                up, down = int(delta==[1,1]), int(delta==[-1,-1])
                if typ == 'mirror':
                    rev += 1
                    plus += up
                    falls += down
                else:
                    direct += 1
                    dplus += up
                    dfalls += down
                log.append([*label,loc,i+1,hand,sheet,typ,' '.join(w),*delta])
    return [*label, valid, centers, rev, plus, falls, direct, dplus, dfalls]

def pairs(data, hand, exclude, lag, label, log):
    slots, links = [], []
    for loc, h, section, sheet, words in data:
        if h != hand or loc == 'f78v.8' or (exclude and sheet in ('M4','T6')):
            continue
        index = {}
        for i, word in enumerate(words):
            if not word or not word.endswith('edy'):
                continue
            index[i] = len(slots)
            stem = re.sub(r'e+dy$', '', word)
            slots.append((word.endswith('eedy'), stem, section, sheet, loc.split('.')[0], loc))
            if i-lag in index and all(words[i-lag:i]):
                a,b = index[i-lag],index[i]
                links.append((a,b,slots[a][1]!=stem))
                if not exclude and lag==1:
                    log.append([*label,loc,i-lag+1,h,sheet,words[i-lag],word,int(slots[a][1]!=stem),int(slots[a][0]==slots[b][0])])
    return slots,links

def permute(slots, links, scale, rng):
    # Draw one shuffled class per slot, using that same value in every link.
    # This keeps overlapping pairs and unpaired eligible tokens in their places.
    a, b, unequal = np.array(links, dtype=int).T
    subset = unequal.astype(bool)
    obs = np.array([s[0] for s in slots], dtype=bool)
    groups = defaultdict(list)
    for i,s in enumerate(slots):
        groups[s[1:3]+(s[scale],)].append(i)
    draws = np.broadcast_to(obs, (TRIALS,len(slots))).copy()
    for ids in groups.values():
        if np.unique(obs[ids]).size == 2:
            draws[:,ids] = rng.permuted(draws[:,ids], axis=1)
    concordance = draws[:,a] == draws[:,b]
    for kind, take in [('all',np.ones(len(a),bool)),('distinct',subset)]:
        observed = int((obs[a[take]]==obs[b[take]]).sum())
        count = int(take.sum())
        distribution = concordance[:,take].sum(axis=1)
        active = int((concordance[:,take].any(axis=0) & ~concordance[:,take].all(axis=0)).sum())
        p = (1 + int((distribution >= observed).sum()))/(TRIALS + 1)
        yield [kind,count,observed,active,round(distribution.mean(),3),round((observed-distribution.mean())*100/count,3),p]

def main():
    pack = Path(sys.argv[1]).read_bytes()
    for version,digest in [('ZL3b','bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc'),('IT2a','7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5')]:
        header,body=pack.split(f'===== BEGIN SOURCE: {version}-n.txt ====='.encode())[1].split(b'\n\n',1)
        assert hashlib.sha256(body[:int(header.split(b'BYTES: ')[1])]).hexdigest()==digest
    rng = np.random.default_rng(SEED)
    windows = [['code','mode','eligible','qokain_2_3','mirror','m_up','m_down','parallel','p_up','p_down']]
    sites = [['code','mode','line','slot','hand','sheet','order','text','delta_A','delta_B']]
    edges = [['code','mode','line','slot','hand','sheet','left','right','distinct','agree']]
    results = [['code','mode','hand','exclude_M4_T6','lag','scope','stems','pairs','agree','variable_pairs','null_mean','excess_pp','p_ge']]
    for code in ['ZL3b','IT2a']:
        for mode in (['split','hard','join','join-hard'] if code=='ZL3b' else ['split','hard']):
            rows = list(parse(pack.decode('utf8'),code,mode))
            label = [code,mode]
            windows.append(mirrors(rows,label,sites))
            for h in ('2','3'):
                tests = [(False,1,[3,4])]
                if mode=='split':
                    tests += [(True,1,[3]),(False,2,[3,4]),(False,1,[5])]
                for exclude,lag,scales in tests:
                    slots,links = pairs(rows,h,exclude,lag,label,edges if scales[0]==3 else [])
                    for scale in scales:
                        for row in permute(slots,links,scale,rng):
                            results.append([*label,h,int(exclude),lag,{3:'sheet',4:'face',5:'line'}[scale],*row])
    assert [x[4] for x in windows[1:4]] == [10,9,8]
    assert all(row[5]==1 and row[6]==0 for row in windows[1:])
    assert {x[2] for x in sites[1:] if x[6]=='mirror' and x[-2:]==[1,1]}=={'f78v.8'}
    save('windows.tsv', windows)
    save('sites.tsv',sites)
    save('pairs.tsv',edges)
    save('controls.tsv',results)

if __name__=='__main__':
    main()
