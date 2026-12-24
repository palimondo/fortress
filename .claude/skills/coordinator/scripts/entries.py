"""entries.py: the places in a message that name an entry of the record. The lens "entries" is made with it (lenses.py), and
workbench.py --named asks it. The forms of a row's citation, today's and the older ones, are read by the project's own reader,
citations.py in explorations/coordinator/tools, which found them when every "row 307" of the repository became R-307.

named(text, ts, book, near) gives the places in one message, in their order, each a dict:

  at       the range of characters [a, b] in the message, b not included; in a list, each entry has the part that names it
  entry    in today's form: F-87 a fact, P-48 a position, R-307 a row of the gap ledger, Q-719 an item of the review queue;
           "PLAN item 18", "PLAN phase 4"; "batch 22c" a climb batch; "batch 16 rung K", "rung spec-comprises" (its folder)
  form     how it was written, if not in today's form: row, gap ("ledger 317", "gap 59"), item, loose ("P86", "fact 297"),
           title (POSITIONS, "Format"), short ("7b's review"), range (between the two ends that stand there)
  unsure   why the script can't tell, and nothing without it; "or": what else it can be

What decides an older form, in this order: words beside it that name the list ("review-queue item 326"); the same number under
its list's name in this message or in one of the thirty before it (near); a number that only one list had reached by then (book).
Else it is unsure. A bare number, a rung's letter without its batch, and an "item 3" that no list explains are left out.
"""
import functools
import importlib
import importlib.util
import os
import re
import sys

TOOLS = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../../explorations/coordinator/tools')
sys.path.append(TOOLS)
import citations as C  # noqa: E402
from conversation import seconds  # noqa: E402

KEY = re.compile(r'(?<![\w?-])([FPRQ])-(\d{1,4})(?!\w|-\d|\.\d)')
LOOSE = re.compile(r'(?<![\w/.\[⟦-])([FPRQ]) ?(\d{1,4})(?!\w|-\w|\.\d|/\w)')
SPOKEN = re.compile(r'(?<![\w-])([Pp]osition|[Ff]act)s? (?:number |no\. ?|entry |#)?(\d{1,4})(?![\w%]|[.,]\d|-\w)')
GAP = re.compile(r'(?<![\w-])(?:(?P<sure>(?:gap[- ])?ledger(?: (?:gaps?|rows?|entry|entries|items?|numbers?|no\.))? #?|ledger:|ledger gaps? #?)|(?<!implementation )gaps? #?)(?=\d{1,4}(?![\w%]|,\d{3}|\.\d))', re.I)
ITEM = re.compile(r'(?<![\w-])(?P<word>items?|entry|entries)(?: |-| )\(?#?(?=\d)', re.I)
QUEUE = r'(?:review[- ]?queue|queue)(?:\.md)?`?'
BESIDE = {                              # the words before and after an item that name its list
    'Q': (re.compile(QUEUE + r'(?:[\'’]s)?[,:]?\**[,:]? ?\(?$', re.I), re.compile(r'\)?,? (?:of|in|on|from) (?:the |your |its )?`?(?:[\w/.-]+/)?' + QUEUE, re.I)),
    'PLAN item': (re.compile(r'(?:\bPLAN(?:\.md)?`?(?:[\'’]s)?|\b[Tt]he plan[\'’]s),? (?:open )?\(?$'), re.compile(r'\)?,? (?:of|in|on|from) (?:(?:the )?`?PLAN\b(?!-)|the plan\b)')),
    'R': (re.compile(r'\bledger(?:\.md)?`?(?:[\'’]s)?[,:]? ?$', re.I), re.compile(r',? (?:of|in|from) the (?:gap )?ledger\b', re.I)),
    'F': (re.compile(r'\bFACTS(?:\.md)?`?,? ?$'), re.compile(r'(?!)')),
    'P': (re.compile(r'\bPOSITIONS(?:\.md)?`?,? ?$'), re.compile(r'(?!)'))}
