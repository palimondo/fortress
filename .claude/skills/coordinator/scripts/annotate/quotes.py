#!/usr/bin/env python3
"""quotes.py: the lens quotes, by a script alone: where the curator repeats words of the coordinator's (or an earlier message of
his own), and the passage from which they come.

  quotes.py --write             the lens, in the base on trial (blocks.TRIAL), for every part that has a quote. write(parts) does so for some
  quotes.py --count             how many, how far back, and what was found of them
  quotes.py --show N [HOW]      N of them at random, with both passages, to be read

A line of the lens, one for each stretch of a message that comes from one passage:

  {"id": "631d76d4-0faf", "at": [0, 95], "how": "marked", "about": ["5c1734a3-9b3e"], "about_at": [210, 305], "back": 3, "cuts": 1}

  id, at             the message, and the range of the repeated words in it (blocks.py says how a range counts)
  how                marked: lines after ">". in marks: words between quotation marks. same words: neither, but five words or more of
                     a text of the coordinator's stand there in a row, as when the curator reads a passage out while dictating;
                     what follows still counts where only a few words differ
  about, about_at    the text that said them last before the message, and the range there. An empty "about" without about_at: the
                     marked words stand in no earlier text or message; they come from a file, a page, a tool or another program
  nearly             the share of the words, in runs of four, that stands there, where it is not all of them
  back               how many texts of the coordinator's lie between the two
  cuts               how many parts of the conversation opened between the two: 0 is the same part, 1 lies before one compaction
  kept               only with cuts above 0: true if the compaction that opened the message's part left the source whole in the
                     context, as the raw transcript says (compactMetadata.preservedMessages)
  in_summary         only with cuts above 0: the range in that compaction's summary where the same words stand, or null. With a
                     null and without "kept" the coordinator could know the words only by looking them up. Both fields are left
                     out where the raw transcript has no such compaction, as after a /clear
"""
import bisect
import collections
import json
import random
import re
import sys

import blocks as B

N = 4           # words in a run
FEW = 3         # so many earlier texts at most hold a run that counts without a mark
LONG = 12       # a run of so many words counts from any distance, a shorter one up to one compaction back
MARKED = B.MARKED
MARKS = re.compile(r'(?<!@)"([^"\n]{8,300})"|\u201c([^\u201d\n]{8,300})\u201d')
PATH = re.compile(r'https?://\S+|[\w.~-]*(?:/[\w.#@~-]+){2,}|\w+(?:[-_/.]\w+){3,}')       # a name, not a passage
GAP = re.compile(r'\[?(?:\.\.\.+|\u2026)\]?')


def summaries(parts):
    """What each compaction left in the context: {the uuid that opens the part: (the words of its summary, the IDs it kept whole)}."""
    root, wanted, out = B.W.BACKUP + '/projects', {p.uuid for p in parts if p.part.startswith('comp')}, {}
    have, live = B.lenses.transcripts(root), B.lenses.transcripts(B.W.LIVE)
    for of in {p.of for p in parts}:
        for source in ([open(f, 'rb') for f in have.get(of, [])], [open(f, 'rb') for f in live.get(of, [])], [B.lenses.first_lines()] if of not in have else []):
            if not wanted - set(out):
                break
            for lines in source:
                now, left = None, 0
                for x in lines:
                    if b'"subtype":"compact_boundary"' in x[:2000]:
                        r = json.loads(x)
                        now, left = (r['uuid'], r.get('compactMetadata') or {}), 40
                    elif left:
                        left -= 1
                        if b'"isCompactSummary":true' in x and now[0] in wanted:
                            kept = now[1].get('preservedMessages') or {}
                            out[now[0]] = (B.words_of(B.text_of(json.loads(x)['message']['content']).strip()), {B.W.short_id(u) for u in kept.get('allUuids') or kept.get('uuids') or ()})
                            left = 0
                getattr(lines, 'close', lambda: None)()
    return out


def runs(words):
    return [tuple(w for w, _, _ in words[n:n + N]) for n in range(len(words) - N + 1)]


def pieces(text, at):
    """The words of a quoted stretch that starts at a character of a message, cut where the quote leaves something out."""
    out, a = [], 0
    for m in list(GAP.finditer(text)) + [None]:
        words = [(w, x + a + at, y + a + at) for w, x, y in B.words_of(text[a:m.start() if m else None])]
        out += [words] if words else []
        a = m.end() if m else a
    return out


