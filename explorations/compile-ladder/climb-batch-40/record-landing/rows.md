<!-- The record-landing workflow's evidence of the gap ledger: each row that 206b7614a..954455b25 opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- closed as FIXED: 96, 448, 564, 565, 825, 1172, 1279, 1352, 1368, 1371, 1377, 1383, 1388, 1397, 1398, 1401, 1402, 1419
- rewritten: 339, 918, 996, 1342, 1346
- noted: 594, 747, 773, 1009, 1300, 1354, 1356, 1380
- closed as RETIRED: 1387
- opened: 1420, 1421, 1422, 1423, 1424, 1425, 1426, 1427, 1428, 1429, 1430, 1431, 1432

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 96, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (walk).
- Claim: a map or list comprehension whose values are two `nat` instantiations of one generic object fails inside the library's covariant collection
- Reproducer: `ProjectFortress/tests/CovariantCollectionArmsWalk.fss`
- Notes now: fixed `8b04e7417`; by R-1352's singletons at the comprehension's element type; full text: history, R-96
- The notes gained: fixed `8b04e7417`; by R-1352's singletons at the comprehension's element type;; they lost: siblings: R-20. `FAIL: Singleton[\(String,__DefaultMatrix[\RR64,2,3\])\] APPCOV Singleton[\(String,__DefaultMatrix[\RR64,4,3\])\] have no common supertype!`, raised from `Library/CovariantCollection.fss:43`. In the probe (a) and (d) fail, (b) `BIG UNION` and (c) a fold work; also `explorations/run-b/probes/worker/w05_mapcompr.fss`. Explicit static arguments do not help; with uniform shapes the...

