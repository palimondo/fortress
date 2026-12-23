# times.py > ../../times.tsv: one line for each batch and step, from the files that the other scripts of this folder
# wrote. Columns: batch, step, start and end (UTC), minutes, source, note. A number that no source holds has no line,
# or an empty field with a note that says so.
#   launch, resume, stop      a call of the coordinating session (launches.tsv)
#   rung-workers              first worker's first answer to the last worker's last line; note: rungs, agents, most at once
#   rung-phase                the same with the skeptics, judges and repairs of the rungs: its end is where the gather can start
#   gather, review, gate, commit, judge-merged, repair-merged, review2, coldread     each agent of the merged tree
#   gather.demos              the gather's run of the 52 team demos (demos.tsv)
#   gate.STEP                 a step of the gate that the line's note names (gate-steps.tsv)
#   suite.TARGET              ant's own time in the landed summary (summaries.tsv): the landed tree's, whatever gate ran it
#   nobody                    a time of a minute or more inside the run with no agent at work
#   push                      the commit agent's push that moved main; landing-commit: the commit of gate/summary.txt
#   post-batch-review         the commit of the review; record-landing: first agent to last line of the record-landing run
import re, subprocess, sys
from sources import tsv, T, iso, REPO
A = {}
for kind, run, lab, a, b, mn, bm, n, ag in tsv('agents.tsv'):
    A.setdefault(run, []).append((a, b, lab, float(mn), float(bm)))
G, P, L = {}, {}, {}
for r in tsv('gate-steps.tsv'): G.setdefault((r[0], r[2]), []).append(r)
for kind, run, lab, s, e in tsv('pushes.tsv'): P.setdefault(run, []).append((s, e, lab))
D = {r[0]: r for r in tsv('demos.tsv')}
for u, kind, what, run, args in tsv('launches.tsv'): L.setdefault(run, []).append((u, what))
S = {r[0]: r for r in tsv('summaries.tsv')}
hdr = open('summaries.tsv').readline().lstrip('#').rstrip('\n').split('\t')
out = []
def put(b, step, s, e='', src='', note=''):
    mn = f'{(T(e)-T(s))/60:.1f}' if s and e else ''
    out.append('\t'.join([b, step, s, e, mn, src, note]))
def peak(iv):
    ev = sorted([(a, 1) for a, b in iv] + [(b, -1) for a, b in iv]); c = m = 0
    for _, d in ev: c += d; m = max(m, c)
    return m
MERGED = [('gather', r'gather'), ('review2', r'review2'), ('review', r'review'), ('gate', r'gate'), ('judge-merged', r'judge:(review|gate|merged)'),
          ('repair-merged', r'repair:(review|gate|merged)'), ('coldread', r'coldread'), ('commit', r'commit')]
def role(lab):
    for k, x in MERGED:
        if re.match(x, lab): return k
    return 'disk' if lab == 'disk' else 'rung'
def review_commit(b):
    for n in ('review', 'conformance'):
        o = subprocess.run(['git', '-C', REPO, 'log', '--diff-filter=A', '--format=%ct', '--', f'explorations/reviews/batch-{b}-{n}.md'], capture_output=True, text=True).stdout.split()
        if o: return iso(int(o[-1]))
put('ladder', 'launch', '2026-09-17T06:01:36', '', 'iteration-cost.md A', 'the eight-rung ladder climb: one agent at a time, no batch')
put('ladder', 'run', '2026-09-17T06:01:36', '2026-09-17T14:38:37', 'iteration-cost.md A', 'rungs=8 agents=36 most-at-once=1; per stage in minutes: implement 241.8, plan 107.5, verify 82.4, repair 22.4, final re-run 22.3, commit 19.6, verify2 9.6, baseline 2.5')
out.append('\t'.join(['ladder', 'suite.testFast', '', '', '101.6', 'iteration-cost.md B', '14 runs, median 434.2 s, most 448.1 s']))
out.append('\t'.join(['ladder', 'suite.testSystem', '', '', '28.9', 'iteration-cost.md B', '11 runs, median 147.6 s, most 207.5 s']))
order, runs = [], {}
for b, kind, run, a, z in tsv('batches.tsv'):
    if b not in runs: order.append(b); runs[b] = {}
    runs[b].setdefault(kind, []).append(run)
