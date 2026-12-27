"""Build the f57v / f77v comparison from four Yale TIFFs. Requires Pillow and DejaVu Sans.
Usage: python make_pairs.py DIR_OF_YALE_TIFFS
The files may also be inside ZIPs in DIR_OF_YALE_TIFFS.
"""
from io import BytesIO
from math import radians, sin, cos, hypot, ceil
from pathlib import Path
import sys
import zipfile
from PIL import Image, ImageFont, ImageDraw

def source(root, oid):
    suffix = str(oid) + ".tif"
    for item in root.glob("*" + suffix):
        return Image.open(item).convert("RGB")
    for bundle in sorted(root.glob("*.zip")):
        with zipfile.ZipFile(bundle) as z:
            for item in z.namelist():
                if item.endswith(suffix):
                    return Image.open(BytesIO(z.read(item))).convert("RGB")
    raise FileNotFoundError(suffix)

def crop(im, x, y, w, h, angle=0):
    d = ceil(hypot(w, h) / 2) + 4
    patch = im.crop((x-d, y-d, x+d, y+d))
    if angle:
        patch = patch.rotate(angle, resample=Image.Resampling.BICUBIC)
    return patch.crop((d-w//2, d-h//2, d+w//2, d+h//2))

def wheel(im, angle, radius, w, h):
    # Wheel centre from Bystroushaak, scripts/box/sources/wheel.py.
    x = round(1728 + radius*sin(radians(angle)))
    y = round(1459 - radius*cos(radians(angle)))
    return crop(im, x, y, w, h, angle)

def plate(root):
    f57, f66, f67, f77 = [source(root, x) for x in (1006187,1006192,1006195,1006213)]
    image = Image.new("RGB", (1600, 1675), "#faf9f5")
    pen = ImageDraw.Draw(image)
    def text(x, y, words, size=24, bold=False, ink="#223649"):
        font = ImageFont.truetype("DejaVuSans" + ("-Bold" if bold else "") + ".ttf", size)
        pen.text((x,y), words, font=font, fill=ink)
    def panel(x, y, caption, tile, scale):
        text(x,y,caption,bold=True)
        image.paste(tile.resize((tile.width*scale,tile.height*scale),Image.Resampling.BICUBIC),(x,y+42))
    text(40,24,"Two possible links between f57v and f77v",44,True)
    text(40,92,"The inner pair turns on a top stroke. The outer word turns on the shape before the final l.",28)
    panel(40,156,"f57v.8   Inside the wheel, lower left",wheel(f57,211,392,248,100),3)
    panel(815,156,"f77v.3   Above the central figure, to its right",crop(f77,1853,180,248,100,-9),3)
    panel(40,525,"f57v.1   Outside the wheel, upper left",wheel(f57,313,1235,248,96),3)
    panel(815,525,"f77v.26   At the left edge of a line",crop(f77,993,2064,248,96),3)
    text(40,877,"Comparisons on f57v",32,True)
    text(440,882,"Captions use ZL3b-n. These examples were selected after seeing the targets.",25)
    panel(40,942,"f57v.4   lkeeol",wheel(f57,39,733,246,100),2)
    panel(554,942,"f57v.4   chedaiin",wheel(f57,111,733,246,100),2)
    panel(1068,942,"f57v.2   ddal",wheel(f57,82,1128,246,100),2)
    text(40,1214,"Other readings of dairal",32,True)
    text(525,1219,"The target is the last complete group in each photograph.",25)
    panel(40,1277,"f66r.68   Following dair,aly",crop(f66,1710,1690,372,106),2)
    ray = f67.crop((2780,1690,3560,2380)).rotate(136,resample=Image.Resampling.BICUBIC,expand=True)
    panel(815,1277,"f67v1.27   Following saii",ray.crop((575,493,947,599)),2)
    text(40,1561,"Beinecke Library, Yale University, MS 408    •    1006187, 1006213, 1006192, 1006195",22,True)
    text(40,1605,"Rotated crops. The top two rows are enlarged 3×, comparisons 2×. Native pixel scales may differ.",23)
    return image

if __name__ == "__main__":
    plate(Path(sys.argv[1])).save("F57v_F77v.png")
