#!/usr/bin/env python3
"""batches.py: what was changed in Fortress since August 2026, from a batch down to the sources. It reads the lens in lens/ and the gap ledger, and
changes nothing.

  batches.py                         the batches in the order of their landing, a line each: what each was about
  batches.py 31                      a batch: what it was for, what came of it, each rung with its changes, where to read on
  batches.py 31/F                    a rung: each change in full, its files with the methods, the rows that it closed and opened, facts, decisions,
                                     the earlier work that it mends, replaces or finishes, and what later came back to it
  batches.py --parts [PART]          the shortest form: what changed in each part of Fortress, month by month, in a few lines with their rungs
  batches.py --list FILTER ...       the changes that fit all filters, a line each, by batch
  batches.py --file NAME [--in M]    who changed a file, or in it the methods that fit the pattern M, and why each time
  batches.py --ties [mends]          what repaired, replaced or finished an earlier change of ours, as the sources say it: mends, replaces, finishes.
                                     The filters below hold too. A rung (31/F) also shows whose lines it rewrote, by git
  batches.py --row R-1796 | --entry P-204 | --commit HASH      from an entry of the record, or a commit, to its rung

FILTER: words, as a pattern over a change's sentences, topics, files and methods ("numeral", "getter|setter"); --part PART; --topic TOPIC;
--effect EFFECT; --seen walk|compiled|both; --from 2026-10 and --to 2026-11, days or months; --batch 40 or 39-41. With them:
  --long      each change with its full sentences          --by topic|part|effect|month    grouped so, in place of by batch
  --count     only how many, by part and month
A PART is one of: front end, interpreter, checker, code generator, run time, library, prelude, specification, tests, tools, model program.
A change lies in the parts of the files that carry it. "+b7b5b0c02b" is a commit that no rung brought.
"""
import argparse, collections, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from join import HERE, LENS, NAMES, REPO, X, part                         # noqa: E402

LEDGER = X + 'fortress-gap-ledger.md'
MARK = {'runs': 'runs now', 'refused': 'refused now', 'answer': 'other answer', 'message': 'message', 'accepted': 'checker accepts', 'new': 'new', 'gone': 'gone', 'faster': 'faster', 'inside': 'inside', 'text': 'text', 'work': 'tools'}
PAGE = 90


def key(b):
    m = re.match(r'(\d+(?:\.\d+)?)(\w*)', b)
    return (float(m[1]), m[2]) if m else (-1, b)


