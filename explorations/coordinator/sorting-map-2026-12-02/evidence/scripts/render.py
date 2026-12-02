#!/usr/bin/env python3
"""Render the refreshed sorting map's text from map.json and the builder's full data: sections 3 to 6
of MAP.md (to WORK/generated.md), the claims files of step 1 and the table of step 2 (into evidence/).
Run from the repository root after build.py:

    python3 explorations/coordinator/sorting-map-2026-12-02/evidence/scripts/render.py WORK"""
import collections, json, re, sys

OUT = 'explorations/coordinator/sorting-map-2026-12-02/'
EV = OUT + 'evidence/'
WORK = sys.argv[1].rstrip('/') + '/'
m = json.load(open(OUT + 'map.json'))
full = json.load(open(WORK + 'full.json'))
E = full['entries']
S = collections.OrderedDict((s['key'], s) for s in m['subjects'])
label = lambda k: S[k]['label'] if k in S else k
AREAS = ['the checker', 'the code generator', 'the compiled runtime', 'walk', 'both paths', 'the library',
         'the specification', 'the harness and the gate', 'the tools', 'the repository', 'the model program']
AREA_HEAD = {'the checker': 'The checker', 'the code generator': 'The code generator', 'the compiled runtime': 'The compiled runtime',
             'walk': 'Walk', 'both paths': 'Both paths', 'the library': 'The library', 'the specification': 'The specification',
             'the harness and the gate': 'The harness and the gate', 'the tools': 'The tools', 'the repository': 'The repository',
             'the model program': 'The model program'}

def nums(ns):
    ns = sorted(set(ns)); out = []; i = 0
    while i < len(ns):
        j = i
        while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1: j += 1
        out.append(f'{ns[i]}' if j == i else f'{ns[i]}-{ns[j]}' if j > i + 1 else f'{ns[i]}, {ns[j]}')
        i = j + 1
    return ', '.join(out)

out = []
w = out.append
# ---------------- section 3 ----------------
w('## 3. The subjects\n')
w('How the subjects were made, on 2026-11-24: each label of the claims files was joined to one subject of this list, by its meaning. '
  'A claim with no label takes its entry\'s home. The owner was chosen among the home entries: the one whose title states the subject best. '
  '"No owner entry" means that no entry has the subject as its home.\n')
w('What the refresh changed: a claim judged again carries the subject that its role gives it, so a condition, mechanism, '
  'requirement or piece of evidence takes the subject of the claim it serves. Five subjects are new, each owned by the entry that holds it: '
  + '; '.join(f'"{S[k]["label"]}" ({S[k]["owner"]})' for k in m['since_2026_11_24']['subjects_new']) + '. '
  'Two subjects lost every claim and are gone: "the library: native bindings of strings" and "the model program: its lines on both paths", whose claims now serve their entries\' own claims. '
  '"The library: order on tuples" is now "the library: order on tuples and comparison values", since it takes F-421\'s `CMP` and `LEXICO`. '
  '"Walk: two instantiations of one trait" needs no entry: R-416 holds walk\'s lack of the rule, and the entries that name it do so as a condition.\n')
w('Each line gives the subject, its owner, its chunk (section 6), then its home entries, each with the numbers of its claims on the subject, '
  'and after "also" the entries that speak to it from another home.\n')
for area in AREAS:
    keys = [k for k, s in S.items() if s['area'] == area]
    if not keys: continue
    w(f'### {AREA_HEAD[area]}\n')
    for k in keys:
        s = S[k]
        own = s['owner'] if s['owner'] not in (None, 'new') else ('no owner entry' + (f' ({s["owner_note"]})' if s.get('owner_note') else ''))
        home = ', '.join(f"{h['entry']} ({nums(h['claims'])})" for h in s['home_entries'])
        oth = ', '.join(f"{h['entry']} ({nums(h['claims'])})" for h in s['other_entries'])
        tag = ' New on 2026-12-02.' if s.get('new_2026_12_02') else (f" Relabelled: {s['relabelled_2026_12_02']}." if s.get('relabelled_2026_12_02') else '')
        w(f"- **{s['label']}**. Owner: {own}. Chunk: {s['chunk']}. {home or 'No home entry'}." + (f' Also: {oth}.' if oth else '') + tag)
    w('')
