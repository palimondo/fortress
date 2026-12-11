# Climb batch 40b: the review judge's ruling

Decision: **repair**. One blocking finding came from the merged-diff review: `ProjectFortress/tests/RationalTest.fss:34` is refused by the compiled checker under the one library. The program is on step 7's list (`explorations/compile-ladder/gate/suite-compiled.tsv:215`, `tests/RationalTest.fss	one`). It passed at climb batch 40's gate (`explorations/compile-ladder/climb-batch-40/gate/suite-compiled/verdicts.tsv:200`, `tests/RationalTest.fss	one	listed	PASS`). The defect is in the checker, so this is a repair. The review routed nothing else. Its fixes, its routing of step 7's candidates and its respelled list stand as the review gave them. I read the code and ran nothing.

## Ruling

### What the review got right

1. **There is a regression, and RationalTest's line carries it.** The review quotes the gate's line 'FAIL one tests/RationalTest.fss compile exit 255: File RationalTest.fss has 2 errors.' and the error 'Ambiguous coercion in call to operator /: ... (QQ, QQ)->QQ; (RR32, RR32)->RR32.' at `1/(0/1)` and `1/(0/(-1))`. Step 7 is red on that line alone.
2. **The cause is `placedAt`.** Rung N added `STypeChecker.placedAt` in 3b3156b104 (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/STypeChecker.scala:626-628`). Its skeptic's 5cd32c7fc5 made it rank as a coercion. Two places call it:
   - the argument admission of `checkApplicableWithoutInference` (`.../typechecker/impls/Functionals.scala:557-559`);
   - the generic attempt (`:468`).

   Through `foldedQuotientAt` (`STypeChecker.scala:579-591`), it places the argument `0/1` at RR32 and at RR64. So RR32's `/` and RR64's `/` become applicable beside QQ's. At the base, only QQ's was applicable, since no coercion carries a QQ into a float type (P-59).
3. **The rule picks QQ's `/`**, as walk and the base do (`Specification/basic/inference.tex:390-400`; P-173).
4. **No other rung's change takes part.** Rung C's checker files are the overloading checks and the disambiguator. The tie code below has no hunk in `git diff 0f595ad34f...HEAD`.

### What the review got wrong

5. **`0/1` is not "left as written because the enclosing `1/(0/1)` divides by zero".** The fold works bottom up: `forOpExprOnly` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:446`) receives arguments that are already folded.
   - It folds `0/1` into its own constant of quotient kind, and writes that constant as `n / d` even where `d` is 1 (`:232-233`, through `quotient`, `:208-211`). It reads `0 / 1` back as that constant (`:178-185`).
   - Only the enclosing `1/(0/1)` is left as written, for its zero divisor (`:313`).

   So `0/1` is a folded constant whose default is QQ. P-173 says such a constant "defaults ... as a `QQ` for a quotient". `literals.tex:243-244` says "The default applies to a numeral, and to a static expression of numerals once it is folded".
   Placing it at a float parameter is therefore what P-173 asks of a place that fixes a type. The defect is not the placement.
6. **The defect is in the tie.** QQ's and RR32's `/` are both minimal, both need a coercion, and their parameter types differ, so the call goes to `numeralTie` (`Functionals.scala:1282-1317`, called at `:1340`).
   - `numeralTie` reads only arguments whose type is a numeral type (`isNumeral`, `:509`; the guard at `:1286`; the readings at `:1287`).
   - It reads the numeral `1` at ZZ32. Both QQ's and RR64's `/` take ZZ32 by `substitutableFor` (`:1310`).
   - It reads nothing at the folded constant. Neither QQ's nor RR64's is more specific than the other (`:1312-1316`), so the call is refused (`:1341-1343`).

   The rule reads a numeral whose conversions tie at its default. It does so when choosing among declarations that apply only with coercion, "whether they differ at the numeral alone or at another argument too" (`inference.tex:390-400`). P-46 says the same: "where two are not ordered, the one that the default fits". By `literals.tex:243-244` that default reading covers a folded constant as well.
   Read at ZZ32 and QQ, only QQ's `/` fits: RR64's would need a QQ at RR64, and RR32's would need a ZZ32 at RR32. So QQ's `/` runs, as at the base.
