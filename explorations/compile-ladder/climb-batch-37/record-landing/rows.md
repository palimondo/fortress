<!-- The record-landing workflow's evidence of the gap ledger: each row that 44f8a2e30..42f5d2a91 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- closed as FIXED: 27, 109, 127, 128, 355, 366, 396, 413, 603, 607, 674, 702, 768, 790, 808, 824, 839, 842, 889, 932, 1043, 1074, 1075, 1116, 1118, 1129
- rewritten: 368
- noted: 837
- opened: 1156, 1157, 1158, 1159, 1160, 1161

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 27, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: `dim X` without a `default` clause is refused at parse, "null is not a valid unit name.", though the grammar makes the clause optional: the parser …
- Claim at the base: `dim X` without a `default` clause is refused at parse, "null is not a valid unit name.", though the grammar makes the clause optional: the parser takes the absent clause's `null` for a unit name
- Reproducer: `ProjectFortress/tests/DimWithoutDefaultWalk.fss`
- Notes now: fixed `e3623bfec`; full text: history, row 27
- The notes gained: fixed `e3623bfec`; full text: history, row 27; they lost: In the `dim` rule the optional `default` clause, `a3`, is `null` when absent; it fails `a3 instanceof Id` and is logged as a bad unit name, and the rule wraps a bogus id as the default unit where the absent case needs none (`ProjectFortress/src/com/sun/fortress/parser/OtherDecl.rats:75-83` at c124c6b65). Workaround: none recorded; dimensions are not built past the parser. Probe `explorations/al...

## Row 109, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library gap vs spec (library).
- Claim: `Matrix` has no elementwise product, though `Vector` has `pmul`
- Reproducer: `ProjectFortress/tests/VectorMatrixCastsWalk.fss`
- Notes now: fixed `b465ba04a`; full text: history, row 109
- The notes gained: fixed `b465ba04a`;; they lost: siblings: 293. `Matrix` (`Library/FortressLibrary.fsi:1757-1770`) declares no `pmul`, where `Vector` does (`:1652`; top-level `pmul` at `:1683`): `u.pmul(v) = [0#2][ 3.0 8.0 ]`, then `Cannot find definition for method pmul given receiver __DefaultMatrix[\RR64,2,2\]`. `opr-overview.tex` promises no Hadamard product either. Row 293 is why no `×` reaches a matrix. Workaround: a top-level `ODOT` (⊙...

## Row 127, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the fields of an object expression are registered as top-level names, so two object expressions declaring the same field name collide, and so does …
- Claim at the base: the fields of an object expression are registered as top-level names, so two object expressions declaring the same field name collide, and so does such a field with a top-level variable
- Reproducer: `ProjectFortress/tests/ObjectExprFieldNamesWalk.fss`
- Notes now: fixed `e3623bfec`; full text: history, row 127
- The notes gained: fixed `e3623bfec`;; they lost: `Top-level variable data is already declared.` `ExprDisambiguator`'s `SVarDecl` case (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:308-313`, at c124c6b65) adds each variable declared outside a trait or object to `topVars`, and its `SObjectExpr` case (`:329-348`), unlike `SObjectDecl` (`:185-190`), never sets `inTraitOrObject`. The specification makes the...

## Row 128, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: a getter declared in an object expression that sits inside a `do` block is rejected as a local function declaration
- Reproducer: `ProjectFortress/tests/ObjectExprGetterInBlockWalk.fss`
- Notes now: fixed `e3623bfec`; full text: history, row 128
- The notes gained: fixed `e3623bfec`;; they lost: `getter cannot modify a local function, data`. `SyntaxChecker` sets `inBlock` for the duration of any `Block` (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:340-344`, at c124c6b65) and then rejects modifiers outside `LocalFnMod` on every `FnDecl` it meets (`:285-288`), without consulting the `inObject` flag it keeps for object expressions. Workaround: drop the `do` block,...

## Row 355, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: `Library/PureList.fsi:41` declares `trait List[\E\] extends { Equality[\E\], ZeroIndexed[\E\] }`, which is ill formed: "The static argument E does not …
- Claim at the base: `Library/PureList.fsi:41` declares `trait List[\E\] extends { Equality[\E\], ZeroIndexed[\E\] }`, which is ill formed: "The static argument E does not satisfy the corresponding bound Equality[\E\]", and by the self-type rule (F-225) "PureList.List[\E\] is not a subtype of E"
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryPureListImport.test`
- Notes now: fixed `b465ba04a`; full text: history, row 355
- The notes gained: fixed `b465ba04a`;; they lost: The component's header differs: `Library/PureList.fss:41-42` extends `ZeroIndexed[\E\]` and `LexicographicOrder[\List[\E\],E\] where { E extends StandardTotalOrder[\E\] }`; `Library/List.fsi:69-70` adds `AnyList` and `Equality[\List[\E\]\]`. The error masks `Library/PureList.fsi:75`, `zip[\F\](other: List[\F\]): Generator[\(E,F)\]`, which neither the component nor `Library/List.fsi` has (derive...

## Row 366, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: **a generic object with an `opr` static parameter cannot be instantiated on the compiled path**: for `object Op[\opr ODOT\]() end`, …
- Claim at the base: **a generic object with an `opr` static parameter cannot be instantiated on the compiled path**: for `object Op[\opr ODOT\]() end`, `println(Op[\+\]())` compiles and dies at run time with `NoSuchMethodError` on `Op❮+❯$RTTIc.factory()`; walk prints `Op[\+\]`
- Reproducer: `ProjectFortress/compiler_tests/OprParamOnlyObjectCompiled.test`
- Notes now: fixed `e0b8983db`; full text: history, row 366
- The notes gained: fixed `e0b8983db`;; they lost: `MethodInstantiater.rttiReference` drops the `opr` parameters into the stem's name and then calls `factory()` whatever is left (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java:119-132` at c124c6b65); with no parameter left, the RTTI class has only `ONLY` and no factory. Three lines that take `ONLY` there, as the non-generic branch does, ran the program printing `Op[\...

## Row 368, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the native-wrapper generator refuses an imported Java class if any of its public methods has a parameter or result type with no Fortress counterpart, and its message names no method
- Claim at the base: the native-wrapper generator refuses an imported Java class if any of its methods, private ones included, has a parameter or result type with no Fortress counterpart, and names no method
- Reproducer: none
- Notes now: siblings: 895, 874. A private method no longer counts: `FortressMethodAdapter.visitMethod` skips a method whose access has `ACC_PRIVATE`, as it skips `<init>`, `<clinit>` and unsayable descriptors (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:257-275`); `compiler_tests/NativeHelperPrivateUnmappedCompiled` binds a helper whose class holds a private `Class<?>` method. A public method with an unmapped type still fails the whole import: `toImplFFFF` throws 'No Fortress type (yet) for foreign Java type descriptor ...', which names the type and not the method it is given (`:295-302`). Workaround: give each public helper a mappable signature.
- The notes gained: A private method no longer counts: `FortressMethodAdapter.visitMethod` skips a method whose access has `ACC_PRIVATE`, as it skips `<init>`, `<clinit>` and unsayable descriptors (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:257-275`); `compiler_tests/NativeHelperPrivateUnmappedCompiled` binds a helper whose class holds a private `Class<?>` method. A public method with an unmapped type still fails the whole import: `toImplFFFF` throws 'No Fortress type (yet) for foreign Java type descriptor ...', which names the type and not the method it is given (`:295-302`). Workaround: give each public helper a mappable signature.; they lost: Run: adding `private static boolean hasOwnToString(Class<?> c)` to `nativeHelpers/stringOps.java` fails the rebuild of `CompilerBuiltin`, `java.lang.Error: No Fortress type (yet) for foreign Java type descriptor 'Ljava/lang/Class;'` though no Fortress source imports the helper. `FortressTransformer` reads the whole class (`compiler/nativeInterface/FortressTransformer.java:53`); `FortressMethodA...

## Row 396, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path, a local mutable variable declared with a tuple type fails at class load: `var m: (Wide, ZZ32) = (WideOf(0), 0); m := (WideOf(4), …
- Claim at the base: on the compiled path, a local mutable variable declared with a tuple type fails at class load: `var m: (Wide, ZZ32) = (WideOf(0), 0); m := (WideOf(4), 5)` inside `run()` compiles, then `fortress run` dies with `ClassFormatError: Illegal class name "LTcLocalVar$Wide;"`
- Reproducer: `ProjectFortress/compiler_tests/TupleLocalVarCompiled.test`
- Notes now: fixed `e0b8983db`; full text: history, row 396
- The notes gained: fixed `e0b8983db`;; they lost: `LocalMutableVar.pushValue` casts the cell's value with `CHECKCAST NamingCzar.jvmTypeDesc(fortressType, ifNone, false)` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:547`); for a tuple type the unboxed branch of `forTupleType` returns element descriptors (`compiler/NamingCzar.java:1454-1466`), so the operand is `LTcLocalVar$Wide;`. `MutableTaskVarCodeGen.pushValue` has...

## Row 413, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a dispatched overload arm whose static parameter has a concrete generic bound fails compiled: the sized form stops the compile, "Expecting a TypeArg …
- Claim at the base: a dispatched overload arm whose static parameter has a concrete generic bound fails compiled: the sized form stops the compile, "Expecting a TypeArg when checking genericity", the type form dies at load, "Unable to read serialized data"; walk runs both
- Reproducer: `ProjectFortress/compiler_tests/NatBoundDisp.test`
- Notes now: fixed `e0b8983db`; full text: history, row 413
- The notes gained: fixed `e0b8983db`;; they lost: siblings: 537. The sized form stops in `OverloadSet.isGeneric` (`OverloadSet.java:1873` at `052a7c3fe`); the type form (`XXXTypeBoundDisp`, `TypeBoundDispLink`) dies because `generateRTTIfromStaticType` names the instantiated class's descriptor where the stem's factory is meant (`:1850-1851`). A six-line fix of those two methods, shown on both forms and not landed, is `explorations/compile-ladd...

## Row 603, closed as FIXED

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: `SimpleMappedSeqIndexed`, the map of the full sequential ranges, is not a `MappedGenerator`, so its `reverse` is `Indexed`'s: `seq(0:6:2).map(fn x => …
- Claim at the base: `SimpleMappedSeqIndexed`, the map of the full sequential ranges, is not a `MappedGenerator`, so its `reverse` is `Indexed`'s: `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `SimpleReversedIndexed(mapped(seq(1,3,5,7)))`, no longer `mapped(7,5,3,1)`
- Reproducer: `ProjectFortress/tests/RangeDeclarations.fss`
- Notes now: fixed `b465ba04a`; full text: history, row 603
- The notes gained: fixed `b465ba04a`;; they lost: The object (`Library/FortressLibrary.fss:4319-4320` at c124c6b65) lacks `MappedGenerator`'s `reverse`, `reduce`, `g` and `f` (`:3751-3762`): the api does not export `MappedGenerator`, and the export check compares extends clauses (`ExportChecker.scala:733-734`). Its parallel twin `SimpleMappedIndexed` (`Library/FortressLibrary.fss:3771-3772`) extends it and prints `mapped(6,4,2,0)` for `(0#4).m...

## Row 607, closed as FIXED

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: **`FlatString.rangeContains` finds only the first occurrence of the character**: under walk `"abca".rangeContains(3#1, 'a')` answers `false`, and so …
- Claim at the base: **`FlatString.rangeContains` finds only the first occurrence of the character**: under walk `"abca".rangeContains(3#1, 'a')` answers `false`, and so do `'a' IN` a substring whose `a`s lie past the string's first `a` and a `CatString`'s `rangeContains` through its flat halves
- Reproducer: `ProjectFortress/tests/StringPieces.fss`
- Notes now: fixed `b465ba04a`; full text: history, row 607
- The notes gained: fixed `b465ba04a`;; they lost: `self.javaIndexOf(c) ∈ self.bounds[r]` (`Library/FlatString.fss:117`, at c124c6b65) misses a later occurrence in `r`: `'a' IN sub` is `false` for the substring `aabcd` of `("a"^20) \|\| "bcdefghijklmnopqrstu"` at `18#5`, through SubString's `∈` (`Library/String.fss:426-436`), and `cat.rangeContains(10#10, 'a')` for `"abcdefghijklmnopqrsa" \|\| "ABCDEFGHIJKLMNOPQRST"`, through CatString's (`:128...

## Row 674, closed as FIXED

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: the api's advice for an `Indexed`'s range subscript, `(bounds())[r]` "to narrow and bounds check the range r", reads `r` as positions from 0: with …
- Claim at the base: the api's advice for an `Indexed`'s range subscript, `(bounds())[r]` "to narrow and bounds check the range r", reads `r` as positions from 0: with bounds `5#3`, `(5#3)[5#2]` stops walk ("[5,6] right outside bounds [0,1,2]") and `(5#3)[0#2]` is `[5,6]`, where `narrowToRange` takes indices
- Reproducer: none
- Notes now: fixed `b465ba04a`; a comment: its advice now reads self.bounds.narrowToRange(r); full text: history, row 674
- The notes gained: fixed `b465ba04a`; a comment: its advice now reads self.bounds.narrowToRange(r); full text: history, row 674; they lost: The advice is `Library/FortressLibrary.fsi:1336` (`.fss:2022`). The library's own range subscripts narrow with `narrowToRange` (`Library/FortressLibrary.fss:2398`, `:2456`, `:2691`, `:3117`, and `SimpleIndexValuePairs` at `:3799`); the advice's two uses subscript a string's bounds, which start at 0 (`Library/FlatString.fss:115`, `Library/String.fss:309`). A program's `Indexed` that follows the...

## Row 702, closed as FIXED

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: every run that imports a grammar leaves its generated Rats! parser, a 5.8 MB `fortress<random>rats` directory in `java.io.tmpdir`, and never deletes …
- Claim at the base: every run that imports a grammar leaves its generated Rats! parser, a 5.8 MB `fortress<random>rats` directory in `java.io.tmpdir`, and never deletes it, so a series of such runs fills the disk allowance
- Reproducer: none
- Notes now: fixed `e3623bfec`; a unit test of the misc track: ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsTempDirJUTest.java, which ant testOnly ran on the merged tree, Tests run: 1, Failures: 0; full text: history, row 702
- The notes gained: fixed `e3623bfec`; a unit test of the misc track: ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsTempDirJUTest.java, which ant testOnly ran on the merged tree, Tests run: 1, Failures: 0; full text: history, row 702; they lost: `RatsUtil.getTempDir` (`ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsUtil.java:138-145` at 7e4fcb562) makes it with plt's `IOUtil.createAndMarkTempDirectory`, which marks only the directory `deleteOnExit` (javap of `ProjectFortress/third_party/plt/plt.jar`); the files generated in it are not marked, and a directory holding files is not deleted. 723 of them once filled the a...

## Row 768, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check never matches a declaration whose parameter type has a `bool` static argument: `f(x: Flag[\true\]): ZZ32` in an api and the …
- Claim at the base: the compiled export check never matches a declaration whose parameter type has a `bool` static argument: `f(x: Flag[\true\]): ZZ32` in an api and the same declaration in its component are refused, 'does not define all declarations', where walk runs the program
- Reproducer: `ProjectFortress/compiler_tests/ExportBoolStaticArg.test`
- Notes now: fixed `bdee2a4c6`; full text: history, row 768
- The notes gained: fixed `bdee2a4c6`; full text: history, row 768; they lost: siblings: 406, 836. `ExportChecker.equalStaticArgs` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:671-678` at c124c6b65) is true only for two type or two size arguments, as the team's header lists BoolArg, OpArg, DimArg and UnitArg 'ignored for now' (`:73-78`); the opr, dim and unit cases by reading. A component declaration with such a parameter type that leav...

## Row 790, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path an object whose `extends` clause lists one trait twice compiles and links, and its class fails to load: `object Twice extends { …
- Claim at the base: on the compiled path an object whose `extends` clause lists one trait twice compiles and links, and its class fails to load: `object Twice extends { Tr, Tr } end` dies with `ClassFormatError` 'Duplicate interface name', where walk runs it as a `Tr`
- Reproducer: `ProjectFortress/compiler_tests/DuplicateExtendsEntry.test`
- Notes now: fixed `e0b8983db`; full text: history, row 790
- The notes gained: fixed `e0b8983db`; full text: history, row 790; they lost: siblings: 414. The clause is "a set of trait references" (`Specification/basic/traits.tex`, "Trait Declarations"). `NamingCzar.extendsClauseToInterfaces` writes one JVM interface for each entry and does not check for a repeat (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:779-803` at c124c6b65). `extends { Any, Any }` once died so ('Duplicate interface name "fortress/AnyType$An...

## Row 808, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: under walk, a range subscript of a shifted `Array2` reads the wrong elements, where a plain one reads right, and a shift of a slice, column, row or …
- Claim at the base: under walk, a range subscript of a shifted `Array2` reads the wrong elements, where a plain one reads right, and a shift of a slice, column, row or shifted `Array2` ends in `ArrayIndexOutOfBoundsException`: for `s = a.shift((1,1))`, `s[1,2]` is `a[0,1]`, but `(s[(1,2)#(2,2)])[0,0]` is `a[1,2]`
- Reproducer: `ProjectFortress/tests/Array2ShiftedSlice.fss`
- Notes now: fixed `b465ba04a`; full text: history, row 808
- The notes gained: fixed `b465ba04a`; full text: history, row 808; they lost: `SubArray2.subarray` subtracts the output base, `index(on0 - bo0, on1 - bo1)`, where its own base belongs (`Library/FortressLibrary.fss:3083` at 5657631793), as `__SimpleSubArray1.subarray` subtracts its own `b0` (`:2763`); the team's. `Array2.shift` makes such a view (`:2982-2989`); `Array1.shift` of a `Col` or `Row` (`:2696-2700`) asks it for an output based above zero: `(m[:,1]).shift(5)` ra...

## Row 824, closed as FIXED

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: under walk, a pure list's range subscript at a stride other than 1 answers a list of its elements' run-time types: for `l = <\|[\Shape\] Circle, …
- Claim at the base: under walk, a pure list's range subscript at a stride other than 1 answers a list of its elements' run-time types: for `l = <\|[\Shape\] Circle, Circle, Circle, Circle, Circle \|>` of `PureList`, `l[0:4:2]` is a `PureList[\Circle\]`, which a binding declared `List[\Shape\]` refuses
- Reproducer: `ProjectFortress/tests/PureListStridedSubscriptObjectsWalk.fss`
- Notes now: fixed `b465ba04a`; full text: history, row 824
- The notes gained: fixed `b465ba04a`; full text: history, row 824; they lost: siblings: 20, 717, 731, 825. Its comprehension `<\| self[i] \| i <- r \|>` (`Library/PureList.fss:73`) writes no static argument, and a method's return type does not direct it under walk (F-228), so it takes the join of the elements' run-time types: 'RHS expression type PureList[\Circle\] is not assignable to LHS type List[\Shape\]'. A value of the five native number objects or the four string...

## Row 837, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses an object's field declared without a type, 'Must provide type for initializer', and the distance stage, which goes on past the error, then leaves the object unchecked ('Cannot handle (LValue ...'), where the grammar's `FldDecl` lets a field leave out its type
- Reproducer: `ProjectFortress/compiler_tests/XXXObjectFieldWithoutType.test`
- Notes now: Thrown by `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala:91` (the team's) for an object's `SVarDecl` whose lvalue has no type. `XXXObjectFieldWithoutType`, `object Pair(a: ZZ32, b: ZZ32)` with `sz = a + b`: 'Must provide type for initializer List(sz)' at the field; under walk the program prints PASS, so only the compiled path shows it. The distance stage's 'Cannot handle (LValue ...' was met on `Append` in `Library/CovariantCollection.fss` (row 828), whose field now has its type. Workaround: write the field's type, as `sz: ZZ32 = \|a\| + \|b\|` (`Library/CovariantCollection.fss:135`). PureList's one-library compile stops at `Library/PureList.fss:499`'s `ls`.
- The notes gained: PureList's one-library compile stops at `Library/PureList.fss:499`'s `ls`.

## Row 839, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check never compares an object's value parameter names: an api's `object Np(a: ZZ32)` is satisfied by a component's `object Np(z: …
- Claim at the base: the compiled export check never compares an object's value parameter names: an api's `object Np(a: ZZ32)` is satisfied by a component's `object Np(z: ZZ32)`, and a client's `Np(3).a` dies at run time with `NoSuchMethodError`; swapped names, `Tq(b: ZZ32, a: ZZ32)` for `Tq(a: ZZ32, b: ZZ32)`, pass too
- Reproducer: `ProjectFortress/compiler_tests/XXXExportValueParameterNames.test`
- Notes now: fixed `bdee2a4c6`; full text: history, row 839
- The notes gained: fixed `bdee2a4c6`; full text: history, row 839; they lost: siblings: 844, 800, 801, 829. `equalParams` binds both parameters' names and compares neither (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:690-702` at c124c6b65), for an object's parameters through `equalOptListParams` (`:372-374`, `:710`). Both pairs compile rc 0; `Tq(1, 2).a` is 2, compiled and under walk; walk refuses `Np(3).a`, 'Cannot find definition for...

## Row 842, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled export check refuses a component's trait whose getter stands for its api's field: an api `trait T x: ZZ32 end` met by a component `trait …
- Claim at the base: the compiled export check refuses a component's trait whose getter stands for its api's field: an api `trait T x: ZZ32 end` met by a component `trait T getter x(): ZZ32 end` is refused 'different field x', where the export rule takes a getter declaration for a field
- Reproducer: `ProjectFortress/compiler_tests/ExportFieldByGetter.test`
- Notes now: fixed `bdee2a4c6`; full text: history, row 842
- The notes gained: fixed `bdee2a4c6`; full text: history, row 842; they lost: `equalMember` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:875-889`) matches an api field only by a component field, and `equalAbstractMember` (`:860-872`) takes a component field for an api's abstract getter, not a getter for a field; the text: "A field declaration is satisfied by a (possibly implicit) getter and/or setter declaration". The harness: 'due to...

## Row 889, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator crashes with a `NullPointerException` on a trait or object whose `extends` clause gives a generic trait a tuple static argument …
- Claim at the base: the code generator crashes with a `NullPointerException` on a trait or object whose `extends` clause gives a generic trait a tuple static argument that holds `Any`, as `object PairHolder extends Holder[\(Any, ZZ32)\]`, which the checker accepts
- Reproducer: `ProjectFortress/compiler_tests/ExtendsGenericAtTupleOfAny.test`
- Notes now: fixed `e0b8983db`; full text: history, row 889
- The notes gained: fixed `e0b8983db`; full text: history, row 889; they lost: siblings: 820. `generateTypeReference`'s tuple branch passes an element that is neither a trait type nor a type variable back to itself with a null name (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6024` at c124c6b65), which `NamingCzar.repairedApiName` dereferences (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1720`): 'Cannot invoke "com.sun.fortress.n...

## Row 932, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (prelude).
- Claim: under walk, a subscript out of the bounds of a `PrimitiveArray` or a `PrimImmutableArray` ends the run with a raw …
- Claim at the base: under walk, a subscript out of the bounds of a `PrimitiveArray` or a `PrimImmutableArray` ends the run with a raw `java.lang.ArrayIndexOutOfBoundsException`, which no catch sees: `array[\String\](2)[5]`, where a vector's subscript raises `FailCalled`
- Reproducer: `ProjectFortress/tests/NativeArraySubscriptBoundsWalk.fss`
- Notes now: fixed `b465ba04a`; full text: history, row 932
- The notes gained: fixed `b465ba04a`; full text: history, row 932; they lost: Their `opr [i:ZZ32]` and `opr [i:ZZ32] :=` call `get` and `put`, the api's unchecked indexing (`Library/FortressLibrary.fsi:1561`), not `offset` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:19`, `:29`, at fe19fdad); `Array1`'s subscript checks in `offset` (`Library/FortressLibrary.fss:2535-2539`), as the api asks (`.fsi:1436`). At 157323e5 the immutable array's glue checked the index...

## Row 1043, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker does not carry a declared type into the body of an atomic expression: `f(): ZZ32 = atomic if c then 1 else 0 end` is refused, …
- Claim at the base: the compiled checker does not carry a declared type into the body of an atomic expression: `f(): ZZ32 = atomic if c then 1 else 0 end` is refused, 'NaturalNumeral cannot be written in a program except as a parameter's type.', and `atomic 1` there compiles to a class that fails verification
- Reproducer: `ProjectFortress/compiler_tests/AtomicExprNumeralArms.test`
- Notes now: fixed `bdee2a4c6`; full text: history, row 1043
- The notes gained: fixed `bdee2a4c6`; full text: history, row 1043; they lost: siblings: 322. The checker's join of numerals in result positions has cases for a block, `do`, `if`, `case` and `try` and none for `AtomicExpr` (`scala_src/typechecker/impls/Functionals.scala:1304-1356`, `impls/Misc.scala:451-454`, at c1ce2a35e1), so numeral arms keep their numeral types, and a lone numeral is converted outside the expression: the coercion's function is on the stack when the tr...

## Row 1074, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled, a `try` whose block and catch clause end in numerals, at a binding without a declared type, keeps a numeral type and the compile refuses it: …
- Claim at the base: compiled, a `try` whose block and catch clause end in numerals, at a binding without a declared type, keeps a numeral type and the compile refuses it: `x = try 4 catch e Exception => 5 end`, 'NaturalNumeral cannot be written in a program except as a parameter's type.'
- Reproducer: `ProjectFortress/compiler_tests/NumeralEndsUntypedTryCompiled.test`
- Notes now: fixed `bdee2a4c6`; full text: history, row 1074
- The notes gained: fixed `bdee2a4c6`; full text: history, row 1074; they lost: siblings: 1060, 1075. The default at a place that fixes no type (`defaultNumeral`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1259`, at 89819a591d) finds a join's numerals through `joinNumerals` (`:1323-1338`), which has no case for a `try`, though `numeralResult` (`:1315`) and `joinInto` (`:1363`) have one. At a declared type the numerals convert. Walk...

## Row 1075, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled, a tuple binding without declared types whose right side is a `case` or a `try` whose branches are numeral tuples is refused: `(a, b) = case …
- Claim at the base: compiled, a tuple binding without declared types whose right side is a `case` or a `try` whose branches are numeral tuples is refused: `(a, b) = case k of 1 => (1, 2) else => (3, 4) end`, 'Right-hand side has type OR((NaturalNumeral[\1,10,3\], …), …), but left-hand side is a tuple of 2 variables.'
- Reproducer: `ProjectFortress/compiler_tests/NumeralTupleBranchesUntypedCompiled.test`
- Notes now: fixed `bdee2a4c6`; full text: history, row 1075
- The notes gained: fixed `bdee2a4c6`; full text: history, row 1075; they lost: siblings: 1074, 1060. The default of a join whose results are tuples (`tupleJoin`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1277-1303`, at 03b3698ca7) has cases for a block, a `do`, a local declaration, a local function and an `if`, none for a `case` or a `try`, so the branches keep their numeral types and their join is no tuple type; the same at 16092...

## Row 1116, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: packaging (tests).
- Claim: the team's sweep `testUntil`, and `testCruiseControl`, which `testNightly` runs, take every `*JUTest` class without the one library's selection, so …
- Claim at the base: the team's sweep `testUntil`, and `testCruiseControl`, which `testNightly` runs, take every `*JUTest` class without the one library's selection, so each reports one failure of `OneLibraryJUTest`, which `testFast`'s misc track leaves out
- Reproducer: none
- Notes now: fixed `e3623bfec`; a build file's edit has no test: build.xml's testUntil and testCruiseControl leave OneLibraryJUTest out; full text: history, row 1116
- The notes gained: fixed `e3623bfec`; a build file's edit has no test: build.xml's testUntil and testCruiseControl leave OneLibraryJUTest out; full text: history, row 1116; they lost: `build.xml:1318-1353` (`testUntil`) and `:1391-1430` (`testCruiseControl`) include `**/*JUTest.class` and set no `FORTRESS_LIBRARY`; the misc track excludes the class (`build.xml:1295`), at `e03ad90feb`. Without the selection the class's suite is one test that fails, 'one_library_tests runs only where FORTRESS_LIBRARY=one selects the one library, as ant testOneLibrary does' (`ProjectFortress/sr...

## Row 1118, closed as FIXED

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: walk loads a program that applies, as a link of a chain, an operator that no declaration defines, as `x APPROX y`, and a call stops in `getOp` with an …
- Claim at the base: walk loads a program that applies, as a link of a chain, an operator that no declaration defines, as `x APPROX y`, and a call stops in `getOp` with an **InterpreterBug**, '** bug! Expect all oprefs to be top level APPROX'; the compiled path refuses it statically, 'Operator APPROX is not defined.'
- Reproducer: `ProjectFortress/tests/UndeclaredChainOperatorWalk.fss`
- Notes now: fixed `e3623bfec`; full text: history, row 1118
- The notes gained: fixed `e3623bfec`; full text: history, row 1118; they lost: siblings: 184. Walk turns the chain desugaring off (`ProjectFortress/src/com/sun/fortress/Shell.java:286-288,491-492`); the disambiguator checks the operator of an `OpExpr` (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:498-503`), not a chain's links; `forChainExpr` (`.../interpreter/evaluator/Evaluator.java:437-469`) calls `getOp` (`:893-909`), at 5a5955...

## Row 1129, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (checker).
- Claim: under the compiler's prelude, the compiled checker crashes, 'head of empty list', on an array literal whose element fails to check, where the one …
- Claim at the base: under the compiler's prelude, the compiled checker crashes, 'head of empty list', on an array literal whose element fails to check, where the one library gives a located refusal: 22 programs of `tests/`, such as `TopLevelArrayLiteralElement` and `AbstractMethodCoveredWalk`
- Reproducer: `ProjectFortress/compiler_tests/XXXArrayLiteralElementFailsCompiled.test`
- Notes now: fixed `bdee2a4c6`; full text: history, row 1129
- The notes gained: fixed `bdee2a4c6`; full text: history, row 1129; they lost: `scala_src/typechecker/impls/Misc.scala:907` takes `dims.head` after `failed = true` with no element checked, at `4b0e3abd6a`; the 22 are in `compile-ladder/suite-compiled-2026-11-24/analysis.txt`, "head of empty list"; siblings: 604

## Row 1156, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker types a `try` with a `finally` clause as the join of its block's, its catch clauses' and its finally clause's types, so `x: ZZ32 = try four() catch e Exception => five() finally () end` is refused, 'Right-hand side has type OR((),ZZ32), but declared type is ZZ32.'
- Reproducer: `ProjectFortress/compiler_tests/XXXTryFinallyValueCompiled.test`
- Notes: siblings: 890, 891, 1074. `impls/Misc.scala:822-826` (at eaa269f9e7) joins the finally block's type into the `try`'s, as its comment says (`:786`); the text: the finally block's type "must be ()", and the `try` completes "with the provisional value of the try expression". The numeral joins take no `try` with a `finally`, so `x = try 4 catch e Exception => 5 finally println("fin") end` is refused too. Walk prints 4 for both. Workaround: none compiled; put the finally's work after the `try`.

## Row 1157, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, an object whose `opr` static parameter names its own operator method dies at instantiation: `Opv[\+\](3) + Opv[\+\](4)` for `object Opv[\opr ODOT\](v: ZZ32)` with `opr ODOT(self, other: Opv[\ODOT\]): ZZ32 = v` stops with `NullPointerException`; compiled, it gives 3
- Reproducer: `ProjectFortress/tests/XXXOprParamMethodWalk.fss`
- Notes: 'Cannot invoke ...FTraitOrObjectOrGeneric.finishFunctionalMethods() because "tt" is null' at `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/FTypeGeneric.java:101`, reached from `GenericConstructor$Factory.make` (`interpreter/evaluator/values/GenericConstructor.java:58`). The specification lets an object declare an operator method for its `opr` parameter and use it. Compiled, `compiler_tests/OprParamOnlyObjectCompiled` runs the same object. Not traced further.

## Row 1158, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: the code generator crashes with a `NullPointerException` on an `extends` clause that gives a generic trait a tuple or arrow static argument whose element is itself a tuple or an arrow, as `Holder[\((String, ZZ32), ZZ32)\]` or `Holder[\(String -> ZZ32, ZZ32)\]`, which the checker accepts
- Reproducer: `ProjectFortress/compiler_tests/XXXExtendsGenericAtNestedTuple.test`
- Notes: siblings: 889. 'Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null', alike on the base and after rung G: `CodeGen.generateTypeReference`'s tuple and arrow branches give an element that is neither a trait type, a type variable nor `Any` back to `generateTypeReference` with a null name (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6758`, `:6787`). Not row 889, whose cause was `Any`: the nested form fails with `String` in place of `Any` too. Workaround: a named trait or object in place of the inner tuple or arrow.

## Row 1159, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: under the one library, PureList's api declares no range subscript, so the compiled checker types a pure list's `l[0:4:2]` or `l[#]` at `ZeroIndexed`'s: 'Right-hand side has type ZeroIndexed[\ZZ32\], but declared type is PureList.List[\ZZ32\].'
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryPureListRangeSubscript.test`
- Notes: The component declares `opr [n:ZZ32]: E` and `opr [n:Range[\ZZ32\]]: List[\E\]` (`Library/PureList.fss:67-68`); the api's `List` (`Library/PureList.fsi:41-74`) declares neither, so an importer sees `ZeroIndexed`'s range subscript. It shows since row 355's header fix let the api check: on 2aa88f5b6b the gate's compiled-suite runner stops `tests/PureListStridedSubscriptWalk.fss` (2 errors), `tests/PureListStridedSubscriptObjectsWalk.fss` there, and `tests/PureListQuick.fss:90`, `chkPop(li[#],i)`. Walk is not affected. Fix: declare both in the api at the component's headers (the library's api rule).

## Row 1160, opened

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED. Class: packaging (tests).
- Claim: the walk harness's `load_` keys do not count a refusal of the parser's syntax check, as 'Object method n lacks a body.', as a refusal at load: it reports 'Failed after load', so no plain walk test can assert such a refusal
- Reproducer: none
- Notes: `FileTests.InterpreterTest.thrownAtLoad` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:875-885`) counts only a `StaticError` in the cause chain or a frame of `Driver.evalComponent`; the syntax check's error reaches it as a `ProgramError` of the parse. Run: `harness-one.sh` on a walk test whose `.test` holds `load_exception_contains=Object method n lacks a body.`: ' Failed after load'. Workaround: assert the refusal as a compiled test, as `compiler_tests/XXXObjectMethodAfterObjectExpr.test`.

## Row 1161, opened

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-BOUNDED. Class: design limit (library).
- Claim: against the one library `Array2`'s `shift` is declared at the unsized `Array[\T,(ZZ32,ZZ32)\]`, which declares no column or row subscript, so the compiled checker refuses `s[:, 2]` for `s = a.shift((1,1))`, which walk runs
- Reproducer: `ProjectFortress/tests/Array2ShiftedSlice.fss`
- Notes: siblings: 678, 465. `Library/FortressLibrary.fsi:1868` and the component's `Library/FortressLibrary.fss:2982` both answer `Array[\T,(ZZ32,ZZ32)\]`; `Array2`'s `m[:, j]` and `m[i, :]` are declared on `Array2` only (`.fsi:1865-1866`). The gate's step 7 on `85bb399e6a`, under the one library: 'Array2ShiftedSlice.fss:13:9-15: Could not check method invocation Array[\ZZ32,(ZZ32, ZZ32)\]._[_]'. Walk dispatches on the shifted array's run-time type and passes. Not tried: a sized `shift` result. Workaround: none known.