## Row 339, rewritten (claim, spec, reproducer, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: a generic function or object instantiated at the void type `()` compiles and dies at run time, `AbstractMethodError` or `NoSuchMethodError`, when a parameter has the static parameter's type, also when dispatch picks a generic overload: `h[\T\](x: T): ZZ32 = 1` called as `h(())`
- Claim at the base: a generic function or object instantiated at the void type `()` compiles and dies at run time with `AbstractMethodError` when a parameter has the static parameter's type, also when dispatch picks a generic overload: `h[\T\](x: T): ZZ32 = 1` called as `h(())`
- Reproducer: ProjectFortress/one_library_tests/XXXOneLibraryLoopOverDefaultSeq.test
- Notes now: siblings: R-832. `h` dies so (`perf-probes/bound-any-compiled/REPORT.md`); under the one library a `for` over `seq(a.reverse)`, the default seq's `generate` at `R = ()` (`Library/FortressLibrary.fss:4288-4294`), dies, 'NoSuchMethodError: FVoid Arrow⟦☃,☃⟧.apply(FVoid)'. The closure `id⟦☃⟧` defines `apply(LFVoid;)`, `Arrow⟦☃,☃⟧` declares `apply()`: `NamingCzar` writes `☃` for no parameter and for `()` alike (`compiler/NamingCzar.java:1212`, `:1305-1306`, at c124c6b65), and the class loader's void cases add no nullary bridge (`InstantiatingClassloader.java:604`, `:1009`). Workaround: walk. full text: history, R-339
- The notes gained: `h` dies so (`perf-probes/bound-any-compiled/REPORT.md`); under the one library a `for` over `seq(a.reverse)`, the default seq's `generate` at `R = ()` (`Library/FortressLibrary.fss:4288-4294`), dies, 'NoSuchMethodError: FVoid Arrow⟦☃,☃⟧.apply(FVoid)'. The closure `id⟦☃⟧` defines `apply(LFVoid;)`, `Arrow⟦☃,☃⟧` declares `apply()`: `NamingCzar` writes `☃` for no parameter and for `()` alike (`compiler/NamingCzar.java:1212`, `:1305-1306`, at c124c6b65), and the class loader's void cases add no nullary bridge (`InstantiatingClassloader.java:604`, `:1009`). Workaround:; they lost: The claim's `h`, compiled, dies so (`explorations/perf-probes/bound-any-compiled/REPORT.md`). The prelude's `Just[\()\](())` dies alike (`Maybe`'s `filter`, `Library/CompilerLibrary.fsi:227`). By `javap`: the closure `id⟦☃⟧` defines `apply(LFVoid;)`; the interface `Arrow⟦☃,☃⟧` declares `apply()`. `NamingCzar` writes `☃` for no parameter and for `()` alike (`ProjectFortress/src/com/sun/fortress/...

## Row 448, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path an overloaded function used as a value crashes the code generator: `f = hh` for `hh(x: ZZ32): ZZ32 = 1` beside `hh(x: Any): ZZ32 …
- Claim at the base: on the compiled path an overloaded function used as a value crashes the code generator: `f = hh` for `hh(x: ZZ32): ZZ32 = 1` beside `hh(x: Any): ZZ32 = 2` dies with `IndexOutOfBoundsException` in `OverloadSet.join`, and so does `hh` passed as an argument
- Reproducer: `ProjectFortress/compiler_tests/OverloadedFnValue.test`
- Notes now: fixed `e0d4ff0e5`; a forked argument's case by its skeptic's ed0427786b; left: R-1420, R-1421, R-1422; full text: history, R-448
- The notes gained: fixed `e0d4ff0e5`; a forked argument's case by its skeptic's ed0427786b; left: R-1420, R-1421, R-1422; full text: history, R-448; they lost: Walk prints 1 and 2. `CodeGen.forFnRef`'s non-generic branch (`CodeGen.java:3617` at `052a7c3fe`) picks a signature by `paramCount`, which only an application's argument sets and is otherwise -1 (`:1519`); `OverloadSet.getRange` skips every arrow of another arity (`OverloadSet.java:708-715`), so `join` gets an empty list (`:594`). Inside `println(app2(hh, z))` `paramCount` is 1, code generation...

## Row 564, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: a generic functional method of a trait with static parameters, inherited by an object, compiles and dies at run time on the compiled path with …
- Claim at the base: a generic functional method of a trait with static parameters, inherited by an object, compiles and dies at run time on the compiled path with `NoSuchFieldError`
- Reproducer: `ProjectFortress/compiler_tests/GenericTraitGenericFunctionalMethod.test`
- Notes now: fixed `e0d4ff0e5`; promoted from XXXGenericTraitGenericFunctionalMethod; full text: history, R-564
- The notes gained: fixed `e0d4ff0e5`; promoted from XXXGenericTraitGenericFunctionalMethod;; they lost: `trait Gen[\E\]` declaring `gen[\R\](self, x: E, f: E -> R): R = f(x)`, `object P(y: ZZ32) extends Gen[\ZZ32\]`, `gen[\String\](p, 3, fn ...)` links and gives 'NoSuchFieldError: Class ...$\=gen?fortress\|CompilerBuiltin\%String??... does not have member field ...'. Not traced. Walk's failure on it is R-567, fixed.

## Row 565, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator writes one wrapper class twice, and the compile stops with 'duplicate entry', when a generic functional method of a generic trait …
- Claim at the base: the code generator writes one wrapper class twice, and the compile stops with 'duplicate entry', when a generic functional method of a generic trait is overridden in a generic subtrait or in an object that extends an instance of it
- Reproducer: `ProjectFortress/compiler_tests/GenericTraitFunctionalMethodOverride.test`
- Notes now: fixed `e0d4ff0e5`; promoted from XXXGenericTraitFunctionalMethodOverride; full text: history, R-565
- The notes gained: fixed `e0d4ff0e5`; promoted from XXXGenericTraitFunctionalMethodOverride;; they lost: siblings: R-594. `Gen[\E\]` and `Cond[\E\] extends Gen[\E\]` each declaring `gen[...](self, x: E, f: E -> ...)`, with an object extending `Cond[\ZZ32\]`, give 'java.util.zip.ZipException: duplicate entry: ...$gen...' in `CodeGen.functionalMethodWrapper`, which names the wrapper by `NamingCzar.genericMethodName` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:3212` at c124c6...

## Row 594, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, a generic functional method whose `self` parameter is not the first dies at run time with `NoSuchMethodError`, where the same method with `self` first runs
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericFunctionalMethodSelfSecond.test`
- Notes now: siblings: R-724, R-1402. In a plain `trait Shape`, `tag[\R extends Any\](x: R, self): R = x`, with `object Ci extends Shape end`, `tag("t", Ci)` compiles, links and dies: 'NoSuchMethodError: ... XXXGenericFunctionalMethodSelfSecond$Shape.\=tag⟦1⟧⟦Arrow⟦CompilerBuiltin%Object,AnyType%Any⟧⟧(long, java.lang.String)', also at 79a7ac53aa, which names a generic type's functional method's closure at the receiver's instance; this trait is not generic. Walk runs it. Not the dispatch method's site (R-573). Not located; the first place to look is `CodeGen.functionalMethodWrapper`, which names the method by its self index (`compiler/codegen/CodeGen.java:4434` at 5627679dd2).
- The notes gained: R-724, R-1402. In a plain `trait Shape`, `tag[\R extends Any\](x: R, self): R = x`, with `object Ci extends Shape end`, `tag("t", Ci)` compiles, links and dies: 'NoSuchMethodError: ... XXXGenericFunctionalMethodSelfSecond$Shape.\=tag⟦1⟧⟦Arrow⟦CompilerBuiltin%Object,AnyType%Any⟧⟧(long, java.lang.String)', also at 79a7ac53aa, which names a generic type's functional method's closure at the receiver's instance; this trait is not generic. Walk runs it. Not the dispatch method's site (R-573). Not located; the first place to look is `CodeGen.functionalMethodWrapper`, which names the method by its self index (`compiler/codegen/CodeGen.java:4434` at 5627679dd2).; they lost: R-565, R-724. In a plain `trait Shape`, `tag[\R extends Any\](x: R, self): R = x`, with `object Ci extends Shape end`, `tag("t", Ci)` compiles, links and dies: 'java.lang.NoSuchMethodError: ... SkFnMethPlain$Shape.\=tag?1??Arrow?...?(long, java.lang.String)' (probe `SkFnMethPlain`, `explorations/compile-ladder/rung-walk-instance/SKEPTIC.md` section 4). Walk runs it. Not the dispatch method's si...

## Row 747, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-BOUNDED. Class: implementation gap (checker).
- Claim: the compiled checker types `fail`'s result-only `T` at its bound `Any` in a branch of an `if` with a generator clause, in a block as inside a reduction's body: `if r <- a then fail("…") end` for `a = Nothing[\ZZ32\]` is refused, 'Could not check call to function __cond'
- Reproducer: `explorations/perf-probes/integer-power/REPORT.md`
- Notes now: siblings: 560, 642, 438. Against the one library: `tests/maybeTest.fss:21`, 'not applicable to an argument of type (Nothing[\ZZ32\], ZZ32->Any)'; `:22`, `:24`, an `else fail("…")`, 'Non-last expression in a block has type Any'; `:36`, a `for` over a `Nothing` whose body ends in `fail("" \|\| x)`, 'ZZ32->()->() is not applicable to any type of the form _->_' (9ba7585988). `strToInt` writes `fail[\ZZ32\]` (`Library/FortressLibrary.fss:4597`, at c124c6b65). Which context drops the expected type is not traced. Against the prelude `if d <- e` is refused first (R-463). Workaround: `fail[\T\]`. Also `tests/naturalsTest.fss:36`, its copy. full text: history, row 747
- The notes gained: library: `tests/maybeTest.fss:21`, 'not applicable to an argument of type (Nothing[\ZZ32\], ZZ32->Any)'; `:22`, `:24`, an `else fail("…")`, 'Non-last expression in a block has type Any'; `:36`, a `for` over a `Nothing` whose body ends in `fail("" \|\| x)`, 'ZZ32->()->() is not applicable to any type of the form _->_' (9ba7585988). `strToInt` writes `fail[\ZZ32\]` (`Library/FortressLibrary.fss:4597`, at c124c6b65). Which context drops the expected type is not traced. Against the prelude `if d <- e` is refused first (R-463). Workaround: `fail[\T\]`. Also `tests/naturalsTest.fss:36`, its copy.; they lost: library, step 7 of climb batch 39d's gate: `tests/maybeTest.fss:21`, 'not applicable to an argument of type (Nothing[\ZZ32\], ZZ32->Any)'; `:22`, `:24`, an `else fail("…")`, 'Non-last expression in a block has type Any' (its `:38` is R-1419). The first site, `strToInt`'s `SUM[\ZZ32\]` with `else fail("…")`, gave 'ZZ32->ZZ32 is not applicable to an argument of type Any'; it writes `fail[\ZZ32\]`...

## Row 773, noted

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker lets a member that it checked under a conditional extension's condition be called where the condition fails: `Lst[\Fn\](Fn(inc), Fn(inc)).lt(...)` is accepted for `object Lst[\E\](a: E, b: E) extends { Ord[\Lst[\E\]\] where { E extends Ord[\E\] } }`
- Reproducer: none
- Notes now: siblings: R-774, R-1407. `lt(o: Lst[\E\]): Boolean = a.lt(o.a)` is checked with `E extends Ord[\E\]` holding (`scala_src/typechecker/impls/Decls.scala`, the object's case); `bin/fortress typecheck` accepts the call. Compiled, the run dies, 'NoSuchMethodError: ... CondExtendMember$Fn.lt(CondExtendMember$Fn)'; walk stops, 'Cannot find definition for method lt given receiver Fn'. The one library's `List`'s `=` (`Library/List.fss:124-126`), checked under `E extends StandardTotalOrder[\E\]`, meets it: `p = q` for two lists of pairs dies compiled, 'ClassCastException' of the pair to `StandardPartialOrder⟦Tuple⟦FZZ32,FZZ32⟧⟧` (`one_library_tests/XXXOneLibraryRunListOfPairsEquality`); walk passes.
- The notes gained: `bin/fortress typecheck` accepts the call. Compiled, the run dies, 'NoSuchMethodError: ... CondExtendMember$Fn.lt(CondExtendMember$Fn)'; walk stops, 'Cannot find definition for method lt given receiver Fn'. The one library's `List`'s `=` (`Library/List.fss:124-126`), checked under `E extends StandardTotalOrder[\E\]`, meets it: `p = q` for two lists of pairs dies compiled, 'ClassCastException' of the pair to `StandardPartialOrder⟦Tuple⟦FZZ32,FZZ32⟧⟧` (`one_library_tests/XXXOneLibraryRunListOfPairsEquality`); walk passes.; they lost: the dotted call reads `lt` at every instance. The object's value parameters are checked with its header, not under the condition (`TypeWellFormedChecker.scala`, the object's case, at 7386b4c4fa), and the call is still accepted: `bin/fortress typecheck` prints no error there. Compiled, the run dies, 'NoSuchMethodError: ... CondExtendMember$Fn.lt(CondExtendMember$Fn)'; walk stops, 'Cannot find de...

## Row 825, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: CONTESTED at the base, FIXED. Class: implementation gap (walk).
- Claim: under walk, a list comprehension written at a self-bounded type parameter that nothing fixed ends in `CastError` at `upward`'s cast …
- Claim at the base: under walk, a list comprehension written at a self-bounded type parameter that nothing fixed ends in `CastError` at `upward`'s cast (`Library/CovariantCollection.fss:17`), and so does `List`'s range subscript at a stride other than 1 on a list of that open element type
- Reproducer: `ProjectFortress/tests/OpenParameterListComprehensionWalk.fss`
- Notes now: fixed `8b04e7417`; settled by R-1352's singletons at the comprehension's static argument: upward meets Singleton[\T\] and Append at T, so the case checks no value against CovariantCollection at the open type and no longer turns on the inference callout's reading; full text: history, R-825
- The notes gained: fixed `8b04e7417`; settled by R-1352's singletons at the comprehension's static argument: upward meets Singleton[\T\] and Append at T, so the case checks no value against CovariantCollection at the open type and no longer turns on the inference callout's reading; full text: history, R-825; they lost: siblings: R-663, R-716, R-824. With `emptyOf[\T extends SelfBound[\T\]\](): List[\T\] = <\|[\T\] \|>` and `xs = emptyOf().addRight(Leaf)`, `<\|[\T\] x \| x <- xs \|>` over `T` stops at `upward`'s `cast[\CovariantCollection[\R\]\](s)`. The subscript is such a comprehension: it writes `<\|[\E\] self[i] \| i <- r \|>` (`Library/List.fss:151`); stride 1 runs through `drop` and `take`. Unsettled: th...

## Row 918, rewritten (claim, notes)

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker over the one library judges a program's own operator against the library's by the No Duplicates Rule only, so it accepts pairs that the Meet Rule refuses: a trait's functional `+` beside the array-and-number `+`, and a top-level `+` over unsized arrays beside `AdditiveGroup`'s
- Claim at the base: the compiled checker over the one library accepts a program's trait that declares its own functional `+` and excludes neither `Number` nor arrays beside the library's `+` between an array and a number, a pair that it refuses inside one component and walk refuses at load
- Reproducer: `ProjectFortress/tests/NumberOpenTraitPlusBesideArrayWalk.fss`
- Notes now: siblings: R-1427. `checkOverloading` judges a unit's own name against the implicit library's by the No Duplicates Rule only (`OverloadingChecker.scala:296-301` at d8df33331). Inside one component the checker refuses each shape: the trait's case declared as `PLUS`, 'Invalid overloading of PLUS in component OpenPlusControl'; a copy of the group trait beside a top-level `OTIMES` over two arrays, 'Invalid overloading of OTIMES'. Against the library `typecheck` passes both. Walk refuses the trait's case at load (the reproducer) and loads the top-level case (R-1427). The compiled half waits for the switch-over.
- The notes gained: siblings: R-1427. `checkOverloading` judges a unit's own name against the implicit library's by the No Duplicates Rule only (`OverloadingChecker.scala:296-301` at d8df33331). Inside one component the checker refuses each shape: the trait's case declared as `PLUS`, 'Invalid overloading of PLUS in component OpenPlusControl'; a copy of the group trait beside a top-level `OTIMES` over two arrays, 'Invalid overloading of OTIMES'. Against the library `typecheck` passes both. Walk refuses the trait's case at load (the reproducer) and loads the top-level case (R-1427). The compiled half waits for the switch-over.; they lost: With `Number` open, walk's load check: 'fails the Meet Rule: neither is found to be more specific than the other or to exclude it' (the reproducer, `Library/FortressLibrary.fss:5061`). The count stage's driver over the reproducer: '### rc=0'; over a copy with the library's `opr +` declared in the program as `PLUS`: 'Invalid overloading of PLUS in component OpenPlusControl', 1 error. `tests/Coer...

## Row 996, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: two compiles of one source by one build can write some classes' bridge methods and a generic function class's local slots in different orders, since the code generator meets them in an order that the JVM's identity hashes set
- Claim at the base: two compiles of one source by one build can write a component class's closure-table fields, some classes' bridge methods and a generic function class's local slots in different orders, since the code generator meets them in an order that the JVM's identity hashes set
- Reproducer: none
- Notes now: siblings: R-430, R-990. A dispatch method's tests, a trait's forwarders and a component's closure tables take one order (`DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`). Two cold compiles at 85e5eb1568, one under `-XX:hashCode=0`: 3 of `CompilerBuiltin`'s 241 classes differ, 37 of the one library's 2,189, closure tables among them. Sites at 5627679dd2: the bridges within a name, where ones equal by `PLACE_ORDER` (`compiler/codegen/CodeGen.java:1355-1368`) keep the set's order; the locals, not traced. By reading, no method that runs changes; `PLACE_ORDER` compares absolute file names, so a program-library tie follows the disk layout; no valid program reaches it.
- The notes gained: tests, a trait's forwarders and a component's closure tables take one order (`DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`). Two cold compiles at 85e5eb1568, one under `-XX:hashCode=0`: 3 of `CompilerBuiltin`'s 241 classes differ, 37 of the one library's 2,189, closure tables among them. Sites at 5627679dd2: the bridges within a name, where ones equal by `PLACE_ORDER` (`compiler/codegen/CodeGen.java:1355-1368`) keep the set's order; the locals, not traced. By reading, no method that runs changes; `PLACE_ORDER` compares absolute file names, so a program-library tie follows the disk layout; no valid program reaches it.; they lost: tests and a trait's forwarders take one order (`DispatchOrderJUTest`, `ForwarderOrderJUTest`). Two cold compiles at 85e5eb1568, one under `-XX:hashCode=0`: 3 of `CompilerBuiltin`'s 241 classes differ, 37 of the one library's 2,189. Sites at f7f7f7edc: the closure tables, a loop over a `HashSet` (`compiler/codegen/CodeGen.java:2910-2935`); the bridges within a name, where candidates equal by `PL...

## Row 1009, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a reference, as a value, to a name with several declarations of which one has static parameters, unless one without them fits the receiving arrow type: `useOne(len)` for `len[\T extends Object\](b: Box[\T\])` beside `len[\T extends Object\](p: Pair[\T\])`
- Reproducer: none
- Notes now: siblings: R-448, R-156. The checker instantiates a reference to a generic function by the arrow type that receives it only where the name has one declaration (`instantiatedReference`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:746` at e5c519a425): a functional reference holds one list of static arguments for all its declarations. `fortress compile`: 'Could not check call to function useOne - Box[\ZZ32\]->ZZ32->ZZ32 is not applicable to an argument of type AND(Pair[\T\]->ZZ32,Box[\T\]->ZZ32).' Behind it the code generator refuses such a value, by reading (R-1420). Workaround: pass a function of one declaration that calls the name.
- The notes gained: refuses such a value, by reading (R-1420).; they lost: has no case for an overloaded function as a value (R-448).

