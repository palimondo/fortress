#!/bin/bash
# What a running Workflow run does now, for the coordinator's check-in, in two lines: how many of its agents
# are done, which work and how many seconds ago each last wrote, the free disk space, the machine's last start
# and the transcript backup's last pass. A line more for each step that the curator has to hear of at once: one that a
# skeptic, the review or a repair reported with staysOpen, or for which a judge stopped (climb-batch-workflow.md, "A step that waits for the curator").
#
#   run-status.sh RUN_ID          two lines
#   run-status.sh RUN_ID --long   a line for each agent, with the start of its result
set -u
R=$(ls -d ~/.claude/projects/*/*/subagents/workflows/"$1" 2>/dev/null | head -1)
[ -n "$R" ] || { echo "run-status: no folder of run $1"; exit 1; }
python3 -I - "$R" "${2:-}" <<'PY'
import json,sys,os,time
R,long=sys.argv[1],sys.argv[2]=='--long'; lab={}; done={}; hold={}
for l in open(R+'/journal.jsonl'):
    d=json.loads(l)
    if d.get('type')=='started': lab[d['agentId']]=d.get('label')
    if d.get('type')=='result':
        r=d.get('result'); n=lab.get(d['agentId']) or ''; done[d['agentId']]=json.dumps(r)[:260]
        # Whoever worked last on a rung says what stands in it, so a repair round's list takes the place of the skeptic's.
        if isinstance(r,dict) and n.split(':')[0] in ('skeptic','repair','review'):
            rung=':' in n and not n.startswith(('repair:review','repair:gate'))
            hold[n.split(':')[1] if rung else n]=[n+': '+str(p.get('point'))+' ('+str(p.get('evidence'))+')' for p in r.get('pointsReached') or [] if isinstance(p,dict) and p.get('staysOpen')]
        if isinstance(r,dict) and n.startswith('judge:') and r.get('decision')=='stop' and r.get('curatorsStep'): hold[n]=[n+': '+str(r.get('summary'))]
def age(a):
    f=R+'/agent-'+a+'.jsonl'
    return '%d s'%(time.time()-os.path.getmtime(f)) if os.path.exists(f) else 'nothing written'
if long:
    for a,n in lab.items(): print(n, 'DONE '+done[a] if a in done else age(a))
work=[a for a in lab if a not in done]
print('%s done %d; at work: %s'%(time.strftime('%H:%M',time.gmtime()), len(done), ', '.join(lab[a]+' '+age(a) for a in work) or 'nobody'))
for x in sum(hold.values(),[]): print('FOR THE CURATOR, at once: '+x)
PY
echo "free $(df -h / | awk 'NR==2{print $4}'), up since $(uptime -s), backup $(tail -1 /home/user/fortress-transcripts-blinded/.backup.log | grep -o '^[^ ]*\|push=.*' | paste -sd' ')"
