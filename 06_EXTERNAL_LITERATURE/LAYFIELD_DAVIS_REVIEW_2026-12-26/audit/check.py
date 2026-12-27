"""Recheck the review with CPython 3.12, standard library. No manuscript files.
All numerical inputs come from L&D (2026) tables 3-8, 10, 14 and 15,
and the two centre scores in Davis's public comment, 7 December 2026.
Weights are explicit assumptions. Calculations do not redo LSA.
"""
import csv
from pathlib import Path
from math import factorial, isclose
from statistics import mean
out=Path(__file__).resolve().parent
def write(name, fields, values):
    with (out/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        for row in values:w.writerow([round(x,7) if type(x)==float else x for x in row])

# Same leaf C, current opening F, interior of physical sheet J, in thousandths.
# n counts eligible sheets, after dropping incomplete pairs. Only the Voynich
# final leaf loses its back in C. Missing- and sparse-page exclusions unknown.
series={
 'Aberdeen':([2,3,4,5,6,7,8,9,10,11,12],[3,2,3,4,4,4,4,4,4,3,4],
 [(512,349,300),(459,138,186),(461,339,160),(374,361,204),(480,401,81),
  (345,466,155),(380,456,280),(365,471,198),(483,361,237),(436,402,192),(443,480,264)],(428,398,207)),
 'Speculum':([1,3,4],[6,6,6],[(487,383,158),(373,413,318),(333,397,356)],(398,398,277)),
 'Voynich':([1,2,3,4,5,6,7,13,20],[4,3,4,4,4,4,4,5,6],
 [(266,246,399),(273,301,206),(276,268,394),(320,201,296),(403,339,430),
  (355,166,448),(326,138,336),(530,460,603),(568,438,600)],(383,298,433))}
items=[]; pooled=[]
for name,(ids,ns,values,ref) in series.items():
    weights=[]
    for q,n,(c,f,j) in zip(ids,ns,values,strict=True):
        wt=(2*n-int(q==20),2*n-1,n)
        weights.append(wt)
        items.append([name,q,n,c/1000,f/1000,j/1000,(j-f)/1000,*wt])
    for kind,wt,x,published in zip(('same_leaf','current','inside_sheet'),zip(*weights),zip(*values),ref,strict=True):
        est=sum(i*j for i,j in zip(wt,x))/sum(wt)/1000
        pooled.append([name,kind,sum(wt),est,published/1000,(est-published/1000)])
    print(name,'J > F:',sum(j>f for c,f,j in values),'of',len(ids),'mean J-F',mean(j-f for c,f,j in values)/1000)
write('quires','source quire assumed_n C F J J_minus_F weight_C weight_F weight_J',items)
write('totals','source measure assumed_count reconstructed published difference',pooled)
assert [round(x[3],3) for x in pooled[-3:]]==[.383,.298,.433]
for lo,hi in ((0,3),(3,7),(0,7)):
 print('Herbal',lo+1,hi,'to 6 decimals',tuple(round(mean(v)/1000,6) for v in zip(*series['Voynich'][2][lo:hi])))
# Central scores are approximate and are used only as a check. Worst-case
# bounds allow for three-decimal rounding and take the higher Q13 baseline.
centres=[];geometry=[];ranking=[]
for q,n,C,F,J,x,high,F2,second in [(13,5,.530,.460,.603,.620,.517,.461,.494),
                                   (20,6,.568,.438,.600,.720,.526,.438,None)]:
    def remove(j,f,s):
        return ((n*j-s)/(n-1),((2*n-1)*f-s)/(2*n-2))
    J0,F0=remove(J,F,x)
    a,b=remove(J-.0005,max(F,F2)+.0005,1.)
    alt=a-max(F,F2)-.0005
    centres.append([q,n,x,J0,F0,J0-F0,a-b,alt])
    # Counterexample from the three means. These are squared loadings of
    # orthogonal shared components. Distinct pages each use a private axis.
    base=((2*n-1)*F-J)/(2*n-2)
    parts=(base,C-base,J-C,1-J)
    assert min(parts)>=0 and isclose(sum(parts),1)
    assert isclose(sum(parts[:2]),C) and isclose(sum(parts[:3]),J)
    assert isclose((J+(2*n-2)*base)/(2*n-1),F)
    geometry.append([q,*parts])
    for rank,reported in enumerate([high]+([second] if second else []),1):
        all_open=(n*J+(n-1)*reported)/(2*n-1)
        # Use Table 14/15 reference F2 for published gain and partition.
        fixed_share=n*(J-F2)/((2*n-1)*(all_open-F2))
        # Alternative interpretation in which reported is already across all openings.
        implied=((2*n-1)*reported-n*J)/(n-1)
        threshold=((2*n-1)*F2-n*J)/(n-1)
        ranking.append([q,rank,factorial(n),F2,reported,100*(reported/F2-1),all_open,fixed_share,implied,threshold])
write('centres','quire n Davis_centre remaining_J remaining_F gap min_gap_if_shared min_gap_if_absent_from_F',centres)
write('illustration','quire common sheet interior_spread private',geometry)
write('denominators','quire rank n_orders current reported gain_percent all_if_reported_between fixed_share between_if_reported_all tie_current_threshold',ranking)
# Derive transitions ONLY for the three published proposals. No scoring,
# permutations, manuscript text or passage searching.
sequences={
 '13_first':[(77,82),(78,81),(75,84),(76,83),(79,80)],
 '13_second':[(76,83),(77,82),(79,80),(75,84),(78,81)],
 '20_first':[(105,114),(104,115),(106,113),(107,112),(108,111),(103,116)]}
def edges(order):
    pages=[str(i)+side for i in order for side in 'rv' if (i,side)!=(116,'v')]
    return list(zip(pages,pages[1:]))
trans=[]; summaries=[]; between={}
for name,seq in sequences.items():
    leaves=[x for pair in seq for x in pair]
    orig=edges(sorted(leaves)); new=edges(leaves)
    same=set(orig)&set(new)
    between[name]=set(new[3::4])
    for index,(u,v) in enumerate(new):
        kind=['leaf','interior','leaf','between'][index%4]
        trans.append([name,index+1,u,v,kind,int((u,v) in same)])
    summaries.append([name,len(orig),len(same),len(orig)-len(same),len(between[name])])
assert not between['13_first']&between['13_second']
assert [s[3] for s in summaries]==[8,8,10]
write('links','order sequence_number from_page to_page kind also_current',trans)
write('link_totals','order all_transitions kept changed between',summaries)
print('Q20 orders with terminal 116v:',factorial(5),'without:',factorial(6)-factorial(5))
