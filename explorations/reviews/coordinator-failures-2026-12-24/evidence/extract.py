#!/usr/bin/env python3
"""extract.py OUT.jsonl SOURCE...: the coordinating session's conversation as clean events, one JSON object a line, in time order.

SOURCE is a transcript (.jsonl) or a folder of its parts (.jsonl.parts). Copies of one record in several sources count once (by uuid).
Event kinds: curator (typed text; via=typed|queued, or a comment on a page, via=page, its time cut to the minute), coord (the coordinator's text, final=true for a text that ended a turn: no tool call follows it before the next prompt or text),
tool (one tool call, in a few words), note (a task notification), report (a worker's hand-back), event (compaction, clear, interrupt,
restart, model change, slash command), _call (one model call's usage). Each curator event carries the state at that moment:
ctx (tokens in the context at the last model call before it), model, effort (of that call), boot (time of the last compaction, clear or
session start), nboot (curator messages since then), sent (when it was typed, if it waited 30 s or more in the queue), loaded (skill files put in the context since then, with their times).
"""
import json,sys,os,re,glob,collections,datetime
SINCE='2026-09-08'
MARK=re.compile(r"\s*(<system-reminder|<task-notification|<command-|<local-command|<bash-|<webhook|<wake|<agent-message|<cross-session|Stop hook|This session is being continued|\[Request interrupted|Caveat:|\[Image: source|Base directory for this skill|\(Re-invocation|\[SYSTEM NOTIFICATION|Another Claude session|This session's worker process)")
def text_of(c):
    if isinstance(c,str): return c
    return '\n'.join(b.get('text','') if b.get('type')=='text' else '['+str(b.get('type'))+']' for b in c if isinstance(b,dict))
squash=lambda t:re.sub(r'\s+',' ',t.replace('[image]','')).strip()[:200]
secs=lambda t:datetime.datetime.fromisoformat(t.replace('Z','+00:00')).timestamp()
def tool_line(b):
    n=b['name']; i=b.get('input') or {}
    d=lambda *k: next((str(i[x]) for x in k if i.get(x)),'')
    if n=='Bash': s=d('description') or d('command')[:100]
    elif n in('Read','Edit','Write','NotebookEdit'): s=d('file_path').replace('/home/user/fortress/','')
    elif n in('Agent','Task'): s=f"[{i.get('model','')} {i.get('subagent_type','')} {i.get('effort','')}] {d('description')}"
    elif n=='Skill': s=d('skill')
    elif n=='Workflow': s=(d('name') or d('scriptPath') or 'inline')+(' resume '+i['resumeFromRunId'] if i.get('resumeFromRunId') else '')
    elif n=='SendMessage': s=d('to')+': '+d('message')[:100]
    elif n=='ArtifactComments': s=d('action')+' '+d('body','text','message')[:100]
    elif n=='Artifact': s=d('action')+' '+d('file_path','url')[-60:]
    elif 'send_later' in n or 'create_trigger' in n: n='send_later'; s=d('at','delay_minutes','run_once_at')+' '+d('message','prompt')[:80]
    elif n=='AskUserQuestion': s=json.dumps(i)[:300]
    else: s=json.dumps(i)[:90]
    return n+': '+' '.join(s.split())
ROW=re.compile(r'^  \[(.+?) — (\d{4}-\d\d-\d\dT\d\d:\d\d)[^\]\n]*\]\n((?:      [0-9a-f]{8}\| ?.*\n?)*)',re.M)
def page_comments(t):
    """The rows of an ArtifactComments read: (thread, place, by, minute, text). The curator's rows start "the user"; "Claude (via the user)" is the coordinator."""
    for th in re.split(r'^(?=Thread [0-9a-f-]{36})',t,flags=re.M)[1:]:
        tid=th[7:15]; loc=re.search(r'\[location\] (.*)',th); on=re.search(r'\[on text\] (.*)',th)
        place=((loc.group(1)[:80] if loc else '')+(' | on: '+on.group(1)[:240] if on else '')).strip()
        for m in ROW.finditer(th):
            yield tid,place,m.group(1),m.group(2),re.sub(r'^      [0-9a-f]{8}\| ?','',m.group(3),flags=re.M).strip()
