<!-- Climb batch 46, rung M, the skeptic: what I attacked in the plan of a class's methods and with which programs; four faults mended, two of which stopped programs that compiled or ran before the rung; five older defects with a row and an expected failure each; what ran after the repairs; and the verdict. -->

# Rung M: the skeptic

Judged: `6722090a33`, the worker's head. The base build is climb batch 45's, `/home/user/fortress-base46`. "The worker's code" was built in a tree of its own at that commit, so each test of mine was seen red on it.

## What I attacked

**By hand,** about 50 programs, each with the answer to every call in it, on the rung's build, on the base's code, and under walk. They take what the random hierarchies of `plan-46/hierarchies` leave out:

- a type that inherits one of two or two of three methods that meet at an instance; two getters and two results that meet;
- fields, getters, setters and `settable` fields behind a later and a first supertrait;
- size and operator parameters, of the type and of the method; operator methods, subscripts and subscripted assignment; `self` at other places;
- self-typed traits; one and two conditional supertraits, the condition holding and not; a condition of a method;
- several numbers of parameters, tuples at an instance; `comprises` with covering bodies; `Object` in an extends clause; type assumptions;
- a trait, a subtrait and an object in three components; methods, getters, setters, operators and generic methods that no api declares;
- on the one library, `Equality`, a generator of the program's own and `StandardTotalOrder`.

**By a generator,** `gen.py` of `plan-46/hierarchies` with two more kinds, `evidence/hierarchies.py`: `cond`, where the extends entries have conditions, and `hid`, where the traits stand in a component whose api declares none of the methods, and the objects in another. On the worker's code 21 of the 22 programs of `hid` that compile answered right, and one stopped the compiler (F4, F2). With the repairs every program that compiles answers right: 153 of `cond`, 360 of `hid`, and 44 of the generator's own kind of three components with generic methods. The others are refused by the checker for an ambiguous call or an invalid overloading, or overflow its stack (NEW-M-17).

**By reading,** the change whole: `ClassPlan`, the new code of `CodeGen`, `OverloadSet`, `Instantiater`, `CodeGenClassWriter`, and the change of `STypesUtil`.

## What I found and mended

### F1. A method that an operator parameter names, and an operator among a dispatch's static arguments (`6b17633265`)

`ClassPlan.Member.methodName` (`ClassPlan.java:255-260` at `6722090a33`) gave an inherited method's slot the declaration's name, also where that is an operator parameter of the trait. The interface at the instance and every call have the operator's.

    trait Mag[\opr ODOT\]    opr ODOT(self, x: Object): String = "Mag"
    object First extends Mag[\BOXPLUS\]    opr BOXPLUS(self, x: Fruit): String = "First"

`First BOXPLUS a` ran the trait's, in silence, and behind a later supertrait the call died, `AbstractMethodError`. The base does the same. But the record's line for F-490 took "a parametric operator" out of the cases that are left out, as if the plan had it, and `compiler.md` names it under R-1464, which closes here.

*Two programs ran on the base and died with the patch,* `NoClassDefFoundError`:

- `u.gen[\Object, +\](s)` where `gen[\X, opr ODOT\](x: X)` is narrowed by a subtype: `+$RTTIc`. Decision 6 hands a static argument that no parameter's type names on to the arm, and read an operator as a type (`OverloadSet.calledWith`).
- a call that reaches an inherited generic method of a trait whose static parameters are operators, beside another of its name: `Mid$RTTIi`. Decision 5 finds the declaring trait's arguments from the receiver's descriptor, which has no operator.

The class knows both operators, so the arm takes them from the plan, and their descriptor is a size's, of their text (`MethodInstantiater.rttiReference`).