# ---------------- section 4 ----------------
w('## 4. The groups of overlap\n')
w('Each group is given once, joined from the overlap lists at the end of the claims files of 2026-11-24. Its source names the file and the place '
  'of the item in that list: `exec.4` is the fourth item of the list in `claims-exec.md`. A group names every entry that its items name, so it is '
  'wider than the claim that its entries share. The refresh adds the new entries to two groups (O21 and O80, with F-323 to O80) and makes seven '
  'groups for the new entries\' overlaps (O96 to O102). After the entries: what they share, then the chunks that hold them, with the count in each.\n')
for g in m['groups']:
    add = f" Added on 2026-12-02: {', '.join(g['added_2026_12_02'])}." if g.get('added_2026_12_02') else ''
    w(f"- {g['id']} **{g['name']}** ({', '.join(g['sources'])}): {', '.join(g['entries'])}. They share {g['shared']}. "
      f"Chunks: {', '.join(f'{c} {n}' for c, n in g['chunks'].items())}.{add}")
w('')
# ---------------- section 5 ----------------
w("## 5. Each entry's disposition\n")
w('One line for each entry, in the order of FACTS at the base. The line gives the disposition, the entry\'s home subject and whether it owns it; '
  'the parts that leave it, each with its head claims, the claims that serve them ("with") and the claims copied to the taking entry; the claims '
  'cut ("cut", by their kind of 2026-11-24: the reader does not need them, and `record.py set` keeps the whole earlier line in the entry\'s history); '
  'the defects, each a bare verdict that stays with its row\'s number while its description goes to the row; and the finding of the checks of '
  '2026-11-24. "Refreshed" marks an entry of step 1, or one whose claims of the kinds detail, history or plan (step 2) or whose defects on another subject (step 3) or parts (step 4) were judged again, with its '
  'disposition of 2026-11-24 where it changed. A claim of the kind tests stays with the claims it serves.\n')
sec = None
for k, e in E.items():
    if e['section'] != sec:
        sec = e['section']; w(f'\n### {sec}\n')
    w(e['line'])
w('')
# ---------------- section 6 ----------------
w('## 6. The chunks for the batch mode\n')
w('Twelve chunks, cut so that every subject\'s home entries, and every merge, fall in one chunk; the refresh adds each new entry to the chunk '
  'of its subject. A subject\'s chunk is listed in section 3. The entries are in the order of FACTS.\n')
for c in m['chunks']:
    w(f"### {c['id']}: {c['name']} ({len(c['entries'])} entries)\n")
    w('Subjects: ' + '; '.join(f'"{label(s)}"' for s in c['subjects']) + '.\n')
    w('Entries: ' + ', '.join(c['entries']) + '.\n')
w('### Order and the parts that cross chunks\n')
cross = m['cross_chunk_parts']
against = [x for x in cross if x['against_order']]
w(f"{len(cross)} parts, {sum(len(x['claims']) for x in cross)} claims, leave an entry of one chunk for an entry in another. For each, the writer of "
  'the giving chunk cuts the claims and writes a pointer, and the writer of the taking chunk adds them to the taking entry from the old text, '
  'with the claims they copy. Apply the taking chunk first, so that no claim is missing between two applies. The order below does that for all '
  f"but {len(against)} parts ({sum(len(x['claims']) for x in against)} claims), marked \"against the order\"; for those, the claim stays in the "
  'history and in `map.json` until its taking chunk is applied, and the record is not read in between.\n')
