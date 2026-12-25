# Rung C: what names a kept result, the classes of a deleted source, and the last step out of one folder

Climb batch 45, run 1. Four steps, each a commit: `198298898c` (1), `dfb302d60c` with `21de304a44`, which moves its test's walk into a JVM of its own (2), `c115c4fed8` (3), `0c0ed6322a` (4). The skeptic's repairs are `f6d8db61dc` (2) and `8e8f9cb446` (3). Source of all four: P-211, an incremental build is right by design, and the store's own rule, that the name of a kept result covers all that it was made from (`explorations/reviews/component-store-design-2026-12-23/NOTES.md`, section 5). The specification has one passage near them: a compiled program becomes "a component, which is stored in a hidden persistent cache maintained by the implementation, called a fortress. Typically, a single fortress holds all the components of a user" (`Specification/preliminaries/overview.tex:90-93`). Step 4 now runs the suite so. On what the cache's entries are named by it says nothing. `grep -rn 'cache' Specification/basic Specification/preliminaries Specification/appendices` finds only that text, its entry in `appendices/changes.tex`, and matrix unpasting.

## 1. The switches in the name of a kept result

**What was wrong.** `Shell.settings()` listed the twelve switches of `CompileProperties` by hand. Three kinds of switch were in no name: the checker's memories (`fortress.analyzer.*`, fourteen of them, and `fortress.schema.subtype.cache`), `fortress.disable.contravariance`, and the three that give the written trees their form (`fortress.astio.astgenserialization`, `.indent`, `.fieldlabels`).

**What stands there now.** `repository/ProjectProperties.java` holds two lists: `SWITCHES_OF_AN_ENTRY`, the 30 that can change what is kept, and `OTHER_SWITCHES`, the 11 that change nothing kept. `getBoolean`, by which every reader reads a switch, answers only for a switch of one of the two, and else stops with an error that says where the switch goes. So a new switch cannot be left out by oversight. `switchesSet()` gives each switch of the first list that is set, with its value, and `Shell.settings()` puts it behind the switches that the command itself has on. Those it takes from all fields of `CompileProperties`, and no longer from a second list. A name with no switch set is as before but for the spelling of the twelve.

**Not in the names,** each since it changes nothing that is kept: `fortress.bytecode.list` (each written instruction also goes to a listing), `fortress.bytecode.verify` (a class is verified beside its writing), `fortress.log.classloads`, `fortress.debug.analyzer.subtype`, `fortress.debug.method.tagging` and `fortress.debug.overloaded.methods` (they print), `fortress.test.leaks` and `fortress.test.compiled.environments` (walk's run reads them), `fortress.junit.reset`, `fortress.junit.verbose` and `fortress.unittests.noopt` (the test harness). For the six that a compile reads I compiled `compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled.fss` once as it is and once with each switch turned, its entries deleted in between: `jarcmp.py` gives each time `TOTAL jars 1, entries 31, classes 22, jars differing 0`.

**Why the values are read where they are set, and not resolved.** The name holds a switch only where a property, a variable of the environment or a configuration file sets it. A switch that is set to its own default so gives a name of its own, and one compile more. The other way was to put each default into the list as well, or an `enum` that the readers name. The second is the stricter: the compiler would find a forgotten switch and not the first run. It would edit seventeen lines in `TypeAnalyzer.scala`, `TypeSchemaAnalyzer.scala`, `TraitTable.scala` and `OverloadingChecker.scala`, which rung D edits in this run.

**The test, before.** `ComponentStoreJUTest`, three methods, run over the base's build (the test classes compiled apart, first on the class path):

    Expected failure: three tests of ComponentStoreJUTest fail, testACheckWithASwitchTurnedDoesItsWork (expected 2 trees, was 1), testACompileWithASwitchTurnedGivesItsOwnAnswer (the compile alone is refused, exit 1, after another one it exits 0), testASwitchThatNoListHoldsIsRefused (the switch is read); all others pass
    1) testACheckWithASwitchTurnedDoesItsWork: the trees after a typecheck without fortress.analyzer.answers.cache, round 0 expected:<2> but was:<1>
    2) testACompileWithASwitchTurnedGivesItsOwnAnswer: ... expected:<1 Exception in thread "main" com.sun.fortress.exceptions.CompilerError: non-in... but was:<0 >
    3) testASwitchThatNoListHoldsIsRefused: a switch that no list of ProjectProperties holds is read
    Tests run: 29,  Failures: 3,  Errors: 0

**After,** on the change: `OK (29 tests)`.

### Point to report: a switch that was in no name and changes a result

`fortress.disable.contravariance`, true by default. For `which[\T extends Shape\](f: T -> ZZ32): String` beside `which(f: Any): String`, called with a value typed `Any`, on the base's code (`old-fortress.sh`, one private caches folder):

