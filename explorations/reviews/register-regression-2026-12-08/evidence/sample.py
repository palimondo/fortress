import sys, glob, random
sys.path.insert(0,'.')
from markers import *
paths = [p for p in glob.glob('/home/user/fortress/.claude/skills/*/SKILL.md') + glob.glob('/home/user/fortress/.claude/skills/*/references/*.md') if '/coordinator/' in p or '/fortress-repo/' in p]
FIN = lexicon_from_repo(paths + ['/home/user/fortress/explorations/reviews/skills-writing-principles.md'])
hits = {m:[] for m in MARKERS}; W=0; S=0
for p in paths:
    if p.endswith('sources.md'): continue
    for line in open(p):
        for s in sentences_of_line(line):
            r = score(s, FIN); W += r['_words']; S+=1
            for m in MARKERS:
                if r[m]: hits[m].append((p.split('skills/')[1], s))
print('words', W, 'sentences', S)
for m in MARKERS: print(m, len(hits[m]), round(1000*len(hits[m])/W,1))
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
m = sys.argv[1] if len(sys.argv)>1 else None
if m:
    for p,s in random.sample(hits[m], min(15,len(hits[m]))): print('-', p, '|', s[:220])
