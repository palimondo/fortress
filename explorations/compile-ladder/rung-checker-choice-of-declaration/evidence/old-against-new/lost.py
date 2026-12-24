# lost.py NAME: the refusals that one of NAME.old.txt and NAME.new.txt has and the other lacks: how many have a refusal in the same words left inside their place,
# on the same line, or nowhere in the call
import re, sys
n = sys.argv[1]
def load(w):
    r = set()
    for m in re.finditer(r'fss:(\d+):(\d+)(?:-(\d+))?:\n((?:    .*\n)+)', open(f'{n}.{w}.txt').read()):
        l, a, b, msg = m.groups(); r.add(((int(l), int(a), int(b or a)), msg))
    return r
def judge(x, y, name):
    c = {'inside': 0, 'same line': 0, 'NONE LEFT': 0}
    for (l, p, q), m in sorted(x - y):
        same = [z[0] for z in y if z[1] == m and z[0][0] == l]
        k = 'inside' if any(p <= z[1] and z[2] <= q for z in same) else 'same line' if same else 'NONE LEFT'
        c[k] += 1
        if k != 'inside': print('   ', name, k, l, p, q, m.split('\n')[0].strip())
    print(n, name, len(x - y), c)
a, b = load('old'), load('new')
judge(a, b, 'only old'); judge(b, a, 'only new')
