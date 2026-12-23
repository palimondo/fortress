#!/usr/bin/env python3
"""The coordinator's commits on main between a gather's start and the end of the batch's commit stage, by their titles.

  main-tree-commits.py        reads ../05/agents.tsv, runs.txt beside this file, and the log of origin/main
One line a run that had any. The author of a commit does not tell the coordinator from an agent, so the title does:
the words in COORD open the coordinator's titles and no agent's. A commit under another title is missed, so the count
is a floor. Times are UTC.
"""
import csv, datetime as D, os, re, subprocess
here = os.path.dirname(os.path.abspath(__file__))
COORD = re.compile(r"(Boot note|POSITIONS|PLAN|P-\d+|coordinator skill)")
names = {}
for l in open(os.path.join(here, 'runs.txt')):
    m = re.match(r'\S+  batch\s+(\S*)\s+(wf_\S+)', l)
    if m: names[m[2]] = m[1]
w = {}
for r in csv.DictReader(open(os.path.join(here, '../05/agents.tsv')), delimiter='\t'):
    if r['#kind'] != 'batch': continue
    a = w.setdefault(r['run'], {})
    if r['label'].startswith('gather'): a['gather'] = min(a.get('gather', '9'), r['first_answer'])
    if r['label'] == 'gate': a['gate'] = min(a.get('gate', '9'), r['first_answer'])
    if r['label'].startswith('commit'): a['end'] = max(a.get('end', ''), r['last'])
log = []
for l in subprocess.run(['git', 'log', '--format=%h\t%ct\t%s', 'origin/main'], capture_output=True, text=True, cwd=here).stdout.splitlines():
    h, t, s = l.split('\t', 2)
    log.append((D.datetime.fromtimestamp(int(t), D.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S'), h, s))
whole = {k: a for k, a in w.items() if 'gather' in a and 'end' in a}
out = []
for run, a in sorted(whole.items(), key=lambda x: x[1]['gather']):
    c = [x for x in log if a['gather'] <= x[0] <= a['end'] and COORD.match(x[2])]
    if c: out.append('batch %-4s %s  gather %s  gate %s  commit stage ends %s:  %s' % (names.get(run), run, a['gather'][:16], a.get('gate', '-')[11:16],
        a['end'][11:16], ', '.join('%s %s' % (x[0][11:19], x[1]) for x in sorted(c))))
print('%d runs with a gather and a commit stage; %d with a commit of the coordinator between them' % (len(whole), len(out)))
print('\n'.join(out))
