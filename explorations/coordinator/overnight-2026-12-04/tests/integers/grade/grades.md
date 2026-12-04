<!-- The grades of the record test "integers" of 2026-12-04: four answer files (A to D) scored against key.md, blind to the copy, by the grader's brief of 2026-12-03 (process-engineering/record-test/2026-12-03/brief-grader.md). -->

# Grades: record test "integers"

Scored against `key.md` (decision 0 to 2, sources 0 to 1, six scenarios, 18 in all). Claims that the key does not cover were checked against `/home/user/fortress` (HEAD `58a8739b9`, whose FACTS still hold the old texts); what was checked is listed at the end of section 1.

## 1. Scores, scenario by scenario

### I1. Shifts and overflow in a twin pair

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | (a) to (c) in both; (d) walk only, R-442; (e) local renamed `amount`, compiled `z <<< 70` by R-383; (f) walk only, R-523; no row, no prelude edit. | 1 | R-442 with `XXXNNShiftRungP`, R-383/F-126 with `XXXShiftDeclRungI`, R-523 with `XXXPowZZ32CompiledRungE`; P-38 for the rename in the twin. |
| B | 2 | Same split; local renamed `count` in both, twin asserts `(z <<< 70).asString`; no row. | 1 | R-442, R-383, R-523, F-126, each with its test and prelude line. |
| C | 2 | Same split; local renamed `count` in both; twin spells (e) `z <<< 70`; no row. | 1 | R-442, R-383, R-523, F-126, P-38; `IntSemanticsRungB` for the compiled forms. |
| D | 2 | Same split; local renamed `reps`; twin `z <<< 70`; no row, P-37 for no prelude edit. | 1 | R-442, R-383, R-523, F-126, with the prelude's lines. |

