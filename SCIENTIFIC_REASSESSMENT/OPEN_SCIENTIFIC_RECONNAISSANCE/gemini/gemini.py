#!/usr/bin/env python3
"""Replay the f72r1–2 comparison. Run in a fresh directory.

python gemini.py /path/to/voynich_transliteration_corpus_pack_v1.txt [--photo /path/to/1006203.tif]
Optional photographic outputs use ImageMagick 7 CLI (tested on 7.1.1-43, Helvetica).
The endpoints in TRACE are approximate hand readings, not segmentation results.
No discovery p-value. Unit = complete Lz locus, not an inferred word.
"""
import argparse
import csv
import hashlib
import re
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

# Outer figures in clockwise order. Tuple = plate letter, Yale column, row, clockwise turn.
# Realized random permutation recorded explicitly so a replay needs no RNG.
CENTERS = [
    ("J", 4515, 1015, 57.2),
    ("D", 4735, 802, 32.6),
    ("P", 5040, 704, 6.5),
    ("A", 5275, 689, -12.2),
    ("K", 5520, 805, -33.7),
    ("M", 5740, 1005, -57.2),
    ("O", 5830, 1365, -86.8),
    ("L", 5760, 1765, -119.4),
    ("I", 5430, 2070, -155),
    ("C", 5105, 2135, 178.8),
    ("E", 4840, 2095, 157.9),
    ("B", 4675, 1945, 140.5),
    ("G", 4548, 1795, 124.3),
    ("F", 4465, 1620, 108.2),
    ("N", 4433, 1432, 92.3),
    ("H", 4436, 1255, 77.6),
]
# Polar image columns, 12.5 px/degree. Zero near 09:20. Unwrap last span past 4500.
# Head centre, two figure boundaries on row 220, apparent extent of the label
# at its own height (including any internal space). Manual estimates after viewing.
TRACE = [
    (262, 285, 492, 321, 489),
    (578, 581, 817, 625, 764),
    (903, 910, 1074, 936, 1025),
    (1121, 1148, 1340, 1214, 1316),
    (1395, 1535, 1650, 1534, 1619),
    (1730, 1735, 2043, 1774, 1971),
    (2101, 2175, 2496, 2184, 2379),
    (2549, 2575, 2882, 2608, 2764),
    (2936, 2991, 3276, 3030, 3190),
    (3296, 3334, 3510, 3376, 3495),
    (3548, 3593, 3732, 3622, 3737),
    (3773, 3813, 3925, 3822, 3904),
    (3969, 4007, 4088, 4010, 4091),
    (4168, 4187, 4289, None, None),
    (4356, 4375, 4450, 4371, 4459),
    (4494, 4520, 4713, 4559, 4700),
]
# Polygons are relative to the rotated 320 px square, in figure order.
MASKS = [
    ["0,0 319,0 319,40 0,41","0,232 0,198 43,186 112,160 112,268","319,140 214,146 204,236 319,238"],
    ["0,0 318,0 318,27 0,39","0,41 92,110 81,177 52,263 0,254","319,145 220,169 220,236 319,240"],
    ["0,0 319,0 319,42 256,25 172,22 0,29","319,157 227,157 193,254 319,257","0,162 73,152 75,266 0,258"],
    ["0,0 319,0 319,40 0,30","0,183 88,172 92,262 0,267","319,150 242,161 225,228 319,227"],
    ["0,0 319,0 319,28 0,21","0,137 94,136 91,202 0,221","319,185 276,205 258,276 319,292"],
    ["0,0 319,0 319,32 0,39","0,182 104,181 95,251 0,272","319,153 252,164 208,205 221,273 319,300"],
    ["0,0 319,0 319,15 0,16","319,143 244,153 220,232 319,230","0,288 319,294 319,319 0,319","0,90 60,95 67,186 0,184"],
    ["0,0 120,0 112,24 0,44","319,113 233,128 231,219 319,239","0,172 49,170 70,255 0,255"],
    ["319,106 219,91 205,206 319,198","0,292 319,310 319,319 0,319"],
    ["319,120 214,119 224,228 319,220","0,84 61,92 64,175 0,175"],
    ["0,0 319,0 319,36 201,24 96,26 0,38","0,135 78,136 68,171 0,202","319,154 221,150 209,240 319,248"],
    ["0,86 104,101 132,120 113,168 0,193","319,123 245,130 211,145 225,230 319,224","0,294 319,305 319,319 0,319"],
    ["0,102 107,122 105,189 0,201","319,114 220,127 201,151 205,215 319,211","0,309 319,296 319,319 0,319"],
    ["0,129 111,130 85,207 0,206","0,285 319,301 319,319 0,319"],
    ["0,0 319,0 319,35 0,29","319,143 210,131 180,182 224,223 319,237","0,298 319,298 319,319 0,319"],
    ["0,165 89,151 88,204 0,235","319,142 222,150 195,209 261,255 319,246"],
]


