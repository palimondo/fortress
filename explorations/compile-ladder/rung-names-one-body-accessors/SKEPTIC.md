# Skeptic of rung G3: a dotted and a functional method of one name in one body, and one predicate for a field's accessors

Head judged: `72bce0ac0a`. One launch of this role. Verdict: **approved**, with one defect of the change fixed, and corrections of the record. No fix is contested.

R-1516 and R-1589 are repaired as the section and the research of 2026-12-20 ask, on both paths, with their tests first. Step 2's predicate gave a field declared `x: T := e` a setter in the index, and there it hid an explicit setter of another type, so the checker lost a refusal that the base makes; the index now keeps an explicit accessor.

My programs are in `tmp/rung-names-one-body-accessors/skeptic/p/`, not committed. "Old" is the base `e95e207f4e` by `old-fortress.sh`, "new" the worktree's build. "One" is `FORTRESS_LIBRARY=one`.

## Findings and fixes

1. **Defect of the change, fixed in `ea3f608116`, settled: the index wrote a field's implicit getter and setter over an explicit one of its name.** The desugarer makes none beside an explicit one (`hasExplicitGetter`, `hasExplicitSetter`); the index did not ask (`IndexBuilder.scala:359-362`, `:395-398`, `:412-416` at the worker's head). On the base that hid nothing for a `:=` field, which had no setter there. With the predicate it does:

       object O
         x: ZZ32 := 0
         setter x(v: String): () = do x := 7 end
       end

       $ old typecheck SkSetterMismatch.fss (one)
       SkSetterMismatch.fss:5:3-10:
           The parameter type of a setter must be the same as
           the return type of a getter with the same name, if any.
       $ new compile, then run, at 72bce0ac0a (one)
       rc=0
       ran

   The same three readings hid an explicit accessor beside a `var`, a `settable`, a parameter's or a trait's field, and an explicit getter beside any field, on the base too: `O.x` for `x: ZZ32 = 5` beside `getter x(): Any` was typed `ZZ32` and died, `NoSuchMethodError: 'FZZ32 SkExplicitGetterNoTrait$O.x()'`, where walk runs it. The fix is `putIfAbsent` for `put` at the six lines; the explicit accessors are added first, as the team's comment says ("FnDecls should be handled before VarDecls").
   Settled by `Specification/basic/traits.tex:751-754` and `:768-772`: a field has an implicit getter "unless there is an explicit getter declared in the enclosing trait", and so for a setter.
   Ways not taken: the setter of a `:=` field alone, which leaves the same line wrong for `var` and `settable`; the setters without the getters, which leaves the sibling line of the same reading; the question moved into the predicate, which reads one field and not its type's declarations.

   Tests, each with its `Expected failure:` line echoed first, failing on the worker's head:

       $ ONE_JVM=1 .../merged-tests/junit.sh workerhead ProjectFortress/compiler_tests XXXSetterTypeNotGetterType.test ExplicitGetterOfField.test
       File SetterTypeNotGetterType.fss has 1 error.
        Saw failure, but did not satisfy typecheck_err_matches; expected
       $ ONE_JVM=1 .../merged-tests/junit.sh workerhead3 ProjectFortress/compiler_tests ExplicitGetterOfField.test
       the return type of Q->Any @ .../ExplicitGetterOfField.fss:19:3-21 should be a subtype of the
           return type of T->ZZ32 @ .../ExplicitGetterOfField.fss:15:3-9
       Tests run: 2,  Failures: 2,  Errors: 0

   On the base the first has 2 errors, the object expression's and `O`'s, so `O`'s is the refusal that the rung lost. `ExplicitGetterOfField` failed twice another way before that run: a syntax error of mine (`value` is a reserved word), then the trait's case above, which I had expected at run time; without the trait's case the program links and dies as quoted. After the fix (and in the list below):

       File SetterTypeNotGetterType.fss has 4 errors.
        Saw expected failure
       . run ProjectFortress/compiler_tests/ExplicitGetterOfField (1025ms) PASS

   `SetterTypeNotGetterType` is the former `ObjectExpressionSetterGetterType`, the family's home, renamed since it now holds named types too; F-442 cites the old name (record.md).