7. **Other calls break the same way**, read in the code and not run. Where a call has a folded constant as an argument and no numeral, the guard at `:1286` returns before any reading, so the call is refused:
   - `x / (1/2)` for `x: ZZ32`: QQ's and RR64's `/` are tied. At the base, QQ's alone applied.
   - `x / (0.25 - 0.75)` for `x: ZZ32`: the fold writes the constant as `-(0.5)`, and `foldedNegativeAt` (`STypeChecker.scala:601-617`) places it at QQ, so QQ's and RR64's `/` are tied. At the base, RR64's alone applied.
8. **The second case R-1456 holds is a different mechanism**: `1.0 / 3000000000.0` (`ProjectFortress/tests/XXXFoldedQuotientWideDenominatorWalk.fss:9`, `:10`).
   - The fold writes this radix-point constant as `1.0 / 3000000000` (`IntegerLiteralFoldingVisitor.java:247-248`). Its own `/` call has two numerals as arguments, and `placedAt` does nothing for a numeral.
   - `numeralTie` reads `3000000000` at ZZ64. No candidate takes a ZZ64 at RR64.
   - Neither the fold (no hunk under `compiler/desugarer/`) nor `numeralTie` is in the batch's diff, so by reading this is the base's behaviour.
   - It is a candidate, not on step 7's list, and makes no step red. The repair measures it on the base (step 4) and does not widen its fix to it.

No sentence of the specification is false after this repair. None needs writing: `literals.tex:243-244` and `inference.tex:390-400` already state the rule that the repair carries out.

## Instructions for the repair worker, on the merged tree

1. **Write the test first.** Name it `ProjectFortress/one_library_tests/OneLibraryFoldedConstantTieAtDefault.fss`, with one comment line saying what it checks. Its cases, each asserted with the harness's own checks:
   - `1/(0/1)` equals `1/(0/(-1))`, as `RationalTest.fss:34` asserts;
   - `x / (1/2)` for a `ZZ32` variable `x` runs QQ's `/`;
   - `x / (0.25 - 0.75)` for a `ZZ32` variable `x` runs RR64's `/`.

   Assert each declaration that runs, by a `typecase` on the result or by a value that only that declaration gives.
   - See it fail through the harness on the merged tree, compiled under the one library.
   - Run it on the base's code with `/home/user/fortress-base40b/explorations/coordinator/tools/old-fortress.sh` and a private caches folder, under `timeout -k 5 120`.
   - Report which cases fail on the merged tree and which pass on the base (ruling points 6 and 7).
2. **Fix the tie, only that.**
   - In `STypeChecker.scala`, next to `foldedQuotientAt` (`:579`), add one predicate for the fold's constants that `placedAt` places:
     - a `/` of two numerals with a nonzero denominator, read through `literalOperands` (`:653`), as `foldedQuotientAt` matches at `:579-581`;
     - a prefix `-` on a radix-point numeral of the fold's STATIC kind, as `foldedNegativeAt` matches at `:601-610`.

     Use the predicate in both places.
   - In `numeralTie` (`Functionals.scala:1282-1317`), take such an argument as a numeral. The guard at `:1286` counts it. The readings at `:1287` read it at its default, which is the type its own check gave it: QQ for `0/1` and `1/2`, RR64 for `-(0.5)`. Where it has no type, keep the present `return None` (`:1288`).
   - Leave `placedAt`, its ranking as a coercion (5cd32c7fc5, `:626-628`) and both call sites (`Functionals.scala:468`, `:559`) as they are.
   - Commit the test and the fix together, with the skill's footer.
3. **Run the tests.**
   - The new test passes.
   - `ProjectFortress/tests/RationalTest.fss` compiles and passes under the one library, as step 7's line runs it.
   - Rung N's placement tests pass, among them `one_library_tests/OneLibraryFoldedQuotientBeyondBinding.fss`. Its `ovq(7/2)` must still run QQ's.
   - Then run the suites that `references/tests-running.md`, "When to run a whole suite", asks for after a change of the checker.
