#!/usr/bin/env python3
"""The numbers of explorations/reviews/clone-hook-2026-12-25.md, by turns.py beside it.

    python3 -I measure.py <session>.jsonl [<end, UTC>]

Prints for each period: turns, growth and own reading for each message of the curator's, clones, stops, labels ("no-clone:"),
times to the first full reply; then the turns judged by hand as due for a clone (DUE), and what other settings of the hook
would have stopped after 15:24 UTC, if the coordinator had done the same calls. For a later look, add periods and DUE turns."""
import collections, json, os, re, statistics as st, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
END = sys.argv[2] if len(sys.argv) > 2 else '2026-12-25T01:28'
LIVE, LATER = '2026-12-24T11:43', '2026-12-24T15:24'      # the hook's first stop; the first compaction after it
T = json.loads(subprocess.run([sys.executable, '-I', HERE + '/turns.py', sys.argv[1], '2026-12-22T08:01', END, '--json'],
                              capture_output=True, text=True, check=True).stdout)
# Turns that answer the curator, two looks or more and 4K or more of own reading, judged by hand as due for a clone. Those of
# 12-22 08:01 to 12-24 06:45 are in count.py of the study of 2026-12-24 (21 turns).
DUE = '''12-24T08:51:29 12-24T10:56:56 12-24T11:45:49 12-24T15:33:26 12-24T15:43:47 12-24T16:04:32 12-24T21:47:01 12-24T22:54:42
12-24T23:07:24 12-24T23:50:29 12-25T00:15:57 12-25T00:59:06'''.split()
K = lambda x: f'{x / 1000:.1f}K'
sec = lambda s: int(s[8:10]) * 86400 + int(s[11:13]) * 3600 + int(s[14:16]) * 60 + int(s[17:19])
has = lambda u, k: any(c[k] for c in u['calls'])
wait = lambda us: st.median([sec(u['end']) - sec(u['said'][0][0]) for u in us]) if us else '-'
due = lambda u: u['t'][5:19] in DUE

for name, a, b in (('rule, no hook', '2026-12-22T08:01', LIVE), ('hook, first context', LIVE, LATER), ('hook, later', LATER, END), ('hook, all', LIVE, END)):
    x = [u for u in T if a <= u['t'] < b and not u['boot']]; his = [u for u in x if u['said']]; n = sum(len(u['said']) for u in his)
    clones = [u for u in his if has(u, 'clone')]; self2 = [u for u in his if u['nlooks'] > 1 and not has(u, 'clone')]
    shell = [u for u in x if any(c['name'] == 'Bash' for c in u['calls'])]; lab = [u for u in shell if has(u, 'own')]
    print(f"{name}: {n} messages of his, {len(his)} turns on them, {len(x) - len(his)} others")
    print(f"  growth for each message {K(sum(u['grew'] for u in x) / n)}, in his turns alone {K(sum(u['grew'] for u in his) / n)}; own reading in such a turn {K(st.mean(u['looks'] for u in his))}")
    print(f"  clones {sum(c['clone'] for u in x for c in u['calls'])}; his turns with a clone {len(clones)}, due without one {sum(map(due, his))} (from 12-24 06:45); fresh launches {sum(c['name'] in ('Agent', 'Workflow') and not c['clone'] for u in x for c in u['calls'])}")
    print(f"  seconds to the full reply, median: all {wait(his)}, with a clone {wait(clones)}, two looks or more without {wait(self2)}")
    print(f"  stopped calls {sum(c['stop'] for u in x for c in u['calls'])}; turns with a shell call {len(shell)}, labelled {len(lab)}, of these the hook could have stopped {sum(sum(c['counts'] for c in u['calls']) > 1 for u in lab)}; labels in all {sum(bool(c['own']) for u in x for c in u['calls'])}")

print('\nDUE, and what each reads:')
for u in T:
    if due(u): print(f"  {u['t'][5:16]} {u['said'][0][1][:13]} looks {u['nlooks']}, read {K(u['looks'])}, commands {K(u['commands'])}, grew {K(u['grew'])}, {sec(u['end']) - sec(u['said'][0][0])} s: {next((c['own'] for c in u['calls'] if c['own']), '')[:70]}")

CORE = re.compile(r'(FACTS|POSITIONS|PLAN(-history)?\.md|HELD|review-queue|INDEX\.md|BOOT|facts-extract|positions-facts|record\.py|gap-ledger|\.claude/skills/)')
SEES = 'Bash Read NotebookEdit Glob Grep WebFetch WebSearch'.split()
def narrower(c):      # lets through only the named files of the record, our tools, git and plain writes
    s = c['cmd']
    if c['name'] not in SEES: return False
    if c['name'] != 'Bash': return not CORE.search(c['what'])
    if re.search(r'coordinator/tools/|check\.sh|\bgit (-C \S+ )?(add|commit|push)\b|cat\s*>>?\s*\S+\s*<<|^\s*(#[^\n]*\n)?\s*echo .*>>', s): return False
    return '.claude/skills/coordinator/scripts' in s or not CORE.search(s)

print('\nOTHER SETTINGS, after 15:24: turns stopped, of them due')
for a, f in (('exemptions as now', lambda c: c['counts']), ('narrower', narrower)):
    for label in ('a turn', 'one call', 'nothing'):
        n = d = 0
        for u in T:
            if not LATER <= u['t'] < END or u['boot']: continue
            k = 0
            for c in u['calls']:
                if c['clone'] or c['own'] and label == 'a turn': break
                if c['own'] and label == 'one call': continue
                k += f(c)
                if k == 2: n += 1; d += due(u); break
        print(f'  {a}, a label passes {label}: {n}, {d}')

let = collections.Counter()
for u in T:
    if u['t'] < LIVE or u['boot']: continue
    for c in u['calls']:
        if c['name'] == 'Bash' and c['tok'] > 0:
            let['counted by the hook' if c['counts'] else 'free, names a main file of the record or a skill' if CORE.search(c['cmd'])
                else 'free, another file under explorations/' if re.search(r'explorations/', c['cmd']) else 'free, a program or text by heredoc' if '<<' in c['cmd'] else 'free, other'] += c['tok']
print('\nSHELL READING since 11:43, by what the hook sees:', ', '.join(f'{k} {K(v)}' for k, v in let.most_common()))
