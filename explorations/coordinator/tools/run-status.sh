#!/bin/bash
# What a running Workflow run does now, for the coordinator's check-in, in two lines: how many of its agents
# are done, which work and how many seconds ago each last wrote, the free disk space, the machine's last start
# and the transcript backup's last pass.
#
#   run-status.sh RUN_ID          two lines
#   run-status.sh RUN_ID --long   a line for each agent, with the start of its result
set -u
R=$(ls -d ~/.claude/projects/*/*/subagents/workflows/"$1" 2>/dev/null | head -1)
[ -n "$R" ] || { echo "run-status: no folder of run $1"; exit 1; }
python3 -I - "$R" "${2:-}" <<'PY'
import json,sys,os,time
R,long=sys.argv[1],sys.argv[2]=='--long'; lab={}; done={}
for l in open(R+'/journal.jsonl'):
    d=json.loads(l)
    if d.get('type')=='started': lab[d['agentId']]=d.get('label')
    if d.get('type')=='result': done[d['agentId']]=json.dumps(d.get('result'))[:260]
def age(a):
    f=R+'/agent-'+a+'.jsonl'
    return '%d s'%(time.time()-os.path.getmtime(f)) if os.path.exists(f) else 'nothing written'
if long:
    for a,n in lab.items(): print(n, 'DONE '+done[a] if a in done else age(a))
work=[a for a in lab if a not in done]
print('%s done %d; at work: %s'%(time.strftime('%H:%M',time.gmtime()), len(done), ', '.join(lab[a]+' '+age(a) for a in work) or 'nobody'))
PY
echo "free $(df -h / | awk 'NR==2{print $4}'), up since $(uptime -s), backup $(tail -1 /home/user/fortress-transcripts-blinded/.backup.log | grep -o '^[^ ]*\|push=.*' | paste -sd' ')"
