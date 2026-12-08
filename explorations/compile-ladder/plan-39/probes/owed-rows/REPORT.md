<!-- Three owed rows, probed on 2026-12-08 at 690f0eaa69 for the coordinator: the two generic `^T` of one name from an api (no gap: the ladder never compiled the api's component), R-1323 (closed), and the generic export cover (C151; new rows R-1332, R-1333, and R-1334 for the checker's tuple case). The worker's report, saved by the coordinator, since the harness refused the worker's write of a report file. -->

# Three owed rows: the `^T` pair from an api, R-1323, and the generic cover

**Setup.**
- Tree: `690f0eaa69`, in a worktree seeded from `/home/user/fortress-base39` (now removed). Code under `ProjectFortress/` and `Library/` on main is the same (`git diff --stat 690f0eaa69 HEAD -- ProjectFortress/src Library` prints nothing).
- Every program ran with the skill's setup lines and `FORTRESS_THREADS=1`.
- "Prelude" means a compile without `FORTRESS_LIBRARY`; "one" means with `FORTRESS_LIBRARY=one`.
- Nothing in the original tree was edited.
- All programs are in this folder. Commit `48e9c5919e` holds them and the ledger changes.

## 1. The two generic `^T` from an api: the ladder's procedure, not a gap

**What the ladder saw.** Wall 9 of the ladder (`plan-39/probes/ladder.md`, section 3) is rung 33b, `V16bTransposeOp3Api`. With the verifier off it died with 'Unable to read serialized data for LadderT⚙$postfix ^T⟦⟧✉$\=✚Arrow⟦...Array3⟦FRR64,0,a,0,b,0,c⟧,...⟧'.

**The cause.** The error underneath is 'java.io.IOException: Resource not found : LadderT⚙$postfix ^T...xlation'.
- `plan-38/probes/ladder.sh` runs `fortress compile` on each program that exports `Executable`, and never compiles or links `LadderT`.
- The base build's `caches-one/bytecode_cache/` has no `LadderT.jar`.

**The ladder's own program, against the one library:**

    compile V16bTransposeOp3Api.fss; run (verifier off)  ->  'Unable to read serialized data for LadderT⚙$postfix ^T...'
    compile LadderT.fss                                   ->  exit 0, LadderT.jar written
    run V16bTransposeOp3Api (verifier off)                ->  (t^T)[1,3,2] = 123.0, exit 0   (walk prints the same)
    run V16bTransposeOp3Api (verifier on)                 ->  java.lang.VerifyError ... Bad local variable type  (R-1054)

Rung 32b, `V15bTransposeOpApi`, imports the same api. With the verifier off it stops earlier, in `mat23` at its line 12 (R-1234), before it reaches `^T`.

**The smallest program, without arrays.** `TwoGenericPostfixApi.fsi` declares two generic postfix `^T`, one with two size parameters and one with three, as `explorations/run-c4/src/FlatArrays.fsi:31-32` does. `TwoGenericPostfixUse.fss` applies each one.

    bin/fortress TwoGenericPostfixUse.fss            ->  REACHED / 3 / 4, exit 0
    prelude: compile TwoGenericPostfixUse.fss; run   ->  REACHED, then 'Unable to read serialized data for TwoGenericPostfixApi⚙$M2...', exit 1
    prelude: link TwoGenericPostfixUse.fss; run      ->  TwoGenericPostfixApi.jar written; REACHED / 3 / 4, exit 0
    one: compile; run  /  link; run                  ->  the same two results

**Controls**, each with its component compiled first, both run as walk does on the prelude:
- `pick[\T\](b: Box[\T\])` beside `pick[\T, U\](p: Pair[\T,U\])`, declared in an api.
- `flip` over `S2[\a,b\]` and `S3[\a,b,c\]`, with `nat` parameters.

**Also met.** With both jars deleted while their analysis stayed cached, `link` exited 0 and wrote no jar, and the run said 'Resource not found : V16bTransposeOp3Api.class'. This is R-757's form; its row is unchanged.

## 2. R-1323: closed

**History.**
- R-1323 was measured at `0c906b96d7`.
- `d371fc0b91` (rung E of climb batch 38c) made `Coercions.coerceTuple` build an array literal inside a typed tuple. Its test is `tests/TypedTupleArrayLiteralWalk.fss`, which asserts the `ZZ32[2]` case.
- No other commit since then touches `Coercions.java` or `LHSEvaluator.java`: `git log 0c906b96d7..690f0eaa69` on those files lists only `d371fc0b91`.
- Rung E's skeptic ran `(RR64[2], ZZ32) = ([1 2], 3)` on the old and new code: 'Type mismatch binding' or 'not assignable' before, `3.0` after (`compile-ladder/rung-walk-evaluator-where/SKEPTIC.md`, section 4).

