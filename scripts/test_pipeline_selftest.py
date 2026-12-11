import copy,json,sys,tempfile,unittest
from pathlib import Path
from test_pipeline import RULES,GATES,CHECKS,obligations,check_plan,run,check,save,digest
class PipelineTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.base=Path(self.tmp.name);self.pf=self.base/'plan.json';self.mf=self.base/'manifest.json';self.results=self.base/'results';self.results.mkdir()
  self.m={'revision':'synthetic-fixture','mode':'prototype','rules':{r:{'status':'PASS'} for r in RULES},'review':{'kind':'same-agent'}}
  self.p={'revision':self.m['revision'],'mode':'prototype','risk':'low','risk_reason':'synthetic fixture','preparer':'fixture-author','inventory_source':'synthetic fixture','inventory':{k:([{'id':'one','source':'fixture'}] if k in ['task','transition','screen','action','component','platform'] else []) for k in CHECKS},'empty_inventory_reasons':{'wcag':'synthetic non-web test'},'cases':[]}
  obs=obligations(self.p,self.m)
  groups=[([o for o,x in obs.items() if x==g and ":" not in o],g) for g in GATES]+[([o],g) for o,g in obs.items() if ":" in o]
  for i,(o,g) in enumerate(groups):
   self.p['cases'].append({'id':f'T{i:03}','gate':g,'covers':o,'source':'synthetic test fixture','scenario':'fixture only','expected':'assertion succeeds','method':'command','kind':'simulation','assertion':'fixture: assert 1 + 1 == 2','argv':[sys.executable,'-S','-c','assert 1 + 1 == 2']})
  self.write()
 def tearDown(self):self.tmp.cleanup()
 def write(self):save(self.pf,self.p);save(self.mf,self.m)
 def test_plan(self):self.assertEqual(check_plan(self.p,self.m),[])
 def test_missing_coverage(self):self.p['cases'].pop();self.assertTrue(check_plan(self.p,self.m))
 def test_missing_gate(self):self.p['cases'].pop(0);self.assertTrue(check_plan(self.p,self.m))
 def test_wrong_gate(self):self.p['cases'][0]['gate']='G6';self.assertTrue(check_plan(self.p,self.m))
 def test_review_only_runtime(self):self.p['cases'][-1]['method']='review';self.assertTrue(check_plan(self.p,self.m))
 def test_missing_inventory_reason(self):del self.p['empty_inventory_reasons']['wcag'];self.assertTrue(check_plan(self.p,self.m))
 def test_missing_receipts(self):self.assertTrue(check(self.pf,self.mf,self.results,'G0'))
 def test_run_all_gates(self):
  for g in GATES:
   rows=run(self.pf,self.mf,self.base,self.results/g,g);self.assertTrue(rows);self.assertTrue(all(x['status']=='PASS' for x in rows));self.assertEqual(check(self.pf,self.mf,self.results,g),[])
  self.assertTrue(check(self.pf,self.mf,self.results,'G6',True))
 def test_command_failure(self):
  self.p['cases'][0]['argv']=[sys.executable,'-S','-c','assert False'];self.write();rows=run(self.pf,self.mf,self.base,self.results/'G0','G0');self.assertEqual(rows[0]['status'],'FAIL');self.assertTrue(check(self.pf,self.mf,self.results,'G0'))
 def test_tamper(self):
  rows=run(self.pf,self.mf,self.base,self.results/'G0','G0');(self.results/'G0'/rows[0]['log']).write_text('tampered');self.assertTrue(check(self.pf,self.mf,self.results,'G0'))
 def test_plan_changed(self):
  run(self.pf,self.mf,self.base,self.results/'G0','G0');self.p['risk_reason']='changed';self.write();self.assertTrue(check(self.pf,self.mf,self.results,'G0'))
 def test_release_simulation(self):self.p['mode']=self.m['mode']='release';self.assertTrue(check_plan(self.p,self.m))
 def test_na_guard(self):
  c=next(c for c in self.p['cases'] if c['covers'][0].endswith(':guard'));c['method']='na';c['reason']='fixture';self.assertTrue(check_plan(self.p,self.m))
 def test_manual_evidence(self):
  c=self.p['cases'][0];c['method']='review';self.write();run(self.pf,self.mf,self.base,self.results/'G0','G0');self.assertTrue(check(self.pf,self.mf,self.results,'G0'));f=self.results/'review.txt';f.write_text('synthetic review');save(self.results/'manual.json',{c['id']:{'status':'PASS','actual':'fixture','reviewer':'fixture','environment':'fixture','method_detail':'fixture','revision':self.p['revision'],'plan_sha256':digest(self.pf),'artifact':f.name,'sha256':digest(f),'kind':'review'}});self.assertEqual(check(self.pf,self.mf,self.results,'G0'),[])
if __name__=='__main__':unittest.main()
