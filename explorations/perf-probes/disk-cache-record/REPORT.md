<!-- The first repair of the disk caches (S1 of `reviews/disk-caches-2026-12-22/REPORT.md`, section 4.3) as a patch series that rung S of climb batch 43's run 2 applies, with the trial of the second repair (S2) on top of it. Written on 2026-12-23 by an Opus worker, on `main` with the first run of climb batch 43 landed, `5e3fcaed6d`. Nothing here is landed: the patches are in `patches/` and `s2/`, the scripts in `tools/`. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# A record for each cache entry, and one judge

**Not taken, 2026-12-23.** The curator chose the team's store of components over this repair, and it landed with climb batch 44, rung C (`../../reviews/component-store-design-2026-12-23/NOTES.md`). What this repair did and the store lacked, a jar that something writes over and a `typecheck` that is kept, is in the store now, as its patches 0007 and 0008; both designs side by side on the same cases: `../../reviews/cache-designs-compared-2026-12-23/REPORT.md`. That comparison found three faults of this repair that no line below names: an edit made while a new program first compiles can be lost, a killed library compile leaves no jar, and an edit of equal length with its date put back is not seen. Nothing of it lands. The file beside an entry, "record" below, is called a **fingerprint** now, the curator's word.

## 0. In short

- **Beside each tree of the caches lies a record**, a small text file: which build made the entry, for which library, which phases the tree has been through, every source and Java class that it rests on, by content, and the state of the component's jar.
- **One function judges an entry**, `GraphRepository.counts`: every line of the record must hold now. If one does not, or there is no record, the entry is made again. No other code compares dates, hashes or stamps to decide about an entry.
- **Nine rows end**: R-757 and R-1612 to R-1619. Each has a test, red on today's tree and green on the series: `repository/CacheRecordsJUTest`, twelve methods.
- **The code that a compile makes is the same**: the prelude's five jars, 405 programs of `compiler_tests/` and 13 of the one library's 14 jars are the base's, byte for byte. In the 14th, `List`, one class differs by the numbers of two opened names, which is R-1667.
- **The work of a compile is the same or less** (section 5). A second compile of an unchanged program reads six small files more, 4.5 KB. A source whose date alone changed costs no compile any more.
- **S2 lies on it with no change of S1** (section 6): its two patches, joined to the record, pass their tests and S1's, and hold one repair of their own, the table of opened types.
- **Run 1's tree with both series is built**, and their tests pass on it (section 8). The rung applies six patches and starts from there.
- **For the curator: nothing.** No program that runs today is refused, and `fortress run` does what it did.

## 1. The record

The record of a program of four lines, `analyzed_cache/Step-450a7233.tfs.rec`, hashes and phases shortened:

    record 1
    build 75cd0fbb... java 25.0.5.1+2-1-24.04.1-Ubuntu
    library CompilerLibrary CompilerBuiltin CompilerAlgebra AnyType
    phases PREDISAMBIGUATEDESUGAR+macro+chainexpr DISAMBIGUATE GRAMMAR ... TYPECHECK+check+scala+compiledexpr DESUGAR+... OVERLOADREWRITE
    source 7ae0d7ba... 64 1798000025123146872 Step.fss
    read 78eb4837... 383 1796686541262045936 AnyType.fsi
    read d9aa6685... 793 1796686541227761568 CompilerAlgebra.fsi
    read 5563394a... 25698 1797691686980675778 CompilerBuiltin.fsi
    read 9142b663... 11625 1796686541227761568 CompilerLibrary.fsi
    read 895426ec... 463 1796686541227761568 Executable.fsi
    jar f1afa487... 697 1798000135687153445
    tree 3685
    end

A component that binds Java helpers has one line more for each class, `java HASH com/sun/fortress/nativeHelpers/simpleLongArith`. Each line, and when it holds:

| line | holds when |
|---|---|
| `build` | the implementation that runs has this stamp, the text of `ProjectFortress/build/implementation.stamp` |
| `library` | the library's root apis are these |
| `phases` | the phases that the command asks for, with their switches, are the first of these. So an entry of `disambiguate` does not serve a `compile`, and an entry of `compile` serves a `typecheck` |
| `source`, `read` | the file that the name finds now has this size and date; if not, this hash. `read` names every api that the unit names, at any depth, and the root apis |
| `java` | the class has the same public methods, by name and types |
| `jar` | the component's jar has this size and date; if not, this hash. Judged only where code is asked for; a component with no such line has no code yet |
| `tree` | the tree's file has this size |

