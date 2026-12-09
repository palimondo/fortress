<!-- The record-landing workflow's evidence of the gap ledger: each row that d503b733f..7e6b5c1ac opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- closed as RETIRED: 52
- closed as FIXED: 495, 496, 643, 837, 1054, 1140, 1169, 1170, 1174, 1234, 1263, 1278, 1281, 1332, 1339, 1341, 1343
- rewritten: 538, 699, 1152, 1171, 1264, 1280, 1342
- opened: 1349, 1350, 1351, 1352, 1353, 1354, 1355, 1356, 1357, 1358

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 52, closed as RETIRED

- Section: 9. Arrays, vectors and matrices. Status: POSITIVE-VERIFIED at the base, RETIRED. Class: —.
- Claim: the library's `Vector` and `Matrix` carry a user element type in full, under `extends Number`: construction, indexing, `M v`, `v M`, `M N`, `.t()`, `+`, `scale`, `pmul`, `SUM`, comprehensions, mutation, runtime sizes
- Reproducer: ProjectFortress/tests/XXXMatrixScalarOwnNumberType.fss
- Notes now: siblings: R-53, R-729, R-1356. Falsified under walk: for `value object Nm extends { Number, MultiplicativeRing[\Nm\] }`, a matrix's `scale`, `m DOT Nm(2)`, raises `CastError` (`Library/FortressLibrary.fss:3137` at d503b733f2), and a matrix plus such a number raises it too since R-1342's sized declarations (R-1356), because `array2` makes a plain array at an element type outside the eight number types (R-729). The factories are bounded by `Number` and `MultiplicativeRing` (R-53). The claim's probe, `explorations/libvector-probes/p30_capstone.fss` in the parent of `e879b6a44`, ran on an earlier library.
- The notes gained: siblings: R-53, R-729, R-1356. Falsified under walk: for `value object Nm extends { Number, MultiplicativeRing[\Nm\] }`, a matrix's `scale`, `m DOT Nm(2)`, raises `CastError` (`Library/FortressLibrary.fss:3137` at d503b733f2), and a matrix plus such a number raises it too since R-1342's sized declarations (R-1356), because `array2` makes a plain array at an element type outside the eight number types (R-729). The factories are bounded by `Number` and `MultiplicativeRing` (R-53). The claim's probe, `explorations/libvector-probes/p30_capstone.fss` in the parent of `e879b6a44`, ran on an earlier library.; they lost: `Number` has no `comprises` clause (P-160), so a program's type may extend it; the `Number` bound is the specification's own. Shown by a runtime-sized 3→4→2 forward pass over `Vector`/`Matrix` of a user `Value`, with ordinary `RR64` arithmetic still working alongside. Probe `explorations/libvector-probes/p30_capstone.fss`, in the parent of `e879b6a44`.

## Row 495, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path, overloaded generic dotted methods die at dispatch where an arm renames its static parameters: `K`'s `grab[\X\](t: Tag[\X\])` and …
- Claim at the base: on the compiled path, overloaded generic dotted methods die at dispatch where an arm renames its static parameters: `K`'s `grab[\X\](t: Tag[\X\])` and `grab[\Y\](t: Sub[\Y\])` die on `K.grab(b2)`, `ClassCastException` (`Marker⟦Y⟧`), as do `pair[\A,B\]` and `pair[\B,A\]`
- Reproducer: `ProjectFortress/compiler_tests/DispatchMethodArmRungG.test`
- Notes now: fixed `85e55f672`; its notes' other case, an inherited generic arm beside an object's plain method, is R-1354; full text: history, R-495
- The notes gained: fixed `85e55f672`; its notes' other case, an inherited generic arm beside an object's plain method, is R-1354;; they lost: siblings: R-496. At `ZZ32` an arm runs: the reproducer's `Kint.grab(t)`, run alone at 6e77e1658, gives `SubM[ZZ32]`. The swapped pair: probe `compile-ladder/rung-generic-runtime/probes/MethSwapped.fss`, in the parent of `ab067d9b6`. The method's dispatcher template is made on the generic-function-class path, the trait's static parameters first (`ProjectFortress/src/com/sun/fortress/compiler/Ove...

## Row 496, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a generic declaration beside a plain one dies compiled when reached through an argument of static type `Any`: `grab[\X\](t: Tag[\X\]): Marker[\X\]` …
- Claim at the base: a generic declaration beside a plain one dies compiled when reached through an argument of static type `Any`: `grab[\X\](t: Tag[\X\]): Marker[\X\]` beside `grab(a: Any)`, at a program's object `Red`, casting to `Marker⟦X⟧`
- Reproducer: `ProjectFortress/compiler_tests/GenericBesidePlainStatic.test`
- Notes now: fixed `85e55f672`; full text: history, R-496
- The notes gained: fixed `85e55f672`;; they lost: siblings: R-495, R-538, R-699, R-995. The specification and walk run the generic declaration. The dispatcher is not a template, so its arms are not called at the template's parameters (`OverloadSet.java:1402-1413`), and it is not passed the static return type (`:2048` at c124c6b65; PLAN phase 5). At `ZZ32`, `peek[\X\](t: Tag[\X\])` beside `peek(a: Any)` runs the generic declaration (`GenericBes...

