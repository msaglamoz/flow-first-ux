"""Evidence and report primitives. Structural assurance, not a semantic oracle."""
import argparse, hashlib, json, os, subprocess, sys
from pathlib import Path
from xml.etree import ElementTree as ET

WCAG=set("1.1.1 1.2.1 1.2.2 1.2.3 1.2.4 1.2.5 1.3.1 1.3.2 1.3.3 1.3.4 1.3.5 1.4.1 1.4.2 1.4.3 1.4.4 1.4.5 1.4.10 1.4.11 1.4.12 1.4.13 2.1.1 2.1.2 2.1.4 2.2.1 2.2.2 2.3.1 2.4.1 2.4.2 2.4.3 2.4.4 2.4.5 2.4.6 2.4.7 2.4.11 2.5.1 2.5.2 2.5.3 2.5.4 2.5.7 2.5.8 3.1.1 3.1.2 3.2.1 3.2.2 3.2.3 3.2.4 3.2.6 3.3.1 3.3.2 3.3.3 3.3.4 3.3.7 3.3.8 4.1.2 4.1.3".split())
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def stable(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()).hexdigest()
def inside(root, relative):
    if not isinstance(relative,str) or not relative or Path(relative).is_absolute():
        raise ValueError("Expected relative artifact path")
    p=(root/relative).resolve()
    if not p.is_relative_to(root.resolve()):
        raise ValueError("Artifact path escapes workspace")
    return p
def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.PIPE,timeout=30)
def snapshot(project,evidence):
    project=project.resolve(); evidence=evidence.resolve()
    if project==evidence or project.is_relative_to(evidence):
        raise ValueError("Evidence directory must not contain project")
    if Path(os.fsdecode(git(project,'rev-parse','--show-toplevel').strip())).resolve()!=project:
        raise ValueError("Use the exact Git repository root as --project")
    head=git(project,'rev-parse','HEAD').decode().strip()
    if git(project,'ls-files','--stage','-z').startswith(b'160000 ') or b'\x00160000 ' in git(project,'ls-files','--stage','-z'):
        raise ValueError("Git submodules require separate verified snapshots; not supported by this runner")
    tracked=set(git(project,'ls-files','-z','--cached').split(b'\0'))
    names=tracked|set(git(project,'ls-files','-z','--others','--exclude-standard').split(b'\0'))
    files={}
    for raw in sorted(names):
        if not raw: continue
        name=os.fsdecode(raw); p=project/name
        if p.is_symlink() or not p.resolve().is_relative_to(project):
            raise ValueError("Unsupported symlink or escaping source: "+name)
        if p.resolve().is_relative_to(evidence):
            # Evidence must not hide tracked or application source files.
            if raw in tracked:
                raise ValueError("Keep evidence untracked or outside the source repository")
            continue
        if p.is_file(): files[name]=digest(p)
        elif not p.exists(): files[name]='DELETED'
        else: raise ValueError("Unsupported source entry: "+name)
    if not files: raise ValueError("No source files in snapshot")
    return {'head':head,'files':files,'revision':stable({'head':head,'files':files})}

def report_tests(path,format_name):
    if not path.is_file() or path.is_symlink() or path.stat().st_size>20_000_000:
        raise ValueError("Missing or oversized fresh test report")
    data=path.read_bytes()
    if b'<!DOCTYPE' in data.upper() or b'<!ENTITY' in data.upper():
        raise ValueError("DTD/entities forbidden in test reports")
    root=ET.fromstring(data)
    local=lambda tag:tag.rsplit('}',1)[-1]
    results={}
    if format_name=='junit':
        if local(root.tag) not in ('testsuite','testsuites'):
            raise ValueError("Not a JUnit report")
        for node in root.iter():
            if local(node.tag)!='testcase':continue
            name=node.attrib.get('name',''); cls=node.attrib.get('classname','')
            key=cls+'.'+name if cls else name
            result=not any(local(c.tag) in ('failure','error','skipped','disabled') for c in node)
            if not key or key in results: raise ValueError("Empty or duplicate test identity")
            results[key]=result
        for node in root.iter():
            if local(node.tag) in ('testsuite','testsuites'):
                for attr in ('failures','errors','skipped','disabled'):
                    if int(node.attrib.get(attr,'0')): raise ValueError("Report declares failed/skipped tests")
    elif format_name=='trx':
        if local(root.tag)!='TestRun':raise ValueError("Not a TRX report")
        for node in root.iter():
            if local(node.tag)!='UnitTestResult':continue
            key=node.attrib.get('testName','')
            if not key or key in results:raise ValueError("Empty or duplicate TRX test identity")
            results[key]=node.attrib.get('outcome')=='Passed'
        for node in root.iter():
            if local(node.tag)=='Counters':
                for attr in ('failed','error','timeout','aborted','notExecuted','inconclusive','passedButRunAborted'):
                    if int(node.attrib.get(attr,'0')):raise ValueError("TRX declares failed/unexecuted tests")
    else: raise ValueError("Unsupported report format; use junit or trx")
    if not results or not all(results.values()):raise ValueError("Report is empty or has failed/skipped tests")
    return set(results)

