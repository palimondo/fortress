#!/usr/bin/env python3
"""Makes the arguments of ledger-origins.js: draw.py OLD WORK [--size 300] [--pilot] > args.json

The sample is drawn at random (a fixed seed) from the whole population of run_on_old.py, whatever the script saw. The suspects are
all rows that it sorts as `works`. Reads the two files that packet.py reads. With --pilot, 40 drawn rows and no suspects, for the first run.
"""
import json, os, random, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.dont_write_bytecode = True
a = sys.argv[1:]; size = int(a[a.index('--size') + 1]) if '--size' in a else 300
pilot = '--pilot' in a
import packet
E, O = packet.load('rows-evidence.jsonl.gz'), packet.load('old-run.jsonl.gz')
pop = sorted(O)
line = lambda n: {'n': n, 'sort': packet.sort(E[n], O[n])[0]}
order = sorted(pop); random.Random(20261228).shuffle(order)
sample = [line(n) for n in order[:40 if pilot else size]]
suspects = [] if pilot else [line(n) for n in pop if O[n]['sort'] == 'works']
RUNS = '11 12 13 14 15 16 | 17 18 19 20 21 21b | 22 22c 23 24 25 26 | 27 28 29 29b 30 31 | 31b 32 33 33b 34 34b | 35 35b 36 36b 37 37b | 38 38b 38c 39 39b | 39c 39d 40 40b 41 | 42 42b 42c 42d | 43 44 44b 45 46'
print(json.dumps({'dir': os.path.dirname(here), 'old': os.path.abspath(a[0]), 'work': os.path.abspath(a[1]), 'sample': sample, 'suspects': suspects,
                  'runs': [r.split() for r in RUNS.split('|')], 'flow': open(here + '/../evidence/flow.txt').read(), **({'pilot': True} if pilot else {})}, ensure_ascii=False))
