#!/usr/bin/env python3
"""differences.py [-v] PLAN-FILE...: the differences between the classes and their plans, each under its row of known.tsv, or as new.

A plan file has one line for each type compared, SAME or DIFFER, the type's place, its class, the number of its slots, of
those that the class of its first supertrait answers, of its differences, and the counts of what differs without effect:
AGAIN, a method written although the class of the first supertrait answers the same; WORDS, one that runs the same code for
each call in other words.  Under it stands each difference:

  MISSING             the plan has a method, the class has none, nor has the class that it extends
  OTHER               the class's method runs another code than the plan's for some call
  ORDER               the arms of a dispatch method stand in an order that runs a less specific declaration
  CLASH               two declarations ask for one name and descriptor, and each would have another answer
  HIDDEN              a method of a trait that its api does not declare, beside one of its name that the api has; the
                      specification allows none
  NOPLAN              the plan stopped with an exception
  UNPLANNED           the class has a method that no declaration asks for; -DISPATCH, a dispatch method that joins several
                      declarations at a wider descriptor; -FINDER, a trait's static one with an arm without a body; -OWN,
                      the finder of a generic method's own body: no code calls these three

It prints 12 of a row, cut; with -v each, whole and with the class file's names, as evidence/Callers.java reads them.
It ends with 1 where a difference is new."""
import re, sys
from pathlib import Path

KNOWN = [(row, re.compile(pattern)) for row, pattern in
         (l.split('\t') for l in Path(__file__).with_name('known.tsv').read_text('utf-8').splitlines() if l and l[0] != '#')]
SHORT = [('fortress/FortressLibrary$', 'FL.'), ('fortress\\|FortressLibrary\\%', 'FL.'), ('fortress/CompilerBuiltin$', 'CB.'),
         ('fortress\\|CompilerBuiltin\\%', 'CB.'), ('fortress/FortressBuiltin$', 'FB.'), ('fortress\\|FortressBuiltin\\%', 'FB.'),
         ('fortress/AnyType$', 'AT.'), ('fortress\\|AnyType\\%', 'AT.'), ('com/sun/fortress/compiler/runtimeValues/', ''),
         ('com\\|sun\\|fortress\\|compiler\\|runtimeValues\\|', ''), ('(JLjava/lang/String;)Ljava/lang/Object;', '(FINDER)')]

VERBOSE = '-v' in sys.argv
if VERBOSE: SHORT = [(a, b) for a, b in SHORT if 'runtimeValues/' in a]
def short(s):
    for a, b in SHORT: s = s.replace(a, b)
    return s

types = {'SAME': 0, 'DIFFER': 0}
slots = inherited = 0
harmless = {}
found = {}
new = []
for name in (a for a in sys.argv[1:] if a != '-v'):
    cls, block = '', None
    for line in Path(name).read_text('utf-8').splitlines():
        m = re.match(r'(SAME|DIFFER) (.*:\S+) (\S+) slots (\d+) inherited (\d+) differences \d+ harmless \{(.*)\}$', line)
        if m:
            types[m[1]] += 1; cls = short(m[3]); slots += int(m[4]); inherited += int(m[5]); block = None
            for k, n in re.findall(r'([A-Z]+)=(\d+)', m[6]): harmless[k] = harmless.get(k, 0) + int(n)
        elif re.match(r'  [A-Z]', line):
            head = short(line.strip())
            kind, rest = head.split(' ', 1)
            head = f'{kind} {cls} {rest}'
            row = next((r for r, p in KNOWN if p.search(head)), None)
            block = None
            if row is None: new.append(block := [head])
            else: found.setdefault(row, []).append(head)
        elif block is not None: block.append(short(line))
print(f"types {sum(types.values())}, slots {slots}, of them answered by the class of the first supertrait {inherited}")
print("without effect: " + ', '.join(f'{k} {n}' for k, n in sorted(harmless.items())))
for row in sorted(found):
    print(f"{row}: {len(found[row])}")
    for h in sorted(set(found[row]))[:None if VERBOSE else 12]: print('    ' + (h if VERBOSE else h[:220]))
    if len(set(found[row])) > 12 and not VERBOSE: print(f'    ... {len(set(found[row])) - 12} more')
print(f"NEW: {len(new)}")
for b in new: print('\n'.join(b))
sys.exit(1 if new else 0)
