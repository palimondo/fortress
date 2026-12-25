# Five questions of the checker, each answered in one place

problem: five decisions of the compiled checker stood at several places, or were made wrong: `explorations/coordinator/CLIMB-BATCH-45.md`, section "D. Five questions of the checker, each answered in one place"; the fifth is ledger R-1673
spec: `Specification/basic/trait-parameters.tex:412-431` for the size conditions (section 2); nothing for the other four, which are about how the checker works inside (`grep -rniE 'memoi|alpha.?renam|fresh name' Specification/basic --include=*.tex` prints no line on them)
precedent: `alphaRenameTypeSchema`, which renames a type's static parameters for every comparison in `TypeSchemaAnalyzer`; F-235's rule for a kept answer; the class `ParametricOperator`, which the code generator asks already (`CodeGen.java:1537`)
historical: `ProjectFortress/src/com/sun/fortress/`: `repository/GraphRepository.java`, `scala_src/typechecker/CoercionOracle.scala`, `Formula.scala`, `OverloadingChecker.scala`, `TraitTable.scala`, `TypeWellFormedChecker.scala`, `impls/Functionals.scala`, `staticenv/KindEnv.scala`, `scala_src/types/TypeAnalyzer.scala`, `TypeSchemaAnalyzer.scala`, `TypeSchemaAnalyzerJUTest.scala`

## 1. What changed and where

One commit for each step, in this order. The last build is of `3e09c34f8f`, which only puts a comment back.

| commit | step | before | now |
|---|---|---|---|
| `20f0b22c0b` | 5 | `TypeSchemaAnalyzer.syntacticEqGeneric` instantiated each bound with the type's static arguments; a bound declares no static parameter, so `staticInstantiation` answered `None`, and two types with a type parameter were never alike | the static parameters of the one are renamed to the other's, and the two compared whole, both ways round (`TypeSchemaAnalyzer.scala:274`) |
| `89ecbc3d4c` | 2 | `OverloadingChecker.isOprParameterMethod` compared the operator's text with the trait's `opr` parameters | the function is gone; the index's class `ParametricOperator` answers, at the three places that asked (`OverloadingChecker.scala:817`, `:819`, `:860`) |
| `06d9ef9754` | 3 | `KindEnv.lookupOpened`, `Formula.isOpenedSize` and `GraphRepository.namesOpenedType` each looked for `#` in the name | `Formula.isOpenedName` (`Formula.scala:155`), beside the constant `openedSizeMark`; the three ask it |
| `26ccae7f90` | 4 | each read of the kind environment was counted by a call of `traits.readContext()` written beside it, at eight places | the environment that a `TypeAnalyzer` hands out counts its own reads (`KindEnv.countedBy`, `CountedKindEnv`, `KindEnv.scala:49`, `:134`; `TypeAnalyzer.scala:63`); the eight calls are gone |
| `deaeb5e44b` | 1 | `Functionals.unmetCondition` and `CoercionOracle.whereHolds` each bound the sizes, decided the condition and looked an open one up | `SizeConditions.Sizes.standing` (`SizeConditions.java:194`) answers `MET`, `FALSE` or `UNSTATED`; both ask it |

**Step 1.** `Sizes` holds what static arguments give the `nat` and `int` parameters, each size as written and its value where it is a numeral. The copies' two pairs of maps, and `addBindings`, are gone; `bindings`, which `TypeWellFormedChecker` asks, is one line over it. `unmetCondition` keeps the words of its refusal and the constructor's rule, which leaves an open condition to the instance.

**Step 4, how it works.** `TypeAnalyzer`'s `env` keeps its name and its type. It is `scope.countedBy(traits)`. A counted environment counts `lookup`, `conditions` and `isEmpty`, and with `lookup` everything that is built on it: `staticParam`, `contains`, `getType`, `isWhereVariable`, `apply`. An extension of it extends the environment behind it, so it counts nothing, and a chain of extensions counts one read once.

**The calls of `readContext` that stand**, all in `TypeAnalyzer.scala`:

