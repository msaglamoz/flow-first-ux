#!/usr/bin/env python3
"""Create a fresh evidence manifest without overwriting files."""
import argparse,json
from pathlib import Path
from evidence_integrity import snapshot
p=argparse.ArgumentParser();p.add_argument('path',type=Path);p.add_argument('--mode',choices=['concept','prototype','implementation','audit','release'],required=True);p.add_argument('--project',type=Path);p.add_argument('--scope',default='');a=p.parse_args()
root=Path(__file__).resolve().parents[1];rules=json.loads((root/'references/rules.json').read_text(encoding='utf-8'))
m={'standard':'UX-001','version':'3.1.0','mode':a.mode,'revision':'','scope':'','gates':{f'G{i}':{'status':'BLOCKED','reason':'Not verified','evidence':[]} for i in range(7)},'rules':{r:{'status':'BLOCKED','reason':'Not verified','evidence':[]} for r in rules},'findings':[],'review':{'kind':'pending','reviewer':'','limitations':''},'release_authorization':None}
if a.project is not None:m['revision']=snapshot(a.project,a.path.resolve().parent)['revision']
m['scope']=a.scope
a.path.parent.mkdir(parents=True,exist_ok=True)
with a.path.open('x',encoding='utf-8') as f:json.dump(m,f,indent=2,ensure_ascii=False);f.write('\n')
print(a.path)
