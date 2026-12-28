#!/usr/bin/env python3
"""What the scripts have on a row, in one piece, for the judge: packet.py N ...      packet.py --table > rows.tsv: a line for each row

Reads evidence/rows-evidence.jsonl.gz (evidence.py) and evidence/old-run.jsonl.gz (run_on_old.py). `sort` is run_on_old.py's word, and
`quoted` where the team's code gives words that the row itself quotes: the gap then most likely stood in the team's code. It is `named`
where these words are only the name of an exception, such as ClassCastException, which another fault can raise as well.
"""
import gzip, json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/evidence/'
load = lambda f: {r['row']: r for r in map(json.loads, gzip.open(HERE + f, 'rt'))}
flat = lambda s: re.sub(r'\W+', '', re.sub(r'(?:J\d+/\d+|\S+\.fss:\S+)', '', s)).lower()

def quotes(line):
    c = re.split(r'(?<!\\)\|', line); t = ' '.join([c[2], c[8] if len(c) > 8 else ''])
    q = re.findall(r"'([^']{10,160})'", t) + re.findall(r'`([^`]{14,160})`', t) + re.findall(r'"([^"]{10,160})"', t)
    return [x for x in q if ' ' in x and not re.search(r'\.(tex|java|scala|fss|md)\b', x)] + re.findall(r'\b([A-Z]\w+(?:Error|Exception|Overflow))\b', t)

def said(o): return [l for k in ('walk', 'compile', 'run') if k in o for l in o[k][1]]
def sort(e, o):
    if o['sort'] != 'fails': return o['sort'], None
    out = flat(' '.join(said(o))); hit = [q for q in quotes(e['line']) if len(flat(q)) >= 10 and flat(q)[:45] in out]
    if not hit: return 'fails', None
    words = [q for q in hit if not re.fullmatch(r'\w+(?:Error|Exception|Overflow)', q)]
    return ('quoted', words[0]) if words else ('named', hit[0])
def blame(e):
    g = [s for s in e['source'] if s.get('by')]; names = {k for s in g for k in s['by']}
    return '-' if not g else names.pop() if len(names) == 1 else 'both'

def main():
    E, O = load('rows-evidence.jsonl.gz'), load('old-run.jsonl.gz')
    if sys.argv[1:] == ['--table']:
        print('row\tstatus\tfiled\tsort\tblame\tfix\tprogram\treport\ttranscript')
        for n, e in sorted(E.items()):
            print('\t'.join(map(str, (n, e['status'], e['transcript']['filed_at'][:10], sort(e, O[n])[0], blame(e), e.get('fix', {}).get('commit', '-'), e['reproducer'] or '-', (e['report'] or ['-'])[0].replace('explorations/', ''), (e['transcript']['first'] or '-').split('/')[-1]))))
        return
    for n in map(int, sys.argv[1:]):
        e, o = E[n], O[n]; s, q = sort(e, o)
        print(f'===== R-{n}, filed {e["transcript"]["filed_at"]} in {e["filing"]}, now {e["status"]}\nAS FILED: {e["line"]}')
        print(f'ON THE TEAM\'S CODE, by script: {s}' + (f' (the row quotes "{q}")' if q else '') + (', with the asserts respelled' if o.get('respelled') else ''))
        for k in ('walk', 'compile', 'run'):
            if k in o: print(f'  {k}, exit {o[k][0]}: ' + ' / '.join(o[k][1][:6]))
        for x in e['source'][:5]:
            if x.get('lost'): print(f'SOURCE {x["cite"]}: not found by script'); continue
            print(f'SOURCE {x["cite"]} at {x["at"]}, last touched by: {x["by"]}\n' + '\n'.join('  ' + l for l in x['text'].split('\n')))
        if 'fix' in e: print(f'FIX {e["fix"]["commit"]}, which closed {e["fix"]["closes"]} rows; the lines of code that it took out were of: {e["fix"]["took_out"]}')
        print('REPORTS: ' + ('; '.join(e['report'][:5]) or 'none'))
        t = e['transcript']; print(f'TRANSCRIPT that first held the claim, {t["first_at"]}: {t["first"]}' + (f'; numbered in {t["numbered"][0]}' if t['numbered'] else '') + f'\nPROGRAM: {e["reproducer"]}\n')

if __name__ == '__main__': main()
