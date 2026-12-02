# Builds page.html (the page for the curator) and REPORT.md (the report) of the re-sort rule test, 2026-12-02.
# Inputs beside it: entries.py (each entry as the rules make it), openings.py (the openings judged under four
# candidate rules), analysis.py (the rules' failures and gaps, the decisions, the questions), house.py (the house style).
# The current texts are FACTS.md at BASE, the last commit that changed it before this test.
# It writes page.html beside itself and REPORT.md in the folder above. Run: python3 build.py; then node check.js.
import re, html, sys, os, subprocess, difflib, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from entries import ENTRIES
from openings import OPEN
from analysis import RULES, DECISIONS, QUESTIONS
import house

ROOT = '/home/user/fortress/'
BASE = 'b4ebc0adf'
MAPDIR = 'explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/sorting-map/'
REPORT_DIR = 'explorations/coordinator/resort-rule-test-2026-12-02/'

def git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True, check=True).stdout

OLD = {}
for ln in git('show', BASE + ':explorations/coordinator/FACTS.md').splitlines():
    m = re.match(r'- (F-\d+) (\*\*.*)$', ln)
    if m: OLD[m.group(1)] = m.group(1) + ' ' + m.group(2)
MAP = json.load(open(ROOT + MAPDIR + 'map.json'))['entries']

# ------------------------------------------------------------------ marking the added words
TOK = re.compile(r'([^`\s]*`[^`]*`[^`\s]*|\S+)(\s*)')
ROWS = re.compile(r'\b[Rr]ows? (\d+(?:(?:,? and |, | to )\d+)*)')
def rows_to_r(s):
    return ROWS.sub(lambda m: re.sub(r'(\d+)', r'R-\1', m.group(1)), s)
def toks(s):
    return [(m.group(1), m.group(2)) for m in TOK.finditer(s)]
def key(t):
    k = t.replace('**', '').strip('.,;:()"\'').lower()
    k = re.sub(r"'s$", '', k)
    m = re.fullmatch(r"r-(\d+)", k)
    return m.group(1) if m else k
SKIP = ('row', 'rows')
def sentences(seg):
    """Sentences of seg, split after '.', ';' or ':' and a space, never inside a code span."""
    out, cur, inside, i = [], [], False, 0
    while i < len(seg):
        c = seg[i]; cur.append(c)
        if c == '`': inside = not inside
        if not inside and c in '.;:' and i + 2 < len(seg) and seg[i + 1] == ' ' and (c == ';' or seg[i + 2].isupper() or seg[i + 2] in '`"\'('):
            out.append(''.join(cur)); cur = []; i += 2; continue
        i += 1
    if cur: out.append(''.join(cur))
    return out
def split_line(text):
    m = re.match(r'(F-\S+) \*\*(.*?)\*\*(.*)$', text, re.S)
    return m.group(1), m.group(2), m.group(3).strip()
SENT = re.compile(r'(?<=[.;:])\s+(?=[A-Z`"\'(])')
def added_flags(seg, base_keys):
    """Flags, token by token, for the words of seg that the base text does not have; one sentence at a time,
    so that a sentence moved within the entry is not marked."""
    out = []
    for sent in sentences(seg):
        tk = toks(sent)
        idx = [j for j, (t, _) in enumerate(tk) if key(t) not in SKIP]
        sm = difflib.SequenceMatcher(None, base_keys, [key(tk[j][0]) for j in idx], autojunk=False)
        flags = [key(t) not in SKIP for t, _ in tk]
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal':
                for j in range(j1, j2): flags[idx[j]] = False
        out.append((tk, flags))
    return out

def esc(s): return html.escape(s, quote=False)
def tok_html(t):
    s = esc(t)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    return s
def seg_html(parts):
    h = []
    for i, (tk, flags) in enumerate(parts):
        k = 0
        while k < len(tk):
            if flags[k]:
                j = k
                while j < len(tk) and flags[j]: j += 1
                inner = ''.join(tok_html(t) + (ws if n < j - 1 else '') for n, (t, ws) in enumerate(tk[k:j], start=k))
                h.append('<ins>' + inner + '</ins>' + tk[j - 1][1])
                k = j
            else:
                h.append(tok_html(tk[k][0]) + tk[k][1]); k += 1
        if i < len(parts) - 1: h.append(' ')
    return ''.join(h)
