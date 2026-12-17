<!-- The dispatch edge-case suite's design: the dimensions whose crossings decide which declaration a call runs or whether a program is refused, the boundary cases chosen on each side and at the crossings, each case's expected answer and source, its test form and its home file, the existing test that covers it, the probes run on walk and both compiled libraries, the draft ledger rows, and the rungs that add the cases and fix what they expose. -->

# The dispatch edge-case suite: design (2026-12-17)

Brief: the coordinator's brief of 2026-12-17 to design a test suite for dispatch and overloading, with the curator's additions sent during the work: families of cases in few files, each placed beside the existing tests of its kind; each case tested once, in one file; an existing file that tests a case is its home; a home whose name does not describe its family is renamed. Worktree `/home/user/fortress-dsuite`, seeded from `/home/user/fortress-base42` at `e0882a6511` (main; its code is the base build's `059a990bb5`, and `origin/main` at `48b1e6c81b` changes only `PLAN.md`). JDK 25, `FORTRESS_THREADS=1`. Nothing in the original tree was changed.

## 1. Summary

- Fourteen dimensions decide which declaration a call runs, or whether a program is refused (section 3). The design picks 80 cases on their boundaries and at their crossings (section 4).
- 48 cases are already tested by a gated test, which stays their home. 32 are not. I ran 30 of them on walk and on both compiled libraries: 19 new probes, and 16 earlier probes and tests run again on today's code. The other 2 rest on their rows' probes (R-559's fifth route, R-1486).
- Of the 30, 7 give the expected answer on every path. 23 depart from it on at least one path. 11 of those are defects that the ledger does not hold: 11 draft rows and a draft note on R-1310 (section 7). 11 are known: R-1310, R-1497, R-444, R-1494, R-1498, R-1492, R-1491, R-1366, and the determinism fix's unfiled draft rows a, b and c. The last, B4, is a static error that walk cannot see until it runs the checker (P-12).
- Where the paths disagree, the specification or a decision of the curator settles the answer in every case but one. That one is R-1491's optional question: whether a rule should pick an instance for an overloaded function at a generic arrow, in place of the static error (section 9).
- The cases go into 10 existing home files, 6 of them renamed, and 6 new files: 4 refusal programs, one refusal family and one compiled refusal (section 5). Batch 42's rungs G and D write their own tests for 3 more cases.
- A case goes into its home only where the home's runs stay green: under walk, and on step 7 where the home is on its list. 12 cases can go in now, by a tests-only rung. The others go in with the rung that fixes them, test first.
- The fixes split into about 12 to 17 rungs beyond batch 42's G and D (section 8). Three of them touch no file that a batch-42 rung edits: the tests-only rung and two walk rungs. They could join batch 42.

## 2. How to read the cases

Each case gives:

- **Outline:** the program in brief. `a: ZZ32`, `s: String` unless it says otherwise.
- **Expected:** which declaration runs, or the static error, with its source.
- **Form:** one of four.
  - *W7*: a case in a program of `ProjectFortress/tests/` that asserts which declaration ran. Each declaration returns its own label, and the program asserts `assert(f(x), "label", "...")`. `testSystem` runs it under walk. The gate's step 7 runs it compiled once its file is on step 7's list.
  - *R*: a refusal program of `tests/` with a `.test` key that names both paths' messages: `load_exception_matches=(?s).*(walk's text|the checker's text).*`. Walk's harness reads the key at load, and step 7's judge reads it against the compile's output (`explorations/coordinator/tools/suite-compiled/judge.py`, `unmet`). A failure while a top-level variable is initialised counts as a refusal at load, so a refusal that walk finds only when a call runs goes in a top-level initialiser.
  - *RF*: a refusal family. One program holds several refused pairs, each under its own name. The compiled checker reports them all, and the key pins their number: `...|X.fss has 4 errors\.`. Walk stops at its first refusal, so walk is held to one pair a program. Only cases that walk already refuses go into a family. A case that walk gets wrong gets its own program.
  - *C*: a compiled refusal test of `compiler_tests/`, for a static error that needs static types. Walk checks no static types until it runs the checker (P-12).
- **Home:** the file the case lives in, and its mark: *covered* (an existing test checks it), *add* (it goes into an existing file), or *new* (it goes into a new file).
- **Today:** walk (W), compiled on the prelude (P), compiled on the one library (O). "=" means the path gives the expected answer.

The form RF was checked once: `probes/DeNoDuplicatesFamily.fss` with the key above is green through walk's harness (`harness-one.sh`, 'OK (1 test)'), and `judge.unmet` finds the key met by the compile output of both libraries, and unmet when the count reads 3.

## 3. The dimensions

Each dimension is a rule of the specification or a decision of the curator. Its boundary is where the rule changes its answer.

1. **The argument's shape.** A function takes one argument, which may be a tuple or `()` (`basic/functions.tex`, "Function Applications"; `basic/overloading.tex`, "Applicability to Named Functional Calls": "a functional has a single parameter, which may be a tuple"). So a lone tuple parameter and parameters of its element types are one domain. A one-parameter declaration and a declaration of two parameters both apply to a pair. An unbounded type parameter holds tuples.
2. **Varargs.** A varargs declaration is one declaration for each number of arguments, none included. It is compared and checked by its expansion (`basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters"; `advanced/overloading.tex`, "Principles of Overloading").
3. **Subtype order, exclusion and the three rules** among declarations without static parameters (`advanced/overloading.tex`, "Subtype Rule", "Incompatibility Rule", "Meet Rule"). Arrow types never exclude each other (`basic/types-vals-vars.tex`, "Arrow Types").
4. **Static parameters.** Declarations are compared by their declared domains, each over all its instances (P-45). Exclusion is read over the whole tuple of parameter types (P-152). A type parameter that nothing fixes takes its bound (P-48). The Return Type Rule holds over every instance (`advanced/overloading.tex`, "Declarations with Static Parameters").
5. **A bound of two types.** `T extends {A, B}` is one intersection, whatever the written order. The order of declarations never decides a call (P-181).
6. **Static type and dynamic type.** A call dispatches by the arguments' run-time types over every visible declaration that they can reach (P-181; `basic/overloading.tex`, "Overloading Resolution").
7. **Coercion and numerals.** A coercion never changes which declaration runs where one fits. A numeral's own coercion can reach a more specific declaration (P-46, P-49; `basic/conversions-coercions.tex`, "Coercion Resolution"). Tuples coerce element by element (same chapter, "Coercions for Tuple and Arrow Types").
8. **Kinds of method and their scope.** A dotted method shadows a top-level function of its name inside its trait (`basic/declarations.tex`, "Reach and Scope of Declarations"). A top-level function must not be more specific than a functional method. A dotted method is more specific only where its receiver and its parameters both are (`basic/overloading.tex`, "Overloading Resolution"). Getter names may not overlap ordinary method names (`basic/traits.tex`, "Method Declarations").
9. **Inheritance.** What an object provides, by declaration and inheritance; `override` widens; the order of the `extends` clause never decides (P-181).
10. **Components and imports.** The overload set is every visible declaration, whichever component declares it (P-181; `basic/components/source-code.tex`, "Cross-Component Overloading").
11. **Function values.** An overloaded function as a value is the whole overloaded function, and each application dispatches (`basic/functions.tex`, "Function Applications"). A generic function as a value takes its static arguments from the arrow type that receives it (`basic/inference.tex`, "The Static Arguments of a Call").
12. **Operator parameters.** An `opr`-parameter method must satisfy the overloading rules with the component's operators. Two restrictions limit the actual operators (`basic/trait-parameters.tex`, "Operator Parameters").
13. **Closed traits, self types and abstract cover** (P-60, P-146, P-147, P-157).
14. **`where` clauses and type assumptions** (P-151; `basic/expressions/type-annotation.tex`).

Dimensions 13 and 14 are densely tested already: the `Comprises*`, `Exclusion*`, `AbstractMethod*`, `GenericWhere*`, `WhereBound*` and `AsIf*` tests of `tests/` and `compiler_tests/`. The design adds no case there.

## 4. The cases

Probe paths below are under `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/`, unless they name the review's folder (`reviews/jvm-name-collisions-2026-12-17/probes/`, "the review's") or the determinism fix's (`compile-ladder/fix-deterministic-compile/probes/`, "the fix's").

### A. The argument's shape

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| A1 | `g(t: (ZZ32, ZZ32))` beside `g(a: ZZ32, b: ZZ32)` | refused, No Duplicates: one domain (dimension 1) | RF · `tests/NoDuplicatesShapesRefused.fss` (the team's `XXXtupleTypeParam3.fss`, renamed) · covered | W P O = (the review's `CgTupleParamSameDomain`) |
| A2 | `g(p: (ZZ32, ZZ32))` beside `g(x: Object, y: Object)`; `g(a, b)` at `Object`s holding 3 and 4 | `g(p)` (dimension 1, 6) | W7 · `tests/DispatchArgumentShape.fss` (renamed `OverloadSingleParamUnbounded.fss`) · add, R-1310's rung | W =; P O `g(x, y)` (R-1310; the review's `CgTupleParamArity`) |
| A3 | A2 as an object's dotted methods | `O.g(p)` | W7 · same · add, R-1310's rung | W =; P O wrong (R-1310; the review's `CgTupleParamArityMethod`) |
| A4 | `f(x: Any)` beside `f(a: ZZ32, b: ZZ32)`; `f(t)` for `t: Any = (3, 4)`; `f(p)` for `p: Any = (3, "s")` | `f(a, b)`; `f(x: Any)` (dimension 1, 6) | W7 · same · add, R-1310's rung | W =; P O `f(x: Any)` at `f(t)` (draft note on R-1310; `DeTupleHeldAtAny`) |
| A5 | `f()` beside `f(x: Any)`; `f(u)` for `u: Any = ()` | `f()` (`basic/functions.tex`: only `()`, `(x: ())` and varargs forms apply to `()`) | W7 · same · add, R-1310's rung | W =; P O `f(x: Any)` (draft note on R-1310; `DeUnitHeldAtAny`) |
| A6 | `u()` beside `u(x: ())` | refused, No Duplicates: "`()` means the same thing as `(_: ())`" (`basic/functions.tex`) | RF · `NoDuplicatesShapesRefused.fss` · add now | W P O = (`DeUnitParamDuplicate`) |
| A7 | `f[\T\](x: T)` beside `f(a: ZZ32, b: ZZ32)` | `f(a, b)` at two `ZZ32`, `f[\T\]` at one | W7 · `DispatchArgumentShape.fss` · covered | covered |
| A8 | in `object Q[\T\]`, `m(x: T)` beside `m(a: ZZ32, b: ZZ32)` | refused: one domain at `T = (ZZ32, ZZ32)` (dimension 1, 4) | R · batch 42's rung D writes it | W refuses at the instance; P O `ClassFormatError` (R-1497; the review's `LoaderTupleDuplicate`) |
| A9 | `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]` | refused, Return Type Rule: at `T = (ZZ32, ZZ32)` the generic returns `Box[\(ZZ32, ZZ32)\]` | R · `tests/ReturnRuleTupleInstanceRefused.fss` · new, walk rung W1 | W loads; P O = (draft row 8; `DeReturnRuleTupleInstance`) |
| A10 | `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)`, A9's valid twin | valid | C · `compiler_tests/XXXOverloadReturnTupleDomain` · covered | P refuses (R-1048) |
| A11 | `f[\T extends Any\](x: T)` overloaded | refused, the written-`Any` restriction | R · `tests/OverloadSingleParamBoundAny.fss`; dotted: `compiler_tests/XXXOverloadDottedSingleParamBoundAny` · covered | covered |
| A12 | one, two and three parameters; none beside one | each by its count | W7 · `tests/overloadTest1.fss`, `tests/nullaryOverload.fss` · covered | covered |

### V. Varargs

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| V1 | `f(x: ZZ32...)` beside `f(a: ZZ32, b: ZZ32)` | refused, No Duplicates at two arguments | C · `compiler_tests/XXXVarargsExpansionDuplicate` · covered | P O =; W refuses (fix's `CRASHES.md`) |
| V2 | `f(x: ZZ32...)` beside `f()` | refused at no arguments | C · `XXXVarargsExpansionDuplicateEmpty` · covered | covered |
| V3 | `f(x: ZZ32)` beside `f(xs: Object...)`; `f(a)` | `f(x: ZZ32)` | W7 · `tests/XXXVarargsBesidePlainWalk.fss`, renamed `VarargsExpansionDispatch.fss` at its promotion · covered | W wrong (R-1309); O = |
| V4 | `f(xs: ZZ32...)` beside `f(a: Any, b: Any)`; `f(a, a)`, `f(a, s)`, `f(a)`, `f()`, `f(a, a, a)` | varargs; `f(a: Any, b: Any)`; varargs at the rest | W7 · `VarargsExpansionDispatch.fss` · add, rung C1 | W =; O dies at `f(a, a)`, 'NoSuchMethodError' (draft row 3; `DeVarargsBesideTwoAny`); P the varargs wall |
| V5 | `f[\T\](x: T)` beside `f(xs: ZZ32...)`; `f(a)`, `f(a, a)`, `f()`, `f(s)`, `f(a, s)` | varargs at the first three, the generic at the last two | W7 · same · add, rung C1 | W generic at all five (draft row 1); O generic at `f(a, a)`, then `f()` dies, 'AbstractMethodError' (draft row 2; `DeVarargsBesideGenericOne`) |
| V6 | `v(xs: ZZ32...)` beside `v(p: (ZZ32, ZZ32))` | refused, No Duplicates at two arguments | RF · `NoDuplicatesShapesRefused.fss` · add now | W P O = (`DeVarargsBesideLoneTuple`) |
| V7 | `f(x: ZZ32...)` beside `f(y: String...)` | refused: both are `f()` at no arguments | R · `tests/VarargsExpansionsMeetEmptyRefused.fss` · new, rung C3 | W loads, `f(z, z)` prints 1; P O 'Likely bug in static analysis' (the fix's draft rows a, b; the fix's `VarargsTwoEmpty`) |
| V8 | `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)`, `f(x: ZZ32...)` | valid: the expansion `f(ZZ32, ZZ32)` is the meet | W7 · `VarargsExpansionDispatch.fss` · add, rung C3 | W P O refuse (the fix's draft row e; draft row 11; the fix's `VarargsMeetOnly`) |
| V9 | `f(a: ZZ32, x: Any...)` beside `f(a: Any, b: ZZ32, c: ZZ32)` | refused, Meet Rule at three arguments | C · `XXXVarargsExpansionMeet` · covered | P O =; W refuses with 'IndexOutOfBoundsException' (the fix's draft row d) |
| V10 | the Return Type Rule over an expansion | refused | C · `XXXVarargsExpansionReturnType` · covered | covered |
| V11 | a varargs third that covers the meet of two plain declarations of three parameters | valid | C · `VarargsExpansionMeetThird` · covered | covered |
| V12 | a varargs method, or a generic varargs function, beside another of as many parameters | each runs by expansion | C · `one_library_tests/XXXOneLibraryVarargsMethodOverloaded`, `XXXOneLibraryVarargsGenericOverloaded` · covered | O crash (R-1086, R-1228) |
| V13 | another component's plain declaration more specific than a varargs one | the plain one | C · `XXXOneLibraryCrossComponentVarargsReach` · covered | O wrong (R-1308) |
| V14 | a spread argument | its elements pass | W7 · `tests/XXXVarargsSpreadArgument.fss` · covered | W O wrong (R-1085) |

### M. Subtype order, exclusion and the Meet Rule, without static parameters

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| M1 | `(B, C)` and `(C, B)` with their meet `(C, C)` | the meet runs at two `C` | W7 · `tests/DispatchCrossingMeetWalk.fss` · covered | covered |
| M2 | over two unrelated traits, nothing at the meet | refused, Meet Rule | R · `tests/TwoTraitsNoMeetWalk.fss`, renamed `MeetRuleOverlapRefused.fss` · covered | covered |
| M3 | `f(g: ZZ32 -> ZZ32)` beside `f(g: String -> ZZ32)` | refused, Meet Rule: arrow types never exclude (dimension 3) | RF · `MeetRuleOverlapRefused.fss` · add now | W P O = (`DeArrowParamsNoExclusion`) |
| M4 | the Subtype Rule's return types: `(C, C): B` beside `(C, B): C` | refused | R · `tests/XXXReturnRuleObjectParamWalk.fss` · covered | covered |

### G. Static parameters

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| G1 | a generic beside a plain one, in either order of writing | the more specific declared domain | W7 · `tests/DispatchDeclaredDomain.fss`; compiled `OverloadGenericBesidePlain` · covered | covered |
| G2 | the specification's `describe` and `grab` examples | as written (`basic/overloading.tex`, "Overloading Resolution") | W7 · `compiler_tests/GenericBesidePlainStatic`, `GenericBesidePlainZZ32` · covered | covered |
| G3 | `ident[\T extends Shape\]` beside `ident[\T extends Round\]`, and beside `ident(x: Round): Round` | valid; refused by the Return Type Rule | W7 · `tests/GenericPairNestedBoundsWalk.fss`; R · `tests/XXXGenericBesidePlainReturnRule.fss`, `compiler_tests/XXXTieErrorOrderA` · covered | covered |
| G4 | P-152's pair over `P[\T\]`, `Box[\T\]` and `Q[\T\]`, `Box[\T\]`; and with `U` free | valid; refused | `tests/GenericPairExcludesTogetherWalk.fss`, `GenericPairFreeArgumentWalk.fss` · covered | covered |
| G5 | a generic reached only by dispatch, its parameter in the return type only | runs at the static type's instance (P-48) | `tests/XXXGenericInstanceReturnOnlyWalk.fss`, `compiler_tests/XXXGenericInstanceReturnOnly` · covered | R-538 |
| G6 | a written static argument beside a plain declaration | pinned (R-504) | `tests/DispatchWrittenStaticArgWalk.fss` · covered | covered |
| G7 | `Box[\T\]` beside `Box[\U\]` | refused, No Duplicates | `tests/NoDuplicatesRuleWalk.fss` · covered | covered |
| G8 | bounds that meet only at `Bottom` | valid | `compiler_tests/ExclusionExcludingBoundsBox` · covered | covered |

### B. A bound of two types

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| B1 | `v[\T extends {A, B}\](x: T)` beside `v(x: A)`, and `w` with the bound written `{B, A}`; at `Both`, at `OnlyA`, and at `ab: A = Both` | the generic at `Both` and `ab`, the plain at `OnlyA`, in both orders (dimension 5) | W7 · `tests/GenericBesidePlainTwoBounds.fss` · add now | W P O = (`DeTwoBoundsBesideOneBound`) |
| B2 | `w[\T extends {A, B}\](x: T)` beside `w[\U extends {B, A}\](x: U)` | refused, No Duplicates | RF · `NoDuplicatesShapesRefused.fss` · add now | W P O = (`DeTwoBoundsOrderDuplicate`) |
| B3 | a getter read on `T extends {A, B}` where both bounds give one | 'Ambiguous call', in both orders (P-181, as `jvm-name-collisions-2026-12-17/SETTLED.md` reads it) | C · `compiler_tests/XXXGetterBoundOrderChecker`, renamed `XXXTwoBoundsMemberAmbiguousChecker` · covered, its count updated by rung C5 | P O one order refused, the other typed by the first bound (R-1113; the review's `ChkGetterBoundsRunBA`: compiled `Animal`, walk `Dog`) |
| B4 | the same read as a method call, `x.m()`, in both orders | 'Ambiguous method invocation' | C · the same file · add now | P O = (the review's `ChkMethodBoundsAB`); W runs it (P-12) |
| B5 | a parameter of two bounds that nothing fixes | their intersection (P-48) | `tests/XXXInferSeveralBoundsWalk.fss` · covered | W `Bottom` (R-591) |
| B6 | the meet of two arrows' upper bounds, `tag2(fa, fb)` | `S = A ∩ B` | R-559's fifth route · covered by the row | P O crash |

### N. Coercion and numerals

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| N1 | `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)`; `f(1, 2)` and `f(a, a)` | `f(p)`: the numerals reach the pair by their coercions (P-46; tuples coerce by element); `f(a, b)` for the `ZZ32`s | W7 · `tests/NumeralMostSpecificWalk.fss` · add, walk rung W2 | W `f(Any, Any)` (draft row 4); P O = (`DeNumeralTupleParam`) |
| N2 | `f(xs: NN32...)` beside `f(a: Any, b: Any)`; `f(1, 2)`, `f(a, a)`, `f(1)` | varargs; `(Any, Any)`; varargs (P-46; an expansion applicable with coercion makes the declaration applicable, `basic/conversions-coercions.tex`, "Applicability with Coercion") | W7 · same · add, rung C4 | W O `f(Any, Any)` at `f(1, 2)` (draft rows 5, 6; `DeNumeralVarargs`); P the varargs wall |
| N3 | the numeral cases of two parameters, `k(5)`, `same(1, 2)`, `width(1.5)` | as P-46 gives | W7 · `NumeralMostSpecificWalk.fss` · covered | covered |
| N4 | a coercion never changes a declaration that fits | P-46 | `tests/CoercionMostSpecificRungC.fss`, `CoercionOverloadRungC.fss` · covered | covered |
| N5 | a coercion chosen statically, not by the value | `basic/conversions-coercions.tex`, "Coercion Resolution" | `tests/XXXCoercionStaticRungC.fss` · covered | W wrong (R-19) |

### K. Kinds of method and their scope

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| K1 | a top-level function more specific than a functional method | refused | R · `tests/PlainInsideTraitMethodRefusedWalk.fss`, `GenericInsidePlainTraitMethodRefusedWalk.fss` · covered | covered; R-1425 beside the library |
| K2 | top-level `m(x: ZZ32)`; `trait T` with dotted `m(x: String)` and `inner() = m("s")`; `m(n)` outside the trait | `T.m` inside, the top-level `m` outside (dimension 8) | W7 · `tests/InheritedMethod.fss`, renamed `DottedMethodScopeInheritance.fss` · add now | W P O = (`DeNakedCallShadowed`) |
| K3 | K2's trait with `inner(n: ZZ32) = m(n)` | refused: the dotted `m` shadows the top-level one inside the trait, and no `m` in scope takes a `ZZ32` | R · `tests/DottedMethodShadowsTopLevelRefused.fss` · new now, walk's text only; rung C3 adds the checker's | W stops the call, 'got arg 3: ZZ32'; P O compile it and run the shadowed top-level `m` (draft row 7; `DeNakedCallShadowedRefused`) |
| K4 | `trait T` with `m(x: ZZ32)`; `object O extends T` with its own `m(x: Any)`, no `override` | refused, Meet Rule for dotted methods: neither is more specific with its receiver read | R · `tests/DottedMethodWiderOwnNoMeetRefused.fss` · new, walk rung W1 | W runs `T.m`; P O = (R-444, whose reproducer is `none`; `DeOwnWiderMethodNoMeet`) |
| K5 | a getter `x` and a method `x()` from two supertraits, in both orders | refused (`basic/traits.tex`, "Method Declarations") | R · batch 42's rung G writes it | W `1`, P O `2` (R-1494; the review's `CgGetterBesideMethod`) |
| K6 | an object's own `x()` beside an inherited getter `x` | refused | R · batch 42's rung G | W P O accept, `2`, `2` (R-1494's notes; draft row 10 for walk's half; `DeGetterBesideOwnMethod`) |
| K7 | a dotted method named as a value inside its trait | runs (`basic/declarations.tex`, "Reach and Scope of Declarations") | W7 · `DottedMethodScopeInheritance.fss` · add, rung C7 | W =; P O 'NoSuchMethodError' (R-1498; the review's `ChkTraitBodyName`) |
| K8 | functional methods with `self` at different places | the Meet Rule's `i = j` | `compiler_tests/FunctionalMethodMeetSelfSecond`, `XXXNoDuplicatesRuleSelfPositions` · covered | covered |

### I. Inheritance

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| I1 | a more specific overload brought by an object's later supertrait | it runs (F-490) | `compiler_tests/OverloadThroughLaterSupertrait` · covered | covered |
| I2 | an inherited generic overload narrowed by a subtrait | the subtrait's body | `compiler_tests/XXXGenericMethodNarrowedBySubtrait` · covered | R-1464 |
| I3 | an `override` beside inherited overloads that it does not cover | those still run | `tests/OverrideKeepsOtherOverloadsWalk.fss` · covered | covered |

### C. Components and imports

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| C1 | another component's more specific plain declaration | it runs (P-181) | W7 · `tests/CrossComponentDispatchWalk.fss`; compiled `CrossComponentDispatch` · covered | covered |
| C2 | the caller's own `ident(x: Sq)` beside an imported `ident[\T extends Object\](x: T)`; `ident(s)` at `s: Object = Sq(1)` | the caller's own: `sq101` | W7 · `CrossComponentDispatchWalk.fss`, with an api in `test_library/` · add, rung C6 | W =; P O `sq1` (R-1492; the review's `xcomp/GenTabMix2`, `GenTab` compiled first) |
| C3 | the caller's generic chosen, another component's plain more specific | the plain one | `compiler_tests/XXXCrossComponentDispatchGenericReach` · covered | R-1306 |
| C4 | another component's lone tuple parameter | it runs | `XXXCrossComponentDispatchTupleParam` · covered | R-1310 |
| C5 | another component's functional method | it runs | `XXXCrossComponentDispatchMethod` · covered | covered |
| C6 | two imports that meet, or duplicate | refused | `tests/XXXOnDemandImportsMeetWalk.fss`, `XXXImportsDuplicateSignatureWalk.fss` · covered | covered |
| C7 | an import that covers a unit's own meet | valid | `tests/ImportedCoverMeetRuleWalk.fss` · covered | covered |
| C8 | a tie covered across two apis, either order of their file names | the body at the meet | `compiler_tests/CrossComponentCoveredTie`, `...Swapped` · covered | covered |

### F. Function values

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| F1 | `hh(x: ZZ32)`, `hh(x: Any)` bound to a variable, passed at `ZZ32 -> ZZ32` and at `Any -> ZZ32` | each application dispatches: `appAny(hh, z)` runs `hh(x: ZZ32)` | W7 · `compiler_tests/OverloadedFnValue` · covered | P =; W = (run here) |
| F2 | declarations of different arities, as a value | each call by its count | `XXXOverloadedFnValueArities` · covered | R-1420 |
| F3 | captured by a closure, returned | dispatches | `XXXOverloadedFnValueCaptured`, `...Returned` · covered | covered |
| F4 | `app2[\T, U\](f: T -> U)` called as `app2(hh)` for `hh(x: ZZ32)`, `hh(x: String)` | a static error, nothing fixes `T` (P-181, as `SETTLED.md` reads it); the curator's optional question in section 9 | C · `compiler_tests/XXXOverloadedFnValueGenericArrowAmbiguous` · new, rung C5 | W `String`, P O `ZZ32`, by declaration order (R-1491; the review's `ChkOrInferA`, `ChkOrInferB`) |
| F5 | `f(g: ZZ32 -> ZZ32)` beside `f(x: Any)`; `f(ha)` for `ha: Any = h`, `h(x: Any): ZZ32` | `f(g)`: `Any -> ZZ32` is below `ZZ32 -> ZZ32`, arrows contravariant in their parameter | W7 · `compiler_tests/OverloadedFnValue` · add now | W P O = (`DeArrowAtAnyContravariant`) |
| F6 | a generic function as a value at a receiving arrow | its instance there | `tests/GenericFunctionAsValueWalk.fss`; compiled `GenericFunctionAsValueCompiled` · covered | covered |

### O. Operator parameters

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| O1 | `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\]` beside a top-level `opr BOXTIMES(a: Any, b: ZZ32): String` | refused: the method must satisfy the rules with the component's operators | RF · `tests/OprParamOverloadRefused.fss` · new now | W refuses; P O accept, print `4` (the fix's draft row c; the fix's `OprOwnOperator`) |
| O2 | `trait Q[\opr OPA, opr OPB\]` with an infix method for each, `object O extends Q[\BOXTIMES, BOXTIMES\]` | refused, restriction 1 | RF · same · new now | W refuses, the two methods 'fails because their parameter lists have the same types'; P O 'Likely bug in static analysis' (draft row 9; `DeOprSameActual`) |
| O3 | `Q[\+\]` where `Q` declares both `+` and `OP` | refused, restriction 2 | RF · same · new now | W refuses at the instance; P O 'ClassCastException: NamedOp' (R-1366; the review's `LoaderOprMethod`) |
| O4 | a generic arm in an `opr` static parameter | it runs where more specific | `compiler_tests/XXXOprArmDispatch`, `tests/XXXGenericArmOprWalk.fss` · covered | R-1366 |
| O5 | one `opr`-instantiated method inherited by two types | one forwarder | covered by R-1486 (the fix's `OrphanDiamondB`) | P O crash |
| O6 | an object whose only static parameter is an `opr` | its method runs | `compiler_tests/OprParamOnlyObjectCompiled`, `tests/XXXOprParamMethodWalk.fss` · covered | covered |

The count: A 12, V 14, M 4, G 8, B 6, N 5, K 8, I 3, C 8, F 6, O 6, 80 cases. 48 are covered. 32 are not: A2 to A6, A8, A9, V4 to V8, M3, B1, B2, B4, B6, N1, N2, K2 to K7, C2, F4, F5, O1, O2, O3 and O5. B6 and O5 rest on their rows' probes; the other 30 ran here.

## 5. The files

### The homes, and what goes into each

| home | family | cases it gains | when |
|---|---|---|---|
| `tests/OverloadSingleParamUnbounded.fss` → `tests/DispatchArgumentShape.fss` | the argument's shape | A2, A3, A4, A5 | R-1310's rung (C2) |
| `tests/XXXtupleTypeParam3.fss` → `tests/NoDuplicatesShapesRefused.fss`, with a new `.test` | No Duplicates over shapes and bounds | A6, V6, B2 (A1 is the team's own pair) | now (S) |
| `tests/TwoTraitsNoMeetWalk.fss` and `.test` → `tests/MeetRuleOverlapRefused.fss` and `.test` | Meet Rule refusals | M3 | now (S) |
| `tests/XXXVarargsBesidePlainWalk.fss` → `tests/VarargsExpansionDispatch.fss` at its promotion | varargs dispatch | V4, V5, V8 | W2 renames; C1 and C3 add |
| `tests/NumeralMostSpecificWalk.fss` | numerals' choice | N1, N2 | W2; C4 |
| `tests/GenericBesidePlainTwoBounds.fss` | bounds of two types | B1 | now (S) |
| `tests/InheritedMethod.fss` → `tests/DottedMethodScopeInheritance.fss` | dotted methods: scope and inheritance | K2, K7 | K2 now (S); K7 with C7 |
| `compiler_tests/OverloadedFnValue` | overloaded function values | F5 | now (S) |
| `compiler_tests/XXXGetterBoundOrderChecker` → `XXXTwoBoundsMemberAmbiguousChecker` | members read through two bounds | B4 now ('has 3 errors'); B3's answer with C5 ('has 4 errors') | S; C5 |
| `tests/CrossComponentDispatchWalk.fss` | cross-component dispatch | C2 | C6 |

### New files

- `tests/OprParamOverloadRefused.fss` and `.test` (RF: O1, O2, O3). Walk refuses each today, so the family passes walk now; step 7 only counts its compiled failure until rung C3.
- `tests/DottedMethodShadowsTopLevelRefused.fss` and `.test` (R: K3). Walk refuses it today when the call runs, so the call goes in a top-level initialiser and the key names walk's text now.
- `tests/DottedMethodWiderOwnNoMeetRefused.fss` and `.test` (R: K4), with rung W1.
- `tests/ReturnRuleTupleInstanceRefused.fss` and `.test` (R: A9), with rung W1.
- `tests/VarargsExpansionsMeetEmptyRefused.fss` and `.test` (R: V7), with rung C3.
- `compiler_tests/XXXOverloadedFnValueGenericArrowAmbiguous.fss` and `.test` (C: F4), with rung C5.

K4, A9 and V7 each get a program of their own because walk gets them wrong, and a family program holds walk to one refusal. That is six new programs, of which the first two can be written now.

### The rule for when a case goes in

A case goes into its home when every run of the home stays green: walk's suite always, and step 7 where the home is on its list (`compile-ladder/gate/suite-compiled.tsv`). A listed home that fails compiled is red at the gate, unless a rung declares it leaving the list. So:

- a case that both paths pass goes in now;
- a case that walk passes goes in now if its home is not on the list, as the two new refusal files are: step 7 then counts the compiled failure, and the compiled fix adds the file to the list (its step 10);
- any other case goes in with the rung that fixes it, test first;
- a case that both paths get wrong is fixed on both paths in one rung, or the compiled rung goes first. Otherwise the walk rung's test would turn a listed home red, or drop it from the list.

### The renames, and every file that names each

The rename is a `git mv` of the `.fss` and of its `.test` where it has one, and an edit of the `component` line. Texts that record a past moment, such as the past batches' gate lists and reports, keep the old name.

- `tests/OverloadSingleParamUnbounded.fss` → `tests/DispatchArgumentShape.fss`. Named by `explorations/compile-ladder/gate/suite-compiled.tsv` (its line `tests/OverloadSingleParamUnbounded.fss one`, and its header comment), the ledger's R-1130 (a closed row), `explorations/coordinator/tools/suite-compiled/README.md` and `run.sh:26` (both tell R-1130's history; keep).
- `tests/XXXtupleTypeParam3.fss` → `tests/NoDuplicatesShapesRefused.fss`, with a new `.test`. Named by no live file: only past reports of the ladder (`compile-ladder/REPORT.md`, `ladder.tsv`, `results.tsv` and the rungs' reports). The team wrote it. Its `XXX` marks walk's refusal at load, which the rules make the right answer: `g(a, b)` beside `g(t: (ZZ32, ZZ32))` is one domain. The rename turns it into the refusal test that it is. Its lines change only at the `component` line. The rung lists that line's before and after.
- `tests/TwoTraitsNoMeetWalk.fss` and `.test` → `tests/MeetRuleOverlapRefused.fss` and `.test`. Named by no other live file. Its `.test` key widens to name the checker's count too.
- `tests/XXXVarargsBesidePlainWalk.fss` → `tests/VarargsExpansionDispatch.fss`, at R-1309's fix. Named by `suite-compiled.tsv` and the ledger's R-1309 (its reproducer).
- `tests/InheritedMethod.fss` → `tests/DottedMethodScopeInheritance.fss`. Named by `suite-compiled.tsv`. The team wrote it; only its `component` line changes.
- `compiler_tests/XXXGetterBoundOrderChecker.fss` and `.test` → `XXXTwoBoundsMemberAmbiguousChecker.fss` and `.test`. Named by the ledger's R-1113 (its reproducer). The `.test`'s `tests=` line and its count key change with it.

### What the design does not do

- It moves no compiled test into `tests/`, though `OverloadedFnValue` runs under walk too (here: `PASS`). A move lowers the compiler track's count of tests, which the gate's compare reads as red (`gate.md`, step 5), unless the batch declares it.
- It merges no pair of existing twins. Several cases are held twice today, once in `tests/` and once in `compiler_tests/`, by their names and first comments: `DispatchCrossingMeetWalk` and `DispatchCrossingMeet`, `TwoTraitsNoMeetWalk` and `XXXTwoTraitsNoMeet`, `CrossComponentDispatchWalk` and `CrossComponentDispatch`, `NumeralMostSpecificWalk` and `NumeralMostSpecificCompiled`, `GenericPairExcludesTogetherWalk` and `GenericPairExcludesTogether`, `NoDuplicatesRuleWalk` and `XXXNoDuplicatesRule`, `XXXOprParamMethodWalk` and `OprParamOnlyObjectCompiled`. I did not compare their programs line by line. Where the `tests/` twin is on step 7's list, the compiled twin repeats it. Dropping a twin is a cleanup for the curator to order, with the count declared.
- It adds no case to the closed-trait, self-type, abstract-cover, `where` and `asif` dimensions, which their tests already hold.

## 6. The probes

`probes/run-probes.sh <tree> <work-dir> <P.fss>...` runs each probe under walk, then `fortress compile` and `fortress run` on the prelude, then on the one library, from a copy of its folder, and prints each run's last lines. From the worktree's root, after the skill's setup lines:

    bash tmp/run-probes.sh $PWD $PWD/tmp/pr1 <the probes' paths>

The 19 probes of this design, and the earlier programs run again here, gave these results. A line is walk / prelude / one library.

| probe | case | walk | prelude | one library |
|---|---|---|---|---|
| `DeTupleHeldAtAny` | A4 | `f(t)`: `f(a: ZZ32, b: ZZ32)` | `f(x: Any)` | `f(x: Any)` |
| `DeUnitHeldAtAny` | A5 | `f(u)`: `f()` | `f(x: Any)` | `f(x: Any)` |
| `DeUnitParamDuplicate` | A6 | refused, 'fails because their parameter lists have the same types' | 'There are multiple declarations of f with the same parameter type: ()' | the same |
| `DeReturnRuleTupleInstance` | A9 | loads, prints `END` | 'the return type of (ZZ32, ZZ32)->Box[\ZZ32\] ... should be a subtype of the return type of [\T\]T->Box[\T\]' | the same |
| `DeVarargsBesideTwoAny` | V4 | `f(a, a)`: varargs; `f(a, s)`: `(Any, Any)`; the rest varargs | 'Can't compile VarArgs yet' | compiles; the run dies, 'NoSuchMethodError: ... DeVarargsBesideTwoAny.f(FZZ32, FZZ32)' |
| `DeVarargsBesideGenericOne` | V5 | `f[T](x: T)` at all five calls | the varargs wall | `f(a)`: varargs; `f(a, a)`: `f[T]`; then 'AbstractMethodError: ... apply()' |
| `DeVarargsBesideLoneTuple` | V6 | refused, same types | 'multiple declarations of f with the same parameter type: (ZZ32, ZZ32)' | the same |
| `DeArrowParamsNoExclusion` | M3 | refused, 'are unrelated (neither subtype, excludes, nor equal) and no excluding pair is present' | 'Invalid overloading of f' | the same |
| `DeTwoBoundsBesideOneBound` | B1 | generic at `Both` and `ab`, plain at `OnlyA`, both orders | the same | the same |
| `DeTwoBoundsOrderDuplicate` | B2 | refused, same types | 'multiple declarations of g with the same parameter type: T' | the same |
| `DeNumeralTupleParam` | N1 | `f(1, 2)`: `f(a: Any, b: Any)` | `f(p: (NN32, NN32))` | `f(p: (NN32, NN32))` |
| `DeNumeralVarargs` | N2 | `f(1, 2)`: `f(a: Any, b: Any)`; `f(1)`: varargs | the varargs wall | `f(1, 2)`: `f(a: Any, b: Any)`; `f(1)`: varargs |
| `DeNakedCallShadowed` | K2 | `T.m` inside, top-level `m` outside | the same | the same |
| `DeNakedCallShadowedRefused` | K3 | the call stops, 'Unification error: Closure/Constructor for m param 1 (x:String) got arg 3: ZZ32' | compiles; prints `top-level m(x: ZZ32)` | the same |
| `DeOwnWiderMethodNoMeet` | K4 | `T.m(x: ZZ32)` | 'Invalid overloading of m in object O: (O, Any)->String ... and (T, ZZ32)->String' | the same |
| `DeGetterBesideOwnMethod` | K6 | `2`, `2` | `2`, `2` | `2`, `2` |
| `DeArrowAtAnyContravariant` | F5 | `f(g: ZZ32 -> ZZ32)` at `h`, `k`, `ha`, `ka`; `f(x: Any)` at `n` | the same | the same |
| `DeOprSameActual` | O2 | refused, '... fails because their parameter lists have the same types' | 'Likely bug in static analysis, apparently malformed overload set not rejected' | the same |
| `DeNoDuplicatesFamily` | form RF | refused at the first pair, `g` | 'has 4 errors': `g`, `u`, `v`, `w` | the same |
| review's `CgTupleParamArity`, `...Method` | A2, A3 | tuple | two Objects | two Objects |
| review's `CgTupleParamSameDomain` | A1 | refused | refused | refused |
| review's `CgGetterBesideMethod` | K5 | `1`, `1` | `2`, `2` | `2`, `2` |
| review's `ChkTraitBodyName` | K7 | `O.k() = 1` | 'NoSuchMethodError' | the same |
| review's `ChkOrInferA` / `ChkOrInferB` | F4 | `String` / `ZZ32` | `ZZ32` / `String` | the same as the prelude |
| review's `ChkMethodBoundsAB` | B4 | runs | 'Ambiguous method invocation T.m' | the same |
| review's `ChkGetterBoundsRunBA` | B3 | `Dog` | `Animal` | `Animal` |
| review's `LoaderTupleDuplicate` | A8 | refused at the instance | 'ClassFormatError: Duplicate method name "m"' | the same |
| review's `LoaderOprMethod` | O3 | refused at the instance, same types | 'ClassCastException: ... NamedOp cannot be cast to ... Id' | the same |
| review's `xcomp/GenTabMix2` | C2 | `sq101` | `sq1` | `sq1` |
| the fix's `VarargsTwoEmpty` | V7 | `1` | 'Likely bug in static analysis' | the same |
| the fix's `VarargsMeetOnly` | V8 | refused, '(first) a is less specific than (second) a' | 'Invalid overloading of f' | the same |
| the fix's `OprOwnOperator` | O1 | refused, the Return Type Rule | compiles; `4` | the same |
| `compiler_tests/OverloadedFnValue` | F1 | `PASS` | `PASS` | `PASS` |

`GenTabMix2` was run by hand after `GenTab.fss`, from a copy of `xcomp/`, since the script compiles no helper component first:

    cd tmp/rv/xcomp && ../../../bin/fortress compile GenTab.fss && ../../../bin/fortress compile GenTabMix2.fss && ../../../bin/fortress run GenTabMix2

Walk ran with the worktree's filled caches, so walk's checks against the library's declarations did not run (R-342). None of the cases needs them.

## 7. The defects, as draft rows

Each row below passes `ledger.py check --rows` but for its `?` number, and its reproducer ran at `e0882a6511`. The section is the ledger's section title. "The design" in "found by" is this note.

**Draft note on R-1310** (its claim already says "a compiled call never runs a more specific declaration of another number of parameters"): `The same where the one argument holds a pair or (): beside f(a: ZZ32, b: ZZ32) or f(), f(t) for t: Any = (3, 4) or u: Any = () runs f(x: Any) on both libraries, the more specific declaration under walk (explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeTupleHeldAtAny.fss, DeUnitHeldAtAny.fss, at e0882a6511). A fix that groups a lone tuple parameter by its elements alone misses it.`

**Draft note on R-444** (its reproducer is `none`): `Reproduced at e0882a6511 by explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeOwnWiderMethodNoMeet.fss: walk prints T.m(x: ZZ32); both libraries refuse, 'Invalid overloading of m in object O'.` The rung that fixes it moves the reproducer to its test.

1. Section 4, "Operators and overloading under walk":

        | ? | under walk a generic declaration of one parameter of an unbounded type runs in place of a varargs declaration whose expansion is more specific: beside `f(xs: ZZ32...)`, `f(a)`, `f(a, a)` and `f()` for `a: ZZ32` run `f[\T\](x: T)` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeVarargsBesideGenericOne.fss | the dispatch edge-suite design | siblings: 1309. The expansions at one, two and no arguments, `(ZZ32)`, `(ZZ32, ZZ32)` and `()`, lie strictly inside the generic's declared domain, so the varargs declaration is the more specific at each. At e0882a6511 walk prints `f[T](x: T)` at all five calls of the probe; `f(s)` and `f(a, s)` rightly run the generic. Against the one library the compiled run is right at `f(a)`, its own row for the rest. |

2. Section 5, "Overloading on the compiled path: checker and dispatch":

        | ? | compiled against the one library, `f(a, a)` for `a: ZZ32` runs `f[\T\](x: T)` beside the more specific `f(xs: ZZ32...)`, and `f()` then dies, 'AbstractMethodError: ... does not define or inherit an implementation of ... apply()' | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeVarargsBesideGenericOne.fss | the dispatch edge-suite design | siblings: 1086, 1228, 1308. At e0882a6511 `f(a)` runs the varargs body, as it should. The mechanism is not read; `CodeGen.partitionByArgCount` groups declarations by their number of parameters, a varargs one counted once (R-1086's notes). The prelude refuses the varargs parameter. Walk runs the generic at every call, its own row. |

3. Section 12, "The compiled path: constructs, crashes and the switch-over":

        | ? | compiled against the one library, `f(a, a)` for `a: ZZ32` dies beside `f(xs: ZZ32...)` and `f(a: Any, b: Any)`, 'NoSuchMethodError: ... f(FZZ32, FZZ32)': the dispatch calls a method of two parameters that no declaration emits | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeVarargsBesideTwoAny.fss | the dispatch edge-suite design | siblings: 1086, 1228. The expansion at two arguments, `(ZZ32, ZZ32)`, is more specific than `(Any, Any)`, so the call runs the varargs body, as walk does at e0882a6511; `f(a, s)` runs `f(a: Any, b: Any)`. The compile exits 0. The mechanism is not read. The prelude refuses the varargs parameter. |

4. Section 4:

        | ? | under walk a pair of numerals does not reach a declaration of one pair parameter that their coercions make more specific: `f(1, 2)` runs `f(a: Any, b: Any)` beside `f(p: (NN32, NN32))`; the compiled path runs `f(p)` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/conversions-coercions.tex`, "Coercion Resolution" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeNumeralTupleParam.fss | the dispatch edge-suite design | By the curator's rule for numerals at a call, a numeral reaches by its own coercion a declaration more specific than the one its default fits, and a tuple coerces element by element. Walk does so for two parameters, `same(a: NN32, b: NN32)` in `tests/NumeralMostSpecificWalk.fss`, not for one pair parameter. At e0882a6511 both libraries print `f(p: (NN32, NN32))`, walk `f(a: Any, b: Any)`. |