def queries(t):
    """What to look for in a message: (how, start, end, pieces)."""
    out, marked = [], []
    for m in MARKED.finditer(t.text):
        lead = len(re.match(r'[ \t]*(?:>[ \t]?)+', m.group()).group())
        marked.append(m.span())
        found = pieces(m.group()[lead:], m.start() + lead)
        if found:
            out.append(('marked', m.start(), m.end(), found))
    named = [m.span() for m in PATH.finditer(t.text)]
    free = ''.join(' ' if any(a <= n < b for a, b in marked) else c for n, c in enumerate(t.text)) if marked else t.text
    for m in MARKS.finditer(free):
        k = 1 if m.group(1) else 2
        found = pieces(m.group(k), m.start(k))
        if sum(map(len, found)) >= 3:
            out.append(('in marks', m.start(k), m.end(k), found))
    return out, B.words_of(free), named


def exact(source, found):
    """The range in the words of a source that holds all pieces in their order, as short as can be, or None."""
    said, best = [w for w, _, _ in source], None
    want = [[w for w, _, _ in p] for p in found]
    for first in (n for n in range(len(said)) if said[n:n + len(want[0])] == want[0]):
        n = first + len(want[0])
        for p in want[1:]:
            n = next((m + len(p) for m in range(n, len(said) - len(p) + 1) if said[m:m + len(p)] == p), None)
            if n is None:
                break
        if n is None:
            break
        if best is None or n - first <= best[1] - best[0]:
            best = (first, n)
    return best


