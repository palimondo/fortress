#!/usr/bin/env python3
"""Which rows the study judges, and the arguments of ledger-origins.js.

draw.py --draw                          writes ../evidence/drawn.json, once, from the ledger as it stands: every open row, and a random sample of
                                        the closed ones. A row is one that holds a gap: no limit of the design, and nothing that is so on purpose.
                                        The closed ones are the fixed rows from R-310 on, found after we began to change the language.
draw.py OLD WORK --second               the pilot's second round: 40 rows that nobody has judged, 30 open and 10 closed, at random, each judged by Sonnet and by
                                        Opus. With them go the commits that Opus left out in the first round, and the first round's table
draw.py OLD WORK --whole sonnet|opus    all the others, by the model that the pilot bore out, less the rows that have an answer in judged/ already
The last two write WORK/args.json, and print it. OLD is the built original code, WORK a scratch folder.
"""
import json, os, random, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.dont_write_bytecode = True
import packet, rounds, run_on_old
FILE = here + '/../evidence/drawn.json'; CLOSED = 200
OPEN = {'NEGATIVE-VERIFIED', 'NEGATIVE-BOUNDED', 'CONTESTED'}
def drawn(): return json.load(open(FILE))
if __name__ == '__main__':
    a = sys.argv[1:]; E, O = packet.every('rows-evidence.jsonl.gz'), packet.every('old-run.jsonl.gz')
    if a == ['--draw']:
        d = {n: c for n, c in run_on_old.rows().items() if c[3].split('(')[0].strip() not in ('design limit', 'deliberate', '—')}
        rows = sorted(n for n, c in d.items() if c[2] in OPEN); closed = sorted(n for n, c in d.items() if c[2] == 'FIXED' and n >= 310)
        lack = [n for n in rows + closed if n not in E or n not in O]
        if lack: sys.exit(f'no evidence gathered for {lack}: evidence.py --rows, run_on_old.py, touched.py')
        r = random.Random(20261229); sample = sorted(r.sample(closed, CLOSED))
        pilot = sorted(r.sample(rows, 30) + r.sample(sample, 10)); rest = lambda xs, k: r.sample([n for n in xs if n not in pilot], k)
        json.dump({'ledger_at': subprocess.run(['git', '-C', run_on_old.ROOT, 'rev-parse', '--short=10', 'HEAD'], capture_output=True, text=True).stdout.strip(),
            'open': rows, 'closed': closed, 'closed_sample': sample, 'pilot': pilot, 'second': sorted(rest(rows, 30) + rest(sample, 10))}, open(FILE, 'w'))
        sys.exit(f'{len(rows)} open rows, all judged; {len(closed)} closed ones, of which {CLOSED} are')
    second = '--second' in a; model = a[a.index('--whole') + 1] if '--whole' in a and len(a) > a.index('--whole') + 1 else None
    if len(a) < 3 or second == bool(model) or model not in (None, 'sonnet', 'opus'): sys.exit(__doc__)
    d = drawn(); J = here + '/../judged/'; os.makedirs(J, exist_ok=True)
    done = {n for k in ('pilot-opus', 'second-opus', 'whole-sonnet', 'whole-opus') for n in rounds.rows(k)}
    rows = [n for n in (d['second'] if second else d['open'] + d['closed_sample']) if n not in done]
    random.Random(1).shuffle(rows)
    of = lambda n, commits: {'n': n, 'sort': packet.sort(E[n], O[n])[0], 'beside': [c[:10] for c in commits]}
    owed = [of(n, c) for n, r in rounds.rows('pilot-opus').items() for c in [rounds.lacking(n, r)] if c]
    out = {'dir': os.path.dirname(here), 'old': os.path.abspath(a[0]), 'work': os.path.abspath(a[1]), 'round': 'second' if second else 'whole', 'models': ['sonnet', 'opus'] if second else [model],
           'rows': [of(n, rounds.LISTED.get(n, [])) for n in rows], **({'owed': owed, 'first_round': rounds.table('pilot')} if second else {'batches': [b.split() for b in ('11 12 13 14 15 16 17 18 19 20 21 21b 22 22c 23 24 25 26 27 28 29 29b 30 31 31b 32 33 33b 34 34b 35 35b 36 36b 37 37b 38 38b 38c 39 39b 39c 39d 40 40b 41 42 42b', '42c 42d 43 44', '44b 45 46')]})}
    os.makedirs(a[1], exist_ok=True); s = json.dumps(out, ensure_ascii=False); open(a[1] + '/args.json', 'w').write(s); print(s)