5. Section 4:

        | ? | under walk numerals do not reach a varargs declaration whose expansion their coercions make more specific: `f(1, 2)` runs `f(a: Any, b: Any)` beside `f(xs: NN32...)` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/conversions-coercions.tex`, "Applicability with Coercion" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeNumeralVarargs.fss | the dispatch edge-suite design | An expansion applicable with coercion makes the varargs declaration applicable with coercion, and by the curator's rule for numerals the more specific declaration that a numeral's coercion reaches runs: `(NN32, NN32)` lies inside `(Any, Any)`. `f(1)` runs the varargs body. At e0882a6511. The compiled checker against the one library chooses as walk does, its own row. |

6. Section 5:

        | ? | the compiled checker, against the one library, does not let numerals reach a varargs declaration whose expansion their coercions make more specific: `f(1, 2)` runs `f(a: Any, b: Any)` beside `f(xs: NN32...)` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/conversions-coercions.tex`, "Applicability with Coercion" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeNumeralVarargs.fss | the dispatch edge-suite design | The numeral's exception to the order of the checker's attempts (the curator's rule that a numeral's own coercion can reach a more specific declaration) does not read a varargs expansion. At e0882a6511; `f(1)` runs the varargs body. The prelude refuses the varargs parameter. Walk chooses the same, its own row. Running the varargs body at two arguments meets draft row 3. |

