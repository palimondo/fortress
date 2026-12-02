#!/usr/bin/env python3
"""Build the refreshed sorting map of FACTS: map.json, the generated sections 3 to 6 of MAP.md,
the claims files of step 1 and the table of step 2, from the map of 2026-11-24 and the refresh's
judgements. Run from the repository root:

    python3 explorations/coordinator/sorting-map-2026-12-02/evidence/scripts/build.py WORK

WORK is a scratch folder that holds old-claims.json (parse_claims.py) and ann1.json (ann.py).
The base is BASE below; FACTS and the ledger are read there with `git show`."""
import collections, json, os, re, subprocess, sys

BASE = '274357bd3'
OLD_BASE = '52a959b77'
OLD = 'explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/sorting-map/'
OUT = 'explorations/coordinator/sorting-map-2026-12-02/'
EV = OUT + 'evidence/'
WORK = sys.argv[1].rstrip('/') + '/'
SEVEN = ['F-19', 'F-44', 'F-90', 'F-130', 'F-163', 'F-343', 'F-388']

def git_show(rev, path):
    return subprocess.run(['git', 'show', f'{rev}:{path}'], capture_output=True, text=True, check=True).stdout

# ---------- row citations in the R-N form ----------
def rn(text):
    """'row 307' -> 'R-307'; 'rows 334 and 385' -> 'R-334 and R-385'; 'rows 523 to 525' -> 'R-523, R-524, R-525'."""
    def rng(m):
        a, b = int(m.group(2)), int(m.group(3))
        if b - a > 40 or b < a: return m.group(0)
        return ', '.join(f'R-{i}' for i in range(a, b + 1))
    text = re.sub(r'\b([Rr]ows) (\d+) to (\d+)\b', rng, text)
    def lst(m):
        nums = re.sub(r'(\d+)', r'R-\1', m.group(2))
        return nums
    text = re.sub(r'\b([Rr]ows) ((?:\d+(?:, | and |, and ))+\d+)\b', lst, text)
    text = re.sub(r'\b[Rr]ow (\d+)\b', r'R-\1', text)
    return text

# ---------- inputs ----------
def load_facts(text):
    d, order, sec = {}, [], None
    for line in text.splitlines():
        if line.startswith('## '): sec = line[3:].strip()
        m = re.match(r'^- (F-\d+)\b', line)
        if m: d[m.group(1)] = {'section': sec, 'line': line}; order.append(m.group(1))
    return d, order

base_facts, order = load_facts(git_show(BASE, 'explorations/coordinator/FACTS.md'))
old_facts, _ = load_facts(git_show(OLD_BASE, 'explorations/coordinator/FACTS.md'))
status = {k: ('new' if k not in old_facts else 'same' if old_facts[k]['line'] == base_facts[k]['line'] else 'changed') for k in order}
rowstat = {}
for line in git_show(BASE, 'explorations/fortress-gap-ledger.md').splitlines():
    m = re.match(r'^\|\s*(\d+)\s*\|', line)
    if m:
        cells = [c.strip() for c in line.split('|')]
        s = [c for c in cells if c in ('POSITIVE-VERIFIED', 'NEGATIVE-VERIFIED', 'NEGATIVE-BOUNDED', 'CONTESTED', 'RETIRED', 'FIXED', 'DUPLICATE')]
        rowstat[int(m.group(1))] = s[0] if s else '?'

old = json.load(open(OLD + 'map.json'))
oc = json.load(open(WORK + 'old-claims.json'))
ann = json.load(open(WORK + 'ann1.json'))
step2 = {}
for fname, stepno in (('step2-judgements.tsv', 2), ('step3-defects-on-other-subjects.tsv', 3), ('step4-parts.tsv', 4)):
    for line in open(EV + fname):
        p = line.rstrip('\n').split('\t')
        step2[(p[0], int(p[1][1:]))] = {'role': p[2], 'fate': p[3], 'note': p[4] if len(p) > 4 else '', 'step': stepno}

def opening(k):
    m = re.match(r'^- F-\d+ \*\*(.*?)\*\*', base_facts[k]['line'])
    t = m.group(1) if m else base_facts[k]['line'][len(k) + 3:]
    return t

