#!/usr/bin/env python3
"""Builds the page "C5 by Fable": explorations/run-c5/fable/src/MicroGpt.fss whole, block by block, in the
three notations of the microGPT walk-through, with the notes of notes.md above the blocks.

    python3 explorations/run-c5/fable/page/build.py [--strict]

It writes site/index.html and site/fonts/ beside this file; the page is published as an artifact from
there (README.md). index.html is the page's content only: the artifact service wraps it in its own
document skeleton (doctype, charset, viewport), and check.js wraps it the same way. It keeps Fortify's LaTeX and the SVG of each line in tmp/c5-fable-page/, which git ignores.

The notations are the walk-through's, made by its own code (explorations/microgpt-walk/notation.py and
fragments.el), and each line is set as its build.py sets a line of its listing:

    Typeset   Fortify sets the file whole, one output line for each source line; LaTeX and dvisvgm make one
              SVG of each line, drawn in currentColor; a code word in a sentence becomes HTML text.
    Unicode   the file as it is typed. It is in Unicode already: notation.unicode_form leaves every line as
              it is, and the build stops if it does not.
    ASCII     the file on a plain keyboard: the specification's ASCII conversion read backwards
              (ascii_form below). The build stops unless notation.unicode_form takes each ASCII line back to
              the file's line.

Python 3 with fontTools; latex and dvisvgm; emacs, which runs Fortify (Fortify/fortify.el).
With --strict the build also stops on a LaTeX error, on a correction that applies to no line, on a
character that the fonts lack, and on a code word of the notes that has no typeset form.
"""
import html
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
WALK = ROOT / 'explorations' / 'microgpt-walk'
sys.path.insert(0, str(WALK))
import notation                 # noqa: E402
import check_unicode_table      # noqa: E402

PROG = ROOT / 'explorations' / 'run-c5' / 'fable' / 'src'
MAIN = 'MicroGpt.fss'
WORK = ROOT / 'tmp' / 'c5-fable-page'
OUT = HERE / 'site'
GITHUB = 'https://github.com/palimondo/fortress/blob/main/'
FILE_URL = GITHUB + 'explorations/run-c5/fable/src/' + MAIN
TITLE = 'C5 by Fable'

# ---------------------------------------------------------------- what this file adds to the walk-through's tables

# Fortify's output for this file, corrected where it is wrong; the walk-through's own entries are for C4's
# lines and apply to none here, so they are left out (notation.py, OVERRIDES)
notation.OVERRIDES = [
    dict(src='ᵀ', fortify=r'\FortressUnknownCharacter{U+1D40}', fixed=r'\(^{\mathrm{T}}\)',
         why="Fortify prints a box with the code point for the modifier letter T, in a comment (line 18's "
             "'Jᵀ dy'); the letter is set as a raised T."),
]
# the operator of this file that the walk-through's table lacks; checked against operators.tex below
notation.WORDS['ODOT'] = '⊙'
# the typeset form of a code word: Fortify writes \odot, which the walk-through's text never needed
notation.SYMS['odot'] = ' ⊙ '


def check_table():
    """ODOT is the specification's name of ⊙ (operators.tex: U+2299 CIRCLED DOT OPERATOR, ODOT)."""
    names, _ = check_unicode_table.operator_rows(str(ROOT / 'Specification-1.0-frozen'))
    if names.get('ODOT') != {'⊙'}:
        raise SystemExit('the specification does not give ODOT as ⊙: %r' % names.get('ODOT'))


# ---------------------------------------------------------------- ASCII: the specification's conversion read backwards

GREEK_NAME = {v: k for k, v in notation.GREEK.items()}
OP_NAME = {v: k for k, v in notation.WORDS.items() if k != 'BY'}           # × is TIMES, not BY
SHORT_BACK = {u: a for a, u in notation.SHORT}
SEG = re.compile(r'(\(\*.*?\*\)|\(\*.*$|"(?:[^"\\]|\\.)*")')


