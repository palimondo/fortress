#!/usr/bin/env python3
"""render.py EVENTS.jsonl OUTDIR [--size N]: the events of extract.py as clean text for a reader, cut into periods.

Writes OUTDIR/conversation.txt (whole), OUTDIR/periods/PNN.txt (at most N characters each, default 260000, about 100K tokens at the 2.6 characters a token measured on this text, cut only where a
curator message starts, at the longest pause or the compaction nearest the limit; each period opens with the last OVERLAP messages of the
one before, marked as context) and OUTDIR/messages.jsonl (one line for each curator message: its number and its state, for facts.py).

The text says who speaks and when, and nothing that a reader or a sorter should not know: no model, no effort, no context size.
  ##### C0123 | 2026-09-20 10:11:12Z Sun            a message of the curator's, numbered in time order
  CURATOR (typed|queued while a turn ran|comment on a page, at PLACE):
  COORDINATOR 10:12:30Z:                            the text that ends a turn, which the curator reads
  coordinator, between calls 10:11:40Z:             text between tool calls, which the phone folds away
  . calls 10:11-10:13: Bash x9, Read x3; Agent [opus] title; Skill coordinator
  (the reply ".", and the notices of check-ins, are left out)
  . worker's report 10:13: its first words          . notice: ...          . EVENT compaction | clear | interrupt | restart
"""
import json,sys,os,datetime,collections,re
OVERLAP=4
# What is not the coordinator: the workers of the blinded runs that later became this session, and one experiment that its own first
# message calls "not a coordinating session". The second container's session coordinates from 2026-09-18T09:50Z on.
def coordinating(e):
    return e['sid']=='bdff267d' or (e['ts']>='2026-09-18T09:50' and e['sid']!='f570dc96')
KEY=('Agent','Task','Workflow','SendMessage','Skill','AskUserQuestion','send_later','PushNotification','TaskStop')
hm=lambda e:e['ts'][11:16]
def calls(run):
    c=collections.Counter(); key=[]
    for e in run:
        n,_,s=e['text'].partition(': ')
        if n in KEY: key.append(n+' '+s[:110])
        elif n=='Bash' and re.search(r'\b(commit|push|merge)',s,re.I): key.append('Bash '+s[:80]); 
        else: c[n.split('__')[-1]]+=1
    s=', '.join(f'{n} x{v}' if v>1 else n for n,v in c.most_common())
    if len(key)>8: key=key[:8]+[f'and {len(key)-8} more']
    return f". calls {hm(run[0])}-{hm(run[-1])}: "+'; '.join(([s] if s else [])+key)
