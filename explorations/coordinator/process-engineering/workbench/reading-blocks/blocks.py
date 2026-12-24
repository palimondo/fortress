"""blocks.py: what the scripts of this folder share: the texts of the conversation, the way from quoted words to a range of
characters, and the files of the lenses. READING.md beside it says what the lenses are.

A range [a, b] counts characters in the text of one record, from 0, b not included. The text of a record is what its line of the
conversation says, without the white space at both ends: message.content of a message, its text blocks; attachment.prompt of a
message that waited; the words of a comment on a page, which has an ID of its own. Python's text[a:b] gives the words, and so
does jq's .[a:b]. Several messages that reached the coordinator in one record are one text here.
"""
import bisect
import collections
import functools
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(HERE + '/../../../../..')
sys.path.insert(0, ROOT + '/.claude/skills/coordinator/scripts')
sys.dont_write_bytecode = True
import lenses                                       # noqa: E402
import workbench as W                               # noqa: E402
from conversation import text_of                    # noqa: E402

TRIAL = os.environ.get('READING_BASE', '/tmp/claude-0/s/942566632896/scratchpad/reading-trial')       # where the lenses lie on trial
WORD = re.compile(r'[^\W_]+')
LINK = re.compile(r'\]\((?:[^()\s]|\([^()\s]*\))*\)')         # the address of a link, which a copy from the phone lacks
bare = lambda x: x.partition('.')[0]

Text = collections.namedtuple('Text', 'id ts who text part shift')      # shift: where each row of a joined record starts, {row id: characters}, with 'end' of the last


def words_of(text):
    """The words of a text in small letters, each with its place. An address of a link counts for nothing."""
    gone = [m.span() for m in LINK.finditer(text)]
    starts = [a for a, _ in gone]
    out = []
    for m in WORD.finditer(text):
        n = bisect.bisect_right(starts, m.start()) - 1
        if n < 0 or m.start() >= gone[n][1]:
            out.append((m.group().lower(), m.start(), m.end()))
    return out


@functools.lru_cache(None)
def texts(base=None):
    """Every message and every text of the conversation, a Text for each record, in order of time."""
    out = []
    for n, part in enumerate(W.everything(base)[0]):
        c = W.rows(part, base)
        joined, whole = [r for r in c if '.' in r['id'] and r['kind'] == 'curator'], {}
        if joined:
            want = {bare(r['id']) for r in joined}
            whole = {W.short_id(l['uuid']): text_of(l['message']['content']).strip() for l in W.lines_of(part, base) if l['type'] == 'user' and W.short_id(l['uuid']) in want}
        done = {}
        for r in c:
            if r['kind'] not in ('curator', 'coordinator'):
                continue
            one = bare(r['id'])
            if '.' in r['id']:
                if one not in done:
                    done[one] = Text(one, r['ts'], 'curator', whole[one], n, {})
                    out.append(done[one])
                shift = done[one].shift
                shift[r['id']] = whole[one].index(r['text'], shift.get('end', 0))
                shift['end'] = shift[r['id']] + len(r['text'])
            else:
                out.append(Text(one, r['ts'], r['kind'], r['text'], n, {r['id']: 0}))
    return sorted(out, key=lambda t: t.ts)


def place(text, quote):
    """The range of a quote in a text, or None. The words have to stand there in their order, whatever stands between them of
    marks, white space and capitals. "first words ... last words" gives the range from the first to the last of them."""
    have = words_of(text)
    said = [w for w, _, _ in have]
    ends, at = [], 0
    pieces = [p for p in ([w for w, _, _ in words_of(x)] for x in re.split(r'\.\.\.+|\u2026', quote)) if p]
    if not pieces:
        return None

    def find(piece, start):
        return next((n for n in range(start, len(said) - len(piece) + 1) if said[n:n + len(piece)] == piece), None)
    best = None
    first = find(pieces[0], 0)
    while first is not None:                # the shortest stretch that holds all pieces
        n, ok = first + len(pieces[0]), True
        for p in pieces[1:]:
            m = find(p, n)
            if m is None:
                ok = False
                break
            n = m + len(p)
        if not ok:
            break
        if best is None or n - first < best[1] - best[0]:
            best = (first, n)
        first = find(pieces[0], first + 1)
    if best is None:
        return None
    a, b = have[best[0]][1], have[best[1] - 1][2]
    while b < len(text) and text[b] in '.?!':           # the mark that ends the sentence belongs to it
        b += 1
    return [a, b]


def is_open(part):
    return part.open


def store(lens, part, lines, by, on, base=TRIAL, again=True):
    """A lens's file for a part, as lenses.py writes it."""
    return lenses.write_lens(base, lens, part, lines, by, on)


def stored(lens, part, base=TRIAL):
    """The lines of a lens for a part, without the first, which says what the lens is; None without a file."""
    path = lenses.lens_file(base, lens, part.name)
    return lenses.lines(path)[1:] if os.path.exists(path) else None


def commit_of(name):
    """The last commit of a file of this folder, for a lens's "by"."""
    return '%s@%s' % (os.path.relpath(HERE + '/' + name, ROOT), lenses.git('log', '-1', '--format=%h', '--', HERE + '/' + name).stdout.decode().strip() or 'none')