def seg_md(parts):
    h = []
    for i, (tk, flags) in enumerate(parts):
        k = 0
        while k < len(tk):
            if flags[k]:
                j = k
                while j < len(tk) and flags[j]: j += 1
                inner = ''.join(t + (ws if n < j - 1 else '') for n, (t, ws) in enumerate(tk[k:j], start=k))
                h.append('<ins>' + inner + '</ins>' + tk[j - 1][1])
                k = j
            else:
                h.append(tk[k][0] + tk[k][1]); k += 1
        if i < len(parts) - 1: h.append(' ')
    return ''.join(h)
def marked(text, sources):
    base = ' '.join(OLD[s] for s in sources)
    bk = [key(t) for t, _ in toks(base) if key(t) not in SKIP]
    num, opening, body = split_line(text)
    po = added_flags(opening, bk); pb = added_flags(body, bk) if body else []
    nadd = sum(sum(f) for _, f in po + pb); ntok = sum(len(f) for _, f in po + pb)
    return num, po, pb, nadd, ntok

# ------------------------------------------------------------------ numbers
L = lambda s: len(s) + 2          # an entry's line as record.py counts it, "- " included
n = lambda x: '{:,}'.format(x)
BYID = {e['id']: e for e in ENTRIES}
NEWTEXTS = [(e['id'], lab, src, t) for e in ENTRIES for (lab, src, t) in e['new']]
old_total = sum(L(OLD[e['id']]) for e in ENTRIES)
new_total = sum(L(t) for _, _, _, t in NEWTEXTS)
old_open = sum(len(split_line(OLD[e['id']])[1]) for e in ENTRIES)
new_open = sum(len(split_line(t)[1]) for _, _, _, t in NEWTEXTS)
kinds = {'failure': 0, 'gap': 0, 'decided': 0}
for r in RULES:
    for it in r['items']: kinds[it['kind']] += 1
OPN = {o['id']: o for o in OPEN}
assert len(OPEN) == len(NEWTEXTS), (len(OPEN), len(NEWTEXTS))
def cnt(field, val): return sum(1 for o in OPEN if o[field] == val)
def tri(field): return (cnt(field, 'yes'), cnt(field, 'partly'), cnt(field, 'no'))
SA, SC, LA, LD = tri('sA'), tri('sC'), tri('lA'), tri('lD')
marks = sum(1 for o in OPEN if o['mark'])
marks_where_no = sum(1 for o in OPEN if o['mark'] and o['sA'] == 'no')
ambig = sum(1 for o in OPEN if o['alt'])
retired = [e['id'] for e in ENTRIES if not e['new']]
splits = [e['id'] for e in ENTRIES if e['new'] and any(re.search(r'\bto (F-\d+|a new entry)', m) for m in e['moves'])]
kept = [e['id'] for e in ENTRIES if e['new'] and e['id'] not in splits]
P_PTR = sum(1 for _, _, _, t in NEWTEXTS if re.search(r'\bP-\d+', split_line(t)[2]))
def opening_of(id_):
    for e in ENTRIES:
        for lab, src, t in e['new']:
            num = split_line(t)[0]
            if num == id_: return split_line(t)[1]
def lenC(o): return len(opening_of(o['id'])) + len(o['limit'])
def lenD(o): return len(opening_of(o['id'])) + len(' (' + o['words'] + ')')
def lenB(o): return len(opening_of(o['id'])) + 2
len_A = sum(len(opening_of(o['id'])) for o in OPEN)
len_B = sum(lenB(o) for o in OPEN); len_C = sum(lenC(o) for o in OPEN); len_D = sum(lenD(o) for o in OPEN)

