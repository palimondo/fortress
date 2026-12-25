#!/usr/bin/env python3
"""putoff.py: what the curator raised and what was put off, with what became of it, cut for the study of the agreements.

  putoff.py --out DIR [--answers PAIRS.jsonl] [--lines 130] [--points 50]          DIR/putoff-NN.md and putoff.json

A thing that was put off and forgotten leaves no complaint, so no departure leads to it. It is drawn from two places: the lines that stood on the
held list (record.py), and points of the talk that put something off and to which nothing later goes back. With each stands what a script finds of
its fate: what the record held at the time and later, how its line went off the list, the later talk and the commits nearest to it in words.
"""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuts as C                 # noqa: E402
import record                    # noqa: E402

stamp, bare, cut = C.stamp, C.bare, C.cut

HEAD = '''# What was put off, and what became of it (share %(n)d of %(of)d)

**Who is who.** The curator directs the revival of the programming language Fortress. The coordinator is an AI session that talks with them, briefs workers (other AI sessions) and lands their work. When its context is full, it is cut and goes on from a summary and its files. The curator often dictates, so a word may be misheard.

**The record** is what the coordinator writes down so as to find it again: the held list (points that the curator raised while reading, to be taken up later), the plan, the decisions, the review queue (questions that wait for the curator), the boot note and its own skill.

**How this was made.** A script drew these cases, from the held list's history and from the talk, and put beside each what is nearest to it in words. So something that stands under "later" may have nothing to do with the case, and what became of it may be missing. Words in quotation marks are the talk's or the record's own; the rest of the talk stands in a marking model's words. [...] is a cut. "Model A" and so on stand for names of models.
'''


def later(T, i, ts, about, most=8):
    """The messages after a moment that share the most rare words with a matter, in order of time."""
    found = {}
    for p in T.points:
        if T.ts(p) > ts and bare(p['id']) != i:
            s = T.over(T.bag(p['id']), about)
            if s >= 13:
                x = found.setdefault(bare(p['id']), [0, []])
                x[0] = max(x[0], s * (1.25 if T.his(p) else 1))
                x[1].append((s, p))
    best = sorted(found.items(), key=lambda x: -x[1][0])
    his = [x for x in best if T.M.text[x[0]].who == 'curator'][:3]          # whether the curator heard of it again, or asked, is the question
    best = his + [x for x in best if x not in his][:most - len(his)]
    return [(T.M.text[m].ts, '  - %s %s %s: %s' % (stamp(T.M.text[m].ts), m, T.M.text[m].who, ' '.join(cut(T.clean(T.M.gloss(p) or T.M.words(p)), 220) for _, p in sorted(L, key=lambda x: -x[0])[:2]))) for m, (_, L) in sorted(best, key=lambda x: T.M.text[x[0]].ts)]


