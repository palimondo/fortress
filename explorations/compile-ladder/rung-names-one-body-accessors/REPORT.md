# Rung G3: a dotted and a functional method of one name refused in one body too, and one predicate for a field's accessors

- problem: R-1516 (a one-body pair and a field beside a functional method of its name load on both paths) and R-1589 (a hidden field refused beside an inherited method), `ExprDisambiguator.scala:1096-1134` and `:1033-1082` at the base `e95e207f4e`
- spec: `Specification/advanced/overloading.tex:51-54` ("must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance"); `Specification/basic/traits.tex:763-765` (a hidden field has no implicit getter)
- precedent: the condition of `3f7d8ea903` (`git diff 3f7d8ea903 55114c94f4 -- ProjectFortress/src`, reversed), with the landed `oneSupertrait` clause kept (`ExprDisambiguator.scala:1118` now); the predicate follows the desugarer's `makeGetterSetters` (`compiler/desugarer/DesugaringVisitor.java:294-328` at the base) and `NodeUtil.isVarargsParam` (`nodes_util/NodeUtil.java:694`)
- deviation: the predicate reads a field's mutability as the desugarer did (its `var` or `settable` modifier, or an `LValue` initialized by `:=`), so the index now gives an object field initialized by `:=` a setter where it gave none (`scala_src/typechecker/IndexBuilder.scala:414-417`); the predicate is two functions, `declaresGetter` and `declaresSetter`, one rule in one place (`nodes_util/NodeUtil.java:702-720`)
- historical: `ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java`, `ProjectFortress/src/com/sun/fortress/compiler/desugarer/DesugaringVisitor.java`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala`, `ProjectFortress/compiler_tests/XXX9c.test`

## 1. What changed and why

Three commits on the base `e95e207f4e`, in the section's order; the tests came first (section 2) and each rides with its fix.

1. `66eb8c807e`, **one predicate for which fields declare a getter or a setter** (step 2). `NodeUtil.declaresGetter(Binding)` and `NodeUtil.declaresSetter(Binding)` (`nodes_util/NodeUtil.java:702-719`): a field declares a getter unless it is hidden, and a setter where it is settable or mutable (its `var` or `settable` modifier, or an `LValue` declared by `:=`), and a varargs parameter declares neither. Readers before: the desugarer's `makeGetterSetters` (both forms) through its own `hidden`, `settable` and `mutable` (`DesugaringVisitor.java:81-93` at the base) and its own `isVarargsParam` guard; the index's three readings (`IndexBuilder.scala:360-363`, `:398-401`, `:416-419` at the base). Readers after: the same places, each calling the predicate (`DesugaringVisitor.java:286-291`, `:299-306`, `:323-330`; `IndexBuilder.scala:359-362`, `:396-399`, `:413-416`); the desugarer's three helpers are deleted, having no other caller (a grep of `ProjectFortress/src`). 35 lines added, 35 removed.
2. `e930d6e011`, **R-1589** (step 3). `checkAccessorsBesideInherited` (`ExprDisambiguator.scala:1033-1082`) counted every field as a getter (its `field` made a getter member for each); it now makes a field's getter and setter members by the predicate (`:1040-1050`). A hidden field without a setter is then no accessor, and an object whose hidden field `x` stands beside an inherited method `x(s: String)` loads on both paths.
3. `2cee421129`, **R-1516** (step 4). `checkDottedBesideFunctional` (`ExprDisambiguator.scala:1094-1125`) refused a name only where `bodies(n).size > 1`, the members from two bodies or more; the test is gone and `bodies` with it (no other caller), so a pair declared in one body, and a field with an accessor beside a functional method of its name, are refused by the letter. The clause that leaves a type unrefused where it declares none of the members and one supertrait alone provides them (`oneSupertrait`, `:1118-1120`) stays, so a type below a refused trait is not refused again. Its own fields are read by the predicate (`:1103-1108`), whose only difference from the base's own reading is a varargs parameter, which the base counted. The unused import `JOption` went with the last reader. The team's `compiler_tests/XXX9c.test` pins the two new errors and 'has 38 errors.'.

## 2. The tests, failing on the base and passing after

Each failing run below ran on the base's code (the worktree before its first build) and ended before `66eb8c807e` was first built; each `Expected failure:` line is quoted as the call echoed it.

**`tests/DottedAndFunctionalOneNameRefused`**, the family's home, gains the one-body trait `V`'s refusal (the trait was there; the base loaded it), the field case `object F(j: ZZ32)` beside `j(self, x: ZZ32)` (the probe `explorations/compile-ladder/rung-walk-load-check-overloads/probes/FieldBesideFunctionalMethod.fss`) and `object S extends V end`, the type below a one-body pair that inherits it from it alone (the probe `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvDottedAndFunctionalOneBody.fss`). Its key is name binding's words, which both paths give: at least five refusals and none naming `S`, `load_exception_matches=(?s)(?!.*\\bS has a functional method)(.*must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance){5}.*`.

    Expected failure: the harness reports DottedAndFunctionalOneNameRefused red, walk's load exception holding the one-name refusal three times (O, P and R), not five with V and F, so load_exception_matches is unmet
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-names-one-body-accessors/h1 ProjectFortress/tests/DottedAndFunctionalOneNameRefused.fss ProjectFortress/tests/DottedAndFunctionalOneNameRefused.test ProjectFortress/tests/HiddenFieldBesideFunctionalMethod.fss
    . interpret tmp/rung-names-one-body-accessors/h1/tests/DottedAndFunctionalOneNameRefused
     Refused at load, but did not satisfy load_exception_matches; expected
        O has a functional method and a dotted method named m, ...
        P has a functional method and a dotted method named k, ...
        R has a functional method and a dotted method named k, ...

The compiled half, on the base under the one library (section 2a says why by `fortress compile`):

    Expected failure: the one-library compile of DottedAndFunctionalOneNameRefused refuses only O, P and R (three one-name refusals), so step 7's key {5} would be unmet
    $ cd ProjectFortress; FORTRESS_LIBRARY=one FORTRESS_CACHES=$PWD/../tmp/rung-names-one-body-accessors/cc-base-one ../bin/fortress compile tests/DottedAndFunctionalOneNameRefused.fss
    .../DottedAndFunctionalOneNameRefused.fss:22:8:
        R has a functional method and a dotted method named k, ...
    File DottedAndFunctionalOneNameRefused.fss has 3 errors.

After `2cee421129`, walk refuses exactly `O` (12:8), `V` (14:7), `P` (21:8), `R` (22:8) and `F` (27:8), and not `S` (`bin/fortress tests/DottedAndFunctionalOneNameRefused.fss`), and the harness passes it:

    . interpret tmp/rung-names-one-body-accessors/h1/tests/DottedAndFunctionalOneNameRefused  OK Saw expected refusal at load

**`compiler_tests/XXX9c.test`**, the team's (2009), over `Compiled9.c.fss`, its program unchanged: two lines added after the getter rule's line at `:66:18`, and the count respelled.

    Expected failure: the harness reports XXX9c red, its compile output holding no error at Compiled9.c.fss:77:8 and 'File Compiled9.c.fss has 36 errors.', so compile_err_equals is unmet
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests XXX9c.test
    File Compiled9.c.fss has 36 errors.
     Saw failure, but did not satisfy compile_err_equals; expected
    1) ProjectFortress/compiler_tests/Compiled9.c(...)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

The first run on `2cee421129` showed the refusals' span as `77:8-19`, not the `77:8` that the research and the brief wrote (G2's report gave `77:8-19`); the pinned lines were respelled to the span the checker prints, and the run passed:

    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh step4b ProjectFortress/compiler_tests XXX9c.test
     Saw expected failure
    OK (1 test)

XXX9c's pinned list, before and after (a changed line of a team test): before, 36 errors, none at `:77`; after, 38, the two added lines

    ${STATIC_TESTS_DIR}/Compiled9.c.fss:77:8-19:\n\
    \ ObjFunctional has a functional method and a dotted method named m, and a trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance.\n\
    ${STATIC_TESTS_DIR}/Compiled9.c.fss:77:8-19:\n\
    \ ObjFunctional has a functional method and a dotted method named x, and a trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance.\n\

and `File Compiled9.c.fss has 36 errors.` respelled `File Compiled9.c.fss has 38 errors.`. Its table (`Compiled9.c.fss:14-27`) and every other line are unchanged.

**R-1589's case, in `tests/HiddenFieldBesideFunctionalMethod`**, the hidden field's family home (a hidden field beside an inherited method of its name loads; the getter rule's own files are refusal programs, one refusal each): `trait Q` with `x(s: String)`, `object G(hidden x: ZZ32) extends Q end`, and `assert(G(5).x(s), "s!", ...)`.

    Expected failure: the harness reports HiddenFieldBesideFunctionalMethod red, walk refusing it at load with 'Getter/setter declarations should not be overloaded with method declarations.' at G's hidden field x
    . interpret tmp/rung-names-one-body-accessors/h1/tests/HiddenFieldBesideFunctionalMethod
     UNEXPECTED exception
    tmp/rung-names-one-body-accessors/h1/tests/HiddenFieldBesideFunctionalMethod.fss:16:17:
        Getter/setter declarations should not be overloaded with method declarations.
    Tests run: 2,  Failures: 2,  Errors: 0

    Expected failure: the one-library compile of HiddenFieldBesideFunctionalMethod refuses it, 'Getter/setter declarations should not be overloaded with method declarations.' at 16:17
    .../HiddenFieldBesideFunctionalMethod.fss:16:17:
        Getter/setter declarations should not be overloaded with method declarations.
    File HiddenFieldBesideFunctionalMethod.fss has 1 error.

After `e930d6e011`, and again on `2cee421129`'s code (built and run before its commit, so the harness's header names `e930d6e011`; `ant testSystem` ran them again on the commit, section 7) with the family (`GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`, `GetterInheritedBesideOwnMethod`, `SettableFieldBesideInheritedMethodRefused`, `setterTest`):

    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh ... (the seven programs)
    . interpret tmp/rung-names-one-body-accessors/h1/tests/HiddenFieldBesideFunctionalMethod
     OK (time = 3967ms)
    OK (7 tests)

The compiled halves after the change: section 7 (step 7's tool).

### 2a. Why the compiled halves on the base ran by `fortress compile`

The first try ran them through step 7's tool (`explorations/coordinator/tools/suite-compiled/run.sh` over a list of the two programs and `tests/setterTest.fss` under the one library, with the expected failures echoed). Its one-library build was killed: the machine ran at a load of 15 to 30 on four cores beside the batch's other agents, `AnyType` alone compiled in 282 s, and the kernel's log shows the out-of-memory kill of a JVM of 3.8 GB (`dmesg`: 'Memory cgroup out of memory: Killed process 24414 (java) total-vm:7870708kB, anon-rss:3862312kB'); the tool printed

    ONE-LIBRARY-NOT-BUILT	.../suite-base/one/library.txt
    MISSING	one	tests/DottedAndFunctionalOneNameRefused.fss	no result: its driver stopped

A second try stood at `FortressBuiltin` after 400 s of the tool's 900 s limit for the whole library, so I stopped it and compiled each program under the one library on the base with `fortress compile` (a refusal at name binding needs no library jar), the expected failures echoed first. Each refusal above is the base's.

## 3. The defect beside step 2: an object field initialized by `:=` had no setter in the checker

The desugarer and the index disagreed on one field: an object field declared `x: T := e`, without `var` or `settable`, whose `LValue` is mutable (`NodeFactory.makeLvs`, `nodes_util/NodeFactory.java:2546-2560`). The desugarer gave it a setter (its `mutable` read `LValue.isMutable`), and the index none (it read `isSettable || isVar`). So walk ran `o.x := 7` outside the object and the compiled checker refused it. On the base:

    $ bin/fortress ColonEqualFieldSetter.fss                    (walk; object O with x: ZZ32 := 0, then O.x := 7)
    1
    7
    PASS
    $ bin/fortress compile ColonEqualFieldSetter.fss
    .../ColonEqualFieldSetter.fss:10:3-10:
        O has no setter called x
    $ cd ProjectFortress; FORTRESS_LIBRARY=one bin/fortress typecheck tests/setterTest.fss
    .../setterTest.fss:34:3-22:
        Player has no setter called thisWon

One predicate cannot keep both answers. It takes the desugarer's, which is what both paths run (the desugarer's setters are in walk's tree and in the compiled class), so the compiled checker now gives the setter that the class already holds, and the paths agree (P-180). The team's own `tests/setterTest.fss` assigns such a field, `player.thisWon += 18` with `thisWon : ZZ32 := 0`, beside a `var` one. This is the reserved point "a field to which a path now gives an accessor otherwise after step 2" (section 6). Its gated assertion is the team's `setterTest` under walk (`testSystem`, section 7). Its compiled half cannot join step 7's list yet: under the one library `setterTest` now passes the checker and stops in the code generator at `:28`, `var x: ZZ32` declared without an initial value (R-1001), and under the prelude at `:21`, 'Function array1 is not defined.' (section 7). With `:28` given its initial value, the probe `SetterTestInitialized` compiles and runs under the one library on the new code, and the old code's checker refuses it, 'Player has no setter called thisWon' (section 10). By fork X18's rule the case waits in its home for R-1001's fix, and R-1001's notes carry it (record.md).

## 4. Where the fix belongs, and the precedent

`explorations/coordinator/map/spec-to-implementation.md`, "Feature by feature", row "getters and setters": the desugaring is shared (`compiler/desugarer/DesugaringVisitor.java`, `Shell.getGetterSetterDesugaring()` true on both paths), and name binding (`ExprDisambiguator`) runs on both paths (`modules-and-phases.md`, B.4). The predicate goes where all three readers reach, `nodes_util/NodeUtil.java`, beside `isVarargsParam`, as the section asks; the desugarer is Java under `compiler/`, the index and name binding Scala under `scala_src/`, and each already imports `NodeUtil`.

Ways the language and the tree offer for the predicate: (a) a static function in `NodeUtil` (taken); (b) a method of `Modifiers`, which cannot see an `LValue`'s `:=` flag or a varargs parameter, both on the node; (c) a method generated on `Binding` by `astgen/Fortress.ast`, a change of the syntax tree's definition for a rule that reads three fields; (d) the index's `FieldGetterMethod` as the authority, which the desugarer and name binding, running before the index of the desugared tree, cannot consult.

For R-1516 the precedent is the condition of `3f7d8ea903`, which the research names: refuse wherever the type has both. Its clause "where no single supertrait provides both" (`!provided.exists(ms => names(ms, false)(n) && names(ms, true)(n))`) became, at G2's skeptic, `oneSupertrait`, which also refuses a type that declares a member of the name beside a supertrait that provides the pair (F-580, "a one-body pair beside an own redeclaration of an inherited member of its name is refused"); I kept the landed clause, which is the "one supertrait provides both" clause in its reviewed form. The same defect repaired elsewhere: walk's copy of the rule was deleted by G2 (`OverloadedFunction.FunctionalMethodMeets.check`), so one site decides it; a grep for the rule's words finds no other (section 8).

## 5. What the specification settles

The letter refuses a pair in one body: "a trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance" (`advanced/overloading.tex:51-54`), the reading that the research of 2026-12-20 settled (`explorations/reviews/run3-questions-2026-12-20.md`, section 4.4) and its read confirmed (`run3-questions-fable-read-2026-12-20.md`, section 3). A field is a dotted method where it declares an accessor (`basic/traits.tex`, "Abstract Field Declarations"), and "a field declaration with the modifier hidden has no implicit getter method" (`traits.tex:763-765`), so a hidden field without `settable` is no dotted method, and no getter beside an inherited method.

No sentence of the specification is made false: no `\revision`, `\note` or Appendix I effect says what a path does with a one-body pair, a hidden field's getter or a `:=` field's setter (`grep -n -i 'dotted method\|hidden\|getter' Specification/appendices/changes.tex`). `grep -rn '~1516\|~1589' Specification --include=*.tex` prints nothing.

## 6. Points to report

- **Each test, failing on the base with its expected failure echoed, and passing after, on each path**: section 2 (walk by the harness, the compiled path by `fortress compile` on the base, section 2a) and section 7 (the compiled halves after, by step 7's tool).
- **The predicate as made**: `public static boolean declaresGetter(Binding field)` and `public static boolean declaresSetter(Binding field)`, with the private `isVarargsField(Binding)`, in `ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java:702-719`. Readers before and after: section 1, item 1 (the desugarer and the index) and items 2 and 3 (name binding's two checks: the getter rule read every field as a getter, and the one-name rule counted a varargs parameter). Copies deleted: `DesugaringVisitor.hidden`, `.settable`, `.mutable` and its varargs guard; the index's three inline readings; name binding's two inline readings.
- **Each refusal as made**: `ExprDisambiguator.checkDottedBesideFunctional` (`ExprDisambiguator.scala:1094`), its words unchanged, '<type> has a functional method and a dotted method named <n>, and a trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance.', now also for a pair in one body and an own field with an accessor beside a functional method; `checkAccessorsBesideInherited` (`:1033`), 'Getter/setter declarations should not be overloaded with method declarations.', now not for a hidden field. XXX9c's pinned count: 36 before, 38 after (section 2).
- **A field to which a path now gives an accessor otherwise after step 2** (a reserved point): the index gives an object field declared `x: T := e` a setter (section 3), so the compiled checker accepts `o.x := e` that walk ran; a hidden `:=` field gets one too (the skeptic's `SkHiddenMutable`: `O.x := 7` for `hidden x: ZZ32 := 1`, refused on the base, 'O has no setter called x', compiles and runs); at `2cee421129` the implicit setter also hid an explicit one of another type beside a `:=` field, a refusal that the base made and that the skeptic's fix `ea3f608116` restores (`SKEPTIC.md`, "Findings and fixes"); name binding no longer counts a hidden field as a getter (R-1589), nor a varargs parameter as a getter or a dotted method (a varargs object parameter is refused before name binding on both paths, 'Varargs parameters of objects are not allowed.', so no program reaches that case). No other field changes: the desugarer's answers are the predicate's for every binding whose `var` modifier comes with a mutable `LValue`, as every parser path makes it (`NodeFactory.makeLvs`).
- **A declaration of either library or a team test, beyond XXX9c's two errors, that the letter refuses** (fork X31): none. The count stage refuses nothing in the one library, the three suites are green with every team test, and the 52 demos reach their end (section 7); fork X31 had nothing to decide.
- **The suites, the count's and the distance's tables, the checker's timing**: section 7: `testQuick`, `testOneLibrary` and `testSystem` green, the demos 52 of 52; the count's table equal to the base's and the gate's, total 0; the distance 0, `DISTANCE SAME`, no site moved; the timing, its run.txt comparison and the second pass, which changed nothing.
- **The drift check's places**: section 8.
- **Each open row that cites a file I edited**: section 9.
- **A sentence of the skill made false** (the skeptic's correction): `references/interpreter.md:73`, that both paths load a pair that one declaration declares (record.md, "FACTS").
- **No competing declaration of a name the rung adds** (step 9): `grep -rn 'declaresGetter\|declaresSetter\|isVarargsField' ProjectFortress/src ProjectFortress/tests ProjectFortress/compiler_tests ProjectFortress/one_library_tests Library` prints the three declarations in `NodeUtil.java:707-719` and their readers alone; the test objects `V`, `S`, `F` and `G` are each declared once in their own component.

## 7. The suites, the stages and the checker's time

Every run below is on the code of `2cee421129`, the rung's last change of code; `8bf30acf91` after it adds only this report and `record.md`. Two launches worked the rung (section 14): the first ran `testQuick` and the count stage, the second ran the rest after the first was stopped.

**The suites** that a change of name binding, a phase that both paths run, asks (`tests-running.md`, "When to run a whole suite"; the research, section 4.4, item 3), one at a time:

    $ ant testQuick                      (the first launch, 23:45 to 00:32 UTC)
        [junit] Tests run: 105, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 838.116 sec
        [junit] Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 905.141 sec
        [junit] Tests run: 1697, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 2,836.804 sec
    BUILD SUCCESSFUL
    Total time: 47 minutes 32 seconds
    $ ant testOneLibrary                 (the second launch; the first launch's run was cut by its stop, its log without a verdict)
        [junit] Tests run: 892, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,597.883 sec
    BUILD SUCCESSFUL
    Total time: 26 minutes 45 seconds
    $ ant testSystem
        [junit] Tests run: 270, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 517.377 sec
        [junit] Tests run: 280, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 543.358 sec
        [junit] Tests run: 284, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 551.232 sec
        [junit] Tests run: 271, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 569.209 sec
    BUILD SUCCESSFUL
    Total time: 9 minutes 33 seconds

`testQuick` holds the team's `XXX9c` (`compile .../compiler_tests/Compiled9.c  Saw expected failure`); `testSystem` holds `DottedAndFunctionalOneNameRefused` ('OK Saw expected refusal at load'), `HiddenFieldBesideFunctionalMethod` ('OK (time = 1915ms)'), `setterTest` and the getter rule's four refusal programs, each OK.

**The demos** (`tests-running.md`, "Outside the gate": name binding is a phase both paths run), by the demo driver saved as `tmp/run-demos.sh`:

    $ bash tmp/run-demos.sh tmp/demos
    demos: 52 run, 52 reached their end

**The compiled halves after the change** (step 10's tool, under the one library, and `setterTest` under both):

    $ explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-names-one-body-accessors/suite-list.tsv - tmp/rung-names-one-body-accessors/suite tmp/rung-names-one-body-accessors/suite-out
    LISTED	4	PASS 2	FAIL 2	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    FAIL	one	tests/setterTest.fss	compile exit 1: Exception in thread "main" edu.rice.cs.plt.tuple.OptionUnwrapException
    FAIL	prelude	tests/setterTest.fss	compile exit 255: File setterTest.fss has 1 error.

Its `suite-out/verdicts.tsv` gives `tests/DottedAndFunctionalOneNameRefused.fss` PASS under the one library, 'refused at compile as its .test names' (five refusals, `O` at `:12:8`, `V` at `:14:7`, `P` at `:21:8`, `R` at `:22:8`, `F` at `:27:8`, 'File DottedAndFunctionalOneNameRefused.fss has 5 errors.', none of `S`), and `tests/HiddenFieldBesideFunctionalMethod.fss` PASS, compiled and run: the compiled halves of both tests after the change, where the base refused them (section 2). `setterTest` joins neither list: under the one library the checker accepts it now, and the code generator stops at `CodeGen.forLocalVarDecl` (`CodeGen.java:5989`, `d.getRhs().unwrap()`) on `var x: ZZ32` at `:28`, R-1001; under the prelude it stops at '`:21:17-30`: Function array1 is not defined.', which the prelude does not declare. The tool exits 1 because my list names `setterTest` as listed; the gate's list holds it under neither library, and no line of `explorations/compile-ladder/gate/suite-compiled.tsv` changes.

**The count stage** (`explorations/coordinator/tools/checker-count/run.sh`, the first launch): every api 0, `#total 0`, `#locations 0`, `#crash none`. Its table equals the base's (`diff tmp/count/base.txt tmp/rung-names-one-body-accessors/checker-count-postedit.txt` prints nothing) and the last landed gate's (`explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt`, `diff` prints nothing). No declaration of the one library is refused by the letter (fork X31's reserved point not reached for the library).

