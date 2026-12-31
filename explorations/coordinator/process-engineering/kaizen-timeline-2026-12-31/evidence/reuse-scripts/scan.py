# Which earlier process documents did the coordinator and its agents open since climb batch 46 landed (2026-12-26 00:17 UTC)?
import json,os,re,sys,glob,subprocess,fnmatch,collections
ROOT='/home/user/fortress'; P='/root/.claude/projects'; T0='2026-12-26T00:17'; LAND='3602d96624'
MAIN='fe616d40-a9c6-56d7-9da1-7168a172765d'
g=lambda *a: subprocess.run(['git','-C',ROOT,*a],capture_output=True,text=True).stdout
tree=set(g('ls-tree','-r','--name-only',LAND).split('\n'))
REV=r'(process-|workflow-redesign|batch-workflow-explained|clone-hook|copy-practice|coordinator-|project-memory|self-check-readers|skills-|prebuilt-rungs|register-regression|review-queue-triage|worker-|revival-part-use|digest-2026|opus-5-6-system|p102-test-first|revival-record-synthesis|plan-review|astra-record|decisions-review|open-markers)'
CO=r'(batched-climb-|climb-batch-3-(cost|redesign)|coordinator-work|fable-use|iteration-cost|process-decisions|record-|resume-rule|review-queue-learning|skeptic-scope|skill-|test-discipline|usage-metering|answer-form|interrupt-archaeology|ledger-health|consolidation-2026|orientation-2026|resort-|sorting-map|protocol-guides|experiment-2026-11-30|overnight-|row-splits|transcript-backup|ledger-pass/|next-climb|explorations-inventory|remote-container)'
def kind(p):
    if p.startswith('explorations/coordinator/process-engineering/'):
        r=p[len('explorations/coordinator/process-engineering/'):]
        if r.startswith('question-walkthrough-2026-12-25') : return 'walk'
        return 'proc'
    if p.startswith('explorations/coordinator/postmortem'): return 'proc'
    if re.match(r'explorations/reviews/'+REV,p): return 'proc'
    if re.match(r'explorations/coordinator/'+CO,p): return 'proc'
    if re.match(r'explorations/reviews/batch-[0-9N]',p) or re.match(r'explorations/coordinator/climb-batch-.*review',p): return 'batchreview'
    return None
docs={p:kind(p) for p in tree if kind(p) and not p.endswith(('skill-writer-brief.md','skill-cold-read-brief.md','coordinator-writer-task.md')) and re.search(r'\.(md|txt|json|jsonl|tsv)$',p)}
born={}
def firstdate(p):
    if p not in born:
        born[p]=(g('log','--diff-filter=A','--follow','--format=%ad','--date=short','--',p).split('\n') or [''])[-2 if True else 0] if True else ''
    return born[p]
NOTOPEN=re.compile(r'^\s*(git (add|commit|mv|push|log|rm|diff|status|rev|ls)|ls|wc|cat\s*>|tee|rm|mv|cp|mkdir|test|\[|sed -i|du|find|echo|printf|stat|touch|chmod)')
def segs(cmd):
    return re.split(r'\n|;|&&|\|\||(?<!\|)\|(?!\|)',cmd)
def norm(t,cwd):
    t=t.strip('\'"`,()[]{}:')
    t=re.sub(r'[#@].*$','',t)
    if t.startswith('doc:') or t.startswith('map:'): t=t.split(':',1)[1]
    if ':' in t and re.match(r'^[0-9a-f]{6,40}:|^(HEAD|main|origin)[^:]*:',t): t=t.split(':',1)[1]
    if t.startswith('/'):
        q=os.path.normpath(t)
        for r in ('/home/user/fortress/',):
            if q.startswith(r): return q[len(r):]
        m=re.match(r'/home/user/fortress-[^/]+/(explorations/.*)',q)
        return m.group(1) if m else None
    if t.startswith('explorations/'): return os.path.normpath(t)
    if not cwd: return None
    q=os.path.normpath(os.path.join(cwd,t))
    if q.startswith(ROOT+'/'): return q[len(ROOT)+1:]
    m=re.match(r'/home/user/fortress-[^/]+/(explorations/.*)',q)
    return m.group(1) if m else None
