#!/usr/bin/env python3
"""Drives ledger.py split for one prepared row of the night's splits, so that
the repoint judged before the earlier splits landed still applies after them.

The split command numbers a new part max + 1 at the moment it writes, and a
repoint file names each citation by FILE:LINE and its target by number. Both
move as the night's splits land one after another: each split adds rows to
the ledger, and the numbers taken before it no longer hold. So the repoint
reader writes a draft with labels, and this script turns it into the repoint
file just before the split runs.

The row's folder, tmp/overnight/splits/N/ (OVERNIGHT_TMP overrides tmp/overnight/):
  kept.row        the line that row N keeps (its # cell N or ?)
  new-1.row ...   each new part's line (# cell ?), numbered in this order
  repoint.draft   written by `draft`, judged by the repoint reader: each
                  citation as `FILE:LINE keep N` or `FILE:LINE NEW1` (NEW2, ...:
                  the part of new-1.row, new-2.row, ...), each under the
                  `# ...` line that quotes it
  section.txt     optional: the title of the section the new parts go to
                  (ledger.py split --section), when not row N's
  repoint.txt     written by `resolve`: the draft with the numbers of now
  REFUSED, APPLIED  written by `run`: why the row was not split; or the new
                  numbers and the commit

usage: split-row.py draft N     run the split's dry run on the tree as it is now
                                and write repoint.draft, every citation `keep N`
       split-row.py resolve N   map the draft onto the split's dry run now,
                                print what moved, write repoint.txt; write nothing
                                in the tree
       split-row.py apply N     resolve, then run ledger.py split with repoint.txt
       split-row.py run first7|rest
                                for each row of the seven, or every other row
                                folder in row order, that holds WRITTEN and
                                REPOINTED and neither REJECTED nor APPLIED:
                                apply it, run ledger.py check and record.py
                                check, then commit exactly the paths that the
                                split changed and push main; on a refusal or a
                                failed check, restore those paths, write REFUSED
                                (and, when the citations moved, remove REPOINTED,
                                so that the row is repointed again), and go on.
                                It stops (exit 3) if main holds another
                                worker's unpushed commit for three minutes, or
                                a push is refused. Prints one line per row.

A citation whose line moved is found again by the same quoted line in the same
file. If a citation of the draft is not found again, or the dry run lists one
that the draft lacks (an earlier split rewrote or added it), resolve and apply
refuse, and the row is repointed again. Exit 0 on success, 1 on a refusal, and
2 on a usage error or a dry run whose form this script does not read.
"""
import collections, os, re, subprocess, sys

ROOT = os.environ.get('FORTRESS_ROOT', '/home/user/fortress')
TMP = os.environ.get('OVERNIGHT_TMP', '/home/user/fortress/tmp/overnight/')
LEDGER = os.path.join(ROOT, 'explorations/coordinator/tools/ledger.py')
HEAD = re.compile(r'^# ledger\.py split (\d+): row \d+ keeps the line of .*?; (R-\d+(?:, R-\d+)*) new, from ')
WHERE = re.compile(r'^(\S+:\d+)\s+(keep\s+(?:R-)?(\d+)|(NEW\d+)|(?:R-)?(\d+))\s*$')


class Refused(Exception):
    pass


def folder(n):
    return os.path.join(TMP, 'splits', str(n))


FIRST7 = [30, 343, 675, 854, 1036, 202, 529]
FOOTER = ('Co-Authored-By: Claude <noreply@anthropic.com>\n'
          'Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB')
RECORD = {'explorations/fortress-gap-ledger.md', 'explorations/fortress-gap-ledger-history.md',
          'explorations/coordinator/FACTS.md', 'explorations/coordinator/FACTS-history.md',
          'explorations/coordinator/POSITIONS.md', 'explorations/coordinator/POSITIONS-history.md'}
PUSH = ['git', 'push', '--atomic', 'origin', 'main', 'main:claude/worker-brief-fable-vnnuv8', 'main:blinded-fable']


def parts(n):
    d = folder(n)
    news = sorted((f for f in os.listdir(d) if re.fullmatch(r'new-\d+\.row', f)), key=lambda f: int(f[4:-4]))
    if not os.path.exists(os.path.join(d, 'kept.row')) or not news:
        raise SystemExit('split-row: %s needs kept.row and new-1.row (new-2.row, ...)' % d)
    return os.path.join(d, 'kept.row'), [os.path.join(d, f) for f in news]


def section(n):
    p = os.path.join(folder(n), 'section.txt')
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as f:
        return ['--section', f.read().strip()]


