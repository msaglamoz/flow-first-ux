#!/usr/bin/env python3
"""Run trusted project test commands and check declared gate/rule/entity coverage.
Only execute a reviewed plan in an authorized test workspace. Not a semantic oracle.
"""
import argparse, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path
RULES=json.loads((Path(__file__).resolve().parents[1]/'references/rules.json').read_text())
GATES=[f'G{i}' for i in range(7)]
CHECKS={'task':('end-to-end','negative'), 'transition':('success','guard','error','cancel','retry','late-duplicate'), 'screen':('render','states','accessibility'), 'action':('behavior','availability','data-feedback-focus'), 'component':('states','accessibility'), 'platform':('native-layout','accessibility'), 'wcag':('criterion',)}
ID=re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.-]{0,79}$')
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def load(path):return json.loads(path.read_text(encoding='utf-8'))
def save(path,obj):path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def validstr(x):return isinstance(x,str) and bool(x.strip())
def obligations(plan,manifest):
    o={g:g for g in GATES};o.update({r:g for r,g in RULES.items() if manifest['rules'][r]['status']!='N/A'})
    for kind,checks in CHECKS.items():
        for item in plan['inventory'].get(kind,[]):
            for check in checks:o[f'{kind}:{item["id"]}:{check}']='G6'
    return o

def check_plan(plan,manifest):
    errs=[]
    def req(v,msg):
        if not v:errs.append(msg)
    req(plan.get('revision')==manifest.get('revision') and validstr(plan.get('revision')),'plan revision mismatch')
    req(plan.get('mode')==manifest.get('mode'),'plan mode mismatch')
    req(plan.get('risk') in ('low','medium','high'),'risk not classified')
    req(validstr(plan.get('risk_reason')),'risk rationale missing')
    req(validstr(plan.get('preparer')),'preparer missing')
    inv=plan['inventory'];req(set(inv)==set(CHECKS),'inventory categories missing or unknown')
    req(isinstance(plan.get('inventory_source'),str) and bool(plan['inventory_source'].strip()),'inventory source missing')
    for kind in CHECKS:
        items=inv.get(kind,[]);ids=[x['id'] for x in items]
        req(len(ids)==len(set(ids)),f'{kind}: duplicate ID')
        req(all(ID.fullmatch(x) for x in ids),f'{kind}: invalid ID')
        req(all(validstr(x.get('source')) for x in items),f'{kind}: source missing')
        if not items:req(validstr(plan.get('empty_inventory_reasons',{}).get(kind)),f'{kind}: empty inventory unjustified')
    req(bool(inv.get('task')),'at least one task required')
    cases=plan['cases'];ids=[c['id'] for c in cases];req(len(ids)==len(set(ids)) and all(ID.fullmatch(x) for x in ids),'invalid/duplicate test IDs')
    ob=obligations(plan,manifest);covered=set()
    for c in cases:
        label=c['id'];targets=c['covers'];req(bool(targets) and set(targets)<=set(ob),label+': invalid coverage')
        req(c.get('gate') in GATES,label+': invalid gate')
        req(all(ob.get(t)==c.get('gate') for t in targets),label+': coverage assigned to wrong gate')
        req(c.get('method') in ('command','manual','review','na'),label+': invalid method')
        for k in ('source','scenario','expected'):req(validstr(c.get(k)),label+': missing '+k)
        if c.get('method')=='command':
            req(isinstance(c.get('argv'),list) and bool(c['argv']) and all(validstr(x) for x in c['argv']),label+': argv missing')
            req(validstr(c.get('assertion')),label+': assertion reference missing')
            req(c.get('kind') in ('real','simulation','analysis'),label+': command evidence kind missing')
            if plan['mode']=='release' and any(':' in t for t in targets):req(c.get('kind')=='real',label+': release runtime commands require real environment')
        if c.get('method')=='review':req(not any(':' in t for t in targets),label+': runtime coverage cannot be review-only')
        if c.get('method')=='na':req(all(':' in t for t in targets) and validstr(c.get('reason')),label+': N/A requires specific scenario rationale; gate/rule cannot be waived here')
        if c.get('method')=='na':req(not any(t.startswith(('task:','screen:','action:','component:','platform:','wcag:')) or t.endswith((':success',':guard')) for t in targets),label+': core entity test cannot be N/A')
        covered.update(targets)
    req(covered==set(ob),'uncovered obligations: '+', '.join(sorted(set(ob)-covered)))
    return errs

