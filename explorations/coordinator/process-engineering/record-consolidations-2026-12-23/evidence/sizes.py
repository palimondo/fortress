#!/usr/bin/env python3
"""FACTS.md and POSITIONS.md at every first-parent commit of main that changed one of them.

Writes sizes.csv: time (UTC), commit, file, characters of the whole file, entries, entries over 600
characters, median entry length, and the change split by entry against the commit before:
new entries at birth, growth of entries that stood, cuts of entries that stood, entries removed.
An entry is a line that starts "- F-N" or "- P-N", or, before the numbers of 2026-10-13, "- ".
There the key of an entry is its first 70 characters, so a retitled entry counts as one removed and one new.
Usage, in the repository: python3 sizes.py [HEAD] > sizes.csv
"""
import csv, datetime, re, statistics, subprocess, sys
HEAD = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
FILES = {'FACTS': 'explorations/coordinator/FACTS.md', 'POSITIONS': 'explorations/coordinator/POSITIONS.md'}
ID = re.compile(r'^- (?:\*\*)?([FP]-\d+)\b')
cat = subprocess.Popen(['git', 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

def blob(spec):
    cat.stdin.write((spec + '\n').encode()); cat.stdin.flush()
    head = cat.stdout.readline().decode().split()
    if head[-1] == 'missing':
        return ''
    data = cat.stdout.read(int(head[2])); cat.stdout.read(1)
    return data.decode()

def entries(text):
    out = {}
    for line in text.split('\n'):
        m = ID.match(line)
        if m:
            out[m.group(1)] = len(line)
        elif line.startswith('- '):
            out['line:' + line[:70]] = len(line)
    return out

w = csv.writer(sys.stdout, lineterminator='\n')
w.writerow('time commit file chars entries over600 median new_n new_chars grown_n grown_chars cut_n cut_chars removed_n removed_chars'.split())
for name, path in FILES.items():
    log = subprocess.run(['git', 'log', '--first-parent', '--reverse', '--since=2026-09-01', '--format=%H%x09%ct%x09%s', HEAD, '--', path],
                         capture_output=True, check=True).stdout.decode().splitlines()
    prev = {}
    for l in log:
        h, t, s = l.split('\t', 2)
        text = blob(f'{h}:{path}')
        e = entries(text)
        new = [k for k in e if k not in prev]; gone = [k for k in prev if k not in e]
        up = [k for k in e if k in prev and e[k] > prev[k]]; dn = [k for k in e if k in prev and e[k] < prev[k]]
        v = list(e.values()) or [0]
        ts = datetime.datetime.fromtimestamp(int(t), datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')
        w.writerow([ts, h[:10], name, len(text), len(e), sum(x > 600 for x in v), int(statistics.median(v)),
                    len(new), sum(e[k] for k in new), len(up), sum(e[k]-prev[k] for k in up),
                    len(dn), sum(e[k]-prev[k] for k in dn), len(gone), -sum(prev[k] for k in gone)])
        prev = e
