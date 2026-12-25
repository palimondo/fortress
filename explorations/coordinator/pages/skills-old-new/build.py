#!/usr/bin/env python3
"""Makes the two pages on which the curator sees both skills old against new: coordinator.html and fortress-repo.html.

  python3 build.py coordinator|fortress-repo         writes the page, and says what is wrong or missing
  python3 build.py --blocks old|new SKILL PART       prints a part's blocks with their numbers
  python3 build.py --said SKILL                      prints what the buttons of the items give to the reading voice

The skills' texts come from git, at the commits OLD and NEW, so no word of them can differ. What is said about each
section stands in coordinator.txt and fortress-repo.txt, in this form:

  = PART | heading | what the part is for         a part of the new skill
  @ Title                                          an item: one section of the new text
  N PART 3-7,9                                     the blocks of the new text that it shows
  O PART 3-7; PART 9                               the blocks of the old text beside them
  L text                                           got lost, and should come back
  G text                                           left out
  A text                                           new
  S text                                           means something else now
  K text                                           stays
  R text                                           a line for the references

Before the first part stand t, d, s and e (title, description, what a search reads, the line above the title), 0 (the
opening), 1, 2 and 3 (what to hear first: lost, shifted, new without his word) and g (a term | its meaning). There,
{{Title}} makes a link to the section of that title.

In a text, <<words>> quotes the old text and [[words]] the new one. The script looks each quotation up in the blocks of its
item (or in the whole old or new skill), and refuses one that does not stand there. "..." in a quotation leaves words out.
"""
import html, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OLD, NEW = '8ba00e9c91', '0a60cdf5d1'
REPO = 'https://github.com/palimondo/fortress/blob'
# the pages as published; each links to the other
PAGES = {'coordinator': 'https://claude.ai/artifact/RxLsTaXcB4PEvBTHFfbWrR', 'fortress-repo': 'https://claude.ai/artifact/1aRCwcFuXZhycC4cB2F4GL'}
LABEL = {'L': 'Got lost', 'S': 'Means something else now', 'A': 'New', 'G': 'Left out', 'K': 'Stays'}


def git(*a): return subprocess.run(['git', '-C', HERE, *a], capture_output=True, text=True, check=True).stdout
def path(skill, part): return f'.claude/skills/{skill}/' + ('SKILL.md' if part == 'SKILL' else f'references/{part}.md')
def parts(commit, skill):
    names = git('ls-tree', '-r', '--name-only', '--full-tree', commit, f'.claude/skills/{skill}').split('\n')
    return [os.path.basename(n)[:-3] for n in names if re.search(r'/(SKILL|references/[^/]+)\.md$', n) and not n.endswith('sources.md')]


def blocks(text):
    """[(kind, text)]; kinds: front, h1 to h4, p, li, term, code, table. A list item keeps what is indented under it."""
    L = text.split('\n'); out = []; i = 0
    if L[0] == '---':
        j = L.index('---', 1); out.append(('front', '\n'.join(L[1:j]))); i = j + 1
    while i < len(L):
        s = L[i]
        if not s.strip(): i += 1; continue
        m = re.match(r'(#+) ', s)
        if m: out.append(('h%d' % len(m[1]), s[len(m[0]):])); i += 1; continue
        if re.match(r'\s*```', s):
            j = i + 1
            while not re.match(r'\s*```', L[j]): j += 1
            b = '\n'.join(L[i:j + 1])
            if s.startswith(' ') and out[-1][0] == 'li': out[-1] = ('li', out[-1][1] + '\n\n' + b)
            else: out.append(('code', b))
            i = j + 1; continue
        if s.startswith('|'):
            j = i
            while j < len(L) and L[j].startswith('|'): j += 1
            out.append(('table', '\n'.join(L[i:j]))); i = j; continue
        li = lambda x: re.match(r'(- |\* |\d+\. )', x)
        j = i + 1
        while j < len(L) and L[j].strip() and not li(L[j]) and not re.match(r'(#+ |\s*```|\|)', L[j]): j += 1
        b = '\n'.join(L[i:j])
        if li(s): out.append(('li', b))
        elif s.startswith('  ') and out and out[-1][0] == 'li': out[-1] = ('li', out[-1][1] + '\n\n' + b)
        elif s.startswith('    '): out.append(('code', '```\n' + b + '\n```'))
        elif re.search(r'\n: ', b): out.append(('term', b))
        else: out.append(('p', b))
        i = j
    return out


# ---- sentences, and which of them stand word for word in the other text

def split(s):
    """The sentences of a paragraph, each with the space behind it, so that joined they give the paragraph again."""
    out = []; a = 0
    for m in re.finditer(r'[.!?:;](?:\*\*|["”)*])*\s+(?=[-A-Z`*"“(\d\[])', s):
        head = s[a:m.end()]
        if head.count('`') % 2 or head.count('**') % 2: continue
        out.append(head); a = m.end()
    out.append(s[a:]); return [x for x in out if x]
