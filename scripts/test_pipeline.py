#!/usr/bin/env python3
"""Run trusted project test commands and check declared gate/rule/entity coverage.
Only execute a reviewed plan in an authorized test workspace. Not a semantic oracle.
"""
import argparse, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path
from xml.etree.ElementTree import ParseError
from evidence_integrity import snapshot, verify_inventory, verify_report, safe_env, inside
from validate_gates import validate
RULES=json.loads((Path(__file__).resolve().parents[1]/'references/rules.json').read_text())
GATES=[f'G{i}' for i in range(7)]
CHECKS={'task':('end-to-end','negative'), 'transition':('success','guard','error','cancel','retry','late-duplicate'), 'screen':('render','states','accessibility'), 'action':('behavior','availability','data-feedback-focus'), 'component':('states','accessibility'), 'state':('render','behavior','accessibility'), 'platform':('native-layout','accessibility'), 'wcag':('criterion',)}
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
            req(validstr(c.get('assertion')),label+': assertion description missing')
            req(validstr(c.get('assertion_path')) and isinstance(c.get('assertion_line'),int) and c['assertion_line']>0,label+': actual assertion file/line required')
            req(c.get('report_format') in ('junit','trx','axe-json','lighthouse-json'),label+': structured report format required')
            expected_tests=c.get('expected_tests')
            req(isinstance(expected_tests,list) and bool(expected_tests) and all(validstr(x) for x in expected_tests) and len(expected_tests)==len(set(expected_tests)),label+': expected unique test identities required')
            req(c.get('kind') in ('real','simulation','analysis'),label+': command evidence kind missing')
            if plan['mode']=='release' and any(':' in t for t in targets):req(c.get('kind')=='real',label+': release runtime commands require real environment')
        if c.get('method')=='review':req(not any(':' in t for t in targets),label+': runtime coverage cannot be review-only')
        if c.get('method')=='na':req(all(':' in t for t in targets) and validstr(c.get('reason')),label+': N/A requires specific scenario rationale; gate/rule cannot be waived here')
        if c.get('method')=='na':req(not any(t.startswith(('task:','screen:','action:','component:','state:','platform:','wcag:')) or t.endswith((':success',':guard')) for t in targets),label+': core entity test cannot be N/A')
        covered.update(targets)
    req(covered==set(ob),'uncovered obligations: '+', '.join(sorted(set(ob)-covered)))
    if plan['mode']=='release':
        for rule in ('QG-01','QG-02','QG-04','QG-06','QG-07','QG-08'):
            if rule not in ob:continue
            relevant=[c for c in cases if rule in c['covers']]
            req(any(c['method']=='manual' or (c['method']=='command' and c.get('kind')=='real') for c in relevant),rule+': real verification required')
        for rule in ('QG-04','QG-07'):
            req(any(rule in c['covers'] and c['method']=='manual' for c in cases),rule+': manual/user/device check required')
        if any(x.get('profile')=='web' for x in inv['platform']):
            req(any('QG-04' in c['covers'] and c['method']=='command' and c.get('kind')=='real' for c in cases),'QG-04: web requires automated accessibility testing as well')
    return errs

def inputs(planfile,manifestfile,project):
    plan=load(planfile); m=load(manifestfile); errs=check_plan(plan,m)
    if errs:raise ValueError('\n'.join(errs))
    evidence=manifestfile.resolve().parent
    if not planfile.resolve().is_relative_to(evidence):raise ValueError('Plan must be inside evidence folder')
    snap=snapshot(project,evidence)
    if plan['revision']!=snap['revision']:raise ValueError('Declared revision differs from current source snapshot')
    verify_inventory(plan,project.resolve(),evidence,snap)
    for c in plan['cases']:
        if c['method']!='command':continue
        path=c['assertion_path']
        if path not in snap['files'] or snap['files'][path]=='DELETED':raise ValueError(c['id']+': assertion file not in source snapshot')
        lines=inside(project.resolve(),path).read_text(encoding='utf-8').splitlines()
        if c['assertion_line']>len(lines) or not lines[c['assertion_line']-1].strip():raise ValueError(c['id']+': assertion line missing')
    return plan,m,snap

