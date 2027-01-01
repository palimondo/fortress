#!/usr/bin/env python3
# Puts all arcs on one page for the curator, explorations/coordinator/pages/arcs.html: each as arc.py prints it, with what we know now first and the way
# there below it, and above and below them what was tried across all arcs, by its form and whether it held. Every word comes from the arc.yaml files,
# but for the frame (headings, the glossary of the forms, the lines at the top), so a new arc comes onto the page by this command alone.
#
#   python3 page.py             writes the page, and prints what it holds
#
# Then publish it with the Artifact tool, with url = PAGE: a publish without the URL makes a second page. The look and the buttons for the reading voice
# are those of the pages old against new (pages/skills-old-new/house.css and buttons.js): a button for each arc and for each of its pieces; what a piece
# rests on stands at the foot of its arc, where no button takes it in.
import html, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import arc as A
PAGE = 'https://claude.ai/artifact/GG6AnpMPUtyZMkrFuwsNzX'
PAGES = A.ROOT + '/explorations/coordinator/pages/'; LOOK = PAGES + 'skills-old-new/'; BLOB = 'https://github.com/palimondo/fortress/blob/main/'
FIRST = ['facts', 'worker-ground', 'rewritten-texts']                     # the order in which they were made; a later arc comes after them by its name
GLOSS = [('Rule in a text', 'remedy that works only if somebody reads and follows it'), ('Step that runs by itself', 'hook, check or part of a workflow that comes whether anybody thinks of it or not'),
         ('Home of its own', 'new place for a thing'), ('One-time work', 'work that leaves the thing changed, and nothing that keeps it so'),
         ('In part', 'some of the trouble stayed away, and some came back'), ('Nobody looked', 'no sign that anybody asked afterwards whether it helped')]
e = lambda s: html.escape(A.one(s), quote=False)
def text(s): return re.sub(r'`([^`]+)`', r'<code>\1</code>', e(s))
def big(s): s = A.one(s); return s[:1].upper() + s[1:]
def slug(*a): return '-'.join(a).replace(' ', '-')
def item(at, title, body, when=''): return '<section class="part item" id="%s">\n<h3>%s%s</h3>\n%s\n</section>' % (at, '<span class="num">%s</span>' % e(when) if when else '', text(big(title)), body)
def ps(*a): return '\n'.join('<p>%s</p>' % text(x) for x in a if x)
def name(a): return big(A.subject(a).get('title') or a)
def counts(l): return ', '.join('%d %s' % (n, h) for h in A.HELD for n in [sum(x['held'] == h for _, _, x in l)] if n)
def leads(x):                                                             # what a part rests on, for the foot of its arc
    out = ['<a href="%sexplorations/coordinator/process-engineering/workbench/accounts/episodes/%s.yaml">%s</a>' % (BLOB, n, n) for n in A.EPISODE.findall(x.get('episodes', ''))]
    out += ['<code>%s</code>' % e(m) for m in x.get('from', '').split()] + ['<a href="%s%s">%s</a>' % (BLOB, p, p.split('/')[-1]) for p in dict.fromkeys(p for p, _ in A.places(x)) if os.path.exists(A.ROOT + '/' + p)]
    return ', '.join(out)
def one_arc(a, d):
    title, _, rest = A.one(d['arc']).partition(': ')
    out = ['<section class="part" id="%s">' % a, '<h2>%s</h2>' % text(name(a)), ps(big(d['arc']))]
    for s in A.STATES:
        l = [(n, x) for n, x in d['known'].items() if x['state'] == s]
        if l: out.append(item(slug(a, s), 'What we know now: ' + s, '<ul>\n%s\n</ul>' % '\n'.join('<li id="%s">%s</li>' % (slug(a, n), text(A.point_text(x)[2:])) for n, x in l)))
    out.append(item(slug(a, 'began'), 'How it came about', ps(*d['began']['what'].split('\n'))))
    for n, x in d['steps'].items():
        out.append(item(slug(a, n), x['what'], ps(*[x.get(k) for k in ('trouble', 'before', 'done', 'came', 'after')]) + '\n<p class="elsewhere">%s</p>' % e('%s. %s. Its start: %s.' % (big(x['form']), big(x['held']), x['start'])), A.days(x['when'])))
    if d.get('silent'): out.append(item(slug(a, 'silent'), 'What the sources do not say', ps(d['silent'])))
    refs = ['<li>%s: %s</li>' % (text(big(x.get('what') if n in d['steps'] else n.replace('-', ' '))), leads(x)) for n, x in A.parts(d) if leads(x)]
    out += ['<div class="refs"><p class="refs-title">What each part rests on</p><p>%s</p><ul>\n%s\n</ul></div>' % (e(A.built(d)), '\n'.join(refs)), '</section>']
    return '\n'.join(out)
