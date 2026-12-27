"""Small concordance for the picture comparisons. Run python pairs.py PACK TIFF_DIR [OTHER_TIFF_DIR].
Counts lines containing a literal substring, and separately counts exactly delimited units.
"""
from collections import Counter,defaultdict
from pathlib import Path
from hashlib import sha256
import sys,re,csv
from PIL import Image,ImageDraw,ImageFont
# All 8 same-face comparisons of quire 3, then every other volunteered picture pair.
pairs=[(f'f{n}v',f'f{41-n}r') for n in range(17,21)]+[(f'f{n}r',f'f{41-n}v') for n in range(17,21)]
pairs+=[('f18r','f18v'),('f18r','f23r'),('f18v','f23v'),('f23r','f23v')]
pairs+=[('f22v','f21v'),('f29r','f28r'),('f24r','f24v'),('f20v','f21v')]
def parse(pack):
 data=Path(pack).read_bytes()
 assert sha256(data).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
 witnesses=[];table=[];corpus=[];labels=[];term=[];regional=[];sheets=[]
 for b in data.decode().split('===== BEGIN SOURCE: ')[1:6]:
    name=b.split()[0]
    d={}
    for line in b.splitlines():
        m=re.match(r'^<(f[^.,]+)\.(\d+),.([A-Za-z0-9]+)>\s+(.*)',line)
        if not m:continue
        page,n,typ,s=m.groups()
        loc=page+'.'+n
        if typ=='P0':
            assert loc not in d
            d[loc]=(page,re.sub(r'<!.*?>','',s).replace('<%>','').replace('<$>',''))
        if page in ['f18v','f23r'] or loc in ['f102r2.21','f102r2.22','f102r2.16','f19v.8','f22r.2']:
            witnesses.append((name,loc,typ,s))
        if loc in ['f102r2.21','f102r2.22']:
            labels.append([name,loc,re.sub(r'<!.*?>','',s)])
    for subset,rule in [('all',r'.*'),('Q3',r'f(1[789]|2[01234])[rv]$'),('C2',r'f(18|23)[rv]$')]:
        selected=[s for k,(page,s) in d.items() if re.fullmatch(rule,page)]
        regional.append((name,subset,len(selected),*[sum(bool(re.search(exp,s)) for s in selected) for exp in [r'\.g$',r'[.,]g$',r'g$']]) if name!='GC2a-n.txt' else (name,subset,len(selected),'-','-','-'))
    if name!='GC2a-n.txt':
        for n in range(17,21):
            pageset={f'f{j}{v}' for j in [n,41-n] for v in 'rv'}
            local={loc:s for loc,(pg,s) in d.items() if pg in pageset}
            gs=[loc for loc,s in local.items() if s.endswith("g")]
            ms=[loc for loc,s in local.items() if s.endswith("m")]
            anyrow=[loc for loc,s in local.items() if re.search('[mg]',s)]
            sheets.append([name,'C'+str(n-16),len(local),len(gs),len(ms),len(gs)+len(ms),len(anyrow),' '.join(gs),' '.join(ms),' '.join(anyrow)])
        for exp in [r'\.g$',r'[.,]g$',r'g$']:
            h=[loc for loc,(page,s) in d.items() if re.search(exp,s)]
            c=[loc for loc in h if re.match(r'f(1[789]|2[01234])[rv]\.',loc)]
            term.append([name,exp,len(h),' '.join(c),' '.join(h)])
    if name=='GC2a-n.txt':needles=['4ohds','4oh29','4oh59','1h19','8op']
    else:needles=['qokeees','qokshy','chkchy','dom','qoeees','okshy','soeees','eees']
    for t in needles+[s[2] for s in labels if s[0]==name]:
        # Do not print unrelated line contents. Do not normalize uncertain internal signs.
        h=[loc for loc,(page,s) in d.items() if t in s]
        corpus.append((name,t,len(h),' '.join(h)))
    for mode in ('keep','split','join'):
        freq=Counter()
        pages=defaultdict(set)
        for loc,(pg,s) in d.items():
            if mode!='keep':s=s.replace(',','.' if mode=='split' else '')
            for t in re.split(r'\.|<->',s):
                if not re.fullmatch('[a-z]+' if name!='GC2a-n.txt' else '[a-zA-Z0-9]+',t):continue
                freq[t]+=1
                pages[pg].add(t)
        for left,right in pairs:
            shared=sorted(pages[left]&pages[right],key=lambda k:(freq[k],k))
            table.append((name,mode,left,right,len(pages[left]),len(pages[right]),' '.join(f'{x}({freq[x]})' for x in shared)))
 for path,header,rows in [('sheets','source bifolio rows final_g final_m final_either any_mg_rows g_loci m_loci any_mg_loci',sheets),('frequency','source subset P0_rows dot_g dot_or_comma_g final_g',regional),('ends','source regex row_count quire3_loci all_loci',term),('pairs','source comma first second first_types second_types shared_occurrence_counts',table),('native','source locus type supplied',witnesses),('concordance','source substring prose_line_count prose_loci',corpus)]:
    with open(path+'.tsv','w') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows([header.split()]+rows)
def photo(n):
 for d in sys.argv[2:]:
    for p in Path(d).glob('*'+str(n)+'.tif'):return Image.open(p).convert('RGB')
 raise FileNotFoundError(n)
def plate():
 z=Image.new('RGB',(1530,1930),'#f6f5ef')
 def lab(x,y,s,n=24,b=False):
    ImageDraw.Draw(z).text((x,y),s,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n),fill='#153341')
 lab(31,22,'Two herbal pages and two small drawings in the same order',38,True)
 lab(33,85,'Separate Yale photographs placed side by side. The two pages are apart in the bound volume.')
 for k,(n,t) in enumerate([(1006109,'f18v'),(1006118,'f23r')]):
    x=31+747*k
    lab(x,145,t,28,True)
    im=photo(n);im.thumbnail((720,990),Image.Resampling.LANCZOS)
    z.paste(im,(x,192))
 lab(32,1210,'f102r2   /   Fragments 212 and 213',29,True)
 lab(32,1263,'Compare the curling and jointed roots. The proposed correspondence is due to René Zandbergen.')
 pic=photo(1006251).crop((5165,2500,7505,3390))
 pic.thumbnail((1468,575),Image.Resampling.LANCZOS)
 z.paste(pic,(31,1312))
 lab(33,1880,'Beinecke MS 408   ·   Yale 1006109, 1006118 and 1006251. Magnifications differ.',22)
 z.save('roots.jpg',quality=92,subsampling=0)
if __name__=='__main__':
 parse(Path(sys.argv[1]))
 if len(sys.argv)>2:plate()
