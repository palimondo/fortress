# Rung F (`rung-fields-inherited-getter-naked`): an inherited field that nobody defines, a getter of another type than its field, a trait's field without a receiver, and the setter of a mutable field

Climb batch 44, run 2. The base is `04d3f8648b`. The commits, in order: `8de5e808dc` (1), `9b395abf23` and `755ebf7747` (2), `a8f0f1759e` (3), `1b81531b83` (4), `38c8b5debd` (5). Paths of source are under `ProjectFortress/src/com/sun/fortress/`. `junit.sh` is `explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh`, `harness-one.sh` is `explorations/compile-ladder/rung-inference-walk/harness-one.sh`.

## 1. The inherited field that nobody defines

**Wrong.** `object I extends R end` with `trait R` declaring `y: ZZ32` compiled, and a read of `r.y` died, `AbstractMethodError` (R-1641).

**The text.** `Specification/basic/traits.tex:745-746`: "Traits may also include abstract field declarations that are implicit declarations of abstract getter methods."

**The change.** The trials' patch as it is (`explorations/perf-probes/batch-44-trials/patches/F1-2-code.patch`): `AbstractMethodChecker.isAbstractMethod` takes a trait's field for an abstract getter where the trait is the component's own, as `isAbstractFnDecl` beside it does for a method without a body. A missing setter is refused with it, and so is a setter that does not take every value: `object N(var w: String)` under `settable w: Object`. That compiled and died at `w.z := 5`; walk refuses it at load.

**The tests.** `compiler_tests/XXXAbstractFieldUndefined.test` now asserts the refusal of four objects, and `compiler_tests/AbstractFieldDefined` runs ten ways to define the field. Two cases are new beside the patch: the narrower setter, and a field initialized with `:=`. `AbstractFieldUndefinedLink.test` is deleted: it asserted that the defect links. `XXXAbstractFieldUndefined.test` holds its program's assertion now.

The failing run, on the base's classes, `ONE_JVM=1 junit.sh f1base ProjectFortress/compiler_tests XXXAbstractFieldUndefined.test AbstractFieldDefined.test`:

    Expected failure: XXXAbstractFieldUndefined.test is red, 'Saw wrong failure' for the compile: AbstractFieldUndefined compiles without an error, so compile_err_matches finds none of the three refusals; AbstractFieldDefined.test passes on the old code too
    . compile ProjectFortress/compiler_tests/AbstractFieldUndefined
     Saw failure, but did not satisfy compile_err_matches; expected
    1) ...AbstractFieldUndefined(...)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 3,  Failures: 1,  Errors: 0

The passing run, `junit.sh und ... XXXAbstractFieldUndefined.test`: "File AbstractFieldUndefined.fss has 4 errors. Saw expected failure ... OK (1 test)".

**Two of the team's tests were hit.** The trials' report says that nobody is. `compiler_tests/VarianceTest7.fss` and `VarianceTest8.fss`, which `VarianceTest.test` typechecks, left the field undefined. Each now defines it, and still checks the variance of the field's type:

| file, line | before | after |
|---|---|---|
| `VarianceTest7.fss:19` | `object Impl[\T\](x: T) extends Test[\T\]` | `object Impl[\T\](my: T) extends Test[\T\]` |
| `VarianceTest8.fss:20`, a new line in `object Impl[\T extends Any\]() extends Test[\T\]` | | `setter my(x: T): () = ()` |

`junit.sh var2 ... VarianceTest.test`: "OK (9 tests)".

A sweep of the syntax trees of the 5,309 tracked `.fss` and `.fsi` files, of which the plain parser takes 5,005, finds no other object that leaves a field or a setter of its file's traits undefined, but for the probes of the trials and `not_working_compiler_tests/patternMatching1a.fss`, which nothing runs.

## 2. A getter or a setter of another type than its field

**Wrong.** `x: ZZ32 = 5` beside `getter x(): String = "a"` was accepted, and `O.x` was the string (R-1639).

**The text.** `Specification/basic/declarations.tex:603-604`: "the type of the field must be a subtype of the return type of any getter and a supertype of the parameter type of any setter."