## Row 1172, closed as FIXED

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: `FileSupport`'s `ReadStream` declares `characters(): Generator[\String\]` where `File`'s `FileReadStream` gives `Generator[\Char\]`, so the compiled …
- Claim at the base: `FileSupport`'s `ReadStream` declares `characters(): Generator[\String\]` where `File`'s `FileReadStream` gives `Generator[\Char\]`, so the compiled checker refuses every program that imports `File`, as microGPT's loader `FlatData` does; walk runs it
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryFileRead.test`
- Notes now: fixed `8b04e7417`; full text: history, R-1172
- The notes gained: fixed `8b04e7417`; full text: history, R-1172; they lost: 'the return type of File.FileReadStream->Generator[\Char\] @ Library/File.fsi:84:5-90:8 should be a subtype of the return type of FileSupport.ReadStream->Generator[\String\] @ Library/FileSupport.fsi:100:5-106:8', the one error of the reproducer under `FORTRESS_LIBRARY=one` at f9aca7fa2d. The doc comment above `FileSupport.fsi:100` says characters, as `characters(n:ZZ32):Generator[\Char\]` besi...

## Row 1279, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: implementation gap (runtime).
- Claim: compiled against the one library, `tests/StrictEquivalenceRuleWalk.fss` dies, 'ClassCastException: class …
- Claim at the base: compiled against the one library, `tests/StrictEquivalenceRuleWalk.fss` dies, 'ClassCastException: class NativeArray$PrimImmutableArray⟦Tuple⟦ZZ32,String⟧,2⟧ cannot be cast to class ReadableArray1⟦ConcreteTuple⟦ZZ32,String⟧,0,2⟧': a class made from a tuple's run-time type names it `ConcreteTuple`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunTupleIndexedArrays.test`
- Notes now: fixed `3a681df65`; full text: history, R-1279
- The notes gained: fixed `3a681df65`; full text: history, R-1279; they lost: siblings: R-995, R-1149. The cast is in the `apply` of an `AbstractArrow⟦ReadableArray1⟦ConcreteTuple⟦ZZ32,String⟧,0,2⟧,ZZ32⟧`, called from `\|_\|` of a `DelegatedIndexed[\E,I\]` in `List`'s `fromImmutableArray` at `E = (ZZ32, String)`; the array's class names its element `Tuple⟦ZZ32,String⟧`, and the loader makes a tuple from an RTTI as `ConcreteTuple` (`runtimeSystem/InstantiatingClassloader....

## Row 1300, noted

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a generic dispatch that reads the static argument of an object extending a generic trait at a tuple or arrow type dies in the object's RTTI, 'IllegalMonitorStateException' in its `lazyInit`: `probe(h, p)` for `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)`
- Reproducer: `ProjectFortress/compiler_tests/XXXTupleStaticArgDispatchCompiled.test`
- Notes now: siblings: R-1158, R-1426. The first error: `CodeGen.generateTupleTypeReference` and `generateArrowTypeReference` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7586`, `:7605` at 79dc0a5472) name the factory's class `Tuple*2`, not `Tuple*2$RTTIc` (`Naming.stemClassToRTTIclass`, as `MethodInstantiater.rttiReference` writes it), so `instantiateTupleRTTI` dies, 'StringIndexOutOfBoundsException: Range [0, -1)'; R-1426 turns it into this. With both names so written in a scratch copy, the test passes. Also `seq(m)` of a matrix (`CompactFullRange2D`).
- The notes gained: R-1158, R-1426. The first error: `CodeGen.generateTupleTypeReference` and `generateArrowTypeReference` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7586`, `:7605` at 79dc0a5472) name the factory's class `Tuple*2`, not `Tuple*2$RTTIc` (`Naming.stemClassToRTTIclass`, as `MethodInstantiater.rttiReference` writes it), so `instantiateTupleRTTI` dies, 'StringIndexOutOfBoundsException: Range [0, -1)'; R-1426 turns it into this. With both names so written in a scratch copy, the test passes. Also `seq(m)` of a matrix (`CompactFullRange2D`).; they lost: R-1158. At 2212ddf1f, and on the base (dc5a8bd2c) through `old-fortress.sh` with `Holder[\(String, ZZ32)\]` and `Holder[\String -> ZZ32\]`: the run stops in `PairHolder$RTTIc.lazyInit`, called from the RTTI's `Holder__1` getter that the dispatch calls; walk answers 'generic'. With `Holder[\String\]` the same program runs. The `lazyInit` is written by `CodeGen` (`ProjectFortress/src/com/sun/fort...

