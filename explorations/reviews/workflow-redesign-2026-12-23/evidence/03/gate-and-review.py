#!/usr/bin/env python3
"""When the gate and the merged-diff review that started together each ended, in every batch run.

  gate-and-review.py     reads ../05/agents.tsv (each agent's first and last time) and runs.txt beside this file
Prints one line a pair: the batch, the common start, the two ends, and how many minutes the review ended after the
gate (a minus: before it). A launch that a stop killed is left out: the last launch of each label stands.
"""
import csv, datetime as D, os, re
here = os.path.dirname(os.path.abspath(__file__))
name = {}
for l in open(os.path.join(here, 'runs.txt')):
    m = re.match(r'(\S+)  batch\s+(\S+)\s+(wf_\S+)', l)
    if m: name[m[3]] = m[2]
runs = {}
for r in csv.DictReader(open(os.path.join(here, '../05/agents.tsv')), delimiter='\t'):
    if r['#kind'] == 'batch' and r['label'] in ('gate', 'review'):
        k = runs.setdefault(r['run'], {})
        if r['label'] not in k or r['last'] > k[r['label']][1]: k[r['label']] = (r['first_answer'], r['last'])
T = lambda s: D.datetime.fromisoformat(s[:19])
for run, k in sorted(runs.items(), key=lambda x: min(v[0] for v in x[1].values())):
    if len(k) < 2: continue
    g, v = k['gate'], k['review']
    print('%-5s %s  gate %s to %s (%3.0f min)  review to %s (%3.0f min)  review after the gate: %+.1f min' % (
        name.get(run, '?'), run, g[0], g[1][11:], (T(g[1]) - T(g[0])).total_seconds() / 60, v[1][11:],
        (T(v[1]) - T(v[0])).total_seconds() / 60, (T(v[1]) - T(g[1])).total_seconds() / 60))
