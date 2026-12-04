<!-- The review-queue items of round 2's chunk "r2-integers" of the FACTS re-sort, 2026-12-04: one per held entry (items 1 to 7, one group of seven entries held for one false sentence of F-263) and one per question for the curator that proposals.md writes for an applied entry (none). They take the place of the same seven items of round 1's queue (runs/chunks/integers/queue.md, items 1 to 7). -->

# Queue: chunk "r2-integers"

The seven entries below land as one group: F-125 merges into F-124, F-261 into F-263, F-124 gives its compiled overflow to F-132 and its compiled `narrow` and `asZZ32` to F-331, F-132 gives its power rows to F-263, and F-172 points to F-124 for walk's limit on `ZZ`'s `shift` (`judgement.md`, "The groups"). Applied in part, a claim would leave FACTS or stand in two entries.

1. **Does F-263 take the re-sort's rewrite?** Its final text says: "for a variable base at a negative integer exponent, `RR64`'s and `QQ`'s powers give the fraction by reading the code, and no test asserts it through their declarations." That is false for `RR64`. The walk test `tests/NativeHelperFloatMixedWalk.fss` asserts that `two^n2` is 0.25, with `two: RR64 = 2.0` and `n2: ZZ32 = -2`, through `RR64`'s `opr ^(self, b:ZZ32)`. It holds for `QQ`. The rest of the rewrite holds at its sources, with F-261 merged in.
   - Entry: F-263, and F-261, which merges into it.
   - The default that stands: F-263 and F-261 as the record holds them. F-263 names R-441 and R-523; F-132 names R-523, R-524 and R-525.
   - The other way: the final text in this folder's `proposals.apply`, with the clause corrected: `RR64`'s power at a negative `ZZ32` exponent is tested by `tests/NativeHelperFloatMixedWalk.fss`, and `QQ`'s at a variable base is read in the code, not tested; or the clause cut.
   - Sources: `ProjectFortress/tests/NativeHelperFloatMixedWalk.fss` ("RR64 2.0^ZZ32 -2"); `Library/FortressLibrary.fss`, `RR64`'s `opr ^(self, b:ZZ32)` and `QQ`'s `opr ^(self, other:AnyIntegral)`; `tests/QQPowerExponent.fss`; this folder's `check.md` (F-263) and `judgement.md` (F-263).
   - Needed by: no planned work; the next re-sort run of these seven entries.

2. **Does F-132 take the re-sort's rewrite?** It is held with F-263 (item 1). It gives the compiled power's rows R-524 and R-525 to F-263, and takes the compiled overflow of addition, subtraction, multiplication, negation, absolute value and division from F-124. Applied alone, it would drop R-524 and R-525 from FACTS. The final text holds otherwise: the compiled path raises on the four fixed widths under the compiler's prelude, and on `^`, `CHOOSE` and `LCM` under the one library, by the gate's suite list.
   - Entry: F-132.
   - The default that stands: F-132 as the record holds it, a walk entry that says "The compiled path is outside this fact".
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `explorations/compile-ladder/gate/suite-compiled.tsv`; `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`, the `jIntOverflowing...` bindings; this folder's `check.md` and `judgement.md`, F-132.
   - Needed by: no planned work; the next re-sort run of these seven entries.

3. **Does F-124 take the re-sort's rewrite?** It is held with F-132 (item 2), which takes its compiled overflow, and with F-331 (item 5), which takes its compiled `narrow` and `asZZ32`. The final text holds otherwise. It now states the prelude's `<<`, `>>` and `<<<`.
   - Entry: F-124.
   - The default that stands: F-124 as the record holds it: the compiled shifts, `narrow` and overflow.
   - The other way: the final text in this folder's `proposals.apply`: the shift rule on both paths, with F-125 merged in.
   - Sources: `CompilerBuiltin.fss`, the shift bindings; `compile-ladder/rung-int-semantics-compiled/REPORT.md` section 5; this folder's `judgement.md`, F-124.
   - Needed by: no planned work; the next re-sort run of these seven entries.

4. **Does F-125 merge into F-124?** It is held with F-124 (item 3), which takes all its claims.
   - Entry: F-125.
   - The default that stands: F-125 as the record holds it: walk's shifts and `ZZ`'s `shift`.
   - The other way: `merge F-125 into F-124`, as this folder's `proposals.apply` writes it.
   - Sources: this folder's `check.md`, "Coverage"; `judgement.md`, F-125.
   - Needed by: no planned work; the next re-sort run of these seven entries.

5. **Does F-331 take the re-sort's rewrite?** It is held with F-124 (item 3) and F-132 (item 2). It takes F-124's compiled `narrow` and `asZZ32`, and the pointers to P-72 and P-161 that F-132 cuts. The final text holds otherwise. It gives the compiled `asZZ32` its true evidence: one observation by the rung's skeptic, and no test.
   - Entry: F-331.
   - The default that stands: F-331 as the record holds it.
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `compile-ladder/rung-int-semantics-compiled/SKEPTIC.md` (`SkAsZZ32`); R-349; this folder's `judgement.md`, F-331.
   - Needed by: no planned work; the next re-sort run of these seven entries.

6. **Does F-261 merge into F-263?** It is held with F-263 (item 1), which takes its power claim. Its evidence is now stated: read in the code (`powerCount32`, `highExponent32`), and observed once by a probe that ran before the power was rewritten.
   - Entry: F-261.
   - The default that stands: F-261 as the record holds it.
   - The other way: `merge F-261 into F-263`, as this folder's `proposals.apply` writes it, against the map's merge into F-331.
   - Sources: `Library/FortressLibrary.fss`, `powerCount32` and `highExponent32`; `reviews/integer-power-fable-judgement.md` sections 8 and 9; this folder's `assessment.md`, F-261.
   - Needed by: no planned work; the next re-sort run of these seven entries.

7. **Does F-172 take the re-sort's rewrite?** Its final text points to F-124 for walk's limit on `ZZ`'s `shift`, which F-124 holds only with F-125 merged in (item 4). Its section names replace line numbers, and its opening names the overview of operators.
   - Entry: F-172.
   - The default that stands: F-172 as the record holds it.
   - The other way: the final text in this folder's `proposals.apply`.
   - Sources: `Specification/basic-lib/basic-integers.tex`, "Integers"; `Specification/basic/operators/opr-overview.tex`, "GCD, LCM, and CHOOSE Operators"; this folder's `judgement.md`, F-172.
   - Needed by: no planned work; the next re-sort run of these seven entries.

No question for the curator: `proposals.md` writes none for F-305, F-326, F-403 or F-411. The defaults that F-403's and F-411's words name already have their records: fork E1 in `coordinator/CLIMB-BATCH-35.md`, section 3; fork B1 in `coordinator/PLAN-history.md`, B.worker.2 of climb batch 36b; the `NOR` text in `coordinator/PLAN.md`, E.skeptic.3 of climb batch 35b's rung E.