## Row 538, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the compiled path instantiates a generic declaration reached only at run time at the value's type, where the specification gives its bound under the call's static return type: `wrap[\T extends Number\](x: T, k: Key): Box[\T\]` beside `wrap(x: Any, k: Any): Any` makes `Box⟦ZZ32⟧`
- Claim at the base: the compiled path instantiates a generic declaration reached only at run time at the value's type, where the specification gives its bound under the call's static return type: `wrap[\T extends Number\](x: T, k: Key): Box[\T\]` beside `wrap(x: Any, k: Any): Any` makes `Box⟦ZZ32⟧` and dies
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericInstanceUnfixed.test`
- Notes now: siblings: R-496, R-699, R-706. Called `wrap(z, k)` with `z: ZZ32` and `k: Any` holding a `Key`, the call resolves to the plain declaration, and the run gives `Box⟦ZZ32⟧`, 'Box[ZZ32] =/= Box[Number]'; the text gives `Box[\Number\]`. The dispatcher reads a dispatched arm's static arguments from the value's descriptor (`OverloadSet.java:1484` at c124c6b65) and is not passed the call's static return type (`:2048`); PLAN phase 5. Where the value fixes the parameter at an invariant position (R-496, R-499) the two rules agree. The static checker builds the paper's rule (`Formula.solveToBounds`). full text: history, R-538
- The notes gained: gives `Box⟦ZZ32⟧`, 'Box[ZZ32] =/= Box[Number]';; they lost: dies casting `Box⟦ZZ32⟧` to `Box⟦T⟧`;

## Row 643, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic method inherited from a generic trait and called by name inside another trait's method links and dies at run time with …
- Claim at the base: on the compiled path a generic method inherited from a generic trait and called by name inside another trait's method links and dies at run time with `NoSuchMethodError` on the calling trait's `mp`
- Reproducer: `ProjectFortress/compiler_tests/InheritedGenericMethodCalledByName.test`
- Notes now: fixed `6798813cd`; full text: history, R-643
- The notes gained: fixed `6798813cd`; full text: history, R-643; they lost: With `trait Gen[\E\]` declaring `mp[\G\](f: E->G): Gen[\G\]`, `trait Twice[\H\] extends Gen[\H\]` whose `again()` calls `mp[\String\](fn (e:H):String => "x")`, and `object Box[\E\](x: E) extends Twice[\E\]` providing `mp`, `Box[\ZZ32\](3).again()` dies: 'NoSuchMethodError: ... XXXInheritedGenericMethodCalledByName$\=Twice?...FZZ32?.\=mp??Arrow?Arrow?H,...'; the same on 83b1cae78, where the shap...

## Row 699, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path, a generic declaration reached only by dispatch whose type parameter only its return type mentions dies at the dispatched call: `sort[\P\](x: Ltwo): Sorted[\P\]` beside `sort(x: Lst): Sorted[\A\]` compiles, and the run dies, 'NoClassDefFoundError: P$RTTIc'
- Claim at the base: on the compiled path, a generic declaration reached only by dispatch whose type parameter only its return type mentions fails verification: `sort[\P\](x: Ltwo): Sorted[\P\]` beside `sort(x: Lst): Sorted[\A\]` compiles, and the run dies, 'VerifyError: Bad return type'
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericInstanceReturnOnly.test`
- Notes now: siblings: R-496, R-538, R-706. The paper's p. 11:7 `sort`/`merge` example made invariant: `merge(sort(l1), sort(l2))` with `l2: Lst` holding an `Ltwo`; the text gives `Sorted[\A\]`, the bound `Any` under the call's static type. The dispatcher `sort(Lst)` casts the arm's answer to its range, `Sorted[\A\]` (`OverloadSet.armResultIsCastToRange`), so the class loads and `run` prints `REACHED`; the call then dies at the arm's `P`, which no argument fixes, not traced further. The dispatcher is not given the static return type (R-538). Linked by `GenericInstanceReturnOnlyLink.test`. `explorations/reviews/popl2019-examples.md`
- The notes gained: casts the arm's answer to its range, `Sorted[\A\]` (`OverloadSet.armResultIsCastToRange`), so the class loads and `run` prints `REACHED`; the call then dies at the arm's `P`, which no argument fixes, not traced further. The dispatcher is not given the static return type (R-538).; they lost: returns the arm's `Sorted?P?`, the uninstantiated template, where its signature says `Sorted[\A\]`, and the main class fails to load before `run` prints. The dispatcher is not given the static return type (`OverloadSet.java:2048` at c124c6b65, R-538).

