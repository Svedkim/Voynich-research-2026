"""Extract 18 archived BND cells and diagnostics. Python 3.9+, stdout CSV."""
import csv
import hashlib
import json
import sys
from zipfile import ZipFile

with ZipFile(sys.argv[1]) as z:
    for line in z.read('voynich_phaseB_release_hashes_v0.4.1.sha256').decode().splitlines():
        h, name = line.split(maxsplit=1)
        assert hashlib.sha256(z.read(name)).hexdigest() == h, name
    results = json.loads(z.read('voynich_phaseB_core_robustness_results_v0.4.1.json'))

rows = []
for ep in ('BND1', 'BND4-S', 'BND3'):
    summary = results['endpoint_synthesis'][ep]
    for source in ('ZL', 'RF'):
        for policy in ('STRICT', 'PERMISSIVE', 'AMBIGUOUS_LOCUS_EXCLUSION'):
            view = source + '_' + policy
            v = results['views'][view]['endpoints'][ep]
            saved = summary['view_metrics'][view]
            assert v['executable'] and all(v[k] == value for k, value in saved.items())
            ratio = summary['classification_detail']['effect_retention_ratios'][view]
            row = dict(endpoint=ep, view=view, classification=summary['stability_label'],
                       executable=v['executable'], superiority=v['metric'], **v['attrition'],
                       retention_above_half_vs_ZL_strict=ratio)
            for level in ('bifolio', 'quire', 'section_hand', 'page'):
                c = v['clusters'][level]
                low, high = c['bootstrap_ci95']
                d = v['leaveout'][level]
                for k, x in dict(n=c['clusters'], mean=c['mean_cluster_effect'],
                                 lo95=low, hi95=high, deletions=d['groups_evaluated'],
                                 deletion_min=d['minimum'], deletion_max=d['maximum'],
                                 reversals=' / '.join(d['reversals'])).items():
                    row[level + '_' + k] = x
            assert abs(row['bifolio_mean'] - row['superiority']) < 1e-12
            rows.append(row)
writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator='\n')
writer.writeheader()
writer.writerows(rows)
