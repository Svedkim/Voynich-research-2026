"""Optional extraction of source tables. Run with Step4A JSONL, corpus pack,
Variable Positions ZIP, then output directory as arguments."""
import csv,glob,hashlib,io,json,re,sys,zipfile
from pathlib import Path
a,p,z,out=map(Path,sys.argv[1:])
out.mkdir(parents=True,exist_ok=True)
for f,h in zip((a,p,z),('1232410bef6548f78408f19b5068621be9eb970683b810be2299f6deb739de9b',
'8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52',
'305eea9824453eea044a52dfe2066633799a25a678fb9790370e5d7ce9358d1c')):
    assert hashlib.sha256(f.read_bytes()).hexdigest()==h
zl=p.read_text(encoding='utf8').split('===== END SOURCE: ZL3b-n.txt')[0]
loci=dict(re.findall(r'^<(f76r\.[^>]+)>\s*(.*)$',zl,re.M))
with a.open(encoding='utf8') as f:
    r=[dict(locus_id=x['locus_id'],tokens=x['tokens'],raw=loci[x['locus_id']]) for x in map(json.loads,f)
       if x['page_id']=='f76r' and x['locus_type']=='P0' and x['paragraph_index']==0]
assert len(r)==29 and '<%>' in r[0]['raw'] and '<$>' in r[-1]['raw']
(out/'zl.json').write_bytes(json.dumps(r,indent=1,ensure_ascii=False).encode())
with zipfile.ZipFile(z) as book:
    data=book.read('explore_arch/diagrams/marginal_signs.tsv').decode()
    mr=[x for x in csv.DictReader(io.StringIO(data),delimiter='\t') if x['stream']=='f76r:margin']
with (out/'marginal_readings.csv').open('w',encoding='utf8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(mr[0])); w.writeheader();w.writerows(mr)