7. Section 5:

        | ? | the compiled checker accepts, inside a trait whose dotted `m(x: String)` shadows a top-level `m(x: ZZ32)`, a call `m(n)` at `n: ZZ32`, and the run calls the shadowed top-level function; walk stops the call | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/declarations.tex`, "Reach and Scope of Declarations" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeNakedCallShadowedRefused.fss | the dispatch edge-suite design | A dotted method declaration in a trait shadows a top-level declaration of its name within the trait, so `m` there names only the dotted method, which a `ZZ32` does not fit: a static error. At e0882a6511 both libraries compile the probe and print `top-level m(x: ZZ32)`; walk stops, 'Unification error: Closure/Constructor for m param 1 (x:String) got arg 3: ZZ32'. Where the calls fit (`DeNakedCallShadowed.fss`), the paths agree. |

8. Section 4:

        | ? | walk loads `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]`, which the Return Type Rule refuses: at `T = (ZZ32, ZZ32)` the generic returns `Box[\(ZZ32, ZZ32)\]`, which `Box[\ZZ32\]` is not below | NEGATIVE-VERIFIED | implementation gap (walk) | `advanced/overloading.tex`, "Declarations with Static Parameters" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeReturnRuleTupleInstance.fss | the dispatch edge-suite design | siblings: 1048, 1044. An unbounded type parameter holds tuples, so the plain declaration lies inside the generic's domain, and no instance of the generic applicable to a pair returns a supertype of `Box[\ZZ32\]`. At e0882a6511 both libraries refuse: 'the return type of (ZZ32, ZZ32)->Box[\ZZ32\] ... should be a subtype of the return type of [\T\]T->Box[\T\]'. Walk prints `END`. |

9. Section 5:

        | ? | the compiled checker accepts one operator passed for two operator parameters with infix methods, `object O extends Q[\BOXTIMES, BOXTIMES\]` for `trait Q[\opr OPA, opr OPB\]`; the code generator then stops: 'Likely bug in static analysis, apparently malformed overload set not rejected' | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/trait-parameters.tex`, "Operator Parameters" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeOprSameActual.fss | the dispatch edge-suite design | siblings: 1366, 1486. Restriction 1: where a trait declares or inherits operator methods of one fixity for two operator parameters, the actual operators of an instantiation must differ. At e0882a6511 walk refuses the object at load, its two methods 'fails because their parameter lists have the same types'; both libraries stop in the code generator. Restriction 2 is not reachable while R-1366 crashes the checker. |

