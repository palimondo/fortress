# Rung Z of climb batch 44, run 2: an uncomputed size at the class loader, a reference to an overloaded name, a coercion under its object's clause

Three steps, each a commit of its own on `wip/rung-sizes-uncomputed-reference-coercion`, from 04d3f8648b: `a462bc6707` (R-1631), `f61d589656` (R-1632), `3dbeb1dae8` (R-1633). The skeptic's `52d5517752` completes the second, and its `478b921ff0` adds two expected failures (SKEPTIC.md). Paths of the code are under `ProjectFortress/src/com/sun/fortress/`, at the head.

## 1. An instance at a size that is not computed (R-1631)

**Wrong.** `mk[\0 - 1\]()` for `mk[\int e\](): Any = IBox[\2^e\](0)` made a class at 2^-1, and the program ran on. `Naming.refusedInstance` passed over every size that is no numeral, and an uncomputed size stays its postfix spelling.

**Now.** `refusedInstance` (`runtimeSystem/Naming.java:1414`) reads each size of a `nat` or `int` parameter by `readPostfix`, the one reader of that spelling. A size that is not computed is refused by `sizeOutOfKind`, in the words that a size out of range has, and shown as the checker and walk show it: 'the static argument 2^-1 is out of range for an int parameter, whose values are those of ZZ32, ...'. A size that still reads a name whose size is not known is passed over, as before.

The loader's stamp of a size read as a value had a refusal of its own for an uncomputed size, in the words of either kind, with the size in its postfix spelling. No instance reaches the stamp at such a size now, so that copy is gone (`runtimeSystem/MethodInstantiater.java:229`). I looked for a way round: a method's own size parameter, that of a generic object's method, a functional method's, one beside an `opr` parameter, a trait's default method, a closure in a generic function, an overloaded function. On the base each stops at the stamp; now each stops in `refusedInstance`, with the instance's name.

**The text.** `Specification/basic/trait-parameters.tex:96`: "These parameters are instantiated at runtime with numeric values." `Specification/basic/expressions/constant.tex:16-17` has the interpreter refuse such a power.

A `typecase` clause at such a type stops too: `y: IBox[\2^e\] => y.v` at `e = -1` ran on to `else` and printed 7 on the base. Now it is refused, as walk refuses it, and as both paths refuse a clause at a size out of range.

## 2. A reference to an overloaded name (R-1632)

**Wrong.** With `pick[\nat n\](): ZZ32 where { n > 1 }` beside `pick[\nat n\](x: ZZ32): ZZ32`, `app(pick[\0\])` for `app(f: () -> ZZ32)` compiled and died, 'Unable to read serialized data for ... Intersection'. The reference was refused only where no declaration meets its conditions; else it had the type of all of them.

**Now.** A reference with written static arguments is to the declarations that meet their conditions at them (`scala_src/typechecker/impls/Functionals.scala:2240-2250`). The others leave before the question for the kept type is asked, so the kept answers need no new part of a key. `app(pick[\0\])` is a static error, and `at5(pick[\1\])` for `at5(f: ZZ32 -> ZZ32)`, which is valid and died as well, runs.

An applicand keeps every declaration (`checkApplicand`, `:2122`): the call decides each one's conditions itself (`unmetCondition`), and its refusal names each. Without that, the refusal of `Tag[\6\]()`, pinned by the test beside, would lose 'its where clause requires 6 < 5'. In a loose juxtaposition, `Tag[\7\] ()`, each function before the last element is an applicand (`scala_src/typechecker/impls/Operators.scala:106`).

**What stays wrong.** Where two or more declarations meet their conditions, or have none, the reference passed as a value still dies at its run, as on the base (NEW-Z-2): `at5(pick[\2\])`, and `at5(pick[\1\])` with a third declaration `pick[\nat n\](x: String)`. Where one stays, the code can run the one that left (R-1587, below).

**The text.** `Specification/basic/trait-parameters.tex:417-419`: "A call of a functional or a method is a static error where a size condition of its declaration is false at the call's static arguments". A condition of the form `T extends Shape` leaves a declaration out of a written reference already: `staticInstantiation` drops it, on the base too (`app1(p[\String\])` ran). Size conditions now do the same.

## 3. A coercion that writes its object's type (R-1633)

**Wrong.** `coerce(y: Holder[\T\]) = BoxS[\T\](y.v.area())` in `object BoxS[\T extends Object\](a: ZZ32) where { T extends Shape }` was refused, 'Ill-formed type: BoxS[\T\]'. The desugarer lifts the coercion out of its object with its own clause alone. Two checks read a function's clause: that of the body read the object's too, since climb batch 42d; that of the types did not.

**Now.** Both ask one function, `STypesUtil.whereInside` (`scala_src/useful/STypesUtil.scala:515`; its callers `scala_src/typechecker/impls/Decls.scala:222` and `scala_src/typechecker/TypeWellFormedChecker.scala:358`). `Decls.liftedCoercionOwnerWhere`, which only the first used, is gone into it. The program compiles, runs, and gives what walk gives; so does a trait's coercion, one with a clause and static parameters of its own, and one of an imported object, which was refused already in its api. `BoxS[\NoShape\]` stays refused where it is used, and a coercion's body that needs a bound that the clause does not give stays refused.