def short_title(k, n=90):
    t = opening(k)
    if len(t) <= n: return t.rstrip('.')
    cut = t[:n].rsplit(' ', 1)[0]
    return cut.rstrip(',;:') + ' ...'

# ---------- subjects ----------
subjects = collections.OrderedDict((s['key'], dict(s)) for s in old['subjects'])
NEW_SUBJECTS = [
    ('S-par', 'the specification', 'the specification: implicit parallelism', 'F-19', 'runtime', 'S-listings'),
    ('W-spawn', 'walk', 'walk: spawned threads and their exceptions', 'F-418', 'runtime', 'W-natives'),
    ('W-load', 'walk', 'walk: refusals at load of ill-formed declarations', 'F-419', 'overloading', 'W-twoinst'),
    ('B-objexpr', 'both paths', "both paths: an object expression's own members", 'F-416', 'classes', 'B-bare'),
    ('L-bool', 'the library', 'the library: boolean operators', 'F-411', 'integers', 'L-equal'),
]
for key, area, label, owner, chunk, after in NEW_SUBJECTS:
    items = list(subjects.items())
    i = [k for k, _ in items].index(after) + 1
    items.insert(i, (key, {'key': key, 'area': area, 'label': label, 'owner': owner, 'chunk': chunk,
                           'labels_joined': [], 'home_entries': [], 'other_entries': [], 'new_2026_12_02': True}))
    subjects = collections.OrderedDict(items)
subjects['L-tuples']['label'] = 'the library: order on tuples and comparison values'
subjects['L-tuples']['relabelled_2026_12_02'] = 'was "the library: order on tuples"; takes F-421\'s `CMP` and `LEXICO`'
subjects['W-twoinst']['owner'] = None
subjects['W-twoinst']['owner_note'] = "R-416 holds walk's lack of the rule; the entries name it as a condition, and no entry is needed"
label = lambda key: subjects[key]['label'] if key in subjects else key

chunk_of_entry = {k: e['chunk'] for k, e in old['entries'].items()}
NEW_CHUNK = {'F-418': 'runtime', 'F-410': 'runtime', 'F-411': 'integers', 'F-414': 'classes', 'F-416': 'classes',
             'F-417': 'sizes', 'F-419': 'overloading', 'F-420': 'numerals', 'F-421': 'natives'}
chunk_of_entry.update(NEW_CHUNK)
chunk_order = {c['id']: c['apply_order'] for c in old['chunks']}

# ---------- entries ----------
def parse_fate(f):
    out = {'fate': None, 'rows': [], 'copies': [], 'newrow': False}
    for tok in [t.strip() for t in f.split(';')]:
        if tok in ('stays', 'cut', 'gone'): out['fate'] = tok
        elif tok.startswith('move '): out['fate'] = tok
        elif tok.startswith('copy '): out['copies'] += tok.split()[1:]
        elif tok.startswith('row '): out['rows'] += [int(x[2:]) for x in tok.split()[1:]]
        elif tok == 'newrow': out['newrow'] = True
    return out

def old_rows(k, n):
    for c in old['entries'][k]['claims']:
        if c[0] == n: return c[3]
    return []

def nums(ns):
    ns = sorted(set(ns)); out = []; i = 0
    while i < len(ns):
        j = i
        while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1: j += 1
        out.append(f'{ns[i]}' if j == i else f'{ns[i]}-{ns[j]}' if j > i + 1 else f'{ns[i]}, {ns[j]}')
        i = j + 1
    return ', '.join(out)

def rlist(rows):
    rows = sorted(set(rows))
    return ', '.join(f'R-{r}' for r in rows)

