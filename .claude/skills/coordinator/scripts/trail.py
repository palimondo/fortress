"""trail.py: the raw trail of a file, for a study of how it came to be as it is: how it grew and shrank in git, and between
that what the curator said of it at the time. It judges nothing and reads no report. workbench.py --trail asks it, and a
script can import it:

  commits(path, since, until)   for each commit that changed the file, oldest first: the commit, its time, its first line,
                                the size after it, the entries, the net change, and how much stood in lines that it wrote
                                anew. A file that was moved is followed back to its older paths
  said(w, words, since, until)  the rows of the curator's messages that hold the words; w is the module workbench
  trail(w, path, since, until, words, every)   the two in one text, day by day

An entry is a line that begins a point or a row: "- ", "1. ", or "| 307 |". A commit is shown if it changed the size by more
than 2 percent, or wrote more than a tenth of the file anew at about its size; the others are counted for the day."""
import os
import re
import subprocess

ROOT = '/home/user/fortress'
ENTRY = re.compile(r'^(?:- |\d+\. |\| *\d+ *\|)', re.M)


def git(*args, **more):
    return subprocess.run(['git', '-C', ROOT, *args], capture_output=True, **more).stdout


def commits(path, since=None, until=None):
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
    for commit, at, subject, name in found:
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
        was, before = now, text
    return [r for r in rows if (since is None or r['ts'] >= since) and (until is None or r['ts'] <= until)]


def said(w, words, since, until, base=None):
    found = w.load(since, until, base=base)
    a, b = w.span(since, until)
    return sorted((r for c in found for r in c if r['kind'] == 'curator' and a <= r['ts'] <= b and re.search(words, r['text'], re.I)), key=lambda r: r['ts'])


def trail(w, path, since=None, until='now', words=None, every=False, base=None):
    import datetime
    path = os.path.relpath(os.path.join(ROOT, path), ROOT)
    words = words or r'\b%s\b' % re.escape(os.path.splitext(os.path.basename(path))[0])
    a, b = w.span(since or w.START, until)
    clock = lambda ts: datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')
    number = lambda t: int(datetime.datetime.fromisoformat(t[:19] + '+00:00').timestamp())
    changes = commits(path, number(a) if since else None, number(b))
    if not changes:
        return 'no commit on main changed %s%s\n' % (path, ' then' if since else '')
    days = {}
    for r in changes:
        days.setdefault(clock(r['ts'])[:10], []).append((clock(r['ts']), r))
    talk = said(w, words, since or min(w.START, clock(changes[0]['ts'])[:10]), until, base)
    for r in talk:
        days.setdefault(r['ts'][:10], []).append((r['ts'][:19], r))
    out = ['%s on main: %d commits, %d messages of the curator\'s that hold %s. Times in UTC. Behind a commit: how it changed the size,' % (path, len(changes), len(talk), words),
           'and how many characters stand in lines that it wrote anew. Shown are the large ones (--all: every one).']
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
            out.append('  = %d characters, %d entries%s' % (last['size'], last['entries'], '; smaller commits, not shown: %d' % hidden if hidden else ''))
    return '\n'.join(out) + '\n'
