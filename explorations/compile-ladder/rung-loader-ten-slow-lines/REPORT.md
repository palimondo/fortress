<!-- Climb batch 43, rung K: the class loader's ten slow lines. Nine regular-expression replacements in Naming.mangleIdentifier become plain ones, and the Vector of loaded names in InstantiatingClassloader a concurrent set, by the patch on file. No name of 17,177 differs, and 200 first arrays take 11.7 s in place of 22.6 s. Base a45ec22ded; branch wip/rung-loader-ten-slow-lines. -->

# Rung K: the class loader's ten slow lines

- problem: the first array of each new length costs 112 ms, 51 % of the time in `replaceAll` and 18 % in the `Vector` search, `explorations/reviews/architecture-debt-2026-12-22/runtime.md:46-52`
- spec: none. `grep -rniE 'mangl|class ?loader|replaceAll' Specification --include=*.tex` prints four lines, each on a size's check at load and none on a name's spelling or on speed: `Specification/appendices/changes.tex:4621`, `:6960`, `:7568`, `:7601`
- precedent: the same file's plain replacements, `Naming.deDot` and `Naming.deDollar`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:440-452`; for the set, none in the tree (`grep -rn newKeySet ProjectFortress/src` finds this line alone)
- deviation: none from the patch on file, `explorations/compile-ladder/plan-43/patches/K-loader-lines.patch`
- historical: `ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java`

## 1. What changed and why

The goal: the loader gives each class the same name and the same bytes as before, and takes less time to make them.

One commit of code, `cfc2a73adc`, the patch applied by `git apply` with nothing added. Its changed lines equal the patch's: a `diff` of the `+` and `-` lines of both prints nothing.

- `Naming.mangleIdentifier` (`Naming.java:984-992`) replaces the nine characters that the JVM forbids or restricts in a name, `/ . ; $ < > [ ] :`, by nine calls of `String.replace`. Each was a `String.replaceAll`, which compiles its regular expression at every call.
- `InstantiatingClassloader.history` (`InstantiatingClassloader.java:110`), the names that the loader has begun to load, is a concurrent set. It was a `Vector`, which `contains` searches from its start at every load.

`ant compileAll`: `BUILD SUCCESSFUL`, 1 minute 41 seconds.

## 2. What shows the goal met

No Fortress program can observe the goal: names, classes and results stay the same, and only the time changes. So the rung has no new test and no failing run. Four things show the goal.

**The names.** A scratch class loads `Naming` twice, each time by a class loader of its own: once from the base build's classes and once from this tree's. `javap` shows nine calls of `replaceAll` in the base's method and none in this tree's. The class gives each name to both methods and compares the two answers. The names are the entry and class names of the one library's fourteen jars, their methods' and fields' names and descriptors, the names in their instructions, each of these demangled, and 54 made by hand: each of the nine characters alone, doubled, inside a word and after a backslash, all nine in one name, and the inputs of the unit tests. Its output:

    jars 14, class files 2309
    class names 3458, member names and descriptors 5843, names in instructions 11969, those demangled 14209, made by hand 54
    distinct names compared 17177, spelled otherwise by the base 15187, differing 0
    of the nine characters, in the jars' names: / . ; $ < > [ ] :
    nine: base \|\,\?\%\^\_\{\}\!   tree \|\,\?\%\^\_\{\}\!

"Spelled otherwise" counts the names that the base's method changes, so the check is not of names that pass through untouched.

**The classes.** The byte oracle on the merged patches, which the planner ran: no class differs because of this patch (`explorations/coordinator/CLIMB-BATCH-43.md:48`). Not run again.

**The time.** The program of `runtime.md`'s appendix (`:273-289`) at the lengths 1 to 200, one run each, one after the other. Both runs load the same jars, which this tree compiled; the base's code reads a private copy of them. The command is `FORTRESS_LIBRARY=one bin/fortress run ManySizes`, for the base through `explorations/coordinator/tools/old-fortress.sh`.

| | first time, 200 lengths | a length | second time | whole process |
|---|---|---|---|---|
| base `a45ec22ded` | 22.57 s | 113 ms | 0.015 s | 24.6 s |
| tree `cfc2a73adc` | 11.73 s | 59 ms | 0.011 s | 13.4 s |

The lines printed, name, sum of the sizes and nanoseconds, base first:

    lengths 1 to 200, first time 20100 22565832318
    lengths 1 to 200, first time 20100 11729617157

The machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-23 03:30:06, JDK 25.0.5.1, `FORTRESS_THREADS=1`, beside the batch's other workers: load 12.0 at the base's start and 11.2 at the tree's. The pair confirms the cause. It is no fine measurement.

**The tests that use the mechanism**, all on `cfc2a73adc`:

