#!/usr/bin/env python3
# Makes the page of skill drafts, skill-changes.html: the page on which the curator reviews each change of the coordinator skill, from 2 January 2027 on. His words
# that day: "the page where I commented before a moment was the frozen one. That is supposed to hold the be[fore] rewrite state of changes. We need a new version of
# the same, for current reviews." The page before it, skill-changes-before-rewrite.html, is frozen, and no script and no worker writes to it.
#
#   python3 skill-changes.py           writes the page anew and prints its counts
#   python3 skill-changes.py --check   writes nothing, and fails if the page is not what its sources say
# Then publish skill-changes.html with the Artifact tool and url = PAGE_URL below. A publish without the URL makes a second page.
#
# What stands on it, and where a worker writes:
# 1. The changes up to 24 December 2026, each with what the rewriting of 25 December made of it. Source:
#    ../process-engineering/workbench/arcs/rewritten-texts/evidence/approved-changes.md. When one of its sections A or B is mended, its bullet stays where it
#    stands and gets a line below it:   - **Mended:** `batch.md`, "The landing": "today's sentence" (commit)     or, with its reason:   - **Left as it is, DAY:** ...
# 2. The changes since then that the curator has not read: skill-changes-2027.html, items 250 and on. Each new change gets its item there, by hand, in the form of
#    those that stand there, with the next number, which the script prints.
# 3. What changed from 25 to 31 December and came onto no page: taken from git between FROM and TO, section by section, with the reasons in WHY.
# 4. Drafts that wait for his yes: skill-changes-drafts.html, if the file is there, items in the same form.
import difflib, html, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PAGE = HERE + '/skill-changes.html'; OLD = HERE + '/skill-changes-before-rewrite.html'
PAGE_URL = 'https://claude.ai/artifact/1MgybQ8wDv7F9tpskFeFYC'
OLD_URL = 'https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr'
FILE = HERE + '/../process-engineering/workbench/arcs/rewritten-texts/evidence/approved-changes.md'
STATES = {'A': ('gone', 'Gone, and not at your word'), 'B': ('part', 'Stands in part'), 'C': ('replaced', 'Replaced at your word'), 'D': ('stands', 'Stands')}
ID = r'`[0-9a-f]{8}-[0-9a-f]{4}`'; COMMIT = r'`[0-9a-f]{10}`'

def inline(t):                             # the little Markdown of the file; message IDs, commits and places are shown, but not taken into a selection
    keep = []
    def hold(s): keep.append(s); return '\0%d\0' % (len(keep) - 1)
    def esc(s): return html.escape(s, quote=False)
    t = re.sub(r'(`[^`]+`, "[^"]+"): (?=")', lambda m: hold('<span class="ref">' + inline(m[1]) + ':</span> '), t)
    t = re.sub(r' \((?:%s|%s)((?:, (?:%s|%s))*)\)' % (ID, COMMIT, ID, COMMIT), lambda m: hold('<span class="ref"> ' + esc(m[0].strip().replace('`', '')) + '</span>'), t)
    t = re.sub(r'%s(, )?' % ID, lambda m: hold('<span class="ref">' + esc(m[0].replace('`', '')) + '</span>'), t)
    t = re.sub(r'`([^`]+)`', lambda m: hold('<code>' + esc(m[1]) + '</code>'), t)
    t = esc(t)
    t = re.sub(r'(^|[\s(\u201c\0])"', '\\1\u201c', t).replace('"', '\u201d').replace("'", '\u2019')
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    while '\0' in t: t = re.sub('\0(\\d+)\0', lambda m: keep[int(m[1])], t)
    return t

def changes():
    out, part, cur = {}, '', None
    for line in open(FILE, encoding='utf-8').read().split('\n'):
        if m := re.match(r'## ([A-D])\. ', line): part, cur = m[1], None; continue
        if line.startswith('## '): part, cur = '', None; continue
        if part and (m := re.match(r'- \*\*(\d+), (.+?)\*\* ?(.*)', line)): cur = out[int(m[1])] = dict(part=part, name=m[2].rstrip('.'), text=m[3], more=[])
        elif cur and line.startswith('  - '): cur['more'].append(line[4:])
        elif cur and line.strip(): sys.exit('approved-changes.md has a line that no change takes: ' + line)
    return out

