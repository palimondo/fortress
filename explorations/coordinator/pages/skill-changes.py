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
#    stands. Its first line says what was lost, the line **What that meant:** what came of that for him. Below them comes   - **Mended:** `batch.md`, "The landing": "today's sentence" (commit)     or, with its reason:   - **Left as it is, DAY:** ...
# 2. The changes since then that the curator has not read: skill-changes-2027.html, items 250 and on. Each new change gets its item there, by hand, in the form of
#    those that stand there, with the next number, which the script prints.
# 3. What changed from 25 to 31 December and came onto no page: taken from git between FROM and TO, section by section, with the titles and the reasons
#    from skill-changes-december.md, one for each place.
# 4. What he can still decide: ASKS below, shown at the head. A line goes when he has answered.
# 5. Drafts that wait for his yes: skill-changes-drafts.html, if the file is there, items in the same form.
import difflib, html, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); PAGE = HERE + '/skill-changes.html'; OLD = HERE + '/skill-changes-before-rewrite.html'
PAGE_URL = 'https://claude.ai/artifact/1MgybQ8wDv7F9tpskFeFYC'
OLD_URL = 'https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr'
FILE = HERE + '/../process-engineering/workbench/arcs/rewritten-texts/evidence/approved-changes.md'
STATES = {'A': ('gone', 'Gone, and not at your word'), 'B': ('part', 'Stands in part'), 'C': ('replaced', 'Replaced at your word'), 'D': ('stands', 'It stands')}
ID = r'`[0-9a-f]{8}-[0-9a-f]{4}`'; COMMIT = r'`[0-9a-f]{10}`'

def inline(t):                             # the little Markdown of the file; message IDs, commits and places are shown, but not taken into a selection
    keep = []
    def hold(s): keep.append(s); return '\0%d\0' % (len(keep) - 1)
    def esc(s): return html.escape(s, quote=False)
    t = re.sub(r'(`[^`]+`, "[^"]+"): (?=")', lambda m: hold('<span class="ref">' + inline(m[1]) + ':</span>') + ' ', t)
    t = re.sub(r' \((?:%s|%s)((?:, (?:%s|%s))*)\)' % (ID, COMMIT, ID, COMMIT), lambda m: hold('<span class="ref"> ' + esc(m[0].strip().replace('`', '')) + '</span>'), t)
    t = re.sub(r'%s(, )?' % ID, lambda m: hold('<span class="ref">' + esc(m[0].replace('`', '')) + '</span>'), t)
    t = re.sub(r'`([^`]+)`', lambda m: hold('<code>' + esc(m[1]) + '</code>'), t)
    t = esc(t)
    t = re.sub(r'(^|[\s(\u201c])"', '\\1\u201c', t).replace('"', '\u201d').replace("'", '\u2019')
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
    if mended: cls, label = 'stands', 'This was lost, and it is back since 2 January. You have nothing to decide'
    elif left and 'you read it' in left[0]: cls, label = 'stands', 'The old rule is not back in the skill. You have read this, and it stays so. You have nothing to decide'
    elif left: label = 'This is not back in the skill, and the reason stands below. ' + ('You can decide it' if 'say so' in left[0] else 'You have nothing to decide')
    first = [m for m in c['more'] if m.startswith('**What that meant:**')]
    rest = [m for m in c['more'] if m not in first and m not in mended and m not in left]
    text = c['text'] or next((m for m in rest if m.startswith('Today, ')), ''); rest = [m for m in rest if m != text]
    shown = [text] + first + [m.replace('**Mended:**', '**What stands now:**') for m in mended] + [re.sub(r'^\*\*Left as it is[^*]*\*\*', '**Why it is left so:**', m) for m in left]
    r = ['<aside class="fate %s">' % cls, '<p class="state">%s.</p>' % (label if mended or left else 'Today: ' + label[0].lower() + label[1:])] + ['<p>%s</p>' % inline(p) for p in shown if p]
    if rest: r.append('<details><summary>%s</summary>%s</details>' % ('How it came about', ''.join('<p>%s</p>' % inline(p) for p in rest if p)))
    return '\n'.join(r + ['</aside>'])

