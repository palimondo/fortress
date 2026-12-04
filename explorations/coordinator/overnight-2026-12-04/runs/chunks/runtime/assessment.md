<!-- The assessor's part of the re-sort for the chunk "runtime" (30 entries), 2026-12-04: the settlement of each item that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise, by a bounded read; each failing check with its passage; each claim where the map and resort.md differ; a disposition for each entry. Nothing was run. -->

# Assessment of the chunk "runtime"

Read: `plan.md` whole; `resort.md`; the rubric of `reviews/revival-record-synthesis.md` and `record.md`, "What an entry is"; `remains.md`; the map's section 8 and `stale-claims.md` for each entry; the rows that the entries name; bounded reads of the code, the tests and the reports named below. No experiment was run and no transcript searched.

## Summary

| entry | disposition | failing checks (beside the map's own moves) |
|---|---|---|
| F-9 | reorganize | ownership (split); a row restated in the opening |
| F-11 | reorganize | scope, present meaning (claim 5 false under the one library); takes F-301's claims |
| F-12 | reword | consistency (restates R-641 without it); opening holds a second claim |
| F-19 | reorganize | ownership (split); line numbers |
| F-302 | reword | present meaning, scope, comprehension; a line cited is gone |
| F-350 | reorganize | line numbers; takes F-19's claims; opening must cover them |
| F-351 | reorganize | evidence (lines gone, a test's path wrong); takes F-333's and F-374's claims |
| F-355 | reword | opening holds `P-7` |
| F-356 | reword | line number; bare pointer `P-175`; restates F-350's grain |
| F-357 | reword | opening holds the measure; the defect is settled as a limit, no row |
| F-358 | reword | opening holds `F-352` and a second claim; its pointer loses its target at the merge |
| F-418 | reword | scope (`FailCalled` holds under the one library only) |
| F-34 | reorganize | line numbers; takes F-181's claim 8, whose home is open |
| F-58 | investigate | evidence unresolved (the 42 sites); scope ("today's"); line numbers |
| F-61 | reorganize | present meaning, ownership (history, a copied count, a restated row) |
| F-86 | reorganize | ownership (claims 3 and 4 repeat F-390); R-604 names F-390 |
| F-335 | reword | line number; comprehension (handles as pointers); scope of the opening |
| F-352 | reorganize | merged into F-396; claim 8 kept for F-372 tonight |
| F-353 | reorganize | merged; claim 6 false today; claims 8 to 10 belong to F-396 by its opening |
| F-381 | reorganize | opening holds a second subject; takes F-353's claims |
| F-390 | reword | opening holds a limit; consistency (R-1098 contested); rows name it |
| F-396 | reorganize | opening holds examples; line numbers; evidence of claims 11 and 12; split |
| F-410 | reword | opening holds two claims; claim 6 repeats F-336 |
| F-97 | reword | evidence (kind unstated, the microGPT sentence names no file); history |
| F-109 | reword | the opening names neither test; evidence kind unstated |
| F-117 | reorganize | a worker's choice not marked; takes F-414's claim 3 |
| F-373 | reword | consistency (R-1040 is no undecided choice); status words; a row's workaround restated |
| F-374 | reorganize | split; status words; restates R-112's notes with a line number |
| F-401 | reword | line numbers |
| F-179 | keep | none |

Counts: keep 1, reword 14, reorganize 14, investigate 1. Every entry but F-179 goes to rewrite, F-58 among them, by `resort.md`, "The assessor's part".

Rows that name an entry of the chunk, so that the writer rewrites them (`resort.md`, "Defects and ledger rows"): R-604 ("Codegen: F-390."), R-1017 ("compiled: F-390", and `P-148`), R-1076 (found by "climb batch 33 run 1's F-34 measure").

Where the map and the rules differ (each under its entry below): F-61 claim 1 (PLAN cites it), F-61 claims 5 and 6 (a copied count, a restated row), F-352 claim 6 (POSITIONS P-33 and PLAN cite it), F-352 claims 2 and 9 (repeats), F-353 claims 6, 8, 9 and 10 (owner by opening; claim 6 false today; claim 10 a repeat), F-374 claim 11 (R-112 holds it), F-181 claim 8 into F-34 (F-34's opening does not lead to it), F-19 claims 4, 8 and 9 into F-350 (F-350's opening names only the compiled path), F-373 claim 8 (R-1040 misfiled), F-12 claim 6 (R-641 restated).

## The entries

### F-9 · reorganize

- Settled, claim 6 "a defect that names no row" (plan, `remains.md` section 3): R-833 holds it. Its claim reads "walk runs with type checking and the Scala checker off, the Java checker is gone, and walk has no case for the checker's `CoercionInvocation` nodes". So claims 6 and 7 both have R-833 as their row. They stay in F-9 tonight with their words as they stand, for the chunk harness, which writes them into F-7 (plan, "Receivers"). The line number `compiler/StaticChecker.java:228-229` in claim 6 goes when F-7 takes the claim. The method is `StaticChecker.checkCompilationUnit` (R-833's notes).
- Settled, claim 6 "the team built it on purpose": the team's `throw new Error("The Java version of the type checker is gone now.")` in `StaticChecker.java` records that the Java checker was removed on purpose. Walk's lack of the Scala checker is what P-12 asks to change after the switch-over, so R-833 rightly holds it as a gap.
- Ownership fails, the plan's split: "P-12 has walk run the checker on its own programs after the switch-over, and walk cannot do so as it stands" is on walk's checking (F-7's subject).
- Restates a row: the opening, "`fortress typecheck` checks a program against the compiler's library ... so by default it is no oracle for walk programs", is R-69's claim word for word ("`fortress typecheck` is not an oracle for interpreter programs: it checks against `Library/CompilerLibrary.fsi`"). R-69 is cited only for the `f(i: Index)` case. The main claim needs R-69 as its row. The route (`Shell.java` calls `useCompilerLibraries()`) stays as the entry's own route. P-12 cites F-9 for this fact ("F-9 holds this fact"), so the entry stays.
- The tests and the report pointers that go with claims 6 and 7 (`remains.md` section 1): F-9 has none. R-833's reproducer, `tests/XXXCoercionStaticRungC.fss`, is the row's own.

### F-11 · reorganize

- Settled, claim 5, "No such kernel compiles yet" (map section 8, plan): this is false under the one library. `one_library_tests/OneLibraryDot.test` compiles and runs, on `main`, the sum of the products of two `array1[\RR64, 1000\]` in a `seq` loop, which is the dot-product kernel in the program's own loop (`OneLibraryDot.fss`). No one-library test holds a matrix product or a row lift, and microGPT itself is stopped by the checker (F-58). Under the prelude the claim holds (R-305, NEGATIVE-VERIFIED, "the compiled path has no array type", class "prelude"). The sentence must be scoped to the prelude, with a pointer to the one library's run (F-396; the timing of such a loop, F-358).
- Scope and present meaning fail: "No such kernel compiles yet: the compiler prelude has no array type (R-305), and the arrays reach the compiled path with the one library (P-37)."
- Takes F-301's claims 6 and 7 and copies claim 8 (plan, "Givers"). Once it holds them, the sentence "one box per assignment to a mutable variable per iteration stays (F-301)" becomes the claim itself, and F-301's pointer goes. F-301's report is `perf-probes/helper-calls/REPORT.md` sections 2 to 5. F-11 already cites section 4.
- Claim 8's evidence says "Observed once, while the prelude declared them as traits, and not since they are value objects". Copied in, it bounds the claims that came in. F-302 states the same bound.

### F-12 · reword

- Consistency and the row rule fail: "the accumulator is a volatile cell whose read and write each first call `BaseTask.inATransaction`, as for every mutable local" restates R-641's claim ("compiled code calls `BaseTask.inATransaction()` before every read and write of a mutable local ... outside `atomic` too"). The row is not named. F-358 names it for the same cost ("(F-12, R-641)"). The check needs a bare verdict with R-641. This goes against the map's "stays as it is" (map group O2).
- Opening: "the loop still pays for its generator, for boxing and for a transaction check at each use of its accumulator" is a second claim beside the timing, and it holds the defect of R-641.
- Checked and sound: `countedseqloop` and `parloop` are in `Library/CompilerLibrary.fss`. The timing is bounded to one session, and the entry says so.

### F-19 · reorganize

- Settled, claim 8, "Under walk, every such block is a task" (unsettled since 2026-11-24; map section 8): true, by reading. `Evaluator.forDo` makes a `TupleTask` for each block of a `do` with two or more blocks and runs them all by `TupleTask.invokeAll`. It makes no `worthSpawning` check, unlike the tuple's case in the same file (`interpreter/evaluator/Evaluator.java`, `forDo`). The kind of evidence is "read in the code".
- Settled, claim 12: true today. By grep, the `.fss` files under `explorations/` hold `spawn` or `also` only in comments and strings (`microgpt2.fss`, `apl/rung-2/Rung2.fss`, `apl/base/AplCore.fss`, one probe's comment), and no file holds `also do`.
- Ownership fails, the plan's split: claims 4 to 11 state how each path forks, which is F-350's subject.
- Line numbers: "`evaluation/parallelism.tex:95-97`", "`Library/RangeInternals.fss:1498-1585`", and the source list "`for.tex:28-32`, `tuple-expr.tex:23-24`, `operator-app.tex:58-59`, `evaluation/parallelism.tex:57-87`". Each becomes the section's name.
- Map and rules: claims 4, 8 and 9 are walk's (`TupleTask.worthSpawning`, "Under walk, every such block is a task", walk's library splitting a `ZZ32` range). F-350's opening begins "On the compiled path". As it stands, it would not lead a reader who looks for walk's forking to them. The move holds only where F-350's new opening names both paths, in one claim on how each path forks parallel work. Otherwise these three stay with F-19, as conditions of its claim 3 ("An implementation may also run them one after another").
- R-987, which comes with claim 6, is CONTESTED ("Open: whether the analyzer is repaired before the switch-over; the curator's"). It stays as a limit with its row (`resort.md`).

### F-302 · reword

- Settled, the thing that is gone (`stale-claims.md`): "a springboard extends the springboard of its trait's first `extends` entry (`compiler/codegen/CodeGen.java:6047-6054`)" is true. The line now holds other code. The rule is in `CodeGen.forTraitDecl`: `abstractSuperclass = superInterfaces[0] + NamingCzar.springBoard`. The line number becomes the method's name.
- Present meaning and scope fail. The opening states "C2 inlines down to depth 12 from the loop" as a present property, but the body says the depth was measured "When the prelude declared its number types as traits", and "The depth of the value-object form is not measured." The present form of the claim is the limit and its rule (an operator called from more than 4 further inlined frames keeps its boxes). The 12 is a measure of the trait form.
- Comprehension fails: "In those loops" has no referent within the entry. The loops are F-11's and F-301's hot compiled loops.
- Evidence: "Observed once (F-301)". F-301 states the same bound, so the pointer needs its words.

### F-350 · reorganize

- Line numbers: "`runtimeSystem/BaseTask.java:113-131`", "`Library/RangeInternals.fss:20`, `:1320`, `:1337`", "`explorations/run-c4/src/MicroGptFlat.fss:17`". Each becomes `BaseTask.joinIfForked`, the range's `grainSize`, and the model's file.
- Present meaning: "a reduction over more than 16 elements will fork its halves" is a future form of a present property.
- Takes F-19's claims 4 to 11 (with R-982, which it already has, and R-987, CONTESTED). See F-19 on the opening that the move needs.
- Checked and sound: `grainSize` is 16 (`RangeInternals.fss`), and the three tests exist.

### F-351 · reorganize

- Settled, the things that are gone (`stale-claims.md`): `CodeGen.forAtomicBlock` exists, with `forAtomicBlockHelper` beside it, and `forTry` exists. `BaseTask.leaveTransaction` exists. `ArrayStoreJUTest` is at `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java`, not under a tests folder (F-333 cites it as `compiler/runtimeValues/ArrayStoreJUTest`). The line numbers become these names.
- Evidence fails: "`Transaction.java:228-367`, `runtimeSystem/BaseTask.java:295-322`, `compiler/codegen/CodeGen.java:2148-2180` (`forAtomicBlock`), `:2490-2494` (`forTry`)", and "`ArrayStoreJUTest`" without a path.
- Takes F-333's claim 4 (the compiled `FortressArrayStore` whose elements the transaction keys by array and index, `TXReadSlot`, `TXWriteSlot`). It also takes F-374's claims 7 and 8 (`atomic e` by `CodeGen.forAtomicBlock` on the block that holds `e`, with R-322; F-380 on numerals), and copies F-374's tests and report. The opening, "A compiled transaction validates itself and every ancestor, and an abort restarts the block whose transaction it names", names neither atomic expressions nor array elements. It must name what the entry's claims share, compiled transactions and atomic blocks and expressions, or a reader who looks for `atomic e` or an array element's slot will not reach them.
- R-984 is consistent with claim 7.

### F-355 · reword

- Opening: "The pure-Java microGPT that P-7 names as the baseline is in `java-baseline/`" holds a mark (`P-7`). P-7 does name it ("A pure-Java microGPT is the baseline"), so the pointer goes to the body with its few words.
- Every other check passes. The sources are found (`run.sh`), and the timings are bounded to one measurement.

### F-356 · reword

- Line number: "`Library/FortressLibrary.fss:3140-3198`".
- Bare pointer: "(`grainSize`, `Library/RangeInternals.fss`; P-175)". Also, "The library's range stops its split at 16 elements" is F-350's claim 5, so it is a pointer to that entry.
- Opening: "and 1.4 to 4.8 times slower with the matrix product stopped at blocks of 16" is a second measure beside the main claim. This is weaker than the two fails above.

### F-357 · reword

- Settled, claim 1, "a defect that names no row" (plan; `remains.md` section 3): it is a limit, and no row is filed. `FlatData.parseFloat` is the revival's microGPT program's own parser (`explorations/run-c4/src/FlatData.fss`), which accumulates digits in a double. Neither the specification nor the team's design asks a program's own reader to round correctly, so by `resort.md` ("a limit, kept in the entry, where neither does") the sentence stays as a property of the model program.
- Opening: ": 699 of the 4,192 initial parameters differ from the double nearest to their decimal text, by up to 2 ulp" is the measure. It belongs in the body. The plan has the entry rewritten in place, so it is not keep. The rewrite can be small.

### F-358 · reword

- Opening: "In the scratch tree of F-352, ..." holds a mark, and "boxing explains 6 to 7 of that" is a second claim.
- The pointer loses its target at the merge: the scratch tree is F-352's claim 1, which the map cuts. When F-352 merges into F-396, "the scratch tree of F-352" would point to an entry that no longer states it. The tree is named instead by its report, `compile-ladder/plan-31/probes/switch-rehearsal.md`, which the entry already cites.
- Present meaning passes: the timing is bounded ("Each is one run ... an order of magnitude and no more"). The same loop now runs on `main` as `OneLibraryDot.test`, untimed.

### F-418 · reword

- Settled, F-418 against R-82 (map section 8): the row's claim and its notes agree once the library is named. The claim is the compiler's prelude: the checker types `spawn e` as `FortressBuiltin`'s `Thread[\T\]`, which the compiler's library does not declare, so `t.val()` is refused. The notes give the one library, where `Thread`'s four name `runtime` helpers that raise `FailCalled` (`compiler_tests/RuntimeOwnOperationsCompiled`). Both say that the code generator has no case for `spawn`. The row needs no change, and it names no entry.
- Scope fails: "On the compiled path `spawn` does not compile, and `Thread`'s `wait`, `ready`, `stop` and `val` raise `FailCalled` until it does (F-335, R-82)." `FailCalled` holds under the one library's selection. Under the prelude `Thread` is undefined (R-82). F-335 states the binding for the one library.
- The plan says "stays as it is". The fail above sends it to rewrite.

### F-34 · reorganize

- Line numbers: "`OneLibraryJUTest.java:44`", "`Library/String.fss:67`, `:69`".
- Takes F-181's claim 8 (plan, "Givers"). Settled, whether R-50 covers the compiled path (MAP.md section 8): only in part. R-50's notes say that `ExprDisambiguator` has no case for `ArrayComprehension`, "a phase both paths run; the compiled path was not tried". The code generator's lack of a case is in no row. By grep, no file of `compiler/codegen/` names `ArrayComprehension`. By the plan's rule the code generator's half goes to a new row, or to R-50 rewritten to cover it.
- Map and rules: F-34's opening, "Against the interpreter's library, the code generator refuses none of the declarations of the fourteen components ...", is about the library's declarations. It would not lead a reader who looks for array comprehensions on the compiled path to the claim, and covering it would take a second claim in the opening. By `resort.md`, "Where a claim goes", the claim needs a new entry, or no FACTS sentence at all if the row holds it whole. The writer says which in `proposals.md`.
- R-1076, a FIXED row, names "F-34 measure" in its found-by cell. It is to be rewritten without the number.

### F-58 · investigate

- Unresolved, the 42 sites (map section 8; `stale-claims.md`). Narrow question: does `compile-ladder/plan-31/probes/model-closure/run.sh check` on today's `main`, under `FORTRESS_LIBRARY=one`, still give C4 42 distinct sites of its own (`FlatArrays` 31, `FlatData` 3, `MicroGptFlat` 8, `MicroGptFlatQuick` none), 23 of them "does not satisfy the corresponding bound Index"? Since `c0c35b4f9e`, 9 commits touched `Library/` and 9 the Scala checker. The model's source changed only by `5ba4f78ed`, the four diffs that the entry already counts. No later count was found under `compile-ladder/` or in the gates' files.
- Scope fails: "Under the compiled checker against today's one library" holds a count from one measurement on `c0c35b4f9e` and states it as today's.
- Line numbers: "lines 22, 26 and 29", "line 40", "line 52", "line 72", "lines 17 to 19", "line 77", "`MicroGptFlatQuick.fss:40`", "line 38", "lines 53 to 65". The map cuts claim 4, and these go with it to the report.
- For the skill writer: `.claude/skills/fortress-repo/references/sources.md:1305` cites "F-58 for `1.0 s`". F-366 owns that claim (the check of 2026-11-24).
- The writer keeps the count as it stands, scoped to its commit, until the question is settled.

### F-61 · reorganize

- Present meaning fails: the opening, "`perf-probes/prelude/REPORT.md` named three steps ...: the checker's sizes and the tower's errors are done", is history with a status ("are done").
- Map and rules, claim 1 (history, fate cut): `explorations/coordinator/PLAN.md:65` cites F-61 for "the third of the three steps that `perf-probes/prelude/REPORT.md` named". A claim that PLAN cites is not removed: it stays, or it moves and PLAN is repointed (`repoint.md`).
- Map and rules, claim 5 (stays): "and is 0 since climb batch 22 (F-53)" copies the distance's value, which each landing replaces and which F-53 holds. Only the pointer stays.
- Map and rules, claim 6 (stays): R-305's notes hold it ("No minimal shim: `FlatArrays` uses the array protocol ... `NativeArray.fss` plus about 1,000 lines of `FortressLibrary` (R-310)"). P-37 also forbids any declaration added to the prelude. The sentence becomes a pointer to R-305. If no claim is left that changes a decision, beyond what PLAN cites, the writer weighs removing the entry under the test of "What stays, and what is removed", PLAN's citation first.

### F-86 · reorganize

- Ownership fails: "and the code generator refuses a varargs declaration with 'Can't compile VarArgs yet', naming the missing type; under the selection of the one library the code generator compiles it (F-390)" repeats F-390's opening and claim 7. The code generator's half is a pointer to F-390.
- R-604, which F-86 cites, ends "Codegen: F-390.", so it is rewritten without the number (rows that name an entry of the chunk).
- Checked and sound: R-604 is NEGATIVE-VERIFIED and agrees.

### F-335 · reword

- Line number: "`nativeHelpers/runtime.java:71-90`". It becomes the helper's method, `printTaskTrace`.
- Comprehension fails: "(P-162's pair)", "(P-58's form, P-169)" are handles. They do not say what each position holds for the reader.
- Scope: the opening, "`Thread`'s four methods, `abort` and `printTaskTrace` name helpers of `nativeHelpers/runtime`", does not say that the binding is the one library's. The body does ("The one library binds"), and the prelude has no `Thread` (R-82).
- Checked and sound: claim 6 is a bare verdict with R-82, which holds the same words. The worker's choice is marked with its decision record. Both tests exist.

### F-352 · reorganize (merged into F-396; claim 8 kept tonight for F-372)

- Settled, history against present (map section 8): claims 1, 3 to 6, 10 and 11 are the probe's history, and claims 2, 7, 9 and 12 are present or pointers, as the map judges.
- Map and rules, claim 6 (history, fate cut): POSITIONS P-33 gives as its reason "those walls stand one behind another (F-352)", and `PLAN.md:79` cites F-352 for "What the rehearsal met and no other line of this phase holds". `record.py merge` repoints both to F-396. F-396 would then hold nothing on the walls, and P-33's reason would lose its ground. The writer keeps, in F-396, the present claim that P-33 rests on (the switch-over's walls show one behind another, with the probe's report), or says in `proposals.md` why it does not and lists P-33 and PLAN:79 for the applier.
- Map and rules, claims 2 and 9 (move F-396): each repeats a claim that already has an owner. Claim 2 ("On `main` the compile command reads the prelude unless `FORTRESS_LIBRARY=one` ...") is F-381's claims 1, 3 and 4. Claim 9 (the seven numbers, `Boolean`, `Char`, `FlatString` over payload classes) is F-396's claim 4. Both are cut as repeats, not moved.
- Claim 7: R-995 is NEGATIVE-BOUNDED ("no program shows it"), and the other rows are FIXED. Their numbers go, by "A closed row's number is cut".
- `PLAN.md:12` cites F-352 among the probes. It goes in `repoint.md`.

### F-353 · reorganize (merged into F-381)

- Settled, history against present (map section 8): the plan's line holds.
- False today, claim 6 (fate move F-381 as mechanism): "the classes of the build that link against a prelude class by name are the thirteen, `FValue`, `MutableFValue`, `Utility`, `FException`, `FZZ32Vector` and `FStringVector`; ... 105 raise strings" is the scratch tree's build. On `main` the second set is the twelve files of `ProjectFortress/src-one` (`FBoolean`, `FCharacter`, `FException`, `FJavaArrayStore`, `FJavaBufferedReader`, `FJavaBufferedWriter`, `FJavaRR64ArrayStore`, `FJavaString`, `FValue`, `FortressLibrary`, `LibraryNames`, `MutableFValue`). A raise string names its exception by its simple name, which `LibraryNames` maps (F-336). As a present mechanism the claim is beyond its support. Fix it from `src-one`, or cut it as the probe's history.
- Map and rules, claims 8, 9 and 10 (fate move F-381): their subject is the second set of run-time classes, which F-396's opening names ("over a second set of run-time classes"). F-381's opening, the compile command's selection, would not lead a reader to them. Claim 10 ("the second set's `FValue` types the `asString` bridge ...") repeats F-410's claim 3. Claim 2 ("One JVM serves one library") fits F-381 (the selection is read once per JVM).
- Live citations: `.claude/skills/fortress-repo/references/sources.md:1518` cites F-353 for "the two sets of run-time classes". After the merge it should cite F-396, not F-381. `PLAN.md:108` cites F-353 for probe Y's cost, "about 200 s a gate", which F-353's text does not state. `PLAN.md:12` cites it among the probes.

### F-381 · reorganize

- Opening: "..., keeps its caches in `default_repository/caches-one`, and its tests run in `testFast`'s onelibrary track" holds a second subject, the harness.
- Present meaning: "Unset, every command reads the prelude as before" uses a history word.
- Takes F-353's claim 2, with the limits under F-353 on its other claims. The `testOneLibrary` target and the four tests exist.

### F-390 · reword

- Settled, "the six `OneLibraryVarargs*.test`" (map section 8): six is right today. `one_library_tests/` holds `OneLibraryVarargsArguments`, `Count`, `LocalFunction`, `Method`, `Operator` and `Overloaded` `.test`. The XXX files of R-1086 and R-1228 have other names.
- Settled, claim 2, "a defect that names no row" (`remains.md` section 3): it is a limit, by decision. P-37 adds no declaration to the compiler's prelude, so the prelude has no `ImmutableArray`. The refusal names that type, and `XXXVarargsCodeGeneration.test` and `XXXVarargsMethodCodeGeneration.test` hold it. R-624's notes (FIXED) and R-604 (the checker's side) state it. No new row.
- Settled, R-1098 CONTESTED (`stale-claims.md`): the behaviour, a `NoSuchMethodError` at `println` of a number, is observed on either reading. What is contested is the rule that decides the repair ("Not decided: the text's rule, or the check's with a bridge"). By `resort.md` the behaviour stays as a limit with its row. Its few words should say that the repair is undecided, since a worker who meets the failure would otherwise set out to repair the code generator.
- Opening: "; against the compiler's prelude, which declares no such type, it refuses the declaration" is a limit in the opening.
- Rows that name it: R-604 ("Codegen: F-390.") and R-1017 ("compiled: F-390", and `P-148`) are rewritten without the numbers.

### F-396 · reorganize (split; claim 14 kept tonight for F-408)

- Settled, "`=` of two lists" at R-1137 (pilot finding, `stale-claims.md`): supported only for two empty lists. The rung's skeptic ran `SkOneList` (`emptyList[\ZZ32\]() = emptyList[\ZZ32\]()`) under the one library, and it died 'VerifyError: Bad type on operand stack' in `fn@4056`, the closure of R-1137 (`rung-one-library-run-walls/SKEPTIC.md`, its table and item 4). Lists built by `addRight` die first on a size known only at run time (R-25, R-307; `REPORT.md`, the test tried and not kept). R-1137's own text names only the reduction over a zip. Narrow the claim to two empty lists, with the skeptic's table as its evidence.
- Settled, the vector operators' tie to R-643 (pilot finding): observed, and tied by reading. `SkOneVecOps` (`+`, `-`, prefix `-` of two `vector[\RR64,3\]`) died 'NoSuchMethodError ... Vector⟦FRR64,3⟧.\=ivmap...'. The skeptic files it at R-643 ("R-643 holds a vector's `+` and `-`") by its shape: a generic method, `ivmap`, inherited and called by name. R-643's text names no vector, and the cause is not traced. The entry says that it is the skeptic's reading, or R-643's notes gain the vector case.
- Settled, R-1140's reproducer "none" (pilot finding): the verdict is supported as one observation, the gate's step 7 run of `tests/NumeralCoercionNumberAtCallWalk.fss` under the one library (R-1140's notes, `verdicts.tsv`). The entry's bare verdict holds.
- Settled, R-1098 CONTESTED: as under F-390. The entry's "which the export check's rule decides as much as the code generator" already marks the contest.
- Settled at the base: R-1101, R-1102 and R-1103 are gone from the entry (claims 8 to 10).
- Opening: "as one that prints a line, calls a varargs declaration, reduces over a range or compares two strings does" is a list of examples.
- Line numbers: "`OneLibraryJUTest.java:44`", "`Library/FlatString.fss:32`".
- Claim 6 is cut as a repeat of F-336 (the map). Claim 14 stays tonight for F-408 (plan). Takes F-352's claims 7 and 12, and, by the notes under F-352 and F-353, the present claim on the walls that P-33 rests on and F-353's claims 8 and 9. F-353's claim 10 is F-410's.

### F-410 · reword

- Opening: "..., and reports an uncaught exception by the exception's own `asString`" is a second claim. The two share "the one library's `asString` at run time", which the opening can state once.
- Claim 6 ("On the compiled path a helper's raise of an object without value parameters gives the object itself, under either library (F-336)") is cut as the map says. F-336's claim 3 holds it, and nothing in F-410 needs it.
- The five tests exist.

### F-97 · reword

- Evidence fails: only "Detail: `coordinator/tools/suite-compiled/README.md`" is given, with no kind (read in the tool). The microGPT sentence names no file. It is `compile-ladder/climb-batch-35b/gate/ladder/microgpt-phase.md`, whose table shows each component stopping at `disambiguate` ("Array is undefined.").
- History: "The list began with 197 programs, from the count on `4b0e3abd6a`" (the map cuts it; the list file's own header holds it).
- Settled, the microGPT sentence (map section 8): it stays. `PLAN.md:9` cites F-97 for "microGPT's 18 components stop at name resolution until the switch-over". It is about the prelude, which F-58 (the one library) does not hold.
- For the coordinator, not this chunk: `review-queue.md:1057` says "the compile half ... is built (F-97)". F-97 now says that step 7 compiles no microGPT component.

### F-109 · reword

- Settled, "false today" (`stale-claims.md`): settled at the base, and confirmed. `compile-ladder/gate/suite-compiled.tsv` lists `tests/CoercionRedispatchRungC.fss` and `tests/expTest.fss` under `one`. The prelude's `BIG +` takes no static argument (`Library/CompilerLibrary.fsi`), and `asRR64()` is declared on `ZZ32` and `NN32` only (`CompilerBuiltin.fsi`). `expTest.fss` writes `(1/256).asRR64`. The report's section 15 still says `asFloat`, from before the rename `dad1b1c96`.
- Opening: "Two gated walk tests are refused by the compiler against its prelude ..." names neither test. A reader who looks for `CoercionRedispatchRungC` or `expTest` in the openings does not find the entry.
- Evidence: the kind is not stated. The refusal was observed in the rung's ladder runs (`rung-flat-tower/REPORT.md` section 15).
- The plan says "stays as it is". These fails send it to rewrite.

### F-117 · reorganize

- Settled, claim 2, "no test runs an arrow-typed variable" (map section 8): the claim rests on probes, not tests. `P12Arrow`, `P15LocalArrow` and `P16LocalArrowTask` print `f(1) = 3` after the change (`repair-r1-atomic-static/REPORT.md`, "The recorded failure"). By grep, no compiled test declares a mutable variable of arrow type. The evidence is "observed in probes, not kept".
- A worker's choice not marked: the cell's type `fortress.AnyType.Any` was the worker's pick of three alternatives ("I took (a)", `repair-r1-atomic-static/REPORT.md`, "1. The cell's payload type is the language's top type, not `FValue`"). The entry states it as a property. No `deliberate` row holds it.
- Takes F-414's claim 3 (`var m: (Wide, ZZ32)`, test `TupleLocalVarCompiled`, report `rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"). There a tuple-typed cell's value is cast to the boxed tuple class on reading (`VarCodeGen`, `castCellValue`; R-396). The opening must name tuple types beside arrow types.

### F-373 · reword

- Settled, claim 10 against the skill (map section 8): no conflict. `compiler.md:151` speaks of R-1041, an exit after its label block has completed, which a `catch` of `LabelException` takes under walk. F-373's claim 10 is R-1040, an exit inside a `try`: walk offers it to the `catch` clauses as `LabelException`, an `UncheckedException`, so a `catch` of `Exception` takes it (R-1040's notes).
- Consistency fails, claim 8: "Three of the compiled answers were chosen as the path was built, and the curator has not decided them; walk answers each otherwise: ... whether a `catch` of `Exception` takes an exit, compiled no (R-1040)". R-1040 is NEGATIVE-VERIFIED, class "implementation gap (walk)". Its notes say "The specification names no `LabelException`: an exit completes abruptly until its label takes it". So the compiled answer is the specification's, and walk is the gap. Only R-1041 and R-1042 are CONTESTED (map section 8: named without saying so). The claim must be corrected to two undecided answers and one walk defect.
- Status words: "and the curator has not decided them". The contested rows' behaviour stays as limits with their rows, without words that wait for the curator.
- Restates a row: "a program binds the numeral to a typed variable first" is R-340's workaround ("bind it first").
- A closed row: "and R-81 is fixed". The property (`Indexed.indexOf` compiles in its own form) stays without the number.

### F-374 · reorganize (split: claims 7 and 8 to F-351, tests and report copied)

- Status words: "The batch's planner chose the cell as a default, and the curator has not decided it." The choice is marked with its record. The waiting goes.
- Map and rules, claim 11 (fate stays, by the map's note): R-112's notes hold it word for word ("The one library declares one, `Lazy` (`Library/Lazy.fss:18`)"), with a line number. Claim 10's cause, "since `SEQV` compares the cells by identity", is also R-112's ("`SEQV` compares cells by identity"). Both become a pointer to R-112 with a few words. The bare verdict (`V(1) === V(1)` is `false`, R-112) stays.
- Checked and sound: R-641 and R-322 agree, and the three tests exist.

### F-401 · reword

- Line numbers: "`runtimeSystem/BaseTask.java:303-309`", "`interpreter/evaluator/tasks/FortressTaskRunner.java:133-141`", "`interpreter/evaluator/Evaluator.java:229-231`", "`Specification/basic/expressions/atomic.tex:59-63`". Each becomes `BaseTask.leaveTransaction`, `FortressTaskRunner.doItOnce`, the evaluator's `tryatomic` case, and the section "Atomic Expressions".
- Settled, R-1041 CONTESTED (map section 8): consistent. R-1041's notes say "Such an exit commits the `atomic` blocks it leaves, on both paths". What is contested is whether a program may catch such an exit. The entry's claim 5 stays as a limit with its row.
- The four tests exist.

### F-179 · keep

- Every check passes. Walk's tasks and transactions are its own (`interpreter/evaluator/tasks/BaseTask.java`, `interpreter/evaluator/transactions/`), beside `runtimeSystem/BaseTask.java` and `Transaction.java`. R-302 (FIXED) is the entry's evidence, so its number stays: its fix, the guarded debug string of `inATransaction`, is in `runtimeSystem` only (`53362cb88`). The plan says "stays as it is". The opening names both folders. The entry holds no line number and restates no row, and no claim comes to it or leaves it.

## Investigate questions

1. F-58: on today's `main`, under `FORTRESS_LIBRARY=one`, does `compile-ladder/plan-31/probes/model-closure/run.sh check` still give C4 42 distinct sites of its own (31, 3, 8, 0 by file), 23 of them the `Index` bound? It needs one run of the probe and nothing else.
