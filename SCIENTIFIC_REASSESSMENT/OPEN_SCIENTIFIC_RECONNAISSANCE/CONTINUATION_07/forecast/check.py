import pathlib,re,sys,csv
s=pathlib.Path(sys.argv[1]).read_text().split('===== BEGIN SOURCE: ')[1]
def rows(p):
 return {int(n):t for n,t in re.findall('^<'+p+r'\.(\d+),.P0>[ \t]+(.+)',s,re.M)}
def parse(t):
 return re.split(r'\.|<->',t.replace('<%>','').replace('<$>',''))
dest=rows('f21v')
with open('score.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['group','forecast','actual_rows','total_hits','row_correct','anywhere_correct'])
 for k,i in [('qokchy',4),('qotchy',4),('daiin',7)]:
  hits=[n for n in range(3,9) for g in parse(dest[n]) if g==k]
  w.writerow([k,i,' '.join(map(str,sorted(set(hits)))),len(hits),int(i in hits),int(bool(hits))])
with open('continuation.txt','w') as f:
 for n in range(3,9):print('Y'+str(n),dest[n],file=f)
