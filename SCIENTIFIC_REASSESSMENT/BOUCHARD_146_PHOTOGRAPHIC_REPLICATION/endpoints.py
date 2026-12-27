"""Prepare blinded photographic contact sheets with absolute x coordinates, all dimensions in source pixels before resampling."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import csv
def make_sheets():
    rows=list(csv.DictReader(open("work/upper.csv")))
    font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
    font2=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",16)
    left=46
    height=110
    count=12
    previous=None
    for i,row in enumerate(rows):
        if i%count==0:
            out=Image.new("RGB",(left+1340,min(count,len(rows)-i)*height),(2,30,60))
            pen=ImageDraw.Draw(out)
        page=row["page"]
        if page!=previous:
            im=Image.open(next(Path("images").glob("MS408_"+page+"_*.tif"))).convert("RGB")
            previous=page
        y=int(float(row["top_y"]))
        x=int(float(row["start"]))
        h=i%count*height
        out.paste(im.crop((0,y-84,2680,y+84)).resize((1340,84),Image.Resampling.LANCZOS),(left,h))
        pen.text((left-4,h+42),str(i+1),"white",font=font2,anchor="rm")
        pen.polygon([(left+x//2-19,h+37),(left+x//2-5,h+42),(left+x//2-19,h+47)],"red")
        for a in range(0,2680,20):
            u=left+a//2
            col="white" if a%200==0 else "skyblue"
            major=a%100==0
            pen.line((u,h+84,u,h+92 if major else h+87),fill=col)
            if major:
                pen.text((u,h+93),str(a),col,font=font,anchor="mt")
        if (i+1)%count==0 or i==len(rows)-1:out.save(f"work/ep{i//count+1}.jpg",quality=94,subsampling=0)
if __name__=="__main__": make_sheets()

def details(*ids):
    rows=list(csv.DictReader(open("work/upper.csv")))
    out=Image.new("RGB",(1340,len(ids)*192))
    for j,i in enumerate(ids):
        row=rows[i-1]
        im=Image.open(next(Path("images").glob("MS408_"+row["page"]+"_*.tif"))).convert("RGB")
        y=int(float(row["top_y"]))
        x=int(float(row["start"]))
        a=im.crop((0,y-180,2680,y+180)).resize((1340,180),Image.Resampling.LANCZOS)
        d=ImageDraw.Draw(a)
        d.polygon([(x//2-19,85),(x//2-5,90),(x//2-19,95)],"red")
        out.paste(a,(0,j*192))
    out.save("work/epdetail.jpg",quality=96)

def verify_annotations():
    """Recheck transcribed values on extracts retaining the nearest writing above and below."""
    outputs=list(csv.DictReader(open("results/endpoints.csv")))
    font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",13)
    for j in range(0,len(outputs),64):
        out=Image.new("RGB",(1440,16*90))
        d=ImageDraw.Draw(out)
        for i in range(j,min(j+64,len(outputs))):
            if not outputs[i]["end_read"]:continue
            x=int(outputs[i]["end_read"])//2+46
            h=i%12*110
            a=Image.open(f"work/ep{i//12+1}.jpg").crop((x-180,h,x+180,h+84))
            u=(i%4)*360;v=(i%64//4)*90
            out.paste(a,(u,v))
            d.rectangle((u,v,u+32,v+18),fill="black")
            d.text((u+2,v),str(i+1),"white",font=font)
            for t in range(0,84,5):
                d.line((u+180,v+t,u+180,v+t+1),fill="red")
        out.save(f"work/epverify{j}.jpg",quality=97,subsampling=0)
