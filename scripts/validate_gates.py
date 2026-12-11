#!/usr/bin/env python3
"""Check evidence manifest structure, local file digests, and gate status. Does not judge semantic truth."""
import argparse, hashlib, json, re, sys
from pathlib import Path
RULES=json.loads((Path(__file__).resolve().parents[1]/'references/rules.json').read_text(encoding='utf-8'))
GATES=[f'G{i}' for i in range(7)]
MODES={'concept','prototype','implementation','audit','release'}
STATUS={'PASS','FAIL','BLOCKED','N/A'}
def nonblank(v):return isinstance(v,str) and bool(v.strip())
def finding_notices(m,through='G6'):
 """Show all open findings, including future-gate blockers. Never imply closure."""
 if not isinstance(m,dict) or not isinstance(m.get('findings'),list):return []
 notices=[]
 for f in m['findings']:
  if not isinstance(f,dict) or f.get('status')!='OPEN':continue
  gate=f.get('blocking_gate')
  state='BLOCKS NOW' if gate not in GATES or f.get('severity')=='critical' or int(gate[1])<=int(through[1]) else 'OPEN — BLOCKS '+gate
  notices.append(f"{state}: {f.get('id')} | blocking_gate={gate!r} | {f.get('description')}")
 return notices

def validate(m,base,through='G6'):
 errors=[]; base=base.resolve(); limit=int(through[1]);
 if not isinstance(m,dict):return ['Manifest must be an object']
 def require(ok,msg):
  if not ok:errors.append(msg)
 def evidence(e,label,mode):
  if not isinstance(e,dict):errors.append(label+': evidence must be object');return
  for k in ['path','sha256','source','expected','actual','environment','test_id','revision','kind']:
   require(nonblank(e.get(k)),label+': missing '+k)
  require(e.get('kind') in ['analysis','simulation','real','review'],label+': invalid evidence kind')
  require(e.get('revision')==m.get('revision'),label+': stale evidence revision')
  if nonblank(e.get('path')):
   path=(base/e['path']).resolve()
   if Path(e['path']).is_absolute() or not path.is_relative_to(base):errors.append(label+': path escapes evidence folder')
   elif not path.is_file():errors.append(label+': missing evidence file '+e['path'])
   elif hashlib.sha256(path.read_bytes()).hexdigest()!=e.get('sha256'):errors.append(label+': digest mismatch')
 def record(rec,label,gate=False):
  if not isinstance(rec,dict):errors.append(label+': missing record');return
  s=rec.get('status');require(s in STATUS,label+': invalid status')
  if s=='PASS':
   es=rec.get('evidence');require(isinstance(es,list) and len(es)>0,label+': PASS requires evidence')
   if isinstance(es,list):
    for e in es:evidence(e,label,m.get('mode'))
  elif s=='N/A' and not gate:require(nonblank(rec.get('reason')) and len(rec['reason'].strip())>=12,label+': N/A needs scope justification')
  else:errors.append(label+': '+str(s)+' prevents acceptance')
  if gate:require(s!='N/A',label+': gate cannot be N/A')
 require(m.get('standard')=='UX-001' and m.get('version')=='3.1.0','wrong standard/version')
 require(m.get('mode') in MODES,'invalid mode');require(nonblank(m.get('revision')),'missing revision');require(nonblank(m.get('scope')),'missing scope')
 gates=m.get('gates',{});rules=m.get('rules',{});
 if not isinstance(gates,dict) or not isinstance(rules,dict):return errors+['gates/rules must be objects']
 require(set(gates)==set(GATES),'missing or unknown gate IDs');require(set(rules)==set(RULES),'missing or unknown rule IDs')
 for g in GATES[:limit+1]:record(gates.get(g),g,True)
 for r,g in RULES.items():
  if int(g[1])<=limit:record(rules.get(r),r)
 # Core process rules cannot be waived as N/A.
 for r in ['CORE-01','PF-01','PF-02','PF-03','PF-06','PF-22','PF-24','PF-25','PF-26','PF-27','GOV-01','GOV-03','PF-28','PF-29']:
  if int(RULES[r][1])<=limit and isinstance(rules.get(r),dict):require(rules[r].get('status')!='N/A',r+': core rule cannot be N/A')
 findings=m.get('findings');require(isinstance(findings,list),'findings must be list')
 if isinstance(findings,list):
  seen=set()
  for f in findings:
   if not isinstance(f,dict):errors.append('malformed finding');continue
   require(f.get('status') in ['OPEN','CLOSED'],'invalid finding status')
   require(nonblank(f.get('id')) and nonblank(f.get('description')),'finding lacks ID/description')
   fid=f.get('id')
   if nonblank(fid):
    require(fid not in seen,'duplicate finding ID: '+fid)
    seen.add(fid)
   if 'severity' in f:require(f['severity'] in ['critical','high','medium','low'],'invalid finding severity: '+str(fid))
   if f.get('status')!='CLOSED':
    blocking=f.get('blocking_gate')
    require(blocking in GATES,'finding '+str(fid)+': valid blocking_gate required (G0-G6)')
    if f.get('severity')=='critical':
     require(blocking=='G0','critical finding '+str(fid)+': blocking_gate must be G0')
     errors.append('unresolved critical finding: '+str(fid))
    elif blocking in GATES and int(blocking[1])<=limit:errors.append('unresolved finding: '+str(fid))
   else:
    es=f.get('evidence');require(isinstance(es,list) and bool(es),'closed finding lacks evidence')
    if isinstance(es,list):
     for e in es:evidence(e,'finding '+str(f.get('id')),m.get('mode'))
 if limit==6:
  review=m.get('review');require(isinstance(review,dict),'missing review')
  if isinstance(review,dict):
   require(review.get('kind') in ['independent','same-agent'],'review pending');require(nonblank(review.get('reviewer')),'missing reviewer')
   if review.get('kind')=='same-agent':require(nonblank(review.get('limitations')),'disclose same-agent limitations')
  if m.get('mode')=='release':
   for r in ['QG-01','QG-04','QG-07']:
    rec=rules.get(r,{})
    require(isinstance(rec,dict) and rec.get('status')=='PASS' and any(isinstance(e,dict) and e.get('kind')=='real' for e in rec.get('evidence',[]) or []),r+': release requires real evidence')
   a=m.get('release_authorization');require(isinstance(a,dict) and nonblank(a.get('approver')) and nonblank(a.get('date')),'release authorization missing')
 return errors

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('manifest',type=Path);p.add_argument('--through',choices=GATES,default='G6');a=p.parse_args()
 try:
  m=json.loads(a.manifest.read_text(encoding='utf-8'))
  errors=validate(m,a.manifest.parent,a.through)
  for notice in finding_notices(m,a.through):print('FINDING: '+notice)
 except (OSError,ValueError,TypeError,KeyError,AttributeError) as e:errors=[f'Invalid manifest: {e}']
 if errors:
  print('\n'.join('BLOCK: '+x for x in errors));return 1
 print('STRUCTURAL CHECK PASSED through '+a.through+'; semantic correctness, accessibility and release readiness are NOT certified.');return 0
if __name__=='__main__':sys.exit(main())
