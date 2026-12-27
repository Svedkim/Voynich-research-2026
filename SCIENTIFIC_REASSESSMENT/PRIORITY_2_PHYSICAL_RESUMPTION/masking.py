"""Audit visibility of REGISTERED rectangles. Does not certify biological ink extents."""
from plates import *
def audit():
    src={v['page']:v for v in read('sources.csv')}
    rows=read('key.csv')
    out=[]
    for r in rows:
        page=r['page']; w=int(src[page]['width'])
        x=int(r['curtain']); y=int(r['y'])
        # Unmasked guide pixels are outside +/-76 or left of the original curtain.
        assert x>=int(.32*w)
        overlapping=0;area=0
        for o in rows:
            if o['page']!=page or o==r:continue
            yy=int(o['y']);xx=int(o['curtain'])
            if abs(y-yy)<=150+76:overlapping+=1
            # Intersection with the other panel's one reopened rectangle.
            area+=max(0,min(y+77,yy+77)-max(y-76,yy-76))*max(0,xx-max(x,xx-400))
        out.append(dict(id=r['id'],panel=r['panel'],page=page,x_from=x,y_from=y-76,y_through=y+76,
                        overlapping_vertical_crops=overlapping,reopened_pixels_other_panels=area))
    write('masking.csv',out)
    print('Directed crop overlaps:',sum(r['overlapping_vertical_crops'] for r in out))
    assert sum(r['reopened_pixels_other_panels'] for r in out)==0
if __name__=='__main__':audit()
