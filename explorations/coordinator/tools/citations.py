#!/usr/bin/env python3
"""Citations of the record's numbered items: how they are written, how the
tools find them in every tracked file, how the old prose forms of a row's
citation become R-307, and how a split repoints them.

A FACTS entry is cited F-87, a POSITIONS entry P-48, and a gap-ledger row R-307
(the curator's decision of 2026-12-01). A number matches whole: F-87 never
matches F-878, and a citation followed by a comma, a full stop or a
parenthesis still matches. Before R-307 the record cited a row in prose, and
the files the rewrite (rewrite-row-citations.py) leaves as they stand still
do; this module reads those forms too, measured on the tree of 2026-12-01:

  row 307, Row 82, ROW 82        one row; also after "ledger" or "gap-ledger"
  row 307 and 761                a singular word joins more rows only by and, or
  rows 306 and 307, rows 306 or 307
  rows 587, 591 and 612          a list; also with / or & between numbers
  rows 523 to 525, rows 523-525  a range: to, through, thru, -, – or —
  row-336                        the hyphenated form, as in "the row-336 bullet"
  row~774                        LaTeX's tie, in .tex sources
  rows (1100, 815, 935)          a list in parentheses after the plural word
  siblings: 25, 305, 307         a row's notes' list of sibling rows, without the word
  rows: 1149, 1150 and 1151      read by the searches only, never rewritten: the form
                                 also counts ("rows: 53 in section 3")

A list may run onto the next line of its paragraph. A number written with a
thousands comma (row 1,201), a date or a time, or followed by a unit (rows 306
and 2 others) is no row.

The rewrite writes each number out: rows 523 to 525 becomes R-523, R-524,
R-525, so that a search finds the middle one (no compressed range).

Its users: ledger.py (split, landing-check, its DUPLICATE and FIXED notes),
record.py (split, check), facts-extract.py (R-307, R-307+, F-87+),
rewrite-row-citations.py, and the scripts of tools/ledger-pass/ and
tools/record-landing/. It writes no file but through apply_plain.
"""

import collections
import os
import re
import subprocess

# A row's key, R-307, matched whole: not inside a longer number or name, not part of a path.
ROW_KEY = re.compile(r'(?<![\w/?-])R-(\d+)(?!\w|-\w)')

# The files that keep earlier text as it stood: the search names their hits
# only by count, and neither a split nor the rewrite edits them.
HISTORIES = ('explorations/coordinator/FACTS-history.md', 'explorations/coordinator/POSITIONS-history.md',
             'explorations/fortress-gap-ledger-history.md', 'explorations/coordinator/PLAN-history.md',
             'explorations/microgpt-run-c-handover-history.md')
SPECIFICATION = ('Specification/', 'Specification-1.0-frozen/', 'docs/specification/')   # and its HTML, built from it
FORTRESS = ('.fss', '.fsi')
CODE = ('.py', '.js', '.mjs', '.sh', '.java', '.scala')    # other code: comments only, as Fortress
RANGE_MAX = 12        # a wider range is a span of the ledger, not a list of rows: read, never written out
UNITS = ('rows', 'row', 'entries', 'entry', 'characters', 'chars', 'lines', 'line', 'times', 'tests', 'sites',
         'files', 'cells', 'bytes', 'others', 'more', 'words', 'items', 'steps', 'parts', 'calls', 'errors',
         'failures', 'percent', 's', 'ms', 'seconds', 'minutes', 'hours', 'days', 'MB', 'KB', 'GB')


def is_transcript(path):
    """A transcript, or a part of one kept verbatim: a path with a part that names a transcript, the
    distilled conversations, or the curator's words collected for a post-mortem."""
    parts = path.split('/')
    return any('transcript' in p.lower() for p in parts) or path.startswith('explorations/conversations/') \
        or 'his-words' in parts


def is_frozen(path):
    """A history file or a transcript: text that stays as it stood."""
    return path in HISTORIES or is_transcript(path)


# ---------------------------------------------------------------- keys, matched whole

def key_pattern(key):
    """The regex of one key, F-87, P-48 or R-307, matched whole."""
    return re.compile(r'(?<![\w/?-])' + re.escape(key) + r'(?!\w|-\w)')


