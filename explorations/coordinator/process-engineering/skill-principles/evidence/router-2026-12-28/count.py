#!/usr/bin/env python3
"""Which parts of the `fortress-repo` skill the agents opened, before and after a change of its SKILL.md. Two steps:

    count.py scan OUT.jsonl            one line for each transcript on this machine that loaded the skill or one of its parts
    count.py table OUT.jsonl [PART]    the shares, for records.md or PART

The text that an agent had is told by the first line of VERSIONS whose sentence stands in its transcript. A later change gets a line of its own above the
line of the text before it, since it still holds that one's sentence, and ends that one's time.
"Opened" is a Read, or a Bash call that is no search, that names the part. Left out: clones, and agents whose text is not told.
An agent whose brief names records.md is counted apart, since the router did not send it."""
import json,glob,math,time,os,re,sys,collections
from concurrent.futures import ProcessPoolExecutor
R='/root/.claude/projects'
VERSIONS=[('old','Every task needs `records.md`','','2026-12-25T02:24'),
          ('router','Before you use the record, read ','2026-12-28T21:20','9'),
          ('new','What stays only with you is lost','2026-12-25T02:05','2026-12-28T21:30')]   # name, sentence, first and last start of an agent that counts
PART=re.compile(r'fortress-repo/references/([\w-]+\.md)')
def one(f):
    try:
        sz=os.path.getsize(f)
        raw=open(f,errors='replace').read()
    except OSError: return None
    if 'fortress-repo' not in raw: return None
    loaded=False;parts=[];first=None;model=None;brief='';led=0;ledw=0;fl=None;n=0;when=None;reads=0
    cur=None
    for l in raw.split('\n'):
        if not l: continue
        try: d=json.loads(l)
        except ValueError: continue
        when=when or d.get('timestamp')
        m=d.get('message') or {}; c=m.get('content')
        if d.get('type')=='user' and not brief:
            t=c if isinstance(c,str) else ' '.join(b.get('text','') for b in c if isinstance(b,dict) and b.get('type')=='text') if isinstance(c,list) else ''
            brief=t
        if d.get('type')=='assistant':
            model=model or m.get('model')
            for b in c if isinstance(c,list) else []:
                if b.get('type')!='tool_use': continue
                n+=1; s=json.dumps(b.get('input'))
                if b['name']=='Skill' and 'fortress-repo' in s: loaded=True; first=first or n
                if b['name'] in('Read','Bash'):
                    if 'fortress-repo/SKILL.md' in s and b['name']=='Read': loaded=True; first=first or n
                    if b['name']=='Read':
                        for p in PART.findall(s): parts.append((p,'read'))
                    else:
                        whole=not re.search(r'\bgrep\b|\brg\b|git (log|diff|show|add|commit)',s)
                        cd=re.search(r'fortress-repo(/references)?',s)
                        for p in PART.findall(s): parts.append((p,'read' if whole else 'grep'))
                        if 'fortress-repo/references' in s:
                            for p in re.findall(r'(?<![\w/-])([a-z][\w-]+\.md)',s):
                                parts.append((p,'read' if whole else 'grep'))
                    if re.search(r'ledger-find:|gap-ledger|ledger:\d|R-\d{2,4}|ledger\.py',s): led+=1
                    if re.search(r'ledger\.py (add|note|rewrite|split|close|duplicate)|\$L (add|note|rewrite|split|close)',s): ledw+=1
    if not loaded and not parts: return None
    ver=next((v for v,w,_,_ in VERSIONS if w in raw),'?')
    got=sorted({p for p,k in parts if k=='read'}); gr=sorted({p for p,k in parts if k=='grep'})
    return dict(ver=ver,f=f[len(R)+1:],when=when,model=model,brief=brief[:200000],loaded=loaded,read=got,grep=gr,led=led,ledw=ledw,calls=n)
def kind(b):
    if 'batch-roles/' in b: return 'batch'
    if 'tools/record-landing' in b or 'record-clarity' in b or 'orientation' in b[:3000] or 'ledger-pass' in b: return 'record workflow'
    if 'skill' in b[:1500].lower() and ('cold' in b[:2000].lower() or 'skill writer' in b[:2500].lower()): return 'skill'
    return 'other'
def share(k,n):
    if not n: return '-'
    z=1.96;p=k/n;d=1+z*z/n;c=p+z*z/2/n;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)
    return f'{k} of {n}, {100*p:.0f} % [{100*(c-h)/d:.0f}, {100*(c+h)/d:.0f}]'
def table(path,part='records.md'):
    R=[json.loads(l) for l in open(path)]
    when={v:(a,z) for v,_,a,z in VERSIONS}
    R=[r for r in R if r['ver']!='?' and r['when'] and when[r['ver']][0]<=r['when']<when[r['ver']][1] and 'fork-boilerplate' not in r['brief'] and 'You are a clone' not in r['brief'][:3000]]
    for r in R: r['kind'],r['told']=kind(r['brief']),'records.md' in r['brief']
    # The same model on both sides: the Opus that most agents of the newest text ran on.
    last=[v for v,*_ in sorted(VERSIONS,key=lambda x:x[2]) if any(r['ver']==v and 'opus' in (r['model'] or '') for r in R)][-1]
    opus=collections.Counter(r['model'] for r in R if r['ver']==last and 'opus' in (r['model'] or '')).most_common(1)[0][0]
    fable=dict(collections.Counter(r['model'] for r in R if 'fable' in (r['model'] or '')).most_common(1))
    def show(t,xs): print(f'  {t:44}',share(sum(part in x['read'] for x in xs),len(xs)))
    for v,*_ in sorted(VERSIONS,key=lambda x:x[2]):
        X=[r for r in R if r['ver']==v]
        if not X: continue
        O=[r for r in X if not r['told'] and r['model']==opus]; B=[r for r in O if r['kind'] in('batch','other')]
        print(f'== {part}, text "{v}", {min(r["when"] for r in X)[:16]} to {max(r["when"] for r in X)[:16]}; one Opus version, not told by the brief')
        show('batch agents and single workers',B)
        show('  of these, those that used the ledger',[r for r in B if r['led']]); show('  of these, those that wrote the ledger',[r for r in B if r['ledw']])
        for role in('rung','skeptic'): show('  '+role+'s of a batch',[r for r in O if r['kind']=='batch' and next((x for x in sorted(set(re.findall(r'batch-roles/([\w-]+)\.md',r['brief']))) if x not in('every-role','main-tree')),'')==role])
        show('  workers outside a batch',[r for r in O if r['kind']=='other']); show('agents of the record workflows',[r for r in O if r['kind']=='record workflow'])
        show('Fable, not told',[r for r in X if not r['told'] and r['model'] in fable])
if __name__=='__main__':
    if len(sys.argv)<3: sys.exit(__doc__)
    if sys.argv[1]=='table': table(*sys.argv[2:4]); sys.exit()
    fs=[f for f in glob.glob(R+'/**/*.jsonl',recursive=True) if ('/subagents/' in f or os.path.dirname(f).count('/')==4)]
    fs=[f for f in fs if os.path.getmtime(f)>time.time()-60*86400]
    with ProcessPoolExecutor(3) as ex, open(sys.argv[2],'w') as o:
        k=0
        for r in ex.map(one,fs,chunksize=16):
            if r: k+=1; o.write(json.dumps(r)+'\n')
    print(len(fs),k)