## Row 837, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an object's field declared without a type, 'Must provide type for initializer', and the distance stage, which goes on …
- Claim at the base: the compiled checker refuses an object's field declared without a type, 'Must provide type for initializer', and the distance stage, which goes on past the error, then leaves the object unchecked ('Cannot handle (LValue ...'), where the grammar's `FldDecl` lets a field leave out its type
- Reproducer: `ProjectFortress/compiler_tests/ObjectFieldWithoutType.test`
- Notes now: fixed `412121e44`; full text: history, R-837
- The notes gained: fixed `412121e44`; full text: history, R-837; they lost: Three sites, at 26e4a735c: `scala_src/typechecker/Thunker.scala:91` throws for an object's field whose lvalue has no type; `impls/Decls.scala:163-164` binds the fields for the methods, and `:177-178` for later fields, from the untyped lvalue, 'Cannot handle (LValue ...' (`staticenv/STypeEnv.scala:212`); `compiler/index/FieldGetterMethod.java:31-34` gives its getter no type, 'Pair has no getter...

## Row 1054, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a dispatch method whose members take one parameter fails the JVM's verification where a member's parameter is a tuple: an …
- Claim at the base: on the compiled path an object's dotted method overloaded at a pair parameter and at another type fails the JVM's verification in its dispatch method: `get(t: (ZZ32, ZZ32))` beside `get(s: String)` in `object Pairs`; walk prints 12 and 99
- Reproducer: `ProjectFortress/compiler_tests/OverloadedMethodTupleParameterCompiled.test`
- Notes now: fixed `85e55f672`; full text: history, R-1054
- The notes gained: fixed `85e55f672`; full text: history, R-1054; they lost: siblings: R-992, R-397. 'VerifyError: Bad local variable type … Pairs.get(Lfortress/AnyType$Any;)…FZZ32; @21: aload_2': the dispatch method that `generateTopLevelOverloads` writes for the object (`compiler/codegen/CodeGen.java:5129-5133` at f0c76ac804) takes one value, and its arm for the pair loads two locals, one for each element. Alike on the base 647163a9c4 and after rung T, and with a gene...

## Row 1140, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a failing `assert` with a message dies, 'AbstractMethodError: Receiver class NativeArray$PrimImmutableArray⟦Any,1⟧ …
- Claim at the base: compiled against the one library, a failing `assert` with a message dies, 'AbstractMethodError: Receiver class NativeArray$PrimImmutableArray⟦Any,1⟧ does not define or inherit ... map⟦⟧Arrow⟦Arrow⟦Object,Object⟧,Generator⟦Object⟧⟧', in place of its `FailCalled`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunAssertMessage.test`
- Notes now: fixed `6798813cd`; full text: history, R-1140
- The notes gained: fixed `6798813cd`; full text: history, R-1140; they lost: siblings: R-1170, R-1101, R-1102, R-1149. `assert`'s `BIG \|\|` over its varargs (`Library/FortressLibrary.fss:320`) calls `map` through `Generator[\Any\]`; the array's class and its superclass `ImmutableArray1⟦T,b0,s0⟧$DefaultTraitMethods` hold `map`'s closure finders at `ImmutableArray1`'s and `ImmutableArray`'s schemas only (javap at 9262c7c41), as in R-1170: the generic narrowing bridge (`d...

## Row 1152, rewritten (claim, notes)

- Section: 7. Numerals, floats and comparisons. Status: CONTESTED. Class: library bug (library).
- Claim: the one library's `QQ` converts into `RR64` by dividing its numerator's `asRR64` by its denominator's, so it can round twice, as `strToFloat("0.48772768476411077")` is 0.4877276847641108, not the numeral's 0.48772768476411077, and a rational whose terms both pass 2^1024 converts to `NaN`
- Claim at the base: the one library's `QQ` converts into `RR64` by dividing its numerator's `asRR64` by its denominator's, so a rational whose numerator and denominator both pass 2^1024 converts to `NaN`, where its nearest `RR64` can be finite
- Reproducer: none
- Notes now: `Ratio`'s `getter asRR64(): RR64 = num.asRR64 / den.asRR64` (`Library/FortressLibrary.fss:729` at d503b733f2) stands below the team's note "wrong if num is very large but comparable in magnitude to den" (`:725-728`). `ZZ`'s getter is `BigInteger.doubleValue`, an infinity past 2^1024. Through `strToFloat`, on both paths: the double rounding at d503b733f2 and 6485178651; at 6485178651 a denominator alone past 2^1024 gives 0.0, as `strToFloat("2.2250738585072014E-308")`. Unsettled: the specification does not say how a `QQ` rounds; P-172 rounds the same rational once where it is written as a numeral at `RR64`. Repair: round the exact quotient once, as the team's note asks.
- The notes gained: (`Library/FortressLibrary.fss:729` at d503b733f2) stands below the team's note "wrong if num is very large but comparable in magnitude to den" (`:725-728`). `ZZ`'s getter is `BigInteger.doubleValue`, an infinity past 2^1024. Through `strToFloat`, on both paths: the double rounding at d503b733f2 and 6485178651; at 6485178651 a denominator alone past 2^1024 gives 0.0, as `strToFloat("2.2250738585072014E-308")`. Unsettled:; they lost: (`Library/FortressLibrary.fss:727` at dcd3f310e) stands below the team's note: "The following will be wrong if num is very large but comparable in magnitude to den. ... we ought to support them." (`:723-726`). `ZZ`'s getter is `BigInteger.doubleValue` (`simpleArbitraryPrecisionArith.toDouble`), an infinity past 2^1024, so the getter divides two infinities. Unsettled: the defect stands on the te...

## Row 1169, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a nullary big operator called with its static arguments written, as another call's argument, leaves a unit value under its …
- Claim at the base: on the compiled path a nullary big operator called with its static arguments written, as another call's argument, leaves a unit value under its result, and the call dies, 'IncompatibleClassChangeError: ...FVoid does not implement ... Arrow': the one library's `SUM a`, `BIG MAX a`
- Reproducer: `ProjectFortress/compiler_tests/NullaryBigOperatorArgument.test`
- Notes now: fixed `6798813cd`; full text: history, R-1169
- The notes gained: fixed `6798813cd`; full text: history, R-1169; they lost: `opr SUM[\T\](g: Generator[\T\]): T = __bigOperatorSugar[\T,T,T,T\](SUM[\T\](), g)` (`Library/FortressLibrary.fss:3724-3725`; `BIG MAX` at `:3756-3757`) compiles to `getstatic` of the callee's arrow, `FVoid.make`, `invokestatic` of the nullary `the_function`, then `invokeinterface apply`, whose receiver is the `FVoid` (javap of the jar's `BIG +` class, f9aca7fa2d). The same against the prelude...

## Row 1170, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, an array's generic method `map` or `ivmap` called through `Array[\E,I\]`, as `a.map[\RR64\](f)` for `a: …
- Claim at the base: compiled against the one library, an array's generic method `map` or `ivmap` called through `Array[\E,I\]`, as `a.map[\RR64\](f)` for `a: Array[\RR64,ZZ32\]` holding a `Vector`, dies, 'AbstractMethodError: Receiver class ...__DefaultVector... does not define ... map'
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunArrayMapThroughArray.test`
- Notes now: fixed `6798813cd`; full text: history, R-1170
- The notes gained: fixed `6798813cd`; full text: history, R-1170; they lost: siblings: R-1140, R-1138, R-643. The call names `map` at `Array`'s schema (`Library/FortressLibrary.fsi:1628`), and the vector's class has only its narrowed `map` of `Array1` (`:1776`); the same in a generic body over `I extends Index`, and from a program's `Row3View` below `Vector`. Walk prints 1.5 twice. On a `Vector`-typed receiver `map` dies at R-1138 instead. Every elementwise operator of...

## Row 1171, rewritten (claim, notes)

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `w[i,j]` read on a program's object below `Matrix`, as FlatArrays' `PView`, dies, 'NoSuchMethodError: ...PView⟦12,2,3⟧.\=_\{_\}(FZZ32, FZZ32)'; the library's `Matrix` dies alike
- Claim at the base: compiled against the one library, `w[i,j]` read on a program's object below `Matrix`, as FlatArrays' `PView`, dies, 'NoSuchMethodError: ...PView⟦12,2,3⟧.\=_\{_\}(FZZ32, FZZ32)'; with the verifier off the library's `Matrix` dies alike
- Reproducer: explorations/compile-ladder/plan-38/probes/ladder/V17bViewSized.fss
- Notes now: siblings: R-992, R-1054. The read calls the subscript at the pair's two elements, as a compiled method takes a parameter of a declared tuple type, on the object's class, which has no such method. Since R-1054's fix (`85e55f672`) the library's matrices load with the verifier on and die here: `V04bMatSized` and four more of the ladder on rung P's branch (`compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "The ladder"). Walk prints the elements. Workaround: `m.get((i,j))`, which runs. `L07Mat2` (`compile-ladder/plan-38/probes/ladder/L07Mat2.fss`) writes `m[i,j] :=` and dies at its read `m[1,2]`, at `Array2⟦FRR64,0,3,0,4⟧`, with the verifier off on rung G's branch (its ladder run).
- The notes gained: Since R-1054's fix (`85e55f672`) the library's matrices load with the verifier on and die here: `V04bMatSized` and four more of the ladder on rung P's branch (`compile-ladder/rung-compiled-pair-dispatch/REPORT.md`, "The ladder"). Walk prints the elements. Workaround: `m.get((i,j))`, which runs. `L07Mat2` (`compile-ladder/plan-38/probes/ladder/L07Mat2.fss`) writes `m[i,j] :=` and dies at its read `m[1,2]`, at `Array2⟦FRR64,0,3,0,4⟧`, with the verifier off on rung G's branch (its ladder run).; they lost: With the verifier on, the library's matrices stop first at R-1054. Walk prints the elements. Workaround: `m.get((i,j))`, which runs. The write `m[i,j] :=`, at `offset` of a pair, was split off to its own row.

