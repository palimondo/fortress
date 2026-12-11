# Climb batch 40b: the review judge's repair

The repair on the merged tree that `JUDGE-review.md` ordered, carried out in its order. Base of the batch `0f595ad34f`; the tree was at `43a921d488`, the ruling's commit, when the repair began, with nothing uncommitted and no commit after it, so this is the first launch of the role. Commits: `235febbc74`, the test and the fix; the commit that carries this file, the record. Nothing is pushed.

## The instructions, one by one

1. **The test first.** `ProjectFortress/one_library_tests/OneLibraryFoldedConstantTieAtDefault.fss` and its `.test` (`link`, `run`, `run_out_contains=PASS`). It asserts `1/(0/1)` against `1/(0/(-1))`, as `tests/RationalTest.fss:34` does, and, by a `typecase` over `Any`, that `1/(0/1)` and `x / (1/2)` for `x: ZZ32` run `QQ`'s `/` and `x / (0.25 - 0.75)` runs `RR64`'s.
   - On the merged tree, through the harness, before any edit: red, four errors, at `1/(0/1)` and `1/(0/(-1))` (`:13`), `kind(1/(0/1))` (`:14`) and `x / (1/2)` (`:16`):

         FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh failmerged ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryFoldedConstantTieAtDefault.test
         ProjectFortress/one_library_tests/OneLibraryFoldedConstantTieAtDefault.fss:13:10-15:
             Ambiguous coercion in call to operator /: of the declarations applicable to an argument of type (NaturalNumeral[\1,10,1\], QQ) only by coercion, none is more specific than every other: (QQ, QQ)->QQ; (RR32, RR32)->RR32.
         ProjectFortress/one_library_tests/OneLibraryFoldedConstantTieAtDefault.fss:16:12:
             Ambiguous coercion in call to operator /: of the declarations applicable to an argument of type (ZZ32, QQ) only by coercion, none is more specific than every other: (RR64, RR64)->RR64; (QQ, QQ)->QQ.
         File OneLibraryFoldedConstantTieAtDefault.fss has 4 errors.
         Tests run: 16,  Failures: 2,  Errors: 0

   - On the base's code, all three cases pass:

         cd tmp/repair-review/base-run    # the program copied; the private caches a copy of the base build's caches-one
         FORTRESS_LIBRARY=one timeout -k 5 120 /home/user/fortress-base40b/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40b /home/user/fortress/tmp/repair-review/old-caches-one compile OneLibraryFoldedConstantTieAtDefault.fss
         compile rc=0
         FORTRESS_LIBRARY=one timeout -k 5 120 .../old-fortress.sh /home/user/fortress-base40b /home/user/fortress/tmp/repair-review/old-caches-one run OneLibraryFoldedConstantTieAtDefault
         PASS
         run rc=0

   - So cases 1 and 2 fail on the merged tree and pass on the base. Case 3 compiles on the merged tree too, and runs `RR64`'s `/` there: a program of that case alone, compiled and run on the merged tree's build under the one library in a copy of its `caches-one`, printed `RR64 -6.0` (deviation 1).
2. **The fix, the tie only.** `STypeChecker.foldedConstant` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/STypeChecker.scala:597-605`) names the fold's constants that `placedAt` places: a `/` of two numerals with a nonzero denominator, read through `literalOperands`, and a prefix `-` on a radix-point numeral of the fold's `STATIC` kind, through `underMinus` (`:608-615`). `foldedQuotientAt` (`:579-588`) and `foldedNegativeAt` (`:625-635`) match through it, with the same guards as before (deviation 3). `numeralTie` (`impls/Functionals.scala:1284-1291`) counts such an argument at its guard and reads it at the type its own check gave it, `QQ` for `0/1` and `1/2`, `RR64` for `-(0.5)`; where it has none, the tie returns `None` as before. `placedAt` (`STypeChecker.scala:646`), its ranking as a coercion and its two call sites are unchanged. Committed with the test as `235febbc74`.
3. **The tests.** After the fix and its build:
   - The new test and rung N's one-library tests (the 17 `.test` files of `one_library_tests/` that `3b3156b104` added or changed), in one JVM with `OneLibraryComponents.test` first: `OK (39 tests)`; among them `. run ProjectFortress/one_library_tests/OneLibraryFoldedConstantTieAtDefault (1467ms) PASS` and `. run ProjectFortress/one_library_tests/OneLibraryFoldedQuotientBeyondBinding (1484ms) PASS`, whose `ovq(7/2)` runs `QQ`'s.
   - `tests/RationalTest.fss` as step 7 runs it, `explorations/coordinator/tools/suite-compiled/run.sh` on a list of its one line (`tests/RationalTest.fss	one`) with `-` for the base: `LISTED	1	PASS 1	FAIL 0	LEAVES 0	GONE 0`, `EXIT=0`.
   - `ant testQuick`, as `references/tests-running.md`, "When to run a whole suite", asks after a change of the checker: `BUILD SUCCESSFUL`, `Total time: 12 minutes 2 seconds`; `CompilerJUTest` 2094 run, 0 failures, 0 errors; `LibraryJUTest` 86, 0, 0; `OtherCompilerJUTest` 263, 0, 0.
4. **The second case, measured.** `ProjectFortress/tests/XXXFoldedQuotientWideDenominatorWalk.fss` compiled under the one library:
   - on the base's code (`old-fortress.sh`, as in step 1, from `tmp/repair-review/base-run`):

         FORTRESS_LIBRARY=one timeout -k 5 120 .../old-fortress.sh /home/user/fortress-base40b /home/user/fortress/tmp/repair-review/old-caches-one compile XXXFoldedQuotientWideDenominatorWalk.fss
         XXXFoldedQuotientWideDenominatorWalk.fss:9:15-16:
             Ambiguous coercion in call to operator /: of the declarations applicable to an argument of type (RadixPointNumeral[\2,1,10,10\], NaturalNumeral[\10,10,3000000000\]) only by coercion, none is more specific than every other: (QQ, QQ)->QQ; (RR32, RR32)->RR32.
         XXXFoldedQuotientWideDenominatorWalk.fss:10:12-24:
             Could not check call to function g
         File XXXFoldedQuotientWideDenominatorWalk.fss has 3 errors.

   - on the repaired tree (`bin/fortress` of this tree, a copy of its `caches-one`):

         FORTRESS_LIBRARY=one FORTRESS_CACHES=$PWD/caches timeout -k 5 120 /home/user/fortress/bin/fortress compile XXXFoldedQuotientWideDenominatorWalk.fss
         XXXFoldedQuotientWideDenominatorWalk.fss:9:15-16:
             Ambiguous coercion in call to operator /: of the declarations applicable to an argument of type (RadixPointNumeral[\2,1,10,10\], NaturalNumeral[\10,10,3000000000\]) only by coercion, none is more specific than every other: (QQ, QQ)->QQ; (RR32, RR32)->RR32.
         XXXFoldedQuotientWideDenominatorWalk.fss:10:29-30:
             Ambiguous coercion in call to operator /: (the same)
         File XXXFoldedQuotientWideDenominatorWalk.fss has 2 errors.

   The base refuses it too, so the case is the base's. The base's third error, `g(1/3000000000)` at `:10:12-24`, is R-1374's, which rung N fixed. R-1456 is rewritten with `ledger.py rewrite` to hold this case alone, with the base's lines, its first case named fixed by `235febbc74`, and the account of `0/1` corrected: the fold's constant `0 / 1` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:232-233`, read back `:178-185`), which `placedAt` rightly places, left unread by the tie.