OTHER = re.compile(r'\b(?:page|drafts?|changes?|artifact)\b', re.I)      # the pages of drafts for the curator number their items too
PHASE = re.compile(r'\bPLAN(?:\.md)?`?(?:[\'’]s)?,? [Pp]hases? (\d[a-d]?)(?![\w.]\d|\w)')
TITLE = re.compile(r'(?<![\w/-])`?(FACTS|POSITIONS)(?:\.md)?`?(?: entry| entries)?[,:]? \(?["“]([^"”\n]+)["”]')
NUMBER = r'(?:[1-9]\d?(?:\.5)?[a-dA-DR]?|N)(?![\w%]|\.\d|,\d{3})'
BATCH = re.compile(r'(?<![\w/-])(?:climb-)?batch(?:es)?[ \n](?P<list>%s(?:(?:, and |, or |, | and | or | to | through | ?[-–/&] ?)%s)*)' % (NUMBER, NUMBER), re.I)
COUNTS = re.compile(r' (?:tokens|workers|agents|million|thousand|times|hours|minutes)\b')
SHORT = re.compile(r'(?<![\w.$/-])(\d{1,2}(?:\.5)?[a-dRC]|\d\.5)(?![\w/%-]|\.\w)')
RUNG = re.compile(r'(?<![\w-])(?:batch (?P<a>%s)[\'’]s rungs? (?P<b>[A-Z]\d?)|rungs? (?P<c>[A-Z]\d?) (?:of|in|from) (?:climb )?batch (?P<d>%s))\b' % (NUMBER, NUMBER), re.I)
FOLDER = re.compile(r'(?<![\w-])(?:wip/)?rung-([a-z][a-z0-9]*(?:-[a-z0-9]+)*)(?![\w-])')
SLACK = 60      # so many numbers past the highest on main, since a message can name a row before it is committed
BACK = 30       # so many messages back, a list's name still tells what a bare number is
LOW = 48        # the longest table beside the ledger whose rows the two went through by number, in September 2026
MERGED = '2026-09-15'       # when the lists of gaps of the runs and of the APL side quest had gone into the ledger, under new numbers
PAGES = '2026-11-05'        # from here on the pages of drafts for the curator number their items too, in time over 100
DRAFTS = 400                # and none reaches this one


@functools.lru_cache(None)
def rewriter():
    """The script that turned the old citations into R-307, for its rules on a "row" that is none of the ledger's."""
    spec = importlib.util.spec_from_file_location('rewrite_row_citations', TOOLS + '/rewrite-row-citations.py')
    made = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(made)
    return made