entries = collections.OrderedDict()
for k in order:
    oe = old['entries'].get(k)
    e = {'section': base_facts[k]['section'], 'title': short_title(k), 'chunk': chunk_of_entry[k],
         'refresh': {'base': status[k], 'step': 0, 'disposition_2026_11_24': oe['disposition'] if oe else None,
                     'line_2026_11_24': rn(oe['line'][2:]) if oe else None}}
    if k in ann:
        a = ann[k]
        e['claims_file'] = None  # set below
        e['shape'] = a['shape']; e['home'] = a['home']
        disp = a['disp']
        e['merged_into'] = disp.split()[1] if disp.startswith('merged') else None
        e['disposition'] = 'merged' if e['merged_into'] else disp
        e['why'] = a.get('why') or (oe['why'] if oe and e['disposition'] == oe['disposition'] else None)
        if e['disposition'] == 'not about the tree' and oe: e['why'] = oe['line'].split('not about the tree: ', 1)[1].split(' · ')[0]
        claims = []
        for c in a['claims']:
            pf = parse_fate(c['fate'])
            rows = pf['rows'] or ([] if c['part'] == 'gone' or c.get('same_as_2026_11_24') is None and oe is None else (old_rows(k, c['n']) if oe and c.get('same_as_2026_11_24') else []))
            if c['kind'] == 'defect' and not rows and pf['fate'] not in ('gone',):
                rows = [int(x) for x in re.findall(r'\b[Rr]ows? (\d+)', c['sentence'])]
            claims.append({'n': c['n'], 'kind': c['kind'], 'kind_2026_11_24': c.get('kind_2026_11_24'), 'subject': c['subject'] or e['home'],
                           'rows': rows, 'role': c['part'] if c['part'] != 'gone' else None, 'serves': c['serves'],
                           'fate': pf['fate'], 'copies': pf['copies'], 'newrow': pf['newrow'], 'sentence': rn(c['sentence']),
                           'kept_from_2026_11_24': bool(c.get('same_as_2026_11_24')),
                           'existed_2026_11_24': c.get('kind_2026_11_24') is not None})
        e['claims'] = claims
        e['checks'] = (oe['checks'] if oe else []) + [rn(x) for x in a.get('checks', [])]
        e['verdict'] = rn(a['verdict']) if 'verdict' in a else None
        e['notes'] = [rn(x) for x in a.get('notes', [])]
        e['overlap'] = [rn(x) for x in a.get('overlap', [])]
        e['title_claim'] = rn(a['title'])
        e['refresh']['step'] = 1
    else:
        e['claims_file'] = oe['claims_file']; e['shape'] = oe['shape']; e['home'] = oe['home']
        e['merged_into'] = oe['merged_into']; e['why'] = oe['why']
        if oe['disposition'] == 'not about the tree': e['why'] = oe['line'].split('not about the tree: ', 1)[1].split(' · ')[0]
        partof = {n: p['to'] for p in oe['parts'] for n in p['claims']}
        judged = False
        claims = []
        for c in oe['claims']:
            n, kind, subj, rows = c
            s2 = step2.get((k, n))
            role = s2['role'] if s2 else ('evidence' if kind == 'tests' else None)
            if s2:
                judged = True
                f = s2['fate']
                if f == 'cut': fate = 'cut'
                elif f == 'moves': fate = 'move ' + partof[n]
                elif f == 'stays': fate = 'move ' + oe['merged_into'] if oe['merged_into'] else 'stays'
                elif f.startswith('move'): fate = f
                elif oe['merged_into']: fate = 'move ' + oe['merged_into']
                elif n in partof: fate = 'move ' + partof[n]
                else: fate = 'stays'
            elif n in partof: fate = 'move ' + partof[n]
            elif n in oe['cut_copies']: fate = 'cut'
            elif oe['merged_into']: fate = 'move ' + oe['merged_into']
            else: fate = 'stays'
            if s2 and fate == 'stays': subj = oe['home']
            claims.append({'n': n, 'kind': kind, 'kind_2026_11_24': kind, 'subject': subj, 'rows': rows, 'role': role, 'serves': [],
                           'fate': fate, 'copies': [], 'newrow': kind == 'defect' and not rows,
                           'sentence': rn(oc[k]['claims'][str(n)][2]), 'kept_from_2026_11_24': True,
                           'judged_2026_12_02': bool(s2), 'note_2026_12_02': s2['note'] if s2 else '', 'existed_2026_11_24': True,
                           'judged_in_step': s2['step'] if s2 else None})
        e['claims'] = claims
        e['checks'] = oe['checks']; e['verdict'] = None; e['notes'] = []; e['overlap'] = []
        e['refresh']['step'] = 2 if judged else 0
        d = oe['disposition']
        cut_any = any(c['fate'] == 'cut' for c in claims)
        new_parts = any(c['fate'].startswith('move') and c['fate'] != 'move ' + str(oe['merged_into']) and c['n'] not in partof for c in claims)
        any_parts = any(c['fate'].startswith('move ') and c['fate'] != 'move ' + str(oe['merged_into']) for c in claims)
        if d in ('stays', 'rewritten', 'split'):
            d = 'split' if any_parts else ('rewritten' if (cut_any or oe['defects'] or oe['checks']) else 'stays')
        e['disposition'] = d
    # derived fields, in the old file's form
    parts = collections.OrderedDict()
    for c in e['claims']:
        f = c['fate'] or ''
        if f.startswith('move ') and f[5:] != e['merged_into']:
            to = f[5:]; parts.setdefault(to, {'claims': [], 'with': [], 'copies': [], 'subjects': []})
            (parts[to]['claims'] if c['role'] in ('claim', None) else parts[to]['with']).append(c['n'])
            parts[to]['subjects'].append(c['subject'])
    for c in e['claims']:
        for to in c['copies']:
            parts.setdefault(to, {'claims': [], 'with': [], 'copies': [], 'subjects': []})['copies'].append(c['n'])
    plist = []
    for to, p in parts.items():
        subj = collections.Counter(p['subjects']).most_common(1)[0][0] if p['subjects'] else None
        if not p['claims'] and not p['with'] and e['merged_into'] == to: continue
        plist.append({'subject': subj, 'claims': p['claims'], 'with': p['with'], 'copies': p['copies'], 'to': to,
                      'to_chunk': chunk_of_entry.get(to)})
    e['parts'] = [p for p in plist if p['claims'] or p['with']]
    e['copies_with_merge'] = [p for p in plist if not (p['claims'] or p['with'])]
    mo = collections.defaultdict(list)
    for c in e['claims']:
        if c['fate'] == 'cut': mo[c['kind_2026_11_24'] or c['kind']].append(c['n'])
    e['move_out'] = dict(mo)
    e['cut_copies'] = old['entries'][k]['cut_copies'] if k in old['entries'] and k not in ann else []
    e['defects'] = [{'n': c['n'], 'rows': c['rows']} for c in e['claims']
                    if c['fate'] not in ('gone', 'cut') and (c['kind'] == 'defect' or (k in ann and c['rows']))]
    e['owns'] = [s for s, v in subjects.items() if v['owner'] == k]
    entries[k] = e

