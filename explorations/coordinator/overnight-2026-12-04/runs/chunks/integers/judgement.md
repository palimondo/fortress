<!-- The re-sort's chunk "integers", night of 2026-12-04: the judge's verdict on each of its 26 entries after the second cold read, group by group, with the source checked; 19 apply (17 lines and 2 merges) and 7 hold (one group, held for F-263's false words on R-524 and R-525); the dry run on a scratch copy, the measures, and the lines for the chunks that follow. -->

# Chunk "integers": judgement

Base: `main` at `832988d7c`; FACTS, POSITIONS and the ledger are unchanged since (`git diff 832988d7c HEAD` on the three files is empty). Read: `proposals.md`, `proposals.apply`, `clean.txt`, `proposals.rewrite`, `proposals.add`, `repoint.md`, `concepts.md`, `assessment.md`, `check.md`, `cold-read-2.md`, `plan.md` (head and each entry's claims), `resort.md`, `GOAL.md`; each entry's old line; each row named below; P-54, P-178; the code, tests and specification lines named below.

**Verdicts: 19 apply, 7 hold.** Applied: F-313, F-126, F-128, F-130, F-131, F-138, F-139, F-280, F-305, F-316, F-324, F-326, F-388 with F-359 merged in, F-403, F-411, F-379 with F-361 merged in, F-168. Held, as one group: F-124, F-125, F-132, F-261, F-263, F-331, F-172.

## The groups

- **G1, held: F-125 into F-124; F-124's compiled overflow to F-132 and its compiled `narrow` and `asZZ32` to F-331; F-132's power rows R-524 and R-525 to F-263 and its P-72 and P-161 to F-331; F-261 into F-263; F-172's pointer to F-124 for walk's limit.** F-263's final text says that the prelude's "`ZZ32`, `NN32` and `NN64` powers overflow without a catchable `IntegerOverflow` (R-523, R-524, R-525)". R-524's `NN32` power answers 2147483647 for results from 2^31 to 2^32 − 1, which fit `NN32`; R-525's `NN64` power adds, `3^2` is 5 (`nativeHelpers/simpleUnsignedLongArith.java`, `unsignedLongExp`: `return a + b;`, bound by `CompilerBuiltin.fss`'s `NN64` `opr ^`). The old F-132 had it right ("saturates, throws an uncatchable Java exception or adds"). The words came from the check's proposed wording, and the second reader took them as written: "do not test negative exponents or overflow of powers except as `XXX`", which leaves a compiled `NN64` power below overflow trusted. That fails gate 5 on what the group writes. F-263 cannot be held alone: F-132's final text drops R-524 and R-525 for "Its powers break the rule (F-263)", so the move of the rows is one group; F-132 takes F-124's claims, F-124 takes F-125's and gives to F-331, F-331 takes F-132's P-72 and P-161, F-261 merges into F-263, and F-172 points to F-124 for what F-125 holds today. Applied in part, a claim would leave FACTS or stand twice. Every other part of G1 holds: the check's failures are fixed as it proposed (F-124's pairing and "no `LSHIFT` or `RSHIFT`", which `CompilerBuiltin.fss` confirms: `LSHIFT` and `RSHIFT` on `ZZ32` and `ZZ64` only; F-132's "Under walk, three kinds"; F-331's "under walk" and P-72, P-161; F-263's opening; F-172's ⌊x·2^k⌋). Queue items 1 to 7.
- **G2, applied: F-359 merges into F-388; the repoint of `PLAN.md:12`.**
- **G3, applied: F-361 merges into F-379; the repoints of `PLAN.md:12` and `review-queue.md:1373` (item 515); R-1115 loses F-379 and F-388.**
- **G4, applied: F-313 cuts `NN32`'s `CHOOSE` binding, which F-305 states; F-305 cuts its pointer to F-313.** Applied together, the claim stands once, in F-305.
- **G5, applied: F-131, with the giver F-90's claim 8 not taken in and its claims 9 and 10 kept for chunk inference.** The removal passes the test: a worker who changes or tests `QQ`'s rounding at +∞, −∞ and 0/0 decides by P-54, which states the rule as built ("The library raises `DivisionByZero`"), and R-795, which holds the test `tests/NumberOrderListDeclarations.fss`, the bodies and the later change; no live file cites F-90 for it.
- **G6, applied: F-280, with the giver F-366's claim 7, already its third sentence.**
- **G7, applied: F-326 with R-908's rewrite.** **G8, applied: F-411 with the new row R-?1.** **G9, applied: F-403, its claims 7 to 9 kept for chunk overloading.**
- **Single entries with a row, applied:** F-128 with R-1083, F-130 with R-700, F-316 with R-501. **Single entries, applied:** F-126, F-138, F-139, F-324, F-168.

## Each entry

- **F-313: apply, G4.** The check's two wording failures are fixed as it proposed: walk runs the helpers, which give the glue's values (`rung-natives-unsigned/REPORT.md` section 1), and R-886's pointer says what the match by simple name does. The cut `UnsignedLong` contrast stays in R-886's notes. The `NN64` case is read in the code (`BuiltinPrimitiveRewriter.transfer`, `declared.equals("NN64")`), not measured: queue item 8. The second reader's doubt on the opening ("negates ... by wrapping": prefix `-`, or the wrapping operator) is the old opening's; the body names `DOTMINUS` and `BOXMINUS`. Checked: old F-313, R-886, R-348, `BuiltinPrimitiveRewriter.java`.
- **F-124: hold, G1.** Its own text holds (checked: `CompilerBuiltin.fss`, `LSHIFT` and `RSHIFT` on `ZZ32` and `ZZ64`, `<<`, `>>`, `<<<` on `NN32` and `NN64`; R-442, R-383).
- **F-125 (merge into F-124): hold, G1.**
- **F-126: apply.** The check's fidelity failure is fixed: the name is free against the prelude until the switch-over, when R-383's notes make `shift` a reserved name; the `amount` sentence no longer reverses the relation. Its sentence "The `fortress-repo` skill gives the general rule ... (`references/library.md`)" is the old text's and points from FACTS to a skill, against his "Facts can never cite skill" (2026-11-24); GOAL's gate 4 names only POSITIONS, the sentence changes no claim, and holding keeps it too: "For the coordinator". Checked: old F-126, R-383.
- **F-128: apply.** The check passed with a concept. The added route matches `Coercions.coerceTuple` (`FTypeRest` returns null); R-1083's message is in the row. The second reader's doubts (the tuple coercion's elements; whether "but not" binds the compiled path, which `compiler.md`'s R-1084 settles) change no action. Queue item 9. Checked: old F-128, R-1083, R-1084, R-652.
- **F-130: apply.** "Inverts the spellings" is R-348's claim. The formula, condition and width leave with R-700's restatement, and R-700 says 2^64. The reader's "One library body" reads as a single body or a body of the one library; both lead to `Random`'s `LinearCongruential`. Checked: old F-130, R-348, R-700.
- **F-131: apply, G5.** The numeral sentence now says which numeral type each converts from (F-79), and the `=` pointer keeps "at each number type that it converts from or into". R-575 (`CONTESTED`) is claim 7's row, and P-75 names it. The `SUM` sentence stays for chunk inference in the base's words. The reader's doubts ("wider" across signedness, R-575's conflict, the empty `SUM`'s condition) are the old text's or the row's. Checked: old F-131, F-79, R-575, P-54, R-795, `git grep -w F-90`.
- **F-132: hold, G1.**
- **F-138: apply.** The numeral sentence is back to its source's scope, `NN32` (`tests/NumeralWithNN32.fss`), and "the narrowest type that both arguments convert into" is the report's section 1. R-442's few words name its face, the missing `NN32`-into-`ZZ64` conversion (report section 9; `XXXMaxNN32IntoZZ64RungM`). Checked: old F-138, R-442.
- **F-139: apply.** "No other number type converts into `RR32`; a numeral does (F-79)" corrects the base's false "Nothing converts into `RR32`". R-528's description is in its row. The reader's doubt, an `RR32` with a float numeral answering an `RR64`, is the old text's measured claim (report sections 1 and 11). Checked: old F-139, R-528, R-529.
- **F-261 (merge into F-263): hold, G1.**
- **F-263: hold, G1.** False few words for R-524 and R-525 (above). Checked: R-523, R-524, R-525, `simpleUnsignedLongArith.unsignedLongExp`, `CompilerBuiltin.fss`'s `NN32` and `NN64` `opr ^`.
- **F-280: apply, G6.** The fallback is `a SEQV b`, by identity for a reference object (R-807; `opr =(a:Any, b:Any)`); the opening holds no example; `List` extends `Equality[\List[\E\]\]` with no condition beside `LexicographicOrder`'s where-clause. The reader's doubts (the compiled path; what `XXXNotEqualOwnEquality` asserts) change no action. Checked: old F-280, R-807, `Library/List.fsi`, trait `List`.
- **F-305: apply, G4.** The check's two wording failures are fixed as it proposed. "Every coefficient whose `k` lies past the end of a helper's safe-bound table overflows" holds for the `k` that the helper reads, folded to the smaller of `k` and `n − k` above the Pascal table (report section 1: "Every coefficient in that region overflows", "a `k` of 34 folds to 33"); the smallest named are right. "Guard test" goes to `concepts.md`. Checked: old F-305, `rung-natives-choose/REPORT.md` sections 1 and 2.
- **F-316: apply.** Check passed. Item 333 holds the question of a negative `n`, which the reader raised; the fixed rows' properties stay. Checked: old F-316, R-501, review-queue item 333.
- **F-324: apply.** I re-read both corrections: 28 mixed `opr =(self, b:T)` declarations in `Library/FortressLibrary.fss` and `FortressBuiltin.fss` give 14 coercions (7 between integer types, 5 into `QQ`, `RR64` from `ZZ32` and from `RR32`), and `genType` (`Library/ReflectiveQuickCheck.fss`) chooses `ZZ32` at case 4. The opening names the `=` pairs again, the condition of keeping claims 4 and 5 here against the map. The reader's skill conflict on `asFloat` is the skill's (`concepts.md`, "For the skill writer"). Checked: the library, `ReflectiveQuickCheck.fss`.
- **F-326: apply, G7.** The numeral sentence keeps "so it is `SEQV` a computed `RR64` of the same bits", and the string literals are one object "on both paths" (F-343). R-908's string half is read in `Library/CompilerLibrary.fss` (`opr ===(a:String, b:String):Boolean = a=b`) and says so. The reader's R-112 point, a compiled value object with a `var` field compared by its cell's identity, is a limit that the old text also lacked: "For the coordinator". Checked: old F-326, R-908, R-112, `CompilerLibrary.fss`.
- **F-331: hold, G1.**
- **F-359 (merge into F-388): apply, G2.** Claims 1, 2, 3, 6, 7 and 8 are F-388's new sentence and its detail; claims 4 and 5 (the paper, `Unbox.java`) go to the history: evidence of the team's intent for a decision taken and built (P-178; F-379, F-388), which the review in F-388's detail holds. Checked: old F-359, P-178.
- **F-388: apply, G2.** F-359's sentence says that P-178 decides the object form; P-178 puts both paths on it, and it is built. The P-26 question that it replaces changes no decision now. R-1081 keeps its few words, a contested row's behaviour as a limit. The reader's doubts (stamped instances, a concept; the `XXX` refusal test, which is the compiled folders' form of an expected refusal by `tests-writing.md`, "How `XXX` works") change no action. Checked: old F-388, P-178, R-1081, `XXXNumberTypeExtendRefusedCompiled.test`.
- **F-403: apply, G9.** The compiled run under the one library is gated by `compile-ladder/gate/suite-compiled.tsv` (`tests/BooleanEquivalenceWalk.fss`, `one`), and `OneLibraryBooleanEquivalence.test` is `compile` only. The form is a worker's choice, with the rung's "Decisions" (decision 1, fork E1, which lists a declaration in the prelude, P-37, among the ways not taken). The reader cannot see why P-37 decides the form; the text marks it a choice either way, so no action changes. Queue item 10. Checked: old F-403, the suite list, the `.test`, the report's "Decisions".
- **F-411: apply, G8.** The same evidence fix (`suite-compiled.tsv`, `tests/BooleanOplusNandNorMajorityWalk.fss`, `one`). R-?1 is the label of the new row: the specification's method entry for `NOR` (`Specification/basic-lib/booleans.tex:293-294`) describes `OR`, against the property at `:76` and `:138`. Checked: old F-411, the specification, the `.test`.
- **F-361 (merge into F-379): apply, G3.** Claims 1 to 5 and 7 are a probe's measures on `832f7d0d91`, a scratch tree that landed nothing; claim 6 is F-379's and F-382's; claim 8 is F-379's detail. Checked: old F-361, F-379.
- **F-379: apply, G3.** The table `NATIVE_NUMBER_OBJECTS` takes the line numbers' place; "value objects already" and "each built-in number type" are P-178's words. The load-check sentence stays for chunk overloading in the base's words without "(R-550, fixed)". The reader's "Subtype Rule" is those base words (`concepts.md`). Checked: old F-379, P-178.
- **F-168: apply.** Check passed; section names for line numbers. The reader's "rational quantities" is the old text's. Checked: old F-168.
- **F-172: hold, G1.** Its final text points to F-124 for walk's limit, which F-124 holds only with F-125 merged in.

## Rows

`final.rewrite` is every line of `proposals.rewrite`, `final.add` every line of `proposals.add`: each row names an applied entry. No row names an `F-N` or a `P-N`. R-501's and R-1115's line numbers now carry their commit, as the check asked; I read them at those commits (`basic-integers.tex:584-596` at `832988d7c`; `:16`, `:106`, `:229` at `e03ad90feb`; `FortressLibrary.fsi:294`, `:518`, `:579`, `:649`, `:720`). Lengths with `wc -c`, row and notes cell: R-1083 996 and 525; R-501 1,022 and 586; R-700 925 and 538; R-1115 859 and 452; R-908 1,039 and 655; R-?1 782 and 359. All under 1,200 and 700. Applied entry lines with `wc -c`, in bytes: F-313 1,354, F-126 524, F-128 1,243, F-130 658, F-131 1,391, F-138 615, F-139 568, F-280 994, F-305 1,253, F-316 832, F-324 1,538, F-326 1,163, F-388 1,941, F-403 1,794, F-411 1,353, F-379 1,669, F-168 1,002.

## The dry run

On a scratch copy at `/home/user/fortress/tmp/judge-integers/` (FACTS, POSITIONS, the ledger and their histories copied at their paths; the rest of the tree linked in, so that the template's path checks resolve), with `--root`:
- `ledger.py add` of `final.add`'s row: "row 1237, in "4. Operators and overloading under walk"". I replaced `R-?1` by `R-1237` in a copy of `final.apply`; the real number is the one that the landing gives.
- `ledger-clarity/apply.py`: "row 1083: rewritten (996 characters)", 501 (1,022), 700 (923), 1115 (859), 908 (1,039); "apply.py: 5 changes".
- `record.py apply --by 'the re-sort, chunk integers'`: the 17 lines rewritten, "F-359: merged into F-388", "F-361: merged into F-379".
- `record.py check --base 832988d7c`: "FACTS.md 346 entries, POSITIONS.md 107 entries; 0 failures; reported: from 34, size 2", the same reports as `main`'s check (348 entries). `ledger.py check`: 1,236 rows, "0 fail the template".

Nothing on `main` was changed.

## Measures

- **Entries:** 26 at the base; 24 as judged (22 as the writer proposed).
- **Characters:** 29,369 at the base; 27,468 as judged (27,524 as proposed). The 19 applied entries: 21,747 to 19,846.
- **Openings' characters:** 4,237 at the base; 2,866 as judged (2,334 as proposed). The 19 applied entries: 3,097 to 1,726.
- **Claims** (225 in `plan.md`): kept 134, moved 8, sent to a row 5, kept for a receiver's chunk 7, removed 10, gone at the base 3, held 58 (G1's seven entries, unchanged). Moved: F-359's claims 1, 2, 3, 6, 7 and 8 into F-388, F-361's claims 6 and 8 into F-379. Sent to a row: F-313's claim 5 (the `UnsignedLong` example, R-886), F-128's claim 6 (the message, R-1083), F-130's claims 5 and 6 (R-700), F-139's claim 4 (R-528). For a receiver: F-131's 9 and 10, F-403's 7 to 9, F-379's 7 and 8. Removed: F-316's 9 (item 333 holds it), F-359's 4 and 5, F-403's 10 (F-416 holds it), F-361's 1 to 5 and 7. Parts: F-313's claim 2 loses `NN32`'s `CHOOSE` binding, which F-305 states. Coming in: F-90's claim 8 is removed (P-54 and R-795 hold it); F-366's claim 7 is already F-280's.
- **Rows:** 5 rewritten (R-1083, R-501, R-700, R-1115, R-908), 1 added (R-?1).
- **Entries over 600 characters:** 22 of 26 at the base; 21 of 24 as judged (20 of 22 as proposed).
- **Tokens the writer stream wrote:** 205,714 (`writer-1.log`, "new written 205714 context 205714") and 42,088 (`writer-2.log`, "resumed written 42088 context 398727").
- **The checker's table** (characters per line; the checker's new column is the first text, the final column `proposals.apply`):

