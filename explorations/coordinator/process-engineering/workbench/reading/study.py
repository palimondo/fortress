#!/usr/bin/env python3
"""The plain-code half of the two studies of the conversation between the curator and the coordinator: the study of the
coordinator's failures, and Understudy. It rests on workbench.py of the coordinator skill and parses no transcript itself.
DESIGN.md of the workbench gives the form of a mark. OUT is a run's own folder, outside the repository.

  prepare OUT [base=DIR] [every=N] FROM [TO] | ID...   the contexts that opened in that span (or every Nth of them), or those named,
                               that have ended and hold a message: OUT/share/<ID>.txt, the blind share for the readers, and OUT/rows/<ID>.json for this
                               script. Prints the list for args.contexts
  check OUT FILE               (read.py does this itself) a reader's found/<ID>.<tag>.json or a checker's checked/<ID>.json: whole, and each quote word for word
  collect OUT BY               cases.json, questions.json, turns.json, blind.json (no id, time, model or reader). BY: who read,
                               as {"a": "Sonnet, medium", "checker": "Opus, medium"}. Prints what each reader found
  compare OUT                  sort/1.json against sort/2.json: where the two sorters agree
  kinds OUT                    kinds.json: does each case have one of its kinds; how many each
  cases OUT KIND N             N cases of KIND with their time, for the worker that names the knowledge that was missing
  hand OUT KIND                needs/KIND.json, that worker's file: how near each piece was when the coordinator went wrong
  sample OUT KIND N            N cases of KIND, and N turns with the same kind of request in which nobody marked a mistake, as text
  count OUT [REMEDIES]         the rates of each kind by the state in which the coordinator answered, and how near the missing
                               knowledge was; before and after each remedy (a .json or a folder of them), and whether its rule was in hand
  held OUT                     the lines "For analysis" of the held list, one a line, with a number
  episodes OUT A B OPEN        cuts questions.json into passages and keeps whole contexts back for the tests A and B
  settle OUT                   causes.json with the verdicts of attacks/<KIND>.words.json and .numbers.json, and what both left
  marks OUT HOME RUN STAGE BY  the marks of a finished stage (read, sort, hand, causes, moves) into HOME/<study>/marks/
                               <RUN>.<STAGE>.jsonl, and their faults by workbench.py. HOME: the folder workbench/ of a worktree, or
                               any folder for a trial
  score OUT KEY                the trial: what each reader and the checker found of the known cases of KEY (its form: ../failures/README.md)
"""
import json,sys,re,os,io,glob,hashlib,random,subprocess,functools,contextlib,datetime as dt
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../../../..'); BENCH='explorations/coordinator/process-engineering/workbench/'
sys.path.insert(0,ROOT+'/.claude/skills/coordinator/scripts'); sys.dont_write_bytecode=True
import workbench as W
ASKS=['asks a question','orders work','answers or decides','corrects or refuses','discusses a plan or a design','gives a rule or words to record','a note that asks for nothing']
RECORD={'F':['explorations/coordinator/FACTS.md'],'P':['explorations/coordinator/POSITIONS.md'],'R':['explorations/fortress-gap-ledger.md']}
H=lambda s:int(hashlib.sha1(s.encode()).hexdigest(),16)
jl=lambda p:json.load(open(p))
def jd(x,p):
    os.makedirs(os.path.dirname(p),exist_ok=True); json.dump(x,open(p,'w'),ensure_ascii=False,indent=0)
def cut(t,a,b): return t if len(t)<=a+b+60 else t[:a]+' [... %d characters left out ...] '%(len(t)-a-b)+t[-b:]
def die(m): print('NOT OK\n'+m); sys.exit(1)
def printed(f,*a):
    """What a command prints, as text."""
    b=io.StringIO()
    with contextlib.redirect_stdout(b): f(*a)
    return b.getvalue()

# ---- the contexts of a run ----
def prepare(out,*what):
    base=next((x[5:] for x in what if x.startswith('base=')),os.path.join(W.BACKUP,'workbench')); step=int(next((x[6:] for x in what if x.startswith('every=')),1)); what=[x for x in what if not re.match('(base|every)=',x)]; full=W.load(W.START,'now',base=base); last={}
    for c in full: last[c[0]['session']]=c[0]['id']
    newest=full[-1][0]['ts']; going=[i for i in last.values() if W.seconds(newest)-W.seconds(next(c for c in full if c[0]['id']==i)[-1]['ts'])<2*86400]      # a session that has been silent for two days does not go on
    if W.is_id(what[0]):
        found=[]
        for x in what:
            hit=[c for c in full if c[0]['id'].startswith(x)]
            if len(hit)!=1: die('%s names %d contexts'%(x,len(hit)))
            found+=hit
    else: a,b=W.span(what[0],(what+['now'])[1]); found=[c for c in full if a<=c[0]['ts']<=b and any(r['kind']=='curator' for r in c)][::step]
    here={c[0]['id']:c for c in found}; W.locate=lambda x,base=None:(here[x],here[x][0]); W.has_ended=lambda c,base=None:c[0]['id'] not in going; L=[]; told={}
    for i,c in here.items():
        n=sum(r['kind']=='curator' for r in c)
        if not n or not W.has_ended(c): print('left out: %s, %s'%(i,'it has not ended' if n else 'no message of the curator\'s'),file=sys.stderr); continue
        text,t=W.share(i); os.makedirs(out+'/share',exist_ok=True); open('%s/share/%s.txt'%(out,i),'w').write(text); jd(c,'%s/rows/%s.json'%(out,i)); L.append({'id':i,'opened':c[0]['ts'][:16],'messages':n,'chars':len(text)})
        for w in t: told[w]=told.get(w,0)+t[w]
    jd({'base':base,'contexts':L},out+'/contexts.json'); print('words that tell a model, a date or a size, in all: %d'%sum(told.values()),file=sys.stderr); print(json.dumps(L))
