"""Release only the requested page counts and aggregate crop checks after replay."""
import json
from pathlib import Path
from roster import put
root=Path('sealed')
rows=json.loads((root/'ledger.json').read_bytes())
named={}
n=smaller=0
for row in rows:
    if 'uid' not in row:continue
    rec=json.loads((root/(row['phase']+'_one')/(row['uid']+'.json')).read_bytes())
    n+=1
    smaller+=int(0<rec.get('interior_pixels',0)<rec['tags'][0]*rec['tags'][1])
    if row['page'] in ('f33r','f34r','f78r'):
        named[row['page']]=dict(projection_P45_P65=rec.get('raw_counts'),
            joint_bands=len(rec['frame'][1]) if rec['frame'][0]=='mapped' else None,
            page_list=row['true_list_length'],disposition=row['state'],usable=row['usable'])
put(root/'diagnostics.json',dict(scans=n,nonempty_reduced_interiors=smaller,folios=named))
