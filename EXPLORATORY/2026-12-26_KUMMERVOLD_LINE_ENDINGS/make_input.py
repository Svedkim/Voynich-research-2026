"""Regenerate the line metadata from the project input. Optional, not needed for replay."""
import sys,hashlib,json,csv
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b'
records=list(map(json.loads,src.decode('utf-8-sig').splitlines()))
with open('lines.csv','w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('page sheet hand language locus top draw status tokens'.split())
 for i,d in enumerate(records):
    p=d['page_id']
    if p in ('f75v','f84r','f108r','f108v') or d['quire_code']=='T':continue
    nxt=records[(i+1)%len(records)]
    if d['locus_type']!='P0': status='other'
    elif d['lfd_hand'] not in list('12345'): status='unknown_hand'
    elif d['paragraph_last'] or d['paragraph_end'] or d['right_title_follows']:status='end'
    elif nxt['page_id']!=p or nxt['paragraph_index']!=d['paragraph_index'] or nxt['paragraph_start'] or nxt['locus_type']!='P0' or nxt['line_in_paragraph']!=d['line_in_paragraph']+1:status='unclear'
    elif len(d['tokens'])<3: status='short'
    else:status='wrap'
    w.writerow([p,d['physical_bifolio'],d['lfd_hand'],d['currier_language'],d['locus_id'],int(d['paragraph_start']),int(bool(d['drawing_boundary_count'])),status,d['tokens_text'] if status=='wrap' else ''])
