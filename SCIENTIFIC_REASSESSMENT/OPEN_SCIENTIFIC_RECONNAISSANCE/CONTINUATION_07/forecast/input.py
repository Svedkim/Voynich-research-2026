import pathlib,re,sys
s=pathlib.Path(sys.argv[1]).read_text().split('===== BEGIN SOURCE: ')[1]
for tag,p,n in [('X','f18v',10),('Y','f21v',2)]:
 for i in range(1,n+1):
  print(tag+str(i),re.search(r'^<'+p+r'\.'+str(i)+r',.P0>[ \t]+(.+)',s,re.M)[1])
