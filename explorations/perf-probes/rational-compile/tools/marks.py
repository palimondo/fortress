#!/usr/bin/env python3
"""marks.py <tree> <out-src>: copies of two Java classes of <tree> that print where the time goes.

Phase.java prints an @@PHASE line after each phase of a compile, and StaticChecker.java one after each
stage of the checker, with the thread's CPU time and the wall time since the line before. Where clg.Probe
(../../checker-library-growth/tools) is on the class path, it prints its counters at each line too."""
import os, sys
tree, out = sys.argv[1], sys.argv[2]
J = '/ProjectFortress/src/com/sun/fortress/compiler/'
OPTIONAL = '--old' in sys.argv     # an old commit may lack a place: its stage's time then goes to the next one
def edit(rel, subs):
    s = open(tree + J + rel, encoding='utf-8').read()
    for a, b in subs:
        if a not in s and OPTIONAL: print('marks.py: skipped, not in', rel, ':', a[:60]) ; continue
        if a not in s: sys.exit('marks.py: not in %s: %s' % (rel, a))
        s = s.replace(a, b, 1)
    p = out + '/com/sun/fortress/compiler/' + rel
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)
edit('phases/Phase.java', [
    ('        result = execute();\n', '        long t = cpu(), w = System.nanoTime();\n        result = execute();\n        mark("phase", getClass().getSimpleName(), t, w);\n'),
    ('    public final AnalyzeResult getResult() {', '''    static final java.lang.management.ThreadMXBean MX = java.lang.management.ManagementFactory.getThreadMXBean();
    public static long cpu() { return MX.getCurrentThreadCpuTime(); }
    public static void mark(String kind, String name, long t, long w) {
        long now = cpu(), wall = System.nanoTime();
        try { Class.forName("clg.Probe").getMethod("phase", String.class).invoke(null, name); }
        catch (ClassNotFoundException e) { }
        catch (Exception e) { throw new RuntimeException(e); }
        System.err.println("@@PHASE\\t" + kind + "\\t" + name + "\\tcpu-ms " + (now - t) / 1000000 + "\\twall-ms " + (wall - w) / 1000000 + "\\tepoch " + System.currentTimeMillis());
    }

    public final AnalyzeResult getResult() {'''),
])
M = 'com.sun.fortress.compiler.phases.Phase'
def mark(name): return '            %s.mark("stage", index.ast().getName() + "/" + (isApi ? "api" : "component") + "/%s", t0, w0); t0 = %s.cpu(); w0 = System.nanoTime();\n' % (M, name, M)
edit('StaticChecker.java', [
    ('            List<StaticError> errors = new ArrayList<StaticError>();\n\n            if (isApi) {',
     '            List<StaticError> errors = new ArrayList<StaticError>();\n            long t0 = %s.cpu(), w0 = System.nanoTime();\n\n            if (isApi) {' % M),
    ('            TraitTable traitTable = new TraitTable(index, env);\n', mark('hierarchy') + '            TraitTable traitTable = new TraitTable(index, env);\n'),
    ('            TypeCheckerResult result;\n', mark('wellformed') + '            TypeCheckerResult result;\n'),
    ('                    //Typecheck\n', mark('thunker') + '                    //Typecheck\n'),
    ('                    ast = (Component)typeChecker.typeCheck(component_ast);\n', '                    ast = (Component)typeChecker.typeCheck(component_ast);\n' + mark('typecheck')),
    ('            //System.out.println("Overloading\\n");\n', mark('normalize+wellformed2')),
    ('            // The check\'s refusal is reported in place of the held errors;\n', mark('overloading') + '            // The check\'s refusal is reported in place of the held errors;\n'),
    ('            //System.out.println("Done\\n");\n', mark('export+variance')),
])