10. Section 4:

        | ? | walk loads an object whose getter and method of one name overlap across its body and its supertraits, and runs one body for both: `O.x` and `O.x()` give 1 for `extends { P, Q }`, and 2 for an object's own `x()` beside an inherited getter `x` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/traits.tex`, "Method Declarations" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeGetterBesideOwnMethod.fss | the dispatch edge-suite design | siblings: 1494, 1073. "Getter names may not overlap ordinary method names." The disambiguator refuses the two in one body, 'Getter/setter declarations should not be overloaded with method declarations.', not across a body and its supertraits. At e0882a6511 the review's `CgGetterBesideMethod.fss` prints 1, 1 under walk, and the own-method probe 2, 2. The checker's half is R-1494. Batch 42's rung G is planned to fix both halves. |

11. Section 4:

        | ? | walk refuses a valid overload set whose meet only a varargs declaration's expansion declares: `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)`, '(first) a is less specific than (second) a' | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | explorations/compile-ladder/fix-deterministic-compile/probes/VarargsMeetOnly.fss | the dispatch edge-suite design | Valid overloadings with varargs are judged on the expansion (advanced/overloading.tex, "Principles of Overloading"); at two arguments it is `f(ZZ32, ZZ32)`, the meet of the other two. The compiled checker refuses the set too, 'Invalid overloading of f', the draft row e of `compile-ladder/fix-deterministic-compile/CRASHES.md`. At e0882a6511. |

