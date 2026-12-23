"""numbers.py: the times of the runs of series.sh, and the whole step by them."""
import glob, os, re
J = '/tmp/claude-0/s/942566632896/scratchpad/queues/onejvm/'
slow = {'RationalTest.fss', 'NativeHelperFamilyRR32Walk.fss', 'NumberMixedEqualityWalk.fss', 'SmallIntegerTypes.fss'}
def med(x): x = sorted(x); return x[len(x) // 2]
for d in ['fresh', 'fresh-b', 'one-clear', 'one-a', 'one-b', 'two', 'four', 'run1', 'run2', 'run3']:
    if not os.path.exists(J + 'm/' + d + '/line.txt'): continue
    line = open(J + 'm/' + d + '/line.txt').read().strip(); n = int(re.search('workers=(\d+)', line).group(1)); wall = float(re.search(r'([\d.]+) s,', line).group(1))
    t = {}; order = {}; heap = []
    for f in glob.glob(J + 'm/' + d + ('/runs*' if d.startswith('run') else '/results*')):
        seq = []
        for l in open(f):
            r = l.rstrip('\n').split('\t')
            if l[0] == '#': heap.append(r); continue
            if d.startswith('run'): t[r[1]] = int(r[8]) / 1e3
            else: t[r[0].split('/')[1]] = int(r[2]) / 1e3; seq.append(r)
        order[f] = seq
    plain = [v for k, v in t.items() if k not in slow]
    firsts = [int(s[0][2]) / 1e3 for s in order.values() if s]
    print(line); print('   sum %.1f s; the 42: mean %.2f, median %.2f, largest %.1f; the four slow: %s' % (sum(t.values()), sum(plain) / len(plain), med(plain), max(plain), ' '.join('%s %.1f' % (k[:12], t[k]) for k in sorted(slow, key=lambda k: -t[k]))))
    if not d.startswith('fresh') and not d.startswith('run'):
        late = [int(r[2]) / 1e3 for s in order.values() for r in s[5:] if r[0].split('/')[1] not in slow]
        print('   first program of each JVM', firsts, '; after a JVM\'s first five: mean %.2f s of %d; heap, processor ms: %s' % (sum(late) / len(late), len(late), heap))