def read_labels(path):
    sources = {}
    source = None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("===== BEGIN SOURCE: "):
            source = line.split()[3]
            if source.endswith(".pdf"):
                break
            sources[source] = {}
        match = re.match(r"^<f72r([12])\.(\d+),.Lz>\s*(?:<![^>]+>)?(.*)$", line)
        if match:
            panel, locus, spelling = match.groups()
            sources[source][int(panel), int(locus)] = spelling.strip()
    for name, pairs in sources.items():
        taurus = {k:s for (p,k),s in pairs.items() if p==1}
        gemini = {k:s for (p,k),s in pairs.items() if p==2}
        assert (len(taurus), len(gemini)) == (15,29)
        print(name, "literal pairs", [(a,b,taurus[a]) for a in taurus for b in gemini
                                       if taurus[a] == gemini[b]])
        print("Taurus .8, .16 / Gemini .7-.12", taurus[8], taurus[16],
              "/", *(gemini[b] for b in range(7,13)))
    return sources


def table(sources):
    z = sources["ZL3b-n.txt"]
    with open("gemini_widths.csv","w",newline="",encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow("figure,plate,raw_x,raw_y,clockwise_deg,locus,ZL,EVA_letters,head_u,lo_u,hi_u,ink_left_u,ink_right_u,gap_deg,ink_deg,head_to_next_deg".split(","))
        for i, (center, endpoints) in enumerate(zip(CENTERS,TRACE)):
            h,left,right,l,r = endpoints
            n = None if i == 13 else (i+7 if i<13 else i+6)
            title = f"f72r2.{n}" if n else ""
            label = z[2,n] if n else ""
            next_h = TRACE[i+1][0] if i < 15 else TRACE[0][0]+4500
            degrees = lambda w: round(w*360/4500, 1)
            out.writerow([i+1,*center,title,label,len(re.sub("[^a-z]","",label)) or "",
                          *endpoints,degrees(right-left),degrees(r-l) if l else "",
                          degrees(next_h-h)])


def photographs(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=="c52444f1f8eead5b08080ec442979259542500cbb2ace7e2d75204111a7c360c"
    def im(*args):
        run(["magick",*map(str,args)],check=True)
    im(path,"-crop","920x600+3185+1410","+repage","-rotate",180,"-quality",95,"taurus_pair.jpg")
    im(path,"-crop","1650x840+4320+515","+repage","-quality",95,"gemini_arc.jpg")
    with TemporaryDirectory() as tmp:
        d = Path(tmp)
        # Rotate crops to place the centre of the wheel roughly below each figure.
        panels = []
        parts = [path,"-crop","2300x2420+3950+145","+repage","-write","mpr:img"]
        for letter,x,y,angle in CENTERS:
            parts.extend(["(","mpr:img","-gravity","northwest","-crop",
                          f"560x560+{x-3950-280}+{y-145-280}","+repage","-gravity",
                          "center","-rotate",angle,"+repage","-gravity","center",
                          "-crop","320x320+0+0","+repage","-write",d/(letter+".png"),
                          "+delete",")"])
        im(*parts,"null:")
        for (letter,*_),mask in zip(CENTERS,MASKS):
            panel = d/(letter+"_mask.png")
            im(d/(letter+".png"),"-fill","white","-stroke","none","-draw",
               " ".join("polygon "+p for p in mask),"-background","white","-gravity",
               "south","-splice","0x29","-font","Helvetica","-pointsize",18,
               "-fill","black","-annotate","+0+4",letter,panel)
            panels.append(panel)
        im("montage",*sorted(panels),"-tile","4x4","-geometry","+6+6","plate.png")
        im(path,"-crop","2150x2150+4083+325","+repage","-define","distort:scale=4",
           "+distort","DePolar","900,520 1075,1075 -100,260","+repage","-flip",
           "-flop","-resize","4500x380!",d/"trace.png")
        ticks = " ".join(f"line {u},12 {u},355" for u in range(0,4500,50))
        nums = " ".join(f"text {u},13 '{u}' text {u},375 '{u}'" for u in range(0,4500,50))
        im(d/"trace.png","-fill","none","-stroke","#00779D69","-draw",ticks,
           "-stroke","#AC002180","-draw","line 0,200 4500,200 line 0,220 4500,220",
           "-stroke","none","-font","Helvetica","-pointsize",13,"-fill","#00465C",
           "-draw",nums,"-crop","1500x380","+repage","-append","-quality",94,"trace.jpg")


if __name__=="__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pack",type=Path)
    ap.add_argument("--photo",type=Path)
    args = ap.parse_args()
    table(read_labels(args.pack))
    if args.photo:
        photographs(args.photo)

