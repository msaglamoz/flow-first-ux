"""Create an intentionally incomplete, source-bound test plan from reviewed records."""
import argparse,json,sys
from pathlib import Path
from evidence_integrity import snapshot,digest,verify_inventory
from test_pipeline import obligations,load
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest',type=Path);p.add_argument('--project',type=Path,required=True)
    p.add_argument('--risk',choices=['low','medium','high'],required=True);p.add_argument('--risk-reason',required=True);p.add_argument('--preparer',required=True)
    a=p.parse_args()
    try:
        m=load(a.manifest);root=a.manifest.resolve().parent;snap=snapshot(a.project,root)
        if m['revision']!=snap['revision']:raise ValueError('Manifest revision must equal measured source fingerprint')
        baseline=root/'inventory-baseline.json';flow=root/'flow-model.json';b=load(baseline)
        plan={'revision':snap['revision'],'mode':m['mode'],'risk':a.risk,'risk_reason':a.risk_reason,'preparer':a.preparer,'inventory_source':b['scope'],'inventory':b['inventory'],'empty_inventory_reasons':b.get('empty_inventory_reasons',{}),'inventory_baseline':{'path':baseline.name,'sha256':digest(baseline)},'flow_model':{'path':flow.name,'sha256':digest(flow)},'cases':[]}
        verify_inventory(plan,a.project.resolve(),root,snap)
        for i,(target,gate) in enumerate(sorted(obligations(plan,m).items()),1):
            plan['cases'].append({'id':f'T{i:04}','covers':[target],'gate':gate,'source':'','scenario':'','expected':'','method':'pending'})
        dest=root/'test-plan.json'
        with dest.open('x',encoding='utf-8') as f:json.dump(plan,f,indent=2,ensure_ascii=False);f.write('\n')
        print(str(dest)+': pending cases created; not test evidence')
        return 0
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:print('BLOCK: '+str(e),file=sys.stderr);return 1
if __name__=='__main__':sys.exit(main())