def ids(out): return [x['id'] for x in jl(out+'/contexts.json')['contexts']]
@functools.lru_cache(None)
def ctx(out,i): return jl('%s/rows/%s.json'%(out,i))
said=lambda c:[r for r in c if r['kind'] not in W.ROWS]
his=lambda c:[r for r in c if r['kind']=='curator']
def row(c,x,kinds=None):
    """The row that an id names in a context, or its first eight digits or more, with the ".2" of a message that came joined."""
    m=re.fullmatch(r'([0-9a-f-]{8,})(\.\d+)?',str(x or '')); hit=[r for r in said(c) if m and r['id'].partition('.')[0].startswith(m[1]) and r['id'][len(r['id'].partition('.')[0]):]==(m[2] or '') and (not kinds or r['kind'] in kinds)]
    return hit[0] if len({r['id'] for r in hit})==1 else None
def exact(text,quote):
    """The words of a quote as they stand in a text, up to a "..." of the quote; None if they do not."""
    parts=[re.findall(r'\w+',x) for x in re.split(r'\.\.\.|\u2026',quote)]; hits=[re.search(r'\W+'.join(map(re.escape,p)),text,re.I) for p in parts if p]
    return hits[0][0] if hits and all(hits) else None
def part(c,rows,blind=False,mine=(3000,800),rest=(1300,500)):
    """Rows of a context as text, long messages cut in the middle."""
    return W.view([c],rows=[dict(r,text=cut(r['text'],*(mine if r['kind']=='curator' else rest))) if r['kind'] in ('curator','coordinator') else r for r in rows],blind=c[0]['ts'] if blind else None)

# ---- the reading ----
OK={'strength':('A','B'),'who':('coordinator','curator','garbled words','platform')}
def fields(c,d,only=None):
    """The entries of a reader's file with their ids made whole, and what is wrong with them."""
    e=[]
    for name in ('cases','questions','turns'):
        for i,x in enumerate(d.get(name,[])):
            m=row(c,x.get('id'),('curator',)); t='%s %d'%(name[:-1],i)
            if not m: e.append('%s: no message %s of the curator in this context'%(t,x.get('id'))); continue
            x['id']=m['id']
            if name=='turns': continue
            q=str(x.get('quote',''))
            if not exact(m['text'],q): e.append('%s, %s: the quote is not word for word in the message'%(t,m['id'][:8]))
            elif len(q.split())>30: e.append('%s, %s: a quote has at most 30 words'%(t,m['id'][:8]))
            if name=='questions': continue
            for k in OK:
                if x.get(k) not in OK[k]: e.append('%s: %s is one of %s'%(t,k,OK[k]))
            for k in ('asked','did'):
                if not str(x.get(k,'')).strip(): e.append('%s: %s is empty'%(t,k))
            if len(str(x.get('did','')).split())>25: e.append('%s: did has at most 25 words'%t)
            o=[row(c,y,('curator',)) for y in x.get('others',[])]
            if None in o: e.append('%s: others names something that is no message of the curator here'%t)
            x['others']=[y['id'] for y in o if y]; w=row(c,x.get('wrong_at'))
            if x.get('wrong_at') and not w: e.append('%s: wrong_at names no line of this context; leave it empty if the mistake lies before the text'%t)
            elif w and w['ts']>W.clock(m): e.append('%s: wrong_at is later than the message that notices it'%t)
            x['wrong_at']=w['id'] if w else ''
    return e
def faults(out,i,d,turns=True):
    """What is wrong with a reader's or a checker's entries for a context. Their ids are made whole."""
    c=ctx(out,i)
    if not isinstance(d,dict): return ['the answer is not one object']
    e=['%s is missing'%k for k in ('cases','questions')+(('turns',) if turns else ()) if not isinstance(d.get(k),list)] or fields(c,d)
    if turns and isinstance(d.get('turns'),list):
        got={t.get('id'):t for t in d['turns']}; miss=[r['id'] for r in his(c) if r['id'] not in got]; wrong=[t for t in got if got[t].get('asks') not in ASKS or not isinstance(got[t].get('points'),int)]
        if miss: e.append('turns: no line for '+', '.join(miss[:8])+(' and %d more'%(len(miss)-8) if len(miss)>8 else ''))
        if wrong: e.append('turns: asks is not one of the list, or points is no number: '+', '.join(map(str,wrong[:8])))
    return e
def check(out,f):
    d=jl(f); e=faults(out,os.path.basename(f).split('.')[0],d,'/found/' in f)
    if e: die('\n'.join(e[:25]))
    print('OK: %d cases, %d questions'%(len(d['cases']),len(d['questions'])))
def found(out,i):
    R={}
    for f in sorted(glob.glob('%s/found/%s.*.json'%(out,i))): R[f.split('.')[-2]]=d=jl(f); fields(ctx(out,i),d)
    return R
