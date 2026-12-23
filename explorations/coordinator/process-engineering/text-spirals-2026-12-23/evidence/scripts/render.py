# Render a span for a reader: H<n> the curator's message, C<n> the coordinator's chat text (* = the turn's last text, shown unfolded),
# and one line for the tool calls, notices and compactions between them.
# Usage: python3 -I render.py <day> [firstH lastH] [maxC]
import json,sys,re,collections
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'
day=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 1; b=int(sys.argv[3]) if len(sys.argv)>3 else 10**6; mx=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
E=json.load(open(D+f'spans/{day}.json')); on=(a==1); T=[]; N=[]; out=[]
def flush():
    global T,N
    if T:
        c=collections.Counter(x.split(':')[0] for x in T)
        keep=[x for x in T if x.split(':')[0] in('Agent','Task','Workflow','Artifact','Skill','SendMessage','Write')][:6]
        out.append('  [tools: '+', '.join(f'{k} x{v}' for k,v in c.most_common(6))+(' | '+'; '.join(keep) if keep else '')+']'); T=[]
    if N: out.append('  [notices: '+str(len(N))+' '+' / '.join(x[:90] for x in N[:3])+']'); N=[]
for e in E:
    if e['k']=='H':
        if e['n']==a: on=True
        if e['n']==b+1: on=False
    if not on: continue
    if e['k']=='T': T.append(e['x']); continue
    if e['k']=='N': N.append(e['x'].replace('task-notification: <task-notification> ','')); continue
    flush(); t=e['ts'][11:19]
    if e['k']=='H': out.append(f"\n=== H{e['n']} {e['sent'][11:19]}"+(f" (delivered {t})" if e['sent'][:19]!=e['ts'][:19] else '')+f" len {len(e['x'])}\n{e['x'].strip()}")
    elif e['k']=='C': x=e['x'].strip(); out.append(f"--- C{e['n']}{'*' if e.get('final') else ''} {t} len {len(x)}\n"+(x if len(x)<=mx else x[:mx]+' […]'))
    elif e['k']=='X': out.append(f"  [{e['x']} {t}]")
    elif e['k']=='P': out.append(f"  [page comment {t}: {e['x'][:300]}]")
flush(); print('\n'.join(out))
