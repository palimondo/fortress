<!-- The code generator's task classes numbered within their component: R-1488's cause, fix and the comparison before and after. -->
# Task classes numbered by component: R-1488's cause and fix (2026-12-16)

Branch `fix-task-class-names`, commit `09abfe223b` (pushed, not landed), on base `c2b948e8e2` (`main`). Worktree `/home/user/fortress-wtask`, seeded from the base build `/home/user/fortress-base42` (`8b74a844c4`, whose code is the base's: the two commits differ only in `explorations/fortress-gap-ledger.md`). The worktree is clean.

## 1. Summary

- **Cause.** `NamingCzar.gensymTaskName` numbered task classes with one `private static int taskCount` (`compiler/NamingCzar.java:995-997` at the base), which runs across every component that one JVM compiles. So a component's task classes, and the closures and other classes that name them, depended on what the JVM compiled before it.
- **Fix.** The counter is one per component: an `int[1]` that the top-level `CodeGen` of a component makes and every nested `CodeGen` shares, as `genericNumeralPlaces` and `openedSizeTables` already are (`compiler/codegen/CodeGen.java`, field `taskClasses`; `NamingCzar.gensymTaskName(String, int[])`). Names keep their form, `<component class>$task<N>`, numbered from 0 in the order in which the code generator meets the tasks of that component. 2 files, 13 lines added, 4 removed.
- **Result.** `RangeInternals` compiled alone and inside `OneLibraryComponents.test` give the same jar. Across the one library's fourteen jars, only `RangeInternals` and `CovariantCollection` change, and only by the renumbering of their task classes.

## 2. How the code generator names its generated classes

- Function expressions and local functions: by component and source span, `<C>$fn@<span>`, and `#2`, `#3` for a later one at a span already named, through a set per component (`NamingCzar.gensymArrowClassName(String, Span, Set<String>)`, `CodeGen.closureClassNames`; F-389). The dispatch methods of calls with an assumption at some arguments share that set (`CodeGen.java`, `partiallyAssumedCall`).
- Numeral places and opened-size tables: counters per component, `int[1]` fields shared by every `CodeGen` of the component (`CodeGen.genericNumeralPlaces`, `openedSizeTables`).
- Task classes: the one JVM-wide counter, the only static name counter that a caller reaches. `NamingCzar.gensymArrowClassName(String)` keeps a second static counter, `implementationCount`, but nothing calls it (`grep -rn gensymArrowClassName ProjectFortress/src` lists only the span form's callers at `CodeGen.java:4988` and `:5144`), so it was left alone.

The fix follows the per-component counters' way. Naming tasks by span, as closures are, was the other choice (Decisions).

## 3. Before and after

All compiles ran in the one worktree, so that the source paths written into the classes are the same on both sides. "Group" is `OneLibraryComponents.test`, the fourteen components compiled in one JVM in their dependence order. "Alone" is `RangeInternals` compiled in a JVM of its own, cold for it, against a copy of the group's caches with its jar and its `analyzed_cache` entry removed (`tmp/det/comp-alone.sh`, Commands). The comparator `jarcmp.py` is the one in `explorations/reviews/compiler-architecture-review-2026-12-14.md`, "Appendix: the trial script and the comparator, verbatim": it compares jars entry by entry, by name and bytes. `normcmp.py` (Appendix) compares them after it renumbers each side's task classes from 0 in their own order, in entry names and in each class file's constant pool.

Before: the old code is the seeded build of `8b74a844c4`. The group's jars are the base build's `caches-one`, filled by `OneLibraryComponents.test`, as the seeding copied them with their paths rewritten to the worktree. Their `RangeInternals` tasks run from `$task6`.

```
$ python3 -I jarcmp.py before-alone/jar bg-ri          # RangeInternals, old code: alone against group
DIFFER RangeInternals.jar: 291 entries (271 classes), 6 differ, 18 in one only
   differs: RangeInternals$\=fn@1386\!13-1396\!18⟦⟧.class          ... and five more closures
   in one only: RangeInternals$task0⟦⟧.class                      ... $task0 to $task5 against $task6 to $task11
$ python3 -I normcmp.py before-alone/jar bg-ri          # the same pair, tasks renumbered
RangeInternals.jar: 291 entries, 6 task classes; raw: 24 entries differ or in one only; renumbered: 0 differ, 0 in one only; least task number A {'RangeInternals': 0} B {'RangeInternals': 6}
```

So R-1488 reproduces at the base, and its only difference is the numbering. The 6 closures differ because they name task classes (`\=RangeInternals\%task1`, `LRangeInternals$task1;` in their constant pools).

After: `ant compileAll` (`BUILD SUCCESSFUL`, 58 s), then `ant testOneLibrary`, whose first test is `OneLibraryComponents.test`, into `ProjectFortress/test-caches/fast-onelibrary`; then `RangeInternals` alone against a copy of those caches.

```
$ python3 -I jarcmp.py after-alone/jar ag-ri            # RangeInternals, fixed: alone against group
same RangeInternals.jar: 291 entries (271 classes), 0 differ, 0 in one only
TOTAL jars 1, entries 291, classes 271, jars differing 0
$ python3 -I jarcmp.py after-alone/jar before-alone/jar  # fixed alone against old alone
TOTAL jars 1, entries 291, classes 271, jars differing 0
$ python3 -I jarcmp.py before-group after-group | grep -v '^   '     # the fourteen jars, old group against fixed group
DIFFER CovariantCollection.jar: 117 entries (73 classes), 3 differ, 12 in one only
DIFFER RangeInternals.jar: 291 entries (271 classes), 6 differ, 18 in one only
same ...  (the other twelve jars, fortress.FortressLibrary.jar among them)
TOTAL jars 14, entries 3321, classes 2196, jars differing 2
$ python3 -I normcmp.py before-group after-group
CovariantCollection.jar: ... renumbered: 0 differ, 0 in one only; least task number A {'CovariantCollection': 12} B {'CovariantCollection': 0}
RangeInternals.jar: ... renumbered: 0 differ, 0 in one only; least task number A {'RangeInternals': 6} B {'RangeInternals': 0}
fortress.FortressLibrary.jar: 2539 entries, 6 task classes; raw: 0 entries differ ...; least task number A {'fortress/FortressLibrary': 0} B {'fortress/FortressLibrary': 0}
TOTAL jars differing after renumbering 0
```

Only three components of the fourteen have tasks: `FortressLibrary` (6 task classes), `RangeInternals` (6) and `CovariantCollection` (3). `FortressLibrary` is the first of them that the group compiles, so its names were already from 0 and its jar is byte for byte unchanged. The other two now number from 0, and no other entry of the fourteen jars changes beyond the renamed task classes and the classes that name them. The fixed group's `RangeInternals` equals the old code's `RangeInternals` compiled alone byte for byte: the new rule gives each component, in any group, the names that the old code gave it alone.

## 4. Correctness and speed

- `ant testOneLibrary` on the fixed build: `Tests run: 243, Failures: 0, Errors: 0, Skipped: 0`, `BUILD SUCCESSFUL`, `Total time: 8 minutes 35 seconds`. Its run tests link the group's jars, in which `RangeInternals`' and `CovariantCollection`'s task classes now have the new names, so tasks and the closures that name them resolve.
- Names stay distinct across components: each name starts with its component's class name (`packageAndClassName`, set only in the component's `CodeGen` constructor and copied to nested ones). Nothing reads a task's number: `grep -rn '\$task\|gensymTaskName' ProjectFortress/src ProjectFortress/src-one` finds only the code generator, a comment in `runtimeSystem/BaseTask.java:32` and `ArmInLineJUTest`, which matches `$task` without a number.
- Speed: the change replaces the increment of a static `int` with that of an `int[1]` element, once per task class. `RangeInternals` alone took 92 s before and 95 s after, one run each on a shared machine, which is within the noise. Machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz (cpu family 6, model 207, cpu MHz 2100.000), booted 2026-12-16 23:04:01, JDK 25, `FORTRESS_THREADS=1`.
- Not run: the four-thread atomic runs (`compiler.md` asks for them near transactions, top-level mutable state or the class loader's first load, which this change is not), and the compiler and library tracks, which compile many tests in one JVM. The skill leaves those tracks to the gate after an edit of the code generator. No test was added, by the curator's decision that a defect with no observable behaviour gets none.

## Defects

- R-1488, fixed by `09abfe223b` (not landed). Its close (`ledger.py close 1488 --commit <landed hash> --test none --note ...`) follows the landing. F-354 names R-1488 as the one remaining exception, so it needs rewriting at the landing (For FACTS).
- None new.

## Sentences of the specification made false

None: the specification says nothing about the names of generated classes.

## Decisions

- **A counter per component, not names by span.** Alternatives: (a) a counter per component, shared by the component's `CodeGen`s, as `genericNumeralPlaces` is; (b) naming tasks by source span with `#2`, `#3`, as F-389 names closures; (c) resetting the static counter at the start of each component's compile. Chosen (a): it is the smallest change (one field, one parameter), it keeps every name's form, it leaves the first component with tasks unchanged and gives every other one the names that it gets when compiled alone, and it holds no state across components, unlike (c). (b) would rename every task class of all three components and add a set lookup for no gain in determinism: the order in which the code generator meets tasks within a component is fixed (F-354's cold compiles agree). No decision of the curator covers the choice; the brief asked for the smallest change.
- **The comparison's "before" group jars were not recompiled.** They are the base build's `caches-one` jars, which `OneLibraryComponents.test` compiled, copied by the seeding script with their paths rewritten. The comparison bears them out: twelve of the fourteen fixed jars equal them byte for byte, and the other two equal them after renumbering.

## Points to report

- The comparison that exposed the defect, after the fix: `RangeInternals` alone and in the group give the same jar (section 3).
- The one library's classes otherwise unchanged: twelve jars byte-equal, two equal after renumbering their task classes (section 3).
- The skill's check for a code generator change: own tests (none, by the curator's decision) and the one library track, which passed.