**The checker's time** (`compiler.md`, "The checker's time", steps 1 to 6; the first launch, in one session):

| run | tree | real | user | load average at the run |
|---|---|---|---|---|
| base | the base build `e95e207f4e` | 190.1 s (3m10.080s) | 261.4 s | 3.67 at its start (22:35 UTC) |
| change | `2cee421129` | 565.2 s (9m25.178s) | 279.0 s | 19.33 at its start, 15.62 at its end (23:26 to 23:35 UTC) |

The change ran beside the batch's other agents at a load of 15 to 20 on four cores, the base at about 4; I saw a real time three times the base's at five times its load, and a user time 7 percent above it. The tables are equal, and the two `run.txt` files are byte for byte the same once each tree's path is replaced by `TREE` and each scratch path by `SCRATCH` (`cmp tmp/rung-names-one-body-accessors/run-base.norm tmp/rung-names-one-body-accessors/run-change.norm` prints nothing). The second pass (step 3): a JFR profile of the count stage on `2cee421129` (`prof.jfr`, 23,470 execution samples, its table the same as `change`'s) puts the top frames in the generated walker and the syntax tree's conversion (`Walker.walkCases7$` 9.0 percent, `ASTGenHelper$.scalaify` 5.3, `Walker.walkCases0` 5.1, `walkCases2` 4.8, `walkCases4` 4.5, `walkCases5` 4.5, `walkCases1` 4.1, `walkCases3` 4.1); the rung's code is in 62 samples of `ExprDisambiguator` in all (0.26 percent), 3 of `checkDottedBesideFunctional`, 4 of `checkAccessorsBesideInherited`, 12 of `IndexBuilder` and 2 of `DesugaringVisitor`. No gain is there, so the pass changed no code, and `change`'s results stand for `pass`'s (step 4); no memo was added (step 5).

