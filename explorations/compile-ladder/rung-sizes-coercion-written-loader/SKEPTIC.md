# Skeptic's check of rung Z4, climb batch 42d: sizes, their fourth rung

Verdict: **approved**, with four defects repaired and two trims, none contested. Head judged: `3534825660`. The rung's readings are right, the open condition at a constructor call among them, which departs from the section's words. Four kinds of program that it did not run showed a change incomplete or wrong: a constructor call of an imported object, a function that shares an object's name, a constructor passed as a value, and a generic function whose size the receiving arrow type fixes. One launch of this role; two launches of the worker, as REPORT.md says.

My programs are under `tmp/rung-sizes-coercion-written-loader/skeptic/p/`, not committed, and their text is quoted where a finding rests on it. Each was compiled and run by the base's code (`old-fortress.sh /home/user/fortress-base42d <tree>/tmp/old-caches compile P.fss`, then `run P`), by the rung's (`bin/fortress compile P.fss`, `bin/fortress run P`) and under walk (`bin/fortress P.fss`), each under `timeout -k 5 120`. The diff shows no mutable variable, field, atomic block or library state, so one thread.

## 1. Findings, and what I did

**F1. An imported object's constructor call still had its open condition refused; fixed, `2f316ee46a`, settled.** `namesConstructor` looked the name that the call writes up in the trait table, `Pack`, where an imported object stands under its api, `SzLibA.Pack` (`Functionals.scala:221-222`, `:267-276` at `3534825660`). So R-1585 was closed for an object of the unit alone. SkImported, `pi[\nat j\](b: Bytes[\j\]): Pack[\j\] = Pack(b)` and `pw`, the same with `Pack[\j\](b)`, of an api's `object Pack[\nat k\](b: Bytes[\k\]) where { k < 4 }`, on the worker's head:

    SkImported.fss:4:41-46: Could not check call to function Pack
    - [\j\]SzLibA.Bytes[\k\]->SzLibA.Pack[\k\] is not applicable: its where clause requires j < 4, which nothing here states.
    SkImported.fss:5:41-47: Could not check reference to function Pack
    - [\j\]SzLibA.Bytes[\j\]->SzLibA.Pack[\j\] is not applicable: its where clause requires j < 4, which nothing here states.

Walk prints 4, 5, 1, 2 and PASS; so does the compiled run after the fix. The checker now tells a constructor by the overloading's unambiguous name (`isConstructor`, in `STypesUtil.scala:492-495` since `60a364e973`), which is the object's, with its api (`compiler/index/Constructor.java:90-92`, `compiler/disambiguator/TopLevelEnv.java:451-475`). Settled by `Specification/basic/trait-parameters.tex:398` and `:414`, which except no imported type. Test: `compiler_tests/SizeConditionsCompiled` (`frameInferred`, `frameWritten`) with the new api and component `SizeConditionsApi`.

**F2. A function or a functional method that shares an object's name lost its own condition, a regression of the rung; fixed in the same commit, settled.** By the same look-up, `Foo(b, 1)` counted as a constructor call where `Foo` also names an object, so the function's open condition was left to an instance that is never made. SkObjNameFn, `Foo[\nat n\](b: Bytes[\n\], c: ZZ32): ZZ32 where { n < 4 } = n` beside `object Foo[\nat k\](c: ZZ32) where { k < 4 }`, `via[\nat j\](b: Bytes[\j\]): ZZ32 = Foo(b, 1)`, called at 5:

| code | result |
|---|---|
| base | refused, '[\j\](Bytes[\n\], ZZ32)->ZZ32 is not applicable: its where clause requires j < 4, which nothing here states.' |
| worker's head | compiles; the run prints REACHED, 5, PASS, the function run where its condition is false |
| walk | 'Failed to find any matching overload' |
| fixed | refused, in the base's words |

