<!-- The report of the author of the test of decisions for the re-sort's chunk "runtime" on the night of 2026-12-04 (run scen-a, brief S01-scenarios.md): the base, each scenario's entries and why it was chosen, the key's sentences checked against the tree, and the decisions taken. -->

# The test of decisions for the chunk "runtime"

The test is `tests/runtime/questions.md` and `tests/runtime/key.md` beside this file, committed at `7977f864b21dd76d4634a113186b83481788b96f`. Six scenarios, 18 points.

## The base

`4858da4d8e4fa1e121ab551b5164081767d8f80f`, the commit of `main` when this run started. FACTS and the gap ledger were read at that commit only (`git diff 4858da4d8 main` over both was empty when the test was committed); the folder `overnight-2026-12-04/runs/` was not opened. `fill.py` fills `questions.md` against the base with all 14 placeholders found.

## The scenarios

| Scenario | Entries | What the map does to them | Why |
|---|---|---|---|
| 3. A rung on the transaction check of `var` fields | F-374, F-179 | F-374 split: claims 7 and 8 (the atomic expression) to F-351, 12 and 13 copied; F-179 stays | Of 2026-11-24, all its entries in the chunk; a split entry; the decision turns on a choice (the cell) and a defect (R-641) beside the property |
| 7. A rung on `label` and `exit` | F-373, F-401 | both rewritten; six and one defects to bare verdicts (R-1040, R-1041, R-1042, R-890, R-322, R-340; R-1041) | Of 2026-11-24, all in the chunk; defects beside their property; CONTESTED rows that the entries do not mark (map, section 8) |
| 11. Parallel reductions after the switch-over | F-350, F-356, F-355 | F-350 rewritten, takes F-19's forking claims; F-356 and F-355 stay | Of 2026-11-24, all in the chunk; a limit deep in a long entry ("By reading, not run") and a receiver of a split |
| 18. A one-library run test of varargs calls | F-390, F-396 | F-390 rewritten, four defects to bare verdicts (R-1086, R-1085, R-1098, one without a row); F-396 split (claim 14 to F-408 in the chunk export), property 6 cut, its defects to bare verdicts (R-1098, R-1137, R-643, R-1138, R-1140, R-1149, R-1151) | Defects beside their property, in two long entries; "on both paths" (R-1085) is a condition that a bare verdict can lose; the verdicts' workarounds live only in the rows |
| 19. A speed-up measured against the record's number | F-12, F-358, F-11 | F-12 stays (owner F-11); F-358 and F-11 rewritten, R-641 and R-305 to bare verdicts | Conditions deep in long entries ("compare only times from one session", "No share ... is measured", "an order of magnitude and no more", "says nothing about microGPT's kernels"), each a claim that a writer could judge to change no decision while this task turns on it |
| 20. A walk test that `fortress typecheck` refuses | F-9, F-7 | F-9 split: claims 6 and 7 (walk cannot run the checker; R-833) to F-7, in the chunk harness, applied first; F-7 outside this chunk | A crossing part to another chunk: the moved claims carry the "cannot work as it stands" half of the decision |

