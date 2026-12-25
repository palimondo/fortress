#!/usr/bin/env python3
"""record.py: the written record of the coordinator as it stood at a moment, out of git, and the life of each line of the held list.

  record.py held DIR          DIR/held.json: every line that ever stood on the held list: when it came, how it read first and last, when and by
                              which commit it went, and the curator's message that it holds

The held list is where the coordinator puts what the curator raised and what is to be taken up later. Its git history is the one place that shows
a thing which was put off and never came up again, since nobody complains of what they have forgotten too.
"""
import bisect
import collections
import datetime
import functools
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/..')
import cuts as C                 # noqa: E402

TOP = os.path.abspath(HERE + '/../../../../../../..')
BASE = 'explorations/coordinator/'
FILES = {'held list': (BASE + 'postmortem-2026-09-19/held-list.md', BASE + 'HELD.md'), 'plan': (BASE + 'PLAN.md',), 'decisions': (BASE + 'POSITIONS.md',), 'review queue': (BASE + 'review-queue.md',), 'boot note': (BASE + 'BOOT.md',),
         'skill': ('.claude/skills/coordinator/SKILL.md',)}
UTC = datetime.timezone.utc


def git(*args, **how):
    return subprocess.run(['git', '-C', TOP, *args], capture_output=True, check=True, **how).stdout


class Record:
    """The files of the record with all their versions on main."""
    def __init__(self, T=None, branch='origin/main'):
        self.T, self.of = T, {}
        for name, paths in FILES.items():
            L = []
            for p in paths:
                for x in git('log', branch, '--format=%H%x09%ct%x09%s', '--', p).decode().splitlines():
                    h, t, s = x.split('\t', 2)
                    L.append((datetime.datetime.fromtimestamp(int(t), UTC).strftime('%Y-%m-%dT%H:%M:%SZ'), h, p, s))
            self.of[name] = sorted(L)
        # all versions in one call of git
        want = sorted({(h, p) for L in self.of.values() for _, h, p, _ in L})
        raw, self.text, at = git('cat-file', '--batch', input=''.join('%s:%s\n' % x for x in want).encode()), {}, 0
        for x in want:
            end = raw.index(b'\n', at)
            head = raw[at:end].split()
            if head[-1] == b'missing':          # the commit that took the file away
                at = end + 1
                continue
            size = int(head[2])
            self.text[x] = raw[end + 1:end + 1 + size].decode('utf-8', 'replace')
            at = end + 2 + size

    def version(self, name, ts):
        """(time, commit, text) of a file as it stood at a moment, or None before its first version."""
        L = self.of[name]
        for k in range(bisect.bisect_right(L, (ts[:19] + 'Z', 'g')) - 1, -1, -1):
            if (L[k][1], L[k][2]) in self.text:
                return L[k][0], L[k][1], self.text[L[k][1], L[k][2]]
        return None

    @functools.lru_cache(None)
    def lines(self, text):
        return [x.strip() for x in re.split(r'\n(?=\s*[-*|#\d])|\n\s*\n', text) if len(x) > 40 and not x.lstrip().startswith(('<!--', '#'))]

    @functools.lru_cache(None)
    def words(self, line):
        T = self.T
        return frozenset(w for w, _, _ in C.B.words_of(line) if len(w) > 3 and T.df[w] > 1 and T.idf(w) > 3.6)

    def near(self, ts, about, most=3, least=14):
        """The lines of the record at a moment that share the most rare words with a matter: [(score, file, line)]."""
        out = []
        for name in FILES:
            v = self.version(name, ts)
            for x in self.lines(v[2]) if v else ():
                s = self.T.over(self.words(x), about) / (1 + len(x) / 1500)
                if s >= least:
                    out.append((s, name, x))
        return sorted(out, key=lambda x: -x[0])[:most]

    def passage(self, line, about, n=330):
        """The part of a line of the record that is nearest to a matter."""
        line = ' '.join(re.sub(r'\*\*|`', '', line).split())
        if len(line) <= n:
            return line
        S = re.split(r'(?<=[.;:?!])\s+', line)
        best = max(range(len(S)), key=lambda k: self.T.over(self.words(S[k]), about) - k / 1000)
        a = b = best
        while len(' '.join(S[a:b + 1])) < n * .7 and (a > 0 or b < len(S) - 1):
            a, b = (a, b + 1) if b < len(S) - 1 else (a - 1, b)
        return ('[...] ' if a else '') + C.cut(' '.join(S[a:b + 1]), n) + (' [...]' if b < len(S) - 1 else '')

    def shown(self, ts, about, most=3):
        """The same as text, for a case."""
        L = self.near(ts, about, most)
        return '\n'.join('  - %s: "%s"' % (name, self.T.clean(self.passage(x, about))) for _, name, x in L) or '  - nothing near it in the held list, the plan, the decisions, the review queue, the boot note or the skill'


