#!/usr/bin/env python3
# Makes skill-changes.html, the page on which the curator reviews the coordinator skill. His words on 2 January 2027: a new review page is to have "the same review
# format as in the old frozen one, with just the delta/diff of changes after the rewrite. It should have been small." So it shows one thing: where the skill of
# today differs from the text that the rewrite of 25 December 2026 left (FROM), the old sentences against the new, each change with its reason.
#
#   python3 skill-changes.py           writes the page anew and prints its counts
#   python3 skill-changes.py --check   writes nothing, and fails if the page is not what its sources say
#   python3 skill-changes.py --places  prints each changed paragraph, with the item that takes it
# Then publish skill-changes.html with the Artifact tool and url = PAGE_URL. A publish without the URL makes a second page.
#
#   python3 skill-changes.py workers [--check | --places]   the same for the texts by which the workers work, since step 4 of the way to climb batch 47:
#                                  worker-changes.html, from worker-changes-since.md. Its files stand under WORKERS, and a new one is added there.
#
# What belongs on the page:
# - The items stand in skill-changes-since.md, whose head says how one is written. The sentences come from git, FROM against HEAD, so commit the skill first.
# - After a change of the skill, run the script. It stops at each changed paragraph that no item takes, and at each item whose place has not changed. Give the
#   paragraph to the item that it belongs to, or write a new item. What came in and went out again since FROM is on no page.
# - No question stands here, no list of what is lost, and no story of how a change was found. A question goes to the curator in the chat.
# - Drafts that wait for his yes: skill-changes-drafts.html, if the file is there, in the form of an item, under "Waiting for your yes".
# - When he has read the page, set FROM to the commit that he read, and empty skill-changes-since.md below its two headings.
# The other two pages have purposes of their own, and no script writes to them from here:
# - OLD_URL, frozen: the changes as they read before the rewrite (skill-changes-before-rewrite.html, from which the look is taken).
# - REWRITE_URL: what the rewrite did, both texts side by side (skills-old-new/).
# Numbers: 260 and on, in the order of the page. 250 to 259 stood on a first version of this page on 2 January 2027 and mean other changes.
import difflib, html, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = HERE + '/../../..'; SKILL = '.claude/skills/coordinator/'
WORKERS = sys.argv[1:2] == ['workers']; ARGS = sys.argv[1 + WORKERS:]
PAGE, ITEMS, DRAFTS = (HERE + ('/worker-changes' if WORKERS else '/skill-changes') + x for x in ('.html', '-since.md', '-drafts.html')); OLD = HERE + '/skill-changes-before-rewrite.html'
WORKERS_URL = ''                            # the page of the workers' texts: empty until it is published, and then its link
PAGE_URL = WORKERS_URL if WORKERS else 'https://claude.ai/artifact/1MgybQ8wDv7F9tpskFeFYC'
OLD_URL = 'https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr'
REWRITE_URL = 'https://claude.ai/artifact/RxLsTaXcB4PEvBTHFfbWrR'
FROM, FIRST = ('e28b3c36a2', 1) if WORKERS else ('0a60cdf5d1', 260)
PARTS = ['SKILL'] + 'delegating record batch road consolidation skill-rewrite pages analysis workbench'.split()
NAME = lambda p: 'SKILL.md' if p == 'SKILL' else 'references/%s.md' % p
if WORKERS:
    SKILL, ROLES = '', 'explorations/coordinator/batch-roles/'
    FILES = {'records': '.claude/skills/fortress-repo/references/records.md', 'manual': 'explorations/coordinator/climb-batch-workflow.md', **{p: ROLES + p + '.md' for p in 'record planner plan-review after-the-batch'.split()}}
    PARTS, NAME = list(FILES), FILES.get
LONG = 1800                                 # a place with more new text than this is folded, as the lists of commands are
def file_at(c, path): return git('show', c + ':' + path) if git('ls-tree', '--name-only', c, '--', path).strip() else ''      # a new file had no text before
def git(*a): return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True, check=True).stdout
def inline(t):
    keep = []
    def hold(s): keep.append(s); return '\0%d\0' % (len(keep) - 1)
    t = re.sub(r'`([^`]+)`', lambda m: hold('<code>%s</code>' % html.escape(m[1], quote=False)), t)
    t = html.escape(t, quote=False)
    t = re.sub(r'(^|[\s(\u201c])"', '\\1\u201c', t).replace('"', '\u201d').replace("'", '\u2019')
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return re.sub('\0(\\d+)\0', lambda m: keep[int(m[1])], t)
bare = lambda l: re.sub(r'^\s*(?:[-*]|\d+\.) +', '', l)
key = lambda l: bare(l).replace('**', '').strip()