def ascii_form(src, in_comment=False):
    """One line in Unicode as it is typed in ASCII. Strings and comments stay as they are, as in
    notation.unicode_form. A Greek letter becomes its short name and an operator its word; where the word
    would touch a letter or a digit, an ampersand joins them, which the conversion removes (Appendix E,
    "Eliminating Ampersands"): εA is typed epsilon&A, x·x is typed x&DOT&x.
    Returns (text, still inside a comment?)."""
    if in_comment:
        end = src.find('*)')
        if end < 0:
            return src, True
        rest, still = ascii_form(src[end + 2:])
        return src[:end + 2] + rest, still
    out, still = [], False
    for k, part in enumerate(SEG.split(src)):
        if k % 2:
            out.append(part)
            still = part.startswith('(*') and not part.endswith('*)')
            continue
        pieces = []          # (text, the characters that must not touch it before, and after)
        for ch in part:
            if ch in GREEK_NAME:
                # a Greek letter's name converts when a digit or an underscore follows it, or an underscore
                # stands before it (Appendix E); a letter on either side, or a digit before it, takes an &
                pieces.append((GREEK_NAME[ch], r"[A-Za-z0-9']", r"[A-Za-z']"))
            elif ch in OP_NAME:
                pieces.append((OP_NAME[ch], r"[A-Za-z0-9_']", r"[A-Za-z0-9_']"))
            elif ch in SHORT_BACK:
                pieces.append((SHORT_BACK[ch], None, None))
            elif ord(ch) > 127:
                raise SystemExit('no ASCII form for %r in: %s' % (ch, src))
            else:
                pieces.append((ch, None, None))
        text = ''
        for i, (t, before, after) in enumerate(pieces):
            if before and text and re.match(before, text[-1]):
                text += '&'
            text += t
            nxt = pieces[i + 1][0][:1] if i + 1 < len(pieces) else ''
            if after and nxt and re.match(after, nxt):
                text += '&'
        out.append(text)
    return ''.join(out), still


def to_unicode(asc, in_comment=False):
    """The walk-through's conversion (notation.unicode_form), with the ampersands that it does not remove."""
    text, still = notation.unicode_form(asc, in_comment)
    return re.sub(r'&(?=[^\x00-\x7f])|(?<=[^\x00-\x7f])&', '', text), still


# ---------------------------------------------------------------- the notes

def read_notes():
    """notes.md: [(kind, (first, last) or None, title, paragraphs, refs)]."""
    text = re.sub(r'<!--.*?-->', '', (HERE / 'notes.md').read_text(encoding='utf-8'), flags=re.S)
    out = []
    for chunk in re.split(r'^(?=@intro |@block )', text, flags=re.M):
        if not chunk.strip():
            continue
        head, _, body = chunk.partition('\n')
        body, _, refs = body.partition('\n@refs\n')
        if head.startswith('@intro '):
            kind, span, title = 'intro', None, head[7:].strip()
        else:
            m = re.match(r'@block (\d+)-(\d+) \| (.+)$', head.strip())
            kind, span, title = 'block', (int(m.group(1)), int(m.group(2))), m.group(3)
        out.append((kind, span, title, paras(body), paras(refs)))
    return out


def paras(text):
    """Paragraphs and lists: [('p', text) or ('ul', [items])]."""
    out = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = [l for l in block.split('\n') if l.strip()]
        if not lines:
            continue
        if lines[0].startswith('- '):
            items = []
            for l in lines:
                if l.startswith('- '):
                    items.append(l[2:].strip())
                else:
                    items[-1] += ' ' + l.strip()
            out.append(('ul', items))
        else:
            out.append(('p', ' '.join(l.strip() for l in lines)))
    return out


def esc(text):
    return html.escape(text, quote=False)


NOTATION = None


def code_word(src):
    """A code word of the notes in the three notations, as the walk-through's build.py marks it: the typeset
    form (filled in later), then the ASCII, then the Unicode where it differs. A word may be typed either way."""
    uni = to_unicode(src)[0]
    asc = ascii_form(uni)[0]
    if to_unicode(asc)[0] != uni:
        raise SystemExit('the code word %r does not convert back from ASCII %r' % (src, asc))
    return ('<span class="fc%s">\x02%s\x02<code class="fs">%s</code>%s</span>'
            % (' u' if uni != asc else '', NOTATION.inline(uni), esc(asc),
               '<code class="fu">%s</code>' % esc(uni) if uni != asc else ''))