The draft rows a, b, c, d and e of `compile-ladder/fix-deterministic-compile/CRASHES.md` are still drafts. Their runs here (V7, V8, O1) give what that note gives.

## 8. The rungs

Each rung writes its cases into their homes first and sees them fail, as the skill's order says, except rung S, which writes only cases that pass. The sizes are rough counts of rungs. "Fits batch 42" means that the rung touches no file that a batch-42 rung edits, by the files that `coordinator/CLIMB-BATCH-42.md` names; no declaration was compared.

| rung | what it does | cases | rows | size | where |
|---|---|---|---|---|---|
| S | the suite: the renames, the refusal families, the cases that pass on both paths, the new refusal file walk already passes | A6, V6, B2, M3, B1, K2, F5, B4, K3 (walk's text), O1, O2, O3 | none fixed | ½ to 1 | fits batch 42: tests only. Batch 42's M1 moves the compiler track's plain tests onto the one library; if it moves `OverloadedFnValue`, F5 goes into the moved file |
| W1 | walk's load check: the Meet Rule for dotted methods with the receiver read, the Return Type Rule at a tuple instance, two varargs expansions that meet, an expansion as the Meet Rule's third, and the varargs Meet message's crash | K4, A9, V7's walk half, V8's walk half, V9's walk side | R-444, draft rows 8, 11, the fix's b and d | 1 to 2 | fits batch 42: `interpreter/` only |
| W2 | walk's choice: a plain declaration over a varargs expansion, and numerals through a pair parameter; renames R-1309's test at its promotion | V3, N1 | R-1309, draft row 4 | 1 | fits batch 42: `interpreter/` only |
| C1 | the compiled dispatch of varargs: the expansion at each count, beside a plain or a generic declaration; then walk's half of V5 | V4, V5 | draft rows 1, 2, 3; R-1086, R-1228, R-1308 beside them | 2 | after K1, which owns `OverloadSet.generateCall`'s arms |
| C2 | the compiled dispatch across numbers of parameters: a lone tuple parameter, a pair or `()` held at a one-parameter type | A2, A3, A4, A5 | R-1310 and its note | 1 to 2 | after K1 (`RANKED.md`) |
| C3 | the checker's missing refusals: two varargs expansions that meet, an expansion as the Meet Rule's third, an `opr`-parameter method against the component's operators, both restrictions on actual operators, a call that reaches a shadowed top-level function | V7, V8, O1, O2, O3, K3 | the fix's a, c, e; draft rows 7, 9; R-1366 | 2 to 3 | after batch 42's G and D, which edit the checker's overloading check and the disambiguator |
| C4 | numerals through a varargs expansion, both paths | N2 | draft rows 5, 6 | 1 | after C1 |
| C5 | P-181's static errors: a member read through two bounds, an overloaded function at a generic arrow | B3, F4 | R-1113, R-1491 | 1 | may fit batch 42 (`typechecker/impls/Common.scala`, the checker's inference); not checked against G and D |
| C6 | a call whose chosen declaration is generic reaches a more specific plain one, the caller's own or another component's | C2 | R-1492, R-1306 | 1 to 2 | after the mechanism is read (`RANKED.md`) |
| C7 | a dotted method named as a value inside its trait | K7 | R-1498 | 1 | after K1 (`RANKED.md`) |
| C8 | one `opr`-instantiated method inherited by two types | O5 | R-1486 | 1 | waits on the curator's choice among the options of `CRASHES.md`, "R-1486" |

