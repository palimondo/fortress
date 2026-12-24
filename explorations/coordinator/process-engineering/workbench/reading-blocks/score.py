#!/usr/bin/env python3
"""score.py: how well a reading did, held against marks that exist. No model is asked but by "judge".

  score.py ARGS.json            for each reader of the run: the points, the ties, the known mistakes and decisions; then how far
                                each two readers agree
  score.py ARGS.json --judge    first one session of Sonnet for each stretch: which of the hand's points a reader has, by their
                                meaning. It costs about a tenth of a reading; the plain call shows its answers again
  score.py ARGS.json --missed   with each hand point that a reader misses

The marks: the points of the inventory of 23 December, both sides (conversation-inventory-2026-12-23/reader-points.jsonl); the remarks
that were tied by hand to the text that they answer (text-spirals-2026-12-23/evidence/remarks.jsonl), where the coder was fairly sure; the
known mistakes and decisions of the pilots, and today's check of the workbench points, both in the scratch folder and named in
ARGS as "known" and "checked". "compare" in ARGS names further readings, by their tags, that stand beside these.
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../../../../.claude/skills/coordinator/scripts/annotate')
import blocks as B                                          # noqa: E402
import reader as R

PE = B.ROOT + '/explorations/coordinator/process-engineering/'


def jsonl(path):
    with open(path) as f:
        return [json.loads(x) for x in f if x.strip()]


class Key:
    """The marks that stand on the messages of a stretch."""

    def __init__(self, a, share):
        self.share, self.order = share, {}
        for r in share.rows:
            self.order.setdefault(B.bare(r['id']), r)
        ids = set(self.order)
        times = collections.defaultdict(list)           # a message by the second at which it was sent or read
        for r in share.rows:
            if r['kind'] in ('curator', 'coordinator'):
                for ts in {r['ts'][:19], (r.get('read') or r['ts'])[:19]}:
                    times[ts].append(r)
        at = lambda ts, who: next((B.bare(r['id']) for d in (0, 1, -1, 2) for r in times.get(B.W.lenses.iso(B.W.seconds(ts + 'Z') + d)[:19], ()) if r['kind'] == who), None)
        self.ties = []
        for x in jsonl(PE + 'text-spirals-2026-12-23/evidence/remarks.jsonl'):
            m = at(x['day'] + 'T' + x['time'], 'curator')
            t = x.get('to_time') and at(x['day'][:5] + x['to_time'][:14], 'coordinator')
            if m and t and x['sure'] >= 2:
                self.ties.append((m, t, x['back'] or 0, x['how']))
        self.points = []                                # (message, whose, kind, text)
        for x in jsonl(PE + 'conversation-inventory-2026-12-23/reader-points.jsonl'):
            who = x['who'].split()[0]
            hits = [r for r in share.rows if r['kind'] == who and x['t'].replace(' ', 'T') in (r['ts'][5:16], (r.get('read') or r['ts'])[5:16])]
            if hits:
                self.points.append(([B.bare(r['id']) for r in hits], who, x['kind'], x['what']))
        for line in open(a['checked']) if a.get('checked') else ():
            m = re.match(r'\s*\d+\. ([0-9a-f]{8})\S* [\d:-]+ \| (.*?) \|', line) or re.match(r'- \[[^\]]*\] ([0-9a-f]{8})\S* [\d:-]+ \| (.*?) \|', line)
            hits = [i for i in ids if m and i.startswith(m[1])]
            if hits:
                self.points.append((hits, self.order[hits[0]]['kind'], 'checked', m[2]))
        self.known = [k for k in jsonl(a['known']) if k['kind'] in ('mistake', 'decision') and any(m in ids for m in k['messages'])] if a.get('known') else []


def share_of(n, of):
    return '%d of %d%s' % (n, of, ' (%d %%)' % round(100 * n / of) if of else '')


def lens(name, tag, share):
    found = B.stored(name + ('-' + tag if tag else ''), share.part) or []
    ids = {B.bare(r['id']) for r in share.rows}
    return [x for x in found if B.bare(x['id']) in ids]


def marked(tag, share):
    """The points of a reader; a line without a range says that a message holds none, or was not read."""
    return [p for p in lens('points', tag, share) if p.get('at') and B.kinds(p) != ['gone']]


def score(key, tag):
    P = marked(tag, key.share)
    T = lens('ties', tag, key.share)
    by, tied = collections.defaultdict(list), collections.defaultdict(list)
    for p in P:
        by[B.bare(p['id'])].append(p)
    for t in T:
        tied[B.bare(t['id'])].append(t)
    whose = collections.Counter(key.order[B.bare(p['id'])]['kind'] for p in P)
    print('  %d points, %d of the curator\'s and %d of the coordinator\'s; kinds: %s' % (len(P), whose['curator'], whose['coordinator'], ', '.join('%s %d' % x for x in collections.Counter('+'.join(B.kinds(p)) for p in P).most_common())))
    print('  ties: %s; to a point %d, to a record %d, before the stretch %d' % (', '.join('%s %d' % x for x in collections.Counter(t['tie'] for t in T).most_common()),
          sum(bool(t['about']) and '.' in t['about'][0] for t in T), sum(bool(t['about']) and '.' not in t['about'][0] for t in T), sum('seek' in t for t in T)))
    for who in ('curator', 'coordinator'):
        want = collections.Counter(tuple(m) for m, w, _, _ in key.points if w == who)
        if want:
            print('  hand points of the %s, by number in each message: %s' % (who, share_of(sum(min(n, sum(len(by[x]) for x in m)) for m, n in want.items()), sum(want.values()))))
    if key.ties:
        hits = collections.defaultdict(list)
        for m, t, back, how in set(key.ties):
            good = any(B.bare(x) == t for y in tied[m] for x in y['about'])
            for group in ('back 0' if back == 0 else 'back 1' if back == 1 else 'back 2 and more', 'marked quotes' if how == 'quote' else 'own words'):
                hits[group].append(good)
        print('  hand ties found: ' + '; '.join('%s: %s' % (g, share_of(sum(L), len(L))) for g, L in sorted(hits.items())))
        mine = {m for m, _, _, _ in key.ties}
        other = [(m, B.bare(x)) for m in mine for y in tied[m] for x in y['about'] if key.order.get(B.bare(x), {}).get('kind') == 'coordinator' and not any(t == B.bare(x) for n, t, _, _ in key.ties if n == m)]
        print('  ties from the same messages to a text that the hand does not name: %d' % len(set(other)))
    thirds = [r['n'] * 3 // (len(key.share.rows) + 1) for r in key.share.rows]
    for kind in ('mistake', 'decision'):
        L = [k for k in key.known if k['kind'] == kind]
        if L:
            of = lambda k: [p for m in k['messages'] for p in by[B.bare(m)]]
            tie = lambda k: {t['tie'] for m in k['messages'] for t in tied[B.bare(m)]}
            clear = [k for k in L if any(('correction' if kind == 'mistake' else 'decision') in B.kinds(p) for p in of(k))]
            wide = [k for k in L if k in clear or 'rejects' in tie(k) or kind == 'decision' and (tie(k) & {'accepts'} or any('criterion' in B.kinds(p) for p in of(k))) or kind == 'mistake' and 'repeats' in tie(k)]
            late = [k for k in L if thirds[key.order[B.bare(k['messages'][0])]['n'] - 1] == 2] if B.bare(L[0]['messages'][0]) in key.order else []
            print('  known %ss: as a point of the kind %s; with the ties too %s; in the last third %s; neither: %s' % (kind, share_of(len(clear), len(L)), share_of(len(wide), len(L)),
                  share_of(sum(k in wide for k in late), len(late)), ', '.join(k['n'] for k in L if k not in wide) or 'none'))


def agree(share, a, b):
    """How far two readers agree on one stretch."""
    A, C = marked(a, share), marked(b, share)
    TA, TC = ({t['id']: t for t in reversed(lens('ties', t_, share))} for t_ in (a, b))
    over = lambda x, y: B.bare(x['id']) == B.bare(y['id']) and B.over(x['at'], y['at'])
    none = dict(tie='no tie', about=[])
    TA, TC = (collections.defaultdict(lambda: none, t) for t in (TA, TC))
    both = [(x, max(C, key=lambda y: (over(x, y) / max(1, y['at'][1] - y['at'][0], x['at'][1] - x['at'][0])))) for x in A if any(over(x, y) for y in C)]
    word = lambda s: {w[:5] for w, _, _ in B.words_of(s) if len(w) > 3}
    text = '%s and %s: %s of the points of the first stand in the second too, and %s the other way round' % (a, b, share_of(len(both), len(A)), share_of(sum(any(over(x, y) for x in A) for y in C), len(C)))
    if both:
        record = lambda t: B.bare(t['about'][0]) if t['about'] else t['tie']
        text += '; of these %s share a kind, %s the same tie, %s lead to the same record, %s share a word of the subject' % tuple(share_of(n, len(both)) for n in (
            sum(bool(set(B.kinds(x)) & set(B.kinds(y))) for x, y in both), sum(TA[x['id']]['tie'] == TC[y['id']]['tie'] for x, y in both), sum(record(TA[x['id']]) == record(TC[y['id']]) for x, y in both), sum(bool(word(x['subject']) & word(y['subject'])) for x, y in both)))
    n = {}
    for r in share.rows:            # a cut is near another if at most one message of the curator's lies between
        n.setdefault(B.bare(r['id']), sum(x['kind'] == 'curator' for x in share.rows[:r['n']]))
    EA, EC = ([n[e['id']] for e in lens('episodes', t, share)][1:] for t in (a, b))
    if EA and EC:
        text += '; cuts of the episodes: %d and %d, near one of the other %s and %s' % (len(EA), len(EC), share_of(sum(any(abs(x - y) <= 1 for y in EC) for x in EA), len(EA)), share_of(sum(any(abs(x - y) <= 1 for y in EA) for x in EC), len(EC)))
    return text


JUDGE = '''Several readers have taken a conversation apart into points, each on its own. A careful reader had done the same before, by hand. Below stands, for each message or group of messages, what the hand found (H1, H2, ...) and what each reader found (A1, B1, ...; the letter is the reader). For every H name, for each reader, the one point that has the same content, even if in other words or as part of a wider sentence, or none. A point on the same subject that says something else does not count. Two H may lead to the same point.

%s
Answer with one line for each H and nothing around them, in this form: H1: A3 B2 C4. Leave a reader out who has none. A line for every H, also "H7: none".'''


def asked(key, share, tags):
    """What the judge gets of a stretch, and the hand's points in the order of their numbers."""
    group, text, H = collections.OrderedDict(), [], []
    for m, who, kind, what in key.points:
        group.setdefault(tuple(m), []).append((who, kind, what))
    for k in key.known:
        group.setdefault(tuple(B.bare(x) for x in k['messages']), []).append(('known ' + k['kind'], k['n'], k['find']))
    count = {t: {p['id']: n for n, p in enumerate(marked(t, share), 1)} for t in tags}
    for m, L in group.items():
        text.append('-----')
        for x in L:
            H.append((m, *x))
            text.append('H%d: %s' % (len(H), x[2]))
        for n, t in enumerate(tags):
            text += ['%s%d: (%s) %s' % (chr(65 + n), count[t][p['id']], '+'.join(B.kinds(p)), p['says']) for p in marked(t, share) if B.bare(p['id']) in m]
    return '\n'.join(text), H