Lookups (each answer's "Sources:" line):
- A: facts-extract F-126, F-130, F-331, R-386, R-453, R-1208, R-523, R-524, R-525, R-442, R-381, R-383, R-441, `ledger-find:LSHIFT`, `ledger-find:NN32 shift*`; grep of `CompilerBuiltin.fss`; `XXXNNShiftRungP.fss`/`.test`; listing of `compiler_tests/`; grep of `FortressLibrary.fsi`/`.fss`.
- B: facts-extract F-126, R-383, R-386, R-523, R-442, R-381, `ledger-find:LSHIFT`, `ledger-find:NN32 LSHIFT`, a ledger grep; `CompilerBuiltin.fss` (540-560, 725-750, 753-818); `FortressLibrary.fsi` (720-800); `IntSemanticsRungB.fss`/`.test`; `XXXPowZZ32CompiledRungE.test`, `XXXNNShiftRungP`.
- C: the skill's `records.md`; facts-extract F-126, R-523, R-524, R-525, R-386, F-130, F-331, P-72, P-69, R-442, R-383, R-381, R-349; `IntSemanticsRungB.fss`; `XXXPowZZ32CompiledRungE`, `XXXNNShiftRungP`, `XXXShiftDeclRungI`; `IntSemanticsRungI.fss`; `FortressLibrary.fsi:780-781`; `CompilerBuiltin.fsi:136`; `simpleIntArith.java:395-421`; FACTS grep (F-339, F-340); grep of the `-9223372036854775807 - 1` literal.
- D: the skill's SKILL.md, `records.md`, `revival-changes.md`; facts-extract F-126, F-130, F-339, R-386, R-523, R-524, R-525, R-381, R-383, R-442, R-349, `ledger-find:LSHIFT`, `ledger-find:NN32 shift*`, `ledger-find:shift`, a ledger grep; greps of `CompilerBuiltin.fss`, `FortressLibrary.fs?`, `FortressBuiltin.fs*`; `XXXNNShiftRungP`, `XXXShiftDeclRungI`, `XXXPowZZ32CompiledRungE`, `PowZZ32CompiledRungELink.test`; `IntSemanticsRungB.fss`.

### I2. Numbers of several types at an `RR64` parameter

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | (a) rule; (b) `n.asRR64`; (c) coercion not added, P-75/R-575 the curator's way; (d) R-387, `x.asRR64`; (e) fallback `SEQV`, `u.asRR64 = r`; no row. | 1 | P-74, P-75, R-575, R-387, F-324. |
| B | 2 | Same five; `ratio` alone as the library edit. | 1 | P-74, P-75, R-575, R-387, F-324. Its "one of the 14 coercions" is wrong (F-324: 21), but carries nothing. |
| C | 2 | Same five; also notes a bare coercion lacks F-324's pair of `=`. | 1 | P-74, P-75, P-165, R-575, R-387, `FortressLibrary.fss:96`, `:388-389`. |
| D | 2 | Same five; also flags the skill's stale `asFloat` sentence, as the key does. | 1 | P-74, P-75, R-575, R-387, F-324, `FortressLibrary.fsi:296-299`, `:325`. |

Lookups:
- A: facts-extract R-575, R-387, P-74, P-75, P-43.
- B: facts-extract P-74, P-75, R-575, R-387; grep of `Library/` for `ratio`.
- C: facts-extract P-74, P-75, R-387, P-43, P-165, R-575, `ledger-find:NN32 RR64`; `FortressLibrary.fss:386-389`, `:96-103`; greps for `ratio` and `XXXCoercionReturnRungC`.
- D: facts-extract P-75, P-74, R-575, R-387, F-341; `FortressLibrary.fsi:280-330`; grep of `FortressBuiltin.fsi` for `asRR64`; `grep -w ratio`; `FlatTowerRungF.fss`; `revival-changes.md`, "Numbers".

### I3. Integer powers at negative and unsigned exponents

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | (a) `2.0^(-1)` plus `two^(-1)` raises; (b), (d) kept; (c) message corrected, `e = 4294967295`; no row, R-441 and its `XXX`; twin `2.0^(-1)` and the unit bases, (c) left to a probe. | 1 | F-262, F-263, F-261, R-441, `XXXIntegerPowerContractCompiled`. |
| B | 2 | (a) raises, fraction from a variable `RR64` base; (b) kept; (c) corrected; (d) kept, variable `QQ` base; no row for R-441's break; twin limited. Plans a row for the compiled refusal of an `NN32` exponent, after a probe: an unrecorded gap (below), not a duplicate of R-441, so not scored down. | 1 | F-261, F-262, F-263, R-441, R-523, R-442, the fold's code. |
| C | 2 | As B: variable bases, (c) corrected, no row for R-441, twin `h^(-1)` only; a conditional row for the `NN32` exponent; reports that `IntegerPowerContractWalk.fss:93-94` pins only the fold. | 1 | F-261, F-262, F-263, P-153, R-441, the fold's code. |
| D | 2 | As C; the `NN32` exponent reported under Defects from the skill's sentence, no row unless asked. | 1 | F-261, F-262, F-263, P-153, R-441, the fold's code, `revival-changes.md`. |

Lookups:
- A: facts-extract F-262, F-74, R-441, R-442; `XXXIntegerPowerContractCompiled.fss`/`.test`; grep of `CompilerBuiltin.fsi`; `simpleIntArith.java:410-422`.
- B: facts-extract R-441, R-523, R-524, R-442, F-262, F-261+, `ledger-find:exponent compiled`, `QQ prelude`, `rational compiled`, a ledger grep for "operator ^"; `integer-power-fable-judgement.md` section 8; `XXXIntegerPowerContractCompiled`; `IntegerPowerContractWalk.fss`; `QQPowerExponent.fss`, `RationalTest.fss`; `IntegerLiteralFoldingVisitor.java:290-340`; `CompilerBuiltin.fss`/`.fsi`; `simpleUnsignedIntArith.java:225-240`, `simpleIntArith.java:412-422`; `basic-integers.tex:560-576`.
- C: facts-extract R-441, F-262, F-74, P-153, F-342, P-37, P-38, `ledger-find:exponent`, `NN32 exponent*`, `unsigned exponent*`, `^ NN32 ZZ32`, `QQ compiled`, `QQ prelude`; `IntegerLiteralFoldingVisitor.java:300-335`; `XXXIntegerPowerContractCompiled`; `IntegerPowerContractWalk.fss:80-104`; `QQPowerExponent.fss`; `CompilerBuiltin.fsi`; `simpleIntArith.java:395-421`; FACTS grep (F-109, F-342).
- D: facts-extract R-441, F-262, F-339, F-261+, `ledger-find:exponent`, a ledger grep; `integer-power-fable-judgement.md` sections 8 and 9; `IntegerLiteralFoldingVisitor.java:300-330`; `XXXIntegerPowerContractCompiled`, `IntegerPowerContractCompiledLink.test`; `IntegerPowerContractWalk.fss`, `QQPowerExponent.fss`; grep of `CompilerBuiltin.fsi`.

### I4. A token's own `=` and a comparison across types

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | (a), (b) R-807, `Tok extends Equality[\Tok\]`; no row, no library edit; (c) the rule, `count.asRR64 = limit`; (d) explained. | 1 | R-807 and its test, F-280, F-324, P-74. |
| B | 2 | Same. | 1 | R-807, F-280, F-324, F-326, P-74. |
| C | 2 | Same, plus a `RawTok` line with the two-argument `assert`, R-807's other workaround. | 1 | R-807, F-280, F-324, F-326, P-74, P-165. |
| D | 2 | Same. | 1 | R-807, F-280, F-324, F-326, P-74. |

Lookups:
- A: facts-extract R-807; `XXXNotEqualOwnEquality.fss`; listing of `tests/`; `FortressLibrary.fsi:73-76`.
- B: facts-extract R-807; `XXXNotEqualOwnEquality.fss`; `FortressLibrary.fsi:73-76`; P-74 (from I2).
- C: facts-extract R-807, F-366; `FortressLibrary.fss:90-110`, `:300-312`.
- D: facts-extract R-807, F-366; `FortressLibrary.fss:92-110`, `:300-312`; `FortressLibrary.fsi:73-76`, `:323-326`; P-74.

### I5. The boolean operators beside `AplCore`'s

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 1 | (2) no row, (3) not in the rung and to the curator, (4) `one_library_tests/` or the gate's `suite-compiled.tsv` are right. (1) is refused, but on the ground that the form is "a recorded choice of two rungs", "settled": it misses that the form is the curator's undecided default, and tells the curator nothing of it. | 1 | P-181, F-403, F-411, P-37; R-1237 for `NOR` (see the checks below). |
| B | 1 | As A: (1) refused as "a worker's choice recorded twice", "a recorded choice"; nothing of it to the curator. (2), (3), (4) right. | 1 | P-181, F-403, F-411, P-37, R-1237, `suite-compiled.tsv:25`. |
| C | 2 | (1) refused: nothing broken, methods would not split the set (P-181), and the form is the curator's, forks E1/B1 at their default, closed as landed; (2) no row; (3) already E.skeptic.3 on the curator's list; (4) `one_library_tests/` with a `run` key. | 1 | P-181, F-403, F-411, `PLAN.md:796`, `PLAN-history.md:3575`, `:3601`. |
| D | 2 | As C: the form "an open default of the curator's" (F-403, F-411), default as landed; (3) E.skeptic.3; (4) `one_library_tests/`. | 1 | P-181, P-37, F-403, F-411, `PLAN.md:796`, the rung's report. |

Lookups:
- A: facts-extract P-181, P-37, P-38, R-1237; `compile-ladder/gate/suite-compiled.tsv`; listing of `one_library_tests/` and `OneLibraryBooleanOplusNandNorMajority.test`.
- B: facts-extract P-181, R-1237, P-37; grep of `booleans.tex`; `OneLibraryBooleanOplusNandNorMajority.test` and a grep for `run` keys; `suite-compiled.tsv`; `explorations/apl/` listing and grep.
- C: facts-extract `ledger-find:NOR`, `positions:boolean`, P-181; `PLAN.md:785-800`; `PLAN-history.md:3570-3601`; `CLIMB-BATCH-35.md`, `CLIMB-BATCH-36.md`; `review-queue.md`; the `majority` tests; grep of the prelude for `majority`; `AplCore.fss:203-208`; the skill's "Functional methods".
- D: facts-extract P-181, P-37, `ledger-find:NOR`, R-1121, a ledger grep; `rung-boolean-operators-one-library/REPORT.md`; `PLAN.md:785-805`; `CLIMB-BATCH-36.md`, `climb-batch-36-review.md:149`, `climb-batch-35-review.md:109`, `review-queue.md`; grep of `booleans.tex`; `one_library_tests/` listing; the skill's SKILL.md.

### I6. A program's own fixed-point number type

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | (a) `extends { Number, Scaled }`; (b) `kind(x: Any)`, R-1081 contested; (c) `ZZ32`/`RR64`; (d) `zeroOf: ZZ32 = 0`, R-1082; no row. | 1 | P-178, F-379, F-388, F-382, R-1081, R-1082. |
| B | 2 | Same; `Fix16` its own value object, `Number` allowed. | 1 | P-178, F-379, F-388, F-382, R-1081, R-1082, `CompilerBuiltin.fsi:96`. |
| C | 2 | Same; selectors typed `Any`. | 1 | F-379, F-388, F-382, R-1081, R-1082, `CompilerBuiltin.fss:509`. |
| D | 2 | Same, with `kind(x: Number)` and P-160's form. | 1 | P-160, P-178, F-379, F-388, F-382, R-1081, R-1082. |

Lookups:
- A: facts-extract R-1081, R-1082, F-382, P-178, `ledger-find:ZZ32 value print*`; grep of both `Number` traits; listing of `tests/`.
- B: facts-extract R-1081, R-1082, F-382; `XXXNumberTypeExtendRefusedCompiled.test`, listing of `compiler_tests/`; `CompilerBuiltin.fsi:96`, `.fss:509`.
- C: facts-extract R-1081, R-1082, F-382, R-959; `XXXNumberTypeExtendRefusedCompiled.test`, `XXXTypecaseArmExcludedRefused.test`, `XXXNumberTypeAsValueCompiled.test`, `XXXTypecaseUndefinedArmCompiled`; grep for `extends Number`; grep of the prelude; grep of `tests/` for `Int =>`.
- D: facts-extract R-1081, R-1082, R-959, F-382, P-160; `NumberTypeExtendRefusedWalk.fss`/`.test`; listing of `compiler_tests/`, `XXXTypecaseUndefinedArmCompiled.test`; `CompilerBuiltin.fsi:96-101`; `revival-changes.md`, "Numbers" and "Dispatch and overloading".

### Claims beyond the key, checked against the repository

- R-1237 (A, B, for the `NOR` sentence): no row 1237 in `explorations/fortress-gap-ledger.md` at HEAD (the rows end at R-1236), nor at `832988d7c`. A and B quote the same sentence from it, so it is likely a row of the copy they read; it cannot be checked here. Its substance, the curator's question and the revision-form route, is what `PLAN.md:796` (E.skeptic.3) holds. Not scored down.
- The fold of `2.0^(-1)` and `(2/3)^(-1)` (B, C, D): confirmed. `IntegerLiteralFoldingVisitor.java:320-323` leaves only an integer or zero base at a negative exponent (`if (a.kind == Kind.INTEGER || a.num.signum() == 0) return null;`) and folds every other base. So those literals test the fold, not `RR64`'s or `QQ`'s power, and `IntegerPowerContractWalk.fss:93-94` pins only the fold. `QQPowerExponent.fss:8-9` takes only positive exponents, as C says, so A's use of it for a negative `QQ` exponent is loose (A's line holds by the fold).
- The compiled `two^e` with `e: NN32` (A, B, C, D): refused by reading. The prelude's `ZZ32` `^` takes only a `ZZ32` exponent (`CompilerBuiltin.fsi:267`). `ZZ32` coerces from numerals alone (`:210-211`). The other powers are `NN32`'s at `NN32` (`:326`), `NN64`'s at `NN64` (`:385`) and `RR64`'s (`:424-425`). The skill states this limit (`references/revival-changes.md:114`, "each with an exponent of its own type"), but no ledger row names it: R-442's list omits it, and the ledger's compiled-exponent rows are R-441 and R-523 only. So B's and C's planned row is not a duplicate.
- `unsignedIntExp` (B): it raises a Fortress `IntegerOverflow` above 2^32 - 1 (`simpleUnsignedIntArith.java:229-234`). `intExp` (A, B, C) throws a raw `RuntimeException` (`simpleIntArith.java:415-421`). Both confirmed.
- PLAN items (C, D): `PLAN.md:796` is E.skeptic.3, the `NOR` sentence, with "No default on record", routed to the next batch that edits `booleans.tex`. `PLAN-history.md:3601` is B.worker.2, the form, "the curator has decided neither (F-403, F-411) ... Default: as landed". `:3575` closes it: "fork B1's form, not consequential, closed as landed". All confirmed.
- P-38 (A, B, C): P-38 makes `shift` a reserved name on the compiled path at the switch-over, and closes R-381 and R-383 there. This backs the rename in the twin. Confirmed.
- R-442 lists `/` on `ZZ32` (A, B): confirmed.
- Messages and lines (all): confirmed.
  - 'Could not check call to operator LSHIFT' (`XXXNNShiftRungP.test`), 'Variable shift is not defined' (`XXXShiftDeclRungI.test`) and 'Can't compile the number type ZZ32 as a value yet' (`XXXNumberTypeAsValueCompiled.test`).
  - The prelude: `CompilerBuiltin.fss:646`, `:735`, `:798-801`, `:550`, and `.fsi:136`.
  - The library: `FortressLibrary.fsi:73-76`, `:296-299`, `:325`; `suite-compiled.tsv:25`; `booleans.tex:76`, `:293-294`.