def block(c):
    cls, label = STATES[c['part']]; mended = [m for m in c['more'] if m.startswith('**Mended:**')]
    left = [m for m in c['more'] if m.startswith('**Left as it is')]
    if mended: cls, label = 'stands', 'Mended on 2 January, and it stands'
    elif left: label = 'Stands in part, and is left so'
    first = [m for m in c['more'] if m.startswith(('**Done differently:**', '**What is done differently:**'))]
    rest = [m for m in c['more'] if m not in first and m not in mended and m not in left]
    text = c['text'] or next((m for m in rest if m.startswith('Today, ')), ''); rest = [m for m in rest if m != text]
    shown = [text] + first + left
    body = [m[len('**Mended:**'):].strip() for m in mended]
    if mended: rest, shown = shown + rest, []
    r = ['<aside class="fate %s">' % cls, '<p class="state">Today: %s.</p>' % (label[0].lower() + label[1:])] + ['<p>%s</p>' % inline(p) for p in body + shown if p]
    if rest: r.append('<details><summary>%s</summary>%s</details>' % ('What was missing' if mended else 'How it came about', ''.join('<p>%s</p>' % inline(p) for p in rest if p)))
    return '\n'.join(r + ['</aside>'])

# The skill between two commits, section by section
ROOT = HERE + '/../../..'; SKILL = '.claude/skills/coordinator/'; FROM, TO = '0a60cdf5d1', '82d8a25324'
WHY = [  # what a group of commits was for, in words that can be heard
    ('25 December, until 15:11 UTC', 'Rules that the rewrite had lost came back, and were then worked into the principles beside them. You saw the main sentences in the chat that afternoon and preferred them to going back to the night&rsquo;s text.',
     'e3ddbf0aab 928babf178 b4a64dc1b4 de7cd60b99 88f6025187 78f22cf704'),
    ('25 and 26 December', 'The clarity workflow also goes over the new facts that a batch brings. A test had found a misleading sentence in 11 of 16 of them.', 'd046d134bb aa7e09ec8f 2c91720c6b 9a040e62ba'),
    ('25 and 26 December', 'The planner got a file of its own that begins with reading the record, and the boot prints the facts under your decisions first.', 'badc47b350 9ec85f0848 ae7138bb2c'),
    ('25 December', 'Each remedy to our own way of working names the test that will show whether it worked, and the review after a batch asks for the answer.', '0bbfb4d5ef 7eb83ca560'),
    ('26 December', 'Three small places: the facts that the clarity workflow leaves out are named, the story on the revival page is kept up, and a scout says what it did not find and where it searched.', '1833f2d8dc 0a7ae31dfb'),
    ('26 December', 'What the checker count counts was put right.', '1b064c017e'),
    ('26 December', 'The inventory came in: a fresh reader lists what stands open in the talk. And what stands open gets a home before you hear of it.', '1704ef805f 415c92cde6'),
    ('26 December', 'The sentence that everything here is public research took the place of a rule on private matters that the coordinator had made.', '90f3a66372 4634d42f45'),
    ('28 December', 'Your order that whoever commits also pushes, at once.', '9507654c8f da7e6de1cd'),
    ('28 December', 'A step for the revival page that a script does by now.', '3e8a2f1029 b992e10d64'),
    ('28 December', 'What a gap is, by your words, and what becomes of the known gaps in the files that a change edits.', 'ee673777c7 de03ccb6df'),
    ('31 December', 'How a question on our own past is answered: the earlier studies first, then the marked talk, and a search for words last.', '8c2d90d2da 93790904f5 816e8747f7 7b2364a8c0 15bb5bb87b 9019f8e4e8'),
    ('31 December', 'Who decides what, brought to your words. You allowed these to land before you had read them.', 'c364843f11 f3888da539 96a5cd7be2'),
    ('31 December', 'Principles sharpened, so that orders of yours that the rewrite had dropped follow from them again. You had said: &ldquo;Settle it from my words.&rdquo;', '4652d9800e 2db9fdf896 d3a7b3bd3e')]
