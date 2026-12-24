# Skeptic's report on rung F (`rung-fields-inherited-getter-naked`)

Climb batch 44, run 2. The base is `04d3f8648b`, the worker's head `570f438807`. "Old" is the base's code, "worker" the worker's head, "now" the head with the repairs below. The programs are short and stand here in words or in one line; those that show a repair are tests.

**Verdict: approved, with four repairs.** Steps 1, 2 and 4 held against every program. Step 3 left two cases of its own fault and refused a valid program. Nothing is contested.

## What was attacked, and what it answered

### Step 1, the inherited field that nobody defines: right

| program | walk | compiled, old | compiled, worker |
|---|---|---|---|
| a trait's `settable y` with only `getter y(): ZZ32 = 4`, `object I extends R end` | refused | links, `AbstractMethodError` at `r.y := 5` | refused |
| `settable y: Any`, the object has only `setter y(x: Any)` | refused | links, `AbstractMethodError` at the read | refused |
| the field, its getter and its setter with bodies in the trait, the object empty | runs: 4, set 5 | the same | the same |
| `hidden settable z` defined by a setter alone, and by `hidden settable z` | runs | runs | runs |
| a generic trait's field, inherited through a trait between; at an instance | the instance is refused | links | both refused |
| `object C[\T\](x: T) extends { Marked where { T extends Marked } }`, `Marked` with a field | loads | links | refused, and beside it `D(x: T, n: ZZ32)` is accepted |
| a field that a trait between declares again at a narrower type; a generic trait's field and settable field, in a generic object and at an instance, one narrower | runs | runs | runs |
| the field of one trait beside a getter with a body in another, `extends { R, HasY }` | refused | refused, 'Invalid overloading' | the same |

The conditional row is right: where `T` is a `Marked`, the object is one without the field.

### Step 2, the types of a getter and a setter beside their field: right

Refused as the text asks: a field without a written type (`x = 5` beside `getter x(): String`), a getter before its field, a getter without a written return type, a field of an object expression in a generic method of a generic trait, in a top-level variable, and `hidden settable x: String` with `setter x(v: Object)`. Accepted by the checker, and run under walk: getters above a field of a type parameter's type, of an arrow type (`ZZ32 -> Any` above `ZZ32 -> ZZ32`), of a tuple type and in a self-typed trait. A setter that its getter's type refuses gives one error, not two. A varargs parameter cannot come here: it takes no `hidden`, and one that declares a getter is refused already.

### Step 3, a trait's field without a receiver: three findings

`n += 1`, `(n, m) := (1, 2)`, a parameter's default value, a contract, a functional method, an operator's body and a field with the name of a `nat` parameter are all refused, on both paths. `o.v`, `self.v`, an object's own `v`, and a top-level `v` in a trait and an object without the field read as before (`1|5|10|108|1|7`).

## Findings and repairs

1. **`f[\ZZ32\](3)` beside a trait's field `f` and a top-level generic `f` was accepted, and died** (worker's `ExprDisambiguator.scala:490-496`, the case of a reference with written static arguments, which looks among the functions alone). Walk: 'Unexpected Selection result in Juxt of FnRef'; compiled: 'Unable to read serialized data for NStatic...'. In an object the same: walk dies, the code generator stops. The field shadows the function there, so both are refused now, 'Function f is not defined here: a field has its name, and a field takes no static arguments.' Commit `551fd5cd00`; `tests/NakedTraitFieldRefusedWalk`.

2. **A local `v` declared without a value beside a trait's field `v` was accepted, and died** (worker's `ExprDisambiguator.scala:682`: the name joined the names without a value before the check for a second declaration read them). Walk: 'Cannot assign to unbound variable $v'; with `v = 3`, 'undefined variable [$v]', and compiled an exception of the compiler. The report's table said 'already declared' of every local. In an object, walk wrote the object's field. Both are 'Variable v is already declared.' now, as a local with a value is. Same commit and test.

3. **A valid program was refused.** `mk(): U = object extends U  v(): ZZ32 = 42  h(): ZZ32 = v() end` in a trait with a field `v`: the object expression's method shadows the field (`Specification/basic/declarations.tex`, "Reach and Scope of Declarations", the first condition of shadowing), and the refusal said that `v` is the trait's field. The same for an inherited method. Old walk died there, 'undefined variable [$v]', and beside an object's field 'Unexpected method value'. Beside a top-level variable the same rule failed on the compiled path: `v()` for the object's own method beside `v: ZZ32 = 7` links, and dies, 'IncompatibleClassChangeError: Class fortress.CompilerBuiltin$ZZ32 does not implement the requested interface \=Arrow'. Walk ran it. The team's table of names allows the pair (`compiler_tests/Compiled9.c.fss`, 7-4, and `Compiled9.b.fss`, "method declarations shadow top-level value declarations"). `extendWithMethods` now hides the variables, parameters and fields of the scope around the type, all but a field that the type itself declares, and the desugarer's `forFnRefOnly`, which wrote a method's reference by a field's name as the field, is gone. That method was the team's. Its idea, that a reference to a field is written with the field's internal name, lives in `forVarRefOnly` beside it: name binding makes every reference to a field a VarRef. Commit `8b130073b4`; `compiler_tests/DottedMethodShadowsVariable`, `tests/DottedMethodShadowsField`.

4. **The specification still implied the other reading.** The worker reported `objects.tex`, "Unlike within trait declarations, such a reference does not invoke the getter or setter method of that name", as a settled fix. The rung makes it false, so it is mended here, in the revision form, with the Appendix I entry "A reference to a field of a trait". Commit `4b755c1bdc`. The build: both commands 'BUILD SUCCESSFUL', 0 wrong references.

