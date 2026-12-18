# Rung E (`rung-compiled-entry-point`): the compiled entry point no longer taken from a program's own `main`

- problem: R-1493, the review of colliding JVM names, finding 2: its probe `explorations/reviews/jvm-name-collisions-2026-12-17/probes/generated-names/MainName.fss:4` prints its own `main`'s line under the prelude and dies before `run` under the one library (`explorations/reviews/jvm-name-collisions-2026-12-17/generated-names-verified.md:19-25`).
- spec: `Specification/basic/components/basic.tex:171-191` ("Execute": executing a component calls "the component's implementation of the `run` function").
- precedent: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/LibraryObjects.java:30-31` (a generated class's static method found by its whole descriptor), in the scan form of `ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:2015-2035` (declared methods keyed by name, parameters and return type).
- deviation: the lookup scans `getDeclaredMethods()` where the precedent calls `findStatic`, so that the call stays `Method.invoke` with its handlers (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java:55-63`); the specification's spelling `run(args: String...)` is untouched (none).
- historical: `ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java:96` (the team's file; the lookup is its `:65` at `a874948ac`).

One launch worked this rung. The worktree was seeded from `/home/user/fortress-base42` (exit 0); the branch is `wip/rung-compiled-entry-point`, cut from `cc98657cc4`.

## 1. What changed and why

The code generator writes into each executable component's class a `public static void main()`, descriptor `()V`, the springboard that makes the task pool and runs the component's `compute`, which calls `run` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:643-646`, `:707-765`). A program's own top-level `main(): ()` compiles to a second static method of that name and no parameters, `public static FVoid main()`. `MainWrapper.main` found the start by name and parameters alone, `cl.getDeclaredMethod("main")` (`MainWrapper.java:96` at the base), which may return either: on the base, the program's `main` ran in place of `run`, under the one library outside any task, where its `println` died.

Now `MainWrapper.main` takes the class's static `main` with no parameters and a `void` result, the springboard's descriptor `()V`, through a new private method `springboard` (`MainWrapper.java:48-63`, called at `:113`). A compiled Fortress function always returns an object (`FVoid` for `()`), so no program's function has that descriptor. The springboard keeps its name, `CodeGen.generateMainMethod` is untouched, and no class file changes. Commit `f66e759b36`.

`javap -p -cp default_repository/caches-one/bytecode_cache/MainName.jar MainName`, on this code:

    public static void main();
    public void compute();
    public static com.sun.fortress.compiler.runtimeValues.FVoid main();
    public static com.sun.fortress.compiler.runtimeValues.FVoid run();

## 2. The test, failing on the base and passing after

`ProjectFortress/one_library_tests/OwnMainBesideRun.fss` and `.test` (link, run, `run_out_contains=PASS`, `run_out_does_not_contain=own main ran`): a top-level `main(): ()` that prints `own main ran`, beside `run(): ()` that prints `PASS`.

On the base's code (the seeded build, before the edit was built), the call echoed:

    Expected failure: fortress junit reports FAILURES!!! for OwnMainBesideRun.test: its link passes, and its run fails, exiting non-zero before run prints PASS, with 'ClassCastException: class java.lang.Thread cannot be cast to class ...FortressTaskRunner' from MainWrapper.main, since the lookup takes the program's own main

`FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh ownmain-base ProjectFortress/one_library_tests OwnMainBesideRun.test` (2026-12-18T17:07:16Z, tree `cc98657cc4`):

    . link ProjectFortress/one_library_tests/OwnMainBesideRun  OK (time = 4540ms)
    java.lang.ClassCastException: class java.lang.Thread cannot be cast to class com.sun.fortress.runtimeSystem.FortressTaskRunner (java.lang.Thread is in module java.base of loader 'bootstrap'; ...
    Failed to satisfy run_out_contains; expected
    FAILURES!!!
    Tests run: 2,  Failures: 1,  Errors: 0

After the edit and `ant compileAll` (which emptied both caches folders), `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh ownmain-edit ProjectFortress/one_library_tests OneLibraryComponents.test OwnMainBesideRun.test` (2026-12-18T17:09:22Z, the edit uncommitted, committed unchanged as `f66e759b36`):

    . link ProjectFortress/one_library_tests/OwnMainBesideRun  OK (time = 2453ms)
    . run ProjectFortress/one_library_tests/OwnMainBesideRun (942ms) PASS
    OK (16 tests)

The three questions of the section's check: it catches a program's own `main` run in place of `run`, or the run dying before `run`; nothing that runs declares a top-level `main` (the grep of section 6); one program on the one library is the smallest thing that does. No prelude twin and no walk test, as the section says.

## 3. Where the fix belongs, and the precedent search

The run time's entry, `MainWrapper.main`, at its lookup: the code generator's springboard is right, and only the reader confuses it with a program's function (`explorations/coordinator/map/modules-and-phases.md:423`, B.11). The team's lookup is the same line at `a874948ac` (`MainWrapper.java:65` there); no commit repaired a lookup by name before, so no precedent repaired this defect. Other reflective lookups in the file: one, `executable.getMethod("initializeInRootTask", String[].class, ClassLoader.class)` (`MainWrapper.java:34`), on a Java class of the run time where no program can add a method, so not the same defect. The precedent for a lookup by the whole descriptor is the revival's `LibraryObjects.factory` (`LibraryObjects.java:30-31`), `MethodHandles.publicLookup().findStatic(..., "make", MethodType.methodType(payload, value))`; the scan form is `InstantiatingClassloader.java:2015-2035`.

The ways Java offers, and the choice (decision 1, section 9): `getDeclaredMethod` by name and parameters (the defect); `getDeclaredMethods()` filtered by name, parameter count, `void` result and `static` (taken); `MethodHandles.publicLookup().findStatic(cl, "main", MethodType.methodType(void.class))`; reading the class file with ASM; and the springboard renamed with a character that no identifier holds (fork X13's fall-back).

## 4. What the specification settles

An executable component's execution calls its `run` (`Specification/basic/components/basic.tex:171-191`); both `Executable` apis declare `run(): ()` (`Library/Executable.fsi:16`, `CompilerLibrary/Executable.fsi:16`), the team's later word (P-26). `main` is no reserved word: `ProjectFortress/src/com/sun/fortress/parser/Keyword.rats` and `Specification/fortress/keywords.pl` hold no `main` (`grep -n '"main"\|\bmain\b'` on both printed nothing). So a top-level `main()` is a valid program's plain function, and `run` runs; walk already prints `run`.

## 5. Programs run old against new

The base's results are the review's, cited, not run again: `MainName` and `MainNameLast` print `the program's main` under the prelude and die with the `ClassCastException` under the one library (`generated-names-verified.md:21-22`). On this code (`f66e759b36`'s source, `FORTRESS_THREADS=1`), copies under `tmp/`, `timeout -k 5 120 bin/fortress compile X.fss`, then `bin/fortress run X`:

    == prelude MainName       compile rc=0   run   run rc=0
    == prelude MainNameLast   compile rc=0   run   run rc=0
    == one library MainName   compile rc=0   run   run rc=0
    == one library MainNameLast compile rc=0 run   run rc=0
    == walk MainName          run   walk rc=0
    == walk MainNameLast      run   walk rc=0