def main(evf,out,size):
    E=[e for e in map(json.loads,open(evf)) if coordinating(e)]
    n=0; blocks=[]; run=[]; msgs=[]; cur=None
    def flush():
        nonlocal run
        if run: put(calls(run)); run=[]
    def put(t):
        if not blocks: blocks.append(dict(id=None,ts=E[0]['ts'],t=[]))
        blocks[-1]['t'].append(t)
    turn=dict(calls=0,out=0,cw=0,mids=set())
    for e in E:
        k=e['k']
        if k=='_call':
            if e['mid'] not in turn['mids']: turn['mids'].add(e['mid']); turn['cw']+=e['cw']
            turn['out']=turn['out']+e['out'] if e['mid']!=turn.get('last') else turn['out']; turn['last']=e['mid']
            continue
        if k=='tool': run.append(e); turn['calls']+=1; continue
        flush()
        if k=='curator':
            n+=1; i=f'C{n:04d}'; d=datetime.datetime.fromisoformat(e['ts'].replace('Z','+00:00'))
            how={'typed':'typed','queued':'queued while a turn ran'}.get(e['via']) or 'comment on a page, at '+(e.get('place') or '?')
            blocks.append(dict(id=i,ts=e['ts'],t=[f"##### {i} | {d:%Y-%m-%d %H:%M:%S}Z {d:%a}\nCURATOR ({how}{', sent at '+e['sent'][11:19]+'Z, before the text above was finished' if e.get('sent') else ''}):\n{e['text']}"]))
            own=[l for l in e['text'].splitlines() if not l.lstrip().startswith('>')]
            msgs.append(dict(id=i,ts=e['ts'],sent=e.get('sent'),sid=e['sid'],via=e['via'],ctx=e['ctx'],model=e['model'],effort=e['effort'],boot=e['boot'],nboot=e['nboot'],
              loaded=e['loaded'],chars=len('\n'.join(own).strip()),quoted=len(e['text'])-len('\n'.join(own)),paras=len([p for p in re.split(r'\n\s*\n','\n'.join(own)) if p.strip()]),
              calls_before=turn['calls'],out_before=turn['out'],cw_before=turn['cw']))
            turn=dict(calls=0,out=0,cw=0,mids=set())
        elif k=='coord':
            if e.get('final') and e['text'].strip() in('.',''): continue   # the silent reply to a check-in or a hook
            put((f"COORDINATOR {e['ts'][11:19]}Z"+(' (reply on the page)' if e.get('via')=='page' else '') if e.get('final') else f"coordinator, between calls {e['ts'][11:19]}Z")+':\n'+e['text'])
        elif k=='report':
            t=e['text']; j=t.find('The report follows:'); t=' '.join((t[j+19:] if j>=0 else re.sub(r'<[^>]*>','',t)).split()); put(f". worker's report {hm(e)}: {t[:160]}")
        elif k=='note':
            s=re.search(r'<summary>(.*?)</summary>',e['text'],re.S); s=(s.group(1) if s else e['text'])[:130]
            if 'wake subscription' not in s and 'unread notification' not in s: put(f". notice {hm(e)}: "+' '.join(s.split()))
        elif k=='event' and e['what'] not in('model','hook'): put(f". EVENT {hm(e)} {e['what']}: "+' '.join(e['text'].split())[:200])
    flush()
    for b in blocks:   # runs of notices and "." replies in one line
        t=[]; 
        for x in b['t']:
            if x.startswith('. ') and t and t[-1].startswith('. ') and x[2:8]==t[-1][2:8]=='notice': t[-1]=t[-1][:400]+' | '+x[9:] if len(t[-1])<400 else t[-1]
            else: t.append(x)
        b['s']='\n'.join(t)+'\n\n'
    os.makedirs(out+'/periods',exist_ok=True)
    open(out+'/conversation.txt','w').write(''.join(b['s'] for b in blocks))
    ts=lambda b:datetime.datetime.fromisoformat(b['ts'].replace('Z','+00:00'))
    P=[]; i=0
    while i<len(blocks):
        j=i; tot=0
        while j<len(blocks) and tot+len(blocks[j]['s'])<=size: tot+=len(blocks[j]['s']); j+=1
        j=max(j,i+1)
        if j<len(blocks):
            lo=i+max(1,int((j-i)*.8)); j=max(range(lo,j+1),key=lambda x:(ts(blocks[x])-ts(blocks[x-1])).total_seconds()) if lo<j else j
        P.append((i,j)); i=j
    tab=[]
    for p,(i,j) in enumerate(P,1):
        head=''.join(b['s'] for b in blocks[max(0,i-OVERLAP):i])
        body=''.join(b['s'] for b in blocks[i:j]); ids=[b['id'] for b in blocks[i:j] if b['id']]
        open(f'{out}/periods/P{p:02d}.txt','w').write((f'(Context only, from the period before: do not mark cases here.)\n\n{head}(The period starts here.)\n\n' if head else '')+body)
        tab.append((f'P{p:02d}',ids[0],ids[-1],len(ids),blocks[i]['ts'][:16],blocks[j-1]['ts'][:16],len(body)))
        for m in msgs:
            if ids[0]<=m['id']<=ids[-1]: m['period']=f'P{p:02d}'
    with open(out+'/messages.jsonl','w') as f:
        for m in msgs: f.write(json.dumps(m)+'\n')
    with open(out+'/periods.tsv','w') as f:
        f.write('period\tfirst\tlast\tmessages\tfrom\tto\tchars\n'); [f.write('\t'.join(map(str,t))+'\n') for t in tab]
    print(n,'messages',len(P),'periods',sum(len(b['s']) for b in blocks),'chars')
if __name__=='__main__':
    a=sys.argv[1:]; size=int(a[a.index('--size')+1]) if '--size' in a else 260000
    main(a[0],a[1],size)
