#!/usr/bin/env python3
"""The plain-code half of the two studies of the conversation between the curator and the coordinator.

Until the workbench's base stands, SRC is the folder of the clean text that run.sh of the failure study writes (periods/P*.txt,
messages.jsonl). No command parses a transcript. The case format is that of its evidence/README.md. OUT is the studies' own folder, outside the repository.

  slim SRC OUT                 OUT/text/<P>.txt whole; OUT/slim/<P>.txt with the coordinator's long answers cut; prints the periods
  check OUT FILE               a reader's marks/<P>.<tag>.json or a checker's checked/<P>.json: whole, and each quote word for word
  passages OUT P               every message of P once: the marked ones with what the readers wrote, the others in short
  collect OUT                  cases.json, questions.json, turns.json, blind.json (no id, time, model or reader); what each reader found
  compare OUT                  sort/1.json against sort/2.json: where the two sorters agree
  kinds OUT                    kinds.json: does each case have one of its kinds; how many each
  sample OUT KIND N            N cases of KIND, and N turns with the same kind of request in which nobody marked a mistake, as text
  count OUT [REMEDIES]         the rates of each kind by the state in which the coordinator answered; before and after each remedy
                               (a .json or a folder of them), and whether its rule was loaded (the failure study's facts.py)
  held OUT                     the lines "For analysis" of the held list, one a line, with a number
  episodes OUT HOURS A B OPEN  cuts questions.json into passages and keeps blocks of HOURS back for the tests A and B
  quotes OUT FILE              the quotes of a file of the second study, word for word or not
  score OUT KEY                the trial: what each reader and the checker found of the known cases of KEY (its form: ../failures/README.md)
"""
import json,sys,re,os,glob,hashlib,random,subprocess,bisect,datetime as dt
ASKS=['asks a question','orders work','answers or decides','corrects or refuses','discusses a plan or a design','gives a rule or words to record','a note that asks for nothing']
_f='/explorations/reviews/coordinator-failures-2026-12-24/evidence/facts.py'
FACTS=next((r+_f for r in ('/home/user/fortress','/home/user/fortress-failures') if os.path.exists(r+_f)),'')
H=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)
norm=lambda s:re.sub(r'\W+',' ',s).lower().strip()
T=lambda s:dt.datetime.fromisoformat(s[:19])
jl=lambda p:json.load(open(p))
def jd(x,p):
    os.makedirs(os.path.dirname(p),exist_ok=True); json.dump(x,open(p,'w'),ensure_ascii=False,indent=0)
def cut(t,a,b): return t if len(t)<=a+b+60 else t[:a]+' [... %d characters left out ...] '%(len(t)-a-b)+t[-b:]
def die(m): print('NOT OK\n'+m); sys.exit(1)
def blocks(f):
    B=[]
    for x in re.split(r'^(?=##### C\d+ \| )',open(f).read(),flags=re.M):
        m=re.match(r'##### (C\d+) \| (.*)\n(CURATOR[^\n]*):\n',x)
        if not m: continue
        s=re.split(r'^(?=COORDINATOR \d\d:\d\d:\d\dZ[^\n]*:$|\. )',x[m.end():],flags=re.M)
        B.append({'id':m[1],'head':m[2],'who':m[3],'his':s[0].strip(),'rest':[y.rstrip() for y in s[1:] if y.strip()]})
    return B
ans=lambda b:[y for y in b['rest'] if y.startswith('COORDINATOR')]
def show(b,his=(3000,800),rest=(1300,500),n=9):
    return '##### %s | %s\n%s:\n%s\n%s\n'%(b['id'],b['head'],b['who'],cut(b['his'],*his),'\n'.join(cut(y,*rest) for y in b['rest'][:n]))