4. **Measure the second case.**
   - Compile `ProjectFortress/tests/XXXFoldedQuotientWideDenominatorWalk.fss` under the one library on the base (old-fortress.sh, as in step 1) and on the repaired tree. Quote two to five lines of each, with the command.
   - If the base refuses it too, with 'Ambiguous coercion in call to operator /', it is the base's defect. Rewrite R-1456 with `ledger.py` to hold only this case and the base's lines, and name the repair commit as the one that fixed its RationalTest case.
   - If the base accepts it, it is this batch's regression. Say so in the row, and report it as a row that is not small. Do not fix it here: the fold is phase 4 of both paths.
   - Either way, correct the row's account of `0/1` as ruling point 5 gives it: the fold's constant, the tie and not the placement.
5. **Bring the record in line.**
   - The R-1456 clause on `explorations/coordinator/PLAN.md:82` matches the row after step 4.
   - `explorations/compile-ladder/climb-batch-40b/RECORD.md` gets the repair entry where the repair worker's brief puts it.
   - Commit, with the skill's footer.
6. **Change no test line to make the refusal go away.**
   - `ProjectFortress/tests/RationalTest.fss:34` stays as written: `inference.tex:390-400` and P-173 ask that it compile.
   - The batch's respelled lines stay as landed, each by the rule the review cites:
     - `compiler_tests/MeetRuleDottedTupleParamRefused.fss`, formerly `BridgeTieByPlaceCompiled.fss` (`advanced/overloading.tex:417`);
     - `compiler_tests/XXXFieldInitializerShadowedNameRefused.test`, and its `:3` (`objects.tex:313-316`, `declarations.tex:551-552`);
     - `tests/FieldInitializerLaterFieldRefusedWalk.test:1` (the same);
     - `compiler_tests/XXX5r.test:14`, `:16` (R-1372);
     - `compiler_tests/XXXAsIfAbstractDeclarationRefused.test:4-5` (R-1411);
     - `one_library_tests/OneLibraryRunPairWithNumeralsEquality.fss` (no assertion removed);
     - `tests/GenericArmBoolWalk.fss`, whose opr half is held by `XXXGenericArmOprWalk` (R-1367);
     - `tests/GenericTraitNumberFirstOperatorWalk.fss:7` (P-160);
     - `tests/CovariantCollectionArmsWalk.fss:88-92` (P-48);
     - `tests/XXXRankThreeLiteralOrderWalk.fss` deleted (P-184).
7. **Run the two stages.** The repair edits the compiled checker's Scala, a path the gate's two stages read. After its last commit, run the checker count stage and the distance stage once each on the merged tree, into the repair's own folder, as its brief's section "The checker count and the distance" gives them. Return both runs to the gate that follows.
   - `Functionals.scala` and `STypeChecker.scala` are neither the count stage's copy (`ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java` under `explorations/coordinator/tools/checker-count/shadow-src/`) nor among the distance stage's anchored files. So nothing needs refreshing first.
   - If the repair edits `StaticChecker.java`, or any file that `explorations/coordinator/tools/distance/shadow-patch.py` or `add-patch.py` anchors, refresh these before the runs: the shadow copy with its instrumentation hunks put back, `STOCK_SHA` in `explorations/coordinator/tools/checker-count/run.sh`, and those anchors.
8. **Push nothing.** List any respelled line or changed `.test` key as a point to report.

## For the curator

- **Settled fix, work for the batch after:** R-1456's case `1.0 / 3000000000.0` at a parameter of type `Any` (`tests/XXXFoldedQuotientWideDenominatorWalk.fss:9`). P-173 settles it: a radix-point constant takes its default RR64 where nothing fixes a type, so the value is the RR64 nearest 1/3000000000.
  - Its fix is in the fold's written form `p.0 / d` (`IntegerLiteralFoldingVisitor.java:247-248`), whose denominator past ZZ32 reads at ZZ64, or in the tie's reading of that form. The fold is shared by both paths.
  - Step 4 of the repair establishes whether the base has it too.