for k, e in entries.items():
    if e['refresh']['step'] == 1:
        sec = e['section']
        e['claims_file'] = 'evidence/claims-' + {'Execution model': 'exec', 'The checker and the one library': 'checker',
                                                 'The harness and the gate': 'harness', 'Landed semantics': 'landed',
                                                 "The library's arrays and algebra": 'arrays',
                                                 "The specification and the repository's lineage": 'spec',
                                                 'The territory map': 'spec'}[sec] + '.md'

# ---------- subjects' entries ----------
for key, s in subjects.items():
    s['home_entries'] = []; s['other_entries'] = []
for k, e in entries.items():
    by = collections.defaultdict(list)
    for c in e['claims']:
        if c['fate'] == 'gone': continue
        by[c['subject']].append(c['n'])
    for subj, ns in by.items():
        if subj not in subjects: continue
        (subjects[subj]['home_entries'] if subj == e['home'] else subjects[subj]['other_entries']).append({'entry': k, 'claims': sorted(ns)})
dropped = []
for key in list(subjects):
    s = subjects[key]
    if s['owner'] == 'new' and not s['home_entries'] and not s['other_entries']:
        dropped.append(key); del subjects[key]

# ---------- groups ----------
groups = [dict(g) for g in old['groups']]
ADD = {'O21': ['F-410'], 'O80': ['F-420', 'F-323']}
for g in groups:
    for x in ADD.get(g['id'], []):
        if x not in g['entries']: g['entries'].append(x); g.setdefault('added_2026_12_02', []).append(x)
