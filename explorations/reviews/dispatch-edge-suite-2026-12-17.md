<!-- The dispatch edge-case suite's design: the dimensions whose crossings decide which declaration a call runs or whether a program is refused, the boundary cases chosen on each side and at the crossings, each case's expected answer and source, its test form and its home file, the existing test that covers it, the probes run on walk and both compiled libraries, the draft ledger rows, the rungs that add the cases and fix what they expose, and a review of the design by a second agent, which changed it in place (section 10). -->

# The dispatch edge-case suite: design (2026-12-17)

Brief: the coordinator's brief of 2026-12-17 to design a test suite for dispatch and overloading, with the curator's additions sent during the work: families of cases in few files, each placed beside the existing tests of its kind; each case tested once, in one file; an existing file that tests a case is its home; a home whose name does not describe its family is renamed. Worktree `/home/user/fortress-dsuite`, seeded from `/home/user/fortress-base42` at `e0882a6511` (main; its code is the base build's `059a990bb5`, and `origin/main` at `48b1e6c81b` changes only `PLAN.md`). JDK 25, `FORTRESS_THREADS=1`. Nothing in the original tree was changed.

## 1. Summary

The numbers below are the design's after its review (section 10 lists what the review changed).

- Sixteen dimensions decide which declaration a call runs, or whether a program is refused (section 3). The design picks 100 cases on their boundaries and at their crossings (section 4).
- 58 cases are already tested by a gated test, which stays their home. 42 are not. 40 of them ran on walk and on both compiled libraries: 34 probes of this design (19 of the design, 15 of the review), and 16 earlier probes and tests run again on today's code. The other 2 rest on their rows' probes (R-559's fifth route, R-1486).
- Of the 40, 14 give the expected answer on every path. 25 depart from it on at least one path. One, L1, is refused alike on every path, and the specification does not settle whether it should be (section 9).
- Of the 25, 13 are defects that the ledger does not hold: 13 draft rows and draft notes on R-1310 and R-444 (section 7). 11 are known: R-1310, R-1497, R-444, R-1494, R-1498, R-1492, R-1491, R-1366, and the determinism fix's unfiled draft rows a, b and c. The last, B4, is a static error that walk cannot see until it runs the checker (P-12).
- Where the paths disagree, the specification or a decision of the curator settles the answer in every case but one. That one is R-1491's optional question: whether a rule should pick an instance for an overloaded function at a generic arrow, in place of the static error (section 9).
- A "covered" case is held on the paths that run its home, and section 5 says which: a home in `tests/` is held under walk, and compiled only if it is on step 7's list; a home in a compiled folder is held compiled only. Most covered cases are held on one path alone, or twice by a pair of twin files (section 5, "Which paths hold a covered case"). Rung T brings each to one home that both paths run.
- The cases go into 10 existing home files, 6 of them renamed, and 7 new files: 5 refusal programs, one refusal family and one compiled refusal (section 5). Batch 42's rungs G and D write their own tests for 3 more cases.
- A case goes into its home only where the home's runs stay green: under walk, and on step 7 where the home is on its list. 19 cases can go in now, by a tests-only rung, and 4 refusals that walk misses go in now as `XXX` tests, which are their homes. The others go in with the rung that fixes them, test first.
- The fixes split into about 14 to 20 rungs beyond batch 42's G and D (section 8). Three of them touch no file that a batch-42 rung edits: the tests-only rung and two walk rungs. They could join batch 42.

## 2. How to read the cases

Each case gives, in the tables of section 4:

- **Outline:** the program in brief. `a: ZZ32`, `s: String` unless it says otherwise.
- **Expected:** which declaration runs, or the static error, with its source.
- **Form:** one of five.
  - *W7*: a case in a program of `ProjectFortress/tests/` that asserts which declaration ran. Each declaration returns its own label, and the program asserts `assert(f(x), "label", "...")`. `testSystem` runs it under walk. The gate's step 7 runs it compiled once its file is on step 7's list.
  - *R*: a refusal program of `tests/` with a `.test` key that names both paths' messages: `load_exception_matches=(?s).*(walk's text|the checker's text).*`. Walk's harness reads the key at load, and step 7's judge reads it against the compile's output (`explorations/coordinator/tools/suite-compiled/judge.py`, `unmet`). A failure while a top-level variable is initialised counts as a refusal at load, so a refusal that walk finds only when a call runs goes in a top-level initialiser.
  - *RF*: a refusal family. One program holds several refused pairs, each under its own name. The compiled checker reports them all, and the key pins their number: `...|X.fss has 4 errors\.`. Walk stops at its first refusal, so walk is held to one pair a program. Only cases that walk already refuses go into a family. A case that walk gets wrong gets its own program. The limit of the form: under walk the family is green when walk refuses any one of its pairs, so a pair that walk stops refusing goes unseen while another still is. The compiled count holds every pair. Walk is held to each pair only once it runs the checker (P-12). Put first in the family the pair whose refusal walk reaches by the least common route. This order holds across names only: within one name's overload set, walk's own order decides which pair it refuses first (`ProjectFortress/tests/OprParamOverloadRefused.test:2`; F-559).
  - *C*: a compiled refusal test of `compiler_tests/`, for a static error that needs static types. Walk checks no static types until it runs the checker (P-12).
  - *XR*: form R for a refusal that walk misses today, written now as an `XXX` test: `tests/XXXName.fss` with the key in `XXXName.test`. It is green while walk loads the program, and red once walk refuses it (`tests-writing.md`, "Where a test goes, and how it passes"). Such a case needs a program of its own in any event, so the `XXX` test is its home from the start, and its row's reproducer. The rung that fixes walk promotes it: the prefix goes, by `git mv`.
- **Home:** the file the case lives in, and its mark: *covered* (an existing test checks it), *add* (it goes into an existing file), or *new* (it goes into a new file).
- **Today:** walk (W), compiled on the prelude (P), compiled on the one library (O). "=" means the path gives the expected answer. "covered" in this column means only that a gated test asserts the case; section 5, "Which paths hold a covered case", says on which paths.

The form RF was checked once: `probes/DeNoDuplicatesFamily.fss` with the key above is green through walk's harness (`harness-one.sh`, 'OK (1 test)'), and `judge.unmet` finds the key met by the compile output of both libraries, and unmet when the count reads 3.

## 3. The dimensions

Each dimension is a rule of the specification or a decision of the curator. Its boundary is where the rule changes its answer.

1. **The argument's shape.** A function takes one argument, which may be a tuple or `()` (`basic/functions.tex`, "Function Applications"; `basic/overloading.tex`, "Applicability to Named Functional Calls": "a functional has a single parameter, which may be a tuple"). So a lone tuple parameter and parameters of its element types are one domain. A one-parameter declaration and a declaration of two parameters both apply to a pair. An unbounded type parameter holds tuples, and so does a trait's type parameter at an instance: `f(a: ZZ32, b: ZZ32)` defines an abstract `f(x: T)` at `T = (ZZ32, ZZ32)`. Only the one argument is a tuple: a tuple inside it stays one element, so `f(p: (ZZ32, ZZ32), c: ZZ32)` and `f(a: ZZ32, b: ZZ32, c: ZZ32)` are two domains that share no value.
2. **Varargs.** A varargs declaration is one declaration for each number of arguments, none included. It is compared and checked by its expansion (`basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters"; `advanced/overloading.tex`, "Principles of Overloading").
3. **Subtype order, exclusion and the three rules** among declarations without static parameters (`advanced/overloading.tex`, "Subtype Rule", "Incompatibility Rule", "Meet Rule"). Arrow types never exclude each other, and an arrow type is contravariant in its parameter, so of `f(g: ZZ32 -> ZZ32)` and `f(g: Any -> ZZ32)` the second is the more specific (`basic/types-vals-vars.tex`, "Arrow Types"). A call with no statically most applicable declaration is a static error, also at a type that holds no value (P-181).
4. **Static parameters.** Declarations are compared by their declared domains, each over all its instances (P-45). Exclusion is read over the whole tuple of parameter types (P-152). A type parameter that nothing fixes takes its bound (P-48). The Return Type Rule holds over every instance (`advanced/overloading.tex`, "Declarations with Static Parameters").
5. **A bound of two types.** `T extends {A, B}` is one intersection, whatever the written order. The order of declarations never decides a call (P-181).
6. **Static type and dynamic type.** A call dispatches by the arguments' run-time types over every visible declaration that they can reach (P-181; `basic/overloading.tex`, "Overloading Resolution").
7. **Coercion and numerals.** A coercion never changes which declaration runs where one fits. A numeral's own coercion can reach a more specific declaration (P-46, P-49; `basic/conversions-coercions.tex`, "Coercion Resolution"), but only a coercion that takes the numeral: one beyond the type's range keeps its default. A numeral beside a value typed `Any` keeps its default too. Where several declarations apply only by coercion and none is more specific, the call is refused, 'Ambiguous coercion'. Tuples coerce element by element (same chapter, "Coercions for Tuple and Arrow Types").
8. **Kinds of method and their scope.** A dotted method shadows a top-level function of its name inside its trait and inside every type that extends it, and it shadows a functional method of its name that another type provides (`basic/declarations.tex`, "Reach and Scope of Declarations"; `basic/overloading.tex`, "Principles of Overloading"). No type has a functional method and a dotted method of one name, directly or by inheritance (the same section). A top-level function must not be more specific than a functional method. A dotted method is more specific only where its receiver and its parameters both are (`basic/overloading.tex`, "Overloading Resolution"). Getter names may not overlap ordinary method names (`basic/traits.tex`, "Method Declarations").
9. **Inheritance.** What an object provides, by declaration and inheritance; `override` widens; the order of the `extends` clause never decides (P-181).
10. **Components and imports.** The overload set is every visible declaration, whichever component declares it (P-181; `basic/components/source-code.tex`, "Cross-Component Overloading").
11. **Function values.** An overloaded function as a value is the whole overloaded function, and each application dispatches (`basic/functions.tex`, "Function Applications"). A generic function as a value takes its static arguments from the arrow type that receives it (`basic/inference.tex`, "The Static Arguments of a Call").
12. **Operators: fixity and operator parameters.** Declarations of one operator name and different fixity are not overloaded: they are unambiguous declarations (`basic/overloading.tex`, "Principles of Overloading"). So a prefix operator at a pair and the infix operator at its elements are two declarations, where two functions would be one domain (dimension 1). An `opr`-parameter method must satisfy the overloading rules with the component's operators. Two restrictions limit the actual operators (`basic/trait-parameters.tex`, "Operator Parameters").
13. **Closed traits, self types and abstract cover** (P-60, P-146, P-147, P-157).
14. **`where` clauses and type assumptions** (P-151; `basic/expressions/type-annotation.tex`).
15. **The expected type at an argument.** The checker tries a call by subtyping first, and coerces only when that attempt is not kept (P-49). A call written as another call's argument is checked again against each declaration's parameter type (P-51). The rule is the checker's alone: walk has no static types, so its cases have form C.
16. **Nested scopes.** Local functions of one block may be overloaded (`basic/functions.tex`, "Local Function Declarations"). A local function does not shadow a top-level function of its name: the specification permits no shadowing but the kinds it lists (`basic/declarations.tex`, "Reach and Scope of Declarations"). Whether the two are then overloaded, or the local one refused, is not settled (section 9).

Dimensions 13 and 14 are densely tested already: the `Comprises*`, `Exclusion*`, `AbstractMethod*`, `GenericWhere*`, `WhereBound*` and `AsIf*` tests of `tests/` and `compiler_tests/`. The design adds no case there, and it does not list their cases: their homes were not read one by one, so the rule of one home a case is not checked for them. Rung T's survey covers them.

Keyword parameters are not built (`basic/overloading.tex`, the chapter's note), so the design has no case for them.

## 4. The cases

Probe paths below are under `explorations/reviews/dispatch-edge-suite-2026-12-17/probes/` (`De...` the design's, `Rv...` the review's of section 10), unless they name the review's folder (`reviews/jvm-name-collisions-2026-12-17/probes/`, "the review's") or the determinism fix's (`compile-ladder/fix-deterministic-compile/probes/`, "the fix's").

### A. The argument's shape

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| A1 | `g(t: (ZZ32, ZZ32))` beside `g(a: ZZ32, b: ZZ32)` | refused, No Duplicates: one domain (dimension 1) | RF · `tests/NoDuplicatesShapesRefused.fss` (the team's `XXXtupleTypeParam3.fss`, renamed; its two valid cases move out as A13) · covered | W P O = (the review's `CgTupleParamSameDomain`) |
| A2 | `g(p: (ZZ32, ZZ32))` beside `g(x: Object, y: Object)`; `g(a, b)` at `Object`s holding 3 and 4 | `g(p)` (dimension 1, 6) | W7 · `tests/DispatchArgumentShape.fss` (renamed `OverloadSingleParamUnbounded.fss`) · add, R-1310's rung | W =; P O `g(x, y)` (R-1310; the review's `CgTupleParamArity`) |
| A3 | A2 as an object's dotted methods | `O.g(p)` | W7 · same · add, R-1310's rung | W =; P O wrong (R-1310; the review's `CgTupleParamArityMethod`) |
| A4 | `f(x: Any)` beside `f(a: ZZ32, b: ZZ32)`; `f(t)` for `t: Any = (3, 4)`; `f(p)` for `p: Any = (3, "s")`. The same with `f[\T\](x: T)` in place of `f(x: Any)`, and among an object's dotted methods | the declaration of two parameters at `t`; the one-parameter declaration at `p` (dimension 1, 6) | W7 · same · add, R-1310's rung | W =; P O the one-parameter declaration at `t`, in all three settings (draft note on R-1310; `DeTupleHeldAtAny`, `RvTupleHeldBesideGeneric`) |
| A5 | `f()` beside `f(x: Any)`; `f(u)` for `u: Any = ()` | `f()` (`basic/functions.tex`: only `()`, `(x: ())` and varargs forms apply to `()`) | W7 · same · add, R-1310's rung | W =; P O `f(x: Any)` (draft note on R-1310; `DeUnitHeldAtAny`) |
| A6 | `u()` beside `u(x: ())` | refused, No Duplicates: "`()` means the same thing as `(_: ())`" (`basic/functions.tex`) | RF · `NoDuplicatesShapesRefused.fss` · add now | W P O = (`DeUnitParamDuplicate`) |
| A7 | `f[\T\](x: T)` beside `f(a: ZZ32, b: ZZ32)` | `f(a, b)` at two `ZZ32`, `f[\T\]` at one | W7 · `DispatchArgumentShape.fss` · covered | covered |
| A8 | in `object Q[\T\]`, `m(x: T)` beside `m(a: ZZ32, b: ZZ32)` | refused, Meet Rule for dotted methods: `T` and `(ZZ32, ZZ32)` neither exclude nor lie one inside the other, as `T` and `String` do not, and nothing is declared at their meet; at `T = (ZZ32, ZZ32)` the two are one domain (dimension 1, 4) | R · batch 42's rung D writes it; its family's compiled file is `compiler_tests/MeetRuleDottedTupleParamRefused`, the same pair across two supertraits | W refuses at the instance; P O `ClassFormatError` (R-1497; the review's `LoaderTupleDuplicate`) |
| A9 | `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]` | refused, Return Type Rule: at `T = (ZZ32, ZZ32)` the generic returns `Box[\(ZZ32, ZZ32)\]` | XR · `tests/XXXReturnRuleTupleInstanceRefused.fss` · new now; walk rung W1 promotes it | W loads; P O = (draft row 8; `DeReturnRuleTupleInstance`) |
| A10 | `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)`, A9's valid twin | valid | C · `compiler_tests/XXXOverloadReturnTupleDomain` · covered | P refuses (R-1048) |
| A11 | `f[\T extends Any\](x: T)` overloaded | refused, the written-`Any` restriction | R · `tests/OverloadSingleParamBoundAny.fss`; dotted: `compiler_tests/XXXOverloadDottedSingleParamBoundAny` · covered | covered |
| A12 | one, two and three parameters; none beside one | each by its count | W7 · `tests/overloadTest1.fss`, `tests/nullaryOverload.fss` · covered | covered |
| A13 | `object B extends A[\(ZZ32, ZZ32)\]` defines the abstract `f(x: T)` of `trait A[\T\]` by `f(a: ZZ32, b: ZZ32)`; `B.f(a, b)`, `B.f(t)` and `x.f(t)` for `x: A[\(ZZ32, ZZ32)\] = B`. And `h(a: ZZ32, b: ZZ32)` beside `h(t: (ZZ32, ZZ32, ZZ32))` | valid: one domain at the instance, so the object's method defines the abstract one, and all three calls run it; a pair and a triple exclude, each `h` by its count (dimension 1) | W7 · `DispatchArgumentShape.fss` · add now. The team wrote both in `XXXtupleTypeParam3.fss`, where they never ran: the program is refused at A1's pair | W P O = (`RvAbstractAtTupleInstance`) |
| A14 | `f(a: ZZ32, b: ZZ32, c: ZZ32)`, `f(p: (ZZ32, ZZ32), c: ZZ32)` and `f(a: ZZ32, q: (ZZ32, ZZ32))`; `f(a, a, a)`, `f((a, a), a)`, `f(a, (a, a))`, `f(t, a)`, `f(a, t)` | valid, three domains that share no value: a tuple inside the argument is one element (dimension 1); each call by its shape | W7 · same · add now. It guards batch 42's K1, which makes tuple spreading one function | W P O = (`RvNestedTupleNotFlattened`) |
| A15 | prefix `opr OTIMES(p: (ZZ32, ZZ32))` beside infix `opr OTIMES(a: ZZ32, b: ZZ32)`; `a OTIMES b`, `OTIMES t`, `OTIMES (a, b)` | valid: different fixity, so two unambiguous declarations, where A1's two functions are one domain (dimension 12); infix, prefix, prefix | W7 · same · add now | W P O = (`RvFixityTupleShape`) |

### V. Varargs

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| V1 | `f(x: ZZ32...)` beside `f(a: ZZ32, b: ZZ32)` | refused, No Duplicates at two arguments | C · `compiler_tests/XXXVarargsExpansionDuplicate` · covered | P O =; W refuses (fix's `CRASHES.md`) |
| V2 | `f(x: ZZ32...)` beside `f()` | refused at no arguments | C · `XXXVarargsExpansionDuplicateEmpty` · covered | covered |
| V3 | `f(x: ZZ32)` beside `f(xs: Object...)`; `f(a)` | `f(x: ZZ32)` | W7 · `tests/XXXVarargsBesidePlainWalk.fss`, renamed `VarargsExpansionDispatch.fss` at its promotion · covered | W wrong (R-1309); O = |
| V4 | `f(xs: ZZ32...)` beside `f(a: Any, b: Any)`; `f(a, a)`, `f(a, s)`, `f(a)`, `f()`, `f(a, a, a)` | varargs; `f(a: Any, b: Any)`; varargs at the rest | W7 · `VarargsExpansionDispatch.fss` · add, rung C1 | W =; O dies at `f(a, a)`, 'NoSuchMethodError' (draft row 3; `DeVarargsBesideTwoAny`); P the varargs wall |
| V5 | `f[\T\](x: T)` beside `f(xs: ZZ32...)`; `f(a)`, `f(a, a)`, `f()`, `f(s)`, `f(a, s)` | varargs at the first three, the generic at the last two | W7 · same · add, rung C1 | W generic at all five (draft row 1); O generic at `f(a, a)`, then `f()` dies, 'AbstractMethodError' (draft row 2; `DeVarargsBesideGenericOne`) |
| V6 | `v(xs: ZZ32...)` beside `v(p: (ZZ32, ZZ32))` | refused, No Duplicates at two arguments | RF · `NoDuplicatesShapesRefused.fss` · add now | W P O = (`DeVarargsBesideLoneTuple`) |
| V7 | `f(x: ZZ32...)` beside `f(y: String...)`; and `g(xs: ZZ32...)` beside `g(ys: Any...)` | both pairs refused, No Duplicates: each pair is one `f()` at no arguments. The first pair's element types exclude and the second's nest, so a fix that reads the element types alone passes one of them | XR · `tests/XXXVarargsExpansionsMeetEmptyRefused.fss` · new now; rungs W1 and C3 fix it | W loads both, `f()` runs the `ZZ32` one; P O 'Likely bug in static analysis' (the fix's draft rows a, b; the fix's `VarargsTwoEmpty`, `RvVarargsSubtypeMeetEmpty`) |
| V8 | `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)`, `f(x: ZZ32...)` | valid: the expansion `f(ZZ32, ZZ32)` is the meet | W7 · `VarargsExpansionDispatch.fss` · add, rung C3 | W P O refuse (the fix's draft row e; draft row 11; the fix's `VarargsMeetOnly`) |
| V9 | `f(a: ZZ32, x: Any...)` beside `f(a: Any, b: ZZ32, c: ZZ32)` | refused, Meet Rule at three arguments | C · `XXXVarargsExpansionMeet` · covered | P O =; W refuses with 'IndexOutOfBoundsException' (the fix's draft row d) |
| V10 | the Return Type Rule over an expansion | refused | C · `XXXVarargsExpansionReturnType` · covered | covered |
| V11 | a varargs third that covers the meet of two plain declarations of three parameters | valid | C · `VarargsExpansionMeetThird` · covered | covered |
| V12 | a varargs method, or a generic varargs function, beside another of as many parameters | each runs by expansion | C · `one_library_tests/XXXOneLibraryVarargsMethodOverloaded`, `XXXOneLibraryVarargsGenericOverloaded` · covered | O crash (R-1086, R-1228) |
| V13 | another component's plain declaration more specific than a varargs one | the plain one | C · `XXXOneLibraryCrossComponentVarargsReach` · covered | O wrong (R-1308) |
| V14 | a spread argument | its elements pass | W7 · `tests/XXXVarargsSpreadArgument.fss` · covered | W O wrong (R-1085) |
| V15 | `f(x: ZZ32, xs: ZZ32...)` beside `f(y: String, ys: String...)`, V7's valid twin; `f(a)`, `f("s")`, `f(a, a)`, `f("s", "t")` | valid: no expansion of one meets one of the other; each call by its first argument | W7 · `VarargsExpansionDispatch.fss` · add, rung C1 | W =; O compiles, the run dies at `f(a)`, 'NoSuchMethodError: ... f(FZZ32)' (draft row 3; `RvVarargsValidTwin`); P the varargs wall |

### M. Subtype order, exclusion and the Meet Rule, without static parameters

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| M1 | `(B, C)` and `(C, B)` with their meet `(C, C)` | the meet runs at two `C` | W7 · `tests/DispatchCrossingMeetWalk.fss` · covered | covered |
| M2 | over two unrelated traits, nothing at the meet | refused, Meet Rule | R · `tests/TwoTraitsNoMeetWalk.fss`, renamed `MeetRuleOverlapRefused.fss` · covered | covered |
| M3 | `f(g: ZZ32 -> ZZ32)` beside `f(g: String -> ZZ32)` | refused, Meet Rule: arrow types never exclude (dimension 3) | RF · `MeetRuleOverlapRefused.fss` · add now | W P O = (`DeArrowParamsNoExclusion`) |
| M4 | the Subtype Rule's return types: `(C, C): B` beside `(C, B): C` | refused | R · `tests/XXXReturnRuleObjectParamWalk.fss` · covered | covered |
| M5 | a call of two declarations at excluding types, at a type parameter bounded by both | refused, 'Ambiguous call': no statically most applicable declaration, also at a type that holds no value (P-181) | C · `compiler_tests/TieNoValueAmbiguous`, `GenericTieInUnitAmbiguous`, `GenericTieImportedAmbiguous` · covered | covered |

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
| N6 | `k(x: NN32)` beside `k(x: Any)`; `k(4294967295)`, `k(4294967296)`; `kk(1, 4294967296)` for `kk(a: NN32, b: NN32)` beside `kk(a: Any, b: Any)` | `nn32`, `any`, `any`: a numeral reaches a declaration only by a coercion that takes it, and one numeral beyond the range keeps the pair at its default (P-46; dimension 7) | W7 · `NumeralMostSpecificWalk.fss` · add now. The file holds the lower edge, `k(-5)` | W P O = (`RvNumeralBeyondRange`) |
| N7 | `g(5)` for `g[\T\](x: T)` beside `g(x: NN32)` | `g(x: NN32)` (P-46) | W7 · `tests/XXXNumeralBesideTypeParameterWalk.fss` · covered | W P wrong (R-1017) |
| N8 | a numeral beside a value typed `Any` that holds an `NN32` | the numeral keeps its default (P-46) | W7 · `tests/XXXNumeralBesideAnyWalk.fss` · covered | W wrong (R-1016) |
| N9 | a value that two coercions take, neither more specific; and a third that covers them | refused, 'Ambiguous coercion'; the covering one runs | C · `compiler_tests/CoercionTieAmbiguous`, `CoercionTieCovered` · covered | covered |
| N10 | a call that converts an argument for a generic declaration | it dispatches again on the converted values | W7 · `tests/DispatchConvertedAgain.fss` · covered | covered |

### K. Kinds of method and their scope

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| K1 | a top-level function more specific than a functional method | refused | R · `tests/PlainInsideTraitMethodRefusedWalk.fss`, `GenericInsidePlainTraitMethodRefusedWalk.fss` · covered | covered; R-1425 beside the library |
| K2 | top-level `m(x: ZZ32)`; `trait T` with dotted `m(x: String)` and `inner() = m("s")`; `m(n)` outside the trait | `T.m` inside, the top-level `m` outside (dimension 8) | W7 · `tests/InheritedMethod.fss`, renamed `DottedMethodScopeInheritance.fss` · add now | W P O = (`DeNakedCallShadowed`) |
| K3 | K2's trait with `inner(n: ZZ32) = m(n)`. And a trait with dotted `m(x: String)` and `inner(u: U) = m(u)`, where another trait `U` gives the functional method `m(self)` | both refused: the dotted `m` shadows the top-level `m`, and the functional `m` that another type provides, inside the trait, and no `m` in scope takes the argument | R · `tests/DottedMethodShadowsRefused.fss` · new now, walk's text only, the first pair alone; rung C3 adds the second pair and the checker's count | W stops each call, 'Unification error ... m param 1 (x:String) got arg'; P O compile both and run the shadowed `m` (draft row 7; `DeNakedCallShadowedRefused`, `RvDottedShadowsFunctional`) |
| K4 | `trait T` with `m(x: ZZ32)`; `object O extends T` with its own `m(x: Any)`, no `override` | refused, Meet Rule for dotted methods: neither is more specific with its receiver read | XR · `tests/XXXDottedMethodMeetOwnWiderWalk.fss`, named as its family's files are (K12) · new now; walk rung W1 promotes it | W runs `T.m`; P O = (R-444, whose reproducer is `none`; `DeOwnWiderMethodNoMeet`) |
| K5 | a getter `x` and a method `x()` from two supertraits, in both orders | refused (`basic/traits.tex`, "Method Declarations") | R · batch 42's rung G writes it | W `1`, P O `2` (R-1494; the review's `CgGetterBesideMethod`) |
| K6 | an object's own `x()` beside an inherited getter `x` | refused | R · batch 42's rung G | W P O accept, `2`, `2` (R-1494's notes; draft row 10 for walk's half; `DeGetterBesideOwnMethod`) |
| K7 | a dotted method named as a value inside its trait | runs (`basic/declarations.tex`, "Reach and Scope of Declarations") | W7 · `DottedMethodScopeInheritance.fss` · add, rung C7 | W =; P O 'NoSuchMethodError' (R-1498; the review's `ChkTraitBodyName`) |
| K8 | functional methods with `self` at different places | the Meet Rule's `i = j` | `compiler_tests/FunctionalMethodMeetSelfSecond`, `XXXNoDuplicatesRuleSelfPositions` · covered | covered |
| K9 | a trait with dotted `m(x: String)` and functional `m(self, x: ZZ32)`; and an object that inherits the two from two traits | both refused: no type has a functional method and a dotted method of one name, directly or by inheritance (`basic/overloading.tex`, "Principles of Overloading") | XR · `tests/XXXDottedAndFunctionalOneNameRefused.fss` · new now, the inherited pair; rungs W1 and C3 fix it, and C3 adds the pair in one body with the checker's count | W P O accept both and run each method (draft rows 12, 13; `RvDottedAndFunctionalOneBody`, `RvDottedAndFunctionalOneName`) |
| K10 | K2's top-level `m(x: ZZ32)` and trait `T`; `object O extends T` with `inner() = m("s")`. And the reverse: a trait's `g() = f()` where only an object below it has a dotted `f()` | `T.m`: the dotted method's reach holds every type that extends `T`. The top-level `f`: the trait provides no dotted `f` (dimension 8) | W7 · `DottedMethodScopeInheritance.fss` · the first add now; the second covered, the team's `o.g()` | W P O = (`RvNakedCallInherited`) |
| K11 | `trait T` with `m(x: Any)`; `object O extends T` with its own `m(x: ZZ32)`, K4's valid twin; `t.m(a)`, `t.m("s")`, `t.m(x)` for `t: T = O`, `x: Any = a`; `p.m(a)` for `p: T = P`, an object without its own `m` | valid, Subtype Rule for dotted methods: `O.m` is below `T.m` in receiver and parameter. `O.m`, `T.m`, `O.m`, `T.m` | W7 · same · add now | W P O = (`RvDottedNarrowerOwn`) |
| K12 | an object that inherits a dotted `m` at one parameter type from two unrelated traits: two bodies; a body and an abstract one; a generic pair, the object's bound the wider; a trait's `m(x: I)` at `I = (ZZ32, ZZ32)` beside `m(a: ZZ32, b: ZZ32)` | refused, Meet Rule for dotted methods | XR · `tests/XXXDottedMethodMeetBothBodiesWalk.fss`, `XXXDottedMethodMeetInheritedWalk.fss`; R · `tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`; C · `compiler_tests/DottedMethodMeetBothBodies`, `XXXDottedMethodMeetAbstractSibling`, `MeetRuleDottedTupleParamRefused` · covered | W accepts the first two (R-735) |

### I. Inheritance

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| I1 | a more specific overload brought by an object's later supertrait | it runs (F-490) | `compiler_tests/OverloadThroughLaterSupertrait` · covered | covered |
| I2 | an inherited generic overload narrowed by a subtrait | the subtrait's body | `compiler_tests/XXXGenericMethodNarrowedBySubtrait` · covered | R-1464 |
| I3 | an `override` beside inherited overloads that it does not cover | those still run | `tests/OverrideKeepsOtherOverloadsWalk.fss` · covered | covered |
| I4 | an `override` that widens an inherited method's parameter | it overrides: the inherited one is not provided | `tests/OverrideInTraitWalk.fss`; `compiler_tests/OverrideAbstractMethodWiden`, `OverrideFunctionalMethodWiden` · covered | covered |
| I5 | one method inherited along two paths of a diamond, and declared again below | one method, the lowest declaration | `compiler_tests/DiamondInheritance1` to `6`, `DiamondInheritanceAbstract`, `TraitMethodDiamondRedeclaredCompiled` · covered; their programs were not read here | covered |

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
| F7 | `f(g: ZZ32 -> ZZ32)` beside `f(g: Any -> ZZ32)`; `f(h)` for `h(x: Any): ZZ32`, `f(k)` for `k(x: ZZ32): ZZ32`, `f(hz)` for `hz: ZZ32 -> ZZ32 = h`, and the two function expressions | valid, Subtype Rule: `Any -> ZZ32` is below `ZZ32 -> ZZ32`, so the second declaration is the more specific. It runs at `h`, at `hz` by the value's type, and at the function expression over `Any`; the first at the others (dimension 3, 6) | W7 · `compiler_tests/OverloadedFnValue` · add now | W P O = (`RvArrowSpecificity`) |

### O. Operator parameters

The probes of O1 and O2 use `BOXTIMES`. Batch 42's rung B declares `BOXTIMES` in the one library, where a program's own top-level `opr BOXTIMES` then meets the library's. The tests use an operator that no library declares, such as `OTIMES`.

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| O1 | `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\]` beside a top-level `opr BOXTIMES(a: Any, b: ZZ32): String` | refused: the method must satisfy the rules with the component's operators | RF · `tests/OprParamOverloadRefused.fss` · new now | W refuses; P O accept, print `4` (the fix's draft row c; the fix's `OprOwnOperator`) |
| O2 | `trait Q[\opr OPA, opr OPB\]` with an infix method for each, `object O extends Q[\BOXTIMES, BOXTIMES\]` | refused, restriction 1 | RF · same · new now | W refuses, the two methods 'fails because their parameter lists have the same types'; P O 'Likely bug in static analysis' (draft row 9; `DeOprSameActual`) |
| O3 | `Q[\+\]` where `Q` declares both `+` and `OP` | refused, restriction 2 | RF · same · new now | W refuses at the instance; P O 'ClassCastException: NamedOp' (R-1366; the review's `LoaderOprMethod`). These words are for `+`; on `OTIMES`, the object form stops in the code generator, 'Likely bug in static analysis' (R-1548), and the trait form gives the `ClassCastException` (`explorations/compile-ladder/rung-tests-dispatch-edge-suite/probes/OprParamOwnMethodTrait.fss`) |
| O4 | a generic arm in an `opr` static parameter | it runs where more specific | `compiler_tests/XXXOprArmDispatch`, `tests/XXXGenericArmOprWalk.fss` · covered | R-1366 |
| O5 | one `opr`-instantiated method inherited by two types | one forwarder | covered by R-1486 (the fix's `OrphanDiamondB`) | P O crash |
| O6 | an object whose only static parameter is an `opr` | its method runs | `compiler_tests/OprParamOnlyObjectCompiled`, `tests/XXXOprParamMethodWalk.fss` · covered | covered |

### E. The expected type at an argument

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| E1 | a call written as another call's argument, its static argument fixed only by its result or left at a numeral's type | checked again against the enclosing declaration's parameter type (P-51) | C · `compiler_tests/InferCallArgumentContext` · covered | covered |

### L. Nested scopes

| # | outline | expected (source) | form · home · mark | today |
|---|---|---|---|---|
| L1 | top-level `f(x: Any)`; in `run`, a local `f(x: ZZ32)`; `f(a)`, `f("s")`. And a local `f(x: ZZ32)` beside a top-level `f(x: ZZ32)` | not settled (section 9): by the scope rules the local one does not shadow, so the two are overloaded and the calls run the local `f` and the top-level one, and the second pair is refused as duplicates; the team's disambiguator refuses any local function of a top-level function's name | none until the question is answered | W P O refuse both alike, 'Local function f is already declared.' (`RvLocalBesideTopLevel`, `RvLocalDuplicatesTopLevel`) |
| L2 | two local functions of one name in one block | overloaded: each call by its argument's type (`basic/functions.tex`, "Local Function Declarations") | W7 · `compiler_tests/XXXLocalFunctionOverloadedCompiled` · covered, compiled only; no gated test runs it under walk | P O refuse (R-1203) |

The count: A 15, V 15, M 5, G 8, B 6, N 10, K 12, I 5, C 8, F 7, O 6, E 1, L 2, 100 cases. 58 are covered. 42 are not: A2 to A6, A8, A9, A13 to A15, V4 to V8, V15, M3, B1, B2, B4, B6, N1, N2, N6, K2 to K7, K9 to K11, C2, F4, F5, F7, O1, O2, O3, O5 and L1. B6 and O5 rest on their rows' probes; the other 40 ran here or in the review.

## 5. The files

### The homes, and what goes into each

| home | family | cases it gains | when |
|---|---|---|---|
| `tests/OverloadSingleParamUnbounded.fss` → `tests/DispatchArgumentShape.fss` | the argument's shape | A13, A14, A15; A2, A3, A4, A5 | A13 to A15 now (S); the rest with R-1310's rung (C2) |
| `tests/XXXtupleTypeParam3.fss` → `tests/NoDuplicatesShapesRefused.fss`, with a new `.test` | No Duplicates over shapes and bounds | A6, V6, B2 (A1 is the team's own pair; the team's valid `B.f` and `h` move to `DispatchArgumentShape.fss` as A13) | now (S) |
| `tests/TwoTraitsNoMeetWalk.fss` and `.test` → `tests/MeetRuleOverlapRefused.fss` and `.test` | Meet Rule refusals | M3 | now (S) |
| `tests/XXXVarargsBesidePlainWalk.fss` → `tests/VarargsExpansionDispatch.fss` at its promotion | varargs dispatch | V4, V5, V15, V8 | W2 renames; C1 and C3 add |
| `tests/NumeralMostSpecificWalk.fss` | numerals' choice | N6; N1, N2 | N6 now (S); W2; C4 |
| `tests/GenericBesidePlainTwoBounds.fss` | bounds of two types | B1 | now (S) |
| `tests/InheritedMethod.fss` → `tests/DottedMethodScopeInheritance.fss` | dotted methods: scope and inheritance | K2, K10, K11, K7 | K2, K10, K11 now (S); K7 with C7 |
| `compiler_tests/OverloadedFnValue` | overloaded function values and arrow parameters | F5, F7 | now (S); rung T moves the file to `tests/` |
| `compiler_tests/XXXGetterBoundOrderChecker` → `XXXTwoBoundsMemberAmbiguousChecker` | members read through two bounds | B4 now ('has 3 errors'); B3's answer with C5 ('has 4 errors') | S; C5 |
| `tests/CrossComponentDispatchWalk.fss` | cross-component dispatch | C2 | C6 |

### New files

- `tests/OprParamOverloadRefused.fss` and `.test` (RF: O1, O2, O3), on an operator that no library declares. Walk refuses each today, so the family passes walk now; step 7 only counts its compiled failure until rung C3.
- `tests/DottedMethodShadowsRefused.fss` and `.test` (R: K3). Walk refuses it today when the call runs, so the call goes in a top-level initialiser and the key names walk's text now. Its second pair, the functional method, goes in with rung C3: walk shows one refusal a program.
- `tests/XXXDottedMethodMeetOwnWiderWalk.fss` and `.test` (XR: K4), named as the dotted Meet Rule's other walk tests are (K12).
- `tests/XXXReturnRuleTupleInstanceRefused.fss` and `.test` (XR: A9).
- `tests/XXXVarargsExpansionsMeetEmptyRefused.fss` and `.test` (XR: V7, its two pairs).
- `tests/XXXDottedAndFunctionalOneNameRefused.fss` and `.test` (XR: K9).
- `compiler_tests/XXXOverloadedFnValueGenericArrowAmbiguous.fss` and `.test` (C: F4), with rung C5.

K4, A9, V7 and K9 each get a program of their own because walk gets them wrong, and a family program holds walk to one refusal. Each is written now, in rung S, as an `XXX` test (form XR): the file is needed in any event, the `XXX` test gives the case's row a gated reproducer, and the rung that fixes walk promotes it by dropping the prefix. K4's and A9's keys name the checker's text too, so step 7 holds the compiled path to them from the start. That is seven new programs, of which the first six are written now.

### The rule for when a case goes in

A case goes into its home when every run of the home stays green: walk's suite always, and step 7 where the home is on its list (`compile-ladder/gate/suite-compiled.tsv`). A listed home that fails compiled is red at the gate, unless a rung declares it leaving the list. So:

- a case that both paths pass goes in now;
- a case that walk passes goes in now if its home is not on the list, as the two new refusal files are: step 7 then counts the compiled failure, and the compiled fix adds the file to the list (its step 10);
- a refusal that walk misses, which needs a program of its own, goes in now as an `XXX` test (form XR);
- any other case goes in with the rung that fixes it, test first;
- a case that both paths get wrong is fixed on both paths in one rung, or the compiled rung goes first. Otherwise the walk rung's test would turn a listed home red, or drop it from the list.

The last two rules depart from the skill. `tests-writing.md`, "How a defect is recorded", asks the change that next works in the original tree, here rung S, to write a gated `XXX` test for each measured defect that a rule settles. The design does so only for the four refusals above. For the others, an `XXX` test now would be a second file beside the family's home, the case held twice until its fix, which the curator's rules forbid. Until its fix, such a case has its probe and its row, and no gated test. The coordinator decides whether that holds (section 10).

### The renames, and every file that names each

The rename is a `git mv` of the `.fss` and of its `.test` where it has one, and an edit of the `component` line. No rung edits step 7's list by hand for a rename: the step drops a listed program whose file is gone, tries each changed program of `tests/` that the list does not hold, and the landing copies the new list (`gate.md`, "The suite on the compiled path"). So rung S shares no file with batch 42's M2, which turns 107 lines of the list. Texts that record a past moment, such as the past batches' gate lists and reports, keep the old name.

- `tests/OverloadSingleParamUnbounded.fss` → `tests/DispatchArgumentShape.fss`. Named by `explorations/compile-ladder/gate/suite-compiled.tsv` (its line `tests/OverloadSingleParamUnbounded.fss one`, and its header comment), the ledger's R-1130 (a closed row), `explorations/coordinator/tools/suite-compiled/README.md` and `run.sh:26` (both tell R-1130's history; keep).
- `tests/XXXtupleTypeParam3.fss` → `tests/NoDuplicatesShapesRefused.fss`, with a new `.test`. Named by no live file: only past reports of the ladder (`compile-ladder/REPORT.md`, `ladder.tsv`, `results.tsv` and the rungs' reports). The team wrote it. Its `XXX` marks walk's refusal at load, which the rules make the right answer: `g(a, b)` beside `g(t: (ZZ32, ZZ32))` is one domain. The rename turns it into the refusal test that it is. Its `component` line changes, and its two valid cases leave it: `trait A`, `object B`, the two `h` declarations and their calls move to `DispatchArgumentShape.fss` as A13, respelled with assertions, since in the team's file they never ran. The pair `g` stays, with the family's pairs beside it. The rung lists each of the team's lines' before and after.
- `tests/TwoTraitsNoMeetWalk.fss` and `.test` → `tests/MeetRuleOverlapRefused.fss` and `.test`. Named by no other live file. Its `.test` key widens to name the checker's count too.
- `tests/XXXVarargsBesidePlainWalk.fss` → `tests/VarargsExpansionDispatch.fss`, at R-1309's fix. Named by `suite-compiled.tsv` and the ledger's R-1309 (its reproducer).
- `tests/InheritedMethod.fss` → `tests/DottedMethodScopeInheritance.fss`. Named by `suite-compiled.tsv`. The team wrote it; only its `component` line changes.
- `compiler_tests/XXXGetterBoundOrderChecker.fss` and `.test` → `XXXTwoBoundsMemberAmbiguousChecker.fss` and `.test`. Named by the ledger's R-1113 (its reproducer). The `.test`'s `tests=` line and its count key change with it.

### Which paths hold a covered case

A gated test holds a case only on the paths that run it. A program of `tests/` runs under walk; it runs compiled only if step 7's list holds it (`compile-ladder/gate/suite-compiled.tsv`, read at `4b9728f3df`). A test of a compiled folder runs compiled only. A refusal program of `tests/` whose key names walk's text alone cannot pass compiled. So of the covered cases:

- **Held on both paths by one file:** A7, A12, V3, N5, N8, C7 and I4's walk file (their homes are on the list), and the static errors that only the checker can give, which form C holds: M5, B3, E1.
- **Held under walk only**, the home not on the list: A1 (until rung S gives it the two-path key), A11, V14, M4, G6, B5, N4's `CoercionOverloadRungC`, N7, N10, K1, I3, C6.
- **Held compiled only**, though the case is an answer at run time or a refusal that walk's load check also owes: A10, V1, V2, V9 to V13, G2, G8, N9, K8, I1, I2, I5, C3, C4, C5, C8, F1, F2, F3, L2.
- **Held by two twin files**, one in `tests/` and one in a compiled folder, by their names and first comments: M1, M2, G1, G3, G4, G5, G7, N3, C1, F6, O4, O6, K12.

The lists come from the homes named in section 4 and the step's list. The twins' programs were not compared line by line.

The suite's purpose is one answer on both paths, and the curator's rule is one home a case. Rung T (section 8) serves both: for each family, the walk file gains the two-path key or joins step 7's list, a compiled-only file of form W7 moves to `tests/`, and the twin goes. Each move lowers a compiled track's count of tests, which the gate's compare reads as red (`gate.md`, step 5) unless the batch declares it, as batch 42 declares M1's and M2's moves.

### What the design does not do

- It does not itself merge the twins or move the compiled-only homes: rung T does, family by family, with the counts declared. Until then `compiler_tests/OverloadedFnValue` gains F5 and F7 where it stands, though it runs under walk too (here: `PASS`). Batch 42's M1 may move that file to `one_library_tests/`; rung S then adds to the moved file.
- It adds no case to the closed-trait, self-type, abstract-cover, `where` and `asif` dimensions, which their tests already hold.

## 6. The probes

`probes/run-probes.sh <tree> <work-dir> <P.fss>...` runs each probe under walk, then `fortress compile` and `fortress run` on the prelude, then on the one library, from a copy of its folder, and prints each run's last lines. From the worktree's root, after the skill's setup lines:

    bash tmp/run-probes.sh $PWD $PWD/tmp/pr1 <the probes' paths>

The review made the script take probe paths relative to the folder it starts in: as written it changed folder for the first probe and found no later one.

The 19 probes of this design, and the earlier programs run again here, gave these results. A line is walk / prelude / one library. The review's 15 probes follow in a table of their own.

| probe | case | walk | prelude | one library |
|---|---|---|---|---|
| `DeTupleHeldAtAny` | A4 | `f(t)`: `f(a: ZZ32, b: ZZ32)` | `f(x: Any)` | `f(x: Any)` |
| `DeUnitHeldAtAny` | A5 | `f(u)`: `f()` | `f(x: Any)` | `f(x: Any)` |
| `DeUnitParamDuplicate` | A6 | refused, 'fails because their parameter lists have the same types' | 'There are multiple declarations of f with the same parameter type: ()' | the same |
| `DeReturnRuleTupleInstance` | A9 | loads, prints `END` | 'the return type of (ZZ32, ZZ32)->Box[\ZZ32\] ... should be a subtype of the return type of [\T\]T->Box[\T\]' | the same |
| `DeVarargsBesideTwoAny` | V4 | `f(a, a)`: varargs; `f(a, s)`: `(Any, Any)`; the rest varargs | 'Can't compile VarArgs yet' | compiles; the run dies, 'NoSuchMethodError: ... DeVarargsBesideTwoAny.f(FZZ32, FZZ32)' |
| `DeVarargsBesideGenericOne` | V5 | `f[T](x: T)` at all five calls | the varargs wall | `f(a)`: varargs; `f(a, a)`: `f[T]`; then 'AbstractMethodError: ... apply()' |
| `DeVarargsBesideLoneTuple` | V6 | refused, 'fails because of ambiguity in overlapping rest (...) parameters', the team's check for a pair with a varargs parameter (`explorations/compile-ladder/rung-tests-dispatch-edge-suite/REPORT.md`, "V6's walk words") | 'multiple declarations of f with the same parameter type: (ZZ32, ZZ32)' | the same |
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

The review's probes, run in `/home/user/fortress-dreview`, seeded from `/home/user/fortress-base42` at `4b9728f3df`, whose code is `059a990bb5`'s:

| probe | case | walk | prelude | one library |
|---|---|---|---|---|
| `RvAbstractAtTupleInstance` | A13 | `7`, `7`, `7`, `h pair`, `h triple` | the same | the same |
| `RvNestedTupleNotFlattened` | A14 | `three`, `pair then one`, `one then pair`, `pair then one`, `one then pair` | the same | the same |
| `RvFixityTupleShape` | A15 | `infix`, `prefix at a pair`, `prefix at a pair` | the same | the same |
| `RvTupleHeldBesideGeneric` | A4 | `f(a: ZZ32, b: ZZ32)`, `f[T](x: T)`, `O.m(a: ZZ32, b: ZZ32)`, `O.m(x: Any)` | `f[T](x: T)` and `O.m(x: Any)` at all four | the same as the prelude |
| `RvVarargsSubtypeMeetEmpty` | V7 | loads; `ZZ32s`, `Anys`, `ZZ32s` | 'Likely bug in static analysis, apparently malformed overload set not rejected for ... f():String' | the same |
| `RvVarargsValidTwin` | V15 | `ZZ32s`, `Strings`, `ZZ32s`, `Strings` | the varargs wall | compiles; the run dies, 'NoSuchMethodError: ... RvVarargsValidTwin.f(FZZ32)' |
| `RvNumeralBeyondRange` | N6 | `nn32`, `any`, `any`, `nn32` | the same | the same |
| `RvDottedShadowsFunctional` | K3 | the call stops, 'Unification error: Closure/Constructor for m param 1 (x:String) got arg Uo of type Uo' | compiles; prints `functional U.m(self)` | the same |
| `RvDottedAndFunctionalOneBody`, `...OneName` | K9 | `dotted`, `functional` | the same | the same |
| `RvNakedCallInherited` | K10 | `T.m(x: String)` | the same | the same |
| `RvDottedNarrowerOwn` | K11 | `O.m(x: ZZ32)`, `T.m(x: Any)`, `O.m(x: ZZ32)`, `T.m(x: Any)` | the same | the same |
| `RvArrowSpecificity` | F7 | `f(g: Any -> ZZ32)` at `h`, `hz` and the function expression over `Any`; `f(g: ZZ32 -> ZZ32)` at `k` and the one over `ZZ32` | the same | the same |
| `RvLocalBesideTopLevel`, `RvLocalDuplicatesTopLevel` | L1 | refused, 'Local function f is already declared.' | the same | the same |

`GenTabMix2` was run by hand after `GenTab.fss`, from a copy of `xcomp/`, since the script compiles no helper component first:

    cd tmp/rv/xcomp && ../../../bin/fortress compile GenTab.fss && ../../../bin/fortress compile GenTabMix2.fss && ../../../bin/fortress run GenTabMix2

Walk ran with the worktree's filled caches, so walk's checks against the library's declarations did not run (R-342). None of the cases needs them.

## 7. The defects, as draft rows

Each row below passes `ledger.py check --rows` but for its `?` number, and its reproducer ran at `e0882a6511`. The section is the ledger's section title. "The design" in "found by" is this note.

**Draft note on R-1310** (its claim already says "a compiled call never runs a more specific declaration of another number of parameters"): `The same where the one argument holds a pair or (): beside f(a: ZZ32, b: ZZ32) or f(), f(t) for t: Any = (3, 4) or u: Any = () runs f(x: Any) on both libraries, the more specific declaration under walk; so beside f[\T\](x: T) and among an object's methods (explorations/reviews/dispatch-edge-suite-2026-12-17/probes/DeTupleHeldAtAny.fss, DeUnitHeldAtAny.fss, RvTupleHeldBesideGeneric.fss, at e0882a6511). A fix that groups a lone tuple parameter by its elements alone misses it.`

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

