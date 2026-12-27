p='hands_driver.py'
s=open(p).read()
old="            'drawing_marked_joins': marked}"
new="            'drawing_marked_joins': marked,\n            'ordinary_within_line_joins': toks - len(cell_recs) - marked}"
assert s.count(old)==1; s=s.replace(old,new)
old="                         'training_sections': dict(Counter(r['section'] for r in tr)),"
new=old+"\n                         'training_ordinary_within_line_joins': sum(\n                             len(r['tokens']) - 1 - len(r.get('marked') or []) for r in tr),\n                         'training_line_joins_volume_def': line_joins_volume(tr),"
assert s.count(old)==1; s=s.replace(old,new)
open(p,'w').write(s)