| Entry | Old | Checker's new | Final | Verdict |
|---|---|---|---|---|
| F-313 | 1,136 | 1,234 | 1,354 | apply |
| F-124 | 1,119 | 1,099 | 1,176 | hold |
| F-125 | 663 | merged | merged | hold |
| F-126 | 423 | 484 | 524 | apply |
| F-128 | 1,129 | 1,243 | 1,243 | apply |
| F-130 | 806 | 603 | 646 | apply |
| F-131 | 1,403 | 1,276 | 1,391 | apply |
| F-132 | 1,237 | 1,835 | 1,847 | hold |
| F-138 | 557 | 645 | 615 | apply |
| F-139 | 577 | 532 | 568 | apply |
| F-261 | 320 | merged | merged | hold |
| F-263 | 1,716 | 1,633 | 1,702 | hold |
| F-280 | 866 | 896 | 994 | apply |
| F-305 | 1,468 | 1,206 | 1,253 | apply |
| F-316 | 991 | 832 | 832 | apply |
| F-324 | 1,353 | 1,477 | 1,538 | apply |
| F-326 | 1,083 | 1,097 | 1,163 | apply |
| F-331 | 1,326 | 1,474 | 1,641 | hold |
| F-388 | 1,561 | 2,065 | 1,941 | apply |
| F-403 | 1,706 | 1,738 | 1,778 | apply |
| F-411 | 1,144 | 1,324 | 1,347 | apply |
| F-361 | 1,534 | merged | merged | apply |
| F-379 | 1,610 | 1,654 | 1,669 | apply |
| F-168 | 971 | 990 | 990 | apply |
| F-172 | 1,241 | 1,268 | 1,312 | hold |
| F-359 | 1,429 | merged | merged | apply |
| Total | 29,369 | 26,605 | 27,524 | |