12. Section 5:

        | ? | the compiled checker accepts a type that has a dotted method and a functional method of one name, in one body or inherited from two traits: `m(x: String)` beside `m(self, x: ZZ32)`; `O.m("s")` and `m(O, a)` each run | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/overloading.tex`, "Principles of Overloading" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvDottedAndFunctionalOneName.fss | the dispatch edge-suite design's review | "A trait or object declaration or object expression must not have a functional method declaration and a dotted method declaration with the same name, either directly or by inheritance." At 4b9728f3df, whose code is 059a990bb5's, both libraries compile both probes and print `dotted`, `functional`; one body: `RvDottedAndFunctionalOneBody.fss` beside the probe. Walk loads both too, its own row. |

13. Section 4:

        | ? | walk loads a type that has a dotted method and a functional method of one name, in one body or inherited from two traits: `m(x: String)` beside `m(self, x: ZZ32)`; `O.m("s")` and `m(O, a)` each run | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Principles of Overloading" | explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvDottedAndFunctionalOneName.fss | the dispatch edge-suite design's review | No type may have a functional method and a dotted method of one name, directly or by inheritance. At 4b9728f3df, whose code is 059a990bb5's, walk prints `dotted`, `functional` for both probes; one body: `RvDottedAndFunctionalOneBody.fss` beside the probe. The checker accepts both too, its own row. |

**Draft additions from the review.** To draft row 3's notes: `Also at one argument between two varargs declarations: beside f(x: ZZ32, xs: ZZ32...) and f(y: String, ys: String...), f(a) dies, 'NoSuchMethodError: ... f(FZZ32)' (RvVarargsValidTwin.fss beside the probe).` To draft row 7's claim and notes: the same for a functional method that another type provides, `m(u)` for `U`'s `m(self)` inside a trait whose dotted `m(x: String)` shadows it (`RvDottedShadowsFunctional.fss`); compiled prints `functional U.m(self)`, walk stops the call. To the fix's draft rows a and b: the pair `f(xs: ZZ32...)` beside `f(ys: Any...)` fails as `VarargsTwoEmpty` does (`RvVarargsSubtypeMeetEmpty.fss`). Rows 12 and 13 pass `ledger.py check --rows` but for their `?` number; their probes ran at `4b9728f3df`, whose code is `059a990bb5`'s.

The draft rows a, b, c, d and e of `compile-ladder/fix-deterministic-compile/CRASHES.md` are still drafts. Their runs here (V7, V8, O1) give what that note gives.

## 8. The rungs

Each rung writes its cases into their homes first and sees them fail, as the skill's order says, except rung S, which writes only cases that pass. The sizes are rough counts of rungs. "Fits batch 42" means that the rung touches no file that a batch-42 rung edits, by the files that `coordinator/CLIMB-BATCH-42.md` names; no declaration was compared.

| rung | what it does | cases | rows | size | where |
|---|---|---|---|---|---|
| S | the suite: the renames, the refusal families, the cases that pass on both paths, the new refusal file walk already passes, and the four refusals that walk misses as `XXX` tests | A6, V6, B2, M3, B1, K2, F5, B4, K3 (walk's text, its first pair), O1, O2, O3; A13, A14, A15, N6, K10, K11, F7; as `XXX` tests K4, A9, V7, K9 | none fixed; the rows of K4, A9, V7 and K9 gain gated reproducers | 1 to 1½ | fits batch 42: tests only, and no edit of step 7's list (section 5). Batch 42's M1 moves the compiler track's plain tests onto the one library; if it moves `OverloadedFnValue`, F5 and F7 go into the moved file. A14 should land before or with K1, whose tuple spreading it guards |
| W1 | walk's load check: the Meet Rule for dotted methods with the receiver read, the Return Type Rule at a tuple instance, two varargs expansions that meet, an expansion as the Meet Rule's third, and the varargs Meet message's crash | K4, A9, V7's walk half, V8's walk half, V9's walk side, K9's walk half | R-444, draft rows 8, 11, 13, the fix's b and d | 1½ to 2 | fits batch 42: `interpreter/` only |
| W2 | walk's choice: a plain declaration over a varargs expansion, and numerals through a pair parameter; renames R-1309's test at its promotion | V3, N1 | R-1309, draft row 4 | 1 | fits batch 42: `interpreter/` only |
| C1 | the compiled dispatch of varargs: the expansion at each count, beside a plain or a generic declaration; then walk's half of V5 | V4, V5, V15 | draft rows 1, 2, 3; R-1086, R-1228, R-1308 beside them | 2 | after K1, which owns `OverloadSet.generateCall`'s arms |
| C2 | the compiled dispatch across numbers of parameters: a lone tuple parameter, a pair or `()` held at a one-parameter type, plain or generic, in functions and methods | A2, A3, A4, A5 | R-1310 and its note | 1 to 2 | after K1 (`RANKED.md`) |
| C3 | the checker's missing refusals: two varargs expansions that meet, an expansion as the Meet Rule's third, an `opr`-parameter method against the component's operators, both restrictions on actual operators, a call that reaches a shadowed top-level function or functional method, a dotted and a functional method of one name | V7, V8, O1, O2, O3, K3, K9 | the fix's a, c, e; draft rows 7, 9, 12; R-1366 | 3, cut in two: the overloading check (V7, V8, O1 to O3) and names (K3, K9) | after batch 42's G and D, which edit the checker's overloading check and the disambiguator, and after R-1485's branch, which edits `OverloadingChecker.checkOverloading` (`CLIMB-BATCH-42.md`, "Two fixes in flight") |
| C4 | numerals through a varargs expansion, both paths | N2 | draft rows 5, 6 | 1 | after C1 |
| C5 | P-181's static errors: a member read through two bounds, an overloaded function at a generic arrow | B3, F4 | R-1113, R-1491 | 1 | may fit batch 42 (`typechecker/impls/Common.scala`, the checker's inference); not checked against G and D |
| C6 | a call whose chosen declaration is generic reaches a more specific plain one, the caller's own or another component's | C2 | R-1492, R-1306 | 1 to 2 | after the mechanism is read (`RANKED.md`) |
| C7 | a dotted method named as a value inside its trait | K7 | R-1498 | 1 | after K1 (`RANKED.md`) |
| C8 | one `opr`-instantiated method inherited by two types | O5 | R-1486 | 1 | waits on the curator's choice among the options of `CRASHES.md`, "R-1486" |
| T | one home on both paths for each covered case: family by family, the walk file gains the two-path key or joins step 7's list, a compiled-only file of form W7 moves to `tests/`, and the twin goes, after a line-by-line comparison; the survey of dimensions 13 and 14 | the 48 covered cases that section 5 lists as held on one path or by twins | none fixed; a move that shows a path's defect files it | 2 to 3, by family | after batch 42's M1 and M2, which move the same folders; each compiled track's lower count declared |

Batch 42's G and D already take K5, K6 (with draft row 10, walk's half) and A8.

The total is about 14 to 20 rungs beyond G and D: S 1 to 1½, W1 1½ to 2, W2 1, C1 2, C2 1 to 2, C3 3, C4 1, C5 1, C6 1 to 2, C7 1, C8 1, T 2 to 3. The count is of single rungs; "1½" is one rung that may need a second for its skeptic's findings.

The order that the cases force: S first, since every other rung adds to the homes that it makes. W1 and W2 next, in either order. C1 before C4. C2, C7 and C1 after batch 42's K1. C3 after G, D and R-1485's branch. T last of the test rungs, after M1 and M2, and before or after the fix rungs alike: it moves cases and fixes nothing.

## 9. For the record

**Defects.** The thirteen draft rows, two draft notes and three draft additions of section 7, each with its probe. No defect is known only from reading.

**Sentences of the specification made false.** None: nothing was changed.

**Decisions.**

- *The test forms.* I chose four forms (section 2). The alternative, a refusal test per path, doubles each refusal; the alternation key holds one case in one file on both paths. Walk's harness and `judge.py` both read `load_exception_matches` as a whole match (`FileTests.java:175-188`; `judge.py`, `unmet`), and the run of `DeNoDuplicatesFamily` shows the key met on both paths. No decision of the curator covers the form.
- *Refusal families.* Several refused pairs share one program where walk already refuses each, with the compiled count pinned. The alternative, one program a pair, is what the curator asked to avoid. The cost: walk is held to one pair a family. So a case that walk gets wrong gets its own program.
- *When a case goes in* (section 5): only where the home's runs stay green, else with its fix. The alternative, an `XXX` test now for each defect, as the skill's "How a defect is recorded" asks, would put cases outside their family homes, and the brief asks for draft rows, not tests.
- *Homes.* Where several existing files hold a family, I chose the revival's file over the team's where both fit (`OverloadSingleParamUnbounded` over `overloadTest1`), and kept a compiled-only home where the family's existing file is compiled (`OverloadedFnValue`). The team's `XXXtupleTypeParam3` and `InheritedMethod` become homes because they hold the family's first case.
- *A5's answer* rests on `basic/functions.tex`'s list of the forms that apply to `()`, which leaves out `(x: Any)`. By subtyping alone `f(x: Any)` would apply too, but `f()` is the more specific, so the answer is `f()` either way.
- *Out of scope.* The entry point `main` (R-1493) and pattern parameters (`RANKED.md`, "Not ranked") choose no declaration among overloads. Keyword parameters are not built.

**Points to report.** None named by the brief.

**For FACTS.**

- Compiled on both libraries, a call whose one argument holds a pair or `()` at a one-parameter type never runs a declaration of two parameters or of none: `f(t)` for `t: Any = (3, 4)` beside `f(x: Any)` and `f(a: ZZ32, b: ZZ32)` runs `f(x: Any)`, where walk runs `f(a, b)`. Limits: a top-level function in one component, `Any` as the one parameter's type; methods and other components not tried. A worker who fixes R-1310's lone-tuple example alone would miss it. Evidence: `DeTupleHeldAtAny.fss`, `DeUnitHeldAtAny.fss`, at `e0882a6511`. Its row: R-1310, with the draft note. Detail: section 6.
- Walk's numeral choice reaches a more specific declaration of two parameters but not one of one pair parameter or a varargs expansion; the one library's checker reaches the pair but not the expansion. Limits: `NN32` numerals, beside `(Any, Any)`. Evidence: `DeNumeralTupleParam.fss`, `DeNumeralVarargs.fss`, at `e0882a6511`. Rows: draft rows 4, 5, 6. Detail: section 6.
- A refusal program of `tests/` can be judged on both paths by one key, `load_exception_matches=(?s).*(walk's text|the checker's text).*`; with the compile's error count as the checker's text, one program pins several refusals on the compiled path and one under walk. Limits: walk shows only its first refusal; the run was on one program, through `harness-one.sh` and `judge.unmet`, not through a gate's step 7. A worker who writes a walk refusal test and a compiled one for each case would double them. Evidence: `DeNoDuplicatesFamily.fss` with the key of section 2: 'OK (1 test)' from `harness-one.sh`; `judge.unmet` gives `None` on both libraries' output and a key when the count reads 3. Detail: section 2.

- On every path a type may have a dotted method and a functional method of one name, in one body or inherited from two traits, and each runs; the specification forbids it. Limits: one trait or one object of two traits, methods without static parameters, no object expression. A worker who writes a functional method beside a dotted one of its name gets no refusal. Evidence: `RvDottedAndFunctionalOneBody.fss`, `RvDottedAndFunctionalOneName.fss`, at `4b9728f3df`. Rows: draft rows 12, 13. Detail: section 6.
- A refusal family (form RF) holds walk to one refusal only: walk's harness is green when walk refuses any pair of the program. Evidence: `DeNoDuplicatesFamily.fss`, refused at its first pair. Detail: section 2.

**Commands.** `probes/run-probes.sh <tree> <work-dir> <P.fss>...`, section 6. To check a `.test` key against a compile's output as step 7 does:

    python3 -I -c "import sys; sys.path.insert(0,'explorations/coordinator/tools/suite-compiled'); import judge; k={a:b for a,b in judge.props('X.test').items() if a.startswith('load_')}; print(judge.unmet(k, open('compile-output.txt').read()))"

**Rules for the skills.**

- A case added to a program on step 7's list must pass compiled on the list's library, or the gate is red; a case that only walk passes goes into a file off the list, or waits for its compiled fix. Evidence: `gate.md`, "The suite on the compiled path"; `suite-compiled/README.md`, "The step".
- The alternation key and the count key of section 2, as a way to test one refusal on both paths from one file.

**Questions for the curator.**

- **R-1491, optional** (F4). `SETTLED.md` reads P-181 as making `app2(hh)` a static error: two instances fit, and nothing ranks them. The design takes that answer. Alternatives: (a) the static error, the program writes `app2[\String, ZZ32\](hh)`, as Java and Scala refuse; (b) a new rule that picks an instance, which no team source holds. With (a) nothing else changes. With (b) the rule must be written into the specification, and both paths changed to it. A decision on record that bears on it: P-181.
- **A local function of a top-level function's name** (L1), found by the review. The specification's scope rules list the kinds of shadowing and permit no other, and a local function is none of them (`basic/declarations.tex`, "Reach and Scope of Declarations"). Two declarations of one name whose reaches overlap must then be overloaded, or the program is in error. The local functions section speaks only of local functions "in a single scope" (`basic/functions.tex`, "Local Function Declarations"). Both paths refuse any such local function, 'Local function f is already declared.', by the team's disambiguator. Alternatives: (a) keep the refusal, and say so in the specification: nothing else changes, and L1 becomes a refusal case in a family of form RF; (b) the local function overloads with the top-level one, as the scope rules read: the disambiguator's refusal goes on both paths, the overloading rules are checked across the two scopes, and R-1203, the code generator's wall at overloaded local functions, stands in the way. No decision on record bears on it. The design writes no test for L1 until this is answered.
- None other: every other case's answer is settled by the specification or a decision on record.

## 10. Fable 5.2's review

A second agent reviewed the design on 2026-12-17 and changed it in place. It read the specification's overloading chapters (`basic/overloading.tex`, `advanced/overloading.tex`), the scope rules, the ten decisions that the brief names, and the test folders' names and first comments. It ran 15 probes of its own (`probes/Rv*.fss`, section 6) in `/home/user/fortress-dreview`, seeded from `/home/user/fortress-base42` at `4b9728f3df`. It ran none of the design's 19 probes again: their results are taken as the design gives them. Nothing in the original tree was changed.

### Changes made, and why

**Dimensions.**

1. Dimension 1 gains two edges that the design did not draw: a tuple inside the argument stays one element, and a trait's type parameter at a tuple instance is one domain with the element parameters. Both decide cases (A13, A14).
2. Dimension 3 gains the arrow type's contravariance as a rule of specificity, not only of applicability (F7), and P-181's static error at a type that holds no value (M5).
3. Dimension 7 gains the range of a numeral's coercion, the numeral beside `Any`, and the ambiguous coercion (N6 to N9). P-46 turns on each, and the design had none.
4. Dimension 8 was misdrawn at two points. The shadowing rule has a second half, a dotted method over another type's functional method, and the chapter forbids a dotted and a functional method of one name in one type. Neither was a case (K3's second pair, K9).
5. Dimension 12 gains fixity: declarations of one operator name and different fixity are not overloaded. It crosses dimension 1 (A15).
6. Two dimensions were missing. Dimension 15, the expected type at an argument: the brief names P-49 and P-51, and the design had no case for P-51 (E1). Dimension 16, nested scopes: the overload set of a local function (L1, L2).
7. Dimensions 13 and 14 keep no case list. The text now says that their homes were not read, so that "densely tested" is not taken for "checked for one home a case".

**Cases.** Twenty added, none cut. Ten are existing tests that the design's inventory missed (M5, N7 to N10, E1, K12, L2, I4, I5); without them a later rung would write N7's or K12's case a second time. Ten are new:

- A13: the team's `XXXtupleTypeParam3.fss` holds two valid cases that have never run, since the program is refused at its first pair. The design would have kept them dead inside the refusal family.
- A14: nested tuples. It passes everywhere today and guards batch 42's K1, which rewrites tuple spreading.
- A15: prefix at a pair beside infix, the one place where A1's "one domain" does not hold.
- V15: V7's valid twin. It dies on the one library, a second reproducer for draft row 3 at one argument.
- N6: the upper edge of the numeral's reach; the home held only the lower edge.
- K9: a dotted and a functional method of one name. Every path accepts it: draft rows 12 and 13, the review's one new defect.
- K10, K11: the valid sides of K3 and K4. Each boundary had only its refused side.
- F7: specificity between two arrow parameters, with a value held at the wider arrow type.
- L1: a local function of a top-level function's name. All paths refuse it alike; the specification does not settle it (section 9).

Three cases are widened in place: A4 (beside a generic declaration, and among methods: the design's FACTS line said "methods not tried"; they fail the same way), V7 (a second pair whose element types nest, so that a fix reading element types cannot pass by accident), K3 (the functional-method half).

**Expected answers.** All checked against their sentences; one corrected. A8's "refused: one domain at `T = (ZZ32, ZZ32)`" named no rule: the pair is refused by the Meet Rule for dotted methods, as the checker already refuses `m(x: T)` beside `m(x: String)`. K3's answer was doubted, because `basic/overloading.tex` treats a naked call as dotted "if" the enclosing type provides applicable dotted methods; the scope rule decides it, since the shadowed function is out of scope inside the trait, and the answer stands.

**Families, homes and forms.**

8. K4's home. The design made a new file with a name of its own. The dotted Meet Rule already has a family of six files (K12), and R-444's row names the generic sibling of K4's very pair. K4 is now a member of that family by name.
9. Form XR. K4, A9, V7 and K9 need programs of their own, since walk gets them wrong. The design held them back until their fix rungs. They are now written in rung S as `XXX` tests, as the skill asks and as their family already does, so their rows get gated reproducers at no cost in files.
10. Form RF's limit is now stated where the form is defined: under walk a family is green when any one pair is refused.
11. The O family's operator. The probes use `BOXTIMES`, which batch 42's rung B declares in the one library. The tests use an operator that no library declares.
12. The renamed `XXXtupleTypeParam3.fss` no longer keeps its lines "but for the component line": its valid cases move to A13's home.
13. Section 5 gains "Which paths hold a covered case". "Covered" hid that 12 covered cases are held under walk alone, 23 compiled alone and 13 by twin files. The design's purpose is one answer on both paths, and the curator's rule is no duplicate, so rung T now does what the design left "for the curator to order".
14. Renames need no edit of step 7's list by hand, so rung S does not share that file with batch 42's M2.
15. `run-probes.sh` now takes relative probe paths; it lost every probe after the first.

**Rungs.** S grows by seven passing cases and four `XXX` tests (1 to 1½). W1 gains K9's walk half. C1 gains V15. C3 gains K9's checker half and is cut in two, the overloading check and names, since it was the largest rung and edits two parts of the checker; it now also waits for R-1485's branch. T is new. The total is 14 to 20. The order that the cases force is written out below the table.

### Judged wrong or open, and left for the coordinator

- **Cases that fail today and are not refusals have no gated test until their fix** (A2 to A5, V4, V5, V8, V15, N1, N2, K7, C2, F4, and the compiled halves of K3, O1 and O2). The skill asks rung S for an `XXX` test of each (`tests-writing.md`, "How a defect is recorded"). The design's rule of one home forbids the second file. I kept the design's rule and wrote the conflict into section 5. If the skill's rule wins, each family gets one expected-failure file beside its home, emptied case by case as the fixes land: about six more files for a time.
- **The home of the function-value family is compiled-only.** `compiler_tests/OverloadedFnValue` gains F5 and F7 now, so walk is not held to them by any gated test until rung T moves the file. Moving it in rung S would be cleaner, but batch 42's M1 may move the same file.
- **L1's question** goes to the curator (section 9).
- **The twins were not compared line by line**, by the design or by me. Rung T's first step is that comparison; a twin may hold a case that its pair lacks.
- **The case list of dimensions 13 and 14 is not made.** I judge it needed before rung T can claim one home a case there, and too large for this review: the six name patterns hold well over a hundred files.
- **The draft rows cite probes as reproducers.** Rows 4, 5, 6 and others will get their gated tests only with their fix rungs, by the rule above. Rows 8, 12, 13 and the note on R-444 can name rung S's `XXX` tests once S lands; file them after S, or rewrite their reproducers then.
- **V1's refusal under walk has no walk test.** The design's "today" says that walk refuses V1's pair, which is right, and its only home is compiled. It is one of rung T's compiled-only cases; I did not run it.
- **Not checked:** whether C5's files are free of batch 42's G and D beyond the names in `CLIMB-BATCH-42.md`; the design says so too.

