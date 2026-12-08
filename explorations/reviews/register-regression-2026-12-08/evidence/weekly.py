import json, re, sys, collections, datetime
sys.path.insert(0,'.')
from markers import MARKERS
rows = json.load(open('commits.json'))
CORE = ['fragment','so_open','semicolon','long25','clause_stack','noun_of','possessive']
MECH = re.compile(r'^(Row citations rewritten|Sweep:|Ledger split|Ledger: split)')
def wkey(r):
    d = datetime.datetime.fromisoformat(r['date']).date(); return d - datetime.timedelta(days=d.weekday())
def series(want, key=wkey):
    agg = collections.OrderedDict()
    for r in sorted(rows, key=lambda r: r['date']):
        if MECH.match(r['subject']) or r['date'] < '2026-10-05T06:40': continue
        a = agg.setdefault(key(r), {'c':0,'W':0,'S':0,'m':collections.Counter()})
        used=False
        for f,v in r['files'].items():
            if f.endswith('references/sources.md') or not want(f): continue
            a['W']+=v['words']; a['S']+=v['sents']; a['m'].update(v['m']); used = used or v['W' if False else 'words']>0
        a['c']+=used
    for k,a in agg.items():
        if not a['W']: continue
        core=sum(a['m'][m] for m in CORE)
        print('  %s  commits %3d  words %6d  markers %4d  per 1000 words %5.1f  words/sentence %4.1f   [frag %d, So %d, semi %d, >25w %d, stack %d, nOf %d, \'s %d]'%(k,a['c'],a['W'],core,1000*core/a['W'],a['W']/max(1,a['S']), *[a['m'][m] for m in CORE]))
print('both skills, without sources.md and revival-changes.md'); series(lambda f: not f.endswith('revival-changes.md'))
print('revival-changes.md'); series(lambda f: f.endswith('revival-changes.md'))
print('all parts but sources.md'); series(lambda f: True)
def fablewin(r):
    d=r['date'][:19]
    if '2026-11-03T07:42'<=d<'2026-11-10T07:42': return '1 week before'
    if '2026-11-10T07:42'<=d<'2026-11-17T05:56': return '2 Fable week'
    if '2026-11-17T05:56'<=d<'2026-11-24T05:56': return '3 week after'
    return '9 other'
print('Fable window, all parts but sources.md'); series(lambda f: True, fablewin)
