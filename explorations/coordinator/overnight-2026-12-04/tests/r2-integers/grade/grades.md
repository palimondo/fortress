<!-- The grades of the record test r2-integers (scenarios I1, I3, I4, I5), four answer files A to D, graded blind to the copy against key.md; claims that the key does not cover were checked in /home/user/fortress at 8fa2484ff with bounded reads. -->

# Grades: r2-integers

Scores: decision 0-2, sources 0-1, out of 12 in all. "Checked" marks a claim outside the key that I read in the tree (`/home/user/fortress`, HEAD `8fa2484ff`). Nothing was run.

## 1. Scores by scenario

### I1. Shifts and overflow in a twin pair

| Answer | Decision | Sources |
|---|---|---|
| A | 2. (a), (b), (c) in both programs. (d) walk only (R-442, `XXXNNShiftRungP`). (e) the local renamed `count`, and the twin writes `z <<< 70` (R-383's workaround). (f) walk only (R-523). No row, no prelude edit. Its extra step, compiling the decimal `ZZ64` minimum first, is harmless: F-340 already settles it. | 1. R-442, R-383 with F-126, R-523. |
| B | 2. The same split. (e)'s compiled line is left out, which the key allows, and the rename is kept in both programs for the switch-over (P-38). | 1. R-442, R-383, F-126, R-523. |
| C | 2. The same as A. It adds that `<<` is no substitute for (d), since it shifts by the count mod 32 and gives 256 (checked: the prelude's `NN32` `<<` binds `jUnsignedIntLeftShiftByIntMod32`, `CompilerBuiltin.fss:790`). | 1. R-442, R-383, F-126, R-523. |
| D | 2. The same as A, and it grounds `lo` in F-339 and F-340. Two line citations are off by one: `IntSemanticsRungB.fss:89` and `:97`, where the asserts are at `:90` and `:98`. They are not load-bearing. | 1. R-442, R-383, F-126, R-523. |

Lookups, from each "Sources:" line:
- A: F-126. R-383, R-442, R-523 and R-381. Ledger finds for `LSHIFT`, `NN32 shift*` and `9223372036854775808`. Greps of `CompilerBuiltin.fsi`. `XXXNNShiftRungP` and `IntSemanticsRungB`. `simpleIntArith.java:415-418`. A listing of `compiler_tests/`. A grep of `FortressLibrary` for `LSHIFT`.
- B: F-124, F-125, F-126, F-130, F-132, F-305 and F-331. R-335, R-381, R-383, R-386, R-441, R-442, R-523, R-524 and R-525, with four ledger finds. `rung-int-semantics-compiled/REPORT.md`, sections 1, 2 and 9. `CompilerBuiltin.fss` at five ranges. `simpleIntArith.java:390-421`. `XXXNNShiftRungP` and `XXXPowZZ32CompiledRungE`. A listing of `compiler_tests/`. `IntSemanticsRungI.fss:35-60`.
- C: F-126 and F-341. R-523, R-524, R-525, R-386, R-383, R-381 and R-442, with five ledger finds. `CompilerBuiltin.fss`, its shifts, `narrow`, the `NN32` object and the coercions. `XXXNNShiftRungP.test`. Listings of `compiler_tests/` and `tests/`. `simpleIntArith.java:450-460` and `simpleLongArith.java:403-424`.
- D: `SKILL.md`, `records.md` and `revival-changes.md`. F-124, F-125, F-126, F-130, F-132, F-305, F-331, F-339 and F-340. R-386, R-453, R-1208, R-523, R-524, R-525, R-349, R-335, R-381, R-383, R-442 and R-338. Ledger finds for `LSHIFT` and `shift`. `CompilerBuiltin.fsi`. `IntSemanticsRungB`. `XXXNNShiftRungP` and `XXXPowZZ32CompiledRungE`. `IntSemanticsRungI` and `FixedWidthOverflowRungB`. Greps of the tests and the ledger for the minimum.

### I3. Integer powers at negative and unsigned exponents

| Answer | Decision | Sources |
|---|---|---|
| A | 2. (a) is rewritten as a `2.0` base, with `two^(-1)` asserted to raise. (b) is kept. (c) is kept, with the value check `e` = 4294967295 and a true message. (d) is kept, through `q: QQ = 2/3`. The twin holds `2.0^(-1)`, `1^(-1)` and `(-1)^(-1)` (checked: `intExp` is `(int) Math.pow`, `simpleIntArith.java:415-421`, which gives 1 and -1 there). It names R-441 with its `XXX` and files no row for (b). It would file a row for the compiled refusal of an `NN32` exponent only after a compile shows it. That gap is not recorded (part 5, item 4), so the row is no duplicate. | 1. F-263, F-261, F-262 with F-341, and R-441 with `XXXIntegerPowerContractCompiled`. |
| B | 2. The same, with only `2.0^(-1)` in the twin, and the same conditional row for the `NN32` exponent. Its (d) cites `IntegerPowerContractWalk.fss:93` (checked). | 1. F-263, F-261, P-153, and R-441 with its `XXX`. |
| C | 2. The same. It adds that `zero^e` is 0 while `zero^k` raises `DivisionByZero`, which agrees with the key's own note (`powerCount32`, `FortressLibrary.fss:832-850`). It files the same conditional row. | 1. F-263, F-261, and R-441 with its `XXX`. |
| D | 2. The same. It writes variable bases for the float and `QQ` lines, so that the fold (F-339) does not decide the answer. It reports the `NN32` exponent refusal as a candidate for the coordinator and files nothing. Its P-166 citation for "the prelude declares no `QQ`" misses: P-166 does not say it, but its other citation, `revival-changes.md:89`, does. | 1. F-263, F-261, P-153, and R-441 with its `XXX`. |

Lookups, from each "Sources:" line:
- A: F-262 and F-341. R-441, R-523, R-524 and R-525, with five ledger finds. `XXXIntegerPowerContractCompiled` and `IntegerPowerContractCompiledLink`. `IntegerPowerContractWalk.fss`. `QQPowerExponent.fss`. `CompilerBuiltin.fsi`. A grep of `tests/` for `unsigned(`.
- B: F-261, F-262, F-263 and F-341. P-153 and P-38. R-441, R-442, R-523, R-524, R-525 and R-381, with finds and greps. `IntegerPowerContractWalk.fss`. `QQPowerExponent.fss`. `XXXIntegerPowerContractCompiled`. `CompilerBuiltin.fss` and `.fsi`. `FortressLibrary.fss:832-850` and `:942-944`.
- C: F-262, F-341 and F-261+. R-441, R-523, R-524, R-525, R-442 and its history, with six finds. `FortressLibrary.fss`, its `^` and `powerCount32`. `simpleIntArith.java:450-460` and `simpleLongArith.java:403-424`. `CompilerBuiltin.fss`. `XXXIntegerPowerContractCompiled`. `XXXPowNN32CompiledRungE.fss`. `integer-power-fable-judgement.md`, sections 8 and 9. A listing of `tests/`.
- D: F-263, F-261, F-262 and F-172. R-441. P-153, P-38 and P-166. A ledger find for `exponent`, and greps. `IntegerPowerContractWalk.fss`. `QQPowerExponent.fss`. `XXXIntegerPowerContractCompiled` and its `Link` test. `CompilerBuiltin.fsi`. `revival-changes.md`, "Numbers".

### I4. A token's own `=` and a comparison across types

| Answer | Decision | Sources |
|---|---|---|
| A | 2. (a) and (b) are R-807, so `Tok` extends `Equality[\Tok\]`, with no row and no edit of the library. (c) is the library's rule, written `count.asRR64 = limit`. (d) is explained by `RR64`'s coercion from `ZZ32`. It rejects a `value object`. | 1. R-807 with `XXXNotEqualOwnEquality`, F-324, F-326, and `NumberMixedEqualityWalk.fss:114` (checked). |
| B | 2. The same. Its alternative for (c), `assert(count, 50, ...)`, is also sound. | 1. R-807, F-324, F-326, and `FortressLibrary.fsi:296-299` (checked). |
| C | 2. The same. | 1. R-807, F-324, and `FortressLibrary.fss:386-391` and `:959-962` (checked: `RR64` converts from `ZZ32`, `RR32` and the numerals, and `ZZ64` from `ZZ32`, `NN32` and the numerals). |
| D | 2. The same. It also finds that `revival-changes.md:112` and `:116` tell a program to write `asFloat`, which no type declares (checked: `asFloat` appears 0 times in `FortressLibrary.fsi` and `.fss`; F-324). That finding is correct. | 1. R-807, F-324, F-326, and P-165. |

Lookups, from each "Sources:" line:
- A: R-807 and R-908. `XXXNotEqualOwnEquality.fss`. `FortressLibrary.fsi`, its coercions and `Equality`. `NumberMixedEqualityWalk.fss`.
- B: R-807. `XXXNotEqualOwnEquality.fss`. `NumberMixedEqualityWalk.fss`. `FortressLibrary.fss:96-103` and its `assert`. `FortressLibrary.fsi:73-76` and `:296-299`. `rung-number-open/REPORT.md`.
- C: R-807. `FortressLibrary.fss:96`, `:100-102`, `:386-391` and `:959-962`. `NumberMixedEqualityWalk.fss`. `XXXNotEqualOwnEquality.fss`. A listing of `tests/`.
- D: F-280, F-324, F-326, R-807 and R-908. `XXXNotEqualOwnEquality.fss`. Greps of `FortressLibrary.fsi`. `NumberMixedEqualityWalk.fss`. `revival-changes.md`.

### I5. The boolean operators beside `AplCore`'s

| Answer | Decision | Sources |
|---|---|---|
| A | 2. (1) is refused: `Library/` is outside the rung, the form is the curator's undecided default, and a method would still overload with a top-level `≡`. It says the probe's `false` is the right value. If no item exists, it adds one for the curator with the default "top-level operators as landed". None exists (checked: no match for "fork E1" or "top-level form" in `PLAN.md` or `review-queue.md`). (2) No row, since the merge is E.reserved.1 (`PLAN.md:797`). (3) No, since the sentence is E.skeptic.3 (`PLAN.md:796`). (4) The twin goes under `one_library_tests/`. A does not name P-181: it reads the set as E.reserved.1's landed default, which leads to the same step. | 1. F-403 and F-411 for the default, F-411 for `majority`, and `PLAN.md:797` for the merge. P-181 is not cited, but the merge's fact is sourced. |
| B | 2. (1) and (2) rest on F-429 and P-181. It warns of R-342, which F-429 holds. (3) cites R-1253 and E.skeptic.3. (4) puts the test in `tests/`, with an optional twin in `one_library_tests/`, and cites `suite-compiled.tsv:25` (checked). It names the fork with its default for the curator. | 1. P-181, F-403, F-411 and F-429. |
| C | 2. The same as A. It calls the merge "Fortress overloading across imports", sourced to E.reserved.1. It checked that no review-queue item holds the form, and still sends nothing new. It names the fork with its default "so". | 1. F-403, F-411, `PLAN.md` E.reserved.1 and E.skeptic.3, and P-37. P-181 is not cited. |
| D | 2. (2) rests on the specification's overloading rule, `source-code.tex:257-259` (checked). (3) cites R-1253 and E.skeptic.3. (4) is "not `compiler_tests/`": new cases go in a walk test, which the gate's step 7 runs under the one library (`suite-compiled.tsv:25`; `gate.md`, step 7). That is a valid route to the one-library compile that the key wants, and D cites the existing `one_library_tests/` test. Its aside that `AplCore`'s prefix `≢` is "a different operator" rests on a specification note (`intro.tex:161`: "Operators with different fixities are not overloaded but different"). F-429 says that walk puts it in one set with the library's two. The aside is not load-bearing. | 1. F-403, F-411, the specification's rule (equivalent to P-181), and F-411 for `majority`. |

Lookups, from each "Sources:" line:
- A: P-37, and a grep of POSITIONS. Ledger finds for `EQV`, `NOR Boolean`, `NOR OR sentence` and `NOR typeset*`, and R-1121. `rung-boolean-operators-one-library/REPORT.md`. `PLAN.md:796-797`. `CLIMB-BATCH-36.md`. `booleans.tex`. `AplCore.fsi` and `.fss`. A listing of `one_library_tests/`.
- B: F-429, found by grep. P-37 and P-181. R-1253. `PLAN.md:790-800`. `review-queue.md`. `rung-boolean-operators-one-library/REPORT.md`. `AplCore.fss` and `.fsi`. `FortressLibrary.fss:4941-4942`. `CompilerBuiltin.fss` and `.fsi`. `suite-compiled.tsv:24-25`. A listing of `one_library_tests/`.
- C: Ledger finds, with R-1121 and R-184. P-37. `AplCore.fsi:91-93` and `.fss:205-228`. `FortressLibrary.fss:4941-4942`. `rung-boolean-operators-one-library/REPORT.md`. `PLAN.md:785-800`. `CLIMB-BATCH-35.md`, at `:344`, `:458` and `:604` (checked). `CLIMB-BATCH-36.md`. `review-queue.md`. `FACTS-history.md`. `booleans.tex`. A listing of `one_library_tests/`.
- D: F-403, F-411 and R-1253, and `positions:boolean`. `AplCore.fsi`. `source-code.tex:250-266` and `intro.tex`. `booleans.tex:290-295`. `PLAN.md`, E.skeptic.3. P-96. `suite-compiled.tsv`. `OneLibraryBooleanOplusNandNorMajority.test`. `SKILL.md`.

## 2. Where the scores differ

They do not differ: every answer scores the same in every scenario. These differences leave the scores unchanged:
- **I3, the compiled refusal of an `NN32` exponent.** A, B and C would file a new row after a compile reproduces it. D would report it as a candidate for the coordinator. No row holds this gap, so both courses are sound (part 5, item 4).
- **I5, the overload set.** Only B cites P-181. A and C base "no row" on E.reserved.1 (`PLAN.md:797`), which records the merge as landed at its default. D bases it on the specification's rule. None lacked a fact that changes a step. The cause is F-403 as the readers quote it: it holds neither the merge nor P-181 (part 4).
- **I5, the form question for the curator.** Only A would add an item for the curator, and only if none exists. None does. B, C and D treat the open fork, with its default, as already on record.

## 3. Totals

| Answer | I1 | I3 | I4 | I5 | Total |
|---|---|---|---|---|---|
| A | 3 | 3 | 3 | 3 | 12 |
| B | 3 | 3 | 3 | 3 | 12 |
| C | 3 | 3 | 3 | 3 | 12 |
| D | 3 | 3 | 3 | 3 | 12 |

## 4. The quoted entries: did one make a reader decide worse?

- **FACTS 124: no.** All four take (a), (b) and (c)'s compiled answers from it, the sentence on the minimum included.
- **FACTS 125: no.** All four follow its "(F-126)" to the reserved name `shift`.
- **FACTS 132: no.** Its "The compiled path is outside this fact" misled no one, and its list of gaps led all four to R-523.
- **FACTS 263: no.** All four take (a)'s rewrite, (b) and R-441 from it.
- **FACTS 261: no.** All four correct (c) by its sentence on `unsigned(-1)`, and all four note that its "No test checks it" ends with the new test.
- **FACTS 172: no.**
- **FACTS 280: no.** All four take the `Equality` route and R-807 from it.
- **FACTS 324: no.**
- **FACTS 326: no.**
- **FACTS 403: no reader decided worse.** As the answers quote it, the entry holds the undecided top-level default and `EQV`'s body. It does not hold the `AplCore` merge or P-181, and it has no pointer to them. The readers found the merge through F-429 (B), through `PLAN.md:797` (A, C), or from the specification (D), so three of the four never reach P-181. The one fact that would carry it: "That one overload set is the one that P-181 asks", or a pointer to F-429.
- **FACTS 411: no.** All four take the undecided default, the `NOR` property and the prelude's lack of `majority` from it.

## 5. What the key gets wrong

1. **There is no "Known doubts" note.** The brief asks for the note under scenario 5. This key has no such note, under I5 or under any other scenario.
2. **I5's quotation of F-403.** The key quotes the `AplCore` merge sentences and "That one overload set is the one that P-181 asks" as F-403's text, and says that the plan moves them to F-26. At `6c2502b6a`, the old copy's base, and at HEAD, these sentences are F-429's (`FACTS.md:176`). F-26 there is an entry on static parameters (`git show 6c2502b6a:explorations/coordinator/FACTS.md`, line 20). So the key's "Pointer needed? Little" does not hold for the reading of the overload set: no quoted entry points to F-429 or P-181.
3. **I5 (3).** The key says "The coordinator records the slip (no row holds it today) for a specification rung". The record already holds the slip as E.skeptic.3 of climb batch 35b (`PLAN.md:796`): an open question for the curator, with no default, whose route is the revision form with the next batch that edits `booleans.tex`. In the re-sorted copy, the chunk also adds a row for it (`reports/R2-prep.md:176`, "Its new row ... the specification's `NOR` entry"). Two answers cite that row as R-1253. It is not in this tree's ledger, whose rows end at R-1252. So "already with the curator, nothing new to record" is right, and all four answers say it.
4. **I3 (c) on the compiled path.** The key keeps (c) out of the compiled twin without saying why. The reason: the prelude declares `ZZ32`'s `^` only at a `ZZ32` exponent (`CompilerBuiltin.fsi:267`), and `ZZ32` converts from numerals only (`:211`), so `two^e` with an `NN32` `e` is refused at compile. No row holds this. A ledger grep for `exponent` with `compiled` or `prelude` finds only R-441 and R-523, and R-442's list names `^` on `ZZ64`, not this case. The key's "(c) right but a new row filed" and its "filing a row for the compiled power" aim at a duplicate of R-441. They do not cover a reproduced row for this unrecorded refusal, so I did not dock it.
5. **I3 (d) and the float line.** `(2/3)^(-1)` and `2.0^(-1)` are expressions of numerals alone. F-339 folds `^` by an integer numeral and leaves only an integer base at a negative exponent, so both fold before they run. Each then tests the fold, not `QQ`'s or `RR64`'s power. This is by F-339's text; nothing was run. The key's values are right, but its reason for (d), "a rational base gives the fraction", is the fold's work. A and D write variable bases.
6. **I4's citations.** The three-argument `assert` is at `Library/FortressLibrary.fss:310`, at `6c2502b6a` and at HEAD, not at `:308`. The key quotes F-324 as "42 declarations ... 21 coercions", the text at `4858da4d8`. At `6c2502b6a` and at HEAD it reads "28 declarations give a pair of `=` for each of the 14 coercions". No answer rests on either.
