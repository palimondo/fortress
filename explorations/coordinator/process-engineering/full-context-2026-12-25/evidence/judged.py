"""judged.py: the 450 judged cases of answer.md joined with their places from cases-dec.pkl. Writes judged.pkl."""
import re, pickle
import pandas as pd
t = open('/tmp/claude-0/s/942566632896/scratchpad/studies-trial/mistakes/answer.md').read()
t = t[t.index('## All 450 cases by main kind'):]
base = {}
for d in pickle.load(open('base.pkl', 'rb')):
    if d['kind'] != 'answer': base.setdefault(d['id'], d)
cases = {c['n']: c for c in pickle.load(open('cases-dec.pkl', 'rb'))}
rows = []
for m in re.finditer(r'\*\*(?:(\d+)\. ([^*]+)|(Not counted)[^*]*)\*\* \((\d+)\): (.*)', t):
    kind = int(m[1]) if m[1] else 0
    items = re.findall(r'(\d+) ([0-9a-f]{8}-[0-9a-f]{4})((?:\.\d+)?) (\d\d-\d\d \d\d:\d\d)(\*?)', m[5])
    assert len(items) == int(m[4]), (kind, len(items), m[4])
    for n, i, _, when, star in items:
        c = cases[int(n)]
        ids = [p['bare'] for p in c['places']] + [p['id'].partition('.')[0] for p in c['points']]
        rows.append(dict(n=int(n), kind=kind, id=i, when=when, star=bool(star), found=c['found'], agrees=i in ids, who=base[i]['kind'] if i in base else None))
r = pd.DataFrame(rows).sort_values('n')
r.to_pickle('judged.pkl')
if __name__ == '__main__':
    print(len(r), r.agrees.mean(), (r.kind > 0).sum(), r.star.sum(), r[r.kind > 0].star.sum())
    print(pd.crosstab(r.who.fillna('none'), r.star))
    print(r[~r.agrees])
