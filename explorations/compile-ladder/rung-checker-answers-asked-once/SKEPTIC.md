# Climb batch 43, rung Q (rung-checker-answers-asked-once): the skeptic's verdict

Judged: the worker's head db1c30a020 on `wip/rung-checker-answers-asked-once`, cut from a45ec22ded.

**Verdict: approved.** The landed code is the four patches on file, line for line. The first unit test fails on the base by its count and passes on the change. The count stage's tables and outputs are equal, in the worker's pair and in mine, and the time falls in both. My programs give the same answer on the old checker and on the new. My four fixes are corrections, each settled, none contested.

## 1. The code against the patches

For each of 7b303ecee0, 6ae7cb4275, 4811f55792 and 9800646599, the hash of the added and removed lines equals its patch file's: beedcab104c4595d, 13c5bf85871592e4, 5b1614a9e1b7eba3, b687532a1ded7b2d. No later commit edits a file of the checker, tests apart.

I read each edit for an answer that could change, and found none:

- **`removeDuplicates`.** Both forms drop a type exactly where an earlier kept type is `syntacticEq` to it. The outline reads less than `syntacticEq` compares: a trait's name without its api, and every variable, size and other kind of type alike. So two alike types have one outline.
- **The return type rule's short way.** Where neither side has static parameters, `returnTypeRuleHolds` answers `true` when `ta.lteq` of the domains fails, and the short way asks the same question.
- **An argument refused with nothing to infer.** There `inferStaticParams` has no variable, so a domain that is `False` makes the whole constraint `False`.
- **The memo's context.** Each read of the kind environment on the path of an `answered` judgement marks its reader: in `TypeAnalyzer`, and the one outside it, `CoercionOracle.whereHolds`. The renaming in `SNodeUtil.alphaRenameTypeSchema` reads the environment for fresh names alone. Section 4 tests the mark in `whereHolds`.

## 2. The test first

The worker's transcript shows the order:

- 04:57:37 (call HUBnQj): the line "Expected failure: ... '32 types of 16 outlines take 256 comparisons'", then `ant testOnly -DtestPattern=TypeSchemaAnalyzerJUTest` on the base's code.
- 04:59:31 (call wXaCPB): the run ended, `Tests run: 5, Failures: 1`, `AssertionFailedError: 32 types of 16 outlines take 256 comparisons`.
- 04:59:41 (call 1t98Sk): the patches were applied. The first build that succeeded ended at 05:09:48.
- 05:14:21 (call b2bxxo): the ten unit classes pass on 80be5e7e54, `TypeSchemaAnalyzerJUTest` with 5 tests of 5.

The first form of the test failed in another way than its line said. The report names the cause, and the second form has its own line. The memo's test has no failing run, since the base has no `answered`; the section says so.

The refusal tests ran on 80be5e7e54: `OK (103 tests)` and `OK (10 tests)`.

## 3. The count stage, my own pair

From 05:33:35 UTC, the base build and then the worker's head, by one script, `explorations/coordinator/tools/checker-count/run.sh`:

| run | code | real | user | load at start |
|---|---|---|---|---|
| base | `/home/user/fortress-base43`, a45ec22ded | 344.2 s | 294.8 s | 11.50 12.59 14.65 |
| change | db1c30a020 | 205.2 s | 162.6 s | 14.40 14.62 14.99 |

Machine: nproc 4, `Intel(R) Xeon(R) Processor @ 2.10GHz`, cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-23 03:30:06, `FORTRESS_THREADS=1`. Other agents' JVMs ran beside both, and small programs of mine beside the change and the end of the base.

- The tables are equal: `diff` prints nothing. Both read `#total 0`, `#locations 0`, `#crash none`.
- The outputs are equal: `cmp` on the two `run.txt` files, each tree's path replaced by one word, finds no difference in 34 lines.
- Each of my tables and outputs equals the worker's of the same tree.
- The order of size is the worker's: 449.9 s and 151.7 s.

The report's tables are those of the worker's head. My fixes change no code of the checker.

## 4. My programs, old against new

29 programs, by `fortress typecheck` or `compile` and `run`, with the base build's code (`old-fortress.sh`) and with this tree's; 15 of them also under walk. **For every one the two checkers print the same text and exit alike.** No diff of the rung writes state in a library, so one thread is enough.

| what they ask | answer, on both checkers |
|---|---|
| one question on `T` in two functions that bound `T` otherwise: a dispatch's static result, a coercion, an overloading, the Return Type Rule, in both orders | refused only in the function whose bound breaks it: 'Num0 has no getter called n', 'Wrap->ZZ32 is not applicable to an argument of type T.', 'Invalid overloading of m in trait Qq', 'the return type of (Qq[\T\], Round)->T ... should be a subtype of' |
| a coercion's size condition, stated by one function's `where` clause and not by the other's, in both orders | refused only where it is not stated |
| plain declarations: the Return Type Rule broken in both orders of writing, two equal declarations, a pair beside two parameters | refused: 'should be a subtype of', 'There are multiple declarations of h with the same parameter type' |
| a tie by coercion; coercions that chain by rank; a generic object's coercions | 'Ambiguous coercion in call to function t'; `1 15 2`; `1`, `4`, `31` |
| a reference to an overloaded name as an argument | runs, but for the form of finding 1 |

