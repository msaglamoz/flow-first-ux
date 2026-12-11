"""Check declared task graphs and enumerate transition test obligations."""
import argparse,json,sys
from pathlib import Path
def validate_flow(model,inventory):
    errors=[]
    def req(ok,msg):
        if not ok:errors.append(msg)
    tasks=model.get('tasks',[])
    req(len(tasks)==len({t['id'] for t in tasks}) and {t['id'] for t in tasks}=={t['id'] for t in inventory['task']},'Flow/task inventory mismatch')
    all_edges=[]; all_states=[]
    for task in tasks:
        tid=task['id']; states=task['states']; edges=task['transitions']; all_edges.extend(e['id'] for e in edges)
        by={s['id']:s for s in states}; initial=task.get('initial'); all_states.extend(by)
        req(len(by)==len(states) and initial in by,tid+': invalid states/initial')
        finals={s['id'] for s in states if s.get('terminal') in ('success','failure','cancelled')}
        success={s['id'] for s in states if s.get('terminal')=='success'}
        req(bool(success),tid+': no success terminal')
        req(not any(s.get('terminal') not in (None,'success','failure','cancelled') for s in states),tid+': invalid terminal kind')
        reachable={initial}; reverse=set(finals)
        seen_events=set()
        for e in edges:
            signature=(e.get('from'),e.get('event'),e.get('guard'))
            req(signature not in seen_events,tid+': duplicate event/guard in same state')
            seen_events.add(signature)
            key=e['id']; req(e.get('from') in by and e.get('to') in by,key+': unknown state')
            req(e.get('from') not in finals,key+': transition leaves terminal')
            req(e.get('trigger') in ('user','system'),key+': missing trigger type')
            req(all(isinstance(e.get(k),str) and e[k].strip() for k in ('event','guard','postcondition','source')),key+': incomplete transition contract')
            if e.get('to') in success:
                req(e.get('verified_result') is True,key+': unverified success transition')
            if e.get('trigger')=='user':req(bool(e.get('action_reason')),key+': user interaction not justified')
        for _ in states:
            reachable|={e['to'] for e in edges if e['from'] in reachable}
            reverse|={e['from'] for e in edges if e['to'] in reverse}
        req(set(by)<=reachable,tid+': unreachable state')
        req(set(by)<=reverse,tid+': state cannot reach terminal')
        req(not (initial in success and edges),tid+': initial success bypass')
        if not edges:req(bool(task.get('static_reason')),tid+': no transitions needs justification')
    req(len(all_edges)==len(set(all_edges)) and set(all_edges)=={t['id'] for t in inventory['transition']},'Flow/transition inventory mismatch')
    req(len(all_states)==len(set(all_states)) and set(all_states)=={s['id'] for s in inventory['state']},'Flow/state inventory mismatch')
    return errors
def scenarios(model):
    return [{'task':t['id'],'transition':e['id'],'checks':['success','guard','error','cancel','retry','late-duplicate'],'source':e['source']} for t in model['tasks'] for e in t['transitions']]
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('model',type=Path);p.add_argument('plan',type=Path);a=p.parse_args()
    try:
        m=json.loads(a.model.read_text(encoding='utf-8')); plan=json.loads(a.plan.read_text(encoding='utf-8')); errors=validate_flow(m,plan['inventory'])
        print('\n'.join(errors) if errors else json.dumps(scenarios(m),indent=2));sys.exit(bool(errors))
    except (OSError,ValueError,KeyError,TypeError) as e:print('BLOCK: '+str(e));sys.exit(1)