def text(out,p): return blocks(f'{out}/text/{p}.txt')
def msgs(out): return jl(out+'/messages.json')
def slim(src,out):
    M=[json.loads(l) for l in open(src+'/messages.jsonl')]; jd(M,out+'/messages.json'); jd(src,out+'/source.json'); L=[]
    for p in sorted({m['period'] for m in M}):
        B=blocks(f'{src}/periods/{p}.txt'); own=[m for m in M if m['period']==p]; ids={m['id'] for m in own}; miss=ids-{b['id'] for b in B}
        if miss: die(f'{p}: no text for '+', '.join(sorted(miss)[:5]))
        for d in ('text','slim'): os.makedirs(f'{out}/{d}',exist_ok=True)
        open(f'{out}/text/{p}.txt','w').write(open(f'{src}/periods/{p}.txt').read()); n=0
        with open(f'{out}/slim/{p}.txt','w') as f:
            for b in B:
                a=ans(b); last=a[-1] if a else None; r=[];note=''
                for y in b['rest']+['']:
                    if y.startswith('. '): note+=(' | ' if note else '')+y[2:].replace('\n',' '); continue
                    if note: r.append('. '+cut(note,240,80)); note=''
                    if y: r.append(cut(y,700,350) if y is last else cut(y,200,60))
                s='##### %s | %s%s\n%s:\n%s\n%s\n\n'%(b['id'],b['head'],'' if b['id'] in ids else ' | CONTEXT ONLY, from the period before',b['who'],cut(b['his'],4000,1200),'\n'.join(r)); n+=len(s); f.write(s)
        L.append({'id':p,'from':own[0]['ts'][:16],'to':own[-1]['ts'][:16],'messages':len(own),'chars':n})
    print(json.dumps(L))
def bad(items,his,name,own=None):
    e=[]
    for i,c in enumerate(items):
        t=c.get('id',''); q=str(c.get('quote',''))
        if t not in his or (own is not None and t not in own): e.append(f'{name} {i}: no message {t} of the curator in this period')
        elif not norm(q) or not all(norm(x) in norm(his[t]) for x in re.split(r'\.\.\.|\u2026',q) if norm(x)): e.append(f'{name} {i}, {t}: the quote is not word for word in the message')
        elif len(q.split())>30: e.append(f'{name} {i}, {t}: a quote has at most 30 words')
    return e
OK={'strength':('A','B'),'who':('coordinator','curator','garbled words','platform')}
def check(out,f):
    p=os.path.basename(f).split('.')[0]; d=jl(f); A={m['id']:m for m in msgs(out)}; own={i for i in A if A[i]['period']==p}; his={b['id']:b['his'] for b in text(out,p)}
    e=bad(d.get('cases',[]),his,'case',own)+bad(d.get('questions',[]),his,'question',own)
    for i,c in enumerate(d.get('cases',[])):
        for k in OK:
            if c.get(k) not in OK[k]: e.append(f'case {i}: {k} is one of {OK[k]}')
        for k in ('asked','did'):
            if not str(c.get(k,'')).strip(): e.append(f'case {i}: {k} is empty')
        if len(str(c.get('did','')).split())>25: e.append(f'case {i}: did has at most 25 words')
        m=str(c.get('mistake_at',''))
        if not re.match(r'\d{4}-\d\d-\d\dT\d\d:\d\d',m): e.append(f'case {i}: mistake_at is a UTC time as 2026-09-29T08:16')
        elif c.get('id') in A and m[:16]>A[c['id']]['ts'][:16]: e.append(f'case {i}: mistake_at is later than the message that notices it')
        e+=[f'case {i}: others: no message {x}' for x in c.get('others',[]) if x not in A]
    if 'turns' in d:
        got={t.get('id'):t for t in d['turns']}; miss=sorted(own-set(got)); wrong=[t for t in got if got[t].get('asks') not in ASKS or not isinstance(got[t].get('points'),int)]
        if miss: e.append('turns: no line for '+', '.join(miss[:8])+(' and %d more'%(len(miss)-8) if len(miss)>8 else ''))
        if wrong: e.append('turns: asks is not one of the list, or points is no number: '+', '.join(map(str,wrong[:8])))
    if e: die('\n'.join(e[:25]))
    print('OK: %d cases, %d questions'%(len(d.get('cases',[])),len(d.get('questions',[]))))
def marks(out,p): return {os.path.basename(f).split('.')[1]:jl(f) for f in sorted(glob.glob(f'{out}/marks/{p}.*.json'))}
def passages(out,p):
    by={}; own={m['id'] for m in msgs(out) if m['period']==p}; B=text(out,p)
    for d in marks(out,p).values():
        for k in ('cases','questions'):
            for c in d.get(k,[]): by.setdefault(c['id'],[]).append({'marked_as':k[:-1],**{x:c[x] for x in c if x!='id'}})
    for i,b in enumerate(B):
        if b['id'] not in own: continue
        a=ans(B[i-1])[-1:] if i else []; m=by.get(b['id'])
        if m: random.Random(H(b['id'])).shuffle(m)
        case=m and any(x['marked_as']=='case' for x in m)
        print('----- the answer before: %s\n%s%s'%(cut(a[0],*((800,500) if case else (100,150))).replace('\n',' ') if a else 'none',show(b,his=(2200,500) if m else (900,250),rest=(260,90),n=2 if case else 0),'MARKED: '+json.dumps(m,ensure_ascii=False)+'\n' if m else ''))