def run(planfile,manifestfile,project,out,gate):
    plan=load(planfile);m=load(manifestfile);errs=check_plan(plan,m)
    if errs:raise ValueError('\n'.join(errs))
    out.mkdir(parents=True,exist_ok=False);rows=[]
    for c in plan['cases']:
        if c['gate']!=gate or c['method']!='command':continue
        log=out/(c['id']+'.log');start=time.time();code=None
        try:
            with log.open('wb') as f:
                proc=subprocess.run(c['argv'],cwd=project,stdout=f,stderr=subprocess.STDOUT,timeout=min(3600,max(1,int(c.get('timeout',120)))),shell=False,check=False)
            code=proc.returncode;status='PASS' if code==0 else 'FAIL'
        except (OSError,subprocess.TimeoutExpired) as ex:
            with log.open('ab') as f:f.write(('\n'+str(ex)).encode())
            status='BLOCKED'
        rows.append({'id':c['id'],'status':status,'exit_code':code,'argv':c['argv'],'duration_seconds':round(time.time()-start,3),'log':log.name,'sha256':digest(log)})
    save(out/'run.json',{'revision':plan['revision'],'plan_sha256':digest(planfile),'gate':gate,'environment':{'platform':sys.platform,'python':sys.version},'tests':rows})
    return rows

def check(planfile,manifestfile,results,through,approval=False):
    p=load(planfile);m=load(manifestfile);errs=check_plan(p,m);pd=digest(planfile);receipts={}
    limit=int(through[1]);cases={c['id']:c for c in p['cases']}
    for f in sorted(results.rglob('run.json')):
        run=load(f)
        if run.get('plan_sha256')!=pd or run.get('revision')!=p['revision']:continue
        for row in run['tests']:
            c=cases.get(row['id']);path=(f.parent/row['log']).resolve()
            if not c or c['gate']!=run['gate'] or c['method']!='command' or row['argv']!=c['argv'] or not path.is_relative_to(f.parent.resolve()) or not path.is_file() or digest(path)!=row['sha256']:
                errs.append('invalid command receipt '+row['id']);continue
            receipts.setdefault(row['id'],[]).append(row['status']=='PASS' and row['exit_code']==0)
    manual=load(results/'manual.json') if (results/'manual.json').is_file() else {}
    for c in cases.values():
        if int(c['gate'][1])>limit:continue
        if c['method']=='na':continue
        if c['method']=='command':
            if not receipts.get(c['id']) or not all(receipts[c['id']]):errs.append(c['id']+': missing or failed execution receipt')
        else:
            row=manual.get(c['id'],{});path=(results/row.get('artifact','')).resolve()
            if not (row.get('status')=='PASS' and row.get('revision')==p['revision'] and row.get('plan_sha256')==pd and all(validstr(row.get(k)) for k in ('actual','reviewer','environment','method_detail')) and path.is_relative_to(results.resolve()) and path.is_file() and digest(path)==row.get('sha256')):errs.append(c['id']+': manual/review evidence missing or failed')
            elif p['mode']=='release' and c['method']=='manual' and row.get('kind')!='real':errs.append(c['id']+': release needs real manual evidence')
    if approval or p['mode']=='release':
        a=load(results/'approvals.json') if (results/'approvals.json').is_file() else {}
        roles=lambda g: ['product-owner','business-rule-owner'] if g in GATES[:3] else (['design-owner']+(['product-owner'] if p['risk']=='high' else [])) if g in GATES[3:5] else ['test-owner']+(['security-owner','data-protection-owner'] if p['risk']=='high' else [])
        for g in GATES[:limit+1]:
            for role in roles(g):
                rows=[x for x in a.get(g,[]) if x.get('role')==role and x.get('decision')=='APPROVED' and x.get('revision')==p['revision'] and x.get('plan_sha256')==pd and x.get('actor_type')=='human' and all(validstr(x.get(k)) for k in ('name','date','approval_source')) and (p['risk']!='high' or x.get('name')!=p.get('preparer'))]
                if not rows:errs.append(g+': human approval pending for '+role)
        if limit==6 and p['risk']=='high' and m.get('review',{}).get('kind')!='independent':errs.append('high risk requires independent review')
    return errs

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('action',choices=['plan','run','check']);ap.add_argument('plan',type=Path);ap.add_argument('manifest',type=Path);ap.add_argument('--results',type=Path,default=Path('ux-evidence/results'));ap.add_argument('--project',type=Path,default=Path.cwd());ap.add_argument('--gate',choices=GATES,default='G6');ap.add_argument('--run-id');ap.add_argument('--approval',action='store_true');ap.add_argument('--execute-reviewed-plan',action='store_true');a=ap.parse_args()
    try:
        if a.action=='plan':errs=check_plan(load(a.plan),load(a.manifest))
        elif a.action=='run':
            if not a.execute_reviewed_plan or not a.run_id or not ID.fullmatch(a.run_id):raise ValueError('Explicit --execute-reviewed-plan and unique --run-id required; review all commands first')
            rows=run(a.plan,a.manifest,a.project,a.results/a.run_id,a.gate);errs=[r['id']+': '+r['status'] for r in rows if r['status']!='PASS'];print(f'Executed {len(rows)} command tests; manual and review tests remain separate.')
        else:errs=check(a.plan,a.manifest,a.results,a.gate,a.approval)
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:errs=[str(e)]
    print('\n'.join('BLOCK: '+e for e in errs) if errs else 'CHECK PASSED for declared scope; not semantic certification or authenticated approval.');return bool(errs)
if __name__=='__main__':sys.exit(main())