**Writing.** A tree, a jar, a record and a wrapper are written under a name of their own in the same folder (`X.<pid>.part`) and renamed (`useful/WholeFile.java`). The old record goes first and the new one comes last. So a killed run leaves no entry that counts, and a second process sees a file whole.

**An edit in the midst of a compile.** A repository takes each source's size and date when it first meets the file, before it parses it. The record names that state, so the next command sees the edit.

**An old folder.** A folder that was written before has no records, so nothing in it counts. Each unit is made again at its first use, over the old file; no command stops. The folder `analyzed_cache/depends/` and the file `com.sun.fortress.nativeHelpers-*.tfi` stay there unread until the folder is emptied. After the rung's build the tree's own two folders are empty in any case, since the implementation changed. `fortress run` over an old private folder runs the jars that are there, as before.

## 2. The rows, each with its test

Each test is a method of `repository/CacheRecordsJUTest`, a class of `testFast`'s misc track. On the base, the build of `7524114b65`, all twelve fail as the second column says; on the series all pass.

| row | the test, and what the base said | what ends the fault |
|---|---|---|
| R-757 | `testAnEditThatWasTypecheckedFirstIsCompiled`: "the text "after the edit" in CacheStep's jar": it held "before the edit". A second half deletes the jar and compiles | the entry that `typecheck` left has no `jar` line; a deleted jar does not match it |
| R-1612 | `testTheLastCompiledOfTwoProgramsOfOneNameIsThere`: a's jar held "the program of folder b" | the jar there is not the one that a's record names |
| R-1613 | `testASourceReplacedByAnOlderFileIsCompiled`: the jar held "the newer text" | the source's hash |
| R-1614 | `testAnEntryOfAnEarlierPhaseIsNotTakenAsFinished`: "does not define all declarations in CacheLengths", exit -1 | the `phases` line |
| R-1615 | `testAnApiThatARootApiImportsIsReadByIt`: "the compile exits 0 with a name gone that a root api imports" | the edge of 2009 is back (`addRoots`), and every record names the root apis |
| R-1616 | `testAnEntryCutInHalfIsMadeAgain`: "** bug! Expected '_value' saw '_v'"; `testAnEntryOfWalkCutInHalfIsMadeAgain`: "** bug! Error reading node type ExprInfo", exit 1 | the `tree` and `jar` lines; writing by rename. A tree that cannot be read counts as missing too |
| R-1617 | `testARenamedHelperIsRefusedAtTheCompile`: "the compile with the helper's method renamed, exit 0" | the hash takes the methods' names |
| R-1618 | `testTheScriptsAndTheCompilerNameOneFolder`: `run_classpath` named `default_repository/caches`, not the property's folder | section 3 |
| R-1619 | `testTheLastCompilesLibraryGivesTheJar`: the jar called `fortress/FortressLibrary` after a compile with the prelude | the `library` line |
| none | `testAnUnchangedProgramIsNotCompiledAgain`, also after a typecheck and under a new date: the base compiled again. `testAnEntryCountsOnlyWithAWholeRecordOfThisBuild`: the base has no record | they hold the record's two sides: nothing made in vain, nothing taken on trust |

**R-1242**, five compiles that exit 0 with no jar and no known cause, cannot return in silence: a compile reads the jar's state for its record after the code generator, and fails where there is none.

**A part of R-1540.** The components that one command compiles came in the order of their objects' identity hashes, another one in each run (`Graph`'s `HashMap`, `sortComponents`). What the code generator finds of a component depends on that order (R-1576). The order is fixed now: each root component after those that it depends on, then the others as they were met. `fortress link` from an empty folder now gives the four prelude jars of the library order byte for byte; the row counted 67 differing classes of `CompilerLibrary`. The rest of R-1540 is S2's.

## 3. What went, and what stays