- `ant testOnly -DtestPattern=NamingJUTest`: `Tests run: 8, Failures: 0, Errors: 0`. `testMangle`, `testCat2` and `testCat3` assert `mangleIdentifier`'s answers.
- `ant testOnly -DtestPattern=NamingCzarJUTest`: `Tests run: 3, Failures: 0, Errors: 0`. `testNameMangling` asserts all nine characters in one name (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzarJUTest.java:75-85`).
- `OneLibraryComponents.test` through `junit.sh`, `FORTRESS_LIBRARY=one ONE_JVM=1`: `OK (14 tests)`.
- `FirstLoadThreadsRungG.test`, `SizeLoaderConditionCompiled.test` and `SizeLoaderConditionOperationsCompiled.test` through `junit.sh`, `ONE_JVM=1`: `OK (9 tests)`.
- The four-thread atomic runs, as the skill's `gate.md` gives them, because the change is at the class loader's first load: 24 programs, three runs each, 72 of 72 `PASS`. `FirstLoadThreadsRungG`, whose loop loads eight instances from parallel tasks, is among them.

`TopLevelEnvGenJUTest` also calls `mangleIdentifier`, and I ran it: `Tests run: 10, Failures: 0, Errors: 10`, each `FileNotFoundException` in `setUp`, before any name is mangled. The change is not the cause. The test reads files that only the ENVGEN phase writes, and no live phase order holds that phase (`explorations/coordinator/map/modules-and-phases.md:190`). The team excluded the class from every suite (`build.xml:1310`; `git show a874948ac:build.xml`, line 900). Its two inputs are among the 54 names made by hand above.

No whole suite ran, and no demo: the gate and the planner's run cover them.

## 3. The set under two threads

The section's line for the skeptic says that `loadClass` "holds a lock for each name, not one for all" (`CLIMB-BATCH-43.md:241`). On this tree it holds one for all. `getClassLoadingLock(name)` answers the loader itself for a loader that has not registered as parallel-capable, and no loader of the tree registers (`grep -rn registerAsParallelCapable ProjectFortress/src` prints nothing). A scratch class that asks the loader prints, on the base and on this tree alike:

    isRegisteredAsParallelCapable false; the lock of A is the loader true; of B true

`explorations/compile-ladder/rung-generic-runtime/REPORT.md:153-158` says so too, and why per-name locks were not taken.

The set is safe under either lock. The field has two uses, `contains` at `:261` and `add` at `:283`, both in `loadClassHoldingLock`, whose one caller, `loadClass`, holds the lock (`:252-254`). Today one thread at a time reaches them. If the loader ever registers, two threads with two names would reach them at once, and the concurrent set takes that as the `Vector` did: each call is atomic, and a name that one thread added is seen by a later `contains` of another. Nothing iterates over the field. No name was added twice before, since `add` follows a failed `contains` under the lock, so a set holds what the `Vector` held.

## 4. Where the fix belongs, and the other sites

The two places are where the time goes, by the profile (`runtime.md:50`). The language and the library have no part in it: both are Java of the run time.

Other sites of the same cost in the loader's code: two, both in `MethodInstantiater.java`, read and named by no profile; the patch holds neither. Line 280 turns `/` into `.` by `replaceAll("[/]", ".")`, only for an interface call whose owner is renamed to a plain class. Line 135 turns a leading `☃`, the void type `()` as a static argument, into the name of `FVoid` by `replaceFirst`, only for the descriptor of such an argument. `Naming.java:302` uses an expression that is compiled once. `FortressExecutable.java:72` and `FortressTaskRunnerGroup.java:46` match one letter of a setting, when a run starts.

The patch leaves `java.util.Vector`'s import without a use, and writes `java.util.Set` in full where the file imports it. The skeptic's trim, `e9eff7a9d8`, repairs both on the lines 26 and 110. No line moves, and the built implementation is the same byte for byte.

## 5. What was not run, and why

- **The checker count and the distance.** The section asks for neither, and the record says that no rung declares a count or has a stage as its test (`CLIMB-BATCH-43.md:42`). The stages run the compiler's phases up to the type check (FACTS F-111), and the one changed answer that a phase could read, a mangled name, is the same.
- **The interpreter's suite on the compiled path.** The change makes no program pass or fail that did not, so there is no list to try.
- **The old code beside the new**, beyond the size program and the names: nothing else differs to be seen.

## 6. Sentences of the specification made false

None. The four lines that the grep above prints say which sizes the loader refuses, which is unchanged. The rung closes no ledger row.

## 7. Points to report

- **The names compared:** 17,177 distinct names, and none differs. No name is spelled otherwise, so the reserved point is not reached.
- **The size program's seconds:** 22.57 s on the base and 11.73 s on this tree, for 200 first arrays.

## 8. Decisions, each with the ways not taken

- **The patch as it is on file, nothing added.** Not taken: to delete the unused import of `Vector`, and to change `MethodInstantiater.java:280` in the same way. The brief has the rung build nothing beyond the patch, and the skeptic compares the landed code with it.
- **One set of jars for both timed runs.** This tree compiled the one library and the program once, and the base's code ran on a private copy. So the two runs differ in the loader's code alone. Not taken: to compile the one library a second time with the base, 764 s of a 4 GB JVM at this load. The oracle shows the classes equal.
- **No new test.** Not taken: a unit test of the nine replacements. `NamingJUTest` and `NamingCzarJUTest` hold one already, and the second asserts all nine.
- **The atomic runs, all of them.** Not taken: `FirstLoadThreadsRungG` alone. The skill's `compiler.md` asks for the runs where a change is near the class loader's first load.
- **Neither stage run.** Section 5 gives the reason.

## 9. Defects and their homes

No new defect. The errors of `TopLevelEnvGenJUTest` are on record as an excluded test of a phase that is switched off (`explorations/coordinator/map/test-coverage.md:66`, `:275`). A name whose load failed stays in `history`, as R-417's notes and `runtime.md:185` say; the section leaves that for the next planning.

## 10. Left open

- Settled fix: `MethodInstantiater.java:280` can say `replace('/', '.')`, and `:135` can join `FVoid`'s name to the rest of the text in place of `replaceFirst`.
- Form: the batch record's sentence on the lock, `CLIMB-BATCH-43.md:241`, is false on the tree (section 3).
