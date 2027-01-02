#!/usr/bin/env python3
# When does an episode end, and when does new talk still belong to it? Counted on 2 January 2027 for ../DESIGN.md, section 5, by script alone, at the curator's question
# of 14:41 UTC (ac726435-8f74): "when do you stop joining new incoming things to last episode about the topic? And that should again be figured out from the data."
# It reads the points of the talk on which each episode rests, within the episode's days, and the blind reader's chains of episodes on one subject (subjects/answer.md).
#   python3 episode-ends.py          takes two seconds
# What it can't say: the cut itself was a judgement. The coordinator had put the phases together into 33 stretches, and one worker for each stretch decided what is one
# talk (../../accounts/rewrite/join.md, its reasons in ../../accounts/rewrite/cuts/). So it measures our practice, and an episode could not reach beyond its stretch.
import bisect, collections, datetime, glob, json, os, re, yaml
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = HERE + '/../../'; W = '/home/user/fortress-transcripts-blinded/workbench/'
CHAINS_END = ('Subjects that touch', 'Came up once', 'What the short form did not let you judge'); H = 3600
utc = lambda s: datetime.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()
when, his = {}, set()
for path in glob.glob(W + 'conversation/*.jsonl'):
    for d in map(json.loads, open(path)):
        if not d.get('timestamp'): continue
        c = d.get('message', {}).get('content'); t = when[d.get('uuid', '')[:13]] = utc(d['timestamp'])
        said = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c or [] if b.get('type') == 'text')
        if d['type'] == 'user' and said.strip() and not said.startswith('<command'): his.add(t)
his = sorted(his); between = lambda a, b: bisect.bisect_left(his, b) - bisect.bisect_right(his, a)
ties, chain = collections.defaultdict(set), {}
for path in glob.glob(W + 'annotations/*.jsonl') + glob.glob(W + 'across/*.jsonl'):
    for d in map(json.loads, open(path)):
        for p in d.get('points', []):
            k = (d['id'][:13], str(p['n']))
            if '/annotations/' in path: chain[k] = p['episode'] if 'episode' in p else d.get('episode')
            for x in sum((p.get(f) or [] for f in ('to', 'restates', 'replaces')), []):
                i, wrong = (x['id'], x.get('judged') == 'wrong') if isinstance(x, dict) else (x, False)
                if not wrong and re.match(r'[0-9a-f]{8}-', i): ties[k].add(i[:13])
points, days = {}, {}
for path in sorted(glob.glob(BENCH + 'accounts/episodes/*.yaml')):
    d = yaml.load(open(path), Loader=yaml.BaseLoader); e = os.path.basename(path)[:-5]; w = re.findall(r'\d{4}-\d\d-\d\d', d['when'])
    first, last = utc(w[0] + 'T00:00:00Z'), utc(w[-1] + 'T00:00:00Z') + 28 * H          # a day of the curator's goes on into the night
    got = {(m[1], n) for m in re.finditer(r'\b([0-9a-f]{8}-[0-9a-f]{4})\.(\d+(?:,\d+)*)', str(d['from'])) for n in m[2].split(',') if first <= when.get(m[1], 0) <= last}
    points[e], days[e] = sorted(got, key=lambda k: when[k[0]]), d['when']
times = {e: sorted({when[i] for i, _ in ps}) for e, ps in points.items()}
pauses = [(b - a, between(a, b), e, a, b) for e, t in times.items() for a, b in zip(t, t[1:])]
pairs = []
for part in re.split(r'(?m)^## ', open(HERE + '/subjects/answer.md').read())[1:]:
    if part.split('\n')[0] in CHAINS_END: continue
    es = sorted((e for e in re.findall(r'(?m)^- `(\d\d-\d\d-[a-z0-9-]+)`', part) if e in times), key=lambda e: times[e][0]); pairs += zip(es, es[1:])
apart = [(times[b][0] - times[a][-1], a, b) for a, b in pairs]
def tied(new, old):
    messages, chains = {i for i, _ in old}, {chain.get(k) for k in old} - {None}
    return any(ties[k] & messages or chain.get(k) in chains for k in new)