def git(*a): return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True).stdout
def sections(text):
    out, h, code = {}, '', False
    for l in text.split('\n'):
        code ^= l.startswith('```')
        if not code and (m := re.match(r'#{1,4} (.+)', l)): h = m[1]; continue
        if l.strip(): out.setdefault(h, []).append(l)
    return out
def marks(a, b):                           # one paragraph, old against new, word by word
    ta, tb = (re.findall(r'`[^`]+`|[^\s`]+|\s+|`', x.replace('**', '')) for x in (a, b)); r = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        old, new = ''.join(ta[i:j]), ''.join(tb[k:l])
        if op == 'equal': r.append(('', new)); continue
        if old.strip(): r.append(('cut', old))
        if new.strip(): r.append(('add', new))
        elif new: r.append(('', new))
    out = []                               # a word that stays between two changes joins them, so that the marks can be read
    for n, (kind, t) in enumerate(r):
        if kind == '' and len(t.split()) < 5 and 0 < n < len(r) - 1 and t.strip(): out.append(('both', t))
        else: out.append((kind, t))
    runs, cut, add = [], '', ''
    def flush():
        nonlocal cut, add
        if cut.strip(): runs.append('<span class="cut">%s</span> ' % inline(cut.strip()))
        if add.strip(): runs.append('<span class="add">%s</span> ' % inline(add.strip()))
        cut = add = ''
    for kind, t in out:
        if kind == 'cut': cut += t
        elif kind == 'add': add += t
        elif kind == 'both': cut += t; add += t
        else: flush(); runs.append(inline(t.strip()) + ' ' if t.strip() else '')
    flush(); return ''.join(runs)
def strip(l): return re.sub(r'^\s*(?:[-*:]|\d+\.) +', '', l)
def para(l, cls):
    if l.startswith(('|', '    ', '```')): return '<pre>%s</pre>' % (('<span class="%s">%s</span>' % (cls, html.escape(l.strip(), quote=False))) if cls else html.escape(l.strip(), quote=False))
    return '<p><span class="%s">%s</span></p>' % (cls, inline(strip(l)))
def compared(a, b):                        # the paragraphs of a section that differ
    out = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal': continue
        old, new = a[i:j], b[k:l]; used = set(); at = len(out)
        for n in new:
            best = max(((difflib.SequenceMatcher(None, o.split(), n.split(), autojunk=False).ratio(), x) for x, o in enumerate(old) if x not in used), default=(0, -1))
            if best[0] > .62 and not n.startswith(('|', '    ')): used.add(best[1]); out.append('<p>%s</p>' % marks(strip(old[best[1]]), strip(n)))
            else: out.append(para(n, 'add'))
        out[at:at] = [para(o, 'cut') for x, o in enumerate(old) if x not in used]     # what went stands before what came
    return '\n'.join(out).replace('</pre>\n<pre>', '\n')
def since():
    items = []; why = {c: n for n, (_, _, cs) in enumerate(WHY) for c in cs.split()}
    for f in ['SKILL.md'] + ['references/%s.md' % n for n in 'delegating record batch road consolidation skill-rewrite pages analysis workbench'.split()]:
        a, b, now = (sections(git('show', '%s:%s%s' % (c, SKILL, f))) for c in (FROM, TO, 'HEAD')); because = {}
        for c in git('log', '--no-merges', '--format=%h', '--abbrev=10', FROM + '..' + TO, '--', SKILL + f).split():
            x, y = sections(git('show', '%s^:%s%s' % (c, SKILL, f))), sections(git('show', '%s:%s%s' % (c, SKILL, f)))
            if c not in why: sys.exit('WHY names no reason for the commit ' + c)
            for h in {**x, **y}:
                if x.get(h) != y.get(h): because.setdefault(h, set()).add(why[c])
        for h in list(b) + [h for h in a if h not in b]:
            if a.get(h) == b.get(h): continue
            late = [p for p in b.get(h, []) if p not in a.get(h, []) and p not in now.get(h, [])]
            items.append((f, h, compared(a.get(h, []), b.get(h, [])), sorted(because.get(h, ())), bool(late)))
    return items