def dry_run(n):
    kept, news = parts(n)
    p = subprocess.run(['python3', LEDGER, 'split', str(n), kept] + news + section(n) + ['--dry-run'],
                       cwd=ROOT, capture_output=True, text=True)
    if p.returncode != 0:
        raise Refused('the dry run refuses: ' + (p.stderr or p.stdout).strip())
    lines = p.stdout.split('\n')
    m = HEAD.match(lines[0]) if lines else None
    if not m:
        print('split-row: the dry run\'s first line is not in the form this script reads:\n' + lines[0], file=sys.stderr)
        sys.exit(2)
    numbers = m.group(2).split(', ')
    if len(numbers) != len(news):
        print('split-row: %d new numbers for %d new files' % (len(numbers), len(news)), file=sys.stderr)
        sys.exit(2)
    return p.stdout, numbers, entries(lines)


def entries(lines):
    """[(quote, where, target)] of a repoint file or a dry run, in order; quote is the # line above it."""
    out, quote = [], None
    for ln in lines:
        s = ln.strip()
        if not s:
            continue
        if s.startswith('#'):
            quote = s
            continue
        m = WHERE.match(s)
        if not m:
            raise Refused('not `FILE:LINE keep N` or `FILE:LINE NEWk`: ' + s[:120])
        target = 'keep' if m.group(2).startswith('keep') else m.group(4) or m.group(5)
        out.append((quote, m.group(1), target))
        quote = None
    return out