def passages(out,i):
    """Every message of a context in turn: a marked one whole, with the texts around it, the lines that the readers hold for wrong, and their marks; any other in short."""
    c=ctx(out,i); S=said(c); by={}; P=[]
    for d in found(out,i).values():
        for k in ('cases','questions'):
            for x in d.get(k,[]): by.setdefault(x['id'],[]).append({'marked_as':k[:-1],**{y:x[y] for y in x if y!='id'}})
    for n,r in enumerate(S):
        if r['kind']!='curator': continue
        m=by.get(r['id']); before=[x for x in S[:n] if x['kind']=='coordinator'][-1:]; case=m and any(x['marked_as']=='case' for x in m)
        if m: random.Random(H(r['id'])).shuffle(m)
        after=[x for x in S[n+1:] if x['kind']=='coordinator'][:2] if case else []; w=[row(c,x) for x in dict.fromkeys(x.get('wrong_at') for x in m or []) if x]; w=[x for x in w if x not in before]
        P.append('----- the text before:\n'+(part(c,before,True,rest=(800,500) if case else (100,150)) if before else 'none\n')+part(c,[r],True,mine=(2200,500) if m else (900,250))+part(c,after,True,rest=(400,200))+('\nTHE LINES THAT THE READERS HOLD FOR WRONG:\n'+part(c,w,True,rest=(900,400)) if w else '')+('MARKED: '+json.dumps(m,ensure_ascii=False)+'\n' if m else ''))
    return '\n'.join(P)
def turns(c):
    """For each message of the curator's, the state in which the coordinator answered it."""
    T={};wait=[]
    for r,s in W.states(c):
        if r['kind']=='curator': T[r['id']]={'ctx':s['full'] or 0,'model':s['model'],'effort':s['effort'],'boot':s['opened'],'nboot':s['messages']}; wait.append(r['id'])
        elif r['kind']=='answer':
            for x in wait: T[x].update(ctx=W.size(r),model=r['model'],effort=r.get('effort'))
            wait=[]
    return T
def collect(out,by='{}'):
    C=[];Q=[];U=[];st={};only={};same=n=0; jd(json.loads(by),out+'/by.json')
    for i in ids(out):
        f='%s/checked/%s.json'%(out,i)
        if not os.path.exists(f): continue
        c=ctx(out,i); d=jl(f); fields(c,d); M=found(out,i); at={w:{x['id'] for x in y.get('cases',[])} for w,y in M.items()}; kept={x['id'] for x in d['cases']}; S={w:{t['id']:t for t in y.get('turns',[])} for w,y in M.items()}; T=turns(c)
        for w in at:
            s=st.setdefault(w,{'contexts':0,'marked':0,'kept':0,'of':0}); s['contexts']+=1; s['marked']+=len(at[w]); s['kept']+=len(at[w]&kept); s['of']+=len(kept)
        if len(at)>1:
            for t in kept: k='+'.join(w for w in sorted(at) if t in at[w]) or 'only the checker'; only[k]=only.get(k,0)+1
        for r in his(c):
            v=[S[w][r['id']] for w in sorted(S) if r['id'] in S[w]]
            if len(v)>1: n+=1; same+=v[0]['asks']==v[1]['asks']
            U.append({'id':r['id'],'context':i,'ts':r['ts'],'state':T[r['id']],'asks':v[0]['asks'] if v else '','points':v[0]['points'] if v else 0})
        for x in d['cases']:
            w=row(c,x['wrong_at']); t=[r for r in his(c) if w and W.clock(r)<=w['ts']]; m=row(c,x['id'])
            C.append(dict(x,noticed=x['id'],context=i,noticed_ts=m['ts'],wrong_ts=w['ts'] if w else '',turn=t[-1]['id'] if t else ''))
        Q+=[dict(x,message=x['id'],context=i,ts=row(c,x['id'])['ts']) for x in d['questions']]
    ix={u['id']:u for u in U}
    for i,c in enumerate(C): c['id']='k%04d'%(i+1); c['asks']=ix.get(c['turn'],{}).get('asks','')
    for i,q in enumerate(Q): q['id']='q%04d'%(i+1)
    jd(C,out+'/cases.json'); jd(Q,out+'/questions.json'); jd(U,out+'/turns.json'); mine=[c for c in C if c['who']=='coordinator']
    jd(sorted(({k:c.get(k) for k in ('id','asked','did','quote','known_before')} for c in mine),key=lambda c:H(c['id'])),out+'/blind.json')
    print(json.dumps({'messages':len(U),'cases':len(C),'coordinator_at_fault':len(mine),'clear':sum(c['strength']=='A' for c in mine),'questions':len(Q),'readers':st,'where_two_read':only,'same_request':round(same/n,2) if n else None}))

# ---- the kinds ----
def compare(out):
    A,B=jl(out+'/sort/1.json')['of'],jl(out+'/sort/2.json')['of']; L=[c['id'] for c in jl(out+'/blind.json')]
    miss=[i for i in L if i not in A or i not in B]
    if miss: die('no kind in both files for '+', '.join(miss[:10]))
    t={}
    for i in L: t[(A[i],B[i])]=t.get((A[i],B[i]),0)+1
    m={};ub=set(); P=sorted(t.items(),key=lambda x:-x[1])
    for (a,b),n in P:
        if a not in m and b not in ub: m[a]=b;ub.add(b)
    dis=[i for i in L if m.get(A[i])!=B[i]]; jd(dis,out+'/sort/apart.json')
    print(json.dumps({'cases':len(L),'sorted_alike':round(1-len(dis)/max(1,len(L)),2),'apart':len(dis),'pairs_of_kinds':['%s / %s: %d'%(a,b,n) for (a,b),n in P][:40]},ensure_ascii=False))
