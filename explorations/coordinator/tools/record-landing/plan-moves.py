#!/usr/bin/env python3
"""plan-moves.py --root WT --base AT [--stale-at REV] [--since BASE]: check that every line taken out of PLAN.md went to PLAN-history.md word for word, that PLAN.md holds no finished line, and list the PLAN lines that look stale.

A line taken out is a line of PLAN.md at AT, the commit that the worktree WT was made at, that the working
PLAN.md no longer holds, as a whole line: a line moved, cut to a pointer, or changed. Each must stand among
the lines that the working PLAN-history.md gained since AT, as many times as it went. PLAN-history.md only
gains: a line that it lost is a failure too. Blank lines are not counted.

Then the finished lines: each line of the working PLAN.md that the record shows done, one `DONE` line each with
its kind, read against the working review queue and the working gap ledger. Each is a failure, since a landing
leaves no finished line in PLAN (routing.md, "How each home changes"):
  landed    a batch's line in the landed form, ``- **Climb batch N**, phase P's ... batch, landed DATE at `C` ``: a
            landing writes that line into PLAN-history.md under its heading, where the revival page's script reads
            it, and PLAN keeps no landed batch's line
  settled   a list line (`- ` or `N. `) whose own pointer, a sentence "Review-queue item 296.", names items that
            are each settled in part (a), review-queue-history.md, whether or not a cleanup marked them in place, and that names
            no item open in (b) or (c)
  empty     a heading under "Off the path, parked" with no list line left under it: the heading and its list's
            head go
Prints the counts, the headings that PLAN-history.md gained, each failure, and each DONE line; exit 1 on any.

Then, for information only (they never fail), the PLAN lines to look at, one `LOOK` line each with its
reason, read against the working review queue and the history of AT:
  list      a list line that names three or more items, some of them settled; or one that ties its items
            to a list of the queue's head (the queue's "Before the switch-over") and does not name the same items
  finding   a line `- Climb batch N's review, finding M ...` whose finding a commit in the history of AT
            names (`batch-N-review.md, finding M`, or "climb batch N's finding M"), where that commit
            changes a file outside the record: a half of the line may be built
  rows      with --since BASE, the batch's base: a list line whose gap-ledger rows are all closed (FIXED,
            DUPLICATE or RETIRED), one of them closed since BASE, and that names no open review-queue item: built,
            unless the line holds a step still owed, which then names its own home
With --stale-at REV, it reads PLAN.md, the review queue and the ledger at REV, and the history of REV, prints
only the DONE and LOOK lines, and exits 0: evidence.py gives them to the sorter in plan.md.
"""
import argparse
import collections
import os
import re
import subprocess
import sys
import tempfile

ap = argparse.ArgumentParser()
ap.add_argument('--root', required=True)
ap.add_argument('--base', required=True)
ap.add_argument('--stale-at')
ap.add_argument('--since')
a = ap.parse_args()
D = 'explorations/coordinator/'
LEDGER = 'explorations/fortress-gap-ledger.md'
LEDGER_PY = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ledger.py')


def at(rel, rev=None, may_lack=False):
    rev = rev or a.base
    r = subprocess.run(['git', '-C', a.root, 'show', '%s:%s' % (rev, D + rel)], capture_output=True, text=True)
    if r.returncode and may_lack:
        return []
    if r.returncode:
        sys.exit('plan-moves.py: no %s at %s' % (rel, rev))
    return r.stdout.split('\n')


def now(rel):
    with open(os.path.join(a.root, D + rel), encoding='utf-8') as f:
        return f.read().split('\n')


