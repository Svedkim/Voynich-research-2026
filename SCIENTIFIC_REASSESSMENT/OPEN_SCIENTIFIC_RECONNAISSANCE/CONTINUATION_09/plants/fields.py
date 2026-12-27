"""Report literal qokeees positions in the project pack's four EVA readings."""
import re,csv,sys
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow('reading locus run run_count position_dots position_dots_or_commas position_whole_row_dots run_text'.split())
n=-1
for line in open(sys.argv[1],encoding='utf-8-sig'):
    if line.startswith('#=IVTFF '): n+=1
    if 'qokeees' not in line or not line.startswith('<'): continue
    locus,row=line.strip().split('>',1)
    runs=row.strip().split('<->')
    for i,run in enumerate(runs):
        if 'qokeees' in run:
            def rank(s,pat): return re.split(pat,s).index('qokeees')+1
            w.writerow([['ZL','RF expanded','RF reduced','GC','IT'][n],locus[1:].split(',')[0],i+1,len(runs),rank(run,r'\.'),rank(run,r'[.,]'),rank(row.strip().replace('<->','.'),r'\.'),run])
