#!/usr/bin/env python3
"""gather-with-entry.py TREE: resolves the conflicts of the merge of probe/entry into probe/one-evaluator.

Run it in TREE after `git merge --no-commit --no-ff -Xignore-space-change origin/probe/entry`, with probe/one-evaluator
checked out.  It takes one side, or both, of each conflict in CodeGen.java and OverloadSet.java, in the files' order, and
makes the three edits that the two branches need of each other.  REPORT.md, section 7, gives the reason of each."""
import re, sys

COMPILER = sys.argv[1] + '/ProjectFortress/src/com/sun/fortress/compiler/'
CONFLICT = re.compile(r'<<<<<<< [^\n]*\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n', re.S)

def solve(path, sides, edits=()):
    with open(path, encoding='utf-8') as f: text = f.read()
    left = iter(sides)
    def side(m):
        return {'evaluator': m[1], 'entry': m[2], 'both': m[1] + m[2]}[next(left)]
    found = len(CONFLICT.findall(text))
    if found != len(sides): sys.exit('%s: %d conflicts, not the %d that this script knows' % (path, found, len(sides)))
    text = CONFLICT.sub(side, text)
    for old, new, times in edits:
        if text.count(old) != times: sys.exit('%s: %d times, not %d: %s' % (path, text.count(old), times, old))
        text = text.replace(old, new)
    text = text.replace('(forFunctionalRef)', '(callNamed)')
    with open(path, 'w', encoding='utf-8') as f: f.write(text)

solve(COMPILER + 'codegen/CodeGen.java', ['both', 'entry', 'evaluator', 'entry', 'entry', 'evaluator'], [
    ('overloadedValue(x, sargs);', 'overloadedValue(x, sargs, taken);', 1),
    ('private void overloadedValue(FnRef x, List<StaticArg> sargs) {',
     'private void overloadedValue(FnRef x, List<StaticArg> sargs, Type received) {', 1),
    ('declarationReceivedAt(exprType(x), x == receivedFnRef ? receivedArrow : null)',
     'declarationReceivedAt(exprType(x), received)', 1)])
solve(COMPILER + 'OverloadSet.java', ['entry'])
