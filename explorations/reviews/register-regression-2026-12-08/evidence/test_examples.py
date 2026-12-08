import sys, glob, subprocess
sys.path.insert(0, '.')
from markers import *
paths = glob.glob('/home/user/fortress/.claude/skills/*/SKILL.md') + glob.glob('/home/user/fortress/.claude/skills/*/references/*.md') + ['/home/user/fortress/explorations/reviews/skills-writing-principles.md']
FIN = lexicon_from_repo(paths)
open('lexicon.txt','w').write('\n'.join(sorted(FIN)))
ex = {
 'ex1 (curator, commit bullet)': "- No order to commit nothing. The worker commits and pushes its own report and work, as `fortress-repo`'s committing part says, unless the workflow that runs it or this skill sets who commits and pushes. So no commit of its files costs your context.",
 'ex2 (curator, context bullet)': "- Keep your context for high-level decisions. Give workers the planning, the reviews of plans, the implementation and the verification, except a step that a part gives to you by name. Give them also exploration, tracing, transcripts, ledger rows, source and long reports, and act on their summaries.",
 'ex0 (97 before STE, 42b7d97c85)': subprocess.run(['git','-C','/home/user/fortress','show','42b7d97c85:.claude/skills/coordinator/SKILL.md'],capture_output=True,text=True).stdout.splitlines()[80],
 'praised (97 at d50118eda1)': subprocess.run(['git','-C','/home/user/fortress','show','d50118eda1:.claude/skills/coordinator/SKILL.md'],capture_output=True,text=True).stdout.splitlines()[80],
 'praised (102 at 31c429138f)': [l for l in subprocess.run(['git','-C','/home/user/fortress','show','31c429138f:.claude/skills/coordinator/references/delegating.md'],capture_output=True,text=True).stdout.splitlines() if l.startswith('- Leave the commit')][0],
 'praised (102 at HEAD)': [l for l in subprocess.run(['git','-C','/home/user/fortress','show','HEAD:.claude/skills/coordinator/references/delegating.md'],capture_output=True,text=True).stdout.splitlines() if 'commit nothing' in l][0],
}
for name, text in ex.items():
    tot = {m:0 for m in MARKERS}; W=0
    print('==', name)
    for s in sentences_of_line(text):
        r = score(s, FIN); W += r['_words']
        hits = {k:v for k,v in r.items() if v and not k.startswith('_')}
        print('  [%d] %s\n       %s' % (r['_words'], s, hits))
        for m in MARKERS: tot[m]+=r[m]
    print('  TOTAL words', W, {k:v for k,v in tot.items() if v})
