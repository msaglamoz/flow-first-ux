"""Run an actual pytest assertion suite through the full pipeline, not a fabricated report."""
import os,subprocess,sys,unittest
from pathlib import Path
import test_pipeline_selftest as fixtures
from evidence_integrity import snapshot
from test_pipeline import save,begin,collect

class RealReportTests(unittest.TestCase):
 def test_real_framework_pass_and_fail(self):
    f=fixtures.PipelineTests('test_plan');f.setUp()
    try:
        (f.project/'test_real.py').write_text('import os\nfrom pathlib import Path\ndef test_result():\n    assert not (Path(os.environ["FLOW_FIRST_REPORT"]).parents[2]/"fail.flag").exists()\n',encoding='utf-8')
        subprocess.run(['git','-C',str(f.project),'add','test_real.py'],check=True)
        subprocess.run(['git','-C',str(f.project),'-c','user.name=Fixture','-c','user.email=fixture@example.invalid','-c','commit.gpgsign=false','commit','-m','actual pytest test'],check=True,stdout=subprocess.DEVNULL)
        s=snapshot(f.project,f.e);rev=s['revision'];f.m['revision']=f.p['revision']=f.baseline['revision']=rev
        for rec in list(f.m['rules'].values())+list(f.m['gates'].values()):
            for e in rec['evidence']:e['revision']=rev
        c=f.p['cases'][0];c.update({'producer':'pytest','assertion_path':'test_real.py','assertion_line':4,'expected_tests':['test_real.test_result'],'assertion':'fixture fails on explicit negative condition'})
        f.write()
        def external_test(run_id,supersedes=()):
            out=f.results/run_id;entry=begin(f.pf,f.mf,f.project,out,'G0',supersedes)[0]
            env=dict(os.environ,FLOW_FIRST_REPORT=str(out/entry['report']),PYTHONDONTWRITEBYTECODE='1')
            result=subprocess.run([sys.executable,'-m','pytest','-q','-p','no:cacheprovider','--junitxml',str(out/entry['report']),'test_real.py'],cwd=f.project,env=env)
            f.meta(out,entry,result.returncode)
            rows=collect(f.pf,f.mf,f.project,out,'G0')
            if rows[0]['status']=='PASS':f.link(rows[0]['id'],out/rows[0]['report'])
            return rows
        rows=external_test('G0')
        self.assertEqual(rows[0]['status'],'PASS',rows[0].get('error'))
        self.assertEqual(f.check_gate(),[])
        (f.e/'fail.flag').touch()
        rows=external_test('failure',('G0',))
        self.assertEqual(rows[0]['status'],'FAIL')
        self.assertTrue(f.check_gate())
    finally:f.tearDown()
if __name__=='__main__':unittest.main()