5. **The date of the team's note was wrong.** 08/11/08 is 11 August 2008: the team writes the month first (07/28/08, `Specification-1.0-frozen/appendices/FAQ.tex:164`). The same rule stands in a comment that Eric Allen wrote in the name binding three days later (`3de10c33ed`, 14 August 2008). Corrected in `REPORT.md`, `record.md` and the new entry; the commit message of `a8f0f1759e` and R-1640 keep the wrong one. Commit `882152304e`.

6. **A defect that stays, NEW-F-2.** A naked name of a *getter* that the type provides, its own, inherited, or an inherited field's, beside a top-level variable or function of the name, is accepted: `object O  getter v(): ZZ32 = 1  g(): ZZ32 = v end` beside `v: ZZ32 = 7` dies under walk, 'CastError', and compiled prints 7. Old and new code alike. It is a sibling of step 3 and not one of its cases, and accessors stand outside name binding's scope by design, so it is recorded, with the row in `record.md` and `tests/XXXGetterNamedNakedRefusedWalk`. That test was seen green as it stands, 'Saw expected failure: loaded and ran, not refused at load', and red with the two top-level names taken out, 'Refused at load as its keys name, in an XXX test'.

The failing runs of the tests of 1 to 3, on the worker's build:

    Expected failure: DottedMethodShadowsVariable's run dies, IncompatibleClassChangeError; its link passes
    . link ... OK
    java.lang.IncompatibleClassChangeError
    Tests run: 2,  Failures: 1,  Errors: 0
    Expected failure: DottedMethodShadowsField is refused at load, 'Variable v is not defined here: a trait's body names a field'; NakedTraitFieldRefusedWalk is refused with six errors and does not satisfy load_exception_matches: k's two references and the local v without a value are not refused
     Refused at load, but did not satisfy load_exception_matches
     UNEXPECTED exception ... Variable i is not defined here: a trait's body names a field of the trait only through a receiver, as self.i.
    Tests run: 2,  Failures: 2,  Errors: 0

The passing runs, on the repaired build: `junit.sh sk2 ... DottedMethodShadowsVariable.test`, "OK (2 tests)"; `harness-one.sh` on the two walk tests, `TraitFieldThroughReceiverWalk` and `DottedMethodScopeInheritance`, "OK (4 tests)".

**Whom the repairs refuse or change: nobody in the tree.** Sweeps of the syntax trees of the 5,005 files that the plain parser takes: no reference with static arguments to a field's name; of 137 locals without a value, none repeats a name of the scope around it but a second local of its own block, which is accepted as before; of 171,923 naked references, none has a dotted method of its name between it and the variable that it read. The jars of the prelude and of the one library's fourteen components are the same class by class before and after (`jarcmp.py`: every library jar `same`; the one library's `TOTAL jars 35, entries 3499, classes 2340, jars differing 0`).

## The questions of the role

- **Did the test come first?** Yes. The transcript's calls `fo78BJ` (04:27, step 1) and `ZDw4nE` (04:35, steps 2 and 3) echo `Expected failure:` and fail as told on the base's classes, before the first build; `wRuWNY` (04:42) and the last run on the final code pass. Step 1's edit was applied after its failing run, 04:28.
- **Does each test say what the text says?** Yes. `SetterOfGetterType`, a field `ZZ32` under a getter and a setter of `Any`, is refused by the text's second half. `VarianceTest7` and `VarianceTest8` still check the variance of the field's type.
- **Is it where it belongs, and complete?** Step 1 is one line beside the rule for methods; step 2 stands beside `checkSetters`; step 3 is one check in the variable reference's case, and finding 1 is its twin in the function reference's.
- **The smallest change, and fast?** Yes. The where clauses' analyzer is built only for a type that has an accessor to compare. The names that a type's methods hide are a set, so a reference costs one look-up more for each body around it.
- **A loud failure made quiet?** None. Refusals take the place of deaths at run time.
- **Is the record true?** The cited lines were opened, and hold but for finding 5 and the table's row on locals. The lines of NEW-F-1, NEW-F-2 and R-1639 were taken by `ledger.py` on a copy of the ledger.
- **The count stage**, run here once on the base build and once on the rung with the repairs, one after the other at a load of 19 to 20: base 158 s (154 s of processor time), rung 123 s (132 s). Both tables read `#total 0`, `#crash none`; the tables and the two `run.txt` are the same. The worker's times are in `REPORT.md`.
- With `-Dfortress.analyzer.answers.cache=false`, `AccessorTypeNotFieldType`, `AccessorTypeWhereBound` and `AbstractFieldUndefined` give the same messages.

## Runs after the last edit of code

- `junit.sh sknear ProjectFortress/compiler_tests`: the worker's 123 files of accessors and fields, and every test named for scopes, locals and shadowing: "OK (361 tests)".
- `harness-one.sh`, the walk tests of fields, accessors, abstract methods, dotted methods, locals and object expressions: "OK (121 tests)".
- `FORTRESS_LIBRARY=one junit.sh skone ProjectFortress/one_library_tests`, seven files with fields and object expressions: "OK (41 tests)".
- `explorations/coordinator/tools/suite-compiled/run.sh` on `NakedTraitFieldRefusedWalk`, `DottedMethodScopeInheritance` and `DottedMethodShadowsRefused`: "LISTED 3 PASS 3 FAIL 0".

## Points to report that the rung reaches

- The two that `REPORT.md` lists.
- Name binding goes beyond the section's step 3 in findings 1 to 3, and the team's `DesugaringVisitor.forFnRefOnly` is removed.
- A second passage of the specification is changed, `objects.tex:376-383`.
