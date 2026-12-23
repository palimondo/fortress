# gather-steps.py BATCH ... > gather-steps.txt: what each gather did, call by call: builds, library orders, tests,
# demos, commits. For each call longer than 20 s, and each call that starts a build or a test, or commits: the time,
# its seconds, a class and the command's head.
import re, sys
from sources import tsv, run_agents, calls, T
CL = [('build', r'\bant (?:-\S+ )*compileAll'), ('library-order', r'fortress compile \S*(?:AnyType|CompilerLibrary|\$c)'), ('demos', r'demo'),
      ('test', r'harness-one\.sh|junit\.sh|\bant (?:-\S+ )*test\w+|mg-run|fortress (?:walk|run) '), ('spec', r'\bant\b.*(?:tex|genSource|spec)'),
      ('record', r'ledger\.py|record\.py|RECORD\.md|PLAN\.md|INDEX\.md'), ('commit', r'git commit')]
runs = {}
for b, kind, run, a, z in tsv('batches.tsv'):
    if kind == 'batch': runs.setdefault(b, []).append(run)
for b in sys.argv[1:]:
    for run in runs[b]:
        for ag, (lab, files) in sorted(run_agents(run).items(), key=lambda x: x[0]):
            if not lab.startswith('gather'): continue
            cs = [c for c in calls(files) if c[1]]
            if not cs: continue
            print(f'== {b} {run} {lab} {cs[0][0][:19]} to {cs[-1][1][:19]}')
            for s, e, tool, inp, o in cs:
                if tool != 'Bash': continue
                cmd = inp.get('command', ''); d = T(e) - T(s)
                k = [n for n, x in CL if re.search(x, cmd)]
                if d >= 20 or set(k) & {'build', 'library-order', 'commit', 'demos'} and 'nohup' in cmd or 'commit' in k:
                    msg = re.search(r'git commit[^\n]*?-m\s+["\']?([^\n"]{0,90})', cmd)
                    desc = inp.get('description') or ''
                    print(f"  {s[11:19]} {d:5.0f}s {'+'.join(k) or '-':22} {(msg.group(1) if msg else desc or cmd[:90])!r}"[:190])