# The changed paragraphs
def sections(text):
    out, h, code = {}, '', False
    for l in text.split('\n'):
        code ^= l.startswith('```')
        if not code and (m := re.match(r'#{1,4} (.+)', l)): h = m[1]; continue
        if l.strip(): out.setdefault(h, []).append(l)
    return out
def pairs(a, b):                            # (old, new) for each paragraph that differs, in the order of the text; one of the two can be empty
    out = []; took, gave = set(), {}
    ops = [(a[i:j], b[k:l]) for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != 'equal']
    left = [o for old, _ in ops for o in old]
    for new in (n for _, ns in ops for n in ns):
        best = max(((difflib.SequenceMatcher(None, o.split(), new.split(), autojunk=False).ratio(), x) for x, o in enumerate(left) if x not in took), default=(0, -1))
        if best[0] > .5 and not new.startswith(('|', '    ')): took.add(best[1]); gave[new] = left[best[1]]
    went = {o for x, o in enumerate(left) if x not in took}
    for old, new in ops: out += [(o, '') for o in old if o in went] + [(gave.get(n, ''), n) for n in new if n != gave.get(n)]
    return [(o, n) for o, n in out if key(o) != key(n)]
def places():
    out = []
    for p in PARTS:
        a, b = (sections(file_at(c, SKILL + NAME(p))) for c in (FROM, 'HEAD'))
        for h in list(b) + [h for h in a if h not in b]: out += [dict(part=p, head=h, old=o, new=n, item=None) for o, n in pairs(a.get(h, []), b.get(h, []))]
    return out

# The items
def items():
    out, part = [], 0
    for block in re.split(r'^(?=#{1,2} )', re.sub(r'<!--.*?-->', '', open(ITEMS, encoding='utf-8').read(), flags=re.S), flags=re.M):
        lines = [l for l in block.split('\n') if l.strip()]
        if not lines: continue
        if lines[0].startswith('# '): part += 1; continue
        out.append(dict(part=part, title=lines[0][3:], at=[[x.strip() for x in l[2:].split(' | ', 2)] for l in lines if l.startswith('@ ')], why=[l for l in lines[1:] if not l.startswith('@ ')]))
    return out
def assign(its, ps):
    bad = []
    for named in (True, False):             # first the places with opening words, then those that take the rest of a heading
        for it in its:
            for at in it['at']:
                if (len(at) == 3) != named: continue
                for w in ([x.strip() for x in at[2].split('; ')] if named else ['']):
                    hit = [p for p in ps if p['part'] == at[0] and p['head'] == at[1] and p['item'] is None and any(t and key(t).startswith(w) for t in (p['new'], p['old']))]
                    if not hit: bad.append('No changed paragraph for "%s": %s' % (it['title'], ' | '.join(at[:2] + [w])))
                    for p in hit: p['item'] = it
    return bad + ['No item takes: %s | %s | %s' % (p['part'], p['head'], key(p['new'] or p['old'])[:80]) for p in ps if p['item'] is None]

# The look of a change: old against new, word by word, and of what stayed only the sentence around a change
def short(t, first, last):
    s = re.split(r'(?<=[.:?!]) +(?=["(*`A-Z])', t.strip())
    if first: return t if len(s) < 3 else '... ' + s[-1]
    if last: return t if len(s) < 3 else s[0] + ' ...'
    return t if len(s) < 4 else s[0] + ' ... ' + s[-1]
def marks(a, b):
    ta, tb = (re.findall(r'`[^`]+`|[^\s`]+|\s+|`', x.replace('**', '')) for x in (a, b)); r = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        old, new = ''.join(ta[i:j]), ''.join(tb[k:l])
        if op == 'equal': r.append(('', new)); continue
        if old.strip(): r.append(('cut', old))
        if new.strip(): r.append(('add', new))
        elif new: r.append(('', new))
    runs, cut, add = [], '', ''             # words that stay between two changes join them, so that the marks can be read
    def flush():
        nonlocal cut, add
        if cut.strip() or add.strip(): runs.append(('cut', cut)); runs.append(('add', add))
        elif add: runs.append(('', add))
        cut = add = ''
    for n, (kind, t) in enumerate(r):
        if kind == '' and (not t.strip() or len(t.split()) < 5 and 0 < n < len(r) - 1): cut += t; add += t
        elif kind == 'cut': cut += t
        elif kind == 'add': add += t
        else: flush(); runs.append(('', t))
    flush()
    out = ''
    for n, (k, t) in enumerate(runs):
        lead, t, tail = re.match(r'(\s*)(.*?)(\s*)$', t, re.S).groups()
        if not t: out += lead if k != 'cut' else ''; continue
        if k == '': out += lead + inline(short(t, n == 0, n == len(runs) - 1)) + tail
        else: out += ('' if out.endswith(' ') or not out else ' ' if lead or k == 'cut' or out.endswith('</span>') else '') + '<span class="%s">%s</span>' % (k, inline(t)) + (' ' if tail or k == 'cut' else '')
    return re.sub(r'  +', ' ', out)
