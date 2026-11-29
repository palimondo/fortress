# Rung B of climb batch 36b: OPLUS, NAND, NOR and majority of booleans in the one library

- problem: ledger row 1121; walk on the base refuses `t OPLUS f`, 'Operator OPLUS is not defined.' (`explorations/compile-ladder/plan-36/probes/fixes-36.md:17`)
- spec: `Specification/basic-lib/booleans.tex:122`, `:128-129`, `:131` (trait `Boolean`'s `⊕`, `⊼`, `⊽` and `majority`), with the properties `:134`, `:137-138` and the entries `:241-247`, `:284-294`, `:305-309`
- precedent: `opr EQV` and `opr NEQV` beside `opr <->`, `Library/FortressLibrary.fsi:2792-2794`, `Library/FortressLibrary.fss:4922-4924` (F-403)
- deviation: the four are top-level declarations over booleans, not methods of `Boolean` with `self` as the specification (`booleans.tex:122-131`) and the prelude (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:464`, `:469-470`) write them: `Library/FortressLibrary.fsi:2795-2798`
- deviation: `majority` declares the return type `Boolean`, which the specification's header leaves out: `Specification/basic-lib/booleans.tex:131`
- deviation: `NOR` follows the trait's property `(a NOR b) = NOT (a OR b)`, not the entry's sentence, which describes `OR`: `Specification/basic-lib/booleans.tex:138`, `:293-294`
- historical: `Library/FortressLibrary.fsi:2795-2798`, `Library/FortressLibrary.fss:4925-4928`

## What changed and why

The specification gives the trait `Boolean` the operators `⊕` (`OPLUS`), `⊼` (`NAND`) and `⊽` (`NOR`) and the method `majority` (`Specification/basic-lib/booleans.tex:122`, `:128-129`, `:131`). The compiler's prelude declares the three operators as methods of its `Boolean` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:464`, `:469-470`) and no `majority`; the one library declared none of the four. So walk, and the compiled path under the one library, refused `t OPLUS f`, and the switch-over would drop the prelude's three (row 1121).

The one library now declares, beside `opr <->`, `EQV` and `NEQV` (fork B1):

    opr OPLUS(a: Boolean, b:Boolean):Boolean = if a then NOT b else b end
    opr NAND(a: Boolean, b:Boolean):Boolean = NOT (a AND b)
    opr NOR(a: Boolean, b:Boolean):Boolean = NOT (a OR b)
    majority(a: Boolean, b: Boolean, c: Boolean):Boolean = if a then b OR c else b AND c end

(`Library/FortressLibrary.fss:4925-4928`; the api's headers at `Library/FortressLibrary.fsi:2795-2798`). `OPLUS`'s body is `XOR`'s (`.fss:4914`), since the specification says `⊕` "does the same thing as" `⊻` (`booleans.tex:247`); `NAND` and `NOR` are the trait's properties (`:137-138`), as `NEQV`'s body is `NOT (a EQV b)`; `majority` is true where two or three of its arguments are (`:308-309`). The prelude gains nothing (P-37). Commits: `2a30121186` (the library and the tests), `728b29a9c4` (the suite list).

The tests:

- `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss`, promoted from `XXXBooleanOplusNandNorMajorityWalk.fss` (`git mv`): over all four pairs of booleans, `a OPLUS b` and `a ⊕ b` equal `a XOR b`, `a NAND b` and `a ⊼ b` equal `NOT (a AND b)`, `a NOR b` and `a ⊽ b` equal `NOT (a OR b)`; over all eight triples, `majority(a, b, c)` equals `(a AND b) OR (a AND c) OR (b AND c)`; and the XXX test's own value checks are kept (`t OPLUS f`, `t NAND t`, `f NOR f`, two `majority` calls). The XXX test's other three value checks (`t OPLUS t`, `f NAND t`, `t NOR f`) are cases of the property loops.
- `ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority.fss` and `.test`: a `compile` test that the compiled checker accepts the four under the one library, in the form of `OneLibraryBooleanEquivalence.test`.

## The failing runs and the passing runs

Walk, on the base's library (before the library edit):

    echo "Expected failure: BooleanOplusNandNorMajorityWalk red, walk stops on 'Operator OPLUS is not defined.' (Tests run: 1, Failures: 1)"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-boolean-operators-one-library/h1 ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss

    # harness-one 2026-11-29T18:47:05Z; tree 557de08c7d; nproc=4; load 1.36 5.22 6.71; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache empty
     UNEXPECTED exception
        Variable majority is not defined.
        Operator OPLUS is not defined.
    Tests run: 1,  Failures: 1,  Errors: 0

The run prints 'Operator OPLUS is not defined.', 'Operator NAND is not defined.', 'Operator NOR is not defined.' and 'Variable majority is not defined.', each at several sites: the failure expected, and the four names that row 1121 lists.

The one library, on the base's library (the run ended at about 18:51:45Z, before the library edit):

    echo "Expected failure: OneLibraryBooleanOplusNandNorMajority compile red, the checker refuses OPLUS, NAND, NOR and majority as undefined (FAILURES!!!, one failure, OneLibraryComponents passing)"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh olbase ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryBooleanOplusNandNorMajority.test

    ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority.fss:8:12:
        Operator OPLUS is not defined.
    File OneLibraryBooleanOplusNandNorMajority.fss has 8 errors.
    FAILURES!!!
    Tests run: 15,  Failures: 1,  Errors: 0

The fourteen components compiled OK; the eight errors are the four names, two sites each.

After the edit (walk reads the library again; no build is needed for an edit of `Library/`):

    explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-boolean-operators-one-library/h1 ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss ProjectFortress/tests/BooleanEquivalenceWalk.fss ProjectFortress/tests/FileConversion.fss ProjectFortress/tests/fmTest2.fss ProjectFortress/tests/fmTest3.fss ProjectFortress/tests/XXXextendOprParam2.fss

    . interpret tmp/rung-boolean-operators-one-library/h1/tests/BooleanOplusNandNorMajorityWalk
    PASS
     OK (time = 574ms)
    OK (6 tests)

`FileConversion`, `fmTest2` and `fmTest3` declare their own `OPLUS` (on a program's trait `dna`, on `ZZ32` and on an object `rat`), now in one overload set with the library's: each passes. `XXXextendOprParam2`, whose trait takes an operator parameter named `OPLUS`, still fails as expected, on its `where` clause, 'Chicken must subtype Monoidish[\Chicken,EGG\]', not on `OPLUS`.

`ant testOneLibrary`, on `2a30121186`, after the last edit of code:

        [junit]  compile .../ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority  OK (time = 196ms)
        [junit] Tests run: 51, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 301.589 sec
    BUILD SUCCESSFUL
    Total time: 5 minutes 6 seconds

This is the last run of each test after the last change of code; the edit changes no Java or Scala, so no whole suite runs (`tests-running.md`, "When to run a whole suite"): the onelibrary track is the one that the edit of `FortressLibrary` asks for.

## The interpreter's suite on the compiled path

A list under `tmp/` of the new program and of the programs of `tests/` that declare their own `OPLUS`, each under both libraries, run by `explorations/coordinator/tools/suite-compiled/run.sh <list> - tmp/.../suite tmp/.../suite-out`:

    LISTED	8	PASS 5	FAIL 3	LEAVES 0	GONE 0
    FAIL	prelude	tests/BooleanOplusNandNorMajorityWalk.fss	compile exit 255: File BooleanOplusNandNorMajorityWalk.fss has 3 errors.
    FAIL	one	tests/FileConversion.fss	compile exit 255: File FileConversion.fss has 1 error.
    FAIL	prelude	tests/FileConversion.fss	compile exit 255: File FileConversion.fss has 31 errors.

`BooleanOplusNandNorMajorityWalk` passes under the one library and joins `explorations/compile-ladder/gate/suite-compiled.tsv` there (`728b29a9c4`). Under the prelude it is refused, 'Variable majority is not defined.' (three sites), since the prelude gains nothing (P-37). `fmTest2` and `fmTest3`, already listed under the one library, pass under both. `FileConversion` stays off the list: under the one library its one error is in the library's `File.fsi:84` against `FileSupport.fsi:100`, 'the return type of File.FileReadStream->Generator[\Char\] ... should be a subtype of the return type of FileSupport.ReadStream->Generator[\String\]', which the edit does not reach; it stopped at typecheck before too (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv:249`).

## The stages

Both ran once, on `2a30121186`, the final code: the later commit `728b29a9c4` changes only the suite list.

The count (`explorations/coordinator/tools/checker-count/run.sh`), against `explorations/compile-ladder/climb-batch-36/gate/checker-count.txt`: `diff` prints nothing, exit 0. Every component 0, `#total 0`, `#crash none`.

The distance (`explorations/coordinator/tools/distance/run.sh`), against `explorations/compile-ladder/climb-batch-36/gate/distance.txt`:

    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-36/gate/distance.txt tmp/rung-boolean-operators-one-library/distance-postedit.txt
    DISTANCE SAME   0

`dist-post/errors.tsv` holds its header only, as does `explorations/compile-ladder/gate/distance-sites.tsv`: no site moved.

The edit changes no checker code, so the checker's time section of `compiler.md` does not apply.

## Where the fix belongs, and the precedent

`explorations/coordinator/map/spec-to-implementation.md:322` puts `Boolean` in `Library/FortressLibrary.fsi` for the one library and in `CompilerBuiltin.fsi:453` for the prelude, which P-37 closes to new declarations. The one library writes every boolean operator top-level over two booleans: `XOR`, `OR`, `AND` (two forms each for the last two), `NOT`, `->` (two forms), `<->`, `EQV` and `NEQV`, eleven declarations at `Library/FortressLibrary.fsi:2784-2794`, none a method of `Boolean`, whose declaration `value object Boolean` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:184`) holds no operator. Climb batch 35b's rung E repaired the sibling row 184 in that form (F-403), at two sites (`EQV`, `NEQV`); this rung adds the four of row 1121 in the same form, and no other site of row 1121 exists: before the edit, none of `OPLUS`, `NAND`, `NOR` and `majority` was declared over booleans anywhere in `Library/` or `ProjectFortress/LibraryBuiltin/` outside the prelude (the competing-name grep below). Other entries of the specification's list (`booleans.tex:111-132`) that the one library may lack, as juxtaposition of two booleans, are outside row 1121 and were not checked.

## Competing declarations

`grep -rlnw majority` and `grep -rlnwE "OPLUS|NAND|NOR|⊕|⊼|⊽"` over `ProjectFortress/tests`, the other test folders, `test_library`, `Library`, `LibraryBuiltin`, the demos, `explorations/apl` and `explorations/run-c4/src`, and `ProjectFortress/src/com/sun/fortress/` for `majority`: no other `majority` outside `Library/incomplete/` (not on the source path); `OPLUS` declared by programs over their own types (`tests/FileConversion.fss:67-94`, `tests/fmTest2.fss:15`, `:22`, `tests/fmTest3.fss:15`, `:22`, an operator parameter in `tests/XXXextendOprParam2.fss:15`, compiled tests `compiler_tests/InferCallArgumentMultifix.fss:7-8`, `ExpectedTypeChoice.fss:10-11`, `InferRepeatedOperatorContext.fss:8`, and the demos `BirdCount1m`, `1n`, `1o` and `1p` over their trait `dna`, `Words` and `wordcount2` over their `WordState`), the library's own `Monoid[\T, opr OPLUS\]` parameter, inside a comment (`Library/FortressLibrary.fss:3475-3478`), and the prelude's three; no `NAND` or `NOR` outside the prelude. `Boolean` is a value object, which excludes every trait it does not extend, so none of these overlaps the library's four; the walk programs among them pass above, and the compiled tests compile under the prelude, which this rung does not change. The demos were not run (the brief leaves them to the gather).

## What the specification settles

The four names, their operands and their values: `⊕` the same as `⊻` (`booleans.tex:247`), `⊼` false only where both are true (`:286-287`), `majority` true where two or three are true (`:308-309`). For `⊽`, the entry's sentence (`:293-294`), 'returns false if both arguments are false; otherwise it returns true', describes `OR`; the operator's name ('not or') and the trait's property `(a NOR b) = NOT (a OR b)` (`:138`) say the other. The library and the test follow the property; the sentence stays as it is and waits for the curator (item E.skeptic.3 of climb batch 35b), as the brief says.

## Old against new

- The test program, under walk: the failing run above (base), then the passing run (edit).
- A program over the APL experiments' `AplCore` (the reserved point), on the edit only, once: `tmp/rung-boolean-operators-one-library/apl/AplBooleanOperators.fss`, which imports `AplCore.{...}`, applies its `≡` and `≢` to an `RR64`, and the library's `∧`, `⊕`, `⊼`, `⊽` and `majority` to booleans, run from `explorations/apl/base` with `bin/fortress walk`:

      AplCore x EQV x: 1.0, AplCore NEQV x: 1.0
      t AND f: false
      t OPLUS f: true, t NAND t: false, f NOR f: true, majority(t, f, t): true

  `AplCore` declares none of the four names (`grep -n "⍲\|⍱\|⊕\|⊼\|⊽\|NAND\|NOR\b\|OPLUS" explorations/apl/base/*.fs*` prints nothing); its own `∧` and `∨` are over `RR64` arrays (`explorations/apl/base/AplCore.fsi:383-395`). A first form of the program, which applied `AplCore`'s `∧` to two vectors, stopped in `AplCore`'s own `aplVec`, 'Unification error: Closure/Constructor for fill param 1 (v:RR64) got arg FnExpr ...' at `explorations/apl/base/AplCore.fss:52`: row 1117, held already, and not reached by the edit.

## Sentences of the specification made false

`grep -rn '~1121' Specification --include=*.tex` prints nothing. No Appendix I entry and no `\note` or `\revision` box names these operators (`grep -n -i boolean Specification/appendices/changes.tex` gives lines 103, 4212, 4260, 4276 and 5759, none on them). None made false.

## Points to report

- The declarations as written, and their place: `Library/FortressLibrary.fsi:2795-2798`, `Library/FortressLibrary.fss:4925-4928`, beside `opr <->`.
- The tests, each failing on the base and passing after: `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss:1`, `ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority.test:1`.
- The onelibrary track, and the two stages' tables on the final tree against the comparand: `ant testOneLibrary` 51 run, 0 failures; count identical; `DISTANCE SAME 0`.
- A file edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv:24`, the new program under the one library, as the brief's step 10 asks.

No step taken cannot be undone or acts against a decision on record.

## Decisions

1. Top-level declarations over booleans (fork B1), not methods of `Boolean`. Ways not taken: functional methods `opr OPLUS(self, other: Boolean)` in `Boolean`, the specification's and the prelude's form, which the one library's `value object Boolean` in `FortressBuiltin.fsi:184` does not use for any operator; a declaration in the prelude, which P-37 forbids.
2. `majority` a top-level function of three booleans (fork B1). Way not taken: a functional method `majority(self, other1, other2)` of `Boolean`, the specification's; the call `majority(a, b, c)` reads the same either way.
3. `NOR` as `NOT (a OR b)`, the trait's property (`booleans.tex:138`). Way not taken: the entry's sentence (`:293-294`), which describes `OR`; the brief leaves that sentence to the curator.
4. The bodies: `OPLUS` as `XOR`'s body, `if a then NOT b else b end`, rather than `a XOR b` or `a =/= b`: the library's own `XOR` body, and no call of `=` (as `EQV`'s body calls none, F-403); `NAND` and `NOR` as `NOT` of the library's `AND` and `OR`, the properties, as `NEQV` is `NOT` of `EQV`; `majority` as `if a then b OR c else b AND c end`, one test of `a`, rather than `(a AND b) OR (a AND c) OR (b AND c)`, which the test uses as its oracle so that body and test are two forms.
5. The promoted test checks each operator by the trait's properties over every pair and `majority` over every triple, keeps five of the XXX test's value checks, and checks the symbol spellings `⊕`, `⊼`, `⊽`. Way not taken: keeping only the XXX test's eight value checks.
6. The one-library test is a `compile` test, as its precedent `OneLibraryBooleanEquivalence.test`. Way not taken: a run test, which the brief does not ask; the program's run under the one library is covered by the suite list's run of `BooleanOplusNandNorMajorityWalk`.
7. The suite list: the new program under `one`, placed in byte order (`LC_ALL=C sort -c` passes).

## Defects and their homes

- Row 1121, the four missing: home 1, repaired; `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss` and `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`. Row 1121 rewritten (reproducer the promoted test, notes as they stand now) for the gather to close.
- Row 1117, `AplCore`'s `fill` with a function: met in passing, already held; no new record.
- The NOR sentence (`booleans.tex:293-294`): held in row 1121's notes and item E.skeptic.3; kept in the rewritten row's notes.

No new row.

## For FACTS

See `record.md`.