def key(x): return re.sub(r'[^a-z0-9]+', ' ', x.lower()).strip()
def lead(s): return re.sub(r'^(- |\* |\d+\. )', '', s)
def keys(texts):
    ks = set()
    for bs in texts.values():
        for k, b in bs:
            if k in ('code', 'table'): ks.update(key(x) for x in b.split('\n'))
            else:
                for line in re.split(r'\n\s*(?:- |\d+\. |```\w*|: )|\n\n', '\n' + lead(b)): ks.update(key(x) for x in split(line.replace('\n', ' ')))
    ks.discard(''); return ks


# ---- Markdown to HTML

def inline(s, link=None):
    out = []
    for i, x in enumerate(re.split(r'(``.+?``|`[^`]+`)', s)):
        if i % 2: out.append('<code>' + html.escape(x.strip('`').strip(), quote=False) + '</code>'); continue
        x = html.escape(x, quote=False)
        x = re.sub(r'(https?://[^\s<>()]+[^\s<>().,;:])', r'<a href="\1">\1</a>', x)
        x = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', x)
        out.append(x)
    r = ''.join(out)
    r = re.sub(r'\[([^\]]+)\]\(OTHER\)', r'<a href="OTHER">\1</a>', r)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', r)
def marked(s, other):
    """A paragraph with each sentence that also stands in the other text in grey."""
    return ''.join(f'<span class="same">{inline(x.rstrip())}</span> ' if key(x) in other and len(key(x)) > 3 else inline(x) for x in split(s.replace('\n', ' ')))
def dedent(s):
    L = s.split('\n'); n = min((len(x) - len(x.lstrip()) for x in L if x.strip()), default=0); return '\n'.join(x[n:] for x in L)
def pre(b, other):
    L = dedent(b).split('\n')[1:-1]; L = dedent('\n'.join(L)).split('\n')
    return '<pre>' + '\n'.join(f'<span class="same">{html.escape(x, quote=False)}</span>' if key(x) in other else html.escape(x, quote=False) for x in L) + '</pre>'
def table(b, other):
    rows = [[c.strip() for c in re.split(r'(?<!\\)\|', r.strip().strip('|'))] for r in b.split('\n')]
    head, body = rows[0], rows[2:]
    out = []
    for r in body:  # a table is one row that scrolls sideways on his phone, so each row becomes a list item
        cells = [(h, c) for h, c in zip(head, r) if c]
        out.append('<li>' + '; '.join((f'{inline(h)}: ' if h else '') + inline(c.replace('\\|', '|')) for h, c in cells) + '</li>')
    return '<ul>' + ''.join(out) + '</ul>'
def nested(b, other):
    """The inside of a list item: its text, then what is indented under it."""
    w = len(b) - len(lead(b)); L = lead(b).split('\n'); i = 0; first = []
    while i < len(L) and L[i].strip() and not re.match(r'\s*(- |\d+\. |```|\|)', L[i]): first.append(L[i].strip()); i += 1
    out = marked(' '.join(first), other); rest = '\n'.join(re.sub(r'^ {0,%d}' % w, '', x) for x in L[i:]).strip('\n')
    return out + (render(blocks(rest), other) if rest.strip() else '')
def render(bs, other):
    out = []; i = 0
    while i < len(bs):
        k, b = bs[i]
        if k == 'li':
            tag = 'ol' if re.match(r'\d', b) else 'ul'
            start = re.match(r'(\d+)', b); at = f' start="{start[1]}"' if start and start[1] != '1' else ''
            items = []
            while i < len(bs) and bs[i][0] == 'li' and bool(re.match(r'\d', bs[i][1])) == (tag == 'ol'): items.append('<li>' + nested(bs[i][1], other) + '</li>'); i += 1
            out.append(f'<{tag}{at}>' + ''.join(items) + f'</{tag}>'); continue
        if k == 'term':
            t, d = re.split(r'\n: ', b, maxsplit=1); out.append(f'<p>{inline(t)}: {marked(d, other)}</p>')
        elif k == 'code': out.append(pre(b, other))
        elif k == 'table': out.append(table(b, other))
        elif k == 'front': out.append('<p>' + marked(re.sub(r'^name:.*\n', '', b).replace('description: ', '').strip().strip('"'), other) + '</p>')
        elif k[0] == 'h': out.append(f'<p class="head">{inline(b)}</p>')
        else: out.append(f'<p>{marked(b, other)}</p>')
        i += 1
    return ''.join(out)


# ---- the notes on each section

