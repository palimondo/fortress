# Rung B of climb batch 39b: the skeptic's check

One launch of the skeptic worked this rung. Head judged: `5d5d9821f1`, the worker's last commit. My commits: `765edac16b` (a defect of the change), `9c1c0b0b53` and `37b693df61` (corrections), then this file.

**Verdict: approved.** The rung is right with one fix of mine, settled by the specification; no fix is contested.

## The finding that changed code: an operator on literals was assigned after the earlier elements

R-1318's compiled half assigned directly every tuple element that `readsNoVariable` took, "a literal, or an operator applied to such expressions" (`AssignmentAndSubscriptDesugarer.scala:148-153` at `5d5d9821f1`). An operator that the numeral fold leaves, a division by zero or a program's own operator, then ran in the assignment phase, after the elements before it were assigned. `Specification/basic/expressions/bindings.tex:48-55`, "Assignments": "In the first, the evaluation phase, the right-hand-side expression is evaluated ... After the outer implicit thread group completes normally, the assignment phase begins." Fork B1 (`explorations/coordinator/CLIMB-BATCH-39.md:825`) asks the direct assignment for "an element that reads no variable".

My programs, under `tmp/rung-shared-numerals-library/skeptic/`: `TupleAssignRaise.fss`, `(x, y) := (5, 1 DIV 0)` in a `try` that catches `DivisionByZero`, then `x`; `TupleAssignReads.fss`, `(counter, y) := (10, 1 BUMP 2)` for a top-level `var counter` and `opr BUMP(a: ZZ32, b: ZZ32): ZZ32 = counter + a + b`, then `y`. Each compiled against the compiler's prelude.

| program | walk, old code | walk, rung | compiled, old code | compiled, worker's head | compiled, my fix |
|---|---|---|---|---|---|
| `TupleAssignRaise`, `x` | 0 | 0 (1 and 4 threads) | 0 | 5 | 0 (1 and 4 threads) |
| `TupleAssignReads`, `y` | 3 | 3 (1 and 4 threads) | 3 | 13 | 3 (1 and 4 threads) |

The commands: `bin/fortress P.fss`; `bin/fortress compile P.fss && bin/fortress run P` with the rung's build, `FORTRESS_THREADS` 1 and 4 where the table says so; the old code by `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39b <tree>/tmp/old-caches` with the same arguments. The worker's head, compiled:

    caught DivisionByZero
    x after the raising tuple assignment:
    5
    y after (counter, y) := (10, 1 BUMP 2):
    13

The fix (`765edac16b`): `readsNoVariable` takes an operator only where the numeral fold makes it one constant, through the fold's own constant forms (`constantOf`), exposed as `IntegerLiteralFoldingVisitor.isConstant` (`compiler/desugarer/IntegerLiteralFoldingVisitor.java:151`); the element is folded by a fresh visitor, as `NumeralFoldJUTest` folds one expression. `-0.5`, `2 + 3` and `1/4` stay direct; `1 DIV 0` and `1 BUMP 2` keep their temporaries, as on the base. Ways not taken: numerals and their negation alone, which would leave `2 + 3` at its temporary's default, against P-173's "Any other result is one exact constant that converts as a numeral does at a number type" and the worker's argued case; a copy of the fold's forms in the desugarer, a second definition of a constant.