class Finder:
    def __init__(self, only=None):
        """only: the numbers of the parts whose messages are asked about."""
        self.texts = B.texts()
        self.asked = {}
        want = set()
        for n, t in enumerate(self.texts):
            if t.who == 'curator' and (only is None or t.part in only):
                self.asked[n] = queries(t)
                for _, _, _, found in self.asked[n][0]:
                    want.update(r for p in found for r in runs(p))
                want.update(runs(self.asked[n][1]))
        self.at = collections.defaultdict(list)             # run of four: [(text, place), ...]
        self.words = []
        for n, t in enumerate(self.texts):
            words = B.words_of(t.text)
            self.words.append(words)
            for m, r in enumerate(runs(words)):
                if r in want:
                    self.at[r].append((n, m))
        self.mine = [n for n, t in enumerate(self.texts) if t.who == 'coordinator']
        self.parts = B.W.everything()[0]
        self.summaries = summaries([p for n, p in enumerate(self.parts) if only is None or n in only])

    def line(self, n, how, a, b, source=None, x=0, y=0, share=1.0):
        """A line of the lens: characters a to b of text n are words x to y of a source."""
        t, out = self.texts[n], {}
        out.update(id=t.id, at=[a, b], how=how, about=[])
        if source is not None:
            words = self.words[source]
            out.update(about=[self.texts[source].id], about_at=[words[x][1], words[y - 1][2]])
            if share < 0.995:
                out['nearly'] = round(share, 2)
            out.update(back=bisect.bisect_left(self.mine, n) - bisect.bisect_right(self.mine, source), cuts=self.cuts(n, source))
            opened = self.summaries.get(self.parts[t.part].uuid) if out['cuts'] else None
            if opened:
                said, kept = opened
                hit = next((h for text, (c, d) in ((t, out['at']), (self.texts[source], out['about_at'])) for found in [pieces(re.sub(r'(?m)^[ \t]*>', lambda m: ' ' * len(m.group()), text.text[c:d]), c)]
                            for h in [found and exact(said, found)] if h), None)
                out.update(kept=self.texts[source].id in kept, in_summary=[said[hit[0]][1], said[hit[1] - 1][2]] if hit else None)
        return out

    def passed_on(self, m, x, y):
        """Do these words of a text stand in a line that the curator had quoted there himself?"""
        t = self.texts[m]
        return t.who == 'curator' and any(a <= self.words[m][x][1] < b for a, b in (q.span() for q in MARKED.finditer(t.text)))

    def cuts(self, n, source):
        """The parts that opened between two texts; two sessions side by side count as none."""
        return max(0, self.texts[n].part - self.texts[source].part)

    def source_of(self, n, found, near=None, last=None):
        """The text before n that says these pieces last: (text, first word, last word, share), or None."""
        grams = [r for p in found for r in runs(p)]
        if not grams:           # three words or fewer: where the lines beside it come from, or in the last texts
            for m in [near] * (near is not None) + list(range(n - 1, max(-1, n - 1 - (last or 40)), -1)):
                hit = exact(self.words[m], found)
                if hit:
                    return (m, *hit, 1.0)
            return None
        count = collections.Counter(m for r in set(grams) for m in {m for m, _ in self.at.get(r, ()) if m < n})
        if not count:
            return None
        whole = [m for m, c in count.items() if c == len(set(grams))]
        second = None
        for m in ([near] if near in whole else []) + sorted(whole, reverse=True):
            hit = exact(self.words[m], found)
            if hit and not self.passed_on(m, *hit):
                return (m, *hit, 1.0)
            second = second or hit and (m, *hit, 1.0)       # a quote of a quote leads to its author, if a text has the words
        if second:
            return second
        most = max(count.values())
        best = [m for m, c in count.items() if c >= 0.95 * most]
        m = max([m for m in best if self.texts[m].who == 'coordinator'] or best)
        places = sorted(p for r in set(grams) for s, p in self.at[r] if s == m)
        size = sum(map(len, found))                          # the densest stretch of the quote's own length and a half
        best = max(((bisect.bisect_right(places, p + size * 1.5) - k, -p, k) for k, p in enumerate(places)))
        x, y = places[best[2]], places[best[2] + best[0] - 1] + N
        return m, x, y, min(1.0, best[0] / len(grams))

    def of(self, n):
        """The quotes of a message."""
        said, free, named = self.asked[n]
        out, near = [], None
        spans = []
        order = sorted(range(len(said)), key=lambda k: -sum(map(len, said[k][3])))          # the longest first: it tells where the short ones stand
        found = {}
        for k in order:
            how, a, b, parts = said[k]
            hit = self.source_of(n, parts, near)
            if hit and hit[3] >= 0.5:
                found[k] = hit
                near = hit[0] if near is None else near
        for k, (how, a, b, parts) in enumerate(said):
            hit = found.get(k)
            if how != 'marked' and (not hit or hit[3] < 0.8 or self.texts[hit[0]].who != 'coordinator' or self.cuts(n, hit[0]) > 1 and sum(map(len, parts)) < LONG):
                continue
            line = self.line(n, how, a, b, *hit[:3], hit[3]) if hit else self.line(n, how, a, b)
            before = out[-1] if out and k and said[k - 1][0] == how == 'marked' and not self.texts[n].text[out[-1]['at'][1]:a].strip('> \t\n') else None
            if before and before['about'] == line['about'] and (not hit or 0 <= found[k][1] - before['last'] <= 3) and 'nearly' not in line and 'nearly' not in before:
                before['at'][1] = b
                if hit:
                    before['about_at'][1], before['last'] = line['about_at'][1], hit[2]
                continue
            line['last'] = hit[2] if hit else 0
            out.append(line)
            spans.append((a, b))
        out += self.same(n, free, [(a, b) for line in out for a, b in [line['at']]], named)
        for line in out:
            line.pop('last', None)
        return sorted(out, key=lambda x: x['at'])

    def on(self, words, k, there, p):
        """How far a passage goes on from word k and word p: the words that are equal, over gaps of up to four on either side."""
        x, y = k, p
        while True:
            while x < len(words) and y < len(there) and words[x][0] == there[y][0]:
                x, y = x + 1, y + 1
            step = min(((i + j, i, j) for i in range(5) for j in range(5) if (i or j) and
                        [w for w, _, _ in words[x + i:x + i + 3]] == [w for w, _, _ in there[y + j:y + j + 3]] and x + i + 3 <= len(words) and y + j + 3 <= len(there)), default=None)
            if step is None:
                return x, y
            x, y = x + step[1], y + step[2]

    def same(self, n, words, spans, named):
        """Runs of five words or more, without a mark, that a text of the coordinator's says too, and few others."""
        out, k, grams, plain = [], 0, runs(words), [not any(a <= w[1] < b for a, b in named) for w in words]
        while k < len(grams):
            found = []
            for m, p in self.at.get(grams[k], ()) if not any(a < words[k + N - 1][2] and words[k][1] < b for a, b in spans) else ():
                if m < n and self.texts[m].who == 'coordinator' and [w for w, _, _ in words[k:k + 5]] == [w for w, _, _ in self.words[m][p:p + 5]]:
                    x, y = self.on(words, k, self.words[m], p)
                    found.append((x - k, m, p, y))
            size, m, p, y = max(found, default=(0, 0, 0, 0))
            rare = min((len({s for s, _ in self.at[r] if s < n}) for r in grams[k:k + size - N + 1]), default=0)
            if sum(plain[k:k + size]) > N and (size >= LONG or self.cuts(n, m) <= 1 and rare <= FEW and sum(len(w) > 3 for w, _, _ in words[k:k + size]) >= 3):
                a, b = words[k][1], next((a for a, _ in sorted(spans) if a > words[k][1]), words[k + size - 1][2])
                out.append(self.line(n, 'same words', a, min(b, words[k + size - 1][2]), m, p, y))
                k += size
            else:
                k += 1
        return out


