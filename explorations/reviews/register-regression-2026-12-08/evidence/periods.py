import json, re, sys, collections
sys.path.insert(0,'.')
from markers import MARKERS
rows = json.load(open('commits.json'))
CORE = ['fragment','so_open','semicolon','long25','clause_stack','noun_of','possessive']
STE = {'075e55d447','c13db03228','03449ec9f4','8de47c11c9','073d3f6070','8f307941e5','fd02879ad2','24af7743b6','7b434aae52'}
MECH = re.compile(r'^(Row citations rewritten|Sweep:|Ledger split|Ledger: split)')
def period(r):
    d = r['date'][:19]
    if r['hash'] in STE: return '0 STE pass (10-05..10-13)'
    if d < '2026-10-28': return '1 after STE, all Opus (to 10-27)'
    if d < '2026-11-07T06:45': return '2 coordinator on Fable 5.1, writers Opus (10-28..11-07)'
    if d < '2026-11-10T07:42': return '3 all Opus (11-07..11-10)'
    if d < '2026-11-17T05:56': return '4 Fable week: writers+workflows Fable (11-10..11-17)'
    if d < '2026-12-01': return '5 all Opus (11-17..11-30)'
    return '6 all Opus 5.5 (12-01..12-08)'
def writer(r):
    s = r['subject']; d = r['date'][:10]
    if r['hash'] in STE: return 'STE pass'
    if MECH.match(s): return 'mechanical'
    if 'Opus 5.5' in r['trailer'] or 'Sonnet' in r['trailer'] or r['trailer']=='' : return 'coordinator/Agent worker'
    if d >= '2026-11-06' and re.search(r'climb batch \w+.{0,4}landing|landing of climb batch|batch \w+\'s landing', s): return 'landing workflow writer'
    if re.search(r'climb batch|revival changes|orientation', s, re.I): return 'coord skill writer: landing tasks'
    return 'coord skill writer: held rules, drafts, fixes'
def part(f):
    if f.endswith('references/sources.md'): return None
    return 'revival' if f.endswith('revival-changes.md') else 'text'
def table(key, parts=('text','revival'), skipmech=True):
    agg = collections.OrderedDict()
    for r in sorted(rows, key=lambda r: r['date']):
        if skipmech and MECH.match(r['subject']): continue
        k = key(r)
        a = agg.setdefault(k, {'c':0,'W':0,'S':0,'m':collections.Counter(),'RW':0,'Rm':collections.Counter(),'RS':0})
        used=False
        for f,v in r['files'].items():
            if part(f) not in parts: continue
            a['W']+=v['words']; a['S']+=v['sents']; a['m'].update(v['m']); used = used or v['words']>0
        for f,v in r.get('removed',{}).items():
            if part(f) not in parts: continue
            a['RW']+=v['words']; a['RS']+=v['sents']; a['Rm'].update(v['m'])
        a['c']+=used
    for k in sorted(agg):
        a=agg[k]
        if a['W']<200: print('%-60s commits %3d words %6d (few)'%(k,a['c'],a['W'])); continue
        core=sum(a['m'][m] for m in CORE); rcore=sum(a['Rm'][m] for m in CORE)
        print('%-60s commits %3d words %6d core %5.1f /1000w  w/sent %4.1f | removed text: words %6d core %5.1f w/sent %4.1f'%(k,a['c'],a['W'],1000*core/a['W'],a['W']/max(1,a['S']),a['RW'],1000*rcore/max(1,a['RW']),a['RW']/max(1,a['RS'])))
        print('      ' + ' '.join('%s %.1f'%(m,1000*a['m'][m]/a['W']) for m in MARKERS))
print('=== by period, text parts (no sources.md, no revival-changes.md)'); table(period, ('text',))
print('=== by period, revival-changes.md only'); table(period, ('revival',))
print('=== by writer, text parts'); table(writer, ('text',), skipmech=False)
print('=== by writer, revival-changes.md'); table(writer, ('revival',), skipmech=False)
print('=== by kind of task, text parts, after the STE pass')
def kind(r):
    s=r['subject']
    if r['hash'] in STE: return '0 STE pass'
    if MECH.match(s): return 'z mechanical'
    land = bool(re.search(r'climb batch|revival changes|orientation', s, re.I))
    cold = bool(re.search(r'cold read|cold-read|flags', s, re.I))
    return ('landing' if land else 'other') + (' / cold-read fixes' if cold else ' / first write')
table(kind, ('text',), skipmech=False)
print('=== by period, coordinator skill only (no sources.md)')
def part(f):
    if f.endswith('references/sources.md'): return None
    if '/coordinator/' in f: return 'coord'
    return 'other'
table(period, ('coord',))