def resolve(n):
    path = os.path.join(folder(n), 'repoint.draft')
    with open(path, encoding='utf-8') as f:
        draft = entries(f.read().split('\n'))
    _, numbers, now = dry_run(n)
    label = {'NEW%d' % (i + 1): x for i, x in enumerate(numbers)}
    bad = [t for q, w, t in draft if t != 'keep' and t not in label]
    if bad:
        raise Refused('targets that are neither keep nor NEW1..NEW%d: %s' % (len(numbers), ', '.join(sorted(set(bad)))))
    now_at = {w: q for q, w, t in now}
    free = collections.defaultdict(list)          # (file, quote) -> places now not yet taken
    for q, w, t in now:
        free[(w.rpartition(':')[0], q)].append(w)
    taken, out, moved, lost = set(), [], [], []
    for q, w, t in draft:
        if now_at.get(w) == q and w not in taken:
            at = w
        else:
            cands = [x for x in free[(w.rpartition(':')[0], q)] if x not in taken]
            if len(cands) != 1:
                lost.append(w)
                continue
            at = cands[0]
            moved.append('%s -> %s' % (w, at))
        taken.add(at)
        out.append((now_at[at], at, t))
    extra = [w for q, w, t in now if w not in taken]
    if lost or extra:
        raise Refused('the citations moved since the draft: not found again %s; not in the draft %s; repoint the row again'
                      % (', '.join(lost) or 'none', ', '.join(extra) or 'none'))
    text = ['# split-row.py resolve %d: NEW1.. = %s' % (n, ', '.join(numbers))]
    for q, w, t in out:
        text += [q or '#', '%s %s' % (w, 'keep %d' % n if t == 'keep' else label[t][2:] if t.startswith('NEW') else t)]
    with open(os.path.join(folder(n), 'repoint.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(text) + '\n')
    for x in moved:
        print('moved: ' + x)
    print('row %d: %d citations; new parts %s; repoint.txt written' % (n, len(out), ', '.join(numbers)))


def git(*args):
    return subprocess.run(['git', '-C', ROOT] + list(args), capture_output=True, text=True)


def dirty():
    return {ln[3:] for ln in git('status', '--porcelain', '-uno').stdout.split('\n') if ln.strip()}


def mark(n, name, text):
    with open(os.path.join(folder(n), name), 'w', encoding='utf-8') as f:
        f.write(text.rstrip('\n') + '\n')


def push(own):
    import time
    for _ in range(10):
        ahead = [h for h in git('log', '--format=%H', 'origin/main..main').stdout.split() if h]
        if all(h in own for h in ahead):
            p = subprocess.run(PUSH, cwd=ROOT, capture_output=True, text=True)
            if p.returncode != 0:
                raise SystemExit('split-row: the push is refused, nothing more pushed:\n' + (p.stderr or p.stdout))
            return
        time.sleep(20)
    raise SystemExit('split-row: main holds another worker\'s unpushed commit for three minutes; stopped')


def run(which):
    if which == 'first7':
        rows = FIRST7
    else:
        rows = sorted(int(d) for d in os.listdir(os.path.join(TMP, 'splits')) if d.isdigit() and int(d) not in FIRST7)
    own = set()
    for n in rows:
        d = folder(n)
        has = lambda m: os.path.exists(os.path.join(d, m))
        if not os.path.isdir(d) or not has('WRITTEN') or not has('REPOINTED') or has('REJECTED') or has('APPLIED'):
            why = 'no folder' if not os.path.isdir(d) else 'APPLIED already' if has('APPLIED') else 'REJECTED' if has('REJECTED') \
                else 'not WRITTEN' if not has('WRITTEN') else 'not REPOINTED'
            print('row %d: skipped, %s' % (n, why))
            continue
        if os.path.exists(os.path.join(d, 'REFUSED')):
            os.unlink(os.path.join(d, 'REFUSED'))
        before = dirty()
        try:
            resolve(n)
        except Refused as e:
            mark(n, 'REFUSED', str(e))
            if 'moved since the draft' in str(e):
                os.unlink(os.path.join(d, 'REPOINTED'))
            print('row %d: refused, %s' % (n, str(e)[:300]))
            continue
        with open(os.path.join(d, 'repoint.txt'), encoding='utf-8') as f:
            named = {w.rpartition(':')[0] for q, w, t in entries(f.read().split('\n'))}
        busy = sorted((named | RECORD) & before)
        if busy:
            mark(n, 'REFUSED', 'another worker has uncommitted edits in ' + ', '.join(busy) + '; run again later')
            print('row %d: refused, busy: %s' % (n, ', '.join(busy)))
            continue
        kept, news = parts(n)
        p = subprocess.run(['python3', LEDGER, 'split', str(n), kept] + news + section(n) +
                           ['--repoint', os.path.join(d, 'repoint.txt')], cwd=ROOT, capture_output=True, text=True)
        changed = sorted(dirty() - before)
        fail = None
        if p.returncode != 0:
            fail = 'ledger.py split refuses: ' + (p.stderr or p.stdout).strip()
        else:
            for cmd in (['python3', LEDGER, 'check'], ['python3', os.path.join(ROOT, 'explorations/coordinator/tools/record.py'), 'check']):
                c = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
                if c.returncode != 0:
                    fail = '%s fails after the split: %s' % (' '.join(cmd[1:]), (c.stdout + c.stderr).strip()[-600:])
                    break
        if fail:
            if changed:
                git('checkout', '--', *changed)
            mark(n, 'REFUSED', fail)
            print('row %d: refused, %s' % (n, fail[:300]))
            continue
        m = re.search(r'split; (R-\d+(?:, R-\d+)*) new', p.stdout)
        new = m.group(1) if m else '?'
        msg = 'Ledger: split R-%d into R-%d, %s (one defect per row)\n\n%s\n' % (n, n, new, FOOTER)
        a = git('add', '--', *changed)
        c = git('commit', '-q', '-m', msg, '--', *changed)
        if a.returncode != 0 or c.returncode != 0:
            raise SystemExit('split-row: the commit of row %d failed, stopped: %s%s' % (n, a.stderr, c.stderr))
        h = git('rev-parse', 'HEAD').stdout.strip()
        own.add(h)
        mark(n, 'APPLIED', 'R-%d into R-%d, %s\ncommit %s\npaths %s\n%s' % (n, n, new, h, ' '.join(changed), p.stdout.strip()))
        if os.environ.get('SPLIT_NO_PUSH') != '1':
            push(own)
        print('row %d: applied, R-%d and %s, %s' % (n, n, new, h[:9]))
    return 0


def main(argv):
    if len(argv) == 2 and argv[0] == 'run' and argv[1] in ('first7', 'rest'):
        return run(argv[1])
    if len(argv) != 2 or argv[0] not in ('draft', 'resolve', 'apply') or not argv[1].isdigit():
        print(__doc__, file=sys.stderr)
        return 2
    what, n = argv[0], int(argv[1])
    try:
        if what == 'draft':
            out, numbers, _ = dry_run(n)
            with open(os.path.join(folder(n), 'repoint.draft'), 'w', encoding='utf-8') as f:
                f.write('# Targets: keep %d, or NEW1 (new-1.row) to NEW%d.\n' % (n, len(numbers)) + out)
            print('row %d: repoint.draft written, %d citations' % (n, len(entries(out.split('\n')))))
            return 0
        resolve(n)
        if what == 'apply':
            kept, news = parts(n)
            p = subprocess.run(['python3', LEDGER, 'split', str(n), kept] + news + section(n) +
                               ['--repoint', os.path.join(folder(n), 'repoint.txt')], cwd=ROOT, capture_output=True, text=True)
            sys.stdout.write(p.stdout)
            if p.returncode != 0:
                raise Refused('ledger.py split refuses: ' + (p.stderr or p.stdout).strip())
        return 0
    except Refused as e:
        print('REFUSED row %d: %s' % (n, e))
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