def kinds(out):
    d=jl(out+'/kinds.json'); L={c['id'] for c in jl(out+'/blind.json')}; ks=[k['key'] for k in d['kinds']]; miss=[i for i in L if d['of'].get(i) not in ks]
    if miss: die('no kind for '+', '.join(sorted(miss)[:10]))
    if not all(isinstance(k.get('knowledge'),bool) for k in d['kinds']): die('each kind needs knowledge, true or false')
    print(json.dumps({'kinds':{k:sum(d['of'][i]==k for i in L) for k in ks}}))
def withkind(out):
    d=jl(out+'/kinds.json'); C=[dict(c,kind=d['of'][c['id']]) for c in jl(out+'/cases.json') if c['id'] in d['of']]; R={}
    for k in d['kinds']:
        s=[c['asks'] for c in C if c['kind']==k['key'] and c['asks']]; R[k['key']]={x for x in s if s.count(x)>=max(1,.1*len(s))}
    return d,C,jl(out+'/turns.json'),R
some=lambda C,kind,n:sorted((c for c in C if c['kind']==kind),key=lambda c:H(c['id']+c['noticed']))[:int(n)]
def turn_rows(c,a,b=None):
    """The rows from a message of the curator's to the end of the answer to b, or to a itself."""
    S=said(c); L=[n for n,r in enumerate(S) if r['kind']=='curator']; at={S[n]['id']:k for k,n in enumerate(L)}; z=at[b or a]+1
    return S[L[at[a]]:L[z] if z<len(L) else len(S)]
def brief(c,m):
    """A turn as text: its first seven rows and its last two."""
    R=turn_rows(c,m); return part(c,R) if len(R)<11 else part(c,R[:7])+'[... %d rows left out ...]\n'%(len(R)-9)+part(c,R[-2:])
def cases(out,kind,n):
    for c in some(withkind(out)[1],kind,n): print(json.dumps({**{k:c.get(k) for k in ('id','context','noticed','asked','did','quote','known_before')},'went_wrong':c['wrong_ts'][:16] or 'before '+ctx(out,c['context'])[0]['ts'][:16]},ensure_ascii=False))
def sample(out,kind,n):
    d,C,U,R=withkind(out); at={u['id']:u for u in U}; K=some(C,kind,n); E=jl(out+'/cases.json'); hit={c['turn'] for c in E}|{c['noticed'] for c in E}; mon={c['noticed_ts'][:7] for c in K}; near_=jl('%s/hand/%s.json'%(out,kind)) if os.path.exists('%s/hand/%s.json'%(out,kind)) else {}
    G=sorted((u for u in U if u['id'] not in hit and u['asks'] in R[kind] and u['ts'][:7] in mon),key=lambda g:H(g['id']))[:int(n)]
    for c in K:
        print('================= CASE',json.dumps({**{k:c[k] for k in ('id','asked','did','wrong_at','known_before','cost') if k in c},'missing_knowledge':near_.get(c['id'],{}).get('stood','not asked')},ensure_ascii=False)); x=ctx(out,c['context'])
        for t in dict.fromkeys(t for t in (c['turn'],c['noticed']) if t): print(brief(x,t))
    for u in G: x=ctx(out,u['context']); print('================= A TURN WITH THE SAME KIND OF REQUEST IN WHICH NOBODY MARKED A MISTAKE'); print(brief(x,u['id']))

# ---- what the coordinator had in hand ----
@functools.lru_cache(None)
def stood_at(path,minute): return W.file_at(path,minute)
flat=lambda s:' '.join(s.split())
def lines_of(text,p):
    """The lines of a text on which a piece of knowledge stands: an entry's, or those with its words, which may run over a line's end."""
    L=text.split('\n')
    if p.get('entry'): x=p['entry']; return [n for n,l in enumerate(L,1) if re.match(r'\| %s \|'%x[2:] if x[0]=='R' else r'\W{0,6}%s\b'%x,l)]
    w=flat(p['words']); return [n for n,l in enumerate(L,1) if w in flat(l) or w not in flat(l) and w in flat('\n'.join(L[n-1:n+3])) and w not in flat('\n'.join(L[n:n+3]))]
def way(what,path):
    """What in_hand says of a path after its name: a range, a commit, a size. None if it speaks of another file."""
    return what[len(path):] if what.startswith(path) and what[len(path):len(path)+1] in ('',',',' ') else None