Test: `compiler_tests/OperatorParameterMethods`. Red on the worker's code, `FAIL:  Mag =/= First; the first supertrait's, a fruit`, and on the base's, `NoClassDefFoundError: X`.

### F2. The compiler stops at a dispatch with a generic arm among unexported methods (`a9d4522786`)

    trait Wide      secret(x: Object): String = "plain"
    trait Narrow extends Wide
        secret[\X extends Fruit\](x: X): String = "generic"
        secret(x: Lemon): String = "narrowest"

With an api that declares none of them, the compile stopped: `NullPointerException: Cannot invoke "java.util.List.add(Object)" because "this.initializedStaticFields_TO" is null`, from `CodeGen.closureTable`. On the base it compiles. The dispatch in `Narrow$UnexportedMethods` wrote the finder of its generic subset too, whose table only the class beside the interface holds. `OverloadSet.ForTraitOrObject` writes a trait's finder now only where the plan has it.

Test: `compiler_tests/UnexportedGenericInDispatch`, red on the worker's code at the link.

### F3. The code of `m()` takes the place of the slot of `m(x: Node)` (`da0c81ae3c`)

A trait's class holds the code of `m()` in a static method whose first parameter is the trait's value. In a trait `Node`, that is the name and descriptor of the slot of `m(x: Node)`. On the base the class did not load, `ClassFormatError`. With the patch the slot was left out, but the plan told a type below that its first supertrait's class has it: an object that lists `Node` first died, `AbstractMethodError`. The plan knows it now (`ClassPlan.takenByCode`), leaves the slot out of the trait's class and writes it below.

Test: `compiler_tests/MethodBesideOneTakingItsTrait`, red on the worker's code and on the base's.

### F4. An object of another component runs the wider of two unexported methods (`873790aa55`)

The report has this as open, NEW-M-8, for an object that lists a trait of its own first. It is wider: an object that lists only the library's own traits, `extends { Top, Middle }` with `Middle` below `Top`, or `{ Side, Middle }`, ran `Top`'s in silence. The generator showed it (`hid`, seed 22). The JVM takes the method of the object's superclass before an interface's more specific default method.

The cause can go: the interface beside a trait's gives each such method to every value, so the trait's class need not hold it (`ClassPlan.classEntries`). An object of the traits' own component writes each itself, since there two interfaces can answer one slot, and its component knows which is right. In both libraries 103 methods leave the traits' classes, 129 join the objects', and no code changes (`SameMethods`).

*What is left is loud.* Two traits that each narrow such a method, both had by an object of another component, end the call: `IncompatibleClassChangeError: Conflicting default methods`, where the worker's code and the base's ran the first trait's choice in silence. `XXXUnexportedMethodsOfTwoTraits` holds it (NEW-M-12).

Test: `XXXUnexportedMethodBesideSupertrait` is `UnexportedMethodBesideSupertrait` now, with four more objects; red on the worker's code, `FAIL:  Top =/= Middle; listed later, a string`.

### F5. The record

The lines for F-490, the two new facts of the plan and of unexported methods, NEW-M-8, and the report's two points are corrected to the code as it stands. New rows NEW-M-10 to NEW-M-17.

## Older defects, each with a row and an expected failure (`63e251bac6`)

All five are on the base's code too.

| row | what | expected failure |
|---|---|---|
| NEW-M-13 | a dispatch does not test a condition of a method's `where` clause on the type's own static parameter | `XXXMethodConditionInDispatch` |
| NEW-M-14 | a functional method that an operator parameter names, declared again by a subtrait: the call dies | `XXXOperatorParameterMethodRedeclared` |
| NEW-M-15 | the run-time type of an object below two traits with operator parameters lacks the upper one's static arguments | `XXXRunTimeTypeThroughOperatorTrait` |
| NEW-M-16 | two generic methods whose bounds name their trait's static parameter stop the compiler | `XXXGenericMethodBoundedByItsTraitParameter` |
| NEW-M-17 | a condition `S extends T` where both are one argument overflows the checker's stack | `XXXConditionBetweenOneArgument` |

NEW-M-13 changes sides with the patch in one case. Where the object lists the trait later, the base had no dispatch: it ran the wide method always, right where the condition fails and wrong where it holds. Now it is as with the trait listed first: right where it holds, wrong where it fails. Walk does the same. A condition in dispatch is a design of its own, Step 4 of `reviews/size-conditions-design-2026-12-18.md`.

Seen and known: a narrower method with two parameters beside one that takes the pair at an instance (R-1310); a conditional supertrait read as holding at every instance (R-774); a `for` body at `()` (R-339).

## The questions

- **Is it right?** With the repairs, yes, on what I tried. The design holds: each fault was a place that did not ask the plan, or a slot that the plan named or placed wrongly, and each was mended in the plan or where it is written.
- **Did the test come first?** Yes. The worker's transcript has the line `Expected failure:` and then the run on the base's code for the patch's tests (15:49:52), and for its own mend the red run on the patch as applied (16:19:13), `StackOverflowError`, and the green one after the mend (16:25:47).
- **Does each test say what the specification says?** Yes, for those that I read against `traits.tex`, "Method Declarations", and `overloading.tex`, "Overloading Resolution"; `MethodsMeetAtInstance` and `MethodChainMeetsAtInstance` by review-queue item 720.
- **Is it where it belongs, and complete?** Walk runs none of the changed code. The other callers of what the patch altered are the component's own functions, which it does not touch.
- **Is it the smallest change?** The new code has one place for each decision. I trimmed nothing. No work in the checker grows with the declarations of a name: its change reads one self type (P-212).
- **Has a loud failure become a quiet value?** Yes, one that the report's decision 7 intends: two methods that meet at an instance. One that it does not name: `Ei[\Object\]` of a trait with `p(x: T)` at a pair and `p(x: S, y: S)` failed at its load, `ClassFormatError`, and now runs the pair's where the narrower one applies. That is R-1310's known answer, the same as at every other instance.
- **Is the record true?** As corrected, F5.

## Runs after the last edit

At `6bc71ad516`, after `ant compileAll` and both libraries:

| | |
|---|---|
| `compiler_tests`: the patch's files, mine, and those near by construct (operator parameters, unexported methods, conditions), 90 files in one JVM | `OK (134 tests)` |
| `one_library_tests`: methods, traits, arrays, matrices, ranges, 53 files in one JVM | 123 tests, one failure, `OneLibraryRunGenericAsString`, whose link half my list had left out; with it, `OK (2 tests)` |
| the hand programs | as above; what is wrong in them is a row's |
| eleven unit test classes: the entry, the names, the size's descriptor, the orders of dispatch, finders, forwarders, bridges and tables, the size of methods | no failure |
| hierarchies: `hid` 28 of 28 and 15 of 15, three components 16 of 16 | right |

At `63e251bac6`, whose code differs in one name that only the comparison reads:

| | |
|---|---|
| `class-plan/compare.sh` over the libraries and the rows | `NEW: 0` |
| `class-plan/compare.sh suites`, 2,018 programs, 28,790 slots | `NEW: 6`: the five that the report lists, and one of `OperatorParameterMethods`, where the comparison named a table as the slot; `6bc71ad516` mends it, and the six programs that I compared again have `differences 0` |
| the class check of both libraries | `new: none` |
| **the whole stack**, A, R, S, F and C applied on this branch with `git apply`, built with both libraries, the 90 files of `compiler_tests` | `OK (134 tests)` |

So the later pieces fit on the repairs, in text and in what they do. Not run: whole suites, walk's suite (no walk code changed), the count and the distance. The one change of the checker is the patch's, and `before-the-launch.md` has both at 0 with it.

## Verdict

**Approved,** with the four repairs. None is contested: the worker argued for none of the behaviours, and `overloading.tex`, "Overloading Resolution", with `traits.tex`, "Method Declarations", settles each.