def everything(only=None):
    f = Finder(only)
    return f, {n: q for n in f.asked for q in [f.of(n)] if q}


def write(only=None):
    f, found = everything(only)
    parts, by = f.parts, collections.defaultdict(list)
    for n in sorted(found):
        by[f.texts[n].part] += found[n]
    for n, lines in by.items():
        B.store('quotes', parts[n], lines, B.commit_of('quotes.py'), ('conversation',))
    print('%d lines in %d files of %s/quotes' % (sum(map(len, by.values())), len(by), B.TRIAL))


def main(*what):
    if what[0] == '--write':
        return write()
    f, found = everything()
    T = f.texts
    if what[0] == '--count':
        lines = [q for L in found.values() for q in L]
        print('messages with a quote: %d; quotes: %d' % (len(found), len(lines)))
        for how in ('marked', 'in marks', 'same words'):
            L = [q for q in lines if q['how'] == how]
            hit = [q for q in L if q['about']]
            who = collections.Counter(next(t.who for t in T if t.id == q['about'][0]) for q in hit) if how == 'marked' else ''
            if how == 'marked':
                past = [q for q in lines if q.get('cuts')]
                told = [q for q in past if 'kept' in q]
                print('from before a compaction: %d quotes in %d messages; of %d the raw transcript tells what was left: %d kept whole, %d more in the summary, %d in neither (%d messages)' % (len(past), len({q['id'] for q in past}), len(told),
                      sum(q['kept'] for q in told), sum(not q['kept'] and bool(q['in_summary']) for q in told), sum(not q['kept'] and not q['in_summary'] for q in told), len({q['id'] for q in told if not q['kept'] and not q['in_summary']})))
            print('%s: %d in %d messages; with a source %d, nearly the words %d; the same part %d, before one cut %d, further back %d; back 0: %d, 1 to 3: %d, more: %d %s' % (
                how, len(L), len({q['id'] for q in L}), len(hit), sum('nearly' in q for q in hit), sum(q['cuts'] == 0 for q in hit), sum(q['cuts'] == 1 for q in hit), sum(q['cuts'] > 1 for q in hit),
                sum(q['back'] == 0 for q in hit), sum(1 <= q['back'] <= 3 for q in hit), sum(q['back'] > 3 for q in hit), dict(who or {})))
    else:
        where, lines = {t.id: t for t in T}, [(n, q) for n, L in found.items() for q in L if len(what) < 3 or q['how'] == what[2]]
        for n, q in random.Random(7).sample(lines, min(len(lines), int(what[1]))):
            t = T[n]
            print('%s %s %s back %s cuts %s %s\n  HE: %s' % (t.ts[:16], t.id, q['how'], q.get('back'), q.get('cuts'), q.get('nearly', ''), ' '.join(t.text[max(0, q['at'][0] - 60):q['at'][0]].split()) + ' [[' + t.text[slice(*q['at'])][:300] + ']] ' + ' '.join(t.text[q['at'][1]:q['at'][1] + 80].split())))
            if q['about']:
                s = where[q['about'][0]]
                print('  %s %s: %s' % (s.who.upper(), s.id, s.text[slice(*q['about_at'])][:300]))


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
