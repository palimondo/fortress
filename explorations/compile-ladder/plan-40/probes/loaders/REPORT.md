<!-- Probe B of climb batch 40: R-1172, the checker's refusal of `File` against `FileSupport`, reproduced on 690f0eaa69, its 25 errors sorted into seven causes, and a prototype that clears both components under the checker and the code generator, test first, with the counts before and after; rung 51 moves from the checker to R-1173. -->

# Probe B: microGPT's loaders under the checker (R-1172)

**In one paragraph.** R-1172 is the first of seven causes that keep the one library's `File` and `FileSupport` from compiling, and one rung clears all seven in three library files, the library's own way, with no edit of Java or Scala. The base's 25 errors (F-290: `File` 1, `FileSupport` 24), and the api error that R-1172 names, have these causes: a typo in `FileSupport.fsi` (R-1172 itself), an api object in `File.fsi` that restates eleven members that its component inherits, nine bodiless api members without `abstract`, and four slips in `FileSupport.fss`, of which getters called with `()` give 18 of the 24 errors. With the prototype, a one-library program that imports `File` links, with `File` and `FileSupport` compiled, and runs: the new test `one_library_tests/OneLibraryFileRead.test` fails on the base and passes on the prototype, and the whole one-library track passes (87 tests). The checker count stays 0 and the distance stays 0, since neither stage checks the two components; the distance's driver with the two added goes from 25 counted errors and an uncounted api error to 0. Rung 51 now passes the checker and the code generator and reads the file as walk does, then stops at R-1173 (wall 5), where six other rungs stand. The loaders of the model stay behind R-1173 and wall 8: `FlatData` compiled stops at `FlatArrays.fsi`, whose `I` lacks the `Index` bound. The prototype is `loaders.patch`, beside this report.

## 1. How it was run

