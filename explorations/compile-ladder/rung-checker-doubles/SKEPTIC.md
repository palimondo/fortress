# Rung D, the skeptic's account

Judged: `wip/rung-checker-doubles` at 0971243887, on the base 4b11603bae. Verdict: **approved**, with three commits of corrections. I changed no line of the compiler: the five steps are right as the worker left them.

## 1. What I attacked, and with what

**The types that are alike (step 5).** A Scala program made 20,000 random pairs of types with static parameters: type, `nat` and `opr` parameters, bounds, lifted parameters, `where` clauses, and free names from the same small pool as the bound ones. It compared `syntacticEq`, both ways round, and `removeDuplicates` with a reference that writes each bound name as its position.

    the change:           alpha: 20000 pairs, alike 6786 (5810 with static parameters), unlike 13214, wrong 0, wrong in removeDuplicates 0
    the base's class:     alpha: 20000 pairs, alike 6786 (5810 with static parameters), unlike 13214, wrong 4317, wrong in removeDuplicates 4197

**The size conditions (step 1).** The same program set `Sizes.standing` against the two functions as they stood at 4b11603bae, on 20,000 random clauses of size, boolean and trait constraints at random arguments, lifted and own, with random conditions around: the words of the refusal, the constructor's rule, and the coercion's yes or no.

    sizes: 20000 clauses, met 19048, false 10465, unstated 10487, old and new differ 0

**Programs**, each compiled, and run where it compiles, with the old code and the new, exit codes and output compared. All are the same:

- size conditions: `SkCond`, `SkCondBad` (11 refusals: open at a call, a method, two parameters, a power that is not computed, a reference), `SkCoerceTwo`, `SkCoerce`, `SkCoerceBad`, `SkCtor`, `SkCtorBad`, `SkShadow`; over an api of my own, `SkApiUser`, `SkApiUserBad`;
- `opr` parameters: `SkOpr` (two instances at swapped operators), `SkOprBad`, `SkOprNone` (no instance), `SkOprLoose`, `SkApiOprBad`;
- scopes that ask one question under other bounds: `SkScope`, `SkScopeBad`;
- opened sizes and types: `SkOpen`; against the one library `SkLibOne`, `SkLibOneBad`, `SkScope`, `SkCond`;
- references to overloaded and generic functions: `SkRef`.

The six refused programs of these that ask most, `SkScopeBad`, `SkCondBad`, `SkCoerceBad`, `SkApiUserBad`, `SkOprBad` and `SkOprNone`, give the same refusals with `-Dfortress.analyzer.ground.cache=false -Dfortress.analyzer.answers.cache=false`.

**Walk** shares `SizeConditions.java`: `harness-one.sh` on `tests/SizeCondition*`, `WhereBoundCoercionWalk` and the new `XXXSizeConditionWhereVariableWalk`, `OK (13 tests)`. `MethodSizeJUTest`: `OK (2 tests)`.

## 2. The questions

- **Is it right?** Yes, by section 1. I read each reader of an analyzer's environment (`grep` for `.env` in the Scala and the Java): all go through the counted one, and an extension is counted by the analyzer that takes it.
- **Did the test come first?** Yes. The worker's transcript shows the lines `Expected failure:` at 17:54:43, the two failures of each class on the base's code in the same call, and `OK (7 tests)` for each after the last build. Steps 1 to 3 have no goal that a program can observe; the byte oracle, the equal tables and the audit show them.
- **Does each test say what the specification says?** The two unit tests, yes. The expected failure did not show what its comment says: finding 1.
- **Is it where it belongs, and complete?** Yes. No other place looks for the mark `#`, no other place asks for a parameter operator by its text but the index that makes the class, and no `readContext` stands beside a read of the environment.
- **Is it the smallest change, and is it fast?** I found nothing to trim. The count stage, once on each tree, one right after the other, beside the batch's other rungs:

| run | wall | processor | load at start | `#total` |
|---|---|---|---|---|
| base build | 252 s | 181 s | 7.8 | 0 |
| the rung | 170 s | 186 s | 17.3 | 0 |

  The two tables are equal, and the two `run.txt` once each tree's path is one word.