Walk agrees with each compiled run but for `b(Sized[\4\]())`, a coercion with a static parameter of its own in a generic object, which walk does not apply (ledger R-513). Walk also runs the forms of finding 1, and a variable of arrow type bound to an overloaded name, at which the code generator stops (R-1420). None is of this rung.

**The mark in `whereHolds` is needed, and no test held it.** I compiled `CoercionOracle.scala` without `analyzer.traits.readContext()` into a scratch folder ahead of the build on the class path. Then the refusal at a function that does not state the condition was the answer for a later function that states it:

    File CtxCondB.fss has 2 errors.      (without the mark)
    File CtxCondB.fss has 1 error.       (this tree, and the base)

The 13 `.test` files of `compiler_tests/` whose program holds both a coercion and a size condition passed without the mark, `OK (18 tests)`. Fix 3 adds the test.

## 5. The findings and the fixes

No fix changes the checker. Each is a correction, settled by the sentence named with it.

1. **A defect that my programs measured, older than the rung: a reference to a name with a generic declaration is refused beside another argument.** `beside(name, Ball)` stops with 'Unbound type: T', though a plain declaration of `name` has the parameter's arrow type and `alone(name)` is accepted. The base refuses it in the same words, and walk runs it. `basic/inference.tex`, "The Static Arguments of a Call", gives an argument the parameter's arrow type as its expected type. So home 2: `compiler_tests/XXXReferenceBesideArgument`, and row NEW-Q-2 in `record.md`.
   - Through the harness as it is: `Saw expected failure`, `OK (1 test)`. With the generic declaration made plain for one run, then restored: `Saw wrong failure. compile`, `Tests run: 1,  Failures: 1`.
   - Commit 091a9ac131. The row is in bc33d431e9.
2. **`record.md` offered a new FACTS entry and did not say that two entries become false.** F-586 says that a reference compares each two of the name's declarations and that the four patches are not in the tree. F-621 says that a comparison of two plain declarations makes two new analyzers. `types/TypeSchemaAnalyzer.scala:321-333` and `:148-151` make both false. The worker's text now takes F-586's place, with the two parts of F-586 that still hold, and F-621 has its correction. In `REPORT.md`, section 5, the citation of a type parameter's default bound named the wrong file: it is `useful/STypesUtil.scala:614`. Settled by the skill's `records.md`, "Writing to the record": say in the hand-over that the entry is wrong, with the evidence.
   - Commit bc33d431e9. Both rows pass `ledger.py add` on a copy of the ledger.
3. **No gated test held the memo's one mark outside `TypeAnalyzer`** (section 4), the risk that the probe names for patch 2. `XXXSizeConditionCoercionTwoScopes` asserts the one error, in the form of `XXXBoundCheckSameNameTwoScopes`. Settled by F-235: an answer that read the context is marked. It guards behaviour that already holds, so it passes on the base too.
   - This tree and the base: `Saw expected failure`, `OK (1 test)`. The checker without the mark: `File SizeConditionCoercionTwoScopes.fss has 2 errors.`, `Saw wrong failure. compile`, `Tests run: 1,  Failures: 1`.
   - Commit e935fce0f9.
4. **`AnswersMemoJUTest` had two comment lines;** the brief allows one, and its two models have one. After the edit, `ant testOnly -DtestPattern=AnswersMemoJUTest`: `Tests run: 5, Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`. That build emptied this worktree's caches.
   - Commit ebac9f91cf.

**NEW-Q-1 holds as filed.** I read the cause at the lines it cites. The worker's program shows it on both trees, and `ledger.py find` has no row on it.

## 6. The other checks

- **Competing declarations:** none of `answered`, `sharedAnswer`, `shareAnswer`, `memoCoercionArrows`, `outline`, `returnTypeRuleHolds` and `subtypeEDGeneric` is declared elsewhere in `ProjectFortress/src/com/sun/fortress/`.
- **A loud failure made quiet:** none. The early return of `insertStaticParams` skips only a walk that changes nothing, and a type that has static parameters still reaches the `bug` call.
- **The specification:** no sentence becomes false.
- **Provenance lines and citations of the report:** each opened, and right but for the one of fix 2.

## 7. The curator's three criteria

- **Speed.** The change is the speed-up: 344.2 s to 205.2 s in my pair. An outline is one walk of a type. Within one outline, types are still compared pair by pair, as they must be. Two generic declarations are still compared each time, which the report says.
- **The smallest change.** It is the audited patches and nothing else. One memo serves six judgements, and three maps of `TypeSchemaAnalyzer` are gone.
- **Correct.** Sections 1, 3 and 4, and the probe's audit of 6.4 million answers with no difference.

## 8. For the curator

- Points reached: the section's three, and two tests in `compiler_tests/`, a folder that the section's list of files lacks.
- Settled fix, for a later batch: NEW-Q-1, the comparison of written types, which should find two types with a type parameter alike, as its own comment says.
- Settled fix, for a later batch: NEW-Q-2, by `basic/inference.tex`, "The Static Arguments of a Call".
