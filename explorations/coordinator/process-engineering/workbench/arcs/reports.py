#!/usr/bin/env python3
# Puts the three reports on one subject on a page for the curator, word for word: the final one first, then the one on the arc alone, then the control
# sample (SUBJECT/reports/final.md, workbench.md, control.md). The page is explorations/coordinator/pages/arc-reports-SUBJECT.html. page.py beside it
# makes the page of the arcs themselves.
#
#   python3 reports.py SUBJECT      writes the page, and holds its words against the three files
#
# Then publish it with the Artifact tool, with url = the one under PAGE: a publish without the URL makes a second page. The look and the buttons for the
# reading voice are those of the other pages (pages/skills-old-new/house.css and buttons.js): a button for each report, each section and each part of one.
# What stands in square brackets, a source, is shown as generated content, so the voice leaves it out. The list of sources stands at the report's foot,
# where no button takes it in.
import html, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = HERE.split('/explorations/')[0]
PAGE = {'facts': 'https://claude.ai/artifact/NR1PKj5CmB3MTCrvEHh3Ke'}
PAGES = ROOT + '/explorations/coordinator/pages/'; LOOK = PAGES + 'skills-old-new/'; BLOB = 'https://github.com/palimondo/fortress/blob/main/'
REPORTS = [('final', 'The final report', 'out of the arc and the control sample together'),
           ('workbench', 'The report on the arc', 'out of the talk, by the workbench alone'),
           ('control', 'The control sample', 'out of the index and the reports on file alone')]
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
def one(subject, i, rep, title, made):
    raw = re.sub(r'<!--.*?-->\s*', '', open('%s/%s/reports/%s.md' % (HERE, subject, rep), encoding='utf-8').read(), flags=re.S).strip().split('\n')
    if not raw[0].startswith('# '): sys.exit(rep + ': no title')
    (_, lead), *secs = cut(raw[1:], '##'); refs, out = '', []
    out.append('<section class="part" id="%s">\n<h2><span class="num">%d of %d. %s, %s</span>%s</h2>\n%s' % (rep, i, len(REPORTS), title, made, text(raw[0][2:], rep), blocks(lead, rep)))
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
    subject = sys.argv[1] if len(sys.argv) > 1 else ''
    if not os.path.isdir('%s/%s/reports' % (HERE, subject)) or not subject: sys.exit('Name a subject that has a folder reports')
    made = [(rep, title, *one(subject, i, rep, title, how)) for i, (rep, title, how) in enumerate(REPORTS, 1)]
    counts = [same(body, raw) for _, _, body, raw, _ in made]
    toc = '\n'.join('<li><a class="p" href="#%s">%s</a>\n<ul>\n%s\n</ul></li>' % (rep, title, '\n'.join('<li><a href="#%s-%d">%s</a></li>' % (rep, k, text(n, rep)) for k, n in secs)) for rep, title, _, _, secs in made)
    css = open(LOOK + 'house.css', encoding='utf-8').read().strip() + '\n' + CSS; js = open(LOOK + 'buttons.js', encoding='utf-8').read()
    name = subject.upper() if subject == 'facts' else subject.replace('-', ' ')
    page = '''<title>%s: three reports</title>
<meta name="claude:search" content="Three reports on how one project collects and keeps what it has found out about its code, and where that leaks: one from its conversations, one from its files, and a final one out of both. A reader selects a section to have it read aloud and comments on it. One reading column, sources at the foot of each report. Also called a knowledge base review or a process improvement report.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=JetBrains+Mono:wght@400;600&display=swap">
<style>
%s</style>

<div class="page">
<header class="masthead">
<p class="eyebrow">Fortress revival &middot; the workbench &middot; 1 January 2027</p>
<h1>%s: three reports</h1>
<p class="standfirst">Two ways to the same questions, each without the other, and the final report out of both. The final one comes first.</p>
</header>

<nav class="parts" aria-label="Parts"><h2>Parts</h2><ol>
%s
</ol></nav>

%s
</div>
<script>
%s</script>
''' % (name, css, name, toc, '\n\n'.join(m[2] for m in made), js)
    ids = re.findall(r'\bid="([^"]+)"', page); twice = sorted({i for i in ids if ids.count(i) > 1}); lost = sorted(set(re.findall(r'href="#([^"]+)"', page)) - set(ids))
    if twice or lost: sys.exit('ids that stand twice: %s; links to nowhere: %s' % (twice, lost))
    out = PAGES + 'arc-reports-%s.html' % subject; open(out, 'w', encoding='utf-8').write(page)
    print('%s: %s; the words are those of the files' % (out[len(ROOT) + 1:], ', '.join('%s %d words' % (m[0], n) for m, n in zip(made, counts))))
if __name__ == '__main__': main()