def shown(p):
    o, n = p['old'], p['new']; t, cls = (n, 'add') if n else (o, 'cut')
    if o and n: return '<p>%s</p>' % marks(bare(o), bare(n))
    if t.startswith(('|', '    ')): return '<pre><span class="%s">%s</span></pre>' % (cls, html.escape(t.strip(), quote=False))
    return '<p><span class="%s">%s</span></p>' % (cls, inline(re.sub(r'^: ', '', bare(t))))
def change(it, ps):
    out, mine = [], [p for p in ps if p['item'] is it]
    for where in dict.fromkeys((p['part'], p['head']) for p in mine):
        here = [p for p in mine if (p['part'], p['head']) == where]
        out.append('<p class="where-in">%s, %s</p>' % (NAME(where[0]), inline('"%s"' % where[1])))
        text = '\n'.join(shown(p) for p in here).replace('</pre>\n<pre>', '\n')
        if sum(len(p['new']) for p in here) > LONG and any(p['new'].startswith('    ') or p['head'] == 'The lenses' for p in here): text = '<details class="prior"><summary>The changed text, %d words</summary><div>%s</div></details>' % (sum(len(p['new'].split()) for p in here), text)
        out.append(text)
    return '<div class="change solo"><div><span class="side legend"></span>\n%s\n</div></div>' % '\n'.join(out)

WORDS = [('coordinator', 'Coordinating session. The skill speaks to it, so in a sentence of the skill "you" is the coordinator, and "he" or "the curator" is you.'),
    ('clone', 'Copy of the coordinator that starts with the whole conversation.'), ('skill writer', 'Session of its own that makes the edits of a skill.'),
    ('cold read', 'Reading of a change by a worker that was not in the talk, which flags each passage that would send a reader wrong.'),
    ('inventory', 'List of what stands open in the talk and in the workers\' reports.'), ('hook', 'Command that Claude Code runs at a fixed point of a session, such as the arrival of a message.'),
    ('FACTS, POSITIONS, gap ledger', 'Three files of the record: the facts of the tree, your decisions, and the known gaps, a row each.'),
    ('clarity workflow', 'Workflow that rewrites an entry of the record so that it reads on its own.'), ('batch, rung', 'Set of changes to the tree that are planned together; and one change of a batch.'),
    ('gather, gate', 'Stage of a batch that merges the rungs; and full check of the merged tree.'), ('record landing', 'Workflow that brings the record and the workers\' skill in line after a batch.'),
    ('lens', 'Collection of finds from our talk, such as your objections or our agreements.')]
if WORKERS: WORDS = [('you', 'In a sentence of these texts, the worker who reads it. In the reasons, you, the curator.'),
    ('draft', 'Fact that a worker hands over. Another worker, the record\'s writer, decides whether it goes into FACTS, and words it.'),
    ('briefing', 'List of facts, decisions, gaps and sections that the planner gives a worker to read first.'), ('batch record', 'Plan of a batch, with a section for each of its changes.'),
    ('finished patch', 'Change that a probe has built and tried before the batch.'), ('skeptic', 'Worker that attacks another worker\'s change, and mends it.'), ('base', 'Commit from which a batch starts.')] + WORDS[6:10]
