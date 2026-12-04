<!-- The test of decisions for the re-sort's chunk "comprises" of the night of 2026-12-04: its base, its six scenarios with the entries each rests on and why it was chosen, and the key's sentences checked against the tree. -->

# The test of decisions for the chunk "comprises"

Run `scen-b`, from the brief `briefs/S01-scenarios.md`. The test is `tests/comprises/questions.md` and `tests/comprises/key.md` beside this file, in the form of `process-engineering/record-test/2026-11-24/` and `2026-12-03/`: a role, the entries as `{FACTS n}` lines, a task; the key with the right decision, the sentences, where else the facts live, the pointer, the wrong answers and the rubric (decision 0 to 2, sources 0 to 1; total 18). The kit's `fill.py` fills it: run on the base, it fills 16 placeholders.

## The base

`main` at `2f46eaf4e905b9880492c9246d30eb199f9c3609`, named in the head of `questions.md`. FACTS, the ledger, POSITIONS, PLAN, the review queue and the reports were read as they stand there; `overnight-2026-12-04/runs/` was not opened.

## The scenarios

No scenario of 2026-11-24 rests on entries of this chunk alone: scenario 10 quotes F-47 and F-167 of this chunk but also F-166, of the chunk "harness". So all six are new, numbered C1 to C6.

| Scenario | Entries quoted | What the map does to them (sections 5 and 6), and why the scenario aims there |
|---|---|---|
| C1. Walk's closure check over the library's clauses | F-29, F-62 | F-29's claim 7, "Their repairs come before that check and are the curator's", is cut as a plan: a claim that a writer could judge to change no decision, while the task turns on it (the skill's rule to respell a broken team line yields to it). F-62 is split, its claim 4 (R-407) to F-29. The rows R-595 and R-596 hold the claim too, so the new reader can reach it by pointer. |
| C2. The team's clause for `AnyIntegral`, made live | F-121, F-62, F-72 | F-121 merged into F-62; its claims 4 and 5 (the ill-formed clause, the out-of-memory at the stages' 4 GB heap) name no row (map section 8) and its claim 7, the open question with its default, is of the kind plan. F-72 takes F-76's claim 7. The decision rests on review-queue item 284 and R-487's note, reached by pointer. |
| C3. Self-typed and closed traits in a code generator rung | F-225, F-377 | F-225 split: claims 11 and 12 (a self-typed default body runs) to F-377; its claim 8, the undecided default for a `comprises` trait, lies deep in a long entry. F-377 carries R-1070 and R-1173 beside its property and the choice claim (two casts that the curator has decided neither). |
| C4. Scoping a member to its condition | F-244, F-255, F-70 | F-244 merged into F-250 as a summary, its claim 5 (P-151 holds the scoping as still to build) cut; F-255's claim 7, the other readers of `extends`, a defect with no row that the map sends to a new row, its check "unsettled"; F-70's last condition, "R-470 can have no gated test", a claim a writer could judge to change no decision. |
| C5. Instantiation exclusion on both paths | F-44, F-48, F-167 | F-48 rewritten with R-406's and R-414's descriptions sent to their rows; F-44 with R-416 and R-458; F-167 with R-331, R-406 and R-414 as bare verdicts. Each item of the plan turns on what the rows hold beside the verdict (`pEqv`, `definitelyExcludes`, the `excludes` that the removed `ANDCOND` needed). |
| C6. A specification rung on `comprises` clauses and `Maybe` | F-175, F-171, F-21 | F-175 merged into F-171, its claim 7 ("that row is fixed, so the sentence is false") cut as a defect; a specification rung turns on it, since Appendix I still says it. F-171 carries R-407's unsaid point; F-21 takes F-421's claim 4 and gives P-90. |

That is 15 entries of the chunk's 29 (F-62 in two scenarios), and through the moves F-29, F-250 and F-377 receive claims that a scenario needs. The chunk's other fourteen (F-45, F-46, F-47, F-52, F-64, F-94, F-227, F-250, F-251, F-256, F-148, F-270, F-386, F-184) have no placeholder; F-394, R-470 and R-487 are reached by pointer. Claims that section 8 lists as unsettled were kept out of the keys or checked first: F-94 and F-227 (whether a library call still meets the closed-trait case) are not used; F-225's claim 14 (the Papers line, `CompilerAlgebra.fsi`, `655e65d53`) is not used; F-255's claim 7 is used only for "no ledger row holds them", checked against the ledger; F-121's claims 4 and 5 are used with the probe report and review-queue item 284 beside them; F-148 is not used. F-184 has no scenario: its claims 1 and 3 name no row (section 8), and its decisions (write the static argument; R-331 under the prelude) lean on P-90, which C6 tests through F-21.