def verify_report(path,case):
    fmt=case['report_format']
    if fmt in ('axe-json','lighthouse-json'):
        if not path.is_file() or path.is_symlink() or path.stat().st_size>20_000_000:raise ValueError("Missing or oversized fresh JSON report")
        obj=json.loads(path.read_text(encoding='utf-8'))
        if fmt=='axe-json':
            if not all(isinstance(obj.get(k),list) for k in ('passes','violations','incomplete','inapplicable')):raise ValueError("Invalid axe report")
            if obj['violations'] or obj['incomplete']:raise ValueError("axe violations or unresolved manual checks")
            found={x['id'] for x in obj['passes'] if x.get('nodes')}
        else:
            if obj.get('runtimeError') or not isinstance(obj.get('audits'),dict):raise ValueError("Invalid Lighthouse report")
            thresholds=case.get('thresholds',{})
            if set(thresholds)!=set(case['expected_tests']):raise ValueError("Explicit Lighthouse thresholds for all expected audits required")
            found=set()
            for name,threshold in thresholds.items():
                score=obj['audits'].get(name,{}).get('score')
                if isinstance(threshold,(int,float)) and not isinstance(threshold,bool) and 0<=threshold<=1 and isinstance(score,(int,float)) and not isinstance(score,bool) and threshold<=score<=1:found.add(name)
    else:found=report_tests(path,fmt)
    expected=case['expected_tests']
    if not isinstance(expected,list) or not expected or len(set(expected))!=len(expected) or not all(isinstance(x,str) and x.strip() for x in expected):
        raise ValueError("Expected unique test identities required")
    if not found or not set(expected)<=found:raise ValueError("Missing expected tests: "+', '.join(sorted(set(expected)-found)))
    return sorted(found)

def safe_env(report):
    names={'PATH','PATHEXT','SYSTEMROOT','WINDIR','COMSPEC','TEMP','TMP','TMPDIR','LANG','LC_ALL','TZ','HOME','USERPROFILE','APPDATA','LOCALAPPDATA','PROGRAMFILES','PROGRAMFILES(X86)','PROGRAMDATA','SYSTEMDRIVE','DOTNET_ROOT','JAVA_HOME','ANDROID_HOME','ANDROID_SDK_ROOT'}
    env={k:v for k,v in os.environ.items() if k.upper() in names}
    env['FLOW_FIRST_REPORT']=str(report.resolve())
    env['PYTHONDONTWRITEBYTECODE']='1'
    return env

def verify_inventory(plan,project,evidence,snap):
    from flow_model import validate_flow
    ref=plan.get('inventory_baseline',{})
    p=inside(evidence,ref.get('path'))
    if digest(p)!=ref.get('sha256'):raise ValueError("Inventory baseline digest mismatch")
    baseline=json.loads(p.read_text(encoding='utf-8'))
    if baseline.get('revision')!=snap['revision']:raise ValueError("Inventory baseline is stale")
    if not all(isinstance(baseline.get(k),str) and baseline[k].strip() for k in ('reviewer','method','scope')):
        raise ValueError("Inventory review metadata missing")
    if baseline.get('review_kind') not in ('independent','same-agent'):
        raise ValueError("Inventory review kind missing")
    if (plan['risk']=='high' or plan['mode']=='release') and (baseline['review_kind']!='independent' or baseline['reviewer']==plan['preparer']):
        raise ValueError("Independent inventory review required")
    artifact=inside(evidence,baseline.get('artifact'))
    if digest(artifact)!=baseline.get('artifact_sha256'):raise ValueError("Inventory review artifact mismatch")
    if set(baseline['inventory'])!=set(plan['inventory']):raise ValueError("Inventory categories differ from baseline")
    for kind,items in plan['inventory'].items():
        b=baseline['inventory'][kind]
        if len(b)!=len({x['id'] for x in b}) or {x['id'] for x in items}!={x['id'] for x in b}:
            raise ValueError("Inventory differs from reviewed baseline: "+kind)
        for item in b:
            source=item.get('source_path')
            if source not in snap['files'] or snap['files'][source]!=item.get('source_sha256') or snap['files'][source]=='DELETED':
                raise ValueError("Unverified inventory source: "+str(source))
        for item in items:
            if kind=='platform' and item.get('profile') not in ('web','desktop','ios','android','terminal','pdf','excel','other'):
                raise ValueError("Platform profile required")
            if kind=='platform' and item.get('profile')!=next(x.get('profile') for x in b if x['id']==item['id']):
                raise ValueError("Platform profile differs from baseline")
    if any(x.get('profile')=='web' for x in plan['inventory']['platform']):
        declared={x['id'] for x in plan['inventory']['wcag']}
        exclusions=baseline.get('wcag_exclusions',{})
        if declared & set(exclusions) or declared|set(exclusions)!=WCAG or not all(isinstance(x,str) and len(x.strip())>=12 for x in exclusions.values()):
            raise ValueError("Every WCAG 2.2 A/AA criterion needs coverage or reviewed exclusion")
    flowref=plan.get('flow_model',{})
    path=inside(evidence,flowref.get('path'))
    if digest(path)!=flowref.get('sha256'):raise ValueError("Flow model digest mismatch")
    flow=json.loads(path.read_text(encoding='utf-8'))
    errors=validate_flow(flow,plan['inventory'])
    if errors:raise ValueError("; ".join(errors))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('project',type=Path);p.add_argument('--evidence',required=True,type=Path);a=p.parse_args()
    try:print(json.dumps(snapshot(a.project,a.evidence),indent=2))
    except (OSError,ValueError,subprocess.SubprocessError) as e:print("BLOCK: "+str(e),file=sys.stderr);sys.exit(1)
