#!/usr/bin/env python3
# Puts the three reports on one subject on a page for the curator, word for word: the one from the talk first, then the one from the reports on file, and last the
# synthesis of both (SUBJECT/reports/workbench.md, control.md, final.md). The synthesis of 1 January 2027 was taken off that day. The one that was written anew
# on 2 January stands there since then. The page is explorations/coordinator/pages/arc-reports-SUBJECT.html. page.py beside it makes the page of the arcs themselves.
#
#   python3 reports.py SUBJECT      writes the page, and holds its words against the files
#   python3 reports.py NAME         the same for a single text that is not an arc's, one of TEXTS below: pages/NAME.html
#
# Then publish it with the Artifact tool, with url = the one under PAGE or TEXTS: a publish without the URL makes a second page. The look and the buttons for the
# reading voice are those of the other pages (pages/skills-old-new/house.css and buttons.js): a button for each report, each section and each part of one.
# What stands in square brackets, a source, is shown as generated content, so the voice leaves it out. The list of sources stands at the report's foot,
# where no button takes it in.
#
# A text with `since` in TEXTS, a commit, shows what has changed in it since then, so that the curator need not hear it all again: each sentence that is new or was
# written anew is marked, a new section is marked as a whole, the list of parts names both, and a section without a change is folded. Set `since` to the version that
# he has read last, `read` to its name, as he knows it, and `other` to a sentence for the case that he has not read that one; take them out for a text that is new to him.
import html, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = HERE.split('/explorations/')[0]
PAGE = {'facts': 'https://claude.ai/artifact/NR1PKj5CmB3MTCrvEHh3Ke'}
TEXTS = {'arc-design': dict(url='https://claude.ai/artifact/XB2kGpjQCUs1nfjo56VUtY', path='explorations/coordinator/process-engineering/workbench/arcs/DESIGN.md', title='The arc, second iteration',
    since='97c2e25ed4', read='the third draft, from 11:59 your time on 2 January',
    other='If the last one that you read was the second draft, on which you commented at 11:53, then nearly all of this is new to you.',
    made='What went wrong, the requirements and the design', eyebrow='Fortress revival &middot; the workbench &middot; 2 January 2027',
    search='The design of a level of memory above the episodes of a long project: one topic followed through all its months. Why the first try failed, twelve requirements, the technical design and a trial by real questions. A reader selects a section to have it read aloud and comments on it. One reading column. Also called a topic map, a semantic index or a hierarchical memory.'),
  'long-context': dict(url='https://claude.ai/artifact/HtBEDqTwQw6qtm7cuaX6X8', path='explorations/coordinator/process-engineering/long-context-2027-01-01/WALKTHROUGH.md', title='Your words on the dumb zone',
    made='From a fresh session that read your words first', eyebrow='Fortress revival &middot; 1 January 2027',
    search='Questions and answers on what a long conversation does to an AI coding assistant: what one project saw over five months, what counts show and cannot show, what the documentation says, and six proposals. A reader selects a section to have it read aloud and comments on it. One reading column. Also called context rot, a case study or a retrospective.')}
PAGES = ROOT + '/explorations/coordinator/pages/'; LOOK = PAGES + 'skills-old-new/'; BLOB = 'https://github.com/palimondo/fortress/blob/main/'
REPORTS = [('workbench', 'From the talk', 'written without our reports'),      # the curator's order: each way first, and the synthesis last
           ('control', 'From our reports', 'written without the talk'),
           ('final', 'Both together', 'written from the two and their sources')]