def contains(want, text):
    """Whether text holds want, where a number at either end of want is matched whole: 'F-8' is not
    in 'F-87', nor '30' in '307'; a query's substring match, made whole-number."""
    if not want:
        return False
    if not (want[0].isdigit() or want[-1].isdigit()):
        return want in text
    pat = (r'(?<!\d)' if want[0].isdigit() else '') + re.escape(want) + (r'(?!\d)' if want[-1].isdigit() else '')
    return re.search(pat, text) is not None


# ---------------------------------------------------------------- the prose forms of a row citation

SP = r'(?:[ \t ]+|[ \t ]*\n[ \t ]*(?=\S))'     # a space, or a line break inside a paragraph
SPACE = re.compile(SP)
PAREN = re.compile(r'[ \t]?\(')
COLON = re.compile(r':[ \t]+')
LEAD = re.compile(r'(?<![\w/.\-])(?:(?P<sib>[Ss]iblings?:)|(?P<word>[Rr]ows?|ROWS?))')
NUM = re.compile(r'(\d{1,4})(?!\d)(?!,\d{3}(?!\d))(?![A-Za-z_])(?!\.\d)(?!-\d\d-\d\d)(?!:\d\d)')
COMMA = re.compile(r',' + SP + r'?(?:(?i:and|or)' + SP + r')?')
AND = re.compile(SP + r'(?:(?i:and|or)|&)' + SP)
SLASH = re.compile(r'[ \t]?/[ \t]?')
RANGE = re.compile(r'(?:' + SP + r'?(?:–|—|-|\.\.)' + SP + r'?|' + SP + r'(?:to|through|thru)' + SP + r')')
UNIT = re.compile(r'[ \t\u00a0]+(?:%s)\b' % '|'.join(UNITS) + r'|%')     # on the number's own line
# A row's length, as ledger.py's note --check and the passes print it: "row 1129 of 1,200", "(row 1196,
# notes 689)", "notes 664, row 1185", "Refused: row 998, notes 702".
LENGTH_AFTER = re.compile(r'(?:[ \t]+of[ \t]+1,?200\b|,[ \t]*(?:claim|notes)[ \t]+\d)')
LENGTH_BEFORE = re.compile(r'(?:(?:notes|claim)\s+\d+,\s*|Refused:\s*)$')


class Cite:
    """One prose citation of rows: its span, its form, its number tokens and the rows it names."""
    def __init__(self, start, end, form, items, word, sep):
        self.start, self.end = start, end
        self.form = form
        self.items = items        # [(lo token, hi token or None)], a token being (start, end, number)
        self.word = word          # (start, end) of the word "rows" and the space after it, or None (siblings:)
        self.sep = sep            # what joins the word to the first number: ' ', '~', '-', '(', ': '
        self.left = None          # why the rewrite leaves it, or None
        self.notes = []           # what may make "row" not a ledger row here

    @property
    def numbers(self):
        """The rows it names: a range written out, unless it is wider than RANGE_MAX or reversed, when
        it names its two ends, a span of the ledger and not a list of rows."""
        out = []
        for lo, hi in self.items:
            if hi is None:
                out.append(lo[2])
            elif lo[2] < hi[2] and hi[2] - lo[2] + 1 <= RANGE_MAX:
                out += list(range(lo[2], hi[2] + 1))
            else:
                out += [lo[2], hi[2]]
        return out


def _num(text, pos):
    m = NUM.match(text, pos)
    return (m.start(1), m.end(1), int(m.group(1))) if m else None


def _list(text, pos, plural):
    """The items of a list of numbers starting at pos: [(lo, hi or None)], and where it ends."""
    first = _num(text, pos)
    if not first:
        return [], pos
    items, end = [[first, None]], first[1]
    while True:
        m = RANGE.match(text, end) if plural else None
        t = _num(text, m.end()) if m else None
        if t and items[-1][1] is None:
            items[-1][1] = t
            end = t[1]
            continue
        nxt = None
        for sep in ((COMMA, AND, SLASH) if plural else (AND,)):
            m = sep.match(text, end)
            if m:
                nxt = _num(text, m.end())
                if nxt:
                    break
        if not nxt:
            break
        items.append([nxt, None])
        end = nxt[1]
    return [tuple(x) for x in items], end


