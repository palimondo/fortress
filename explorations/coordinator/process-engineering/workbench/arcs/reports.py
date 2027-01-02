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
import html, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = HERE.split('/explorations/')[0]
PAGE = {'facts': 'https://claude.ai/artifact/NR1PKj5CmB3MTCrvEHh3Ke'}
TEXTS = {'arc-design': dict(url='https://claude.ai/artifact/XB2kGpjQCUs1nfjo56VUtY', path='explorations/coordinator/process-engineering/workbench/arcs/DESIGN.md', title='The arc, second iteration',
    made='What went wrong, the requirements and the design', eyebrow='Fortress revival &middot; the workbench &middot; 2 January 2027',
    search='The design of a level of memory above the episodes of a long project: one topic followed through all its months. Why the first try failed, eleven requirements, the technical design and a trial by real questions. A reader selects a section to have it read aloud and comments on it. One reading column. Also called a topic map, a semantic index or a hierarchical memory.'),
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
.refs ol { margin: 0 0 .5rem; padding-left: 1.8rem; }
'''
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
    out, para, kind = [], [], None
    def close():
        nonlocal kind
        if para: out.append('<p>%s</p>' % text(' '.join(para), rep)); para.clear()
        if kind: out.append('</%s>' % kind); kind = None
    for l in lines:
        b, n = re.match(r'- (.*)', l), re.match(r'(\d+)\. (.*)', l)
        if b or n:
            want = 'ul' if b else 'ol'
            if kind != want: close(); kind = want; out.append('<%s>' % want)
            out.append('<li%s>%s</li>' % (' id="%s-s%s"' % (rep, n.group(1)) if n and ids else '', text((b or n).groups()[-1], rep)))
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
    (_, lead), *secs = cut(raw[1:], '##'); refs, out = '', []
    out.append('<section class="part" id="%s">\n<h2><span class="num">%s</span>%s</h2>\n%s' % (rep, above, text(raw[0][2:], rep), blocks(lead, rep)))
    for k, (name, lines) in enumerate(secs, 1):
        if name == 'Sources': refs = '<div class="refs"><p class="refs-title">Sources</p>\n%s\n</div>' % blocks(lines, rep, True); continue
        (_, first), *subs = cut(lines, '###')
        out.append('<section class="part item" id="%s-%d">\n<h3>%s</h3>\n%s' % (rep, k, text(name, rep), blocks(first, rep)))
        out += ['<section class="part item" id="%s-%d-%d">\n<h3>%s</h3>\n%s\n</section>' % (rep, k, j, text(n, rep), blocks(ls, rep)) for j, (n, ls) in enumerate(subs, 1)]
        out.append('</section>')
    return '\n'.join(out + [refs, '</section>']), raw, [(k, n) for k, (n, _) in enumerate(secs, 1) if n != 'Sources']
def words(s): return re.sub(r'\s+', ' ', re.sub(r'[*`]', '', s)).strip()
def same(body, raw):                                                      # the words of the page against those of the file, the heading above the title aside
    got = re.sub(r'<span class="num">.*?</span>', '', body); got = re.sub(r'<p class="refs-title">(.*?)</p>', r'\n\1\n', got)
    got = re.sub(r'<(?:a|span) class="src"[^>]*data-t="([^"]*)"></(?:a|span)>', r'\1', got)
    got = words(html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'</(?:p|li|h2|h3)>', '\n', got))))
    want = words('\n'.join(re.sub(r'^(#+|-|\d+\.) ', '', l) for l in raw))
    if got != want:
        at = next(i for i in range(min(len(got), len(want))) if got[i] != want[i])
        sys.exit('The page differs from the file:\n  page: %s\n  file: %s' % (got[max(0, at - 60):at + 80], want[max(0, at - 60):at + 80]))
    return len(want.split())
def main():
    subject = sys.argv[1] if len(sys.argv) > 1 else ''; single = TEXTS.get(subject)
    if single: made = [(subject, single['title'], *one(ROOT + '/' + single['path'], single['made'], subject))]
    elif subject and os.path.isdir('%s/%s/reports' % (HERE, subject)):
        made = [(rep, title, *one('%s/%s/reports/%s.md' % (HERE, subject, rep), '%d of %d. %s, %s' % (i, len(REPORTS), title, how), rep)) for i, (rep, title, how) in enumerate(REPORTS, 1)]
    else: sys.exit('Name a subject that has a folder reports, or one of ' + ', '.join(TEXTS))
    counts = [same(body, raw) for _, _, body, raw, _ in made]
    entry = lambda rep, secs: '\n'.join('<li><a href="#%s-%d">%s</a></li>' % (rep, k, text(n, rep)) for k, n in secs)
    toc = entry(subject, made[0][4]) if single else '\n'.join('<li><a class="p" href="#%s">%s</a>\n<ul>\n%s\n</ul></li>' % (rep, title, entry(rep, secs)) for rep, title, _, _, secs in made)
    css = open(LOOK + 'house.css', encoding='utf-8').read().strip() + '\n' + CSS; js = open(LOOK + 'buttons.js', encoding='utf-8').read()
    name = (subject.upper() if subject == 'facts' else subject.replace('-', ' ')) + ': three reports'
    look = single or dict(title=name, eyebrow='Fortress revival &middot; the workbench &middot; 2 January 2027', search='Three reports on how one project collects and keeps what it has found out about its code, and where that gets lost: one from its conversations, one from its files, and one that brings both together and proposes what to change. A reader selects a section to have it read aloud and comments on it. One reading column, sources at the foot of each report. Also called a knowledge base review or a process improvement report.')
    first = '' if single else '\n<p class="standfirst">Two ways to the same questions, each without the other: first from the talk, then from our reports on file. The third report brings them together.</p>'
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