- the five reads of the cycle history, which is no part of the environment: `:177`, `:205`, `:242`, `:295` in the subtype rules and `:553` in the exclusion rules, whose bodies are as they were;
- six places where a kept answer passes its mark on: `:120`, `:438`, `:468`, `:521`, `:683`, `:703`.

**Step 5.** Two types with static parameters are alike where the parameters agree in number, kind and lifting, and each type, its parameters renamed to the other's, is the other: its body, the bounds and variance of its parameters, and its `where` clause. Four things differ from the function as it stood:

- a type parameter no longer makes two types different;
- a parameter lifted from the declaring trait is compared like any other. Before, a lifted parameter of the second type made the two different, and one of the first was left out of the comparison (the team's `TODO: What to do about lifted static params?`);
- the `where` clause is compared. Before, both types lost it before the comparison, so `[\nat n\]` types that differ in their size condition alone were alike;
- a name that one type uses without binding it is not read as the other's parameter: `[T](T, U)` is not `[U](U, U)`. This is why the comparison goes both ways.

## 2. The specification

It governs step 1 alone, `Specification/basic/trait-parameters.tex:412-431`:

> A call of a functional or a method is a static error where a size condition of its declaration is false at the call's static arguments […] A coercion whose size condition is false at its static arguments, those of the type that it coerces to among them, does not apply […] A size condition that is not computed where every size in it is a numeral […] is an error there as a false one is. At a call or a coercion, a size condition that names a static parameter of the code around it holds only where a `where` clause around it states the same condition

`Standing`'s three answers are these sentences, for calls and coercions alike. No sentence of the specification becomes false.

## 3. The tests, failing and passing

A Fortress program can observe none of the five (section 5 looks for one). Steps 4 and 5 have unit tests, which the misc track of `testFast` runs. Both classes ran first with the tests alone in the tree, on the base's code (`java -cp … junit.textui.TestRunner com.sun.fortress.scala_src.types.<class>`):

    Expected failure: TypeSchemaAnalyzerJUTest fails twice: testTypesAlikeButForTheNamesOfTheirStaticParameters at its first assertion, 'a type with a type parameter is like itself', and testRemoveDuplicatesDropsATypeWithATypeParameterWrittenAgain, whose list keeps the generic types written again
    Expected failure: AnswersMemoJUTest fails twice: testJudgementThatReadsTheEnvironmentItselfIsEachAnalyzersOwn at 'T extends Cc, asked after an analyzer where T extends Aa' (the first analyzer's answer is shared), and testEachReadOfTheEnvironmentCountsAndAnExtensionReadsNothing at 'lookup is one read', 0 for 1

    1) testTypesAlikeButForTheNamesOfTheirStaticParameters(…TypeSchemaAnalyzerJUTest)… AssertionFailedError: a type with a type parameter is like itself
    2) testRemoveDuplicatesDropsATypeWithATypeParameterWrittenAgain(…)… expected:<List(List[\T\]->T, List[\Aa\]->Aa, List[\T\]->T)> but was:<List(List[\T\]->T, List[\Aa\]->Aa, List[\T\]->T, List[\U\]->U, List[\T\]->T, List[\T\]->T)>
    Tests run: 7,  Failures: 2,  Errors: 0

    1) testJudgementThatReadsTheEnvironmentItselfIsEachAnalyzersOwn(…AnswersMemoJUTest)… AssertionFailedError: T extends Cc, asked after an analyzer where T extends Aa
    2) testEachReadOfTheEnvironmentCountsAndAnExtensionReadsNothing(…)… AssertionFailedError: lookup is one read, however deep the environment expected:<1> but was:<0>
    Tests run: 7,  Failures: 2,  Errors: 0

The first test of `AnswersMemoJUTest` is the danger that step 4 ends: a judgement that reads the environment and says nothing of it, asked in two scopes, gave the second scope the first one's answer.

After the change, the same command: `OK (7 tests)` for each class. Two assertions on an operator parameter came into `TypeSchemaAnalyzerJUTest` with the change.

## 4. What shows that steps 1 to 4 change nothing