**The eight places that judged an entry** (the review's section 2.3):

- `GraphRepository`'s two loads and its `OutOfDateVisitor`, `DerivedFiles`, `NumeralCoercionFold.cached` and `ForeignJava.dependenceChanged` are gone; they ask `counts`. With them went four classes (`DerivedFiles`, `IO`, `IOAst`, `PathTaggedApiName`), the folder `analyzed_cache/depends/`, the entry of the Java helpers that nothing read, and the methods that gave an entry's date.
- `ManglingClassWriter.componentJar` stays. Its test of date and size asks whether the jar that this JVM holds open is still the file, not whether an entry counts. It runs in `fortress run` too, which judges nothing. S2's second step replaces it (R-1610).
- **The macros of `build.xml` stay.** They empty a caches folder of another build. A compile no longer needs that. `fortress run` does: it links every jar of the folder and judges none, so after a change of the compiler a program would run against the library's old jars with no word, where today it stops. When S2 gives `run` its refusal, let it compare the `build` line too; then the macros and the folders' stamps can go.

**The caches folder's name** is worked out in one script, `bin/fortress_classpath`, by the rule of `ProjectProperties.CACHES`; `bin/run_classpath` reads it from there. The property in `JAVA_FLAGS`, the environment variable and the default cost no JVM. Where a configuration file outside `default_repository` may decide, or a name holds a `$`, the script asks the compiler, `fortress expand CACHES`, which does.

**The tools.** `seed-worktree.sh` renames each record with its tree and mends its `tree` and `jar` lines; a program linked in a worktree seeded so compiled only its own two components (`tools/`, section 8). `harness-one.sh` loses its key. `junit.sh` and `suite-compiled/run.sh` need no change: the patterns by which they prune take the record along. The four dead folders of the review's S7 are not touched: climb batch 43's rung X deleted two, and the other two hang on the bytecode optimizer and on a phase of walk that is in no list, which the dead-code rung takes whole.

## 4. What a user notices

1. `compile` makes what `run` runs, whatever was typechecked, copied or compiled before.
2. **`touch` no longer forces a compile**, since the text is the same. To force one, delete the program's record: `rm default_repository/caches/analyzed_cache/P-*.rec`. This matters once until S2 lands: the workaround of R-1611, `touch` and compile after an edit of a coercion's body, becomes this.
3. After an edit of an api that a root api imports (`CompilerAlgebra.fsi`, `Stream.fsi`), everything that rests on it is made again, by itself. The skill's rules to `touch` the root apis go.
4. A private caches folder survives a rebuild of the compiler: its entries are made again as they are asked for. `compile P` still compiles P alone; `link P` also the library.
5. `-debug repository 1` says which line of a record did not hold.

## 5. The work of a compile, counted

By `strace`, a program of four lines, each folder empty at the start (`tools/work.sh`). An analysis is a unit taken through the phases.

| command | base | series |
|---|---|---|
| `compile`, empty folder | 6 analyses, 1 jar | the same, and 6 records written |
| `compile` again | 6 trees read, 960 KB | the same 6, and 6 records, 4.5 KB |
| `typecheck` after it | 6 trees read | the same, and 6 records |
| `compile` after `touch` | 1 analysis, 1 jar | none: 1 source hashed |
| `walk`, empty folder | 30 analyses, 14 rewritings | the same, and 44 records written |
| `walk` again | 44 trees read, 30.2 MB | the same, and 44 records, 42 KB |

To judge an entry is to ask the size and date of the sources that it names, at most 30 for the one library; each is asked once in a command.

**Two costs.** An api that `typecheck` analysed is analysed once more by the first `compile`, since its tree lacks the last two phases; that was the fault of R-1614. And where a build has no stamp, no entry outlives its JVM.

**A saving not taken.** A program's own record already names everything at any depth. So a `compile` of an unchanged program could stop after that one file, and read none of the 5 api trees, 956 KB. It is one line in `addComponentGraph`, and no fault needs it.

## 6. S2 on top

`s2/` holds the two patches of `perf-probes/component-summary/`, joined to the record. On them:

- `compiler/codegen/ComponentFactsJUTest`, three methods: a numeral is a constant with nothing of the library in the folder (R-1576); a program compiles again when the coercion's body changes (R-1611), and not after an edit that changes no fact; and the third, below.
- `repository/CacheRecordsJUTest`, `OK (12 tests)`, so S1's rows stay closed; `NumeralCoercionFoldJUTest`, `OK (10 tests)`.
- *A numeral is a constant whatever the folder holds.* The 698 programs of `compiler_tests/`, compiled over a folder without the library's trees and facts, beside the base over a filled one: the same 405 compile, and of 5059 classes two differ, `OpenTypeChecker` and `OpenTypeWhereConstraintChecker`, by the numbers of opened names (R-1667). This ran before run 1, and before the repair of the table below.
- *The one library's fourteen components*, on run 1's code with the six patches, from an empty folder, beside the jars of run 1's own build: `OK (28 tests)`, "TOTAL jars 14, entries 3478, classes 2319, jars differing 2". 63 classes of `FortressBuiltin` differ, by 90 numerals that are constants now (83 at `ZZ32`, 5 at `ZZ64`, 2 at `RR64`) and by nothing else, once the lines that moved are paired. One class of `List` differs, `E#22` and `E#23` for `E#156` and `E#157`. The log holds "Checking FortressLibrary for its facts" once and no other such line, and `FortressLibrary` goes through the phases from its source once: its own compile starts at the tree of that check, and its jar is the base's byte for byte. The prototype checked it twice. The fourteen facts files hold 364 KB.

**The table of opened types.** A type that the checker opens from a value gets a fresh name, `E#3`, whose bound lies in a table of the whole JVM, `KindEnv.opened`, "registered once and never rebound". As the patch 0002 of the prototype stood, it started the names again at each component and handed only the count back after a check in the midst of another component's compile, so `E#3` could answer with the other component's bound. Now the table goes with the count: `KindEnv.startOpened` at each check, `openedSoFar` and `giveBackOpened` around a check in the midst. The third method of `ComponentFactsJUTest`, `testTheCheckOfAnAskedComponentServesItsCompileAndChangesNoOther`, is red without it, "expected `E#1 extends Foo` but was `E#1 extends Bar`". No program was found whose class files show the fault: two that open types on both sides gave the same code without the repair.

A kept tree holds the names and not the bounds. So a component whose tree names an opened type is checked again by its own compile (`GraphRepository.namesOpenedType`); of the one library's fourteen, that is `List` alone. By reading, not by a program: `CodeGen` asks the analyzer about an expression's type (`genericMethodFinderName`, `lteqOrFalse`), and the second takes a bound that is missing for "no", in silence.

**What S1 gives S2, by its needs:**

- *What a compile read.* A question that a compile asked is a line of its record, `fact DIGEST API KEY`, judged like the jar, only where code is asked for. S1 needs no change for it: a record is a list of lines of any kind, and `counts` one `case` for each.
- *The checked tree kept.* A component that was checked for its facts alone has an entry with no `jar` line. Its own compile finds the tree, publishes the facts from it again and makes the code, with no second check, and that code is the code from a fresh check; the third method holds both. A component that does not pass its check has a record with the phases `REFUSED` and no tree, so it is not checked again until a source changes.
- *One road for the tree of another component*, `FortressRepository.getTree`, which S2 replaces by `facts` and deletes.

**What of the two patches S1 makes needless:**

| in patch 0001 | now |
|---|---|
| the file `X.reads`, and `factsChanged`, which read it | lines of the record |
| the line `apis` of a facts file, the second repository that looked at dates, `OutOfDateVisitor`'s use | a component's record judges its facts file |
| the line `refused` | the record's phases |
| `ComponentFacts.writeWhole`, the memory by dates in `CacheBasedRepository` | `WholeFile`, the entry's own memory |
| the repository handed to the code generation phase and to `CodeGen` | in S1, in the same words |
| the removal of `NumeralCoercionFold.cached` | done; S2 replaces the trees by facts |

Patch 0002 gained the table. As the prototype's two are on file, they do not apply on S1: seven files conflict. `s2/` is what the rung applies in their place.

**What S2 needs still.** Its second step: the class headers for the frames, and `run`'s refusal, which should compare the `build` line too.

## 7. The series, and the rung

| patch | what | files, lines | shown by |
|---|---|---|---|
| `patches/0001` | the record, the judge, the writes, the root apis' edges, the helper's names, the fixed order; the tests of all rows but R-1618 | 29; +977 -905, of them tests +319 | `CacheRecordsJUTest` |
| `patches/0002` | the folder's name by one rule, with R-1618's test | 4; +62 -29, tests +29 | the same class |
| `patches/0003` | `seed-worktree.sh` and `harness-one.sh` | 2; +35 -34 | section 8 |
| `patches/0004` | `analyzed_cache/depends/` goes; the comment in `build.xml` | 2; +5 -6 | the build |
| `s2/0001` | the facts of a component, published in a phase of their own and asked of the repository | 13; +998 -299, tests +136 -26 | section 6 |
| `s2/0002` | the opened names numbered in a component, with the table of their bounds; the count stage's copy of `StaticChecker.java` and its checksum | 7; +114 -3, tests +86 | section 6 |

The six apply in this order with `git apply --index` on `main` at `084ebfb544`, which holds run 1's code. With `git am` they need `--keep-cr`: two of the files have CRLF line ends. Two things outside the compiler rest on lines that the series changes:

- *The distance stage.* `explorations/coordinator/tools/distance/shadow-patch.py` looks for the call `new CodeGen(..., apiEnv);`, which 0001 changes. The planner's patch for it, `compile-ladder/plan-43/patches/S-1-distance-anchor.patch`, applies after `s2/0002`, and both scripts of the stage then run on the sources to their end.
- *The count stage* keeps an instrumented copy of `StaticChecker.java` and the original's checksum. `s2/0002` changes both. So nothing is left of the planner's `S-2-on-run-1.patch`; the import of `Naming` that rung N needs in `NumeralCoercionFold.java` stands in `s2/0001`.

- **S1 is a rung of 0.75**: apply, build, the twelve tests, the byte comparison with an order of compiles that is now fixed, the skill's passages. Its longest check is the one library's compile.
- **S2's first step is a rung of 0.5 on these patches**, not 1; its second step, the frames and `run`'s refusal, stays at 0.5 (`component-summary/REPORT.md`, section 7).

**For the rung's worker:**

- The byte oracle compares a base whose order of compiles hangs on identity hashes. Against the one library, a base that happened to compile `FortressLibrary` before `FortressBuiltin` differs from the series in the numerals of the two; compile the base again, or read the differences as R-1540's.
- `COLD_CACHE=1` still empties `harness-one.sh`'s folder.
- A test that needs a compile to happen must change the program's text, not its date.

## 8. What was run

Machine: 4 CPUs, beside the batch's workers; no speed was measured. The base is `7524114b65`.

- *Run 1's code with the six patches, built* (`ant compileAll`, `BUILD SUCCESSFUL`, no class left of a deleted source): `CacheRecordsJUTest` `OK (12 tests)`, `ComponentFactsJUTest` `OK (3 tests)`, `NumeralCoercionFoldJUTest` `OK (10 tests)`; the one library's fourteen components (section 6). `harness-one.sh` over two walk tests, twice: `OK (2 tests)` each time, and the second run wrote no entry of the first's 15 again.
- *The series of `patches/` alone, before run 1, built* (53 s): `CacheRecordsJUTest` `OK (12 tests)`, from an empty caches folder; `NumeralCoercionFoldJUTest` `OK (10 tests)`; `SyntaxAbstractionJUTest`, a program with a DSL grammar, `OK (1 test)`. The comparisons below are of this one, but for section 6's.
- *The base*: the twelve methods, all red, in the words of section 2.
- *The same code* (`tools/same-code.sh`): the prelude, "TOTAL jars 5, entries 583, classes 476, jars differing 0"; the 698 single programs of `compiler_tests/`, 405 compile on both, "TOTAL jars 405, entries 6185, classes 5059, jars differing 0", and the outputs of all 698 are equal.
- *The one library* (`tools/one-library.sh`, `OK (28 tests)`): "TOTAL jars 14, entries 3461, classes 2312, jars differing 1", `List$AnyList$DefaultTraitMethods` by `E#116` and `E#117` in place of `E#160` and `E#161`. Before the order was fixed, 64 classes of `FortressBuiltin` and 16 of `FortressLibrary` differed too: that run compiled the two the other way round.
- *The order*: two `link`s of one program into two empty folders, "Out of date components [Component AnyType, Component CompilerAlgebra, Component CompilerBuiltin, Component CompilerLibrary, Component Shapes, Component UseShapes]", and the library order's four jars.

- *A worktree seeded from the series' tree* (`seed-worktree.sh`), then `link` of a program with one helper component: "Out of date components [Component UseShapes, Component Shapes]", nothing of the library; the program prints 9, 4, 42.
- *The linker's rewriting* (R-320's machinery): with `alink LinkI LinkJ`, `link`, `run`, then `compile`: on both trees `run` prints "of LinkJ" and the last compile writes nothing.

