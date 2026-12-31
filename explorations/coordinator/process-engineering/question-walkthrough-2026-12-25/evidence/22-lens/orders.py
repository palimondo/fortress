#!/usr/bin/env python3
"""orders.py: the lens "orders against the text". Which of the curator's orders does a text that others work by leave out, weaken or go against?

  orders.py NAME --text REV:PATH[,REV:PATH...] [--was REV:PATH,...] --upto TIME [--since TIME] --about REGEX [--model M] [--effort E] [--chunk N]

Step 1, by script, from the marks: every point of his up to TIME that asks, agrees, settles, refuses or holds from now on, on the subject; to a yes
belongs the text that it answers, since the order stands there. What his own later word replaced is left out.
Step 2, by cheap readers: the orders in pieces, each beside the text (and beside what the text was before, if --was is given).
Step 3, by script: a quotation that doesn't stand where the reader says is struck.
Writes NAME.json and NAME.md. Reads nothing but the marks and git."""
import sys,os,re,json,subprocess,concurrent.futures,tempfile,time,uuid,collections
S='/home/user/fortress/.claude/skills/coordinator/scripts'
sys.path[:0]=[S,S+'/annotate']
import marks as Q
OUT='/tmp/claude-0/s/118795807115/scratchpad/overnight/case-study/orders'
os.makedirs(OUT,exist_ok=True)
arg=lambda n,d=None: sys.argv[sys.argv.index(n)+1] if n in sys.argv else d
def git(x):
    return subprocess.run(['git','-C','/home/user/fortress','show',x],capture_output=True).stdout.decode('utf-8','replace')
def files(spec): return '\n\n'.join('=== FILE %s ===\n%s'%(x.split(':',1)[1],re.sub(r'<!--.*?-->','',git(x),flags=re.S)) for x in spec.split(',')) if spec else ''
def flat(t): return ' '.join(re.sub(r'[*`>#_]+','',t).split())
RULE=re.compile(r"\b(should|must|always|never|role|don'?t|each|every|needs? to|only|no more|supposed)\b",re.I)
def orders(upto,since,about):
    M=Q.Marks('annotations'); pts=M.points; gone=set()
    for i,p in pts.items():
        if M.who(i)=='curator' and M.ts(p)<upto:
            for r in p.get('replaces') or []: gone.add(r if isinstance(r,str) else r.get('id'))
    rx=re.compile(about,re.I); out=[]
    for i,p in sorted(pts.items(),key=lambda x:M.ts(x[1])):
        if M.who(i)!='curator' or not since<=M.ts(p)<upto or i in gone: continue
        act=p['act'].split('+')[0]; more=(p.get('more') or [])+p['act'].split('+')[1:]
        if not(act in('decide','accept') or 'standing' in more or act=='request' and RULE.search(M.text[i.rsplit('.',1)[0]].text[slice(*p['at'])])): continue
        T=M.text[i.rsplit('.',1)[0]].text; a,b=p['at']; w=flat(T[a:b]); ctx=''
        if act=='accept' or len(w)<60:
            seen=[]
            for t in p.get('to') or []:
                j=t.get('id') if isinstance(t,dict) else t
                if j in pts:
                    q=pts[j]; tt=M.text[j.rsplit('.',1)[0]].text; seen.append(flat(tt[max(0,q['at'][0]-150):q['at'][1]+250]))
            for q in re.findall(r'(?:^|\n)>\s?(.+?)(?=\n[^>\n]|\Z)',T[:a],re.S)[-1:]: seen.append(flat(q)[-700:])
            if '***' in T: seen.append(flat(T[max(0,a-1500):a])[-1200:])        # he pastes the text that he answers
            ctx=' | '.join(seen)[:1400]
        if not rx.search(w+' '+ctx): continue
        out.append((i,M.ts(p)[:16],act+('+standing' if 'standing' in more else ''),w[:700],ctx))
    return out
