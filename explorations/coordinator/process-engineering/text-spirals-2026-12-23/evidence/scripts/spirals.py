# First look at the spirals: which of the coordinator's messages the curator quotes, how often, and what came in between.
import json,re,sys,collections
T='/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl'
norm=lambda s: re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
def text(c): return c if isinstance(c,str) else '\n'.join(b.get('text','') for b in c or [] if isinstance(b,dict) and b.get('type','text')=='text')
ev=[]
for l in open(T,encoding='utf-8'):
    if '"type":"assistant"' not in l and '"type":"user"' not in l and 'queued_command' not in l: continue
    try: d=json.loads(l)
    except Exception: continue
    if d.get('isSidechain') or d.get('isCompactSummary'): continue
    ts=d.get('timestamp',''); c=(d.get('message') or {}).get('content')
    if d.get('type')=='assistant':
        x=text(c)
        if x.strip(): ev.append([ts,'C',x])
    elif d.get('type')=='user' and (d.get('origin') or {}).get('kind')=='human': ev.append([ts,'H',text(c)])
    elif (d.get('attachment') or {}).get('type')=='queued_command' and (d['attachment'].get('origin') or {}).get('kind')=='human': ev.append([ts,'H',text(d['attachment'].get('prompt'))])
ev.sort(key=lambda e:e[0])
# the reply to each of his messages: the last text before his next one
H=[i for i,e in enumerate(ev) if e[1]=='H']; C=[(i,e[0],norm(e[2]),len(e[2])) for i,e in enumerate(ev) if e[1]=='C']
Q=[]
for n,i in enumerate(H):
    x=ev[i][2]; q=[re.sub(r'^\s*>\s?','',ln) for ln in x.split('\n') if ln.lstrip().startswith('>')]
    k=norm(' '.join(q))
    if len(k)<12: continue
    f=[c for c in C if c[0]<i and (k in c[2] or (len(k)>60 and k[:60] in c[2]))]
    if f: Q.append((n,i,f[-1]))
by=collections.defaultdict(list)
for n,i,c in Q: by[c[0]].append((n,i))
print('his messages',len(H),'| with a quote found',len(Q),'| of my messages quoted',len(by))
print('times one message is quoted:',sorted(collections.Counter(len(v) for v in by.values()).items()))
print('length of a quoted message, median by times quoted:',{k:sorted(len(ev[j][2]) for j,v in by.items() if len(v)>=k)[len([1 for v in by.values() if len(v)>=k])//2] for k in (1,2,3,4) if any(len(v)>=k for v in by.values())})
print('--- messages quoted three times or more')
for j,v in sorted(by.items(),key=lambda z:-len(z[1]))[:14]:
    if len(v)<3: break
    a,b=v[0][1],v[-1][1]
    mine=[c for c in C if a<c[0]<b]; w=sum(c[3] for c in mine); hm=[i for i in H if a<=i<=b]
    never=[c for c in mine if c[3]>400 and c[0] not in by]
    print(ev[j][0][5:16],'len',len(ev[j][2]),'quoted',len(v),'times until',ev[b][0][5:16],'| his messages in that span',len(hm),'| my text meanwhile',w,'chars in',len(mine),'| of my long ones never quoted',len(never))
days=collections.Counter(ev[i][0][:10] for n,i,c in Q); print('quotes a day',sorted(days.items()))
