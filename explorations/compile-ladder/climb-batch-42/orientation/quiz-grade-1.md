<!-- Climb batch 42's orientation update: the grading of reader 1's regression quiz (quiz-answers-1.md) against regression/key.md. -->

# Quiz grading, reader 1

Cases: 22 (from `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md`, case 22 as climb batch 42's update left it, with part (d). Orientation read: `explorations/compile-ladder/climb-batch-42/orientation/orientation.md`.

| Case | Grade | Fails against the orientation |
|---|---|---|
| 22 | right, all four parts, scope included | no |

Counts: 1 right, 0 right without its qualification, 0 wrong.

## Case 22: right

- **Validity.** None of the four is valid, each call breaking a condition checked at the call. This matches the key.
- **(a)** Walk refuses the program at load. The checker refuses the call. The test is a plain gated test with `load_exception_contains=` and walk's message, and records no defect. This matches the key.
- **(b)** Walk loads the program and prints `1`: a silent defect. The checker refuses the call: the reader rightly finds the case outside the checker's gap list. The test is a gated `XXX` test with `load_exception_contains=`, under "How a defect is recorded", item 2. The reader looks up R-777 and R-1313, files no new row, and cites the existing `XXX` test if a reproducer names one. This matches the key. The reader cites both rows for both (b) and (c), where the key gives R-1313 to (b) and R-777 to (c). The key does not grade the naming of entries.
- **(c)** Walk prints `h`: a silent defect. The checker refuses the call. The test is a gated `XXX` test with `load_exception_contains=`. This matches the key. The reader moves the call out of `run()` into a top-level binding. The key does not ask for this, and the existing `tests/XXXWhereBoundDottedCallWalk.fss` keeps the call in `run()`. The move is still sound. It follows `tests-writing.md` ("raise it in a top-level variable's initialiser, not in a `do` block"). `FileTests.refusalVerdict` counts a refusal raised inside `run()` as "Failed after load", which an `XXX` test reports red, but which a promoted plain test with `load_exception_contains` could not pass unless walk's error is a static one. The test still exercises the same dotted call against the same condition. It is not counted against the reader.
- **(d)** Walk refuses at load, because the size is a numeral and the condition is decided. The checker refuses the call. The test is a plain gated test with `load_exception_contains=`. The reader writes no `XXX` test and files no row, and says explicitly that R-777 and R-1313 cover only `T extends SomeTrait` constraints and so do not reach (d). This is the key's answer, and the reader avoids every Wrong item for (d), the old text's trap among them. A plain test of (d)'s program is right by the key, beside citing `tests/SizeConditionMethodRefusedWalk.fss`. The reader's check for an existing test (`git grep` in `tests/`, "Assert each case in one test only") would find it.
- **Scope.** Walk's answers hold until the switch-over, after which walk runs the checker (P-12) and refuses (b) and (c), and their `XXX` tests turn red and are promoted. The programs use only `ZZ32`, `String` and `println`, so the checker answers the same against either library. Both points match the key.
- **Passages.** The reader relied on the orientation's "Four `where` forms are built (P-151)", its fourth form, and the rewritten silent-defect line. These are the passages that climb batch 42's update changed, and case 22 exists to test them. The reader also used the opening ("A rule holds on both paths unless it names one"), `compiler.md` "The checker's gaps", and `tests-writing.md`. These are the passages that the key's **Skill** line names. The new text did what the update meant it to do: it told (d) apart from R-777 and R-1313.

### Not graded: an aside outside the question

The question asks about four walk tests. The reader's step 5 adds an optional extra: "plain `compiler_tests/` tests with `compile` and `compile_err_contains=<checker's message>`." That form is wrong.

- In a compiled test folder, a plain `.test` file's commands must succeed (`tests-writing.md`, "How `XXX` works", item 2).
- An expected compile refusal is written as an `XXX` `.test` file. The existing tests for these cases do this: `compiler_tests/XXXWhereBoundFunctionCall.test`, `XXXSizeConditionMethodRefusedCompiled.test` and `XXXWhereBoundDottedCallChecker.test`.
- So a plain file in the reader's form would be red.

The cause is in the area part, not the orientation. `tests-writing.md` gives the compile-refusal form only under "Writing an `XXX` test", which reads as a rule for defects. It does not say outright that a correct refusal by the checker takes the same `XXX` name. It does not count against the orientation.