def _form(word, sep, items, text):
    if word is None:
        return 'siblings: N, M'
    if sep == '-':
        return 'row-N'
    if sep == '~':
        return 'row~N'
    if sep.startswith('('):
        return 'rows (N, M)'
    if sep.startswith(':'):
        return 'rows: N'
    if any(hi is not None for lo, hi in items):
        dash = any(hi is not None and re.fullmatch(r'\s*(?:-|–|—|\.\.)\s*', text[lo[1]:hi[0]]) for lo, hi in items)
        return 'rows N-M' if dash else 'rows N to M'
    if len(items) == 1:
        return 'Row N' if word[:1].isupper() else 'row N'
    if any(text[a[0][1]:b[0][0]].strip() == '/' for a, b in zip(items, items[1:])):
        return 'rows N/M'
    if len(items) == 2 and ',' not in text[items[0][0][1]:items[1][0][0]]:
        return 'rows N and M'
    return 'rows N, M, K'


def parse_rows(text, known=None):
    """Every prose citation of rows in text, in order. known: the ledger's row numbers; a number not in
    it ends a list before it, and a citation whose first number is not in it is left (Cite.left), as
    is a range that is reversed, wider than RANGE_MAX or not all known, and the colon form."""
    out = []
    for m in LEAD.finditer(text):
        c = _parse_at(text, m, known)
        if c is not None:
            out.append(c)
    return out


def _parse_at(text, m, known):
    """The citation that the word or the siblings: of match m opens, or None."""
    word = m.group('word')
    plural = bool(m.group('sib')) or (word or '').lower() == 'rows'
    pos = m.end()
    sep = None
    paren, colon = PAREN.match(text, pos), COLON.match(text, pos)
    if m.group('sib') or not (text.startswith(('-', '~'), pos) or (plural and (paren or colon))):
        s = SPACE.match(text, pos)
        if not s:
            return None
        pos, sep = s.end(), ' '
    elif text.startswith('-', pos) and not plural:
        pos, sep = pos + 1, '-'
    elif text.startswith('~', pos):
        pos, sep = pos + 1, '~'
    elif plural and paren:
        pos, sep = paren.end(), '('
    elif plural and colon:
        pos, sep = colon.end(), ': '
    else:
        return None
    items, end = _list(text, pos, plural)
    if not items:
        return None
    if sep == '-' and (re.match(r'[\w/-]|\.\w', text[end:end + 2])):
        return None                  # part of a name or a path: row-932/REPORT.md
    if sep == '(' and not re.match(r'\s*[);]', text[end:end + 3]):
        return None                  # rows (3 seconds): no list of rows in parentheses
    if word and len(items) == 1 and items[0][1] is None and (
            LENGTH_AFTER.match(text, end) or LENGTH_BEFORE.search(text[max(0, m.start() - 30):m.start()])):
        return None                  # a row's length, not a row
    c = Cite(m.start(), end, None, list(items), None if m.group('sib') else (m.start('word'), pos), sep)
    if sep == '(':
        c.end = end
    # A number followed by a unit counts something: it and the items after it are no rows.
    for i, (lo, hi) in enumerate(c.items):
        u = UNIT.match(text, (hi or lo)[1])
        if u:
            c.notes.append('a number followed by a unit: "%s"' % text[(hi or lo)[0]:u.end()].replace('\n', ' '))
            c.items = c.items[:i]
            break
    if not c.items:
        return None
    # A number that is no row of the ledger ends the list before it.
    if known is not None:
        keep = []
        for lo, hi in c.items:
            if lo[2] not in known or (hi is not None and hi[2] not in known):
                if not keep:
                    c.left = 'not a row of the ledger: %d' % (lo[2] if lo[2] not in known else hi[2])
                    keep = [(lo, hi)]
                break
            keep.append((lo, hi))
        c.items = keep
    c.end = (c.items[-1][1] or c.items[-1][0])[1]
    for lo, hi in c.items:
        if hi is not None and not c.left:
            if hi[2] <= lo[2] or hi[2] - lo[2] + 1 > RANGE_MAX:
                c.left = 'a range of %d to %d: a span of the ledger, not written out' % (lo[2], hi[2])
    if sep == ': ' and not c.left:
        c.left = 'the colon form, which also counts'
    if sep == '(':
        c.word = None                 # the word and the parenthesis stay: rows (R-1100, R-815)
    c.form = _form(word, sep, c.items, text)
    return c