def ledger_status(rev=None):
    """{row number: status} of the gap ledger at rev, or of the working ledger."""
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(a.root, LEDGER)
        if rev:
            r = subprocess.run(['git', '-C', a.root, 'show', '%s:%s' % (rev, LEDGER)], capture_output=True, text=True)
            if r.returncode:
                sys.exit('plan-moves.py: no %s at %s' % (LEDGER, rev))
            path = os.path.join(d, 'ledger.md')
            with open(path, 'w', encoding='utf-8') as f:
                f.write(r.stdout)
        r = subprocess.run(['python3', LEDGER_PY, 'heads', '--root', a.root, '--ledger', path], capture_output=True, text=True)
        if r.returncode:
            sys.exit('plan-moves.py: ledger.py heads failed: %s' % r.stderr.strip())
    out = {}
    for ln in r.stdout.split('\n'):
        p = ln.split('\t')
        if len(p) > 1 and p[0].isdigit():
            out[int(p[0])] = p[1]
    return out


# ---------------------------------------------------------------- reading a PLAN line

ITEM_HEAD = re.compile(r'[Rr]eview-queue items? ')
NUMBER = re.compile(r'\d+')
OPEN_PAREN = re.compile(r'\s*\(')
SEPARATOR = re.compile(r'(?:,\s*|,? and |,? or )(?=\d)')
HEAD_LIST = re.compile(r'\*\*([^*]+?):\*\*\s*(\d[\d,\s]*)')
FINDING_LINE = re.compile(r"\s*- [Cc]limb batch (\w+)'s review, finding (\d+)\b")
LIST_LINE = re.compile(r'\s*(?:- |\d+\. )')
LANDED_LINE = re.compile(r"\s*- \*\*Climb batch \S+\*\*, phase \d+'s \w+ batch, landed \d{4}-\d{2}-\d{2} at `[0-9a-f]{7,40}`")
ROW = re.compile(r'\bR-(\d+)\b')
CLOSED = ('FIXED', 'DUPLICATE', 'RETIRED')
RECORD = re.compile(r'explorations/(coordinator/(PLAN|PLAN-history|review-queue|review-queue-history|INDEX|FACTS|POSITIONS|FACTS-history|POSITIONS-history|BOOT|HELD)\.md$|reviews/|fortress-gap-ledger)')


def items(ln):
    """(every review-queue item that the line names, the items of its own pointers): the numbers after "review-queue
    item(s)", read past a parenthesis after a number, as in "items 153 (closed at the cleanup of 2026-11-05:
    coordinator), 224 and 246"; an own pointer opens the line or a sentence."""
    every, own = [], []
    for m in ITEM_HEAD.finditer(ln):
        nums, i = [], m.end()
        while True:
            n = NUMBER.match(ln, i)
            if not n:
                break
            nums.append(int(n.group(0)))
            i = n.end()
            p = OPEN_PAREN.match(ln, i)
            if p:
                depth, j = 0, p.end() - 1
                while j < len(ln):
                    depth += {'(': 1, ')': -1}.get(ln[j], 0)
                    if depth == 0:
                        break
                    j += 1
                i = j + 1
            s = SEPARATOR.match(ln, i)
            if not s:
                break
            i = s.end()
        every += nums
        if re.search(r'^\s*(- |\d+\. )$', ln[:m.start()]) or (ln[m.start()] == 'R' and re.search(r'[.;]\s+$', ln[:m.start()])):
            own += nums
    return every, own


def queue_sets(lines):
    """(open, settled, heads) of the queue with its history: the item numbers open in (b) and (c), those settled in (a) and open nowhere,
    and each list of the queue's head that names its items by number, {label in lower case: numbers}."""
    part, opened, settled, heads = None, set(), set(), {}
    for ln in lines:
        if ln.startswith('## '):
            m = re.match(r'## \((\w)\)', ln)
            part = m.group(1) if m else ('after' if part else None)
            continue
        if part in ('b', 'c'):
            m = re.match(r'(\d+)\. ', ln)
            if m:
                opened.add(int(m.group(1)))
        elif part == 'a':
            m = re.match(r'- \*\*(?:Items? )?(\d+)[,.]', ln)
            if m:
                settled.add(int(m.group(1)))
        elif part is None:
            for m in HEAD_LIST.finditer(ln):
                heads[m.group(1).strip().lower()] = {int(x) for x in re.findall(r'\d+', m.group(2))}
    return opened, settled - opened, heads


