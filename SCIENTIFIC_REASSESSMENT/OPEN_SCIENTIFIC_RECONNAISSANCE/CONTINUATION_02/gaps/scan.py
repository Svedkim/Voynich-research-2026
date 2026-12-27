"""Run with python scan.py /path/to/voynich_transliteration_corpus_pack_v1.txt"""
from collections import defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import re, sys

def readings(s, rule):
    if rule == "literal":
        yield s
    elif rule in ("join", "split"):
        yield s.replace(",", "" if rule=="join" else ".")
    elif rule == "local":
        parts = s.split(",")
        for gaps in product(("", "."), repeat=len(parts)-1):
            yield parts[0] + "".join(a+b for a,b in zip(gaps, parts[1:]))

def search(rows, rule, valid):
    hit = defaultdict(set)
    for line, s in rows:
        for idx,clause in enumerate(s.replace("<%>", "").replace("<$>", "").split("<->")):
            for text in readings(clause, rule):
                groups = text.split(".")
                for j in range(len(groups)-2):
                    if not valid(groups[j]): continue
                    middle = []
                    for k in range(j+1,len(groups)):
                        if not valid(groups[k]): break
                        if middle:
                            pos=sum(map(len,groups[:j]))
                            hit[groups[j], "".join(middle), groups[k]].add((line,idx,pos,".".join(middle)))
                        middle.append(groups[k])
    for key, readings_at in hit.items():
        if len({r[:3] for r in readings_at})>1 and len({r[-1] for r in readings_at})>1:
            yield key, sorted(readings_at)

pack=Path(sys.argv[1]).read_bytes()
print("Corpus SHA256",sha256(pack).hexdigest())
for where,group in (("P0", "[a-zA-Z0-9]+"),("P.",r"[^\[\],.<>?\s]+")):
    valid = re.compile(group).fullmatch
    print("Locus pattern", where, "group pattern", group)
    for b in pack.decode().split("===== BEGIN SOURCE: ")[1:6]:
        rows = re.findall(r"^<(f[^,\n]+),."+where+r">[ \t]+(.+)", b, flags=re.M)
        print(b.split()[0],len(rows),"rows")
        for rule in ("literal","join","split","local"):
            hits=list(search(rows,rule,valid))
            print(rule,len(hits))
            for key,places in hits: print(" ",key,places)
        if where=="P0":
            for line,text in rows:
                if line in {"f75r.33","f81v.17","f17v.20","f79r.31","f75r.24","f116r.39","f75v.47","f80v.31"}:
                    print(line,text)