def rewritten(c, text, known=None):
    """The text of citation c in the new form: each row R-N, a range written out, the word dropped
    (kept with its parenthesis in rows (N, M), and siblings: kept)."""
    at = c.items[0][0][0]
    pieces = [] if c.word else [text[c.start:at]]       # the word goes; siblings: and "rows (" stay
    for lo, hi in c.items:
        pieces.append(text[at:lo[0]])
        if hi is None:
            pieces.append('R-%d' % lo[2])
        else:
            pieces.append(', '.join('R-%d' % n for n in range(lo[2], hi[2] + 1) if known is None or n in known))
        at = (hi or lo)[1]
    return ''.join(pieces)


def keyed(text):
    """text with each prose citation of rows written R-N, whatever its numbers: a heading written before
    the rewrite and the same heading after it read alike (`doc:PATH#3. Row 676: ...` finds `3. R-676: ...`)."""
    out, at = [], 0
    for c in parse_rows(text):
        if not c.left:
            out += [text[at:c.start], rewritten(c, text)]
            at = c.end
    return ''.join(out) + text[at:]


# ---------------------------------------------------------------- citations of one item

def new_rows(text):
    """(start, end, number) of each R-N in text."""
    return [(m.start(), m.end(), int(m.group(1))) for m in ROW_KEY.finditer(text)]


def rows_cited(text, own=None, known=None):
    """The row numbers text cites, in either form, each once, in order (own left out)."""
    hits = [(s, n) for s, e, n in new_rows(text)]
    for c in parse_rows(text, known):
        hits += [(c.start, n) for n in c.numbers]
    out = []
    for s, n in sorted(hits, key=lambda x: x[0]):
        if n != own and n not in out:
            out.append(n)
    return out


def key_spans(text, key):
    """(start, end) of each citation of a key in its own form, matched whole; a literal search first."""
    out, at, k = [], 0, len(key)
    while True:
        i = text.find(key, at)
        if i < 0:
            return out
        at = i + 1
        if i and (text[i - 1].isalnum() or text[i - 1] in '_/?-'):
            continue
        rest = text[i + k:i + k + 2]
        if rest[:1].isalnum() or rest[:1] == '_' or (rest[:1] == '-' and rest[1:2].isalnum()):
            continue
        out.append((i, i + k))


OLD_RANGE = re.compile(r'[Rr][Oo][Ww][Ss][ ~]+(\d{1,4})\s*(?:-|–|—|\.\.|to|through|thru)\s*(\d{1,4})')


def spans_citing(text, key, known=None):
    """(start, end) of each citation of key (F-87, P-48 or R-307) in text, in either form for a row. A row's
    prose forms are parsed only before each place its number stands, or a range that holds it."""
    out = set(key_spans(text, key))
    if key.startswith('R-'):
        n = int(key[2:])
        word = str(n)
        at = []
        i = text.find(word)
        while i >= 0:
            if not (i and text[i - 1].isdigit()) and not text[i + len(word):i + len(word) + 1].isdigit():
                at.append(i)
            i = text.find(word, i + 1)
        at += [m.start(1) for m in OLD_RANGE.finditer(text) if int(m.group(1)) < n < int(m.group(2))]
        done = set()
        for p in at:
            for m in LEAD.finditer(text, max(0, p - 400), p):
                if m.start() in done:
                    continue
                done.add(m.start())
                c = _parse_at(text, m, known)
                if c is not None and n in c.numbers:
                    out.add((c.start, c.end))
    return sorted(out)


# ---------------------------------------------------------------- where the rewrite may write

def _fortress_comments(text):
    """(start, end) of each comment of Fortress source, (* ... *), nested, outside string literals."""
    out, i, n, depth, start = [], 0, len(text), 0, 0
    while i < n:
        if depth == 0 and text[i] == '"':
            i += 1
            while i < n and text[i] != '"' and text[i] != '\n':
                i += 2 if text[i] == '\\' else 1
            i += 1
        elif depth == 0 and text[i] == "'" and re.match(r"'(\\.|[^'\\\n])'", text[i:i + 4]):
            i += len(re.match(r"'(\\.|[^'\\\n])'", text[i:i + 4]).group(0))
        elif text.startswith('(*', i) and not text.startswith('(*)', i):
            if depth == 0:
                start = i
            depth += 1
            i += 2
        elif depth and text.startswith('*)', i):
            depth -= 1
            i += 2
            if depth == 0:
                out.append((start, i))
        else:
            i += 1
    if depth:
        out.append((start, n))
    return out