2. **Correction, `ea3f608116`: the predicate's comment** cited traits.tex, "Abstract Field Declarations", for the setter of a `var` and a `:=` field, which that section does not give (NEW-G3-1).
3. **Correction, `083316c0d6`: record.md said that no sentence of the skill is made false.** `references/interpreter.md:73` says that both paths load a pair that one declaration declares, and names R-1516. The replacing words are in record.md.
4. **Correction, `083316c0d6`: NEW-G3-1's evidence.** Two more team tests of 2009 bear on whether a mutable field has a setter: `Compiled6.at.fss` assigns `(O(x)).s` for `O(var s: String)`, refused for its value's type alone, and `Compiled6.bj.fss` says 'Should be no setter, since z is not mutable'. The row names a hidden field too: `O.x := 7` for `hidden x: ZZ32 := 1`, refused by the base's checker, compiles and runs now, as under walk.
5. **Three older defects that my programs measured**, the same on the base, each a row and an expected failure, `083316c0d6`: an explicit getter of another type than its field's (NEW-G3-2), a trait's field named without `self` (NEW-G3-3), an inherited abstract field left undefined, which the compiled checker accepts (NEW-G3-4).

       $ harness-one.sh ... XXXFieldGetterTypeRefusedWalk XXXNakedTraitFieldRefusedWalk
        Saw expected failure: loaded and ran, not refused at load      (both)
       $ the second changed so that `v` names nothing
        Refused at load as its keys name ... FAILURES!!!
       $ ONE_JVM=1 junit.sh absfield ProjectFortress/compiler_tests AbstractFieldUndefinedLink.test XXXAbstractFieldUndefined.test
       Saw expected failure (Exit code != 0)
       OK (2 tests)

6. Line numbers in REPORT.md and record.md (`checkDottedBesideFunctional` is `:1094-1125`, `checkAccessorsBesideInherited` `:1033-1082`), and REPORT section 6's reserved point, which did not name the hidden `:=` field or the lost refusal.

## What I ran after the last change of code

No whole suite: the skill's rule of 2026-12-22 (`tests-running.md`, "In a climb batch", `281a4e34d1`) leaves the suites to the gate and holds over a brief that asks for one. In its place, the tests that name or use a field's accessors, on the code of `ea3f608116`:

- `junit.sh fix ProjectFortress/compiler_tests` with 37 `.test` files (the two above, `XXX6h`, `XXX6at`, `XXX6bj`, `XXX6bh`, `XXX6bi`, `XXX6g`, `XXX6j`, `XXX6l`, `XXX9c`, `AfterTypeChecking`, `VarianceTest`, and the field, getter, setter and export tests): 'OK (157 tests)'.
- `FORTRESS_LIBRARY=one junit.sh fixone ProjectFortress/one_library_tests` with `OneLibraryComponents` (the fourteen components compiled by the new checker) and eight tests of fields and getters: 'OK (29 tests)'.
- `harness-one.sh` with the rung's two tests, `setterTest`, `AliasedGetterTest`, `CoercionMostSpecificRungC`, the getter rule's four refusals and eight others: 'OK (17 tests)'.

The worker's suites, count and distance are those of `2cee421129`; the gate's tables on the merged tree are the record.

## What I checked

1. **The stages.** The worker's tables read as reported; each stage started after `2cee421129`, the last change of code. My own count stage on the base build and on the worker's head, in one session: 3m49.4s real and 3m24.1s user against 4m4.2s and 3m22.0s; the two tables equal, equal to the worker's; the three `run.txt` files equal once the paths are replaced. No slowdown.
2. **The tests first.** In the first launch's transcript, the harness on the base at 22:44:43 (`3avYjU`), with both `Expected failure:` lines echoed in that call, ended before the first build at 23:10:06 (`8D6FMs`); `XXX9c` failed at 36 errors before it too. The passes are at 23:24 (`gELmfL`), 23:25:54 (`w1adBe`) and in the suites on `2cee421129`. The lines quoted in the report are those of the runs.
3. **The diff.** `checkDottedBesideFunctional` is the letter of `advanced/overloading.tex:51-54`, with the clause that the research keeps. The names of the family's file are apt, one comment line each, citations by section. The `:=` reading of the predicate is the only one that keeps the team's `setterTest` under walk; I leave it, with NEW-G3-1.
4. **The library's way.** `putIfAbsent` and `NodeUtil` beside `isVarargsParam` are the tree's own forms; nothing invented.
5. **Competing declarations.** None of `declaresGetter`, `declaresSetter`, `isVarargsField`, or of my tests' components.
6. **A loud failure turned quiet.** One, finding 1, repaired. The `:=` setter turns 'O has no setter called x' into the assignment that walk runs (the reserved point).