def inline(text):
    keep = []

    def stash(markup):
        keep.append(markup)
        return '\x00%d\x00' % (len(keep) - 1)

    text = re.sub(r'``([^`]+)``', lambda m: stash('<code>%s</code>' % esc(m.group(1))), text)
    text = re.sub(r'`([^`]+)`', lambda m: stash(code_word(m.group(1))), text)
    text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: stash('<a href="%s">%s</a>' % (html.escape(m.group(2)), esc(m.group(1)))), text)
    text = esc(text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], text)


def blocks_html(items, cls=''):
    out = []
    for kind, data in items:
        if kind == 'p':
            out.append('<p%s>%s</p>' % (cls, inline(data)))
        else:
            out.append('<ul%s>%s</ul>' % (cls, ''.join('<li>%s</li>' % inline(i) for i in data)))
    return '\n'.join(out)


# ---------------------------------------------------------------- the file, block by block

class Source:
    def __init__(self):
        self.lines = (PROG / MAIN).read_text(encoding='utf-8').rstrip('\n').split('\n')
        self.asc, comment = [], False
        for n, line in enumerate(self.lines, 1):
            u, c1 = notation.unicode_form(line, comment)
            if u != line:
                raise SystemExit('line %d is not in Unicode as typed: the conversion gives  %s' % (n, u))
            a, c2 = ascii_form(line, comment)
            back, c3 = to_unicode(a, comment)
            if back != line or not (c1 == c2 == c3):
                raise SystemExit('line %d: the ASCII form  %s  converts back to  %s' % (n, a, back))
            if not all(ord(ch) < 128 for ch in SEG.sub('', a)) and not comment:
                raise SystemExit('line %d: the ASCII form keeps a character outside ASCII: %s' % (n, a))
            self.asc.append(a)
            comment = c1

    def block(self, first, last, rows):
        """Lines first to last in the three notations, as the walk-through's build.py sets a quotation."""
        span = range(first, last + 1)
        indent = min((len(self.lines[n - 1]) - len(self.lines[n - 1].lstrip(' ')) for n in span if self.lines[n - 1].strip()), default=0)
        typeset, asc, uni = [], [], []
        for n in span:
            t = self.lines[n - 1]
            num = '<span class="ln"><a href="%s#L%d" title="%s, line %d">%d</a></span>' % (FILE_URL, n, MAIN, n, n)
            asc.append('<span class="l">%s%s</span>' % (num, esc(self.asc[n - 1][indent:] if t.strip() else '')))
            uni.append('<span class="l">%s%s</span>' % (num, esc(t[indent:] if t.strip() else '')))
            key = NOTATION.line(MAIN, n)
            pad = (len(t) - len(t.lstrip(' ')) - indent) * 0.45 if t.strip() else 0
            rows.append((key, pad))
            typeset.append('<span class="l">%s<span class="tx"%s>\x03%s\x03%.2f\x03</span></span>'
                           % (num, ' style="padding-left:%.2fem"' % pad if pad else '', key, pad))
        return ('<div class="fx src n3" id="L%d-%d" data-kind="code"><div class="fx-r">%s</div>'
                '<pre class="fx-s"><code>%s</code></pre><pre class="fx-s fx-u"><code>%s</code></pre></div>'
                % (first, last, ''.join(typeset), ''.join(asc), ''.join(uni)))


# ---------------------------------------------------------------- the page

CONTROL = ('<div class="notation" role="group" aria-label="How the code is shown"><span class="lab">Code</span>'
           '<span class="seg"><button type="button" data-n="typeset" aria-pressed="false">Typeset</button>'
           '<button type="button" data-n="unicode" aria-pressed="false">Unicode</button>'
           '<button type="button" data-n="source" aria-pressed="false">ASCII</button></span></div>')

# The page's own rules, after the walk-through's reader.css and walk.css. The section and its Select button
# are the house style's (the coordinator's pages); the rest makes the reader's rules fit one page.
PAGE_CSS = '''
:root { --bar-h: 0px; }
.notation { top: env(safe-area-inset-top, 0px); padding: 6px 0; margin: 0; }
body::before { content: ""; position: fixed; top: 0; left: 0; right: 0; height: env(safe-area-inset-top, 0px); background: var(--bg); z-index: 5; }
section.part { border-top: 1px solid var(--rule); padding-top: 18px; min-width: 0; }
section.part h2 .num { display: block; font-family: var(--mono); font-size: .78rem; font-weight: 400; color: var(--muted); letter-spacing: .02em; }
section.part p code, section.part li code { overflow-wrap: anywhere; }
.refs { font-size: .85rem; color: var(--muted); border-top: 1px dashed var(--rule); padding-top: .6rem; margin-top: 1rem; }
.refs-title { font-weight: 700; margin: 0 0 .3rem; }
.refs ul { margin: 0; }
.refs li { max-width: none; }
nav.parts ol { list-style: decimal; padding-left: 1.4rem; columns: auto; }
nav.parts li { margin-bottom: .2rem; }
.fx.n3 { margin-top: .4rem; }
'''