def _code_comments(text, ext):
    """(start, end) of each comment of a source in another language, outside its string literals."""
    out, i, n = [], 0, len(text)
    hash_comment = ext in ('.py', '.sh')
    quotes = ('"""', "'''", '"', "'") if ext == '.py' else ('"', "'", '`') if ext in ('.js', '.mjs') else ('"', "'")
    while i < n:
        c = text[i]
        if hash_comment and c == '#' and (ext == '.py' or i == 0 or text[i - 1] in ' \t\n;'):
            j = text.find('\n', i)
            j = n if j < 0 else j
            out.append((i, j))
            i = j
        elif not hash_comment and text.startswith('//', i):
            j = text.find('\n', i)
            j = n if j < 0 else j
            out.append((i, j))
            i = j
        elif not hash_comment and text.startswith('/*', i):
            j = text.find('*/', i + 2)
            j = n if j < 0 else j + 2
            out.append((i, j))
            i = j
        else:
            q = next((q for q in quotes if text.startswith(q, i)), None)
            if q is None or (q == "'" and ext in ('.java', '.scala') and not re.match(r"'(\\.|[^'\\\n])'", text[i:i + 4])):
                i += 1
                continue
            if q == "'" and ext == '.sh':
                j = text.find("'", i + 1)
                i = n if j < 0 else j + 1
                continue
            i += len(q)
            while i < n and not text.startswith(q, i):
                if len(q) == 1 and text[i] == '\n' and q != '`':
                    break
                i += 2 if text[i] == '\\' else 1
            i += len(q)
    return out


def writable(path, text):
    """The spans of a file's text the rewrite may change, or None for the whole text; [] for none:
    a history file, a transcript and the specification keep their text; in Fortress and other code,
    the comments alone."""
    if is_frozen(path) or path.startswith(SPECIFICATION):
        return []
    ext = os.path.splitext(path)[1]
    if ext in FORTRESS:
        return _fortress_comments(text)
    if ext in CODE:
        return _code_comments(text, ext)
    return None


def code_spans(line):
    """(start, end) of each code span of a markdown line: a run of backticks closed by the next run of the
    same length; in a table line, within each cell, since a span does not cross a cell's pipe."""
    out = []
    cells = [(m.start(), m.end()) for m in re.finditer(r'(?:\\\||[^|])+', line)] if line.lstrip().startswith('|') else [(0, len(line))]
    for a, b in cells:
        runs = [(m.start() + a, m.end() + a) for m in re.finditer(r'`+', line[a:b])]
        i = 0
        while i < len(runs):
            k = runs[i][1] - runs[i][0]
            j = next((j for j in range(i + 1, len(runs)) if runs[j][1] - runs[j][0] == k), None)
            if j is None:
                i += 1
                continue
            out.append((runs[i][0], runs[j][1]))
            i = j + 1
    return out


def inside(spans, a, b):
    return spans is None or any(s <= a and b <= e for s, e in spans)


# ---------------------------------------------------------------- the files

def tracked_files(root):
    """The files of the repository at root, by git's index; outside a git checkout, every file under root."""
    if is_checkout(root):
        out = subprocess.run(['git', '-C', root, 'ls-files', '-z'], capture_output=True, text=True).stdout
        return [f for f in out.split('\0') if f]
    files = []
    for dirpath, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith('.git')]
        for name in names:
            files.append(os.path.relpath(os.path.join(dirpath, name), root))
    return sorted(files)


def read_text(path):
    """A file's text, or None for a binary file or one that is not UTF-8."""
    try:
        with open(path, 'rb') as f:
            data = f.read()
    except OSError:
        return None
    if b'\0' in data[:8000]:
        return None
    try:
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return None


