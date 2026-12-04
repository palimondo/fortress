<!-- The report of the scenario author for the re-sort's chunk "classes" on the night of 2026-12-04: the base, the six scenarios with their entries and why each was chosen, the key's sentences checked against the tree, and the final message. -->

# The test of decisions for the chunk "classes"

Run scen-c, brief `briefs/S01-scenarios.md`. Files: `tests/classes/questions.md` and `tests/classes/key.md`.

## The base

`4858da4d8`, the commit of `main` when the work started, named in the head of `questions.md` and `key.md`. FACTS and the ledger were read through `facts-extract.sh` at that commit; before committing, `git diff 4858da4d8 origin/main` showed no change to `FACTS.md` or the ledger. `runs/` was not opened.

## The scenarios

None of the twelve scenarios of 2026-11-24 rests only on entries of this chunk, so all six are new. Each is aimed by the map (`sorting-map-2026-12-02/MAP.md`, sections 5, 6 and 8) at a place where a rewrite can lose a decision. Total: 18 points.

| Scenario | Entries | Why |
|---|---|---|
| 1. Model lines with superscripts, subscripts and tuple bindings | F-363, F-398, F-369 | Merges: F-398 into F-369, its math-item claims to F-363, and F-387 into F-363; F-363 is long and carries its conditions deep (`a[1]^2!`, R-1163; a selector after a superscript, no row); F-369's first-read rule (R-1011) decides line (f) |
| 2. `override` and getters in a parity rung | F-400, F-394, F-88 | F-400 split: its claim on an override of nothing, with R-1107 and R-1108, goes to F-88; F-394 and F-400 carry defects beside properties (R-1230, R-1108, R-1097, R-375, R-1109, R-1094); the pointer to R-1094's comprising case |
| 3. Type assumptions in a compiled test and its walk twin | F-325, F-391 | F-391 split: its claims on a call at an assumption, with R-1088, go to F-325; F-325 is long, its refused forms and walk's departures (R-818, R-919, R-922) deep in it |
| 4. Verifier refusals at the switch-over | F-393, F-378 | F-393's history sentence on R-1078 is cut by the map, while (c) turns on the repaired scope; F-378's defects are bare verdicts whose workarounds live in R-1054, R-1055, R-1056 |
| 5. A model component for the compiled path | F-181, F-320, F-368 | F-181 split (claim 8 to F-34, against the order) and claim 9 cut; the object's contract that neither path checks (R-781) is a condition deep in a long entry; workarounds in R-304 and R-1025 |
| 6. Four findings in a rung's report | F-22, F-23, F-416 | F-416 split three ways: its `dim` claims to F-182 and its rats-folder claim to F-100, both in the chunk "harness"; F-22's detail claim cut; F-23 a short entry whose claim a writer could judge to change no decision while (b) turns on it |

That is 16 of the chunk's 30 entries, and through the moves F-88, F-100, F-182 and F-387 more. Not covered: the curator's undecided defaults in F-372 and F-406, F-389's closure names, F-409's duplicate methods, F-414, F-226, F-233, F-267, F-338, F-362, F-392, F-399. The map's unsettled claims (section 8) are kept out of the keys: F-363's selector after a superscript is graded only as a syntax error to parenthesise, with no verdict on whether it is a defect; F-181's array comprehension (claim 8, R-50's scope), F-39's count of test files, F-267, F-320's claim 5 and F-391's `hasBodyInItsTrait` carry no decision. F-391's `hasBodyInItsTrait` was checked to exist (`CodeGen.java:1178`).

## The key's sentences checked against the tree

Each quoted sentence was matched against its entry's text at the base by a script (one quote elides with "..."). The properties of the tree that the keys rest on were read, bounded:

- Scenario 1: the two messages of a superscript after a call (`tests/SuperscriptAfterCallRefused.test`, `compiler_tests/XXXSuperscriptAfterCallRefusedCompiled.test`); `PrimaryItem` and `MathItem` in `parser/Expression.rats:380-400`, `:626-639` (no selector among the math items); `forTupleVarDeclPrePass` skips a wildcard (`CodeGen.java`, `isWildcard`); walk's tuple binding in `DesugarerVisitor.forVarDecl` and `tests/TopLevelTupleBindingOnceWalk.fss`; the tests of R-1163 and the parenthesised call exist.
- Scenario 2: `checkOverridesSomething` and its message (`OverloadingChecker.scala:763-789`); the two override walls' messages (`CodeGen.java:1211`, `:1215`); the tests `XXXOverrideNothingCompiled`, `XXXOverrideGenericMethodCompiled`, `XXXOverrideKeepsOtherOverloadsWalk`, `XXXSelfTypedMethodNarrowedReturn`, `SelfTypedGetterNarrowedReturn`.
- Scenario 3: `AsIfCallsCompiled.fss` (a bound assumption gives `who(n)` = `"Leaf"` compiled; all-assumed calls of functional and operator methods run) and `AsIfCallsWalk.fss`; the refusal message (`CodeGen.java:7227`) and `XXXAsIfPartialMethodCompiled`; `assumedReceiverCall`, `partiallyAssumedCall`, `hasBodyInItsTrait`; the `XXX` tests of R-1088, R-1217, R-922.
- Scenario 4: `forLocalVarDecl`'s scope comment and `BlockBindingScopeCompiled.fss` (`functionExpressionAfterArm` is scenario 4's form (c)); the two `REFUSED` lines in `compile-ladder/rung-label-local-verify/REPORT.md:113-114` and the count at `:164`; the `XXX` tests of R-1054, R-1055, R-1056; R-1078 FIXED.
- Scenario 5: the contract guard and message (`CodeGen.java:3543-3548`); `TypeDisambiguator.java:115`, `:140` drop a trait's and an object's contract; the local-function messages (`CodeGen.java:4110`, `:4114`); `compiler.md:42` (no array literal) and `:55-59`; `topLevelArray` from `LazilyEvaluatedCell.java:73` and `BuildEnvironments.java:794`; `WhereBoundFunctionCompiled.fss:12`; `XXXArrayLiteralAssigned.fss`; walk's `CallerViolation` in `DesugarerVisitor`. R-1151 (the checker refuses a numerals' literal at a number array type against the one library) was found on the way and added to scenario 5's key as a source, not as a requirement.
- Scenario 6: the message at `GraphRepository.java:417-418`; `Linker.whoIsImplementingMyAPI` (`linker/Linker.java:62-76`); `createSpan` (`parser/Fortress.rats:145-157`); `RatsUtil.getTempDir`'s shutdown hook (`syntax_abstractions/rats/RatsUtil.java:138-149`); `tests/DimWithoutDefaultWalk.fss` and `RatsTempDirJUTest.java` exist.

No key sentence was found false. Nothing was built or run.

## Decisions

- The scenarios are numbered 1 to 6 within this test, as each chunk's test is graded on its own.
- `questions.md` names the base in its header comment, which the readers of both copies see alike.
- Scenario 4's key grades form (c) as new (a regression or an uncovered site of the repaired R-1078), since the scenario says that the rung has not touched the code generator.

## The final message

classes: 6 scenarios, on F-363, F-398, F-369; F-400, F-394, F-88; F-325, F-391; F-393, F-378; F-181, F-320, F-368; F-22, F-23, F-416. Commit: the one that adds this file, `git log -1 --format=%h -- explorations/coordinator/overnight-2026-12-04/tests/classes.md`.
DONE