def ranges(s):
    out = []
    for piece in s.split(';'):
        part, _, nums = piece.strip().partition(' '); ns = []
        for r in nums.replace(' ', '').split(','):
            a, _, b = r.partition('-'); ns += range(int(a), int(b or a) + 1)
        out.append((part, ns))
    return out
def notes(skill):
    """(texts before the first part as {letter: [..]}, parts); a part is a dict with its items"""
    P = []; head = {}; it = None
    for n, line in enumerate(open(f'{HERE}/{skill}.txt'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'): continue
        c, s = line[0], line[2:].strip()
        if c == '=':
            name, h, *w = [x.strip() for x in s.split('|')]; P.append(dict(name=name, title=h, what=w[0] if w else '', items=[], R=[])); it = None
        elif c == '@': it = dict(title=s, N=[], O=[], say=[], R=[]); P[-1]['items'].append(it)
        elif not P: head.setdefault(c, []).append(s)
        elif c in 'NO': it[c] += ranges(s)
        elif c == 'R': (it or P[-1])['R'].append(s)
        elif c in 'LGSAK': it['say'].append((c, s))
        else: sys.exit(f'{skill}.txt, line {n}: {line[:60]}')
    return head, P
def plain(s): return re.sub(r'\s+', ' ', re.sub(r'[`*]|^\s*(- |\d+\. |: )', '', s, flags=re.M)).strip()


CSS = open(f'{HERE}/house.css').read()
JS = open(f'{HERE}/buttons.js').read()


def make(skill):
    T = {'old': {p: blocks(git('show', f'{OLD}:{path(skill, p)}')) for p in parts(OLD, skill)},
         'new': {p: blocks(git('show', f'{NEW}:{path(skill, p)}')) for p in parts(NEW, skill)}}
    K = {v: keys(T[v]) for v in T}; bad = []
    whole = {v: plain('\n'.join(b for bs in T[v].values() for _, b in bs)) for v in T}
    seen = {'N': set(), 'O': set()}
    head, P = notes(skill); count = 0; anchors = {}
    def said(s, it):
        def q(v, cls):
            def f(m):
                for piece in m[1].split('...'):
                    if piece.strip() and plain(piece) not in whole[v]: bad.append(f'{it["title"]}: not in the {v} text: {piece.strip()[:90]}')
                return f'<q class="{cls}">{inline(m[1])}</q>'
            return f
        # the quotations first, on the raw words, then the rest
        out = []; a = 0
        for m in re.finditer(r'<<(.+?)>>|\[\[(.+?)\]\]', s):
            out.append(inline(s[a:m.start()])); a = m.end()
            out.append(q('old', 'was')(re.match(r'(.+)', m[1])) if m[1] else q('new', 'now')(re.match(r'(.+)', m[2])))
        return ''.join(out) + inline(s[a:])
    def side(v, places, letter):
        out = []
        for part, ns in places:
            for n in ns:
                if n >= len(T[v][part]): bad.append(f'no block {n} in {v} {part}')
                seen[letter].add((part, n))
            where = 'SKILL.md' if part == 'SKILL' else part + '.md'
            out.append(f'<p class="from">{where}</p>' + render([T[v][part][n] for n in ns if n < len(T[v][part])], K['old' if v == 'new' else 'new']))
        return ''.join(out)
    body = []; nav = []
    for pi, p in enumerate(P, 1):
        rows = []; items = []
        for it in p['items']:
            count += 1; aid = f'i{count}'; anchors[it['title']] = (aid, count)
            groups = {}
            for c, s in it['say']: groups.setdefault(c, []).append(said(s, it))
            say = ''
            for c in LABEL:
                g = groups.get(c)
                if not g: continue
                say += f'<p class="label {c}">{LABEL[c]}.</p>' + ('<ul>' + ''.join(f'<li>{s}</li>' for s in g) + '</ul>' if len(g) > 1 else f'<p>{g[0]}</p>')
            if not say: bad.append(f'nothing said: {it["title"]}')
            folds = ''
            for v, letter, name in (('old', 'O', 'The old words'), ('new', 'N', 'The new words')):
                if it[letter]: folds += f'<details class="text {v}"><summary aria-label="{name}" data-name="{name}"></summary><div class="words">{side(v, it[letter], letter)}</div></details>'
                else: folds += f'<p class="none" data-text="{"No old text beside it." if v == "old" else "No new text took its place."}"></p>'
            tags = ' '.join(f'<span class="tag {c}">{ {"L": "lost", "G": "left out", "S": "shifted", "A": "new"}[c]}</span>' for c in 'LSAG' if c in groups)
            rows.append(f'<li><a href="#{aid}">{count} &middot; {inline(it["title"])}</a> {tags}</li>')
            items.append(f'<section class="part item" id="{aid}"><h3><span class="num">Section {count}</span>{inline(it["title"])}</h3><div class="say">{say}</div>{folds}</section>')
            for r in it['R']: p['R'].append(f'Section {count}: {r}')
        f = p['name']; links = []
        if f in T['new']: links.append(f'<a href="{REPO}/{NEW}/{path(skill, f)}">The new text as a file</a>.')
        if f in T['old']: links.append(f'<a href="{REPO}/{OLD}/{path(skill, f)}">The old text as a file</a>.')
        refs = ''.join(f'<li>{x}</li>' for x in links) + ''.join(f'<li>{inline(x)}</li>' for x in p['R'])
        body.append(f'<section class="part" id="p{pi}"><h2>{inline(p["title"])}</h2>' + (f'<p>{said(p["what"], dict(title=p["title"]))}</p>' if p['what'] else '') + ''.join(items) +
                    f'<div class="refs"><p class="refs-title">References</p><ul>{refs}</ul><p><a href="#parts">To the list of the sections</a></p></div></section>')
        nav.append(f'<li><a class="p" href="#p{pi}">{inline(p["title"])}</a><ul>' + ''.join(rows) + '</ul></li>')
    for v, letter in (('new', 'N'), ('old', 'O')):
        for part, bs in T[v].items():
            miss = [n for n, (k, _) in enumerate(bs) if (part, n) not in seen[letter] and k[0] != 'h']
            if miss: bad.append(f'{v} {part}: blocks in no section: {miss}')
    def ref(s): return re.sub(r'\{\{(.+?)\}\}', lambda m: '<a href="#%s">%s</a>' % (anchors[m[1]][0], f'Section {anchors[m[1]][1]}') if m[1] in anchors else bad.append('no section called ' + m[1]) or m[1], s)
    first = ''.join(f'<p class="label {c}">{name}.</p><ul>' + ''.join(f'<li>{ref(said(s, dict(title="first")))}</li>' for s in head[n]) + '</ul>'
                    for n, c, name in (('1', 'L', 'Got lost'), ('2', 'S', 'Means something else now'), ('3', 'A', 'New, and nobody asked you')) if n in head)
    about = ''.join(f'<p>{ref(said(s, dict(title="about")))}</p>' for s in head.get('0', []))
    gloss = ''.join('<dt>%s</dt><dd>%s</dd>' % tuple(inline(x.strip()) for x in s.split('|')) for s in head.get('g', []))
    title, desc, search, eyebrow = (head[c][0] for c in 'tdse')
    page = f'''<title>{title}</title>
<meta name="claude:search" content="{html.escape(search)}">
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{html.escape(desc)}">
<!-- Made by explorations/coordinator/pages/skills-old-new/build.py from {skill}.txt and from both texts in git. Change those, and make the page again. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=JetBrains+Mono:wght@400;600&display=swap">
<style>
{CSS}</style>

<div class="page">
<header class="masthead"><p class="eyebrow">{eyebrow}</p><h1>{title}</h1></header>
<section id="about" class="part intro"><h2>What you find here</h2>{about}</section>
<section id="first" class="part first"><h2>To hear first</h2>{first}</section>
<nav class="parts" id="parts" aria-label="The sections"><h2>The sections</h2><ol>{''.join(nav)}</ol></nav>
{chr(10).join(body)}
<section id="words" class="part"><h2>Words on this page</h2><dl class="gloss">{gloss}</dl></section>
</div>

<script>
{JS}</script>
'''
    open(f'{HERE}/{skill}.html', 'w').write(ref(page).replace('OTHER', PAGES['fortress-repo' if skill == 'coordinator' else 'coordinator']))
    print(f'{skill}: {len(P)} parts, {count} sections, {len(page) // 1000}K characters')
    for b in bad: print('  !', b)
    return not bad


def said_text(skill):
    s = open(f'{HERE}/{skill}.html').read(); out = []
    for m in re.finditer(r'<section class="part item"[^>]*>(.*?)</section>', s, re.S):
        t = re.sub(r'<details.*?</details>|<p class="none".*?</p>', '', m[1], flags=re.S)
        t = re.sub(r'</(p|li|h3)>|</span>(?=[A-Z])', '\n', t); out.append(html.unescape(re.sub(r'<[^>]+>', '', t)).strip())
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--blocks']:
        for n, (k, b) in enumerate(blocks(git('show', f'{OLD if a[1] == "old" else NEW}:{path(a[2], a[3])}'))): print(f'[{n}] {k}: {b}')
    elif a[:1] == ['--said']:
        t = said_text(a[1]); print('\n\n'.join(t)); w = [len(x.split()) for x in t]; print(f'\n{sum(w)} words, {max(w)} in the longest', file=sys.stderr)
    else: sys.exit(0 if all([make(s) for s in (a or ['coordinator', 'fortress-repo'])]) else 1)
