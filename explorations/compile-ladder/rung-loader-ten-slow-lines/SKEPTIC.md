<!-- Climb batch 43, rung K: the skeptic's verdict on the class loader's ten slow lines. The landed code is the patch on file, no name and no stamped class differs from the base's, and one trim leaves every built file as it was. Approved. -->

# Skeptic's verdict on rung K (rung-loader-ten-slow-lines)

Head judged: `6308ec43d4` (the code is `cfc2a73adc`). Head after: the commit of this file. Verdict: **approved**. No fix is contested.

## What I checked

1. **The code is the patch.** The `+` and `-` lines of `git diff a45ec22d cfc2a73adc` and those of `plan-43/patches/K-loader-lines.patch` are equal: a `diff` of the two prints nothing. Two files, ten lines.

2. **The replacements.** Each of the nine expressions matches one literal character, and each replacement text is `\` and one character, so `replace` gives what `replaceAll` gave for every string. The order of the nine is the base's. The worker's comparison is a sound one: it loads each `Naming` from its own build, and `javap` in its transcript (05:45:32) counts nine calls of `replaceAll` on the base and none on the tree. Its result file holds the 17,177 names and "differing 0" that the report quotes. My own comparison is below.

3. **The set, under two threads.** The worker is right, and the section's line for the skeptic is wrong: `loadClass` holds one lock for all names. `getClassLoadingLock` answers the loader itself for a loader that has not registered as parallel-capable, and `grep -rn registerAsParallelCapable ProjectFortress/src` prints nothing. The field has two uses, `:261` and `:283`, both in `loadClassHoldingLock`, whose one caller holds the lock. So the set is safe here, and it would be safe under a lock for each name too: each call is atomic, and no code reads the field and then relies on another name's state.

4. **The goal and the test first.** No Fortress program can observe it: only time changes. What the report offers in place of a test does show the goal met: the equal names, the byte oracle on the merged patches (`CLIMB-BATCH-43.md:48`), and the seconds (`22565832318` and `11729617157` ns, in the worker's run log). No test is owed. `NamingCzarJUTest.testNameMangling` already asserts all nine characters.

5. **The stages.** Neither ran, and the report says so. The diff does touch `runtimeSystem/`, which is outside the folders that cannot move the counts. The counts cannot move all the same: the stages stop after the type check (F-111), the class loader is not part of them, and the one shared function answers as before. The change is not one of the checker, so I owe no count run. The gate runs both stages on the merged tree.

6. **The report's citations.** I opened each cited line. All say what the report claims, but for the count of the other sites (finding 1).

7. **The ledger.** `ledger.py find --open` on "class loader", "mangle", "replaceAll", "InstantiatingClassloader" and "Vector search" gives no row on this cost. R-417's note on a failed load stays true. No row is owed.

8. **Failure modes.** No loud failure becomes quiet. A name whose load failed answers null at the next request, as before.

9. **Competing declarations.** The rung adds no name.

## My programs

Under `FORTRESS_HOME` of each tree, the base through `old-fortress.sh` with private caches.

- **`Fuzz`**, both methods side by side, on every string of up to five characters over 13, and on random longer ones with `$1`, `\1`, line ends, and characters beyond the first plane:

      every string to length 5 over /.;$<>[]:\-=a : compared 402234, changed by the base 401246, differing 0
      random: compared 1000000, changed by the base 915906, differing 0

- **`SkLoad`**, on the prelude: a generic object at eight instances, with a type and a size, whose operators are `[ ]`, `<`, `>`, `/` and `:`, two generic functions and two arrow instances, first loaded from a parallel loop. Walk on the tree, and the compiled path on the base and on the tree at `FORTRESS_THREADS` 1 and 4, all give `sum 7840` and the same ten values. Compiled by each side, `jarcmp.py` prints:

      same SkLoad.jar: 33 entries (25 classes), 0 differ, 0 in one only
      TOTAL jars 6, entries 616, classes 501, jars differing 0

  The six jars are its own and the prelude's five. The classes that the loader stamped at one thread (`-Dfortress.bytecodes.expanded.directory`):

      same expanded.jar: 176 entries (176 classes), 0 differ, 0 in one only

- **`SkSizes`**, on the one library: the first arrays of 48 lengths from a parallel `for`, so that several threads load classes at once. `PASS sum 1176` on both sides, once at one thread and three times at four. The stamped classes at one thread:

      same expanded.jar: 4219 entries (4219 classes), 0 differ, 0 in one only

  The eight processes took 14.7 to 17.8 s on the base and 10.6 to 12.0 s on the tree, at a load of 9 to 11. These are no measurement; they agree with the worker's.

## Findings

1. **Correction, `3c6ff48f35`.** `REPORT.md` section 4 said that `runtimeSystem/` holds one other site of the same cost. The loader's code holds two: `MethodInstantiater.java:135` also compiles an expression at each call, by `replaceFirst(Naming.SNOWMAN, ...)`. The worker's search was for `.replaceAll(` alone. The report and `record.md` now name both. I repaired neither: the section gives the rung ten lines and two files, and no profile names either site.

2. **Trim, `e9eff7a9d8`.** The patch left `import java.util.Vector` without a use and wrote `java.util.Set` in full in a file that imports it. The field now reads `private final Set<String> history = ConcurrentHashMap.newKeySet();`, and line 26 imports `ConcurrentHashMap` in place of `Vector`. The worker's section 8 does not take the deletion, since the brief builds nothing beyond the patch. I differ: the unused import is this patch's own leftover, and a trim is the skeptic's to make. No program can observe it. What shows it right: `ant compileAll`, `BUILD SUCCESSFUL`, and `ProjectFortress/build/implementation.stamp`, the hash of every built file, is the same before and after, so every run on `cfc2a73adc` stands for this code too. Seen passing after it:

       ant testOnly -DtestPattern=NamingJUTest       Tests run: 8, Failures: 0, Errors: 0
       ant testOnly -DtestPattern=NamingCzarJUTest   Tests run: 3, Failures: 0, Errors: 0
       junit.sh loader ... FirstLoadThreadsRungG.test SizeLoaderConditionCompiled.test SizeLoaderConditionOperationsCompiled.test   OK (9 tests)
       FirstLoadThreadsRungG at four threads, three runs: PASS, PASS, PASS

   No other rung of the batch touches this file, and `git merge-tree` of this head with each of the other five branches, as they stood at 06:12 UTC, reports no conflict.

3. **Correction, `3c6ff48f35`.** The new FACTS entry in `record.md` told what the parent commit took. FACTS says how things stand; the pair of timings is in `REPORT.md`, section 2, to which the entry points.

## The three criteria

- **Speed.** The change makes the compiler and the run time faster. A search of a list that grows with each class becomes one lookup by hash. The set holds a few tens of bytes more for each name than the list did, nothing beside the class that the name stands for.
- **Size.** Ten lines, with the trim no line more than before.
- **Right.** 1,402,234 strings and 17,177 names spelled alike, 4,395 stamped classes and 501 compiled ones byte for byte the same, and four threads as before.

## Points and what stays open

Both points to report are reached as the report gives them: 17,177 names and none differs; 22.57 s on the base and 11.73 s on the tree. The reserved point, a name spelled otherwise, is not reached.

- Settled fix, for a later batch: the two expressions of `MethodInstantiater.java`, `:135` and `:280`.
- Form, for the coordinator: `CLIMB-BATCH-43.md:241` says that `loadClass` holds a lock for each name; it holds one for all. `record.md`'s rewrite of F-25 says which lock it is.
