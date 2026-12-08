import sys, subprocess, re, json, os, glob, collections
sys.path.insert(0,'.')
from markers import *
R='/home/user/fortress'
def git(*a): return subprocess.run(['git','-C',R]+list(a),capture_output=True,text=True,errors='replace').stdout
def toks(t):
    t = CODE.sub(' CODE ', t)
    return [w.lower() for w in WORD.findall(t)]
def grams(ws, n=5): return set(tuple(ws[i:i+n]) for i in range(len(ws)-n+1))
rows = json.load(open('commits.json'))
byh = {r['hash']: r for r in rows}
def added_text(commits, revival):
    out=[]
    for h in commits:
        r = byh.get(h[:10])
        if not r: continue
        for f,v in r['files'].items():
            if f.endswith('sources.md'): continue
            if revival != f.endswith('revival-changes.md'): continue
            out += [s for hm,s in v['hits']]  # only hit sentences; replaced below
    return out
# need all new sentences, not only hits: recompute from diff
def new_sents(h, want):
    diff = git('show','-U0','--format=',h,'--','.claude/skills/fortress-repo/')
    cur=None; add=[]; rem=set()
    for d in diff.splitlines():
        if d.startswith('+++ '): cur = d[6:]
        elif d.startswith('--- '): pass
        elif d.startswith('-'): rem.update(sentences_of_line(d[1:]))
        elif d.startswith('+') and cur and not cur.endswith('sources.md') and want(cur):
            add += sentences_of_line(d[1:])
    return [s for s in add if s not in rem]
res=[]
for d in sorted(glob.glob(R+'/explorations/compile-ladder/climb-batch-*/skills/base.txt')):
    run = d.split('/')[-3]
    sk = os.path.dirname(d)
    base = open(d).read().strip()
    task = ''.join(open(p).read() for p in glob.glob(sk+'/task-*.md'))
    orient = ''.join(open(p).read() for p in glob.glob(R+'/explorations/compile-ladder/'+run+'/orientation/orientation.md'))
    # the run's commits: subjects naming the batch, after base, touching fortress-repo, within 2 days
    N = run.replace('climb-batch-','')
    log = git('log','--format=%h %s',base+'..main','--','.claude/skills/fortress-repo/').splitlines()
    cs = [l.split()[0] for l in log if re.search(r'\bbatch '+re.escape(N)+r"('s)?\b", l)]
    gt = grams(toks(task)); go = grams(toks(orient))
    for label, want, src in [('area parts', lambda f: not f.endswith('revival-changes.md'), gt), ('revival', lambda f: f.endswith('revival-changes.md'), go | gt)]:
        S = []
        for h in cs: S += new_sents(h, want)
        G = []; 
        for s in S: G += list(grams(toks(s)))
        if len(G) < 20: continue
        cov = sum(1 for g in G if g in src)/len(G)
        W = sum(len(words(s)) for s in S)
        core = 0
        for s in S:
            r = score(s, lexicon_from_repo([]) if False else FIN)
        res.append((run, label, len(cs), W, cov))