def run(planfile,manifestfile,project,out,gate,supersedes=()):
    plan,m,snap=inputs(planfile,manifestfile,project)
    if not out.resolve().is_relative_to(manifestfile.resolve().parent):raise ValueError('Results must be inside evidence folder')
    idx=int(gate[1])
    if idx:
        prior=check(planfile,manifestfile,out.parent,GATES[idx-1],project=project)
        if prior:raise ValueError('Previous technical gate blocked:\n'+'\n'.join(prior))
    if len(set(supersedes))!=len(supersedes) or not all(ID.fullmatch(x) for x in supersedes):raise ValueError('Invalid superseded run IDs')
    for old in supersedes:
        prior=load(out.parent/old/'run.json')
        if prior.get('gate')!=gate or prior.get('plan_sha256')!=digest(planfile) or prior.get('revision')!=snap['revision']:raise ValueError('Supersession must target same gate, plan and snapshot')
    out.mkdir(parents=True,exist_ok=False); rows=[]
    for c in plan['cases']:
        if c['gate']!=gate or c['method']!='command':continue
        log=out/(c['id']+'.log'); report=out/(c['id']+('.json' if c['report_format'].endswith('-json') else '.xml')); start=time.time(); code=None; tests=[]; error=''
        try:
            with log.open('wb') as f:
                proc=subprocess.run(c['argv'],cwd=project,env=safe_env(report),stdout=f,stderr=subprocess.STDOUT,timeout=min(3600,max(1,int(c.get('timeout',120)))),shell=False,check=False)
            code=proc.returncode
            if code!=0:raise ValueError('Nonzero test process exit')
            tests=verify_report(report,c)
            if snapshot(project,manifestfile.resolve().parent)!=snap:raise ValueError('Source changed during test execution')
            status='PASS'
        except (OSError,ValueError,ParseError,subprocess.SubprocessError) as ex:
            error=str(ex); status='FAIL' if code is not None else 'BLOCKED'
            with log.open('ab') as f:f.write(('\n'+error).encode())
        rows.append({'id':c['id'],'status':status,'exit_code':code,'argv':c['argv'],'duration_seconds':round(time.time()-start,3),'log':log.name,'sha256':digest(log),'report':report.name,'report_sha256':digest(report) if report.is_file() and not report.is_symlink() else None,'tests':tests,'error':error})
    save(out/'run.json',{'revision':snap['revision'],'snapshot':snap,'plan_sha256':digest(planfile),'gate':gate,'run_id':out.name,'created_ns':time.time_ns(),'supersedes':list(supersedes),'environment':{'platform':sys.platform,'python':sys.version},'tests':rows})
    return rows

