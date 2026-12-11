import copy,hashlib,tempfile,unittest
from pathlib import Path
from validate_gates import validate,RULES,GATES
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
if __name__=='__main__':unittest.main()