CSS = '''.src::after { content: attr(data-t); font-family: var(--mono); font-size: .7em; color: var(--muted); overflow-wrap: anywhere; }
a.src { text-decoration: none; }
a.src::after { color: var(--accent); }
h2 .num { display: block; font-family: var(--mono); font-size: .78rem; font-weight: 400; color: var(--muted); letter-spacing: .02em; margin-bottom: .2rem; }
section.item section.item h3 { font-size: 1.02rem; }
pre.file { font-family: var(--mono); font-size: .74rem; line-height: 1.5; font-variant-ligatures: none; white-space: pre-wrap; overflow-wrap: anywhere; margin: .4rem 0 1rem; padding: .7rem .8rem; border: 1px solid var(--rule, currentColor); border-radius: 6px; }
.refs ol { margin: 0 0 .5rem; padding-left: 1.8rem; }
'''
MARKS = '''.add { background: var(--add-bg); box-decoration-break: clone; -webkit-box-decoration-break: clone; }
section.fresh { border-left: 4px solid var(--add-rule); padding-left: .8rem; }
.parts .tagged { color: var(--add-rule); font-weight: 700; }
.all { font: inherit; color: inherit; background: var(--add-bg); border: 1px solid var(--add-rule); border-radius: 6px; padding: .55rem .9rem; min-height: 44px; }
'''
OPEN = '''document.querySelector('.all').addEventListener('click', e => { document.querySelectorAll('details.text').forEach(d => d.open = true); e.target.remove(); });
'''
OLD = None                                                                # the sentences and headings of the version that he has read: set by main
def plain(s): return re.sub(r'(arc:[a-z-]+)\.(?=[a-z])', r'\1#', re.sub(r'\s+', ' ', re.sub(r'[*`]', '', s))).strip()      # the sign # for the dot is no change
def sentences(s):
    out = []
    for x in re.split(r'(?<=[.!?:])\s+(?=[A-Z"`*])|(?<=[.!?:]["*)])\s+(?=[A-Z"`*])|(?<=[.!?:]\*\*)\s+(?=[A-Z"`*])', s):
        if out and out[-1].count('**') % 2: out[-1] += ' ' + x
        else: out.append(x)
    return out
def old(single):
    t = subprocess.run(['git', '-C', ROOT, 'show', single['since'] + ':' + single['path']], capture_output=True, text=True, check=True).stdout
    return {plain(x) for l in re.sub(r'<!--.*?-->', '', t, flags=re.S).split('\n') for x in ([re.sub(r'^#+ ', '', l)] if l[:1] == '#' else sentences(re.sub(r'^(-|\d+\.) ', '', l)))}
def marked(s, rep):                                                       # a paragraph or an item, with its new sentences marked
    return text(s, rep) if OLD is None else ' '.join(text(x, rep) if plain(x) in OLD else '<span class="add">%s</span>' % text(x, rep) for x in sentences(s))
def state(name, got):                                                     # of a section: new, changed or nothing; and how it stands on the page
    if OLD is None: return '', '', got
    if plain(name) not in OLD: return 'new', ' fresh', got.replace('<span class="add">', '<span>')        # all of it is new, so no sentence is marked
    if 'class="add"' in got: return 'changed', '', got
    return '', '', '<details class="text"><summary data-name="Not changed"></summary><div class="words">\n%s\n</div></details>' % got if got else got
def source(m, rep):                                                       # one pair of square brackets
    gap, inner = m.group(1), m.group(2)
    if re.fullmatch(r'\d+(, \d+)*', inner):
        ns = inner.split(', ')
        return ''.join('<a class="src" href="#%s-s%s" aria-label="Source %s" data-t="%s"></a>' % (rep, n, n, (gap + '[' if i == 0 else ', ') + n + (']' if i == len(ns) - 1 else '')) for i, n in enumerate(ns))
    return '<span class="src" data-t="%s"></span>' % (gap + '[' + inner + ']')
def code(m):
    p = html.unescape(m.group(1))
    return '<a href="%s%s"><code>%s</code></a>' % (BLOB, p.rstrip('/'), m.group(1)) if '/' in p and os.path.exists(ROOT + '/' + p) else '<code>%s</code>' % m.group(1)