| command | exit | then `fortress run` |
|---|---|---|
| `compile` | 0 | `a T -> ZZ32` |
| `compile` with `-Dfortress.disable.contravariance=false`, after it | 0 | `a T -> ZZ32`, the first one's code |
| the same with the program's entries deleted | 1, `CompilerError: non-invariant inference with contravariance not implemented` (`OverloadSet.java:1957`) | no code |

So the second compile said that the program compiles with the switch, and it does not. After the change the second gives what the third gives (`testACompileWithASwitchTurnedGivesItsOwnAnswer`). For a declaration without static parameters the switch changed no class (`jarcmp.py` on eight classes, none differs).

The forms of the trees change no answer, but they show too. On the base, after one compile with `-Dfortress.astio.astgenserialization=true` the caches folder holds trees in the other form under the usual names, and the next command without the switch prints `java.lang.ClassNotFoundException: com.sun.fortress.nodes.:` with its trace, and makes them again. After the change each form has names of its own, and nothing is printed.

The switches of the checker's memories change no answer by design (`explorations/reviews/batch-44-review.md`, section 2); I did not measure it. With them in no name, a check with one turned off checked nothing, which is what the test shows.

## 2. Walk's names without a folder

**What was wrong.** `compiler/WellKnownNames.java` gave three names that hold the whole path of the source: a binding written `_` (`*underscore_/home/user/.../X.fss:6:3`), a tuple of names (`*tuple_...`), and, beyond the two of the record, an object expression (`*objectexpr_ObjectExpr at /home/.../X.fss:7.7`). A tree in the caches names the files of its checkout by their place in it, so an entry of `Library/RangeInternals.fss` differed from checkout to checkout by these names alone.

**What stands there now.** The three go through one function, `place`: the file's name, the line and the column, as `*underscore_X.fss:6:3`, which is what follows the last slash of the node's place. `NodeFactory.terseSpan`, which the record names, takes off the checkout's folder alone: a program outside the checkout keeps its path, and one inside keeps `_/ProjectFortress/tests/`. The first form went through `Naming.withoutFolders`, and in a folder whose name holds a comma or a brace the names kept the whole path (`SKEPTIC.md`, finding 1). A name that the compiled path makes from a place had the same fault, and `NodeFactory.uaName` no longer writes these signs (finding 2 there).

**Can two of them be the same in one component?** No more than before. A component's nodes come from its own file, where line and column part them, or from a grammar's `.fsi`, which another ending parts from the component's `.fss`. Two grammars of one file name in two folders cannot both be imported, since the source path finds the first. Nothing reads such a name back: `grep -rn '\*objectexpr\|\*tuple_\|\*underscore' ProjectFortress/src` finds `WellKnownNames` and the test alone.

**The test,** `SiblingFolderJUTest.testTheNamesThatWalkGivesHoldNoFolder`: walk runs one source, with the three constructs, in a folder of the checkout and in one beside it, both with a comma and braces in their names, and the two kept trees are the same line for line once each has its own place replaced.

    Expected failure: SiblingFolderJUTest.testTheNamesThatWalkGivesHoldNoFolder, a line of the program's tree with a name that holds the folder in the tree's folder and another beside it
    line 45 of the program's tree in the tree's folder and beside it expected:<.../home/user/fortress-what-names-a-kept-result/ProjectFortress/SiblingFolderJUTest-100572660772124...> but was:<...FOLDER...>
    Tests run: 2,  Failures: 1,  Errors: 0

**After:** `OK (2 tests)`. Through ant on the last build (`ant testOnly -DtestPattern=SiblingFolderJUTest`): both methods `OK`, `BUILD SUCCESSFUL`. The gated programs that hold the constructs, by a search of `ProjectFortress/tests/` for `_ =`, a tuple of names bound, and an object expression as a value: 91 programs, one call of `harness-one.sh`, `OK (91 tests)`. None was left out. The compiled path makes none of the three names.

## 3. The classes of a source that is gone

**What was wrong.** Neither javac nor scalac removes a class file, and no step of the build did. Shown on this tree with three probe sources, since deleted: `useful/SweepProbeGone.java` with an inner class, `tools/SweepProbeUser.java`, which calls it, and `scala_src/useful/SweepProbeS.scala` with two objects.

| step | under the old `build.xml` | under the new one |
|---|---|---|
| `SweepProbeGone.java` deleted, then `ant compileAll` | `BUILD SUCCESSFUL`, its two classes stay, and `SweepProbeUser.java`, which still uses the deleted class, passes | its two classes and the user's go, and the build stops: `SweepProbeUser.java:3: error: cannot find symbol` |
| the second object taken out of `SweepProbeS.scala` | its two classes stay | they go; `SweepProbeS`'s two stay |
| a function taken out of a Scala object, which a Java source still calls | not run; under the worker's commit `BUILD SUCCESSFUL`, and the caller dies: `NoSuchMethodError` | the build stops: `ProbeUserA.java:4: error: cannot find symbol` |
| all three sources deleted | not run | `BUILD SUCCESSFUL`, no class of theirs is left |