class Book:
    """How far each list of the record had come at a time, from the texts that main held (lenses.History)."""
    LISTS = {'F': ('explorations/coordinator/FACTS.md', r'^- (?:\*\*)?F-(\d+)\b'), 'P': ('explorations/coordinator/POSITIONS.md', r'^- (?:\*\*)?P-(\d+)\b'),
             'R': ('explorations/fortress-gap-ledger.md', r'^\| (\d+) \|'), 'Q': ('explorations/coordinator/review-queue.md', r'^(?:- )?(?:\*\*)?(\d{1,3})[.,]'),
             'PLAN item': ('explorations/coordinator/PLAN.md', r'^ *(\d{1,3})\. ')}

    def __init__(self, history):
        self.history, self.known = history, {}

    def highest(self, kind, ts):
        """The highest number that a list held at a time; 0 before it had any."""
        path, line = self.LISTS[kind]
        version = self.history.at(path, ts)
        if version not in self.known:
            text = self.history.text(version) if version else None
            self.known[version] = max(map(int, re.findall(line, text[0], re.M)), default=0) if text else 0
        return self.known[version]

    def held(self, kind, n, ts, slack=0):
        high = self.highest(kind, ts)
        return bool(high) and (7 if kind in 'FP' else 1) <= n <= high + slack       # the first six were never given in FACTS and POSITIONS

    @functools.cached_property
    def batches(self):
        """[(when its file came to main, the number of a climb batch)]"""
        return [(self.history.of[p][0][0] if p in self.history.of else 0, int(m.group(1))) for p in self.history.paths for m in [re.match(r'explorations/coordinator/CLIMB-BATCH-(\d+)', p)] if m]

    def batch(self, name, ts):
        """Today's name of a climb batch, or None if there was none of that number yet, nor one about to come."""
        now = seconds(ts)
        high = max((n for t, n in self.batches if t <= now), default=0)
        if name == 'N':         # the batch that got no number, of September
            return 'batch N' if '2026-09-26' <= ts[:10] <= '2026-10-10' else None
        n = int(re.match(r'\d+', name).group())
        return 'batch ' + (name if name in ('7R', '7C') else name.lower()) if high and 1 <= n <= high + 3 else None

    @functools.cached_property
    def rungs(self):
        return {m.group(1) for p in self.history.paths for m in [re.match(r'explorations/compile-ladder/rung-([\w-]+)/', p)] if m}

    @functools.cached_property
    def titles(self):
        """{"F": [an entry for each title that a fact ever had], "P": ...}, from the record and its histories as main holds them."""
        record, out = importlib.import_module('record'), {}
        for kind, name in record.FILES.items():
            read = lambda n: (self.history.text('main:explorations/coordinator/' + n) or ('',))[0]
            every = {(e.key, e.title): e for e in record.RecordFile(kind, name, read(name)).entries if e.key}
            key = None
            for line in read(record.HISTORIES[kind]).split('\n'):
                m = re.match(r'### ([FP]-\d+)$', line)
                key = m.group(1) if m else key
                for title in [record.title_of(line)] if key and line.startswith('- ') else re.findall(r'"([^"]+)"', line.partition('former title')[2]):
                    e = record.Entry(key[0], int(key[2:]), 0, '- %s **%s**' % (key, title), None, None)
                    every.setdefault((key, title), e)
            out[kind] = list(every.values())
        return out

    def titled(self, kind, words):
        """The entry whose title these words open; None if it is none or several."""
        record = importlib.import_module('record')
        hits = {e.key for e in self.titles[kind] if len(words) > 3 and record.words_open(words, e.title)}
        return hits.pop() if len(hits) == 1 else None


@functools.lru_cache(4)
def book(history):
    return Book(history)


def numbers(text, at, plural):
    """A list of numbers from a place on, as citations.py reads one: [(start, end, [numbers], whether a range)]."""
    out = []
    for lo, hi in C._list(text, at, plural)[0]:
        if C.UNIT.match(text, (hi or lo)[1]):
            break
        wide = hi and not lo[2] < hi[2] <= lo[2] + C.RANGE_MAX
        out.append((lo[0], (hi or lo)[1], [lo[2]] if not hi else [lo[2], hi[2]] if wide else list(range(lo[2], hi[2] + 1))))
    return out


