#!/usr/bin/env python3
# Reawakens the session that wrote an episode on 31 December, as a copy (--fork-session), and asks it the same question: awake.py EPISODE...
# The cache has run out, so its whole context is written anew: 186K and 226K tokens for the two that were asked.
import os
HERE=os.path.dirname(os.path.abspath(__file__))+"/"; ROOT=HERE.split("/explorations/")[0]+"/"; OUT=ROOT+"tmp/ties-from-the-episodes"     # OUT: the sessions' answers, not in git
import json,subprocess,os,sys,uuid,time
from trial import *
W=dict(l.split('\t')[:2] for l in open(HERE+'../../../accounts/rewrite/evidence/writers.tsv') if l[0]!='#')
out={}
def go(e,tools):
    s,P=sheet(e,False); q=ASKW.replace('You have just written the account of one matter from this talk, so you know how its parts hang together.','Your account stands. One more question, and no file is changed for it: use no tool, and answer from what you have read. Readers have marked the points of the talk, and have tied a point to an earlier one where they saw both. Each of them saw one stretch of the talk at a time, so ties that reach far are often missing. You have read all days of this matter, so you know how they hang together.')
    sid=str(uuid.uuid4()); t=time.time()
    p=subprocess.run(['claude','-p','--resume',W[e],'--fork-session','--session-id',sid,'--model','opus','--effort','high','--tools',*tools,'--output-format','json'],input=q+s,text=True,capture_output=True,cwd=ROOT,env={**{k:v for k,v in os.environ.items() if k not in('CLAUDE_CODE_SESSION_ID','CLAUDE_EFFORT')},'FORTRESS_HEADLESS':'1'})
    try: d=json.loads(p.stdout); d=d[-1] if isinstance(d,list) else d
    except ValueError: return {'err':(p.stdout+p.stderr)[-600:]}
    return {'sid':d.get('session_id'),'usage':{k:v for k,v in (d.get('usage') or {}).items() if k.endswith('tokens')},'s':round(time.time()-t),'text':d.get('result'),'error':d.get('is_error'),'turns':d.get('num_turns'),'dollars':d.get('total_cost_usd')}
if __name__=='__main__':
    for e in sys.argv[1:]:
        r=go(e,['']); print(e,{k:v for k,v in r.items() if k!='text'}); print((r.get('text') or '')[:400]); json.dump(r,open(HERE+'awake-%s.json'%e,'w'))