## Row 1174, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a rank-2 subscripted assignment `a[p,q] := v` on the unsized `Array[\E,(ZZ32,ZZ32)\]` that `array[\E\](r, c)` answers, …
- Claim at the base: the compiled checker refuses a rank-2 subscripted assignment `a[p,q] := v` on the unsized `Array[\E,(ZZ32,ZZ32)\]` that `array[\E\](r, c)` answers, 'Could not check method invocation Array[\ZZ32,(ZZ32, ZZ32)\]._[_]:=', though it accepts the read `a[i,j]`
- Reproducer: `ProjectFortress/one_library_tests/UnsizedRankTwoSubscriptAssign.test`
- Notes now: fixed `412121e44`; full text: history, R-1174
- The notes gained: fixed `412121e44`; full text: history, R-1174; they lost: siblings: R-1161, R-1171. Each candidate takes the index pair as one argument, as '(ZZ32, (ZZ32, ZZ32))->() is not applicable to an argument of type (ZZ32, ZZ32, ZZ32)': the call passes the pair's two elements and the value as three. Seen with `FORTRESS_LIBRARY=one` at ad43998a5, `fortress compile RowSumRace32.fss`, line 8, `a[p,q] := 1000 p + q`. The read `SUM[j <- 0#n] a[i,j]` checks (`RowSum...

## Row 1234, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `m[i,j] :=` on the library's `Matrix` dies at `offset` of a pair, 'AbstractMethodError ...
- Claim at the base: compiled against the one library, `m[i,j] :=` on the library's `Matrix` dies at `offset` of a pair, 'AbstractMethodError ... offset(Tuple⟦FZZ32,FZZ32⟧)', which `__DefaultMatrix` lacks at the boxed pair
- Reproducer: `ProjectFortress/compiler_tests/TupleBridgeThroughLaterSupertrait.test`
- Notes now: fixed `6798813cd`; full text: history, R-1234
- The notes gained: fixed `6798813cd`; full text: history, R-1234; they lost: siblings: R-992, R-1054, R-1171. The write reaches `Array2`'s `offset(t1:(ZZ32,ZZ32))` (`Library/FortressLibrary.fsi`, `trait Array2`), which `__DefaultMatrix` lacks at the boxed pair, as the rehearsal's W15 (`compile-ladder/plan-31/probes/switch-rehearsal.md`). Seen with the verifier off; with it on, the library's matrices stop first at R-1054. R-1171's reproducer covers only the read; this ha...