def findings_built(rev):
    """{(batch, finding): [(hash, subject)]}: the review findings that a commit in rev's history names,
    for each commit that changes a file outside the record."""
    r = subprocess.run(['git', '-C', a.root, 'log', '--format=%x00%h%x01%s%x01%B%x01', '--name-only', rev],
                       capture_output=True, text=True)
    out = collections.defaultdict(list)
    for chunk in r.stdout.split('\x00')[1:]:
        h, s, body, files = chunk.split('\x01', 3)
        if not [f for f in files.split('\n') if f.strip() and not RECORD.match(f.strip())]:
            continue
        msg = s + '\n' + body
        named = set()
        for m in re.finditer(r'batch-(\w+)-review\.md,? findings? (\d+(?:(?:,\s*|,? and )\d+)*)', msg):
            named.update((m.group(1).lower(), int(n)) for n in re.findall(r'\d+', m.group(2)))
        for m in re.finditer(r"[Cc]limb batch (\w+)'s (?:review, |post-batch review, )?findings? (\d+(?:(?:,\s*|,? and )\d+)*)", msg):
            named.update((m.group(1).lower(), int(n)) for n in re.findall(r'\d+', m.group(2)))
        for k in named:
            out[k].append((h, s))
    return out


def headings(plan):
    """Each line's (h2, h3), by line number from 1."""
    out, h2, h3 = {}, None, None
    for i, ln in enumerate(plan, 1):
        if ln.startswith('## '):
            h2, h3 = ln[3:].strip(), None
        elif ln.startswith('### '):
            h3 = ln[4:].strip()
        out[i] = (h2, h3)
    return out


# ---------------------------------------------------------------- the finished lines

def done(plan, queue, status):
    """The DONE lines of PLAN: those that the record shows finished."""
    opened, settled, _ = queue_sets(queue)
    where = headings(plan)
    out = []
    for i, ln in enumerate(plan, 1):
        h2, h3 = where[i]
        if ln.startswith('#') or not LIST_LINE.match(ln):
            continue
        why = None
        every, own = items(ln)
        open_items = sorted({n for n in every if n in opened})
        if LANDED_LINE.match(ln):
            why = 'landed: a batch\'s line in the landed form; it goes to PLAN-history.md under its landing'
        elif own and all(n in settled for n in own) and not open_items:
            why = 'settled: its own review-queue item is in (a): %s' % ', '.join(map(str, sorted(set(own))))
        if why:
            out.append('DONE PLAN.md:%d, under "%s": %s. The line: %s' % (i, h3 or h2, why, ln.strip()[:160]))
    for i, ln in enumerate(plan, 1):   # a parked heading with no list line left under it
        if not ln.startswith('### ') or where[i][0] != 'Off the path, parked':
            continue
        body = []
        for nxt in plan[i:]:
            if nxt.startswith('#'):
                break
            body.append(nxt)
        if not any(LIST_LINE.match(x) for x in body):
            out.append('DONE PLAN.md:%d, under "Off the path, parked": empty: no list line is left under it, so the heading '
                       'and its list\'s head go. The line: %s' % (i, ln.strip()[:160]))
    return out


# ---------------------------------------------------------------- the PLAN lines to look at