# ------------------------------------------------------------------ the page
SUBJ = {e['id']: e['subject'] for e in ENTRIES}
EXTRA = '''
.item { border-top: 1px dashed var(--rule); padding-top: 12px; margin-top: 14px; min-width: 0; }
.item h3, .item h4 { font-size: 1.05rem; margin: 0 0 .4rem; text-wrap: balance; }
h3.grp { font-size: 1.15rem; margin: 1.6rem 0 0; padding-top: .2rem; text-wrap: balance; }
.lab { font-size: .82rem; font-weight: 700; color: var(--muted); margin: .7rem 0 .3rem; letter-spacing: .02em; text-transform: uppercase; }
.newtext, details.old > div { background: var(--surface); border: 1px solid var(--rule); border-radius: 6px; padding: .6rem .8rem; margin: 0 0 .7rem; overflow-wrap: anywhere; font-size: .93rem; max-width: none; }
.newtext.none { color: var(--muted); font-style: italic; }
ins { background: var(--note-bg); text-decoration: none; border-bottom: 2px solid var(--note-rule); }
details.old { margin: .4rem 0 .6rem; }
details.old summary { cursor: pointer; color: var(--accent); font-size: .92rem; }
details.old > div { margin-top: .4rem; color: var(--fg); }
.result { font-weight: 700; }
.rulewords { color: var(--muted); font-size: .95rem; }
.kind { font-family: var(--mono); font-size: .76rem; font-weight: 600; letter-spacing: .03em; text-transform: uppercase; color: var(--muted); }
.kind.failure { color: var(--accent); }
.count { font-variant-numeric: tabular-nums; }
.refs ol { padding-left: 1.2rem; margin: 0; }
.refs li { margin-bottom: .3rem; max-width: none; }
.refs code { background: none; padding: 0; }
'''
ITEM_SCRIPT = '''
document.querySelectorAll('.item').forEach(function (it) {
  var h = it.querySelector(':scope > .ih');
  if (!h) return;
  var b = document.createElement('button');
  b.type = 'button';
  b.className = 'sel';
  b.setAttribute('aria-label', 'Select this item to have it read aloud');
  h.appendChild(b);
  b.addEventListener('click', function (e) {
    e.preventDefault();
    var r = document.createRange();
    r.setStart(h, 0);
    r.setEnd(it, it.childNodes.length);
    var sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(r);
  });
});
'''
def md(s):
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    return s
def P(s, cls=''): return '<p%s>%s</p>' % (' class="%s"' % cls if cls else '', md(s))
def UL(xs): return '<ul>%s</ul>' % ''.join('<li>%s</li>' % md(x) for x in xs)
def lab(s): return '<p class="lab">%s</p>' % s
S = []
def sec(sid, title, body, refs):
    r = '<div class="refs"><p class="refs-title">References</p><ol>%s</ol></div>' % ''.join('<li>%s</li>' % md(x) for x in refs)
    S.append('<section id="%s" class="part"><h2><span class="num">%d</span>%s</h2>%s%s</section>' % (sid, len(S) + 1, title, body, r))

# Section 1: the rules
body = [P("The curator took six rules for the re-sort on 2026-12-01. Each item below is one rule: its words, then each place where it failed or did not decide on these entries. A failure is a place where the rule's words give a wrong result. A gap is a place where they give two readings or no answer. Each finding gives the entries, what the rule gave, why that is wrong or open, the reading taken here, and the smallest change of the rule's words that would settle it."),
        P("Counted over the six rules: %d failures, %d gaps, and %d rules applied with no failure or gap." % (kinds['failure'], kinds['gap'], kinds['decided']), 'count')]