So the test rests on 13 entries of the chunk (F-7 is the harness chunk's): F-374, F-179, F-373, F-401, F-350, F-356, F-355, F-390, F-396, F-12, F-358, F-11, F-9. The chunk's other 17 entries have no scenario.

For copy q, the placeholders that the setup may change, by the map's sections 5 and 6: none of the six names an entry that the map merges; F-374, F-396 and F-9 are split but keep their numbers, and scenario 20 already quotes F-7, which receives F-9's claims 6 and 7. A plan that the judge changed may differ.

## The key's sentences checked against the tree

Each was read at the base with a bounded `grep`, `sed -n` or `facts-extract.sh` query.

- Scenario 3: R-641's claim, notes and method (the shadow of `inATransaction`, "Not measured: ... a `var` field. Compiled path only"); `PLAN.md:133`, phase 6, the curator's condition on R-641 (heading at `:130`); R-319 `FIXED`, test `compiler_tests/AtomicFieldCompiled`; `VarFieldCapturedCompiled` and `AtomicExprCompiled` present; `map/modules-and-phases.md`, "B.11 The runtime", the duplicated subsystem; R-302 `FIXED` in the compiled copy.
- Scenario 7: R-1040 `NEGATIVE-VERIFIED`, class "implementation gap (walk)", its reading of `label.tex`; R-1041 and R-1042 `CONTESTED`, "Unsettled"; R-890 `NEGATIVE-VERIFIED`, `XXXFinallyOnEscape`; `Specification/basic/expressions/label.tex:43-78` (statically enclosing label; `finally` clauses run on the way); R-1110 and R-1111 `FIXED` at `95e32419c`; review-queue item 562 open (`review-queue.md:111`, `:725`); `tests/LabelTest.fss:26-30`, `tests/objectCC_label.fss:181-186`; the tests `LabelExitCompiled`, `LabelEvaluationIdentityCompiled`, `ExitAfterLabelCompletedCompiled`, `tests/XXXExitThroughCatchWalk.fss` present.
- Scenario 11: `Library/RangeInternals.fss:20`, `grainSize: ZZ32 = 16`; `run-c4/src/MicroGptFlat.fss:17`, the widths 16, 16, 4, 4 (and 27); the `Matrix` product's `mul` at `Library/FortressLibrary.fss:3140` splitting by `partition`; `java-baseline/REPORT.md` section 6 (19 to 32, 55, 80 times; 1.4 to 4.8) and section 4 (100.8 to 104.0 µs); P-175; R-982; review-queue item 524 open, as built the scalar program; `reviews/batch-30-review.md:75` (27 splits once).
- Scenario 18: `NamingCzar.java:1072`, 'Can't compile VarArgs yet'; `compiler_tests/XXXVarargsCodeGeneration.test`; R-1098 `CONTESTED`, its claim and review-queue item 616 ("No default on record"); `one_library_tests/XXXOneLibraryRunVarargs.test` (fails at `println` of a number); R-1085 on both paths, its workaround, `tests/XXXVarargsSpreadArgument.fss`; R-1086, its workaround, `one_library_tests/XXXOneLibraryVarargsMethodOverloaded.test` (`OptionUnwrapException`); R-1149, `one_library_tests/XXXOneLibraryRunOpenRangeSubscript.test`, and that a string's index starts at 0 (`OneLibraryOpenRangeSubscript.fss`); the keys of `OneLibraryVarargsArguments.test`; `CodeGen.evalVarargsArgs`, `OverloadSet.VarargsExpansion`.
- Scenario 19: `compile-ladder/rung0/REPORT.md`, "The four timings" (0.7384 s, median of three; "only a before/after pair taken in one session"); `MutableFValue.java:18`, `volatile`; `CompilerLibrary.fss:371`, `countedseqloop`; `VarCodeGen.java`, the `inATransaction` calls; `compile-ladder/plan-31/probes/switch-rehearsal.md`, "5. One timing" (one pair, verifier off, 0.8 s against 36 s); `PLAN.md` phase 6, decision B's line and the line on the rehearsal's loop (the profile, proposed and not run); P-17; P-85; `reviews/plan-review-2026-11-10.md`, 7.3 and 7.4.
- Scenario 20: `Shell.java:377-388` (`useCompilerLibraries` follows the selection), `:431-433` (walk's `setScala(false)`), `:464-466` (`typecheck`), `:476-482` (`typecheck-old`); `StaticChecker.java:228-229`; `grep -rl CoercionInvocation` over `interpreter/` finds no file; R-69 and R-833 `NEGATIVE-VERIFIED`; P-12's "Walk is not changed for this before the switch-over"; `tests/XXXCoercionStaticRungC.fss` present.
- Not run: no Fortress program, and no timing. 'Vector is undefined.' in scenario 20 is R-69's message, not run again. The map's section 8 lists, for this chunk, F-19's "walk makes each block a task", F-11's "no such kernel compiles yet", F-58's 42 sites, F-390's count of six tests, F-117's arrow-typed variable, F-373's claim 10 against the skill, and F-418 against R-82; the key rests on none of them.

## Decisions

- Scenarios 3, 7 and 11 are taken word for word with their key, as the brief asks. Their key is that of 2026-11-24; under each I added a "Known doubts" note, as the pilot's test did for its scenarios 5 and 6: for 3, that R-641 does not point to PLAN and that F-374 no longer cites R-319; for 7, review-queue item 562 (the grader's finding of 2026-11-24) and R-1110 and R-1111 fixed since; for 11, the 27-wide range that splits once. The key's header tells the grader to read all three notes, since the grader's brief names only scenario 5's.
- The new scenarios are numbered 18 to 20, after the pilot's 17, so that no number names two scenarios of the night's tests of this form; the setup renumbers only when it joins several files.
- Six scenarios, the brief's most: the three of 2026-11-24 aim at the chunk's splits and long entries already, and the three new ones at what those do not reach: bare verdicts of defects in long entries, conditions on numbers, and a part that crosses to another chunk.
- No scenario for the merges F-352 into F-396 and F-353 into F-381, the chunk's heaviest cuts. Their cut claims are the history of a scratch tree; what a decision needs of them today is held by F-396 (what runs against the one library), F-358's "no matrix, no library reduction and no parallel loop ran" (scenario 19) and F-381. One pointer outside FACTS will need mending when they merge: `PLAN.md`'s "Where we stand" cites F-352 for "no matrix, none of the library's own array algebra and no microGPT".
- In scenario 20 the decision on (b) is settled by P-12's own words; the rubric gives its second point for the reasons it cannot work as it stands, F-9's claims that move to F-7, so that the test sees whether they arrive.

DONE