class Lens:
    def __init__(self):
        self.D = [json.load(open(LENS + f)) for f in sorted(os.listdir(LENS)) if f.endswith('.json') and f not in ('parts.json', 'faults.json')]
        self.U = {}                                                       # unit -> (its record, its batch)
        for d in self.D:
            for u in d['units']:
                self.U[u['unit']] = (u, d)
        first = lambda d: min([u['date'] for u in d['units'] if u['date'] and '/' in u['unit']] or [u['date'] for u in d['units'] if u['date']] or ['9'])
        self.D.sort(key=lambda d: (first(d), key(d['batch'])))
        self.B = {d['batch']: d for d in self.D}
        self.first = first
        self.of = {h[:9]: u['unit'] for u, d in self.U.values() for h in u['commits']}
        self._rows = None

    def over(self, u, most=6):
        """Whose lines a unit deleted or rewrote, by git blame: "46/A 126, 41/C 55"."""
        n = collections.Counter()
        for h, k in u.get('over', {}).items():
            n[self.of.get(h[:9], h)] += k
        return ', '.join('%s %d' % x for x in n.most_common(most))

    # ---- the changes, each with the unit and the parts in which it lies
    def changes(self):
        for d in self.D:
            for u in d['units']:
                files = {os.path.basename(p): p for p in reversed(list(u['files']))}
                L = u['changes'] or ([dict(short=u['title'], since=u['title'], effect='work', seen='none', where=[], topics=[], rows=[], earlier=[], unread=True)] if u['commits'] else [])
                for c in L:
                    at = [files[w['file']] for w in c['where'] if w['file'] in files]
                    P = list(dict.fromkeys(map(part, at))) or (['tests'] if u['tests'] and not u['files'] else list(dict.fromkeys(map(part, u['files'])))[:1] or ['tools'])
                    yield dict(c, unit=u['unit'], u=u, batch=d['batch'], date=u['date'], parts=P)

    def within(self, b, wanted):
        """Whether a batch is the one wanted, or lies in a stretch such as 39-41, whose last number takes its later runs in."""
        if not wanted or b == wanted:
            return True
        lo, _, hi = wanted.partition('-')
        return bool(hi) and wanted not in self.B and key(lo) <= key(b) and key(b)[0] <= key(hi)[0]

    def faults(self):
        """[(the unit that closed a row, its batch, whose units wrote the row's faulty lines, the row)], from lens/faults.json, by date."""
        F, rows = json.load(open(LENS + 'faults.json')) if os.path.exists(LENS + 'faults.json') else {}, self.rows()
        for d in self.D:
            for u in d['units']:
                for r in self.closed(u):
                    by = [x for x in dict.fromkeys(self.of.get(h[:9], '') for h in F.get(str(r), {})) if x and x != u['unit']]
                    if by and rows[r]['fixed'] and any(h.startswith(rows[r]['fixed'][:9]) for h in u['commits']):
                        yield u, d, by, r

    def pick(self, a):
        rx = re.compile(' '.join(a.words), re.I)
        for c in self.changes():
            text = ' '.join([c['short'], c['since'], ' '.join(c['topics']), ' '.join(w['file'] + ' ' + ' '.join(w['in']) for w in c['where'])])
            if (not a.words or rx.search(text)) and (not a.part or a.part in c['parts'] or a.part == 'library' and 'prelude' in c['parts']) and (not a.topic or a.topic in c['topics']) and (not a.effect or c['effect'] in a.effect.split(',')) \
                    and (not a.seen or c['seen'] in (a.seen, 'both')) and (not a.frm or (c['date'] or '') >= a.frm) and (not a.to or (c['date'] or '9')[:len(a.to)] <= a.to) \
                    and self.within(c['batch'], a.batch):
                yield c

    # ---- the gap ledger
    def rows(self):
        """{number: {"claim", "status", "fixed": hash, "by"}}"""
        if self._rows is None:
            self._rows = {}
            for l in open(LEDGER):
                m = re.match(r'\| (\d+) \|', l)
                c = [x.strip() for x in re.split(r'(?<!\\)\|', l)[1:-1]] if m else []
                if len(c) >= 8:
                    f = re.search(r'fixed `?([0-9a-f]{7,40})', c[7])
                    self._rows[int(m[1])] = dict(claim=c[1], status=c[2], fixed=f and f[1], by=c[6], open=c[2] not in ('FIXED', 'RETIRED', 'DUPLICATE'))
        return self._rows

    def closed(self, u):
        return sorted({n for n, r in self.rows().items() if r['fixed'] and any(h.startswith(r['fixed'][:9]) for h in u['commits'])} | {n for c in u['changes'] or [] for n in c['rows'] if n in self.rows() and not self.rows()[n]['open']})

    def opened(self, u):
        b, _, k = u['unit'].partition('/')
        return sorted(n for n, r in self.rows().items() if k and re.search(r'\bbatch %s,? rung %s\b' % (re.escape(b), re.escape(k)), r['by']))

    def row(self, n):
        r = self.rows().get(n)
        return 'R-%d %s: %s' % (n, r['status'] if r else '?', re.sub(r'[*]+', '', r['claim'])[:150] if r else 'not in the ledger')

    # ---- what stands above: the lines by part and month
    def threads(self):
        return json.load(open(LENS + 'parts.json')) if os.path.exists(LENS + 'parts.json') else {'months': {}}


def line(c, batch=False):
    tie = ''.join(' (%s %s)' % (e['how'], e['unit'] or 'ours') for e in c['earlier'])
    return '%-7s %s%s: %s%s' % (c['unit'], '%s ' % c['date'][5:] if batch else '', MARK[c['effect']], c['short'], tie)


def full(c, pad='    '):
    print('%s[%s] %s' % (pad, MARK[c['effect']] + ('' if c['seen'] == 'none' else ', ' + c['seen']), c['short']))
    if not c.get('unread'):
        print('%s    %s' % (pad, c['since']))
        at = '; '.join(w['file'] + (': ' + ', '.join(w['in']) if w['in'] else '') for w in c['where'])
        print('%s    %s%s%s' % (pad, at, ' | ' + ', '.join(c['topics']) if c['topics'] else '', ' | closes ' + ', '.join('R-%d' % r for r in c['rows']) if c['rows'] else ''))
        for e in c['earlier']:
            print('%s    %s %s: "%s"' % (pad, e['how'], e['unit'] or 'an earlier change of ours', e['words']))