refs1 = []
for i, r in enumerate(RULES, 1):
    h = ['<div class="item" id="rule-%d"><h3 class="ih">%s</h3>' % (i, esc(r['name']))]
    h.append(P('The words: "%s"' % r['words'], 'rulewords'))
    h.append('<ol>')
    for it in r['items']:
        kindword = {'failure': 'Failure', 'gap': 'Gap', 'decided': 'Decided'}[it['kind']]
        h.append('<li><p><span class="kind %s">%s</span> <strong>%s</strong></p>' % (it['kind'], kindword, md(it['title'])))
        h.append(P('Entries: ' + ', '.join(it['entries']) + '.'))
        h.append(P('What it gave: ' + it['gave']))
        h.append(P('Why that is wrong or open: ' + it['why']))
        h.append(P('The reading taken: ' + it['took']))
        h.append(P('The change of words: ' + it['change']))
        h.append('</li>')
    h.append('</ol></div>')
    body.append(''.join(h))
    refs1.append('`explorations/coordinator/record-consolidation-plan.md`, "Open questions for the recap", question 2: the rule\'s words; each entry\'s item in section 4.')
refs1[1] = refs1[1] + ' Room in the rows: `ledger.py note N x --check`, which writes nothing. Pointers: `git grep -l -w F-54` and the like, at the base of this test.'
sec('rules', 'Where the rules fail or do not decide', ''.join(body), refs1)

# Section 2: the openings
ex = lambda ids: ids
body = [P("Each entry's opening, its bold first sentence, is to become the index that the coordinator loads in place of FACTS whole. Four candidate rules were applied to the openings of the 38 entries that the rules leave. Each was judged on two questions, those of the experiment's reading of 30 entries. Safety: whether, from the opening alone, a reader can tell when the body changes what to do. Lookup: whether, from the opening alone, a reader can tell when the body is needed for a task. Each answer is yes, in part, or no. One reader judged each once."),
        P("The openings are %s characters together under the first candidate, against %s for the 41 current openings. An open defect or a choice the curator has not decided sits in the body of %d of the 38 entries. A mark on the opening would flag those %d; it would not say which task they touch." % (n(len_A), n(old_open), marks, marks), 'count')]
cands = [
 ('A', 'The claim only', "The opening states the main claim in the subject's own words and nothing more. This is the re-sort's shape rule, with no mark.",
  'Safety: yes %d, in part %d, no %d. Lookup: yes %d, in part %d, no %d. Length: %s characters.' % (SA + LA + (n(len_A),)),
  ['F-286', 'F-67', 'F-291'],
  "Safety fails wherever the body holds a limit, an open defect or a choice, since the rule keeps them out of the opening. The experiment's reader found that the body changes what a reader does in 19 of its 30 entries, read with today's longer openings; with the openings cut to the claim, and any limit, defect or choice a worker could meet counted, it does in 36 of these 38. Lookup fails in part where the body serves a task the opening does not name, such as F-67's message for an unknown size."),
 ('B', 'The claim with a path letter', "Candidate A, with one letter in front for where the claim holds: W walk, C the compiled path, B both paths, L the library, S the specification, H the harness and the gate, T the tools and the repository. This is the curator's suggestion of one letter with a legend.",
  'Safety and lookup: as A. The opening\'s words already name the path or the area in 36 of the 38; in F-157 and F-286 they imply the library by its own types. A second letter fits as well in %d of the 38. Length: %s characters.' % (ambig, n(len_B)),
  ['F-44', 'F-157', 'F-279'],
  "Almost every opening already names its path in words, such as \"Under walk\" or \"The compiled checker\". The letter adds no answer to either question, and it is open to two readings where a claim of the library holds under walk, or where a prelude is the compiled path's library."),
 ('C', 'The claim with its main limit', "Candidate A, with the one limit, exception or open defect in the body that most changes what a reader does. The experiment's reading proposed it; it breaks the shape rule's \"nothing more\" and the rule of no mark.",
  'Safety: yes %d, in part %d, no %d. Lookup: as A. Length: %s characters, %s more than A.' % (SC + (n(len_C), n(len_C - len_A))),
  ['F-67', 'F-111', 'F-141'],
  "Where the body holds one thing that changes what to do, the opening can carry it; where it holds several, as F-141's six open rows do, one limit answers in part only."),
 ('D', 'The claim with search words', "Candidate A, with the names a lookup would search for in parentheses: the classes, operators, tests and messages that the body is about. This is the curator's point that the search words are fine.",
  'Safety: as A. Lookup: yes %d, in part %d, no %d. Length: %s characters, %s more than A.' % (LD + (n(len_D), n(len_D - len_A))),
  ['F-67', 'F-383', 'F-90'],
  "The words name the tasks that need the body, so lookup holds in every entry. They do not say when the body changes what to do. The same writer wrote the words knowing each body, so the count is an upper bound."),
]
refs2 = []
for letter, title, rule, counts, exs, note in cands:
    h = ['<div class="item" id="cand-%s"><h3 class="ih">Candidate %s: %s</h3>' % (letter, letter, esc(title))]
    h.append(P('The rule: ' + rule))
    h.append(P(counts, 'count'))
    h.append(P(note))
    h.append(lab('Example openings'))
    lis = []
    for k in exs:
        o = OPN[k]; op = opening_of(k)
        if letter == 'A': s = op
        elif letter == 'B': s = o['letter'] + ' ' + op + ('  (also fits: %s)' % o['alt'] if o['alt'] else '')
        elif letter == 'C': s = op.rstrip('.') + o['limit'] + '.'
        else: s = op.rstrip('.') + ' (' + o['words'] + ').'
        verdict = {'A': 'safety %s, lookup %s' % (o['sA'], o['lA']), 'B': 'safety %s, lookup %s' % (o['sA'], o['lB']),
                   'C': 'safety %s' % o['sC'], 'D': 'lookup %s' % o['lD']}[letter]
        verdict = verdict.replace('partly', 'in part')
        lis.append('<li>%s: %s <span class="kind">%s</span></li>' % (k, md(s), esc(verdict)))
    h.append('<ul>%s</ul></div>' % ''.join(lis))
    body.append(''.join(h))
    refs2.append('Judgements of each entry: the report, section 3, and `evidence/openings.py`. The two questions: `experiment-2026-11-30-unskilled-fable/evidence/9-what-facts-entries-are-made-of.md`, points 4 and 5.')
