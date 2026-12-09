<!-- The gather's record of climb batch 39c, run 3 of explorations/coordinator/CLIMB-BATCH-39.md: the order of the rungs, their commits on main, the rows and entries written, the merged tree's tests, demos and specification build, the points to report, the items for the curator and where each is, and each rung's revival change for the skill writer. -->

# Climb batch 39c: the gather's record

Run 3 of `explorations/coordinator/CLIMB-BATCH-39.md`, rungs D, O, T and V, each cut from `229ff3c188` on `main`. The gather started from `6c9e9c4293` (the boot note's commit after the base); nothing is merged and each branch stays as it is. One launch of the gather worked the batch, and one launch of each worker role worked its rung (no rung's `REPORT.md` or `SKEPTIC.md` names a second launch; D's `SKEPTIC.md` says "One launch of this role worked the rung").

## The landed commits

| Rung | Slug | Branch head | Commit on `main` |
|---|---|---|---|
| D | `rung-compiled-transaction-numerals` | `d148fcf2ca` | `1232ddc856` |
| V | `rung-walk-overloading-names` | `c3cf6c2ecb` | `e3c1f54137` |
| O | `rung-checker-overloading-triage` | `8e2b4a0e0d` | `1821603602` |
| T | `rung-walk-transactions` | `a39eca0398` | `b8b4a41d3b` |

Then `5392ffa5fc`, "Close the rows climb batch 39c fixed", and this record's commit.

## The rungs applied, in order

D, V, O, T. No rung lands only with another (`landsOnlyWith` is empty in this batch). Read from `git diff 229ff3c188...<branch>` per branch before anything was applied, no file of the code, the library or the tests is shared; one file is shared, by three rungs, and the lowest line each edits there decides:

| File | D | V | O | T |
|---|---|---|---|---|
| `explorations/compile-ladder/gate/suite-compiled.tsv` | 19 (after 18) | 105 (after 104) | 183 (after 182) | |

So D goes before V, and V before O, against the manifest's order D, O, T, V for V and O. T shares no file with any rung. In the manifest it stands after O and before V, which the file's order now puts the other way round, so it cannot keep both: it keeps its place after D and O, and goes last. No pair is ordered both ways by two shared files and no cycle of the file orders arises. The gather's corrections of the specification went into the commit of the rung that owed each: D's in `changes.tex` and `basic/expressions/ranges.tex`, V's and O's in `changes.tex`.

## Conflicts

None. Every hunk of the four patches applied cleanly with `git apply --3way --index`: D's two lines of `suite-compiled.tsv` (`:19`, `:190` on its branch), V's four (two added, two removed), and O's one, each at its own text. Rungs V and O both listed `Specification/appendices/changes.tex:6906-6908`, one sentence, as made false; the gather corrected V's clause in V's commit and O's in O's, each at its own words (below).

## The lines that another rung's hunks moved

- `explorations/compile-ladder/gate/suite-compiled.tsv`: D's `tests/RangeBoundedEveryForward.fss` is at `:192` on the merged tree (`:190` on D's branch), below V's line at `:106` and O's at `:185`; V's `tests/GenericMethodWrittenBoundsWalk.fss` is at `:106` (`:105` on V's branch) and `tests/SubscriptAssignTupleIndexWalk.fss` at `:207` (`:204`); O's `tests/OverrideAfterWhereBoundWalk.fss` is at `:185` (`:183`). D's `tests/Array2SliceAtNonzeroBase.fss` stays at `:19`.
- `Specification/appendices/changes.tex` (base lines in the rungs' reports): D's `:5709-5715`, corrected, is `:5708-5712`; V's `:6906-6908` is `:6904-6905`, and O's `:6906-6907` is `:6905-6908`, after D's correction took three lines out above them; V's `:3245-3247` and O's `:3273-3283` keep their lines.
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`: R-1389's notes cite `Naming.cacheTableName` at `:3478` "at 19f229e8b6", O's code, which has the base's `CodeGen.java`; on the merged tree, after D's hunks, the call is at `:3523`, and the gather's clause in `PLAN.md` cites `:3523`.
- The rungs' REPORT.md and SKEPTIC.md files keep the lines of their branches, as written; this record, the rows that the gather wrote and the gather's entries in `PLAN.md` cite the merged tree, but where a row names its commit.
- No FACTS entry cites a file that the batch changed by its line (step 7, below).

## The tests on the merged tree

The build of the merged tree (`ant compileAll` on the code of `b8b4a41d3b`: 'BUILD SUCCESSFUL', 'Total time: 36 seconds'; both caches folders 'started again, empty') and the library order (five compiles, `rc=0` each, the five jars in `default_repository/caches/bytecode_cache`) came first. Then each landed rung's tests, as the rung last ran them:

- Walk, one call: `explorations/compile-ladder/rung-inference-walk/harness-one.sh /home/user/fortress/tmp/gather/b39c/h39c` on 24 programs, the four with a `.test` file named beside it: D's `XXXNumeralAtFnExprReturnWalk` and R-1130's `OverloadSingleParamUnbounded`; V's `CoercedTieGenericInstanceWalk`, `ExportAlignedMembersWalk`, `FlatTowerRungF`, `GenericInsideTraitMethodRefusedWalk` (with `.test`), `GenericMethodWrittenBoundBrokenWalk` (with `.test`), `GenericMethodWrittenBoundsWalk`, `GenericWhereBesideUnboundedWalk`, `OverloadTwoBoundsClosedTraitExclusionWalk`, `RatioReadAtQQWalk`, `StringIlkWalk`, `StringMembersPromisedWalk`, `StringPieces`, the team's `StringTests`, `SubscriptAssignTupleIndexWalk`, `XXXGenericInsidePlainTraitMethodRefusedWalk` (with `.test`), `XXXGenericWrittenBoundsTopLevelWalk`, `XXXPlainInsideTraitMethodRefusedWalk` (with `.test`), `XXXRankThreeLiteralOrderWalk`; T's `AtomicNestedReadsKeptWalk`, `LocalRevertsInAtomicWalk`, `TryAtomicInsideAtomicWalk` and the team's `nestedTransactions3`:

      # harness-one 2026-12-09T21:57:06Z; tree b8b4a41d3b; nproc=4; load 1.54 0.82 0.85; ...; FORTRESS_THREADS=4; cache empty
       OK Saw expected refusal at load
      FAIL: J4/0:ZZ32 =/= J4/0:RR64; literals.tex, section "Literals": the numeral 8 at a function expression's declared return type RR64 is an RR64
       OK Saw expected exception
      OK (24 tests)

- `compiler_tests`, one call, each run test after the link test of its component: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh c39c ProjectFortress/compiler_tests` on D's five (`BridgeTieByPlaceCompiled`, `LocalRevertsInAtomicCompiled`, `NumeralGenericPlaceCompiledLink`, `NumeralGenericPlaceCompiled`, `SizeAsValueOverflowCompiled`) and O's nine (`ExclusionExcludingBoundsBox`, the respelled `InferO2Pos` and `LiteralDefaultCompiled`, `TraitMethodDiamondRedeclaredGenericCompiled`, `WhereBoundBesideUnboundedCompiled`, `WhereBoundMethodOverloadCompiledLink`, `XXXWhereBoundMethodOverloadCompiled`, `WhereBoundOverloadCompiled`, `XXXSizedArmUnfixableRefused`):

      . run ProjectFortress/compiler_tests/BridgeTieByPlaceCompiled (694ms) PASS
      . run ProjectFortress/compiler_tests/SizeAsValueOverflowCompiled (583ms) PASS
      . run ProjectFortress/compiler_tests/ExclusionExcludingBoundsBox (692ms) PASS
      . run ProjectFortress/compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled (795ms) PASS
      OK (25 tests)

- `one_library_tests`, one call, `FORTRESS_LIBRARY=one ONE_JVM=1 ... junit.sh o39c ProjectFortress/one_library_tests` with `OneLibraryComponents.test` first, then D's six (`OneLibraryRunRangeAtMostLink`, `OneLibraryRunRangeAtMost`, `OneLibraryRunRangeEveryLink`, `OneLibraryRunRangeEvery`, `OneLibraryVarargsNumeralsWide`, `XXXPairOfNumeralsEqualsPair`), O's `OneLibraryNumeralPowerTie` and V's pair (`ObjectIlkAtTraitOneLibraryLink`, `XXXObjectIlkAtTraitOneLibrary`):

      . run ProjectFortress/one_library_tests/OneLibraryRunRangeAtMost (1264ms) PASS
      . run ProjectFortress/one_library_tests/OneLibraryRunRangeEvery (1549ms) PASS
      . run ProjectFortress/one_library_tests/OneLibraryVarargsNumeralsWide (1397ms) PASS
      FAIL: J10/0:FlatString =/= J6/0:String; a string literal's ilk is String
      OK (28 tests)

- R-641's unit test, the misc track's class: `ant testOnly -DtestPattern=LocalTransactionCheckJUTest` (the tree's caches 'kept'): 'Tests run: 3, Failures: 0, Errors: 0, Skipped: 0', 'BUILD SUCCESSFUL'.

Every expected failure of the batch stays an expected failure on the merged tree, and no rung's change reaches another's: `XXXNumeralAtFnExprReturnWalk` (R-1384) and V's four `XXX` walk tests are green as expected failures with T's walk beside V's. No whole track ran: the gate's `testFast` and `testSystem` run them on this code.

The walk programs of rung O's skeptic behind R-1392, R-1393 and R-1394, each run once under walk on the code of `e3c1f54137` (D's and V's code; walk is the base's and V's) before those rows were added: `FboundExcl` and `FboundPlain` print 'cmp', 'k'; `WhereFm` 'A', 'A' (its header twin `HeaderFm` 'A', 'B'); `WhereReplace` 'O', 'O'. So rung V's walk leaves the three as the skeptic measured them on the base, and their rows say so in place of "waits for climb batch 39c's walk rung V".

## The demos and the specification

- The 52 team demos under walk, after the last edit of code (rungs V and T edit walk, rung D the interpreter's library's `RangeInternals`): the demo driver of `explorations/compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", run as `bash tmp/run-demos.sh tmp/gather/b39c/demos` from the tree's root, from 21:58 to 22:21 UTC on `b8b4a41d3b`'s code, while the merged tree's compiled tests and the specification's build ran beside it:

      demos: 52 run, 52 reached their end
      EXIT=0

  `Generator2Demo` reached its end on this run, 'max sum of subs of x filtered by flat4 and ascending = 3' (R-986 stops it on some of its random data). So no demo stops by the batch's change, and walk refuses none at load (rung V's reserved kind). The run of `tennisRanking` writes `ProjectFortress/demos/tennis051707`, its output file, which the gather removed.

The specification, built once on `main`'s text after its last edit, O's commit `1821603602` (`cd Specification/fortress && ./ant genSource && ./ant tex`): 'BUILD SUCCESSFUL' twice, and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` printed 0. The PDF is copied for the commit stage, as the gather's brief asks; the build's files were removed (`git clean -fXq -- Specification`).

## Rows opened

| Row | Rung | Section | Claim |
|---|---|---|---|
| 1382 | D | 5 | the compiled checker accepts a type that provides two dotted declarations of one name at one parameter type, one taking the tuple as one parameter, neither return type below the other and none at their meet (reproducer `none`; `compiler_tests/BridgeTieByPlaceCompiled` pins the program until the repair) |
| 1383 | D (skeptic) | 8 | against the one library, `SimpleMappedIndexed` has two getters `reverse`, `MappedGenerator`'s and `Indexed`'s, return types neither below the other, none at their meet (reproducer `none`) |
| 1384 | D (skeptic) | 7 | under walk, a numeral that is the body of a function expression whose return type is declared is not converted to that type (`tests/XXXNumeralAtFnExprReturnWalk.fss`) |
| 1385 | V | 4 | under walk, a top-level function more specific than a functional method of its name loads where the pair check orders the two, a plain one, and a generic one beside a method of a trait without static parameters (`tests/XXXPlainInsideTraitMethodRefusedWalk.fss`; also `XXXGenericInsidePlainTraitMethodRefusedWalk`) |
| 1386 | V | 4 | under walk, a top-level call that writes the static argument of two generic functions differing in their bounds is refused at the call (`tests/XXXGenericWrittenBoundsTopLevelWalk.fss`) |
| 1387 | V | 9 | under walk, a rank-3 array literal puts its horizontal elements on index 1, not its last (`tests/XXXRankThreeLiteralOrderWalk.fss`) |
| 1388 | V | 10 | on the compiled path under the one library, the ilk of a string literal is `FlatString` and of a `QQ` value `Ratio` (`one_library_tests/XXXObjectIlkAtTraitOneLibrary.fss`) |
| 1389 | O | 5 | the code generator names a generic dotted method's closure table by its erased header, so an object's two generic methods that differ only in `where` bounds write one field twice, 'ClassFormatError' (`compiler_tests/XXXWhereBoundMethodOverloadCompiled.test`) |
| 1390 | O (skeptic) | 5 | the compiled checker passes over a declaration whose size the call cannot fix to one that only a coercion makes applicable (reproducer `none`) |
| 1391 | O (skeptic) | 5 | the compiled checker orders a self-typed trait's dotted method by its self type, not its plain receiver (reproducer `none`) |
| 1392 | O (skeptic) | 4 | walk loads two generic declarations that overlap where one parameter is F-bounded and the other bounded by an object that extends that trait (reproducer `none`) |
| 1393 | O (skeptic) | 4 | under walk, a call of a generic functional method among overloads runs a declaration whose own `where` condition the argument breaks (reproducer `none`) |
| 1394 | O (skeptic) | 4 | walk loads an object that declares again without its `where` clause a generic method whose `where` condition in a trait bounds the method's own static parameter (reproducer `none`) |
| 1395 | O (skeptic) | 5 | both paths refuse an object whose generic method bounds its static parameter by a `where` condition, where the abstract method it implements has the bound in its header (reproducer `none`) |

Each was added with `ledger.py add` from its rung's `record.md`, in the section its record named, its placeholder (`NEW-D-1` to `NEW-D-3`, `NEW-V-1` to `NEW-V-4`, `NEW-O-1` to `NEW-O-7`, in that order) replaced by its number in the rung's REPORT.md and SKEPTIC.md before the rung's commit; no test or code file cited a placeholder. R-1392, R-1393 and R-1394 were run first on rung V's walk (above): their notes say they hold there too, in place of the drafts' "Its gated expected failure waits for climb batch 39c's walk rung V". Each new row that stays open has its clause on phase 4's list "Beside the steps" in `PLAN.md` but R-1387, whose fix waits for the curator's word on item 539 ("Items for the curator", below; "Left for the coordinator").

## Rows rewritten

- R-996 (D): its bridge's tie fixed by D's code (`compiler_tests/BridgeTieByPlaceCompiled`); its whole new line, the order of bytes that changes no method a call reaches, 17 of 241 classes of `CompilerBuiltin` between the two hash modes.
- R-1380 (D): its whole new line, the case `r.left.get = (0,0)` under the one library added (`one_library_tests/XXXPairOfNumeralsEqualsPair`), the notes cut back to what holds.
- R-1367 (V): its whole new line, traced to walk's unifier (`interpreter/evaluator/types/FTraitOrObject.java:303-310`, `types/FTypeOpr.java:61-66`), not small.
- R-323 (V): rewritten to what R-1023 measures; its "specific to a singleton object's field" was false.
- R-446 (O): its numeral half fixed; its whole new line states the `ee(a)` form that stands.
- R-1212 (O): its notes cut and the case of the bounds as `where` conditions added, which the checker now accepts.
- R-1314 (O's conditional rewrite): not written. V's commit closes R-1314 by `tests/GenericWhereBesideUnboundedWalk.fss`, so O's line falls away, as O's record says ("Where V closes the row nothing more is needed").
- R-641, after its close: its reproducer cell names its unit-test class, `ProjectFortress/src/com/sun/fortress/compiler/codegen/LocalTransactionCheckJUTest.java`, since `ledger.py close` takes no such class as `--test` (gather.1, below).

## Rows closed

Each by its rung's commit on `main` and its test, which passed on the merged tree above (`5392ffa5fc`):

- D, `1232ddc856`: R-641, `LocalTransactionCheckJUTest` (closed with `--test none` and the class named in its note and reproducer); R-957, `compiler_tests/NumeralGenericPlaceCompiled.test`, promoted from `XXXNumeralGenericPlaceCompiled`; R-962, `compiler_tests/SizeAsValueOverflowCompiled.test` (walk's `ZZ64` is R-387's); R-1329, `one_library_tests/OneLibraryVarargsNumeralsWide.test` (fixed by climb batch 39b's meeting rule; the test passes on the base); R-1280, `one_library_tests/OneLibraryRunRangeAtMost.test` (also `OneLibraryRunRangeEvery`, promoted from `XXXOneLibraryRunRangeEvery`).
- R-1130, by the base `229ff3c188`, as D's record gives it: its defect does not reproduce under its own condition (eight compiles on the base into caches with no analyzed `Executable` entry, eight passes), and no commit is traced; its test `tests/OverloadSingleParamUnbounded.fss`, which passed on the merged tree.
- V, `e3c1f54137`: R-894 (`CONTESTED`, settled by the triage's item 356; its claim, class and citation now walk's loading), `tests/GenericInsideTraitMethodRefusedWalk.fss`; R-1314, `GenericWhereBesideUnboundedWalk.fss`; R-1359, `CoercedTieGenericInstanceWalk.fss`; R-713, `OverloadTwoBoundsClosedTraitExclusionWalk.fss`; R-1358, `GenericMethodWrittenBoundsWalk.fss`.
- O, `1821603602`: R-786, `compiler_tests/ExclusionExcludingBoundsBox.test`, promoted from `XXXExclusionExcludingBoundsBox`; R-1037, `TraitMethodDiamondRedeclaredGenericCompiled.test`; R-871, `WhereBoundOverloadCompiled.test`.
- T, `b8b4a41d3b`: R-985, `tests/AtomicNestedReadsKeptWalk.fss`, promoted from `XXXAtomicNestedReadsKeptWalk`; R-952, `TryAtomicInsideAtomicWalk.fss`; R-1004, `AtomicNestedReadsKeptWalk.fss`, its race in the expected failure that the promotion ends (T.worker.1, T.skeptic.1).

Not closed: R-996 (its byte order) and R-446 (its `ee(a)` form). `ledger.py landing-check 229ff3c188c93d21a4996f08459e1e7f25c453a0` printed 16 findings before the closes (7 of the template, 9 `xxx-gone`, each a row that the batch closes) and 'no finding' after them.

## FACTS entries

- D (`1232ddc856`): F-460 added ("A compiled mutable local asks `BaseTask.inATransaction()` only where a closure, a local function or a task names it ..."), D's hand-over; F-347, F-129, F-140, F-455, F-443, F-232 and F-354 rewritten in D's record's words, F-455's tie and the ranges' own declarations stated before its limits, the limit that stays kept; F-12, F-358 and F-374, whose citation of R-641 for the check that a captured local or a `var` field keeps points to a closed row, rewritten to name that check by review-queue items 504 and 510.
- V (`e3c1f54137`): F-461 to F-464 added, V's four hand-overs, each its own subject (R-894's refusal, R-1359's coercion-only candidates, R-1358's written bounds at a dotted call, item 579's pair index), their detail pointed at V's report's sections, which have no heading per row; F-318, F-274, F-446, F-433, F-227 and F-277 rewritten in V's record's words, F-318 with R-1385's limit.
- O (`1821603602`): F-465 added ("The compiled overloading check reads a type parameter whose bounds meet only at Bottom as having no instance ..."), O's hand-over with its skeptic's limits, its detail naming O's `SKEPTIC.md`, "4. Findings and their homes"; F-258, F-277, F-372, F-27, F-446 and F-69 rewritten in O's record's words, F-277's `tint` stated before its limits, F-372 with R-1391 and F-69 with R-1390.
- T (`b8b4a41d3b`): F-466 and F-467 added, T's two hand-overs (walk's nested transactions and tryatomic inside atomic; the uncaptured local), the first naming its skeptic's cases and pointing to its `SKEPTIC.md`, "Corrections made"; F-401 rewritten in T's record's words.
- Step 7: no FACTS entry cites a file that `git diff --name-only 229ff3c188 HEAD` prints by its line (each of the 118 files' names searched in FACTS.md as `NAME:N`), so no citation was re-mapped.

The record-landing workflow's list "After run 3" (`explorations/coordinator/CLIMB-BATCH-39.md`, "For the record-landing workflow") names F-12, F-358, F-374, F-347, F-129, F-140, F-443, F-455, F-354, F-258, F-277, F-372, F-27, F-446, F-69, F-318, F-274, F-433 and F-227: each was rewritten above from its rung's record.

## Each rung: the skeptic's fixes and rulings, and the gather's corrections

### Rung D, `rung-compiled-transaction-numerals` (`1232ddc856`)

- Skeptic's corrections, no fix of the code: `2df5f506c8`, `ProjectFortress/one_library_tests/OneLibraryVarargsNumeralsWide.fss:18-20` compared `firstOf(1, 3000000000)` with a `ZZ64` 1 by `=`, which a `ZZ32` 1 passes too, now `kind(f) = "ZZ64"` and the value apart; `c306475378`, R-1384 and its expected failure `tests/XXXNumeralAtFnExprReturnWalk.fss`, walk's numeral at a function expression's declared return type; `949d7d811f`, the quotes that the section's steps 1, 6 and 7 ask in `record.md`, R-1383 (`SimpleMappedIndexed`'s two `reverse` getters, which the probe of ties printed) and R-1382's walk note.
- No contested ruling. No `leftForGather` item.
- The gather's corrections: `Specification/appendices/changes.tex:5708-5712`, the departures of rows 957 and 962: row 957's clause dropped, the compiled code making one value for each instance (`compiler_tests/NumeralGenericPlaceCompiled`), and row 962's compiled half now `IntegerOverflow` (`compiler_tests/SizeAsValueOverflowCompiled`), walk's `ZZ64` cited as row 387; `changes.tex:2314` and `Specification/basic/expressions/ranges.tex:59`, which stay true, cite row 387 for walk's `ZZ64` in place of the closed row 962, as D's REPORT.md, section 6, gives.

### Rung V, `rung-walk-overloading-names` (`e3c1f54137`)

- Skeptic's corrections: `a912fabe8c`, R-1385's cause widened to a generic top-level function beside a method of a trait without static parameters, which `traitMethodPairValid` never reaches, with its expected failure `tests/XXXGenericInsidePlainTraitMethodRefusedWalk.fss`; R-894's close given `--settled`, its walk claim and class; R-323's new line's citation of a section that does not exist. `2aa3b86fe3`, R-894's close's claim cut to 270 characters. Fix of the code without a change of behaviour: `3cc32ab702`, `declaredStrictlyBelow` and its comment moved from between `methodDeclaredBelow`'s comment and that method.
- No contested ruling. No `leftForGather` item.
- The gather's corrections: `changes.tex:3245-3247` and `:6904-6905`, R-713's pair, which the interpreter now loads and runs too, reading the bounds of `T` together through the `comprises` clause of `K`, in V's REPORT.md's words (section 9); V.worker.6 and V.skeptic.6 gave these to run 4's rung A, and the gather's step 3 asks them here.

### Rung O, `rung-checker-overloading-triage` (`1821603602`)

- Skeptic's corrections, no fix of the code: `4380efd4d9`, `ProjectFortress/compiler_tests/XXXSizedArmUnfixableRefused.fss:4`'s comment no longer cites a section that says nothing of a size a call cannot fix; `e848aa450e`, the numeral's refusal stated with its limits, the `where` fold's reach into the replace reading, the draft rows R-1390 to R-1395 from its programs, and the skill's two sentences that O makes false; `48af771cf3`, `tests/OverrideAfterWhereBoundWalk.fss` not reached by the change (the base refuses it the same way), so it joins the compiled list as a program that passed before too.
- No contested ruling.
- Left for the gather, and done: the count stage's checksum of the tracked `StaticChecker.java` refreshed to `db4c3a3b3ef728c4e49108afaf91eecb854b5967906e968bf9a8d7a2ca275b82` (`explorations/coordinator/tools/checker-count/run.sh:70`, `sha256sum` of `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java` on the merged tree), so the table's `#shadow` row no longer reads STALE; the draft rows R-1389 to R-1395 added and R-446's and R-1212's whole new lines applied, R-786, R-1037 and R-871 closed by their tests. Not done: the skill's sentences that O makes false, a skill text, for the skill writer ("Left for the coordinator", below).
- The gather's corrections: `changes.tex:3273-3283`, `tint`'s pair, on which the two paths now agree, the checker reading the reduction's parameter as having no instance, with the code generator's stop at a shared parameter name (row 1212) named; `changes.tex:6905-6908`, the clause that read no bound inside a static argument, now that the checker reads there whether the bounds meet at `BottomType` alone, in O's REPORT.md's words (section 10).

### Rung T, `rung-walk-transactions` (`b8b4a41d3b`)

- Skeptic's corrections, no fix of the code: `955691c8d7`, `tests/AtomicNestedReadsKeptWalk.fss` gains the case of a block nested two deep (`z`), which the base kept at 105 of 1,100; `ffdfa15518`, `tests/TryAtomicInsideAtomicWalk.fss` gains the cases of an exception out of a tryatomic inside atomic (its writes kept on the base) and of `abort()` inside it (the base ran the enclosing block without end); `80abcd89c5`, the record's FACTS hand-over and revival change name those cases.
- No contested ruling. No `leftForGather` item.
- The gather: no sentence of the specification is made false (T's REPORT.md, "Sentences of the specification made false"); R-1004 closed beside R-985 (T.worker.1).

### Text mismatches

None. Each correction of Appendix I states what the landed code does, and no rung's code disagrees with another rung's text: V's and O's corrections of the one sentence at `changes.tex:6902-6908` are each the code's, the interpreter loading R-713's pair (V) and the checker's reading of bounds inside a static argument (O).

## Files written from the journal

None. Each branch carried its REPORT.md, record.md and SKEPTIC.md, and no rung had a repair round or a judge, so no file was composed. No rung has a decision record. Each `record.md` was folded and not landed.

`filesMissing`: none.

## Not landed

None: every rung of this batch was approved and landed.

## Handover lines

- Rung D: Climb batch 39c, rung D, on `wip/rung-compiled-transaction-numerals` (`8352631979`), landed as `1232ddc856`: the compiled transaction check dropped at a mutable local that nothing captures (R-641, way 2 with the check kept where a block of the local's scope names it), a numeral's one value at a generic place (R-957), `IntegerOverflow` for a size of 2^31 or more read as a value (R-962), R-1329 and R-1130 closed by their runs, the bounded ranges of rank 2 and 3 given their own `every` and `atMost` (R-1280) and a bridge's tie taken by place (R-996, its byte order left); the count and the distance stay at 0, `Array2SliceAtNonzeroBase` rejoins the compiled list and `RangeBoundedEveryForward` joins it; R-1382 filed for the checker's Meet Rule at a tuple parameter, and its skeptic's R-1383 and R-1384.
- Rung V: Climb batch 39c rung V (`wip/rung-walk-overloading-names`, d0991fccc6), landed as `e3c1f54137`: walk refuses a top-level generic function more specific than a functional method (R-894), reads a `where` clause as a bound (R-1314), names strings and `QQ` by their traits in its ilk (items 466, 469), passes `m[i, j] := v`'s pair as one index (item 579), compares coercion-only candidates by declared domains (R-1359), loads R-713's two-bound pair, and reads a written static argument's bounds at a dotted call (R-1358); item 539 and R-1367 not small, and four new rows (R-1385 to R-1388).
- Rung O: Climb batch 39c's rung O, landed as `1821603602`: the compiled checker reads bounds that meet only at Bottom as no instance (R-786), a lower redeclaration of a self-typed generic trait's dotted method as more specific by its receiver (R-1037), a functional's own where constraint as its bound (R-871), and refuses a numeral's call that cannot fix its declaration's size (R-446's numeral half); ExclusionOracle deleted; item 455 needed no change; count and distance 0; the count stage's `STOCK_SHA` in `checker-count/run.sh` refreshed to `db4c3a3b…` in the same commit; R-1389 filed (an object's where-bounded generic methods fail to load), and its skeptic's R-1390 to R-1395.
- Rung T: Climb batch 39c's rung T, from `wip/rung-walk-transactions` (base 229ff3c188), landed as `b8b4a41d3b`: under walk a nested atomic block's parent answers for the nested block's reads at its commit and where an exception leaves it (R-985, `tests/AtomicNestedReadsKeptWalk`, promoted), tryatomic inside atomic is a nested transaction (R-952, `tests/TryAtomicInsideAtomicWalk`; the team's `tests/nestedTransactions3` line respelled), and a mutable local that one thread alone reaches takes no transaction bookkeeping where it is declared (fork T1, `tests/LocalRevertsInAtomicWalk`, a pass in `interpreter/evaluator/UncapturedLocals`): `ant testSystem` 978 tests, 0 failures, on 7307463f5f; no stage, all edits in walk; R-985, R-952 and R-1004 closed by the gather.

## Points to report

Every point below is reversible and holds no push (`holdsPush` false, `cannotBeUndone` false for each, by its rung's list). Lines are on the merged tree unless a commit is named; each rung's own files are edited by no other rung, so their lines are the branch's.

### Rung D

- Each row's fix as made: D's REPORT.md, section 8; R-641, `VarCodeGen.java:507-512` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/`), with `CodeGenMethodVisitor.java:51` (`atomicDepth`), `CodeGen.java:2676-2678` (`forAtomicBlock`'s depth) and `:5435`, `:5472-5488` (`mutableLocalUses`, `forLocalVarDecl`'s reading of the local's scope); R-957, `CodeGen.java:9114`, `:9132`, with `CodeGenClassWriter.java:69-85`; R-962, `compiler/runtimeValues/FZZ32.java:34`; R-996, `CodeGen.java:1288-1345`, `:1389`, `:1479` (`byPlace` and the bridge passes that take it); R-1280, `Library/RangeInternals.fss:654-655`, `:669-670`, `:766-769`, `:1158-1161`, and `Library/RangeInternals.fsi:271-284`.
- Each test failing on the base and passing after: D's REPORT.md, section 2, and its SKEPTIC.md, "What I checked", item 2 (`LocalTransactionCheckJUTest`'s failing run is on the base's code after the edit's first build). Promoted: `compiler_tests/XXXNumeralGenericPlaceCompiled` to `NumeralGenericPlaceCompiled`, `one_library_tests/XXXOneLibraryRunRangeEvery` to `OneLibraryRunRangeEvery`; `OneLibraryRunRangeAtMost` new.
- A row that turned out not to be small: R-996's remaining byte order, 17 of 241 classes of `CompilerBuiltin` that differ between the two hash modes (its whole new line, above); and way 2 as written, whose plain access outside the blocks to a local that a block names spins in `Transaction.TXReadLocation` (D's REPORT.md, section 1, R-641).
- A departure from fork D1's plain access: the check is kept at an access, outside the blocks, of an uncaptured local that an atomic block of its scope names (`VarCodeGen.java:507-512`; `ProjectFortress/src/com/sun/fortress/runtimeSystem/Transaction.java:300-365`), settled by the design's intent (D.worker.2, D.skeptic.2, below).
- Lines of tests changed: `println("REACHED")` dropped from the promoted `NumeralGenericPlaceCompiled.fss` and `OneLibraryRunRangeEvery.fss`; `ProjectFortress/one_library_tests/OneLibraryRunRangeAtMost.fss:10-12` compares typed pairs; the skeptic's `ProjectFortress/one_library_tests/OneLibraryVarargsNumeralsWide.fss:18-20`, `assert(firstOf(1, 3000000000) = e, ...)` now `assert(kind(f) = "ZZ64", ...)` and `assert(f = e, ...)`. No team line changed.
- The bytecode of an uncaptured local's access and the transaction probe's loops: `TxArray$Vec.sumN` 9 checks before and 0 after, `round` 8 and 0; TxArray round 3 from 20.75 to 8.03 ns an element, TxScalar from 23.81 to 23.62 (D's REPORT.md, section 1, R-641; the quotes in D's folded record, here in its commit's REPORT.md).
- The probe of ties: 20 ties, 16 at the rank-2 and rank-3 ranges' `every` and `atMost` between `BoundedRange`'s abstract declaration (`Library/FortressLibrary.fsi:2406-2407`) and `Range2D`'s and `Range3D`'s (`Library/RangeInternals.fss:221`, `:266`, `:286`, `:338`), which the place order would take for all 16 and step 7 removes; 4 at types the pass skips, three reductions with comparable candidates and `SimpleMappedIndexed` (R-1383) (D's REPORT.md, section 1).
- R-996's test on the base with both draws ('pairs wide wide pairs ...' by default, 'pairs wide pairs ...' under `hashCode=0`), every object 'wide' on the new code; `tests/Array2SliceAtNonzeroBase.fss` rejoins the compiled list (`explorations/compile-ladder/gate/suite-compiled.tsv:19`), PASS compiled on the new code, `AbstractMethodError` on the old (D.reserved.1).
- A program of the compiled tracks whose verdict changes, besides the rung's tests: `tests/RangeBoundedEveryForward.fss` joins the list (`suite-compiled.tsv:192` on the merged tree), PASS compiled on the new code and `AbstractMethodError` on the old, PASS under walk on both (D.reserved.2). Walk's 40 range tests unchanged, 'OK (40 tests)'.
- The two stages on the final code against the comparand: the count's diff against `explorations/compile-ladder/climb-batch-39b/gate/checker-count.txt` prints nothing (`#total 0`), `compare.sh` prints 'DISTANCE SAME   0'; `shadow-patch.py` and `add-patch.py` return 0, no anchor moved.
- Sentences of the specification made false: `Specification/appendices/changes.tex:5709-5715` at the base (rows 957 and 962's compiled half), corrected by the gather at `:5708-5712`; `changes.tex:2314` and `basic/expressions/ranges.tex:59` stay true, their citation moved to row 387 (D's REPORT.md, section 6).
- Open rows that cite a file edited stay (P-180; fork X3): D's REPORT.md, section 9 (`CodeGen.java`'s 40 rows, R-1368, R-1369, R-1371, R-1244, R-408, R-446, `RangeInternals.fss`'s rows).
- Files edited beyond those named: `CodeGenMethodVisitor.java:51`, `CodeGenClassWriter.java:69-85`, `Library/RangeInternals.fsi:271-284`, `ProjectFortress/one_library_tests/XXXPairOfNumeralsEqualsPair.fss`, and the skeptic's `ProjectFortress/tests/XXXNumeralAtFnExprReturnWalk.fss`.
- The model line: none; microGPT's compiled kernels lose the checks at their uncaptured locals, which no program of the gate times.

### Rung V

- Each row's fix as made: V's REPORT.md, section 1; `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:966-1010` (`traitMethodPairValid`, `topLevelInsideMethod`, R-894), `:1359-1440` (`excludesAtMeet`, `boundsMeetNoValue`, R-713), `:2819-2955` (`bestMatchWithCoercion`, `coercedMoreSpecific`, R-1359), `:3173-3229` (`instanceHolding`, `withinWhere`, R-1314); `values/DottedMethodApplication.java:153-266` (R-1358); `interpreter/evaluator/LHSEvaluator.java:43-89` (item 579); `interpreter/glue/prim/ObjectPrims.java:49-67` and `interpreter/evaluator/types/LanguageTypes.java:13-48` (items 466, 469).
- Each test failing on the base and passing after: V's REPORT.md, section 2 ('Tests run: 11,  Failures: 9' on the base); promoted `XXXGenericWhereBesideUnboundedWalk`, `XXXSubscriptAssignTupleIndexWalk` and `XXXGenericMethodWrittenBoundsWalk` to their plain names, and `GenericInsideTraitMethodWalk`, which asserted the load, to `GenericInsideTraitMethodRefusedWalk`; `GenericMethodWrittenBoundBrokenWalk` fails on the base (V's SKEPTIC.md, F1); the skeptic's `XXXGenericInsidePlainTraitMethodRefusedWalk` green on the rung's code and red when changed (F2).
- Rows not small: item 539 (R-1387; `Library/FortressLibrary.fss:3368-3392`, `tests/array3test.fss:15-22`, `tests/arrayTest2.fss:17-24`, `tests/BadBounds.fss:36-40`), the ask below; R-1367, traced to walk's unifier (`interpreter/evaluator/types/FTraitOrObject.java:303-310`, `types/FTypeOpr.java:61-66`); R-894's plain and generic-beside-plain-trait cases past `traitMethodPairValid` (R-1385).
- Lines of tests changed, and team lines respelled: the team's `ProjectFortress/tests/StringTests.fss:82` and `:84` ("FlatString" and "CatString" to "String") and `:97` (a `typecase`, the value kept); the revival's `StringPieces.fss`, `StringMembersPromisedWalk.fss`, `ExportAlignedMembersWalk.fss` (by `pieceKind`) and `FlatTowerRungF.fss:59,61,63,65,67,117,125,135,136,137` (': Ratio' to ': QQ'); `OverloadTwoBoundsClosedTraitExclusionWalk.test`, the refusal, deleted (V's REPORT.md, section 6).
- Each ladder program of step 1 that walk loads or refuses after R-894's fix: `ladder.sh` at `d0991fccc6`, all 14 'walk=0', cold 'walk-cold=0'; the skeptic's cold `W04Forward`, rc 0, 'loss = 2.0245645145698967'. None refused.
- R-1358's trace: `DottedMethodApplication.genericOverloadsAt` and `typeApply`'s single branch (`values/DottedMethodApplication.java:183-205` and `:157-165` at `229ff3c188`) admitted methods by `OverloadedFunction.compatible`; the fix was small (V's REPORT.md, section 4).
- Sentences of the specification made false: `changes.tex:3245-3247` and `:6906-6908` at the base, R-713's pair, corrected by the gather at `:3245-3247` and `:6904-6905` in V's REPORT.md's words (section 9).
- Open rows that cite a file edited stay (P-180; fork X3): V's REPORT.md, section 12 (22 rows citing `OverloadedFunction.java`; R-1318 and R-104 citing `LHSEvaluator.java`; R-272 citing `LanguageTypes.java`).
- Files edited, for `STAGE_BLIND`: every path under `interpreter/evaluator/`, `interpreter/glue/`, `tests/`, `one_library_tests/` or `explorations/`; test files beyond those named, `StringPieces`, `StringMembersPromisedWalk`, `ExportAlignedMembersWalk`, `FlatTowerRungF`, and `one_library_tests/XXXObjectIlkAtTraitOneLibrary` with `ObjectIlkAtTraitOneLibraryLink.test` (R-1388's home 2); the skeptic's `tests/XXXGenericInsidePlainTraitMethodRefusedWalk` pair and `OverloadedFunction.java`'s move.
- The reserved point, a program of the system suite, a team demo or a ladder program of step 1 that walk now refuses at load: none (the ladder above, the 52 demos below, and `ant testSystem` on `d0991fccc6`, 983 tests, 'Failures: 0, Errors: 0' in each shard, V's REPORT.md, section 2).

### Rung O

- Each row's fix as made: R-786, `TypeSchemaAnalyzer.emptyWithBounds` and `noInstance` (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:523-536`); R-1037, `OverloadingChecker.withDeclaredReceiver`, `toMethodArrowsWithReceivers`, `lowerByReceiver`, `checkOverloading` (`scala_src/typechecker/OverloadingChecker.scala:241-320`, `:577`, `:724-725`, `:784-786`); R-871, `boundedStaticParameters`, `toFunctionArrows`, `ownStaticParamsApart`, which also reaches `paramsWithoutSelf`, the replace reading of `providedAndOverridden`; R-446's numeral form, `Functionals.checkApplicableWithInference` (`scala_src/typechecker/impls/Functionals.scala:285-290`); `ExclusionOracle` deleted with its imports.
- Each test failing on the base and passing after; promoted `XXXExclusionExcludingBoundsBox` to `ExclusionExcludingBoundsBox` (`ProjectFortress/compiler_tests/ExclusionExcludingBoundsBox.test:1-5`); on the base 'Tests run: 10,  Failures: 10' (O's REPORT.md, section 2).
- Rows not small: R-446's `ee(a)` form, dispatch to the sized arm (its new line; the fork below), and its sibling R-1390, a sized declaration passed over to one that only a coercion makes applicable (`Functionals.scala:1125`); item 455 had no defect at the base.
- Lines of tests changed, and programs of the gated tracks that the checker now refuses: `ProjectFortress/compiler_tests/LiteralDefaultCompiled.fss:28` and `InferO2Pos.fss:7`, their sized `ee` respelled without the unused size, values kept; their `ee(5)` is now refused (O.reserved.1).
- The two stages and the checker's timing: count 0, distance 0 ('DISTANCE SAME 0'), `#crash none`; the `#shadow` row read STALE until `run.sh`'s checksum was refreshed in O's commit on `main`; worker 76.5 s on the base and 86.3 s on the change, skeptic 75.1 s and 79.0 s (O's REPORT.md, section 6; SKEPTIC.md, section 1).
- Sentences of the specification made false: `changes.tex:3273-3283` and `:6906-6909` at the base, corrected by the gather at `:3273-3283` and `:6905-6908` in O's REPORT.md's words (section 10).
- Open rows that cite a file edited stay (P-180; fork X3): O's REPORT.md, section 13.
- Files edited beyond those named: `compiler_tests/LiteralDefaultCompiled.fss`, `compiler_tests/InferO2Pos.fss`, `explorations/compile-ladder/gate/suite-compiled.tsv:185`; tests not named, `WhereBoundMethodOverloadCompiledLink.test` and `XXXWhereBoundMethodOverloadCompiled`.
- The reserved point, a program of the compiled tracks that the checker now accepts or refuses besides the rung's tests: `InferO2Pos` and `LiteralDefaultCompiled`'s `ee(5)` (O.reserved.1); `tests/OverrideAfterWhereBoundWalk.fss` is refused the same way by the base's checker, so the rung does not reach it, and it joins the list as a passing program (`suite-compiled.tsv:185`; O's SKEPTIC.md, section 3).

### Rung T

- Each row's fix as made: R-985, `Transaction.recordRead`, `answerForReadsAtParent`, `commit` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/transactions/Transaction.java:148`, `:161`, `:268`), `ReferenceCell.getValue`, `addReaderFor` (`interpreter/env/ReferenceCell.java:183`, `:197`, `:241`), `BaseTask.giveUpTransaction`, `leaveTransaction` (`interpreter/evaluator/tasks/BaseTask.java:147`, `:164`); R-952, `Evaluator.forTryAtomicExpr` (`interpreter/evaluator/Evaluator.java:217-246`); fork T1, `UncapturedLocals` (`interpreter/evaluator/UncapturedLocals.java:1-123`), `ReferenceCell.Local`, `BaseEnv.variableCell` and `putVariable` (`interpreter/evaluator/BaseEnv.java:600-628`).
- Each test failing on the base and passing after: on the base 'FAIL: a ZZ32: 265 =/= a ZZ32: 400', 'FAIL: x = 131 of 1100 ..., u = 109 of 1100 ...', 'Tests run: 4,  Failures: 2'; on `7307463f5f` 'OK (26 tests)'. Promoted `tests/XXXAtomicNestedReadsKeptWalk.fss` to `AtomicNestedReadsKeptWalk.fss`; `TryAtomicInsideAtomicWalk.fss` new; `LocalRevertsInAtomicWalk.fss`, the guard, green on both.
- Lines of tests changed, and team lines respelled: the team's `ProjectFortress/tests/nestedTransactions3.fss:31`, `assert(count, successes, "TryAtomic should be flattened to a noop")` now `assert(count, successes + failures, "each tryatomic inside atomic succeeds or throws TryAtomicFailure")`; the skeptic's widening of `AtomicNestedReadsKeptWalk.fss:70-74` (`z = 1100` added) and `TryAtomicInsideAtomicWalk.fss:23-51` (four assertions); the team's comments removed with their code at `Evaluator.java:220-221` and `BaseTask.java:151-153` (at `229ff3c188`).
- The count of the transaction log's entries for an uncaptured local: 20,054 live `ValueNode`s on `229ff3c188`, 54 on `7307463f5f`; declared outside the block, 20,054 both; the race tests PASS in every run (T's REPORT.md, its tables).
- Sentences of the specification made false: none (`grep -rn '~985\b\|~952\b' Specification --include=*.tex` prints nothing).
- Open rows that cite a file edited stay (P-180; fork X3): `Evaluator.java`, R-144, R-29, R-919, R-1318, R-50, R-480, R-746, R-1040, R-1041, R-1042, R-1164, R-1085; `BaseEnv.java`, R-1036, R-1176, R-845; `ReferenceCell.java`, R-948 (compiled runtime); `nestedTransactions3.fss`, R-353 (compiled tryatomic).
- Files edited, for `STAGE_BLIND`: none beyond the section's list; `interpreter/env/ReferenceCell.java` lies outside the brief's stage-blind folders, and no class outside `interpreter/` names it.
- The reserved point, a program of the system suite whose verdict changes besides the rung's tests: none ('Failures: 0' over 978 tests of `ant testSystem` on `7307463f5f`; the skeptic's 26 transaction programs, old against new, the same verdicts). The team's `nestedTransactions3.fss:31`, which the rung respelled, is listed among T's lines of tests above, not as a reserved point, since T reports the point as none.

### The reserved points filed

Each changes what a program does or accepts and lands with its default, as landed, by the coordinator's rule for a reversible reserved point. None is consequential: no model line changes in any rung, and none touches microGPT or its helper files.

- D.reserved.1: `tests/Array2SliceAtNonzeroBase.fss`, compiled under the one library, died with `AbstractMethodError` on the base and passes on D's code; it rejoins the gate's compiled list (`explorations/compile-ladder/gate/suite-compiled.tsv:19`). Default: as landed.
- D.reserved.2: `tests/RangeBoundedEveryForward.fss`, compiled under the one library, died with `AbstractMethodError` on the base and passes on D's code; it joins the compiled list (`suite-compiled.tsv:192`). Default: as landed.
- O.reserved.1: the checker now refuses `ee(5)` beside `ee[\nat n\](x: ZZ32)` and `ee(x: Any)`, 'Could not infer static argument nat n without context', which two gated programs wrote: `ProjectFortress/compiler_tests/LiteralDefaultCompiled.fss:28` and `ProjectFortress/compiler_tests/InferO2Pos.fss:7`, respelled without the unused size, their values kept. Default: as landed.

## Items for the curator, and where each is in `PLAN.md`

Of the 35 items, two are a fork and an ask: the fork is already held under "Pavol's answers, in the order they are needed", and the ask is filed under "Off the path, parked", in "Climb batch 39c, listed for his review". The others are settled fixes or questions of form. Each was read against its ledger row, POSITIONS, FACTS and the text before it was routed. Each settled fix that owes work has a clause on phase 4's list "Beside the steps" (the list for the batch after, as "Where we stand", "Next" names it), on the line of its area: "The checker:" (`PLAN.md:91`), "Walk:" (`:92`), "The code generator:" (`:93`), "The library:" (`:94`).

| Id | Kind | Settled by, or section | Where |
|---|---|---|---|
| D.worker.1, D.skeptic.1 | settled fix | `Specification/advanced/overloading.tex`, "The Meet Rule for Dotted Methods" | "The checker:" line, "from its rung D: R-1382, the compiled checker's Meet Rule for dotted methods not read where one declaration takes a tuple", with `compiler_tests/BridgeTieByPlaceCompiled` to become a test of the refusal |
| D.worker.2, D.skeptic.2 | settled fix, done now | the design's intent and plain sense: a nested block's commit hands its writes to the enclosing transaction (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Transaction.java:300-365`) | done in `1232ddc856` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:507-512`) |
| D.worker.3, D.skeptic.3 | settled fix | P-173 | "The checker:" line, "with R-1380's repair, its case under the one library, `r.left.get = (0,0)`" |
| D.skeptic.4 | settled fix | `Specification/advanced/overloading.tex`, "The Meet Rule for Dotted Methods" | "The library:" line, "R-1383, `SimpleMappedIndexed`'s two `reverse` getters" |
| D.skeptic.5 | settled fix | P-173 and `Specification/basic/expressions/literals.tex`, "Literals" | "Walk:" line, "R-1384, a numeral that is a function expression's body" |
| O.worker.1 | form, done | the record's own tool | done in `1821603602`: `explorations/coordinator/tools/checker-count/run.sh:70` refreshed to `db4c3a3b…`, the skeptic's `leftForGather` item |
| O.worker.2, O.skeptic.1 | fork | none on record: P-40 names "the declaration that it would choose", and the specification does not describe a size that only dispatch reaches (`Specification/appendices/changes.tex:6886-6889`) | already in `PLAN.md`: "Pavol's answers, in the order they are needed", item 17, "R-446: a call whose argument's static type lies above a sized declaration's domain ..." (`PLAN.md:154`), review-queue item 35; not written again. Its case now: `ee(a)` for `a: Any` compiles at `ee(x: Any)` and dies in the sized arm, 'NumberFormatException' (R-446's new line) |
| O.worker.3, O.skeptic.2 | settled fix | P-151 and P-45 | "The code generator:" line, "From rung O of climb batch 39c (same record): R-1389, an object's two generic dotted methods" |
| O.worker.4, O.skeptic.3 | settled fix | P-173 and `Specification/basic/inference.tex:75-77` | "The checker:" line, the clauses already there for R-1373 and for `idg(0.5)` (R-1381), with the gather's pointer "R-1373's clause above and the clause on `idg(0.5)`, which is R-1381, each traced by rung O" |
| O.skeptic.4 | settled fix | P-46 and P-40 | "The checker:" line, "From rung O of climb batch 39c (same record): R-1390" |
| O.skeptic.5 | settled fix | P-157 | "The checker:" line, "R-1391, a self-typed trait's dotted method ordered by its self type" |
| O.skeptic.6 | settled fix | P-45 and P-151 | "Walk:" line, "From rung O of climb batch 39c (same record), each an expected-failure walk test owed now that rung V's walk has landed: R-1392 ...; R-1393 ...; R-1394" |
| O.skeptic.7 | settled fix | P-151 | "The checker:" line, "R-1395's checker half", and "Walk:" line, "R-1395's walk half" |
| T.worker.1, T.skeptic.1 | settled fix, done | the ledger's form: R-1004's claim is the race of an expected failure that the promotion ends | done in `5392ffa5fc` (R-1004 closed beside R-985) |
| T.worker.2, T.skeptic.2 | form | left for the coordinator | below: `.claude/skills/fortress-repo/references/gate.md:40`, for the skill writer |
| V.worker.1, V.skeptic.1 | ask | the triage's answer to item 539 is on record; the team's library and tests, which the triage did not cite, read it another way at rank 3 | "Off the path, parked", "Climb batch 39c, listed for his review", "V.worker.1 and V.skeptic.1 of climb batch 39c's rung V, asked: item 539's triage answer ..." (`PLAN.md:373`) |
| V.worker.2, V.skeptic.2 | settled fix | `Specification/basic/overloading.tex:80-84`, `Specification/basic/components/source-code.tex:264-265` and the triage's item 356 | "Walk:" line, "From rung V of climb batch 39c (same record): R-1385", after an audit of the library |
| V.worker.3, V.skeptic.3 | settled fix | P-45 and F-433 | "Walk:" line, "R-1386, a top-level call that writes the static argument of two generic functions" |
| V.worker.4, V.skeptic.4 | settled fix | `Specification/basic/overloading.tex`, "Overloading Resolution" | already on the "Walk:" line, climb batch 39b's gather's clause "R-1367, walk running the plain declaration ..."; the gather adds "R-1367's clause above now has its trace" |
| V.worker.5, V.skeptic.5 | settled fix | P-167 | "The code generator:" line, "from its rung V: R-1388, the compiled path's ilk under the one library" |
| V.worker.6, V.skeptic.6 | settled fix, done now | the code (`tests/OverloadTwoBoundsClosedTraitExclusionWalk.fss`) | done in `e3c1f54137`: `Specification/appendices/changes.tex:3245-3247` and `:6904-6905`, by the gather's step 3, not left to run 4's rung A |
| D.reserved.1, D.reserved.2, O.reserved.1 | reserved points, not consequential | landed with their defaults | done in `1232ddc856` and `1821603602`; listed above, "The reserved points filed", for the landing's one line |
| gather.1 | form | left for the coordinator | below |

### The gather's own points

- gather.1, form: `ledger.py close` refuses a unit-test class under `ProjectFortress/src` as its `--test`, "is not a file under the test folders" (`explorations/coordinator/tools/ledger.py:542`), though R-409, R-415 and R-730, closed before, carry such a class as their reproducer; R-641, whose test is `compiler/codegen/LocalTransactionCheckJUTest`, was closed with `--test none` and the class named in its note, then its reproducer cell rewritten to the class's path, which the template accepts. The tool could take a `*JUTest.java` under `ProjectFortress/src` as a test.

No text mismatch arose (above), and no item of the gather's met the test of "Points to report" as a fork or an ask.

### Not put into `PLAN.md`

None unrouted. O.worker.2 and O.skeptic.1 are not written again, since item 17 holds R-446; T.worker.2, T.skeptic.2 and gather.1 are the coordinator's (below).

## Left for the coordinator

- The steps that `explorations/coordinator/CLIMB-BATCH-39.md`, "After the landing", leaves after this run: the ladder run again on the landed build (`explorations/compile-ladder/plan-38/probes/ladder.sh`), its count and walls reported to the curator; `PLAN.md`'s phase 4 line for run 3 (`PLAN.md:48`, "Climb batch 39c") and "Next" (`PLAN.md:12`), and step 2's walls cut to what the batch leaves, as R-1280's wall at `PLAN.md:53`, which D closes; the review queue, consequential forks only; the post-batch review of run 3.
- The skill's sentences that the batch makes false, for the skill writer, which the batch does not edit (`.claude/` is not the gather's): the list "After run 3 (D, O, V)" of `CLIMB-BATCH-39.md`, "For the skill writer" (`references/compiler.md`, the bullets on R-957's numeral at a generic place, R-962's `java.lang.Error`, R-786's bounds and R-1037's redeclaration; `references/interpreter.md`, R-962's `ZZ64`, which stays for R-387, R-894's generic inside a functional method's domain, the bullet on 'Ambiguous coercion' with coercion only, which R-1359's fix makes false, and the bullet on R-713's pair in "What walk checks"); O's skeptic's `leftForGather` item 3, `references/compiler.md`, "The checker's gaps", the bullets "Overloads:" (`tint` refused, R-786) and "Inheritance:" (R-1037 refused and not settled), whose true words O's folded record gave, quoted below from its section "Sentences of the skill that this rung makes false" (the record is on O's branch, `8e2b4a0e0d`); and T.worker.2 and T.skeptic.2, form, `references/gate.md:40`, which tells the gate that `tests/XXXAtomicNestedReadsKeptWalk` can print `PASS` and fail by R-1004's race, which no longer applies: the test is `AtomicNestedReadsKeptWalk`, a plain pass, and R-1004 is closed.
  O's record's words for the two bullets:
  - `.claude/skills/fortress-repo/references/compiler.md`, "The checker's gaps", the bullet "Overloads:": "The paths differ on `tint[\T extends Red\](x: Box[\T\])` beside `tint[\T extends Blue\](x: Box[\T\])`, ... The checker refuses it, because `Box[\Bottom\]` lies in both domains, and walk loads it. ... The checker's refusal is a defect (ledger R-786). A test of the pair asserts that it is valid, as an `XXX` test". True: both paths accept the pair (with its second parameter named apart, R-1212), the checker reading a parameter whose bounds meet only at `Bottom` as having no instance, and `compiler_tests/ExclusionExcludingBoundsBox` asserts it.
  - The same section, the bullet "Inheritance:": "the checker refuses an object that reaches a generic self-typed trait's method along two paths, ... 'There are multiple declarations of m with the same parameter type'. ... The specification's section "Method Declarations" ... does not settle which is right. Assert neither path's answer in a test (ledger R-1037)." True: the checker accepts the object and the lower declaration runs on both paths, as `compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled` asserts; the triage's item 559 settled it.
- gather.1, form: `ledger.py close` and a unit-test class as a row's test (above).
- review.1, form (the merged-diff review's): `explorations/coordinator/POSITIONS.md:31` cites `Library/RangeInternals.fss:1312-1350` for the parallel range's split, whose `red.join(loop'(lo,mid-1),loop'(mid,hi))` stood at `:1326` at the base and stands at `:1354` after rung D's lines above it; the citation was already off before this batch (`51d6c49eb8` moved it), and POSITIONS is the curator's record, so the review left it for the coordinator's pass at the landing.
- R-1387, item 539's order, a new row that stays open with no clause on the list for the batch after: its fix waits for the curator's answer to the ask filed under "Climb batch 39c, listed for his review" (`PLAN.md:373`); its expected failure `tests/XXXRankThreeLiteralOrderWalk.fss` holds the triage's answer as it stands.
- Defects that a landed rung's REPORT.md or SKEPTIC.md gives as read in the code with no run that shows it, each with the probe owed:
  - T: `ReadSet(ReadSet)` copies nothing, since `myAdd` iterates the new set's own empty list (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/transactions/ReadSet.java:38-42`), so `ReferenceCell.cleanup`'s "readers must be preserved" (`interpreter/env/ReferenceCell.java:101-107` at the base) keeps none; T's REPORT.md, "Defects, each with its home", and its SKEPTIC.md, "Defects", say the readers it drops are ended transactions or ancestors of the writer. Probe owed: a walk program at four threads in which a cell's log is cleaned (`cleanup`) while a transaction that has read the cell is still active and is neither ended nor an ancestor of the writer, then a write by another transaction, checking that the reader is aborted.
  - T, not a defect but a behaviour read in the code: a transaction that a writer has aborted now runs on through its own uncaptured locals until it touches a shared cell, begins a nested block or reaches its commit (`ReferenceCell.Local.getValue`, `assignValue`; T's SKEPTIC.md, "The failure-mode question"). Probe owed: an atomic block that a writer aborts early and that then loops over an uncaptured local, timing the wasted run and checking that no value of it escapes.

## PLAN.md and review-queue.md lines that name a closed row

Printed after `5392ffa5fc` by the brief's command (`N=641|713|786|871|894|952|957|962|985|1004|1037|1130|1280|1314|1329|1358|1359`); none is changed here, for the coordinator's pass at the landing:

- `explorations/coordinator/PLAN.md:53` (R-1280): the walls F-443 names, "R-1280, a rank-2 range's `every`, whose repair climb batch 39 traced to the library", stated as a wall still standing.
- `PLAN.md:77` (R-962): the Q-walk line, "walk's `ZZ64` for a size of 2^31 or more read as a value is R-962"; walk's half is R-387 now that R-962 closes on its compiled claim.
- `PLAN.md:83` (R-1329): "Into climb batch 39, beside its target", the audit's R-1329, a generic varargs call that raises `CastError` compiled, stated as owed.
- `PLAN.md:84` (R-641, R-952, R-985): the same list, transactions, two rungs, stated as owed.
- `PLAN.md:87` (R-1130): the same list, "R-1130 closed: ... It closes by the commit that cured it", stated as owed.
- `PLAN.md:89` (R-871, R-1314): the same list, R-1314 with R-871, stated as owed.
- `PLAN.md:90` (R-1314): the same list, "Beside R-1314, the C5 probe's row", rung V's repair (R-1359) stated as owed.
- `PLAN.md:92` (R-1358): the "Walk:" line, climb batch 39's gather's clause on R-1358, a dotted call that writes a generic method's static argument, stated as open.
- `PLAN.md:94` (R-1280): the "The library:" line, climb batch 39b's gate judge's judge-gate.1, R-1280 widened to `atMost` and `BoundedRange2D`'s abstract `every` and `atMost`, with `Array2SliceAtNonzeroBase` to rejoin the list, stated as owed; D did it.
- `PLAN.md:134` (R-641): phase 6, "The transaction checks around mutable variables (R-641)", stated as a cost to be understood first.
- `PLAN.md:224` (R-786): "Held for his answer: `tint` (R-786; review-queue item 9)", stated as held.
- `PLAN.md:260` (R-713): C.skeptic.1 of climb batch 15 with climb batch 21's X items, "should a meet over a type parameter be excluded through a closed trait's `comprises` clause (R-713)?", stated as a question.
- `PLAN.md:287` (R-786): review-routed.2 of climb batch 19's merged-diff review, "`tint` (R-786, `CONTESTED`) is home 3", a test owed.
- `PLAN.md:316` (R-871): review-routed.3 of climb batch 24's merged-diff review, R-871's reproducer `none`, a test owed.
- `explorations/coordinator/review-queue.md:255` (R-786): item 192, "the tint rung (R-786, item 9) writes in the same passage".
- `review-queue.md:353` (R-985): item 506, settled, "R-985 holds the repair".
- `review-queue.md:362` (R-985, R-1004): item 531, R-985's expected-failure walk test and R-1004's race.
- `review-queue.md:442` (R-786): item 9, settled by the triage, `tint` valid.
- `review-queue.md:445` (R-962): item 34, "Fix for climb batch 39: R-962".
- `review-queue.md:466` (R-894): item 356, settled by the triage, R-894 named `CONTESTED`.
- `review-queue.md:471` (R-957): item 450, "Fix for climb batch 39: R-957".
- `review-queue.md:475` (R-962): item 461, R-962 named `CONTESTED`, settled by the triage.
- `review-queue.md:499` (R-1037): item 559, "Fix for climb batch 39: R-1037, whose 'not decided' goes".
- `review-queue.md:778` (R-952, R-985): item 635, answered, walk to fix R-985 and R-952.
- `review-queue.md:839` (R-786): item 296, P-45's pairs (R-786, R-787, R-788).
- `review-queue.md:865` (R-957): item 440, "item 450 (R-957)".
- `review-queue.md:866` (R-962): item 441, "a size of 2^31 or more is item 461 (R-962)".
- `review-queue.md:878` (R-957, R-962): item 449, "R-962 and R-446 stay open in items 461 and 35".
- `review-queue.md:973` (R-786): a merged entry, "`tint`, R-786 (item 189, into item 9, one question)".

## Revival changes, for the skill writer

One subsection per landed rung, its "Revival change" section from its `record.md` word for word, as the rung last wrote it, but for the one sentence of rung V's item 3 that the merged-diff review corrected ("The merged-diff review's corrections", below).

### Rung D, `rung-compiled-transaction-numerals`: the code generator's transaction check, a numeral's one value, a size read as a value and a bridge's tie, with the ranges' own declarations

Revival change: none. Each change makes the compiled path do what the specification and the decisions on record already say, and walk does too: one value for a numeral's place (P-176), `IntegerOverflow` for a size beyond `ZZ32` read as a value (P-40, P-161), the ranges' `every` and `atMost` answering what walk answers. The team's code generator checked for a transaction at every access of a mutable local (`VarCodeGen.java` at `a874948ac`), and this rung drops the check where it cannot change what a program does: one thread alone reaches a local that nothing captures, and an atomic block undoes only what existed before it began (`Specification/basic/expressions/atomic.tex:63-67`). The bridge pass that takes a tie's candidates by place is the revival's own code.

### Rung V, `rung-walk-overloading-names`: walk's overloading checks and the names of its native objects

#### The change

1. A string's ilk. The team's walk named a string by the object that holds it: its test asserts `"Hello".ilkName` is `FlatString` and a `CatString`'s ilk `CatString` (`ProjectFortress/tests/StringTests.fss:82` and `:84` at `a874948ac`). The tree now names every string by its trait, `String`, and a value of `QQ` by `QQ` (`tests/StringIlkWalk.fss`, `tests/RatioReadAtQQWalk.fss`); a program tells the pieces of a string apart by a `typecase` on `FlatString`, `CatString`, `SubString` or `EmptyString`. The reason: walk's own type text and inference already read a string at `String` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/LanguageTypes.java:13-32` at `229ff3c188`, read), and the ilk of a value now agrees with the static argument inferred from it. The compiled path under the one library still names the objects (`one_library_tests/XXXObjectIlkAtTraitOneLibrary`, an expected failure).
2. A pair subscript assignment. The team's walk passes `m[i, j] := v` as the value and two indices (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:43-58` at `a874948ac`), which only a declaration taking the indices apart accepts; its library declares such a form beside the one-index form of `Array2` and `Array3` for that reason (`Library/FortressLibrary.fss:2329` and `:2718` at `a874948ac`). The tree passes `(i, j)` as the one index where no declaration takes them apart (`tests/SubscriptAssignTupleIndexWalk.fss`), as the read `m[i, j]` does. The reason: a tuple of indices is an index, so `m[i, j]` and `m[i, j] := v` subscript at the same index; the compiled path already passes it so (`one_library_tests` and `compiler_tests` of the subscript pair).
3. A top-level function more specific than a functional method. The team's specification makes it a static error (`Specification/basic/overloading.tex:80-84`, `basic/components/source-code.tex:264-265`), and the team's compiled checker refuses it; the team's walk had no check of a generic function beside a generic trait's method, and the revival's first such check loaded this shape. The tree's walk refuses a top-level generic function so beside a functional method of a generic trait (`tests/GenericInsideTraitMethodRefusedWalk.fss`); a plain one beside a functional method, and a generic one beside a functional method of a trait without static parameters, still load (`tests/XXXPlainInsideTraitMethodRefusedWalk.fss`, `tests/XXXGenericInsidePlainTraitMethodRefusedWalk.fss`; R-1385). The reason: the specification's rule, and both paths must accept the same pairs.

#### Provenance

Climb batch 39, run 3 (39c), rung V, on the curator's go for the batch. 1: review-queue items 466 and 469, settled by the triage of 2026-12-08 with P-167. 2: review-queue item 579's walk half, settled by the triage with P-156. 3: review-queue item 356, settled by the triage, row R-894.

### Rung O, `rung-checker-overloading-triage`: the checker's overloading

**The change.** The team's compiled checker built each functional's arrow for the overloading check from its header's static parameters alone (`OverloadingChecker.toFunctionArrows`, `getStaticParameters(f, true)`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:131` at the base), and read a self-typed trait's dotted method with its self type as receiver everywhere in that check (`toMethodArrows`, `:209-219` at the base). The tree now reads a `where` constraint on a functional's own static parameter as that parameter's bound in the overloading check, so two generic overloads that differ only in their where clauses over excluding traits are valid, and a where-bounded generic beside an unbounded one is the more specific (`compiler_tests/WhereBoundOverloadCompiled`, `WhereBoundBesideUnboundedCompiled`); it reads a parameter whose bounds meet only at Bottom as having no instance, so `tint[\T extends Red\](x: Box[\T\])` beside `tint[\U extends Blue\](x: Box[\U\])` is valid (`compiler_tests/ExclusionExcludingBoundsBox`); and it reads a self-typed generic trait's dotted method declared again by a lower trait as more specific by its plain receiver, so the object that reaches both runs the lower (`compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled`). The reasons: a where condition on a function's own static parameters bounds them, and the specification's where clauses state conditions on static parameters (`Specification/basic/trait-parameters.tex:331`); no instance of a type is Bottom (`Papers/Variance/rules.tex:159`); a trait inherits a declaration from each supertrait unless it declares one at the same parameter types, so an object that declares neither inherits both, and the lower is the more specific by its receiver (`Specification/basic/traits.tex:584-590`); the team's checker refused each of these valid programs ('There are multiple declarations of h', 'Invalid overloading of tint', 'There are multiple declarations of m with the same parameter type'), where walk loads the first two.

**Provenance.** Review-queue items 9, 559 and 460 and ledger rows R-786, R-1037 and R-871, answered by the triage of 2026-12-08 with P-48, P-151 and P-40; climb batch 39c, rung O.

### Rung T, `rung-walk-transactions`: walk's transactions

**The change.** The team's walk ran `tryatomic` inside an open transaction as plain code of that transaction (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:220-225` at 229ff3c188, under 'Inside a transaction tryAtomic is a noop'), and the team's test asserted it (`ProjectFortress/tests/nestedTransactions3.fss:31` at 229ff3c188, `assert(count, successes, "TryAtomic should be flattened to a noop")`). The tree now runs it as a nested transaction, which a conflict or `abort()` fails with `TryAtomicFailure` and whose writes an exception discards (`tests/TryAtomicInsideAtomicWalk.fss`; `tests/nestedTransactions3.fss` asserts `count = successes + failures`). The reason: `Specification/basic/expressions/atomic.tex:45-48` says tryatomic acts exactly like atomic except that it may throw `TryAtomicFailure`, and `:77-81` that implicit threads synchronize through nested atomic expressions; run as plain code, 400 updates in the arms of a parallel `for` inside atomic kept 265, a tryatomic's write was kept when an exception left it, and `abort()` inside it ran the enclosing block again without end (`Specification/advanced/parallelism-locality/transactions.tex:15-18`, `:34-37`: `abort()` abandons the innermost atomic expression, and a tryatomic so aborted throws `TryAtomicFailure`). The team's walk also let an atomic block lose what a nested block read: a read recorded the nested transaction (`interpreter/env/ValueNode.java:66-68`), which a writer no longer aborts once it has ended (`:98-99`), and a transaction that an exception left stayed active (`interpreter/evaluator/tasks/FortressTaskRunner.java:142-147`). The tree now makes the parent answer for those reads, at the nested commit and when an exception leaves the nested block, discards the writes of a block that does not commit at once, and runs a nested block again where a writer aborted it before its exception (`tests/AtomicNestedReadsKeptWalk.fss`). The reason: `atomic.tex:72-75`, an inner atomic expression is atomic within the outer, and the outer with respect to everything outside it; measured, 131 and 109 of 1,100 updates kept.

**Provenance.** Review-queue item 635, answered by the curator on 2026-12-08 and widened to walk ("fixed together, made correct and faster at the same time"); ledger rows R-985 and R-952; fork T1 of `CLIMB-BATCH-39.md`, default taken; climb batch 39c, rung T.

## The merged-diff review's corrections

The review's commit, "Fold the review's corrections", after the gate's step 7:

- FACTS sentences that the batch's code made false and that no rung's record rewrote: F-258 (walk's exclusion at the meet reads a `comprises` clause for a static parameter of two or more bounds, `boundsMeetNoValue`, rung V's R-713); F-344, F-328 and F-123 (walk's ilk names a string object and a `Ratio` by `String` and `QQ`, and walk instantiates a generic at `QQ` from a `Ratio`, rung V's items 466 and 469); F-349 (the coercion tie at a generic instance, fixed by rung V's R-1359, no longer an open defect); F-452 (walk passes a pair subscript assignment's indices as one index, rung V's item 579); F-446 (a generic functional method's own `where` clause is not read among overloads, R-1393); F-27 (the source of the compiled refusal of its `where` pair, rung O's REPORT.md, section 5).
- Appendix I, the entry "The numeral types, their conversion and their default" (`Specification/appendices/changes.tex:5376`, its effect): the interpreter's departure of R-1384, a numeral that is a function expression's body at a declared return type, which rung D's skeptic filed and no correction named.
- R-387: its whole new line holds walk's `ZZ64` for a size of 2^31 or more read as a value, which R-962's close (`5392ffa5fc`) and `changes.tex` hand to it by the triage's answer to items 34 and 461, and names `tests/NatBigSizeWalk.fss`, which asserts that `ZZ64`.
- This record: rung D's points, "Each row's fix as made", cited R-641's `CodeGen.java` lines for R-996 and R-996's for R-641; rung V's revival change, item 3, said that walk refuses a top-level generic function more specific than a functional method; it does so beside a functional method of a generic trait only (R-1385, `tests/XXXGenericInsidePlainTraitMethodRefusedWalk.fss`).
- `PLAN.md`, phase 4's list "Beside the steps": review-routed.1 ("The code generator:" line), R-1212's gated `XXX` test of `tint`'s pair with both parameters named `T`, the form that rung O respelled to `U` at `compiler_tests/ExclusionExcludingBoundsBox.fss:11`; review-routed.2 ("Walk:" line), `tests/NatBigSizeWalk.fss`, which asserts walk's `ZZ64` at a size read as a value that the triage's answer to items 34 and 461 forbids.
- Rows from step 7's failing candidates: R-1396 (the one library's checker refuses `truncate(-2.5)` as ambiguous between `RR64`'s and `QQ`'s, `tests/ExportAlignedMembersWalk.fss:49`), R-1397 (`tests/ExportAlignedMembersWalk.fss:121` ill-typed under the static rules) and R-1398 (`tests/StringPieces.fss` ill-typed at seven calls); with them review-routed.3 ("The checker:" line) and review-routed.4 ("Test edits that the static rules ask" line). The other failing candidates are held by R-353, R-405, R-537, R-1212, R-1245, R-1275, R-1276, R-1277, R-1279, R-1385 and R-1388, or are the compiler's prelude's (P-38), or refusals on both paths that a walk `.test` key cannot name.
