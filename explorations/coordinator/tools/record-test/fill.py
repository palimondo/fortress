import re, subprocess, sys
# fill.py <copy dir> <questions.md> <out> [--openings [--mark | --limits FILE]]: replace each {FACTS n} / {POSITIONS n}
# line by that copy's entry F-n / P-n.
# --openings: by the entry's opening only, its bold title, and how to fetch the whole entry; for the test of a reader
#   given only the openings, who fetches a body on demand (record-consolidation-plan.md, the rules of the re-sort).
# --mark: the opening followed by a mark, where the entry's body names an open ledger row (one whose status is not
#   FIXED, DUPLICATE or RETIRED, by `ledger.py heads` in the copy) or a choice ("choice" in the body).
# --limits FILE: the opening from FILE, whose lines are `- F-n **Title.** its main limit.`, for the entries it holds.
args = sys.argv[1:]
openings, mark = '--openings' in args, '--mark' in args
limits = {}
if '--limits' in args:
    lf = args[args.index('--limits') + 1]
    for ln in open(lf):
        m = re.match(r'- ([FP]-\d+) ', ln.strip())
        if m:
            limits[m.group(1)] = ln.strip()
    args = [a for a in args if a != lf]
root, qpath, out = [a for a in args if not a.startswith('--')][:3]
files = {f: open(f'{root}/explorations/coordinator/{f}.md').read().split('\n') for f in ('FACTS', 'POSITIONS')}
OPEN = None
if mark:
    heads = subprocess.run(['python3', f'{root}/explorations/coordinator/tools/ledger.py', 'heads', '--root', root],
                           capture_output=True, text=True, check=True).stdout
    OPEN = {int(c[0]) for c in (ln.split('\t') for ln in heads.split('\n') if ln) if c[1] not in ('FIXED', 'DUPLICATE', 'RETIRED')}
def opening(line):
    m = re.match(r'(- [FP]-\d+ \*\*.*?\*\*)', line)
    assert m, line[:80]
    return m.group(1), line[m.end():]
def sub(m):
    key = '%s-%s' % (m.group(1)[0], m.group(2))
    lead = '- %s ' % key
    lines = [ln for ln in files[m.group(1)] if ln.startswith(lead)]
    assert len(lines) == 1, (m.group(0), len(lines))
    if not openings:
        return lines[0]
    head, body = opening(lines[0])
    if key in limits:
        head = limits[key]
    elif mark and (any(int(r) in OPEN for r in re.findall(r'(?<![\w-])R-(\d+)(?!\d)', body)) or re.search(r'\bchoice\b', body)):
        head += ' [marked: its body holds an open defect or a choice]'
    return head + " (the whole entry: `explorations/coordinator/tools/facts-extract.sh '%s'`)" % key
src = open(qpath).read()
whole = '(each `{FACTS n}` or `{POSITIONS n}` line stands for one entry\'s text, quoted whole)'
src = src.replace(whole, '(each quoted entry is one entry\'s opening, its bold title; fetch the whole entry before you act on it)' if openings
                  else '(each quoted entry is one entry\'s text, whole)')
text = re.sub(r'\{(FACTS|POSITIONS) (\d+)\}', sub, src)
assert '{FACTS' not in text and '{POSITIONS' not in text
open(out, 'w').write(text)
print(out, len(text))