h = ['<div class="item" id="cand-sum"><h3 class="ih">What the counts show</h3>']
h.append(UL([
  "No candidate answers the safety question from the opening alone in most entries. With the claim only, the opening answers it in %d of 38; with the main limit, in %d, and in part in %d more." % (SA[0], SC[0], SC[1]),
  "So safety rests on the goal's other half: the coordinator fetches an entry whole before it acts on it.",
  "The search words answer lookup in all 38, against %d with the claim only. That count is an upper bound, since the words were written by a writer who knew each body." % LA[0],
  "The path letter changes no count here.",
  "The pilot's test of decisions measures safety with a reader who fetches on demand; these counts do not replace it.",
]))
h.append('</div>')
body.append(''.join(h))
refs2.append('The goal: `explorations/coordinator/record-consolidation-plan.md`, "The goal", first bullet.')
sec('openings', 'Rules for the openings, tried', ''.join(body), refs2)

# Section 3: the entries
GROUPS = [('seven', "The seven entries that the map keeps whole across subjects"),
          ('sample', "The other 23 entries of the experiment's sample"),
          ('pilot', "The entries that the map's pilot cases bring")]
body = [P("Each item is one entry. Its result comes first, in one line. Then its new text, whole, in the record's form, with the words that its current text does not have marked. A ledger row's citation in its new form, R-307, counts as its old form, row 307, so it is not marked. Then its current text, collapsed. Then where each claim that leaves goes, what changed and why, and which rule failed or did not decide on it."),
        P("Of the 41 entries, %d send one or more claims to another entry, F-19 to a new one; %d are retired, since every claim left; %d are rewritten in place. The 41 lines come to %s characters today and %s after the rules, in %d entries, not counting the sentences that owner entries outside the 41, such as F-350 and F-75, take." % (len(splits), len(retired), len(kept), n(old_total), n(new_total), len(NEWTEXTS)), 'count')]