## Row 1342, rewritten (claim, reproducer, notes)

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-BOUNDED. Class: design limit (library).
- Claim: the library's scalar extension between a `Vector` and a number answers the unsized `Array[\T,ZZ32\]` with the number first and for `MIN` and `MAX`, so to the compiled checker such a result loses its size: for `v: Vector[\RR64,3\]`, `zl: Vector[\RR64,3\] = one + v` is refused
- Claim at the base: the library's scalar extension between a `Vector` and a number answers the unsized `Array[\T,ZZ32\]`, so to the compiled checker a `Vector` plus a number loses its size: for `w = v + one` at `v: Vector[\RR64,3\]`, `z: Vector[\RR64,3\] = w` is refused
- Reproducer: ProjectFortress/one_library_tests/XXXSizedVectorNumberFirstMinMaxChecked.test
- Notes now: siblings: R-293, R-1161, R-1424. Fixed: the `Matrix` half (`one_library_tests/SizedScalarExtensionChecked`); `v + one` and `v - one`, functional methods of trait `Vector` since 670f24f305 (`Library/FortressLibrary.fsi:1790-1791`; `SizedScalarExtensionVectorChecked`). Walk refuses the number-first two as such methods beside `AdditiveGroup`'s `+` (R-1424). Both paths refuse `MIN` and `MAX` under a method condition `T extends StandardMin[\T\]` beside the unsized block's generic `MIN`, a condition on the trait's parameter being no bound (`tests/TraitConditionBesideGenericOperatorWalk`); top-level sized forms meet the positional rule, 'should correspond position by position'.
- The notes gained: R-1161, R-1424. Fixed: the `Matrix` half (`one_library_tests/SizedScalarExtensionChecked`); `v + one` and `v - one`, functional methods of trait `Vector` since 670f24f305 (`Library/FortressLibrary.fsi:1790-1791`; `SizedScalarExtensionVectorChecked`). Walk refuses the number-first two as such methods beside `AdditiveGroup`'s `+` (R-1424). Both paths refuse `MIN` and `MAX` under a method condition `T extends StandardMin[\T\]` beside the unsized block's generic `MIN`, a condition on the trait's parameter being no bound (`tests/TraitConditionBesideGenericOperatorWalk`); top-level sized forms meet the positional rule, 'should correspond position by position'.; they lost: R-1161. The `Matrix` half is fixed (`Library/FortressLibrary.fsi:2883-2890`; `one_library_tests/SizedScalarExtensionChecked`). The eight at a `Vector[\T,n\]` are refused by P-45's positional rule beside the unsized block's declaration of each name, 'should correspond position by position' (`nat n` against `I extends Index`; F-75). Way within the record: the eight as functional methods of trait...

## Row 1346, rewritten (claim, notes)

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED. Class: implementation gap (checker).
- Claim: the compiled checker reports a refused call whose argument is a call of an overloaded generic operator as 'I is not in the kind env' (or `T`) at a line of `FortressLibrary.fsi` or at 'Compiler internal generated.:0:0', at no line of the program, and then reports no other error of the declaration
- Claim at the base: the compiled checker reports a refused call inside a generic function as 'I is not in the kind env [s -> KindBinding(s,nat s)]' at a line of `FortressLibrary.fsi`, at no line of the program, and then reports no other error of the component
- Reproducer: explorations/run-c5/fable/probes/FableKindEnv.fss
- Notes now: siblings: R-1046, R-822. At 690f0eaa69, `typecheck FableKindEnv.fss` printed 'FortressLibrary.fsi:2492:10-24: I is not in the kind env [s -> KindBinding(s,nat s)][][]'. Also outside a generic function: with C4's vocabulary, `(a / 2.0) + a` for `a: Array[\RR64,ZZ32\]` gives 'FortressLibrary.fsi:1622:7-10: I is not in the kind env [][][]', `(1.0 a) + a` the same at 'Compiler internal generated.:0:0', and `a + a` the true refusal. It is a `CompilerBug` from `TypeAnalyzer.staticParam` (`TypeAnalyzer.scala:1124`); F-58's driver prints it as DECL-CRASH, which `sites.py` counts as no site.
- The notes gained: `typecheck FableKindEnv.fss` printed 'FortressLibrary.fsi:2492:10-24: I is not in the kind env [s -> KindBinding(s,nat s)][][]'. Also outside a generic function: with C4's vocabulary, `(a / 2.0) + a` for `a: Array[\RR64,ZZ32\]` gives 'FortressLibrary.fsi:1622:7-10: I is not in the kind env [][][]', `(1.0 a) + a` the same at 'Compiler internal generated.:0:0', and `a + a` the true refusal. It is a `CompilerBug` from `TypeAnalyzer.staticParam` (`TypeAnalyzer.scala:1124`); F-58's driver prints it as DECL-CRASH, which `sites.py` counts as no site.; they lost: `FORTRESS_LIBRARY=one bin/fortress typecheck FableKindEnv.fss` (ArrayAlgebra beside it) printed 'FortressLibrary.fsi:2492:10-24: I is not in the kind env [s -> KindBinding(s,nat s)][][]', 1 error. The probe's `θ[:] -= m / (√v + 1.0)` is refused by R-54; with `θ[:] -= 2.0 g` the checker names the site. Also seen with `T` at `:294`, `I` at `:1784`. Common: the refused call's argument is a call of...

## Row 1352, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: compiled against the one library, a list comprehension dies at its unwrapping: `<\|[\ZZ32\] x + y \| x <- seq(1#2), y <- seq(1#x) \|>`, 'CastError' at …
- Claim at the base: compiled against the one library, a list comprehension dies at its unwrapping: `<\|[\ZZ32\] x + y \| x <- seq(1#2), y <- seq(1#x) \|>`, 'CastError' at `upward`'s cast, since `CVSingleton(a: Any)` makes `Singleton[\Any\]` compiled where walk makes `Singleton[\ZZ32\]`; walk gives `<\|2, 3, 4\|>`
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryListComprehension.test`
- Notes now: fixed `8b04e7417`; promoted from XXXOneLibraryListComprehension; full text: history, R-1352
- The notes gained: fixed `8b04e7417`; promoted from XXXOneLibraryListComprehension; full text: history, R-1352; they lost: siblings: R-1278, R-825. `covariantCompr` (`Library/CovariantCollection.fss:154-156`) makes each element by the plain `CVSingleton(a: Any): AnyCovColl = Singleton(a)` (`:152`), whose `T` the checker fixes at `Any` (P-48); the join appends them by `APPCOV`, and the unwrapping's `upward(Empty[\T\], xs)` finds no arm at `T = ZZ32` for an `Append[\Any,Any,Any\]` and casts it to `CovariantCollection...