- **Has a loud failure become a quiet value?** No.
- **Is the record true?** Two sentences were not: findings 1 and 3. The other lines that the report cites are as it says; the audit's counts add up to its 13,099, 2,339, 470 and 40.

## 3. Findings, and what I did

1. **The report and NEW-D-2 said that a function under the coercion's clause is accepted. With the coercion's parameter it is refused too.** The worker's own run had shown it: `f[\U\](x: Tag[\U\]) where [\nat n\] { U extends {X[\n\]}, n >= 1 }` at a `Tag[\O\]`, 'is not applicable to an argument of type Tag[\O\]'; the program was then changed to `x: U`, and the report did not say so. So the expected failure held two defects, and would have stayed green after the repair of the one that it names. The test's coercion now takes a `U`, where the function is accepted, and the other defect has its own row and test, NEW-D-4, `XXXSizeFixedThroughBound`. 471808c14d.
2. **NEW-D-1 had no gated test**, though the specification settles it. A valid program shows it: beside a second type that takes any `Tag`, `take(Tag[\Octet\](5))` is refused, 'Ambiguous coercion in call to function take'; with the constraint written as the parameter's bound it prints PASS. `XXXCoercionWhereBoundCondition`. 471808c14d.
3. **The report said that of two parameters of one name the inner one counts, in both askers.** `new Sizes().bind(n = 3).bind(n = m)` answers `n <= 4` with MET: where the inner size is open, the outer one's numeral decides, as in the old `unmetCondition`. No program reaches it: the front end refuses the second name, also for a variable of a coercion's own `where` clause, 'Type b is already declared.' (`SkShadow`). I corrected the sentence and left the code. 153c864d7b.
4. **Three more defects met by my programs, each on the base alike**, none of this rung's making. 5fcfeccdc8.
   - NEW-D-3: a numeral at a number type whose size is a static parameter of the code around dies compiled, 'NoClassDefFoundError: b$RTTIc'. `XXXNumeralAtSizeParameter`.
   - NEW-D-5: a function whose parameter type names a `where`-clause variable is refused where the clause holds no trait constraint. `XXXWhereVariableInParameterType`.
   - NEW-D-6: walk runs a call whose size condition names a `where`-clause variable and is false. `tests/XXXSizeConditionWhereVariableWalk`.

The tests of findings 1, 2 and 4, on the rung and on the base through `old-fortress.sh`:

    Expected: each XXX file an expected failure and the link green, OK (6 tests), on the change and on the base
    ONE_JVM=1 …/junit.sh SK4 ProjectFortress/compiler_tests XXXCoercionWhereBoundCondition.test XXXCoercionWhereVariableCondition.test XXXSizeFixedThroughBound.test XXXWhereVariableInParameterType.test NumeralAtSizeParameterLink.test XXXNumeralAtSizeParameter.test
    OK (6 tests)
    OK (6 tests)

The first of them with the defect out of the way for one run, then put back:

    Expected failure: with the constraint written as the parameter's bound the program compiles, and the harness reports the test red, 'Saw wrong failure'
    1) ProjectFortress/compiler_tests/XXXCoercionWhereBoundCondition(…)… AssertionFailedError: Saw wrong failure. compile

And under walk, `harness-one.sh`: 'Saw expected failure: loaded and ran, not refused at load', beside the plain `SizeConditionFunctionRefusedWalk`, which is refused. `OK (2 tests)`.

What my programs met that has a row already: R-1689 (`SkOpen`), R-1717 (`SkRef`), R-1643 (`SkApiOprBad`).

## 4. Points to report

- An answer that changes: `TypeSchemaAnalyzer.syntacticEq` of two types with static parameters, as the section asks. No message and no class file: the byte oracle's 'jars differing 0' is of the worker's 3e09c34f8f, the last commit that touches the compiler.
- A place where two copies had answered differently: section 5 of the report, as corrected.

## 5. For the gather

`grep -rn "readContext()" ProjectFortress/src/com/sun/fortress/scala_src --include=*.scala` on the merged tree must give the definition in `TraitTable.scala`, one call in `KindEnv.scala` and eleven in `TypeAnalyzer.scala`. One more, beside a read of `env`, is another rung's old spelling: take it out.
