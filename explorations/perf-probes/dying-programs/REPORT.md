<!-- The probe of two valid programs that die compiled, a number's getter in a generic body (R-1602) and a method with a size of its own reached through a later supertrait (R-1603): both repairs tried and working, as patches with their tests; a third pair for a method's own operator parameter; the siblings that die, cured and not; and the words that the rung's section should have. -->

# Two valid programs that die compiled: the repairs, tried

Brief: the coordinator's of 2026-12-23, on cases 1 and 2 of section G of `coordinator/CLIMB-BATCH-44-notes.md` (R-1602, R-1603). Base: `26837a83fe`, `main` on that day. Worktree `/home/user/fortress-dying`, seeded from `/home/user/fortress-base43b` and built there. This commit changes no file of the original tree. Line numbers of the tree are the base's, in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java` where no file is named.

Files here: `patches/`, six, applied in their order by `git apply` on the base; `programs/`, the programs of section 4.

## 1. The outcome

- **Both repairs work.** The five programs of the two rows die on the base and pass on the change. Each is a few lines.
- **Repair 1 is smaller than the draft says.** The branch that finds the owner for a call with static arguments now takes every call. No fallback is needed, and the old guess for a type variable goes.
- **Repair 2 needs only a static parameter's place.** The doubt is settled: the finder needs nothing more. One function of the tree already turns any static parameter into an argument of its kind, so the rung writes no case for each kind.
- **Booleans and operators do not come with repair 2.** The checker stops at each such method before the code generator sees it. For an operator, one more line cures that, and patches 5 and 6 hold it, as an extra step.
- **Little compiled code changes.** Of the one library's 14 jars, five classes differ: four by repair 1, one by repair 2. No class of the prelude differs, and no line of microGPT's three programs takes the new path.

## 2. Case 1: a number's getter in a generic body (R-1602)

**Cause.** At `v.zero` for `v: T`, the code generator writes the call on `T` itself (`methodCall`, `:683-704`). The class loader later puts the type argument in `T`'s place. For `RR64` that is the payload class `FRR64`, the hand-written class that holds the `double`. The getter is not there but in the class that the code generator writes for the library's `RR64`. The call names a method that does not exist. `asString` runs only because the payload classes' parent has one written by hand. The team left a note at the place, "BUG HERE": the generator is "forced to guess".

**The way chosen** (`patches/2-code-type-variable-receiver.patch`). `forMethodInvocation` already finds the bound of `T` that has the method, and casts the receiver to it, where the method has static arguments (`:8813`, `typeVariableMethodOwner`). The patch drops the condition on the static arguments. The call then goes to the bound's interface, which the number's class implements. No type variable reaches `methodCall` any more, so its guess and the note go, and its parameter becomes a `TraitType`. One place now decides the owner (P-204).

**What differs from the draft.** The draft keeps the old call where no bound has the method, "as `asString` on a bare parameter". No program reaches that: the checker finds a method on a type variable only through its bounds that are trait types (`Common.traitTypesCallable`), the same bounds that the code generator reads. It refuses `v.asString` for a bare `T`: 'T has no getter called asString' (`ReceiverBare`). The whole one library compiles without the fallback.

**The ways left.**

- The class loader corrects the owner when it puts the type in, as the team's note proposes. The receiver must be cast before the arguments are pushed, and the loader sees only the call after them. It would also need a list of the number types' classes at run time, one more copy of a table that F-519 already counts twelve times.
- Each payload class declares the getters, as their parent does for `asString`. That is a hand-written method for each getter of each number type.

**What the change does beside the row.**

- `p.m(s asif Object)` for `p: T`, where the bound overloads `m`, compiled on the base and ran the wrong declaration in silence. It is now refused, 'Can't compile a dispatched call whose arguments are not all type assumptions', as on a receiver of the trait's own type (R-818; `ReceiverAssumedArgument`).
- When R-1093 is repaired in the checker (a bound that is itself a type variable), `typeVariableMethodOwner` must open that bound for plain calls too. Today it need not.

**The library's calls that change:** `matrix(v)` (`Library/FortressLibrary.fss:3471`), `assign(v: T)` (`:2729`, one cast for each element), and the bodies of `ActualRange2D` and `ActualRange3D` in `RangeInternals`.

## 3. Case 2: a method with a size of its own, through a later supertrait (R-1603)

**Cause.** An object's class extends the class of its first supertrait. For the others, `laterSupertraitBridges` (`:1475`) writes the bridges, small methods that lead from a supertrait's version of a method to the narrower one. It pairs two declarations by a text of their parameter types, in which each static parameter is named by its place (`parameterTypesAtInstance`, `:1632`). That function gives up at a static parameter that is not a type, so the bridge is never written, and the call finds an abstract method.

**The way chosen** (`patches/4-code-sized-method-later-supertrait.patch`). The place's argument comes from `STypesUtil.staticParamToArg`, given the static parameter renamed to its place. That function answers an argument of the parameter's own kind, and `OverloadSet` and `FnNameInfo` already use it so.

**The doubt, settled.** The bridge hands the call's own list of static arguments, in order, to the narrower method's finder (`genericNarrowingFinder`, `:1660`). So the place is all that it needs. Runs show the narrower body with the right size in its hands: `size 2`, `int 3`, and `operator 4` with patch 6 (the test of patches 3 and 5).

**The kind needs no place in the text,** though a size and a type at one place now read alike. The checker refuses a declaration that replaces another with a static parameter of another kind (`OverloadingOracle.satisfiesPositionalRule`; `KindsApart`).

**The way left.** For a type's own declarations, the pairing is asked of the overloading oracle, not of a text (`:2163`). Asking it here too would leave one way, and would also cure `BoundsApart` below. But it pairs declarations whose bounds differ. `BoundsNarrower` shows what that gives where it is used today: the narrower body runs in silence at `String`, outside its bound. A program that stops today would then answer wrongly. Read in the code, not built.

**Operators and booleans** (`patches/5-` and `6-`, an extra step). The checker crashes at any dotted call of a method with an `opr` parameter of its own, before the code generator: 'TraitType cannot be cast to IdOrOp' (`MethodOwnOperator`). `FnNameInfo.boundsFor` gives such a parameter a type in place of itself. With its test turned round to "not a type", the program runs, and with the place for an operator in `parameterTypesAtInstance`, so does `SizedOperator`. A `bool` parameter then passes the checker too (the first half of R-764) and stops at run time at R-763. The one library's 14 jars are the same with and without patch 6, so its step changes no class of the library.

## 4. The programs

Compiled under the one library (one) or the prelude (pre). "Change" is patches 1 to 4. Walk passes every program but `KindsApart` and `BoundsNarrower`, where it stops.

| Program | Asks | Base | Change |
|---|---|---|---|
| the three of R-1602 (one) | the row | NoSuchMethodError | pass |
| `ReceiverEveryNumber` (one) | `zero` and `one` at the 11 number types and `QQ` | dies at the first, `ZZ8`; `QQ` runs | pass |
| `ReceiverAsString` (one) | `asString`, `ilkName`, `asDebugString` under `T extends Object` | dies at `ilkName` | pass |
| `ReceiverPlaces` (one) | an object's, a trait's, a method's type parameter; a `where` clause's bound; a closure; a loop; the bound `RR64` | dies at the first | pass |
| `MatrixIntegers` (one) | `matrix[\ZZ32,2,2\](3)` | dies | pass |
| `ReceiverString` (one) | `codePoint` of a `Char`, a subscript of a `String` | dies at `codePoint` | pass |
| `ReceiverUnion`, `ReceiverTupleParameter` (both) | two objects at one `T`; a parameter that is a pair | pass | pass |
| `ReceiverAssumedArgument` (pre) | an assumption at an argument | runs the wrong one | refused, R-818 |
| the two of R-1603 (one) | the row | AbstractMethodError | pass |
| `SizedForms` (pre) | an `int`; a size in a parameter's type under another name; a type and a size; an object below a trait | dies at the first | pass |
| `SizedDefault` (pre) | the supertrait's method has a body | dies | pass |
| `SizedFunctional` (pre) | the same as functional methods | pass | pass |
| `MethodOwnOperator`, `SizedOperator` (pre) | an `opr` parameter of the method's own | the checker crashes | the same; pass with patch 6 |
| `SizedBoolean` (pre) | a `bool` parameter of the method's own | refused, R-307 | the same |
| `KindsApart` (pre) | a size in one, a type in the other | refused, rightly | the same |
| `BoundsApart` (pre) | a wider bound in the subtrait, the parameter in no argument's type | AbstractMethodError | the same |
| `BoundsNarrower` (pre) | a narrower bound there | wrong, then dies | the same |
| `ReceiverOpened` (one) | a call that opens a value to a type | VerifyError | the same |
| `ReceiverBare` (one) | `asString` on a bare `T`, which walk runs, since it checks no types | refused, rightly | the same |

R-1623 (`perf-probes/variance/NarrowAtParameter.fss`) dies on the change as before: another function, `narrowsReturnType`, leaves out a result that is a static parameter. R-1464's expected failure stands too.

## 5. The tests, failing and passing

The tests go into the files of their families:

- Patch 1: `tests/ZZOneGetterWalk.fss`, on step 7's list, reads `zero`, `one` and `ilkName` in generic bodies. `tests/ArrayElementAlgebra.fss` already asserts `matrix(v)`. Its helper `shown` is respelled as R-1678 asks, and it then compiles, so it joins step 7's list and R-1678 closes with this step.
- Patch 3: `compiler_tests/GenericNarrowThroughLaterSupertrait` (a size, a type with an `int`) and `one_library_tests/OneLibraryRunArrayMapThroughArray` (the library's `subarray` through `ReadableArray1`).
- Patch 5: an operator in `GenericNarrowThroughLaterSupertrait`; `XXXBoolStaticArgMethodWritten`, whose compile now passes, becomes a link and an expected failure of the run.

Walk passes both files of patch 1 with and without the repair, so their failure shows only compiled. The changed programs were compiled with the edited classes first on the class path, over libraries compiled by them.

    Expected failure: GenericNarrowThroughLaterSupertrait links, its run dies at g.sized: AbstractMethodError, JUnit reports one failure
    base:    AbstractMethodError: Receiver class GenericNarrowThroughLaterSupertrait$O ... =sized    Tests run: 2,  Failures: 1
    change:  run ...GenericNarrowThroughLaterSupertrait PASS    OK (2 tests)
    Expected failure: OneLibraryRunArrayMapThroughArray compiles, its run dies at subarray: AbstractMethodError, one failure
    base:    AbstractMethodError: Receiver class ...__DefaultVector ... =subarray    Tests run: 2,  Failures: 1
    change:  run ...OneLibraryRunArrayMapThroughArray PASS
    base:    ZZOneGetterWalk      NoSuchMethodError: ... FZZ.zero()     exit 1       change: exit 0
    base:    ArrayElementAlgebra  NoSuchMethodError: ... FRR64.zero()   exit 1       change: exit 0
    walk, harness-one.sh, both files:  OK (2 tests)
    Expected failure (patch 5 on patch 4's code): GenericNarrowThroughLaterSupertrait's link stops, ClassCastException TraitType to IdOrOp
    patch 4: UNEXPECTED exception ... cannot be cast to class com.sun.fortress.nodes.IdOrOp    patch 6: OK (11 tests)

For the two files of `tests/`, no expected failure was echoed before the base's run.

Neighbouring tests on the change, `fortress junit`, one JVM for each folder: 51 `.test` files of `compiler_tests/` that call on a type variable, bridge a supertrait, assume a type or carry a size, 'OK (87 tests)'; `other_compiler_tests/GenMet567`, whose bounds the pairing must keep apart, 'OK (9 tests)'; 13 of `one_library_tests/`, all pass, `OneLibraryRunGenericAsString` in a second call with its link; `OneLibraryComponents`, 'OK (14 tests)'. microGPT's three quick checks, linked and run on the change: 'VERDICT: 7 PASS, 0 FAIL of 7' each. A copy of the code generator that printed each call and each bridge of the new kinds printed none for them, and printed those of the rows' programs.

Not run: a whole suite, step 7, the count stage and the distance stage. The distance stage's text edits still apply to the changed `CodeGen.java`; its copy was not compiled.

## 6. What the rung's section should say

1. At a dotted call whose receiver is a type variable, `typeVariableMethodOwner` finds the owner at every call, not only at one with static arguments, and the receiver is cast to it. `methodCall` then takes a `TraitType`, and its guess for a type variable goes. No fallback: the checker finds a method only through the bounds that are read here. Patches 1 and 2.
2. `parameterTypesAtInstance` names each static parameter by its place through `STypesUtil.staticParamToArg`, on the parameter renamed. An operator parameter still gives null. Patches 3 and 4.
3. If the rung takes it: `FnNameInfo.boundsFor` gives every static parameter that is not a type itself, and an operator gets its place. Patches 5 and 6. The checker calls `boundsFor`, so this step runs the count stage.

Tests: as section 5 says, in place of the five new programs of the draft. Rows: 1602, 1603 and 1678 close; with step 3, row A below, and R-764 keeps only its second half. Files: `CodeGen.java`, with step 3 `FnNameInfo.java`.

Reserved point, answered: no line of microGPT now casts or calls otherwise.

## 7. Open

Draft rows, for the coordinator to add. Each program is in `programs/`, run at `26837a83fe`.

- **A.** The compiled checker crashes at a dotted call of a method with an `opr` static parameter of its own, 'ClassCastException: TraitType cannot be cast to IdOrOp': `Sum.by[\+\](1, 2)` for `by[\opr ODOT\](x: ZZ32, y: ZZ32): ZZ32`. NEGATIVE-VERIFIED, implementation gap (checker); `basic/trait-parameters.tex`, "Operator Parameters"; `MethodOwnOperator.fss`. R-1570 holds only the case where the name is also the object's. Cause and repair: section 3.
- **B.** Compiled, a generic dotted method that a subtrait declares again with a narrower result and a wider bound on a type parameter that no parameter's type names dies, AbstractMethodError, where the object lists the subtrait after another trait. With the subtrait first it runs, and walk runs both. NEGATIVE-VERIFIED, implementation gap (codegen); `basic/traits.tex`, "Method Declarations"; `BoundsApart.fss`. Sibling: R-1603. `parameterTypesAtInstance` compares the bounds' text.
- **C.** Such a method whose bound the subtrait narrows runs the subtrait's body outside its bound: `w.pick[\String\](1)` runs `pick[\T extends Shape\]`, in silence, where the subtrait is first. Where it is later, the call dies, AbstractMethodError. Walk stops, 'a bound is not met'. The supertrait's body is the only one that applies. NEGATIVE-VERIFIED, implementation gap (codegen); `basic/overloading.tex`, "Overloading Resolution"; `BoundsNarrower.fss`. Siblings: R-1464, row B.
- **D.** Compiled against the one library, a call that opens a value to a type, `inside(b)` for `b: AnyBox`, `trait AnyBox comprises Box[\E\] where [\E extends Shape\]`, fails verification: 'Type AnyBox is not assignable to Box⟦E#3⟧'. Walk runs it. At a size such a call runs (F-456). NEGATIVE-VERIFIED, implementation gap (codegen); `basic/trait-parameters.tex`, "Where Clauses"; `ReceiverOpened.fss`. Siblings: R-1369, R-1430.

**Decisions** that no entry of POSITIONS covers: the text of the parameter types stays, in place of the oracle (section 3); operators are a step of their own, since they need an edit of a file that the checker runs; the team's note "BUG HERE" goes with the guess that it describes, its idea named in section 2.

**Sentences of the specification made false:** none found; no `.tex` file cites either row.

**For FACTS:** once the repairs land, F-392 holds for every dotted call on a type variable, not only for a generic method's. F-57's sentence that the getters die at the built-in number types goes. F-455 gains the methods with a size of their own.

**Questions for the curator:** none.