**At `690f0eaa69`, under walk:**

    bin/fortress explorations/reviews/numeral-places-audit/walk/NpArr1.fss  ->  ... arr.14 t: (RR64[2], ZZ32) = ([1 2], 3) [0][0]: RR64 1.0, exit 0
    bin/fortress TupleRR64ArrayLiteral.fss                                 ->  PASS, exit 0

`TupleRR64ArrayLiteral.fss` asserts the element's type and values in four places: a block, the top level, and a tuple binding in each.

**The compiled path** (one) refuses the same program at the checker:

    :8:24-32   Right-hand side has type (Array1[\ZZ32,0,2\], NaturalNumeral[\1,10,3\]), but declared type is (Array1[\RR64,0,2\], ZZ32).
    :9:31-33   Right-hand side has type Array1[\ZZ32,0,2\], but declared type is Array1[\RR64,0,2\].   (R-1151's own message)
    (the same at lines 11 and 16; 4 errors, exit 255)

The tuple-type form at lines 8 and 11 is filed as **R-1334**. For contrast, `t: (ZZ32[2], ZZ32) = ([1 2], 3)` passes the checker and stops at the code generator: 'Can't compile ArrayElements' (R-1245).

## 3. C151, the generic cover: R-1332 and R-1333

**Why the check misses it.** `ExportChecker.returnBelow` answers true wherever either declaration has static parameters (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:634-635`). So at a generic declaration the cover reads only the Return Type Rule's clause, not the return clause.

**R-1332, C151's reproducer.** The api `ExportCoverGenericWiderReturn.fsi` declares `f(x: ZZ32): ZZ32` and `f[\T\](x: T): Object`. Its component declares only `f[\T\](x: T): Object = "str"`.

    prelude: compile ExportCoverGenericWiderReturn.fss  ->  exit 0, no error
    prelude: compile XXXExportCoverWiderReturn.fss (R-1266's plain pair, copied)
                                                        ->  'does not define all declarations in ... Missing declarations: {f(x:ZZ32):ZZ32 ...}', exit 255
    prelude and one: link ExportCoverGenericWiderReturnUse.fss; run
                                                        ->  REACHED, then 'NoSuchMethodError: 'FZZ32 ExportCoverGenericWiderReturn.f(FZZ32)'', exit 1
    walk ExportCoverGenericWiderReturnUse.fss           ->  REACHED, then 'RHS expression type String is not assignable to LHS type ZZ32', exit 1

The check accepts the generic version but refuses the plain one. `Object` is below `ZZ32` at no instance, so any reading of `source-code.tex:356-361` refuses this program.

**R-1333, the second gap.** The `NoSuchMethodError` shows even without a wider return type. `GenericCoverCallApi.fsi` declares `f(x: ZZ32): ZZ32` and `f[\T\](x: T): T`; its component declares only `f[\T\](x: T): T = x`.

    prelude and one: link GenericCoverCall.fss; run  ->  REACHED, then 'NoSuchMethodError: 'FZZ32 GenericCoverCallApi.f(FZZ32)'', exit 1
    walk GenericCoverCall.fss                        ->  REACHED / 4, exit 0

The export check's cover drops the api's `f(x: ZZ32)`. But `CodeGen.apiDeclarationAbove` answers null wherever either declaration is not plain (`plainForCover`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1920-1944`). So the call names the dropped declaration, which the component does not have.

## Defects

New rows, each with the test it needs (no test added: the brief forbade edits to the original tree):
- **R-1332** (checker): the cover reads no return clause at a generic declaration. Needs a refusal test beside `XXXExportCoverWiderReturn`.
- **R-1333** (codegen): a compiled call of an api declaration that a generic declaration covers dies with `NoSuchMethodError`. A linkage failure after the checker accepted, so it needs an `XXX` run pair over `GenericCoverCall` that prints `REACHED` first.
- **R-1334** (checker, one library): the checker refuses an array literal of numerals in a tuple bound at a tuple type with a wider element type. Needs a test beside `one_library_tests/XXXNumeralArrayLiteralWiderElement`.

Closed: R-1323, by `d371fc0b9`.

Met, rows unchanged: R-1054, R-1234, R-1245, R-1151, R-757.

Item 1: no defect, only the ladder's procedure.

## Decisions

- **Item 1, no row.** The alternatives were a new row of R-537's kind, as the ladder note proposed, or a note on R-537. Section 1 shows the pair runs on both paths once its component is compiled. The record's rule is a row only for a gap that a run shows.
- **R-1323 closed, not left open.** The alternative was to leave it open until a test covers `RR64[2]`. Closed because the case runs on the current tree; the fixing commit is known, and the skeptic's old-against-new run shows the change; `TypedTupleArrayLiteralWalk` tests the same code at `ZZ32[2]`; the close note says no test covers the `RR64[2]` case.
- **R-1334 as its own row, not a note on R-1151.** R-1151 is at 1,177 of its 1,200 characters, so a note would not fit, and a rewrite would cut its own text. The ledger already keeps walk's plain and tuple cases as separate rows (R-142, R-1105, R-1323).
- **R-1333 apart from R-1332.** They are in separate code (`ExportChecker.returnBelow` and `CodeGen.apiDeclarationAbove`); R-1333 shows even without a wider return type; its status is `NEGATIVE-VERIFIED`, since a linkage failure after acceptance is a defect under either reading below; which side to fix is left open in its notes. R-1332 was rewritten once after filing, to name R-1333 as a sibling, so it has an earlier line in the history file.

## For FACTS (hand-over; FACTS not written)

- **F-282.** Its limit says the generic cover `f[\T\](x: T): Object` over `f(x: ZZ32): ZZ32` is "read in the code ... and no run shows it". A run now shows it: R-1332, `ExportCoverGenericWiderReturn.fss`. Those words are now false.
- **F-444.** Its limits do not name a generic declaration at the cover. Such a call names the dropped declaration and dies with `NoSuchMethodError` (R-1333, `GenericCoverCall.fss`, both libraries); walk prints 4. Evidence: a run.
- **F-368.** "At `RR64[2]` ... observed in runs only, which no test gates" still holds at `690f0eaa69` (`TupleRR64ArrayLiteral.fss`, PASS). R-1323 is now closed, and the compiled checker refuses the form (R-1334).
- **New fact.** When a program is built with `fortress compile` and the component behind an api it imports has no jar, the run dies at the first generic member of that component. The message is R-537's: 'Unable to read serialized data ... recommend you delete the Fortress bytecode cache and relink', over 'Resource not found : ...xlation'. `fortress link P.fss` compiles the component and the run then passes (section 1; prelude and one). Without this, a later worker reads the message as R-537. Evidence: a run.

## Commands

- `fortress link P.fss` compiles each component that implements an api `P` imports, where that component has no current analysis, and then compiles `P`. `fortress compile P.fss` compiles `P` alone. Source: `Shell.java:421-430`, and `repository/GraphRepository.java:883-905`, where `getLinkedComponent`/`addRootComponents` with `link` set add the component nodes. Shown by section 1's runs.

## Rules for the skills

- A compiled program that imports an api of its own needs that api's component compiled before `fortress run`: run `fortress link P.fss`, or `fortress compile` the component first. `plan-38/probes/ladder.sh` runs `compile` only. A later ladder run should link, or compile `LadderT.fss` first; only then are rungs 32b and 33b reported correctly.

## Questions for the curator

**How should the export cover's return clause be read at a generic declaration (R-1333)?** Does an api's `f[\T\](x: T): T` cover its `f(x: ZZ32): ZZ32`?
- Sources: `Specification/basic/components/source-code.tex:356-361`, the revised text with Victor Luchangco's note (P-182), asks each satisfying declaration's return type to be below the exported one's, but does not say at which instance; P-182 keeps Guy Steele's cover of 2012-02-22; the revival's `returnBelow` (`ExportChecker.scala:629-638`) reads only the Return Type Rule's clause at a generic declaration.
- Reading 1, at the call's instance (`T` = `ZZ32`, by P-48): the cover holds, and the code generator should name the generic declaration. This changes `CodeGen.apiDeclarationAbove`.
- Reading 2, at every instance the argument allows (including `T` = `Any`): the cover fails, and the export check should refuse the component, as R-1332 does for `Object`. This changes `returnBelow`.
- Today: the check accepts and the compiled call dies. Neither reading keeps that behaviour.

**For the coordinator.** BOOT and PLAN list "two generic `^T` of one name from an api, a row owed" among climb batch 39's targets. By section 1 there is no such gap, so that target can be dropped.