SkObjNameInferred, the same with a functional method, gives the same three answers. A written call of such a name, `Foo[\5\](P, Bytes[\5\](0))` (SkObjNameWritten), was accepted already on the base and is refused now, 'requires 5 < 4.', as under walk. Functions beside a constructor are the team's own form (`Specification/basic/objects.tex:260-262`, "Multiple factory functions can be defined by overloading an object constructor with functions"; `Library/QuickCheck.fss:66`, `:835`). Settled by `trait-parameters.tex:395` and `:409`. Tests: `Tag` in `XXXSizeConditionOpenCallRefusedCompiled` and in `XXXSizeConditionWrittenCallRefusedCompiled`.

**F3. A constructor's reference passed as a value decided nothing; fixed, `72bbad6b1c`, settled.** SkCtorRef, `mk5(Pack[\5\])` for `mk5(f: Bytes[\5\] -> Any)`: the base and the worker's head compile it, and the run stops at the class loader, 'SkCtorRef$Pack⟦5⟧ does not meet the where clause of its type: 5 < 4.' The report's words, "An object's condition stays with its type's use", hold of a call, whose result type the well-formedness check reads, and not of this reference, whose arrow type it did not read. The section's step 4 settles it, a written reference "decides its declaration's conditions where it is made, as a call does", with `trait-parameters.tex:398`; walk refuses the reference, 'Pack[\5\] does not meet the where clause of Pack: 5 < 4.' The well-formedness check now takes a constructor's reference as a use of its object's type (`TypeWellFormedChecker.scala:441-447`), so the refusal has the type's words, a written constructor call keeps its own, and an open condition is left to the instance, as the worker's reading has it. SkCtorRefInferred, `mk5(Pack)`, is refused alike. A variable bound to a constructor's reference and applied where the condition is open, `h = Pack[\j\]` and `h(b)` (SkCtorVar), compiles and runs as before; so does an object of a type parameter and a size that shares its name with a function (SkSharedGeneric). Test: `make(Word[\10\])` in `XXXSizeConditionTypeRefusedCompiled`.

My first form of this fix, in `2f316ee46a`, decided the condition at the reference in a call's words, and so changed the refusal of every written constructor call. I ran the listed size programs of the gate's step 7 on it, and `tests/SizeConditionTypeRefusedWalk` failed: 'refused at compile, not as its .test names: load_exception_contains=does not meet the where clause of Word: 9 <= 4.' `72bbad6b1c` replaces it. `TypeWellFormedChecker.scala` is not among the section's files, and no section of this run gives it to a rung; it is a point below.

**F4. A reference whose static arguments the receiving arrow type fixes decided nothing; fixed, `fd58be1107`, settled.** R-1586's sibling, in `instantiatedReference`. SkRefInferredVar, `h: Bytes[\5\] -> ZZ32 = g` for `g[\nat n\](b: Bytes[\n\]): ZZ32 where { n < 4 } = n`: the base and the worker's head print REACHED, 5, PASS; walk refuses it, 'RHS expression type g[\n\] is not assignable to LHS type Bytes[\5\]->ZZ32'. It is now refused, '[\5\]Bytes[\n\]->ZZ32 is not applicable: its where clause requires 5 < 4.' As an argument, `app5(g)`, it makes the call not applicable, in the callee's words. SkRefInferredOk, where the condition holds or a clause around states it, prints 3, 2 and PASS on both paths, as before. Settled by `trait-parameters.tex:389-391`, "decided at each instance of its declaration at that instance's static arguments", and by P-180. An open condition there is refused by item 682's default, as the worker's written reference refuses it: SkRefInferredOpen, which walk runs, compiled before and does not now, a reserved point. Tests: `atZero` in `XXXSizeConditionFunctionRefusedCompiled`, `smallOfAny` in `XXXSizeConditionOpenCallRefusedCompiled`.

**T1. Trim, `f4b84fe661`: the stamp folded a size a second time.** `MethodInstantiater`'s stamp called `Naming.foldSize` on a size that the translation of the name had folded with the instance's sizes (`runtimeSystem/InstantiationMap.java:348`), so the call answered its argument. Deleted; the refusal is as the worker made it. SkUncomputed, `isz[\3 2^e + 1\]`, prints 25 at `e = 3`, on the base too, and refuses at `e = 5000`, before and after.

