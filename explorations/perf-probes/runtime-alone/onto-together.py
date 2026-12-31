#!/usr/bin/env python3
"""onto-together.py TREE: resolves the merge of probe/runtime-alone into a tree that holds probe/native-node, probe/class-plan-switch or both, as probe/together does.

Run it in TREE after `git merge --no-commit --no-ff origin/probe/runtime-alone`, then `git add` the files that it names.
With the switch it also makes the two edits that git does not ask for: ManglingClassWriter.classFile is public, and
ClassPlanComparison imports that class from its new package.  The other branches merge without it."""
import os, re, sys

SOURCE = sys.argv[1] + '/ProjectFortress/src/com/sun/fortress/'
CONFLICT = re.compile(r'<<<<<<< [^\n]*\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n', re.S)
IMPORT = 'import com.sun.fortress.runtimeSystem.%s;\n'

def solve(path, parts, edits=()):
    """parts: what stands at each conflict, made from its two sides."""
    with open(SOURCE + path, encoding='utf-8') as f: text = f.read()
    found = len(CONFLICT.findall(text))
    if found != len(parts): sys.exit('%s: %d conflicts, not the %d that this script knows' % (path, found, len(parts)))
    left = iter(parts)
    text = CONFLICT.sub(lambda m: next(left)(m[1], m[2]), text)
    for old, new in edits:
        if text.count(old) != 1: sys.exit('%s: %d times, not once: %s' % (path, text.count(old), old))
        text = text.replace(old, new)
    with open(SOURCE + path, 'w', encoding='utf-8') as f: f.write(text)
    print('ProjectFortress/src/com/sun/fortress/' + path)

def conflicts(path):
    with open(SOURCE + path, encoding='utf-8') as f: return '<<<<<<<' in f.read()

parser = lambda tree, alone: IMPORT % 'SignatureParser'
if conflicts('compiler/nativeInterface/FortressMethodAdapter.java'):        # probe/native-node: Flatten is no longer used there
    solve('compiler/nativeInterface/FortressMethodAdapter.java', [parser])
if os.path.exists(SOURCE + 'compiler/codegen/ClassPlanComparison.java'):    # probe/class-plan-switch: MemberOracle is no longer used in CodeGen
    solve('compiler/codegen/CodeGen.java', [parser])
    # The switch gives a method its flags by the name and descriptor that the caller wrote; both visits share one body now.
    solve('compiler/codegen/CodeGenClassWriter.java',
          [lambda tree, alone: alone, lambda tree, alone: '        access = flags(access, name, desc);\n' + alone])
    declaration = 'static byte[] classFile(String name, String suffix)'
    solve('runtimeSystem/ManglingClassWriter.java', [], [('    ' + declaration, '    public ' + declaration)])
    solve('compiler/codegen/ClassPlanComparison.java', [], [(IMPORT % 'Naming', IMPORT % 'ManglingClassWriter' + IMPORT % 'Naming')])