## Row 1354, noted

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path an object's own method beside a generic method that it inherits dies where a call reaches the inherited arm, 'IndexOutOfBoundsException' in the class loader: `Sm[\ZZ32\].distribute(Sm[\ZZ32\])`, `Red`'s `distribute[\K\]` beside `Sm`'s `distribute(r: Mx[\T\])`; walk gives `none`
- Reproducer: ProjectFortress/compiler_tests/XXXInheritedGenericBesidePlainMethod.test
- Notes now: siblings: R-495, R-21. The dispatch's inherited arm reads its closure table from `Red⟦T⟧$DefaultTraitMethods`, which the method dispatch's `generateClosureTableOwner` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2796` at 79dc0a5472) names at the receiver's static parameters, `Sm`'s `T`, where `Red` takes two, `Sm` extending `Red[\T, T\]`: the loader maps [R, L] onto [FZZ32], 'Index 1 out of bounds for length 1' (`runtimeSystem/InstantiatingClassloader.java:476`). Linked by `InheritedGenericBesidePlainMethodLink.test`.
- The notes gained: The dispatch's inherited arm reads its closure table from `Red⟦T⟧$DefaultTraitMethods`, which the method dispatch's `generateClosureTableOwner` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2796` at 79dc0a5472) names at the receiver's static parameters, `Sm`'s `T`, where `Red` takes two, `Sm` extending `Red[\T, T\]`: the loader maps [R, L] onto [FZZ32], 'Index 1 out of bounds for length 1' (`runtimeSystem/InstantiatingClassloader.java:476`).; they lost: 'Index 1 out of bounds for length 1' at `Useful.map`, from `readAndExpandGenericThing` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:476` at 44676da5ae), loading a class from the arm's closure `Sm⟦…⟧$distribute⟦…⟧`'s `the_function`; the cause not traced. A note of R-495 held it (`explorations/perf-probes/generic-distribute/REPORT.md`, section 7) until R-495'...

## Row 1356, noted

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: under walk and compiled under the one library, a `Matrix` at a program's own number type raises `CastError` at each operation that casts `map`'s result to `Matrix`, as the scalar `DOT` and `+`: `matrix[\Nm,2,2\](Nm(5)) + Nm(2)` for `value object Nm extends { Number, MultiplicativeRing[\Nm\] }`
- Reproducer: ProjectFortress/tests/XXXMatrixScalarOwnNumberType.fss
- Notes now: siblings: R-729, R-53, R-52, R-1342. Traced at 670f24f305: `map` and `ivmap` build by `replica`, `Array2`'s `__builtinFactory2` (`Library/FortressLibrary.fss:3015-3016`), which reaches `array2`'s `typecase` (`:3252-3263`), a plain array at `Nm`, where `matrix[\Nm,2,2\]()` is a `Matrix`; `Matrix`'s `+`, both `-`, `scale` and `pmul` (`:3135-3141`) and the sized eight (`:3317-3345`) cast it, `Vector`'s five (`:2804-2808`, `:2811-2813`) alike; its `+` and `-` with a number build by `tabulate` (`:2809-2810`). The repair reaches past the sized eight: eighteen sites built at `T` by `matrix()` or `vector()` and `tabulate`, a `replica` at the object's own element type, or the factories (R-729).
- The notes gained: Traced at 670f24f305: `map` and `ivmap` build by `replica`, `Array2`'s `__builtinFactory2` (`Library/FortressLibrary.fss:3015-3016`), which reaches `array2`'s `typecase` (`:3252-3263`), a plain array at `Nm`, where `matrix[\Nm,2,2\]()` is a `Matrix`; `Matrix`'s `+`, both `-`, `scale` and `pmul` (`:3135-3141`) and the sized eight (`:3317-3345`) cast it, `Vector`'s five (`:2804-2808`, `:2811-2813`) alike; its `+` and `-` with a number build by `tabulate` (`:2809-2810`). The repair reaches past the sized eight: eighteen sites built at `T` by `matrix()` or `vector()` and `tabulate`, a `replica` at the object's own element type, or the factories (R-729).; they lost: `map` builds by `replica`, which `array2` makes a plain array at an element type outside the eight number types (R-729), and `scale` and R-1342's sized `+`, `-`, `MIN` and `MAX` cast it to `Matrix` (`Library/FortressLibrary.fss:3137`, `:3313-3343` at 6485178651). At d503b733f2 `m DOT Nm(2)` raises already and `m + Nm(2)` answers a plain `Array2`; at 6485178651 both raise, `m + Nm(2)` at `:3315`...

## Row 1368, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a dotted call at a pair's elements on a generic trait that an object instantiates at the pair dies, 'NoSuchMethodError: … …
- Claim at the base: compiled, a dotted call at a pair's elements on a generic trait that an object instantiates at the pair dies, 'NoSuchMethodError: … Grid⟦Tuple⟦FZZ32,FZZ32⟧⟧.pick(FZZ32, FZZ32)', where the trait also declares the method at two parameters; walk runs the body at the pair
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait.test`
- Notes now: fixed `3a681df65`; promoted from XXXOneLibraryRunTupleElementsThroughGenericTrait; full text: history, R-1368
- The notes gained: fixed `3a681df65`; promoted from XXXOneLibraryRunTupleElementsThroughGenericTrait; full text: history, R-1368; they lost: siblings: R-1171, R-1056. `Grid[\J\] extends Getter[\J\]`, with `Getter`'s `pick(i: I)` and `Grid`'s `pick(i: ZZ32, s: String)`: `g.pick(1, 2)` names the method at the elements (`CodeGen.callTakesTupleBoxed` is false beside the two-parameter one), which the class loader writes in a class instantiated at the tuple, never in an interface (`runtimeSystem/Instantiater.java:109-165`), and which R-11...

## Row 1371, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: compiled against the one library, `array[\(ZZ32,String)\](m)` at a size `m` computed at run time dies, 'ClassCastException: … …
- Claim at the base: compiled against the one library, `array[\(ZZ32,String)\](m)` at a size `m` computed at run time dies, 'ClassCastException: … PrimitiveArray⟦ConcreteTuple⟦FZZ32,String⟧,3⟧ cannot be cast to … Array⟦Tuple⟦FZZ32,String⟧,…⟧'; walk makes and reads the array
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunOpenedSizeTupleElement.test`
- Notes now: fixed `3a681df65`; promoted from XXXOneLibraryRunOpenedSizeTupleElement; by R-1279's fix; full text: history, R-1371
- The notes gained: fixed `3a681df65`; promoted from XXXOneLibraryRunOpenedSizeTupleElement; by R-1279's fix; full text: history, R-1371; they lost: siblings: R-1173, R-1353. R-1173's fix instantiates `__arr1` when the call runs through `RTHelpers.loadClosureClass`, which names the instance by each descriptor's Java class (`RTTI.className`, `compiler/runtimeValues/RTTI.java:55-60`, at da4f875a0d): a tuple's descriptor names `ConcreteTuple⟦…⟧` where the code generator names the type `Tuple⟦…⟧`, so the array's class is not below `Array⟦Tuple⟦...

## Row 1377, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (tests).
- Claim: `tests/AnyListElementTypeWalk.fss:13` is ill-typed under the static rules, which walk does not check: `\|c\|` for `c = a \|\| <\|[\String\] "x"\|>`, …
- Claim at the base: `tests/AnyListElementTypeWalk.fss:13` is ill-typed under the static rules, which walk does not check: `\|c\|` for `c = a \|\| <\|[\String\] "x"\|>`, an `AnyList`, which declares no `\|_\|` and is opened only where its listed `List[\E\]` is expected, so the compiled checker refuses the program
- Reproducer: `ProjectFortress/tests/AnyListElementTypeWalk.fss`
- Notes now: fixed `8b04e7417`; full text: history, R-1377
- The notes gained: fixed `8b04e7417`; full text: history, R-1377; they lost: siblings: 1274. Step 7 of climb batch 39b's gate, one library, the program's one error: 'Could not check call to operator \|_\|' at `:13`, each declaration 'not applicable to an argument of type List.AnyList.'. `AnyList` declares only `\|\|` (`Library/List.fsi:57-60`), and a value of it is opened to `List[\E\]` only where that type is expected (`Specification/appendices/changes.tex:1714-1716`),...