**Not run:** any whole suite, by the coordinator's word; the four-thread atomic runs, since no code of the run time changed but the way in which a wrapper's file is written; walk's suite (the class's walk test, and `work.sh`'s two walks); microGPT; the count and the distance stage themselves; the comparison of the 405 programs on run 1's tree.

## 9. Hand-overs

**Defects.** One was found and mended in the series: the order of the compiles of one command (section 2). It is R-1540's second cause; its row's words on `link` can go.

**Rows.** Closed by the series: 757, 1612, 1613, 1614, 1615, 1616, 1617, 1618, 1619. R-1540 loses its half on the prelude. R-1242: section 2. R-1611's workaround changes: section 4. By S2's two patches: 1576, 1611, 1667, and the rest of 1540.

**Sentences of the specification made false.** None. Chapter 2 says that a run uses the compiled code "even if modifications have been made to the source file": `run` still judges nothing.

**Decisions**, each mine, each can be undone:

- *The judge is a method of `GraphRepository`*, not of `CacheBasedRepository` as rung S's section has it: it must find a source by the program's path, and S2's questions need the linker.
- *`library` names the root apis*, not `prelude` or `one`: so an entry of `walk -compiler-lib` or `typecheck-old` is told apart too.
- *`phases` names every phase with its switches*, not the last one: a switch counts only for a phase that reads it.
- *The line `tree`*, the size, is not in the section's list. Without it a cut tree is found only by reading it, and the reader prints a stack trace.
- *A record names a source by its file's name, not its path.* What the name finds now is what is compared. `seed-worktree.sh` has no path to rewrite, and S5 one less.
- *The order of the compiles* is fixed (section 2).
- *The jar goes when the code generator starts*, so that a compile that it refuses leaves no jar, as today it leaves an empty one. Keeping the old jar would let the old program run after a compile that failed.
- *`build.xml`'s macros stay* (section 3).