**The count stage**, once on the base build and once on the change, one right after the other, then once on the change with the two kept-answer switches off. Machine: 4 processors, Intel Xeon at 2.10 GHz, up since 2026-12-23 14:38:23, JDK 25, `FORTRESS_THREADS=1`, beside the batch's other rungs.

| run | wall | processor | load at start | `#total` |
|---|---|---|---|---|
| base build | 282 s | 209 s | 15.5 | 0 |
| the change | 250 s | 197 s | 18.2 | 0 |
| the change, `-Dfortress.analyzer.ground.cache=false -Dfortress.analyzer.answers.cache=false` | 327 s | 265 s | 12.0 | 0 |

`diff` of the three tables prints nothing. The three `run.txt` files are equal once each tree's path is one word; the third has one line more, the JVM's note that it picked up the two switches. So the change costs no time, and a second pass for speed has nothing to take.

**An audit of step 4 and step 2**, in an instrumented copy of six classes ahead of the build on the class path, over the count stage. It counted in both ways, by the calls that stood beside the reads and by the environment itself, and compared each answer that only the new count keeps in its scope with what the old one would have shared:

| | the count stage | 155 `.test` files of `compiler_tests/` |
|---|---|---|
| answers shared before and in their scope now | 13,099 | 470 |
| of them asked again in another scope and computed again | 2,339 | 40 |
| of these, another answer | 0 | 0 |
| operator methods where the class and the text disagree | 0 of 3,024 | 0 of 122, 14 of them `opr` parameters |

Nearly all come from one read that nobody had counted: a comparison of two generic types picks fresh names, and looks each up in the environment (`SNodeUtil.makeFreshName`, 73,321 reads). Its answer does not depend on the names. The other is the coercion oracle's question whether an argument is one of a numeral coercion's numbers (`STypeChecker.scala:199`). That read does depend on the scope; the kept question holds the argument's type, which tells the two cases apart, so no answer was wrong. So the hand count had missed two places, by luck without harm.

