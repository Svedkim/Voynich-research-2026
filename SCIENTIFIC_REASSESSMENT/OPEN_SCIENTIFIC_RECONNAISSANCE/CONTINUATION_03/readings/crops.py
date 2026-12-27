from pathlib import Path
from PIL import Image
import sys
for name,oid,x,y in [('K',1006251,7300,3030),('L',1006118,1370,3075),('M',1006118,745,3080),('N',1006251,7565,3075)]:
    p=next(Path(sys.argv[1]).glob('*%s.tif'%oid))
    with Image.open(p) as im:
        im.crop((x-110,y-105,x+110,y+105)).resize((660,630),Image.Resampling.NEAREST).save(name+'.png')
