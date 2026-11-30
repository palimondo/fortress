# Rung W of climb batch 37b: walk's evaluator, seven small defects

- problem: ledger rows 1006, 1068, 1065, 1022, 1024, 920 and 119, each with its reproducer on the base (`ProjectFortress/tests/XXXPostfixAfterExponentiation.fss`, `XXXTypecaseTypeOnlyElementWalk.fss`, `TypecaseTupleArmMixedBinderWalk.fss`, `XXXBlockArrayLiteralSize.fss`, `XXXArrayLiteralLocalVar.fss`, `XXXAsIfTupleWalk.fss`; row 119: none), triaged small in `explorations/compile-ladder/plan-37/triage/slice-1.md:68` and its slices 3 and 5.
- spec: `Specification/basic/operators/juxtameaning.tex:150-151` (row 1006); `Specification/basic/expressions/typecase.tex`, "Typecase Expressions" (rows 1068, 1065); `Specification/basic/variables.tex`, "Local Variable Declarations" (rows 1022, 1024); `Specification/basic/expressions/type-annotation.tex`, "Type Assumption" (row 920); `Specification/basic/functions.tex:519-522`, "Function Contracts" (row 119).
- precedent: the two refusals that the section keeps (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:1249`, the exponentiation rule's, and `:1255-1259`, an exponentiation before a postfix operator in a math primary); `getType`'s walk of a pattern's bindings by position (`Evaluator.java:1519-1537`, before the edit `:1500-1518`); `BuildEnvironments.forVarDecl4`'s type check and message (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildEnvironments.java:799-808`) and the typed arm of `LHSEvaluator.forLValue` that binds by `putVariable` (`LHSEvaluator.java:257-263`); `FAsIf.getValue()` (`interpreter/evaluator/values/FAsIf.java:26`); `translateEnsures`'s own blocks (`interpreter/rewrite/DesugarerVisitor.java:1576-1604`).
- deviation: the block's refusal takes `forVarDecl4`'s message but not its coercion attempt (`BuildEnvironments.java:796-797`), as the brief's fork W1 gives it; the typecase binding by position also reaches a nested pattern inside a tuple element (`Evaluator.java:1511-1517`), one level beyond the brief's text, by the same rule; the dead helper `isExponentiation` goes with the branch that used it; none other.
- historical: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildLetEnvironments.java`, `ProjectFortress/src/com/sun/fortress/interpreter/rewrite/DesugarerVisitor.java`, `ProjectFortress/tests/compoundArray.fss`.

One launch of this role worked the rung. The worktree was seeded by `seed-worktree.sh` (exit 0, "seeded from /home/user/fortress-base37b (e4a970eafc) in 5 s").

## What changed and why

Each row has its own commit on `wip/rung-walk-evaluator-small-defects`, in the section's order.

1. **Row 1006** (`a66192a107`). `Evaluator.forOpExpr`'s postfix case refused an operand that is an exponentiation, 'Syntax Error: an exponentiation should not be immediately followed by a non-expression element.' The branch, the comment sentence that read the specification as refusing `a^b!`, and the helper `isExponentiation` that only it called are deleted (`Evaluator.java:954-969` now). `juxtameaning.tex:150-151` makes a static error only of an exponentiation followed by a subscripting or an exponentiation; its refusal stays (`Evaluator.java:1249`). The other refusal that the section keeps (`:1255-1259`) is not of that rule: it refuses a math primary that ends in an exponentiation where a postfix operator follows, so `a[1]^2!` stays refused, 'an exponentiation should not be immediately followed by a postfix operator.' (skeptic's correction; row NEW-W-2, `tests/XXXPostfixAfterSubscriptPower.fss`). The deleted helper also answered true for a postfix application, so `x!!` is no longer refused either; the specification does not refuse it. Test: `PostfixAfterExponentiation` (promoted from `XXXPostfixAfterExponentiation`), `n^2!` is 1009 and `n^T!` 1103, the compiled path's values in row 1006.
2. **Rows 1068 and 1065** (`9b5488b4e0`). `forTypecase` paired a pattern's collected names with the elements from the first, and bound a single name to the whole value. Now, where the clause has no name, its pattern is a tuple (no type name, more than one binding: `isTuplePattern`, `Evaluator.java:1485-1488`) and the value an `FTuple`, `bindByPosition` (`:1492-1509`) binds each plain pattern's name to the element at its position, binds no name for a type pattern, and binds a nested pattern inside its element (`bindNested`, `:1511-1517`). A pattern that is no tuple keeps today's binding of a single name to the whole value. Tests: `TypecaseTypeOnlyElementWalk` (promoted from `XXXTypecaseTypeOnlyElementWalk`); `TypecaseTupleArmMixedBinderWalk`, whose first assert now asserts the element. Row 1064, whether an undeclared name in a tuple arm is a binder, is not settled by this: the test keeps today's reading of that form.
3. **Rows 1022 and 1024** (`836dba2d5e`). `LHSEvaluator.forLValue` stored the array that `libraryArray` builds with `putValue`. It now refuses it where `!outerType.typeMatch(theArray)`, with `forVarDecl4`'s message (`LHSEvaluator.java:206-215`), and binds it by `putVariable(s, theArray, outerType)` where the declaration is mutable, by `putValue` otherwise (`:216-217`). Tests: `BlockArrayLiteralSize` (`.fss` and `.test`, promoted), `ArrayLiteralLocalVar` (promoted).
4. **Row 920** (`d31855716f`). `BuildLetEnvironments.forLocalVarDecl` unwraps an `FAsIf` by `getValue()` before its tuple test (`BuildLetEnvironments.java:105-106`), so the elements bound are the plain values, as row 919's rule asks of a bound assumption. Test: `AsIfTupleWalk` (promoted).
5. **Row 119** (`2609d14228`, test respelled in `c8f5c57424`). `translateEnsures` put a missing `provided` part in place as `FortressLibrary.true`, which walk refuses below the top level. Where `e.getPre()` is none, the block now binds `outcome` and checks the postcondition directly, with no binding of a provided part (`DesugarerVisitor.java:1588-1594`); a written `provided` desugars as before (`:1595-1601`). Test: `EnsuresWithoutProvidedWalk`, new.
6. **compoundArray** (`3d6f79c301`). Walk's suite showed the team's `tests/compoundArray.fss` failing after row 1022's fix: its `b : RR64[2,2]` is bound to a literal of four elements per row, since whitespace separates array literal elements. The line is respelled `b : RR64[2,4]`; the four printed values are the base's (below).
7. **A defect found on the way** (`c8f5c57424`): the checker does not bind `outcome` in an `ensures` clause. Recorded by the new `XXX` test `compiler_tests/XXXEnsuresOutcomeBound` and row NEW-W-1.

## The failing runs and the passing runs

All seven tests on the base's code, through the harness, before any edit was built (the seeded build was the base's; `git status --short ProjectFortress/src` printed nothing), the call echoing its expected failures first:

    Expected failure: PostfixAfterExponentiation red, 'Syntax Error: an exponentiation should not be immediately followed by a non-expression element.'
    Expected failure: TypecaseTypeOnlyElementWalk red, tag(x: String) got arg (m,1)
    Expected failure: TypecaseTupleArmMixedBinderWalk red, assertion 'the name beside a type takes its element' fails
    Expected failure: BlockArrayLiteralSize red, the program loads and prints 16 where load_exception_contains=Type mismatch expects a refusal
    Expected failure: ArrayLiteralLocalVar red, 'Cannot assign to immutable t'
    Expected failure: AsIfTupleWalk red, 'RHS does not yield a tuple'
    Expected failure: EnsuresWithoutProvidedWalk red, '** bug! Non-top-level reference to imported FortressLibrary.true'

`explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-walk-evaluator-small-defects/h-base` on the seven tests, ended 2026-11-30 05:32:31 UTC, tree 39d7718690:

    Syntax Error: an exponentiation should not be immediately followed by a non-expression element.
    Unification error: Closure/Constructor for tag param 1 (x:String) got arg (m,1): (String,ZZ32) of type (String,ZZ32)
    FAIL: the name beside a type takes its element
    Cannot assign to immutable t
    RHS does not yield a tuple
    ** bug! Non-top-level reference to imported FortressLibrary.true
    7) .../BlockArrayLiteralSize(...)junit.framework.AssertionFailedError: Missing expected refusal at load.
    Tests run: 7,  Failures: 7,  Errors: 0

Each failed as expected. After each fix, its tests passed through the same script (`OK (1 test)` for row 1006; `Tests run: 12` with the typecase tests, its two failures the two `.test` files left out of that call, which passed with their keys, `OK (4 tests)`; `OK (9 tests)` over the array literal tests; `OK (6 tests)` over the `AsIf` tests; `OK (3 tests)` over the contract tests). On the final code, `harness-one.sh` on the seven, tree 2609d14228:

    # harness-one 2026-11-30T05:44:07Z; tree 2609d14228; ...; cache empty
    OK (7 tests)

`EnsuresWithoutProvidedWalk` was respelled afterwards (`ignore(positive(m))`, see "What the specification settles") and passed on the same code: `harness-one.sh ... EnsuresWithoutProvidedWalk.fss`, `OK (1 test)`. Its respelled text was not run on the base's code: the call that ran the base build's `harness-one.sh` on it was refused by the automatic permission check, and by the skill's rule no other route was tried. The respelling changes one line of `run()`; the base's failure is the desugarer's crash at the declaration's `ensures`, which the respelling does not touch.

The `XXX` test `XXXEnsuresOutcomeBound`: `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh outc ProjectFortress/compiler_tests XXXEnsuresOutcomeBound.test`, after an echoed "Expected failure: XXXEnsuresOutcomeBound green as an expected failure, the checker's 'Variable 'outcome' not found'":

     Saw expected failure
    OK (1 test)

and, with `outcome > 0` replaced by `x > 0` for one run, then restored:

     Saw failure, but did not satisfy typecheck_err_contains; expected
    1) ProjectFortress/compiler_tests/XXXEnsuresOutcomeBound(...)junit.framework.AssertionFailedError: Saw wrong failure. typecheck
    Tests run: 1,  Failures: 1,  Errors: 0

## Walk's suite

`ant testSystem` once, on the final code, `2609d14228` (the later commits change only tests):

    [junit] Tests run: 225, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 411.179 sec
    [junit] Tests run: 231, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 440.031 sec
    [junit] Tests run: 238, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 446.405 sec
    [junit] Tests run: 222, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 466.536 sec
    BUILD FAILED

The one failure, in shard 3, is `tests/compoundArray.fss`: 'Type mismatch binding __DefaultMatrix[\RR64,2,4\] (type __DefaultMatrix[\RR64,2,4\]) to b (type Array2[\RR64,0,2,0,2\])' (`bin/fortress tests/compoundArray.fss`). Cause: row 1022's fix; the team's literal is 2x4. After the respelling, `harness-one.sh ... compoundArray.fss`: `OK (1 test)`. The suite was not run again: the respelling is a change of a test, not of code.

## Where the fix belongs and the precedent search

`explorations/coordinator/map/spec-to-implementation.md` and the skill's `interpreter.md`, "Where a fix of walk belongs": walk turns off the desugaring of typecase and evaluates it in `Evaluator.forTypecase`; operator applications, local bindings and array pastes are evaluator code; contracts are walk's own rewrite in `interpreter/rewrite/DesugarerVisitor.java`, which only walk runs. Each fix is in the member the brief names.

Precedents: row 1006's branch had no other site in `Evaluator.java` of its kind (the two other refusals of the rule are the rule's, and stay). For the block literal, the top-level binding's check in `forVarDecl4` (`BuildEnvironments.java:795-808`) is the one precedent, and `BuildEnvironments.java` holds two other `Type mismatch binding` sites (`:230`, `:820`), neither for an array literal. For row 920, the only other unwrapping of an `FAsIf` for a binding is a parameter's (row 919's notes, `NonPrimitive.java:117-126`).

## What the specification settles

- `juxtameaning.tex:150-151`: "It is a static error if an exponentiation is immediately followed by a subcripting or an exponentiation." A postfix operator is neither, and the reassociation's third step applies it to the element before it.
- `blocks.tex:49-53`: each expression but the last of a block has type `()`. `fortress typecheck` on the first text of `EnsuresWithoutProvidedWalk` refused its `try`, 'Non-last expression in a block has type OR((),ZZ32), but it must have () type.'; the test now writes `ignore(positive(m))`, one of the two forms that the passage gives.
- `functions.tex:519-522`: "A \KWD{outcome} variable is implicitly bound to a return value": the checker's 'Variable 'outcome' not found' is its defect (NEW-W-1).
- For the typecase tests, `fortress typecheck` with `FORTRESS_LIBRARY=one`: `TypecaseTypeOnlyElementWalk` rc=0; `TypecaseTupleArmMixedBinderWalk` refused, 'The typecase clause, Pattern at ...:7.5, is unreachable.' and 'Variable 'first' not found.', which is row 1064's contested form, the test's reading of it unchanged. `AsIfTupleWalk` and `PostfixAfterExponentiation` rc=0. `BlockArrayLiteralSize` refused statically, 'Right-hand side has type Array1[\OR(NaturalNumeral[\2,10,16\],NaturalNumeral[\2,10,27\]),0,3\], but declared type is Array1[\ZZ32,0,4\].', as the size rule asks; `ArrayLiteralLocalVar` refused on its two literals at `ZZ32[2]`, the case of row 1151 (its whole new line in record.md).

## Programs run old against new

- `tests/compoundArray.fss` at the base's text: `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base37b <tree>/tmp/old-caches compoundArray.fss` printed, as lines 14-15, `7.071067811865475 0.1` twice, rc=0; the respelled test on the new code, `bin/fortress tests/compoundArray.fss`, printed the same two lines at the same place.

## Sentences of the specification made false

None. `grep -rn '~1006\|~1068\|~1065\|~1022\|~1024\|~920\|~119' Specification --include=*.tex` prints nothing, and no `\note` or Appendix I effect states walk's behaviour on these forms (`grep -n -i 'walk\|interpreter' Specification/appendices/changes.tex` with the forms' words printed none).

## The stages

None, as the section gives it. STAGE_BLIND, the paths that the rung changes: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildLetEnvironments.java`, `ProjectFortress/src/com/sun/fortress/interpreter/rewrite/DesugarerVisitor.java`, tests under `ProjectFortress/tests/` and `ProjectFortress/compiler_tests/`, and this folder. `interpreter/rewrite/` is outside the brief's list of blind paths, but only walk runs it (the skill's `interpreter.md`), so neither stage reads it. The compiled-path suite of step 10 does not apply: no change is on the compiled path.

