<!-- The checker's report for round 2 of the re-sort's chunk "r2-integers" (11 FACTS entries), 2026-12-04, at base c8f927bd1: fidelity of each new line against the record, findings.md, plan.md, assessment.md and the cited code, rows and reports; the cold reader's answers against the source meaning; coverage of every claim of plan.md; the re-sort's rules and mechanical checks; and what each entry's new text adds. -->

# Check of the chunk "r2-integers"

Read: `proposals.md`, `proposals.apply`, `proposals.add`, `clean.txt`, `repoint.md`, `concepts.md`, `cold-read.md`, `assessment.md`, `findings.md`, `plan.md` (head and every entry's claims), `writer-1.log`; `tools/record-clarity/check.md`, `writer.md` and `resort.md`; round 1's `proposals.apply`, `check.md` (summary, F-305, the length table) and `judge/FJ-integers.md`; `judge/R07-pilot-2.md` section 6; `tests/integers/grade/grades.md` section 5. Each entry as `main` holds it (`facts-extract.sh`); rows R-349, R-383, R-386, R-441, R-442, R-453, R-523, R-524, R-525, R-908, R-1208 and the row template; P-37, P-38, P-69, P-72, P-73, P-153, P-161; F-32, F-130, F-262, F-341, F-343, F-430. By bounded reads: `CompilerBuiltin.fss` (the shifts, `CHOOSE`, `^`, the helper imports), `simpleIntArith.intShift` and `intOverflowingChoose`, `simpleUnsignedIntArith` and `simpleUnsignedLongArith` (the overflowing helpers), `simpleDoubleArith.doublePowInt`, `Library/FortressLibrary.fss` (`powerCount32`, `highExponent32`, the `CHOOSE` and `^` declarations, the boolean operators), `IntegerLiteralFoldingVisitor`'s `POWER` case, `compile-ladder/gate/suite-compiled.tsv`, `suite-compiled-2026-11-24/programs.tsv`, `rung-int-semantics-compiled/REPORT.md` sections 1, 5 and 7 and `SKEPTIC.md`, the two boolean rungs' "Decisions", `CLIMB-BATCH-35.md` fork E1, `PLAN-history.md` B.worker.2, `PLAN.md` E.skeptic.3, `booleans.tex` (`NOR`), and the tests named below. Nothing was built or run but `git`, `grep`, `sed`, `facts-extract.sh` and a length count.

"Round 1's text" is the entry's line in `runs/chunks/integers/proposals.apply`; "the old line" is the entry on `main`. Round 1's own additions were checked by round 1's checker and ruled right by `FJ-integers.md` but for the held faults; this report checks every change since round 1 at its source, and the whole line against the old line where the cold reader or the sources raised a point.

## Summary

| Entry | Verdict |
|---|---|
| F-124 (takes F-125) | wording (1, fidelity: `ZZ`'s `<<<` lost its path) |
| F-132 | wording (2, fidelity: the mechanism now spans `NN32` and `NN64`, where it is false; "too" claims an ungated scope) |
| F-263 (takes F-261) | wording (1, fidelity: R-524's range); uncertain fidelity, settled partly false (1: "not tested" for `RR64`'s power) |
| F-305 | wording (2: the raise where a coefficient does not fit, with "the smallest being"; the transfer read as the one library's alone) |
| F-326 | pass |
| F-331 | concept (1: rung, skeptic); wording (2, comprehension, owed by no finding) |
| F-403 | rule (1: "within P-37" without its few words); concept (1: fork, an undecided default) |
| F-411 | rule (1: R-?1 without whose its repair is); concept (as F-403) |
| F-172 | pass on fidelity; wording (1, comprehension, owed by no finding) |
| F-125, F-261 (merged) | coverage pass; see their takers |
| Chunk files | mechanical checks print nothing; R-?1 passes the row rules; `concepts.md` misses three terms |

Coverage holds for every claim of `plan.md`. Each fix that `findings.md` names agrees with its source, but for two words of F-263's R-524 sentence. The other failures are three conditions that round 2's own changes dropped or widened (F-124's `ZZ` `<<<`, F-132's mechanism and "too"), one sentence added from the grader's condition that says more than was searched (F-263), two pointers without their few words (F-403, F-411), and one old loss in F-305 that the cold reader caught.

## The entries

### F-124 (takes F-125)

- **Fidelity.** The stated shift rules hold: the prelude declares `<<`, `>>` and `<<<` on all four fixed widths, written by the team (`git blame`, 2012), `<<` and `>>` through the `...ByIntMod32`/`...ByLongMod64` natives (Java's shifts, count masked; on `NN32` and `NN64` `>>` is Java's `>>>`), `<<<` through `intShift`/`longShift`/`unsignedIntShift`/`unsignedLongShift`, which raise `IntegerOverflow` on a lost bit (`simpleIntArith.intShift`; `REPORT.md` section 5, "Shift counts: three shapes in the tree"). Section 5 is the right pointer.
- **Fidelity fails (a condition dropped by round 2's split).** Round 1: "Its `<<`, `>>` and `<<<`, ..., keep their own rules, but `ZZ`'s `<<<` raises a catchable `IntegerOverflow` ...", where "Its" is the compiler's prelude. Round 2 splits it, and the new sentence "`ZZ`'s `<<<` raises a catchable `IntegerOverflow` on a shift that it cannot represent." names no path. The only `<<<` in the tree's libraries is the prelude's (`CompilerBuiltin.fss`, `trait ZZ`'s `opr <<<(self, other:ZZ32): ZZ` over `jAPShiftLeft`; `grep '<<<'` finds none in `Library/` or `FortressBuiltin`); R-383's notes give it as the compiled workaround for `shift`. The cold reader guessed "walk or the one library": a walk worker would write `z <<< k` and meet no declaration.
  - **Wording:** "The prelude's `ZZ` `<<<` raises a catchable `IntegerOverflow` on a shift that it cannot represent."
- **Comprehension.** The reader's other answers match the sources. "R-442" looked to the reader like a different gap (the skill cites it for `RR64`'s conversion): R-442 holds several defects, which `proposals.md` lists for the coordinator to split; the bare verdict beside it says which one this is. Whether walk has `<<`, `>>`, `<<<` at all was not said; it has none (above). That is not owed by a finding; if the fix round touches the sentence, "; the one library declares none of the three" is true by the same grep.

### F-132

- **Fidelity of the widened scope.** Holds for the prelude: the suite list runs `tests/FixedWidthOverflowRungB.fss` under `prelude` (its asserts: `+`, `-`, negation and `DOT` raise on `NN32` and `NN64` too) and `tests/PowChooseLcmRungE.fss` under `one`; the prelude's `NN32` operations call `jUnsignedIntOverflowing...`. `Integer3.fss` is `ZZ32` only (its `shouldOverflow` lines). True.
- **Fidelity fails (a condition lost by the widening).** Round 1's "There addition and subtraction test the sign bits ... Negation, absolute value and division overflow only at the minimum value and test exactly for it, so `|0|`, `-0` and `0 DIV -1` answer 0" followed a scope of `ZZ32` and `ZZ64`. Round 2 widened that scope to the four fixed widths and kept "There", so both sentences now cover `NN32` and `NN64`, where they are false: `unsignedIntOverflowingAdd` sums in 64 bits and range-checks, `unsignedLongOverflowingAdd` compares unsigned, and `unsignedIntOverflowingNeg`/`unsignedLongOverflowingNeg` raise at every nonzero value (the test asserts `-oneU` raises). The cold reader saw it ("describe signed types").
  - **Wording:** "There, on `ZZ32` and `ZZ64`, addition and subtraction test the sign bits, ..." and "Their negation, absolute value and division overflow only at the minimum value and test exactly for it, so ...".
- **Uncertain fidelity, settled: says more than the evidence.** "under the one library it holds for `^`, `CHOOSE` and `LCM` too": "too" reads as the six operations plus three under the one library (the cold reader's first reading). The six are not gated under the one library: `FixedWidthOverflowRungB.fss` is listed under `prelude`, and at the list's count of 2026-11-24 it failed under the one library at `typecheck` (`suite-compiled-2026-11-24/programs.tsv`). 
  - **Wording:** "On the compiled path it holds under the compiler's prelude on the four fixed widths for `+`, `-`, `DOT`, `DIV`, negation and absolute value, and under the one library for `^`, `CHOOSE` and `LCM`."
- **Comprehension.** Otherwise as the sources mean. "P-73, walk's overflow rule" is right (P-73: "The decision is walk's").

### F-263 (takes F-261)

- **Fidelity of the findings' fixes.** R-523 ("overflows without a catchable `IntegerOverflow`") and R-525 ("adds its operands, so `3^2` is 5"; `unsignedLongExp` is `return a + b;`) hold. The unsigned power's route holds: `powerCount32` sends an `NN32` whose signed value is negative to `highExponent32` (2147483647), and the probe ran on `3f463d3b5`, an ancestor of `5ad4a9957` and `0122a399a` (`git merge-base`). "A numeral such as `2`" follows F-341. "By reading" for microGPT holds (`perf-probes/integer-power/REPORT.md` section 1.6; today the two programs' powers have a float base, and `strToInt` is reached from `FlatData.fss` and `FlatData2.fss`).
- **Fidelity fails (says more than the row).** "its `NN32` power saturates at 2147483647 for results that fit `NN32` (R-524)": every result below 2^31 also fits `NN32` and comes out right. R-524: "saturates at 2147483647 for every result in [2^31, 2^32)"; its notes: results above 2^32 − 1 raise. `findings.md`'s right reading gives the range.
  - **Wording:** "its `NN32` power saturates at 2147483647 for every result from 2^31 to 2^32 − 1, values that fit `NN32` (R-524)".
- **Uncertain fidelity, settled partly false.** "for a variable base, `RR64`'s and `QQ`'s powers at a negative exponent are read in the code, not tested." The assessment settled that the two named tests pin the fold; it did not search for a variable base. A bounded search finds: `tests/NativeHelperFamilyFloatWalk.fss` asserts `two^m1` = 0.5 with `two: RR64 = 2.0` and `m1: RR64 = -1.0`, so `RR64`'s power at a negative `RR64` exponent is tested under walk; `compiler_tests/NativeHelperFamilyFloatMixedCompiled.fss` asserts `doublePowInt(2.0, -2)` = 0.25 through a direct binding of the helper that `RR64`'s `opr ^(self, b:ZZ32)` binds; `tests/compoundArray.fss` prints `3 v^(-2)`, `v: RR64`, unasserted. No test asserts a variable base at a negative integer exponent through the library's declaration. The sentence also does not say what the reading gives (the cold reader: "what they return ... is not said"): `doublePowInt` is `Math.pow`, and `QQ`'s `opr ^` inverts the fraction at a negative `ZZ32`, `ZZ64` or `ZZ` exponent.
  - **Wording:** "Those two values are the numeral fold's (`IntegerLiteralFoldingVisitor`); for a variable base at a negative integer exponent, `RR64`'s and `QQ`'s powers give the fraction by reading the code, and no test asserts it through their declarations."
- **Comprehension.** "not a sign error" (old words): the reader could not tell what it adds; the new route sentence ("reads ... as a high exponent") now says it. Not owed. "leaves" was read rightly.

### F-305

- **Fidelity of the findings' fixes.** The fold holds (`intOverflowingChoose`: `if (k > (n >> 1)) k = n - k;` before the table; `maxIntChooseSafeN` has 15 entries, `k` 2 to 16, `maxLongChooseSafeN` 32, `k` 2 to 33). `NN32`'s binding to `unsignedIntOverflowingChoose` on both libraries holds (`CompilerBuiltin.fss` and `FortressBuiltin.fss`, `NN32`'s `opr CHOOSE`), and that helper calls `simpleLongArith.longOverflowingChoose`.
- **Fidelity fails (says less than the old line; round 1's loss, which the cold reader caught).** The old opening: "the helper is exact, raises `IntegerOverflow` where the binomial coefficient does not fit". The new line raises only "there", past the table's end, and "the smallest being `34 CHOOSE 17`" can be read as the smallest overflowing coefficient. `34 CHOOSE 16` (2,203,961,430) does not fit `ZZ32`; its folded `k` is 16, inside the table, `n` passes `maxIntChooseSafeN[14]` (29), and `intSlowCautiousChoose` answers -1, so the helper raises. F-132 points here for the compiled `CHOOSE`'s raise, so no entry states it for the compiled path.
  - **Wording:** "Each helper gives the exact coefficient, or raises `IntegerOverflow` where it does not fit. It first folds `k` to `n - k` where that is smaller; every coefficient whose folded `k` lies past the end of the helper's safe-bound table overflows, the smallest of these being `34 CHOOSE 17` on `ZZ32` and `68 CHOOSE 34` on `ZZ64`."
- **Wording (comprehension).** "the one library passes its arguments through the `NN32` argument transfer" reads as a contrast with the prelude, which the cold reader took. The prelude passes them through the same transfer helper by its own call (`jMakeZZ32FromNN32`, imported as `makeZZ32FromNN32WithSpecialCompilerHackForNN32ArgumentType`, one of the transfer helpers that `NamingCzar` names); the one library gets it from the checker's rewrite (`references/compiler.md`, the six transfer helpers).
  - **Wording:** "...which calls the `ZZ64` helper; on the compiled path both libraries pass its arguments through the `NN32` argument transfer."
- **Concepts.** "safe-bound table" and "slow path" belong to this entry alone; the reader read both rightly from context, so no definition is needed. "the guards": see Concepts.

### F-326

- **Pass.** "(R-908; P-38, the curator's rule that the prelude's text is not repaired)" puts back what the line before `218489d2a` held ("(P-38, R-908)"), in the form `findings.md` allows; P-38: "The compiler prelude's own text is not repaired". The reader read it so ("not repaired, per P-38"). `proposals.md`'s decision for it ("a worker ... would otherwise repair it") is also settled for every compiled-path worker by `references/compiler.md:34` ("leave the prelude's text"); the words' ground is rule 5's whose-words and the finding, which suffices.
- The reader's title-against-body question (`===` under the prelude) is the landed text's, a limit in the body as the form puts it; R-112's missing limit is the note for a later pass (`plan.md`). Neither is this round's.

### F-331

- **Fidelity.** The `asZZ32` correction holds: `SKEPTIC.md` (`SkAsZZ32`: "ZZ64 2^32 .asZZ32. Compiled gives IntegerOverflow"); no program of `compiler_tests/` or `library_tests/` asserts it out of range, and none of the three walk tests that use `asZZ32` is in the suite list. The report's sections 1 (d) and 7 also state the getter keeps its throw, from the same probe, so "observed once by the rung's skeptic" is the evidence's kind. Section 7, "Loud to quiet", is a right pointer for `narrow`. F-32's few words agree with F-32.
- **Comprehension (wording, owed by no finding).** The reader could not tell what `compiler_tests/XXXZZNarrowRungP` gates: it is R-349's reproducer ('ZZ has no getter called asZZ32'). Wording: "the expected failure `compiler_tests/XXXZZNarrowRungP` (R-349)". The reader could not tell why F-32 is named; its tie is that the getters' 5 bare helper bindings are counted there, a count that a change of binding moves. Wording: "The getters' 5 bare helper bindings are among the one library's live native bindings that F-32 counts."
- **Concept.** "the rung's skeptic": see Concepts.

### F-403

- **Fidelity.** "That form is the rung's default (fork E1), which the curator has not decided (`.../REPORT.md`, "Decisions", decision 1)" holds: decision 1 is "(fork E1)"; `CLIMB-BATCH-35.md` E1, "**Default: so.**"; `PLAN-history.md` B.worker.2, "the curator has decided neither (F-403, F-411) ... Default: as landed". The compiled run's gate holds (`suite-compiled.tsv`, `tests/BooleanEquivalenceWalk.fss`, `one`). The `APPROX` sentence stays cut, F-430's opening leading to it: right, as `findings.md` lists it among round 1's parts that stand.
- **Rule (a pointer without its few words).** Round 1: "a worker's choice, since P-37 adds nothing to the compiler's prelude". Round 2 put back the old line's "within P-37", which names no subject of P-37; the cold reader: "I cannot tell what P-37 permits for the one library's operator form". The rung's decision 1 lists "a declaration in the prelude (P-37)" among the ways not taken, and P-37 says "no declaration is added to the compiler's prelude".
  - **Wording:** "... as top-level operators beside `<->`, within P-37, which adds no declaration to the compiler's prelude."
- **Concept.** "the rung's default (fork E1), which the curator has not decided": the reader got the meaning but not what a worker does meanwhile. See Concepts.

### F-411

- **Fidelity.** "the rung's default (fork B1, which extends fork E1's), which the curator has not decided (`.../REPORT.md`, "Decisions", decision 1)" holds: decision 1 is "(fork B1)"; B.worker.2's words. The gate's run holds (`BooleanOplusNandNorMajorityWalk.fss`, `one`). The library's bodies hold (`FortressLibrary.fss`, `opr NOR(a, b) = NOT (a OR b)` and the rest).
- **Rule (whose the repair is, missing beside the row).** "the specification's method entry for `NOR` describes `OR` (R-?1)". R-?1's notes say whose its repair is: "whether to correct the entry in the revision form is the curator's question, E.skeptic.3 ..., with no default on record" (`PLAN.md`, E.skeptic.3). By the shape's rule the pointer carries whose the decision is where the row says it, even where the row says it too. A worker whose batch edits `booleans.tex` decides by it; no skill line says it.
  - **Wording:** "the specification's method entry for `NOR` describes `OR`, its correction the curator's open question (R-?1)."
- **Comprehension.** "R-?1" is a label that the coordinator numbers; the reader's doubt ends there. Concept: as F-403.

### F-172

- **Pass on fidelity.** Unchanged from round 1, whose section names hold (`basic-integers.tex`, section "Integers"; `opr-overview.tex`, subsection "GCD, LCM, and CHOOSE Operators"). It lands with G1 for "(walk's limit: F-124)", which holds once F-125 merges.
- **Comprehension (wording, owed by no finding).** The reader asked whether these passages are the team's text or the revival's: the decision record says the revival's rung edited them in place, with Appendix I entries ("Shifts and narrowing on the integer types", "The greatest common divisor and the least common multiple"; `decision-record.md` section 1). A worker who cites them as the team's intent when weighing a conflict decides otherwise. A sentence such as "These passages are the revival's revisions, with their Appendix I entries (`decision-record.md` section 1)" would hold it; whether the getters' and the power's passages are also revisions I did not settle. For the judge; not owed.

## Coverage

Every claim number of `plan.md` was found where `proposals.md` says:

- **F-124.** c1 and c7 in F-124 (c7 needs its path, above); c2 in F-331 ("Its `narrow` of a `ZZ64` or an `NN64` keeps the low 32 bits"); c3's rules in F-124, its `asZZ32` in F-331; c4, c5, c6 in F-132; c8 in F-124 (`IntSemanticsRungB.fss`) and F-132 (both tests); c9 in F-124, F-132 and F-331 (F-331 now cites section 7 for `narrow` and `SKEPTIC.md` for `asZZ32`, both right).
- **F-125.** c1, c3, c4 in F-124's walk sentences; c2 "It builds P-69"; c5 as "The compiler's prelude declares no `shift` (R-383)"; c6, c7 in F-124's tests and detail.
- **F-132.** c1 to c4, c7, c8 in F-132; c3's "(P-72, P-161)" in F-331's "It builds"; c5 with R-453 and R-1208; c6 in F-263 with its three rows, F-132 pointing there.
- **F-261.** c1's "keeps the bits" is F-331's; its example removed (a worker converting with `unsigned` decides by F-331's rule; no live file cites F-261 for it: `orientation/README.md:16` and `orientation.js:23` use the number as an argument example). c2 and c3 in F-263's unsigned sentence, c3 as a limit (the code handles the case: `powerCount32`). c4 in F-263's detail.
- **F-263.** c1 to c5, c7 to c11 in F-263; c6 removed: a worker who changes a power's declaration runs the gate, whose distance stage holds it (F-53's distance of 0 over the library); no live file cites F-263 for it (`sources.md:759-760` cite it for the integer and rational power, which stay).
- **F-305.** c1 to c8 in F-305 (line numbers cut, the F-313 pointer cut since F-313 holds the `NN64` transfer, not this). The old opening's "raises where the coefficient does not fit" is lost (above).
- **F-326.** c1 to c9 as landed; c4 with P-38 back.
- **F-331.** c1 to c10 in F-331 (c6 as round 1 narrowed it to the low-bits names; c8 as F-32 with its few words).
- **F-403.** c1 to c6, c12, c13 in F-403; c7 to c9 in F-429 since overloading's step 7, not on `main`'s line; c10 cut, F-430 holding it; c11 gone (R-1121 fixed).
- **F-411.** c1 to c8 in F-411; c5's defect in R-?1, the verdict in the entry.
- **F-172.** c1 to c9 in F-172.

Live citers (`git grep -w` over POSITIONS, PLAN, the review queue, `.claude`, the ledger and `ProjectFortress/`): `review-queue.md:1243` keeps F-125 (it asks about F-125 itself); P-73 cites F-132 for what is built and its tests, which holds; P-168, `PLAN.md:66-67`, `review-queue.md:878`, `:899` cite F-326, F-305 and F-331 for claims that stay. `repoint.md` is right. No removal changes a decision.

## Rule

- **Mechanical checks** (`resort.md`, run in the chunk's folder): the openings check prints nothing; the row check prints nothing.
- **Openings.** Each is one sentence in the subject's words with no number, example or limit. F-263's joins two claims of one subject, as round 1's did and `FJ-integers.md` gate 6 passed.
- **Moves.** F-125 into F-124 and F-261 into F-263 go to owners whose openings name what a searcher looks for (the shift at or beyond the width; the integer power at a negative exponent). F-124's compiled overflow to F-132 and its `narrow` and `asZZ32` to F-331: the same.
- **Pointers.** F-403's "within P-37" and F-411's "(R-?1)" lack their few words (above). Every other pointer has them. No entry outside the chunk is written; no pointer runs the wrong way.
- **R-?1** (`proposals.add`, section 4, beside R-1121): one defect (the `NOR` entry's sentence); no `F-N` or `P-N`; 856 characters, notes 432, claim 259 (by count on the line); eight cells; status, class and spec citation in the template's form (16 rows use `design limit (specification)`); each sentence checked against `booleans.tex` (`:76`, `:138`, `:293-294`, unchanged since `832988d7c`), `FortressLibrary.fss` (`opr NOR`), the test and `PLAN.md:796`. It names E.skeptic.3 in words. Pass.
- **No row rewritten:** no row names an entry of the chunk (`grep -w` over the ledger).
- **For the judge, not counted.** By rule 5's letter ("whose the decision is where the old entry or the row says it"), the pointers to R-441, R-523, R-524, R-525 (F-263) and R-453, R-1208 (F-132) would carry "not repaired before the switch-over, by the curator's rule", since each row's notes name P-38 for it; F-124's R-442 and R-383 and F-331's R-349 name the switch-over with POSITIONS too. `references/compiler.md:34` tells every compiled-path worker to leave the prelude's text, so no decision turns on those words today, and no old line held them (the sweep looked for cuts). The rows lose their `P-38` when next rewritten, and then only the entries could hold it.

## What the text adds

| Entry | Old | Round 1 | New | New − old |
|---|---|---|---|---|
| F-124 (with F-125) | 1,111 + 655 | 1,168 | 1,342 | -424 |
| F-132 | 1,229 | 1,839 | 2,054 | +825 |
| F-263 (with F-261) | 1,709 + 312 | 1,694 | 2,137 | +116 |
| F-305 | 1,460 | 1,245 | 1,332 | -128 |
| F-326 | 1,155 | 1,155 | 1,221 | +66 |
| F-331 | 1,317 | 1,633 | 1,822 | +505 |
| F-403 | 1,244 | 1,770 | 1,349 | +105 |
| F-411 | 1,136 | 1,339 | 1,391 | +255 |
| F-172 | 1,233 | 1,304 | 1,304 | +71 |
| Total | 12,561 | | 13,952 | +1,391 |

Characters of each line after "- F-N ". Openings: 1,836 old, 963 new. Over 600 characters: 10 of 11 old, 9 of 9 new.

The sentences that round 2 adds to round 1's text (round 1's additions are in round 1's `check.md`, "What the text adds"), each with where it came from, the test and its source:

- **F-124.** "The prelude's `<<`, `>>` and `<<<`, ..., are declared on all four fixed widths: `<<` and `>>` take the count modulo the width, ..., and `<<<` ... raises `IntegerOverflow` where a left shift loses a bit." From claim 3 ("keep their own rules"). A worker who needs a compiled `NN32` or `NN64` shift, where no `LSHIFT` exists, decides by it. True at its source. Stays. "sections 1 and 5": the pointer for it. Stays.
- **F-132.** The widened compiled scope: a worker would take a compiled `NN32` `+` as unchecked. True for the prelude; "too" says more (above). Its tests clause (the suite list's two programs): the evidence of that scope. Stays. "(`ZZ32`)" for `Integer3.fss`: true. "The prelude's powers": the referent. Stays.
- **F-263.** The `powerCount32` route and "That is read in the code; a probe observed it once, before the power was rewritten": the evidence's kind; a worker would trust a probe of older code. True. Stays. "Those two values are the numeral fold's ...": from the grader's condition; a worker who relies on a variable base's power learns how it is known. Partly false (above). "By reading,": the kind. Stays. The three rows' own few words: from the finding; true but for R-524's range.
- **F-305.** "Each helper first folds `k` ...": from the finding; a worker sizing a call would expect an overflow at `40 CHOOSE 30`. True. Stays. "Both libraries bind `NN32`'s `CHOOSE` to ...": from the assessment; true; its transfer clause needs "both" (above).
- **F-326.** "; P-38, the curator's rule that the prelude's text is not repaired": from the finding; whose-words put back. Stays.
- **F-331.** "Its `asZZ32` of a `ZZ64` raises ..., observed once by the rung's skeptic and gated by no test": the evidence corrected; on the compiled path it is the only checked narrowing of a `ZZ64`, so a worker who needs a loud narrowing decides by it. True. Stays. "F-32 counts the one library's live native bindings and those that name a helper": the pointer's few words; true; its purpose unclear (above).
- **F-403.** "That form is the rung's default (fork E1), which the curator has not decided (... decision 1)": from the finding; the coordinator refuses a worker's move of the operators into `Boolean` as the curator's open default (`FJ-integers.md`, gate 1). True. Stays.
- **F-411.** The same clause with fork B1. True. Stays.

## Concepts the cold reader lacked

- **rung**, **skeptic** (and **climb batch**): a unit of work of a batch and its reviewing agent, whose reports the entries cite (F-331, F-403, F-411). The cold reader read both from context; the skill defines neither. Define in the short orientation that replaces the revival part. `concepts.md` lists neither.
- **fork**, and **a default that the curator has not decided**: a choice point of a batch's plan, and what its default requires of a worker: the landed form stands as the default, and a change of it is the curator's to decide, not a worker's (B.worker.2: "Default: as landed"). The reader resolved "fork" but asked what a worker must do meanwhile (F-403, F-411). Define both in the `fortress-repo` core, beside "curator". `concepts.md` lists "fork" without what the default requires.
- **guard** (as a kind of test, F-305's "the guards"): define in `references/tests-writing.md`, or drop the word from the entry.
- `concepts.md` asks the skill to define "the compiler's prelude", "the switch-over", "the gate's suite list" and "the numeral fold"; the cold reader found all four in the skill already (`SKILL.md`, `compiler.md`, `gate.md`). Harmless, but the skill writer should know they exist. Its "For the skill writer" line on `tools/orientation/regression/key.md:661` is right: the suite list runs `BooleanEquivalenceWalk.fss` under `one`.
