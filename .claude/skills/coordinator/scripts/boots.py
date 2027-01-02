#!/usr/bin/env python3
"""boots.py: how large the coordinator's context was at each start, and what each part of it cost. The curator asked for it on
2 January 2027 (06:41 UTC, a comment on the page of the reports on FACTS, thread db934507-2a1e): "what the size of the session
at boot is, and which part cost how much".

  boots.py                       every start since FACTS was made on 15 September 2026, a line for each; some 1.5 minutes
  boots.py 2026-12-01 now        those of a span
  boots.py --months              the median start of each half month
  boots.py --boot ID             one start, call by call; ID is the one at the end of its line
  boots.py --tsv FROM TO         the same numbers for a chart or a table

A start, or boot, is what the coordinator reads after a compaction, a /clear or at the opening of a session. Sizes are in
thousands of tokens, K, as the API counted them:

  first    the context at the first answer, before anything was read: the system prompt and the tools, the summary of the talk
           before, and the files and skills that the harness puts back by itself
  end      the context after the last load of a text of the boot (the files of PARTS below) in the first turn that loads any
  FACTS, decisions (POSITIONS), index, plan (PLAN, the boot note, the held list, the review queue), skills, other
           what the calls that loaded them added. The growth between two answers is measured, and shared among the calls of an
           answer by the characters of their results (workbench.py, grown). A call that printed several of these files at once
           is shared among them by the sizes of the files, which is a guess: its numbers have a "~"

What it cannot show: what the reading was worth, and what the harness put in before the first answer, part by part. What the
coordinator wrote itself in that turn is in "end" and in no part. A start whose first turn loads none of these texts has no line. The numbers of 19 to 30 September (record-growth/boot-size.csv) and of
the post-mortem of 16 November (boot_cost.py there) were made in other ways; test_boots.py holds this against them.
It is no stored lens: each call reads the workbench's lens "files" and the raw transcripts anew.
"""
import argparse
import os
import re
import statistics
import subprocess
import sys

import workbench as w

C = 'explorations/coordinator/'
PARTS = [('FACTS', r'/FACTS\.md|positions-facts\.sh'), ('decisions', r'/POSITIONS\.md'), ('index', r'/INDEX\.md'),
         ('plan', r'/(PLAN|BOOT|HELD|review-queue)\.md'), ('skills', r'\.claude/skills/|^CLAUDE\.md')]
NAMES = [n for n, _ in PARTS] + ['other']


def part_of(path):
    return next((n for n, r in PARTS if re.search(r, path if path.startswith(('.claude', 'CLAUDE')) else '/' + path)), 'other')


def bytes_of(path, version, cache={}):
    if (path, version) not in cache:
        out = subprocess.run(['git', '-C', w.HERE, 'cat-file', '-s', version or 'main:' + path], capture_output=True, text=True).stdout
        cache[path, version] = int(out) if out.strip().isdigit() else 1
    return cache[path, version]


