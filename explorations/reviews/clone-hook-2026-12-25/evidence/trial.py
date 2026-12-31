#!/usr/bin/env python3
"""The trial of the hook clone-at-arrival.py against the hook before it, in the measures of the study (section 1).

    python3 -I trial.py <session>.jsonl [--since UTC] [--end UTC] [--due TIME,TIME,...]

The trial's column begins at --since, or at the first text of the new hook in the transcript. Run it first without --due: it
lists the turns on his messages since then with two looks or more, 4K or more of own reading and no clone. Judge each by
hand, as the study did: a clone was due if the turn needed only the answer. Then give those as --due, by the times in
the list. The judge is best somebody who doesn't know which hook was live, so the list says nothing of it.
The last part is new: what followed each text of the hook, and at which messages it said nothing. turns.py counts the turns."""
import argparse, collections, json, os, re, statistics as st, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
a = argparse.ArgumentParser(); a.add_argument('session'); a.add_argument('--since'); a.add_argument('--end', default='9'); a.add_argument('--due', default='')
A = a.parse_args()
RULE, OLD, LATER = '2026-12-22T08:01', '2026-12-24T11:43', '2026-12-24T15:24'     # as in measure.py
GRADES = (('case', 'The last, for his message'), ('count', 'Since the boot, the longer'), ('question', 'What would you have to open'), ('short', 'Something to open or run'))
texts = []
for line in open(A.session, 'rb'):
    if b'"hookEvent":"UserPromptSubmit"' in line:
        d = json.loads(line); s = str((d.get('attachment') or {}).get('content'))
        for g, w in GRADES:
            if w in s: texts.append((d['timestamp'], g)); break
SINCE = A.since or (texts[0][0] if texts else A.end)
T = json.loads(subprocess.run([sys.executable, '-I', HERE + '/turns.py', A.session, RULE, A.end, '--json'], capture_output=True, text=True, check=True).stdout)
read = lambda p: re.search(r"^DUE = '''(.*?)'''", open(HERE + p).read(), re.S | re.M)[1].split()
DUE = {d[:11] for d in read('/measure.py') + read('/../../copy-practice-2026-12-24/evidence/count.py') + A.due.replace(',', ' ').split()}
K = lambda x: f'{x / 1000:.1f}K'
has = lambda u: any(c['clone'] for c in u['calls'])
due = lambda u: u['t'][5:16] in DUE and u['looks'] > 2400 and bool(u['said'])

periods = [('rule, no hook', RULE, OLD), ('old hook, first context', OLD, LATER), ('old hook, later', LATER, min(SINCE, A.end)), ('new hook', SINCE, A.end)]
table = []
for name, lo, hi in periods:
    x = [u for u in T if lo <= u['t'] < hi and not u['boot']]; his = [u for u in x if u['said']]
    n = sum(len(u['said']) for u in his)
    if not n: continue
    c, d = sum(map(has, his)), sum(map(due, his))
    table.append((name, n, K(sum(u['grew'] for u in x) / n), K(sum(u['grew'] for u in his) / n), K(st.mean(u['looks'] for u in his)),
        sum(q['clone'] for u in x for q in u['calls']), c, d, f'{100 * c / (c + d):.0f}%' if c + d else '-',
        sum(q['name'] in ('Agent', 'Workflow') and not q['clone'] for u in x for q in u['calls'])))
for i, row in enumerate(('period', 'messages of the curator\'s', 'growth of the context for each message', 'the same, only the turns that answer him', 'own reading in such a turn, mean',
        'clones sent', 'turns on his messages with a clone', 'such turns where a clone was due and none came', 'share that went right', 'fresh workers and workflows started')):
    print(f'{row:48}' + ''.join(f'{str(t[i]):>26}' for t in table))

new = [u for u in T if u['t'] >= SINCE and not u['boot'] and u['said']]
print(f'\nTO JUDGE since {SINCE[:16]}, no clone, two looks or more and 4K or more; + marks what counts as due above:')
for u in new:
    if u['nlooks'] > 1 and u['looks'] >= 4000 and not has(u): print(f"  {'+' if due(u) else ' '} {u['t'][5:16]} {u['said'][0][1][:13]} looks {u['nlooks']}, read {K(u['looks'])}, grew {K(u['grew'])}")

if texts:
    print('\nWHAT FOLLOWED EACH TEXT of the new hook, by turns; "silent" is a turn on his message without one:')
    after = collections.defaultdict(collections.Counter)
    for u in new:
        said = [g for ts, g in texts if u['said'][0][0] <= ts <= u['end']]
        after[said[0] if said else 'silent']['a clone' if has(u) else 'due, no clone' if due(u) else 'two looks and 4K or more' if u['nlooks'] > 1 and u['looks'] >= 4000 else 'less, or nothing'] += 1
    for g in ('question', 'short', 'count', 'case', 'silent'): print(f"  {g:9}" + ', '.join(f'{k} {v}' for k, v in after[g].most_common()))
