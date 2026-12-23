# waits.py: what a design has to know about waits, printed: the context of each role when it waits, what a poll writes,
# how much of the five minutes a wait of 240 s leaves, how far a wait or a command runs over under load, what an agent
# writes before its first own step, and what a second agent of a role wrote.
import collections, re, statistics as st
from common import *
from tokens import polls, long_waits
from causes import WAIT, bounds, HELP
from calibrate import age
from lapses import of
q1 = lambda v, p: sorted(v)[min(len(v) - 1, int(len(v) * p))]
RECENT = {'41', '42', '42b', '42c', '42d', '43'}
OWN = re.compile(r'harness-one|junit\.sh|bin/fortress|\bfortress (walk|run|compile)|\bjava -|\bant\b|git (commit|merge|cherry-pick|apply|worktree add)|seed-worktree|nohup')
if __name__ == '__main__':
    W = collections.defaultdict(list); PO = collections.defaultdict(list); M = collections.defaultdict(list); over = []; fg = collections.defaultdict(list); S = collections.defaultdict(list); K = collections.defaultdict(list); beside = collections.Counter()
    for b, k, run in runs():
        for a, x in load(run).items():
            q = x['req']; r = role(k, x['label'])
            if k != 'batch' or not q: continue
            if b in RECENT:
                n = 0
                for d, ctx, c in long_waits(q): W[r].append(ctx); n += 1; beside[b, c > 1] += 1
                K[r].append(n)
                w = 0
                for p in q:
                    w += p['inp'] + p['cc']
                    if any(z['name'] in ('Edit', 'Write') or OWN.search(z['cmd']) for z in p['calls']): S[r].append((w, p['inp'] + p['cc'] + p['cr'])); break
            for p, z in polls(q):
                PO[b].append((z['inp'] + z['cc'], z['cr'])); c = p['calls'][0]
                M[b].append(age(p, z) - (c['end'] - c['t'])); bd = bounds(HELP.sub('', c['cmd']))
                if 200 <= bd <= 240 and c['end'] - c['t'] > bd - 10: over.append((c['end'] - c['t'] - bd, b))
            for p in q:
                for c in p['calls']:
                    if c['name'] == 'Bash' and c['end'] and c['end'] - c['t'] >= 120 and not WAIT.search(c['cmd']): fg[b].append(c['end'] - c['t'])
    print('## the context when a role waits 100 s or more, climb batches 41 to 43: waits, median K, largest K; waits an agent (median)')
    for r in ROLES:
        if W[r]: print(r, '|', len(W[r]), '|', round(st.median(W[r]) / 1e3), '|', round(max(W[r]) / 1e3), '|', st.median(K[r]))
    allp = [z for b in PO for z in PO[b]]; rec = [z for b in RECENT for z in PO[b]]
    print('## a poll (one wait alone in its message): number, written median, mean, 90 %; read mean')
    for n, v in (('all', allp), ('41 to 43', rec)): w = [z[0] for z in v]; print(n, len(w), round(st.median(w)), round(st.mean(w)), q1(w, .9), round(st.mean(z[1] for z in v)))
    m = [z for b in M for z in M[b]]; print('## seconds of a poll outside its wait: median, 90 %, 99 %, over 60 s, over 72 s', round(st.median(m)), round(q1(m, .9)), round(q1(m, .99)), sum(z > 60 for z in m), sum(z > 72 for z in m), 'of', len(m))
    o = [z[0] for z in over]; print('## a wait bounded at 200 to 240 s that ran to its bound: seconds over it, median, 99 %, largest', len(o), round(st.median(o)), round(q1(o, .99)), round(max(o)))
    print('## a wait of 100 s or more beside other calls in its message', sorted(beside.items()))
    print('## commands in the foreground that are no wait: 120 s or more, 240 s or more, 300 s or more, by batch')
    print(' '.join(f"{b}:{len(v)}/{sum(z >= 240 for z in v)}/{sum(z >= 300 for z in v)}" for b, v in fg.items()))
    print('## written before the first own step (a run, a build, an edit), and the context then, medians in K, climb batches 41 to 43')
    for r in ROLES:
        if S[r]: print(r, '|', len(S[r]), '|', round(st.median(z[0] for z in S[r]) / 1e3), '|', round(st.median(z[1] for z in S[r]) / 1e3))
    print("## the review's waits for the gate's step 7: number, minutes from the first to the last, minutes of the review, its context in K")
    for b, k, run in runs():
        for a, x in load(run).items():
            q = x['req']
            if k != 'batch' or not x['label'].startswith('review'): continue
            Z = [p for p in q for c in p['calls'] if WAIT.search(c['cmd']) and 'suite-compiled' in c['cmd'] and c['end'] and c['end'] - c['t'] > 20]
            if Z: print(b, x['label'], len(Z), round((Z[-1]['t1'] - Z[0]['t0']) / 60), round((q[-1]['t1'] - q[0]['t0']) / 60), round((Z[0]['inp'] + Z[0]['cc'] + Z[0]['cr']) / 1e3), round((Z[-1]['inp'] + Z[-1]['cc'] + Z[-1]['cr']) / 1e3))
