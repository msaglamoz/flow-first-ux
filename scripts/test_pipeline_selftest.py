"""Synthetic package tests; never real-product acceptance evidence."""
import copy, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from test_pipeline import RULES,GATES,CHECKS,obligations,check_plan,inputs,begin,collect,check,save,digest
from evidence_integrity import snapshot,report_tests,verify_report
from flow_model import validate_flow

FIXTURE = '''import os
from pathlib import Path
report=Path(os.environ["FLOW_FIRST_REPORT"])
assert 1+1==2
failed=(report.parents[2]/"fail.flag").exists()
report.write_text('<testsuite tests="1"><testcase classname="fixture" name="test">'+('<failure/>' if failed else '')+'</testcase></testsuite>',encoding="utf-8")
'''
class PipelineTests(unittest.TestCase):
 def setUp(self):
    self.tmp=tempfile.TemporaryDirectory(); self.base=Path(self.tmp.name)
    self.project=self.base/'project';self.project.mkdir();self.e=self.base/'evidence';self.e.mkdir()
    self.pf=self.e/'plan.json';self.mf=self.e/'manifest.json';self.results=self.e/'results';self.results.mkdir()
    (self.project/'fixture.py').write_text(FIXTURE,encoding='utf-8')
    def git(*args):subprocess.run(['git','-C',str(self.project),*args],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    git('init');git('add','fixture.py');git('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','-c','commit.gpgsign=false','commit','-m','fixture')
    self.snap=snapshot(self.project,self.e); revision=self.snap['revision']
    art=self.e/'review.txt';art.write_text('SYNTHETIC fixture only',encoding='utf-8')
    evidence={'path':art.name,'sha256':digest(art),'source':'fixture','expected':'fixture','actual':'fixture','environment':'fixture','test_id':'FIXTURE','revision':revision,'kind':'simulation'}
    rec={'status':'PASS','evidence':[evidence]}
    self.m={'standard':'UX-001','version':'3.1.0','revision':revision,'scope':'fixture','mode':'prototype','rules':{r:copy.deepcopy(rec) for r in RULES},'gates':{g:copy.deepcopy(rec) for g in GATES},'findings':[],'review':{'kind':'same-agent','reviewer':'fixture','limitations':'fixture'}}
    inv={k:([{'id':'one','source':'fixture'}] if k!='wcag' else []) for k in CHECKS}
    inv['state']=[{'id':'pending','source':'fixture'},{'id':'done','source':'fixture'}];inv['platform'][0]['profile']='desktop'
    self.flow={'tasks':[{'id':'one','initial':'pending','states':[{'id':'pending'},{'id':'done','terminal':'success'}],'transitions':[{'id':'one','from':'pending','to':'done','trigger':'system','event':'result','guard':'validated','postcondition':'saved','source':'fixture','verified_result':True}]}]}
    self.baseline={'revision':revision,'reviewer':'fixture-reviewer','review_kind':'same-agent','method':'synthetic fixture','scope':'fixture','artifact':art.name,'artifact_sha256':digest(art),'inventory':{k:[dict(x,source_path='fixture.py',source_sha256=self.snap['files']['fixture.py']) for x in items] for k,items in inv.items()},'wcag_exclusions':{}}
    self.p={'revision':revision,'mode':'prototype','risk':'low','risk_reason':'synthetic fixture','preparer':'fixture-author','inventory_source':'synthetic fixture','inventory':inv,'empty_inventory_reasons':{'wcag':'synthetic non-web test'},'cases':[]}
    obs=obligations(self.p,self.m)
    groups=[([o for o,x in obs.items() if x==g and ":" not in o],g) for g in GATES]+[([o],g) for o,g in obs.items() if ":" in o]
    for i,(o,g) in enumerate(groups):
        self.p['cases'].append({'id':f'T{i:03}','gate':g,'covers':o,'source':'fixture','scenario':'fixture only','expected':'assertion succeeds','method':'report','kind':'simulation','assertion':'fixture arithmetic','assertion_path':'fixture.py','assertion_line':4,'producer':'synthetic fixture','report_format':'junit','expected_tests':['fixture.test']})
    self.write()
 def tearDown(self):self.tmp.cleanup()
 def write(self):
    for field,obj in [('inventory_baseline',self.baseline),('flow_model',self.flow)]:
        f=self.e/(field+'.json');save(f,obj);self.p[field]={'path':f.name,'sha256':digest(f)}
    save(self.pf,self.p);save(self.mf,self.m)
 def run_gate(self,g='G0',name=None,supersedes=()):
    out=self.results/(name or g)
    expected=begin(self.pf,self.mf,self.project,out,g,supersedes)
    for entry in expected:
        failed=(self.e/'fail.flag').exists()
        (out/entry['report']).write_text('<testsuite tests="1"><testcase classname="fixture" name="test">'+('<failure/>' if failed else '')+'</testcase></testsuite>',encoding='utf-8')
        self.meta(out,entry,0)
    rows=collect(self.pf,self.mf,self.project,out,g)
    for row in rows:
        if row['status']=='PASS':self.link(row['id'],self.results/(name or g)/row['report'])
    return rows
 def meta(self,out,entry,exit_code):
    case=next(c for c in self.p['cases'] if c['id']==entry['id'])
    save(out/entry['metadata'],{'revision':self.p['revision'],'plan_sha256':digest(self.pf),'run_id':out.name,'test_id':entry['id'],'producer':case['producer'],'environment':'unit test','execution_reference':'fixture only','exit_code':exit_code})
 def link(self,case_id,path):
    c=next(c for c in self.p['cases'] if c['id']==case_id)
    for target in c['covers']:
        if ':' in target:continue
        record=self.m['gates'][target] if target in GATES else self.m['rules'][target]
        record['evidence'][0].update({'path':str(path.relative_to(self.e)),'sha256':digest(path),'test_id':case_id})
    save(self.mf,self.m)
 def check_gate(self,g='G0',approval=False):
    return check(self.pf,self.mf,self.results,g,approval,self.project)
 def input_check(self):return inputs(self.pf,self.mf,self.project)
 def test_plan(self):self.assertEqual(check_plan(self.p,self.m),[]);self.input_check()
 def test_missing_coverage(self):self.p['cases'].pop();self.assertTrue(check_plan(self.p,self.m))
 def test_missing_gate(self):self.p['cases'].pop(0);self.assertTrue(check_plan(self.p,self.m))
 def test_wrong_gate(self):self.p['cases'][0]['gate']='G6';self.assertTrue(check_plan(self.p,self.m))
 def test_review_only_runtime(self):self.p['cases'][-1]['method']='review';self.assertTrue(check_plan(self.p,self.m))
 def test_missing_inventory_reason(self):del self.p['empty_inventory_reasons']['wcag'];self.assertTrue(check_plan(self.p,self.m))
 def test_missing_receipts(self):self.assertTrue(self.check_gate())
 def test_run_all_gates(self):
    for g in GATES:
        rows=self.run_gate(g);self.assertTrue(rows);self.assertTrue(all(x['status']=='PASS' for x in rows));self.assertEqual(self.check_gate(g),[])
    self.assertTrue(self.check_gate('G6',True))
 def test_command_failure(self):
    out=self.results/'G0'; entry=begin(self.pf,self.mf,self.project,out,'G0')[0];(out/entry['report']).write_text('<testsuite><testcase classname="fixture" name="test"/></testsuite>',encoding='utf-8');self.meta(out,entry,1);self.assertEqual(collect(self.pf,self.mf,self.project,out,'G0')[0]['status'],'FAIL');self.assertTrue(self.check_gate())
 def test_noop_rejected(self):
    out=self.results/'G0';begin(self.pf,self.mf,self.project,out,'G0');self.assertEqual(collect(self.pf,self.mf,self.project,out,'G0')[0]['status'],'BLOCKED');self.assertTrue(self.check_gate())
 def test_missing_assertion_source(self):
    self.p['cases'][0]['assertion_path']='not-there.py';self.write()
    with self.assertRaises(ValueError):self.input_check()
 def test_missing_assertion_line(self):
    self.p['cases'][0]['assertion_line']=99999;self.write()
    with self.assertRaises(ValueError):self.input_check()
 def test_stale_source(self):
    self.run_gate();(self.project/'fixture.py').write_text('changed',encoding='utf-8');self.assertTrue(self.check_gate())
 def test_untracked_source(self):
    self.run_gate();(self.project/'new.py').write_text('new',encoding='utf-8');self.assertTrue(self.check_gate())
 def test_tamper_metadata(self):
    rows=self.run_gate();(self.results/'G0'/rows[0]['metadata']).write_text('tampered',encoding='utf-8');self.assertTrue(self.check_gate())
 def test_tamper_report(self):
    rows=self.run_gate();(self.results/'G0'/rows[0]['report']).write_text('tampered',encoding='utf-8');self.assertTrue(self.check_gate())
 def test_unlinked_manifest(self):
    self.run_gate();self.m['gates']['G0']['evidence'][0]['test_id']='NOT-A-TEST';save(self.mf,self.m);self.assertTrue(any('not linked' in s for s in self.check_gate()))
 def test_plan_changed(self):
    self.run_gate();self.p['risk_reason']='changed';self.write();self.assertTrue(self.check_gate())
 def test_release_simulation(self):self.p['mode']=self.m['mode']='release';self.assertTrue(check_plan(self.p,self.m))
 def test_na_guard(self):
    c=next(c for c in self.p['cases'] if c['covers'][0].endswith(':guard'));c['method']='na';c['reason']='fixture';self.assertTrue(check_plan(self.p,self.m))
 def test_inventory_removed(self):
    self.p['inventory']['screen']=[];self.p['empty_inventory_reasons']['screen']='omitted intentionally'
    self.p['cases']=[c for c in self.p['cases'] if not any(o.startswith('screen:') for o in c['covers'])];self.write()
    with self.assertRaisesRegex(ValueError,'Inventory differs'):self.input_check()
 def test_missing_gate_order(self):
    with self.assertRaisesRegex(ValueError,'Previous technical gate blocked'):self.run_gate('G6')
 def test_retry_supersession(self):
    flag=self.e/'fail.flag';flag.touch();self.assertEqual(self.run_gate()[0]['status'],'FAIL');self.assertTrue(self.check_gate());flag.unlink()
    self.assertEqual(self.run_gate(name='retry',supersedes=('G0',))[0]['status'],'PASS');self.assertEqual(self.check_gate(),[])
 def test_retry_without_supersession_blocks(self):
    flag=self.e/'fail.flag';flag.touch();self.run_gate();flag.unlink();self.run_gate(name='retry');self.assertTrue(self.check_gate())
 def test_manual_evidence(self):
    c=self.p['cases'][0];c['method']='review';self.write();self.run_gate();self.assertTrue(self.check_gate())
    f=self.results/'review.txt';f.write_text('synthetic review',encoding='utf-8')
    save(self.results/'manual.json',{c['id']:{'status':'PASS','actual':'fixture','reviewer':'fixture','environment':'fixture','method_detail':'fixture','revision':self.p['revision'],'plan_sha256':digest(self.pf),'artifact':f.name,'sha256':digest(f),'kind':'review'}})
    self.link(c['id'],f);self.assertEqual(self.check_gate(),[])
 def test_unverified_success(self):
    self.flow['tasks'][0]['transitions'][0]['verified_result']=False;self.write()
    with self.assertRaisesRegex(ValueError,'unverified success'):self.input_check()
 def test_unreachable_state(self):
    self.flow['tasks'][0]['states'].append({'id':'lost'})
    self.assertTrue(any('unreachable' in s for s in validate_flow(self.flow,self.p['inventory'])))
 def test_web_criteria_missing(self):
    self.p['inventory']['platform'][0]['profile']='web';self.baseline['inventory']['platform'][0]['profile']='web';self.write()
    with self.assertRaisesRegex(ValueError,'WCAG'):self.input_check()
 def test_skipped_report(self):
    p=self.e/'report.xml';p.write_text('<testsuite><testcase name="a"><skipped/></testcase></testsuite>',encoding='utf-8')
    with self.assertRaises(ValueError):report_tests(p,'junit')
 def test_empty_report(self):
    p=self.e/'report.xml';p.write_text('<testsuite/>',encoding='utf-8')
    with self.assertRaises(ValueError):report_tests(p,'junit')
 def test_duplicate_report(self):
    p=self.e/'report.xml';p.write_text('<testsuite><testcase name="a"/><testcase name="a"/></testsuite>',encoding='utf-8')
    with self.assertRaises(ValueError):report_tests(p,'junit')
 def test_trx(self):
    p=self.e/'report.xml';p.write_text('<TestRun><Results><UnitTestResult testName="T" outcome="Passed"/></Results></TestRun>',encoding='utf-8')
    self.assertEqual(report_tests(p,'trx'),{'T'})
 def test_trx_failure(self):
    p=self.e/'report.xml';p.write_text('<TestRun><Results><UnitTestResult testName="T" outcome="Failed"/></Results></TestRun>',encoding='utf-8')
    with self.assertRaises(ValueError):report_tests(p,'trx')
 def test_axe_adapter(self):
    f=self.e/'axe.json';save(f,{'passes':[{'id':'label','nodes':[{}]}],'violations':[],'incomplete':[],'inapplicable':[]})
    c={'report_format':'axe-json','expected_tests':['label']};self.assertEqual(verify_report(f,c),['label'])
    save(f,{'passes':[{'id':'label','nodes':[{}]}],'violations':[],'incomplete':[{}],'inapplicable':[]})
    with self.assertRaises(ValueError):verify_report(f,c)
 def test_lighthouse_adapter(self):
    f=self.e/'lh.json';save(f,{'audits':{'performance':{'score':0.9}}})
    c={'report_format':'lighthouse-json','expected_tests':['performance'],'thresholds':{'performance':0.8}}
    self.assertEqual(verify_report(f,c),['performance']);c['thresholds']['performance']=0.95
    with self.assertRaises(ValueError):verify_report(f,c)
 def test_scaffold_pending(self):
    self.baseline['empty_inventory_reasons']=self.p['empty_inventory_reasons']
    save(self.e/'inventory-baseline.json',self.baseline);save(self.e/'flow-model.json',self.flow)
    args=[sys.executable,str(Path(__file__).with_name('scaffold_plan.py')),str(self.mf),'--project',str(self.project),'--risk','low','--risk-reason','synthetic fixture','--preparer','fixture-author']
    r=subprocess.run(args,check=True,capture_output=True)
    p=json.loads((self.e/'test-plan.json').read_text(encoding='utf-8'))
    self.assertEqual(len(p['cases']),len(obligations(p,self.m)))
    self.assertTrue(all(x['method']=='pending' for x in p['cases']))
    self.assertTrue(check_plan(p,self.m))
    self.assertNotEqual(subprocess.run(args,capture_output=True).returncode,0)
 def test_init_manifest_snapshot(self):
    path=self.e/'new-manifest.json'
    args=[sys.executable,str(Path(__file__).with_name('init_manifest.py')),str(path),'--mode','prototype','--project',str(self.project),'--scope','fixture']
    subprocess.run(args,check=True,capture_output=True)
    m=json.loads(path.read_text(encoding='utf-8'));self.assertEqual(m['revision'],self.snap['revision']);self.assertTrue(all(x['status']=='BLOCKED' for x in m['gates'].values()))
 def test_duplicate_event_guard(self):
    e=dict(self.flow['tasks'][0]['transitions'][0],id='two')
    self.flow['tasks'][0]['transitions'].append(e)
    self.assertTrue(any('duplicate event/guard' in s for s in validate_flow(self.flow,self.p['inventory'])))
 def test_plan_executable_fields_rejected(self):
    self.p['cases'][0]['argv']=['untrusted-program'];self.write()
    self.assertTrue(any('executable fields prohibited' in x for x in check_plan(self.p,self.m)))
    with self.assertRaises(ValueError):self.run_gate()
 def test_legacy_command_rejected(self):
    self.p['cases'][0]['method']='command';self.write();self.assertTrue(check_plan(self.p,self.m))
 def test_uncollected_blocks(self):
    begin(self.pf,self.mf,self.project,self.results/'G0','G0')
    self.assertTrue(any('Uncollected' in x for x in self.check_gate()))
 def test_collect_stale_source(self):
    begin(self.pf,self.mf,self.project,self.results/'G0','G0')
    (self.project/'fixture.py').write_text('changed',encoding='utf-8')
    with self.assertRaises(ValueError):collect(self.pf,self.mf,self.project,self.results/'G0','G0')
 def test_collect_wrong_run(self):
    out=self.results/'G0';entry=begin(self.pf,self.mf,self.project,out,'G0')[0]
    (out/entry['report']).write_text('<testsuite><testcase classname="fixture" name="test"/></testsuite>',encoding='utf-8')
    self.meta(out,entry,0);m=json.loads((out/entry['metadata']).read_text());m['run_id']='wrong';save(out/entry['metadata'],m)
    self.assertNotEqual(collect(self.pf,self.mf,self.project,out,'G0')[0]['status'],'PASS')
 def test_unclassified_finding_blocks_pipeline(self):
    self.run_gate()
    self.m['findings']=[{'id':'F1','status':'OPEN','description':'Unclassified defect'}];self.write()
    self.assertTrue(any('valid blocking_gate required' in e for e in self.check_gate()))
    with self.assertRaisesRegex(ValueError,'Previous technical gate blocked'):self.run_gate('G1')
 def test_future_finding_blocks_at_boundary(self):
    self.m['findings']=[{'id':'F1','status':'OPEN','description':'Later defect','blocking_gate':'G1'}];self.write()
    self.run_gate('G0');self.assertEqual(self.check_gate('G0'),[])
    self.run_gate('G1');self.assertTrue(any('unresolved finding' in e for e in self.check_gate('G1')))
if __name__=='__main__':unittest.main()
