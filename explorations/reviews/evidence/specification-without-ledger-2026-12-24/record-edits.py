#!/usr/bin/env python3
"""The edits of the ledger and of FACTS that the cleaning of the specification owes: usage, from the root of a tree:
record-edits.py [--check]. Each edit is an entry or row, the words as they stand, and the new words. --check only says
whether the words still stand once. Without it, ledger.py rewrite and record.py set write each one; they commit nothing."""
import re
import subprocess
import sys

SOURCE = 'reviews/specification-without-ledger-2026-12-24.md#The edits of the ledger and of FACTS'
EDITS = [
    ('R-387', '`basic/conversions-coercions.tex`, "Principles of Coercion"',
     '`basic/conversions-coercions.tex`, "Principles of Coercion"; `basic/trait-parameters.tex`, "Nat and Int Parameters"'),
    ('R-405', '`basic/components/type-inference.tex`, box `revival-paramtype`;',
     '`basic/components/type-inference.tex`, "Type Inference for Components";'),
    ('R-539', " Appendix I's 'Overloading with static parameters' names it.", ''),
    ('R-546', " Appendix I's 'The Meet Rule for traits with comprises clauses' names this row.", ''),
    ('R-551', ' A fix revises Appendix I\'s "The traits that extend a closed trait".', ''),
    ('R-616', " The box in `Specification/basic/inference.tex` and Appendix I's entry \"The inference of a call's static arguments\" "
     'name the case.', ''),
    ('R-663', 'the `revival-inference` callout of `basic/inference.tex` says the open parameter admits every value where walk checks '
     'a value against that type, and nothing of a tuple or generic type that holds it.',
     'walk leaves such a parameter open, so that it admits every value that walk checks against that type '
     '(`explorations/reviews/p1-judgement.md`), and no source speaks of a tuple or generic type that holds it.'),
    ('R-706', "; the section's `\\revision{revival-dispatch}` callout states walk's departure but names no row.",
     ', where the section asks for that bound.'),
    ('R-893', ' (`Specification/appendices/changes.tex:4308-4309`)', ''),
    ('F-171', " Appendix I names R-487 and R-546, and still names a third departure, R-547's, though R-547 is fixed; that stale "
     'sentence is R-1241.', ''),
    ('F-173', 'at `ZZ`, not `ZZ64`; no callout names this (R-442;', 'at `ZZ`, not `ZZ64` (R-442;'),
    ('F-173', "The chapter's `revival-inference` callouts that open \"The interpreter has no static types\" and \"The compiled type "
     "checker instantiates a type parameter\" also give walk's departures, such as the return type `BottomType` that walk gives a "
     'function expression that declares none (R-587).',
     'Walk infers from the run-time types of the arguments (F-141), and departs on a declaration whose arguments have several '
     'minimal common supertypes (R-589), on a type parameter with two bounds that it cannot meet (R-591, R-616), on one that only '
     "another parameter's bound names (R-592), on a call written as an argument (R-705), and by the return type `BottomType` that "
     'it gives a function expression that declares none (R-587).'),
    ('F-174', 'Appendix I\'s entry "Overloading with static parameters" names the sets that each path fails:',
     'The sets that each path fails:'),
    ('F-174', '(`Specification/advanced/overloading.tex:647-655`)',
     '(`Specification/advanced/overloading.tex`, its last `revival-overloading` box)'),
    ('F-273', "The dispatch paragraph's callout says that walk takes the argument's run-time type there,",
     "Walk takes the argument's run-time type there,"),
    ('F-294', "in two ways, which the Appendix I entry's Effect names.", 'in two ways.'),
    ('F-345', ', whose Effects name each departure of the two implementations with its row.',
     '. The departures are rows: R-387, R-956, R-1016, R-1131, R-1132, R-1406 and R-1408, and on the prelude R-528, R-908 and '
     'R-1059.'),
]
FILES = {'R': 'explorations/fortress-gap-ledger.md', 'F': 'explorations/coordinator/FACTS.md'}


def line_of(key):
    start = re.compile(r'\| *%s *\|' % key[2:] if key[0] == 'R' else r'- %s ' % key)
    found = [l for l in open(FILES[key[0]], encoding='utf-8').read().split('\n') if start.match(l)]
    if len(found) != 1:
        sys.exit('%s: %d lines' % (key, len(found)))
    return found[0]


bad = 0
fresh = {}
for key, was, now in EDITS:
    line = fresh.get(key) or line_of(key)
    if line.count(was) != 1:
        print('%s: the words stand %d times: %s' % (key, line.count(was), was[:70]))
        bad += 1
        continue
    fresh[key] = line.replace(was, now)
print('%d edits of %d entries and rows, %d that no longer fit' % (len(EDITS), len(fresh), bad))
if bad or '--check' in sys.argv:
    sys.exit(bool(bad))
for key, line in fresh.items():
    path = 'tmp/edit-%s.md' % key
    open(path, 'w', encoding='utf-8').write(line + '\n')
    tool = ['ledger.py', 'rewrite', key[2:], path] if key[0] == 'R' else ['record.py', 'set', key, path, '--from', SOURCE]
    subprocess.run(['python3', 'explorations/coordinator/tools/' + tool[0]] + tool[1:], check=True)
