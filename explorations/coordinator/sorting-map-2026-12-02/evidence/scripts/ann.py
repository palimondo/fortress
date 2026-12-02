#!/usr/bin/env python3
"""Read the refresh's annotation files (one block per entry: header lines, then one line per claim
`cN | kind | subject | part[:serves] | fate | sentence-or-=`) into JSON, and check them against the
claims of 2026-11-24: every old claim of an entry is listed, numbers kept.
Usage: ann.py OUT.json OLD-CLAIMS.json KINDS.txt ANN.txt ...
KINDS.txt gives the kind at the base of a claim whose sentence changed its nature ("F-82 c4 property")."""
import json, re, sys
oc = json.load(open(sys.argv[2]))
kinds = {}
for line in open(sys.argv[3]):
    if line.strip():
        k, n, kind = line.split()
        kinds[(k, int(n[1:]))] = kind
PARTS = {'claim', 'condition', 'mechanism', 'requirement', 'evidence', 'history', 'gone'}
out = {}; errs = []
for path in sys.argv[4:]:
    cur = None
    for ln, line in enumerate(open(path), 1):
        line = line.rstrip('\n')
        if not line.strip(): continue
        m = re.match(r'^## (F-\d+)$', line)
        if m:
            cur = {'claims': [], 'notes': [], 'checks': [], 'overlap': []}; out[m.group(1)] = cur; continue
        m = re.match(r'^(home|shape|disp|title|verdict|why): (.*)$', line)
        if m: cur[m.group(1)] = m.group(2).strip(); continue
        m = re.match(r'^(note|check|overlap): (.*)$', line)
        if m: cur[m.group(1) + ('s' if m.group(1) != 'overlap' else '')].append(m.group(2).strip()); continue
        m = re.match(r'^c(\d+) \| (\w+) \| ([\w-]*) \| ([\w]+)(?::([\d,]+))? \| ([^|]*?) \| (.*)$', line)
        if m:
            n, kind, subj, part, serves, fate, sent = m.groups()
            if part not in PARTS: errs.append(f'{path}:{ln} bad part {part}')
            cur['claims'].append({'n': int(n), 'kind': kind, 'subject': subj, 'part': part,
                                  'serves': [int(x) for x in serves.split(',')] if serves else [],
                                  'fate': fate.strip(), 'sentence': sent.strip()})
            continue
        errs.append(f'{path}:{ln} unparsed: {line[:80]}')
for k, e in out.items():
    old = oc.get(k, {'claims': {}})['claims']
    ns = [c['n'] for c in e['claims']]
    if len(ns) != len(set(ns)): errs.append(f'{k}: duplicate claim numbers')
    for n in old:
        if int(n) not in ns: errs.append(f'{k}: old claim c{n} not listed')
    for c in e['claims']:
        o = old.get(str(c['n']))
        if c['sentence'] == '=':
            if not o: errs.append(f'{k} c{c["n"]}: "=" but no old claim'); continue
            c['sentence'] = o[2]; c['same_as_2026_11_24'] = True
        if o and c['kind'] != o[0]: errs.append(f'{k} c{c["n"]}: kind {c["kind"]} != old {o[0]}')
        c['kind_2026_11_24'] = o[0] if o else None
        if (k, c['n']) in kinds: c['kind'] = kinds[(k, c['n'])]
        for s in c['serves']:
            if s not in ns: errs.append(f'{k} c{c["n"]}: serves missing c{s}')
        f = c['fate']
        if not re.match(r'^(stays|cut|gone|move F-\d+|copy F-\d+( F-\d+)*|row R-\d+( R-\d+)*|newrow)(; (stays|cut|move F-\d+|copy F-\d+( F-\d+)*|row R-\d+( R-\d+)*|newrow))*$', f):
            errs.append(f'{k} c{c["n"]}: bad fate {f}')
    for h in ('home', 'disp', 'shape', 'title'):
        if h not in e: errs.append(f'{k}: no {h}')
json.dump(out, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
print(len(out), 'entries', sum(len(e['claims']) for e in out.values()), 'claims')
print('\n'.join(errs) if errs else 'no errors')
