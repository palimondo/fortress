#!/usr/bin/env python3
"""evaluator-onto-entry.py TREE: resolves the conflicts of the merge of probe/one-evaluator into a tree that holds probe/entry.

Run it in TREE after `git merge --no-commit --no-ff -Xignore-space-change origin/probe/one-evaluator`.  The other direction has
../one-evaluator/gather-with-entry.py, whose resolution this is.  TREE may hold probe/class-plan-switch and probe/native-node
too; with the latter, CodeGen.forNativeOperation, which git merges without a conflict, gets its arguments from evalFor.
REPORT.md beside this script gives the reason of each part."""
import re, sys

COMPILER = sys.argv[1] + '/ProjectFortress/src/com/sun/fortress/compiler/'
CONFLICT = re.compile(r'<<<<<<< [^\n]*\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n', re.S)

def solve(path, sides, edits=()):
    with open(path, encoding='utf-8') as f: text = f.read()
    found = len(CONFLICT.findall(text))
    if found != len(sides): sys.exit('%s: %d conflicts, not the %d that this script knows' % (path, found, len(sides)))
    left = iter(sides)
    text = CONFLICT.sub(lambda m: {'entry': m[1], 'evaluator': m[2], 'both': m[1] + m[2]}[next(left)], text)
    for old, new in edits:
        if text.count(old) != 1: sys.exit('%s: %d times, not once: %s' % (path, text.count(old), old))
        text = text.replace(old, new)
    text = text.replace('(forFunctionalRef)', '(callNamed)')
    with open(path, 'w', encoding='utf-8') as f: f.write(text)

edits = [
    ('overloadedValue(x, sargs);', 'overloadedValue(x, sargs, taken);'),
    ('private void overloadedValue(FnRef x, List<StaticArg> sargs) {',
     'private void overloadedValue(FnRef x, List<StaticArg> sargs, Type received) {'),
    ('declarationReceivedAt(exprType(x), x == receivedFnRef ? receivedArrow : null)', 'declarationReceivedAt(exprType(x), received)')]
with open(COMPILER + 'codegen/CodeGen.java', encoding='utf-8') as f:
    if 'void forNativeOperation(' in f.read():
        edits += [
            ('        int savedParamCount = paramCount;\n        List<Expr> args = x.getArgs();\n', '        List<Expr> args = x.getArgs();\n'),
            ('''            Expr arg = args.get(i);
            NativeHelper transfer = NativeTypes.argumentTransfer(helper, i);
            if (transfer != null) {
                evalArg(x, transfer.getDomain().get(0), arg);
                callNativeWrapper(x, transfer);
            } else if (args.size() == 1) {
                evalArg(x, NativeTypes.wrapperDomain(helper, i), arg);
            } else {
                arg.accept(this);
                conditionallyCastParameter(arg, NativeTypes.wrapperDomain(helper, i));
            }
''', '''            NativeHelper transfer = NativeTypes.argumentTransfer(helper, i);
            evalFor(args.get(i), transfer == null ? NativeTypes.wrapperDomain(helper, i) : transfer.getDomain().get(0));
            if (transfer != null) callNativeWrapper(x, transfer);
'''),
            ('        paramCount = savedParamCount;\n', '')]
solve(COMPILER + 'codegen/CodeGen.java', ['both', 'entry', 'evaluator', 'entry', 'entry', 'evaluator'], edits)
solve(COMPILER + 'OverloadSet.java', ['entry'])