**T2. Trim, `60a364e973`.** `72bbad6b1c` told a constructor in the well-formedness check by comparing two names, a second reading of what `isConstructor` tells. The function moved to `STypesUtil.scala`, a file of the section, and both checks call it.

**F5. Records.** record.md's findings 1 to 4, its hand-over for F-547, F-140 and the skill, and its Revival change now say what the code does; two rows are new (section 4). REPORT.md has one paragraph of corrections under its head and one in section 9, and the rest of the worker's account stands as written.

## 2. The tests of my fixes, seen failing first

On the worker's head, 13:15 UTC, each line echoed before the harness command in the same call:

    Expected failure (the worker's head): SizeConditionsCompiled red: its compile refused, 'j < 4, which nothing here states' at the inferred Frame(t) and at the written Frame[\j\](t) of the imported object, its link and run failing after it
    Expected failure (the worker's head): XXXSizeConditionWrittenCallRefusedCompiled red: refused with 1 > 1, 2 > 2, 3 > 3 and 0 > 1, but with neither 6 < 5 at Tag[\6\]() nor 5 < 4 at make(Cap[\5\]), so the WImatches key is unmet
    Expected failure (the worker's head): XXXSizeConditionFunctionRefusedCompiled red: refused with 1 > 1 but not with 0 > 1 at atZero(halfWidth), so the key is unmet
    Expected failure (the worker's head): XXXSizeConditionOpenCallRefusedCompiled red: refused with k > 0 but with neither m > 2 at Tag(w, 1) nor q < 2 at small(w) in AnySmall's coercion, so the key is unmet

`ONE_JVM=1 .../merged-tests/junit.sh sk1 ProjectFortress/compiler_tests SizeConditionsCompiled.test XXXSizeConditionWrittenCallRefusedCompiled.test XXXSizeConditionFunctionRefusedCompiled.test XXXSizeConditionOpenCallRefusedCompiled.test`: 'Tests run: 6,  Failures: 6,  Errors: 0', each as stated.

Three cases changed after that run. `atZero(halfWidth)`, an argument, is refused in the callee's words, which name no condition, so the case became `atZero: Word[\0\] -> ZZ32 = halfWidth`. The coercion's case was dropped: a coercion's static parameter that shares the name of a variable of its trait's clause is no valid program (section 4), and `smallOfAny` took its place. `make(Cap[\5\])` became `make(Word[\10\])`, in the family of a type's refusal, with F3's last form. Each of the three concerns a reference on which the worker's head and the base give one answer (SkRefInferredVar and SkCtorRef, above), and was run on the base's code, `old-fortress.sh ... junit`:

    Expected failure (the base's code, where an inferred reference is accepted as on the worker's head): XXXSizeConditionFunctionRefusedCompiled red: refused with 1 > 1 but not with 0 > 1 at atZero's halfWidth
    Expected failure (the base's code): XXXSizeConditionOpenCallRefusedCompiled red: refused with k > 0 and with m > 2, which the base decides, but not with q < 2 at f's small
    Tests run: 2,  Failures: 2,  Errors: 0
    Expected failure (the base's code, whose verdict on a constructor's reference is the worker's head's): XXXSizeConditionTypeRefusedCompiled red: refused with 'Word[\9\] does not meet ... 9 <= 4' but not with 10 <= 4 at make(Word[\10\])
    Tests run: 1,  Failures: 1,  Errors: 0

Passing, on the final code, `60a364e973`: `junit.sh sk7 ... SizeConditionsCompiled.test IntPowerNegativeExponentRun.test XXXSizeConditionWrittenCallRefusedCompiled.test XXXSizeConditionFunctionRefusedCompiled.test XXXSizeConditionOpenCallRefusedCompiled.test XXXSizeConditionTypeRefusedCompiled.test XXXSizeConditionPowerRefusedCompiled.test`: 'OK (11 tests)'.

The tests of the changed mechanism, on the same code: 66 files of `compiler_tests/` whose programs state a size condition or whose names say a function reference, a written static argument, a `where` constraint, a conditional extension or a numeral coercion, `junit.sh sk4`: 'OK (99 tests)'. With `FORTRESS_LIBRARY=one`, `junit.sh sk5 ProjectFortress/one_library_tests OneLibraryComponents.test NatWrittenChecker.test ExpectedTypeChoiceWrittenRungT.test`: 'OK (18 tests)', the fourteen components of the one library compiled by the changed checker, so no declaration of the library meets a new refusal.

The eleven listed programs of the interpreter's suite on the compiled path that hold a size condition, `explorations/coordinator/tools/suite-compiled/run.sh` with their lines of the worker's list, under the one library, on `72bbad6b1c`: 'LISTED	11	PASS 11	FAIL 0	LEAVES 0	GONE 0'. `60a364e973` after it moves one function; on it, `FORTRESS_LIBRARY=one bin/fortress typecheck ProjectFortress/tests/SizeConditionTypeRefusedWalk.fss` gives the same error at the same place as at the worker's head, 7:14-16, 'Word[\9\] does not meet the where clause of Word: 9 <= 4.'

No whole suite: I started `ant testQuick` at 13:40, on `f4b84fe661`'s code, as my brief asks after a fix, and stopped it at 14:00, when the skill's rule changed (`b00817dca2` and `281a4e34d1`, 13:56 and 13:59 UTC, by the curator's words: in a climb batch no role runs a whole suite, also where a brief asks one). Its othercompiler and library tracks had ended, 105 and 69 tests with no failure; the compiler track had not. The suites are the gate's.

## 3. What I checked

1. **The tables.** The worker's count tables, base and change, are equal, and equal to `climb-batch-42c/gate/checker-count.txt`: `#total 0`. `compare.sh` on its distance table prints 'DISTANCE SAME   0'. Its stages started after its last change of code (`57d03643e3`, 23:16 UTC): the change's count ended about 23:46, the distance stage ran from 06:01. My own count stages, one session, load 12 to 24: base 5m35.9s real, 3m25.8s user; the worker's head 6m06.5s real, 3m34.4s user, `#total 0` in both. My two tables are equal, and mine of the head equals the worker's; the `run.txt` files of my base, my head and the worker's change are equal after each tree and scratch path is replaced (34 lines). The worker's times were 9m32s and 8m12s, the change the faster; mine have it the slower by 9%: noise, no slowdown. The report's tables are those of the worker's head; I ran no stage after my fixes.
2. **Test first.** The first run of the tests is the worker's call `ed1S11`, 22:46:09, its three "Expected failure:" lines echoed before the harness command, and its output shows the lines that `recordedFailure` quotes, 'Tests run: 7,  Failures: 5'. The first edit of code is 22:47:47 and the first build after it. The respelled test was run red on the base again (`55rXNY`, 23:03). The last run after the last edit is `uprqzc`, 23:15, 'OK (7 tests)'.
3. **The diff,** line by line: findings F1 to F4 and T1. `liftedCoercionOwnerWhere` reads the owner as `compiler/index/Coercion.java:60-72` does. SkTraitCoerce, a trait's coercion, one with a static parameter and a clause of its own, prints 6 and 31 compiled; walk prints 6 and stops at the second, R-513. SkCoerceOpenFail, a coercion whose target fails its condition at the instance, stops at the loader before the coercion's call runs, as under walk.
4. **R-1585's reading.** I read the specification, item 682 and run 3's record as the worker does (REPORT.md, section 4). `RECORD.md:262` of climb batch 42c settles R-1585 "by `trait-parameters.tex`, "Where Clauses"", and `changes.tex:7432-7435` names the inferred call's refusal as the departure. The section's steps 1 and 3 ask the refusal of a program that the gated `SizeConditionsCompiled` holds. No second reading stands.
5. **The three homes.** The worker's three rows are as measured: I read its probes and their outputs. Fork X18 keeps each case for the rung that fixes it.
6. **The provenance lines,** each opened: they say what they claim. The specification's sentences made false are the three that the report lists, one of them reworded for F4.

## 4. Defects that my programs measured, not repaired here

- **NEW-Z4-4**, in record.md: a coercion that writes its object's type is refused where the object's clause constrains a type parameter (SkCoerceTypeWhere): walk prints 9, 16 and PASS. The body's type check has the object's clause since this rung; the well-formedness check, `TypeWellFormedChecker.scala:333-342`, has not. No size condition is involved, and the file is not the section's, so it is not widened into.
- **NEW-Z4-5**, in record.md: a written reference to a functional method of a generic trait, passed as a value, is refused, where walk prints 3 (SkLiftedFmRefOk).
- **A static parameter named as a variable of the trait's `where` clause** is accepted on both paths, where one named as the trait's own static parameter is refused, 'Variable k is already declared.' SkShadowMethodWhere: `trait AnyW comprises { W[\q\] } where [\nat q\] { q < 4 }` with `m[\nat q\](x: Bytes[\q\]): ZZ32 = under4(x)` compiles on the base and prints 42 at 5, the clause's `q < 4` read as the method's. `Specification/basic/declarations.tex:533`, "No other shadowing is permitted in a Fortress program", makes the program invalid. R-1592's claim holds the case, and rung A3 closes R-1592 in this run, so I file no row: for the gather, below. A coercion's own parameter so named is accepted too (SkShadowType on the base, SkShadowSize on the rung's head, which reads the type's clause inside the coercion's); the order matters to no valid program.

## 5. The drift check

- **Which overloading is a constructor** (the declaration that a call runs): `STypesUtil.isConstructor`, one function for the call, the reference and the well-formedness check (T2). `grep -rn 'ObjectTraitIndex'` over `scala_src/` and `compiler/`: no other place asks it of a functional; `overloading/OverloadingOracle.scala:147` asks it of a type.
- **A size condition's decision**: by `SizeConditions.decide` at each place; at a call, inferred or written, and at a function's or a method's reference, written or inferred, by `unmetCondition`; at a type's use, a constructor's written call and its reference among them, by `firstFalse` (`TypeWellFormedChecker.scala:409`); at a coercion in `CoercionOracle.scala:275-283`. The test that a clause around states an open condition is written twice, `Functionals.scala:260` and `CoercionOracle.scala:283`, as the worker reports, for the batch after.
- **A size's display**: `showSizeOp` in the checker, in walk and in `ErrorMsgMaker`. The loader's stamp still shows an uncomputed size by its postfix spelling, `3⎆2⎆5000⎆^⎆ ⎆1⎆+` in SkUncomputed, where walk shows `2^5000`. The reader that has the shown form is private to `Naming.java`, rung N's file, as the worker reports; for the batch after, with NEW-Z4-2.
- **The loader's rewrite**: the stamp folds nothing itself after T1; `InstantiationMap` folds a size once, where it translates a name.

## 6. The failure-mode question

The rung turns no loud failure into a quiet value: the stamp's `NumberFormatException` becomes a `java.lang.Error` that names the size and the kinds. F2 was one, a static refusal turned into a run with a false condition, and is repaired.

## 7. The curator's three criteria

- **Speed.** `isConstructor` is one memoised look-up for each candidate that applies; `unmetAtReference` reads the clause of each overloading once, and the well-formedness check reads one more type for each constructor's reference. The worker's profile has 3 of 13,348 samples in the change; my timing shows no slowdown. The generated code is unchanged but for an uncomputed size, which stopped the program before.
- **Size.** My commits add 15 lines of code and comment to the checker, net of what they delete; T1 takes out a call that did nothing.
- **Correctness.** With F1 to F4: sections 1 and 2.
