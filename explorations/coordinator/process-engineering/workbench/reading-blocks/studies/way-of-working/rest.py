#!/usr/bin/env python3
"""rest.py: takes into a finished study of the way of working what two readers had written before a safety classifier stopped them. By script
alone: nothing is asked, and what was withheld stays missing.

  rest.py OUT SHARE=SESSION[:MATTER,...]...      the matters named were cut off within, and count as read in part
  It adds to OUT/moves.jsonl and OUT/matters.jsonl, with "situation": null, since nobody has sorted these moves, writes the lens anew, and prints
  what the counts are with them and without. The first files stay as moves-33.jsonl, matters-33.jsonl and lens-33.jsonl.
"""
import collections
import glob
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, HERE + '/..']
import cuts as C                 # noqa: E402
import forward                   # noqa: E402
import run                       # noqa: E402
import steps                     # noqa: E402


def before_the_stop(session):
    """The whole lines of the answer that was stopped; its last line, cut off, falls away."""
    for f in glob.glob('/root/.claude/projects/*/%s.jsonl' % session):
        for d in map(json.loads, open(f)):
            if d.get('type') == 'assistant' and d['message'].get('stop_reason') == 'refusal':
                text = ''.join(x.get('text', '') for x in d['message']['content'] if x.get('type') == 'text')
                if text.count('\n{') > 5:
                    return text[:text.rindex('\n')]
    sys.exit('no answer that was stopped in ' + session)


def main(out, *what):
    o = dict(shares='', lanes='1', limit='', effort='', until='', without=False, to=None, **{'from': None})
    R = run.Run('way', out, o)
    texts, index = R.cut('cut', 'way-of-working/way.py')
    for name in ('moves', 'matters', 'lens'):
        if not os.path.exists('%s/%s-33.jsonl' % (R.out, name)):
            shutil.copy('%s/%s.jsonl' % (R.out, name), '%s/%s-33.jsonl' % (R.out, name))
    load = lambda name: [json.loads(x) for x in open('%s/%s-33.jsonl' % (R.out, name))]
    moves, matters, lens = load('moves'), load('matters'), load('lens')
    commits, ts, more, whole, asked, missing = sorted(t for _, t, _ in C.Q.commits()), {i: R.order[0][n].ts for i, n in R.order[1].items()}, [], [], 0, []
    for x in what:
        k, _, rest = x.partition('=')
        session, _, part = rest.partition(':')
        k, part = int(k), {int(n) for n in part.split(',') if n}
        text = before_the_stop(session)
        good, _ = steps.reader(R, k, texts[k], index[k]['matters'])(text)
        n = text.count('\n{') + 1
        M, V = [v for v in good if 'stake' in v], [v for v in good if 'stake' not in v]
        print('share %d: %d whole lines, %d pass the check: %d matters, %d moves' % (k, n, len(good), len(M), len(V)))
        whole += [dict(v, share=k, **({'part': True} if v['matter'] in part else {})) for v in M]
        kind = {v['matter']: v['kind'] for v in M}
        more += [dict(v, share=k, ts=ts[v['id']], kind=kind[v['matter']]) for v in V]
        for m in index[k]['matters']:
            named = {v['id'] for v in V if v['matter'] == m['n']}
            if m['n'] not in kind:
                missing += m['messages']
                print('  matter %d is missing whole: %d messages, %s to %s' % (m['n'], len(m['messages']), C.stamp(m['start']), C.stamp(m['end'])))
            elif m['n'] in part:
                last = max(ts[i] for i in named)
                gone = [i for i in m['messages'] if ts[i] > last]
                missing += gone
                asked += len(m['messages']) - len(gone)
                print('  matter %d was read up to %s: %d of its %d messages, the rest to %s is missing' % (m['n'], C.stamp(last), len(m['messages']) - len(gone), len(m['messages']), C.stamp(m['end'])))
            else:
                asked += len(m['messages'])
    L, at = R.order
    for n, v in enumerate(more, len(moves) + 1):
        v.update(forward.moment(R.T, v['id'], commits))
        reply = next((t for t in L[at[v['id']] + 1:at[v['id']] + 12] if t.who == 'coordinator'), None)
        v.update(no=n, situation=None, second=None, later=bool(v.get('shown') and v['shown'] in ts and reply and ts[v['shown']] > reply.ts),
                 reply=sorted({q['act'] for p in R.T.M.by[v['id']] for link, q in R.T.M.came[p['id']] if link == 'to' and R.T.M.who(q['id']) == 'coordinator'}))
    put = lambda name, some: R.write(name, ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in some))
    put('moves.jsonl', moves + more)
    put('matters.jsonl', sorted(matters + whole, key=lambda m: m['matter']))
    R.lens(lens + [dict(id=v['id'], words=v['words'] if v['words'] in R.T.M.text[v['id']].text else None, about=[x for x in (v.get('at'), v.get('shown')) if x], matter=v['matter'], kind=v['kind'], situation='not sorted', before=v['before'], saw=v['saw'], said=v['said'], asks=v['asks'],
                        found=v.get('found'), self=v['self'], next=v['next'], stood=v.get('stood'), **{x: v.get(x) for x in ('minutes', 'calls', 'launches', 'commits', 'full')}, **{'yield': v['yield']}) for v in more])
    R.write('lens-to-read-first.jsonl', ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in forward.private([json.loads(x) for x in open(R.out + '/lens.jsonl')])))
    print('messages of the curator\'s read more: %d; still missing: %d' % (asked, len(set(missing))))
    c = collections.Counter
    for name, some, mats in (('without them', moves, matters), ('the new ones', more, whole), ('with them', moves + more, matters + whole)):
        print('\n%s: %d matters (%s), of which %d turned; %d moves in %d messages' % (name, len(mats), dict(c(m['kind'] for m in mats)), sum(bool(m.get('turn')) for m in mats), len(some), len({v['id'] for v in some})))
        print('  ', steps.HEAD[1:], steps.rates(some)[1:])
        print('   next', dict(c(v['next'] for v in some)), 'their own words say it in', sum(v['said'] for v in some))
        print('   by month', dict(sorted(c(v['ts'][:7] for v in some).items())), 'taken back in the reply, by yield', {y: round(100 * sum('retract' in v['reply'] for v in some if v['yield'] == y) / max(1, sum(v['yield'] == y for v in some))) for y in (3, 2, 1, 0)})


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 2 else sys.exit(__doc__)