Batch 42's G and D already take K5, K6 (with draft row 10, walk's half) and A8.

The total is about 12 to 17 rungs beyond G and D: S ½ to 1, W1 1 to 2, W2 1, C1 2, C2 1 to 2, C3 2 to 3, C4 1, C5 1, C6 1 to 2, C7 1, C8 1.

## 9. For the record

**Defects.** The eleven draft rows and two draft notes of section 7, each with its probe. No defect is known only from reading.

**Sentences of the specification made false.** None: nothing was changed.

**Decisions.**

- *The test forms.* I chose four forms (section 2). The alternative, a refusal test per path, doubles each refusal; the alternation key holds one case in one file on both paths. Walk's harness and `judge.py` both read `load_exception_matches` as a whole match (`FileTests.java:175-188`; `judge.py`, `unmet`), and the run of `DeNoDuplicatesFamily` shows the key met on both paths. No decision of the curator covers the form.
- *Refusal families.* Several refused pairs share one program where walk already refuses each, with the compiled count pinned. The alternative, one program a pair, is what the curator asked to avoid. The cost: walk is held to one pair a family. So a case that walk gets wrong gets its own program.
- *When a case goes in* (section 5): only where the home's runs stay green, else with its fix. The alternative, an `XXX` test now for each defect, as the skill's "How a defect is recorded" asks, would put cases outside their family homes, and the brief asks for draft rows, not tests.
- *Homes.* Where several existing files hold a family, I chose the revival's file over the team's where both fit (`OverloadSingleParamUnbounded` over `overloadTest1`), and kept a compiled-only home where the family's existing file is compiled (`OverloadedFnValue`). The team's `XXXtupleTypeParam3` and `InheritedMethod` become homes because they hold the family's first case.
- *A5's answer* rests on `basic/functions.tex`'s list of the forms that apply to `()`, which leaves out `(x: Any)`. By subtyping alone `f(x: Any)` would apply too, but `f()` is the more specific, so the answer is `f()` either way.
- *Out of scope.* The entry point `main` (R-1493) and pattern parameters (`RANKED.md`, "Not ranked") choose no declaration among overloads.

