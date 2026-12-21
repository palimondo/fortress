# Rung G3: a dotted and a functional method of one name refused in one body too, and one predicate for a field's accessors

- problem: R-1516 (a one-body pair and a field beside a functional method of its name load on both paths) and R-1589 (a hidden field refused beside an inherited method), `ExprDisambiguator.scala:1096-1134` and `:1033-1082` at the base `e95e207f4e`
- spec: `Specification/advanced/overloading.tex:51-54` ("must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance"); `Specification/basic/traits.tex:763-765` (a hidden field has no implicit getter)
- precedent: the condition of `3f7d8ea903` (`git diff 3f7d8ea903 55114c94f4 -- ProjectFortress/src`, reversed), with the landed `oneSupertrait` clause kept (`ExprDisambiguator.scala:1118` now); the predicate follows the desugarer's `makeGetterSetters` (`compiler/desugarer/DesugaringVisitor.java:294-328` at the base) and `NodeUtil.isVarargsParam` (`nodes_util/NodeUtil.java:694`)
- deviation: the predicate reads a field's mutability as the desugarer did (its `var` or `settable` modifier, or an `LValue` initialized by `:=`), so the index now gives an object field initialized by `:=` a setter where it gave none (`scala_src/typechecker/IndexBuilder.scala:413-416`); the predicate is two functions, `declaresGetter` and `declaresSetter`, one rule in one place (`nodes_util/NodeUtil.java:702-719`)
- historical: `ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java`, `ProjectFortress/src/com/sun/fortress/compiler/desugarer/DesugaringVisitor.java`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala`, `ProjectFortress/compiler_tests/XXX9c.test`

## 1. What changed and why

Three commits on the base `e95e207f4e`, in the section's order; the tests came first (section 2) and each rides with its fix.

1. `66eb8c807e`, **one predicate for which fields declare a getter or a setter** (step 2). `NodeUtil.declaresGetter(Binding)` and `NodeUtil.declaresSetter(Binding)` (`nodes_util/NodeUtil.java:702-719`): a field declares a getter unless it is hidden, and a setter where it is settable or mutable (its `var` or `settable` modifier, or an `LValue` declared by `:=`), and a varargs parameter declares neither. Readers before: the desugarer's `makeGetterSetters` (both forms) through its own `hidden`, `settable` and `mutable` (`DesugaringVisitor.java:81-93` at the base) and its own `isVarargsParam` guard; the index's three readings (`IndexBuilder.scala:360-363`, `:398-401`, `:416-419` at the base). Readers after: the same places, each calling the predicate (`DesugaringVisitor.java:286-291`, `:299-306`, `:323-330`; `IndexBuilder.scala:359-362`, `:396-399`, `:413-416`); the desugarer's three helpers are deleted, having no other caller (a grep of `ProjectFortress/src`). 35 lines added, 35 removed.
2. `e930d6e011`, **R-1589** (step 3). `checkAccessorsBesideInherited` (`ExprDisambiguator.scala:1033-1083`) counted every field as a getter (its `field` made a getter member for each); it now makes a field's getter and setter members by the predicate (`:1040-1050`). A hidden field without a setter is then no accessor, and an object whose hidden field `x` stands beside an inherited method `x(s: String)` loads on both paths.
3. `2cee421129`, **R-1516** (step 4). `checkDottedBesideFunctional` (`ExprDisambiguator.scala:1094-1127`) refused a name only where `bodies(n).size > 1`, the members from two bodies or more; the test is gone and `bodies` with it (no other caller), so a pair declared in one body, and a field with an accessor beside a functional method of its name, are refused by the letter. The clause that leaves a type unrefused where it declares none of the members and one supertrait alone provides them (`oneSupertrait`, `:1118-1120`) stays, so a type below a refused trait is not refused again. Its own fields are read by the predicate (`:1103-1108`), whose only difference from the base's own reading is a varargs parameter, which the base counted. The unused import `JOption` went with the last reader. The team's `compiler_tests/XXX9c.test` pins the two new errors and 'has 38 errors.'.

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

After `e930d6e011`, and again on `2cee421129` with the family (`GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`, `GetterInheritedBesideOwnMethod`, `SettableFieldBesideInheritedMethodRefused`, `setterTest`):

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

One predicate cannot keep both answers. It takes the desugarer's, which is what both paths run (the desugarer's setters are in walk's tree and in the compiled class), so the compiled checker now gives the setter that the class already holds, and the paths agree (P-180). The team's own `tests/setterTest.fss` assigns such a field, `player.thisWon += 18` with `thisWon : ZZ32 := 0`, beside a `var` one. This is the reserved point "a field to which a path now gives an accessor otherwise after step 2" (section 6). Its test is the team's `setterTest` on step 7's list (section 7).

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
- **A field to which a path now gives an accessor otherwise after step 2** (a reserved point): the index gives an object field declared `x: T := e` a setter (section 3), so the compiled checker accepts `o.x := e` that walk ran; name binding no longer counts a hidden field as a getter (R-1589), nor a varargs parameter as a getter or a dotted method (a varargs object parameter is refused before name binding on both paths, 'Varargs parameters of objects are not allowed.', so no program reaches that case). No other field changes: the desugarer's answers are the predicate's for every binding whose `var` modifier comes with a mutable `LValue`, as every parser path makes it (`NodeFactory.makeLvs`).
- **A declaration of either library or a team test, beyond XXX9c's two errors, that the letter refuses** (fork X31): none; section 7.
- **The suites, the count's and the distance's tables, the checker's timing**: section 7.
- **The drift check's places**: section 8.
- **Each open row that cites a file I edited**: section 9.

## 7. The suites, the stages and the checker's time

SUITES-PENDING

## 8. The drift check's places

The diff adds or widens two decision sites:

1. **Which fields declare a getter or a setter**: `NodeUtil.declaresGetter` and `declaresSetter`. Searched `ProjectFortress/src` for the modifiers' reads (`grep -rn 'isHidden\|isSettable\|isMutable()\|\.isVar\b' ProjectFortress/src --include=*.java --include=*.scala`) and for the accessor makers (`grep -rn 'JavaFieldGetterMethod(\|JavaFieldSetterMethod(\|new FieldGetterMethod\|new FieldSetterMethod'`). Beyond the three places the section names, three more read a field's accessors, a finding, each outside this rung's files, reported for the batch after and not moved:
   - `scala_src/typechecker/ExportChecker.scala`: `equalAbstractMember` (`:1016-1027`, a field stands for an abstract getter where it is neither hidden nor private), `fieldByAccessors` (`:1037-1045`, an api field is satisfied by a getter unless hidden), `standsForField` (`:1049-1055`) and `needsSetter` (`:1057-1058`, `settable` or `var`). A3 edits this file in run 4.
   - `scala_src/typechecker/VarianceChecker.scala:163-178`, `verifyVarDecl`: a trait field's variance by whether it is hidden and settable, which reads a setter from `settable` alone, where the predicate also reads `var`.
   - `scala_src/disambiguator/ExprDisambiguator.scala:980-1016`, `partitionDecls`, counts every own field, hidden ones too, against the body's own dotted methods. That is the names chapter's rule for one scope (`basic/declarations.tex:582-596`: a field and a method of one name declared where their scopes overlap may not be overloaded), not a reading of the field's accessors, so it stays as it is.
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

Under walk unless named, the old code by the base worktree before the first build, the new on `2cee421129`:

PROGRAMS-PENDING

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

## 12. Defects and their homes

- R-1516, a pair in one body and a field beside a functional method of its name loaded: home 1, fixed, `tests/DottedAndFunctionalOneNameRefused` and `compiler_tests/XXX9c.test`.
- R-1589, a hidden field refused beside an inherited method: home 1, fixed, `tests/HiddenFieldBesideFunctionalMethod`.
- An object field initialized by `:=` had no setter in the compiled checker, where walk ran its setter (section 3): home 1, fixed by step 2, its test the team's `tests/setterTest.fss` on step 7's list (section 7). No row: it is fixed in the change that measured it.
- Both paths give a `var` field, and a `:=` field, an implicit setter, which `basic/traits.tex` gives a `settable` field alone (the probe `VarFieldSetter`: `O.x := 7` outside `object O` with `var x: ZZ32 = 0` prints 7 under walk and compiled on the base): home 3, a conflict between the specification's text and the team's implementations and `tests/setterTest.fss`, which asserts today's behaviour; the draft row NEW-G3-1 (record.md). Not changed: the predicate keeps both paths' answer.

## 13. Commands worked out

- The JFR profile of the count stage, read by frame: `JDK_JAVA_OPTIONS="-XX:StartFlightRecording=filename=$PWD/tmp/.../prof.jfr,settings=profile" explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, then `jfr print --events jdk.ExecutionSample prof.jfr` and a count of each sample's top frame and of the samples holding a frame of a named class (G2's form, section 7 of its report).