def grouped(L, by, long):
    if not L:
        return print('nothing fits')
    of = {'batch': lambda c: [c['batch']], 'topic': lambda c: c['topics'][:1] or ['-'], 'part': lambda c: c['parts'][:1], 'effect': lambda c: [MARK[c['effect']]], 'month': lambda c: [c['date'][:7]]}[by]
    G = collections.OrderedDict()
    for c in L:
        for g in of(c):
            G.setdefault(g, []).append(c)
    if by != 'batch':
        G = collections.OrderedDict(sorted(G.items(), key=lambda x: x[0] if by == 'month' else -len(x[1])))
    for g, C in G.items():
        if by != 'batch':
            print('%s (%d)' % (g, len(C)))
        for c in C:
            print(('  ' if by != 'batch' else '') + line(c, True))
            if long and not c.get('unread'):
                print('          ' + c['since'])
    print('%d changes in %d rungs and commits of %d batches' % (len(L), len({c['unit'] for c in L}), len({c['batch'] for c in L})))
    if len(L) > PAGE and not long:
        print('That is much for one look: --parts has it in a few lines a month; --by topic sorts it; --count counts it.')


def count(L):
    months = sorted({c['date'][:7] for c in L})
    n = collections.Counter((p, c['date'][:7]) for c in L for p in c['parts'])
    print('%-16s %s   all' % ('', ' '.join(m[2:] for m in months)))
    for p in sorted(NAMES, key=lambda p: -sum(n[p, m] for m in months)):
        print('%-16s %s %5d' % (p, ' '.join('%5d' % n[p, m] for m in months), sum(n[p, m] for m in months)))


def batch(L, b):
    d = L.B[b]
    dates = sorted(u['date'] for u in d['units'] if u['date'] and '/' in u['unit']) or [u['date'] for u in d['units'] if u['date']]
    t = d['theme'] or {}
    print('%s, %s: %s' % (b if b.startswith('beside') else 'batch ' + b, dates[0] + (' to ' + dates[-1][5:] if dates[-1] != dates[0] else ''), t.get('theme', '')))
    for k, w in (('aim', 'for'), ('came', 'came'), ('left', 'left')):
        if t.get(k):
            print('  %s: %s' % (w, t[k]))
    for u in d['units']:
        if not u['commits']:
            print('%-7s %s: %s' % (u['unit'], u['title'], u['landed']))
            continue
        if '/' in u['unit']:
            print('%-7s %s%s' % (u['unit'], u['title'], ' [%s]' % u['landed'] if u['landed'] != 'landed' else ''))
        elif not u['changes']:
            print('%s %s' % (u['unit'], u['title'][:130]))
            continue
        for c in u['changes'] or []:
            tie = ''.join(' (%s %s)' % (e['how'], e['unit'] or 'ours') for e in c['earlier'])
            print('%s %s: %s%s' % ('       ' if '/' in u['unit'] else u['unit'], MARK[c['effect']], c['short'], tie))
    P = collections.Counter(p for c in L.changes() if c['batch'] == b and not c.get('unread') for p in c['parts'])
    print('parts: ' + (', '.join('%s %d' % x for x in P.most_common()) or '-'))
    print('rows: %d closed, %d opened by its rungs' % (len({n for u in d['units'] for n in L.closed(u)}), len({n for u in d['units'] for n in L.opened(u)})))
    print('read on: ' + '; '.join('%s %s' % x for x in d['sources'].items()))