CARD = '<section id="%s" class="part item">\n<h3><span class="num">%s</span>%s</h3>\n%s\n</section>\n'
def page():
    old = open(OLD, encoding='utf-8').read(); cs = changes()
    body = {int(n): (t.strip(), b.strip()) for n, t, b in re.findall(r'<section id="l(\d+)" class="part item">\n<h3><span class="num">.*?</span>(.*?)</h3>(.*?)</section>', old, re.S)}
    new = open(HERE + '/skill-changes-2027.html', encoding='utf-8').read(); names = {int(n): t.strip() for n, t in re.findall(r'<section id="l(\d+)" class="part item">\n<h3><span class="num">.*?</span>(.*?)</h3>', new)}
    drafts = HERE + '/skill-changes-drafts.html'; drafts = open(drafts, encoding='utf-8').read() if os.path.exists(drafts) else ''
    cs = {n: c for n, c in cs.items() if n in body}
    if set(body) != set(cs): sys.exit('On the frozen page and not in approved-changes.md: %s' % sorted(set(body) - set(cs)))
    back = lambda n: any(m.startswith('**Mended:**') for m in cs[n]['more'])
    of = lambda p: [n for n in cs if cs[n]['part'] == p]
    first = of('A') + of('B'); repl = sorted(of('C')); stand = sorted(of('D')); open_, mended = [n for n in first if not back(n)], [n for n in first if back(n)]
    def item(n): return CARD % ('l%d' % n, 'Change %d' % n, body[n][0], block(cs[n]) + '\n<details class="prior"><summary>The change as it was made, before the rewrite</summary><div>%s</div></details>' % body[n][1])
    dec = since(); did = []
    for k, (f, h, text, why, late) in enumerate(dec):
        sid = 'd-' + re.sub(r'\W+', '-', (f.split('/')[-1][:-3] + '-' + h).lower()).strip('-')
        reasons = ''.join('<p><strong>%s.</strong> %s</p>' % (WHY[w][0], WHY[w][1]) for w in why)
        did.append((sid, f, html.escape(h, quote=False).replace("'", '&rsquo;'), text, reasons + ('<p>A part of these words has changed again since, in January.</p>' if late else '')))
    li = lambda a, t: '<li><a href="#%s">%s</a></li>' % (a, t); ul = lambda ns: '<ul>%s</ul>' % ''.join(li('l%d' % n, '%d &middot; %s' % (n, body[n][0])) for n in ns)
    nxt = max(list(names) + [int(x) for x in re.findall(r'id="p?l?(\d+)"', drafts)]) + 1
    css = old[old.index('<link rel="preconnect"'):old.index('<div class="page">')]; words = old[old.index('<section id="words"'):]; words = words[:words.index('</section>') + 10]; js = old[old.rindex('<script>'):].split('</script>')[0] + '</script>\n'
    left = [n for n in open_ if any(m.startswith('**Left as it is') for m in cs[n]['more'])]; wait = len(open_) - len(left)
    counts = '%d stood after it, and %d %s replaced at your word. %d had lost something or were gone.' % (len(stand), len(repl), 'was' if len(repl) == 1 else 'were', len(first))
    if mended: counts += ' %d of these %s mended on 2 January and stand again.' % (len(mended), 'was' if len(mended) == 1 else 'were')
    if left: counts += ' %d %s left as %s, each with the reason, and you can take any of them back.' % (len(left), 'is' if len(left) == 1 else 'are', 'it is' if len(left) == 1 else 'they are')
    if wait: counts += ' %d %s still to be mended.' % (wait, 'is' if wait == 1 else 'are')
    out = ['<title>Skill drafts</title>\n<meta name="claude:search" content="A review page of changes to a project&#39;s coordinator skill, each a numbered item with its place, the changed sentences struck through or underlined, and a short reason. It begins with what a rewriting of the skill made of the earlier changes. It looks like a change log or a tracked-changes review, with a glossary at the end.">\n<meta name="claude:viewport-fit-sides" content="cover">\n', css, CSS,
        '<div class="page">\n<header class="masthead">\n<p class="eyebrow">Fortress revival &middot; coordinator skill &middot; begun on 2 January 2027</p>\n<h1>Changes of the coordinator skill, since the rewrite</h1>\n',
        '<p class="standfirst">For your reviews from 2 January 2027 on. Each new change of the skill comes onto this page. The changes as they read before the rewrite of 25 December stand on <a href="%s">the frozen page</a>, with your comments.</p>\n' % OLD_URL,
        '<div class="note"><p><strong>What the rewrite made of the %d changes on the frozen page.</strong> %s On this page, &ldquo;he&rdquo; is you.</p></div>\n' % (len(cs), counts),
        '</header>\n<nav class="parts" aria-label="Sections">\n<h2>Sections</h2>\n<ul>', li('lost', 'What the rewrite lost or bent: %d' % len(first)), li('new', 'New in January: %d' % len(names)), li('december', '25 to 31 December, never on a page: %d places' % len(did)), li('drafts', 'Waiting for your yes'), li('stand', 'The %d that stand or were replaced' % (len(repl) + len(stand))), li('words', 'Words used on this page'), '</ul>\n',
        '<h3>Lost or bent</h3>\n', ul(first), '<h3>January</h3>\n<ul>', ''.join(li('l%d' % n, '%d &middot; %s' % (n, t)) for n, t in names.items()), '</ul>\n<h3>25 to 31 December</h3>\n<ul>', ''.join(li(a, '%s &middot; %s' % (f.split('/')[-1], t)) for a, f, t, _, _ in did), '</ul>\n</nav>\n',
        '<section id="lost" class="part">\n<h2>What the rewrite lost or bent</h2>\n<p>The weightiest come first. Each says what stands today, and what was lost. 227 went on 28 December and 149 on the 31st, all the others with the rewrite.</p>\n', ''.join(item(n) for n in first), '</section>\n',
        '<section id="new" class="part">\n<h2>New in January</h2>\n', new, '</section>\n',
        '<section id="december" class="part">\n<h2>25 to 31 December, never on a page</h2>\n<p>What changed after the rewrite landed, by the place in the skill where it stands. Struck through is the text of the rewrite, underlined is the text of 31 December. Below each place stands why.</p>\n',
        ''.join(CARD % (a, f, t, '<div class="change solo"><div><span class="side legend"></span>\n%s\n</div></div>\n<div class="note">%s</div>' % (x, w)) for a, f, t, x, w in did), '</section>\n',
        '<section id="drafts" class="part">\n<h2>Waiting for your yes</h2>\n', drafts or '<p>No draft is on the page.</p>\n', '</section>\n',
        '<section id="stand" class="part">\n<h2>The ones that stand, or were replaced at your word</h2>\n<p>%d replaced, then %d that stand, in the order of the frozen page.</p>\n' % (len(repl), len(stand)), ''.join(item(n) for n in repl + stand), '</section>\n', words, '\n</div>\n', js]
    return ''.join(out), 'lost or bent %d (mended %d), January %d, December %d places, replaced %d, stand %d; the next number is %d' % (len(first), len(mended), len(names), len(did), len(repl), len(stand), nxt)

