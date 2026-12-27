import sys, hashlib
from pathlib import Path
pack = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(pack).hexdigest() == '8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
from pathlib import Path
from collections import Counter, defaultdict
import re
p = pack.decode().split('===== BEGIN SOURCE: ')[1:6]

def count(s, regex):
    hit = defaultdict(list)
    for k, st in re.findall('^<(f[^,>]+),.P0>[ \\t]*(.*)$', s, re.M):
        for part in st.replace('<%>', '').replace('<$>', '').split('<->'):
            w = part.split('.')
            for i in range(len(w) - 2):
                for j in range(i + 2, len(w)):
                    if not all((re.fullmatch(regex, g) for g in w[i:j + 1])):
                        break
                    hit[w[i], ''.join(w[i + 1:j]), w[j]].append((k, '.'.join(w[i + 1:j])))
    reps = [v for v in hit.values() if len(v) > 1]
    return (len(hit), sum(map(len, hit.values())), len(reps), sum(map(len, reps)), sum(('.' in v[0][-1] for v in reps)), sum((len(set((x[1] for x in v))) > 1 for v in reps)))
for i, s in enumerate(p):
    print(s.split()[0], 'strict', count(s, '[a-zA-Z0-9]+'))
    print(s.split()[0], 'looser', count(s, '[^\\[\\],.<>?\\s]+'))
    if i == 1:
        for v in [('B only', s.replace('@152;', 'd')), ('L only', s.replace("{ch'}", 'sh')), ('both', s.replace('@152;', 'd').replace("{ch'}", 'sh'))]:
            print(v[0], count(v[1], '[^\\[\\],.<>?\\s]+'))
s = p[3]
for changes in ({}, {'7': '8'}, {'5': '2'}, {'C': 'cc'}, {'7': '8', '5': '2'}, {'7': '8', 'C': 'cc'}, {'5': '2', 'C': 'cc'}, {'7': '8', '5': '2', 'C': 'cc'}):

    def fold(line):
        h, t = line.split('>', 1)
        return h + '>' + re.sub('@\\d+;|[75C]', lambda m: changes.get(m[0], m[0]), t)
    v = '\n'.join((fold(line) for line in s.splitlines() if line.startswith('<f') and 'P0>' in line))
    print(changes, count(v, '[^\\[\\],.<>?\\s]+'))
import re, glob, collections
alltxt = pack.decode().split('===== BEGIN SOURCE: ')[1:6]
for idx, T in enumerate(alltxt):
    print(T.split()[0])
    rows = re.findall('^<(f[^,\\n]+),.P0>[ \\t]+(.+)', T, re.M)
    pat = ['otardardar', 'otardardar', 'otardardar', 'okay8ay8ay', 'otardardar'][idx]
    f = lambda x: x.replace('<%>', '').replace('<$>', '').replace(',', '').replace('.', '')
    for i, (l, r) in enumerate(rows):
        n, s = rows[i + 1] if i + 1 < len(rows) else ('z.0', '')
        if l.split('.')[0] != n.split('.')[0] or int(l.split('.')[1]) + 1 != int(n.split('.')[1]):
            s = ''
        for reduce in [False, True] if idx in [1, 3] else [False]:
            g = lambda x: f(x) if not reduce else f(x).replace('@152;', 'd') if idx == 1 else f(x).replace('7', '8')
            for m in re.finditer(pat, g(r + s)):
                if m.start() < len(g(r)):
                    print(reduce, l, n if m.end() > len(g(r)) else 'inside', m.start())
