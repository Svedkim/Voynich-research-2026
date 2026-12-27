"""Run in package directory with source TIFF path, then output directory."""
from PIL import Image
from pathlib import Path
import sys, hashlib
src=Path(sys.argv[1]); out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
assert hashlib.sha256(src.read_bytes()).hexdigest()=='f8d7578469431eb6bcb2b4e398213b9871d469d85ca0a666b631b9d43f0f9cbd'
im=Image.open(src)
# Split at a smooth gutter well clear of the written register. Mask coordinates
# are page geometry only. No horizontal line guides or line identifiers.
def gutter(y):
    return 276 if y<600 else 292 if y<1250 else 300
for name,box in [('margin',(105,100,310,2180)),('prose',(250,100,2510,2180))]:
    im2=im.crop(box)
    for y in range(box[1],box[3]):
        k=gutter(y)-box[0];j=y-box[1]
        a,b=(k,im2.width) if name=='margin' else (0,k)
        im2.paste((245,245,245),(a,j,b,j+1))
    im2.save(out/(name+'.png'))