def check(planfile,manifestfile,results,through,approval=False,project=Path.cwd()):
    try:p,m,snap=inputs(planfile,manifestfile,project)
    except (OSError,ValueError,KeyError,TypeError,AttributeError,subprocess.SubprocessError) as e:return [str(e)]
    errs=validate(m,manifestfile.resolve().parent,through);pd=digest(planfile);runs={};receipts={};receipt_artifacts={};passed_artifacts={}
    if not results.resolve().is_relative_to(manifestfile.resolve().parent):return errs+['Results must be inside evidence folder']
    limit=int(through[1]);cases={c['id']:c for c in p['cases']}
    for f in sorted(results.glob('*/run.json')):
        try:
            receipt=load(f)
            if receipt.get('plan_sha256')!=pd or receipt.get('revision')!=snap['revision']:continue
            rid=receipt['run_id']
            if rid!=f.parent.name or not ID.fullmatch(rid) or rid in runs or receipt['gate'] not in GATES or not isinstance(receipt['created_ns'],int) or receipt['snapshot']!=snap:
                raise ValueError('Invalid run identity or snapshot')
            if int(receipt['gate'][1])>limit:continue
            expected={c['id'] for c in cases.values() if c['gate']==receipt['gate'] and c['method']=='command'}
            rows=receipt['tests']
            if len(rows)!=len(expected) or {row['id'] for row in rows}!=expected:raise ValueError('Run receipt test set mismatch')
            for row in rows:
                c=cases[row['id']]; path=inside(f.parent,row['log'])
                if row['argv']!=c['argv'] or digest(path)!=row['sha256']:raise ValueError('Invalid command receipt '+row['id'])
                passed=row['status']=='PASS' and row['exit_code']==0
                if passed:
                    report=inside(f.parent,row['report'])
                    if digest(report)!=row['report_sha256'] or verify_report(report,c)!=row['tests']:raise ValueError('Invalid report receipt '+row['id'])
                receipts.setdefault(row['id'],{})[rid]=passed
                if passed:receipt_artifacts.setdefault(row['id'],{})[rid]=report
            runs[rid]=receipt
        except (OSError,ValueError,KeyError,TypeError,ParseError) as e:errs.append(str(f)+': '+str(e))
    superseded=set()
    for rid,receipt in runs.items():
        for old in receipt.get('supersedes',[]):
            target=runs.get(old)
            if not target or target['gate']!=receipt['gate'] or target['created_ns']>=receipt['created_ns']:
                errs.append('Invalid supersession '+rid+' -> '+str(old))
            else:superseded.add(old)
    manual=load(results/'manual.json') if (results/'manual.json').is_file() else {}
    for c in cases.values():
        if int(c['gate'][1])>limit:continue
        if c['method']=='na':continue
        if c['method']=='command':
            active={k:v for k,v in receipts.get(c['id'],{}).items() if k not in superseded}
            if not active or not all(active.values()):errs.append(c['id']+': missing or failed active execution receipt')
            else:passed_artifacts[c['id']]={receipt_artifacts[c['id']][rid] for rid in active}
        else:
            row=manual.get(c['id'],{});path=(results/row.get('artifact','')).resolve()
            if not (row.get('status')=='PASS' and row.get('revision')==snap['revision'] and row.get('plan_sha256')==pd and all(validstr(row.get(k)) for k in ('actual','reviewer','environment','method_detail')) and path.is_relative_to(results.resolve()) and path.is_file() and digest(path)==row.get('sha256')):errs.append(c['id']+': manual/review evidence missing or failed')
            elif p['mode']=='release' and c['method']=='manual' and row.get('kind')!='real':errs.append(c['id']+': release needs real manual evidence')
            else:passed_artifacts[c['id']]={path}
    for target,g in obligations(p,m).items():
        if ':' in target or int(g[1])>limit:continue
        record=m['gates'].get(target,{}) if target in GATES else m['rules'].get(target,{})
        if record.get('status')!='PASS':continue
        linked=False
        for e in record.get('evidence',[]):
            test_id=e.get('test_id'); case=cases.get(test_id)
            if case and target in case['covers'] and test_id in passed_artifacts:
                if inside(manifestfile.resolve().parent,e['path']) in passed_artifacts[test_id]:linked=True
        if not linked:errs.append(target+': manifest PASS not linked to an active test report/review artifact')
    if approval or p['mode']=='release':
        a=load(results/'approvals.json') if (results/'approvals.json').is_file() else {}
        roles=lambda g: ['product-owner','business-rule-owner'] if g in GATES[:3] else (['design-owner']+(['product-owner'] if p['risk']=='high' else [])) if g in GATES[3:5] else ['test-owner']+(['security-owner','data-protection-owner'] if p['risk']=='high' else [])
        for g in GATES[:limit+1]:
            for role in roles(g):
                rows=[x for x in a.get(g,[]) if x.get('role')==role and x.get('decision')=='APPROVED' and x.get('revision')==snap['revision'] and x.get('plan_sha256')==pd and x.get('actor_type')=='human' and all(validstr(x.get(k)) for k in ('name','date','approval_source')) and (p['risk']!='high' or x.get('name')!=p.get('preparer'))]
                if not rows:errs.append(g+': human approval pending for '+role)
        if limit==6 and p['risk']=='high' and (m.get('review',{}).get('kind')!='independent' or m.get('review',{}).get('reviewer')==p['preparer']):errs.append('high risk requires independent review')
    return errs

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('action',choices=['plan','run','check']);ap.add_argument('plan',type=Path);ap.add_argument('manifest',type=Path);ap.add_argument('--results',type=Path,default=Path('ux-evidence/results'));ap.add_argument('--project',type=Path,default=Path.cwd());ap.add_argument('--gate',choices=GATES,default='G6');ap.add_argument('--run-id');ap.add_argument('--supersedes',action='append',default=[]);ap.add_argument('--approval',action='store_true');ap.add_argument('--execute-reviewed-plan',action='store_true');a=ap.parse_args()
    try:
        if a.action=='plan':inputs(a.plan,a.manifest,a.project);errs=[]
        elif a.action=='run':
            if not a.execute_reviewed_plan or not a.run_id or not ID.fullmatch(a.run_id):raise ValueError('Explicit --execute-reviewed-plan and unique --run-id required; review all commands first')
            rows=run(a.plan,a.manifest,a.project,a.results/a.run_id,a.gate,a.supersedes);errs=[r['id']+': '+r['status'] for r in rows if r['status']!='PASS'];print(f'Executed {len(rows)} command tests; manual and review tests remain separate.')
        else:errs=check(a.plan,a.manifest,a.results,a.gate,a.approval,a.project)
    except (OSError,ValueError,KeyError,TypeError,AttributeError,subprocess.SubprocessError,ParseError) as e:errs=[str(e)]
    print('\n'.join('BLOCK: '+e for e in errs) if errs else 'CHECK PASSED for declared scope; not semantic certification or authenticated approval.');return bool(errs)
if __name__=='__main__':sys.exit(main())