refs3 = []
idx = 0
for g, gtitle in GROUPS:
    body.append('<h3 class="grp">%s</h3>' % esc(gtitle))
    for e in [x for x in ENTRIES if x['source'] == g]:
        idx += 1
        k = e['id']
        h = ['<div class="item entry" id="%s"><h4 class="ih">%s, %s</h4>' % (k, k, md(e['subject']))]
        h.append(P(e['result'], 'result'))
        if e['new']:
            for lab_, src, t in e['new']:
                num, po, pb, nadd, ntok = marked(t, src)
                title = 'The new text' if lab_ == k else ('A new entry, numbered when it is added' if lab_ == 'new entry' else 'The new text of ' + lab_)
                h.append(lab('%s: %s characters' % (title, n(L(t)))))
                h.append('<div class="newtext">%s <strong>%s</strong> %s</div>' % (esc(num), seg_html(po), seg_html(pb)))
        else:
            h.append(lab('The new text'))
            h.append('<div class="newtext none">No entry is left: each claim goes where the list below says.</div>')
        for s in (e['new'][0][1] if e['new'] else [k]):
            h.append('<details class="old"><summary>Current text of %s, %s characters</summary><div>%s</div></details>' % (s, n(L(OLD[s])), md(OLD[s])))
        if e['moves']:
            h.append(lab('Where each claim that leaves goes') + UL(e['moves']))
        h.append(lab('What changed and why') + UL(e['why']))
        h.append(lab('Which rule failed or did not decide') + UL(e['rules']))
        h.append('</div>')
        body.append(''.join(h))
        mp = MAP[k]
        refs3.append('The map: "%s" (`%sMAP.md`, section 5; claims in `%s`).' % (mp['line'].lstrip('- '), MAPDIR, mp['claims_file']))
sec('entries', 'The 41 entries', ''.join(body), refs3)

gloss = [
 ('entry', "Numbered line of FACTS, such as F-19: a bold opening, then its body."),
 ('opening', "Bold first sentence of an entry, which is to become the coordinator's index of FACTS."),
 ('claim', "One thing that an entry says, which can be true or false on its own."),
 ('subject', "What a claim is about, such as walk's tasks or the checker's sizes."),
 ('owner', "Entry that states a subject best, to which the re-sort moves that subject's claims."),
 ('ledger row', "Numbered line of the gap ledger, one defect each, cited as R-307."),
 ('sorting map', "Plan of 2026-11-24 that gives each entry's subject, owner and disposition; its claims files list each entry's claims."),
 ('the checks', "Reading of 2026-11-24 that found claims false today, beyond their support, or citing a thing gone."),
 ('coordinator', "Session that keeps the record and briefs the workers."),
]
glossary = '<div class="intro"><p>Words used here:</p><dl class="gloss">%s</dl></div>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(a), md(b)) for a, b in gloss)

head = ('<title>Re-sort rules tested</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
        '<meta name="description" content="The re-sort rules for FACTS, applied to 41 real entries: where each rule fails or does not decide, four rules for the openings with their counts, and each entry as the rules make it.">\n'
        + house.LINKS + '<style>' + house.STYLE + EXTRA + '</style>')
page = ('<div class="page"><header class="masthead">'
        '<p class="eyebrow">Fortress revival &middot; 2026-12-02 &middot; the FACTS re-sort, before it runs</p>'
        '<h1>Re-sort rules tested</h1>'
        '<p class="standfirst">This page shows the six rules that the curator took for the re-sort of FACTS, applied as they are written to 41 real entries. Section 1 lists, rule by rule, where the rules fail or do not decide, with the smallest change of words for each. Section 2 tries four rules for the openings and counts where each fails. Section 3 shows each entry as the rules make it.</p>'
        '<p class="standfirst">To read an item, press its Select button and let Speak read it. An entry\'s item gives the new text first, with added words marked, then the current text collapsed, then why. The references at the foot of each section stay outside the selection.</p>'
        '</header>' + glossary + ''.join(S) +
        '<footer class="colophon"><p>Built by an Opus worker on 2026-12-02 from FACTS at <code>%s</code> and the sorting map of 2026-11-24. Nothing on this page is applied to the record: FACTS, POSITIONS and the gap ledger are unchanged. The report: <code>%sREPORT.md</code>.</p></footer></div>' % (BASE, REPORT_DIR) +
        '<script>' + house.SECTION_SCRIPT + ITEM_SCRIPT + '</script>')
