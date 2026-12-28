#!/usr/bin/env python3
"""Makes the arguments of ledger-origins.js: draw.py OLD WORK --trial | --rest [--size 300]   writes WORK/args.json, and prints it

The sample is drawn at random (a fixed seed) from the whole population of run_on_old.py, whatever the script saw, less the 24 rows of
evidence/pilot.md, which the judges get as examples. The suspects are all rows that it sorts as `works`.
--trial   30 rows of the sample and 10 suspects, so that rows which can be ours are among them. Every row is judged twice.
--rest    the sample of --size and all suspects, less those that have a verdict in judged/. If the trial's brief had to be mended, move the
          trial's files out of judged/ first, into a folder of their own, and all of them are judged anew.
"""
import json, os, random, re, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.dont_write_bytecode = True
import packet
def draw(size=300):
    E, O = packet.load('rows-evidence.jsonl.gz'), packet.load('old-run.jsonl.gz')
    known = {int(n) for l in open(here + '/../evidence/pilot.md') if l.startswith('- **') for n in re.findall(r'R-(\d+)', l)}
    pop = sorted(set(O) - known); order = list(pop); random.Random(20261228).shuffle(order)
    sus = [n for n in pop if O[n]['sort'] == 'works']; some = list(sus); random.Random(20261228).shuffle(some)
    return pop, order[:size], sus, some[:10], lambda n: packet.sort(E[n], O[n])[0]
if __name__ == '__main__':
    a = sys.argv[1:]; size = int(a[a.index('--size') + 1]) if '--size' in a else 300; trial = '--trial' in a
    if not trial and '--rest' not in a: sys.exit(__doc__)
    pop, sample, sus, ten, sort = draw(size); J = here + '/../judged/'
    os.makedirs(J, exist_ok=True)
    done = set() if trial else {json.loads(l)['n'] for f in (os.listdir(J) if os.path.isdir(J) else []) if f.startswith(('first-', 'trial-first-')) for l in open(J + f) if l.strip()}
    first = [n for n in sample if n not in ten][:30] + ten if trial else sample + [n for n in sus if n not in sample]
    random.Random(1).shuffle(first)     # so that no judge gets the suspects alone
    out = {'dir': os.path.dirname(here), 'old': os.path.abspath(a[0]), 'work': os.path.abspath(a[1]), 'trial': trial,
           'rows': [{'n': n, 'sort': sort(n), 'drawn': n in sample} for n in first if n not in done],
           'batches': [] if trial else [b.split() for b in ('11 12 13 14 15 16 17 18 19 20 21 21b 22 22c 23 24 25 26 27 28 29 29b 30 31 31b 32 33 33b 34 34b 35 35b 36 36b 37 37b 38 38b 38c 39 39b 39c 39d 40 40b 41 42 42b', '42c 42d 43 44', '44b 45 46')]}
    os.makedirs(a[1], exist_ok=True); s = json.dumps(out, ensure_ascii=False); open(a[1] + '/args.json', 'w').write(s); print(s)