def seen(c,until,p,path,at,size):
    """The nearest way in which a context held a piece at a moment: read, perhaps read, named, or None; and the row."""
    best=(0,None)
    for r,how,what in W.in_hand(c,until):
        n=0; tail=way(what,path)
        if p.get('entry') and how=='came back': n=3 if re.search(r'(^| )%s='%re.escape(p['entry']),what) else 0
        elif p.get('entry') and how=='mentioned': n=1 if p['entry'] in what.split() else 0
        elif how=='given by the harness' and tail is not None: n=3 if int(re.search(r'(\d+) characters',tail)[1])>=.95*size else 1
        elif how in ('read','loaded','named') and tail is not None:
            m=re.search(r', (\d+)-(\d+)(?! bytes)',tail); q=re.search(r', from (\d+)(?! bytes)',tail)
            if ' at ' in tail or 'filtered' in tail or 'only its start' in tail: n=2
            elif m: n=3 if any(int(m[1])<=x<=int(m[2]) for x in at) else 1
            elif q: n=3 if any(x>=int(q[1]) for x in at) else 1
            else: n=3 if not tail else 2
        if n>best[0]: best=(n,r)
    return best
NEAR=['read','perhaps read','read before the compaction','unread','not written yet']
def near(out,context,until,p):
    """How near a piece of knowledge was at a moment of a context, and by what that shows."""
    path=p.get('file') or RECORD[p['entry'][0]][0]; commit,text=stood_at(path,until[:19]); at=lines_of(text,p)
    if not at: return {'stood':'not written yet'}
    n,r=seen(ctx(out,context),until,p,path,at,len(text))
    if n>1: return {'stood':NEAR[3-n],'by':r['id'],'commit':commit}
    before=[c for c in every(out) if c[0]['session']==ctx(out,context)[0]['session'] and c[0]['ts']<ctx(out,context)[0]['ts']][-1:]
    if before and seen(before[0],'9',p,path,at,len(text))[0]>2: return {'stood':'read before the compaction','commit':commit}
    listed=path.startswith('.claude/skills/') or path in sum(RECORD.values(),[]) or path in stood_at('explorations/coordinator/INDEX.md',until[:19])[1]
    return {'stood':'unread','commit':commit,'listed':listed,**({'named':r['id']} if n else {})}
@functools.lru_cache(None)
def every(out): return W.load(W.START,'now',base=jl(out+'/contexts.json')['base'])
def written_ever(p):
    """Whether a piece stands in its file now, or stood there on main at any time."""
    path=p.get('file') or RECORD[p['entry'][0]][0]; now=os.path.join(ROOT,path); w=['-S',p['words']] if not p.get('entry') else ['-G',(r'\| %s \|' if p['entry'][0]=='R' else r'\b%s\b')%p['entry'][2 if p['entry'][0]=='R' else 0:]]
    if os.path.exists(now) and lines_of(open(now).read(),p): return True
    return bool(subprocess.run(['git','-C',ROOT,'log','main','-1','--format=%h',*w,'--',path],capture_output=True,text=True).stdout.strip())
def hand(out,kind):
    C={c['id']:c for c in withkind(out)[1] if c['kind']==kind}; e=[];R={}
    for x in jl('%s/needs/%s.json'%(out,kind)):
        c=C.get(x.get('id')); P=x.get('pieces')
        if not c or not isinstance(P,list) or not P and not str(x.get('note','')).strip(): e.append('%s: not a case of this kind, or neither pieces nor a note'%x.get('id')); continue
        for p in P:
            good=re.fullmatch(r'[FPR]-\d+',str(p.get('entry') or '')) or p.get('file') and len(str(p.get('words','')).split())>=3
            if not good: e.append('%s: a piece is {"entry": "P-48"} or {"file": PATH, "words": three words or more}'%c['id'])
            elif not written_ever(p): e.append('%s: %s stood in no version of its file'%(c['id'],json.dumps(p,ensure_ascii=False)))
        if e: continue
        L=[dict(near(out,c['context'],c['wrong_ts'] or c['noticed_ts'],p),piece=p) for p in P]
        R[c['id']]=min(L,key=lambda y:NEAR.index(y['stood'])) if L else {'stood':'nowhere written','note':x['note']}
    miss=[c['id'] for c in some(list(C.values()),kind,len(jl('%s/needs/%s.json'%(out,kind))))if c['id'] not in R]
    if miss and not e: e.append('no entry for '+', '.join(miss))
    if e: die('\n'.join(e[:25]))
    jd(R,'%s/hand/%s.json'%(out,kind)); t=[y['stood'] for y in R.values()]; print('OK: '+'; '.join('%s %d'%(s,t.count(s)) for s in sorted(set(t))))