## The differential

| program | old | new |
|---|---|---|
| `SkHiddenAccess` (hidden `x` and `y` beside inherited `x(s)` and `y()`, read inside and out), walk; one | refused at `:9:17`; the same | `PASS`; compiles and runs, `PASS` |
| `SkTraitFieldGetter` (a trait's field, a getter, a setter, a `settable` and a `hidden settable` field, each beside a functional method of its name; a hidden field), walk; one | runs; type checks | `A`, `B`, `C`, `D`, `F` refused, `E` (hidden) not, on both |
| `SkObjExprOneBody` (the pair in an object expression), walk; one | prints `dotted`; `No such method T.m` | refused, 'The object expression has a functional method and a dotted method named m', on both |
| `SkDiamond` (`C extends { A, B }`, both below a refused `V`), walk; one | runs; type checks | `V` and `C` refused on both: refused again through two entries, the program invalid either way |
| `SkPairUse` (the pair in an api's trait), walk | prints `dotted` | refused at the api, `SkPairApi.fsi:2:7` |
| `SkHiddenMutable` (`O.x := 7` for `hidden x: ZZ32 := 1`), walk; one | `PASS`; 'O has no setter called x' | `PASS`; compiles, `PASS` |
| `SkTraitSettable` (a `:=` field below a trait's `settable` one), walk; one | `PASS`; type checks | `PASS`; compiles, `PASS` |
| `SkAccessorKinds` (an explicit accessor of another type beside each kind of field), one | 1 error | none at `72bce0ac0a`; each of the six since `ea3f608116` |
| `SkHiddenInheritedGetter` (hidden `x` beside an inherited getter `x`), one | type checks | prints 10, 5, 10 |
| `SkClassFiles` (`var`, `:=`, `hidden`, `settable` fields, a getter, a setter), the prelude, at 1 and at 4 threads | prints 9, 9 | prints 9, 9; the two jars hold the same 8 entries, byte for byte |

The last row shows what the report's decision 9 asserts, that the index's setter of a `:=` field changes no class file.

## The drift check

- **Which fields declare a getter or a setter**: `NodeUtil.declaresGetter` and `declaresSetter`. My search of `ProjectFortress/src` for the modifiers' reads and for the makers of an accessor's index finds the worker's places and no other. Outside the section's declarations, for the batch after: `ExportChecker.scala:1016-1058`, `VarianceChecker.scala:163-178`, and the unreachable refusal at `ExprDisambiguator.scala:216-221` with its commented twin.
- **Whether an explicit accessor stands in place of a field's own**: the desugarer over the syntax tree and, since my fix, the index over its maps. The two give one answer.
- **A dotted and a functional method of one name in one type**: `checkDottedBesideFunctional` alone, at its three calls; the rule's words stand nowhere else in `ProjectFortress/src`.

## The curator's three criteria

- **Speed**: no cost. The count stage's times are within its noise; one test on two sets was removed, and a map's `put` became `putIfAbsent`.
- **Smallest**: the rung's source is 35 lines for 35 in step 2, and shorter after it; my fix changes six calls. The predicate's varargs test serves no program that the parser accepts, but it is the rule that both copies held, so it stays.
- **Correct**: yes, with the fix.

## Points and leftovers

Reserved points reached: a `:=` field's setter in the compiled checker (REPORT, section 3), and since my fix a field with an explicit accessor of another type, read by it (finding 1). No declaration of either library or team test beyond XXX9c is refused by the letter; the fourteen components compile with my fix. My tests' files stand outside the section's list of files.

For the batch after, settled fixes: the three drift places above; `STypesUtil.ProvidedMember.in`, without a reader; NEW-G3-2, NEW-G3-3 and NEW-G3-4. One fork for the curator, NEW-G3-1, today's answer its default.

Two sentences of the report I read otherwise: its section 7 holds whole suites, which the skill now leaves to the gate, no finding; and its decision 9 is right, by the last row of the table above and not by the reason that it gives.