- Tree: `/home/user/fortress-loaders40`, seeded by `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base39 /home/user/fortress-loaders40 probe-loaders40` from the base build at `690f0eaa69` (6 s, no warning; its `caches-one` held the one library's fourteen jars). Nothing was built: the prototype edits only `.fss` and `.fsi` files. Nothing was compiled in the base build: the old code ran only through `explorations/coordinator/tools/old-fortress.sh`, with a private caches folder under the probe's tree that was a copy of the base build's `caches-one`, and the base build's `git status --porcelain` stayed empty.
- Machine: 4 CPUs, Intel Xeon Processor @ 2.10 GHz, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1` (the harness forces 4), load 0.7 at the start and up to 6 during the measurements, from other work on the machine. No timing here is a measurement.
- The setup lines of the `fortress-repo` skill, then each step below; one JVM-starting command at a time.

## 2. The wall, reproduced

Rung 51 of the ladder, `explorations/compile-ladder/plan-38/probes/ladder.sh . W02FileRead`, on the seeded tree:

    W02FileRead walk=0 compile=255 run=- same=- stage=checker
    .../Library/File.fsi:84:5-90:8:
    .../Library/FileSupport.fsi:100:5-106:8:
        For characters,
    the return type of FileReadStream->Generator[\Char\] @ .../Library/File.fsi:84:5-90:8 should be a subtype of the
        return type of FileSupport.ReadStream->Generator[\String\] @ .../Library/FileSupport.fsi:100:5-106:8

`FORTRESS_LIBRARY=one bin/fortress typecheck Library/File.fss` prints that one error ('File File.fss has 1 error.'). `FORTRESS_LIBRARY=one bin/fortress typecheck Library/FileSupport.fss` prints 22 errors of the type check ('File FileSupport.fss has 22 errors.'), the first two:

    Library/FileSupport.fss:50:23-66:
        Function body has type ZZ32, but declared return type is Char.
    Library/FileSupport.fss:65:33-68:8:
        Function body has type Char, but declared return type is ZZ32.

`typecheck` stops each unit at its first failing stage. The distance stage's driver runs every stage of every unit, so for the whole count I ran the gate's distance stage with `Library/FileSupport.fss` and `Library/File.fss` added to its targets (a copy of `explorations/coordinator/tools/distance/run.sh` whose `COMPONENTS` ends with them; the gate's own copy is unchanged). On the base it reads:

    #total	none: 1 api(s) with errors that print no line the stage counts, checked only by a later target: File errors=2
    #kind	return-type	1
    #kind	typecheck	22
    #kind	export	2
    #unit	component File	1
    #unit	component FileSupport	24
    #crash	none

These are F-290's counts on `832f7d0d91`, `File` 1 and `FileSupport` 24, unchanged on `690f0eaa69`. The api `File`'s own error, R-1172's message, is counted by no row: the driver checks that api only as `File`'s target.

## 3. The causes

Each error of the base, by its cause. Line numbers are the base's (`690f0eaa69`).

| cause | where | errors | stage |
|---|---|---|---|
| A. R-1172: `ReadStream`'s `characters()` answers `Generator[\String\]` in the api, a typo: its doc comment says characters, `characters(n:ZZ32)` beside it answers `Generator[\Char\]`, and the component's `characters()` answers `Generator[\Char\]` (`FileSupport.fss:120`). The team's text, unchanged since `a874948ac`. | `Library/FileSupport.fsi:100` | the api error of `File` | api `File`, return types |
| B. `File.fsi`'s `FileReadStream` declares fourteen members, eleven of which `File.fss`'s object does not declare but inherits from `ReadStream` (`readLine`, `readChar`, the two `read`, `lines`, `characters` and `chunks`), and lists its `extends` clause in the other order (`{ FileStream, ReadStream }` against `File.fss:24`'s `{ ReadStream, FileStream }`). The export check compares declared members one by one, and the two clauses in order (`scala_src/typechecker/ExportChecker.scala:803`, `:897-898`). | `Library/File.fsi:19-94` | 1 | component `File`, export |
| C1. Getters called with `()`: `r.eof()`, `reader.eof()` and `reader.ready()`, where `eof` and `ready` are getters (`FileSupport.fss:36`, `:41`). A getter is invoked with the field access syntax only (`Specification/basic/traits.tex:556`); the checker finds no method, and each `if` or `while` condition around it is then ill-typed. | `Library/FileSupport.fss:105`, `:130`, `:160`, `:170`, `:191`, `:201`, `:226`, `:240` | 18: 10 'No such method FileSupport.ReadStream.eof' or '.ready', 8 'Filter expressions in generator clauses must have type Boolean' | component `FileSupport`, type check |
| C2. `eofCheckedReadChar()` is declared at `ZZ32` and answers `char(...)`, a `Char`; `readChar():Char` answers it. | `Library/FileSupport.fss:65`, `:50` | 2 | type check |
| C3. A pair of two `()` calls, `(bu[0#i].loop(f), go((2 n) MAX up))`, stands as a block's non-last element, which must have type `()` (`Specification/basic/expressions/blocks.tex:49-50`): 'Non-last expression in a block has type ((), ()), but it must have () type.' | `Library/FileSupport.fss:207` | 1 | type check |
| C4. `SeqFileGenerator[\S\]`'s `seq(self)` is declared at `SequentialGenerator[\String\]` for `S`: the type check refuses the body, and the overloading check its return type against `FortressLibrary.fsi:1006`'s `seq`. | `Library/FileSupport.fss:236` | 2: 1 type check, 1 return type | type check, overloading |
| D. Nine members that the component leaves without a body carry no `abstract` in the api: `Closeable`'s `close`, `FileStream`'s `fileName`, `Consumable`'s `consume` and `whenUnconsumed`, `ReadStream`'s `eof`, `ready`, `uncheckedReadLine`, `uncheckedReadChar` and `uncheckedRead`. The export check takes a bodiless component member only where the api declares it `abstract` (`ExportChecker.scala`, `allAbstractsMadePublic`). | `Library/FileSupport.fsi:19`, `:23`, `:27`, `:28`, `:35`, `:40`, `:60`, `:62`, `:64` | 1, which names four traits | component `FileSupport`, export |

Sum: 22 + 1 + 1 = 24 for `FileSupport`, 1 for `File`, and the api error of A. The checker met them in the order A, B, C, D: each fix of the prototype uncovered the next, as the runs in section 5 show.

## 4. The fix

Three library files, the library's own way for each cause:

- A: `characters():Generator[\Char\]` at `FileSupport.fsi:100`, the component's header. `library.md`'s rule: an api declares each member at the header that the component gives it.
- B: `File.fsi`'s `FileReadStream` takes `Writer`'s form. `Writer.fsi:20` declares `object Writer(...) extends WriteStream` with no members, since `Stream.fsi`'s `WriteStream` declares them; `FileReadStream` now declares `extends { ReadStream, FileStream }`, the component's order, and no members, with a doc comment that points to `ReadStream`, whose comments in `FileSupport.fsi` document the same members. Its 75 lines of members and their comments go: the eleven inherited ones, and `eof`, `ready` and `close`, which `FileSupport.fsi`'s traits declare.
- C1: `r.eof`, `reader.eof` and `reader.ready`, as R-633's fix (`b872d65a1`) changed three library getters called with `()`.
- C2: `eofCheckedReadChar():Char`.
- C3: `do bu[0#i].loop(f) also do go((2 n) MAX up) end`, the library's parallel pair of `()` calls (`RangeInternals.fss:1343-1347`, `CovariantCollection.fss:58-61`); a parallel `do` has type `()` (`Specification/basic/expressions/also.tex`). The trailing `()` goes.
- C4: `seq(self): SequentialGenerator[\S\] = self`.
- D: `abstract` on the nine members, as `Stream.fsi:20-29` writes the same traits' members.

Size: `File.fsi` 4 lines in, 75 out; `FileSupport.fsi` 10 lines changed; `FileSupport.fss` 15 in, 12 out; the test 56 lines. `loaders.patch` holds the three files and the test, against `690f0eaa69` (`git apply` from the tree's root).

Walk runs the same library. The interpreter's tests that import `File` or `FileSupport` pass on the prototype, through `explorations/compile-ladder/rung-inference-walk/harness-one.sh` with the eleven files `CovCollTest`, `FileConversion`, `FileReadWrite`, `FileWriteStreamParallelWalk`, `LongStringTests`, `NativeHelperReaderWalk`, `NativeHelperWriterWalk`, `WordCountSmall`, `WriterCharSupplementaryWalk`, `XXXReaderCharSupplementaryWalk` and `XXXnonBooleanCond`: 'OK (11 tests)', the two `XXX` tests with 'OK Saw expected exception'. The model's quick pair under walk, `explorations/coordinator/tools/mg-run.sh <tmp>/mg proto`, prints 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS' for each program, rc=0.

## 5. The test, its failure, the fix, the pass

The test is `ProjectFortress/one_library_tests/OneLibraryFileRead.fss` with `OneLibraryFileRead.test` (`tests=OneLibraryFileRead`, `link`, `run`, `run_out_contains=PASS`). It writes a three-line file with `FileWriteStream`, reads its lines back with `FileReadStream`'s `readLine` and `close` as `FlatData`'s `readLines` does, asserts each line, `fileName` and `eof`, then reads the file again through the sequential `lines()` and `characters()` generators, the latter through a function typed `ReadStream -> Generator[\Char\]`. Its `link` compiles `File` and `FileSupport` first (F-449), so it checks both components with the checker and the code generator; its run writes `OneLibraryFileRead.out` in the run's directory, which `*.out` in `.gitignore` covers.

On the old code, after the test was written and before any edit of the library:

    Expected failure: on the old code, fortress junit reports the link of OneLibraryFileRead red with the checker's error 'the return type of FileReadStream->Generator[\Char\] @ Library/File.fsi:84:5-90:8 should be a subtype of the return type of FileSupport.ReadStream->Generator[\String\]', and the run red with 'Could not load OneLibraryFileRead'

    FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base39 <tree>/tmp/old-caches-one junit <tree>/ProjectFortress/one_library_tests/OneLibraryFileRead.test
    . link .../one_library_tests/OneLibraryFileRead /home/user/fortress-base39/Library/File.fsi:84:5-90:8:
        For characters,
    the return type of FileReadStream->Generator[\Char\] @ /home/user/fortress-base39/Library/File.fsi:84:5-90:8 should be a subtype of the
    Could not load OneLibraryFileRead
    Tests run: 2,  Failures: 2,  Errors: 0

(The first form of the test, without the two generators, failed the same way through `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh` on the seeded tree before the first edit; the run above is of the final test.)

Between the fixes, the same `junit.sh` call showed each next cause, in the order of section 3: after A, the export error of B, and the run 'NoClassDefFoundError: FileSupport$ReadStream'; after B, the 22 type errors of C; after C, the export error of D. After D, the last run, on the final test:

    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fileread-final ProjectFortress/one_library_tests OneLibraryFileRead.test
    . link ProjectFortress/one_library_tests/OneLibraryFileRead  OK (time = 8900ms)
    . run ProjectFortress/one_library_tests/OneLibraryFileRead (1566ms) PASS
    OK (2 tests)

At one thread, `FORTRESS_THREADS=1 FORTRESS_LIBRARY=one bin/fortress run OneLibraryFileRead` prints `PASS`, rc 0. `ant testOneLibrary`, the gate's onelibrary track from an empty caches folder, on the prototype: 'Tests run: 87, Failures: 0, Errors: 0', 'BUILD SUCCESSFUL', with `link ... OneLibraryFileRead OK` and `run ... OneLibraryFileRead (4240ms) Passed`.

## 6. The count and the distance

| stage | base (`690f0eaa69`) | prototype |
|---|---|---|
| checker count (`checker-count/run.sh`) | `#total 0`, `#locations 0`, `#crash none` | the same; the two tables are equal |
| distance (`distance/run.sh`) | `#total 0`, `#crash none` | the same; the tables differ only in `#seconds` and `#machine` |
| distance with `FileSupport` and `File` added | 25 counted (return-type 1, typecheck 22, export 2), `#total none` for the api `File`'s error | `#total 0`, every stage of both components 'errors=0', `@@TC API File errors=0`, `#crash none` |

Both stages ran on the same tree, one after another: the base by putting the base's three library files back in place, the prototype with its own (`tmp/measure.sh <name>`: the count stage, the distance stage, then the extended copy). Seconds, not a measurement: the distance 180 (base) and 185 (prototype), the extended 174 and 201, under loads of 2.8 to 5.9 from other work. The base's two gate stages agree with climb batch 38c's gate tables (`climb-batch-38c/gate/distance.txt` and `checker-count.txt`, F-53). The gate's stages do not see this change: neither checks `File` or `FileSupport` (F-53, F-288).

## 7. What moves, and what stands behind

- **Rung 51**, `W02FileRead`, on the prototype: `stage=classload`, 'NoClassDefFoundError: n#86$RTTIc' at `W02FileRead.fss:12`, `array[\String\](cnt)`, before which the run printed walk's first line, 'first two lines: emma, olivia; length 6'. That is R-1173, wall 5 of the plan-39 ladder note. With the verifier off it stops there too. So R-1172's wall (wall 10) is gone, and rung 51 joins the six programs whose first wall is R-1173.
- **The ladder needs the two jars.** `ladder.sh` runs `compile`, not `link`, and a compile builds no imported component (F-449). With `File.jar` and `FileSupport.jar` moved out of `caches-one`, rung 51 on the prototype stops at 'NoClassDefFoundError: File' at `W02FileRead.fss:18`. `FORTRESS_LIBRARY=one ../bin/fortress compile ../Library/FileSupport.fss`, then the same for `File.fss`, from `ProjectFortress/` (8 s and 4 s), puts them back, and rung 51 stops at R-1173 again. A base build fills `caches-one` with `OneLibraryComponents.test`, which names the fourteen only: see question 1.
- **The model's loaders.** `FlatData.fss`, compiled alone with `FORTRESS_LIBRARY=one` on the prototype, stops before its own code at 17 errors, all in `FlatArrays.fsi`, 'Ill-formed type: Array[\RR64,I\] The static argument I does not satisfy the corresponding bound Index.' (P-156): wall 8, the model's own types. Behind it, `readLines` meets R-1173 at `array[\String\](cnt)` as rung 51 does, and `loadCorpus` and `loadParams` meet the walls of their arrays. Model lines 43 and 83 no longer stand behind R-1172; they stand behind R-1173 and wall 8 as the plan-39 note counts them.
- **The parallel file generators.** On the prototype a compiled `SUM[\ZZ32\][l <- FileReadStream(name).lines()] 1` dies at 'NoClassDefFoundError: n#86$RTTIc' in `FileGenerator`'s `generate`, `array[\S\](n)` at `FileSupport.fss:163`; `loop`'s twin is at `:194`. That is R-1173's form; walk runs it and counts 3 lines. The sequential `seq(...lines())` and `seq(...characters())` run compiled, which the test asserts. The model uses neither.

## 8. Rows

- **Closes:** R-1172, by the rung's commit with the test `one_library_tests/OneLibraryFileRead.test`. Its claim covers cause A only; the rung's commit message should name B, C and D, which no row holds and the test also covers (way 1 of `tests-writing.md`: the change repairs them).
- **Draft row** (filed nowhere): walk runs a getter invoked with `()`.

      | ? | walk runs a getter invoked with `()`: `t.g()` for `getter g(): Boolean` declared in a trait `T` answers the getter's value, where the specification invokes a getter only with the field access syntax and the compiled checker refuses the call, 'No such method T.g.' | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/traits.tex`, "Method Declarations" | explorations/compile-ladder/plan-40/probes/loaders/GetterParens.fss | plan-40 loaders probe | Walk prints 'field access: true' and 'with parentheses: true'; `FORTRESS_LIBRARY=one fortress compile` refuses line 15. The form let `FileSupport.fss` call `eof()` and `ready()` at ten sites that walk ran and the checker refused (18 of its 24 errors); R-633 fixed three such library sites. A rule settles it: way 2, a gated `XXX` walk test. |

  Run on the prototype tree as it stands: walk rc 0 with both lines; the compile rc 255, '.../GetterParens.fss:15:34-37: No such method T.g.'. `facts-extract.sh 'ledger-find:getter called'` and a grep of the ledger for getters and `()` find no row that holds it.
- **Proposed note** for R-1173 (a note, not a row): "The one library's `FileSupport` meets it in `FileGenerator`'s `generate` and `loop`, `array[\S\](n)` at `FileSupport.fss:163` and `:194`: a compiled `SUM` over `FileReadStream(p).lines()` dies 'NoClassDefFoundError: n#86$RTTIc'; the sequential generators run."

## 9. Size

One rung. It edits three library files and adds one compiled test pair; it needs no Java, Scala, build or library order, and no other test changes. A worker needs about the time of this probe's fix (the four `junit.sh` runs of section 5 took 6 to 15 s each) plus the gate. The rung's own checks: its test through `junit.sh` as above, `ant testOneLibrary`, the walk tests of section 4, and the distance with the two components added if the curator wants them measured (question 1).

## 10. What no decision on record settles

The fix itself needs no decision: each cause has the library's own form, or a rule of the specification. Two points around it are open:

1. **Whether `File` and `FileSupport` join the one library's measured and compiled components.** P-33 says each component outside the distance is cleared before the first program that needs it; nothing on record says how a cleared component stays cleared, or that it joins `OneLibraryComponents.test` and the distance's targets (F-288 closes the fourteen under import only, and no one of the fourteen imports `File`). The prototype adds neither: the new test's `link` keeps both components under the checker, to the first failing stage of each, and the code generator, in every onelibrary track. But a base build's `caches-one` then holds no `File.jar` or `FileSupport.jar`, so the ladder's rung 51 (which compiles, not links) stops at 'NoClassDefFoundError: File' until someone compiles the two (section 7). The alternatives: (a) as the prototype, the test alone; (b) add both to `OneLibraryComponents.test`, so every seeded tree holds their jars, sixteen in place of fourteen, which changes the skill's and the record's "fourteen"; (c) (b) and add both to the distance's targets, so the gate measures every stage of them, which changes F-53's definition of the distance. The prototype's measurements show either addition at 0 on the prototype.
2. **Whether an api object may restate members that its component inherits.** The team's `File.fsi` did, and the specification asks a matching definition to "include definitions for all declarations other than the methods or fields declared abstract" (`Specification/basic/components/apis.tex:251-255`), which an inherited body arguably does; the export check reads only declared members (`ExportChecker.scala:897-898`). The prototype follows `Writer.fsi` and drops the restated members, so it needs no answer. No ledger row holds the question.

## Defects

- R-1172, cause A: repaired by the prototype; recorded by the test (way 1).
- Causes B, C1 to C4 and D, library bugs of `File.fsi`, `FileSupport.fss` and `FileSupport.fsi` that no row holds: repaired by the prototype, recorded by the same test (way 1). F-290 counts them.
- Walk runs a getter invoked with `()`: the draft row of section 8 (way 2 when a change writes its `XXX` test).
- R-1173 in `FileGenerator` (`FileSupport.fss:163`, `:194`): an existing row; the proposed note of section 8.
- Read in the code, no run shows it: `FileGenerator.loop` increments `i` outside the `if` that stores an element (`Library/FileSupport.fss:201-206` at the base), where `generate` increments it inside (`:170-175`); a `readOne` that answers `Nothing` inside the `while` would leave `bu[i]` unset before `bu[0#i].loop(f)`. The `while` tests `eof` and `ready` before each read, and no run of this probe reached the case.

## Sentences of the specification made false

None: the prototype edits the library only.

## Decisions

- **Change the api `File.fsi` to the component, not the component to the api** (cause B). Alternatives: declare in `File.fss`'s `FileReadStream` each of the eleven inherited members again, with bodies that repeat `ReadStream`'s; or change the export check to take inherited bodies. Evidence: `library.md`'s rule that an api declares each member at the component's header, and `Writer.fsi:20`'s form for an object over an api trait. No decision of the curator covers it.
- **`do ... also do ... end` for the pair of `()` calls** (C3). Alternatives: `ignore((a, b))` or `_ = (a, b)` (`blocks.tex:51-53`), which keep the tuple and its parallel evaluation but read as discarding a value; or two statements in sequence, which lose the parallelism. Evidence: the library's own parallel pairs (`RangeInternals.fss:1343-1347`).
- **Fix the api's typo (A) beside B.** B alone removes R-1172's message, since `File.fsi` then restates no `characters()`; but `FileSupport.fsi`'s `characters():Generator[\String\]` would still differ from its component's `Generator[\Char\]` (cause A at the export check, behind D). Both are fixed.
- **A compiled test in `one_library_tests/` with `link`, not `compile`** (`OneLibraryPureListImport.test`'s form). `compile` checks only the apis, so it would not check either component (F-449). A run test needs the two jars, which only a link or a compile of each makes.
- **No change to the distance's targets or to `OneLibraryComponents.test`**: question 1.

## Points to report

- The brief's step 1, the reproduction: section 2.
- Step 2, the causes sorted: section 3.
- Step 3, the prototype, test first, and the count and the distance against the base: sections 4 to 6.
- Step 4, what no decision settles: section 10.
- The rows it closes and drafts: section 8. Its size: section 9.

## For FACTS

- **Rewrite of F-290's `File` and `FileSupport` counts.** On `690f0eaa69`, the distance stage's driver with `Library/FileSupport.fss` and `Library/File.fss` added to its targets counts `File` 1 (the export check: `File.fsi`'s `FileReadStream` restates eleven members that its component inherits, and orders its `extends` clause otherwise) and `FileSupport` 24 (22 of the type check, 18 of them getters called with `()`, and one each of the overloading and export checks); the api `File` holds R-1172's error, which the stage counts nowhere (`#total none`). Limits: one run; the extended driver is a copy of the gate's stage with two targets added. Choice it informs: a worker who reads F-290's 24 expects a large rung; seven causes in three files clear them. Defects: R-1172; the others have no row and the probe's prototype repairs them. Evidence: the command and table of section 2, on `690f0eaa69`, the machine of section 1. Detail: this report, sections 2 and 3.
- **Fact: with the prototype, a one-library program that imports `File` links and runs, and the onelibrary track passes**: established only on the prototype, which is not landed; the rung that lands it establishes it. Not a fact of the tree yet.

## Commands

- The distance with extra targets: copy `explorations/coordinator/tools/distance/run.sh` to `<tree>/tmp/`, add the components at the end of its `COMPONENTS`, and run the copy from the tree's root as the original (`<copy> <out-file> <scratch>`); it reads its helpers from `$FORTRESS_HOME/explorations/coordinator/tools/distance`. Its table names the components (`16 components`) and adds `#unit component <C>` rows.
- The old code against the one library: make the private caches folder a copy of the base build's `default_repository/caches-one` first (`cp -a`), since `old-fortress.sh` copies `caches` when the folder is missing; then `FORTRESS_LIBRARY=one old-fortress.sh <base-build> <folder> junit <tree>/ProjectFortress/one_library_tests/X.test`.
- Compile one library component outside the fourteen into `caches-one`: from `ProjectFortress/`, `FORTRESS_LIBRARY=one ../bin/fortress compile ../Library/C.fss`, each import first (`FileSupport` before `File`).

## Rules for the skills

- A `.test` with `link` in `one_library_tests/` checks and compiles every library component that its program imports and that has no jar in the run's caches (F-449), with each component's checker stages up to its first failing one; a `compile` checks the apis only. So `link` is the way to put a component outside the fourteen under a gated check. Evidence: section 5's runs, each of which reported the next component error.
- The ladder (`plan-38/probes/ladder.sh`) compiles, not links: a rung that imports a library component outside the fourteen needs that component's jar in `caches-one`, or it stops at 'NoClassDefFoundError: <Component>' (section 7).

## Questions for the curator

1. Should `File` and `FileSupport`, cleared by this fix, join `OneLibraryComponents.test` (sixteen jars in every base build's `caches-one`), and also the distance stage's targets? Alternatives and evidence: section 10, item 1. The prototype takes (a), neither.
