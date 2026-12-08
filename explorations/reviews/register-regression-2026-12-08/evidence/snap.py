import sys, subprocess, collections
sys.path.insert(0,'.')
from markers import *
R='/home/user/fortress'
def git(*a): return subprocess.run(['git','-C',R]+list(a),capture_output=True,text=True,errors='replace').stdout
texts=[]
for rev in ['24af7743b6','7b434aae52','9a0f69e01a','4569e7c59c','HEAD']:
    for f in git('ls-tree','-r','--name-only',rev,'.claude/skills/').split():
        if f.endswith('.md'): texts.append(git('show',rev+':'+f))
BASE.update(verb_lexicon(texts)); FIN=finite_forms(BASE)
CORE=['fragment','so_open','semicolon','long25','clause_stack','noun_of','possessive']
dates=['2026-10-09','2026-10-14','2026-10-21','2026-10-28','2026-11-04','2026-11-10','2026-11-17','2026-11-24','2026-12-01','2026-12-08T17:30']
for d in dates:
    rev=git('rev-list','-1','--before='+d,'HEAD').strip()
    line=[d[:10], rev[:10]]
    for sk, excl in [('coordinator',()),('fortress-repo',('revival-changes.md',))]:
        W=0;S=0;c=collections.Counter()
        for f in git('ls-tree','-r','--name-only',rev,'.claude/skills/'+sk+'/').split():
            if not f.endswith('.md') or f.endswith('sources.md') or f.endswith(excl): continue
            for l in git('show',rev+':'+f).splitlines():
                for s in sentences_of_line(l):
                    r=score(s,FIN); W+=r['_words']; S+=1; c.update({m:r[m] for m in MARKERS})
        line.append('%s %6dw core %4.1f w/s %4.1f' % (sk, W, 1000*sum(c[m] for m in CORE)/max(W,1), W/max(S,1)))
    print('  '.join(line))
