"""Produce a replay input without internal spellings or excluded sheets."""
from hashlib import sha256
from pathlib import Path
from itertools import pairwise
import json,sys
src=Path(sys.argv[1])
assert sha256(src.read_bytes()).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
with Path(sys.argv[2]).open('w',encoding='utf8',newline='') as target:
    for row in map(json.loads,src.read_text().splitlines()):
        sh=row['physical_bifolio']
        if row['quire_code']=='T' or sh=='M-1':continue
        assert not sh.startswith('T-') and row['page_id'] not in ('f75v','f84r','f108r','f108v')
        cuts=[0]+sorted(b['token_index_after_boundary'] for b in row['drawing_boundaries'])+[row['token_count']]
        for i,j in pairwise(cuts):
            names={}
            codes=[]
            for t in row['tokens'][i:j]:
                code=str(len(t))+t[0]+t[-1]
                seen=names.setdefault(code,{})
                codes.append(code+str(seen.setdefault(t,len(seen))))
            print(json.dumps([sh,row['illustration_code'],row['locus_id'],i,codes],separators=(',',':')),file=target)
