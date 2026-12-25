#!/usr/bin/env python3
"""onto-together.py TREE: resolves the merge of probe/runtime-alone into a tree that holds probe/class-plan-switch, with or without the other branches of probe/together.

Run it in TREE after `git merge --no-commit --no-ff origin/probe/runtime-alone`.  It resolves the conflicts of CodeGen.java,
CodeGenClassWriter.java and, with probe/native-node, FortressMethodAdapter.java, and makes the two edits that git does not ask for:
ManglingClassWriter.classFile is public, and ClassPlanComparison imports that class from its new package."""
import os, re, sys

SOURCE = sys.argv[1] + '/ProjectFortress/src/com/sun/fortress/'
CONFLICT = re.compile(r'<<<<<<< [^\n]*\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n', re.S)
PARSER = 'import com.sun.fortress.runtimeSystem.SignatureParser;\n'

def solve(path, parts, edits=()):
    """parts: what stands at each conflict, a text or a function of the two sides."""
    with open(SOURCE + path, encoding='utf-8') as f: text = f.read()
    found = len(CONFLICT.findall(text))
    if found != len(parts): sys.exit('%s: %d conflicts, not the %d that this script knows' % (path, found, len(parts)))
    left = iter(parts)
    def one(m):
        part = next(left)
        return part if isinstance(part, str) else part(m[1], m[2])
    text = CONFLICT.sub(one, text)
    for old, new in edits:
        if text.count(old) != 1: sys.exit('%s: %d times, not once: %s' % (path, text.count(old), old))
        text = text.replace(old, new)
    with open(SOURCE + path, 'w', encoding='utf-8') as f: f.write(text)

solve('compiler/codegen/CodeGen.java', [PARSER])
# The switch gives a method its flags by the name and descriptor that the caller wrote; both visits then share one body.
solve('compiler/codegen/CodeGenClassWriter.java',
      [lambda switch, alone: alone,
       lambda switch, alone: '        access = flags(access, name, desc);\n' + alone])
with open(SOURCE + 'compiler/nativeInterface/FortressMethodAdapter.java', encoding='utf-8') as f: native_node = '<<<<<<<' in f.read()
if native_node: solve('compiler/nativeInterface/FortressMethodAdapter.java', [PARSER])
solve('runtimeSystem/ManglingClassWriter.java', [], [('    static byte[] classFile(String name, String suffix)', '    public static byte[] classFile(String name, String suffix)')])
with open(SOURCE + 'compiler/codegen/ClassPlanComparison.java', encoding='utf-8') as f: imports = f.read()
first = re.search(r'^import com\.sun\.fortress\.runtimeSystem\.Naming;\n', imports, re.M)
if not first: sys.exit('ClassPlanComparison.java: no import of Naming')
solve('compiler/codegen/ClassPlanComparison.java', [], [(first[0], 'import com.sun.fortress.runtimeSystem.ManglingClassWriter;\n' + first[0])])
