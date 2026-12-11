"""Run an actual pytest assertion suite through the full pipeline, not a fabricated report."""
import os,subprocess,sys,unittest
from pathlib import Path
import test_pipeline_selftest as fixtures
from evidence_integrity import snapshot
from test_pipeline import save

class RealReportTests(unittest.TestCase):
 def test_real_framework_pass_and_fail(self):
    f=fixtures.PipelineTests('test_plan');f.setUp()
    try:
        (f.project/'test_real.py').write_text('import os\nfrom pathlib import Path\ndef test_result():\n    assert not (Path(os.environ["FLOW_FIRST_REPORT"]).parents[2]/"fail.flag").exists()\n',encoding='utf-8')
        (f.project/'runner.py').write_text('import os,subprocess,sys\nsys.exit(subprocess.run([sys.executable,"-m","pytest","-q","-p","no:cacheprovider","--junitxml",os.environ["FLOW_FIRST_REPORT"],"test_real.py"]).returncode)\n',encoding='utf-8')
        subprocess.run(['git','-C',str(f.project),'add','test_real.py','runner.py'],check=True)
        subprocess.run(['git','-C',str(f.project),'-c','user.name=Fixture','-c','user.email=fixture@example.invalid','-c','commit.gpgsign=false','commit','-m','actual pytest test'],check=True,stdout=subprocess.DEVNULL)
        s=snapshot(f.project,f.e);rev=s['revision'];f.m['revision']=f.p['revision']=f.baseline['revision']=rev
        for rec in list(f.m['rules'].values())+list(f.m['gates'].values()):
            for e in rec['evidence']:e['revision']=rev
        c=f.p['cases'][0];c.update({'argv':[sys.executable,'runner.py'],'assertion_path':'test_real.py','assertion_line':4,'expected_tests':['test_real.test_result'],'assertion':'fixture fails on explicit negative condition'})
        f.write();rows=f.run_gate()
        self.assertEqual(rows[0]['status'],'PASS',rows[0].get('error'))
        self.assertEqual(f.check_gate(),[])
        (f.e/'fail.flag').touch()
        rows=f.run_gate(name='failure',supersedes=('G0',))
        self.assertEqual(rows[0]['status'],'FAIL')
        self.assertTrue(f.check_gate())
    finally:f.tearDown()
if __name__=='__main__':unittest.main()
