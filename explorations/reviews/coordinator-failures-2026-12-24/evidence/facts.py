#!/usr/bin/env python3
"""facts.py DIR WHAT...: the coordinating session's state at a moment. DIR holds events.jsonl and render.py's messages.jsonl.

WHAT is C0123 (the state in which the coordinator wrote the reply that C0123 answers: the last model call before it) or a UTC time
(2026-10-12T15:53, the last call at or before it). One tab-separated line each:
  what, time, context (K tokens), hours and curator messages since the last boot (compaction, clear or session start), model, effort,
  the message before it: its length without quotes, its paragraphs, then the turn's tool calls and tokens written.
  --all            every message (the table for the rates)
  --rule REGEX     also: was a rule loaded? For each coordinator document put in the context since the boot, the text it had then
                   (git, at the load's time) is searched for REGEX. Prints yes with the file and line, no, or nothing loaded.
"""
import json,sys,re,subprocess,bisect,datetime
REPO='/home/user/fortress'
def T(s): return datetime.datetime.fromisoformat((s+(':00' if len(s)==16 else '')).replace('Z','')+'+00:00').timestamp()
def git(*a): return subprocess.run(['git','-C',REPO,*a],capture_output=True,text=True,errors='replace').stdout
_memo={}
def text_at(f,ts):
    for p in ('.claude/skills/'+f,'explorations/'+f):
        k=(p,ts[:13])
        if k not in _memo:
            c=git('rev-list','-1','--before='+ts,'main','--',p).strip(); _memo[k]=git('show',f'{c}:{p}') if c else ''
        if _memo[k]: return p,_memo[k]
    return f,''
def rule(m,rx):
    hits=[]
    for f,ts in m['loaded'].items():
        p,t=text_at(f,ts)
        for n,l in enumerate(t.splitlines(),1):
            if re.search(rx,l,re.I): hits.append(f'{p}:{n}'); break
    return 'yes '+' '.join(hits) if hits else 'no, in '+str(len(m['loaded']))+' files' if m['loaded'] else 'nothing loaded'
def main(a):
    rx=None
    if '--rule' in a: i=a.index('--rule'); rx=a[i+1]; del a[i:i+2]
    d=a.pop(0); M=[json.loads(l) for l in open(d+'/messages.jsonl')]; by={m['id']:i for i,m in enumerate(M)}
    if '--all' in a: a=[m['id'] for m in M]
    ev=None
    print('what\ttime\tctxK\thours\tnmsg\tmodel\teffort\tprev_chars\tprev_paras\tcalls\twrittenK'+('\trule' if rx else ''))
    for w in a:
        if w in by: m=dict(M[by[w]]); p=M[by[w]-1] if by[w] else None
        else:
            if ev is None: ev=[e for e in map(json.loads,open(d+'/events.jsonl')) if e['k']=='_call' or e['k']=='event' and e['what'] in('compaction','command') or 'ld' in e]
            j=bisect.bisect_right([m['ts'] for m in M],w+'~'); p=M[j-1]; q=M[j] if j<len(M) else dict(p); m=dict(q); m['ts']=w; b=p['boot'] if p['sid']==q['sid'] else q['boot']; ld=dict(p['loaded'])
            for e in ev:
                if e['ts']>w+'~': break
                if e['k']=='_call': m.update(ctx=e['ctx'],model=e['model'],effort=e['effort'])
                if e['k']=='event' and (e['what']=='compaction' or e['text'].startswith('/clear')): b=e['ts']; ld={}
                for f in e.get('ld',[]): ld[f]=e['ts']
            m.update(boot=b,loaded=ld,nboot=sum(1 for x in M if b<=x['ts']<=w+'~'))
        r=[w,m['ts'][:19],m['ctx']//1000,round((T(m['ts'][:19])-T(m['boot'][:19]))/3600,1),m['nboot'],(m['model'] or '').replace('claude-',''),m['effort'],p and p['chars'],p and p['paras'],m['calls_before'],(m['cw_before']+m['out_before'])//1000]
        print('\t'.join(map(str,r+([rule(m,rx)] if rx else []))))
if __name__=='__main__': main(sys.argv[1:])