**The text.** No passage refuses the program. `Specification/basic/trait-parameters.tex:373` puts the constraints on the static parameters of the declaration, and the coercion stands inside it.

## The tests

| test | what it asserts | base | now |
|---|---|---|---|
| `compiler_tests/IntPowerUncomputedInstanceRun` (new) | 1; the line after the call is not reached | red | green |
| `compiler_tests/IntPowerNegativeExponentRun` | the same for a size read as a value; its key has the new words | green on its old key | green |
| `compiler_tests/XXXSizeConditionWrittenCallRefusedCompiled` | `app(pick[\0\])` refused, a sixth part of its key | red | green |
| `compiler_tests/SizeConditionsCompiled` | `at5(pick[\1\])` is 6 | red at its run | green |
| `tests/WhereBoundCoercionWalk` (new, on the list of the gate's step 7) | 3, two coercions | green under walk, refused compiled | green on both |
| the same test, a seventh part of its key | `Tag[\7\] ()` refused in the condition's words | green | red at 0457dd2ba2, green since 52d5517752 |
| `compiler_tests/XXXCondExtendCoercionCompiled` (new) | a defect that stays, below | expected failure | expected failure |
| `compiler_tests/XXXWrittenReferenceOverloadedGeneric` (new, with its link test) | a defect that stays, below | expected failure | expected failure |
| `compiler_tests/XXXSizeConditionDispatchCompiled` (new, with its link test) | R-1587 in three forms | expected failure | expected failure |

**The failing run,** before any edit of the code. The lines echoed first, then those of `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh z-base ProjectFortress/compiler_tests IntPowerUncomputedInstanceRun.test XXXSizeConditionWrittenCallRefusedCompiled.test SizeConditionsCompiled.test`:

    Expected failure: IntPowerUncomputedInstanceRun red at its run: compile and link pass, the run prints REACHED and 'PASS: the instance at 2^-1 was made' and exits 0, where the key asks a non-zero exit and 'the static argument 2^-1 is out of range for an int parameter'
    Expected failure: SizeConditionsCompiled red at its run: it compiles and links, and the run dies at at5(pick[\1\]), 'Unable to read serialized data for ... Intersection'
    . run ProjectFortress/compiler_tests/IntPowerUncomputedInstanceRun (604ms) REACHED
    PASS: the instance at 2^-1 was made
    java.lang.Error: java.lang.Error: Unable to read serialized data for SizeConditionsCompiled...Intersection...
    Tests run: 7,  Failures: 3,  Errors: 0

The third failure of that run was my program's: a function named `k`, a name that a static parameter there has ('Variable k is already declared'). Renamed `pick`, on the same code:

    Expected failure: the function k, whose name a static parameter of the program shares, renamed pick; XXXSizeConditionWrittenCallRefusedCompiled red: refused with its five errors and none at app(pick[\0\]), so the new part of its key is unmet
    File SizeConditionWrittenCallRefusedCompiled.fss has 5 errors.
     Saw failure, but did not satisfy compile_err_WImatches; expected

The third step, by `harness-one.sh` and by `explorations/coordinator/tools/suite-compiled/run.sh` on a list of that program under the one library:

    Expected failure: tests/WhereBoundCoercionWalk passes under walk and fails compiled against the one library: compile exits 255, 'Ill-formed type: BoxS[\T\]'
    OK (1 test)
    FAIL	one	tests/WhereBoundCoercionWalk.fss	compile exit 255: File WhereBoundCoercionWalk.fss has 2 errors.

**The passing runs,** on the code of 3dbeb1dae8; those after the skeptic's edit are in SKEPTIC.md, section 4:

- `junit.sh z-pass2`, 200 `.test` files of `compiler_tests/` whose programs hold a `where` clause, a coercion, a size parameter or a reference with written static arguments, the ones above among them: 'Tests run: 291,  Failures: 1,  Errors: 0'. The one was `XXXCondExtendCoercionCompiled`, whose program used the reserved word `of`; with the name changed, `junit.sh z-x1`: 'Saw expected failure', 'OK (1 test)'; and with a coercion that needs no bound, `junit.sh z-x2`: 'Saw wrong failure', red as it must be. No code changed after these runs.
- `FORTRESS_LIBRARY=one junit.sh z-one ProjectFortress/one_library_tests`, 18 files with a `where` clause or a coercion: 'OK (42 tests)'.
- `suite-compiled/run.sh` on `WhereBoundCoercionWalk` and the 48 listed programs with a `where` clause or a coercion: 'LISTED	49	PASS 49	FAIL 0'.
- `library-build.sh` made the one library's fourteen components with the changed checker and the changed loader.

`IntPowerUncomputedInstanceRun` gives the same at one thread. The four refusals of the family give the same messages with `-Dfortress.analyzer.answers.cache=false`.

## The checker's time

`explorations/coordinator/tools/checker-count/run.sh`, once on the base build and then once on `3dbeb1dae8`, one after the other: 1m27.8s and 1m13.8s, user time 2m29s and 2m17s. `diff` of the two tables prints nothing (`#total 0` in both), nor does `diff` of the two `run.txt` after each tree's path is replaced. The change is no slower, so no profile. Machine: 4 processors, Intel Xeon at 2.10 GHz (family 6, model 207, 2100 MHz), booted 2026-12-23 14:38:23, load 6.7 and 6.1 at the starts, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`. No distance stage: the section does not ask for it.

## Decisions

1. **The object's clause is read by the checker, and does not enter the lifted coercion's header.** Way not taken: `CoercionLifter` joins the two clauses, one reading for all. The header also decides where the coercion applies (`CoercionOracle.whereHolds`, `scala_src/typechecker/CoercionOracle.scala:319`), and there an open size condition counts as not met. The object's own condition is to be left to the instance (`trait-parameters.tex:436-439`). So `w: Word[\k\] = o` in `SizeConditionsCompiled`'s `widen` would be refused, with `b <= 4` open (read in the code; no run shows it).
2. **An applicand keeps the failing declaration, a value does not.** Way not taken: it leaves in both. A call's answer is the same, but its refusal loses the reason, which a gated test pins. The function elements of a loose juxtaposition before its last are applicands too.
3. **The stamp's own refusal deleted.** Way not taken: kept as a second guard. It would be a copy that nothing reaches, with other words.
4. **The conditions of a conditional extension stay out of a coercion,** as climb batch 42d's rung Z4 left them. The section asks for the object's clause. See the defect below.

## Sentences of the specification made false

`Specification/appendices/changes.tex`, in the Effect of the size conditions' entry. My section gives me no text of the specification, so the record's writer corrects them.

- Lines 7599-7602, "but it accepts a reference with written static arguments to an overloaded name where only a declaration whose condition fails at them fits the place, which the interpreter refuses (row~1632 of the revival's gap ledger)." Now: "a reference with written static arguments to an overloaded name is to the declarations whose conditions hold at them."
- Lines 7621-7623, "but it makes an instance at a size that it cannot compute, a power at a negative exponent, where nothing in the instance reads that size as a value (row~1631)." Now: "it refuses in the same words an instance at a size that it cannot compute, as a power at a negative exponent (\nolinkurl{ProjectFortress/compiler_tests/IntPowerUncomputedInstanceRun.test})."

- Lines 7603-7605, "On the compiled path a call among overloads runs a declaration whose size condition is false at the call's static arguments, where the type checker types the call by another declaration (row~1587)", stay true, and hold now of a reference passed as a value too.

`grep -rn '~1631'` and `'~1632'` print these two places; `'~1633'` prints nothing.

## Points to report

- A size of the library's that the loader now refuses: none. No size in `Library/` or `ProjectFortress/LibraryBuiltin/` is written with a power (`grep -rnE '\[\\[^]]*\^'` prints nothing), and only a power can stay uncomputed.

No program of the library, no test or demo of the team's and no line of microGPT meets a new refusal in what I ran; the demos and the suites are the gate's.

## Defects found

- **A coercion does not see its object's conditional extensions** (NEW-Z-1 in record.md; `compiler_tests/XXXCondExtendCoercionCompiled`). In `object Box[\T extends Object\](a: ZZ32) extends { Sized[\T\] where { T extends Shape } }`, `coerce(y: Holder[\T\]) = Box[\T\](y.v.area())` is refused, 'No such method T.area.'; a method with this body compiles, and walk runs both. The specification has the conditions hold for "the declaration's members" (`trait-parameters.tex:460-463`). The same on the base. The repair is small, in `whereInside`, but a coercion checked so would also apply where the conditions fail, which is R-773's gap; so the two belong together.
- **A written reference to a name of several generic declarations, passed as a value, dies at its run** (NEW-Z-2 in record.md; `compiler_tests/XXXWrittenReferenceOverloadedGeneric`), with no size condition at all: `at5(pick[\2\])` for `pick[\nat n\]()` beside `pick[\nat n\](x: ZZ32)`, 'Unable to read serialized data for ... Intersection'. Walk runs it. The same on the base.
- **The compiled dispatch reads no size condition,** R-1587 (`compiler_tests/XXXSizeConditionDispatchCompiled`), now reached by a reference passed as a value: `via(pk[\3\], 0)` for `via(f: Object -> ZZ32, x: Object)`, `pk[\nat n\](x: ZZ32): ZZ32 where { n > 5 } = 1` beside `pk[\nat n\](x: Object): ZZ32 = 2`, prints 1 where 2 is right. The run died before this rung. The call `pk[\3\](0)` prints 1 on the base too. The row's new line says so; its repair is a parked step of a design.
- **Walk stops at a written reference where one of several declarations fails its condition,** R-1588: `g = pick[\1\]` stops, 'Function pick is not applicable: its where clause requires 1 > 1.', where the compiled path now takes the other declaration. A note for the row is in record.md.
- **A limit, no row.** Where an object and a function share a name and the object's own condition is false at the written arguments, the reference as a value is refused with the words for the object's type, also where the function would fit. The checker takes a constructor's reference as a use of its type, as before. Walk refuses it too.