def is_checkout(root):
    p = subprocess.run(['git', '-C', root, 'rev-parse', '--show-toplevel'], capture_output=True, text=True)
    return p.returncode == 0 and os.path.realpath(p.stdout.strip()) == os.path.realpath(root)


def candidates(root, key):
    """The tracked files that may cite key: those holding it (or, for a row, its number) as a whole word,
    and for a row also those holding an old range, whose middle numbers are not written; by git grep where
    root is a checkout, else by reading every file."""
    word = key if key[0] != 'R' else key[2:]
    if is_checkout(root):
        grep = ['git', '-C', root, 'grep', '-l', '-I']
        out = set(subprocess.run(grep + ['-w', '-F', '-e', word], capture_output=True, text=True).stdout.split('\n'))
        if key[0] == 'R':
            out |= set(subprocess.run(grep + ['-E', '-e', RANGE_GREP], capture_output=True, text=True).stdout.split('\n'))
        return sorted(f for f in out if f)
    want = re.compile(r'(?<![\w-])%s(?!\w)' % re.escape(word) + ('|' + RANGE_GREP if key[0] == 'R' else ''))
    out = []
    for f in tracked_files(root):
        t = read_text(os.path.join(root, f))
        if t is not None and want.search(t):
            out.append(f)
    return out


RANGE_GREP = '[Rr][Oo][Ww][Ss][ ~]+[0-9]+[ ]*(-|–|—|to|through|thru)[ ]*[0-9]'


class Hit:
    """One line of a file that cites the key: its path, line number, text and the citation's span in the line."""
    def __init__(self, path, lineno, line, spans):
        self.path, self.lineno, self.line, self.spans = path, lineno, line, spans

    @property
    def where(self):
        return '%s:%d' % (self.path, self.lineno)


def line_hits(path, text, key, known=None):
    """The Hits of key in one file's text, one per line, each citation on the line where it starts."""
    starts = [0] + [m.end() for m in re.finditer('\n', text)]
    lines = text.split('\n')
    by = collections.OrderedDict()
    import bisect
    for a, b in spans_citing(text, key, known):
        i = bisect.bisect_right(starts, a) - 1
        by.setdefault(i, []).append((a - starts[i], b - starts[i]))
    return [Hit(path, i + 1, lines[i], spans) for i, spans in by.items()]


def search(root, key, known=None, skip=()):
    """(hits, frozen): the Hits of key in every tracked file of root but those in skip, and the count of
    lines that cite it in the history files and the transcripts, which are not listed."""
    hits, frozen = [], collections.Counter()
    for f in candidates(root, key):
        if f in skip:
            continue
        text = read_text(os.path.join(root, f))
        if text is None:
            continue
        hs = line_hits(f, text, key, known)
        if is_frozen(f):
            if hs:
                frozen[f] += len(hs)
            continue
        hits += hs
    return hits, frozen