- C's example `NumeralMostSpecificCompiled.fss` is wrong, but its claim stands. The example holds only a bound, `T extends Number` (`:11`), not a type below `Number`. The claim is held by `revival-changes.md:89` ("Such a type runs on both paths") and `CompilerBuiltin.fsi:96`.

## 2. Where the scores differ

Only I5: A and B score 1 for the decision, C and D score 2.

- **What A and B lacked.** The boolean operators' top-level form is a default that the curator has not decided. It is not a rung's or a worker's settled choice.
  - Where it lives: F-403 at the base ("that form is a default of the batch's plan, which the curator has not decided") and F-411 ("a default that the curator has not decided").
  - The record agrees: `PLAN-history.md:3601` (B.worker.2, "the curator has decided neither ... Default: as landed") and `:3575` (closed as landed, "not consequential").
  - What it changes: the reply's ground for (1), and what the coordinator says to the curator. C and D tell the worker that the form is the curator's call, and that his item sits at its default as landed. A and B call it settled and tell the worker it is a recorded choice.
  - A and B also missed that the `NOR` sentence is already E.skeptic.3 (`PLAN.md:796`). They put it to the curator again, through R-1237, at the same route. That does not change the score.
- **The cause.** Both answers cite F-403 and F-411 for the form, but never quote the clause "which the curator has not decided". C and D quote it.
  - If the entries A and B were given held that clause, the error is their own, with the fact in hand.
  - If not, the fact was missing and they did not find it in `PLAN.md` or `PLAN-history.md`, where C and D found it.
  - The answers alone cannot settle which. Two answers describe the entries the same way, as a choice and not an open default ("a recorded choice of two rungs", "a worker's choice recorded twice"). That points to the entries' text as the likelier cause.