def named(text, ts, book, near=(), who=''):
    """The places in one message that name an entry. near: the entries that the messages before it surely named. who: a curator
    who dictates says "P86" where the coordinator writes P-86 and uses P19 for something else."""
    out, free = [], lambda a, b: not any(x['at'][0] < b and a < x['at'][1] for x in out)

    def add(a, b, entry, form=None, unsure=None, other=()):
        out.append(dict({'at': [a, b], 'entry': entry}, **{x: y for x, y in (('form', form), ('unsure', unsure), ('or', list(other))) if y}))

    def add_list(start, found, kind, form, unsure=None):
        """Each entry of a list with its own part of the words, the first with those that name the list."""
        for n, (a, b, those) in enumerate(found):
            for x in those:
                if book.held(kind, x, ts, SLACK):
                    add(start if n == 0 else a, b, name(kind, x), form, unsure)
    # today's form
    keys = [m for m in KEY.finditer(text) if text[m.start() - 1:m.start()] != '/' or re.search(r'[FPRQ]-\d+/$', text[:m.start()])]      # not a file, trial/P-86.md
    for m in keys:
        add(m.start(), m.end(), '%s-%d' % (m.group(1), int(m.group(2))))
    for x, y in zip(keys, keys[1:]):
        a, b = int(x.group(2)), int(y.group(2))
        if x.group(1) == y.group(1) and 1 < b - a < C.RANGE_MAX and C.RANGE.fullmatch(text[x.end():y.start()]):
            for n in range(a + 1, b):
                add(x.end(), y.start(), '%s-%d' % (x.group(1), n), 'range')
    # rows
    high = book.highest('R', ts) if re.search(r'row|gap|ledger|entry|entries|siblings', text, re.I) else 0
    if high:
        for c in C.parse_rows(text, range(1, high + SLACK + 1)):
            if c.left and not c.left.startswith('a range'):
                continue
            told = re.search(r'\bledger(?:[\'’]s)?[ ,(*]*$' if ts < MERGED else r'\b(?:ledger|gap)(?:[\'’]s)?[ ,(*]*$', text[:c.start], re.I)
            why = [] if told else [x for x in rewriter().doubts('', text, c) if 'unit' not in x] or (['the runs still had lists of gaps of their own'] if ts < MERGED else
                ['a low number: other tables have such rows too'] if max(c.numbers) <= LOW and not any('R-%d' % x in near for x in c.numbers) else [])
            for n, (lo, hi) in enumerate(c.items):
                for x in [lo[2]] if not hi else [lo[2], hi[2]] if c.left else range(lo[2], hi[2] + 1):
                    add(lo[0] if n else c.start, (hi or lo)[1], 'R-%d' % x, 'row', '; '.join(why))
        for m in GAP.finditer(text):
            found = numbers(text, m.end(), True)
            if found and free(m.start(), found[-1][1]):
                add_list(m.start(), found, 'R', 'gap', None if m.group('sure') or re.search(r'\bledger\b', text[:m.start()], re.I) else 'a gap of the ledger, or of another list')
    # items, whose list the words beside them name
    bare = []
    for m in ITEM.finditer(text):
        found = numbers(text, m.end(), m.group('word').lower() in ('items', 'entries'))
        if not found or not free(m.start(), found[-1][1]):
            continue
        before, after = text[max(0, m.start() - 40):m.start()], text[found[-1][1]:found[-1][1] + 60]
        kind = next((k for k, (x, y) in BESIDE.items() if x.search(before)), None) or next((k for k, (x, y) in BESIDE.items() if y.match(after)), None)
        if kind and (kind != 'PLAN item' or found[-1][2][-1] <= book.highest(kind, ts) + SLACK):
            add_list(m.start(), found, kind, 'item')
        elif m.group('word').lower().startswith('item'):
            bare.append((m, found))
    # a title, a phase, a batch, a rung
    for m in TITLE.finditer(text):
        key = book.titled(m.group(1)[0], m.group(2))
        if key and free(*m.span()):
            add(*m.span(), key, 'title')
    for m in PHASE.finditer(text):
        add(*m.span(), 'PLAN phase ' + m.group(1))
    for m in BATCH.finditer(text):
        if COUNTS.match(text, m.end()) or re.search(r'\b(?:per|each|every|one) $', text[max(0, m.start() - 9):m.start()], re.I):
            continue
        last, tokens = None, list(re.finditer(NUMBER, m.group('list')))
        for n, x in enumerate(tokens):
            a, b = m.start('list') + x.start(), m.start('list') + x.end()
            entry = book.batch(x.group(), ts)
            if entry:
                add(a if n else m.start(), b, entry)
            if last and x.group().isdigit() and last.group().isdigit() and C.RANGE.fullmatch(m.group('list')[last.end():x.start()]) and 1 < int(x.group()) - int(last.group()) < C.RANGE_MAX:
                for y in range(int(last.group()) + 1, int(x.group())):
                    if book.batch(str(y), ts):
                        add(m.start('list') + last.end(), a, 'batch %d' % y, 'range')
            last = x
    said = {x['entry'] for x in out} | set(near)
    for m in SHORT.finditer(text):
        entry = 'batch ' + m.group(1)
        if entry in said and entry == book.batch(m.group(1), ts) and free(*m.span()):
            add(*m.span(), entry, 'short')
    for m in RUNG.finditer(text):
        entry = book.batch(m.group('a') or m.group('d'), ts)
        letter = m.group('b') or m.group('c')
        if entry and letter[0].isupper():
            add(*m.span(), '%s rung %s' % (entry, letter))
    for m in FOLDER.finditer(text):
        if m.group(1) in book.rungs:
            add(*m.span(), 'rung ' + m.group(1))
    # what is left: the message's own words and those just before it can tell
    sure = {x['entry'] for x in out if 'unsure' not in x} | set(near)
    for m, found in bare:
        page = OTHER.search(text[max(text.rfind('\n', 0, m.start()), m.start() - 80, 0):m.start()] + ' ' + re.split(r'[.\n]', text[found[-1][1]:found[-1][1] + 80])[0])
        for n, (a, b, those) in enumerate(found):
            for x in those:
                can = [k for k in ('Q', 'PLAN item') if book.held(k, x, ts, SLACK if k == 'Q' else 0)]
                said = [k for k in can if name(k, x) in sure]
                alone = can == ['Q'] and x >= (DRAFTS if ts > PAGES else 100)
                place = (a if n else m.start(), b)
                if len(said) == 1 and not page or alone:
                    add(*place, name(said[0] if said else 'Q', x), 'item')
                elif can and x >= 10 and not page:
                    add(*place, name((said or can)[0], x), 'item', 'no word says which list', [name(k, x) for k in can if k != (said or can)[0]])
    for m in [*LOOSE.finditer(text), *SPOKEN.finditer(text)]:
        kind, n = m.group(1)[0].upper(), int(m.group(2))
        if free(*m.span()) and book.held(kind, n, ts):
            told = '%s-%d' % (kind, n) in sure
            if told or n >= (10 if who == 'curator' and kind in 'FP' else 100 if m.re is LOOSE else 9999):
                add(*m.span(), '%s-%d' % (kind, n), 'loose')
            elif kind in 'FP' and n >= 10:
                add(*m.span(), '%s-%d' % (kind, n), 'loose', 'its number stands nowhere near in full')
    return sorted(out, key=lambda x: (x['at'], int(re.search(r'\d*$', x['entry']).group() or 0)))


