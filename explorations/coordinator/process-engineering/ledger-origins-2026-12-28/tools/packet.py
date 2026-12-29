#!/usr/bin/env python3
"""What the scripts have on a row, in one piece, for the judge: packet.py N ...      packet.py --table > rows.tsv: a line for each row

Reads evidence/rows-evidence.jsonl.gz (evidence.py), old-run.jsonl.gz (run_on_old.py), neighbours.json (factors.py) and worked-beside.json (touched.py). `sort` is
run_on_old.py's word, but for two kinds of `fails`: `quoted` where the team's code gives a message of three words or more that the row
quotes, so that the gap most likely stood in the team's code; and `named` where it only raises the exception that the row names, such
as ClassCastException, which another fault can raise as well.
"""
import gzip, json, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/evidence/'
load = lambda f: {r['row']: r for r in map(json.loads, gzip.open(HERE + f, 'rt'))}
def every(f):
    """All rows with evidence: those from R-310 on, which the study drew from first, and the open ones before (`-early`)."""
    return {**load(f), **load(f.replace('.jsonl', '-early.jsonl'))}
flat = lambda s: re.sub(r'\W+', '', re.sub(r'(?:J\d+/\d+|\S+\.fss:\S+)', '', s)).lower()

NAME = r'\b[A-Z]\w+(?:Error|Exception|Overflow)\b'
def quotes(line):
    """(the messages of three words or more that the row quotes, the exceptions that it names); a type or a command in backticks is no message"""
    c = re.split(r'(?<!\\)\|', line); t = ' '.join([c[2], c[8] if len(c) > 8 else ''])
    q = re.findall(r"'([^']{10,160})'", t) + re.findall(r'"([^"]{10,160})"', t) + [x for x in re.findall(r'`([^`]{14,160})`', t) if re.search(NAME, x)]
    return [x for x in q if len(re.findall(r'[A-Za-z]{2,}', x)) >= 3 and not re.search(r'\.(tex|java|scala|fss|md)\b', x)], re.findall(NAME, t)

def said(o): return [l for k in ('walk', 'compile', 'run') if k in o for l in o[k][1]]
def sort(e, o):
    if o['sort'] != 'fails': return o['sort'], None
    out = flat(' '.join(said(o))); words, names = quotes(e['line'])
    hit = lambda qs: next((q for q in qs if len(flat(q)) >= 10 and flat(q)[:45] in out), None)
    return ('quoted', hit(words)) if hit(words) else ('named', hit(names)) if hit(names) else ('fails', None)
def blame(e):
    g = [s for s in e['source'] if s.get('by')]; names = {k for s in g for k in s['by']}
    return '-' if not g else names.pop() if len(names) == 1 else 'both'

def main():
    E, O = every('rows-evidence.jsonl.gz'), every('old-run.jsonl.gz'); near, worked = (json.load(open(HERE + f)) for f in ('neighbours.json', 'worked-beside.json'))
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
        for k in near.get(str(n), []): print(f'NEIGHBOUR R-{k}, closed shortly before this row was filed: ' + (re.split(r'(?<!\\)\|', E[k]['line'])[2].strip()[:300] if k in E else 'no evidence gathered; print it with facts-extract.sh'))
        for x in worked.get(str(n), []):
            who = f'climb batch {x["batch"]}, rung {x["rung"]} (explorations/compile-ladder/{x["folder"]}); its briefing or section names the row: {"yes" if x["briefed"] else "no"}; its texts name it: {", ".join(x["reports"]) or "no"}' if 'batch' in x else 'no rung of a batch'
            print(f'WORKED BESIDE IT while it was open: {x["commit"]}, {x["date"]}, changed {", ".join(x["changed"])}; {who}. "{x["subject"]}"')
        print('REPORTS: ' + ('; '.join(e['report'][:5]) or 'none'))
        t = e['transcript']; print(f'TRANSCRIPT that first held the claim, {t["first_at"]}: {t["first"]}' + (f'; numbered in {t["numbered"][0]}' if t['numbered'] else '') + f'\nPROGRAM: {e["reproducer"]}\n')

if __name__ == '__main__': main()
