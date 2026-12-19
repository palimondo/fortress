#!/usr/bin/env python3
# tally.py <tree> <log folder>...: the audit's lines, one call site counted once, under the most telling kind
# that any of its lines has, by group of source files.
import sys, glob, collections, re
tree = sys.argv[1].rstrip('/') + '/'
rank = ['MOVED', 'REFUSED', 'ACCEPTED', 'TYPE', 'ERRORDIFF', 'CONTESTED', 'ERRORBOTH', 'CALL']
def group(path):
    p = path.replace(tree, '')
    if re.match(r'(Library|ProjectFortress/LibraryBuiltin)/', p): return 'library'
    if p.startswith('ProjectFortress/one_library_tests/'): return 'one_library_tests'
    if p.startswith('ProjectFortress/tests/'): return 'tests'
    if p.startswith('ProjectFortress/compiler_tests/') or p.startswith('ProjectFortress/parser_tests/'): return 'compiler_tests'
    if p.startswith('ProjectFortress/other_compiler_tests/'): return 'other_compiler_tests'
    if p.startswith('ProjectFortress/library_tests/'): return 'library_tests'
    if p.startswith('ProjectFortress/test_library/'): return 'test_library'
    m = re.match(r'tmp/mgaudit/run/run-(\w+)-\w+/', p)
    if m: return 'microGPT ' + m.group(1)
    return 'other ' + p.split(':')[0]
best = {}
lines = collections.defaultdict(list)
for d in sys.argv[2:]:
    for f in glob.glob(d + '/*.tsv'):
        for line in open(f):
            fs = line.rstrip('\n').split('\t')
            kind, span = fs[0], fs[1]
            key = span.replace(tree, '')
            if key.startswith('tmp/mgaudit/'):   # one program's folder: name the site by its file under the program
                key = re.sub(r'run-(\w+)-\w+/', r'run-\1/', key)
            lines[key].append(line)
            if key not in best or rank.index(kind) < rank.index(best[key][0]):
                best[key] = (kind, group(span))
table = collections.defaultdict(collections.Counter)
for key, (kind, g) in best.items():
    table[g][kind] += 1
for g in sorted(table):
    c = table[g]
    print('%-34s sites %5d  ' % (g, sum(c.values())) + '  '.join('%s %d' % (k, c[k]) for k in rank if c[k]))
tot = collections.Counter()
for g in table: tot.update(table[g])
print('%-34s sites %5d  ' % ('all', sum(tot.values())) + '  '.join('%s %d' % (k, tot[k]) for k in rank if tot[k]))