**The change.** `OverloadingChecker.checkFieldAccessors`, beside `checkSetters` and called with it for each trait, object and object expression, and for an api's. It compares each explicit getter and setter with the field of its name in the same body, or the constructor's parameter. A `hidden` field counts, since the sentence speaks of any field. `checkSetters` keeps its rule, a setter's type the same as its getter's; a setter that it refuses is not reported a second time. Its text and place are unchanged.

**A valid program that the first form refused** (`755ebf7747`). `object G[\T extends Object\](x: T) where { T extends Foo }` with `getter x(): Foo = x` prints 7 on the base. The first form read `T` without the where clause and refused it. The types are now read under the where clauses that hold there: the declaration's own, the conditions of its conditional `extends` entries, and those of the declarations around an object expression. This is what the type check reads a member under (`impls/Decls.scala:114`, `:161`).

**The tests.** `compiler_tests/XXXAccessorTypeNotFieldType.test`, seven refusals. `compiler_tests/AccessorTypeWhereBound.test`, four accepted getters. `compiler_tests/ExplicitGetterOfField`, which already accepted a wider getter, has two cases more: a field of a type parameter's type, and a setter below the type of a hidden field.

The failing run on the base's classes, `junit.sh f2base ... XXXAccessorTypeNotFieldType.test ExplicitGetterOfField.test`:

    Expected failure: XXXAccessorTypeNotFieldType.test is red, 'did not satisfy compile_err_matches': AccessorTypeNotFieldType compiles its checks without an error, or stops later at the object expression; ExplicitGetterOfField.test passes on the old code too
    . compile ProjectFortress/compiler_tests/AccessorTypeNotFieldType
     UNEXPECTED exception
        Can't compile ObjectExpr at ProjectFortress/compiler_tests/AccessorTypeNotFieldType.fss:24.26
    Tests run: 3,  Failures: 1,  Errors: 0

So the checker passed all seven, and the code generator stopped at the object expression. For the where clauses, on the first form (`junit.sh wh1`), after "Expected failure: red, four refusals": "File AccessorTypeWhereBound.fss has 4 errors. FAIL ... Failures: 1". On the base, `old-fortress.sh ... junit`: "OK (1 test)". All pass on the final code, `junit.sh last`: "OK (134 tests)".

**Whom it refuses: nobody.** Of the 119 explicit accessors of a field in the tree, 14 are written at another type than their field. They are the tests of this rule, `ranges()` in four versions of `demos/BirdCount1`, whose return type is left out and inferred from the field, and `CompilerLibrary/File.fsi`'s `fileName`, a `String` over a `FlatString`.

**Walk's half stays** (R-1639, narrowed): `tests/XXXFieldGetterTypeRefusedWalk` is as it was.

## 3. A trait's field without a receiver

**Wrong.** `g(): ZZ32 = v` in a trait with a field `v` was accepted on both paths, and died where it was read (R-1640).

**The text.** `Specification/basic/traits.tex:433-435`, the team's note of 11 August 2008 (it writes 08/11/08, and the team's dates give the month first: 07/28/08 in `Specification-1.0-frozen/appendices/FAQ.tex:164`): "Accessing a field by a "naked" identifier reference within trait declarations are not allowed. We require a dotted field access by a "self." prefix."

**The change, and why not the section's.** The section names the line of `ExprDisambiguator` that puts a trait's fields in scope, and a trial took it out. With it gone, name binding refuses a naked `v` only where nothing else has the name. Beside a top-level variable, function or object `v`, and beside a parameter or a local variable `v`, it accepts the program, and the program dies at the reference on both paths as before (run on the base's code without the line: the table's last column). The desugarer still writes every `v` of the body as the field, `$v`. The text refuses all of these: a field declared in a trait shadows a declaration whose reach contains the trait (`declarations.tex`, "Reach and Scope of Declarations", the first condition of shadowing), and "No other shadowing is permitted", so a parameter `v` beside a field `v` is a second declaration, 'already declared', as both paths say today. So the fields stay in scope, and a reference that binds to one is the error: 'Variable v is not defined here: a trait's body names a field of the trait only through a receiver, as self.v.' The field is told from another binding of its name by the identity of its declaration (`traitFields`), so an object expression's own field of the name is read as before.