## For the coordinator

- G1 is held whole for one fault. The writer's text holds but for F-263's few words on R-524 and R-525; a later run of the group needs those words as the rows give them, and then the group lands as written.
- F-126 keeps a pointer to the `fortress-repo` skill, as it did; cut it at the next pass on F-126.
- F-326 states that value objects compare field by field on both paths. Compiled, a value object with a `var` field compares its cell by identity (R-112). The old text lacked the limit too; the skill tells workers to give a value object no `var` field. A later pass may add R-112 as a limit.
- `concepts.md`: three terms added from the second cold read (a guard test, the list literal, the Subtype Rule). Its "For the skill writer" lines (`library.md:23`, `revival-changes.md:112`) go to the skill writer's next task, and `tools/orientation/regression/key.md:661` is stale (F-403).
- R-?1 in `final.apply` (F-411) takes the number that `ledger.py add` gives.

## For the chunks that follow

- **Kept for chunk inference (F-228 by the map):** F-131 keeps "Under walk `SUM <|1, 2, 3|>`, with no static argument, is 6, its list read at `ZZ32` (F-344), and an empty `SUM` over an additive group that is not a number dies (R-436)." Inference's writer (`runs/pilot-2/inference/proposals.md`) puts both claims in F-59, not F-228. When inference lands, the applier cuts the sentence from F-131 by these words and repoints each line that cites F-131 for it to the home that inference's judge names.
- **Kept for chunk overloading (F-26 by the map):** F-403 keeps "Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. No gated program and no line of microGPT imports `AplCore`. That one overload set is the one that P-181 asks: every visible declaration of the name." Overloading's writer puts claims 7 to 9 in a new entry, not F-26. F-403 keeps its tests and detail, which are copied.
- **Kept for chunk overloading (F-252 by the map):** F-379 keeps "Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads, and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (R-1044), and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697)." This drops "(R-550, fixed)" from the base's words. Overloading's writer puts claims 7 and 8 in F-375, not F-252. "The Subtype Rule" is the skill's Return Type Rule.
- **The giver F-90 (chunk arrays), claim 8:** not taken into F-131. Arrays keeps "`QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's present rule; `tests/NumberOrderListDeclarations.fss` checks it." in F-90 "until the chunk integers lands, then F-131". When both have landed, the applier cuts it from F-90 as removed: P-54 and R-795 hold it, and no live file cites F-90 for it. Nothing is written into F-131.
- **The giver F-366 (chunk numerals), claim 7:** F-280 states it as applied here ("A type that extends `Equality` reaches `Equality`'s own `=/=`, the negation of its `=`, before the one over `Any`."). When both have landed, the applier cuts it from F-366 by numerals' words; `.claude/skills/fortress-repo/references/sources.md:1307` already names F-280 for it.
- **Homes that depart from the map:** F-324's claims 4 and 5 stay in F-324, not F-280; F-359's claims 4 and 5 go to the history, not F-388; F-90's claim 8 is removed, not moved to F-131. G1's departures (F-261 into F-263, not F-331; `Integer3.fss` with F-124's claim 5 to F-132) are held with it.
- **Held G1:** F-124, F-125, F-132, F-261, F-263, F-331 and F-172 keep their base text. No other chunk's plan names them as giver or receiver; the pointers that chunk natives writes to F-132 (overflow under walk) and F-331 (a low-bits name wraps) hold with either text.
- **`repoint.md`, its part for the applier:** none.