def text(s, rep):
    s = html.escape(s, quote=True).replace('&#x27;', "'")
    s = re.sub(r'(\s*)\[([^\]]+)\]', lambda m: source(m, rep), s)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', re.sub(r'`([^`]+)`', code, s))
def blocks(lines, rep, ids=False):                                        # paragraphs and lists; ids: the numbered sources get a place to lead to
    out, para, kind, pre = [], [], None, None
    def close():
        nonlocal kind
        if para: out.append('<p>%s</p>' % marked(' '.join(para), rep)); para.clear()
        if kind: out.append('</%s>' % kind); kind = None
    for l in lines:
        if l.startswith('```'):                                           # what stands between two such lines is shown as it is, such as a file
            if pre is None: close(); pre = []
            else: out.append('<pre class="file">%s</pre>' % html.escape('\n'.join(pre), quote=False)); pre = None
            continue
        if pre is not None: pre.append(l); continue
        b, n = re.match(r'- (.*)', l), re.match(r'(\d+)\. (.*)', l)
        if b or n:
            want = 'ul' if b else 'ol'
            if kind != want: close(); kind = want; out.append('<%s>' % want)
            out.append('<li%s>%s</li>' % (' id="%s-s%s"' % (rep, n.group(1)) if n and ids else '', marked((b or n).groups()[-1], rep)))
        elif not l.strip(): close()
        elif kind: sys.exit('A line goes on below a list: ' + l)
        else: para.append(l.strip())
    close(); return '\n'.join(out)
def cut(lines, mark):                                                     # what stands before the first heading of this rank, and then each heading with its lines
    parts, name = [(None, [])], None
    for l in lines:
        if l.startswith(mark + ' '): parts.append((l[len(mark) + 1:].strip(), []))
        else: parts[-1][1].append(l)
    return parts
def one(path, above, rep):
    raw = re.sub(r'<!--.*?-->\s*', '', open(path, encoding='utf-8').read(), flags=re.S).strip().split('\n')
    if not raw[0].startswith('# '): sys.exit(rep + ': no title')
    (_, lead), *secs = cut(raw[1:], '##'); refs, out, news = '', [], {}
    out.append('<section class="part" id="%s">\n<h2><span class="num">%s</span>%s</h2>\n%s' % (rep, above, text(raw[0][2:], rep), blocks(lead, rep)))
    for k, (name, lines) in enumerate(secs, 1):
        if name == 'Sources': refs = '<div class="refs"><p class="refs-title">Sources</p>\n%s\n</div>' % blocks(lines, rep, True); continue
        (_, first), *subs = cut(lines, '###'); tag, cls, got = state(name, blocks(first, rep)); news[k] = [(tag, '', name)] if tag else []
        out.append('<section class="part item%s" id="%s-%d">\n<h3>%s</h3>\n%s' % (cls, rep, k, text(name, rep), got))
        for j, (n, ls) in enumerate(subs, 1):
            tag, cls, got = state(n, blocks(ls, rep)); news[k] += [(tag, '-%d' % j, n)] if tag else []
            out.append('<section class="part item%s" id="%s-%d-%d">\n<h3>%s</h3>\n%s\n</section>' % (cls, rep, k, j, text(n, rep), got))
        out.append('</section>')
    return '\n'.join(out + [refs, '</section>']), raw, [(k, n, news[k]) for k, (n, _) in enumerate(secs, 1) if n != 'Sources']
def words(s): return re.sub(r'\s+', ' ', re.sub(r'[*`]', '', s)).strip()
def same(body, raw):                                                      # the words of the page against those of the file, the heading above the title aside
    got = re.sub(r'<summary>.*?</summary>', '', re.sub(r'<span class="num">.*?</span>', '', body)); got = re.sub(r'<p class="refs-title">(.*?)</p>', r'\n\1\n', got)
    got = re.sub(r'<(?:a|span) class="src"[^>]*data-t="([^"]*)"></(?:a|span)>', r'\1', got)
    got = words(html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'</(?:p|li|h2|h3)>', '\n', got))))
    want = words('\n'.join(re.sub(r'^(#+|-|\d+\.) ', '', l) for l in raw))
    if got != want:
        at = next(i for i in range(min(len(got), len(want))) if got[i] != want[i])
        sys.exit('The page differs from the file:\n  page: %s\n  file: %s' % (got[max(0, at - 60):at + 80], want[max(0, at - 60):at + 80]))
    return len(want.split())
