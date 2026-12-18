import json, sys, runpy
sys.stdout.reconfigure(encoding='utf-8')
nb = json.load(open('ЛР10_завдання_студенту.ipynb', encoding='utf-8'))
C = runpy.run_path('_build/answers_static.py')['CELLS']
extra = runpy.run_path('_build/answers_text.py')['CELLS'] if len(sys.argv) > 1 else {}
C.update(extra)
for i, s in C.items():
    c = nb['cells'][i]; assert c['cell_type'] == 'code', i
    c['source'] = s.splitlines(True); c['outputs'] = []; c['execution_count'] = None
json.dump(nb, open('ЛР10_Корнілов_10.ipynb', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('built', sorted(C))