STAMP = re.compile(r'^- (?:\*\*)?(?:(\d\d)-(\d\d) )?(\d\d):(\d[\dx])')
plain = lambda x: ' '.join(re.sub(r'[*`"]', '', STAMP.sub('', x)).split())


def life(R):
    """Every line that ever stood on the held list: [{first, last, came, commit, went, gone, subject, changes}]. A line whose wording changed is the
    same if its time is, or if it keeps most of its words."""
    bag = functools.lru_cache(None)(lambda x: frozenset(w for w in re.findall(r'[^\W_]{4,}', plain(x).lower())))
    now, out = {}, []

    def like(a, b):
        A, B = bag(a), bag(b)
        return len(A & B) / max(1, min(len(A), len(B)))
    for ts, h, p, subject in R.of['held list']:
        text = R.text.get((h, p))
        if text is None or p.endswith('held-list.md') and any(x[2].endswith('HELD.md') and x[0] <= ts for x in R.of['held list']):
            continue
        # what is struck through is out of the list
        L = [x.strip() for x in re.findall(r'^- .*(?:\n(?!- |#|\n).*)*', text, re.M) if len(x) > 40]
        new, old = [x for x in dict.fromkeys(L) if x not in now], [x for x in now if x not in set(L)]
        for x in new:
            m = STAMP.match(x)
            same = [y for y in old if (m and STAMP.match(y) and STAMP.match(y).group(3, 4) == m.group(3, 4) and like(x, y) > .3) or like(x, y) > .7]
            if same:
                y = max(same, key=lambda y: like(x, y))
                old.remove(y)
                e = now.pop(y)
                e['last'], e['changes'] = x, e['changes'] + 1
            else:
                e = dict(first=x, last=x, came=ts, commit=h[:10], went=None, gone=None, subject=None, changes=0)
                out.append(e)
            now[x] = e
        for y in old:
            e = now.pop(y)
            e.update(went=ts, gone=h[:10], subject=subject)
    return out


def tied(T, L, words):
    """Beside each line the curator's message that it holds: the one of its minute, or of its ten minutes ("06:1x"), if it shares rare words with
    it, or else the one of the days before that shares most. words(text): its rare words. What a reader said of a message counts with its own
    words, since the dictation garbles some."""
    his = sorted((t.ts, t.id) for t in T.M.text.values() if t.who == 'curator')
    said = functools.lru_cache(None)(lambda i: words(' '.join([T.M.text[i].text, *(T.M.gloss(p) or '' for p in T.M.by[i])])))
    for e in L:
        m, e['id'], about = STAMP.match(e['first']), None, words(e['first'])
        for days in range(0, 4) if m else ():
            day = (datetime.datetime.fromisoformat(e['came'][:10]) - datetime.timedelta(days)).strftime('%Y-%m-%d')
            if m[1] and day[5:] != '%s-%s' % (m[1], m[2]):
                continue
            some = [i for ts, i in his if ts.startswith('%sT%s:%s' % (day, m[3], m[4].rstrip('x'))) and ts <= e['came']]
            best = max(some, key=lambda i: T.over(said(i), about), default=None)
            if best and T.over(said(best), about) >= 9:
                e['id'] = best
                break
        if not e['id']:
            k = bisect.bisect_right(his, (e['came'], 'g'))
            some = [i for ts, i in his[max(0, k - 200):k] if T.since(ts, e['came']) < 3 * 86400]
            best = max(some, key=lambda i: T.over(said(i), about), default=None)
            e['id'] = best if best and T.over(said(best), about) >= 20 else None
    return L


if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] != 'held':
        sys.exit(__doc__)
    T = C.Talk()
    R = Record(T)
    L = tied(T, life(R), R.words)
    os.makedirs(sys.argv[2], exist_ok=True)
    with open(sys.argv[2] + '/held.json', 'w') as f:
        json.dump(L, f, indent=1, ensure_ascii=False)
    print(len(L), 'lines;', sum(e['went'] is None for e in L), 'still there;', sum(bool(e['id']) for e in L), 'with a message of the curator\'s;', collections.Counter(e['came'][:7] for e in L))