The test, `compiler_tests/TupleAssignRightSideFirstCompiled` (the two programs' cases, asserted, with `counter` assigned). On the worker's head, before my edit:

    Expected failure: TupleAssignRightSideFirstCompiled red on the worker's head: the link passes and the run fails at 'FAIL:  a raise in the right-hand side assigns no variable', since 1 DIV 0 is assigned directly after x := 5, and PASS is not printed
    $ explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skhead ProjectFortress/compiler_tests TupleAssignRightSideFirstCompiled.test
    . link ProjectFortress/compiler_tests/TupleAssignRightSideFirstCompiled  OK (time = 3114ms)
    FAIL:  5 =/= 0; a raise in the right-hand side assigns no variable
    Tests run: 2,  Failures: 1,  Errors: 0

(The prelude's two-value `assert` prefixes its message with the values; the assertion is the one the line names.) On the base's code, `old-fortress.sh ... junit <tree>/ProjectFortress/compiler_tests/TupleAssignRightSideFirstCompiled.test`: `. run ... PASS`, `OK (2 tests)`. On the fix, after its build and the library order:

    Expected: TupleAssignRightSideFirstCompiled green on the fix, and the team's XXX6at an expected failure with its pinned lines unchanged
    $ explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skfix ProjectFortress/compiler_tests TupleAssignRightSideFirstCompiled.test
    . run ProjectFortress/compiler_tests/TupleAssignRightSideFirstCompiled (686ms) PASS
    OK (2 tests)
    $ (cd ProjectFortress && ../bin/fortress junit $PWD/compiler_tests/XXX6at.test)
     Saw expected failure
    OK (1 test)

Settled: `bindings.tex:48-55` above, and fork B1's "an element that reads no variable" (`CLIMB-BATCH-39.md:825`). The worker's report does not argue for the behaviour the fix changes: it names the raise as a limit (REPORT.md section 2, record.md's FACTS entry, "Limits"), and its decision "Not taken: any element without a variable reference, since a call would move its effects after earlier assignments" holds for an operator, which is a call.

Limits of the fix, by reading and by two probes against the one library (`TupleAssignFoldForms.fss`, `TupleAssignNegativeArith.fss`, `SingleAssignNegativeArith.fss`, compiled with `FORTRESS_LIBRARY=one FORTRESS_CACHES=<tree>/ProjectFortress/test-caches/fast-onelibrary` after `ant testFast`): `(q, y) := (1/4, 2)` at `QQ` printed 'quotient at QQ: 1/4', `(s, y) := (-0.5, 3)` at `RR32` '-0.5', `(n, y) := (2 + 3, 4)` at `NN32` '5'. An operator that the fold leaves and that cannot raise, as a wrapping or bitwise one, keeps its temporary, as on the base. A negative constant with a radix point reached by arithmetic, `0.25 - 0.75`, keeps its temporary too, since a lone element's fold meets no prefix minus to write it with (`IntegerLiteralFoldingVisitor.written`); at `RR32` the single assignment is refused alike, 'Could not assign an expression of type RR64 to variable r of type RR32.', for `r := 0.25 - 0.75` and for `(r, y) := (0.25 - 0.75, 2)`, so I filed that refusal as NEW-B-1 (below). At `QQ` I did not probe it.

## The other checks

1. **The stages.** Both started together at 10:37:31 (call `eY8Kd2`), on `9536fce37f`, after the worker's last change of code (the `simpleChar` edit, 10:35:14, call `se32fu`). Read from its files: `diff explorations/compile-ladder/climb-batch-39/gate/checker-count.txt` against its count table prints nothing (total 0, crash none); `explorations/coordinator/tools/distance/compare.sh` against `climb-batch-39/gate/distance.txt` prints 'DISTANCE SAME   0'. No edit is under `scala_src/`, so no timing run. The report's tables are those of the worker's head; my fix changes the desugarer and the fold's file after them, and the gate's tables on the merged tree are the record.
2. **Test first**, read in the worker's transcript. Walk: call `DuT5BL` (10:08:45) echoed four "Expected failure:" lines and ran `harness-one.sh` on the base's code before any library edit (`List` at 10:33:31, `FortressLibrary` 10:34:25, `simpleChar` 10:35:14): 'Missing expected refusal at load', 'UNEXPECTED exception', 'FortressException: CastError', 'FAIL: a Boolean: false =/= a Boolean: true; char(-1) raises IntegerOverflow', 'Tests run: 6,  Failures: 3'. Compiled `char`: `qh3sG8` (10:09:38), 'FAIL:  the helper raises IntegerOverflow at -1', 'Tests run: 2,  Failures: 1'. One library: `YGEFkc` (10:09:53) ended before the `PhaseOrder` edit (10:13:38) and its build (10:13:58), with the two refusals REPORT.md quotes; the tuple test, revised twice, was run again on the old code with four errors. Each passes on the worker's last runs (REPORT.md sections 1 to 5, `ant testOneLibrary` 'Tests run: 120').
3. **The diff.** `PhaseOrder`'s two orders now hold the fold where `compilerPhaseOrder` and `interpreterPhaseOrder` do (`PhaseOrder.java:108-150`). `AnyList` keeps `||` alone, as P-151 says. `CastError extends UncheckedException`, as triage item 278 says. The `char` helper raises outside 0 to `Character.MAX_CODE_POINT`, as the prelude's `makeCharacter` (`LibraryBuiltin/CompilerBuiltin.fss:1018-1022`). The desugarer: the finding above.
4. **Precedents.** The worker followed `compilerPhaseOrder`, the prelude's `makeCharacter`, `simpleIntArith`'s raise and `MatchFailure`. The fold's own `constantOf` is the device my fix reuses.
5. **The tests.** Each exercises its defect. The checker refuses `ListAddLeftForeignElementRefusedWalk` as walk does (P-45), in the worker's compiled suite run (REPORT.md section 7): 'Could not check method invocation List.List[\ZZ32\].addLeft', '- ZZ32->List.List[\ZZ32\] is not applicable to an argument of type String.' `CastErrorUncheckedWalk`'s comment named files without sections; corrected (`9c1c0b0b53`).
6. **My programs** beyond the table above. `ListAddLeftJoin.fss` under walk, old code and rung alike: `addLeft` on a comprehension of three objects, on an empty one, and `||` of a `String` list and a `ZZ32` list print 4, 1 and 3. `CharRange.fss` under walk, the rung: -1, 1114112, -2147483648 and 2147483647 raise `IntegerOverflow`; 0, 55296 and 1114111 answer a `Char`; uncaught, 'IntegerOverflow' at the call; the old code answers a `Char` for each.
7. **Homes.** As REPORT.md section 12 gives them; my defect, home 1 (`TupleAssignRightSideFirstCompiled`); NEW-B-1, home 2.
8. **The ledger.** `ledger.py find --open` on "tuple assignment", "CastError", "checked exception", "code point", "addLeft", "typecheck key", "prefix minus", "negated numeral" and "folded constant" finds no row that the rung's fixes close beyond its section's, and none that holds NEW-B-1's case (R-1179 is the prelude's `-0.0`; R-956 a component with no prefix minus; R-1328 `QQ`). R-956 cites `IntegerLiteralFoldingVisitor.java`, which my fix edits: it stays, its repair is in the fold's choice of operator, not this change. Rung N closes R-1295 on its branch (its `record.md:35`, `NumeralArrayLiteralMixedElement` promoted), so record.md's conditional line for 1295 falls away. Rung W's `forAssignment` change converts a single assignment only (`lhsSize == 1`), so `XXXTupleAssignNumeralsWalk` should stay an expected failure on the merged tree.
9. **The report.** Its five provenance lines open to what they claim. One sentence of REPORT.md section 2 was false, "which no later element can observe unless it raises" (`1 BUMP 2` reads `counter`'s new value); a note follows it, and record.md's FACTS entry and Revival change now describe the fixed rule (`37b693df61`). No sentence of the specification is made false: the `CastError` sentences describe the Draft's `check` methods (`appendices/changes.tex:845-861`, `:894`, `basic-lib/numbers.tex:239`, `basic-lib/basic-integers.tex:336`), and `basic-lib/exception.tex` lists no exception's kind.
10. **Competing declarations.** None of the added test components, `readsNoVariable` or `isConstant` has another declaration in the test corpora or `ProjectFortress/src/com/sun/fortress/`. `compiler_tests/patternMatching1.fss` declares its own `CastError extends CheckedException` against the prelude, unchanged.
11. **Failure modes.** R-857 turns a quiet value into `IntegerOverflow`; R-799 a quiet join into a refusal; R-1330 a refusal of `typecheck` into the acceptance `compile` gives; R-1318 a refusal into a conversion. None turns a loud failure into a quiet value.

## Corrections and the new row

- `9c1c0b0b53`: `tests/CastErrorUncheckedWalk.fss`'s comment cites "Casting" and "Types of Exceptions"; a comment only, run green in `ant testSystem` below.
- `37b693df61`: record.md and a note in REPORT.md for the fixed rule; NEW-B-1 in record.md, in the row template (`ledger.py check --rows` on it with a number in place of `NEW-B-1`: '1 rows, 0 fail the template'): against the one library the checker refuses `r: RR32 = 0.25 - 0.75`, 'Right-hand side has type RR64, but declared type is RR32.', where `-0.5` converts (P-173). Its test, `one_library_tests/XXXFoldedNegativeConstantAtRR32`: on the old code (`FORTRESS_LIBRARY=one old-fortress.sh ... <tree>/tmp/old-caches-one junit ...`) and on my fix ('Saw expected failure', 'OK (1 test)'); written for one run as `r: RR32 = -0.5`, then restored by `cmp`: 'Saw wrong failure. compile', 'Tests run: 1,  Failures: 1'.

## The whole suites after my last fix

The code of `765edac16b`, built (`ant compileAll`, 'BUILD SUCCESSFUL', both caches started again) and run before its commit; the later commits change a comment, a test and the record.

- `ant testFast`: 'BUILD SUCCESSFUL', 'Total time: 14 minutes 30 seconds'; compiler 'Tests run: 2024, Failures: 0, Errors: 0' (the worker's 2022 and my two), library 263, othercompiler 86, onelibrary 120, and misc's 56 unit-test classes, `NumeralFoldJUTest` and `NumeralCoercionFoldJUTest` among them; no line of the log reports a failure or an error.
- `ant testSystem`: 'BUILD SUCCESSFUL', 'Total time: 5 minutes 39 seconds', shards 229, 241, 239 and 250, each 'Failures: 0, Errors: 0'; `XXXTupleAssignNumeralsWalk` 'OK Saw expected exception'.

## Points to report

Those REPORT.md section 10 lists stand, with these beside them:

- My fix as made: `AssignmentAndSubscriptDesugarer.readsNoVariable`, `IntegerLiteralFoldingVisitor.isConstant`.
- A test failing on the worker's head and passing after: `compiler_tests/TupleAssignRightSideFirstCompiled`. An `XXX` test added: `one_library_tests/XXXFoldedNegativeConstantAtRR32`.
- A file edited beyond those named: `compiler/desugarer/IntegerLiteralFoldingVisitor.java` (a public `isConstant` over its private `constantOf`), which no other rung of the batch edits.
- An open row that cites a file I edited: R-956 (above).
- The stages' tables are those of the worker's head, `9536fce37f`'s code.