**Points to report.** None named by the brief.

**For FACTS.**

- Compiled on both libraries, a call whose one argument holds a pair or `()` at a one-parameter type never runs a declaration of two parameters or of none: `f(t)` for `t: Any = (3, 4)` beside `f(x: Any)` and `f(a: ZZ32, b: ZZ32)` runs `f(x: Any)`, where walk runs `f(a, b)`. Limits: a top-level function in one component, `Any` as the one parameter's type; methods and other components not tried. A worker who fixes R-1310's lone-tuple example alone would miss it. Evidence: `DeTupleHeldAtAny.fss`, `DeUnitHeldAtAny.fss`, at `e0882a6511`. Its row: R-1310, with the draft note. Detail: section 6.
- Walk's numeral choice reaches a more specific declaration of two parameters but not one of one pair parameter or a varargs expansion; the one library's checker reaches the pair but not the expansion. Limits: `NN32` numerals, beside `(Any, Any)`. Evidence: `DeNumeralTupleParam.fss`, `DeNumeralVarargs.fss`, at `e0882a6511`. Rows: draft rows 4, 5, 6. Detail: section 6.
- A refusal program of `tests/` can be judged on both paths by one key, `load_exception_matches=(?s).*(walk's text|the checker's text).*`; with the compile's error count as the checker's text, one program pins several refusals on the compiled path and one under walk. Limits: walk shows only its first refusal; the run was on one program, through `harness-one.sh` and `judge.unmet`, not through a gate's step 7. A worker who writes a walk refusal test and a compiled one for each case would double them. Evidence: `DeNoDuplicatesFamily.fss` with the key of section 2: 'OK (1 test)' from `harness-one.sh`; `judge.unmet` gives `None` on both libraries' output and a key when the count reads 3. Detail: section 2.