NEW_GROUPS = [
    ('O96', 'Spawned threads and their exceptions', "a spawned thread under walk, `Thread`'s methods on the compiled path, and R-82", ['F-418', 'F-335', 'F-19']),
    ('O97', "The boolean operators' top-level form", "the one library's top-level boolean operators, a default the curator has not decided", ['F-403', 'F-411']),
    ('O98', "The cell of a compiled mutable local", "the cell that holds a compiled mutable local at the top type, of arrow or tuple type", ['F-117', 'F-414']),
    ('O99', 'Dimensions', "`dim` declarations: the front end, the export check and the compiled checker's refusal (R-26)", ['F-416', 'F-282', 'F-182']),
    ('O100', "Walk's refusals at load of undeclared or cyclic names", "what walk refuses at load that the compiled checker refuses statically", ['F-403', 'F-416', 'F-419']),
    ('O101', 'Typecase tuple patterns', "how each path binds a typecase clause's tuple pattern", ['F-417', 'F-384', 'F-382']),
    ('O102', 'Integer division pairs and comparison values', "`DIVREM`, `DIVMOD`, `REM`, `MOD` and `DIV` at a zero divisor; `CMP` and `LEXICO`; `Maybe`", ['F-421', 'F-312', 'F-306', 'F-92', 'F-21']),
]
for gid, name, shared, ents in NEW_GROUPS:
    groups.append({'id': gid, 'name': name, 'shared': shared, 'sources': ['refresh 2026-12-02'], 'entries': ents, 'new_2026_12_02': True})
for g in groups:
    g['shared'] = rn(g['shared']); g['name'] = rn(g['name'])
    cnt = collections.Counter(chunk_of_entry[x] for x in g['entries'])
    g['chunks'] = dict(cnt.most_common())

# ---------- chunks ----------
chunks = []
for c in old['chunks']:
    c = dict(c)
    c['entries'] = [k for k in order if chunk_of_entry[k] == c['id']]
    c['subjects'] = [s for s in c['subjects'] if s in subjects] + [s for s, v in subjects.items() if v.get('new_2026_12_02') and v['chunk'] == c['id']]
    chunks.append(c)
cross = []
for k, e in entries.items():
    for p in e['parts']:
        if p['to_chunk'] and p['to_chunk'] != e['chunk']:
            cross.append({'entry': k, 'from_chunk': e['chunk'], 'subject': p['subject'], 'claims': sorted(p['claims'] + p['with']),
                          'copies': p['copies'], 'to': p['to'], 'to_chunk': p['to_chunk'],
                          'against_order': chunk_order[p['to_chunk']] > chunk_order[e['chunk']]})

# ---------- lines ----------
CHECK_SHORT = {'cites a thing that is gone or moved': 'cites a thing that is gone'}
def owner_phrase(k, home):
    s = subjects.get(home)
    if not s: return 'no owner'
    if s['owner'] == k: return 'owner'
    if s['owner'] in (None, 'new'): return 'no owner entry'
    return f"owner {s['owner']}"