PROMPT='''The curator directs a software project from a phone and doesn't read its files. A session, the coordinator, writes the texts by which workers and the coordinator work. You see what the curator has said on the subject, in the curator's own words with ID and date, and then the text as it stands{{was}}.

Somebody works by this text alone, and does just what it says. Which of the curator's orders would they then break or leave out? Name an order if
- the text goes against it,
- or a part of it that tells somebody what to do stands nowhere in the text, although the text speaks of that very step or lists what belongs to it,
- or the text says it so that a reader would take it otherwise than the curator meant it.

Don't name an order that was for one occasion, that a later order of the curator's has overtaken, that is about something this text has no business with, or that the text carries in other words. Most orders are carried or belong elsewhere. An empty list is a good answer.

# What the curator said

{{orders}}

{{before}}# The text as it stands

{{text}}

# Your answer

A JSON list and nothing else, the clearest first, at most eight: [{"id": "the order's ID", "order": "in one plain sentence what the curator wants", "his": "the words that say it, copied, at most 25 words", "how": "against" or "missing" or "reads otherwise", "text": "the words of the text at the place where it goes wrong or where it should stand, copied, at most 25 words", "then": "what somebody who works by the text would do wrongly, in one sentence", "chance": 0 to 100, how sure you are}]'''
def ask(prompt,model,effort):
    env={k:v for k,v in os.environ.items() if k not in('CLAUDE_CODE_SESSION_ID','CLAUDE_EFFORT')}; env.update(FORTRESS_HEADLESS='1',DISABLE_PROMPT_CACHING='1')
    for _ in range(2):
        with tempfile.TemporaryDirectory() as e:
            r=subprocess.run(['claude','-p','--tools','','--strict-mcp-config','--disable-slash-commands','--setting-sources','','--output-format','json','--model',model,'--effort',effort,'--session-id',str(uuid.uuid4()),'--system-prompt','You answer exactly in the form that is asked for.'],input=prompt,capture_output=True,text=True,cwd=e,env=env,timeout=240)
        try:
            j=json.loads(r.stdout); j=j[-1] if isinstance(j,list) else j; a=j['result']
            return json.loads(a[a.index('['):a.rindex(']')+1]),j.get('total_cost_usd') or 0
        except Exception as x: err=str(x)+' '+(r.stdout+r.stderr)[-300:]
    return [{'id':'-','error':err}],0
def main():
    name=sys.argv[1]; text=files(arg('--text')); was=files(arg('--was')); o=orders(arg('--upto'),arg('--since','2026-08-18'),arg('--about','.'))
    size=int(arg('--chunk','30000')); chunks=[[]]; n=0
    for x in o:
        l='[%s, %s, %s] "%s"%s'%(x[0],x[1],x[2],x[3],' -- it answers: "%s"'%x[4] if x[4] else '')
        if n+len(l)>size: chunks.append([]); n=0
        chunks[-1].append(l); n+=len(l)
    print(name,len(o),'orders in',len(chunks),'pieces; text',len(text),'before',len(was)); sys.stdout.flush()
    if '--dry' in sys.argv: return
    def job(c): return ask(PROMPT.replace('{{was}}',', with what it was before' if was else '').replace('{{orders}}','\n\n'.join(c)).replace('{{before}}','# The text as it was before\n\n'+was+'\n\n' if was else '').replace('{{text}}',text),arg('--model','claude-sonnet-5-6'),arg('--effort','medium'))
    with concurrent.futures.ThreadPoolExecutor(5) as ex: got=list(ex.map(job,chunks))
    ids={x[0]:x for x in o}; ft=flat(text); rows=[]; struck=0; norm=lambda t:re.sub(r'\W+',' ',t).lower().strip()
    for g,_ in got:
        for f in g:
            if 'error' in f: rows.append(f); continue
            i=f['id'] if f['id'] in ids else next((k for k in ids if k.startswith(f['id'][:13])),None)
            if not i: struck+=1; continue
            hay=norm(ids[i][3]+' '+ids[i][4]); f['his_ok']=all(norm(p) in hay for p in re.split(r'\.\.\.|…|\[.*?\]',f['his']) if p.strip()); f['text_ok']=all(norm(p) in norm(ft) for p in re.split(r'\.\.\.|…|\[.*?\]',f['text']) if p.strip()); f['id']=i; f['ts']=ids[i][1]; rows.append(f)
    rows.sort(key=lambda f:-f.get('chance',0))
    json.dump(rows,open('%s/%s.json'%(OUT,name),'w'),ensure_ascii=False,indent=1)
    print('named',len(rows),'struck',struck,'dollars',round(sum(c for _,c in got),2))
    for f in rows: print(f.get('chance'),f['id'],f.get('ts','')[5:],f.get('how'),'|',f.get('order'),'|',f.get('text','')[:120],'|',f.get('then',''),'' if f.get('his_ok') else '(his words not found)',f.get('error',''))
if __name__=='__main__': main()
