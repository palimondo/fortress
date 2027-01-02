#!/usr/bin/env python3
# What does a reader get who holds each field of an episode or an arc against the points that it names, if a script pulls them together? Counted on 2 January 2027
# for ../DESIGN.md, "Is it grounded?", by script alone: no model has read anything. It also counts the pointers that lead nowhere.
#   python3 grounding-sizes.py                    takes some five seconds
#   python3 grounding-sizes.py 41d5414f-5012.6,7  prints the words behind some pointers
# A point's words are the piece of the message that the annotations mark. Commits, reports and workers are not in the sizes: an episode names them for the whole file and
# not for a field, so no script can say which sentence rests on them.
import glob, json, os, re, sys, yaml
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = HERE + '/../../'; W = '/home/user/fortress-transcripts-blinded/workbench/'
sys.path.insert(0, HERE.split('/explorations/')[0] + '/.claude/skills/coordinator/scripts/annotate'); import marks
text = {t.id: t.text for t in marks.B.texts()}; at = {}
for path in glob.glob(W + 'annotations/*.jsonl'):
    for d in map(json.loads, open(path)):
        for p in d.get('points', []): at[d['id'][:13], str(p['n'])] = p.get('at')
def pointers(s): return [(m[1], n) for m in re.finditer(r'\b([0-9a-f]{8}-[0-9a-f]{4})\.(\d+(?:,\d+)*)', s) for n in m[2].split(',')]
def words(k): a = at.get(k); return text.get(k[0], '')[a[0]:a[1]] if a else ''
def sentences(s): return len(re.findall(r'[.?!:](?:\s|$)', s))
if sys.argv[1:]: [print('%s.%s: %s\n' % (*k, words(k))) for k in pointers(' '.join(sys.argv[1:]))]; sys.exit()
mid = lambda l: sorted(l)[len(l) // 2]
lost, files, fields, bare = 0, [], [], 0
for path in sorted(glob.glob(BENCH + 'accounts/episodes/*.yaml')):
    d = yaml.load(open(path), Loader=yaml.BaseLoader); said = pulled = names = 0
    for k, v in d.items():
        if k in ('episode', 'when', 'from', 'commits', 'workers', 'docs', 'phases', 'kind') or not isinstance(v, str): continue
        ps = pointers(str(d['from'].get(k, ''))); said += len(v); names += len(ps); bare += not ps
        got = sum(len(words(p)) for p in ps); pulled += got; lost += sum(p not in at for p in ps); fields.append((sentences(v), len(ps), len(v), got))
    files.append((said, pulled, names))
print('EPISODES: %d files, %d fields of text, %d of them without a pointer, %d pointers to points, %d that lead nowhere' % (len(files), len(fields), bare, sum(f[2] for f in files), lost))
print('  an episode in the middle: %d characters of text, %d pointers, %d characters of words behind them' % (mid([f[0] for f in files]), mid([f[2] for f in files]), mid([f[1] for f in files])))
print('  a field in the middle: %d sentences on %d pointers; the longest: %d sentences on %d' % (mid([f[0] for f in fields]), mid([f[1] for f in fields]), *max(fields)[:2]))
print('  all episodes with the words behind them: %.1fM characters' % (sum(f[0] + f[1] for f in files) / 1e6))
for path in sorted(glob.glob(BENCH + 'arcs/*/arc.yaml')):
    d = yaml.load(open(path), Loader=yaml.BaseLoader); said = pulled = eps = names = 0
    for part in [d['began']] + list(d['steps'].values()) + list(d['known'].values()):
        said += sum(len(v) for k, v in part.items() if k not in ('episodes', 'from', 'commits', 'docs', 'steps')); ps = pointers(part.get('from', '')); names += len(ps); pulled += sum(len(words(p)) for p in ps)
        eps += len([e for e in re.split(r'[,\s]+', part.get('episodes', '')) if e])
    print('ARC %s: %d characters of text, %d pointers to points with %d characters behind them, %d mentions of an episode' % (path.split('/')[-2], said, names, pulled, eps))