def expand(p):
    if any(c in p for c in '*?{'):
        alts=[p]
        while any('{' in a for a in alts):
            n=[]
            for a in alts:
                m=re.search(r'\{([^{}]*)\}',a)
                if not m: n.append(a.replace('{','')); continue
                n+= [a[:m.start()]+x+a[m.end():] for x in m.group(1).split(',')]
            alts=n
        out=set()
        for a in alts:
            if not re.match(r'explorations/(coordinator/(process-engineering|postmortem)[^*?]*|reviews/[a-z0-9]{4}|coordinator/[a-z0-9-]{5})',a.split('*')[0].split('?')[0]): continue
            rx=re.compile('^'+''.join('[^/]*' if c=='*' else '[^/]' if c=='?' else re.escape(c) for c in a)+'$')
            out|={d for d in docs if rx.match(d)}
        return out
    return {p} if p in docs else set()
def bash(cmd,cwd):
    """yield (doc, how) with how in open/search/touch"""
    env={}
    res=collections.defaultdict(set); dirs=set(); cur=cwd
    for s in segs(cmd):
        for m in re.finditer(r'(?:^|\s)([A-Za-z_][A-Za-z0-9_]*)=("[^"]*"|\'[^\']*\'|[^\s;]+)',s): 
            v=m.group(2).strip('"\''); env[m.group(1)]=re.sub(r'\$\{?(\w+)\}?',lambda k:env.get(k.group(1),k.group(0)),v)
        x=re.sub(r'\$\{?(\w+)\}?',lambda k:env.get(k.group(1),k.group(0)),s)
        m=re.match(r'^\s*\(?\s*cd\s+(\S+)',x)
        if m:
            c=m.group(1).strip('"\''); cur=c if c.startswith('/') else os.path.normpath(os.path.join(cur or ROOT,c))
            continue
        no=NOTOPEN.match(x); sr=re.match(r'^\s*(git grep|grep|rg|egrep)',x)
        for t in re.findall(r"[^\s'\"`=,()<>\[\]]+",x):
            if '/' not in t and '.md' not in t and '.json' not in t and '.txt' not in t and '.tsv' not in t: continue
            p=norm(t,cur)
            if not p: continue
            w=bool(re.search(r"open\([^)]*['\"]w|>\s*\S*$",x)) and '>' in x and x.strip().endswith(t)
            ex=expand(p)
            if len(ex)>20: dirs.add(p); continue
            for d in ex:
                res[d].add('touch' if (no or w) else 'search' if sr else 'open')
            if sr and (p.rstrip('/') in ('explorations','explorations/coordinator','explorations/reviews') or p.startswith('explorations/coordinator/process-engineering') or p.startswith('explorations/coordinator/postmortem')) and p not in docs: dirs.add(p.rstrip('/'))
    return res,dirs
def calls(f,t0=T0):
    cwd=ROOT
    for l in open(f,encoding='utf-8',errors='replace'):
        if '"timestamp"' not in l: continue
        m=re.search(r'"timestamp":"([^"]+)"',l)
        if '"tool_use"' not in l and '"type":"user"' not in l: continue
        try: d=json.loads(l)
        except Exception: continue
        ts=d.get('timestamp') or ''
        if ts<t0: continue
        yield d