## For FACTS

- F-354 is wrong once `09abfe223b` lands: its exception "The code generator names task classes by a counter over every component that one JVM compiles (`compiler/NamingCzar.java:995-997`) ... (R-1488)" no longer holds, and nor does its rule that a byte comparison must compile both sides the same way. Hand-over: **the code generator numbers a component's task classes within the component**, `<component>$task<N>` from 0 in the order in which it meets them (`NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`), so a component's jar does not depend on what else its JVM compiled. Limits: measured for `RangeInternals` alone against in `OneLibraryComponents.test`, and for the fourteen jars of that group against the old code's. No prelude component or compiled test was compared, and no other group. The choice a later worker would get wrong: a new generated-class counter must be per component, shared like `genericNumeralPlaces`, never a static. Evidence: the commands of section 3, a run on this machine at `09abfe223b`'s code. Detail: this report, section 3.

## Commands

- Compile one one-library component alone, cold for it, in its own JVM (`tmp/det/comp-alone.sh <label> <Name> <src from ProjectFortress/>`, scratch): copy a caches folder (`SRC_CACHES`, by default `default_repository/caches-one`) to `tmp/det/<label>/caches`, remove `<Name>.jar` and `analyzed_cache/<Name>-*.tfs`, then from `ProjectFortress/` run `java $(grep -v '^#' ../bin/fortress_jvm_flags) -Xmx4g -Xss64m -Dfortress.caches=$P -Dfortress.library=one -cp "$(../bin/fortress_classpath | tail -1)" com.sun.fortress.Shell compile ../Library/RangeInternals.fss` with `FORTRESS_CACHES=$P FORTRESS_LIBRARY=one`. After a build that emptied `caches-one`, point `SRC_CACHES` at `ProjectFortress/test-caches/fast-onelibrary`, which `ant testOneLibrary` fills.
- `normcmp.py DIR_A DIR_B` (Appendix): compares jars after renumbering each side's task classes, also where a name stands inside a descriptor (`L<C>$taskN;`) or in mangled form (`<C>\%taskN`). The constant pool is parsed and rewritten, since a Utf8 constant's length changes with the number.