order = sorted(m['chunks'], key=lambda c: c['apply_order'])
w('Order: ' + ', '.join(f"{c['apply_order']}. {c['id']}" for c in order) + '.\n')
for c in order:
    for x in [x for x in cross if x['to_chunk'] == c['id']]:
        cp = f", copying {nums(x['copies'])}" if x['copies'] else ''
        w(f"- To {x['to_chunk']} from {x['from_chunk']}: {x['entry']} ({nums(x['claims'])}{cp}), \"{label(x['subject'])}\", to {x['to']}."
          + (' Against the order.' if x['against_order'] else ''))
w('')
open(WORK + 'generated.md', 'w').write('\n'.join(out) + '\n')

# ---------------- claims files of step 1 ----------------
FILES = collections.OrderedDict([
    ('claims-exec.md', ('Execution model', 'the section "Execution model"')),
    ('claims-checker.md', ('The checker and the one library', 'the section "The checker and the one library"')),
    ('claims-harness.md', ('The harness and the gate', 'the section "The harness and the gate"')),
    ('claims-landed.md', ('Landed semantics', 'the section "Landed semantics"')),
    ('claims-arrays.md', ("The library's arrays and algebra", 'the section "The library\'s arrays and algebra"')),
    ('claims-spec.md', (None, 'the sections "The specification and the repository\'s lineage" and "The territory map"')),
])
old_files = {k: v for k, v in json.load(open(OUT + 'map.json'))['entries'].items()}
OLDMAP = json.load(open('explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/sorting-map/map.json'))['entries']
for fname, (secname, desc) in FILES.items():
    ks = [k for k, e in E.items() if e['refresh']['step'] == 1 and e['claims_file'] == 'evidence/' + fname]
    if not ks: continue
    L = []
    L.append(f'<!-- The claims of the {len(ks)} FACTS entries of {desc} that the sorting map\'s refresh of 2026-12-02 read again (changed or added since 2026-11-24, F-175, and the seven that the map kept whole across subjects), each with its kind, its role, its subject and its fate, in the form of the claims files of 2026-11-24 (`brief-claims.md`) with the body characterization taken in; written at base 274357bd3, judging each claim by the re-sort\'s rules of 2026-12-01. -->\n')
    L.append(f'# Claims refreshed: {desc}\n')
    L.append('Conventions. Each claim is `cN · kind · role · subject · sentence → fate`. The kind is the claims files\' (property, defect, history, plan, '
             'choice, detail, tests, pointer), the claim\'s kind at the base; where it was another on 2026-11-24, both are given. The role is the job the '
             'sentence does for its entry, one of the experiment\'s six parts of an entry body: claim, condition, mechanism, requirement (what the claim means for the work), evidence or history; a role other than '
             'claim names the claim it serves ("of c1"). The fate: stays; moves to F-n (a head claim with the claims that serve it, or a merge); '
             'is copied to F-n as well; is cut (the reader does not need it; the history keeps it); or is gone at the base. A defect keeps its bare '
             'verdict with its row\'s number, and its description goes to the row ("R-n"). A claim kept word for word from 2026-11-24 keeps its '
             'number and its sentence; a claim new at the base takes the next number. "Overlap" gives the search for each new claim; for the claims '
             'kept from 2026-11-24 the overlap of the claims file of that day stands. Ledger rows are cited `R-N`.\n')
    for k in ks:
        e = E[k]
        st = e['refresh']['base']
        basetxt = {'new': 'new since 2026-11-24', 'changed': 'changed since 2026-11-24',
                   'same': 'unchanged since 2026-11-24; one of the seven that the map kept whole across subjects'}[st]
        oldf = OLDMAP[k]['claims_file'] if k in OLDMAP else None
        L.append(f'## {k}, "{e["title"]}"\n')
        L.append(f'- Base: {basetxt}.' + (f' On 2026-11-24 ({oldf}): {e["refresh"]["line_2026_11_24"]}' if oldf else ''))
        L.append(f'- Now: {e["line"][2:]}')
        L.append('- Claims:')
        for c in e['claims']:
            kind = c['kind'] + (f' (on 2026-11-24 {c["kind_2026_11_24"]})' if c.get('kind_2026_11_24') and c['kind_2026_11_24'] != c['kind'] else '')
            if c['fate'] == 'gone':
                L.append(f"  - c{c['n']} · {kind} · gone at the base · {label(c['subject'])} · {c['sentence']}")
                continue
            part = c['role'] + (f" of c{', c'.join(str(x) for x in c['serves'])}" if c['serves'] else '')
            fate = c['fate'].replace('move ', 'moves to ')
            if c['copies']: fate += '; copied to ' + ', '.join(c['copies'])
            if c['rows']: fate += '; description to ' + ', '.join(f'R-{r}' for r in c['rows'])
            if c.get('newrow'): fate += '; no row holds it'
            L.append(f"  - c{c['n']} · {kind} · {part} · {label(c['subject'])} · {c['sentence']} → {fate}")
        if e['overlap']:
            L.append('- Overlap:')
            for o in e['overlap']: L.append(f'  - {o}')
        elif oldf:
            L.append(f'- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/{oldf}`, {k}; a claim new at the base names its overlaps in its sentence.')
        chk = list(e['checks'])
        L.append('- Checks: ' + ('; '.join(chk) if chk else 'no finding of 2026-11-24.'))
        L.append(f"- Shape: {e['shape']}. Title: {e['title_claim']}.")
        if e.get('verdict'): L.append(f"- Verdict on the seven: {e['verdict']}")
        for n in e['notes']: L.append(f'- Note: {n}')
        L.append('')
    open(EV + fname, 'w').write('\n'.join(L))

