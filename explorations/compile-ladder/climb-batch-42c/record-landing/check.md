<!-- The record-landing workflow's check of climb batch 42c's first round (worktree at 369be63bc, landing 8d7128af67): each change of owed.md and each line of the writers' "Not in owed.md" judged for coverage, fidelity, form, subject, direction and routing, each failure with its passage, its source and its correction. -->

# The check of climb batch 42c's record-landing, round 1

Read: `owed.md`, `record.apply`, `rows.rewrite`, `cut-only.txt`, both reports, `mech-1.md`; the worktree's diff against `369be63bc` (PLAN-history's lines left out); the entries through `facts-extract.sh`; the grounds named below. "Q1" to "Q6" are the questions of "What an entry is"; "Added" names each sentence that the round added to an entry with the question that keeps it.

## The pass on each entry

- C1 (F-24) | pass. Added: the clause "observed in the tests below, and on `ZZ8` ... read in the code only (F-312)", Q4 (the kind of evidence); "for each of `ZZ32`, ... `NN64`" names the five, Q3. Agrees with F-312's body.
- C2 (F-53) | pass: one subject, figures unchanged, no skill, no status.
- C3 (F-79) | pass.
- C4 (F-119) | pass.
- C5 (F-131) | pass. Added: "the repair of each is the curator's to decide", the words of whose decision it is (R-575 and R-1565 both wait on items 21 and 281, his). "new" cut.
- C6 (F-140) | pass.
- C7 (F-240) | pass: figures unchanged.
- C8 (F-264) | pass. Added: "at which `array1` and `array2` build a vector (F-229), observed in", Q3 and Q4.
- C9 (F-308) | pass.
- C10 (F-312) | pass. The opening names each kind of evidence (Q4), and the body's "read in the code, which no run shows" goes, since the opening holds it. Base said "five", so "observed on the 32-bit, 64-bit and unbounded types" keeps the base's scope.
- C11 (F-314) | pass. Opening: "the 32-bit, 64-bit and unbounded integer types", "the four 32- and 64-bit types" (the base's "five" and "four fixed widths"); "new" cut.
- C12 (F-316) | pass. As C10; the base's opening said "the five integer types".
- C13 (F-326) | fail, form (a plan). Passage: "The representation design names its test, a JUnit test of `equalityRule` with two NaNs of different bits (`representation-design/01-table-and-codegen.md`, section 4.6)." It names a test that a later rung writes, a plan; Q1 gives it to the design that holds it. Correction (entries writer): cut the sentence; the history keeps it.
- C14 (F-327) | pass.
- C15 (F-331) | pass.
- C16 (F-333) | pass.
- C17 (F-340) | pass.
- C18 (F-354) | pass. Added: "and R-1540 for the one library's `FortressBuiltin` compiled beside the other components' jars", Q1 (the row holds it). Row 1576 names 1540 as its sibling (C104), so the pointer and the row agree.
- C19 (F-356) | pass.
- C20 (F-373) | pass.
- C21 (F-396) | pass.
- C22 (F-435) | pass; the round's claims in it are C56's and C83's.
- C23 (F-451) | pass.
- C24 (F-456) | pass.
- C25 (F-472) | fail, form (a state word). Passage: "Under walk the names `Boolean` and `Char` still answer their objects, `true` and the character 0 (R-1409)." "still" waits on R-1409's repair. Correction: "... answer their objects ... (R-1409)", without "still".
- C26 (F-479) | pass.
- C27 (F-482) | fail, form (a state word). Passage: "`AnyList`'s `||` of two lists of different element types still dies (R-1430)." Correction: "... dies (R-1430)".
- C28 (F-483) | pass. "not yet" cut; added "or at the instance `()`", Q1 (moved from F-572, C52).
- C29 (F-484) | pass.
- C30 (F-492) | fail, form (a state word). Passage: "the generated Scala `Walker` still rebuilds a template gap of a concrete class from its null fields". Correction: "the generated Scala `Walker` rebuilds ...".
- C31 (F-502) | pass.
- C32 (F-503) | pass.
- C33 (F-510) | pass. The pointer's words "at eight of the number types" follow F-229 (C78), Q1.
- C34 (F-512) | pass.
- C35 (F-513) | pass.
- C36 (F-523) | pass.
- C37 (F-525) | pass.
- C38 (F-547) | pass; it takes F-579 (C59).
- C39 (F-549 split into F-582) | pass. `record.apply` holds F-549's new line and F-582's (`F-?1`); `facts-extract.sh 'F-549+'` lists no entry that points to F-549 for the moved claim. F-582's opening covers the scope of a `where` alias; its test is grounded: `tests/TypeAliasExpansion.fss:1`, `:46-50`, `:76` declares the `where` aliases, and rung A2's report runs it on both paths. Added: F-549's pointer "(F-582, a `where` clause's alias)", Q3; F-582's "A top-level alias's expansion: F-549.", Q3; F-582's "Test: `tests/TypeAliasExpansion`, on both paths.", Q4.
- C40 (F-550) | pass.
- C41 (F-556) | fail, form (state words). Passage: "walk still spells a lifted coercion's name as the prefix and the type's name in three members of `Coercions.java` outside the predicate, so a type's coercions are still checked as an overloading on both paths". The first "still" waits on the consolidation on walk's line (PLAN.md:86, K2.worker.2). Correction: "walk spells ... outside the predicate, and a type's coercions are checked as an overloading on both paths".
- C42 (F-557) | pass.
- C43 (F-558) | pass.
- C44 (F-561) | fail, form (history). Passage: "and the loader's flag for flattening inside arrows and the closure field's second form are gone", and "(its answers at a non-arrow, which no caller passes, now throw)". Deleted code is history, as C54 judges F-574's "are gone". Correction: cut the first clause; "now throw" becomes "throw".
- C45 (F-562) | pass.
- C46 (F-563) | pass.
- C47 (F-564) | fail, form (a state word). Passage: "a generic declaration of one parameter beside a varargs one still runs at the varargs' calls (R-1505)". Correction: "... runs at the varargs' calls (R-1505)". The claims that F-564 takes from F-576 pass (C56).
- C48 (F-567) | fail, form (a plan). Passage: "So `run` is added to `one_library_tests/ComparisonTest1OneLibrary.test` only once R-1559 and R-363 are settled." Correction: cut it; the limits before it hold the two open causes with their rows.
- C49 (F-569) | pass. Added: "on `ZZ8`, `ZZ16`, `NN8` and `NN16` they saturate too, each bound to a helper of its own type's class (F-571)", Q2; `FortressBuiltin.fsi` declares the four's `BOX…` forms (ZZ8's at its lines 33-45) and `tests/SaturatingOperatorsWalk.fss:4` names the four.
- C50 (F-570) | pass.
- C51 (F-571 split into F-366) | fail, form (a state word). The split is done: F-366 holds R-1566 and `smallRangeKey`, and no entry points to F-571 for them. Added: "A numeral left of an integer operator on them, compiled: F-366.", Q3; "(R-1565, its repair the curator's to decide)" and "their addition the curator's to decide (P-202, ...)", whose decision each is. Passage: "Each wider integer type, `ZZ` and `QQ` coerces from each narrower new type, 23 coercions". "new" is the state word that this round cut from F-131 and F-314. Correction: "coerces from each narrower one of the four, 23 coercions".
- C52 (F-572 split into F-483) | pass. F-483 holds each moved claim: `tupleParamSpread`, `atOneParameter`'s grouping of `m()`, `withDeclaredReceiver`, R-1544 at `()`, R-1567 and the two Nullary tests. Added: F-572's "A dotted method's parameter of type `()` is read as no parameter, and a method of no parameters is grouped beside a lone type-parameter method (F-483, a dotted method's signature).", Q1. The stages' sentence cut, history.
- C53 (F-573 split into F-376 and F-27) | pass. R-1568 is in F-376, R-1573 in F-27, and R-1572 in PLAN.md:87, the code generator's line. "by fork X29's default" cut. Added: "Past the checker, the compiled dispatch over an `opr`-generic arm is F-376's (...), and walk's load check of such an arm F-27's (...)", Q3; "A method's own `opr` parameter named as its type's crashes the checker (R-1570).", kept from the old sentence, Q2. The `boundsSubstitution` sentence still keeps D3.reserved.1 (C100).
- C54 (F-574) | pass. Both cuts: the deleted names are history (Q6; no tracked text names them), and the "Beside it" sentence restates F-556 and F-558 (Q1).
- C55 (F-575) | pass.
- C56 (F-576 into F-435, F-27 and F-564) | pass. `merge F-576 into F-435` is in `record.apply`, with F-435's new line. The stand-in and the trait are in F-435, with R-1577, R-1578 (the worker's choice) and R-1579. The cover by a bounded generic, the two lengths and R-1580 are in F-27; `validOnDeclaredDomains` calls `acrossLengths` (`OverloadedFunction.java:918-928`). The receiver, `dotted`, `atCall` and the coerced comparison are in F-564; `coercedMoreSpecific` reads `atCall` (`:3437-3438`). Each test and each Detail went with its claim. No live line names F-576. Added (F-27): the cover's two kinds of declaration with `boundedDomain`, Q2; "So ... `v(x: Aa)` and `v(x: Bb)` beside `v[\T extends {Aa, Bb}\](x: T)` load.", Q3; the two lengths' sentence, Q2; "A generic with a `where` clause is no cover (R-1580).", Q2; the `opr` arm's sentence (R-1573), Q2. Added (F-564): the `atCall` sentence and the `receiver` and `dotted` sentence, Q2.
- C57 (F-577) | pass. Added: "So where a call takes a wrong dotted declaration because neither candidate lies above the other, the fault is in the tie's handling (F-408, the dotted tie), not in this comparison.", Q2. Ground: the audit's "1. The cause" (`r1535-audit/REPORT.md:22-42`) prints both relations false and puts the wrong head at `tieType`.
- C58 (F-578 merged into F-408) | fail, form (an account of the change, which no question keeps). `merge F-578 into F-408` is in `record.apply` with F-408's new line, and no entry pointed to F-578. Added and kept: the dotted rule, Q2; "This is exact because ...", Q2; the numeral's limit (`numeralTie`), Q2; "The rule names no library code.", Q3 (P-190, which the pass's step 3 checks); R-1582 and R-1583, Q2; the test, the evidence and the Detail, Q4. Passage that no question keeps: "Measured once on the one library's components, its suites and microGPT's programs, the dotted rule changed the choice at 8 of 10,513 dotted call sites: 7 calls of an `override`, which now name the overriding declaration with the same type and run, and 1 in a program whose set is refused; none in the library or microGPT." It counts the call sites that the change moved when it landed, so it tells how the fact came about ("changed", "now name"). That is Q5's count of sites, and no worker's choice turns on it. Its source, `rung-checker-dotted-tie-refused/REPORT.md` section 5, is in F-408's Detail. Correction (entries writer): cut the sentence; the history keeps it.
- C59 (F-579 merged into F-547) | pass. `merge F-579 into F-547` is in `record.apply`, with F-547's new line. Added: the written call's mechanism, Q2; the written constructor call, Q3; the default at a written call (Z3.reserved.1), Q2; the second choice a later worker would get wrong, Q2. Its test is under F-547's `XXXSizeCondition*RefusedCompiled`.
- C60 (F-580 split into F-583) | pass. F-583's opening covers the shadowing. "Not for operator names or qualified references" goes with it: rung G2's report, section 1, binds only an unqualified identifier at step 3, and refuses identifiers and operators at step 4. "by fork X29's default", the base's history and "already" are cut. Added: F-580's pointer "(F-583)", Q3; F-583's "A functional and a dotted method of one name in one type: F-580.", Q3.
- C61 (F-581 into F-357, F-130, F-505 and F-97, then removed) | fail, coverage and direction (three failures).
  - coverage, the split's pointer. Passages, in review-queue item 709 (C141): "F-581's claims cut from the entries that hold them" in "Its cost", and "F-581" in "Home". `facts-extract.sh 'F-581+'`: removed. The item points at a removed entry for the claims that this round moved. Correction (routing writer): in "Its cost", "the claims of rung P's tests cut from F-357, F-130, F-505 and F-97"; in "Home", "F-357, F-130, F-505, F-97" in place of "F-581".
  - direction, F-97 restates R-1594. Passage: "Step 7 builds no library component under the one library but the fourteen of `OneLibraryComponents.test`, and links a program only where it imports a helper of `test_library/`, so a program of `tests/` that imports another library component, as `System` or `File`, dies at its run, 'NoClassDefFoundError: System' (R-1594). So a program of `tests/` meant for step 7 imports neither, and reads a file through `FortressLibrary`'s `makeJavaBufferedReader`, as `tests/FlatWeightsImmutableArray.fss` does." Row 1594 holds that claim word for word, its message 'NoClassDefFoundError: System', and its workaround ("Workaround: read files through `FortressLibrary`'s `makeJavaBufferedReader`, as `tests/FlatWeightsImmutableArray.fss` does."). Only the row holds a gap's message, cause and workaround, and Q1 gives the row's number. The second sentence is a rule of work too, which C164 routes to `gate.md`. Correction (entries writer): one sentence, "A program of `tests/` that imports a library component outside the fourteen of `OneLibraryComponents.test` dies under step 7 (R-1594)."; the rule of work stays listed for the skill writer.
  - coverage, a count that the landing made false (the sort missed it). Passage, F-97: "The list runs 439 of its 442 programs under the one library and 3 under the compiler's prelude only ... (`compile-ladder/gate/suite-compiled.tsv` at `09528d13be`: 439 `one`, 3 `prelude`)". At `369be63bc` the list holds 465 programs, 462 `one` and 3 `prelude` (`suite-compiled.tsv`; review section 5: "After the landing the list holds 465 programs, 462 under the one library and 3 under the prelude"). The round rewrote F-97 but kept run 2's figures, and its Detail cites `reviews/batch-42b-review.md` for "the list's counts at the landing". Correction (entries writer): "The list runs 462 of its 465 programs ..." with "(`compile-ladder/gate/suite-compiled.tsv` at `8d7128af67`: 462 `one`, 3 `prelude`)", and the Detail "the list's counts at the landing, `reviews/batch-42c-review.md`, '5. The team's tests, the count's table, the distance and step 7'". The three `prelude` lines, `FixedWidthOverflowRungB`, `GenericMethodOverloadSetWalk` and `emptyLoop`, are the same at `09528d13be` and at `369be63bc`, so F-97's sentence on the 3 stands.
  - The rest of C61 holds. F-357: "Walk and the compiled path ... read the weights to the bit ...", Q4 (C73). F-130: the SplitMix64 and `L64X128MixRandom` sentence and its limits, Q2. The claim is about what `NN64`'s wrapping operators compute, under F-130's opening, as `LinearCongruential` is. F-505: the tabulate's draws, Q2; "each path on its own tree, the curator's to decide (R-1469)", the row's words in place of item 660's handle. `remove F-581` is in `record.apply`.
- C62 (P-201) | pass.
- C63 (P-202) | pass, cut only (`words-subset.py`: 0 add words). It is the same decision, with the same reach and requirement. The unquoted reason is a fact that the team's library bears out: at `5a68404fdf`, `Library/FortressLibrary.fsi` declares `narrow` and `widen` on `RR64`, `NN64`, `ZZ32`, `ZZ64` and `ZZ` (`:362`, `:457`, `:490`, `:529`, `:536-537`).
- C64 (P-203) | pass. The "Why" is cut, not condensed as `owed.md` asked. The quotes repeat "What it requires", so they change no decision, and the curator's rule of 2026-12-03 removes them. Decision, reach and requirement are unchanged, quoted in the writer's report.
- C65 (P-204) | pass.
- C66 (P-205) | pass, as C64.
- C67 (P-206) | pass, cut only. Its reason is still attributed to his benchmarking of Swift, and the folklore clause restates the entry's second sentence.

## FACTS entries that the landing made false

- C68 (F-408) | pass: "else, among functions and functional methods, P-60's tie ..." is brought in line with `5e5b0a2616`. The added count sentence fails under C58.
- C69 (F-27) | pass: see C56. "Each combination ... one declaration that lies below both: a declaration without static parameters, or an own generic without a `where` clause ..." keeps the base's condition and adds the bounded generic, which R-1549's close shows.
- C70 (F-366) | fail, direction (a row restated). Added and kept: the cache key, "whose key reads a numeral's fit to `ZZ8` ... (`Numerals.java`, `smallRangeKey`; `tests/NumeralDispatchCacheWalk`)", Q2; `Numerals.java:1220` and the test's `NN8` and `ZZ16` cases (`:13-19`) bear it out. Passage: "and, compiled against the one library, an integer numeral left of an integer operator is converted into the right operand's type, which may not hold it: `5000000000 + u` for `u: NN32` gives the `NN32` 705032904, and `300 + c` for `c: NN8` raises `IntegerOverflow`, where walk gives the `ZZ64` 5000000200 and the `ZZ32` 500 (R-1566, observed at `47ec9dd496` and with the 8- and 16-bit types)". This is R-1566's claim word for word, both examples and four values, where the other four departures of the same sentence give one example and the row's number. Correction (entries writer): "and, compiled against the one library, an integer numeral left of an integer operator is converted into the right operand's type, which may not hold it, as `300 + c` for `c: NN8` (R-1566, observed)".
- C71 (F-376) | pass. Added: "an `opr` arm compiles, but its dispatcher runs the plain declaration where the `opr`-generic one is more specific (R-1568), as walk does (R-1367), so no run shows the cast of an arm whose return type names its own `opr` parameter", Q2 (R-1568's claim).
- C72 (F-553) | pass. "unless an `override` decides it (...; F-408, the dotted tie)", Q1; R-1535's limit cut, since the row is `FIXED`.
- C73 (F-357) | pass: see C61. "no Fortress was run for it" is gone, and the test with its assertions is stated, observed.
- C74 (F-379) | pass. "eleven of the twelve", with "(F-571)"; "already" cut; "its seven number types" agrees with F-388's opening.
- C75 (F-388) | pass. `NamingCzar.java:654-666` (`payloadObjects`) and `src-one/.../LibraryNames.java:26-34` name the four's classes.
- C76 (F-324) | fail, fidelity. Passage: "28 declarations give a pair of `=` for each of the 14 coercions among the number types other than `ZZ8`, `ZZ16`, `NN8` and `NN16`, and those four declare a pair for each of their 23 coercions (F-571)". Rung I's report, section 1 (`REPORT.md:28-29`), says that each of the four declares "`=` with each type it coerces into and, on that type, with it". So half of each pair is declared at the wider type, not by the four, and a reader who looks for `ZZ32`'s `=` with `ZZ8` in `ZZ8`'s api is misled. Correction (entries writer): "..., and for each of the four's 23 coercions a pair of `=` is declared, one at each of the two types (F-571)". The rest passes: "Each number type declares `getter asRR64(): RR64`", and "The vector norm is declared at each number type but ...", with the Detail of rung I.
- C77 (F-151) | pass. Added: "Each number type meets the bound, those four read in the api only: each extends `Integral` at itself, which extends `MultiplicativeRing` (F-571).", Q3. Grounds: `FortressBuiltin.fsi:197` and `FortressLibrary.fsi:476`, `:481` (`AnyIntegral extends { Number }`).
- C78 (F-229) | pass.
- C79 (F-168) | pass. Added: the chapters' scope with its source, Q3. The source is grounded: `numbers.tex:66` ("each of the eight number types") and `basic-integers.tex:19-20` ("The five integer types are these").
- C80 (F-172) | pass. Added: "The chapter does not name `ZZ8`, `ZZ16`, `NN8` or `NN16`, which the library declares (F-571): read in ...", Q3.
- C81 (F-551) | pass, against the sort's ground. `Library/FortressLibrary.fsi:867-870` and `.fss:1428-1431` declare `ℤ8`, `ℤ16`, `ℕ8` and `ℕ16`, and `tests/DoubleStruckNumberAliases.fss:17`, `:47` uses them. So the writer's list of twelve is right, and the sort's "declares no `ℤ8` ..." is wrong.
- C82 (F-298) | pass: the pointer's words follow F-308.
- C83 (F-435) | pass. Added: the trait's methods "first typed from the abstract declarations that they implement (`Constructor.typedFromImplemented`) ...", Q2 (`Constructor.java:268`, `:483`); "The stand-in's check does not type a method ... read in the code only, and no run shows it.", Q2 (an open defect, judge-gate.3 on PLAN.md:86). Both are as in `REPAIR-gate.md`, "For FACTS".

## POSITIONS sentences that the landing made false

- C84 (P-44) | pass. Before: "whose `comprises` clause lists the five integer types `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`, stays closed". After: "... lists the nine integer types `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `ZZ8`, `ZZ16`, `NN8` and `NN16`, stays closed" (`FortressLibrary.fsi:476`). The decision (the clause stays closed), its reach (`AnyIntegral`) and its requirement ("The clause's text in the library, and walk, stay as they are") are unchanged, by the rule of 2026-10-31.
- C85 (P-47) | pass. Before: "The integer types are the five that `AnyIntegral` lists". After: "... the nine that `AnyIntegral` lists". The decision ("Each integer type declares its own `MIN`, `MAX` and `MINMAX`") and its requirement are the same words, and the reach follows the list, as the sentence defines it.
- C86 (P-76) | pass. Before: "the eight number types ... the five integer types and `QQ`". After: "the twelve ... the nine", as F-79 and F-131 hold. The decision is unchanged.
- C87 (P-173) | pass, cut only.
- C88 (P-162) | pass.
- C89 (P-165) | pass.
- C90 (P-30) | pass.

## Other entries read, and claims of no measurement

- C91 to C99 | pass, each by its line: weight none, no writer.
- C100 (F-573), C101 (F-564), C102 (F-547) | pass: each reserved point stays stated, with its question (F-573's `boundsSubstitution`; F-564's `atCall` sentence; F-547's default at a written call).

## Gap-ledger rows

- C103 (row 1069) | pass. Its claim names the schedule, as review section 6 and finding 7 give: "four tasks forked from the primordial task of a pool of exactly four threads must wait at a `CyclicBarrier(4)` at once, a schedule that the pool need not give". Its notes state "The cause is inferred from the code, and no run shows it", and keep both sightings with their loads, the run alone and the lines at `369be63bc`. No entry owns the barrier's behaviour (`facts-extract.sh 'ArrayStoreJUTest'`: no title), and no entry contradicts it. The row names no entry.
- C104 (row 1576) | pass. "siblings: 1540". Its claim agrees with F-354's "'Cold' matters" sentence, and R-1540 is the same difference between cold and warm compiles at `FortressBuiltin`. The row names no entry.
- C105 to C107 | pass.

## PLAN

- C108 (PLAN.md:9) | pass: 51, 49 and 35 s, 135 s; base 131 s; ×1.09, 0.98, 1.03; compiled 105, 82, 88 s, 276 s, on the 2.10 GHz host (`climb-batch-42c/gate/summary.txt`; review section 6).
- C109 (PLAN.md:11) | pass; the old line is in PLAN-history.
- C110 (PLAN.md:12) | pass.
- C111 (PLAN.md:13) | pass: run 4 with the list's items 1 to 6, the base build `/home/user/fortress-base42d` among them. "rung P at his answer" before the splice is the list's own item 5.
- C112 (PLAN.md:127) | pass. The batch's line moved; its landed form and summary are in PLAN-history; PLAN keeps no line of 42c in phase 6; 42d's planned line stands in its place.
- C113 (PLAN.md:136) | pass: the open part, with item 709 and the timing halves held by his words of 09:50.
- C114 to C119 | pass: each built, by its commit. Each remainder has its home: R-1582 and R-1583 on PLAN.md:85; item 677; R-1565 on :88; the four's arrays (I.worker.1) on :88; K2's and K4's drift items on :86 and :87; V8's walk half (D2.worker.1) on :86.
- C120 to C122 (PLAN.md:85-87) | pass. Each cut clause's row is `FIXED` (R-1366, R-1439, R-1501, R-1512, R-1535 to R-1537, R-1539, R-1543, R-1545, R-1548, R-1549, R-1551, R-1552, R-1554, R-1556, R-1557, R-1563, R-1564). The alias arm is deleted (`f84eda3927`). Walk's `FunctionalMethodMeets` copy is deleted (rung G2's report, step 4).
- C123 (PLAN.md:88) | pass.
- C124 (PLAN.md:90) | pass, against the sort's ground. The writer kept the W2 clause's Appendix I half. `Specification/appendices/changes.tex:4647-4649` still reads "its declared parameter types, a dotted method's receiver among them, are strict subtypes of the other's", and the landing did not touch those lines; `basic/overloading.tex:365-369` reads the pair.
- C125 (PLAN.md:191, was :199) | pass.
- C126 (PLAN.md:199, was :208) | pass.
- C127 to C130 | pass. Each moves to research by his rule of 10:0x (`HELD.md:7`), a decision of his, and the research line in "Work that can start now" holds the three questions with each landed reading. The empty heading went to PLAN-history.
- C131, C132 (the LOOK lines) | pass: `owed.md` and the routing report give the reason that they stay.
- C133, C134 | pass.

## The review queue

- C135 (item 698) | fail, routing (the landed worker's choice is not named). The corrections pass: "Landed" says that D3 landed (b) against the default (a) (`27f87c7aa0`, `OverloadingChecker.scala:795`, `checkOprParameterMethods` there); the false "R-1502 asks of the checker" is cut; "Needed by" is run 4's amendment after research. Passage: "Home: `reviews/operator-diamond-local-function-2026-12-18.md`, ...; R-1502, R-1486; `compile-ladder/rung-checker-operator-parameter-refusals/REPORT.md`, section 9; `reviews/batch-42c-review.md`, Part 1, findings 2 and 5". F-573 marks the landed (b) as "a worker's choice, which the curator has not decided", and "What an entry is" asks that a consequential choice's review-queue item name that entry; item 660, for instance, names F-505. Correction (routing writer): add "F-573" to item 698's Home.
- C136 (item 685) | pass.
- C137 (item 660) | pass.
- C138 (item 707) | pass: `ExprDisambiguator.scala:1033` is `checkAccessorsBesideInherited`, and its research is left to the coordinator (C182).
- C139, C140 (items 21, 281) | pass.
- C141 (item 709, new) | pass but for C61's coverage failure, which is in this item's "Its cost" and "Home" and is counted there. Item 709 states what is asked, "Default as landed: the four stand; no default of his", and "Needed by: the benchmark suite's design, and before it any rung that builds a pinning program (set by the landing workflow)". It is consequential, filed in (b) and in its head line; the counts are 70, 2 and 8.

## INDEX and the notes

- C142 | pass.
- C143 (`rungs.csv`) | pass: eleven rows at `8d7128af6`, 2026-12-20 15:38:50Z (the landing's commit time), with phases as `owed.md` gives them.

## For the coordinator

- C144 to C182 | pass, each by its line: no writer. The routing writer's PLAN line for gather.1, review.1 and Z3.worker.4 is C173's home (below).

## The entries writer's "Not in owed.md"

- F-314, "`partitionL` on the four fixed widths" to "the four 32- and 64-bit types" | pass. F-571 gives the four no `partitionL`.
- F-314 and F-131, "new" cut | pass. F-571 keeps one "new" (C51).
- F-379, "already" cut | pass.
- F-573, F-580 and F-435, "fork X29" cut | pass: a batch's handle, history.
- F-564, "where the base stopped, 'Ambiguous coercion'" cut | pass: history.
- F-366, "Four departures" to "Five" | pass.
- F-551, the other direction from the sort's | pass (C81).

## The routing writer's "Not in owed.md"

- PLAN.md:134, "K2, K3 and K4, and NC" to "K3 and NC" | pass: built, `53ad3c3598` and `de7e04b838`.
- PLAN.md:86, W2's clause for `ReturnRuleTupleInstanceRefused.fss` cut | pass: built. `suite-compiled.tsv:263` holds the line, from `87bf8e8f6b`, an ancestor of the base.
- PLAN.md:250 (now :242), his go's line, last sentence cut | fail, routing (the move's reason). Passage cut: "Whether the go waives his instruction of 07:56 UTC on 2026-12-14, that the principle candidates reach POSITIONS before the launch, is review-queue item 694, which meets run 3's launch." The report's reason: "answered | ... `review-queue.md:1168`, item 694 in (a), overtaken on 2026-12-20". Item 694 (`review-queue.md:1176`) says "Overtaken 2026-12-20, not answered: he reviewed the nine candidates ... at 09:50 UTC on 2026-12-20". So the move is not "answered, by the curator's word on that same item", and the reason gives no time of his word. Correction (routing writer): "stale, by his review of the principle candidates at 09:50 UTC on 2026-12-20 (P-201 to P-206; `HELD.md`), which overtook item 694", in the report and in PLAN-history's provenance of the move if it names one.
- PLAN.md:163-164, the emptied heading "Rungs to add" | pass. It stands in PLAN-history, and no live line names it.
- PLAN.md, "Work that can start now", the research line of the three questions | pass, as C127 to C129: no invented default; each reading as landed; his rule of 10:0x as `HELD.md:7` words it.
- PLAN.md, "Work that can start now", climb batch 42c's gather.1, review.1 and Z3.worker.4 | pass. It is the PLAN home of C173 (writer none), filed as climb batch 42b's gather.1 is, with its ground (`RECORD.md`, "The questions of form"; process finding 10).
- PLAN.md:80 and :86, the LOOK lines | pass (C131, C132).

## The failures of mech-1.md

`mech-1.md`'s checks all pass, so it has no failure. Its lines of information, and the cause of each:
- `words-subset.py`, every POSITIONS line, exit 1 (P-44, P-47, P-76 add words): these are the changes that the landing made false, C84 to C86, which change by the fewest words and are not cut only. Expected.
- `plan-moves.py`, LOOK PLAN.md:80 and :86: C131 and C132, which stay with their reason.
- `record.py check`, the history's paths that resolve nowhere: every one is in a block above `FACTS-history.md:20645`, AT's length, so none is this round's.
- `check-index.sh`, two paths that resolve nowhere: INDEX.md is unchanged by this round, so they predate it.
- `lengths.py`, 33 entries grew: a measure, which asks for no action.