## Rules for the skills

- Compare class files only between compiles of the same tree path: the jars hold the source's absolute path (the seeding script rewrote 1,946 such constants in the copied jars).
- `javap` cannot open a closure class of `bytecode_cache` by its name (`Error: class not found` for `RangeInternals$\=fn@1403\!13-1417\!18`). Read its constant pool with a script instead.

## Questions for the curator

None.

## Appendix: `normcmp.py`

```python
#!/usr/bin/env python3
# normcmp.py DIR_A DIR_B : compare every jar under DIR_A with the jar of the same name under DIR_B after
# renumbering each side's task classes from 0 in their own order (<C>$taskN -> <C>$task(N - least N of C in
# that jar), also mangled as <C>\\%taskN), in entry names, in every class file's CONSTANT_Utf8 entries (the constant pool parsed and
# rewritten), and in other entries' bytes. Prints per jar the raw and the renumbered differences.
import sys, os, re, zipfile, hashlib
TASK = re.compile(rb'([A-Za-z0-9_/.]+)\$task(\d+)(?!\d)')
def least(names):
    m = {}
    for n in names:
        for c, k in TASK.findall(n.encode()):
            m[c] = min(m.get(c, 10**9), int(k))
    return m
def ren(b, m):
    # each component of the jar's own task names, also inside a descriptor (L...;) and in mangled form (\\%)
    for c, k in m.items():
        b = re.sub(re.escape(c) + rb'(\$|\\%)task(\d+)(?!\d)', lambda g: c + g.group(1) + b'task' + str(int(g.group(2)) - k).encode(), b)
    return b
def cls(b, m):
    out = bytearray(b[:10]); n = int.from_bytes(b[8:10], 'big'); i = 10; k = 1
    while k < n:
        t = b[i]
        if t == 1:
            L = int.from_bytes(b[i+1:i+3], 'big'); s = ren(b[i+3:i+3+L], m)
            out += bytes([1]) + len(s).to_bytes(2, 'big') + s; i += 3 + L
        else:
            w = {3:5,4:5,5:9,6:9,7:3,8:3,16:3,19:3,20:3,9:5,10:5,11:5,12:5,17:5,18:5,15:4}[t]
            out += b[i:i+w]; i += w
        k += 2 if t in (5, 6) else 1
    return bytes(out + b[i:])
def norm(p):
    with zipfile.ZipFile(p) as z:
        names = [i.filename for i in z.infolist() if not i.is_dir()]
        m = least(names); out = {}
        for n in names:
            b = z.read(n)
            out[ren(n.encode(), m).decode()] = hashlib.sha256(cls(b, m) if n.endswith('.class') else ren(b, m)).hexdigest()
        raw = {n: hashlib.sha256(z.read(n)).hexdigest() for n in names}
    return raw, out, m
a, b = sys.argv[1], sys.argv[2]
bad = 0
for j in sorted(set(os.listdir(a)) | set(os.listdir(b))):
    if not j.endswith('.jar'): continue
    if j not in os.listdir(a) or j not in os.listdir(b): print('ONLY', j); bad += 1; continue
    ra, na, ma = norm(os.path.join(a, j)); rb_, nb, mb = norm(os.path.join(b, j))
    rd = len(set(ra) ^ set(rb_)) + sum(1 for k in set(ra) & set(rb_) if ra[k] != rb_[k])
    only = sorted(set(na) ^ set(nb)); diff = sorted(k for k in set(na) & set(nb) if na[k] != nb[k])
    tasks = sum(1 for k in na if '$task' in k and k.endswith('.class'))
    print(f"{j}: {len(na)} entries, {tasks} task classes; raw: {rd} entries differ or in one only; "
          f"renumbered: {len(diff)} differ, {len(only)} in one only; least task number A {dict((k.decode(),v) for k,v in ma.items())} B {dict((k.decode(),v) for k,v in mb.items())}")
    for k in (diff + only)[:10]: print('   ', k)
    if diff or only: bad += 1
print('TOTAL jars differing after renumbering', bad)
sys.exit(1 if bad else 0)
```