## Open rows that cite the files edited

By `python3 explorations/coordinator/tools/ledger.py find --cites FILE --all`, beside the section's rows; each stays for its triage class (fork X3):

- `Evaluator.java`: 144 (decision), 29 (large), 919 (medium), 49 (medium), 50 (large), 480 (medium), 746 (decision), 952 (medium), 1040 (medium), 1041 (decision), 1042 (decision), 1085 (medium).
- `LHSEvaluator.java`: 12 (medium), 49 (medium), 104 (medium).
- `BuildLetEnvironments.java`: none beside 920.
- `DesugarerVisitor.java`: 1105 (medium).

## Points to report reached

- Each row's fix as made: 1006, `Evaluator.forOpExpr` (and the helper `isExponentiation` deleted); 1068 and 1065, `Evaluator.forTypecase` with the new `isTuplePattern`, `bindByPosition`, `bindNested`; 1022 and 1024, `LHSEvaluator.forLValue`; 920, `BuildLetEnvironments.forLocalVarDecl`; 119, `DesugarerVisitor.translateEnsures`.
- Each test, failing on the base and passing after; promoted: `XXXPostfixAfterExponentiation` to `PostfixAfterExponentiation`, `XXXTypecaseTypeOnlyElementWalk` to `TypecaseTypeOnlyElementWalk`, `XXXBlockArrayLiteralSize` (`.fss`, `.test`) to `BlockArrayLiteralSize`, `XXXArrayLiteralLocalVar` to `ArrayLiteralLocalVar`, `XXXAsIfTupleWalk` to `AsIfTupleWalk`; new `EnsuresWithoutProvidedWalk`; new `XXXEnsuresOutcomeBound`.
- Lines of a test whose asserted value changed: `tests/TypecaseTupleArmMixedBinderWalk.fss:18`, before `assert(firstOf(("s", 3)) SEQV ("s", 3), "the name beside a type takes the whole selector")`, after `assert(firstOf(("s", 3)) SEQV "s", "the name beside a type takes its element")`, and its comment line accordingly. `tests/compoundArray.fss:33` (the team's), before `b : RR64[2,2] = [ ...`, after `b : RR64[2,4] = [ ...`; its printed values unchanged.
- Walk's suite on the final code: one failure, `compoundArray`, cause row 1022's fix, repaired by the respelling above. This is also the reserved point "a program of walk's suite that changes its verdict, besides your tests".
- No row turned out not to be small. No sentence of the specification is made false.
- The files edited: the four Java files above and the tests; no file beyond those named but `tests/compoundArray.fss`, a team test respelled for row 1022's fix.

## Decisions

1. Row 1006: delete the postfix branch's refusal (fork W1), and delete its helper `isExponentiation`, which nothing else calls. Ways not taken: keep the branch for a postfix operand only (`x!!`), which the specification does not refuse either; keep the helper unused.
2. Rows 1068 and 1065: bind by position only where the pattern is a tuple (no type name, two or more bindings) and the value an `FTuple`; keep the single-name binding of the whole value elsewhere (fork W1). Ways not taken: change `collectIds` to return positions, which its other callers' shape does not need; bind a name beside a type pattern to the whole value, today's reading. Nested patterns bind inside their element by the same rule, where the old code collected their names flat; way not taken: leave nested patterns to the old pairing, which mispairs them as it did the top level.
3. Rows 1022 and 1024: refuse without trying a coercion, as fork W1 gives it; way not taken: `forVarDecl4`'s `Coercions.coerce` first, since no coercion changes an array's size.
4. Row 920: unwrap only the outer `FAsIf` of the right-hand side; ways not taken: also unwrap each element (no element is wrapped by this form), or keep the elements wrapped at the assumed element types, which row 919's rule refuses.
5. Row 119: a separate desugaring for a missing `provided` part; way not taken: substitute an unqualified `true`, which keeps a dead test and a binding of a gensym.
6. `compoundArray`: respell the declared size to the literal's, 2x4, which keeps the four values that the team's test prints; way not taken: parenthesise each `7.07... 10.0^(-1)` pair into one element, which changes the printed values.
7. `EnsuresWithoutProvidedWalk`: assert the violation through `try`/`catch` of `CalleeViolation`, as `tests/contracts1.fss:69-75` does, with `ignore(...)` to meet `blocks.tex:49-53`.
8. The `ZZ32` literal case of the checker: put into row 1151 (an open row of the same cause) as its whole new line, not a new row, since its note would pass the row's 1,200 characters.

## Defects and their homes

- Rows 1006, 1068, 1065, 1022, 1024, 920, 119: home 1, repaired, each asserted by its test.
- `compoundArray`'s mismatched size: home 1, the team's test respelled.
- The checker leaves `outcome` unbound in an `ensures` clause: home 2, `compiler_tests/XXXEnsuresOutcomeBound.test` and row NEW-W-1; the specification settles it (`functions.tex:519-522`).
- The checker refuses a natural numerals' array literal at `ZZ32[2]`: row 1151's cause; its whole new line in record.md (home 3 by that row, whose reproducer is `tests/sequivTest.fss`).

## For FACTS

See record.md.

## Commands

None that the skill does not give.
