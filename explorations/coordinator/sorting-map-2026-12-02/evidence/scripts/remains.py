#!/usr/bin/env python3
"""Write evidence/remains.md, what the refresh did not judge again, from the builder's data. Run after build.py:
    python3 explorations/coordinator/sorting-map-2026-12-02/evidence/scripts/remains.py WORK"""
import collections, json, sys
WORK = sys.argv[1].rstrip('/') + '/'
OUT = 'explorations/coordinator/sorting-map-2026-12-02/'
f = json.load(open(WORK + 'full.json')); E = f['entries']
m = json.load(open(OUT + 'map.json')); S = {s['key']: s for s in m['subjects']}
L = []; w = L.append
w("<!-- What the sorting map's refresh of 2026-12-02 did not judge again, after its four steps (the entries changed or added, the claims of the kinds detail, history and plan, the defects on another subject, the parts of the other splits), with the entries each item touches; written at base 274357bd3 from map.json by script. -->\n")
w("# What remains of the re-judging\n")
w("Step 1 read again every claim of the 94 entries changed or added since 2026-11-24, with F-175 and the seven. In the other 254 entries, step 2 judged every claim of the kinds detail, history and plan (275 claims), step 3 every defect that the map had left in an entry whose home is another subject (49), and step 4 every claim of the parts that the map split off (142). What the re-sort's rules of 2026-12-01 can still change, in those 254 entries, is below. A writer of a chunk settles these for the entries of the chunk before the chunk runs.\n")
cp = [(k, p) for k, e in E.items() if e['refresh']['step'] != 1 for p in e['parts']]
w(f"## 1. What goes with each part that still moves, {len(cp)} parts in {len(set(k for k, _ in cp))} entries\n")
w("Step 4 found that 100 of the 142 claims of the parts serve their entry's own claim and stay with it or its merge, and that 42 move as the map said; it did not judge which tests and report pointers go with each part that still moves, or are copied (step 1 did, for its entries: the `copying` of section 5). Entries: " + ', '.join(sorted(set(k for k, _ in cp), key=lambda k: list(E).index(k))) + '.\n')
dd = [(k, c['n']) for k, e in E.items() if e['refresh']['step'] != 1 for c in e['claims'] if c['kind'] == 'defect' and c['fate'] not in ('cut', 'gone')]
w(f"## 2. Whether each defect sentence is a bare verdict, {len(dd)} claims in {len(set(k for k, _ in dd))} entries\n")
w("The map counts an entry with a defect as rewritten in place, since its description goes to the row. Where a sentence is already a bare verdict with its row's number, nothing goes, and the entry may stay as it is (step 1 turned 17 of the 34 entries that the map had as rewritten into entries that stay: some because their defect sentences are bare verdicts, most because their detail or history is a condition, a mechanism or evidence). The lines of section 5 list each defect with its claim number.\n")
nr = [(k, c['n']) for k, e in E.items() for c in e['claims'] if c['kind'] == 'defect' and not c['rows'] and c['fate'] not in ('cut', 'gone')]
w(f"## 3. Defects that name no row, {len(nr)} claims\n")
w("Before such a sentence is treated as a defect, a writer checks whether the team built the behaviour on purpose (a team comment that states the rule, a commit message, the same choice across its types); if not, its description goes to a new row, and the verdict stays with that row's number. Entries, with their claims: " + '; '.join(f"{k} ({n})" for k, n in nr) + '.\n')
nj = collections.Counter(c['kind'] for k, e in E.items() if e['refresh']['step'] != 1 for c in e['claims'] if c['role'] is None)
w(f"## 4. The role of every other claim, {sum(nj.values()):,} claims in the 254 entries\n")
w("Their role (claim, condition, mechanism, requirement, evidence: the job the sentence does for its entry) is not given; by kind: " + ', '.join(f'{k} {v}' for k, v in nj.most_common()) + ". Two rules turn on it: a mechanism that no worker needs to change or rely on the behaviour is cut (only the route and the classes to search for stay); and a pointer to another entry or a report is evidence that travels with the claim it serves. In step 1, 37 of 367 property claims were mechanism, all kept, and 7 property claims were cut as repeats of another entry.\n")
w("## 5. Subjects without an owner entry\n")
for k in [k for k, s in S.items() if s['owner'] == 'new']:
    s = S[k]
    w(f"- \"{s['label']}\": " + ', '.join(f"{h['entry']} ({', '.join(map(str, h['claims']))})" for h in s['other_entries']) + ". These claims move to \"a new entry\"; whether one is made, or the claims go to an entry of a near subject, is the writer's to settle with the chunk.")
w('')
ck = [k for k, e in E.items() if e['refresh']['step'] != 1 and e['checks']]
w(f"## 6. The checks of 2026-11-24 in entries not read again, {len(ck)} entries\n")
w("Their findings (false today, beyond its support, cites a thing that is gone, a row's status disagrees, unsettled) were not checked against the base; section 8 of the map lists them. A writer settles each before rewording. Entries: " + ', '.join(ck) + '.\n')
w("## 7. Overlap of the changed claims\n")
w("The claims kept word for word from 2026-11-24 keep that day's overlap search; the new entries' claims were searched against FACTS at the base. The 105 claims reworded at the base (most of them a fixed row turned into a property) were not searched again; their sentences name the entries they rest on.\n")
open(OUT + 'evidence/remains.md', 'w').write('\n'.join(L))
print(len(cp), len(dd), len(nr), sum(nj.values()), len(ck))
