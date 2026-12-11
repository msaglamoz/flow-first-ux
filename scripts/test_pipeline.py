#!/usr/bin/env python3
"""Validate externally produced test reports. No plan-controlled execution."""
import argparse, hashlib, json, re, sys, time
from pathlib import Path
from xml.etree.ElementTree import ParseError
from evidence_integrity import snapshot, verify_inventory, verify_report, inside
from validate_gates import validate, finding_notices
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
        req(c.get('method') in ('report','manual','review','na'),label+': invalid method')
        for k in ('source','scenario','expected'):req(validstr(c.get(k)),label+': missing '+k)
        req(not any(k in c for k in ('argv','command','shell','script','executable')),label+': executable fields prohibited')
        if c.get('method')=='report':
            req(validstr(c.get('producer')),label+': external test producer required')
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
            req(any(c['method']=='manual' or (c['method']=='report' and c.get('kind')=='real') for c in relevant),rule+': real verification required')
        for rule in ('QG-04','QG-07'):
            req(any(rule in c['covers'] and c['method']=='manual' for c in cases),rule+': manual/user/device check required')
        if any(x.get('profile')=='web' for x in inv['platform']):
            req(any('QG-04' in c['covers'] and c['method']=='report' and c.get('kind')=='real' for c in cases),'QG-04: web requires automated accessibility testing as well')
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
        if c['method']!='report':continue
        path=c['assertion_path']
        if path not in snap['files'] or snap['files'][path]=='DELETED':raise ValueError(c['id']+': assertion file not in source snapshot')
        lines=inside(project.resolve(),path).read_text(encoding='utf-8').splitlines()
        if c['assertion_line']>len(lines) or not lines[c['assertion_line']-1].strip():raise ValueError(c['id']+': assertion line missing')
    return plan,m,snap

def report_name(c):
    return c['id']+('.json' if c['report_format'].endswith('-json') else '.xml')

def begin(planfile,manifestfile,project,out,gate,supersedes=()):
    plan,m,snap=inputs(planfile,manifestfile,project)
    if not out.resolve().is_relative_to(manifestfile.resolve().parent) or out.is_symlink() or not ID.fullmatch(out.name):raise ValueError('Invalid run directory')
    if int(gate[1]):
        prior=check(planfile,manifestfile,out.parent,GATES[int(gate[1])-1],project=project)
        if prior:raise ValueError('Previous technical gate blocked:\n'+'\n'.join(prior))
    if len(set(supersedes))!=len(supersedes) or not all(ID.fullmatch(x) for x in supersedes):raise ValueError('Invalid superseded run IDs')
    for old in supersedes:
        prior=load(inside(out.parent,old+'/run.json'))
        if prior.get('gate')!=gate or prior.get('plan_sha256')!=digest(planfile) or prior.get('revision')!=snap['revision']:raise ValueError('Supersession must target same gate, plan and snapshot')
    out.mkdir(parents=True,exist_ok=False)
    save(out/'begin.json',{'schema':2,'revision':snap['revision'],'snapshot':snap,'plan_sha256':digest(planfile),'gate':gate,'run_id':out.name,'created_ns':time.time_ns(),'supersedes':list(supersedes)})
    return [{'id':c['id'],'report':report_name(c),'metadata':c['id']+'.meta.json'} for c in plan['cases'] if c['gate']==gate and c['method']=='report']

def validate_metadata(info,header,case):
    if any(info.get(k)!=header.get(k) for k in ('revision','plan_sha256','run_id')) or info.get('test_id')!=case['id']:raise ValueError('External metadata does not match this run')
    if info.get('producer')!=case['producer'] or not all(validstr(info.get(k)) for k in ('environment','execution_reference')):raise ValueError('External execution provenance required')
    if type(info.get('exit_code')) is not int or info['exit_code']!=0:raise ValueError('External test process did not succeed')