## Row 1380, noted

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses the order on pairs whose elements at one position are numerals of two defaults: `(1,2) < (1,2.5)`, 'Could not check call to operator <', the pair order `[\A, B\]((A, B), (A, B))` not applicable to the pairs of numeral types; walk gives `true`
- Reproducer: `ProjectFortress/tests/TupleOrderMixedWalk.fss`
- Notes now: siblings: 1211, 1373. A type parameter that numerals alone fix takes the narrowest default that holds them all, `RR64` from 2 and 2.5; here they are elements of a pair at a tuple parameter, which the checker's meeting rule does not reach (not traced). Walk: `true` (`Library/FortressLibrary.fsi:2815`). Workaround: `2.0`. Likely the same cause, under the one library: `r.left.get = (0,0)` is refused, 'NaturalNumeral cannot be written …' (`one_library_tests/XXXPairOfNumeralsEqualsPair`); `(s, 1) = (t, 1)` for two `String`s compiles and dies, '… ZZ32 cannot be cast to … NaturalNumeral⟦1,10,1⟧' (`one_library_tests/XXXOneLibraryRunPairWithNumeralsEquality`).
- The notes gained: A type parameter that numerals alone fix takes the narrowest default that holds them all, `RR64` from 2 and 2.5; here they are elements of a pair at a tuple parameter, which the checker's meeting rule does not reach (not traced). Walk: `true` (`Library/FortressLibrary.fsi:2815`). Workaround: `2.0`. Likely the same cause, under the one library: `r.left.get = (0,0)` is refused, 'NaturalNumeral cannot be written …' (`one_library_tests/XXXPairOfNumeralsEqualsPair`); `(s, 1) = (t, 1)` for two `String`s compiles and dies, '… ZZ32 cannot be cast to … NaturalNumeral⟦1,10,1⟧' (`one_library_tests/XXXOneLibraryRunPairWithNumeralsEquality`).; they lost: Step 7 of climb batch 39b's gate, both libraries, at `:6` and `:7`. A type parameter that numerals alone fix takes the narrowest default that holds them all, `RR64` from 2 and 2.5; here they stand as elements of a pair at a tuple parameter, which the checker's meeting rule does not reach (not traced). Walk gives `true` (`Library/FortressLibrary.fsi:2815`). Workaround: write `2.0`. Likely the sa...

## Row 1383, closed as FIXED

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: against the one library, `SimpleMappedIndexed` (`Library/FortressLibrary.fss:4069`) has two getters `reverse`, `MappedGenerator`'s at …
- Claim at the base: against the one library, `SimpleMappedIndexed` (`Library/FortressLibrary.fss:4069`) has two getters `reverse`, `MappedGenerator`'s at `SimpleMappedGenerator[\E,F\]` (`:4053`) and `Indexed`'s at `Indexed[\F,I\]` (`:2235`), traits and return types neither below the other, none at their meet
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryMappedArrayReverse.test`
- Notes now: fixed `8b04e7417`; a defect in the declarations that no program observes; the test passed on the base too; full text: history, R-1383
- The notes gained: fixed `8b04e7417`; a defect in the declarations that no program observes; the test passed on the base too; full text: history, R-1383; they lost: siblings: R-1280, R-1073. Printed by rung D's probe of ties, with `typevars=true`, so `narrowingBridges` writes it no bridge, before or after the place order. No declaration fits the meet as the library stands, since `SimpleMappedGenerator` is an object type. The compiled checker accepts it, as two getters from sibling traits (R-1073's cause). `a.map[\ZZ32\](fn (x: ZZ32): ZZ32 => x + 1).reverse...

## Row 1387, closed as RETIRED (changed after the landing)

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, RETIRED. Class: —.
- Claim: under walk, a rank-3 array literal puts a row's elements on index 1 and its planes on index 2, the team's layout: `[1 2; 3 4;; 5 6; 7 8]` holds 5 at (0,0,1) and 3 at (1,0,0); not a defect
- Claim at the base: under walk, a rank-3 array literal puts its horizontal elements on index 1, not its last: `[1 2; 3 4;; 5 6; 7 8]` holds 5 at (0,0,1) and 3 at (1,0,0), where the last index horizontal gives 2 and 5
- Reproducer: `ProjectFortress/tests/array3test.fss`
- Notes now: Retired at the curator's answer of 2026-12-10 to review-queue item 539: the team's layout is the language's, index 0 the row, 1 along the row, 2 the plane, as Jan-Willem Maessen's literal in `array3test` (2007), `Array3.asString` (its printing of 2008) (`Library/FortressLibrary.fss:3368-3392`) and the team's `arrayTest2` and `BadBounds` have it. The triage of 2026-12-08 had read the specification's rank-2 example as putting a row's elements on the last index at every rank. Climb batch 40's run 2 withdraws `tests/XXXRankThreeLiteralOrderWalk.fss` and states the layout at rank 3 in the specification. The compiled path compiles no array literal (R-1245).
- The notes gained: Retired at the curator's answer of 2026-12-10 to review-queue item 539: the team's layout is the language's, index 0 the row, 1 along the row, 2 the plane, as Jan-Willem Maessen's literal in `array3test` (2007), `Array3.asString` (its printing of 2008) (`Library/FortressLibrary.fss:3368-3392`) and the team's `arrayTest2` and `BadBounds` have it. The triage of 2026-12-08 had read the specification's rank-2 example as putting a row's elements on the last index at every rank. Climb batch 40's run 2 withdraws `tests/XXXRankThreeLiteralOrderWalk.fss` and states the layout at rank 3 in the specification. The compiled path compiles no array literal (R-1245).; they lost: `LHSEvaluator.libraryArrayAt` (`interpreter/evaluator/LHSEvaluator.java:163-174` at 229ff3c188) swaps only the first two extents, and `IndexedArrayWrapper.put` and `get` (`interpreter/glue/IndexedArrayWrapper.java:49-87`) the first two indices. The team's library prints an `Array3` with index 1 horizontal (`Library/FortressLibrary.fss:3368-3392`), and the team's tests `array3test`, `arrayTest2`...

## Row 1388, closed as FIXED

- Section: 10. Strings, maps and printing. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (runtime).
- Claim: on the compiled path under the one library, the ilk of a string literal is `FlatString` and of a `QQ` value `Ratio`, the names of the objects that …
- Claim at the base: on the compiled path under the one library, the ilk of a string literal is `FlatString` and of a `QQ` value `Ratio`, the names of the objects that hold them, where the ilk is the trait's name, `String` and `QQ`, as walk now prints
- Reproducer: `ProjectFortress/one_library_tests/ObjectIlkAtTraitOneLibrary.test`
- Notes now: fixed `3a681df65`; promoted from XXXObjectIlkAtTraitOneLibrary; full text: history, R-1388
- The notes gained: fixed `3a681df65`; promoted from XXXObjectIlkAtTraitOneLibrary; full text: history, R-1388; they lost: The curator's decision: the ilk is the trait's name on both paths, and no object that holds a value of a trait of the language is a type a program prints. `stringOps.typeName` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/stringOps.java:97-107` at 229ff3c188) names the value's class, the one library's `FlatString` or `Ratio`; the compiler's prelude not run. Run: 'FAIL: J10/0:FlatString =...

## Row 1397, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (tests).
- Claim: `tests/ExportAlignedMembersWalk.fss:121` is ill-typed under the static rules, which walk does not check: `zz.generator` for `zz = …
- Claim at the base: `tests/ExportAlignedMembersWalk.fss:121` is ill-typed under the static rules, which walk does not check: `zz.generator` for `zz = "abc".zip[\Char\]("wxyz")` reads a getter that `zip`'s declared return type, `ZeroIndexed[\(Char, Char)\]`, does not provide, so the compiled checker refuses it
- Reproducer: `ProjectFortress/tests/ExportAlignedMembersWalk.fss`
- Notes now: fixed `8b04e7417`; full text: history, R-1397
- The notes gained: fixed `8b04e7417`; full text: history, R-1397; they lost: siblings: 1377. Step 7 of climb batch 39c's gate, one library: 'ZeroIndexed[\(Char, Char)\] has no getter called generator' at `:121`. `zip` is declared `zip[\F\](g: ZeroIndexed[\F\]): ZeroIndexed[\(E,F)\]` (`Library/FortressLibrary.fsi:1484`) and `generator` is `DelegatedIndexed`'s getter (`:1515`), which walk reaches on the run-time object, as the assertion's message says. Fix: generate the z...

## Row 1398, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (tests).
- Claim: `tests/StringPieces.fss` is ill-typed under the static rules at seven calls, which walk does not check: `first`, `second` (`:45-46`) and `javaSubstr` …
- Claim at the base: `tests/StringPieces.fss` is ill-typed under the static rules at seven calls, which walk does not check: `first`, `second` (`:45-46`) and `javaSubstr` (`:106`) read on a `String`, `flatConcat` of two `String`s (`:116-117`), and `shouldRaise` given a function that answers a value (`:104`, `:147`)
- Reproducer: `ProjectFortress/tests/StringPieces.fss`
- Notes now: fixed `8b04e7417`; full text: history, R-1398
- The notes gained: fixed `8b04e7417`; full text: history, R-1398; they lost: siblings: 1377, 1274. Step 7 of climb batch 39c's gate, one library, seven errors: 'String has no getter called first' (`:45`), 'No such method String.javaSubstr.' (`:106`), 'Could not check call to function flatConcat', '(FlatString.FlatString, FlatString.FlatString)->String is not applicable to an argument of type (String, String).' (`:116`), and for `shouldRaise` '... is not applicable to an...

