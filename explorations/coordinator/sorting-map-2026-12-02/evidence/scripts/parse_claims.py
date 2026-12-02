#!/usr/bin/env python3
"""Parse the twelve claims files of the sorting map of 2026-11-24 (six formats) into one JSON:
entry -> {file, title, claims: {n: [kind, label, sentence]}, block: text}.
Usage: parse_claims.py OUT.json  (run from the repository root; reads the claims files of the map of 2026-11-24)."""
import re, json, sys, os
D = 'explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/sorting-map/'
FILES = ['claims-exec.md', 'claims-checker-1.md', 'claims-checker-2.md', 'claims-checker-3.md',
         'claims-checker-4.md', 'claims-checker-5.md', 'claims-harness.md', 'claims-landed-1.md',
         'claims-landed-2.md', 'claims-landed-3.md', 'claims-arrays.md', 'claims-spec.md']
KINDS = 'property|defect|history|plan|choice|detail|tests|pointer'
PATS = [
  # arrays, checker-5: "  1. [kind] {label} sentence"
  re.compile(r'^\s*(\d+)\.\s*\[(%s)[^\]]*\]\s*(?:\{([^}]*)\})?\s*(.*)$' % KINDS),
  # landed-1, landed-2: "  - c1 · kind · label · sentence"
  re.compile(r'^\s*- c(\d+)\s*·\s*(%s)\b[^·]*·\s*([^·]*?)\s*·\s*(.*)$' % KINDS),
  # exec, harness: "   - C1. sentence Subject: label. Kind: kind."
  re.compile(r'^\s*- C(\d+)\.\s*(.*?)\s*(?:Subject:\s*(.*?)\.\s*)?Kind:\s*(%s)\b.*$' % KINDS),
  # checker-3, checker-4: "1. sentence — *label*; kind: **kind**; ..."
  re.compile(r'^(\d+)\.\s*(.*?)\s*—\s*(?:\*([^*]*)\*;\s*)?kind:\s*\*\*(%s)\*\*.*$' % KINDS),
  # checker-1, checker-2: "1. sentence *label* | kind ..."
  re.compile(r'^(\d+)\.\s*(.*?)\s*(?:\*([^*]+)\*)?\s*\|\s*(%s)\b.*$' % KINDS),
  # landed-3, spec: "1. sentence — label — kind"
  re.compile(r'^(\d+)\.\s*(.*)\s+—\s+([^—]*?)\s+—\s+(%s)\b.*$' % KINDS),
  re.compile(r'^(\d+)\.\s*(.*)\s+—\s+(%s)\b\s*$' % KINDS),
]
def parse(line):
    for i, p in enumerate(PATS):
        m = p.match(line)
        if not m: continue
        g = m.groups()
        if i == 0: return int(g[0]), g[1], (g[2] or '').strip(), g[3].strip()
        if i == 1: return int(g[0]), g[1], g[2].strip(), g[3].strip()
        if i == 6: return int(g[0]), g[2], '', g[1].strip()
        return int(g[0]), g[3], (g[2] or '').strip(), g[1].strip()
    return None
out = {}
for f in FILES:
    cur = None
    for line in open(os.path.join(D, f)):
        line = line.rstrip('\n')
        m = re.match(r'^#{2,3} (F-\d+)\b[ ,:·—-]*(.*)$', line)
        if m:
            cur = {'file': f, 'title': m.group(2).strip(), 'claims': {}, 'block': line + '\n'}
            out[m.group(1)] = cur; continue
        if re.match(r'^#{1,3} ', line):
            cur = None; continue
        if cur is None: continue
        cur['block'] += line + '\n'
        r = parse(line)
        if r and r[0] not in cur['claims']:
            cur['claims'][r[0]] = [r[1], r[2], r[3]]
json.dump(out, open(sys.argv[1], 'w'), indent=1, ensure_ascii=False)
print(len(out), 'entries,', sum(len(e['claims']) for e in out.values()), 'claims')