def collect(planfile,manifestfile,project,out,gate):
    plan,m,snap=inputs(planfile,manifestfile,project)
    if not out.resolve().is_relative_to(manifestfile.resolve().parent) or out.is_symlink() or not ID.fullmatch(out.name):raise ValueError('Invalid run directory')
    if (out/'run.json').exists() or (out/'run.json').is_symlink():raise ValueError('Run already collected; use a new run')
    header=load(inside(out,'begin.json'))
    if header.get('schema')!=2 or header.get('snapshot')!=snap or header.get('revision')!=snap['revision'] or header.get('plan_sha256')!=digest(planfile) or header.get('gate')!=gate or header.get('run_id')!=out.name:raise ValueError('Run start does not match current source/plan/gate')
    if int(gate[1]) and check(planfile,manifestfile,out.parent,GATES[int(gate[1])-1],project=project):raise ValueError('Previous technical gate blocked')
    rows=[]
    for c in plan['cases']:
        if c['gate']!=gate or c['method']!='report':continue
        report=out/report_name(c);meta=out/(c['id']+'.meta.json')
        code=None;tests=[];error='';rh=None;mh=None
        try:
            if report.is_symlink() or meta.is_symlink():raise ValueError('Symlink reports prohibited')
            if not meta.is_file() or meta.stat().st_size>65536:raise ValueError('Missing or oversized external metadata')
            if not report.is_file() or meta.stat().st_mtime_ns<header['created_ns'] or report.stat().st_mtime_ns<header['created_ns']:raise ValueError('Missing or stale external report/metadata')
            info=load(meta);mh=digest(meta);code=info.get('exit_code')
            validate_metadata(info,header,c)
            tests=verify_report(report,c);rh=digest(report);status='PASS'
        except (OSError,ValueError,KeyError,TypeError,ParseError) as ex:
            error=str(ex);status='FAIL' if code is not None else 'BLOCKED'
        rows.append({'id':c['id'],'status':status,'exit_code':code,'report':report.name,'report_sha256':rh,'metadata':meta.name,'metadata_sha256':mh,'tests':tests,'error':error})
    if snapshot(project,manifestfile.resolve().parent)!=snap:raise ValueError('Source changed during collection')
    result=dict(header,tests=rows,collected_ns=time.time_ns(),begin_sha256=digest(out/'begin.json'))
    with (out/'run.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2,ensure_ascii=False);f.write('\n')
    return rows

def check(planfile,manifestfile,results,through,approval=False,project=Path.cwd()):
    try:p,m,snap=inputs(planfile,manifestfile,project)
    except (OSError,ValueError,KeyError,TypeError,AttributeError,RuntimeError) as e:return [str(e)]
    errs=validate(m,manifestfile.resolve().parent,through);pd=digest(planfile);runs={};receipts={};receipt_artifacts={};passed_artifacts={}
    if not results.resolve().is_relative_to(manifestfile.resolve().parent):return errs+['Results must be inside evidence folder']
    limit=int(through[1]);cases={c['id']:c for c in p['cases']}
    for pending in sorted(results.glob('*/begin.json')):
        try:
            h=load(pending)
            if h.get('plan_sha256')==pd and h.get('revision')==snap['revision'] and h.get('gate') in GATES and int(h['gate'][1])<=limit and not (pending.parent/'run.json').is_file():errs.append('Uncollected run: '+pending.parent.name)
        except (OSError,ValueError,TypeError) as e:errs.append(str(e))
    for f in sorted(results.glob('*/run.json')):
        try:
            receipt=load(f)
            if receipt.get('plan_sha256')!=pd or receipt.get('revision')!=snap['revision']:continue
            rid=receipt['run_id']
            if receipt.get('schema')!=2 or f.is_symlink() or rid!=f.parent.name or not ID.fullmatch(rid) or rid in runs or receipt['gate'] not in GATES or not isinstance(receipt['created_ns'],int) or receipt['snapshot']!=snap:
                raise ValueError('Invalid run identity or snapshot')
            if int(receipt['gate'][1])>limit:continue
            begin_path=inside(f.parent,'begin.json'); header=load(begin_path)
            if digest(begin_path)!=receipt.get('begin_sha256') or any(receipt.get(k)!=v for k,v in header.items()):raise ValueError('Run start receipt mismatch')
            expected={c['id'] for c in cases.values() if c['gate']==receipt['gate'] and c['method']=='report'}
            rows=receipt['tests']
            if len(rows)!=len(expected) or {row['id'] for row in rows}!=expected:raise ValueError('Run receipt test set mismatch')
            for row in rows:
                c=cases[row['id']]
                if row['report']!=report_name(c) or row['metadata']!=c['id']+'.meta.json':raise ValueError('Invalid report receipt paths')
                passed=row['status']=='PASS' and row['exit_code']==0
                if passed:
                    report=inside(f.parent,row['report']); meta=inside(f.parent,row['metadata'])
                    if (f.parent/row['report']).is_symlink() or (f.parent/row['metadata']).is_symlink() or digest(meta)!=row['metadata_sha256'] or digest(report)!=row['report_sha256'] or verify_report(report,c)!=row['tests']:raise ValueError('Invalid report receipt '+row['id'])
                    validate_metadata(load(meta),receipt,c)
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
        if c['method']=='report':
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
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action',choices=['plan','begin','collect','check']);ap.add_argument('plan',type=Path);ap.add_argument('manifest',type=Path)
    ap.add_argument('--results',type=Path,default=Path('ux-evidence/results'));ap.add_argument('--project',type=Path,default=Path.cwd());ap.add_argument('--gate',choices=GATES,default='G6');ap.add_argument('--run-id');ap.add_argument('--supersedes',action='append',default=[]);ap.add_argument('--approval',action='store_true');a=ap.parse_args()
    try:
        for notice in finding_notices(load(a.manifest),a.gate):print('FINDING: '+notice)
        if a.action=='plan':inputs(a.plan,a.manifest,a.project);errs=[]
        elif a.action in ('begin','collect'):
            if not a.run_id or not ID.fullmatch(a.run_id):raise ValueError('Unique --run-id required')
            if a.action=='begin':
                rows=begin(a.plan,a.manifest,a.project,a.results/a.run_id,a.gate,a.supersedes);errs=[];print(json.dumps(rows,indent=2));print('Prepared report destinations; no tests executed.')
            else:
                rows=collect(a.plan,a.manifest,a.project,a.results/a.run_id,a.gate);errs=[r['id']+': '+r['status'] for r in rows if r['status']!='PASS'];print(f'Collected {len(rows)} external reports; no tests executed by this utility.')
        else:errs=check(a.plan,a.manifest,a.results,a.gate,a.approval,a.project)
    except (OSError,ValueError,KeyError,TypeError,AttributeError,RuntimeError,ParseError) as e:errs=[str(e)]
    print('\n'.join('BLOCK: '+e for e in errs) if errs else 'CHECK PASSED for declared scope; not semantic certification or authenticated approval.');return bool(errs)
if __name__=='__main__':sys.exit(main())