**What stands there now.** `useful/BuildSweep.java`, a program of one function, which `build.xml` runs in the target `compileCommon`. It reads the `SourceFile` attribute of every class of `build` and `build-one` and removes

- each class whose source is gone: no file of that name in the folder of the class's package, and none elsewhere that says it is in that package (one Scala source lies so, `unit_tests/EmptyCompilerInvocationJUTest.scala`);
- each class older than its source, which that source may no longer declare. The compilers make the others of the source again;
- each class made from a source that uses a class of these two kinds, so that the source is compiled again, and refused where what it uses is gone. The worker's commit did so for the first kind alone: a Java source that used what an edited Scala source no longer declares was not compiled again, and the build passed (`SKEPTIC.md`, finding 3).

**Four choices that the record leaves, or that I took otherwise than it says:**

- *Before the compiles, not after them.* After them, a source that still uses the deleted class has already compiled against it, and the build says that all is well: that is the second half of what R-1680 says and F-623 had only read. The program itself is compiled first and alone; that costs a javac once, after an edit of it.
- *The second kind.* The record speaks of deleted sources. The probe's `SweepProbeDropped` showed the same fault for an edited one, and one condition mends it. Ant's `depend` already removes most such classes for Java, and the classes that use them, and none for Scala.
- *After `depend`, not before it.* `depend` takes a source without a class for an edited one, and removes all that rests on it, at any depth. Before it, the sweep of an edited `STypesUtil.scala` had 1,687 Java sources compiled again; after it, the 7 that use its classes.
- *Only where the sources or the build differ from the last successful build's* (`sources.unchanged`, which the build knows already). Where they do not, nothing can be gone.

**Its cost:** 1.3 s in ant's own JVM at a load of 22 on 4 CPUs, by ant's `ProfileLogger` (`java: finished ... (1315)`), in a build that took 6 minutes there. By itself, over a copy of the build, it takes 0.8 s of processor time where nothing goes and 1.9 s where 2,880 of the 4,255 classes go, the JVM's start in both. A build with nothing changed does not run it.

**The test,** `BuildSweepJUTest`, over the one function, on class files that it writes: `OK (6 tests)`. It asserts the record's two cases, a source moved to another package, a Scala source outside its package's folder, the user of a class that is gone, and an edited Scala source with a Java user. No Fortress program can observe the goal; the table shows the build itself.

## 4. The gate's last step out of one folder

**What stands there now.** `tools/suite-compiled/`: all programs of a library are compiled into one caches folder, a copy of the library's, and run out of it. `CompileSuite.java` loses the scan of the folder before and after each program, and the move. `run.sh` no longer starts a new JVM on a new copy, nor gives each of the two runners a copy of its own, and no longer rewrites the driver's prune line. In the driver, `explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh`, `take_compiled` no longer copies a program's files in, and `prune_cache` does nothing for step 7. The README says why: the name of an entry holds the hash of all that it was made from.

One filter stays, with a true reason in the place of the old one: `one_library` still leaves the onelibrary track's own programs out of its copy, since the driver takes the jars of that copy for the library's when it asks which program has to be linked (`unbuilt_components`).

**What shows it:** the whole list on this tree, `run.sh explorations/compile-ladder/gate/suite-compiled.tsv - <work> <out>`:

    COMPILES	prelude	2 programs in 24 s, 1 JVM(s), at most 309 MiB
    COMPILES	one	531 programs in 277 s, 1 JVM(s), at most 1006 MiB
    LISTED	533	PASS 533	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    real	30m16.095s
    EXIT=0

The list is the last landed gate's own, line for line. Each of the 533 verdicts, with its reason, equals the one of `explorations/compile-ladder/climb-batch-44b/gate/suite-compiled/verdicts.tsv`. The 29 other rows there are that batch's candidates, which this run did not try. The load was 8 to 14 beside the batch's other workers. Eleven programs were linked and ran again, in the same folder.

`test_library.py`: `problems: 0`. `test_judge.py`: `0 problem(s)`. `step7-again.py`, which runs `run.sh` on a few programs after a repair, reads nothing that changed: it copies `<library>/root/pristine`, which stays.

**What the one folder costs.** `bin/run_classpath` puts `bytecode_cache/*` before the tool's own classes, so a run opens every jar of the folder. With 477 entries there, a run of `tests/AfterTypeChecking.fss` took 1.10 to 1.34 s of processor time, and 0.84 to 0.93 s with 15 (three pairs, one after another). Every user with many programs in one folder pays that too, but not for a linked program, whose class path holds its own parts alone. Not changed here; see "Defects".