# the control of the three notations (walk.js, part 4) and the Select button (the house style's script)
SCRIPT = '''
(function () {
  'use strict';
  var K = 'c5-fable.notation', FORMS = ['typeset', 'unicode', 'source'], now = 'typeset';
  try { var kept = localStorage.getItem(K); if (FORMS.indexOf(kept) >= 0) now = kept; } catch (e) { /* no storage */ }
  document.documentElement.setAttribute('data-notation', now);
  function setNotation(form) {
    /* the text at the top of the window stays where it is while the blocks change height */
    var top = 44, anchor = null, before = 0, blocks = document.querySelectorAll('.page p, .page .fx, .page h2');
    for (var i = 0; i < blocks.length; i++) {
      var r = blocks[i].getBoundingClientRect();
      if (r.bottom > top && r.height) { anchor = blocks[i]; before = r.top; break; }
    }
    now = form;
    document.documentElement.setAttribute('data-notation', form);
    try { localStorage.setItem(K, form); } catch (e) { /* no storage */ }
    document.querySelectorAll('.notation button').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-n') === form));
    });
    if (anchor) window.scrollBy(0, anchor.getBoundingClientRect().top - before);
  }
  document.querySelectorAll('.notation button').forEach(function (b) {
    b.setAttribute('aria-pressed', String(b.getAttribute('data-n') === now));
    b.addEventListener('click', function () { setNotation(b.getAttribute('data-n')); });
  });
})();
document.querySelectorAll('section.part').forEach(function (sec) {
  var h = sec.querySelector('h2');
  if (!h) return;
  var b = document.createElement('button');
  b.type = 'button';
  b.className = 'sel';
  b.setAttribute('aria-label', 'Select this section to have it read aloud');
  h.appendChild(b);
  b.addEventListener('click', function (e) {
    e.preventDefault();
    var r = document.createRange();
    r.setStart(h, 0);
    var refs = sec.querySelector('.refs');
    if (refs) r.setEndBefore(refs); else r.setEnd(sec, sec.childNodes.length);
    var sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(r);
  });
});
'''


def page(sections, css, fonts_css, commit):
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (sid, esc(title)) for sid, title, _ in sections[1:])
    body = []
    for i, (sid, title, inner) in enumerate(sections):
        num = '<span class="num">%s</span>' % ('Lines ' + sid[1:].replace('-', ' to ') if i else 'Before the code')
        body.append('<section class="part" id="%s">\n<h2>%s%s</h2>\n%s\n</section>' % (sid, num, esc(title), inner))
    return '''<title>%s</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
%s
</style>
<style>
%s
</style>
<div class="page">
<header class="masthead">
<p class="eyebrow">The Fortress revival · microGPT, C5 by Fable</p>
<h1>%s</h1>
<p class="standfirst">Fable's microGPT, the running form, whole: 76 lines in eleven blocks. Each block has a short note on what changed against C4 and C5.</p>
</header>
%s
<nav class="parts" aria-label="Blocks"><h2>The blocks</h2><ol>%s</ol></nav>
%s
<footer class="colophon">Built by <a href="%s">build.py</a> from <a href="%s">MicroGpt.fss</a> at commit %s and the notes in <a href="%s">notes.md</a>. The notations and the typeset lines are made by the walk-through's own code.</footer>
</div>
<script>%s</script>
''' % (TITLE, fonts_css, css, TITLE, CONTROL, toc, '\n'.join(body),
       GITHUB + 'explorations/run-c5/fable/page/build.py', FILE_URL, commit,
       GITHUB + 'explorations/run-c5/fable/page/notes.md', SCRIPT)


