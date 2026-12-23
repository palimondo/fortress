#!/usr/bin/env python3
"""Every stop of the session's process in the environment manager's log, with how long the process had run.

  stops.py [LOG]      LOG defaults to /tmp/env-manager.log, which starts anew with each container
Prints one line a stop: the UTC time, the run's length in milliseconds and in hours, and beside it the climb batch
run that was working then, from runs.txt in this folder (runs.py writes it).
"""
import json, os, re, sys
log = sys.argv[1] if len(sys.argv) > 1 else '/tmp/env-manager.log'
runs = []
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs.txt')
if os.path.exists(p):
    for l in open(p):
        m = re.match(r'(\S+)  (batch|landing)\s+(\S+)\s+(\S+)\s+ended (\S+)', l)
        if m: runs.append((m[1], m[5], m[2] + ' ' + m[3], m[4]))
for l in open(log, errors='replace'):
    if 'stopped due to context cancellation' not in l: continue
    e = json.loads(l)
    t, d = e['time'][:19], e['attributes'].get('duration_ms', 0)
    if d < 3.6e6 and not any(a < t < b for a, b, _, _ in runs): continue   # a short run with no batch or landing in it
    print('%s  %9d ms  %5.2f h  %s' % (t, d, d / 3.6e6, '; '.join('%s (%s)' % (n, r) for a, b, n, r in runs if a < t < b)))