| program | base, walk | now | the base without the line |
|---|---|---|---|
| `g(): ZZ32 = v` | dies where read | refused | refused |
| the same beside a top-level variable, function or object `v` | dies where read | refused | accepted, dies: 'undefined variable [$v]', and for the function a bug report; compiled `NoClassDefFoundError`, `NoSuchMethodError` |
| a parameter or a local `v` beside the field | 'already declared' | 'already declared' | accepted, dies at the parameter's own use |
| a local `v` declared without a value beside the field | dies at its first use | 'already declared', by `551fd5cd00` | not run |
| `f[\ZZ32\](3)` beside a field `f` and a top-level generic `f`, in a trait or an object | dies at the call | refused, by `551fd5cd00` | not run |
| `v()` in an object expression with a dotted method `v`, its own or inherited | dies at the call | the method, by `8b130073b4`; refused before it | not run |
| `v := 5`, `v(3)`, `v.size` | dies | refused | not run |
| `v` in an object expression with a field `v` of its own | its own | its own | not run |

**The tests.** `tests/XXXNakedTraitFieldRefusedWalk` is promoted to `tests/NakedTraitFieldRefusedWalk`, with six references. `tests/TraitFieldThroughReceiverWalk` asserts what stays valid. Failing run on the base's classes, `harness-one.sh <scratch> NakedTraitFieldRefusedWalk.fss .test TraitFieldThroughReceiverWalk.fss`:

    Expected failure: NakedTraitFieldRefusedWalk is red, 'did not satisfy load_exception_matches' or no exception: the program loads and prints loaded; TraitFieldThroughReceiverWalk passes on the old code too
    . interpret .../NakedTraitFieldRefusedWalk
    loaded
     Missing expected refusal at load
    Tests run: 2,  Failures: 1,  Errors: 0

Passing: "OK Saw expected refusal at load ... OK (3 tests)", and again on the final code, "OK (4 tests)". Compiled, `explorations/coordinator/tools/suite-compiled/run.sh` on a list of this program and `setterTest`: "PASS 1", this program, which joins `explorations/compile-ladder/gate/suite-compiled.tsv`. `setterTest` fails there as before (R-1001).

**Whom it refuses: nobody.** The sweep finds 59 traits with fields and no naked reference to one, but for the new test's.

## 4. The setter of a mutable field, in the specification

**Before.** `Specification-1.0-frozen/basic/traits.tex:598-600`: "A field declaration with the modifier settable has an implicit setter method unless there is an explicit setter declared in the enclosing trait." `:611-613`: "Because the settable modifier implies var, and the var modifier without settable only affects implementations, abstract field declarations do not include the var modifier." The fields' section of `objects.tex` said nothing of a setter.

**After.**

- `Specification/basic/traits.tex:772-774`, after the first sentence: "A field of an object that is declared with the modifier var or initialized with `:=' has one too, without the modifier settable (§fields)."
- `:786-789`: "Because the settable modifier implies var, and, for an API, the var modifier without settable only affects implementations, abstract field declarations do not include the var modifier. An API declares the setter of a mutable field with the modifier settable."
- `Specification/basic/objects.tex:306-310`: "A field that is declared with the modifier var or initialized with `:=' is mutable, and has an implicit setter method, as a field with the modifier settable does (§abstract-fields), also where it is hidden, unless there is an explicit setter declared in the enclosing object."

Each passage has its box, and Appendix I the entry "The setter of a mutable field". `decision-record.md` beside this report has the reasons and the way back. What settles it: P-26, and the team's commits `3a97529083` and `56afbe7a16` of 18 August 2008.

No program can show the goal, since the text changes and not the paths. What the text now says was run on both: a program that assigns `var`, `:=`, `hidden var`, `hidden :=` and `settable` fields of an object, and `var`, `settable` and `hidden var` parameters of a constructor, from outside prints `10 20 30 40 50 11 12 13` under walk and compiled. The build of the specification: both commands "BUILD SUCCESSFUL", and the count of wrong references in `fortress.log` is 0. After that build three words of the entry's rationale and the lines of one citation changed, no command among them.

