# Builds the context for a worker who is to think about cases, out of the marks, without a model.
#   python3 -I context.py QUERY [--back N]     QUERY: kind=correction  subject=WORDS  id=ID  tie=rejects  who=curator|coordinator; several go together
# For each case: what set it off (the words that the tie leads to, with their surroundings), the curator's own words, the way
# back over the ties, what came after it, and the state at that moment. Nothing is retold: the words are cut from the conversation.
import json,glob,sys,os,subprocess
sys.dont_write_bytecode=True
R='/home/user/fortress-reading/explorations/coordinator/process-engineering/workbench/reading-blocks'
sys.path.insert(0,R)
import blocks as B
TR='/tmp/claude-0/s/942566632896/scratchpad/reading-trial'
T={t.id:t for t in B.texts()}
def rd(n,r='one'):
    d={}
    for f in sorted(glob.glob(f'{TR}/{n}-{r}/*.jsonl')):
        for l in open(f):
            o=json.loads(l)
            if 'id' in o and (n!='points' or o.get('kind')!='none'): d.setdefault(o['id'],[]).append(o)
    return d
P={k:v[0] for k,v in rd('points').items()}; I=rd('ties')
by={}
for p in P: by.setdefault(p[:13],[]).append(p)
after={}
for k,v in I.items():
    for t in v:
        for a in t.get('about') or []: after.setdefault(a,[]).append((k,t['tie']))
q=dict(a.split('=',1) for a in sys.argv[1:] if '=' in a and not a.startswith('--'))
back=int(sys.argv[sys.argv.index('--back')+1]) if '--back' in sys.argv else 3
def ok(i):
    o=P[i]; t=T.get(i[:13])
    return t and all(( k=='kind' and o['kind']==v) or (k=='subject' and all(w.lower() in (o['subject']+' '+o['says']).lower() for w in v.split())) or (k=='id' and i.startswith(v)) or (k=='who' and t.who==v) or (k=='tie' and any(x['tie']==v for x in I.get(i,[]))) for k,v in q.items())
def cut(rec,at,pad=350):
    s=T[rec].text; a,b=at; x,y=max(0,a-pad),min(len(s),b+pad)
    return ('… ' if x else '')+s[x:a]+'[['+s[a:b]+']]'+s[b:y]+(' …' if y<len(s) else '')
def case(i):
    t=T[i[:13]]; out=[f'## Case {i}, {t.ts[:16].replace("T"," ")} UTC, a {P[i]["kind"]} of the {t.who}, on: {P[i]["subject"]}','']
    ties=I.get(i,[])
    for e in ties:
        for a in e.get('about') or []:
            r=a[:13]
            if r in T and e.get('about_at'): out+=[f'**What it {e["tie"]}** (the {T[r].who}, {a}):','> '+cut(r,e['about_at']).replace('\n','\n> '),'']
    whole=len(t.text)<900
    out+=[f'**The words** ({"the whole message" if whole else "from the message"}):','> '+(t.text if whole else cut(t.id,P[i]['at'],200)).replace('\n','\n> '),'']
    way=[];x=i;seen={i}
    for _ in range(back):
        e=next((e for e in I.get(x,[]) if e.get('about')),None)
        if not e: break
        a=e['about'][0]
        n=a if a in P else next((p for p in by.get(a[:13],[]) if e.get('about_at') and P[p]['at'][0]<=e['about_at'][1] and P[p]['at'][1]>=e['about_at'][0]),None) or (by.get(a[:13]) or [None])[0]
        if not n or n in seen: break
        way.append(f'- {T[n[:13]].who}, {n}, {P[n]["kind"]}: {P[n]["says"]}'); seen.add(n); x=n
    if way: out+=['**How it came to that,** backwards:']+way+['']
    nxt=[k for k,_ in after.get(i,[])+after.get(i[:13],[]) if k in P][:4]
    if nxt: out+=['**What came after:**']+[f'- {T[k[:13]].who}, {k}, {P[k]["kind"]}: {P[k]["says"]}' for k in dict.fromkeys(nxt)]+['']
    return '\n'.join(out)
hits=[i for i in P if ok(i)]; hits.sort(key=lambda i:T[i[:13]].ts)
txt='\n'.join(case(i) for i in hits); print(txt)
print(f'{len(hits)} cases, {len(txt)} characters',file=sys.stderr)