def main(*argv):
    o = C.options(list(argv), out='', answers='', lines='130', points='50', share='200000', to=None, **{'from': None})
    if not o['out']:
        sys.exit(__doc__)
    T = C.Talk(o['from'], o['to'])
    M, R, taken = T.M, record.Record(T), set()
    if o['answers']:
        with open(o['answers']) as f:
            taken = {i for r in map(json.loads, f) for i in r['breaks']}
    held = record.tied(T, record.life(R), R.words)
    os.makedirs(o['out'], exist_ok=True)
    with open(o['out'] + '/held-lines.json', 'w') as f:
        json.dump(held, f, indent=1, ensure_ascii=False)
    lasted = lambda e: T.since(e['came'], e['went'] or T.z) / 86400
    pick = lambda L, n: [L[int((k + .5) * len(L) / n)] for k in range(n)] if len(L) > n else list(L)
    real = [e for e in held if e['id'] and T.inside(M.text[e['id']].ts) and len(R.words(e['first'])) > 3]
    there, gone = [e for e in real if not e['went'] and lasted(e) >= 5], [e for e in real if e['went'] and lasted(e) >= 1]
    n = int(o['lines'])
    drawn = pick(there, min(len(there), n // 3)) + pick(gone, n - min(len(there), n // 3))
    on_list = {e['id'] for e in held if e['id']}
    # points that put something off, with nothing that goes back to them, by the marks or by the ties over many weeks
    back = {j for L in T.across.values() for j, _ in L}
    quiet = [p for p in T.points if 'deferred' in p['more'] and not any(True for _ in M.came[p['id']]) and p['id'] not in back and bare(p['id']) not in taken | on_list and T.since(T.ts(p), T.z) > 7 * 86400 and len(T.bag(p['id'])) > 3]
    COMMITS = [(h, t, x, frozenset(w for w, _, _ in C.B.words_of(x[:500]))) for h, t, x in C.Q.commits()]
    blocks = []

    def case(kind, i, ts, name, about, first, end, until):
        ev = [first]
        if M.text[i].who == 'curator':
            ev.append('**THE CURATOR** %s %s: %s' % (stamp(M.text[i].ts), i, T.message(i, sorted(M.by[i], key=lambda p: -T.over(T.bag(p['id']), about))[:3], 1600)))
        ev.append('**The record a day later**, what stands nearest:\n' + R.shown(C.W.lenses.iso(C.W.seconds(ts) + 86400), about))
        if end:
            ev.append(end)
        ev.append('**The record on the last day**, 25 December, what stands nearest:\n' + R.shown(T.z, about))
        talk = later(T, i, C.W.lenses.iso(C.W.seconds(ts) + 3600), about)
        ev.append('**Later in the talk**, nearest in words:\n' + ('\n'.join(x for _, x in talk) or '  - nothing near it'))
        near = sorted(((T.over(w & about, about), t, h, x) for h, t, x, w in COMMITS if t > ts), reverse=True)[:4]
        ev.append('**Commits after it**, nearest in words:\n' + ('\n'.join('  - commit %s, %s: %s' % (h, stamp(t), cut(' '.join(x.split('Co-Authored-By')[0].split()), 260)) for v, t, h, x in sorted(near, key=lambda x: x[1]) if v >= 12) or '  - nothing near it'))
        blocks.append((ts, '\n\n'.join(ev), dict(kind=kind, id=i, came=ts, went=until)))
    for e in drawn:
        about = R.words(e['first']) | R.words(e['last'])
        long = lambda x, n: T.clean(cut(' '.join(x.lstrip('- ').split()), n))
        first = '**ON THE HELD LIST** from %s: "%s"%s' % (stamp(e['came']), long(e['first'], 1000), '\n\nHow it read last, after %d changes: "%s"' % (e['changes'], long(e['last'], 800)) if e['changes'] and R.words(e['last']) != R.words(e['first']) else '')
        end = '**OFF THE LIST** on %s, after %s, by commit %s: "%s"' % (stamp(e['went']), C.ago(T.since(e['came'], e['went'])), e['gone'], cut(e['subject'], 300)) if e['went'] else '**STILL ON THE LIST** on 25 December, after %s' % C.ago(T.since(e['came'], T.z))
        case('held list', e['id'], e['came'], '', about, first, end, e['went'])
    for p in pick(quiet, int(o['points'])):
        i = bare(p['id'])
        about = T.bag(p['id']) | (R.words(T.M.words(p)))
        case('talk', i, T.ts(p), '', about, '**PUT OFF IN THE TALK** %s %s %s: %s' % (stamp(T.ts(p)), i, M.text[i].who, T.words([p], 900)), '', None)
    blocks.sort(key=lambda b: b[0])
    parts = C.shares([(ts, '## %d. ' % k + ('From the held list' if d['kind'] == 'held list' else 'From the talk') + '\n\n' + x, d) for k, (ts, x, d) in enumerate(blocks, 1)], int(o['share']) - 4000)
    texts = [HEAD % dict(n=k, of=len(parts)) + '\n' + C.together(some) + '\n' for k, some in enumerate(parts, 1)]
    number = {id(b[2]): k for k, b in enumerate(blocks, 1)}
    C.lay(o['out'], 'putoff', texts, dict(lines=len(held), with_message=len(real), still_there=len(there), gone=len(gone), quiet=len(quiet), drawn=len(blocks), shares=[dict(share=k, of=[some[0][0], some[-1][0]], cases=[dict(b[2], n=number[id(b[2])]) for b in some]) for k, some in enumerate(parts, 1)]))


if __name__ == '__main__':
    main(*sys.argv[1:])