out = head + page
open(os.path.join(HERE, 'page.html'), 'w', encoding='utf-8').write(out)

# ------------------------------------------------------------------ the report
R = []
w = R.append
w('<!-- The test of the FACTS re-sort\'s rules, as the curator took them on 2026-12-01, on 41 real entries: where each rule fails or does not decide, with the smallest change of its words, four candidate rules for the one-line openings with their counts, and each entry as the rules make it; by an Opus worker on 2026-12-02, which wrote nothing to FACTS, POSITIONS or the gap ledger. -->\n')
w('# The re-sort\'s rules, tested on 41 entries\n')
w('The rules are the six bullets of `explorations/coordinator/record-consolidation-plan.md`, "Open questions for the recap", question 2, with his answer on bare verdicts. They were applied as written, without improving them, to 41 entries: the experiment\'s 30 (`experiment-2026-11-30-unskilled-fable/evidence/9-what-facts-entries-are-made-of.md`), seven of which the sorting map keeps whole across subjects, and the 11 more that the map\'s pilot cases bring (`postmortem-2026-11-24-record-regrowth/evidence/sorting-map/MAP.md`, section 7). Each entry was read at `%s`, the last commit that changed FACTS, with its claims from the map\'s claims files and its disposition from `map.json`. Where a rule gave a wrong result, two readings or no answer, it is written down below and the reading closest to the goal was taken.\n' % BASE)
w('The page for the curator, https://claude.ai/artifact/E9KvMCqSCPW2no9ZdJ12cK, is built from `evidence/` by `evidence/build.py`, which also writes this report. Added words in the new texts are marked `<ins>`, compared sentence by sentence with the current text; a row citation\'s new form, R-307, counts as its old form, "row 307", so it is not marked.\n')
w('## 1. The counts\n')
w('- Entries tested: 41. After the rules: %d entries. %d send one or more claims to another entry (%s), F-19 to a new one; %d are retired, since every claim left (%s); %d are rewritten in place.' % (len(NEWTEXTS), len(splits), ', '.join(splits), len(retired), ', '.join(retired), len(kept)))
w('- Their lines: %s characters today, %s after the rules, not counting the sentences that owner entries outside the 41 take; their openings %s and %s.' % (n(old_total), n(new_total), n(old_open), n(new_open)))
w('- Rule findings: %d failures, %d gaps, %d rules applied with no failure or gap (section 2).' % (kinds['failure'], kinds['gap'], kinds['decided']))
w('- Candidate rules for openings tried: 4 (section 3).\n')
w('## 2. The rules\' failures and gaps, rule by rule\n')
for i, r in enumerate(RULES, 1):
    w('### 2.%d %s\n' % (i, r['name']))
    w('The words: "%s"\n' % r['words'])
    for j, it in enumerate(r['items'], 1):
        w('%d. **%s: %s%s** Entries: %s.' % (j, it['kind'].capitalize(), it['title'], '' if it['title'][-1] in '?.' else '.', ', '.join(it['entries'])))
        w('   - What it gave: ' + it['gave'])
        w('   - Why that is wrong or open: ' + it['why'])
        w('   - The reading taken: ' + it['took'])
        w('   - The change of words: ' + it['change'])
    w('')
w('## 3. The openings\n')
w('Four candidates were applied to the openings of the %d entries that the rules leave. Safety: whether, from the opening alone, a reader can tell when the body changes what to do. Lookup: whether, from the opening alone, a reader can tell when the body is needed for a task. One reader judged each once; the search words of D were written by the same writer, who knew each body, so D\'s lookup count is an upper bound. B and D add nothing a reader could act on for safety, so they score as A there; C scores as A for lookup.\n' % len(OPEN))
for letter, title, rule, counts, exs, note in cands:
    w('- **%s, %s.** %s %s %s' % (letter, title.lower(), rule, counts, note))
