import copy,hashlib,tempfile,unittest
from pathlib import Path
from validate_gates import validate,finding_notices,RULES,GATES
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.base=Path(self.tmp.name);(self.base/'fixture.txt').write_text('SYNTHETIC TEST FIXTURE, not UX evidence')
  e={'path':'fixture.txt','sha256':hashlib.sha256((self.base/'fixture.txt').read_bytes()).hexdigest(),'source':'fixture','expected':'fixture','actual':'fixture','environment':'unit test','test_id':'FIXTURE','revision':'fixture','kind':'simulation'}
  self.rec={'status':'PASS','evidence':[e]};self.m={'standard':'UX-001','version':'3.1.0','mode':'prototype','revision':'fixture','scope':'synthetic test only','gates':{g:copy.deepcopy(self.rec) for g in GATES},'rules':{r:copy.deepcopy(self.rec) for r in RULES},'findings':[],'review':{'kind':'same-agent','reviewer':'fixture','limitations':'Synthetic fixture'}}
 def tearDown(self):self.tmp.cleanup()
 def check(self):return validate(self.m,self.base)
 def test_valid_structure(self):self.assertEqual(self.check(),[])
 def test_missing_rule(self):del self.m['rules']['PF-10'];self.assertTrue(self.check())
 def test_failed_gate(self):self.m['gates']['G2']['status']='FAIL';self.assertTrue(self.check())
 def test_blocked_gate(self):self.m['gates']['G2']['status']='BLOCKED';self.assertTrue(self.check())
 def test_no_evidence(self):self.m['rules']['PF-10']['evidence']=[];self.assertTrue(self.check())
 def test_stale_evidence(self):self.m['revision']='new';self.assertTrue(self.check())
 def test_bad_hash(self):self.m['rules']['PF-10']['evidence'][0]['sha256']='0'*64;self.assertTrue(self.check())
 def test_escape(self):self.m['rules']['PF-10']['evidence'][0]['path']='../outside';self.assertTrue(self.check())
 def test_open_finding(self):self.m['findings']=[{'id':'F1','status':'OPEN','description':'Critical'}];self.assertTrue(self.check())
 def test_release_mock(self):self.m['mode']='release';self.assertTrue(self.check())
 def test_core_na(self):self.m['rules']['PF-01']={'status':'N/A','reason':'A plausible but invalid reason'};self.assertTrue(self.check())
 def test_no_review(self):self.m['review']={'kind':'pending'};self.assertTrue(self.check())
 def test_blocked_gate_not_reported_as_na(self):self.m['gates']['G2']['status']='BLOCKED';self.assertEqual(self.check(),['G2: BLOCKED prevents acceptance'])
 def test_na_gate_rejected(self):self.m['gates']['G2']['status']='N/A';self.assertIn('G2: gate cannot be N/A',self.check())
 def test_early_gate(self):self.m['gates']['G5']['status']='BLOCKED';self.assertEqual(validate(self.m,self.base,'G0'),[])
 def test_missing_file(self):(self.base/'fixture.txt').unlink();self.assertTrue(self.check())
 def finding(self,**kw):
  self.m['findings']=[dict(id='F1',status='OPEN',description='Synthetic defect',**kw)]
 def test_unclassified_blocks_all_gates(self):
  self.finding()
  for gate in GATES:
   with self.subTest(gate=gate):self.assertIn('finding F1: valid blocking_gate required (G0-G6)',validate(self.m,self.base,gate))
 def test_invalid_gate_blocks_early(self):
  for gate in ('G7','g0',None,[],1):
   self.finding(blocking_gate=gate);self.assertTrue(validate(self.m,self.base,'G0'))
 def test_every_gate_boundary(self):
  for idx,gate in enumerate(GATES):
   self.finding(blocking_gate=gate)
   for current in GATES:
    with self.subTest(blocker=gate,current=current):
     errors=validate(self.m,self.base,current)
     self.assertEqual(bool(errors),int(current[1])>=idx)
     self.assertIn('F1',finding_notices(self.m,current)[0])
 def test_future_open_finding_visible(self):
  self.finding(blocking_gate='G6')
  self.assertEqual(validate(self.m,self.base,'G0'),[])
  self.assertIn('OPEN — BLOCKS G6',finding_notices(self.m,'G0')[0])
 def test_critical_cannot_be_deferred(self):
  self.finding(blocking_gate='G6',severity='critical')
  self.assertIn('unresolved critical finding: F1',validate(self.m,self.base,'G0'))
 def test_critical_blocks_g0(self):
  self.finding(blocking_gate='G0',severity='critical')
  self.assertTrue(validate(self.m,self.base,'G0'))
 def test_duplicate_id_rejected(self):
  self.finding(blocking_gate='G6')
  self.m['findings'].append(copy.deepcopy(self.m['findings'][0]))
  self.assertIn('duplicate finding ID: F1',validate(self.m,self.base,'G0'))
 def test_closed_without_evidence(self):
  self.m['findings']=[{'id':'F1','status':'CLOSED','description':'Defect'}]
  self.assertTrue(validate(self.m,self.base,'G0'))
 def test_closed_with_evidence(self):
  self.m['findings']=[{'id':'F1','status':'CLOSED','description':'Defect','evidence':copy.deepcopy(self.rec['evidence'])}]
  self.assertEqual(self.check(),[])
  self.assertEqual(finding_notices(self.m),[])
if __name__=='__main__':unittest.main()
