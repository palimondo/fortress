"""old-sentences.py: numbers the sentences of the roles' old texts, as they stood word for word at b85d964e26, and checks
that where-each-went.tsv names each of them. With an id or a range, S45-S52, prints those sentences and where they went.
With --rules, prints the rules and decisions of the curator among them, each with its old sentences; --rules goes prints
only those that go or are changed."""
import collections, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [('E', 'every-role'), ('W', 'rung-worker'), ('RR', 'repair-round'), ('S', 'skeptic'), ('J', 'judge'), ('G', 'gather'), ('V', 'reviewer'), ('T', 'gate'), ('R', 'repair'), ('L', 'landing')]
old = collections.OrderedDict()
for k, f in FILES:
    text = subprocess.run(['git', '-C', HERE, 'show', 'b85d964e26:explorations/coordinator/batch-roles/%s.md' % f], check=True, capture_output=True, text=True).stdout
    n, seen = 0, set()
    for l in text.split('\n'):
        l = l.strip()
        if not l or l.startswith('<!--') or re.fullmatch(r'(-{3}|\{\{\w+\}\})', l):
            continue
        for q in re.split(r'(?<=[a-z0-9\)"\'`\}][.:;?])\s+(?=[A-Z"\'\(])', l):
            q = q.strip()
            if len(q) >= 12 and q not in seen:
                seen.add(q)
                n += 1
                old[k + str(n)] = q
def ids(spec):
    for part in spec.split():
        m = re.fullmatch(r'([A-Z]+)(\d+)(?:-[A-Z]*(\d+))?', part)
        yield from (m.group(1) + str(i) for i in range(int(m.group(2)), int(m.group(3) or m.group(2)) + 1))
went, twice, rules = {}, [], []
for l in open(os.path.join(HERE, 'where-each-went.tsv'), encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        if l.startswith('rule\t'):
            rules.append(l.rstrip('\n').split('\t')[1:])
            continue
        spec, place = l.rstrip('\n').split('\t', 1)
        for i in ids(spec):
            if i in went: twice.append(i)
            went[i] = place
if '--rules' in sys.argv:
    for spec, fate, text in rules:
        if 'goes' in sys.argv and fate == 'stays': continue
        print('%s: %s' % (fate.upper(), text))
        for i in ids(spec): print('    %s  %s' % (i, old.get(i, 'NO SUCH SENTENCE')))
        print()
    sys.exit(any(i not in old for spec, _, _ in rules for i in ids(spec)))
if len(sys.argv) > 1:
    for i in ids(' '.join(sys.argv[1:])): print('%s\t%s\n\t-> %s' % (i, old.get(i), went.get(i)))
    sys.exit()
missing = [i for i in old if i not in went]; stray = [i for i in went if i not in old]
print('%d old sentences, %d with a place; without one: %s; named twice: %s; no such sentence: %s' % (len(old), len(old) - len(missing), ' '.join(missing) or 'none', ' '.join(twice) or 'none', ' '.join(stray) or 'none'))
sys.exit(1 if missing or stray or twice else 0)