w('- An open defect or a choice the curator has not decided sits in the body of %d of the 38; a mark would flag those, and not say which task they touch.\n' % marks)
w('What the counts carry: no candidate answers safety from the opening alone in most entries (A %d of 38, C %d and %d in part), so safety rests on fetching the entry whole before acting, as the goal says; the search words answer lookup (D %d against A %d); the path letter changes no count: the words already name the path or area in 36 of 38 and imply it in 2, and a second letter fits as well in %d. No recommendation beyond these counts is made.\n' % (SA[0], SC[0], SC[1], LD[0], LA[0], ambig))
w('Each entry, as letter, safety A then C, lookup A then D, and what in the body changes what to do:\n')
for o in OPEN:
    w('- %s: %s%s; safety %s, %s; lookup %s, %s; %s' % (o['id'], o['letter'], (' (or %s)' % o['alt']) if o['alt'] else '', o['sA'], o['sC'], o['lA'], o['lD'], o['changes'] or 'nothing'))
w('')
w('## 4. Each entry\'s result\n')
for g, gtitle in GROUPS:
    w('### %s\n' % gtitle)
    for e in [x for x in ENTRIES if x['source'] == g]:
        k = e['id']
        w('#### %s, %s\n' % (k, e['subject']))
        w('Result: %s The map (2026-11-24): "%s"\n' % (e['result'], MAP[k]['line'].lstrip('- ')))
        for lab_, src, t in e['new']:
            num, po, pb, nadd, ntok = marked(t, src)
            w('- %s **%s** %s\n' % (num, seg_md(po), seg_md(pb)))
        if not e['new']:
            w('No entry is left.\n')
        if e['moves']:
            w('Where each claim that leaves goes:\n')
            for x in e['moves']: w('- ' + x)
            w('')
        w('What changed and why:\n')
        for x in e['why']: w('- ' + x)
        w('')
        w('Which rule failed or did not decide:\n')
        for x in e['rules']: w('- ' + x)
        w('')
w('## 5. Decisions\n')
for i, (d, why) in enumerate(DECISIONS, 1):
    w('%d. %s Why: %s' % (i, d, why))
w('')
w('## 6. Questions for the curator\n')
w('Each is a decision not taken, in the form of `fortress-repo`\'s `references/exploring.md`, step 11.\n')
for i, q in enumerate(QUESTIONS, 1):
    w('%d. **%s**' % (i, q['q']))
    w('   - Sources: ' + q['sources'])
    w('   - Solutions: ' + q['options'])
    w('   - Keeps the current behaviour: ' + q['keeps'])
w('')
w('## 7. The other points of a report\n')
w('- Defects: none measured in the tree. The findings are about the rules and the record.')
w('- Sentences of the specification made false: none.')
w('- For FACTS: none. Entries that the checks of 2026-11-24 found wrong and that this test did not re-check are flagged in their items: F-44, F-63, F-78, F-102, F-111, F-252, F-286, F-299, F-351.')
w('- Commands worked out: `python3 explorations/coordinator/tools/ledger.py note N x --check` gives a row\'s room for notes without writing; `git grep -l -w F-N` counts the files that name an entry; `python3 explorations/coordinator/tools/ledger.py heads` gives each row\'s status for a script.')
w('- Points to report: the brief names none.\n')
open(os.path.join(HERE, '..', 'REPORT.md'), 'w', encoding='utf-8').write('\n'.join(R) + '\n')

print('page', len(out), 'bytes; items', len(re.findall(r'class="item', out)))
print('entries after', len(NEWTEXTS), 'split', splits, 'retired', retired)
print('chars old', old_total, 'new', new_total, 'openings old', old_open, 'new', new_open)
print('kinds', kinds, 'P-pointers in bodies', P_PTR)
print('SA', SA, 'SC', SC, 'LA', LA, 'LD', LD, 'marks', marks, 'marks&SAno', marks_where_no, 'ambig', ambig)
print('lengths A B C D', len_A, len_B, len_C, len_D)
for k, lab_, src, t in NEWTEXTS:
    num, po, pb, nadd, ntok = marked(t, src)
    print(num, 'added', nadd, 'of', ntok, 'tokens')