def turns(out):
    A=msgs(out)
    for m,n in zip(A,A[1:]+A[-1:]): m['state']={k:n[k] for k in ('ctx','model','effort','boot','nboot','loaded')}
    return A
def collect(out):
    A=turns(out); ts=[m['ts'][:16] for m in A]; C=[];Q=[];U=[];st={};only={};same=n=0
    for p in sorted({m['period'] for m in A}):
        f=f'{out}/checked/{p}.json'
        if not os.path.exists(f): continue
        d=jl(f); M=marks(out,p); at={w:{c['id'] for c in x.get('cases',[])} for w,x in M.items()}; kept={c['id'] for c in d['cases']}; S={w:{t['id']:t for t in x['turns']} for w,x in M.items() if 'turns' in x}
        for w in at:
            s=st.setdefault(w,{'periods':0,'marked':0,'kept':0,'of':0}); s['periods']+=1; s['marked']+=len(at[w]); s['kept']+=len(at[w]&kept); s['of']+=len(kept)
        if len(at)>1:
            for t in kept: k='+'.join(w for w in sorted(at) if t in at[w]) or 'only the checker'; only[k]=only.get(k,0)+1
        for m in A:
            if m['period']!=p: continue
            v=[S[w][m['id']] for w in sorted(S) if m['id'] in S[w]]
            if len(v)>1: n+=1; same+=v[0]['asks']==v[1]['asks']
            U.append(dict(m,asks=v[0]['asks'] if v else '',points=v[0]['points'] if v else 0))
        C+=[dict(c,noticed=c['id'],period=p) for c in d['cases']]; Q+=[dict(q,message=q['id'],period=p) for q in d['questions']]
    ix={u['id']:u for u in U}
    for i,c in enumerate(C):
        c['id']='k%04d'%(i+1); c['turn']=A[max(0,bisect.bisect_right(ts,c['mistake_at'][:16])-1)]['id']; c['asks']=ix.get(c['turn'],{}).get('asks','')
    for i,q in enumerate(Q): q['id']='q%04d'%(i+1); q['ts']=ix[q['message']]['ts']
    jd(C,out+'/cases.json'); jd(Q,out+'/questions.json'); jd(U,out+'/turns.json'); mine=[c for c in C if c['who']=='coordinator']
    jd(sorted(({k:c.get(k) for k in ('id','asked','did','quote','known_before')} for c in mine),key=lambda c:H(c['id'])),out+'/blind.json')
    print(json.dumps({'messages':len(U),'cases':len(C),'coordinator_at_fault':len(mine),'clear':sum(c['strength']=='A' for c in mine),'questions':len(Q),'readers':st,'where_two_read':only,'same_request':round(same/n,2) if n else None}))
def compare(out):
    A,B=jl(out+'/sort/1.json')['of'],jl(out+'/sort/2.json')['of']; ids=[c['id'] for c in jl(out+'/blind.json')]
    miss=[i for i in ids if i not in A or i not in B]
    if miss: die('no kind in both files for '+', '.join(miss[:10]))
    t={}
    for i in ids: t[(A[i],B[i])]=t.get((A[i],B[i]),0)+1
    m={};ub=set(); P=sorted(t.items(),key=lambda x:-x[1])
    for (a,b),n in P:
        if a not in m and b not in ub: m[a]=b;ub.add(b)
    dis=[i for i in ids if m.get(A[i])!=B[i]]; jd(dis,out+'/sort/apart.json')
    print(json.dumps({'cases':len(ids),'sorted_alike':round(1-len(dis)/max(1,len(ids)),2),'apart':len(dis),'pairs_of_kinds':['%s / %s: %d'%(a,b,n) for (a,b),n in P][:40]},ensure_ascii=False))
def kinds(out):
    d=jl(out+'/kinds.json'); ids={c['id'] for c in jl(out+'/blind.json')}; ks=[k['key'] for k in d['kinds']]; miss=[i for i in ids if d['of'].get(i) not in ks]
    if miss: die('no kind for '+', '.join(sorted(miss)[:10]))
    print(json.dumps({'kinds':{k:sum(d['of'][i]==k for i in ids) for k in ks}}))
