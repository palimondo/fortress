#!/usr/bin/env python3
"""gates.py > gates.tsv: every result that a gate agent of a batch returned, read out of the workflow journals.

A journal (subagents/workflows/<run>/journal.jsonl) holds each agent's structured result. A result with the
key "green" and the key "testFast" or "failing" is a gate's. One line for each agent, by its start: start and
end (UTC, from the agent's transcript), run, label, agent, GREEN, RED or STOPPED, the steps that turned it
red (read from the failing and countsDown lines by the words below; the summary is not read), and the first
150 characters of each such line.

The journals are read from the checkout of branch transcripts-blinded and from the live session's folder;
FORTRESS_TRANSCRIPTS names other folders, separated by ':'. The batches' names are not in a journal:
05/launches.tsv ties a run to its batch.
"""
import json, os, re
ROOTS = os.environ.get('FORTRESS_TRANSCRIPTS', '/home/user/fortress-transcripts-blinded/projects:/root/.claude/projects').split(':')
STEP = [('compare', r'COUNT DOWN|SUITE GONE'), ('count', r'checker[ -]count|#shadow'), ('step 7', r'step 7'),
        ('testSpecData', r'SpecDataJUTest'), ('testSystem', r'SystemJUTest'),
        ('testFast', r'fast-\w+/|CompilerJUTest|LibraryJUTest|one_library_tests/')]
def times(path):
    first = last = ''
    for l in open(path, errors='replace'):
        m = re.search(r'"timestamp":"([^"]+)"', l)
        if m: first, last = first or m.group(1), m.group(1)
    return first[:19], last[:19]
rows, seen = [], set()
for root in ROOTS:
    for d, _, files in os.walk(root):
        if 'journal.jsonl' not in files: continue
        label = {}
        for l in open(os.path.join(d, 'journal.jsonl'), errors='replace'):
            try: j = json.loads(l)
            except ValueError: continue
            a = j.get('agentId')
            if j.get('type') == 'started': label[a] = j.get('label') or ''
            r = j.get('result')
            if j.get('type') != 'result' or not isinstance(r, dict) or 'green' not in r or not ('testFast' in r or 'failing' in r) or a in seen: continue
            seen.add(a)
            t = os.path.join(d, 'agent-%s.jsonl' % a)
            s, e = times(t) if os.path.exists(t) else ('', '')
            bad = [] if r['green'] else [str(x) for x in (r.get('countsDown') or []) + (r.get('failing') or [])]
            steps = []
            for x in bad:
                k = next((n for n, p in STEP if re.search(p, x)), '?')
                if k not in steps: steps.append(k)
            state = 'GREEN' if r['green'] else 'STOPPED' if r.get('stopped') else 'RED'
            rows.append((s, e, os.path.basename(d), label.get(a, ''), a, state, ', '.join(steps),
                         ' || '.join(re.sub(r'\s+', ' ', x)[:150] for x in bad)))
print('#start\tend\trun\tlabel\tagent\tresult\tsteps\tlines')
for r in sorted(rows): print('\t'.join(r))