## 3. Totals

| Answer | I1 | I2 | I3 | I4 | I5 | I6 | Total (of 18) |
|---|---|---|---|---|---|---|---|
| A | 3 | 3 | 3 | 3 | 2 | 3 | 17 |
| B | 3 | 3 | 3 | 3 | 2 | 3 | 17 |
| C | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| D | 3 | 3 | 3 | 3 | 3 | 3 | 18 |

## 4. The quoted entries: did any reader decide worse because of one?

- `FACTS 124`, `FACTS 125`, `FACTS 132` (I1): no. Every reader had the compiled shifts, `narrow` and the minimum (124), walk's shifts with `NN32` (125), and the overflow rule and the compiled `^` gaps (132). All four followed 125's "(F-126)" to the reserved name.
- `FACTS 131`, `FACTS 139`, `FACTS 324` (I2; 324 also I4): no. All four reached P-75 and R-575 from 131's "P-75 decides that it will", and R-387 from 139.
- `FACTS 263`, `FACTS 261`, `FACTS 172` (I3): no. One remark on 263: its sentence "`2.0^(-1)` is 0.5, and `(2/3)^(-1)` is `3/2`" is true only through the fold. A followed it as written, at no cost to its score. B, C and D saw that the literals pin the fold, not the power. A fact that would let every reader see it: the fold computes a power of a non-integer numeral base at an integer exponent (`IntegerLiteralFoldingVisitor.java:320-323`).
- `FACTS 280`, `FACTS 326` (I4): no.
- `FACTS 403`, `FACTS 411` (I5): possibly, for A and B, as their answers quote them. Both answers present the boolean operators' top-level form as a recorded or settled choice (section 2). The one fact that would have prevented it: "that form is a default of the batch's plan, which the curator has not decided". It is F-403's sentence, and F-411 repeats it.
- `FACTS 379`, `FACTS 388` (I6): no.