# The skill between two commits, section by section
ROOT = HERE + '/../../..'; SKILL = '.claude/skills/coordinator/'; FROM, TO = '0a60cdf5d1', '82d8a25324'
DECEMBER = HERE + '/skill-changes-december.md'
def whys():                                # our words on each place of 25 to 31 December: its title and its reasons
    out = {}
    for part in re.split(r'^## ', open(DECEMBER, encoding='utf-8').read(), flags=re.M)[1:]:
        head, title, *lines = [l for l in part.split('\n') if l.strip()]; out[tuple(head.split(' | '))] = (title, [l[2:] for l in lines])
    return out
ASKS = [('l171', 'Do you want the exact words of a proposed change in the chat too, or only on this page?'),
    ('d-skill-the-curator-s-role-and-decisions', 'From what size on does a run outside a batch wait for your go?'),
    ('d-delegating-ways-to-start-a-worker', 'Does a change of a file that tells a workflow\'s workers what to do need your yes?'),
    ('d-batch-the-landing', 'The clarity workflow takes only facts with at least 40 changed words. Do you want another number?')]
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
    items = []; why = whys()
    for f in ['SKILL.md'] + ['references/%s.md' % n for n in 'delegating record batch road consolidation skill-rewrite pages analysis workbench'.split()]:
        a, b, now = (sections(git('show', '%s:%s%s' % (c, SKILL, f))) for c in (FROM, TO, 'HEAD'))
        for h in list(b) + [h for h in a if h not in b]:
            if a.get(h) == b.get(h): continue
            late = [p for p in b.get(h, []) if p not in a.get(h, []) and p not in now.get(h, [])]
            if (f, h) not in why: sys.exit('skill-changes-december.md has no words on the place %s | %s' % (f, h))
            title, reasons = why.pop((f, h))
            if late and not any(x.startswith('**January.**') for x in reasons): sys.exit('This place has changed again since, and its words have no line **January.**: %s | %s' % (f, h))
            items.append((f, h, compared(a.get(h, []), b.get(h, [])), title, reasons))
    if why: sys.exit('skill-changes-december.md speaks of places that did not change: %s' % list(why))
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
    name = lambda n: inline(cs[n]['name']) if cs[n]['part'] in 'AB' else body[n][0]     # what was lost has a title of its own, for his ear
    def item(n): return CARD % ('l%d' % n, 'Change %d' % n, name(n), block(cs[n]) + '\n<details class="prior"><summary>The change as it was made, before the rewrite</summary><div>%s</div></details>' % body[n][1])
    dec = since(); did = []
    for f, h, text, title, reasons in dec:
        sid = 'd-' + re.sub(r'\W+', '-', (f.split('/')[-1][:-3] + '-' + h).lower()).strip('-')
        where = '<p class="where-in">%s, %s</p>\n' % (f, inline('"%s"' % h))
        did.append((sid, f, inline(title), where + text, ''.join('<p>%s</p>' % inline(x) for x in reasons)))
    li = lambda a, t: '<li><a href="#%s">%s</a></li>' % (a, t); ul = lambda ns: '<ul>%s</ul>' % ''.join(li('l%d' % n, '%d &middot; %s' % (n, name(n))) for n in ns)
    nxt = max(list(names) + [int(x) for x in re.findall(r'id="p?l?(\d+)"', drafts)]) + 1
    css = old[old.index('<link rel="preconnect"'):old.index('<div class="page">')]; words = old[old.index('<section id="words"'):]; words = words[:words.index('</section>') + 10]; js = old[old.rindex('<script>'):].split('</script>')[0] + '</script>\n'
    left = [n for n in open_ if any(m.startswith('**Left as it is') for m in cs[n]['more'])]; wait = len(open_) - len(left)
    be = lambda n: 'is' if n == 1 else 'are'
    counts = 'The frozen page has %d changes. %d of them are in the skill as before, and %d %s replaced at your word. %d had been lost, whole or in part.' % (len(cs), len(stand), len(repl), 'was' if len(repl) == 1 else 'were', len(first))
    if mended: counts += ' %d of these %s back in the skill since 2 January.' % (len(mended), be(len(mended)))
    if left: counts += ' %d %s not back, and the reason stands with each.' % (len(left), be(len(left)))
    if wait: counts += ' %d %s still to be mended.' % (wait, be(wait))
    asks = '' if not ASKS else ' %s</p>\n<ul>%s</ul>' % ('One question is open:' if len(ASKS) == 1 else 'These %d questions are open, and each leads to its place:' % len(ASKS), ''.join(li(a, inline(q)) for a, q in ASKS))
    out = ['<title>Skill drafts</title>\n<meta name="claude:search" content="A review page of changes to a project&#39;s coordinator skill, each a numbered item with its place, the changed sentences struck through or underlined, and a short reason. It begins with what a rewriting of the skill made of the earlier changes. It looks like a change log or a tracked-changes review, with a glossary at the end.">\n<meta name="claude:viewport-fit-sides" content="cover">\n', css, CSS,
        '<div class="page">\n<header class="masthead">\n<p class="eyebrow">Fortress revival &middot; coordinator skill &middot; begun on 2 January 2027</p>\n<h1>Changes of the coordinator skill, since the rewrite</h1>\n',
        '<p class="standfirst">On this page you review the changes of the coordinator skill from 2 January 2027 on. Each new change gets an item here. The older changes, as they read before the rewrite of 25 December, stand on <a href="%s">the frozen page</a>, with your comments.</p>\n' % OLD_URL,
        '<div class="note"><p><strong>What became of the older changes.</strong> %s</p>\n' % counts,
        '<p><strong>Who is meant.</strong> The skill speaks to the coordinator. So in a sentence of the skill, &ldquo;you&rdquo; is the coordinator, and &ldquo;he&rdquo; or &ldquo;the curator&rdquo; is you. Beside these sentences we speak to you.</p>\n',
        '<p><strong>What you can decide.</strong> All that stands here is in the skill already, and you can have any of it changed.%s%s\n</div>\n' % (asks, '' if asks else '</p>'),
        '</header>\n<nav class="parts" aria-label="Sections">\n<h2>Sections</h2>\n<ul>', li('lost', 'Lost, whole or in part: %d' % len(first)), li('new', 'New in January: %d' % len(names)), li('december', '25 to 31 December, never on a page: %d places' % len(did)), li('drafts', 'Waiting for your yes'), li('stand', 'The %d that stand or were replaced' % (len(repl) + len(stand))), li('words', 'Words used on this page'), '</ul>\n',
        '<h3>Lost, whole or in part</h3>\n', ul(first), '<h3>January</h3>\n<ul>', ''.join(li('l%d' % n, '%d &middot; %s' % (n, t)) for n, t in names.items()), '</ul>\n<h3>25 to 31 December</h3>\n<ul>', ''.join(li(a, t) for a, f, t, _, _ in did), '</ul>\n</nav>\n',
        '<section id="lost" class="part">\n<h2>Lost, whole or in part</h2>\n<p>These changes had been in the skill, and then all or a part of each was gone. Most went with the rewrite of 25 December. The weightiest come first. Each item says what was lost, what that meant, and what stands now.</p>\n', ''.join(item(n) for n in first), '</section>\n',
        '<section id="new" class="part">\n<h2>New in January</h2>\n<p>All of these are in the skill already.</p>\n', new, '</section>\n',
        '<section id="december" class="part">\n<h2>25 to 31 December, never on a page</h2>\n<p>These places of the skill changed after the rewrite of 25 December, and no page showed it to you. They stand in the order of the skill. Each title says what changed. Then come the sentences. What the rewrite had is struck through, and what came in by 31 December is underlined. Why it changed stands below them.</p>\n',
        ''.join(CARD % (a, 'Place %d of %d' % (k, len(did)), t, '<div class="change solo"><div><span class="side legend"></span>\n%s\n</div></div>\n<div class="note">%s</div>' % (x, w)) for k, (a, f, t, x, w) in enumerate(did, 1)), '</section>\n',
        '<section id="drafts" class="part">\n<h2>Waiting for your yes</h2>\n', drafts or '<p>No draft is on the page.</p>\n', '</section>\n',
        '<section id="stand" class="part">\n<h2>The ones that stand, or were replaced at your word</h2>\n<p>You have nothing to decide here. First come the %d that were replaced at your word, then the %d that stand, in the order of the frozen page. With each that stands, you hear the sentence of today&rsquo;s skill that asks for the same.</p>\n' % (len(repl), len(stand)), ''.join(item(n) for n in repl + stand), '</section>\n', words, '\n</div>\n', js]
    for a, _ in ASKS:
        if 'id="%s"' % a not in ''.join(out): sys.exit('ASKS leads to no place: ' + a)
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
