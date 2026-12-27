from plates import *
def guide(b,c,x,k):
    r=b.crop((x-160,c-126,x+190,c+127))
    d=ImageDraw.Draw(r)
    for i in range(-150,190,25):
        j=i+160
        d.line((j,50,j,57),fill='white')
        d.line((j,195,j,202),fill='white')
        if i%50==0: d.text((j,60),str(x+i),font=font(12),anchor='mt')
    d.text((170,126),k,font=font(16),anchor='mm')
    return r
if __name__=='__main__':
    panels={}
    bands=read('bands.csv')
    for p,im,m in pages():
        rr=[r for r in read('prospects.csv') if r['page']==p]
        if not rr:continue
        b=mask(im,[int(v['y']) for v in bands if v['page']==p])
        for r in rr:
            i=int(r['index'])
            out=panels.setdefault((i-1)//24,Image.new('RGB',(1430,1540),'white'))
            out.paste(guide(b,int(r['y']),int(r['x0']),str(i)+' '+p+' '+r['y']),(((i-1)%4)*357,((i-1)%24//4)*256))
    for j,v in panels.items():v.crop((0,0,1430,1540 if j<2 else 253)).save('screen/guide'+str(j)+'.jpg',quality=92)
