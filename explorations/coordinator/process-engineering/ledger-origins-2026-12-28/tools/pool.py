#!/usr/bin/env python3
"""Our own faults that somebody has written down already, for the counters of ../PLAN.md: pool.py --make   writes ../evidence/faults-pool.jsonl
                                                                       pool.py BATCH ...  prints what is on file for these batches

The pool is the list of 25 December 2026 (question-walkthrough-2026-12-25/evidence/17-would-the-facts-have-helped.md and its
scripts/faults-draw.py): 203 faults of climb batches 11 to 45 in rungs whose worker had no finished patch. For most, the review's section
"Misses, by kind" has a sentence, under its number. The faults of climb batches 42c, 42d, 44b and 45 came from the skeptics' reports.
"""
import csv, importlib.util, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); R = '/home/user/fortress/explorations/'; POOL = here + '/../evidence/faults-pool.jsonl'

def misses(b):
    p = f'{R}reviews/batch-{b}-review.md'
    t = open(p).read() if os.path.exists(p) else ''
    m = re.search(r'^(#+) [^\n]*[Mm]isses[^\n]*by kind[^\n]*\n', t, re.M)
    if not m: return ''
    e = re.search(r'^#{1,%d} ' % len(m[1]), t[m.end():], re.M)
    return (t[m.end():m.end() + e.start()] if e else t[m.end():]).strip()

def sentence(text, n):
    """The words after a miss's number, up to the next number or the end of the item."""
    m = re.search(r'(?<![\d.`:-])%s(?:[,.:]| \()(.*?)(?=[;.] (?:and )?\d{3,4}\b|\n- |\n\n|\Z)' % n, text, re.S)
    return re.sub(r'\s+', ' ', m[1]).strip(' ,;') if m else ''

if sys.argv[1:] == ['--make']:
    spec = importlib.util.spec_from_file_location('draw25', R + 'coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/scripts/faults-draw.py')
    d = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(d)
    found = 0
    with open(POOL, 'w') as f:
        for b, u in d.U:
            m = re.fullmatch(r'(\d+)(.*)', u); n, who = (m[1], m[2]) if m else ('', u.split('-')[0]); s = sentence(misses(b), n) if n else ''; found += bool(s)
            if who[-1:] in 'abcde' and who[:-1].isupper(): who = who[:-1]
            if who.islower() and len(who) == 1: who = ''
            f.write(json.dumps({'batch': b, 'code': u, 'rung': who, 'words': s or None}, ensure_ascii=False) + '\n')
    print(len(d.U), 'faults,', found, 'with the review\'s words'); sys.exit()

rungs = list(csv.DictReader(open(here + '/../evidence/rungs.tsv'), delimiter='\t')); pool = list(map(json.loads, open(POOL)))
for b in sys.argv[1:]:
    print(f'===== climb batch {b}\nRUNGS (id, name, 1 = its worker was given a finished patch):')
    for r in rungs:
        if r['batch'] == b: print(f"  {r['rung']} {r['slug']} {r['patch']}")
    print('IN THE POOL, by the review\'s number or by the rung: ' + (' '.join(p['code'] for p in pool if p['batch'] == b) or 'none'))
    print('THE REVIEW\'S SECTION "Misses, by kind":\n' + (misses(b) or 'none: read the skeptics\' reports') + '\n')
