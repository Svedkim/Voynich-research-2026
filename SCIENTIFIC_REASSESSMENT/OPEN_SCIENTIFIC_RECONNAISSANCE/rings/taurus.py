"""Compare the two Taurus panels. Run python taurus.py PACK TIFF_DIRECTORY."""
from sector import plate, bearing, extract, tokens, Path, sys
from hashlib import sha256
rows=[('f71v.1',9,1795,590),('f72r1.1',6,3450,515),('f71v.1',20,2087,2062),('f72r1.1',30,2517,1939)]
if __name__=='__main__':
    data=Path(sys.argv[1]).read_bytes()
    assert sha256(data).hexdigest()=='8f29fb61c74bb192e6efffd9b7e80338d4245bc71692ebc6b24891f1dedd6f52'
    for chunk in data.decode().split('===== BEGIN SOURCE: ')[1:6]:
        name=chunk.split()[0]
        rings=extract(chunk)
        print(name)
        for row in rows:
            loc,i,x,y=row
            t=tokens(rings[loc])
            print(loc,round(bearing(row),1), " ... ".join(".".join(t[j:j+2]) for j in range(len(t)-1) if t[j]+"."+t[j+1] in ("al.oteey","ae.okC9","otar.okam","otam.otam","otar.otam","okay.ohap","okap.okap") and (j<14)==(i<14)))
        if name=='ZL3b-n.txt':
            words=['.'.join(tokens(rings[loc])[i-1:i+1]) for loc,i,x,y in rows]
            assert words==['al.oteey','al.oteey','otar.okam','otam.otam']
    plate(Path(sys.argv[2]),'taurus.jpg',rows,'The two Taurus circles',
          'The first pair survives every supplied reading. The second pair matches only in IT. Labels below follow ZL.',words)
