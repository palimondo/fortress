#!/usr/bin/env python3
# Which episodes hang together on a topic, by the annotations alone, without a model: each episode names the points of the talk on which it rests, each point has a
# topic, and so each episode has topics. A trial of 2 January 2027 for the design of the arcs (../DESIGN.md), and no tool yet. counts.py beside it has the counts that the design rests on.
#   python3 topics-join-episodes.py WORDS        the episodes, in order of time, with how many of their points are on a topic that fits WORDS (a pattern)
#   python3 topics-join-episodes.py WORDS NAME   the same, held against the episodes that the blind reader put under the subject that begins with NAME (subjects/answer.md)
import collections, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); EPISODES = HERE + '/../../accounts/episodes/*.yaml'
MARKS = '/home/user/fortress-transcripts-blinded/workbench/annotations/*.jsonl'
said = {}
for path in glob.glob(MARKS):
    for line in open(path):
        d = json.loads(line)
        if 'points' in d: said[d['id'][:13]] = {str(p['n']): p.get('topic') or d.get('topic') for p in d['points']}
def topics(text):
    found = collections.Counter()
    for m in re.finditer(r'\b([0-9a-f]{8}-[0-9a-f]{4})(?:\.(\d+(?:,\d+)*))?', text):
        points = said.get(m[1], {}); found.update(t for n, t in points.items() if t and (not m[2] or n in m[2].split(',')))
    return found
episodes = {os.path.basename(p)[:-5]: topics(open(p).read()) for p in sorted(glob.glob(EPISODES))}
words = re.compile(sys.argv[1], re.I)
hits = {e: n for e, c in episodes.items() if (n := sum(v for t, v in c.items() if words.search(t))) > 1}
print('%d of %d episodes have a topic, %d topics in all; %d episodes have two points or more on "%s"' % (sum(map(bool, episodes.values())), len(episodes), len({t for c in episodes.values() for t in c}), len(hits), sys.argv[1]))
named = set()
if len(sys.argv) > 2:
    part = [s for s in re.split(r'(?m)^## ', open(HERE + '/subjects/answer.md').read()) if s.startswith(sys.argv[2])][0]
    named = set(re.findall(r'(?m)^- `(\d\d-\d\d-[a-z0-9-]+)`', part))
    print('the blind reader named %d: %d are among them, missing: %s' % (len(named), len(named & set(hits)), ', '.join(sorted(named - set(hits))) or 'none'))
for e, n in hits.items(): print('%s %3d  %s  %s' % ('*' if e in named else ' ', n, e, '; '.join(t for t, _ in episodes[e].most_common(40) if words.search(t))[:150]))