def withkind(out):
    d=jl(out+'/kinds.json'); C=[dict(c,kind=d['of'][c['id']]) for c in jl(out+'/cases.json') if c['id'] in d['of']]; W={}
    for k in d['kinds']:
        s=[c['asks'] for c in C if c['kind']==k['key'] and c['asks']]; W[k['key']]={x for x in s if s.count(x)>=max(1,.1*len(s))}
    return d,C,jl(out+'/turns.json'),W
def sample(out,kind,n):
    d,C,U,W=withkind(out); n=int(n); at={u['id']:u for u in U}; K=sorted((c for c in C if c['kind']==kind),key=lambda c:H(c['id']))[:n]; hit={c['turn'] for c in jl(out+'/cases.json')}|{c['noticed'] for c in jl(out+'/cases.json')}; mon={c['mistake_at'][:7] for c in K}
    G=sorted((u for u in U if u['id'] not in hit and u['asks'] in W[kind] and u['ts'][:7] in mon),key=lambda g:H(g['id']))[:n]
    for c in K:
        print('================= CASE',json.dumps({k:c[k] for k in ('id','asked','did','mistake_at','known_before','cost') if k in c},ensure_ascii=False)); P={b['id']:b for p in {at[t]['period'] for t in (c['turn'],c['noticed']) if t in at} for b in text(out,p)}
        print('\n'.join(show(P[t]) for t in sorted({c['turn'],c['noticed']}) if t in P))
    for u in G: print('================= A TURN WITH THE SAME KIND OF REQUEST IN WHICH NOBODY MARKED A MISTAKE'); print(show(next(b for b in text(out,u['period']) if b['id']==u['id'])))
def count(out,rem=None):
    d,C,U,W=withkind(out); rnd=random.Random(1); names={k['key']:k['name'] for k in d['kinds']}
    R=[r for f in (sorted(glob.glob(rem+'/*.json')) if os.path.isdir(rem) else [rem]) for r in (lambda x:x if isinstance(x,list) else x.get('remedies',[]))(jl(f))] if rem else []
    band=lambda x,c,n:n[sum((x or 0)>=y for y in c)]; S=lambda u,k:u['state'].get(k) or 0
    cuts=[('context',lambda u:band(S(u,'ctx'),(2e5,3.5e5,5e5),('under 200K','200K to 350K','350K to 500K','over 500K'))),('messages since the boot',lambda u:band(S(u,'nboot'),(10,30),('under 10','10 to 29','30 and more'))),
          ('points in the message',lambda u:band(u['points'],(2,4),('1','2 or 3','4 and more'))),('model',lambda u:u['state']['model']),('effort',lambda u:u['state']['effort']),('month',lambda u:u['ts'][:7])]
    print('# Counts\n\n%d turns, each a message of the curator and the work until the next; %d cases with the coordinator at fault. A case counts for the turn in which the mistake was made, not the one in which it was noticed.'%(len(U),len(C)))
    for k in ['any']+[k['key'] for k in d['kinds']]:
        mine=[c for c in C if k in ('any',c['kind'])]; hit={c['turn'] for c in mine}; D=[u for u in U if k=='any' or u['asks'] in W[k]]; h=[u['id'] in hit for u in D]
        print('\n## %s\n\n%d cases (%d clear), %d of them already said before; in %d of %d turns where it can come up (%s): %.1f %%'%(names.get(k,'any kind'),len(mine),sum(c['strength']=='A' for c in mine),sum(str(c.get('known_before','')).lower().startswith('yes') for c in mine),sum(h),len(D),'all' if k=='any' else '; '.join(sorted(W[k])),100*sum(h)/max(1,len(D))))
        for name,g in cuts:
            b={}
            for u,x in zip(D,h): v=b.setdefault(g(u),[0,0]); v[0]+=x; v[1]+=1
            print('- by %s: '%name+'; '.join('%s %d of %d (%.0f %%)'%(v,b[v][0],b[v][1],100*b[v][0]/b[v][1]) for v in sorted(b,key=str)))
        if sum(h)>=8:
            for name,val in (('a fuller context',lambda u:S(u,'ctx')),('more messages since the boot',lambda u:S(u,'nboot')),('more points in the message',lambda u:u['points'])):
                st={}
                for u,x in zip(D,h): st.setdefault((u['ts'][:7],u['state']['model']),[]).append((val(u),x))
                Z=[([v-sum(a for a,_ in L)/len(L) for v,_ in L],[x for _,x in L]) for L in st.values()]; f=lambda Z:sum(v*x for V,X in Z for v,x in zip(V,X)); s0=f(Z); m=0
                for _ in range(400):
                    for V,X in Z: rnd.shuffle(X)
                    m+=f(Z)>=s0
                print('- more often with %s, compared within one month and one model: chance does as much in %.1f %% of 400 shufflings'%(name,100*m/400))
        for r in R:
            if r['kind']!=k: continue
            a=[x for u,x in zip(D,h) if u['ts']<r['date']]; b=[x for u,x in zip(D,h) if u['ts']>=r['date']]
            if a and b: print('- %s (%s, %s): before %d of %d (%.1f %%), after %d of %d (%.1f %%)'%(r['remedy'],r['form'],r['date'][:10],sum(a),len(a),100*sum(a)/len(a),sum(b),len(b),100*sum(b)/len(b)))
            L=[c['mistake_at'][:16] for c in mine if c['mistake_at']>=r['date'][:16]]
            if r.get('words') and L:
                o=subprocess.run(['python3','-I',FACTS,jl(out+'/source.json')]+L+['--rule',r['words']],capture_output=True,text=True).stdout
                print('  its words (%s) stood in a document read since the boot in %d of the %d cases after it'%(r['words'],len(re.findall(r'\tyes ',o)),len(L)))
