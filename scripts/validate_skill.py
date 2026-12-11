#!/usr/bin/env python3
import json,re,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1];s=(root/'SKILL.md').read_text(encoding='utf-8');errors=[]
if not s.startswith('---\n'):errors.append('missing frontmatter')
try:
 front=s.split('---',2)[1];name=re.search(r'^name: ([a-z0-9-]+)$',front,re.M).group(1);assert name==root.name and len(name)<=64 and not name.startswith('-') and not name.endswith('-') and '--' not in name
 desc=re.search(r'^description: >-\n((?:  .+\n)+)',front,re.M).group(1).strip();assert 0<len(desc)<=1024
except (AttributeError,AssertionError,IndexError):errors.append('bad name/description')
for p in re.findall(r'\]\(([^)]+)\)',s):
 if not (root/p).is_file():errors.append('missing reference '+p)
ids=set(json.loads((root/'references/rules.json').read_text(encoding='utf-8')))
for file in ['references/ux-001-standard.tr.md','references/standard.en.md']:
 found=set(re.findall(r'\b(?:CORE|PF|VIS|UI|FLOW|RES|PLAT|A11Y|DATA|DOC|QG|GOV|PRIV)-\d{2}\b',(root/file).read_text(encoding='utf-8')))
 if ids!=found:errors.append(file+': ID mismatch '+str(ids^found))
print('\n'.join(errors) if errors else f'PASS: local format, references and {len(ids)} rule IDs in both languages');sys.exit(bool(errors))
