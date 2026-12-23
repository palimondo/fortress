#!/usr/bin/env python3
# For each climb batch run and record-landing run in the journals: first and last agent time, and for each batch the first
# commit of its post-batch review. Reads the live journals and the backup; prints UTC.
import json,glob,os,subprocess,re
LIVE='/root/.claude/projects/*/*/subagents/workflows/*/'
BK='/home/user/fortress-transcripts-blinded/projects/**/'
runs={}
def text(p):
    if os.path.isdir(p): return ''.join(open(q,errors='replace').read() for q in sorted(glob.glob(p+'/*')))
    return open(p,errors='replace').read()
for j in glob.glob(LIVE+'journal.jsonl')+glob.glob(BK+'journal.jsonl*',recursive=True):
    r=[x for x in j.split('/') if x.startswith('wf_')]
    if not r: continue
    t=text(j)
    if r[0] not in runs or len(t)>len(runs[r[0]][1]): runs[r[0]]=(os.path.dirname(j),t)
def span(d,a):
    f=l=None; brief=''
    for p in glob.glob(d+'/agent-'+a+'.jsonl*'):
        for q in (sorted(glob.glob(p+'/*')) if os.path.isdir(p) else [p]):
            for line in open(q,errors='replace'):
                if not brief:
                    m=re.search(r'climb batch ([0-9]+[a-zN.0-9]*)',line,re.I)
                    if m: brief=m.group(1)
                m=re.search(r'"timestamp":"([^"]{19})',line)
                if m:
                    x=m.group(1)
                    if f is None or x<f: f=x
                    if l is None or x>l: l=x
    return f,l,brief
# A brief can name another batch before its own, and a letter batch has no digit: these are set by hand.
NAMES={'wf_69fd75ae-f60':'38','wf_aabc0cb2-d31':'repair','wf_4ba3c084-2b3':'N','wf_568733d7-19c':'7R'}
rows=[]
for r,(d,t) in runs.items():
    ev=[]
    for line in t.split('\n'):
        try: ev.append(json.loads(line))
        except Exception: pass
    st=[e for e in ev if e.get('type')=='started']
    if not st: continue
    labs=[str(e.get('label')) for e in st]
    kind='batch' if any(x.startswith('rung:') or x=='commit' for x in labs) else 'landing' if labs[0]=='sort' else None
    if not kind: continue
    f0,_,b=span(d,st[0]['agentId'])
    if kind=='batch' and not b:
        for e in st[1:3]:
            b=span(d,e['agentId'])[2]
            if b: break
    b=NAMES.get(r,b)
    if not f0: f0=min([x for x in (span(d,e['agentId'])[0] for e in st) if x] or [None])
    ends=[(span(d,e['agentId'])[1],e.get('label')) for e in st[-3:]]
    ends=[x for x in ends if x[0]]
    e=max(ends) if ends else ('?','?')
    rows.append((f0 or '?',kind,b,r,e[0],e[1],len(st)))
for x in sorted(rows): print('%s  %-8s %-6s %s  ended %s (%s), %d agents'%(x[0],x[1],x[2],x[3],x[4],x[5],x[6]))
