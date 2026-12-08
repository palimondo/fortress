import sys, subprocess, re, json, collections, datetime
sys.path.insert(0, '.')
from markers import *
R = '/home/user/fortress'
def git(*a):
    return subprocess.run(['git', '-C', R] + list(a), capture_output=True, text=True, errors='replace').stdout
# lexicon from the skills at several points
texts = []
for rev in ['24af7743b6', '7b434aae52', '9a0f69e01a', '4569e7c59c', 'HEAD']:
    for f in git('ls-tree', '-r', '--name-only', rev, '.claude/skills/').split():
        if f.endswith('.md'):
            texts.append(git('show', rev + ':' + f))
BASE.update(verb_lexicon(texts))
FIN = finite_forms(BASE)
SKILLS = ('.claude/skills/coordinator/', '.claude/skills/fortress-repo/')
log = git('log', '--no-merges', '--since=2026-10-04', '--format=%H|%h|%aI|%an|%s', '--', *SKILLS)
rows = []
for line in log.splitlines():
    H, h, date, an, subj = line.split('|', 4)
    diff = git('show', '-U0', '--format=', H, '--', *SKILLS)
    cur = None
    add = collections.defaultdict(list); rem = collections.defaultdict(list)
    for d in diff.splitlines():
        if d.startswith('+++ '):
            cur = d[6:] if d.startswith('+++ b/') else None
        elif d.startswith('--- '):
            pass
        elif cur and d.startswith('+'):
            add[cur].append(d[1:])
        elif cur and d.startswith('-'):
            rem[cur].append(d[1:])
    # removed lines: their files are the same as added files in these diffs (no renames handled)
    remd = collections.defaultdict(list)
    for d in diff.splitlines():
        pass
    out = {'hash': h, 'date': date, 'subject': subj, 'files': {}, 'trailer': git('log','-1','--format=%(trailers:key=Co-Authored-By,valueonly)',H).strip()}
    # sentence sets
    removed_sents = set()
    for f, ls in rem.items():
        for l in ls:
            removed_sents.update(sentences_of_line(l))
    # need the file of removed lines: re-parse with --- a/
    cur = None; rem2 = collections.defaultdict(list)
    for d in diff.splitlines():
        if d.startswith('--- '):
            cur = d[6:] if d.startswith('--- a/') else None
        elif d.startswith('+++ '):
            pass
        elif cur and d.startswith('-') and not d.startswith('---'):
            rem2[cur].append(d[1:])
    removed_sents = set()
    for f, ls in rem2.items():
        for l in ls:
            removed_sents.update(sentences_of_line(l))
    added_sents = set()
    for f, ls in add.items():
        for l in ls:
            added_sents.update(sentences_of_line(l))
    out['removed'] = {}
    for f, ls in rem2.items():
        tot = {m: 0 for m in MARKERS}; W = 0; S = 0
        for l in ls:
            for s in sentences_of_line(l):
                if s in added_sents: continue
                r = score(s, FIN); W += r['_words']; S += 1
                for m in MARKERS: tot[m] += r[m]
        out['removed'][f] = {'words': W, 'sents': S, 'm': tot}
    for f, ls in add.items():
        tot = {m: 0 for m in MARKERS}; W = 0; S = 0; Wall = 0
        hits = []
        for l in ls:
            for s in sentences_of_line(l):
                r = score(s, FIN)
                Wall += r['_words']
                if s in removed_sents:
                    continue
                W += r['_words']; S += 1
                for m in MARKERS:
                    tot[m] += r[m]
                hm = [m for m in MARKERS if r[m]]
                if hm:
                    hits.append((hm, s))
        out['files'][f] = {'words': W, 'words_all': Wall, 'sents': S, 'm': tot, 'hits': hits}
    rows.append(out)
json.dump(rows, open('commits.json', 'w'))
print(len(rows))