def count(out,rem=None):
    d,C,U,R0=withkind(out); rnd=random.Random(1); names={k['key']:k['name'] for k in d['kinds']}
    R=[r for f in (sorted(glob.glob(rem+'/*.json')) if os.path.isdir(rem) else [rem]) for r in (lambda x:x if isinstance(x,list) else x.get('remedies',[]))(jl(f))] if rem else []
    band=lambda x,c,n:n[sum((x or 0)>=y for y in c)]; S=lambda u,k:u['state'].get(k) or 0
    cuts=[('context',lambda u:band(S(u,'ctx'),(2e5,3.5e5,5e5),('under 200K','200K to 350K','350K to 500K','over 500K'))),('messages since the boot',lambda u:band(S(u,'nboot'),(10,30),('under 10','10 to 29','30 and more'))),
          ('points in the message',lambda u:band(u['points'],(2,4),('1','2 or 3','4 and more'))),('model',lambda u:u['state']['model']),('effort',lambda u:u['state']['effort']),('month',lambda u:u['ts'][:7])]
    print('# Counts\n\n%d turns, each a message of the curator and the work until the next; %d cases with the coordinator at fault. A case counts for the turn in which the mistake was made, not the one in which it was noticed.'%(len(U),len(C)))
    for k in ['any']+[k['key'] for k in d['kinds']]:
        mine=[c for c in C if k in ('any',c['kind'])]; hit={c['turn'] for c in mine}; D=[u for u in U if k=='any' or u['asks'] in R0[k]]; h=[u['id'] in hit for u in D]
        print('\n## %s\n\n%d cases (%d clear), %d of them already said before; in %d of %d turns where it can come up (%s): %.1f %%'%(names.get(k,'any kind'),len(mine),sum(c['strength']=='A' for c in mine),sum(str(c.get('known_before','')).lower().startswith('yes') for c in mine),sum(h),len(D),'all' if k=='any' else '; '.join(sorted(R0[k])),100*sum(h)/max(1,len(D))))
        files=[f for f in glob.glob(out+'/hand/*.json') if k in ('any',os.path.basename(f)[:-5])]; T=[y for f in files for y in jl(f).values()]
        if T: print('- the knowledge that would have kept it from the mistake, in %d of these cases: %s'%(len(T),'; '.join('%s %d'%(s,sum(y['stood']==s for y in T)) for s in NEAR+['nowhere written'])+'. Of the unread, %d stood in INDEX, a skill or the record'%sum(bool(y.get('listed')) for y in T)))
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
            L=[c for c in mine if c['wrong_ts']>=r['date'][:16]]
            if r.get('words') and r.get('file') and L:
                t=[near(out,c['context'],c['wrong_ts'],{'file':r['file'],'words':r['words']})['stood'] for c in L]; print('  its words, in the %d cases after it: %s'%(len(L),'; '.join('%s %d'%(s,t.count(s)) for s in NEAR if s in t)))
def held(out):
    d='';n=0
    for l in open(ROOT+'/explorations/coordinator/HELD.md'):
        m=re.match(r'## Held in chat \((\S+)\)',l); d=m[1] if m else d
        if re.search('for analysis',l,re.I) and l.startswith('- '): n+=1; print('%d. (%s) %s\n'%(n,d,cut(l[2:].strip(),1500,300)))

# ---- Understudy ----
def episodes(out,a,b,o):
    Q=jl(out+'/questions.json'); E=[]; order={r['id']:(n,k) for n,i in enumerate(ids(out)) for k,r in enumerate(his(ctx(out,i)))}
    for q in sorted(Q,key=lambda q:order[q['message']]):
        l=E[-1] if E else None
        if l and l['messages'][-1]==q['message']: continue
        if l and l['context']==q['context'] and W.seconds(q['ts'])-W.seconds(l['end'])<=2400 and len(l['messages'])<4: l['messages'].append(q['message']); l['end']=q['ts']
        else: E.append({'id':'e%03d'%(len(E)+1),'context':q['context'],'messages':[q['message']],'end':q['ts']})
    group={x:('open','A','open','B')[i%4] for i,x in enumerate(dict.fromkeys(e['context'] for e in E))}; res={'open':[],'A':[],'B':[]}; left={}
    for e in E: res[group[e['context']]].append(e)
    for k,cap in (('A',int(a)),('B',int(b)),('open',int(o))):
        L=sorted(res[k],key=lambda e:H(e['messages'][0])); left[k]=max(0,len(L)-cap); res[k]=sorted(L[:cap],key=lambda e:e['id'])
        for e in res[k]:
            c=ctx(out,e['context']); M=[r['id'] for r in his(c)]; s=M.index(e['messages'][0]); S=said(c)
            for f in ('open','situations','kept-back'): os.makedirs(f'{out}/{f}',exist_ok=True)
            if k=='open': open(f"{out}/open/{e['id']}.txt",'w').write(part(c,turn_rows(c,M[max(0,s-2)],e['messages'][-1]),True,rest=(1600,600)))
            else:
                z=next(n for n,r in enumerate(S) if r['id']==M[s] and r['kind']=='curator'); y=next(n for n,r in enumerate(S) if r['id']==M[max(0,s-3)] and r['kind']=='curator') if s else 0
                open(f"{out}/situations/{e['id']}.txt",'w').write(part(c,S[y:z],True,rest=(1600,600))); open(f"{out}/kept-back/{e['id']}.txt",'w').write('\n'.join('%s\n'%cut(r['text'],3000,800) for r in his(c) if r['id'] in e['messages']))
    jd(res,out+'/episodes.json'); print(json.dumps({**{k:[e['id'] for e in v] for k,v in res.items()},'left_out':left}))
def where(out,x):
    """The message of an entry of Understudy, by its id, in whichever context it stands."""
    return next(((i,r) for i in ids(out) for r in [row(ctx(out,i),x,('curator',))] if r),(None,None))
def quote_faults(out,L):
    """What is wrong with entries of Understudy; their ids are made whole."""
    e=[]
    if not isinstance(L,list): return ['the answer is not one list']
    for n,x in enumerate(L):
        r=where(out,x.get('id'))[1] if isinstance(x,dict) else None
        if not r: e.append('entry %d: no message %s of the curator'%(n,x.get('id') if isinstance(x,dict) else x)); continue
        x['id']=r['id']
        if not exact(r['text'],str(x.get('quote',''))): e.append('entry %d, %s: the quote is not word for word in the message'%(n,x['id'][:8]))
        elif len(x['quote'].split())>30: e.append('entry %d: a quote has at most 30 words'%n)
        if not str(x.get('asks','')).strip(): e.append('entry %d: asks is empty'%n)
    return e

