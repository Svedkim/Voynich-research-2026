"""Metadata only. Attach distances, roles, comparison denominators and sham availability."""
import argparse, csv, io, json
from pathlib import Path
from roster import STEP, PACK, ROLES, source, native, paragraphs, follows

COORD = ('voynich_step5b_line_coordinates_v1.3.csv',
         '9e184f032edf25fad8d1c2d7e1a31cdf3c7bfb890e6cff5a9414857d1ebd7125')

def dump(out, name, rows):
    with (out/name).open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def step4b(root):
    # Only the published marginal histogram, never strings or row memberships.
    f,=root.glob('*voynich_step4b_token_types_v0.7*.csv')
    rows=csv.DictReader(io.StringIO(f.read_text(encoding='utf-8-sig')))
    a=[int(r['middle_count']) for r in rows]
    assert (len(a),sum(a),sum(i*i for i in a))==(8046,24085,2042669)
    return round(sum(a)**2/sum(i*i for i in a))

def shams(native_rows):
    # An internal sham needs ten consecutive clean lines with a real line
    # on either side in the SAME paragraph. It cannot recreate S and P.
    out=[]
    for page,rows in native_rows.items():
        for p in paragraphs(rows)[0]:
            for j in range(1,len(p)-10):
                rr=p[j:j+10]
                h=[x[0] for x in rr]
                if (any(len(x)!=1 for x in rr) or not follows(rows,h)
                    or any(k[-2:]!='P0' or rows[k]['drawing'] for k in h)
                    or any(k[-3] not in '+*' for k in h[1:])): continue
                out.append((page,h))
    return out

def run(root,out):
    assert step4b(root)==284
    counts={r['locus_id']:r['token_count'] for r in map(json.loads,source(root,STEP).splitlines())}
    tab=list(csv.DictReader(io.StringIO(source(root,COORD).decode('utf-8-sig'))))
    box={r['locus_id']:r for r in tab}
    assert len(box)==len(tab) and all(k in counts and k.split('.')[0]==v['page_id'] for k,v in box.items())
    zl=native(source(root,PACK),'ZL3b-n')
    ss=[]
    for pg,h in shams(zl):
        if not all(k in counts for k in h):continue
        m=[zl[pg][h[i]]['i'] for i in ROLES.values()]
        ss.append((pg,h,min(m)>=3 and max(m)-min(m)<=2))
    candidates=[]
    for r in csv.DictReader((out/'roster.csv').open()):
        if int(r['stage'])<4:continue
        n,t=int(r['old']),int(r['new'])
        m=[int(r[v+'_i']) for v in ROLES]
        assert min(m)>0
        lengths=min(m)>=3 and max(m)-min(m)<=2
        exact=n==t==6
        same=r['same']=='1'
        keys=[r['L'+str(j)] for j in range(10)]
        assert all(r[k+u]=='1' for k in ['ZL','IT','GC'] for u in ['_end','_start','_span'])
        assert all(r[k+'_drawings']=='0' for k in ['ZL','IT','GC','RF'])
        a=dict(id=r['id'],page=r['page'],bifolio=r['bifolio'],old=n,new=t,
               full_agreement=int(same),usable_lengths=int(lengths),
               raw_illustration=int(r['stage']=='5'),symmetric_roles=int(exact),
               primary=int(same and lengths and exact),
               exclusions='|'.join(k for k,ok in [('division',same),('length',lengths),('role',exact)] if not ok))
        for v,j,pos,size in zip(ROLES,ROLES.values(),[n-4,n-1,2,5],m):
            a[v]=keys[j]
            a[v+'_row']=pos
            a[v+'_usable']=size
        for j,label in enumerate(['AB','BC','CD']):
            a[label+'_opportunities']=m[j]*m[j+1]
            a[label+'_between_tokens']=sum(counts[k] for k in keys[3*j+1:3*j+3])
        inside=sum(k in box for k in keys)
        a['boxes']=inside
        a.update(AB_dy='',BC_dy='',CD_dy='',dy_ratio='',all_increasing='',min_confidence='')
        if inside==10:
            b=[box[k] for k in keys]
            y=[float(z['bbox_y_original_px'])+float(z['bbox_height_original_px'])/2 for z in b]
            dx=[y[j+3]-y[j] for j in [0,3,6]]
            a.update(AB_dy=round(dx[0],4),BC_dy=round(dx[1],4),CD_dy=round(dx[2],4),
                     dy_ratio=round(2*dx[1]/(dx[0]+dx[2]),6),
                     all_increasing=int(all(u<v for u,v in zip(y,y[1:]))),
                     min_confidence=min(float(z['line_confidence']) for z in b))
        available=[h for pg,h,ok in ss if pg==r['page'] and ok and not set(h).intersection(keys)]
        a['other_shams_on_page']=len(available)
        a['sham_cut_before']='|'.join(h[5].split(',')[0] for h in available)
        candidates.append(a)
    dump(out,'comparisons.csv',candidates)
    dump(out,'eligible.csv',[a for a in candidates if a['primary']])
    for name,sel in [
        ('all',lambda a:True),('illustrative', lambda a:a['raw_illustration']),
        ('usable',lambda a:a['usable_lengths']),('agreed',lambda a:a['full_agreement']),
        ('both',lambda a:a['usable_lengths'] and a['full_agreement']),
        ('6x6',lambda a:a['symmetric_roles']),('primary',lambda a:a['primary'])]:
        s=[a for a in candidates if sel(a)]
        print(name,len(s),len(set(a['page'] for a in s)),len(set(a['bifolio'] for a in s)),
              'boxes',sum(a['boxes']==10 for a in s),'with shams',sum(bool(a['other_shams_on_page']) for a in s))

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source_dir',type=Path)
    cli.add_argument('output_dir',type=Path)
    args=cli.parse_args()
    run(args.source_dir,args.output_dir)

