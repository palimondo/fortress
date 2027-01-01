"""trail.py: the raw trail of a file, for a study of how it came to be as it is: how it grew and shrank in git, and between
that what the curator said of it at the time. It judges nothing and reads no report. workbench.py --trail asks it, and a
script can import it:

  commits(path, since, until, count)   for each commit that changed the file, oldest first: the commit, its time, its first
                                line, the size after it, the entries, the net change, and how much stood in lines that it
                                wrote anew. A file that was moved is followed back to its older paths. The last commit of a
                                day has `numbered`, the size of each entry by its number, and with a pattern `hits`, the lines
                                that hold it
  apart(before, now)            two of these `numbered` held against each other: new, longer, shorter and gone entries
  said(w, words, since, until)  the rows of the curator's messages that hold the words; w is the module workbench
  trail(w, path, since, until, words, every)   the two in one text, day by day
  counted(w, path, pattern, since, until)      a line for each day: the size, the entries, and how many lines hold the pattern

An entry is a line that begins a point or a row: "- ", "1. ", or "| 307 |". A commit is shown if it changed the size by more
than 2 percent, or wrote more than a tenth of the file anew at about its size; the others are counted for the day. Where
most entries have a number, "- F-87" or "| 307 |", the end of a day says how much of its growth came with new entries, and
how much in old ones."""
import datetime
import os
import re
import subprocess

ROOT = '/home/user/fortress'
ENTRY = re.compile(r'^(?:- |\d+\. |\| *\d+ *\|)', re.M)
NUMBER = re.compile(r'(?:- \W*([A-Z]{1,3}-\d+)|\| *(\d+) *\|)')


def git(*args, **more):
    return subprocess.run(['git', '-C', ROOT, *args], capture_output=True, **more).stdout


def clock(ts):
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')


def numbered(text):
    """The entries by their number, each with its characters: from its line to the next entry or heading."""
    sizes, own = {}, None
    for line in text.splitlines():
        found = NUMBER.match(line)
        if found:
            own = found[1] or found[2]
        elif ENTRY.match(line) or line.startswith('#'):
            own = None
        if own:
            sizes[own] = sizes.get(own, 0) + len(line) + 1
    return sizes


def apart(before, now):
    new, gone = [now[x] for x in now if x not in before], [-before[x] for x in before if x not in now]
    both = [now[x] - before[x] for x in now if x in before]
    return [(name, found) for name, found in (('new', new), ('longer', [x for x in both if x > 0]), ('shorter', [x for x in both if x < 0]), ('gone', gone)) if found]


def commits(path, since=None, until=None, count=None):
    log = git('log', '--follow', '--name-status', '--format=@%H%x09%ct%x09%s', 'main', '--', path).decode('utf-8', 'replace')
    found = []
    for piece in re.split(r'(?m)^@(?=[0-9a-f]{40}\t)', log)[1:]:
        head, _, names = piece.partition('\n')
        commit, at, subject = head.split('\t', 2)
        name = [x.split('\t') for x in names.split('\n') if x.strip()]
        found.append((commit, int(at), subject, name[0][-1] if name and name[0][0] != 'D' else None))
    found.reverse()
    texts = git('cat-file', '--batch', input=''.join('%s:%s\n' % (c, p or 'no such path') for c, _, _, p in found).encode())
    place, was, before, rows = 0, {}, '', []
    for i, (commit, at, subject, name) in enumerate(found):
        end = texts.index(b'\n', place)
        head = texts[place:end].split()
        text = ''
        place = end + 1
        if len(head) == 3 and head[1] == b'blob':
            text = texts[place:place + int(head[2])].decode('utf-8', 'replace')
            place += int(head[2]) + 1
        now = {x: len(x) + 1 for x in text.split('\n')}
        anew = min(sum(n for x, n in now.items() if x not in was), sum(n for x, n in was.items() if x not in now))
        rows.append(dict(commit=commit, ts=at, subject=subject, path=name, size=len(text), entries=len(ENTRY.findall(text)), change=len(text) - len(before), anew=anew))
        if i + 1 == len(found) or clock(found[i + 1][1])[:10] != clock(at)[:10]:
            rows[-1].update(numbered=numbered(text), hits=sum(bool(re.search(count, x)) for x in text.split('\n')) if count else None)
        was, before = now, text
    last = {}
    for r in rows:                         # what each day is held against: the end of the day before it, also one before `since`
        if 'numbered' in r:
            r['last'], last = last, r['numbered']
    return [r for r in rows if (since is None or r['ts'] >= since) and (until is None or r['ts'] <= until)]