extra = [b for b in S if b not in runs]
order += extra; order.sort(key=lambda b: min([A[r][0][0] for r in runs.get(b, {}).get('batch', [])] or [S[b][1] if b in S else '9']))
for b in order:
    br = runs.get(b, {}).get('batch', [])
    if not br: put(b, 'launch', '', '', '', 'landed outside a batch: no run, no rung agents; the gate ran once as one script')
    for run in br:
        for u, what in L.get(run, []): put(b, what, u, '', 'launches.tsv', run)
    ag = sorted(x for run in br for x in A[run])
    rung = [x for x in ag if role(x[2]) == 'rung']; wk = [x for x in rung if re.match(r'(rung|resume):', x[2])]
    ids = sorted({x[2].split(':')[1] for x in wk})
    if wk:
        lg = max([x[0] for x in ag if x[2].startswith('gather')] or ['9'])     # 6.5 relaunched its rungs by mistake after its gather
        rung = [x for x in rung if x[0] < lg]; wk = [x for x in wk if x[0] < lg]
        put(b, 'rung-workers', wk[0][0], max(x[1] for x in wk), 'agents.tsv', f'rungs={len(ids)} ({" ".join(ids)}) agents={len(wk)} most-at-once={peak([(x[0], x[1]) for x in wk])} agent-minutes={sum(x[3] for x in wk):.0f}')
        put(b, 'rung-phase', rung[0][0], max(x[1] for x in rung), 'agents.tsv', f'agents={len(rung)} most-at-once={peak([(x[0], x[1]) for x in rung])} agent-minutes={sum(x[3] for x in rung):.0f} of them in a Bash call={sum(x[4] for x in rung):.0f}')
    gates = 0
    for run in br:
        for x in sorted(A[run]):
            k = role(x[2])
            if k in ('rung', 'disk'): continue
            put(b, k, x[0], x[1], 'agents.tsv', f'{x[2]}; in a Bash call {x[4]:.0f} min')
            if k == 'gate':
                gates += 1
                for r in G.get((run, x[0]), []):
                    if r[4] and r[5]: put(b, 'gate.' + r[3], r[4], r[5], 'gate-steps.tsv ' + r[7], f'gate {gates} ({x[2]})')
                    else: put(b, 'gate.' + r[3], r[4], '', 'gate-steps.tsv ' + r[7], f'gate {gates} ({x[2]}): ' + ('killed and launched again' if r[7] == 'cut' else 'its end is in no call'))
        for r in [r for k, v in G.items() if k[0] == run for r in v if r[1].startswith('commit') and r[5]]:
            put(b, 'commit.' + r[3], r[4], r[5], 'gate-steps.tsv ' + r[7], 'the call that first shows the end; the checks\' own seconds are in microgpt.* below')
        for s, e, lab in P.get(run, [])[:1]: put(b, 'push', s, e, 'pushes.tsv', '')
    if br and not any(run in P for run in br): put(b, 'push', '', '', '', {'3': 'the run ended with the review still blocking; landed by hand after it'}.get(b, 'held: the commit agent committed and did not push (its record says why); pushed later by the coordinator, no time here'))
    if b in D and D[b][2]: put(b, 'gather.demos', D[b][1], D[b][2], 'demos.tsv', 'the 52 team demos under walk, one at a time, beside the gather\'s other work')
    if b in S:
        r = dict(zip(hdr, S[b]))
        put(b, 'landing-commit', r['landed_utc'], '', 'git ' + r['commit'], '')
        for k in ('compileAll', 'testFast', 'testSystem', 'testSpecData'):
            v = r.get(k + '_s')
            if v:
                n = {'testFast': sum(int(r[t] or 0) for t in hdr if t.startswith('fast-')), 'testSystem': r['system'], 'testSpecData': r['specdata']}.get(k, '')
                out.append('\t'.join([b, 'suite.' + k, '', '', f'{int(v)/60:.1f}', 'gate/summary.txt', (f'tests={n} ' if n else '') + (f'cpu={r["mhz"]} MHz model {r["model"] or "?"}' if r['mhz'] else 'no machine line')]))
        if r['distance_s']: out.append('\t'.join([b, 'stage.distance', '', '', f'{int(r["distance_s"])/60:.1f}', 'gate/distance.txt', f'components={r["distance_components"]} load at start {r["distance_load"]}']))
        for k in ('walk', 'compiled'):
            if r[f'microgpt_{k}_s']: out.append('\t'.join([b, 'microgpt.' + k, '', '', f'{int(r[f"microgpt_{k}_s"])/60:.1f}', 'gate/summary.txt', 'the sum of the checks\' own seconds']))
    # nobody at work
    for run in br:
        ps = [(x[0], x[1]) for x in A[run]] ; ps.sort(); cur = None
        for a, z in ps:
            if cur and T(a) - T(cur) >= 60: put(b, 'nobody', cur, a, 'agents.tsv', run)
            cur = max(cur or z, z)
    c = review_commit(b)
    if c: put(b, 'post-batch-review', c, '', 'git', 'the review committed')
    for run in runs.get(b, {}).get('landing', []):
        for u, what in L.get(run, []):
            if what != 'launch': put(b, 'record-landing-' + what, u, '', 'launches.tsv', run)
        put(b, 'record-landing', min(x[0] for x in A[run]), max(x[1] for x in A[run]), 'agents.tsv', run + (f'; the record pushed at {min(P[run])[1]}' if run in P else ''))
print('#batch\tstep\tstart_utc\tend_utc\tminutes\tsource\tnote')
print('\n'.join(out))
