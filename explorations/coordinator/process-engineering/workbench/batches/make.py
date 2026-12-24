#!/usr/bin/env python3
"""make.py MADE > marks.jsonl: which Workflow run was which climb batch or which record landing, as marks of kind "name"
(../DESIGN.md, "The form of a mark"), from the two tables of explorations/reviews/workflow-redesign-2026-12-23/evidence/.
MADE is the time of making, such as 2026-12-24T10:20Z. A run that started later gets its mark by hand, below these."""
import json, os, subprocess, sys
TOP = subprocess.run(['git', '-C', os.path.dirname(os.path.abspath(__file__)), 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
for table in ('05/batches.tsv', '08/runs-added.tsv'):
    path = 'explorations/reviews/workflow-redesign-2026-12-23/evidence/' + table
    commit = subprocess.run(['git', '-C', TOP, 'log', '-1', '--format=%h', '--', path], capture_output=True, text=True).stdout.strip()
    for line in open(os.path.join(TOP, path)):
        batch, kind, run, *times = line.rstrip('\n').split('\t')
        if batch.startswith('#'):
            continue
        name = ('the repair runs before climb batch 1' if batch == 'repair' else 'climb batch ' + batch) if kind == 'batch' else 'the record landing after climb batch ' + batch
        print(json.dumps({'id': 'batches.' + run, 'kind': 'name', 'made': sys.argv[1], 'at': [{'ref': 'run:' + run}],
                          'values': {'name': name, 'part': kind}, 'by': 'script', 'brief': path + '@' + commit}))
