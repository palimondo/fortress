# Rung C (`rung-what-names-a-kept-result`): record lines for the gather

Written by the rung worker of climb batch 45, corrected by its skeptic. `<C1>` to `<C4>` stand for the landed commits of the four steps: the switches in the names, walk's names, the build's sweep, step 7's one folder. `<S2>` is the skeptic's fix of the names on the compiled path.

## FACTS

**F-589,** two changes after `<C1>`:

- Its words "the stamp of the built implementation; the settings;" become: "the stamp of the built implementation; the settings, which are the switches that the command has on (`Shell.settings`) and each switch that is set and can change what is kept, with its value (`ProjectProperties.switchesSet`);".
- Its limit "and the checker's switches, the properties `fortress.analyzer.*`, are in no name, so a program that passed a check with one setting is found, not checked, with the other (observed for ...)" is false: strike it. In its place: "`ProjectProperties.getBoolean` answers only for a switch of one of two lists, `SWITCHES_OF_AN_ENTRY`, which are in the names, and `OTHER_SWITCHES`, which change nothing kept, so a new switch stops its first reader until it stands in one. A switch that is set to its own default makes a name of its own, and one compile more. The switches that only print, as `fortress.bytecode.list`, are in no name, so a compile that finds its entry prints nothing with them." Tests: add `ComponentStoreJUTest.testACheckWithASwitchTurnedDoesItsWork`, `testACompileWithASwitchTurnedGivesItsOwnAnswer`, `testASwitchThatNoListHoldsIsRefused`. Detail: `compile-ladder/rung-what-names-a-kept-result/REPORT.md`, "1. The switches in the name of a kept result".

**F-623,** the whole entry is false after `<C3>`. Its new text:

- **`ant compileAll` removes the classes of each deleted or edited source before it compiles, and compiles again each source that uses one of them, so that a build after a deletion or an edit says what a build from nothing says.** A Java source that uses what an edited Scala source no longer declares is so refused. `useful/BuildSweep.java`, run by `build.xml` in the target `compileCommon`, reads the `SourceFile` attribute of every class of `ProjectFortress/build` and `build-one`. It runs after ant's `depend`, which knows Java sources alone and takes out all that rests on an edited one, at any depth; before it, an edited Scala source would have most Java sources compiled again. It runs only where the sources or the build differ from the last successful build's. Before it, a source that still used a deleted class compiled: observed. Limits: a class that uses only a constant of the deleted class holds no trace of it, since javac writes the constant's value (read, no run shows it); a Java class that uses a member of an edited Scala class through a Java class below it does not name the Scala class, and is not compiled again (read; only `WalkerJUTest`'s two anonymous classes stand below a Scala one); a generated source that nothing generates any more is a source that is there. The choice a later worker would get wrong: a step that puts class files into `build` whose `SourceFile` names no source under `src`; the next build removes them. Tests: `useful/BuildSweepJUTest`. Detail: `compile-ladder/rung-what-names-a-kept-result/REPORT.md`, "3. The classes of a source that is gone".

**F-97,** after `<C4>`, its sentence on the compiles gains: "All programs of a library are compiled into one caches folder, a copy of the library's, and run out of it; nothing is taken out between two (P-211)." Its last list count: 533 programs passed so on `0c0ed6322a`, 531 under the one library and 2 under the prelude, 277 s for the 531 compiles and 30 min for the step at a load of 8 to 14 beside twelve other workers.

**New entry, under "The harness and the gate":**

- **A name that walk makes from a declaration's place holds the file's name, the line and the column, and no folder.** It holds for a binding written `_` (`*underscore_X.fss:6:3`), a tuple of names bound (`*tuple_...`) and an object expression (`*objectexpr_...`), so that walk's kept tree of one source is the same in two checkouts, and elsewhere the same but for the place in its spans and in its declarations' own names (`NodeFactory.uaName`). `compiler/WellKnownNames.java`, `place`. The choice a later worker would get wrong: a new generated name from `at()` or `toString()`, which hold the whole path. Test: `SiblingFolderJUTest.testTheNamesThatWalkGivesHoldNoFolder`. Detail: `compile-ladder/rung-what-names-a-kept-result/REPORT.md`, "2. Walk's names without a folder".

**New entry, under "The harness and the gate":**

- **A compiled run costs more with each jar in its caches folder, since `bin/run_classpath` puts `bytecode_cache/*` before the tool's own classes, and the JVM asks each jar for each class that it loads.** Measured on `0c0ed6322a`: `fortress run AfterTypeChecking` took 0.84 to 0.93 s of processor time from a folder of 15 entries and 1.10 to 1.34 s from one of 477, three pairs in turn on the same machine. A linked program's class path holds the jars of its own parts, `X.parts/*`, in their place (read), so `fortress link` avoids the cost. The jars stand first since `ProjectFortress/build/fortress/` holds the bootstrap stubs of the same names (read). The choice a later worker would get wrong: comparing two timed runs from folders of different size. No test. Detail: the same report, "4. The gate's last step out of one folder".

**F-354,** after `<S2>`: its words "wherever the source sits" now hold also for a folder with a comma or a brace in its name. Those signs part the names in a name made of several, so `Naming.withoutFolders` stopped at them, and the field of a generic function's table held the path; `NodeFactory.uaName` writes a bar for them. Test: `SiblingFolderJUTest`, both methods. Detail: `compile-ladder/rung-what-names-a-kept-result/SKEPTIC.md`, finding 2.

## Ledger

- **R-1680**, closed: `close 1680 --commit <C3> --test BuildSweepJUTest`.
- **R-851**, its question answered by a run, its whole new line:

| 851 | the compiled dispatcher infers a static parameter from an arrow type's parameter type at invariance, not contravariance: `which[\T extends Shape\](f: T -> ZZ32, b: Box[\T\])` is passed over for a `Shape -> ZZ32` beside a `Box[\Circle\]`, where walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `Specification/basic/types-vals-vars.tex`, "Arrow Types"; `Specification/basic/overloading.tex`, "Overloading Resolution" | `ProjectFortress/compiler_tests/XXXArrowDomainInferenceCompiled.test` | the POPL 2019 rules map | `fortress.disable.contravariance`, true by default (`repository/ProjectProperties.java`), gives an arrow's parameter positions the variance 0 (`OverloadSet.java:1345` at 4b11603bae). With it false the code generator stops at such a declaration, 'non-invariant inference with contravariance not implemented' (`:1957`). The team's `c35aac139` turned it off (`explorations/coordinator/map/dormant-code.md:186`). An arrow type without a static parameter is matched right: `which(f: Circle -> ZZ32)` takes a `Shape -> ZZ32` on both paths. |

## Skills

- `build-and-caches.md`, "Two layers of code", the bullet "A Java or Scala source deleted or renamed since your tree's last build": false after `<C3>`. `ant compileAll` is enough, and it refuses a source that still uses a deleted class. `SKILL.md`, "Rules for every task", names the same step: "Take such a step only where this skill gives it, as `ant clean` after a deleted source."
- `compiler.md`, "Testing an edit here", first bullet: "nor every `-D` switch" is false after `<C1>`; a class put before the build's is still in no name. The same section's sentence on `fortress.disable.contravariance` in "Traps of the compiled path" ("The compiled dispatch ignores the contravariance of a parameter of arrow type ...") is too wide: see R-851's new line.
- `gate.md`, "The suite on the compiled path": "one JVM compiles all the programs, one after another" gains "into one caches folder, out of which they run".

## Revival change

Revival change: none. The names of kept entries, walk's internal names, the build's sweep and the gate's folder are no part of the language, and no source of the team states another rule for them.