**Points to report.** The brief's: a choice that would refuse a program, or change what a run promises. None was reached. Rung S's: a command that compiles again where it did not. Two do: the first `compile` after a `typecheck` in an empty folder, and any after an edit of an api under a root api. No script or test of ours relies on the old way. The other way round, `touch` does not compile again; the skill is the one place that relied on it.

**For FACTS.**

1. *F-589 turns round.* The rule now: the repository takes an entry if every line of its record holds, `GraphRepository.counts`; the record names the build, the library, the phases with their switches, each source and Java class by content, the jar and the tree's size. The choice that a worker would get wrong: `touch` to force a compile. Test: `repository/CacheRecordsJUTest`. Detail: section 1.
2. *F-591 loses the helpers' entry*, and F-100 its last sentence on what no `fortress` command checks.
3. *The components of one command are compiled in a fixed order, each root component after those that it depends on.* So `fortress link` gives the prelude's jars of the library order, but for `CompilerSystem`; it bounds F-449. Evidence: section 2. The choice: thinking that `link`'s classes differ.

**Rules for the skills**, after the landing. In `build-and-caches.md` these go: the bullet "A command reuses an entry if no source ..." with its `touch`; "The cache entries that the edited code wrote are stale too, and no entry notices it"; "class files that you compare, since some of `link`'s library classes differ (ledger R-1540)"; the warning to set the variable and not the property; in "After an edit of the library", each `touch`; "If you delete a component's jar ..."; the half-written entry. "`touch` and compile it (ledger R-1611)" becomes the deletion of the record. In `compiler.md`: the 0-byte jar, and "Nothing checks the caches against the compiler that wrote them". In `worktrees.md`: the last paragraph. In `tests-running.md`: when `harness-one.sh` starts empty.

**Commands.** `fortress compile -debug repository 1 P.fss` says why an entry did not count. `tools/work.sh`, `same-code.sh` and `one-library.sh` take `BASE` and `HEAD`, two built trees.

**Questions for the curator.** None.

**The INDEX line**, not added here:

- `explorations/perf-probes/disk-cache-record/REPORT.md`: A record for each entry of the disk caches, and one judge: the first repair as a patch series with its tests, and the second repair's patches joined to it.
