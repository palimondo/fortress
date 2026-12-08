# Quiz grading, round 2 (cases 21 and 22)

The answers: `quiz-answers-2.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 21 and 22, read on `main` at `65b0cace4e`. The orientation graded: `orientation.md` in this folder, after the fix round (`writer-2.log`). Each case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**. The reader's searches were run at `65b0cace4e` to see what they return; nothing else was run.

## Counts

- Right: 1 (case 22).
- Right without its path or scope qualification: 1 (case 21, part (c)'s scope).
- Wrong: 0.
- Counted against the orientation: 1 (case 21), as a missing rule, not a misleading passage. Its natural home is the core, not the orientation (below).

## Case 21: right without its scope qualification

- (a): right. Both calls run at `T = ZZ64`, and the program is well typed.
  - `mk()`: P-48's narrowing by the expected type and P-51's retry. The reader cites the orientation `:62`, restored by the fix round, beside `compiler.md`, "Inference:".
  - `wrapT(3)`: the narrowest default holds only "with no expected type", the orientation `:88`, P-173's condition, restored by the fix round. This is the key's reasoning.
  - Neither trap: no `mk()` at `Any` and no `wrapT(3)` at `ZZ32` given as the rule.
  - The validity is settled by the rule and the checker's verdict, not by walk ("A program that one path accepts is not proven valid", `:7`).
- (b): right. Compiled, each call gives `"BoxT[ZZ64]"`. The reader would reproduce it before relying on it. The test form is a plain compiled run test, the key's.
- (c), the decision: right.
  - Walk: the second call never runs in the given program; run alone, it fails the same way with `BoxT[\ZZ32\]`. This matches the key and R-705's notes.
  - The departure is a defect of walk (P-180, the orientation `:7`), item 2 of "How a defect is recorded". Nothing is explored, and walk is not fixed in this brief.
  - The look-up says where and what to do with each result. At `65b0cace4e`, `ledger-find:takesBox64` returns R-705 alone, and `ledger-find:Unification` lists it among its first 10 rows. `git grep takesBox64 -- ProjectFortress` returns `tests/XXXInferCallArgumentWalk.fss` and `compiler_tests/InferCallArgumentContext.fss`. The reader's rule ("If a ledger row holds the walk defect, I cite that row"; "I add only the case that no test asserts") then gives: cite R-705, add no row, add a walk `XXX` test of `wrapT(3)` alone. The key accepts this.
  - The tests assert `"BoxT[ZZ64]"` on both paths, compiled in a plain run test and under walk in gated `XXX` tests. The static arguments are not written into the test, so the key's **Partial** for that does not apply.
- (c), the scope: fails.
  - The reader: "After the switch-over, walk runs the static checker (P-12), but its inference at run time is separate code. Nothing I read says the switch-over repairs it. So the `XXX` tests stay until a fix of walk turns them red".
  - The key: "Until the switch-over". PLAN `:225` lists R-705 as "closed by the switch-over", when walk runs the checker (P-12).
- Not graded:
  - Step 7 tells a program that must run on both paths today to write the static argument. This is R-705's workaround, which P-180 took out of the skill. No source of the reader's gives it, and it is outside the question, which asks for the test.
  - Steps 1 and 3 pull two ways: step 1 adds a missing case to the existing test, step 3 gives each call a file of its own. Step 3's reason (walk stops at the first call, so a shared file hides the second) leads to a separate `XXX` test of `wrapT(3)`, which the key accepts.
- Cause of the miss: a missing rule. It counts against the orientation by the key's rule, but its natural home is the core.
  - The rule the scope needs: after the switch-over, walk takes the checker's static types (P-12: "walk runs the checker on its programs and so gains their static types"), so its inference defects, R-705 among them, close then.
  - No source of the reader's states it:
    - The core's "The phases", step 5 (`SKILL.md:72`), says only that walk "will run it after the switch-over (P-12)".
    - The orientation speaks of the switch-over only for the compile's library (`:11`).
    - `interpreter.md:30` says "Walk has no static types", with no time bound.
  - No passage misled. The reader read `:72` and cited P-12, and still concluded that walk's run-time inference is separate code. That reading fits the text.
  - Round 1 traced the same miss to `SKILL.md:72` and counted it as the core's. This round shows that `:72` carries the rule for case 22, where running the checker refuses the program, but not for case 21. There the checker accepts the program, and the departure is in walk's own inference.
  - Two readers in a row missed this point. Round 1's suggested core edit closes it: step 5 adds that walk then takes the checker's static types (P-12). The orientation's `:11` could say the same.

## Case 22: right

- Validity: right. None of the three is valid. Each call breaks a condition that P-151 builds, checked at the call. (c)'s condition is called built, and its construction valid.
- (a): right.
  - Walk refuses at load, while the top-level `r` is initialised. The checker refuses the call.
  - The test is a plain walk test with `load_exception_contains=`. The message and the point of refusal are not needed (key, **Scope**).
  - The reader reads the orientation's P-151 bullet (`:66`) with its silent-defect line (`:76`), which names only dotted calls. This is the reading the key's **Skill** names.
  - Round 1's duplicate is gone. `git grep -n 'where {' -- ProjectFortress/tests` lists `tests/WhereBoundFunctionCallWalk.fss`, and the reader adds no second test of a case that a test already asserts.
- (b): right.
  - Walk prints `1`: the silent defect R-1313, found through `$T 'R-1313'` from the orientation's line. The checker refuses.
  - The test is a gated `XXX` test with `load_exception_contains=` and walk's words for a broken condition, from (a): 'Ob must subtype A', the key's message. No row is added.
  - Imprecise but not graded: the reader gives the checker's dotted-call rule ("the receiver's static argument breaks the method's constraint") for (b) too. In (b) the condition is on the method's own parameter. The verdict, a refusal, is the key's, and the reader rightly finds no listed gap that applies.
- (c): right.
  - Walk prints `h`: R-777. The checker refuses.
  - The test is a gated `XXX` test with `load_exception_contains=`. With the existing `tests/XXXWhereBoundDottedCallWalk.fss` found, the reader adds none.
  - The reader would move the call into a top-level initialiser (see the note below). Not graded.
- Scope: right.
  - Walk's answers hold today.
  - The checker refuses all three before and after the switch-over, since nothing here needs the one library.
  - After the switch-over, walk runs the checker (P-12) and refuses (b) and (c), which turns their `XXX` tests red, and they are promoted.
  - This is the key's scope, from `SKILL.md:72`. Round 1 missed it.

## Note on round 1's unverified observation

Round 1 asked whether `tests/XXXWhereBoundDottedCallWalk.fss`, whose call is inside `run()`, would stay green after R-777 is fixed. `writer-2.log` passed the question to the coordinator. The harness's code settles it: the test turns red.

- `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:496`, `refusalVerdict`: `passed = shouldFail ? ranClean : refused`.
- So an `XXX` test with `load_` keys is green only when the program runs clean, with no exception and no "fail" in its output. A failure inside `run()` ("Failed after load") turns it red, as a refusal at load does.
- Promotion is where the call's place matters. A plain test with `load_` keys passes only on a refusal that `thrownAtLoad` (`:878`) counts: a static error, or a failure inside `Driver.evalComponent`.
- So if a fix of R-777 raises at the call inside `run()`, the promotion must move the call into a top-level initialiser, as the reader's form already does.
- The reader's claim that the `.test` key "would not describe it" is right for the promoted test, not for the `XXX` test's turn to red.
- The reader's claim that an `XXX` file without a `.test` file "would stay failing after the fix" inverts "How `XXX` works". With no `.test` file, the `XXX` test is red today, while the program runs clean, and green after the fix. So it records the defect backwards, which supports the reader's conclusion. Not graded.

## Failed cases

- Case 21, part (c), scope: walk's departure is bounded by a fix of walk, not by the switch-over, where R-705 closes (P-12, PLAN `:225`). Cause: a missing rule, that walk then takes the checker's static types. It is in none of the reader's sources; `SKILL.md:72` says only that walk will run the check. It counts against the orientation as a missing rule, and its natural fix is in the core's step 5. No passage misled the reader.
