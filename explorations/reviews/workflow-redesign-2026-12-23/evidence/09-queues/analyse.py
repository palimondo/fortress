"""analyse.py <set> : the numbers of the runs of measure.sh, and what the whole step would take by them."""
import csv, glob, os, re, sys, statistics as st
Q = '/tmp/claude-0/s/942566632896/scratchpad/queues/'
R = '/home/user/fortress/'
GATE = R + 'tmp/gate-batch-43/suite-compiled/'
def rows(p): return [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8', errors='replace')]
gver = {r[0]: r[3:] for r in rows(R + 'explorations/compile-ladder/climb-batch-43/gate/suite-compiled/verdicts.tsv') if len(r) > 3 and r[1] == 'one'}
gres = {r[1]: r for r in rows(GATE + 'one/results.tsv')}
runs = sorted(glob.glob(Q + sys.argv[1] + '/run*-q*'))
table = {}
for d in runs:
    name = os.path.basename(d); n = int(name.split('-q')[1])
    m = {r[0]: r[1:] for r in rows(d + '/meta.txt')}
    t0, t1 = float(m['t0'][0]), float(m['t1'][0])
    drv = [open(f).read() for f in sorted(glob.glob(d + '/queue*/driver.txt'))]
    first = [float(re.search(r'FIRST-PROGRAM (\S+)', x).group(1)) for x in drv]
    last = [float(re.search(r'LAST-PROGRAM-DONE (\S+)', x).group(1)) for x in drv]
    s = [r for r in csv.DictReader(open(d + '/samples.tsv'), delimiter='\t') if t0 <= float(r['time']) <= t1]
    f = lambda k: [float(r[k]) for r in s]
    b0, s0 = m['jiffies'][0].split() if ' ' in m['jiffies'][0] else m['jiffies'][:2]
    b1, s1 = m['jiffies'][1].split()
    res = rows(d + '/work/one/results.tsv'); table[name] = {r[1]: r for r in res}
    base = [float(r['rss_mib']) for r in csv.DictReader(open(d + '/samples.tsv'), delimiter='\t') if float(r['time']) < t0]
    busy = sum(l - a for a, l in zip(first, last))
    print('\n== %s: %d programs, %.1f s from start to end; setup (sanity) up to %.1f s; programs %.1f s (first to last end)' % (name, len(res), t1 - t0, max(first) - t0, max(last) - min(first)))
    print('   queues end at', ' '.join('%.1f' % (l - t0) for l in last), 's; programs per queue', ' '.join(str(len(rows(q))) for q in sorted(glob.glob(d + '/queue*/results.tsv'))), '; queue-seconds of programs %.1f, over queues %.1f' % (busy, busy / n))
    print('   processor seconds %.0f (%.2f of 4 busy), stolen %.1f s' % ((int(b1) - int(b0)) / 100, (int(b1) - int(b0)) / 100 / (t1 - t0), (int(s1) - int(s0)) / 100))
    print('   memory without cache: before %d MiB, peak %d, median %d; own JVMs peak %d, largest JVM %d MiB; most JVMs at once %d, other JVMs %d; kernel kills %s' % (max(base), max(f('rss_mib')), st.median(f('rss_mib')), max(f('mine_rss_mib')), max(f('max_jvm_mib')), max(f('mine')), max(f('others')), m['oomkills']))
    print('   load (1 min) at start %.2f, median %.2f, peak %.2f; runnable median %d' % (f('load1')[0], st.median(f('load1')), max(f('load1')), st.median(f('runnable'))))
    ct = sorted(((int(r[5]), r[1]) for r in res), reverse=True); rt = sorted(((int(r[6] or 0), r[1]) for r in res), reverse=True)
    print('   compile sum %.1f s, run sum %.1f s; slowest compiles' % (sum(c for c, _ in ct) / 1e3, sum(c for c, _ in rt) / 1e3), ', '.join('%s %.1f' % (b, a / 1e3) for a, b in ct[:4]), '; slowest runs', ', '.join('%s %.1f' % (b, a / 1e3) for a, b in rt[:2]))
    ver = {r[0]: r[3:] for r in rows(d + '/out/verdicts.tsv') if len(r) > 3 and r[0][0] != '#'}
    diff = [(p, ver[p], gver.get(p)) for p in ver if ver[p] != gver.get(p)]
    codes = [(r[1], r[3:5], gres[r[1]][3:5]) for r in res if r[3:5] != gres[r[1]][3:5]]
    print('   verdicts: %d PASS, %d FAIL; different from the gate: %s; exit codes different: %s; timeouts: %s' % (sum(v[0] == 'PASS' for v in ver.values()), sum(v[0] != 'PASS' for v in ver.values()), diff or 'none', codes or 'none', [r[1] for r in res if r[3] in ('124', '137') or r[4] in ('124', '137')] or 'none'))
    od = []
    for g in glob.glob(d + '/work/one/raw/tests/*'):
        h = GATE + 'one/raw/tests/' + os.path.basename(g)
        norm = lambda p: open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else None
        if norm(g) != norm(h): od.append(os.path.basename(g))
    print('   outputs (compile and run) not the same bytes as the gate\'s: %s' % (sorted(od) or 'none'))
if len(sys.argv) > 2:
    names = [os.path.basename(d) for d in runs]
    print('\nprogram\tgate c/r (s)\t' + '\t'.join(names) + '\t(compile/run s)')
    for p in table[names[0]]:
        print(p + '\t%s/%s\t' % tuple(gres[p][5:7]) + '\t'.join('%.1f/%.1f' % (int(table[k][p][5]) / 1e3, int(table[k][p][6] or 0) / 1e3) if p in table[k] else '-' for k in names))
