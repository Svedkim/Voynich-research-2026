"""Read saved stage 7 comparisons only. Python 3.10+, archives.csv beside script.
Arguments A.zip B.zip C.zip D.zip, in that order. CSV to stdout.
No changes to the experimental records or their reporting precedence.
"""
import csv
import hashlib
import json
from pathlib import Path
import sys
from zipfile import ZipFile

if len(sys.argv) != 5 or not __debug__:
    raise SystemExit("Run python3 extract_stage7.py A.zip B.zip C.zip D.zip")
with Path(__file__).with_name("archives.csv").open() as handle:
    hashes = {r['alias']: r['sha256'] for r in csv.DictReader(handle)}
paths = dict(zip('ABCD', map(Path, sys.argv[1:])))
for label, path in paths.items():
    assert hashlib.sha256(path.read_bytes()).hexdigest() == hashes[label+'.zip']

def read(stage, suffix):
    with ZipFile(paths[stage]) as z:
        name, = [p for p in z.namelist() if p.endswith(suffix)]
        return json.loads(z.read(name))

w = csv.writer(sys.stdout, lineterminator='\n')
w.writerow(['stage','comparison','metric','ZL','RF','status','length_only',
            'holdout_sufficiency_numeric','holdout_necessity_numeric','necessity_delta_MRR','necessity_Holm_p'])
def emit(stage, name, metric, zl, rf, status, length='', extra=('',)*4):
    w.writerow([stage,name,metric,zl,rf,status,length,*extra])

a = read('A','bifolio_identity_synthesis_v0.1.json')['hypothesis_outcomes']
for h, name, field, metric in [('7A-H1','Section transfer','results','balanced_accuracy'),
                               ('7A-H2','Bifolio replication','replication','MRR')]:
    x = a[h][field]
    emit(h,name,metric,x['ZL'][metric],x['RF'][metric],a[h]['status'],x['LENGTH_ONLY'][metric])
x = a['7A-H3']['discovery']
emit('7A-H3','Page discovery','MRR',x['ZL_MRR'],x['RF_MRR'],a['7A-H3']['status'],x['LENGTH_ONLY_MRR'])

b = read('B','one_shot_replication_results_v0.1.json')
fix = read('B','gate_precedence_and_reporting_clarification_addendum_v0.1.json')
final = read('B','final_mechanism_synthesis_v0.1.1.json')
h = b['H0_raw_signature_replication']
assert h['passed'] is final['H0_passed'] is False
assert final['formal_decision'] == b['stage7b_final_decision'] == fix['frozen_H0_outcome']['formal_failure_decision']
gain = h['RAW_ZL_MRR'] - h['LENGTH_ONLY_MRR']
assert abs(gain-h['RAW_minus_LENGTH_MRR']) < 1e-12 and gain < fix['frozen_H0_outcome']['required_RAW_minus_LENGTH_ONLY_MRR']
emit('7B-H0','RAW','MRR',h['RAW_ZL_MRR'],h['RAW_RF_MRR'],final['formal_decision'],h['LENGTH_ONLY_MRR'])
for label, v in b['carrier_tournament_replication'].items():
    status = final['formal_carrier_status'][label]
    assert status.startswith('INACTIVE')
    emit('7B',v['model'],'MRR',v['replication_MRR'],'',status,
         extra=[v[k] for k in ['replication_sufficiency_pass','replication_necessity_pass',
                               'necessity_delta_MRR','necessity_holm_p']])
j = b['H6_joint_and_residual']
assert not j['formally_activated']
for name, value in [('Joint',j['MECHANISM_FULL_MRR']),('Residual',j['residual_metrics']['macro_MRR'])]:
    emit('7B-H6',name,'MRR',value,'',final['H6_status'])

c = read('C','7c3_inference_results_v0.1.json')['macro_equal_stratum_results']
assert read('C','7c3_gate_evaluation_v0.1.json')['joint_decision']['key']=='H1_fail_H2_pass'
for s in c.values():
    assert abs(s['actual_accuracy']-s['shuffled_accuracy']-s['actual_minus_shuffled_accuracy']) < 1e-12
for key, status in [('actual_accuracy','H1 failed'), ('shuffled_accuracy','Control'),
                    ('actual_minus_shuffled_accuracy','H1 failed'), ('inventory_accuracy','H2 passed'),
                    ('family_inventory_accuracy','Secondary')]:
    emit('7C',key,'difference' if 'minus' in key else 'query accuracy',c['ZL'][key],c['RF'][key],status)

d = read('D','7d3_inference_results_v0.1.json')
gates = read('D','7d3_gate_evaluation_v0.1.json')['H1']
assert not gates['overall_pass']
for key,v in d['aggregations'].items():
    status = 'Inactive'
    if key in gates['arms']:
        failed = [g for g, ok in gates['arms'][key]['gates'].items() if not ok]
        assert failed == ['ZL_macro_accuracy_at_least_0.58']
        status = 'H1 practical gate missed'
    emit('7D',key,'mean feature win',v['ZL']['macro_accuracy'],v['RF']['macro_accuracy'],status)