**Point to report:** no program of step 7 changes its verdict without the move.

## The other places that empty a folder

From `explorations/reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md`, section 6. The move of step 7 is gone. Left:

| place | why it is left |
|---|---|
| the base build at a batch's start; `library-build.sh --from-nothing` | they are there to be compared with |
| `build.xml`, `checkCaches`, `stampCache` and `cleanCache` | `fortress run` compares nothing, and would join the jars of two builds. They wait for the check at `run` (the design's section 7). The record keeps them from this rung |
| `build.xml`, the test targets (`${test.caches}`); the reset in `CompilerJUTest`, `LibraryJUTest` and `OneLibraryJUTest` | walk refuses some pairs of operators only on the run that analyses them (R-342), so a kept entry would turn a refusal test. For the compiled tracks no reason is known any more; nobody has run them over kept folders, and the record gives this rung `compileAll` alone |
| `rung-inference-walk/harness-one.sh` | its scratch folder. It keeps its caches already |
| `merged-tests/junit.sh`, `clean` | a test's own old entries: the same case as the tracks' |
| `distance/run.sh`, `run-demos.sh`, `mg-compiled.sh` | folders of their own for each run. The distance runs a changed checker over the stock build's stamp, so its entries must not mix with others |
| the driver's own `prune_cache`, outside step 7 | the lane's first program, which the step compiles before the list, goes out of the library's copy. No other tool calls the driver |
| `seed-worktree.sh` | a copy into a new tree |

## Sentences of the specification made false

None.

## Defects

- R-1680 closes (step 3).
- **Found and mended here:** the classes that an edited Scala source no longer declares stayed in the build (the table of step 3), and the Java classes that used them; the object expression's name with its folder (step 2); on the compiled path, the names made from a place in a folder with a comma or a brace in its name.
- **Found and not mended:** a compiled run costs more with each program in the caches folder (above): `bin/run_classpath`. It is a cost, not a wrong result, so it has no row; `record.md` hands it over as a fact.
- **R-851:** its notes name the pair that would settle it. I ran it on the base: `which(f: Shape -> ZZ32)`, `which(f: Circle -> ZZ32)` and `which(f: Any)`, called with a value typed `Any` that holds a `Shape -> ZZ32` and then a `Circle -> ZZ32`. Both paths print `Shape -> ZZ32` and `Circle -> ZZ32`, and a `Shape -> ZZ32` alone fits `which(f: Circle -> ZZ32)` on both. So the dispatch counts contravariance where the arrow type holds no static parameter. Where it holds one, it does not: `which[\T extends Shape\](f: T -> ZZ32, b: Box[\T\])` beside `which(f: Any, b: Any)`, called with a `Shape -> ZZ32` and a `Box[\Circle\]`, runs the first under walk and the second compiled. `Specification/basic/types-vals-vars.tex`, "Arrow Types", settles it. So it has an expected failure now, `compiler_tests/XXXArrowDomainInferenceCompiled` with `ArrowDomainInferenceCompiledLink`, and `record.md` has the row's new line. Its two runs through the harness: as it is, `REACHED`, `FAIL:  2 =/= 1; a Shape -> ZZ32 beside a Box[\Circle\]`, `Saw expected failure (Exit code != 0)`, `OK (2 tests)`; with today's answer asserted, `Did not see expected failure`, `Failures: 1`.

## Decisions

1. The lists in `ProjectProperties`, asked by `getBoolean`; not an `enum` that every reader names. Decided by the files that rung D edits in this run, and by the record's "by one list that the readers of the switches use too".
2. A switch is in the name where it is set, whatever its value; the default is not in the list. Decided by one place for each default: the reader.
3. The forms of the written trees are in the list, though the record names the checker and the code generator alone. Decided by the store's rule.
4. What follows the last slash of the place, not `NodeFactory.terseSpan`, and the object expression's name with the two others. Decided by "the file's name and no folder".
5. The sweep before the compiles, with the edited sources and what uses them, where the sources changed. The reasons are in section 3. No decision of the curator covers them beyond P-211.
6. The walk of `SiblingFolderJUTest` runs in a JVM of its own, since a walk before a compile against the prelude breaks that compile in one JVM (F-632).

## Rules for the skills

- `build-and-caches.md`, "Two layers of code", the bullet on a deleted or renamed source, is false now: `ant compileAll` removes its classes and compiles again what used them. `ant clean` is not needed.
- `compiler.md`, "Testing an edit here", first bullet: "nor every `-D` switch" is false for the switches of the compiler and of walk. A class put before the build's is still in no name.
- A new switch of the compiler, the checker or walk goes into one of the two lists of `ProjectProperties`.
