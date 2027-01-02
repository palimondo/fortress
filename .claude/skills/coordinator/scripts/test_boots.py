#!/usr/bin/env python3
"""test_boots.py: holds boots.py against the sizes that a worker took by hand for the nine starts of 19 to 30 September 2026
(explorations/coordinator/process-engineering/record-growth/boot-size.csv). Needs the backup's worktree; some 20 seconds."""
import csv
import os
import sys

import boots
import workbench as w

TABLE = os.path.join(w.HERE, '../../../../explorations/coordinator/process-engineering/record-growth/boot-size.csv')
# That start read FACTS and INDEX out of files in which the harness had kept a long output, so boots.py stops before them.
KNOWN = {'2026-09-28T04:51'}

starts = {c[0]['ts'][:16]: c for c in w.load('2026-09-19', '2026-09-30')}
bad = 0
for r in csv.DictReader(open(TABLE)):
    at, want = r['compaction_utc'][:16], float(r['boot_end_k'])
    b = boots.boot(starts[at]) if at in starts else None
    got = b and b['end'] / 1000
    known = at in KNOWN
    fine = b and abs(got - want) <= 12 and (b['parts']['FACTS'] > 15000) == (r['read_facts'] == '1') and b['first'] + sum(b['parts'].values()) <= b['end'] + 1000
    bad += not fine and not known
    print('%-6s %s  by hand %3.0fK, boots.py %s' % ('ok' if fine else 'known' if known else 'WRONG', at, want, '%3.0fK' % got if b else 'nothing'))
sys.exit(bool(bad))