def stale(plan, queue, rev, status=None, before=None):
    """The LOOK lines of PLAN's lines against the queue and the history of rev; with the ledger's statuses now and at
    --since, also each line whose rows are all closed, one of them since then."""
    opened, settled, heads = queue_sets(queue)
    built = findings_built(rev)
    where = headings(plan)
    out = []
    for i, ln in enumerate(plan, 1):
        h2, h3 = where[i]
        if ln.startswith('#') or not ln.lstrip().startswith('- '):
            continue
        why = []
        every, own = items(ln)
        s = sorted({n for n in every if n in settled})
        if not (own and all(n in settled for n in own)) and s and len(set(every)) >= 3:
            why.append('list: it names items in (a) among open ones: %s' % ', '.join(map(str, s)))
        q = re.search(r"the queue's \"([^\"]+)\"", ln)
        if q and q.group(1).strip().lower() in heads:
            want, got = heads[q.group(1).strip().lower()], set(every)
            if want != got:
                diff = (['it names %s, which the queue\'s list does not' % ', '.join(map(str, sorted(got - want)))] if got - want else []) + \
                       (['it lacks %s, which the queue\'s list holds' % ', '.join(map(str, sorted(want - got)))] if want - got else [])
                why.append('list: against the queue\'s "%s", %s' % (q.group(1), ', and '.join(diff)))
        rows = sorted({int(x) for x in ROW.findall(ln)})
        if status is not None and rows and all(status.get(r) in CLOSED for r in rows) and not (set(every) & opened):
            new = [r for r in rows if before.get(r) not in CLOSED]
            if new:
                why.append('rows: every row it names is closed, %s since %s: built, unless the line holds a step still owed'
                           % (', '.join('R-%d' % r for r in new), a.since))
        f = FINDING_LINE.match(ln)
        if f and (f.group(1).lower(), int(f.group(2))) in built:
            cs = built[(f.group(1).lower(), int(f.group(2)))]
            why.append('finding: %s names this finding: %s' % ('a commit' if len(cs) == 1 else '%d commits' % len(cs),
                                                               '; '.join('%s "%s"' % (h, sub[:90]) for h, sub in cs[:3])))
        if why:
            out.append('LOOK PLAN.md:%d, under "%s": %s. The line: %s' % (i, h3 or h2, '; '.join(why), ln.strip()[:160]))
    return out


if a.stale_at:
    plan, queue = at('PLAN.md', a.stale_at), at('review-queue.md', a.stale_at) + at('review-queue-history.md', a.stale_at, True)
    status = ledger_status(a.stale_at)
    found = done(plan, queue, status) + stale(plan, queue, a.stale_at, *((status, ledger_status(a.since)) if a.since else ()))
    print('\n'.join(found) if found else 'None.')
    sys.exit(0)

# ---------------------------------------------------------------- the moves, word for word

plan0, plan1 = at('PLAN.md'), now('PLAN.md')
hist0, hist1 = collections.Counter(at('PLAN-history.md')), collections.Counter(now('PLAN-history.md'))
out = [l for l in (collections.Counter(plan0) - collections.Counter(plan1)).elements() if l.strip()]
gained = hist1 - hist0
lost = [l for l in (hist0 - hist1).elements() if l.strip()]
first = {}
for i, l in enumerate(plan0, 1):
    first.setdefault(l, i)
missing = []
for l in out:
    if gained[l] > 0:
        gained[l] -= 1
    else:
        missing.append(l)
heads = [l for l in (hist1 - hist0).elements() if l.startswith('#')]
print('plan-moves: %d lines taken out of PLAN.md; PLAN-history.md gained %d lines, under %d headings' % (
    len(out), sum(1 for l in (hist1 - hist0).elements() if l.strip()), len(heads)))
for h in heads:
    print('  gained heading: %s' % h)
for l in missing:
    print('FAIL not in PLAN-history.md word for word: PLAN.md:%d at %s: %s' % (first.get(l, 0), a.base, l[:160]))
for l in lost:
    print('FAIL PLAN-history.md lost a line: %s' % l[:160])
queue = now('review-queue.md') + now('review-queue-history.md')
status = ledger_status()
dones = done(plan1, queue, status)
for l in dones:
    print(l)
looks = stale(plan1, queue, a.base, *((status, ledger_status(a.since)) if a.since else ()))
for l in looks:
    print(l)
bad = len(missing) + len(lost) + len(dones)
print('plan-moves: %s; %d finished lines left in PLAN; %d PLAN lines to look at' % (
    'pass' if not bad else '%d failures' % bad, len(dones), len(looks)))
sys.exit(1 if bad else 0)