def main():
    global OLD
    subject = sys.argv[1] if len(sys.argv) > 1 else ''; single = TEXTS.get(subject); since = bool(single and single.get('since'))
    if since: OLD = old(single)
    if single: made = [(subject, single['title'], *one(ROOT + '/' + single['path'], single['made'], subject))]
    elif subject and os.path.isdir('%s/%s/reports' % (HERE, subject)):
        made = [(rep, title, *one('%s/%s/reports/%s.md' % (HERE, subject, rep), '%d of %d. %s, %s' % (i, len(REPORTS), title, how), rep)) for i, (rep, title, how) in enumerate(REPORTS, 1)]
    else: sys.exit('Name a subject that has a folder reports, or one of ' + ', '.join(TEXTS))
    counts = [same(body, raw) for _, _, body, raw, _ in made]
    def entry(rep, secs):
        news = lambda k, ns: ''.join('<li><a href="#%s-%d%s">%s</a>: <span class="tagged">%s</span></li>' % (rep, k, j, text(n, rep), tag) for tag, j, n in ns if j)
        return '\n'.join('<li><a href="#%s-%d">%s</a>%s%s</li>' % (rep, k, text(n, rep), ''.join(': <span class="tagged">%s</span>' % t for t, j, _ in ns if not j), '\n<ul>%s</ul>' % news(k, ns) if news(k, ns) else '') for k, n, ns in secs)
    toc = entry(subject, made[0][4]) if single else '\n'.join('<li><a class="p" href="#%s">%s</a>\n<ul>\n%s\n</ul></li>' % (rep, title, entry(rep, secs)) for rep, title, _, _, secs in made)
    css = open(LOOK + 'house.css', encoding='utf-8').read().strip() + '\n' + CSS + MARKS * since; js = open(LOOK + 'buttons.js', encoding='utf-8').read() + OPEN * since
    name = (subject.upper() if subject == 'facts' else subject.replace('-', ' ')) + ': three reports'
    look = single or dict(title=name, eyebrow='Fortress revival &middot; the workbench &middot; 2 January 2027', search='Three reports on how one project collects and keeps what it has found out about its code, and where that gets lost: one from its conversations, one from its files, and one that brings both together and proposes what to change. A reader selects a section to have it read aloud and comments on it. One reading column, sources at the foot of each report. Also called a knowledge base review or a process improvement report.')
    first = '' if single else '\n<p class="standfirst">Two ways to the same questions, each without the other: first from the talk, then from our reports on file. The third report brings them together.</p>'
    if since: first = '\n<p class="standfirst">Marked is what has changed since %s. The list of parts names these places, and what has not changed is folded. %s</p>\n<p><button type="button" class="all">Open the whole text</button></p>' % (single['read'], single.get('other', ''))
    page = '''<title>%s</title>
<meta name="claude:search" content="%s">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=JetBrains+Mono:wght@400;600&display=swap">
<style>
%s</style>

<div class="page">
<header class="masthead">
<p class="eyebrow">%s</p>
<h1>%s</h1>%s
</header>

<nav class="parts" aria-label="Parts"><h2>Parts</h2><ol>
%s
</ol></nav>

%s
</div>
<script>
%s</script>
''' % (look['title'], look['search'], css, look['eyebrow'], look['title'], first, toc, '\n\n'.join(m[2] for m in made), js)
    ids = re.findall(r'\bid="([^"]+)"', page); twice = sorted({i for i in ids if ids.count(i) > 1}); lost = sorted(set(re.findall(r'href="#([^"]+)"', page)) - set(ids))
    if twice or lost: sys.exit('ids that stand twice: %s; links to nowhere: %s' % (twice, lost))
    out = PAGES + ('%s.html' if single else 'arc-reports-%s.html') % subject; open(out, 'w', encoding='utf-8').write(page)
    print('%s: %s; the words are those of the files' % (out[len(ROOT) + 1:], ', '.join('%s %d words' % (m[0], n) for m, n in zip(made, counts))))
if __name__ == '__main__': main()