**Commands.** `probes/run-probes.sh <tree> <work-dir> <P.fss>...`, section 6. To check a `.test` key against a compile's output as step 7 does:

    python3 -I -c "import sys; sys.path.insert(0,'explorations/coordinator/tools/suite-compiled'); import judge; k={a:b for a,b in judge.props('X.test').items() if a.startswith('load_')}; print(judge.unmet(k, open('compile-output.txt').read()))"

**Rules for the skills.**

- A case added to a program on step 7's list must pass compiled on the list's library, or the gate is red; a case that only walk passes goes into a file off the list, or waits for its compiled fix. Evidence: `gate.md`, "The suite on the compiled path"; `suite-compiled/README.md`, "The step".
- The alternation key and the count key of section 2, as a way to test one refusal on both paths from one file.

**Questions for the curator.**

- **R-1491, optional** (F4). `SETTLED.md` reads P-181 as making `app2(hh)` a static error: two instances fit, and nothing ranks them. The design takes that answer. Alternatives: (a) the static error, the program writes `app2[\String, ZZ32\](hh)`, as Java and Scala refuse; (b) a new rule that picks an instance, which no team source holds. With (a) nothing else changes. With (b) the rule must be written into the specification, and both paths changed to it. A decision on record that bears on it: P-181.
- None other: every other case's answer is settled by the specification or a decision on record.