## Row 1401, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: against the one library the compiled checker crashes on a `while` clause that binds, 'NoSuchElementException: last of empty list' (`Misc.scala:544`), …
- Claim at the base: against the one library the compiled checker crashes on a `while` clause that binds, 'NoSuchElementException: last of empty list' (`Misc.scala:544`), as `while i <- w.indexOf(' ') do ... end`, since the desugaring writes `while __whileCond(...) do end` with a `do` of no block; walk runs it
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryWhileClauseBinding.test`
- Notes now: fixed `d093e0bbe`; full text: history, R-1401
- The notes gained: fixed `d093e0bbe`; full text: history, R-1401; they lost: siblings: R-463. `ExprFactory.makeWhile(Span, Expr)` (`nodes_util/ExprFactory.java:1573-1577` at 5591d372a1) builds `makeDo(sp, Collections.<Block>emptyList())`, beside the team's comment 'empty Do may be naughty'; its callers are `PreTypeCheckDesugaringVisitor.forWhile` (`:360`) and `PreDisambiguationDesugaringVisitor` (`:413`); the checker's `SDo` case reads `fs.last` (`scala_src/typechecker/...

## Row 1402, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a generic object's own generic functional method dies at its call: `glue(a, b)` for `glue[\nat e\](self, b: Bx[\r,e\]): Bx[\p,e\]` in …
- Claim at the base: compiled, a generic object's own generic functional method dies at its call: `glue(a, b)` for `glue[\nat e\](self, b: Bx[\r,e\]): Bx[\p,e\]` in `object Bx[\nat p, nat r\]` gives 'NoSuchFieldError', and the same as `opr juxtaposition[\nat e\]` 'NoSuchMethodError'; walk prints 3
- Reproducer: `ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled.test`
- Notes now: fixed `e0d4ff0e5`; full text: history, R-1402
- The notes gained: fixed `e0d4ff0e5`; full text: history, R-1402; they lost: siblings: R-564, R-594, R-565. At 5591d372a1 with `FORTRESS_LIBRARY=one`: 'NoSuchFieldError: Class GenObjGenFn⟦$glue⟦4⟧⟧$…Bx⟦p,r⟧… does not have member field …Bx⟦2,3⟧…'; `GenObjGenOpr.fss` dies 'NoSuchMethodError … $juxtaposition⟦4⟧ … the_function(Bx⟦2,3⟧, Bx⟦3,4⟧)'. The closure's class keeps the object's `p` and `r` unfilled. The Fable C5's `Blocks⟦p,r,c⟧` product (`lib/ArrayAlgebra.fss:62`) m...

## Row 1419, closed as FIXED

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (tests).
- Claim: `tests/maybeTest.fss:38` and `tests/naturalsTest.fss:38` are ill-typed under the static rules, which walk does not check: `fail(x)` for `x: ZZ32`, in …
- Claim at the base: `tests/maybeTest.fss:38` and `tests/naturalsTest.fss:38` are ill-typed under the static rules, which walk does not check: `fail(x)` for `x: ZZ32`, in a `for` over `Nothing[\ZZ32\]`, passes a `ZZ32` where `fail` takes a `String`, so the compiled checker refuses the loop
- Reproducer: `ProjectFortress/tests/maybeTest.fss`
- Notes now: fixed `8b04e7417`; with naturalsTest.fss:38; the loop at maybeTest.fss:36 is R-747's; full text: history, R-1419
- The notes gained: fixed `8b04e7417`; with naturalsTest.fss:38; the loop at maybeTest.fss:36 is R-747's; full text: history, R-1419; they lost: siblings: 1274, 1397, 747. Step 7 of climb batch 39d's gate, one library, at `:36`: 'Could not check method invocation Nothing[\ZZ32\].loop', 'Could not check call to function fail', '[\T\]String->T is not applicable to an argument of type ZZ32.' (`fail[\T\](s:String):T`, `Library/FortressLibrary.fsi:37`). Walk never runs the line: a `Nothing` generates no element. The two files differ only in...

## Row 1420, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded function as a value that no call's arrow-typed parameter takes stops the code generator where its declarations differ in arity or one is generic or varargs: `f = gg` for `gg(x: ZZ32)` beside `gg(x: ZZ32, y: ZZ32)`, and `p: String -> () = println` (walk runs both)
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadedFnValueArities.test`
- Notes: siblings: R-448, R-1009. 'Can't compile an overloaded function as a value that no arrow type receives yet' by `CodeGen.overloadedValueArity` (`compiler/codegen/CodeGen.java:5183` at 5627679dd2): the closure is of one arrow type, the overloaded function at one number of arguments (`OverloadSet.getArrow`). A call's argument takes the declaration that its parameter's arrow type takes (`CodeGen.declarationReceivedAt`); a variable's declared type is not read, so `g: RR64 -> RR64 = sgn` beside `sgn[\nat n\](v: Vector[\RR64,n\])` is refused too (one library). On 206b7614a0 each crashed in `OverloadSet.join`. Workaround: bind a function expression, `f = fn (x: ZZ32): ZZ32 => gg(x)`.

## Row 1421, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded function as a value held in a local variable that a function expression captures, or in a top-level variable, dies at run time, 'Unable to read serialized data for Intersection??': `f = hh`, `c = fn (y: ZZ32): ZZ32 => f(y)` for `hh(x: ZZ32)` beside `hh(x: Any)` (walk runs it)
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadedFnValueCaptured.test`
- Notes: siblings: R-448, R-559. The variable's type is the name's intersection of arrows, for which no run-time class exists, as in R-559's routes; not traced to the field that names it. The top-level form, `ff = hh` and `ff(z)` in `run()`, dies the same way. A local variable called directly or passed at an arrow-typed parameter runs (`compiler_tests/OverloadedFnValue`). On 206b7614a0 both crashed the code generator in `OverloadSet.join`. Workaround: bind a function expression, `f = fn (y: ZZ32): ZZ32 => hh(y)`.

## Row 1422, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled, an overloaded function returned at a declared arrow type dies where its result is called, 'IncompatibleClassChangeError': `getH(): ZZ32 -> ZZ32 = hh` for `hh(x: ZZ32)` beside `hh(x: Any)`, then `getH()(z)` (walk prints 1)
- Reproducer: `ProjectFortress/compiler_tests/XXXOverloadedFnValueReturned.test`
- Notes: siblings: R-448. Where no call's parameter receives the name, its closure is the overloaded function at the arrow joined over its declarations, here `Any -> ZZ32` (`CodeGen.forFnRef`, `OverloadSet.getArrow`), and only a call through a local variable that holds it casts it (`compiler/codegen/CodeGen.java:9992-9998` at 5627679dd2); a return passes it on uncast: 'Class ...$\=hh{...}...Arrow⟦AnyType%Any,FZZ32⟧ does not implement the requested interface ...Arrow⟦FZZ32,FZZ32⟧'. On 206b7614a0 the compile crashed in `OverloadSet.join`. Workaround: return a function expression, `fn (x: ZZ32): ZZ32 => hh(x)`.

## Row 1423, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a call of a generic object's own generic functional method that writes the method's static argument stops, 'No matches for instantiation of overloaded function': `glue[\4\](a, b)` for `glue[\nat e\](self, b: Bx[\r,e\])` in `object Bx[\nat p, nat r\]`; compiled, it gives 3
- Reproducer: `ProjectFortress/tests/XXXGenericObjectFunctionalMethodStaticArgWalk.fss`
- Notes: siblings: R-1290, R-564. The written arguments instantiate the method's own static parameters (`overloading.tex:149-151`); walk's message lists the method at the object's and its own, `[\nat p,nat r,nat e\]`, 'OverloadedFunction with (4)' (`interpreter/evaluator/values/OverloadedFunction.java:3388`). A generic trait's method called so, `gen[\String\](p, 3, f)`, runs under walk (`tests/GenericTraitGenericFunctionalMethodWalk.fss`), and `glue(a, b)` runs. Workaround: leave the static argument to inference.