def clip_line(line, spans, width=1200):
    """A line at most width characters long, cut around its first citation and marked with …."""
    if len(line) <= width:
        return line
    a = spans[0][0] if spans else 0
    lo = max(0, a - width // 2)
    hi = min(len(line), lo + width)
    return ('…' if lo else '') + line[lo:hi] + ('…' if hi < len(line) else '')


# ---------------------------------------------------------------- the repoint file of a split

KEEP = 'keep'


class RepointError(Exception):
    pass


def read_repoint(path, key):
    """{file:line: new key or None for keep} from a repoint file: one line each, `FILE:LINE NEW` (a number,
    or R-1173, F-412, P-90) or `FILE:LINE keep N`; blank lines and lines starting # are ignored."""
    kind = key[0]
    old = int(key[2:])
    out, errors = collections.OrderedDict(), []
    with open(path, encoding='utf-8') as f:
        for i, ln in enumerate(f.read().split('\n'), 1):
            s = ln.strip()
            if not s or s.startswith('#'):
                continue
            m = re.match(r'(\S+:\d+)\s+(?:(keep)\s+(?:%s-)?(\d+)|(?:%s-)?(\d+))\s*(?:#.*)?$' % (kind, kind), s)
            if not m:
                errors.append('line %d: not `FILE:LINE NEW` or `FILE:LINE keep %d`: %s' % (i, old, s[:100]))
                continue
            where = m.group(1)
            if m.group(2):
                if int(m.group(3)) != old:
                    errors.append('line %d: keep %s names %s, not %d' % (i, m.group(3), m.group(3), old))
                    continue
                target = None
            else:
                target = '%s-%d' % (kind, int(m.group(4)))
            if where in out and out[where] != target:
                errors.append('line %d: %s is given twice, with different targets' % (i, where))
            out[where] = target
    if errors:
        raise RepointError('the repoint file %s is refused:\n  %s' % (path, '\n  '.join(errors)))
    return out


def coverage(repoint, hits, targets):
    """The problems of a repoint file against the citations found: a citation it does not judge, a place
    it names that cites nothing, a target that is not one of the split's parts."""
    found = {h.where for h in hits}
    out = ['%s is not judged: give it a new number or keep' % h.where for h in hits if h.where not in repoint]
    out += ['%s cites nothing that the split repoints' % w for w in repoint if w not in found]
    out += ['%s: %s is not a part of the split (%s)' % (w, t, ', '.join(sorted(targets))) for w, t in repoint.items()
            if t is not None and t not in targets]
    return out


def skeleton(hits, key, example=None):
    """A repoint file to fill in: each citation found, with its line, as `FILE:LINE keep N`."""
    out = ['# The citations of %s. Give each its new number (`FILE:LINE %s`) or keep it (`FILE:LINE keep %s`).' % (
        key, (example or 'M')[2:] if example and '-' in example else (example or 'M'), key[2:])]
    for h in hits:
        out.append('# ' + clip_line(h.line, h.spans, 300).replace('\n', ' '))
        out.append('%s keep %s' % (h.where, key[2:]))
    return '\n'.join(out) + '\n'


def repoint_line(line, key, new, known=None):
    """line with each citation of key made a citation of new: a key replaced; a row's prose citation
    written in the new form with the number replaced."""
    out = key_pattern(key).sub(new, line)
    if key.startswith('R-'):
        old, nn = int(key[2:]), int(new[2:])
        cites = [c for c in parse_rows(out) if old in c.numbers]
        for c in reversed(cites):
            if c.left and c.left.startswith('a range'):
                raise RepointError('%s: a range is repointed by hand, or kept' % c.left)
            text = rewritten(c, out, known)
            text = re.sub(r'(?<![\w-])R-%d(?!\d)' % old, 'R-%d' % nn, text)
            out = out[:c.start] + text + out[c.end:]
    return out


def write_file(path, text):
    """Replace a file's text in one step, keeping its mode (as ledger.py's write_text does)."""
    import tempfile
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(path)), prefix='.repoint-', suffix='.tmp')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write(text)
        if os.path.exists(path):
            os.chmod(tmp, os.stat(path).st_mode & 0o7777)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def by_file(repoint):
    """{path: {line number: new key}} of a repoint map's moves (keeps left out)."""
    out = collections.defaultdict(dict)
    for where, target in repoint.items():
        if target is not None:
            path, _, n = where.rpartition(':')
            out[path][int(n)] = target
    return out


def repointed_text(text, key, moves, known=None):
    """text with each line named in moves ({line number: new key}) repointed from key, or raise if a line
    named no longer cites key."""
    lines = text.split('\n')
    for n, new in sorted(moves.items()):
        if n > len(lines) or not spans_citing(lines[n - 1], key, known):
            raise RepointError('line %d no longer cites %s' % (n, key))
        lines[n - 1] = repoint_line(lines[n - 1], key, new, known)
    return '\n'.join(lines)


def prepare_plain(root, key, moves_by_file, known=None, skip=()):
    """{full path: new text} for each file in moves_by_file but those in skip, which their own tool writes;
    raise if a line named no longer cites key. Nothing is written: write_all writes them once every other
    check of the split has passed, so a refusal writes nothing."""
    texts = {}
    for path, moves in moves_by_file.items():
        if path in skip:
            continue
        full = os.path.join(root, path)
        text = read_text(full)
        if text is None:
            raise RepointError('%s is no text file' % path)
        try:
            texts[full] = repointed_text(text, key, moves, known)
        except RepointError as e:
            raise RepointError('%s: %s' % (path, e))
    return texts


def write_all(root, texts):
    for full, text in texts.items():
        write_file(full, text)
    return sorted(os.path.relpath(f, root) for f in texts)
