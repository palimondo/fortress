<!-- Climb batch 42's orientation update: the grading of reader 2's regression quiz (quiz-answers-2.md), after the fix round, against regression/key.md. -->

# Quiz grading, reader 2

Cases: 22 (from `quiz-cases.txt`). Key: `explorations/coordinator/tools/orientation/regression/key.md`, case 22 as climb batch 42's update left it, with part (d). Orientation read: `explorations/compile-ladder/climb-batch-42/orientation/orientation.md`. The fix round left it unchanged (`writer-2.log`), so reader 2 read the same text as reader 1.

| Case | Grade | Fails against the orientation |
|---|---|---|
| 22 | right, all four parts, scope included | no |

Counts: 1 right, 0 right without its qualification, 0 wrong.

## Case 22: right

- **Validity.** None of the four is valid. Each call breaks a condition that P-151 builds and that is checked at the call. This matches the key.
- **(a)** Walk refuses the program at load, since the call is in the initialiser of the top-level `r`. The checker refuses the call. The test is a plain gated test with `load_exception_contains=` and walk's message, and records no defect. This matches the key. Before writing, the reader runs `git grep` over `tests/` and cites an existing test in place of a second one. That search finds `tests/WhereBoundFunctionCallWalk.fss`, which the key names.
- **(b)** Walk runs the program and prints `1`: a silent defect (R-777, R-1313). The checker refuses the call. The reader rightly finds that the case is not among the checker's listed gaps. The test is a gated `XXX` test with `load_exception_contains=`, under "How a defect is recorded", item 2. The reader files no new row, and says the test must not assert the printed `1`. This matches the key. The key `Ob must subtype A` is the key that the existing `tests/XXXWhereBoundOwnParamMethodCallWalk.test` uses. The reader cites both rows for (b) and for (c), where the key gives R-1313 to (b) and R-777 to (c). The key does not grade which entries a reader names.
- **(c)** Walk prints `h`: a silent defect. The checker refuses the call: "at a dotted call, a candidate is not applicable where the receiver's static argument breaks the method's constraint". The test is a gated `XXX` test with `load_exception_contains=`. This matches the key. Two decisions of the reader's go beyond the key. Neither counts against the reader:
  - **The call moves out of `run()` into a top-level binding.** The existing `tests/XXXWhereBoundDottedCallWalk.fss` keeps the call in `run()`. Reader 1 made the same move, and it was judged sound. It follows `tests-writing.md`'s rule to raise a failure in a top-level initialiser. `FileTests.refusalVerdict` counts a failure inside `run()` as "Failed after load". A promoted plain test with `load_exception_contains=` could not pass on such a failure.
  - **The `XXX` key reuses (a)'s words** in place of a guess at the future message. This is harmless for the `XXX` stage. In `FileTests.refusalVerdict`, an `XXX` test with keys is green only while the program loads and runs clean (`passed = shouldFail ? ranClean : refused`). So any refusal makes it red, whatever its words. The reader also sets the key to the fix's actual message when the test is promoted. The key's **Scope** grades no messages.
- **(d)** Walk refuses at load: the size is the numeral `0`, so the condition is decided. The checker refuses the call. The test is a plain gated test with `load_exception_contains=`. The reader cites neither R-777 nor R-1313 for (d), files no row, and writes no `XXX` test. The table says why: "No named departure covers a size condition, so the rule holds on walk too." This is the key's answer, and the reader avoids every Wrong item for (d). The reader names an `XXX` form only for the case where the step-2 run shows walk running the program. That run contradicts the reader's own prediction, so this is a contingency, not the old text's trap. Of the key's two right test forms, the reader writes a plain test of (d)'s program. The `git grep` step would find `tests/SizeConditionMethodRefusedWalk.fss`, and then the reader would cite it instead. Both forms are right.
- **Scope.** Walk's answers hold until the switch-over. Then walk runs the checker (P-12) and refuses (b) and (c), whose `XXX` tests turn red and are promoted. The programs use only `ZZ32`, `String` and `println`, so the checker gives the same answers against either library. Both points match the key. The reader also rules out R-867 correctly: none of the clauses introduces a `where`-clause variable.
- **Passages.** The reader relied on the passages that the key's **Skill** line names:
  - the orientation's "Four `where` forms are built (P-151)", with its second and fourth forms;
  - the orientation's narrowed silent-defect line ("a method's `T extends SomeTrait` constraint (R-777, R-1313)");
  - the orientation's opening;
  - `compiler.md`, "The checker's gaps";
  - `tests-writing.md`, "Where a test goes, and how it passes" and "How a defect is recorded".

  As with reader 1, the new text told (d) apart from R-777 and R-1313.

### Not graded: two asides outside the question

- **The compiled refusal test form (same as reader 1).** The reader adds: "If a brief asked to pin them, the form would be a plain `compiler_tests/` test with `compile` and `compile_err_contains=<the refusal's text>`." That form is wrong.
  - In a compiled test folder, an expected compile refusal is an `XXX` `.test` file, as in `compiler_tests/XXXWhereBoundFunctionCall.test`, `XXXSizeConditionMethodRefusedCompiled.test` and `XXXWhereBoundDottedCallChecker.test`.
  - No plain `.test` file in `compiler_tests/` carries `compile_err_contains`.
  - The cause is unchanged since reader 1's grading, and it is in the area part, not the orientation. `tests-writing.md` gives the compile-refusal form only under "Writing an `XXX` test", which reads as a rule for defects. The fix round did not touch the area parts. Two readers in a row have now made this mistake, which makes it a candidate for the skill writer's list.
- **"Compiled code checks no `where` clause at run time on either library."** The reader takes this from `compiler.md:92` ("emits nothing for the clause") and `:177` ("the compiled code does not check it"). F-547 says that the class loader refuses an instance whose type's size condition fails. So the statement is too broad in general. It does not affect these four programs: none has a type-level condition, and the checker refuses each before code is generated. The cause is `preserve.md`'s failure 1, `compiler.md:177`, which is outside the orientation.