## Row 1263, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: compiled against the one library, `\|\|` of a `String` and a tuple of four, five or six elements dies, 'AbstractMethodError' at `FlatString`, so …
- Claim at the base: compiled against the one library, `\|\|` of a `String` and a tuple of four, five or six elements dies, 'AbstractMethodError' at `FlatString`, so `println(t)` for `t: Any = (1, 2, 3, 4)` dies; walk prints `(1,2,3,4)`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunPrintTupleFour.test`
- Notes now: fixed `87057ad27`; full text: history, R-1263
- The notes gained: fixed `87057ad27`; full text: history, R-1263; they lost: siblings: R-1098, R-1080, R-1264. The component's `trait String` declares `opr \|\|(self, b:(Any,Any,Any,Any)):String` and the five- and six-element forms (`Library/FortressLibrary.fss:4695-4700` at aa41be33d); its api's `String` declares `\|\|` at `()`, pairs and triples only (`Library/FortressLibrary.fsi:2653-2655`), so `FlatString`, compiled against the api, lacks them, and `println(a:Any)`'...

## Row 1264, rewritten (claim, reproducer, notes)

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled export check accepts a component's trait that overloads an exported member with a member its api does not export, which the text forbids: a trait `Shape` declaring `area(self, tag: String)` beside its api's `area(self, scale: ZZ32)` compiles
- Claim at the base: the compiled export check accepts a component's trait that overloads an exported member with a member its api does not export, which the text forbids: the one library's `String` declares `opr \|\|` at tuples of four to six elements beside the api's `\|\|`, and `FortressLibrary` passes the check
- Reproducer: none
- Notes now: siblings: R-1263, R-816. The text: a satisfying trait "may contain method and field declarations not exported by the API but these might not be overloaded with method or field declarations provided by ... any declarations exported by the API" (`source-code.tex:442-447`). `equalListMembers` asks only that each api member have a component member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:844-871` at aa41be33d). The library's `String` no longer shows it, its api declaring `\|\|` at four to six elements (R-1263). Probe: component and api `ExportExtraOverload` as in the claim; `fortress compile ExportExtraOverload.fss` exits 0 on both libraries at 6485178651.
- The notes gained: aa41be33d). The library's `String` no longer shows it, its api declaring `\|\|` at four to six elements (R-1263). Probe: component and api `ExportExtraOverload` as in the claim; `fortress compile ExportExtraOverload.fss` exits 0 on both libraries at 6485178651.; they lost: aa41be33d), under a comment quoting the clause (`:335-339`). With `FORTRESS_LIBRARY=one`, `fortress typecheck Library/FortressLibrary.fss` exits 0 and reports nothing.