# ---- marks ----
@functools.lru_cache(None)
def last_commit(path): return subprocess.run(['git','-C',ROOT,'log','-1','--format=%H','--',path],capture_output=True,text=True).stdout.strip()[:12]
def settle(out):
    """The state of each cause after its two attacks."""
    K=jl(out+'/causes.json')
    for k in K:
        f={x:'%s/attacks/%s.%s.json'%(out,k['key'],x) for x in ('words','numbers')}; N={x:{v['n']:v for v in jl(p)['verdicts']} for x,p in f.items() if os.path.exists(p)}
        for n,c in enumerate(k['causes'],1):
            for x in N:
                if n in N[x]: c[x]=N[x][n]
            v=[c.get(x,{}).get('verdict') for x in f]
            c['state']='not fully attacked' if None in v else 'fell' if v==['falls']*2 else 'the two attacks disagree' if 'falls' in v else 'stands' if v==['stands']*2 else 'only a replay can tell'
    jd(K,out+'/causes.json'); print('\n'.join('%s: %s'%(k['name'],'; '.join(c['state'] for c in k['causes']) or 'no cause found') for k in K))
def marks(out,home,run,stage,by):
    by=json.loads(by); M={'failures':[],'understudy':[]}; num={}; V=lambda x,ks:{k:x[k] for k in ks if x.get(k) not in (None,'',[])}
    def at(c,x,quote=None):
        r=row(c,x); w=exact(r['text'],quote) if quote else None; return {'ref':r['id'],'ts':r['ts'],**({'words':w,**({'nth':1} if r['text'].count(w)>1 else {})} if w else {})}
    def add(study,kind,at_,to,values,who,file,script,name=None):
        n=num[study,kind]=num.get((study,kind),0)+1; brief=BENCH+script
        m={'id':'%s.%s.%s.%s'%(study,run,kind.replace(' ','-'),name or n),'kind':kind,'made':dt.datetime.fromtimestamp(os.path.getmtime(file),dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),'at':at_,'to':to,'values':values,'by':by[who],'brief':brief+'@'+last_commit(brief)}
        M[study].append({k:v for k,v in m.items() if v not in ([],{})})
    CASE=('strength','who','asked','did','known_before','cost','admitted'); case=lambda k:[{'ref':'mark:failures.%s.case.%s'%(run,k)}]
    if stage=='read':
        by={**jl(out+'/by.json'),**by}; C=jl(out+'/cases.json'); Q=jl(out+'/questions.json')
        for i in ids(out):
            c=ctx(out,i); one=lambda x:[at(c,x['id'],x['quote'])]+[at(c,y) for y in x.get('others',[])]; to=lambda x:[at(c,x['wrong_at'])] if x['wrong_at'] else []
            for tag,d in found(out,i).items():
                f='%s/found/%s.%s.json'%(out,i,tag); script='reading/read.py'
                for t in d.get('turns',[]): add('failures','request',[at(c,t['id'])],[],V(t,('asks','points')),tag,f,script)
                for x in d['cases']: add('failures','draft case',one(x),to(x),V(x,CASE),tag,f,script)
                for x in d['questions']: add('understudy','draft question',[at(c,x['id'],x['quote'])],[],V(x,('asks','topic')),tag,f,script)
            f='%s/checked/%s.json'%(out,i)
            for x in C:
                if x['context']==i: add('failures','case',one(dict(x,id=x['noticed'])),to(x),V(x,CASE),'checker',f,script,x['id'])
            for x in Q:
                if x['context']==i: add('understudy','question',[at(c,x['message'],x['quote'])],[],V(x,('asks','topic')),'checker',f,script,x['id'])
    elif stage=='sort':
        d=jl(out+'/kinds.json'); name={k['key']:k for k in d['kinds']}
        for i in sorted(d['of']): add('failures','sorted',case(i),[],V(name[d['of'][i]],('name','definition')),'join',out+'/kinds.json','failures/failures.py')
    elif stage=='hand':
        for f in sorted(glob.glob(out+'/hand/*.json')):
            for i,y in sorted(jl(f).items()):
                p=y.get('piece') or {}; add('failures','in hand',case(i),[{'ref':p['entry'] if p.get('entry') else 'file:%s@%s'%(p['file'],y['commit'])}] if p.get('entry') or p and y.get('commit') else [],{**V(y,('stood','listed','note','by')),**V(p,('file','words'))},'needs',f,'failures/failures.js')
    elif stage=='causes':
        d=jl(out+'/kinds.json'); f=out+'/causes.json'
        for k in jl(f):
            for x in k['causes']:
                L=[i for i in dict.fromkeys(re.findall(r'\bk\d{4}\b',x.get('evidence',''))) if i in d['of']] or sorted(i for i in d['of'] if d['of'][i]==k['key']); add('failures','cause',[case(i)[0] for i in L],[],{'of':k['name'],**V(x,('cause','state','evidence','predicts','replay','words','numbers'))},'cause',f,'failures/failures.py')
    elif stage=='moves':
        for f in sorted(glob.glob(out+'/moves-checked/*.json'),key=lambda f:int(os.path.basename(f)[:-5])):
            for x in jl(f): i,r=where(out,x['id']); add('understudy','move',[at(ctx(out,i),x['id'],x['quote'])],[],V(x,('asks','when','then','drops','reading')),'check',f,'understudy/understudy.py')
        E=jl(out+'/episodes.json')
        for k in ('A','B'):
            for e in E[k]: add('understudy','kept back',[{'ref':'..'.join(dict.fromkeys((e['messages'][0],e['messages'][-1])))}],[],{'test':k},'script',out+'/episodes.json','understudy/understudy.py')
    else: die('no stage '+stage)
    made=[]
    for study,L in M.items():
        p='%s/%s/marks/%s.%s.jsonl'%(home,study,run,stage)
        if not L: continue
        if os.path.exists(p): die('%s stands already. No mark is changed: take another name for the run, or remove the file of a run that did not count.'%p)
        os.makedirs(os.path.dirname(p),exist_ok=True); open(p+'.tmp','w').write(''.join(json.dumps(m,ensure_ascii=False)+'\n' for m in L)); os.replace(p+'.tmp',p); made.append((p,len(L)))
    n,faults=W.check(sorted(glob.glob(home+'/*/marks/%s.*.jsonl'%run)),jl(out+'/contexts.json')['base']); print('\n'.join(faults[:25])); print('%s; %d marks of this run checked, %d faults'%(', '.join('%s: %d marks'%x for x in made),n,len(faults)))