def opening(ps): return [k for k in ps if when[k[0]] - when[ps[0][0]] < 12 * H]
share = lambda n, of: '%d of %d, %.0f %%' % (n, of, 100 * n / of)
span = sorted((t[-1] - t[0]) / H for t in times.values())
print('1. HOW LONG: %d episodes; from the first point to the last, half are over within %.0f hours, nine in ten within %.0f' % (len(span), span[len(span) // 2], span[len(span) * 9 // 10]))
print('2. AFTER A SILENCE, HOW OFTEN DID THE MATTER COME BACK IN THE SAME EPISODE?')
for h in (6, 12, 24, 48, 72, 168):
    n = sum(p[0] > h * H for p in pauses); print('   silent for more than %3d hours: %s' % (h, share(n, n + len(times))))
for m in (20, 50, 100): n = sum(p[1] > m for p in pauses); print('   after more than %3d messages of his on other things: %s' % (m, share(n, n + len(times))))
print('3. IF THE CLOCK DECIDED')
for h in (24, 72, 168):
    print('   an episode closed after %3d hours: %s would have been cut in two; of the new episodes on the same subject, %s began within that time or beside the one before'
          % (h, share(len({p[2] for p in pauses if p[0] > h * H}), len(times)), share(sum(g <= h * H for g, _, _ in apart), len(apart))))
print('   side by side with the one before on the same subject: %s' % share(sum(g < 0 for g, _, _ in apart), len(apart)))
print('4. DOES A LINK IN THE ANNOTATIONS TELL? (an answer, a repeat, a replacement or the same chain, in the first twelve hours of the new talk)')
n = [0, 0]
for p in pauses:
    if p[0] <= 24 * H: continue
    ps = points[p[2]]; new = opening([k for k in ps if when[k[0]] >= p[4]]); n[0] += 1; n[1] += tied(new, [k for k in ps if when[k[0]] <= p[3]])
print('   came back in the same episode after more than a day: linked in %s' % share(n[1], n[0]))
near = [(a, b) for g, a, b in apart if 0 <= g <= 168 * H]
print('   a new episode on the same subject within a week: linked in %s' % share(sum(tied(opening(points[b]), points[a]) for a, b in near), len(near)))
print('5. THE LONGEST SILENCES INSIDE AN EPISODE')
for s, m, e, a, b in sorted(pauses, reverse=True)[:11]: print('   %4.1f days  %s  (%s)' % (s / H / 24, e, days[e]))
cuts = [g for f in glob.glob(BENCH + 'accounts/rewrite/cuts/*.json') for g in json.load(open(f))['groups'] if g.get('why')]
print('6. THE REASONS GIVEN FOR THE CUT: %d files or pieces kept apart, %d groups joined; %d of the first also say that both would not fit into one account'
      % (sum(len(g['files']) == 1 for g in cuts), sum(len(g['files']) > 1 for g in cuts), sum('not fit' in g['why'] for g in cuts if len(g['files']) == 1)))
# Added at his question of 15:05 UTC (95e15255-be35): "do we have overlapping episodes? I mean, time-wise overlapping on the same topic?"
print('7. SIDE BY SIDE ON ONE SUBJECT, AND WHICH EPISODE DID THE TALK COME BACK TO?')
subjects = []
for part in re.split(r'(?m)^## ', open(HERE + '/subjects/answer.md').read())[1:]:
    if part.split('\n')[0] not in CHAINS_END: subjects.append([e for e in re.findall(r'(?m)^- `(\d\d-\d\d-[a-z0-9-]+)`', part) if e in times])
meet = lambda a, b: times[a][0] < times[b][-1] and times[b][0] < times[a][-1]
beside = {tuple(sorted((a, b))) for es in subjects for a in es for b in es if a != b and meet(a, b)}
print('   %d pairs, in %d of the %d subjects; at most %d at the same time' % (len(beside), sum(any(a != b and meet(a, b) for a in es for b in es) for es in subjects), len(subjects),
      max(sum(times[x][0] <= times[e][0] <= times[x][-1] for x in es) for es in subjects for e in es)))
for h in (6, 24):
    rank = {}                              # by the time of its last point before the silence; of an episode's subjects the one counts in which it stands nearest to the end
    for es in subjects:
        for e in es:
            for a, b in zip(times[e], times[e][1:]):
                if b - a > h * H: rank[e, a] = min(rank.get((e, a), 99), 1 + sum(times[x][0] < b and max(y for y in times[x] if y < b) > a for x in es if x != e))
    n = collections.Counter(rank.values()); print('   came back after more than %2d hours, %d times: to the last one on its subject %s, to one of the last three %s' % (h, len(rank), share(n[1], len(rank)), share(n[1] + n[2] + n[3], len(rank))))
