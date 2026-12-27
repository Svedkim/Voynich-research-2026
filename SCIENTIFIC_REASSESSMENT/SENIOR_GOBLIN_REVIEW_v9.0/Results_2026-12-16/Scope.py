
"""Supply the uncompressed v9.0 JSON and an output directory. Index search only."""
import re,sys,csv,json,hashlib
from pathlib import Path
p,out=map(Path,sys.argv[1:])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='8261f56629d07811b8d8e06f9d20e85a786f345226e8d5189356b94c6d2bd979'
d=json.loads(p.read_bytes());g=d['evidence_dependency_graph_v0_21']
q=d['scientific_question_reconciliation_v1_3']
c=d['senior_open_scientific_reconnaissance_v1_0']['claims']
iv=d['senior_independent_reassessment_before_v9_0_v1_0']['claims']
assert set(c)==set(iv)
def write(fn,header,rows):
 with (out/fn).open('w') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
expr=r'\bf(?:90v1\.[345]|93v\.[23]|23r\.[89]|26r\.[789]|104r\.[12]|106r\.3[67]|77v\.(?:33|39)|35v\.16|84r\.22)(?![0-9])'
def scan(obj):return ' '.join(sorted(set(re.findall(expr,json.dumps(obj,ensure_ascii=False)))))
write('RootScreen.csv',['root','literal_locus_strings'],((k,scan(v)) for k,v in d.items()))
write('QuestionScreen.csv',['id','question','v9_related_claims','literal_locus_strings'],((k,v['question'],' '.join(v.get('related_reconnaissance_claims',[])),scan(v)) for k,v in q['records'].items()))
write('ClaimScreen.csv',['id','witness','previous_links','literal_locus_strings','assessment'],((k,v['witness'],' '.join(v['related_questions']),scan(v),v['review_judgment']) for k,v in c.items()))
write('Dependencies.csv',['from','to','type','implication'],((v['from'],v['to'],v['type'],v.get('dependence_implication',json.dumps(v))) for v in g['edges'] if re.search('BOUND-|MECH1-|RS-RS|RS-DP|SVR0-L06',v['from']+' '+v['to'])))
print(len(d),len(q['records']),len(c),len(g['edges']))