def main():
    every = A.every(); order = [a for a in FIRST if a in every] + sorted(a for a in every if a not in FIRST)
    steps = [(a, n, x) for a in order for n, x in every[a]['steps'].items()]; forms = [(f, [s for s in steps if f in A.several(s[2]['form'])]) for f in A.FORMS]
    forms = [(f, l) for f, l in forms if l]; days = max(d.get('made', {}).get('until', d['when'])[:10] for d in every.values())
    across = ['<section class="part" id="across">', '<h2>Across all arcs: which remedies held?</h2>',
              '<ul>\n%s\n</ul>' % '\n'.join('<li>%s, %d: %s.</li>' % (big(f), len(l), counts(l)) for f, l in forms),
              ps('How they started: %s.' % ', '.join('%s %d' % (s, sum(x['start'] == s for _, _, x in steps)) for s in A.STARTS)),
              '<div class="refs"><p class="refs-title">How it is counted</p><ul><li>%d steps of %d arcs. A step that is of two forms counts under both. The steps themselves: <a href="#by-form">below</a>.</li></ul></div>' % (len(steps), len(order)), '</section>']
    below = ['<section class="part" id="by-form">', '<h2>What was tried across all arcs, by its form</h2>']
    for f, l in forms:
        body = []
        for h in A.HELD:
            m = [s for s in l if s[2]['held'] == h]
            if m: body.append('<p><strong>%s</strong></p>\n<ul>\n%s\n</ul>' % (big(h), '\n'.join('<li><a href="#%s">%s</a> (%s)</li>' % (slug(a, n), text(big(x['what'])), e(name(a))) for a, n, x in m)))
        below.append(item(slug('form', f), f, '\n'.join(body)))
    below.append('</section>')
    css = open(LOOK + 'house.css', encoding='utf-8').read(); js = open(LOOK + 'buttons.js', encoding='utf-8').read()
    toc = [('across', 'Across all arcs: which remedies held?')] + [(a, name(a)) for a in order] + [('by-form', 'What was tried across all arcs, by its form')]
    page = '''<title>Arcs of our work</title>
<meta name="claude:search" content="How one project improved its own way of working, told by subject across several months: what was tried, what held, what came back, and what is known now. A reader selects a piece to have it read aloud and comments on it. One reading column with short sections and references at the foot of each. Also called a case history, lessons learned or a retrospective.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=JetBrains+Mono:wght@400;600&display=swap">
<style>
%s
</style>

<div class="page">
<header class="masthead">
<p class="eyebrow">Fortress revival &middot; the workbench &middot; arcs up to %s</p>
<h1>Arcs of our work</h1>
<p class="standfirst">One subject at a time, followed through all the months. First what we know now, then the way there.</p>
</header>

<nav class="parts" aria-label="Parts"><h2>Parts</h2><ol>
%s
</ol></nav>

<section class="intro"><p>Glossary</p><dl class="gloss">
%s
</dl></section>

%s
</div>
<script>
%s</script>
''' % (css.strip(), days, '\n'.join('<li><a href="#%s">%s</a></li>' % (i, text(t)) for i, t in toc), '\n'.join('<dt>%s</dt><dd>%s</dd>' % g for g in GLOSS),
       '\n\n'.join(['\n'.join(across)] + [one_arc(a, every[a]) for a in order] + ['\n'.join(below)]), js)
    ids = re.findall(r'\bid="([^"]+)"', page); twice = sorted({i for i in ids if ids.count(i) > 1}); lost = sorted(set(re.findall(r'href="#([^"]+)"', page)) - set(ids))
    open(PAGES + 'arcs.html', 'w', encoding='utf-8').write(page)
    print('pages/arcs.html: %d arcs (%s), %d characters' % (len(order), ', '.join(order), len(page)))
    if twice or lost: sys.exit('ids that stand twice: %s; links to nowhere: %s' % (twice, lost))
if __name__ == '__main__': main()
