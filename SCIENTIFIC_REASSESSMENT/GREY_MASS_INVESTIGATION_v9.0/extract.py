import pathlib,re
D=pathlib.Path(__file__).resolve().parent
def body(i,first,end):
 return (D/f'ref{i}').read_text(encoding='latin1').split(first,1)[1].split(end,1)[0]
def clean(s):
 return ' '.join(re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", s.lower()))
def save(name,txt):
 text=clean(txt)
 print(name,len(text.split()))
 (D/'refs').mkdir(exist_ok=True)
 (D/'refs'/f'{name}.txt').write_text(text+'\n',encoding='utf8')
save('Latin',body(218,'COMMENTARIUS PRIMUS','End of Project Gutenberg')+'\n'+body(18837,'post 52','End of the Project Gutenberg'))
save('Finnish',body(7000,'Ensimmäinen runo','End of the Project Gutenberg'))
t=body(8102,'FOR TO MAKE GRONDEN BENES [1]. I.','[1]XPLICIT.')
paras=[re.sub(r'\[[^\]]*\]',' ',p) for p in re.split(r'\n\s*\n',t.strip()) if not re.match(r'^\s*\[\d+\]',p) and not p.isupper()]
save('Cury','\n'.join(paras))
save('Viandier',re.sub(r'\(Page \d+\)',' ',body(26567,'commence le traictie de ce liure','Cy finist le liure de cuysine')))
save('May',body(22790,'SECTION I.','FINIS.'))
for f in sorted((D/'gutenberg').glob('*.txt')):
 if f.name.split('-')[0] in {'austen','bryant','chesterton','edgeworth','melville'}:
  save('Emma' if f.name=='austen-emma.txt' else f.stem,f.read_text(encoding='latin1'))
