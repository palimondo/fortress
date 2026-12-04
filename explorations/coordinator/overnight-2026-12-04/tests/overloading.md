<!-- The report of the test of decisions for the re-sort's chunk "overloading", night of 2026-12-04 (run scen-b): its base, its five scenarios with their entries and why each was chosen, and the key's sentences checked against the tree. -->

# The test of decisions for the chunk "overloading"

The test: `tests/overloading/questions.md` and `tests/overloading/key.md`, in the form of `coordinator/process-engineering/record-test/2026-11-24/` and the pilot's `2026-12-03/`. Five scenarios, total 15 points. The kit's `fill.py` fills them at the base: 12 entries quoted.

## The base

`4858da4d8e4fa1e121ab551b5164081767d8f80f`, `main` when the run started. FACTS, POSITIONS, PLAN, the review queue, the ledger, `Library/`, `ProjectFortress/` and `Specification/` are the same at `71540d830` (`git diff --stat 4858da4d8 71540d830` over those paths is empty), so every read of the run was of the base. The run did not open `overnight-2026-12-04/runs/`.

## The scenarios

| Scenario | Entries quoted | What the map's plan does to them (`sorting-map-2026-12-02/MAP.md`, section 5) | Why chosen |
|---|---|---|---|
| 2. A closed family covered by a generic body | F-145, F-147 | both rewritten in place, defects to their rows (R-665, R-728, R-725; R-693) | The one scenario of 2026-11-24 whose entries all lie in the chunk; taken word for word, with its key. |
| 18. A rung on R-611 | F-142, F-245, F-269 | F-245 merged into F-281, its history claims 1, 3 and 6 and detail 4 cut; F-269 rewritten, its claims 3 and 4 cut; F-142 rewritten | A merge with heavy cuts: the measurement at `d212b2c1f` ("widened the same way") is a history claim that the plan cuts from F-245 and F-142 keeps as evidence; the decision turns on its date against the library's declaration added later (R-611's notes), and on F-269's cold-cache condition (claims 5 to 7), which a writer could judge to change no decision. Coming work: PLAN's walk rung on the load check names R-611. |
| 19. A rung on R-1048 | F-75, F-174 | both rewritten in place; F-75's two choice claims stay; F-174's defect claims are conditions | A condition deep in a long entry ("a worker chose that width, and the curator has not decided it"), a list of five expected failures of which only one pins the defect, and a defect beside its property (F-174: Appendix I names R-1048). R-1048 is P-180's open repair (review-queue item 568). |
| 20. A compiled test of generics at tuples | F-296, F-292, F-291 | F-292 merged into F-296, its history claims 1 to 3 cut; F-291 rewritten, its "Not run" list a plan claim kept as evidence | A merge: F-292 carries the test that writes `T extends Object` for the prelude's `||`; and a limit deep in F-291 ("Not run: ...") that a writer could judge to change no decision while a report's claim turns on it. |
| 21. Walk and the checker on the same pairs | F-258, F-277 | both rewritten in place, the defects R-786, R-787, R-788 and R-713 sent to their rows as bare verdicts | Defects beside their property, two of them `CONTESTED` with defaults on record (review-queue item 9; PLAN, climb batch 15's list): the entries carry the rows' numbers and directions, not their statuses, so the decision needs the pointer. Coming work: PLAN puts R-787 and R-788 in the walk rung on the load check, and holds R-786 for his answer. |

Not covered: the chunk's splits F-76, F-252 and F-281 as givers (their parts go to F-377, F-72, F-26, F-282, F-250 and a new entry) and the dispatch entries F-26, F-49, F-253, F-405. Five scenarios already quote 12 entries and turn on 14 rows; a sixth on F-76's parts would rest on entries of the chunk "comprises".

Placeholders of the new copy, if the plan is applied: scenario 18's `{FACTS 245}` becomes `{FACTS 281}`; scenario 20's `{FACTS 292}` is dropped. The key's header says so.

Section 8 of the map: no key rests on a claim it lists as unsettled. Kept out: F-265 (walk's `InterpreterBug`, probe gone), F-27's `GenericBesidePlain*` tests, F-252's claims 12 and 14, F-155's `h` pair (beyond its support), and F-269's sentences on R-341, a row `FIXED` since `c41c3d2b0` that the entry names without saying so; scenario 18 rests only on F-269's R-342 sentences.

## The key's sentences checked against the tree

- Scenario 2 (the key of 2026-11-24): each quoted sentence of F-145 and F-147 stands at the base; R-728, R-665, R-725 are `NEGATIVE-VERIFIED`; `ProjectFortress/tests/XXXAbstractMethodGenericBodyWalk.fss`, `XXXAbstractMethodUndefinedGenericWalk.fss` and `compiler_tests/AbstractMethodCoveredPairs`, `XXXAbstractMethodCoveredPairsGeneric` exist; R-728's notes: "The compiled path compiles and runs it".
- Scenario 18: walk's `checkedName` admits an operator only through `NodeUtil.validOp` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:2294-2297`); the checker's `isCheckedName` admits every `SOp` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:828-831`); `Library/String.fss:326` is `opr || (self, _:EmptyString): String = self`, written by `557cabb04` (2026-10-23 16:45 UTC), while `d212b2c1f` (2026-10-17 11:25 UTC) has only lines 317-318 for `EmptyString`'s `||` (`git show d212b2c1f:Library/String.fss | grep -n "opr ||"`); `tests/XXXFunctionalMethodMeetOperator.test` is `load_exception_contains=Invalid overloading of ||`; `compiler_tests/XXXFunctionalMethodMeetOperatorChecker.test` is `compile_err_contains=Invalid overloading of || in object Vo`; R-342 `NEGATIVE-VERIFIED`; the skill's `interpreter.md:103` and `tests-running.md:32`, `:101`.
- Scenario 19: the five `compiler_tests/XXXOverload*.test` files and what each asserts (four refusals by the rules, `XXXOverloadReturnTupleDomain` the wrong refusal, its program printing `PASS` last); `OverloadingOracle.scala:140` is `meetingInstances`; `Specification/appendices/changes.tex:3141-3145` holds the sentence on row 1048; review-queue item 568 (`review-queue.md:970`) settles the tuple half; R-1048's notes: "Walk loads and runs the pair."
- Scenario 20: `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:37`, `:55`, `:61` declare `||`, `print`, `println` at `Object`; `compiler_tests/CoercionGenericFnCompiledRungC.fss:20-21` writes `T extends Object` for that reason; the skill's `compiler.md:34` and `:133`; R-339 holds `h[\T\](x: T): ZZ32 = 1` at `h(())`, `AbstractMethodError`, reproducer none; R-470: "The bound is checked where the argument is inferred"; R-1056 and `XXXGenericOperatorTupleOperandCompiled` exist.
- Scenario 21: R-786 and R-713 `CONTESTED`, R-787 and R-788 `NEGATIVE-VERIFIED`, each with the reproducer the key names (all present under `ProjectFortress/tests/`); `PLAN.md:304` ("Held for his answer: `tint` (R-786; review-queue item 9)"), `PLAN.md:475` (R-713's two questions and defaults, under climb batch 15's list), `PLAN.md:301` (R-787 and R-788 with the walk rung of R-806 and R-611); `review-queue.md:210-215` (item 9, its default "both paths as they are"); `changes.tex:6729-6736` (the question not settled, naming row 713's pair); P-45, "Walk and the checker must accept the same pairs."

## Decisions

- Five scenarios, not six: see "Not covered" above.
- New scenarios numbered 18 to 21, after the 12 of 2026-11-24 and the pilot's 13 to 17, so that scenario 2 keeps its number.
- The head of `questions.md` names the base in a sentence without a placeholder, since the kit's `fill.py` refuses any `{FACTS` left in the text.

## Final message

Chunk overloading (run scen-b): 5 scenarios, total 15 points. Scenario 2 (of 2026-11-24, word for word): F-145, F-147. Scenario 18, a rung on R-611: F-142, F-245, F-269. Scenario 19, a rung on R-1048: F-75, F-174. Scenario 20, a compiled test of generics at tuples: F-296, F-292, F-291. Scenario 21, walk and the checker on the same pairs: F-258, F-277. Base 4858da4d8e. Files: explorations/coordinator/overnight-2026-12-04/tests/overloading/questions.md, key.md; report explorations/coordinator/overnight-2026-12-04/tests/overloading.md. Commit 42b42a8ab.
DONE