## Row 1424, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk's load check refuses a valid pair of two generic traits' functional methods: a trait's `opr +(other: T, self)` beside `AdditiveGroup`'s `opr +(self, other: T)`, where the trait excludes every multiplicative ring, 'at least one pair of parameters must have excluding types'; the checker accepts
- Reproducer: ProjectFortress/tests/XXXGenericTraitNumberFirstOperatorWalk.fss
- Notes: siblings: R-999, R-1221, R-1342. The pair excludes: a number `T` extends `AdditiveGroup[\T\]`, so the meet fixes `AdditiveGroup`'s parameter at `T`, and the second parameters, `T` and the trait, exclude. Walk reads on declared domains an own generic beside a generic trait's functional method only (`validOnDeclaredDomains`, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java`); two traits' methods keep the parameter-by-parameter refusal. `FORTRESS_LIBRARY=one fortress typecheck` reads no error at 670f24f305. It keeps `Vector`'s number-first `+` and `-` out of the library (R-1342).

## Row 1425, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a program's top-level function more specific than a library trait's functional method of its name loads, and a call runs the method: `opr +[\nat s\](a: Vector[\RR64,s\], x: RR64)` beside `Vector`'s `opr +(self, other: T)`, a static error; the compiled run takes the program's body
- Reproducer: ProjectFortress/tests/XXXProgramVectorPlusBesideLibraryMethodWalk.fss
- Notes: siblings: R-1385, R-918, R-342, R-237. Walk checks a program's declarations of a library operator name against the library's only where the program declares two or more of the name, and only on a cold cache; the same pair inside one component it refuses at load, on a cold cache (R-342). On the base, 206b7614a0, the same with `Vector`'s own `+` of two vectors beside a program's `opr +[\nat s\](a: Vector[\RR64,s\], b: Vector[\RR64,s\])`: walk 8.0, the library's, compiled 12.0, the program's. The checker accepts the program by R-918's cause. C5's vocabulary declared the number form until 670f24f305.

## Row 1426, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-BOUNDED. Class: implementation gap (codegen).
- Claim: on the compiled path an exception inside an RTTI's `lazyInit` reaches the program as 'IllegalMonitorStateException', its class and message lost: the handler's call of `InstantiatingClassloader.eep` loads a second class loader and throws with the monitor held
- Reproducer: none
- Notes: siblings: R-1300. The handler (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7235-7241` at 79dc0a5472) stores the exception in local 0 and calls `eep`; the instantiating class loader, which does not leave `InstantiatingClassloader` to the system loader (`runtimeSystem/InstantiatingClassloader.java:2969-2991`), loads it again, 'Second classloader detected!!' (`:124`). Run: R-1300's program, `bin/fortress run` with `-Xlog:exceptions=info`: 'StringIndexOutOfBoundsException … instantiateTupleRTTI', then 'Second classloader detected!!', then 'IllegalMonitorStateException'.

## Row 1427, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads a program's top-level operator over two arrays without sizes in their types beside the library's `AdditiveGroup` `+` or `MultiplicativeRing` `TIMES`, as `opr +[\I extends Index\](a: Array[\RR64,I\], b: Array[\RR64,I\])`, a pair the Meet Rule refuses and walk refuses inside one component
- Reproducer: `ProjectFortress/tests/XXXTopLevelArrayPlusBesideAdditiveGroupWalk.fss`
- Notes: siblings: R-918, R-1385. One type can extend both an array type without sizes and `AdditiveGroup[\X\]`, and no declaration covers their meet; a functional method and a function are judged by the Meet Rule for functions. With empty caches walk loads and runs the reproducer; with a copy of the group trait declared in the program it refuses, 'fails the Meet Rule: neither is found to be more specific than the other or to exclude it'. C4's vocabulary's `×` over two such arrays, beside `TIMES`, is such a pair (`explorations/run-c4/src/FlatArrays.fss:25`).

## Row 1428, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a function expression whose parameter has no written type applied where it stands, as `(fn x => x + 1)(3)`, 'Could not determine all parameter types of function expression.', since it types such a parameter only from an expected arrow type; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/XXXFunctionExpressionAppliedWhereItStands.test`
- Notes: siblings: R-405, R-1199. The `SFnExpr` case (`scala_src/typechecker/impls/Functionals.scala:2255-2269` at 206b7614a0) takes parameter types from `expected` only. The APL program's grammar writes each binding statement so, `(fn (a, b) => (r))((e))` (`explorations/apl/mg/AplMgSyntax.fsi:77-107`): F-58's command reports it once in `MicroGptApl`'s `step` and once in `adam`, at `AplMgSyntax.fsi:1:2`, and the checker reads nothing more of either.

## Row 1429, opened

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: walk loads a number-by-array product at `RR64`, `opr SCALE[\I extends Index\](s: RR64, a: Array[\RR64,I\])`, beside one generic in the element type over vectors, `opr SCALE[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](s: T, v: Vector[\T,n\])`, which the Meet Rule and the checker refuse
- Reproducer: `ProjectFortress/tests/XXXNumberTimesArrayBesideGenericVectorWalk.fss`
- Notes: siblings: R-788, R-1392. The two overlap at `(RR64, Vector[\RR64,n\])`, neither more specific, no declaration at the meet. With empty caches walk loads and runs the reproducer; the checker: 'Invalid overloading of SCALE'. Walk refuses the two-array shape, `(Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])` beside `[\T, nat n\](Vector[\T,n\], Vector[\T,n\])`, 'fails the Meet Rule'. Mechanism not traced: perhaps the object `RR64` read as excluding the parameter `T` (`interpreter/evaluator/types/FType.java`, `excludesOtherSimply`), as in R-788.

## Row 1430, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `AnyList`'s `\|\|` of two lists of different element types dies at run time, 'NoClassDefFoundError: E#160$RTTIc': `a \|\| <\|[\String\] "x"\|>` for `a = <\|[\ZZ32\] 1, 2\|>`; walk answers a list of the three elements
- Reproducer: `ProjectFortress/tests/AnyListElementTypeWalk.fss`
- Notes: siblings: R-867, R-1274. Step 7 of climb batch 40's gate, one library, at `:11`: the program compiles, and its run dies in the static initializer of the arrow class of the instance of `app` that `AnyList`'s `opr \|\|(self, f:AnyList): AnyList = app(self,f)` calls (`Library/List.fss:88`, `app` at `:91`), whose name holds the `where`-clause variables `E#160` and `E#161` of `AnyList comprises { List[\E\] } where [\E\]` (`:86-87`) and their union; no RTTI class of such a variable exists. Not traced further. Workaround: concatenate two lists of one element type, by `List`'s own `\|\|` (`:121`).

## Row 1431, opened

- Section: 3. Traits, objects and components. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/CovariantCollectionArmsWalk.fss:88` is ill-typed under the static rules, which walk does not check: `ms[1][3,2]` reads a list comprehension that writes no static argument and has no declared type, typed `List[\Any\]`, so the compiled checker refuses it, 'No such method Any._[_]'
- Reproducer: `ProjectFortress/tests/CovariantCollectionArmsWalk.fss`
- Notes: siblings: R-96, R-1274. Step 7 of climb batch 40's gate, one library, the one error; `ms = <\| (if i = 0 then m23 else m43 end) \| i <- 0#2 \|>`. By the curator's decision a type parameter that the arguments do not fix takes its bound, never the union of their types, and the operator `BIG <\|[\T\]\|>` (`Library/List.fsi:114`) takes no argument, so `T` is `Any`; `<\| m23 \| i <- 0#2 \|>` alone is refused the same way (the review's probe, `FORTRESS_LIBRARY=one fortress typecheck`). Walk instantiates it at its elements' join. Fix: respell `:88` through a `typecase` on `ms[1]` at `Matrix[\RR64,4,3\]`, the comprehension left unwritten, as R-96's case needs.

## Row 1432, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: CONTESTED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a call that leaves unfixed a type parameter whose bound names itself, `emptyOf()` for `emptyOf[\T extends SelfBound[\T\]\](): List[\T\]`, 'is not applicable to an argument of type ()', where walk leaves the parameter open and runs the call
- Reproducer: `ProjectFortress/tests/OpenParameterListComprehensionWalk.fss`
- Notes: siblings: R-663, R-825. Step 7 of climb batch 40's gate, one library, at `:14`. Unsettled: the text gives a type parameter that nothing fixes the intersection of its upper bounds, here `SelfBound[\T\]`, which names `T`, so no closed type is that instance. Read so, the call must write its argument, as the checker asks; read as an instance that every value passes, it runs, as the chapter's box on the interpreter says walk does. The curator's decision that inference never gives the empty type rules out `Bottom`, not an open instance; the sentence of `components/source-code.tex`, "Import Statements", does not bear: one component, no overloading. Workaround: `emptyOf[\Leaf\]()`.