def unit(L, name):
    u, d = L.U[name]
    print('%s%s, %s, in %s%s' % (name, ' ' + u['title'] if u['title'] else '', u['date'] or 'no commit', 'batch ' + d['batch'], '' if u['landed'] == 'landed' else ': ' + u['landed']))
    for c in u['changes'] or []:
        full(c, '  ')
    print('files:')
    for p, (a, e, M) in list(u['files'].items())[:14]:
        print('  %s +%d -%d%s' % (p.replace('ProjectFortress/src/com/sun/fortress/', ''), a, e, ': ' + ', '.join('%s %d' % x for x in list(M.items())[:14]) if M else ''))
    if len(u['files']) > 14:
        print('  and %d more' % (len(u['files']) - 14))
    if L.over(u):
        print('our own earlier lines that it deleted or rewrote: ' + L.over(u, 10))
    if u['tests']:
        print('tests: %d%s' % (len(u['tests']), ', ' + ', '.join(u['tests'][:30]) + (' ...' if len(u['tests']) > 30 else '')))
    for w, N in (('closed', L.closed(u)), ('opened', L.opened(u))):
        for n in N:
            print('%s %s' % (w, L.row(n)))
    if u['slug']:
        F = [m[1] for l in open(X + 'coordinator/FACTS.md') if u['slug'] + '/' in l for m in [re.match(r'\W*(F-\d+)', l)] if m]
        print('facts that rest on it: ' + (', '.join(F) or 'none'))
    if u['decisions']:
        print('decisions named: ' + ', '.join('P-%d' % n for n in u['decisions']))
    for c in L.changes():
        for e in c['earlier']:
            if e['unit'] == name or len(e['unit']) >= 7 and any(h.startswith(e['unit'][:9]) for h in u['commits']):
                print('later: %s %s it: %s' % (c['unit'], e['how'], c['short']))
    for v, _, by, r in L.faults():
        if name in by:
            print('later: %s mended a fault of its lines: %s' % (v['unit'], L.row(r)[:170]))
    print('read on: git show %s; %s' % (' '.join(u['commits']), '; '.join('%s %s' % (k, ' '.join(v) if isinstance(v, list) else v) for k, v in u['sources'].items())))


def of_file(L, name, inside, a):
    rx = re.compile(inside or '', re.I)
    n = 0
    for d in L.D:
        for u in d['units']:
            for p, (add, dele, M) in u['files'].items():
                if not re.search(r'(^|/)%s(\.\w+)?$' % re.escape(name), p) or a.frm and u['date'] < a.frm or a.to and u['date'][:len(a.to)] > a.to:
                    continue
                hit = [(m, k) for m, k in M.items() if rx.search(m)] if inside else list(M.items())
                if not hit and inside:
                    continue
                n += 1
                f = os.path.basename(p)
                own = [c for c in u['changes'] or [] if any(w['file'] == f for w in c['where'])]
                near = [c for c in own if any(w['file'] == f and any(rx.search(m) for m in w['in']) for w in c['where'])] if inside else own
                print('%s %s %s  %s' % (u['unit'], u['date'], '+%d -%d' % (add, dele) if not inside else '', ', '.join('%s %d' % x for x in hit[:8]) + (', and %d more' % (len(hit) - 8) if len(hit) > 8 else '')))
                for c in near or own[:3]:
                    print('    %s%s: %s' % ('' if near else '(nearest) ', MARK[c['effect']], c['short']))
                if not own:
                    print('    (no entry of its own) %s' % u['title'])
    print('%d rungs and commits' % n)
    if n:
        N = [k for k, r in L.rows().items() if r['open']]
        print('open rows that cite it: python3 explorations/coordinator/tools/ledger.py find --open --cites %s --all' % name)


def ties(L, how, a):
    n = 0
    said = collections.defaultdict(set)
    for c in L.pick(a):
        for e in c['earlier']:
            if not how or e['how'] == how:
                n += 1
                said[c['unit']].add(e['unit'])
                print('%-7s %s %s %s: %s' % (c['unit'], c['date'][5:], e['how'], e['unit'] or 'ours, and the source does not say whose; it rewrites lines of %s' % (L.over(c['u'], 3) or 'nobody'), c['short']))
                if a.long:
                    print('          %s\n          "%s"' % (c['since'], e['words']))
    print('%d ties that the sources name' % n)
    if how in ('', 'mends'):
        print("\nRows of the gap ledger that a rung closed and whose faulty lines another of ours had written, by git; for the rows on file until 29 December:")
        k = 0
        for u, d, by, r in L.faults():
            if (not a.frm or u['date'] >= a.frm) and (not a.to or u['date'][:len(a.to)] <= a.to) and L.within(d['batch'], a.batch):
                k += 1
                print('%-7s %s mends %s: %s' % (u['unit'], u['date'][5:], ', '.join(by[:3]), L.row(r)[:150]))
        print('%d rows' % k)