**The gated programs that hold the constructs.** Steps 1 to 3 and 5: every test with a size condition, an `opr` parameter, a type opened from a value, two scopes that ask one question, or an overloaded generic reference.

    ONE_JVM=1 …/junit.sh A ProjectFortress/compiler_tests <76 files>             OK (101 tests)
    ONE_JVM=1 …/junit.sh G ProjectFortress/other_compiler_tests GenMet.test GenMet567.test   OK (27 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 …/junit.sh O ProjectFortress/one_library_tests <12 files>  OK (22 tests)
    ONE_JVM=1 …/junit.sh W ProjectFortress/compiler_tests <32 files>             OK (37 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 …/junit.sh WO ProjectFortress/one_library_tests <5 files>  OK (12 tests)
    fortress junit <155 files>, with the audit's classes                         OK (242 tests)

W and WO are the other tests whose program has a `where` clause, one with trait constraints alone; so every test of the two folders with a `where` clause ran, but `OneLibraryComponents.test`, whose components the count stage and the oracle compile. The 155 are the 76 and every other test of `compiler_tests/` whose program overloads a generic function. The interpreter's suite is left to the gate: walk runs none of the changed code.

Of the list of the gate's step 7, the 30 programs with a `where` clause, an `opr` parameter or a type opened from a value, on a list of my own (`suite-compiled/run.sh <list> - …`):

    COMPILES	one	30 programs in 66 s, 1 JVM(s), at most 740 MiB
    LISTED	30	PASS 30	FAIL 0	LEAVES 0	GONE 0

**The memo's own tests**, on the change: `ExclusionMemoJUTest`, `ReductionMemoJUTest`, `TraitTableMemoJUTest`, `KeptChoiceJUTest`, `DeclarationChoiceJUTest`, `FormulaJUTest`, `TypeAnalyzerJUTest` and `ComponentFactsJUTest`, `OK` each.

**The byte oracle.**

    explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base45 <this tree> <this tree>/tmp/oracle

    base atomic runs PASS without FAIL: 24 of 24
    head atomic runs PASS without FAIL: 24 of 24
    TOTAL jars 339, entries 33994, classes 26367, jars differing 0
    FLIPS 52, caught 52

It ran on the build of `3e09c34f8f`, the last commit that touches the compiler.

## 5. Where two copies had answered differently

**Step 1.** I found three differences, and none that a program shows.

- A coercion's own parameter with the name of its type's: `whereHolds` read the type's size when it decided, and the coercion's own when it looked for a stated condition; `unmetCondition` always read the inner one. The front end refuses such a program: 'Type n is already declared.', for `value object Word[\nat n\]` with `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { n <= 1 }`, and the same for a method of a generic trait and for a variable of a coercion's own `where` clause. Both now read the inner one where it is a numeral; where it is open, `Sizes` still decides by the outer one's numeral, as `unmetCondition` did.
- Static arguments that are not as many as the parameters: `whereHolds` let the coercion apply, `unmetCondition` read the condition as open. The arguments come from the inference over the same declaration, one for each parameter, so this does not occur.
- At a constructor `unmetCondition` did not look at the conditions around. It still leaves an open condition to the instance; it only looks first.

One more difference lies before the two functions, in what they are given: a call binds the variables of its declaration's `where` clause, and a coercion does not. Section 6 has it.

**Step 2.** None: the audit above. The index asks whether the method's name is that of any static parameter, and the text test asked for an `opr` one; but a type or size parameter cannot have an operator's name, 'ADD is not a valid static prameter name.' (`trait Tr[\nat ADD\]`).

**Step 3.** `isOpenedSize` did not ask that the name have no api, the other two did. An opened name has none, and no program can write one.

**Step 5** drops a duplicate in two programs of the test folders, and changes nothing that they print or compile to. `compiler_tests/NoDuplicatesRule.fss` declares a generic function twice; the team's `other_compiler_tests/OprPa3.fss`, which no `.test` file names, has two methods named by two `opr` parameters at one type. Compiled with the base and with the change:

    NoDuplicatesRule rc 255 255 output same
    OprPa3 rc 0 0 output same
    same OprPa3.jar: 16 entries (10 classes), 0 differ, 0 in one only

The same holds for a program of my own with two `opr` parameters at one type, and for a call of it that is refused: the refusal lists each candidate, not the reference's type. Over the library the change drops nothing: the audit of the count stage saw no duplicate with static parameters.

## 6. Defects met on the way

Two are about a coercion's `where` clause. Both stood on the base, and neither is repaired here: each needs the arrow of a coercion to carry the clause as a function's does (`STypesUtil.makeArrowFromFunctional`, whose `declWhere` has no case for a `Coercion`), which is more than a double. The skeptic met the other four; they too stood on the base.

- **A constraint `U extends Shape` in a coercion's `where` clause is not read.** `v: Word = Tag[\Octet\](5)` compiles for `coerce[\U\](x: Tag[\U\]) where { U extends Shape }` and prints 5, though `Octet` is no `Shape`; written as a bound, `coerce[\U extends Shape\]`, it is refused. `NEW-D-1`; the program is `programs/CoercionWhereBound.fss` beside this report. The gated test is `compiler_tests/XXXCoercionWhereBoundCondition.test`: a valid program, in which `Tag[\Octet\]` converts to one of two types alone, is refused, 'Ambiguous coercion in call to function take'; with the bound in the header it prints PASS.
- **A coercion whose size condition names a variable of its own `where` clause never applies.** `coerce[\U\](x: U) where [\nat n\] { U extends {X[\n\]}, n >= 1 }` is refused at `n = 1`, where a function of the same parameter type under the same clause is accepted. `NEW-D-2`; `compiler_tests/XXXCoercionWhereVariableCondition.test`. The skeptic respelled the test: the coercion took a `Tag[\U\]`, where a function under the same clause is refused too, by `NEW-D-4`.
- **A numeral at a type whose size a static parameter gives dies compiled.** `w: Word[\b\] = 5` in `five[\nat b\](): ZZ32` compiles, and the run stops before `run()`, 'NoClassDefFoundError: b$RTTIc'; walk prints 5, and with a type parameter in the size's place the compiled run does too. `NEW-D-3`; `compiler_tests/XXXNumeralAtSizeParameter.test` and `NumeralAtSizeParameterLink.test`.
- **A size that only a type parameter's bound names is not found where an argument fixes that parameter inside a type.** `sizeOf[\nat n, U extends X[\n\]\](x: Tag[\U\])` is refused at a `Tag[\O\]`, `O` an `X[\1\]`; at `x: U` it is accepted, and walk answers 1 at both. The same with `n` a `where`-clause variable. `NEW-D-4`; `compiler_tests/XXXSizeFixedThroughBound.test`.
- **A function whose parameter type names a `where`-clause variable is refused where the clause holds no trait constraint.** `valueOf(x: Tag[\n\]): ZZ32 where [\nat n\] { n >= 1 }` at a `Tag[\1\]`: the arrow gets the clause's variables only beside a constraint `U extends …` (`STypesUtil.scala:266-275`). Walk stops at the declaration, 'Missing type n'. `NEW-D-5`; `compiler_tests/XXXWhereVariableInParameterType.test`.
- **Under walk a size condition that names a `where`-clause variable is not decided.** `g(O)` for `g[\U\](x: U): ZZ32 where [\nat n\] { U extends {X[\n\]}, n > 1 }` runs at `n = 1`; compiled it is refused, 'its where clause requires 1 > 1'. `NEW-D-6`; `tests/XXXSizeConditionWhereVariableWalk.test`.

The expected failure, through the harness:

    File XXXCoercionWhereVariableCondition.fss has 1 error.
     Saw expected failure
    OK (1 test)

and with the clause taken out for one run, then put back (the coercion's parameter was a `Tag[\U\]` in both runs; with `x: U` and no clause the program prints PASS):

    Expected failure: with the where clause removed the program compiles, and the harness reports the test red, 'Saw wrong failure'
    1) compiler_tests/XXXCoercionWhereVariableCondition(…)… AssertionFailedError: Saw wrong failure. compile

Walk refuses both coercions' programs for another reason, as 'RHS expression type Tag[\Sq\] is not assignable to LHS type Word': it applies no coercion with static parameters of its own except a numeral's, with a `where` clause or without. R-513 records that for a generic type's coercion; the note in `record.md` adds a plain type's.

## 7. Decisions

1. **Step 4 counts the lookup of a fresh name too.** Not taken: an uncounted environment for `makeFreshName`, since its answer does not depend on the read. That would be the one place where a reader has to know the rule again. The section allows a higher count if the time stays, and it does.
2. **The environment itself is wrapped, not the analyzer's accessors.** Decided by the section. Every reader outside the analyzer (`STypeChecker`, `Common`, `STypesUtil`, `SNodeUtil`, the overloading and the abstract-method check) then counts without an edit.
3. **`standing` is a method of `Sizes` in `SizeConditions.java`.** Not taken: a Scala function beside it, or one function over the whole clause. Walk's callers and the class `SizeConditions` are Java, and the two askers differ in what they do with a clause: one wants its first refusal in words, the other a yes or no.
4. **The conditions around are passed as a function**, asked for only where a condition is open, so that a condition decided by its numerals reads no scope and its answer stays shared, as before.
5. **Step 5 renames instead of instantiating.** Not taken: the smallest repair, to give the bound the type's parameters before `staticInstantiation`, as `OverloadingOracle.scala:191` does. It leaves the `where` clause and the lifted parameters uncompared. Two types that differ in either are not "the same but for the names of their static parameters". The idea of the team's function, alpha renaming, stands in its place.
6. **Step 2 leaves `IndexBuilder` as it is.** Its comment calls the comparison of names "very brittle"; the class is made in one place, and the audit found no program where it is wrong.

## 8. Points to report

- **An answer, a message or a class file that changes:** none in a program. One internal answer changes, as the section asks: `syntacticEq` of two types with static parameters, and with it `removeDuplicates`.
- **A place where two of the copies had answered differently:** section 5, with the words that no program shows it.

## 9. Facts

For FACTS: in `record.md`. Rules for the skills: none. Questions for the curator: none.
