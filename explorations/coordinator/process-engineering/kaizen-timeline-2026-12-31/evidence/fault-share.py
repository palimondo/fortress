#!/usr/bin/env python3
"""Of the curator's messages, how many name a fault: by month and half month, from the readers' marks of the talk.

A message counts if one of its points is a `reject` or carries the extra `negative` (SCHEME.md, section 5: the words say that the
coordinator or a worker did or said something wrongly, needlessly or too slowly). A message without a mark isn't counted at all.
Run: python3 fault-share.py [FOLDER of the workbench]. Its output of 31 December 2026 is fault-share.txt.
"""
import collections, glob, json, sys

WB = sys.argv[1] if len(sys.argv) > 1 else '/home/user/fortress-transcripts-blinded/workbench'
when = {}
for f in glob.glob(WB + '/conversation/*.jsonl'):
    for line in open(f):
        r = json.loads(line)
        if r.get('type') == 'user':
            when[r['uuid'][:13]] = r['timestamp']

seen = {}
for f in glob.glob(WB + '/annotations/*.jsonl'):
    for line in open(f):
        r = json.loads(line)
        if 'points' in r and r['id'] in when:
            acts = [p['act'].split('+') for p in r['points']]
            fault = any(a[0] == 'reject' or 'negative' in a for a in acts)
            seen[r['id']] = seen.get(r['id'], False) or fault

for name, key in (('month', lambda t: t[:7]), ('half month', lambda t: t[:7] + (' 1-15' if int(t[8:10]) <= 15 else ' 16-'))):
    n, bad = collections.Counter(), collections.Counter()
    for i, fault in seen.items():
        k = key(when[i])
        n[k] += 1
        bad[k] += fault
    print(name)
    for k in sorted(n):
        print(f'  {k:13} {n[k]:5} messages  {bad[k]:4} name a fault  {100 * bad[k] / n[k]:3.0f} %')