def parts(L, which, a):
    T = L.threads()
    for p in ([which] if which else [x for x in NAMES if x in T['months']]):
        if p not in T['months']:
            sys.exit('no part is called "%s": %s' % (p, ', '.join(T['months'])))
        print('%s' % p.upper())
        for m, t in sorted(T['months'][p].items()):
            if (not a.frm or m >= a.frm[:7]) and (not a.to or m <= a.to[:7]):
                print(' %s, %d changes' % (m, t['changes']))
                for x in t['threads']:
                    print('   - %s [%s]' % (x['what'], ', '.join(x['units'])))
                if t['beside']:
                    print('   beside these: ' + ', '.join(t['beside']))
    print('each change: batches.py --list --part "%s"; a rung: batches.py 46/M' % (which or 'interpreter'))


def main():
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument('words', nargs='*')
    p.add_argument('--list', action='store_true')
    p.add_argument('--parts', nargs='?', const='')
    p.add_argument('--file')
    p.add_argument('--in', dest='inside')
    p.add_argument('--ties', nargs='?', const='')
    for x in ('row', 'entry', 'commit', 'part', 'topic', 'effect', 'seen', 'to', 'batch'):
        p.add_argument('--' + x)
    p.add_argument('--from', dest='frm')
    p.add_argument('--by', default='batch', choices=('batch', 'topic', 'part', 'effect', 'month'))
    for x in ('long', 'count', 'help'):
        p.add_argument('--' + x, action='store_true')
    a = p.parse_args()
    if a.help:
        return print(__doc__)
    a.part = a.part and next((n for n in NAMES if n.startswith(a.part)), None) or a.part and sys.exit('no part is called "%s": %s' % (a.part, ', '.join(NAMES)))
    L = Lens()
    if a.parts is not None:
        return parts(L, next((n for n in NAMES if n.startswith(a.parts)), a.parts) if a.parts else '', a)
    if a.file:
        return of_file(L, a.file, a.inside, a)
    if a.ties is not None:
        return ties(L, a.ties, a)
    if a.row:
        n = int(re.sub(r'\D', '', a.row))
        print(L.row(n))
        for u, d in L.U.values():
            for w, N in (('closed by', L.closed(u)), ('opened by', L.opened(u)), ('named by', u['rows'])):
                if n in N and (w != 'named by' or n not in L.closed(u) + L.opened(u)):
                    print('%s %s, %s: %s' % (w, u['unit'], u['date'], '; '.join(c['short'] for c in u['changes'] or [] if n in c['rows']) or u['title']))
        return
    if a.entry:
        k, n = a.entry[0].upper(), int(re.sub(r'\D', '', a.entry))
        cite = [m[1] for l in open(X + 'coordinator/FACTS.md') if re.match(r'\W*F-%d\b' % n, l) for m in re.finditer(r'(rung[\w-]+)/', l)] if k == 'F' else []
        for u, d in L.U.values():
            if k == 'P' and n in u['decisions'] or k == 'R' and n in u['rows'] or u['slug'] in cite:
                print('%s %s %s' % (u['unit'], u['date'], u['title']))
                for c in (u['changes'] or [])[:3 if k != 'F' else 9]:
                    print('    %s: %s' % (MARK[c['effect']], c['short']))
        return
    if a.commit:
        got = [u for u, d in L.U.values() if any(h.startswith(a.commit[:9]) or a.commit.startswith(h) for h in u['commits'])]
        return unit(L, got[0]['unit']) if got else print('no rung landed with %s, and it changes nothing of the original tree' % a.commit)
    if a.list or a.part or a.topic or a.effect or a.seen or a.frm or a.to or a.batch or a.count or a.long:
        C = list(L.pick(a))
        return count(C) if a.count else grouped(C, a.by, a.long)
    w = ' '.join(a.words)
    if not w:
        for d in L.D:
            r = [u for u in d['units'] if '/' in u['unit'] and u['commits']]
            print('%-14s %s %3d  %s' % (d['batch'], L.first(d)[5:], len(r) or len(d['units']), (d['theme'] or {}).get('theme') or '%d commits that no rung brought' % len(d['units'])))
        return
    if w in L.B:
        return batch(L, w)
    if w in L.U or '+' + w[:10] in L.U:
        return unit(L, w if w in L.U else '+' + w[:10])
    a.words = [w]
    grouped(list(L.pick(a)), a.by, a.long)


if __name__ == '__main__':
    try:
        main()
    except BrokenPipeError:
        pass