def line_for(k, e):
    d = e['disposition']; home = e['home']
    if d == 'stays': head = f'stays as it is: "{label(home)}" ({owner_phrase(k, home)})'
    elif d == 'rewritten': head = f'rewritten in place: "{label(home)}" ({owner_phrase(k, home)})'
    elif d == 'split': head = f'split: keeps "{label(home)}" ({owner_phrase(k, home)})'
    elif d == 'merged': head = f"merged into {e['merged_into']}: {e['why']}"
    else: head = f"not about the tree: {e['why']}"
    out = [f'- {k} · ' + rn(head)]
    if e['parts']:
        ps = []
        for p in e['parts']:
            t = f'"{label(p["subject"])}" ({nums(p["claims"]) or nums(p["with"])}'
            if p['claims'] and p['with']: t += f' with {nums(p["with"])}'
            t += f') to {p["to"]}'
            if p['copies']: t += f', copying {nums(p["copies"])}'
            ps.append(t)
        out.append('parts: ' + '; '.join(ps))
    if e['copies_with_merge']:
        out.append('copies with the merge: ' + '; '.join(f'{nums(p["copies"])} to {p["to"]}' for p in e['copies_with_merge']))
    if e['move_out']:
        out.append('cut: ' + '; '.join(f'{kind} {nums(ns)}' for kind, ns in sorted(e['move_out'].items())))
    if e['defects']:
        ds = []
        for dd in e['defects']:
            ds.append(f"{rlist(dd['rows'])} ({dd['n']})" if dd['rows'] else f"no row named ({dd['n']})")
        out.append('defects: ' + '; '.join(ds))
    chk = [CHECK_SHORT.get(x, x) for x in e['checks'] if len(x) < 60]
    if chk: out.append('check: ' + ', '.join(chk))
    if any(len(x) >= 60 for x in e['checks']): out.append('check: see its claims file')
    r = e['refresh']
    if r['base'] == 'new': out.append('new since 2026-11-24')
    elif r['step'] or r['base'] == 'changed':
        tag = 'refreshed'
        if r['disposition_2026_11_24'] and r['disposition_2026_11_24'] != e['disposition']:
            tag += f" (was {r['disposition_2026_11_24']})"
        out.append(tag)
    return ' · '.join(out) + '.'

for k, e in entries.items():
    e['line'] = line_for(k, e)

# ---------- numbers ----------
def shape_of(e):
    return e['shape']
num = {}
num['entries'] = len(entries)
num['claims'] = sum(1 for e in entries.values() for c in e['claims'] if c['fate'] != 'gone')
num['shapes'] = dict(collections.Counter(e['shape'] for e in entries.values()))
num['claims_by_kind'] = dict(collections.Counter(c['kind'] for e in entries.values() for c in e['claims'] if c['fate'] != 'gone'))
num['claims_by_role'] = dict(collections.Counter(c['role'] or 'not re-judged' for e in entries.values() for c in e['claims'] if c['fate'] != 'gone'))
num['claims_by_fate'] = dict(collections.Counter((c['fate'] or '').split()[0] for e in entries.values() for c in e['claims'] if c['fate'] != 'gone'))
ing = set(x for g in groups for x in g['entries'])
num['groups'] = len(groups)
num['entries_in_groups'] = len(ing)
dc = [c for e in entries.values() for c in e['claims'] if c['kind'] == 'defect' and c['fate'] not in ('gone', 'cut')]
num['defect_claims_with_row'] = sum(1 for c in dc if c['rows'])
num['defect_claims_without_row'] = sum(1 for c in dc if not c['rows'])
num['dispositions'] = dict(collections.Counter(e['disposition'] for e in entries.values()))
num['split_parts'] = dict(collections.Counter(str(len(e['parts']) + 1) for e in entries.values() if e['disposition'] == 'split'))
num['cross_chunk_parts'] = len(cross)
num['cross_chunk_claims'] = sum(len(x['claims']) for x in cross)
num['subjects'] = len(subjects)
num['subjects_without_owner'] = [k for k, s in subjects.items() if s['owner'] in ('new', None)]
num['entries_with_defect_text'] = sum(1 for e in entries.values() if e['defects'])
since = {}
since['base'] = BASE
since['entries_refreshed'] = sum(1 for e in entries.values() if e['refresh']['step'] == 1)
since['entries_by_base_status'] = dict(collections.Counter(status[k] for k in entries if entries[k]['refresh']['step'] == 1))
since['entries_step2'] = sum(1 for e in entries.values() if e['refresh']['step'] == 2)
ch = collections.Counter()
for k, e in entries.items():
    o = e['refresh']['disposition_2026_11_24']
    if o is None: ch[('new', e['disposition'])] += 1
    elif o != e['disposition']: ch[(o, e['disposition'])] += 1
since['dispositions_changed'] = {f'{a} -> {b}': n for (a, b), n in sorted(ch.items(), key=lambda x: -x[1])}
since['dispositions_changed_total'] = sum(n for (a, b), n in ch.items() if a != 'new')
rj = collections.Counter(); rj_out = collections.defaultdict(collections.Counter)
for k, e in entries.items():
    for c in e['claims']:
        if e['refresh']['step'] == 1 and c['existed_2026_11_24'] or c.get('judged_2026_12_02'):
            kind = c['kind_2026_11_24'] or c['kind']
            rj[kind] += 1
            rj_out[kind][('gone' if c['fate'] == 'gone' else (c['role'] or '?') + ', ' + (c['fate'] or '').split()[0])] += 1