def held(out):
    d='';n=0
    for l in open('/home/user/fortress/explorations/coordinator/HELD.md'):
        m=re.match(r'## Held in chat \((\S+)\)',l); d=m[1] if m else d
        if re.search('for analysis',l,re.I) and l.startswith('- '): n+=1; print('%d. (%s) %s\n'%(n,d,cut(l[2:].strip(),1500,300)))
def episodes(out,hours,a,b,o):
    Q=jl(out+'/questions.json'); hb=lambda ts:int(T(ts).timestamp()//(3600*float(hours))); E=[]; A=msgs(out); order={m['id']:i for i,m in enumerate(A)}; ts={m['id']:m['ts'] for m in A}
    for q in sorted(Q,key=lambda q:order[q['message']]):
        l=E[-1] if E else None
        if l and l['messages'][-1]==q['message']: continue
        if l and l['period']==q['period'] and (T(q['ts'])-T(l['end'])).total_seconds()<=2400 and len(l['messages'])<4 and hb(q['ts'])==l['block']: l['messages'].append(q['message']); l['end']=q['ts']
        else: E.append({'id':'e%03d'%(len(E)+1),'period':q['period'],'messages':[q['message']],'end':q['ts'],'block':hb(q['ts'])})
    part={x:('open','A','open','B')[i%4] for i,x in enumerate(sorted({e['block'] for e in E}))}; res={'open':[],'A':[],'B':[]}; left={}
    for e in E: res[part[e['block']]].append(e)
    for k,cap in (('A',int(a)),('B',int(b)),('open',int(o))):
        L=sorted(res[k],key=lambda e:H(e['id']+e['messages'][0])); left[k]=max(0,len(L)-cap); res[k]=sorted(L[:cap],key=lambda e:e['id'])
        for e in res[k]:
            B=text(out,e['period']); ix={x['id']:i for i,x in enumerate(B)}; s,z=ix[e['messages'][0]],ix[e['messages'][-1]]
            for f in ('open','situations','kept-back'): os.makedirs(f'{out}/{f}',exist_ok=True)
            if k=='open': open(f"{out}/open/{e['id']}.txt",'w').write('\n'.join(show(x,rest=(1600,600)) for x in B[max(0,s-2):z+1] if hb(ts[x['id']])==e['block']))
            else:
                open(f"{out}/situations/{e['id']}.txt",'w').write('\n'.join(show(x,rest=(1600,600)) for x in B[max(0,s-3):s])); open(f"{out}/kept-back/{e['id']}.txt",'w').write('\n'.join('%s\n'%cut(B[i]['his'],3000,800) for i in range(s,z+1) if B[i]['id'] in e['messages']))
    jd(res,out+'/episodes.json'); print(json.dumps({**{k:[e['id'] for e in v] for k,v in res.items()},'left_out':left}))
def quotes(out,f):
    his={b['id']:b['his'] for p in glob.glob(out+'/text/*.txt') for b in blocks(p)}; e=bad(jl(f),his,'line')
    if e: die('\n'.join(e[:25]))
    print('OK: %d lines'%len(jl(f)))
def score(out,key):
    K=[json.loads(l) for l in open(key)]; C=[k for k in K if k['kind']=='context']; K=[k for k in K if k['kind']!='context' and k['shown']]; ts={};first={}
    for m in msgs(out): ts[m['id']]=m['ts'][:19]+'Z'; first.setdefault(m['period'],ts[m['id']])
    calm={c['context'] for c in C}-{k['context'] for k in K if k['kind']=='mistake'}; R={}; lone=[]
    for f in sorted(glob.glob(out+'/marks/*.json'))+sorted(glob.glob(out+'/checked/*.json')):
        n=os.path.basename(f)[:-5]; p,tag=n.rsplit('.',1) if '/marks/' in f else (n,'checker'); c=next((c['context'] for c in C if p in first and c['from']<=first[p]<=c['to']),None)
        if not c: continue
        r=R.setdefault(tag,{'in':set(),'hit':{},'more':[],'questions':0}); r['in'].add(c); d=jl(f); r['questions']+=len(d.get('questions',[]))
        for kinds,field in ((('mistake','may'),'cases'),(('decision',),'questions')):
            E=d.get(field,[]); ks=[k for k in K if k['context']==c and k['kind'] in kinds]; edge=[[i for i,e in enumerate(E) if {ts.get(x) for x in [e['id']]+e.get('others',[])}&set(k['at'])] for k in ks]; took={}
            def give(j,seen):          # each entry stands for one known case at most, and as many cases as possible get one
                for i in edge[j]:
                    if i not in seen:
                        seen.add(i)
                        if i not in took or give(took[i],seen): took[i]=j; return True
                return False
            for j in range(len(ks)): give(j,set())
            for i,j in took.items(): r['hit'][ks[j]['n']]=E[i]
            if field=='cases': r['more']+=[(c,e) for i,e in enumerate(E) if i not in took]
    if not R: die('no marks in the contexts of the key')
    of=lambda r,**w:[k for k in K if k['context'] in r['in'] and all(k[x]==v for x,v in w.items())]; got=lambda r,L:'%d of %d'%(sum(k['n'] in r['hit'] for k in L),len(L))
    for t,r in R.items():
        print('%s, %d contexts: mistakes %s (told outright %s; named by the record %s); decisions %s, with %d questions marked; marks on no known mistake %d, of them in a calm context %d'%(t,len(r['in']),got(r,of(r,kind='mistake')),
            got(r,of(r,kind='mistake',strength='A')),got(r,of(r,kind='mistake',ground='record')),got(r,of(r,kind='decision')),r['questions'],len(r['more']),sum(c in calm for c,_ in r['more'])))
    T=sorted(R)
    for i,a in enumerate(T):
        for b in T[i+1:]:
            L=[k['n'] for k in K if k['kind']!='may' and k['context'] in R[a]['in']&R[b]['in']]; o=lambda x,y:[n for n in L if n in R[x]['hit'] and n not in R[y]['hit']]
            print('only %s and not %s: %d (%s); only %s and not %s: %d (%s)'%(a,b,len(o(a,b)),' '.join(o(a,b)),b,a,len(o(b,a)),' '.join(o(b,a))))
    print('\nTo be read: does the mark mean the known case? They are paired by the message alone.')
    for k in K:
        if any(k['context'] in r['in'] for r in R.values()): print('\n%s, %s: %s'%(k['n'],k['at'][0],k['find'])); print('\n'.join('  %s: %s'%(t,(lambda e:e.get('did') or e.get('asks'))(r['hit'][k['n']]) if k['n'] in r['hit'] else 'not found') for t,r in R.items() if k['context'] in r['in']))
    print('\nMarks on no known mistake: a false alarm, or a case that the key lacks.')
    for t,r in R.items():
        for c,e in r['more']: print('  %s, %s%s, %s, %s: %s'%(t,ts.get(e['id']),' (calm)' if c in calm else '',e.get('strength'),e.get('who'),e.get('did')))
if __name__=='__main__':
    F={k:globals()[k] for k in ('slim','check','passages','collect','compare','kinds','sample','count','held','episodes','quotes','score')}
    if len(sys.argv)<3 or sys.argv[1] not in F: print(__doc__); sys.exit(2)
    F[sys.argv[1]](*sys.argv[2:])