# ---------------- table of step 2 ----------------
PIPE = '\\|'
T = []
T.append('<!-- The judgements of steps 2 to 4 of the sorting map\'s refresh of 2026-12-02: each claim of the kinds detail, history and plan, each defect on another subject that the map of 2026-11-24 left in its entry, and each claim of a part that it split off, in the 254 entries that step 1 did not read again, with its role and its fate under the re-sort\'s rules of 2026-12-01; written at base 274357bd3 from the claims files of 2026-11-24, without reading the entries again. -->\n')
T.append('# Claims judged again in steps 2 to 4\n')
T.append('Step 2. On 2026-11-24 the map put every claim of the kinds detail, history and plan "out", to the history or to the report. The rules of 2026-12-01 send nothing to a '
         'report and keep a sentence that is a condition, a mechanism a worker needs, what the claim means for the work, or its evidence. So each '
         'claim of those kinds was judged from its sentence in the claims file: its role, and whether it stays (or goes with its merge or part) or is cut.\n')
T.append('Step 3. The map of 2026-11-24 left in its entry a defect whose subject is another entry\'s, unless it went with a part. Under the rules its bare verdict stays only where it limits the entry\'s own claim (a condition); otherwise it moves, as a pointer, to the owner of its subject. Each such defect was judged from its sentence.\n')
T.append('Step 4. The map of 2026-11-24 split off, as a part, every property and choice claim that an entry makes on another subject. Under the rules a sentence that does two jobs goes with the claim it serves. So each claim of those parts was judged from its sentence and the entry\'s own claims: does it serve the entry\'s claim (it stays, or goes with the entry\'s merge), or is it a claim of its own (it moves, as the map said)?\n')
T.append('A claim that moves goes to another subject\'s entry. The sentence is the claims file\'s, its row citations put in the `R-N` form.\n')
T.append('| step | entry | claim | kind | role | fate | sentence | note |')
T.append('|---|---|---|---|---|---|---|---|')
for k, e in E.items():
    for c in e['claims']:
        if c.get('judged_2026_12_02'):
            sent = c['sentence'].replace('|', PIPE); note = c.get('note_2026_12_02', '').replace('|', PIPE)
            T.append(f"| {c.get('judged_in_step')} | {k} | c{c['n']} | {c['kind']} | {c['role']} | {c['fate']} | {sent} | {note} |")
open(EV + 'steps2-4-judgements.md', 'w').write('\n'.join(T) + '\n')
print('ok', len(out))