def said(w, words, since, until, base=None):
    found = w.load(since, until, base=base)
    a, b = w.span(since, until)
    return sorted((r for c in found for r in c if r['kind'] == 'curator' and a <= r['ts'] <= b and re.search(words, r['text'], re.I)), key=lambda r: r['ts'])


def changed(w, path, since, until, count=None):
    path = os.path.relpath(os.path.join(ROOT, path), ROOT)
    a, b = w.span(since or w.START, until)
    number = lambda t: int(datetime.datetime.fromisoformat(t[:19] + '+00:00').timestamp())
    return path, commits(path, number(a) if since else None, number(b), count)


def nothing(path, since):
    return 'no commit on main changed %s%s\n' % (path, ' then' if since else '')


def counted(w, path, pattern, since=None, until='now'):
    path, changes = changed(w, path, since, until, pattern)
    if not changes:
        return nothing(path, since)
    return '%s on main, at the end of each day on which it changed: how many lines hold %s, of how many entries.\n\n' % (path, pattern) + ''.join(
        '%s  %5d of %d, %d characters\n' % (clock(r['ts'])[:10], r['hits'], r['entries'], r['size']) for r in changes if 'hits' in r)


def trail(w, path, since=None, until='now', words=None, every=False, base=None):
    path, changes = changed(w, path, since, until)
    words = words or r'\b%s\b' % re.escape(os.path.splitext(os.path.basename(path))[0])
    if not changes:
        return nothing(path, since)
    days = {}
    for r in changes:
        days.setdefault(clock(r['ts'])[:10], []).append((clock(r['ts']), r))
    talk = said(w, words, since or min(w.START, clock(changes[0]['ts'])[:10]), until, base)
    for r in talk:
        days.setdefault(r['ts'][:10], []).append((r['ts'][:19], r))
    out = ['%s on main: %d commits, %d messages of the curator\'s that hold %s. Times in UTC. Behind a commit: how it changed the size,' % (path, len(changes), len(talk), words),
           'and how many characters stand in lines that it wrote anew. Shown are the large ones (--all: every one). At the end of a day: the',
           'size, and how the entries changed since the day before it, as far as they have numbers.']
    for day in sorted(days):
        out.append('\n' + day)
        last, hidden = None, 0
        for at, r in sorted(days[day], key=lambda x: x[0]):
            if 'commit' not in r:
                out.append('  %s § curator %s %s' % (at[11:16], r['id'], w.short(r['text'])))
                continue
            size = max(r['size'], r['size'] - r['change'])
            last = r
            if every or abs(r['change']) > max(500, size / 50) or r['anew'] > max(500, size / 10):
                out.append('  %s %s %+d, %d anew: %s%s' % (at[11:16], r['commit'][:10], r['change'], r['anew'], r['subject'], '' if r['path'] in (path, None) else ' (as %s)' % r['path']))
            else:
                hidden += 1
        if last:
            before, now = last.get('last') or {}, last.get('numbered') or {}
            moved = apart(before, now) if before and 2 * len(now) > last['entries'] else []
            out.append('  = %d characters, %d entries%s%s' % (last['size'], last['entries'], ''.join('; %d %s %+d' % (len(x), name, sum(x)) for name, x in moved),
                                                              '; smaller commits, not shown: %d' % hidden if hidden else ''))
    return '\n'.join(out) + '\n'