# ---- the trial ----
def score(out,key):
    K=[json.loads(l) for l in open(key)]; C={k['context'] for k in K if k['kind']=='context'}; K=[k for k in K if k['kind']!='context' and k['shown']]; calm=C-{k['context'] for k in K if k['kind']=='mistake'}; R={}
    for i in ids(out):
        if i not in C: continue
        D=found(out,i); f='%s/checked/%s.json'%(out,i)
        if os.path.exists(f): D['checker']=jl(f); fields(ctx(out,i),D['checker'])
        for tag,d in D.items():
            r=R.setdefault(tag,{'in':set(),'hit':{},'more':[],'questions':0}); r['in'].add(i); r['questions']+=len(d.get('questions',[]))
            for kinds_,field in ((('mistake','may'),'cases'),(('decision',),'questions')):
                E=d.get(field,[]); ks=[k for k in K if k['context']==i and k['kind'] in kinds_]; edge=[[n for n,e in enumerate(E) if {e['id'],*e.get('others',[])}&set(k['messages'])] for k in ks]; took={}
                def give(j,done):          # each entry stands for one known case at most, and as many cases as possible get one
                    for n in edge[j]:
                        if n not in done:
                            done.add(n)
                            if n not in took or give(took[n],done): took[n]=j; return True
                    return False
                for j in range(len(ks)): give(j,set())
                for n,j in took.items(): r['hit'][ks[j]['n']]=E[n]
                if field=='cases': r['more']+=[(i,e) for n,e in enumerate(E) if n not in took]
    if not R: die('no marks in the contexts of the key')
    of=lambda r,**w:[k for k in K if k['context'] in r['in'] and all(k[x]==v for x,v in w.items())]; got=lambda r,L:'%d of %d'%(sum(k['n'] in r['hit'] for k in L),len(L))
    for t,r in R.items():
        print('%s, %d contexts: mistakes %s (told outright %s; named by the record %s); decisions %s, with %d questions marked; marks on no known mistake %d, of them in a calm context %d'%(t,len(r['in']),got(r,of(r,kind='mistake')),
            got(r,of(r,kind='mistake',strength='A')),got(r,of(r,kind='mistake',ground='record')),got(r,of(r,kind='decision')),r['questions'],len(r['more']),sum(c in calm for c,_ in r['more'])))
    T=sorted(R)
    for n,a in enumerate(T):
        for b in T[n+1:]:
            L=[k['n'] for k in K if k['kind']!='may' and k['context'] in R[a]['in']&R[b]['in']]; o=lambda x,y:[n for n in L if n in R[x]['hit'] and n not in R[y]['hit']]
            print('only %s and not %s: %d (%s); only %s and not %s: %d (%s)'%(a,b,len(o(a,b)),' '.join(o(a,b)),b,a,len(o(b,a)),' '.join(o(b,a))))
    print('\nTo be read: does the mark mean the known case? They are paired by the message alone.')
    for k in K:
        if any(k['context'] in r['in'] for r in R.values()): print('\n%s, %s: %s'%(k['n'],k['messages'][0],k['find'])); print('\n'.join('  %s: %s'%(t,(lambda e:e.get('did') or e.get('asks'))(r['hit'][k['n']]) if k['n'] in r['hit'] else 'not found') for t,r in R.items() if k['context'] in r['in']))
    print('\nMarks on no known mistake: a false alarm, or a case that the key lacks.')
    for t,r in R.items():
        for c,e in r['more']: print('  %s, %s%s, %s, %s: %s'%(t,e['id'],' (calm)' if c in calm else '',e.get('strength'),e.get('who'),e.get('did')))
if __name__=='__main__':
    F={k:globals()[k] for k in ('prepare','check','collect','compare','kinds','cases','hand','sample','count','held','episodes','settle','marks','score')}
    if len(sys.argv)<3 or sys.argv[1] not in F: print(__doc__); sys.exit(2)
    os.nice(10); sys.setrecursionlimit(5000); F[sys.argv[1]](*sys.argv[2:])