def agent(f,main=False):
    r=dict(file=f,open={},search={},touch={},dirs=[],index=[],marks=[],talk=[],briefdocs=set(),brief='',calls=0,first='',last='')
    first=True
    for d in calls(f):
        if main and d.get('isSidechain'): continue
        ts=d['timestamp']; r['first']=r['first'] or ts; r['last']=ts
        c=(d.get('message') or {}).get('content')
        if d.get('type')=='user' and not main and not r['brief']:
            t=c if isinstance(c,str) else ' '.join(b.get('text','') for b in c if isinstance(b,dict) and b.get('type')=='text') if isinstance(c,list) else ''
            if t.strip(): r['brief']=t
        if d.get('type')!='assistant' or not isinstance(c,list): continue
        for b in c:
            if b.get('type')!='tool_use': continue
            n=b['name']; i=b['input']; r['calls']+=1; cwd=d.get('cwd') or ROOT
            if n=='Read':
                p=norm(i.get('file_path',''),cwd)
                if p in docs: r['open'].setdefault(p,ts)
                if p and p.endswith('coordinator/INDEX.md'): r['index'].append((ts,'Read INDEX.md'))
            elif n in('Grep','Glob'):
                p=norm(i.get('path',''),cwd) if i.get('path') else ''
                if p in docs: r['search'].setdefault(p,ts)
                if p and p.endswith('INDEX.md'): r['index'].append((ts,str(i)[:200]))
            elif n=='Bash':
                cmd=i.get('command','')
                res,dirs=bash(cmd,cwd)
                for p,h in res.items():
                    k='open' if 'open' in h else 'search' if 'search' in h else 'touch'; r[k].setdefault(p,ts)
                for x in dirs: r['dirs'].append((ts,x))
                for m in re.finditer(r"index:[^'\"]*",cmd): 
                    if 'facts-extract' in cmd or '$T' in cmd: r['index'].append((ts,m.group(0)[:120]))
                for s in segs(cmd):
                    if 'INDEX.md' in s and re.match(r'^\s*(git grep|grep|rg)',s): r['index'].append((ts,s.strip()[:160]))
                if 'marks.py' in cmd:
                    for m in re.finditer(r'marks\.py([^\n|;]*)',cmd): r['marks'].append((ts,m.group(1).strip()[:140]))
                elif re.search(r'\$M\b',cmd) and 'annotate' in cmd: r['marks'].append((ts,'?'+cmd[:120]))
                if re.search(r'workbench\.py',cmd) or re.search(r'\$W\b',cmd):
                    for m in re.finditer(r'(?:workbench\.py|\$W)([^\n|;]*)',cmd): r['talk'].append((ts,'wb '+m.group(1).strip()[:140]))
                if re.search(r'\.jsonl',cmd) and re.search(r'projects|conversation/',cmd): r['talk'].append((ts,'raw '+cmd[:100].replace('\n',' ')))
    if r['brief']:
        res,_=bash(r['brief'],ROOT); r['briefdocs']=set(res)
    return r
if __name__=='__main__':
    out=[]
    m=agent(f'{P}/-home-user-fortress/{MAIN}.jsonl',main=True); m['kind']='coordinator'; m['desc']='the coordinator'; out.append(m)
    since=subprocess.run(['find',P,'-name','*.jsonl','-newermt','2026-12-26 00:17'],capture_output=True,text=True).stdout.split()
    for f in since:
        if f.endswith(MAIN+'.jsonl') or f.endswith('journal.jsonl'): continue
        a=agent(f)
        if not a['last']: continue
        meta=f[:-6]+'.meta.json'; md=json.load(open(meta)) if os.path.exists(meta) else {}
        if '/subagents/workflows/' in f: k='workflow '+f.split('/workflows/')[1].split('/')[0]
        elif '/subagents/' in f: k='clone' if md.get('isFork') or md.get('agentType')=='fork' else 'worker'
        else: k='headless '+os.path.basename(os.path.dirname(f))
        a['kind']=k; a['desc']=md.get('description') or a['brief'][:90].replace('\n',' '); a['model']=md.get('model'); out.append(a)
    for a in out: a['briefdocs']=sorted(a['briefdocs'])
    json.dump(out,open('scan.json','w'),indent=0)
    print(len(out),len(docs))
