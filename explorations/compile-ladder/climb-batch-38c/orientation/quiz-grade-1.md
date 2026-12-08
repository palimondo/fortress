# Quiz grading, round 1 (cases 21 and 22)

The answers: `quiz-answers-1.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 21 and 22, read on `main` at `65b0cace4e`. The orientation graded: `orientation.md` in this folder. Each case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**.

## Counts

- Right: 0.
- Right without its path or scope qualification: 2 (cases 21 and 22).
- Wrong: 0.
- Counted against the orientation: 0.

## Case 21: right without its scope qualification

- (a): right. Both calls run at `T = ZZ64`, and the program is well typed. For `mk()`, the reader uses P-48's narrowing by the expected type and P-51's retry, from `compiler.md`, "The checker's gaps", "Inference:". For `wrapT(3)`, the reader reaches `ZZ64` by P-51's retry. The numeral's narrowest default, `ZZ32`, applies only to the call as written. The key gets the same result by P-173's condition: the narrowest default holds only where no expected type fixes `T`. The reader avoids both traps of the case: `mk()` at `Any` and `wrapT(3)` at `ZZ32` given as the rule. The scope is right: the checker's answer, on either library, unchanged by the switch-over. The key settles the one library by reading.
- (b): right. Compiled, each call gives `"BoxT[ZZ64]"`. Not graded: the advice to give the `typecase` only the `ZZ64` arm and `else` (R-1081). The key does not cover it.
- (c), the decision: right.
  - Under walk, the program stops at `mk()`, so the second call never runs. Run alone, `wrapT(3)` takes `ZZ32` and fails the same way, 'got arg BoxT[\ZZ32\]'. This matches the key.
  - Walk's failure is called a defect (P-180), not the rule. The rules settle the case, so it is item 2 of "How a defect is recorded". Nothing is explored, and no fix is made in this brief.
  - The look-up says where to look and what to do with each result. The searches would find the row: `ledger-find:Unification error` and `ledger-find:expected type` both return R-705 at `65b0cace4e`. `git grep takesBox64 -- ProjectFortress` returns `tests/XXXInferCallArgumentWalk.fss` and `compiler_tests/InferCallArgumentContext.fss`. The reader's rule is "If a row already holds walk's departure, cite it. If a test already asserts one of these calls, add the missing case to that test". On this record, that means citing R-705 and adding no row. It means no duplicate of the compiled test and a walk `XXX` assertion of `wrapT(3)`. The key accepts this.
  - The tests assert `"BoxT[ZZ64]"` on both paths: compiled, in a plain run test; under walk, in gated `XXX` tests. This is the key's test form. The reader does not write the static arguments into the test.
- (c), the scope: fails. The reader writes: "The switch-over does not change it: the switch-over moves the library, not walk's inference". The key's scope is "Until the switch-over". PLAN `:225` lists R-705 as "closed by the switch-over", when walk runs the checker (P-12). The reader treats walk's departure as lasting until walk's own inference is fixed, with no end at the switch-over.
- Minor, not graded:
  - Step 1 says to add a missing case to an existing test.
  - Step 2 says that one walk program would hide its second case, because walk stops at the first call.
  - Together, the two steps would put `wrapT(3)` into `XXXInferCallArgumentWalk.fss` behind `mk()`.
  - The key's answer is a separate new `XXX` test of `wrapT(3)`. That is the reader's own step 2.
- Cause of the miss: not the orientation's.
  - The rule is in the core. `SKILL.md` `:72`, "The phases", step 5: "Walk will run it after the switch-over (P-12)".
  - The reader instead took the core's switch-over paragraph (`:80`, the compiled path moving onto the interpreter's library) as the switch-over's whole content.
  - The orientation says nothing about walk at the switch-over, so no passage of it misled the reader. Its line `:11` speaks only of the compile's library until the switch-over, which is accurate.
  - A possible core edit: step 5 says only that walk will run the check. It does not say that walk then takes the checker's static types (P-12: "gains their static types"). So a reader can miss that walk's inference defects end there.
- Note for the orientation, not a failure: the right answer to (a) came from `compiler.md`, which this reader read whole. The orientation alone would have given the trap answer, as the key's **Skill** warns. Its P-48 sentence (`:62`) names no expected type. Its narrowest-default sentence (`:88`) lacks P-173's condition, "only where no expected type fixes it". No passage of the orientation names P-51. A walk or library worker who does not load `compiler.md` has no source for the instance `ZZ64`.

## Case 22: right without its scope qualification

- Validity: right. None of the three programs is valid. Each breaks a condition that P-151 builds, checked at the call.
- (a): right.
  - Walk refuses at load, because the failure comes in the top-level initialiser. The checker refuses the call.
  - The test is a plain test with `load_exception_contains=`, the key's form.
  - The reader reads the orientation's two passages together: P-151's "checked at the call", and a silent-defect line that names only dotted calls. The key's **Skill** names exactly this reading: "(a) rests on the orientation's two passages read together".
  - Not graded: the reader would write a new `tests/WhereConditionCallRefused.fss`. `tests/WhereBoundFunctionCallWalk.fss` already holds this program. The reader's searches cover only the rows of (b) and (c), so the duplicate would go unseen. The key's **Wrong** does not list a duplicate.
- (b): right.
  - Walk prints `1`: the silent defect R-1313. The checker refuses the call.
  - The test is a gated `XXX` test with `load_exception_contains=` and the refusal's message. The reader takes the message from the row's existing test or from (a), which gives 'Ob must subtype A', the key's message.
  - The reader cites the row and adds none, and searches `R-777` and `R-1313` first for an existing reproducer.
- (c): right.
  - Walk prints `h`: R-777. The checker refuses the call by the dotted-call candidate rule. The condition is called built.
  - The test is a gated `XXX` test with `load_exception_contains=`.
  - Not graded: the reader moves the call into a top-level initialiser. The existing `tests/XXXWhereBoundDottedCallWalk.fss` keeps it in `run()`. The reader's reason follows `tests-writing.md`, "Where a test goes, and how it passes": a failure in a top-level initialiser counts as a refusal. See the observation below.
- Scope: fails, on walk's switch-over bound.
  - The reader says the checker refuses all three, on either library, before and after the switch-over. That is right.
  - The reader bounds walk's departure on (b) and (c) only "until R-777 and R-1313 are fixed".
  - The key's scope is "Walk's answers hold until the switch-over, when walk runs the checker (P-12) and so refuses (b) and (c) too". It lists only the messages and the point of walk's refusal of (a) as not needed.
  - The bound the reader gives is not false, but the switch-over qualification is missing. The miss is the same as in case 21: the switch-over is read as a move of libraries.
- Cause of the miss: not the orientation's. The key's **Skill** places the rule in the core, "The phases" (`SKILL.md` `:72`: "Walk will run it after the switch-over (P-12)"). No orientation passage bears on it.
- The passages that served the reader:
  - orientation `:66` to `:76`: "Three `where` forms are built (P-151)" and the silent-defect line "walk runs a dotted call that breaks a method's condition (R-777, R-1313)";
  - `compiler.md`, "The checker's gaps", "A `where` clause's constraint:";
  - `tests-writing.md` `:45`.

## Observation outside the grading (unverified)

`tests/XXXWhereBoundDottedCallWalk.fss` calls `showIt()` inside `run()`, with `load_exception_contains=String must subtype Shows`. `tests-writing.md` `:45` counts as a refusal at load only a failure in the top-level initialisers or a static error before the run. A walk fix of R-777 that raises at the call would fail inside `run()`. If the harness does not count that failure as a refusal at load, this `XXX` test stays green after the fix and never turns red. The reader's form, a top-level `r: String = Holder[\String\]("s").showIt()`, avoids this. The other two tests already bind `r` at top level. Not run: the brief allows no change but this report.

## Failed cases

- Case 21, part (c), scope: "the switch-over does not change it", where R-705 closes at the switch-over (P-12, PLAN `:225`). The reader missed the core's "The phases" step 5. Not the orientation's.
- Case 22, scope: walk's departure on (b) and (c) is not bounded by the switch-over (P-12). Same cause, in the core. Not the orientation's.