5. **The record.** The R-1456 clause on `explorations/coordinator/PLAN.md:82` states the row as rewritten, and `RECORD.md` gets the section "The review judge's repair", after the review's corrections.
6. **No test line changed.** `git diff --name-only 43a921d488 HEAD -- ProjectFortress` lists the two edited Scala files and the two new test files, nothing else; `tests/RationalTest.fss:34` and every line the review lists stay as landed.
7. **The two stages.** Run once each on the merged tree after the last commit, the distance stage first, into `tmp/repair-review/`, and returned in the repair's result to the gate that follows: they measure the code of the commit that carries this file, so their lines are not in it. Neither edited file is copied or anchored by a stage, so nothing was refreshed.
8. **Nothing pushed.**

## Deviations

1. **Case 3 is no regression of the merged tree.** The ruling's point 7 read, in the code and without a run, that `x / (0.25 - 0.75)` for `x: ZZ32` is refused on the merged tree, `QQ`'s and `RR64`'s `/` tied. The run says otherwise: the merged tree's build compiled the case alone and ran `RR64`'s `/` (`RR64 -6.0`), and the harness run of step 1 reported no error at its line, `:18`. The test keeps the case, as the instruction gives it; it passes on the base, the merged tree and the repaired tree. Why the merged tree's `numeralTie` is not reached there is not traced.
2. **The base build's commit.** `/home/user/fortress-base40b` is at `eaf3b4ebc5`, not at the batch's base `0f595ad34f`; `git diff eaf3b4ebc5 0f595ad34f -- ProjectFortress/src ProjectFortress/src-one Library ProjectFortress/LibraryBuiltin ProjectFortress/astgen build.xml` prints nothing, so its code is the base's.
3. **"Use the predicate in both places"** is read as the two places that match the fold's constants today, `foldedQuotientAt` and `foldedNegativeAt`, beside its new use in the tie. Their behaviour is the same: in `foldedQuotientAt`, `NumeralConversion.exactFloat` holds only of an integer or radix-point literal (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala:638-649`), so the predicate's numeral test adds nothing to its old guard; `foldedNegativeAt` keeps its guard on the target, `libraryTarget`.

## Rows owed

None. R-1456 stays open, rewritten to its remaining case, which the base has; its `tests/RationalTest.fss:34` case is fixed by `235febbc74`, which its notes name.

## Points to report

None reached: no line of a test is respelled and no `.test` key changed; the repair adds one test, two files.

## Items for the curator

- judge-review.1, settled fix: R-1456's case `1.0 / 3000000000.0`, settled by P-173 (a radix-point constant takes its default `RR64` where nothing fixes a type) and `Specification/basic/inference.tex`, "A Numeral Whose Conversions Tie"; its work, for the checker's rung of the batch after, is the R-1456 clause on `explorations/coordinator/PLAN.md:82`, in phase 4's list "Beside the steps". Nothing is filed for him.

## Sentences of the specification made false

None. `grep -rn '~1456' Specification --include=*.tex` prints nothing, and `Specification/basic/inference.tex:390-400` and `Specification/basic/expressions/literals.tex:243-244` state the rule that the fix carries out.