def name(kind, n):
    return '%s%s%d' % (kind, ' ' if ' ' in kind else '-', n)


# ---- where an entry went ----

def moves(key, read):
    """What became of an entry and where it came from, in the words of its history file: ["split into R-30 and R-1175", ...],
    with the time where the file has it. read: gives the text of a path of the repository."""
    path = {'R': 'explorations/fortress-gap-ledger-history.md', 'F': 'explorations/coordinator/FACTS-history.md', 'P': 'explorations/coordinator/POSITIONS-history.md'}.get(key[0]) if KEY.fullmatch(key) else None
    out = []
    for block in re.split(r'^### ', read(path), flags=re.M)[1:] if path else ():
        head, _, body = block.partition('\n')
        if re.sub(r'^Row ', 'R-', head.strip()) == key:
            for line in body.split('\n'):
                m = re.match(r'(?:(\d{4}-\d\d-\d\d \d\d:\d\dZ) · )?((?:[FP]-\d+|split|merged|duplicate|removed|added)\b[^·:;]*)', line)
                if m and re.search(r'split (?:into|off)|merged in|^duplicate of|^removed', m.group(2)):
                    out.append(' '.join(filter(None, (m.group(1), re.sub(r'\brow (\d+)', r'R-\1', m.group(2)).strip()))))
    return list(dict.fromkeys(out))
