#!/usr/bin/env python3
"""lengths.py --root WT --base AT: each changed entry's length before and after, and FACTS's measures.

For each FACTS or POSITIONS entry whose line in the worktree WT differs from its line at AT, the commit
that the worktree was made at: its number, its characters at AT and now, the change, and whether it stands
over the record's 600, the size that record.py reports. An entry already over 600 at AT that grew is marked
"grew past 600", and the line "lengths: N already over 600 grew" names each such entry. The last line,
"lengths: FACTS.md, ...", gives FACTS's measures at AT and now, which the judge copies into diff.md: its
characters, its entries, its openings' characters (each entry's title as record.py reads it, the index that
facts-extract.sh 'titles:' prints) and its entries over 600. Information only; exit 0.
"""
import argparse
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import record  # noqa: E402  record.py owns the form of an entry and reads its title

ap = argparse.ArgumentParser()
ap.add_argument('--root', required=True)
ap.add_argument('--base', required=True)
a = ap.parse_args()
D = 'explorations/coordinator/'
SIZE = 600


def entries(text):
    out = {}
    for l in text.split('\n'):
        m = re.match(r'- ([FP]-\d+) ', l)
        if m:
            out.setdefault(m.group(1), l)
    return out


def measures(path, text):
    """FACTS.md's characters, its numbered entries, their titles' characters, and its entries over SIZE."""
    es = [e for e in record.RecordFile('F', path, text).entries if e.num is not None]
    return len(text), len(es), sum(len(e.title) for e in es), sum(1 for e in es if len(e.line) > SIZE)


rows, grew, facts = [], [], None
for f in ('FACTS.md', 'POSITIONS.md'):
    old_text = subprocess.run(['git', '-C', a.root, 'show', '%s:%s' % (a.base, D + f)], capture_output=True, text=True).stdout
    with open(os.path.join(a.root, D + f), encoding='utf-8') as fh:
        new_text = fh.read()
    old, new = entries(old_text), entries(new_text)
    if f == 'FACTS.md':
        facts = (measures(f, old_text), measures(f, new_text))
    for k in sorted(set(old) | set(new), key=lambda k: (k[0], int(k[2:]))):
        if old.get(k) != new.get(k):
            b, n = len(old.get(k, '')), len(new.get(k, ''))
            mark = ', grew past 600' if b > SIZE and n > b else ', over 600' if n > SIZE else ''
            if b > SIZE and n > b:
                grew.append('%s (%+d)' % (k, n - b))
            rows.append('- %s: %s to %s characters (%+d)%s' % (k, b or 'none', n or 'gone', n - b, mark))
print('lengths: %d entries changed' % len(rows))
print('\n'.join(rows))
print('lengths: %d already over 600 grew%s' % (len(grew), ': ' + ', '.join(grew) if grew else ''))
(c0, e0, t0, o0), (c1, e1, t1, o1) = facts
print('lengths: FACTS.md, at %s and now: %d to %d characters (%+d); %d to %d entries (%+d); openings %d to %d characters (%+d); %d to %d entries over %d (%+d)'
      % (a.base, c0, c1, c1 - c0, e0, e1, e1 - e0, t0, t1, t1 - t0, o0, o1, SIZE, o1 - o0))