CARD = '<section id="l%d" class="part item">\n<h3><span class="num">Change %d</span>%s</h3>\n%s\n<div class="note">%s</div>\n</section>\n'
def cards(groups, ps): return ''.join('<section id="%s" class="part">\n<h2>%s</h2>\n%s</section>\n' % (a, t, ''.join(CARD % (i['n'], i['n'], inline(i['title']), change(i, ps), ''.join('<p>%s</p>' % inline(w) for w in i['why'])) for i in g)) for a, t, g in groups)
def words(): return '<section id="words" class="part">\n<h2>Words used on this page</h2>\n<dl class="gloss">\n%s</dl>\n</section>\n</div>\n' % ''.join('<dt>%s</dt><dd>%s</dd>\n' % (w, inline(m)) for w, m in WORDS)
def page():
    its, ps = items(), places()
    if bad := assign(its, ps): sys.exit('\n'.join(bad))
    for n, it in enumerate(its, FIRST): it['n'] = n
    old = open(OLD, encoding='utf-8').read(); css = old[old.index('<link rel="preconnect"'):old.index('<div class="page">')]; js = old[old.rindex('<script>'):].split('</script>')[0] + '</script>\n'
    css = css.replace('Struck: cut. Underlined: added. Dashed bar: a later change.', 'Struck: cut. Underlined: added.')
    drafts = open(DRAFTS, encoding='utf-8').read() if os.path.exists(DRAFTS) else ''
    groups = [('s%d' % k, t, [i for i in its if i['part'] == k]) for k, t in ((1, 'Changed rules'), (2, 'No rule changed')) if any(i['part'] == k for i in its)]
    lists = ''.join('<h3>%s</h3>\n<ul>\n%s</ul>\n' % (t, ''.join('<li><a href="#l%d">%d &middot; %s</a></li>\n' % (i['n'], i['n'], inline(i['title'])) for i in g)) for _, t, g in groups)
    links = ''.join('<li><a href="#%s">%s</a></li>\n' % x for x in [(a, t) for a, t, _ in groups] + ([('drafts', 'Waiting for your yes')] if drafts else []) + [('words', 'Words used on this page')])
    day = git('log', '-1', '--format=%cd', '--date=format:%-d %B %Y', 'HEAD', '--', *(SKILL + NAME(p) for p in PARTS)).strip()
    if WORKERS: return ''.join([
        '<title>Changes for the workers</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<meta name="description" content="The texts by which the workers of a batch work, since 2 January 2027: the sentences that differ, old against new, each change with its reason.">\n', css,
        '<div class="page">\n<header class="masthead">\n<p class="eyebrow">Fortress revival &middot; the workers\u2019 texts &middot; %s</p>\n<h1>Changes for the workers</h1>\n' % day,
        '<p class="standfirst">What changed before the next batch, at your word of 2 January 2027, \u201cAnd start 1 to 3.\u201d: %d changes in the workers\u2019 skill, in the files of the batch\u2019s roles and in the manual. What changed in the coordinator skill by the same word stands on <a href="https://claude.ai/artifact/1MgybQ8wDv7F9tpskFeFYC">its own page</a>.</p>\n</header>\n' % len(its),
        '<nav class="parts" aria-label="Sections">\n<h2>Sections</h2>\n<ul>\n', links, '</ul>\n', lists, '</nav>\n', cards(groups, ps), words(), js]), '%d changes in %d paragraphs' % (len(its), len(ps))
    out = ['<title>Changes since the rewrite</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<meta name="description" content="The coordinator skill since the rewrite of 25 December 2026: the sentences that differ, old against new, each change with its reason.">\n', css,
        '<div class="page">\n<header class="masthead">\n<p class="eyebrow">Fortress revival &middot; coordinator skill &middot; changes since the rewrite &middot; %s</p>\n<h1>Changes since the rewrite</h1>\n' % day,
        '<p class="standfirst">Where the coordinator skill of today differs from the text that the rewrite of 25 December 2026 left: %d changes. All of them are in the skill. What the rewrite itself did stands on <a href="%s">the page of both texts</a>, and the changes from before it on <a href="%s">the frozen page</a>.%s</p>\n</header>\n' % (len(its), REWRITE_URL, OLD_URL, ' What changed for the workers on 2 January 2027 stands on <a href="%s">a page of its own</a>.' % WORKERS_URL if WORKERS_URL else ''),
        '<nav class="parts" aria-label="Sections">\n<h2>Sections</h2>\n<ul>\n', links, '</ul>\n', lists, '</nav>\n']
    out.append(cards(groups, ps))
    if drafts: out.append('<section id="drafts" class="part">\n<h2>Waiting for your yes</h2>\n%s</section>\n' % drafts)
    out.append(words())
    return ''.join(out) + js, '%d changes, %d of them without a changed rule, in %d paragraphs; the numbers go from %d to %d' % (len(its), len(groups[1][2]), len(ps), FIRST, FIRST + len(its) - 1)

if __name__ == '__main__':
    if ARGS == ['--places']:
        its, ps = items(), places(); bad = assign(its, ps)
        for p in ps: print('%s | %s | %s%s  ->  %s' % (p['part'], p['head'], '' if p['old'] and p['new'] else '+ ' if p['new'] else '- ', key(p['new'] or p['old'])[:60], p['item'] and p['item']['title']))
        sys.exit('\n'.join(bad))
    text, said = page(); print(said)
    if ARGS == ['--check']: sys.exit(0 if os.path.exists(PAGE) and open(PAGE, encoding='utf-8').read() == text else 'The page is not what its sources say: run skill-changes.py')
    open(PAGE, 'w', encoding='utf-8').write(text)
