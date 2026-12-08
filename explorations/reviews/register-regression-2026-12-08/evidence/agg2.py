import json, datetime, collections, sys
sys.path.insert(0,'.')
from markers import MARKERS
rows = json.load(open('commits.json'))
def group(f):
    if f.endswith('references/sources.md'): return None
    if '/coordinator/' in f: return 'coord'
    if f.endswith('revival-changes.md'): return 'revival'
    return 'frepo'
CORE = ['fragment','so_open','semicolon','long25','clause_stack','noun_of','possessive']
short = {'fragment':'frag','so_open':'So','semicolon':'semi','long25':'>25w','noun_of':'nOf','nominal':'nom','not_contrast':',not','possessive':"'s",'clause_stack':'stack','colon':'colon'}
for G in ['coord','frepo','revival']:
    print('#####', G)
    wk = collections.OrderedDict()
    for r in sorted(rows, key=lambda r: r['date']):
        d = datetime.datetime.fromisoformat(r['date']).date()
        mon = d - datetime.timedelta(days=d.weekday())
        a = wk.setdefault(mon, {'commits':0,'words':0,'sents':0,'m':collections.Counter()})
        used=False
        for f, v in r['files'].items():
            if group(f)!=G: continue
            a['words'] += v['words']; a['sents'] += v['sents']; a['m'].update(v['m']); used = used or v['words']>0
        a['commits'] += used
    print('week       commits words  ' + ' '.join('%6s'%short[m] for m in MARKERS) + '   core  w/sent')
    for mon, a in wk.items():
        W = a['words']
        if W < 300: 
            if W: print('%s %4d %7d  (too few words)'%(mon,a['commits'],W))
            continue
        print('%s %4d %7d  '%(mon, a['commits'], W) + ' '.join('%6.1f'%(1000*a['m'][m]/W) for m in MARKERS) + '  %5.1f  %5.1f'%(1000*sum(a['m'][m] for m in CORE)/W, W/max(1,a['sents'])))