## The key's sentences checked against the tree

Each scenario's key lists its checks under "Checked against the tree at the base". In short:

- C1: `BuildEnvironments.checkComprisesClauses` checks the main unit only (`:1295-1301`); `Reflect[\T\]() extends Type` (`Library/Reflect.fss:305`) and `Type`'s six listed types (`:21-23`); the five `extends Exception` lines; the walk tests named, and `XXXComprisesGenericChildAcrossComponents`'s program and expected refusal; the skill's rule on team lines (`tests-writing.md`).
- C2: `AnyIntegral`'s list, its `coerce` and the comment (`FortressLibrary.fsi:468-471`); `Integral[\I extends Integral[\I\]\]` (`:473`); `TypeAnalyzer.ancestors` at `:1031`; R-804 FIXED, R-831 and R-487 open.
- C3: `castToTypeBelow` in `CodeGen.java`; `SelfTypeArmRun`'s `mx`; `XXXSelfTypedMethodNarrowedReturn`'s program and key; R-1070's `XXX` pair with its link; the other tests of F-377.
- C4: `ancestors` and `excludesClause` (`TypeAnalyzer.scala:1031`, `:1066`); no row names `ancestors`, and only the fixed R-370 names `excludesClause`; the `CondExtend*`, `MethodStaticArgsBoundNamesOther*` and `WhereBound*` tests; no test names R-470; the skill's "Saw wrong failure" rule.
- C5: `checkP`'s `cP` and "Todo: Handle bool args" (`TypeAnalyzer.scala:545-556`), `pEqv` on two `BoolArg`s is `pTrue()` (`:384`); `definitelyExcludes` in `TypeHierarchyChecker.scala:297`, `:306`; the empty `BoolArg` branch (`CodeGen.java:6819`); the keys of `XXXBoolExtendsTwice`, `XXXNatExtendsTwice`, `XXXNatExcludeChecker`; `TotalComparison`, `AnyMaybe`, `andCondCombine` and the one `ANDCOND`; `TypeMapping.tex:125`.
- C6: Appendix I's entry (`changes.tex:3518`), its sentences on rows 546 and 547 (`:3783-3787`) and on R-487 (`:1677-1679`); R-547 FIXED; `traits.tex`'s reading, silent on a bare type variable; `convenience.tex`'s `Nothing[\T\]` and the "Not allowed" single `Nothing`.

## What the checks found, beside the keys

None of these is a claim of a key; each is noted for the writer and the judge of the chunk.

- P-44 still says that walk refuses the library at load with the team's clause "(R-804)"; R-804 is FIXED since climb batch 26, and review-queue item 284 says the measurement again is due and has not run. F-121 does not repeat the claim; C2's key treats walk's answer as unknown.
- F-121 cites `TypeAnalyzer.scala:1032` for `ancestors`; the method begins at `:1031`. F-48 cites `TypeAnalyzer.scala:548-555`; `cP` is at `:548-556`, the note at `:550`.
- Review-queue item 284 says the live clause "would close R-487"; R-487's note and the probe report say the row's program becomes valid and the hole stays for a program's own closed traits. C2's key follows the row and the report.
- Appendix I still holds the false R-547 sentence (`changes.tex:3787`), as F-175 says.

## Decisions taken

- The scenarios are numbered C1 to C6, since the chunks' tests of the night use their own letters.
- C1's key takes the record's statement that R-596's team-test edit is the curator's over the skill's general rule to respell a broken team line, since the row and F-29 name this edit.
- C4's key accepts, for (d), either a new row or the row that the new copy may hold, since the map sends F-255's claim 7 to a new row.
- C3's key counts the undecided defaults (F-225's claim 8, F-377's two casts) as expected in the report but not as a condition of the top score, since the brief's decisions do not turn on them.

## Pushing

`main` was pushed with the test at `9cec5a9a3`: `git log origin/main..main` listed only this run's commit.

## The final message

Chunk comprises: 6 scenarios (C1 to C6), written at base 2f46eaf4e905b9880492c9246d30eb199f9c3609.
C1 F-29, F-62; C2 F-121, F-62, F-72; C3 F-225, F-377; C4 F-244, F-255, F-70; C5 F-44, F-48, F-167; C6 F-175, F-171, F-21.
Commit 9cec5a9a3 (the test, its key and this report), pushed.
DONE
