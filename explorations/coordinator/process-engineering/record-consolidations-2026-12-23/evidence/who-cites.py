#!/usr/bin/env python3
"""Who points to each FACTS entry, by kind of text, and what the boot prints of FACTS, at the checked-out commit.

  who-cites.py            counts the entries that no text outside FACTS and its history cites, by the entry's age;
                          the entries that POSITIONS cites (the boot prints those whole) and the openings, in characters
The boot's set is computed as tools/positions-facts.sh does: each F-N that a line of POSITIONS names.
"""
import collections, re, statistics, subprocess
C = 'explorations/coordinator/'
ID = re.compile(r'^- (?:\*\*)?(F-\d+)\b')
facts = {m.group(1): l for l in open(C + 'FACTS.md').read().split('\n') for m in [ID.match(l)] if m}
out = subprocess.run(['git', 'grep', '-I', '-o', '-w', '-E', 'F-[0-9]+', '--', '.', f':!{C}FACTS.md', f':!{C}FACTS-history.md', f':!{C}POSITIONS-history.md'],
                     capture_output=True, text=True).stdout.splitlines()
def group(p):
    if p == C + 'POSITIONS.md': return 'POSITIONS'
    if p.startswith('.claude/skills'): return 'the skills'
    if p in (C + 'PLAN.md', C + 'review-queue.md', C + 'BOOT.md', C + 'HELD.md') or p.startswith(C + 'pages/'): return 'PLAN, queue, notes, pages'
    if 'CLIMB-BATCH-' in p or p.startswith(C + 'tools/'): return 'batch records and tools'
    return 'reports and evidence'
by = collections.defaultdict(set)
for l in out:
    p, f = l.rsplit(':', 1)
    if f in facts: by[group(p)].add(f)
inside = {f for x, l in facts.items() for f in re.findall(r'\bF-\d+', l) if f != x and f in facts}
live = by['POSITIONS'] | by['the skills'] | by['PLAN, queue, notes, pages'] | by['batch records and tools']
size = lambda S: sum(len(facts[f]) for f in S)
print(f'{len(facts)} entries, {size(facts)} characters')
for k, v in by.items(): print(f'cited in {k}: {len(v)} entries, {size(v)} characters')
print(f'cited by another FACTS entry: {len(inside)}, {size(inside)}')
rest = set(facts) - live - inside
print(f'cited by no other entry, no decision, no skill, no plan, no batch record: {len(rest)}, {size(rest)}')
new = {f for f in facts if int(f[2:]) > 430}
print(f'  of them numbered after F-430, so added since 2026-12-04: {len(rest & new)} of {len(new)}, {size(rest & new)} of {size(new)} characters')
op = {f: len(m.group(0)) for f, l in facts.items() for m in [re.search(r'\*\*.*?\*\*', l)] if m}
b = by['POSITIONS']
print(f'the boot: openings {sum(op.values())} characters; the {len(b)} entries that POSITIONS cites, whole: {size(b)} characters, median {int(statistics.median(len(facts[f]) for f in b))}')
print('the 15 longest of those:', ', '.join(f'{f} {len(facts[f])}' for f in sorted(b, key=lambda f: -len(facts[f]))[:15]))
print('\nthe entries that nothing cites, with their length and opening')
for f in sorted(rest, key=lambda f: int(f[2:])): print(f, len(facts[f]), re.search(r'\*\*.*?\*\*', facts[f]).group(0)[:150] if '**' in facts[f] else '', sep='\t')