## Row 1278, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path a dispatch method's generic arm casts its answer to the arm's return type at the arm's own static parameters, a class named at …
- Claim at the base: on the compiled path a dispatch method's generic arm casts its answer to the arm's return type at the arm's own static parameters, a class named at the template's parameter, so the run dies: `APPCOV` of `CovariantCollection`, 'cannot be cast to class CovariantCollection$CovariantCollection⟦T⟧'
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunCovariantAppend.test`
- Notes now: fixed `85e55f672`; full text: history, R-1278
- The notes gained: fixed `85e55f672`; full text: history, R-1278; they lost: siblings: R-538, R-699. `APPCOV[\T, A extends T, B extends T\]` beside `APPCOV(a: AnyCovColl, b: AnyCovColl)` (`Library/CovariantCollection.fss:30`, `:42`); the dispatcher loads the arm's closure at the join of `A`'s and `B`'s run-time types, then `checkcast CovariantCollection⟦T⟧` (javap at 9262c7c41), from `OverloadSet.java:1856-1863`, which casts to the arm's return type wherever the dispatc...

## Row 1280, rewritten (status, class, spec, reproducer, notes)

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-BOUNDED at the base, NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: compiled against the one library, `((0,0)#).every(-1,-1)` dies, 'AbstractMethodError: Receiver class RangeInternals$LeftRange2D does not define or inherit ... every(Tuple⟦ZZ32,ZZ32⟧)' of `BoundedRange⟦(ZZ32,ZZ32)⟧`: the class answers `every` at `Range`'s descriptor and at the elements only
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRunRangeEvery.test`
- Notes now: `LeftRange2D` (`Library/RangeInternals.fss:749-751`) defines `BoundedRange[\I\]`'s `abstract every(s: I): BoundedRange[\I\]` (`Library/FortressLibrary.fsi:2406`) only by `ActualRange2D`'s `every(s_i:ZZ32, s_j:ZZ32): Range2D` (`RangeInternals.fss:266`), whose `Range2D` is no `BoundedRange`; no bridge pass (`compiler/codegen/CodeGen.java`) bridges to a declaration of a type not below the inherited one's (javap, f87befa433). The repair is the library's: an `every` of `BoundedRange2D` (`:646`) answering one. Walk runs `tests/RangeBoundedEveryForward.fss`. Link test: `OneLibraryRunRangeEveryLink.test`.
- The notes gained: `LeftRange2D` (`Library/RangeInternals.fss:749-751`) defines `BoundedRange[\I\]`'s `abstract every(s: I): BoundedRange[\I\]` (`Library/FortressLibrary.fsi:2406`) only by `ActualRange2D`'s `every(s_i:ZZ32, s_j:ZZ32): Range2D` (`RangeInternals.fss:266`), whose `Range2D` is no `BoundedRange`; no bridge pass (`compiler/codegen/CodeGen.java`) bridges to a declaration of a type not below the inherited one's (javap, f87befa433). The repair is the library's: an `every` of `BoundedRange2D` (`:646`) answering one. Walk runs `tests/RangeBoundedEveryForward.fss`. Link test: `OneLibraryRunRangeEveryLink.test`.; they lost: `BoundedRange[\I\]` declares `abstract every(s: I): BoundedRange[\I\]` (`Library/FortressLibrary.fsi:2406`) over `Range`'s `every(s: I): Range[\I\]` (`:2349`); `LeftRange2D` (`Library/RangeInternals.fss:749-751`) takes `ActualRange2D`'s `every(s_i:ZZ32, s_j:ZZ32): Range2D` (`:266`). javap at 9262c7c41: `every(FZZ32, FZZ32)` answering `Range2D`, and a bridge `every(Tuple⟦ZZ32,ZZ32⟧)` answering `...

## Row 1281, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path an object that inherits a generic trait's `override` through a supertrait not its first dies at a call at the overridden one's …
- Claim at the base: on the compiled path an object that inherits a generic trait's `override` through a supertrait not its first dies at a call at the overridden one's signature, 'NoSuchMethodError', where the override's return type names the trait's parameter: the bridge names it at the overridden one's instance
- Reproducer: `ProjectFortress/compiler_tests/OverrideBridgeInheritedTarget.test`
- Notes now: fixed `6798813cd`; full text: history, R-1281
- The notes gained: fixed `6798813cd`; full text: history, R-1281; they lost: siblings: R-1138, R-1106. `trait W[\U\] extends S[\U\]` overrides `k(x: ZZ32): S[\T\]` by `k(x: Number): W[\U\]`, and `object Wx extends { X, W[\ZZ32\] }`; `s.k(n)` for `s: S[\ZZ32\] = Wx` dies, 'NoSuchMethodError: ... W⟦U⟧ ... Wx.k(fortress.CompilerBuiltin$Number)', on da7e3d7eb and after rung G; with `U` named `T` it names `W⟦Box⟦ZZ32⟧⟧` for `S[\Box[\T\]\]`. `overrideBridges` (`compiler/codeg...

## Row 1332, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check's cover reads no return clause where a declaration has static parameters: a component meets an api's `f(x: ZZ32): ZZ32` by …
- Claim at the base: the compiled export check's cover reads no return clause where a declaration has static parameters: a component meets an api's `f(x: ZZ32): ZZ32` by the api's generic `f[\T\](x: T): Object` alone and compiles, and an importer's `f(3)` then dies 'NoSuchMethodError'
- Reproducer: `ProjectFortress/compiler_tests/XXXExportCoverGenericWiderReturn.test`
- Notes now: fixed `412121e44`; full text: history, R-1332
- The notes gained: fixed `412121e44`; full text: history, R-1332; they lost: siblings: R-1266, R-1333, R-841. `ExportChecker.returnBelow` answers true where either declaration has static parameters (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:634-635`, at 690f0eaa69), so only the Return Type Rule's clause is read; the text asks each satisfying declaration's return type below the exported one's, which `Object` is not at any instance. T...

## Row 1339, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: design limit (specification).
- Claim: the compiled checker gives a reference to a generic function at a parameter of arrow type no static arguments where another argument of the call is …
- Claim at the base: the compiled checker gives a reference to a generic function at a parameter of arrow type no static arguments where another argument of the call is itself a call with inferred static arguments: `app(half, same(v))` is refused, though `app(half, v)` checks; walk runs both
- Reproducer: `ProjectFortress/compiler_tests/GenericReferenceBesideGenericCall.test`
- Notes now: fixed `412121e44`; full text: history, R-1339
- The notes gained: fixed `412121e44`; full text: history, R-1339; they lost: siblings: R-1009, R-1021. The text types such a call's arguments again, each against its declaration's parameter type instantiated only by the arguments not typed again, here none, so `app`'s `k` stays open and the reference is a static error. 'Could not check call to function app ... is not applicable to an argument of type (Vector[\RR64,n\]->Vector[\RR64,n\], Vector[\RR64,3\])' (`fortress typ...

## Row 1341, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker matches no api declaration with an exported function that has a varargs parameter and leaves out the return type that the api …
- Claim at the base: the compiled checker matches no api declaration with an exported function that has a varargs parameter and leaves out the return type that the api gives: '... does not define all declarations ... Missing declarations: {count(xs:ZZ32...):ZZ32 ...}'; walk runs it
- Reproducer: `ProjectFortress/one_library_tests/VarargsReturnFromApi.test`
- Notes now: fixed `412121e44`; full text: history, R-1341
- The notes gained: fixed `412121e44`; full text: history, R-1341; they lost: siblings: R-405, R-604. A function without a varargs parameter that leaves out its return type takes it from the api and matches, as C5's other functions do. Where the function is generic, as C5's `load[\nat s\](dir: String, names: String...)`, the checker also reports its varargs parameter in its body, 'Variable 'names' not found.' (`explorations/run-c5/short/DataC5.fss:19`, F-58's count comma...

## Row 1342, rewritten (claim, reproducer, notes)

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-BOUNDED. Class: design limit (library).
- Claim: the library's scalar extension between a `Vector` and a number answers the unsized `Array[\T,ZZ32\]`, so to the compiled checker a `Vector` plus a number loses its size: for `w = v + one` at `v: Vector[\RR64,3\]`, `z: Vector[\RR64,3\] = w` is refused
- Claim at the base: the library's scalar extension between an array and a number answers the unsized `Array[\T,I\]`, so to the compiled checker a `Vector` or `Matrix` plus a number loses its rank and size: for `w = v + one` at `v: Vector[\RR64,3\]`, `z: Vector[\RR64,3\] = w` is refused
- Reproducer: ProjectFortress/one_library_tests/XXXSizedScalarExtensionVectorChecked.test
- Notes now: siblings: R-293, R-1161. The `Matrix` half is fixed (`Library/FortressLibrary.fsi:2883-2890`; `one_library_tests/SizedScalarExtensionChecked`). The eight at a `Vector[\T,n\]` are refused by P-45's positional rule beside the unsized block's declaration of each name, 'should correspond position by position' (`nat n` against `I extends Index`; F-75). Way within the record: the eight as functional methods of trait `Vector`, as its own `+` is. Walk runs the bindings: `tests/SizedScalarExtensionWalk.fss:8-23` asserts them under walk, and is refused compiled under the one library, 'Could not check call to operator +' at each (climb batch 39's gate, step 7).
- The notes gained: The `Matrix` half is fixed (`Library/FortressLibrary.fsi:2883-2890`; `one_library_tests/SizedScalarExtensionChecked`). The eight at a `Vector[\T,n\]` are refused by P-45's positional rule beside the unsized block's declaration of each name, 'should correspond position by position' (`nat n` against `I extends Index`; F-75). Way within the record: the eight as functional methods of trait `Vector`, as its own `+` is. Walk runs the bindings: `tests/SizedScalarExtensionWalk.fss:8-23` asserts them under walk, and is refused compiled under the one library, 'Could not check call to operator +' at each (climb batch 39's gate, step 7).; they lost: 'Right-hand side has type Array[\RR64,ZZ32\], but declared type is Vector[\RR64,3\]' (`fortress typecheck`, `FORTRESS_LIBRARY=one`, code equal to `690f0eaa69`); `Library/FortressLibrary.fsi:2865-2870` documents the result type. `Vector`'s `map` answers an `Array1`, and the library has no elementwise division, `SQRT`, `exp`, `log` or comparison of arrays, so C5's vocabulary declares each that th...

## Row 1343, closed as FIXED

- Section: 10. Strings, maps and printing. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: library bug (library).
- Claim: the library's `strToFloat` reads no exponent: it takes the exponent's characters for digits, with no error, so `strToFloat("4.760494799422893E-5")` is …
- Claim at the base: the library's `strToFloat` reads no exponent: it takes the exponent's characters for digits, with no error, so `strToFloat("4.760494799422893E-5")` is 4.760494799422895, under walk and compiled against the one library
- Reproducer: `ProjectFortress/tests/StrToFloatWalk.fss`
- Notes now: fixed `87057ad27`; full text: history, R-1343
- The notes gained: fixed `87057ad27`; full text: history, R-1343; they lost: siblings: R-140. `Library/FortressLibrary.fss:4873-4885` splits at '.' only and sums `codePoint - '0'.codePoint` over every other character, 'E' and '-' among them. microGPT's weight files write such numbers (`explorations/apl/reference/dzaima/w/wte.txt`, `¯4.760494799422893E¯5`), so C5's loader splits the exponent off itself (`explorations/run-c5/src/DataC5.fss`, `num`). The probe's assert fai...

## Row 1349, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an object's field whose initializer reads a field declared before it dies when the object is built, 'NoClassDefFoundError: CONST', with or without types: `twice: ZZ32 = sz + sz` after `sz = a + b` or `sz: ZZ32 = a + b`; walk prints PASS
- Reproducer: `ProjectFortress/compiler_tests/XXXFieldInitializerReadsEarlierField.test`
- Notes: siblings: 837, 313. Read in the code, at d503b733f2: the constructor's code for an initializer finds no binding for the earlier field (`CodeGen.forVarRef`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7345-7357`), and `isSizeInValuePosition` (`:7336-7343`) reads the `ZZ32` reference as a size, so the code calls `CONST`, which no class answers; the run names `Pair.<init>` at the initializer's line. The text puts every earlier field in scope of an initializer. Linked under the prelude, at d503b733f2 and after R-837's fix. Workaround: write the initializer from the value parameters, as `twice: ZZ32 = 2 (a + b)`.

## Row 1350, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an object expression's field declared without a type, 'Cannot handle (LValue ...', where it types an object's from its initializer: `sz = a + b` in `object extends Sized ... end`; walk prints PASS
- Reproducer: `ProjectFortress/compiler_tests/XXXObjectExpressionFieldWithoutType.test`
- Notes: siblings: 837. The object expression's case binds each field for its methods and later fields from the untyped lvalue (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:403-406` and `:416-418`, at d503b733f2), which `STypeEnv.extractNodeBindings` refuses. An object's field takes its initializer's type through `Thunker.typedFields`, R-837's repair, the way for these two sites. The code generator compiles no object expression, so the repaired check meets that wall next. Workaround: write the type.

## Row 1351, opened

- Section: 9. Arrays, vectors and matrices. Status: FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a two-dimensional range subscripted by a pair dies: `r[(2,3)]` for `r = (1,2)#(3,4)`, 'AbstractMethodError: Receiver …
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRangeTwoDimensionSubscript.test`
- Notes: fixed `6798813cd`; repaired by rung G's forwarding of a later supertrait's tuple-joining bridges; the expected failure promoted on the merged tree by climb batch 39's gather; full text: history, R-1351

## Row 1352, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: compiled against the one library, a list comprehension dies at its unwrapping: `<\|[\ZZ32\] x + y \| x <- seq(1#2), y <- seq(1#x) \|>`, 'CastError' at `upward`'s cast, since `CVSingleton(a: Any)` makes `Singleton[\Any\]` compiled where walk makes `Singleton[\ZZ32\]`; walk gives `<\|2, 3, 4\|>`
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryListComprehension.test
- Notes: siblings: R-1278, R-825. `covariantCompr` (`Library/CovariantCollection.fss:154-156`) makes each element by the plain `CVSingleton(a: Any): AnyCovColl = Singleton(a)` (`:152`), whose `T` the checker fixes at `Any` (P-48); the join appends them by `APPCOV`, and the unwrapping's `upward(Empty[\T\], xs)` finds no arm at `T = ZZ32` for an `Append[\Any,Any,Any\]` and casts it to `CovariantCollection[\ZZ32\]` (`:15-17`). Walk instantiates `Singleton` at the element's run-time type. Before R-1278's fix the run died earlier, at `APPCOV`'s cast. `tests/simpleBig.fss` meets it first. Linked by `OneLibraryListComprehensionLink.test`.

## Row 1353, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a dispatch method's generic arm whose member's one parameter is a pair dies at its call, 'ClassCastException' to the one-parameter `AbstractArrow⟦Object,Object⟧`: `g[\T extends Object\](p: (T, T))` beside `g(x: Any)` at `p: Any = (1, 2)`; walk runs the generic declaration
- Reproducer: ProjectFortress/compiler_tests/XXXDispatchGenericTupleArm.test
- Notes: siblings: R-1054, R-832, R-509. The arm instantiates the declaration (`RTHelpers.loadClosureClass`) and casts its closure to the arrow of `f.getParameters().size()` parameters, one (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1862-1864` at 44676da5ae), where the closure, below `AbstractArrow⟦Tuple⟦T,T⟧,String⟧`, takes the pair's elements, `apply(T, T)` (javap). The same where the dispatch method takes the elements, `f(t: (Any, Any))` beside `f[\T\](t: (T, T))`, on the base d503b733f2 too, where the one-value form failed verification at load (R-1054). Linked by `DispatchGenericTupleArmLink.test`.

## Row 1354, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path an object's own method beside a generic method that it inherits dies where a call reaches the inherited arm, 'IndexOutOfBoundsException' in the class loader: `Sm[\ZZ32\].distribute(Sm[\ZZ32\])`, `Red`'s `distribute[\K\]` beside `Sm`'s `distribute(r: Mx[\T\])`; walk gives `none`
- Reproducer: ProjectFortress/compiler_tests/XXXInheritedGenericBesidePlainMethod.test
- Notes: siblings: R-495, R-21. 'Index 1 out of bounds for length 1' at `Useful.map`, from `readAndExpandGenericThing` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:476` at 44676da5ae), loading a class from the arm's closure `Sm⟦…⟧$distribute⟦…⟧`'s `the_function`; the cause not traced. A note of R-495 held it (`explorations/perf-probes/generic-distribute/REPORT.md`, section 7) until R-495's renamed arms ran. The same on the base d503b733f2. Linked by `InheritedGenericBesidePlainMethodLink.test`.

## Row 1355, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a generic operator between a type that extends a self-typed trait at itself and the type's element, beside the trait's …
- Reproducer: `ProjectFortress/compiler_tests/ExclusionSizedVectorScalar.test`
- Notes: fixed `87057ad27`; full text: history, R-1355

## Row 1356, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: under walk and compiled under the one library, a `Matrix` at a program's own number type raises `CastError` at each operation that casts `map`'s result to `Matrix`, as the scalar `DOT` and `+`: `matrix[\Nm,2,2\](Nm(5)) + Nm(2)` for `value object Nm extends { Number, MultiplicativeRing[\Nm\] }`
- Reproducer: ProjectFortress/tests/XXXMatrixScalarOwnNumberType.fss
- Notes: siblings: R-729, R-53, R-52, R-1342. `map` builds by `replica`, which `array2` makes a plain array at an element type outside the eight number types (R-729), and `scale` and R-1342's sized `+`, `-`, `MIN` and `MAX` cast it to `Matrix` (`Library/FortressLibrary.fss:3137`, `:3313-3343` at 6485178651). At d503b733f2 `m DOT Nm(2)` raises already and `m + Nm(2)` answers a plain `Array2`; at 6485178651 both raise, `m + Nm(2)` at `:3315`. R-52's `scale` under `extends Number` holds at neither. Compiled under the one library, the matrix loading since R-1054's fix, the run raises it at the sized `+`, the test's line 18 (climb batch 39's gate, step 7).

## Row 1357, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, a `String` read through `Indexed[\Char,ZZ32\]` dies at `indices`, 'AbstractMethodError: Receiver class FlatString$FlatString does not define or inherit ... Generator⟦ZZ32⟧ indices()': the payload object's class lacks its traits' classes' bridges
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRunStringIndicesThroughIndexed.test`
- Notes: siblings: R-1263. `FlatString` (`Library/FlatString.fss:32`) is an object over the payload class `FJavaString`, so its class extends no trait's class: it lacks `String`'s class's bridge `Generator⟦ZZ32⟧ indices()` to `String`'s `getter indices(): CompactFullRange[\ZZ32\]` (`Library/FortressLibrary.fsi:2598`), and the object passes (`compiler/codegen/CodeGen.java`, `narrowingBridges`, `laterSupertraitBridges`) skip a payload object; javap at f87befa433. Also `tests/IndexValuePairsDefault.fss` compiled, `word.indexValuePairs`. Walk runs both. Link test: `OneLibraryRunStringIndicesThroughIndexedLink.test`.

## Row 1358, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a dotted call that writes a generic method's static argument does not read the declarations' bounds: of `n[\T extends Object\](x: T)` in `trait A` and `n[\T extends String\](x: T)` in `trait B extends A`, `O.n[\String\]("s")` runs A's for `object O extends B`
- Reproducer: `ProjectFortress/tests/XXXGenericMethodWrittenBoundsWalk.fss`
- Notes: siblings: R-1313, R-470, R-1271. Which runs changes with the calls before it and the order of the object's supertraits: in another program `O.n[\String\]("s")` and `O.n[\ZZ32\](4)` both ran B's, the second breaking B's bound; inferred, `O.n("s")` and `O.n(4)` run B's and A's. One declaration's bound is not read either: `Q.n[\ZZ32\](4)` runs `n[\T extends String\](x: T)`, which the compiled checker refuses, 'No such method Q.n.'. Compiled, each written call runs the declaration that P-45 gives. Not traced. Workaround: leave the static argument to inference.