CSS = '''<style>
aside.fate { border: 1px solid var(--rule); border-left: 4px solid var(--accent); border-radius: 0 6px 6px 0; padding: .5rem .75rem; margin: .2rem 0 .4rem; max-width: 65ch; }
aside.fate.part { border-left-color: var(--note-rule); background: var(--note-bg); }
aside.fate.gone { border-left-color: var(--cut-rule); background: var(--cut-bg); }
aside.fate.replaced { border-left-color: var(--muted); }
aside.fate p { margin: 0 0 .35rem; font-size: .95rem; }
aside.fate .state { font-weight: 700; }
aside.fate summary { cursor: pointer; font-family: var(--mono); font-size: .74rem; font-weight: 600; color: var(--accent); padding: .3rem 0; }
aside.fate .ref, .fate-head .ref { font-size: .82rem; color: var(--muted); -webkit-user-select: none; user-select: none; overflow-wrap: anywhere; }
.fate-head ul { margin-bottom: .5rem; }
</style>
'''

if __name__ == '__main__':
    text, said = page(); print(said)
    if sys.argv[1:] == ['--check']: sys.exit(0 if os.path.exists(PAGE) and open(PAGE, encoding='utf-8').read() == text else 'The page is not what its sources say: run skill-changes.py')
    open(PAGE, 'w', encoding='utf-8').write(text)