## 5. `ProvidedMember.in`

The trait that declares a member, a field of `STypesUtil.ProvidedMember` that nothing read, is gone, with the argument that filled it. The members are a set, and two of two traits that were alike but for it are now one. Every reader takes names, parameters and kinds, and counts by extends entry.

## The checker's time

The count stage, one run each, one after the other, on 4 processors (Intel Xeon 2.10GHz, family 6, model 207), booted 2026-12-23 14:38:23, JDK 25, `FORTRESS_THREADS=1`, beside the batch at a load of 15 to 18: the base 135 s and 146 s of processor time, the branch before `755ebf7747` 153 s and 146 s, the final code 93 s and 129 s. Nothing to mend. The three tables are the same, total 0, and the `run.txt` of the base and of the final code are the same.

## Decisions

1. **The trait's fields stay in scope, and a naked reference is the error.** Not taken: taking them out of scope, which the section names. Decided by the shadowing rule of `declarations.tex` and by the programs of section 3's table.
2. **`hidden` fields are compared with their accessors too.** Not taken: only the fields that declare a getter. Decided by the words "the type of the field".
3. **A setter that its getter's type refuses is reported once, by the older message.** Not taken: both messages for one fault. `XXXSetterTypeNotGetterType` counts its errors.
4. **The types are read under the where clauses around the field.** Not taken: the overloading check's own analyzer, which leaves them out and refuses a valid program.
5. **VarianceTest7 and VarianceTest8 are respelled.** Not taken: leaving the step out. The right spelling is plain, and what they check stays.
6. **The sentence that `var` without `settable` only affects implementations is kept, for an API.** Not taken: striking it. The export check and two gated tests rest on it, and it is true there.
7. **The export check's gap is recorded and not repaired.** `ExportChecker.scala` is rung E's alone in this batch.

## Sentences of the specification that the change makes false

- `Specification-1.0-frozen/basic/objects.tex:340-342`: "Unlike within trait declarations, such a reference does not invoke the getter or setter method of that name." It implied that a naked reference within a trait declaration invokes the getter. The text now states the refusal (`Specification/basic/objects.tex:381-383`; Appendix I, "A reference to a field of a trait"; `decision-record.md`, 4).
- `grep -rn '~1641\|~1640\|~1639\|~1638' Specification --include=*.tex` prints nothing.

## Defects

- **NEW-F-1**, new: the export check refuses a component's `var x: ZZ32 = 1`, or `x: ZZ32 := 1`, for its api's `settable x: ZZ32`, though the field has a setter. `compiler_tests/XXXExportSettableFieldByMutableField`, seen green as an expected failure and red for one run with both fields written `settable`.
- R-1693, a trait's field of an imported api, stays open, as the section says.

## Points to report

- **Each declaration that a step refuses.** Step 1: the object `Impl` of the team's `VarianceTest7.fss` and of its `VarianceTest8.fss`, both respelled (the table in section 1). Steps 2 and 3: none.
- **The text of 4 before and after:** section 4.

## Runs after the last edit of code

- `junit.sh last ProjectFortress/compiler_tests`, the tests of this rung, of the setters, of the export of fields, of variance, and all those with an object expression: "OK (134 tests)".
- `harness-one.sh`: `NakedTraitFieldRefusedWalk`, `TraitFieldThroughReceiverWalk`, `setterTest`, `XXXFieldGetterTypeRefusedWalk`: "OK (4 tests)".
- Before `755ebf7747`, which touches the comparison of section 2 alone: every test of `compiler_tests/` whose program holds a getter, a setter, `settable`, `hidden` or `abstract`, 123 files, "OK (310 tests)"; the same of `library_tests/`, "OK (9 tests)", `other_compiler_tests/`, "OK (6 tests)", and `one_library_tests/`, "OK (151 tests)"; the walk tests named for fields, getters, setters, abstract methods and object expressions, "OK (54 tests)".
- `library-build.sh` compiled the prelude and the one library's fourteen components on the final code.

## For FACTS

`record.md` has the lines: F-606 as a whole, and two new entries. Rules for the skills: none.
