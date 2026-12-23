# tables.py: the tables of 08-tokens-and-waits.md, from tokens.tsv and causes.tsv: by role and period, by batch, by cause.
import collections, statistics as st, os
H = os.path.dirname(os.path.abspath(__file__))
def rd(n): return [l.rstrip('\n').split('\t') for l in open(f'{H}/{n}') if l[0] != '#']
A, C = rd('tokens.tsv'), rd('causes.tsv')
P1 = ['repair', '1', '2', '3', '3.5', '4', '5', '6', '6b', '7', '7R', '7C', '6.5', 'N', '6.5b']
def period(r): return 'landings' if r[1] == 'landing' else '1 to 6.5b' if r[0] in P1 else r[0] if r[0] in ('42d', '43') else '7b to 42c'
ROLES = ['rung worker', 'skeptic', 'judge', 'gather', 'review', 'gate', 'commit stage', 'repair', 'other', 'landing']
M = lambda x: f'{x/1e6:.2f}'
print('## by role and period: agents, written M, again M, share %, lapses, context at lapses in K (median, largest)')
for p in ['1 to 6.5b', '7b to 42c', '42d', '43', 'all batch runs', 'landings']:
    T = [0] * 4
    for r in ROLES:
        a = [x for x in A if x[3] == r and (period(x) == p or (p == 'all batch runs' and x[1] == 'batch'))]
        if not a: continue
        w, g, n = (sum(int(x[i]) for x in a) for i in (10, 11, 12)); c = [int(y) for x in a if x[13] != '-' for y in x[13].split(',')]
        T = [T[0] + len(a), T[1] + w, T[2] + g, T[3] + n]
        print(p, '|', r, '|', len(a), '|', M(w), '|', M(g), '|', round(100 * g / w) if w else 0, '|', n, '|', f'{st.median(c)/1e3:.0f}, {max(c)/1e3:.0f}' if c else '-')
    print(p, '| all |', T[0], '|', M(T[1]), '|', M(T[2]), '|', round(100 * T[2] / T[1], 1), '|', T[3], '|')
print('## by batch: requests, written M, again M, share %, lapses, polls, written a poll (median of agents\' means), calls a message, model')
for b in dict.fromkeys(x[0] for x in A):
    a = [x for x in A if x[0] == b and x[1] == 'batch']; w, g, n, q, k, pw = (sum(int(x[i]) for x in a) for i in (10, 11, 12, 9, 18, 19))
    m = collections.Counter()
    for x in a: m[x[8]] += int(x[9])
    cm = sum(float(x[20]) * int(x[9]) for x in a if x[20] != '-') / q
    print(b, min(x[6] for x in a if x[6] != '-')[:10], len(a), q, M(w), M(g), round(100 * g / w), n, k, round(pw / k) if k else '-', f'{cm:.2f}', m.most_common(1)[0][0])
print('## by cause and period: lapses, again M')
for i, t in ((11, 'cause'), (16, 'program')):
    K = collections.OrderedDict()
    for x in C: c = K.setdefault((period(x), x[i]), [0, 0]); c[0] += 1; c[1] += int(x[10])
    for k, v in sorted(K.items(), key=lambda z: (z[0][0], -z[1][1])): print(t, '|', *k, '|', v[0], '|', M(v[1]))