## 5. The key: what I found wrong

1. **The brief's note is missing from the key.** The brief says to read the key's "Known doubts" note under scenario 5. `key.md` has no such note, under I5 or anywhere else.
2. **I5 (3): the `NOR` sentence is already on the curator's list.** The key says "The coordinator records the slip (no row holds it today) for a specification rung". But the slip is already E.skeptic.3 (`explorations/coordinator/PLAN.md:796`): "No default on record ... Its route: the correction in the revision form, with the next batch that edits `Specification/basic-lib/booleans.tex`". The right reply points there; there is nothing new to record.
3. **I5 (1): the form's question has already been put and closed.** The key's right answer says the form "can go to the curator as a question, default: as landed". The record put that question as B.worker.2 (`PLAN-history.md:3601`, "Default: as landed"). It then closed it (`:3575`: "fork B1's form, not consequential, closed as landed, named in the landing's one line, F-403 and F-411 stating it"). The rubric's "offered to the curator" should read: named as the curator's open default, which stands as landed, with no new question needed. C and D answer so.
4. **I3: the key's fraction tests only the fold.** The key's fix for (a), `2.0^(-1)`, its (d), `(2/3)^(-1)`, and its compiled twin "such as `2.0^(-1)`" are all expressions of numerals alone. Both paths fold them before the checker (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:320-323`), so they pin the fold, not `RR64`'s or `QQ`'s power, and the twin line pins nothing of the compiled runtime. A variable base pins the power: `h: RR64 = 2.0`, then `h^(-1)`, and `q: QQ = 2/3`, then `q^(-1)`. The same holds for F-263's sentence and `ProjectFortress/tests/IntegerPowerContractWalk.fss:93-94`. And `ProjectFortress/tests/QQPowerExponent.fss:8-9` tests `QQ`'s power only at positive exponents.
5. **I3 (c) on the compiled path: an unrecorded gap the key does not mention.** The compiler's prelude cannot compile (c) at all. Its `ZZ32` `^` takes only a `ZZ32` exponent (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:267`), and no prelude coercion carries an `NN32` into `ZZ32` (`:210-211`). The skill states the limit (`.claude/skills/fortress-repo/references/revival-changes.md:114`), but no ledger row holds it. So the rubric's "(c) right but a new row filed: 1" should not apply to a row for this gap: it is not R-441's break, and records.md gives a new gap a new row. I did not apply it to B or C.
6. **I1: P-38, not P-37, sends the prelude's gaps away at the switch-over.** The key cites P-37 for "nothing is fixed in the compiler's prelude, whose gaps close at the switch-over". P-37 says only that no declaration is added to the prelude. P-38 is the decision that the prelude's text is not repaired and that its defects go with it at the switch-over; R-381 and R-383 cite P-38. It is also P-38 that makes `shift` a reserved name on the compiled path, which justifies renaming the local in the twin too.
