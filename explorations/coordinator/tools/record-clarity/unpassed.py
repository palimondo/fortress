#!/usr/bin/env python3
"""unpassed.py: the entries of FACTS that came in beside the batches and that no rewriting workflow has had in hand since.

A record landing takes only the entries that its batch changed, so what a probe, a review or the coordinator files beside the batches is
on nobody's list. This script is that list. It reads who wrote each block of FACTS-history.md: an entry whose first block is a batch's is
left out, and one leaves the list when a record landing or the clarity workflow has written it.

  python3 -I explorations/coordinator/tools/record-clarity/unpassed.py            one line each: number, when it came in, opening
  python3 -I explorations/coordinator/tools/record-clarity/unpassed.py --numbers  the numbers alone, as the workflow's `entries` want them

It sees who had an entry in hand, not whether the entry is good now. The clarity workflow's results have to name it in
`record.py apply --by`, as README.md gives the label: 'the re-sort, chunk NAME' or 'the clarity workflow, chunk NAME'.
"""
import pathlib
import re
import sys

here = pathlib.Path(__file__).resolve().parents[2]
PASSED = re.compile(r'· by [^:]*(landing workflow|clarity|re-sort|consolidation chunk)')
BATCH = re.compile(r'· by [^:]*climb batch')
STAMP = re.compile(r'(\d{4}-\d\d-\d\d \d\d:\d\d)Z · ')

facts = {}
for line in (here / 'FACTS.md').read_text().splitlines():
    m = re.match(r'- (F-\d+) \*\*(.*?)\*\*', line)
    if m:
        facts[m.group(1)] = m.group(2)
born, passed, number = {}, set(), None
for line in (here / 'FACTS-history.md').read_text().splitlines():
    m = re.match(r'### (F-\d+)$', line)
    if m:
        number = m.group(1)
        continue
    m = STAMP.match(line)
    if m and number:
        if number not in born and BATCH.search(line):
            passed.add(number)
        born.setdefault(number, m.group(1))
        if PASSED.search(line):
            passed.add(number)
left = [n for n in facts if n not in passed]
if '--numbers' in sys.argv:
    print(' '.join(left))
else:
    for n in left:
        print(f"{n}  {born.get(n, 'no block')}  {facts[n][:150]}")
    print(f'{len(left)} of {len(facts)} entries')
