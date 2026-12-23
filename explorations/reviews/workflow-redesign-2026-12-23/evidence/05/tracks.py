# tracks.py BATCH ... > tracks.tsv: what the gate's own logs in the main tree's tmp/gate-batch-<N>/ hold and git does
# not: the seconds of each track of testFast and each shard of testSystem, and of step 7's two lanes. tmp/ is scratch,
# so run it before a gate's logs are cleared; the lines already in tracks.tsv for other batches are kept.
import csv, glob, os, re, sys
from sources import REPO, HERE, T
old = [l for l in open(HERE + '/tracks.tsv')] if os.path.exists(HERE + '/tracks.tsv') else []
out = ['#batch\tstep\tpart\tcount\tseconds\tnote\n'] + [l for l in old if not l.startswith('#') and l.split('\t')[0] not in sys.argv[1:]]
def put(*x): out.append('\t'.join(str(y) for y in x) + '\n')
for b in sys.argv[1:]:
    d = f'{REPO}/tmp/gate-batch-{b}'
    try: x = open(d + '/testFast.txt', errors='replace').read()
    except OSError: continue
    s = [(int(n), float(t.replace(',', ''))) for n, t in re.findall(r'Tests run: (\d+),.*?Time elapsed: ([\d.,]+) sec', x)]
    known = {}
    for l in open(f'{REPO}/explorations/compile-ladder/climb-batch-{b}/gate/summary.txt'):
        p = l.split('\t')
        if l.startswith('fast-') and not l.startswith('fast-misc'): known[int(p[1])] = p[0].split('/')[0]
    rest = 0.0; m = 0
    for n, t in s:
        if n in known and t > 60: put(b, 'testFast', known[n], n, round(t), 'the track\'s own clock')
        else: rest += t; m += n
    put(b, 'testFast', 'fast-misc', m, round(rest), 'the sum of its suites\' clocks, without the start of a JVM for each')
    x = open(d + '/testSystem.txt', errors='replace').read()
    for i, (n, t) in enumerate(sorted(re.findall(r'Tests run: (\d+),.*?Time elapsed: ([\d.,]+) sec', x), key=lambda v: -float(v[1].replace(',', '')))): put(b, 'testSystem', f'shard {i+1}', n, round(float(t.replace(',', ''))), '')
    for lane in ('prelude', 'one'):
        f = f'{d}/suite-compiled/{lane}/results.tsv'
        if not os.path.exists(f): continue
        r = [l.rstrip('\n').split('\t') for l in open(f)]
        dr = open(f'{d}/suite-compiled/{lane}/driver.txt').read(); st = re.search(r'ladder start (\S+?)\+', dr); en = re.search(r'ladder done (\S+?)\+', dr)
        put(b, 'step 7', lane + ' programs', len(r), round(T(en.group(1)) - T(st.group(1))), f'one at a time; compile {sum(int(v[5] or 0) for v in r)} s, run {sum(int(v[6] or 0) for v in r)} s; from {st.group(1)[11:]}')
        f = f'{d}/suite-compiled/{lane}/library.txt'
        if os.path.exists(f): put(b, 'step 7', lane + ' library build', 14, round(float(re.search(r'^Time: ([\d.,]+)', open(f).read(), re.M).group(1).replace(',', ''))), 'before the first program of this lane')
open(HERE + '/tracks.tsv', 'w').writelines(out)