def judge(a, shares, tags):
    """One session for each stretch; the answers stand in OUT/judged/, with the readers in the order in which they were asked."""
    S = R.Reading(a['out'] + '/judge', 4)
    os.makedirs(a['out'] + '/judged', exist_ok=True)

    def one(share):
        here = [t for t in tags if marked(t, share)]
        text, H = asked(Key(a, share), share, here)
        said, ok = S.call('judge:' + share.name, ('sonnet', 'medium'), JUDGE % text, str(R.uuid.uuid4())) if H else ('', False)
        if ok:
            with open('%s/judged/%s.json' % (a['out'], share.name), 'w') as f:
                json.dump(dict(tags=here, H=H, said=said), f, ensure_ascii=False, indent=1)
    with R.concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(one, shares.values()))


def judged(a, share, missed=False):
    path = '%s/judged/%s.json' % (a['out'], share.name)
    if not os.path.exists(path):
        return
    with open(path) as f:
        d = json.load(f)
    got = collections.defaultdict(dict)
    for m in re.finditer(r'(?m)^\W*H(\d+)\W+(.*)', d['said']):
        got[int(m[1])].update({x[0]: x[0] + x[1] for x in re.findall(r'\b([A-Z])(\d+)', m[2])})
    for n, t in enumerate(d['tags']):
        for who in dict.fromkeys(h[1] for h in d['H']):
            L = [k for k, h in enumerate(d['H'], 1) if h[1] == who]
            hit = [got[k][chr(65 + n)] for k in L if chr(65 + n) in got[k]]
            twice = sum(v for v in collections.Counter(hit).values() if v > 1)
            print('  %-10s %-14s by their meaning %s; %d of these share a point with another; missed: %s' % (t, who, share_of(len(hit), len(L)), twice, ' '.join('H%d' % k for k in L if chr(65 + n) not in got[k]) or 'none'))
    for k, h in enumerate(d['H'], 1) if missed else ():
        lack = [t for n, t in enumerate(d['tags']) if chr(65 + n) not in got[k]]
        if lack:
            print('  H%d %s %s %s: %s | missed by %s' % (k, ' '.join(h[0]), h[1], h[2], h[3][:300], ' '.join(lack)))


def main(file, *what):
    with open(file) as f:
        a = json.load(f)
    shares, tags = {s: R.Share(s) for s in a['stretches']}, [r['tag'] for r in a['readers']] + a.get('compare', [])
    if what == ('--judge',):
        judge(a, shares, tags)
    for s, share in shares.items():
        key = Key(a, share)
        print('\n%s: %d lines, %d messages of the curator\'s; by hand %d points, %d ties, %d known mistakes and decisions' % (share.name, len(share.rows), len(share.his()), len(key.points), len(set(key.ties)), len(key.known)))
        here = [t for t in tags if lens('points', t, share)]
        for t in here:
            print(' ' + t)
            score(key, t)
        judged(a, share, '--missed' in what)
        for n, t in enumerate(here):
            for u in here[n + 1:]:
                print(' ' + agree(share, t, u))


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 and sys.argv[1][:1] != '-' else print(__doc__)