since['claims_rejudged_by_kind'] = dict(rj)
since['claims_rejudged_total'] = sum(rj.values())
since['outcomes_by_kind'] = {k: dict(v) for k, v in rj_out.items()}
since['new_claims_step1'] = sum(1 for e in entries.values() if e['refresh']['step'] == 1 for c in e['claims'] if not c['existed_2026_11_24'])
since['reworded_claims_step1'] = sum(1 for e in entries.values() if e['refresh']['step'] == 1 for c in e['claims'] if c['existed_2026_11_24'] and not c['kept_from_2026_11_24'] and c['fate'] != 'gone')
since['gone_claims_step1'] = sum(1 for e in entries.values() for c in e['claims'] if c['fate'] == 'gone')
since['detail_history_plan_step2'] = dict(collections.Counter(c['kind'] for e in entries.values() for c in e['claims'] if c.get('judged_2026_12_02')))
since['detail_history_plan_step2_fates'] = {f'{a} {b}': n for (a, b), n in collections.Counter((c['kind'], c['fate'].split()[0]) for e in entries.values() for c in e['claims'] if c.get('judged_2026_12_02')).items()}
since['subjects_new'] = [s[0] for s in NEW_SUBJECTS]
since['subjects_dropped'] = dropped
since['seven'] = {k: entries[k]['disposition'] for k in SEVEN}

newmap = {
    'about': "The data of MAP.md beside this file: the sorting map of FACTS of 2026-11-24, refreshed on 2026-12-02 at base "
             f"{BASE} for the entries changed and added since and for the re-sort's rules that the curator took on 2026-12-01, "
             "with the body characterization of entry sentences taken in. Each claim carries its kind of 2026-11-24, its role "
             "(the experiment's six parts of an entry body: claim, condition, mechanism, requirement, evidence, history) and its fate (stays, moves to an entry, is cut, or is "
             "gone at the base). `move_out` now lists the claims that are cut, by kind; nothing goes to a report.",
    'sources': ['../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/map.json'] + ['../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/' + x for x in old['sources']] + ['evidence/step1-annotations.txt', 'evidence/step2-judgements.tsv', 'evidence/step1-kinds.txt'],
    'base': BASE,
    'kinds': old['kinds'],
    'roles': ['claim', 'condition', 'mechanism', 'requirement', 'evidence', 'history'],
    'claim_fields': ['n', 'kind', 'subject', 'rows', 'role', 'serves', 'fate', 'copies'],
    'numbers': num,
    'since_2026_11_24': since,
    'subjects': list(subjects.values()),
    'groups': groups,
    'entries': {},
    'chunks': chunks,
    'cross_chunk_parts': cross,
    'pilot': old['pilot'],
}
for k, e in entries.items():
    d = dict(e)
    d['claims'] = [[c['n'], c['kind'], c['subject'], c['rows'], c['role'], c['serves'], c['fate'], c['copies']] for c in e['claims']]
    newmap['entries'][k] = d
def compact(o, ind=0):
    """JSON with objects indented one space a level and every array without an object on one line, as the old file."""
    pad = ' ' * ind
    if isinstance(o, dict):
        if not o: return '{}'
        items = [f'{pad} {json.dumps(k, ensure_ascii=False)}: {compact(v, ind + 1)}' for k, v in o.items()]
        return '{\n' + ',\n'.join(items) + '\n' + pad + '}'
    if isinstance(o, list) and any(isinstance(x, dict) for x in o):
        return '[\n' + ',\n'.join(pad + ' ' + compact(x, ind + 1) for x in o) + '\n' + pad + ']'
    return json.dumps(o, ensure_ascii=False)
open(OUT + 'map.json', 'w').write(compact(newmap) + '\n')
json.dump({'entries': entries, 'since': since, 'numbers': num}, open(WORK + 'full.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps(num, indent=1)); print(json.dumps(since, indent=1))