def main(out,srcs):
    ev=[]; seen=set(); rows=set(); sent=collections.defaultdict(set)
    for s in srcs:
        for p in (sorted(glob.glob(s+'/*.jsonl')) if os.path.isdir(s) else [s]):
            for ln,l in enumerate(open(p,errors='replace')):
                if '"timestamp"' not in l: continue
                try: r=json.loads(l)
                except Exception: continue
                t=r.get('type'); ts=r.get('timestamp')
                if t=='queue-operation' and r.get('operation')=='enqueue' and r.get('content') and ts>=SINCE: sent[squash(text_of(r['content']))].add(ts)
                if t not in('user','assistant','attachment','system') or r.get('isSidechain') or not ts or ts<SINCE: continue
                u=r.get('uuid')
                if u in seen: continue
                seen.add(u)
                b=dict(ts=ts,sid=(r.get('sessionId') or '')[:8],uuid=u)
                add=lambda **k: ev.append({**b,**k})
                if t=='assistant':
                    m=r['message']; us=m.get('usage') or {}
                    if m.get('model')=='<synthetic>':
                        add(k='event',what='synthetic',text=text_of(m['content'])[:300]); continue
                    ctx=us.get('input_tokens',0)+us.get('cache_read_input_tokens',0)+us.get('cache_creation_input_tokens',0)
                    ef=r.get('effort'); ef=ef.get('level',json.dumps(ef)) if isinstance(ef,dict) else ef
                    add(k='_call',mid=m.get('id'),ctx=ctx,out=us.get('output_tokens',0),cw=us.get('cache_creation_input_tokens',0),model=m.get('model'),effort=ef)
                    for c in m['content']:
                        if c.get('type')=='text' and c['text'].strip(): add(k='coord',text=c['text'].strip())
                        elif c.get('type')=='tool_use':
                            e=dict(k='tool',text=tool_line(c)); i=c.get('input') or {}
                            ld=[]
                            if c['name']=='Skill': ld=[str(i.get('skill'))+'/SKILL.md']
                            elif c['name'] in('Read','Bash'): ld=re.findall(r'(?:\.claude/skills/|explorations/)((?:coordinator|fortress-repo|cloud-container|remote-container)/(?:references/)?[\w-]+\.md)',str(i.get('file_path') or i.get('command') or ''))
                            if ld: e['ld']=ld
                            add(**e)
                elif t=='system':
                    if r.get('subtype')=='compact_boundary':
                        cm=r.get('compactMetadata') or {}
                        add(k='event',what='compaction',text=f"compaction ({cm.get('trigger')}, {(cm.get('preTokens') or 0)//1000}K before)")
                elif t=='attachment':
                    a=r['attachment']
                    if a.get('type')=='queued_command':
                        tx=text_of(a.get('prompt') or ''); ok=(a.get('origin') or {}).get('kind')
                        if tx.lstrip().startswith('<agent-message') or ok=='peer': add(k='report',text=tx[:900])
                        elif a.get('commandMode')=='prompt' and ok in(None,'human') and not MARK.match(tx): add(k='curator',via='queued',text=tx.strip())
                        else: add(k='note',text=tx[:1500])
                    elif a.get('type')=='model': add(k='event',what='model',text=(a.get('identity') or {}).get('modelId',''))
                else:
                    c=r['message']['content']
                    if isinstance(c,list) and any(x.get('type')=='tool_result' for x in c):
                        for x in c:
                            if x.get('type')=='tool_result':
                                rx=text_of(x.get('content') or '')
                                if 'BEGIN ARTIFACT COMMENTS' in rx:
                                    for tid,place,by,minute,body in page_comments(rx):
                                        if not body or minute<SINCE or (tid,minute,body[:60]) in rows: continue
                                        rows.add((tid,minute,body[:60]))
                                        me=by.startswith('Claude')
                                        ev.append({**b,'ts':minute+':00.000Z','uuid':tid,'k':'coord' if me else 'curator','via':'page','place':place,'text':body,**({'final':True} if me else {})})
                                if x.get('is_error') and ('denied' in rx[:400] or "doesn't want" in rx[:300]): add(k='event',what='denied',text=rx[:250])
                        continue
                    tx=text_of(c); ok=(r.get('origin') or {}).get('kind')
                    if r.get('isCompactSummary'): continue
                    if tx.startswith('Stop hook feedback'): add(k='event',what='hook',text=tx[19:220]); continue
                    cm=re.search(r'<command-name>(.*?)</command-name>.*?<command-args>(.*?)</command-args>',tx,re.S)
                    if cm: add(k='event',what='command',text=cm.group(1)+' '+cm.group(2)[:600])
                    elif '[Request interrupted' in tx[:60]: add(k='event',what='interrupt',text=tx[:80])
                    elif ok=='peer' or 'Another Claude session' in tx[:60]: add(k='report',text=tx[:900])
                    elif (ok=='human' or (ok is None and not r.get('isMeta'))) and not MARK.match(tx): add(k='curator',via='typed',text=tx.strip())
                    elif '<task-notification' in tx or 'Artifact comment' in tx: add(k='note',text=tx[:1500])
                    elif 'restarted' in tx[:200]: add(k='event',what='restart',text=tx[:300])
    typed=[(e['ts'][:15],e['text']) for e in ev if e['k']=='curator' and e['via']!='page']
    ev=[e for e in ev if not (e.get('via')=='page' and e['k']=='curator' and any(t==e['ts'][:15] and e['text'][:60] in x for t,x in typed))]
    ev.sort(key=lambda e:e['ts'])
    st={}
    for e in ev:
        s=st.setdefault(e['sid'],dict(ctx=0,model=None,effort=None,boot=e['ts'],nboot=0,loaded={}))
        if e['k']=='_call': s.update(ctx=e['ctx'],model=e['model'],effort=e['effort'])
        if e['k']=='event' and (e['what']=='compaction' or (e['what']=='command' and e['text'].startswith('/clear'))): s.update(boot=e['ts'],nboot=0,loaded={},ctx=0)
        for f in e.get('ld',[]): s['loaded'][f]=e['ts']
        if e['k']=='curator':
            q=[t for t in sent.get(squash(e['text']),()) if 30<=secs(e['ts'])-secs(t)<86400] if e['via']!='page' else []
            if q and not any(0<=secs(e['ts'])-secs(t)<30 for t in sent[squash(e['text'])]): e['sent']=max(q)
            e.update({x:s[x] for x in('ctx','model','effort','boot','nboot')},loaded=dict(s['loaded'])); s['nboot']+=1
    last=None
    for e in ev:
        if e['k']=='coord':
            if last: last['final']=True      # no tool call between two texts: the first ended its turn, and a hook started the next
            last=e
        elif e['k']=='tool': last=None
        elif e['k'] in('curator','note','report','event') and last: last['final']=True; last=None
    if last: last['final']=True
    with open(out,'w') as f:
        for e in ev: f.write(json.dumps(e)+'\n')
    print(len(ev),dict(collections.Counter(e['k'] for e in ev)))
if __name__=='__main__': main(sys.argv[1],sys.argv[2:])