**The distance stage** (`explorations/coordinator/tools/distance/run.sh`): the first launch's run was killed by the kernel's out-of-memory killer at the batch's peak ('Memory cgroup out of memory: Killed process 7170 (java) total-vm:7798404kB, anon-rss:3217604kB', `distance-run-killed.txt`: 'rc=137'); the second launch ran it again on the same code, alone among its own runs:

    $ explorations/coordinator/tools/distance/run.sh tmp/rung-names-one-body-accessors/distance-postedit.txt tmp/rung-names-one-body-accessors/dist-post
    #total	0
    #crash	none
    #seconds	382	FortressLibrary 215
    $ explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42c/gate/distance.txt tmp/rung-names-one-body-accessors/distance-postedit.txt
    DISTANCE SAME   0

Every `#kind` row is 0, as in the last landed gate's table. No site moved: `dist-post/errors.tsv` holds its header alone, as the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` does.

## 8. The drift check's places

The diff adds or widens two decision sites:

1. **Which fields declare a getter or a setter**: `NodeUtil.declaresGetter` and `declaresSetter`. Searched `ProjectFortress/src` for the modifiers' reads (`grep -rn 'isHidden\|isSettable\|isMutable()\|\.isVar\b' ProjectFortress/src --include=*.java --include=*.scala`) and for the accessor makers (`grep -rn 'JavaFieldGetterMethod(\|JavaFieldSetterMethod(\|new FieldGetterMethod\|new FieldSetterMethod'`). Beyond the three places the section names, three more read a field's accessors, a finding, each outside this rung's files, reported for the batch after and not moved:
   - `scala_src/typechecker/ExportChecker.scala`: `equalAbstractMember` (`:1016-1027`, a field stands for an abstract getter where it is neither hidden nor private), `fieldByAccessors` (`:1037-1045`, an api field is satisfied by a getter unless hidden), `standsForField` (`:1049-1055`) and `needsSetter` (`:1057-1058`, `settable` or `var`). A3 edits this file in run 4.
   - `scala_src/typechecker/VarianceChecker.scala:163-178`, `verifyVarDecl`: a trait field's variance by whether it is hidden and settable, which reads a setter from `settable` alone, where the predicate also reads `var`.
   - `scala_src/disambiguator/ExprDisambiguator.scala:980-1016`, `partitionDecls`, counts every own field, hidden ones too, against the body's own dotted methods. That is the names chapter's rule for one scope (`basic/declarations.tex:582-596`: a field and a method of one name declared where their scopes overlap may not be overloaded), not a reading of the field's accessors, so it stays as it is.
   - `scala_src/disambiguator/ExprDisambiguator.scala:216-221`, in name binding's case of an object declaration, refuses a varargs object parameter that is not hidden, 'Varargs object parameters should not define getters.', and one that is `settable` or `var`, '... should not define setters.': the predicate's modifier rule copied, read on a varargs parameter, where the predicate answers that such a parameter declares neither. No program reaches it, since the parser refuses every varargs object parameter first, 'Varargs parameters of objects are not allowed.' (`parser/TraitObject.rats:198`; the probe `VarargsFieldBesideFunctional`, section 10, on the base and the new code alike), and its twin at `:127-131` stands inside a comment. It lies outside the two members of the file that this section names, so it is reported for the batch after, a settled fix: the unreachable refusal deleted with its commented twin (the consolidation's rule, `SKILL.md`, "Rules for every task"). The second launch found it by the search above.
   - Not readings of a field's accessors: `nodes_util/ApiMaker.java:169-182` (`forVarDecl` drops `var` from an object field in a generated api), `parser_util/SyntaxChecker.java:213` (a trait's hidden field without `settable` is a static error, `traits.tex:428`), and the index's `FieldGetterMethod` and `FieldSetterMethod` (`compiler/index/FieldGetterMethod.java:60`, `FieldSetterMethod.java:69`), which make an accessor's binding once the index chose it.
2. **Which types may have a dotted and a functional method of one name**: `checkDottedBesideFunctional`, widened to one body. Searched for the rule's words and for checks of a functional method beside a dotted one (`grep -rn -i 'functional method and a dotted\|functional method declaration and a dotted\|dotted method with the same name' ProjectFortress/src`): only this site. `OverloadingChecker.scala` reads dotted and functional methods as separate sets and decides nothing of the rule; walk's copy was deleted by G2.

With `bodies` gone, the field `in` of `STypesUtil.ProvidedMember` (`scala_src/useful/STypesUtil.scala:2330-2331`) has no reader left in the tree (`grep -rn '\.in\b'` over `scala_src`): it still takes part in a member's equality inside the provided sets. `STypesUtil.scala` is outside this section's files (Z4's and D4's in run 4, fork X34), so it is listed for the batch after.

## 9. Open rows that cite the files edited

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each:

- `ExprDisambiguator.scala`: R-92, R-147, R-167, R-852, R-50 (local and parameter shadowing, a repeated parameter name, comprehensions), at declarations this rung does not edit; R-1589, which this rung closes.
- `NodeUtil.java`: R-7, R-14, R-193, R-124, R-125 (operator words, numerals, the body's declaration order), none about fields' accessors.
- `DesugaringVisitor.java`: R-1360 (walk runs a getter called with `()`) and R-1513 (a field access `O.x` where an own `x()` keeps an inherited getter out; G4's in run 5 by fork X34), neither about which fields declare accessors; R-1589.
- `IndexBuilder.scala`: R-122 (`property` declarations).

Each stays: none is the rule this rung builds or the predicate (P-180; fork X3).

## 10. Programs run old against new

Under walk unless named, the old code by `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base42d <tree>/tmp/rung-names-one-body-accessors/old-caches`, the new by the worktree's `bin/fortress` on `2cee421129`'s build, each program under `timeout -k 5 120`, in one script (`tmp/rung-names-one-body-accessors/oldnew.sh`, its output `oldnew.txt`). The probes are in `tmp/rung-names-one-body-accessors/probes/`, the first two copied from the paths that R-1516 names.

| program | old | new |
|---|---|---|
| `RvDottedAndFunctionalOneBody` (trait `T` with `m(x: String)` and `m(self, x: ZZ32)`, `object O extends T`) | prints `dotted`, `functional` | refused at `:3:7`, 'T has a functional method and a dotted method named m, ...', and `O` not refused |
| the same, `fortress compile` | compiles (rc 0) | refused, 'File RvDottedAndFunctionalOneBody.fss has 1 error.' |
| `FieldBesideFunctionalMethod` (`object O(m: ZZ32)` with `m(self, x: ZZ32)`) | prints `5`, `3` | refused at `:3:8`, 'O has a functional method and a dotted method named m, ...' |
| the same, `fortress compile` | compiles (rc 0) | refused, 'File FieldBesideFunctionalMethod.fss has 1 error.' |
| `HiddenFieldOneBodyFunctional` (`object O(hidden m: ZZ32)` with `m(self, x: ZZ32)`) | prints `3`, `PASS` | prints `3`, `PASS`: a hidden field declares no accessor, so no dotted method `m` |
| `VarargsFieldBesideFunctional` (`object O(m: ZZ32...)` with `m(self, x: ZZ32)`) | refused, 'Varargs parameters of objects are not allowed.' | the same |
| `VarFieldSetter` (`O.x := 7` outside `object O` with `var x: ZZ32 = 0`) | prints `1`, `7`, `PASS` | the same (NEW-G3-1) |
| `ColonEqualFieldSetter` (the same with `x: ZZ32 := 0`) | prints `1`, `7`, `PASS` | the same |
| the same, `fortress compile` (the prelude) | refused at `:10:3-10`, 'O has no setter called x' | compiles (rc 0) |

The prelude's compiled run of `ColonEqualFieldSetter` on the new code stops before the setter, at the numeral `0`'s initializer: 'java.lang.Error: No class fortress.CompilerBuiltin$ZZ for the type ZZ' (`at ColonEqualFieldSetter.\=numeral\%init\%0(ColonEqualFieldSetter.fss:5)`), the prelude declaring no `ZZ` (`revival-changes.md`'s note on the prelude's gaps); under the one library the same program compiles and runs on the new code (below).

Under the one library (`FORTRESS_LIBRARY=one`, a copy of step 10's pristine one-library caches as `FORTRESS_CACHES`; `tmp/rung-names-one-body-accessors/onelib-probe.sh`, its output `onelib-probe.txt`), with `SetterTestInitialized` the team's `setterTest` whose `:28` reads `var x: ZZ32 = 0`, R-1001's workaround, and nothing else changed:

| program | old | new |
|---|---|---|
| `SetterTestInitialized`, `fortress typecheck` (old) and `fortress compile` then `fortress run` (new) | refused at `:34:3-22`, 'Player has no setter called thisWon' | compiles (rc 0) and runs, its four asserts passing (rc 0) |
| `ColonEqualFieldSetter`, `fortress compile` then `fortress run` (new) | (the prelude's refusal above) | prints `1`, `7`, `PASS` |

The tests of section 2 ran on the base by the harness and on the new code by the harness and the suites (sections 2 and 7).

## 11. Decisions

1. **The predicate takes the desugarer's reading of a mutable field, `var`, `settable` or `:=`**, where the index read `var` or `settable` alone. Ways not taken: the index's reading, which would drop the setter that the desugarer makes for a `:=` field from walk's tree and the compiled class, and so stop `o.x := 7` under walk, a team test among the programs (`tests/setterTest.fss:34`); a predicate with two readings, which is no consolidation. Evidence: section 3.
2. **The predicate as two functions, `declaresGetter` and `declaresSetter`, under one comment in `NodeUtil`**. Ways not taken: one function with a flag for the accessor's kind, which every reader would call twice with a literal; a function that answers a pair, which the Scala and Java readers unpack differently. Each reader asks the two questions apart (the index fills two maps).
3. **The place, `nodes_util/NodeUtil.java`**, as the section names. Ways not taken: `Modifiers`, the syntax tree's `Binding`, the index (section 4).
4. **The one-supertrait clause kept as landed (`oneSupertrait`)**, not 3f7d8ea903's literal `!provided.exists(...)`, which loads a type that redeclares a member beside a supertrait's pair. Way not taken also: a wider exemption, a type that declares none of the members and whose supertraits' members of the name all come from one body (a diamond over a refused trait), which no source asks for; the type is then refused again beside its trait, the program refused either way.
5. **The cases in the family's homes**: the one-body and field cases in `tests/DottedAndFunctionalOneNameRefused`, the hidden field in `tests/HiddenFieldBesideFunctionalMethod`. Ways not taken: a new file for either, which the curator's rule on families forbids (fork X18); the hidden case in a getter-rule file, each of which is a refusal program that cannot hold an accepted case; renaming `HiddenFieldBesideFunctionalMethod` to cover the dotted case, which would change step 7's list and F-580's citation for a name that still says what the file's first case checks.
6. **The family's key counts five refusals and excludes `S`**, so that a type below a refused trait refused again would turn it red. Way not taken: the key's former form at five, which a sixth refusal of `S` would pass.
7. **XXX9c's pinned span `77:8-19`**, as the checker prints it, not `77:8` as the research and the brief wrote it.
8. **The compiled halves on the base by `fortress compile`** where step 7's tool could not build the one library (section 2a).
9. **No byte oracle for step 2**: the section names the suites as the consolidation's proof; the desugarer's answers are unchanged for every binding the parser makes (section 6), and the change of the index decides no class file.
10. **The second launch ran nothing again whose log was whole**, the checker's timing among them, though its two runs stood at loads of about 4 and 15 to 20: the timing is a smoke test of one run of each tree (`compiler.md`, "The checker's time"), its tables and `run.txt` files equal, and the user times within 7 percent. Way not taken: both counts timed again on a quieter machine, a repeat of whole logs that the brief forbids.
11. **One command that starts a JVM at a time, under `nice -n 19`** (`session.md`, "Long commands", beside a batch), after the first launch's distance stage was killed for memory among many JVMs. Way not taken: the distance stage beside the suites, which the earlier kill weighs against.
12. **Step 10's list holds the team's `setterTest` under both libraries, the one program off the list that the change could make pass** (it passes neither, section 7) (the only program of `ProjectFortress/tests/` off the list that assigns a field through a dotted receiver, by a grep of `tests/*.fss` against `explorations/compile-ladder/gate/suite-compiled.tsv`), **and the two listed tests of this rung under the one library**, so that their compiled halves are seen after the change. Way not taken: the listed tests left to the gate, which would leave the point "passing after, on each path" unshown before the landing.

## 12. Defects and their homes

- R-1516, a pair in one body and a field beside a functional method of its name loaded: home 1, fixed, `tests/DottedAndFunctionalOneNameRefused` and `compiler_tests/XXX9c.test`.
- R-1589, a hidden field refused beside an inherited method: home 1, fixed, `tests/HiddenFieldBesideFunctionalMethod`.
- An object field initialized by `:=` had no setter in the compiled checker, where walk ran its setter (section 3): home 1, fixed by step 2; its gated assertion is the team's `tests/setterTest.fss:34` under walk, whose compiled half waits for R-1001 (`setterTest` under the one library now passes the checker and stops at R-1001's crash at `:28`; section 7), so a note on R-1001 carries the case (record.md) by fork X18's rule, and the probe `SetterTestInitialized` shows the compiled half today (section 10). No row of its own: it is fixed in the change that measured it.
- Both paths give a `var` field, and a `:=` field, an implicit setter, which `basic/traits.tex` gives a `settable` field alone (the probe `VarFieldSetter`: `O.x := 7` outside `object O` with `var x: ZZ32 = 0` prints 7 under walk and compiled on the base): home 3, a conflict between the specification's text and the team's implementations and `tests/setterTest.fss`, which asserts today's behaviour; the draft row NEW-G3-1 (record.md). Not changed: the predicate keeps both paths' answer.

## 13. Commands worked out

- The JFR profile of the count stage, read by frame: `JDK_JAVA_OPTIONS="-XX:StartFlightRecording=filename=$PWD/tmp/.../prof.jfr,settings=profile" explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, then `jfr print --events jdk.ExecutionSample prof.jfr` and a count of each sample's top frame and of the samples holding a frame of a named class (G2's form, section 7 of its report).

## 14. Two launches

Two launches of the worker role worked this rung. The first wrote the tests, saw each fail on the base, made the three commits of code (`66eb8c807e`, `e930d6e011`, `2cee421129`), ran `ant testQuick`, the count stage with the checker's timing and its profile, and committed this report with sections 7 and 10 pending (`8bf30acf91`); its `ant testOneLibrary` and its distance stage were cut, the distance by the kernel's out-of-memory kill at a load of 20 to 30 beside the batch's other agents, the suite by the stop of the run. The second, resumed from `8bf30acf91`, took over that head, changed no code, verified the commits against the section, ran nothing again whose log was whole (`testQuick`, the count stage, the timing, the profile, the failing runs on the base), and ran `ant testOneLibrary`, `ant testSystem`, the demos, the distance stage, step 10's tool and the programs of section 10, one command that starts a JVM at a time, then filled sections 7, 8 and 10. Its scratch keeps the first launch's cut logs as `testOneLibrary-killed.txt`, `distance-run-killed.txt` and `dist-post-killed/`.
