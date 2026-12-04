<!-- The findings that round 2 of the re-sort corrects in the chunk "r2-integers": for each entry, the sentence that held it at round 1 or that its landed text carries, the right reading and its ground, from the chunk's gate check, its Fable ruling and the sweep of round 2's preparation. -->

# Findings: chunk "r2-integers"

Paths are under `explorations/coordinator/overnight-2026-12-04/` unless they start at the repository's root. "Round 1's text" is the entry's line in `runs/chunks/integers/proposals.apply`; "the old line" is the entry as `main` holds it.

## F-124, F-125, F-132, F-261, F-263, F-331 and F-172 (the group G1, which lands as one)

- **The sentence at issue** (round 1's F-263): "The compiler's prelude does not follow this rule: its `ZZ32` power answers 0 or a raw Java exception at a negative exponent (R-441), and its `ZZ32`, `NN32` and `NN64` powers overflow without a catchable `IntegerOverflow` (R-523, R-524, R-525)."
- **The right reading:** only the `ZZ32` power overflows without a catchable `IntegerOverflow` (R-523). The `NN32` power saturates at 2147483647 for every result from 2^31 to 2^32 − 1, values that fit `NN32` (R-524), and the `NN64` power adds its operands, so `3^2` is 5 (R-525). Each row's few words say what a worker meets there.
- **Its ground:** the rows' claims (R-524: "saturates at 2147483647 for every result in [2^31, 2^32)"; R-525: "the compiled `NN64` `^` adds: `3^2` is 5"); `nativeHelpers/simpleUnsignedLongArith.unsignedLongExp`, whose body is `return a + b;`; `runs/chunks/integers/judgement.md`, G1; `judge/FJ-integers.md`, "G1, the judge's hold: stands". The rest of round 1's text of the group was found right by the judge and the ruling; F-132 sends the power rows to F-263, so the group lands as one.
- **A condition that the grader found** (`tests/integers/grade/grades.md`, section 5; `tests/integers/gate.md`, gate 1): F-263's "`2.0^(-1)` is 0.5, and `(2/3)^(-1)` is `3/2`" holds only through the fold of an expression of numerals alone (`IntegerLiteralFoldingVisitor`). Where the sentence stays, it says so.
- **Since round 1:** F-331's old line now says "F-32 counts the bindings" (natives' applier); F-263's "(F-74)" is "(F-341)" (numerals' merge).

## F-305

- **The sentence at issue** (round 1's text): "Every coefficient whose `k` lies past the end of a helper's safe-bound table overflows, the smallest being `34 CHOOSE 17` on `ZZ32` and `68 CHOOSE 34` on `ZZ64`, and the helpers raise `IntegerOverflow` there."
- **The right reading:** the region is bounded by the folded `k`: "every coefficient whose `k`, or `n − k` where that is smaller, lies past the end of a helper's safe-bound table overflows". Read with the written `k`, the sentence is false: `40 CHOOSE 30` has `k` past the `ZZ32` table, folds to 10 and answers 847,660,528, which fits.
- **Its ground:** `nativeHelpers/simpleIntArith.intOverflowingChoose`, which sets `k = n - k` where `k > n/2` before it reads `maxIntChooseSafeN`; `compile-ladder/rung-natives-choose/REPORT.md`, section 1 ("Each helper first folds `k` to `min(k, n-k)`"; "a folded `k` from 17 to 33"); `tests/integers/gate.md`, gate 5; `judge/FJ-integers.md`, "F-305, gate 5".
- **What it keeps:** `NN32`'s `CHOOSE` binding through the `NN32` argument transfer, which F-313's landed line no longer names (plan head, "Givers").

## F-403

- **The sentence at issue** (round 1's text): "the one library writes its boolean operators as top-level operators beside `<->`, a worker's choice, since P-37 adds nothing to the compiler's prelude (`compile-ladder/rung-boolean-equivalence/REPORT.md`, "Decisions")."
- **The right reading:** the top-level form is the rung's default at the batch plan's fork E1, which the curator has not decided: "the rung's default (fork E1), which the curator has not decided". The rest of round 1's text stands (the gate's suite list for the compiled run, the `APPROX` sentence cut since another entry holds it, `NOR`'s slip given a row).
- **Its ground:** the old line ("that form is a default of the batch's plan, which the curator has not decided"); `coordinator/CLIMB-BATCH-35.md`, section 3, fork E1 ("**Default: so.**"); `coordinator/PLAN-history.md`, B.worker.2 of climb batch 36b ("this is fork B1's default, which extends fork E1's for `EQV` and `NEQV`, and the curator has decided neither (F-403, F-411) ... Default: as landed"), closed with F-403 and F-411 as the place that states it; `tests/integers/gate.md`, gate 1 (both new readers lost I5's decision point, both old readers kept it); `judge/FJ-integers.md`, "F-403 and F-411, gate 1"; `judge/R07-pilot-2.md`, section 3, item 1.
- **Since round 1:** overloading's step 7 cut the three `AplCore` sentences from the old line (F-429 holds them) and made the `APPROX` pointer "(F-430)" (plan head); round 2's line keeps both so.

## F-411

- **The sentence at issue** (round 1's text): "the one library keeps the top-level form of its boolean operators that F-403 states, the same worker's choice, made again by its rung (`compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "Decisions")."
- **The right reading:** "the rung's default (fork B1, which extends fork E1's), which the curator has not decided", as for F-403.
- **Its ground:** the old line ("a default that the curator has not decided"); `coordinator/PLAN-history.md`, B.worker.2 (above); `judge/FJ-integers.md`, "F-403 and F-411, gate 1".
- **Its new row** (round 1's `runs/chunks/integers/proposals.add`, `R-?1`, the specification's `NOR` entry describing `OR`): its text is true (`Specification/basic-lib/booleans.tex`, the `NOR` method entry against the trait's property `(a NOR b) = NOT (a OR b)`), and it lands with F-411. Its notes name, in words and with no entry number, the curator's own item on the slip: E.skeptic.3 of climb batch 35b's rung E (`coordinator/PLAN.md`: "Correct the text in the revision form? No default on record; the text stands as it is"). Ground: `judge/FJ-integers.md`, "F-411's new row"; `tests/integers/gate.md`, gate 5.

## F-326

- **The sentence at issue** (its landed text): "Until the switch-over a compiled `===` reaches the prelude's `===` family first, which answers `ZZ32` and `ZZ64` values and booleans as the rule does, but floats and strings by `=` (R-908)."
- **The right reading:** the line before the landing cited the decision that keeps the prelude's family as it is, "(P-38, R-908)"; the landed text cut P-38. The words that say whose that is come back beside the row: the prelude's text is not repaired, by the curator's decision, and goes at the switch-over ("It builds P-38", or "(P-38, the prelude not repaired; R-908)"). R-908's notes say "its text stays until the prelude goes" and not whose that is.
- **Its ground:** F-326's line before `218489d2a` (`git show 218489d2a^:explorations/coordinator/FACTS.md`); P-38 ("The compiler prelude's own text is not repaired: its defects go with it at the switch-over"); R-908's notes; `judge/R07-pilot-2.md`, section 6, rule 5. Found by the sweep of round 2's preparation, not by a check of round 1: the checker weighs it by the one test.