(each line condensed from the run's three lines: the compile's exit, the program's one line of output, `run`, and the run's exit). The test ran at four threads through the harness, the probes at one.

## 6. Reach

`grep -rnE '^\s*main\s*(\[\\.*\\\])?\s*\(' --include=*.fss --include=*.fsi ProjectFortress Library CompilerLibrary explorations/run-c4/src explorations/apl/mg explorations/run-c5/fable` prints only `ProjectFortress/one_library_tests/OwnMainBesideRun.fss:5`. So no program of the tracks, of `ProjectFortress/tests/` or of the model programs declares a top-level `main`, and no listed program's run changes: every executable component's class has one `()V` `main`, the springboard, which both lookups find alike where the program declares no `main`.

Callers of the springboard by its name: `grep -rn '"main"' ProjectFortress/src ProjectFortress/src-one bin` prints `CodeGen.java:724` (the writer) and `MainWrapper.java:57` (the one reader). The launch scripts `bin/run:41`, `bin/runOpt:50`, `bin/runCollect:39`, `bin/runOptCollect:48`, `bin/comp/frun:72` and `bin/fortress.bat:15` start `MainWrapper` and name no method. `MainWrapper` has no copy under `ProjectFortress/src-one`.

One run changes beyond a program that declares both functions (the skeptic's run): `fortress run` of a component that does not export `Executable`, and so has no springboard (`CodeGen.java:643-646`), but declares its own top-level `main()`, ran that `main` on the base and now stops after the classes are initialized and before any function runs, with `java.lang.NoSuchMethodException: X.main()V` and exit 1. Only a component that exports `Executable` is executable (`Specification/basic/components/basic.tex`, "Execute"), so the stop is right; no program of the tracks runs such a component (the grep above finds no top-level `main`). The program `SkNoExec`, which exports an api of its own that declares `main(): ()`, by `bin/fortress compile SkNoExec.fss` then `bin/fortress run SkNoExec` (prelude): on the base, `own main ran`, rc=0; on `f66e759b36`, `java.lang.NoSuchMethodException: SkNoExec.main()V` from `MainWrapper.springboard(MainWrapper.java:62)`, rc=1.

Names added: `OwnMainBesideRun` occurs nowhere else in `ProjectFortress`, `Library` or `explorations/compile-ladder/gate`; the Java method `springboard` is private to `MainWrapper`, and the word elsewhere is only in comments of `CodeGen.java` and `OverloadSet.java` about `DefaultTraitMethods` classes.

## 7. Stages, suites and runs not taken

- The checker count and the distance: none, as the section says ("your edit is in the run time"). Files, for STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java`, `ProjectFortress/one_library_tests/OwnMainBesideRun.fss`, `ProjectFortress/one_library_tests/OwnMainBesideRun.test`, and this folder's `REPORT.md` and `record.md`. Neither stage reaches `MainWrapper`: they run the compiled checker over the library, and `MainWrapper` runs only under `fortress run` (`bin/run:41`).
- Whole suites: none; an edit of the run time takes its own tests (`tests-running.md`, "When to run a whole suite"), and the gate runs the tracks.
- The four-thread atomic runs: not run. The change is not near transactions or top-level mutable state, and the lookup runs after `initializeInRootTask` has loaded and initialized the program's classes (`MainWrapper.java:112-113`); the gate's step 6 runs them on the merged tree.
- The interpreter's suite on the compiled path: no list. Only a program with its own top-level `main` can change, and `ProjectFortress/tests/` holds none (section 6's grep).

## 8. Sentences made false

Specification: none. `grep -rn '~1493' Specification --include=*.tex` printed nothing (exit 1), and `grep -rn -i 'MainWrapper\|springboard\|getDeclaredMethod' Specification Documentation` nothing. `basic/components/basic.tex:171-191` writes `run(args: String...)`, which both apis drop; this change does not touch that sentence.

Record, narrowed rather than false, for the gather: `explorations/coordinator/map/modules-and-phases.md:423`, "Then it invokes the named class's no-argument `main` (`:96-98`)", and `explorations/coordinator/map/compile-path-walkthrough.md:537-539`, "Then it invokes the named class's no-argument `main`": where a program declares `main()`, the class has two; it now invokes the static `main` of descriptor `()V` (`MainWrapper.java:55-63`, `:113-115`). F-348 ("A compiled program initializes the class of every component that it uses before `run` ...") stays true: its source `MainWrapper.main` still initializes the classes first. R-1493's notes describe the lookup by name, and the row closes.

## 9. Decisions

1. **The lookup: `getDeclaredMethods()` filtered by the name `main`, no parameters, a `void` result and `static`** (`MainWrapper.java:55-63`), the form of fork X13. Ways not taken: `MethodHandles.publicLookup().findStatic(cl, "main", MethodType.methodType(void.class))`, the form of `LibraryObjects.java:30-31`, which changes the call from `Method.invoke` to a method handle's, whose throw is not wrapped in an `InvocationTargetException`; the handler that prints an uncaught exception's report (`MainWrapper.java:140-143`; the report that `one_library_tests/OneLibraryUncaughtRaise.test` checks with `run_err_contains`) would then need rewriting; reading the class file with ASM, which nothing needs; the springboard renamed with a character that no identifier holds, X13's fall-back, which changes every component class and two files and is needed only where the descriptor cannot single the springboard out, which it does; a top-level `main` refused, which refuses a valid program (section 4). The filter keeps `static`, which `m.invoke(null)` needs. If no method matches, it throws `NoSuchMethodException`, which the existing handler at `:128-131` prints, as before.
2. **A private method of its own, not lines inside `main`**: it names what is looked up. Way not taken: the loop inline at `:113`.
3. **The test in a file of its own, `OwnMainBesideRun`, with `link`**: `one_library_tests/` holds no family of entry-point tests (no test there names `main`, a program's arguments or `MainWrapper`); `OneLibraryRunHello` is the minimal program's run, whose own case, "a program of one println", a second function would change. The keys are the section's. Way not taken: the case added to `OneLibraryRunHello`.
4. **No stages, no suites, no atomic runs, no suite-compiled list** (section 7), each by the section or the skill's rule with the evidence given there.
5. **The probes on this code only**, the base's results cited from the review (the brief: a result of the base's code that the briefing gives is the before).

## 10. Points to report

- The test, failing on the base with its expected failure echoed, and passing after: section 2.
- The lookup as made, `MainWrapper.java:55-63`, called at `:113`; the springboard's name `main` kept (`CodeGen.java:724-725` unchanged).
- The drift check's places: the one place that chooses the method that starts a program is `MainWrapper.springboard` (`MainWrapper.java:55-63`), by name and whole descriptor; the code generator writes that method (`CodeGen.java:724-725`) and its `compute` calls `run` by name and descriptor `()FVoid` (`CodeGen.java:758-759`); the five launch scripts of section 6 name no method. No second place chooses by name. The name `main` and the descriptor `()V` are written as literals in the writer and the reader alike, with no shared constant; a constant would edit `generateMainMethod`, which the section keeps out of this rung.
- Open rows that cite a file edited, beyond the section's: none. `ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java` prints R-1493 only; the test files are new.
- The files edited, for STAGE_BLIND: section 7; none beyond those the section names.

## 11. Defects

- R-1493: home 1, repaired by this change, its plain gated test `one_library_tests/OwnMainBesideRun`. The gather closes it at `f66e759b36`.
- No other defect measured.

## 12. For FACTS

**A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard that the code generator writes, which calls `run`; a program's own top-level `main()` is a plain function.** Limits: the springboard is written only into a component that exports `Executable` (`CodeGen.java:643-646`), so `fortress run` of any other component stops with `NoSuchMethodException`, also where it declares its own `main()` (section 6); `MainWrapper.main` finds it by name, no parameters, `void` result and `static` (`MainWrapper.java:55-63`), after initializing the program's classes (F-348); a program's `main()` compiles to `static FVoid main()` beside it (section 1's `javap`). The choice a later worker would get wrong: a lookup of the start by name and parameters alone, or a rename of the springboard to dodge it; no compiled Fortress function has a `void` result. Test: `one_library_tests/OwnMainBesideRun`. Detail: this report, sections 1 and 2.

## 13. Commands and rules for the skills

Commands: none worked out beyond the skill's. Rules: none.