def main():
    strict = '--strict' in sys.argv
    global NOTATION
    check_table()
    WORK.mkdir(parents=True, exist_ok=True)
    NOTATION = notation.Fortify(ROOT, PROG, WORK)
    src = Source()
    rows, sections, covered = [], [], []
    for kind, span, title, paras_, refs in read_notes():
        inner = blocks_html(paras_)
        if kind == 'block':
            first, last = span
            covered.extend(range(first, last + 1))
            inner += '\n' + src.block(first, last, rows)
            sid = 'L%d-%d' % (first, last)
        else:
            sid = 'about'
        if refs:
            inner += '\n<div class="refs"><p class="refs-title">Sources</p>\n%s\n</div>' % blocks_html(refs)
        sections.append((sid, title, inner))
    # every line of the file is in one block, in order; a blank line between two blocks may stand alone
    missing = [n for n, l in enumerate(src.lines, 1) if n not in covered and l.strip()]
    if missing or covered != sorted(set(covered)):
        raise SystemExit('the blocks do not hold the file once, in order: lines %s are missing' % missing)
    # the ids of the blocks' sections become their own; the code blocks keep theirs
    sections = [(('b' + sid[1:]) if sid != 'about' else sid, t, inner) for sid, t, inner in sections]
    NOTATION.run()
    NOTATION.render(rows)
    misses = []

    def word(m):
        tex = NOTATION.rows.get('F|' + m.group(1))
        try:
            return '<span class="fr m">%s</span>' % notation.tex_html(tex)
        except (notation.NoHtml, TypeError, AttributeError) as e:
            misses.append((NOTATION.want_frag[m.group(1)], tex, repr(e)))
            return ''

    def fill(text):
        text = re.sub(r'\x03([^\x03]+)\x03([0-9.]+)\x03', lambda m: NOTATION.svg(m.group(1), float(m.group(2))), text)
        return re.sub(r'\x02F\|(\w+)\x02', word, text)

    sections = [(sid, t, fill(inner)) for sid, t, inner in sections]
    OUT.mkdir(parents=True, exist_ok=True)
    for fault in NOTATION.fonts.build(WORK, OUT):
        # A glyph of no width alone in its <text> is a text of no width, which a browser may leave unpainted
        # (notation.Fonts.build; draw_widthless in spec2html.py). The bar of \mapsto in line 18's comment
        # stands in one <text> with the arrow that follows it, so that text has the arrow's width. The
        # fault stands for a glyph that ends its <text>.
        m = re.match(r'font (\S+): the pages leave \d+ glyphs of no width .*: ((?:U\+[0-9A-F]+ ?)+)$', fault)
        if m:
            marks = [chr(int(u[2:], 16)) for u in m.group(2).split()]
            texts = [html.unescape(re.sub(r'<[^>]+>', '', t)) for s in sections for t in
                     re.findall(r"<text class='f-%s-\d+'[^>]*>(.*?)</text>" % re.escape(m.group(1)), s[2], re.S)]
            if all(not t.endswith(c) for t in texts for c in marks):
                continue
        NOTATION.faults.append(fault)
    fonts_css = (OUT / 'tex-fonts.css').read_text(encoding='utf-8')
    (OUT / 'tex-fonts.css').unlink()
    css = '\n'.join([(ROOT / 'docs' / 'microgpt' / 'reader.css').read_text(encoding='utf-8'),
                     (WALK / 'assets' / 'walk.css').read_text(encoding='utf-8'), PAGE_CSS])
    commit = subprocess.run(['git', 'log', '-1', '--format=%h', '--', str(PROG / MAIN)], cwd=ROOT,
                            capture_output=True, text=True).stdout.strip()
    (OUT / 'index.html').write_text(page(sections, css, fonts_css, commit), encoding='utf-8')
    for src_, tex, why in sorted(set(misses)):
        print('code word with no typeset form (it stays as typed):  %s   %s   %s' % (src_, tex, why))
    for f in NOTATION.faults:
        print('FAULT: ' + f)
    print('%d blocks hold %d of the file\'s %d lines; the other %d are blank; %d code words; %d font files' % (
        len(sections) - 1, len(set(covered)), len(src.lines), len(src.lines) - len(set(covered)),
        len(NOTATION.want_frag), len(list((OUT / 'fonts').glob('*.woff2')))))
    if (NOTATION.faults or misses) and strict:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