def boot(c):
    """A start as a dict, or None: first, end, parts {name: tokens}, guessed (the names whose share is a guess), calls."""
    part, following = w.part_named(c)
    raw = {r['id']: r for r in w.raw_details(part, following) if r['kind'] == 'call'}
    loaded = {}
    for l in w.files_until(c, '9'):
        if l['how'] in ('read', 'loaded', 'searched') and l.get('file'):
            loaded.setdefault(l['id'], {})[l['file']] = l.get('version')
    answers = [r for r in c if r['kind'] == 'answer']
    if not answers:
        return None
    share, calls, last = w.grown(c, w.raw_details(part, following)), [], None
    for r in c:                                     # the calls up to the end of the first turn that loads a text of the boot
        if r['kind'] == 'call':
            command = str((raw.get(r['id'], {}).get('input') or r.get('input') or {}).get('command') or '')
            files = dict(loaded.get(r['id'], {}))
            if re.search(r'positions-facts\.sh', command):
                files = {C + 'FACTS.md': None, **{f: v for f, v in files.items() if 'tools/' not in f}}
            elif not files and re.search(r'POSITIONS\.md', command) and not re.search(r'git (add|commit)|>>|<<', command):
                files = {C + 'POSITIONS.md': None}
            calls.append(dict(id=r['id'], answer=r.get('answer'), ts=r['ts'], text=r['text'], files=files, tokens=share.get(r['id'], 0)))
            if any(part_of(f) != 'other' for f in files):
                last = len(calls)
        elif last and (r['kind'] == 'curator' and r.get('via') != 'page' and len(calls) >= 5 or r['kind'] == 'answer' and r['stop'] != 'tool_use'):
            break
    if not last:
        return None
    calls, parts, guessed = calls[:last], dict.fromkeys(NAMES, 0), set()
    for x in calls:
        by = {}
        for f, v in x['files'].items():
            by[part_of(f)] = by.get(part_of(f), 0) + bytes_of(f, v)
        by = by or {'other': 1}
        for n, size in by.items():
            parts[n] += x['tokens'] * size / sum(by.values())
            if len(by) > 1:
                guessed.add(n)
        x['part'] = '+'.join(by)
    order = [a['id'] for a in answers]
    at = order.index(calls[-1]['answer']) if calls[-1]['answer'] in order else -1
    after = answers[min(at + 1, len(answers) - 1)]
    return dict(id=c[0]['id'], ts=c[0]['ts'], how=c[0]['text'], first=w.size(answers[0]), end=w.size(after), parts=parts, guessed=guessed, calls=calls)


def k(n):
    return '%.0f' % (n / 1000)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('span', nargs='*')
    p.add_argument('--boot')
    p.add_argument('--months', action='store_true')
    p.add_argument('--tsv', action='store_true')
    o = p.parse_args()
    if o.boot:
        b = boot(w.locate(o.boot)[0])
        if not b:
            sys.exit('boots.py: the first turn of this context loads no text of the boot')
        print('%s, %s: %sK at the first answer, %sK at the end' % (w.stamp(b['ts']), b['how'], k(b['first']), k(b['end'])))
        for x in b['calls']:
            print('  %s  +%4sK  %-9s %s' % (x['ts'][11:16], k(x['tokens']), x['part'], x['text'][:90]))
        return
    a, z = (o.span + ['now'])[:2] if o.span else ('2026-09-15', 'now')
    found = [b for b in (boot(c) for c in w.load(a, z)) if b and b['ts'] >= w.span(a)[0]]
    head = ['first', 'end'] + NAMES
    if o.months:
        print('%-22s %6s ' % ('the median of', 'starts') + ''.join('%10s' % h for h in head))
        groups = {}
        for b in found:
            groups.setdefault(b['ts'][:7] + (' 1st half' if int(b['ts'][8:10]) < 16 else ' 2nd half'), []).append(b)
        for g, bs in groups.items():
            print('%-22s %6d ' % (g, len(bs)) + ''.join('%10s' % k(statistics.median(x)) for x in ([b['first'] for b in bs], [b['end'] for b in bs], *([b['parts'][n] for b in bs] for n in NAMES))))
        return
    sep = '\t' if o.tsv else None
    print(sep.join(['start', 'id', 'how'] + head) if sep else '%-17s' % 'start, UTC' + ''.join('%10s' % h for h in head) + '   how it opened, and its ID')
    for b in found:
        cells = [k(b['first']), k(b['end'])] + [('~' if n in b['guessed'] and not sep else '') + k(b['parts'][n]) for n in NAMES]
        print(sep.join([b['ts'][:16], b['id'], b['how']] + cells) if sep else '%-17s' % b['ts'][:16].replace('T', ' ') + ''.join('%10s' % x for x in cells) + '   %s  %s' % (b['how'], b['id']))


if __name__ == '__main__':
    main()
