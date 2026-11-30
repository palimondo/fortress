<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 44f8a2e30..42f5d2a91 added, changed or removed (the batch 37, landed at 5e0ff14a7, and the landing's own steps to 42f5d2a91), written by evidence.py. -->

# The entries that the range changed

- The batch, 44f8a2e30..5e0ff14a7: 39 entries: F-39, F-44, F-53, F-82, F-83, F-106, F-129, F-152, F-180, F-225, F-240, F-264, F-268, F-276, F-279, F-282, F-285, F-286, F-287, F-288, F-294, F-297, F-301, F-303, F-307, F-315, F-321, F-330, F-356, F-369, F-374, F-380, F-399, F-403, F-412, F-413, F-414, F-415, F-416
- After the landing, 5e0ff14a7..42f5d2a91: 0 entries
- Now over 600 characters: 39 of 39: F-39, F-44, F-53, F-82, F-83, F-106, F-129, F-152, F-180, F-225, F-240, F-264, F-268, F-276, F-279, F-282, F-285, F-286, F-287, F-288, F-294, F-297, F-301, F-303, F-307, F-315, F-321, F-330, F-356, F-369, F-374, F-380, F-399, F-403, F-412, F-413, F-414, F-415, F-416

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-39, changed

- Size: at the base 1365 characters; at the landing 1219 characters; now 1219 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-39 **An operator static argument is a name substituted when the declaration is instantiated, on both paths and by the specification; no code reads it at run time.** An operator static parameter is declared `opr`, as in `object Op[\opr ODOT\]() end`. The specification and walk substitute the operator's name into the declaring trait's or object's methods. The compiled path carries it in the name of the instantiation's class; the operator has no descriptor, where a type or a size has one (P-41). No live declaration of the one library has an `opr` static parameter: `FortressLibrary`'s two, in `embiggen` and `Monoid`, are inside comments. In `tests/`, `compiler_tests/` and `other_compiler_tests/`, nine test files declare one. Compiled, `Op[\+\]()` dies with `NoSuchMethodError` on `Op❮+❯$RTTIc.factory()`, the factory of the instance's descriptor class, where walk prints `Op[\+\]` (row 366, open; its expected failure is `compiler_tests/XXXOprParamRungS`). A three-line change to `MethodInstantiater`, measured but not landed, fixes row 366's program run as a probe, `compile-ladder/rung-default-rendering/probes/skeptic/SkOprParam.fss`; the gated `XXXOprParamRungS` was not run with it (`perf-probes/nat/size-probes.md` section 5). Detail: `perf-probes/nat/opr-kind-history.md` sections 2 (the specification and both paths) and 3 (no reader at run time).

Now:

- F-39 **An operator static argument is a name substituted when the declaration is instantiated, on both paths and by the specification; no code reads it at run time.** An operator static parameter is declared `opr`, as in `object Op[\opr ODOT\]() end`. The specification and walk substitute the operator's name into the declaring trait's or object's methods. The compiled path carries it in the name of the instantiation's class; the operator has no descriptor, where a type or a size has one (P-41). No live declaration of the one library has an `opr` static parameter: `FortressLibrary`'s two, in `embiggen` and `Monoid`, are inside comments. In `tests/`, `compiler_tests/` and `other_compiler_tests/`, nine test files declare one. Compiled, `Op[\+\]()` prints `Op[\+\]`, as walk does: where no static argument is left after the opr ones, `MethodInstantiater.rttiReference` reads the RTTI class's singleton (`compiler_tests/OprParamOnlyObjectCompiled`). Walk dies on an object whose opr names its own operator method, which the compiled path runs (row 1157, `tests/XXXOprParamMethodWalk.fss`). Detail: `perf-probes/nat/opr-kind-history.md` sections 2 (the specification and both paths) and 3 (no reader at run time).

History blocks of the range:

- Written by the gather: 2026-11-30 01:59Z · rewritten · from `explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why" · by climb batch 37 gather: rung G's record.md, "FACTS sentences made false" (cites [S1])

## F-44, changed

- Size: at the base 1832 characters; at the landing 1832 characters; now 1832 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-44 **The compiled checker enforces the multiple instantiation exclusion rule and relies on it, and the one library meets the rule.** The rule: no type extends two different instantiations of one generic trait. The checker's Return Type Rule relies on it: with the rule relaxed alone, a program passes the checker and dies with `IncompatibleClassChangeError` (`OverloadingOracle.scala:81-105`; the probe `ProbeMIEPick`). The team's JVM type mapping relies on it too: no closure of extends lists names one generic at two static arguments, so the class that template expansion makes for an instantiation carries the type relations over as Java ones (`Papers/Implementation/TypeMapping.tex:125`, read). F-48 gives the kinds of static argument that the rule compares. Walk applies no instantiation exclusion: it accepts a type that extends two instantiations, and its overloading check does not count them as excluding (row 416; the review's section 3). P-43 keeps the rule. Besides the flat number tower of P-43, the library meets it by three changes of `952892a00`: `TotalComparison` extends `Comparison` and `StandardMinMax[\TotalComparison\]`, no longer `StandardTotalOrder[\TotalComparison\]`; `AnyMaybe` extends `AnyUniqueItem` alone, no longer `Equality[\AnyMaybe\]` beside it; and `andCondCombine` chooses `andRelCond` by a `typecase`, in place of a second `ANDCOND`. So under walk, a program's `p1 ANDCOND p2` of two relational predicates, conditions built from a relation over a generator, which `filter` fuses, is no longer itself a relational predicate (row 458). The distance holds no exclusion error (F-53). Detail: `reviews/multiple-instantiation-exclusion.md` sections 1 to 3; `Library/FortressLibrary.fsi:123-125` (`TotalComparison`), `:1055` (`AnyMaybe`); `Library/FortressLibrary.fss:5172-5180` (`andCondCombine`).

Now:

- F-44 **The compiled checker enforces the multiple instantiation exclusion rule and relies on it, and the one library meets the rule.** The rule: no type extends two different instantiations of one generic trait. The checker's Return Type Rule relies on it: with the rule relaxed alone, a program passes the checker and dies with `IncompatibleClassChangeError` (`OverloadingOracle.scala:81-105`; the probe `ProbeMIEPick`). The team's JVM type mapping relies on it too: no closure of extends lists names one generic at two static arguments, so the class that template expansion makes for an instantiation carries the type relations over as Java ones (`Papers/Implementation/TypeMapping.tex:125`, read). F-48 gives the kinds of static argument that the rule compares. Walk applies no instantiation exclusion: it accepts a type that extends two instantiations, and its overloading check does not count them as excluding (row 416; the review's section 3). P-43 keeps the rule. Besides the flat number tower of P-43, the library meets it by three changes of `952892a00`: `TotalComparison` extends `Comparison` and `StandardMinMax[\TotalComparison\]`, no longer `StandardTotalOrder[\TotalComparison\]`; `AnyMaybe` extends `AnyUniqueItem` alone, no longer `Equality[\AnyMaybe\]` beside it; and `andCondCombine` chooses `andRelCond` by a `typecase`, in place of a second `ANDCOND`. So under walk, a program's `p1 ANDCOND p2` of two relational predicates, conditions built from a relation over a generator, which `filter` fuses, is no longer itself a relational predicate (row 458). The distance holds no exclusion error (F-53). Detail: `reviews/multiple-instantiation-exclusion.md` sections 1 to 3; `Library/FortressLibrary.fsi:123-125` (`TotalComparison`), `:1055` (`AnyMaybe`); `Library/FortressLibrary.fss:5175-5183` (`andCondCombine`).

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

## F-53, changed

- Size: at the base 1377 characters; at the landing 1376 characters; now 1376 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 36b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported, and classes the errors by root cause (F-54). At that gate it checks `value object Char` to its end, with no crash (F-334). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage; the component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and nothing crashes (F-233). A rise in either is reported and turns no gate red on its own; the count stage can still turn the gate red on the faults that F-66 names, such as a crash that no rung listed (P-39). A rung measured by either takes the last landed gate's tables as its starting values: that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv`, which holds the last landed gate's sites, none now (the `coordinator` skill's `references/batch.md`, "The checker count and the distance").

Now:

- F-53 **At the last landed gate, climb batch 37's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported, and classes the errors by root cause (F-54). At that gate it checks `value object Char` to its end, with no crash (F-334). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage; the component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and nothing crashes (F-233). A rise in either is reported and turns no gate red on its own; the count stage can still turn the gate red on the faults that F-66 names, such as a crash that no rung listed (P-39). A rung measured by either takes the last landed gate's tables as its starting values: that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv`, which holds the last landed gate's sites, none now (the `coordinator` skill's `references/batch.md`, "The checker count and the distance").

History blocks of the range:

- Written by the commit stage: 2026-11-30 03:31Z · rewritten · by climb batch 37 commit stage: the last landed gate is climb batch 37's: compile-ladder/climb-batch-37/gate/distance.txt, its #total 0 and #crash none lines, and checker-count.txt, its #total 0 and #crash none lines

Report sections that the entry cites: [S2] `references/batch.md`, "The checker count and the distance".

## F-82, changed

- Size: at the base 1010 characters; at the landing 909 characters; now 909 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-82 **In the interpreter's library, the range types declare a method on the meet for each of their Meet Rule pairs that the compiled checker checks, and their declared types match what their bodies answer.** Among the meets are `CAP` at each rank, a range's number of dimensions (F-89 holds the ranks' kinds), and `FullRange`'s abstract `IN`, so a numeral `IN` a `#` or `:` range type-checks (row 580, fixed). The pairs of `Indexed`'s three subscripts have no meet in the ranges and need none since the index bound (F-278). Open library bug (row 603): the full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, which is no `MappedGenerator`, so its `reverse` is `Indexed`'s. The elements and their order are right, but the string differs: `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `SimpleReversedIndexed(mapped(seq(1,3,5,7)))`, not `mapped(7,5,3,1)`. `tests/RangeDeclarations.fss` pins that string, and gates the meets. Detail: `compile-ladder/rung-range-meets/REPORT.md` section 1.

Now:

- F-82 **In the interpreter's library, the range types declare a method on the meet for each of their Meet Rule pairs that the compiled checker checks, and their declared types match what their bodies answer.** Among the meets are `CAP` at each rank, a range's number of dimensions (F-89 holds the ranks' kinds), and `FullRange`'s abstract `IN`, so a numeral `IN` a `#` or `:` range type-checks (row 580, fixed). The pairs of `Indexed`'s three subscripts have no meet in the ranges and need none since the index bound (F-278). The full sequential ranges' `map` answers a `SimpleMappedSeqIndexed`, which is no `MappedGenerator` and declares its own `reverse`, a `SimpleMappedIndexed` over the range's reverse: `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `mapped(7,5,3,1)`. `tests/RangeDeclarations.fss` asserts it, and gates the meets. Detail: `compile-ladder/rung-range-meets/REPORT.md` section 1.

History blocks of the range:

- Written by the gather: 2026-11-30 02:01Z · rewritten · from `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md`, "1. What changed, row by row" · by climb batch 37 gather: rung A's record.md, FACTS (cites [S3])

## F-83, changed

- Size: at the base 1375 characters; at the landing 1353 characters; now 1353 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-83 **In the interpreter's library, the string components `String.fss` and `FlatString.fss` hold no site of the distance, the compiled checker's errors in that library (F-53), and the rung's repairs of their refused declarations are in forms that the library already uses.** The trait `String` is declared in `FortressLibrary`, not in `String.fss`, which holds string objects and traits such as `CatString` and `SubString`. `String`'s api writes `abstract` on the members its component's trait leaves without a body or does not declare, and its `excludes` clause is the component's (F-286), so `String` has no entry in the `FortressLibrary` export error. `FlatString`'s api declares its component's header, `extends { String, DelegatedIndexed[\Char, ZZ32\] }`, and no `opr ||(a:FlatString, self)` (F-259). Open library bugs: `FlatString.rangeContains` finds only the first occurrence of the character, and so does `CatString`'s, through its flat halves (row 607). An implicit strided subscript `[:b:c]` is completed from the axis's right end, not from its left as `l:b:c`: `"abcdef"[:3:2]` is `bd`, not `ac` (row 609; the expected failure `tests/XXXSubscriptImplicitStridedRange.fss` holds the specification's answer). Gated by `tests/StringPieces.fss`, which pins row 607's two wrong `false` answers. Detail: `compile-ladder/rung-string-slips/REPORT.md` sections 4 and 8.

Now:

- F-83 **In the interpreter's library, the string components `String.fss` and `FlatString.fss` hold no site of the distance, the compiled checker's errors in that library (F-53), and the rung's repairs of their refused declarations are in forms that the library already uses.** The trait `String` is declared in `FortressLibrary`, not in `String.fss`, which holds string objects and traits such as `CatString` and `SubString`. `String`'s api writes `abstract` on the members its component's trait leaves without a body or does not declare, and its `excludes` clause is the component's (F-286), so `String` has no entry in the `FortressLibrary` export error. `FlatString`'s api declares its component's header, `extends { String, DelegatedIndexed[\Char, ZZ32\] }`, and no `opr ||(a:FlatString, self)` (F-259). `FlatString.rangeContains` finds the character at any index of the range, and so does `CatString`'s, through its flat halves. Open library bug: an implicit strided subscript `[:b:c]` is completed from the axis's right end, not from its left as `l:b:c`: `"abcdef"[:3:2]` is `bd`, not `ac` (row 609; the expected failure `tests/XXXSubscriptImplicitStridedRange.fss` holds the specification's answer). Gated by `tests/StringPieces.fss`, which asserts the three `true` answers. Detail: `compile-ladder/rung-string-slips/REPORT.md` sections 4 and 8.

History blocks of the range:

- Written by the gather: 2026-11-30 02:01Z · rewritten · from `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md`, "1. What changed, row by row" · by climb batch 37 gather: rung A's record.md, FACTS (cites [S3])

## F-106, changed

- Size: at the base 1047 characters; at the landing 1237 characters; now 1237 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-106 **The native-wrapper generator wraps every method, static or instance, of a class that `import java` names, private ones too, but skips constructors, static initializers and every method with a Java `byte`, `short` or array type in its parameters or result. A wrapped method with a type that has no Fortress counterpart makes the generator refuse the whole import.** The generator writes the compiled path's Fortress wrappers for such a class. So a method of a `com.sun.fortress.nativeHelpers` class that a library component names in `import java` needs a signature that maps to Fortress, private or not, unless the generator skips it. A class that no `import java` names is not bound by this: `systemHelper.setFinalStatic(Field, Object)` does not map. Gap-ledger row 368 records the refusal. Evidence: observed when a private helper with a `Class<?>` parameter broke the rebuild (`compile-ladder/rung-default-rendering/REPORT.md`, "The repair round"); the skips read in `FortressMethodAdapter.visitMethod` and `SignatureParser.unsayable`.

Now:

- F-106 **The native-wrapper generator wraps every public, protected and package method, static or instance, of a class that `import java` names, but skips private methods, constructors, static initializers and every method with a Java `byte`, `short` or array type in its parameters or result. A wrapped method with a type that has no Fortress counterpart makes the generator refuse the whole import.** The generator writes the compiled path's Fortress wrappers for such a class. So a method of a `com.sun.fortress.nativeHelpers` class that a library component names in `import java` needs a signature that maps to Fortress unless it is private or the generator skips it. A class that no `import java` names is not bound by this: `systemHelper.setFinalStatic(Field, Object)` does not map. Gap-ledger row 368 records the refusal for a public method (`compiler_tests/NativeHelperPrivateUnmappedCompiled` for a private one). Evidence: observed when a private helper with a `Class<?>` parameter broke the rebuild (`compile-ladder/rung-default-rendering/REPORT.md`, "The repair round"), before `FortressMethodAdapter.visitMethod` skipped private methods; the skips read in `FortressMethodAdapter.visitMethod` and `SignatureParser.unsayable`.

History blocks of the range:

- Written by the gather: 2026-11-30 01:59Z · rewritten · from `explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why" · by climb batch 37 gather: rung G's record.md, "FACTS sentences made false" (cites [S1])

Report sections that the entry cites: [S4] `compile-ladder/rung-default-rendering/REPORT.md`, "The repair round".

## F-129, changed

- Size: at the base 1506 characters; at the landing 1522 characters; now 1522 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-129 **A size is carried at run time as a descriptor from `RTTIsize.of`, and a program whose sizes are known at compile time loads, dispatches and runs compiled, apart from the open cases below.** It builds P-41. Each size value, such as the 3 of `Vec[\3\]`, has one descriptor; in a run-time subtype test, it is a supertype only of an equal size. A size read as a value is a `ZZ32` that the class loader writes in: `FZZ32.make` of an `int`, or, beyond 31 bits, `FZZ32.makeSize` of its digits, a `java.lang.Error` at run time that no `catch` sees (row 962; `runtimeSystem/MethodInstantiater.java:225-237`, by reading). Closures and tasks capture a size as a free static parameter (F-135). A size made from a number known only at run time does not run compiled: `tests/NatReflectTest.fss` stops at load (row 307). Gated by `compiler_tests/NatRt*`. Also open on the compiled path: a `ZZ32Vector` passed to a generic constructor fails at load (row 408); a dispatched overload arm whose static parameter has a concrete generic bound stops the compile in its sized form and dies at load in its type form (row 413); an object that extends two instantiations of one trait, one at a static parameter, passes the checker and dies at load (row 414). Row 416 is walk's defect: walk refuses at load `g(b: Tg[\3\])` beside `g(b: Tg[\4\])`, which the compiled run dispatches, since walk's overloading check applies no exclusion of instantiations. Detail: `compile-ladder/rung-size-runtime/REPORT.md` sections 1 and 9.

Now:

- F-129 **A size is carried at run time as a descriptor from `RTTIsize.of`, and a program whose sizes are known at compile time loads, dispatches and runs compiled, apart from the open cases below.** It builds P-41. Each size value, such as the 3 of `Vec[\3\]`, has one descriptor; in a run-time subtype test, it is a supertype only of an equal size. A size read as a value is a `ZZ32` that the class loader writes in: `FZZ32.make` of an `int`, or, beyond 31 bits, `FZZ32.makeSize` of its digits, a `java.lang.Error` at run time that no `catch` sees (row 962; `runtimeSystem/MethodInstantiater.java:231-243`, by reading). Closures and tasks capture a size as a free static parameter (F-135). A size made from a number known only at run time does not run compiled: `tests/NatReflectTest.fss` stops at load (row 307). Gated by `compiler_tests/NatRt*`. A dispatched overload arm whose static parameter has a concrete generic bound, sized or a type instance, dispatches compiled (`compiler_tests/NatBoundDisp`, `TypeBoundDisp`). Also open on the compiled path: a `ZZ32Vector` passed to a generic constructor fails at load (row 408); an object that extends two instantiations of one trait, one at a static parameter, passes the checker and dies at load (row 414). Row 416 is walk's defect: walk refuses at load `g(b: Tg[\3\])` beside `g(b: Tg[\4\])`, which the compiled run dispatches, since walk's overloading check applies no exclusion of instantiations. Detail: `compile-ladder/rung-size-runtime/REPORT.md` sections 1 and 9.

History blocks of the range:

- Written by the gather: 2026-11-30 01:59Z · rewritten · from `explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why" · by climb batch 37 gather: rung G's record.md, "FACTS sentences made false" (cites [S1])
- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

## F-152, changed

- Size: at the base 594 characters; at the landing 649 characters; now 649 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-152 **`Vector` and `Matrix` are the only array traits with an algebra, `AdditiveGroup`, and their element must be a `Number`.** They inherit `+`, `-`, unary `-` and `zero`, and nothing from another algebraic trait. `Array3` has no algebra (row 292). `×` reaches no array, by design: juxtaposition is the inner product (rows 109, 293). Walk accepts, unchecked, a carrier that extends both `Matrix` and `MultiplicativeRing`, and its `+` then fails (row 371). The specification's `T^n` denotes these traits (row 24), and neither path takes it. Detail: `reviews/array-design-ways.md` section 2.

Now:

- F-152 **`Vector` and `Matrix` are the only array traits with an algebra, `AdditiveGroup`, and their element must be a `Number`.** They inherit `+`, `-`, unary `-` and `zero`, and nothing from another algebraic trait. `Array3` has no algebra (row 292). `×` reaches no array, by design: juxtaposition is the inner product (row 293); the elementwise product is `pmul`, on `Vector` and `Matrix`. Walk accepts, unchecked, a carrier that extends both `Matrix` and `MultiplicativeRing`, and its `+` then fails (row 371). The specification's `T^n` denotes these traits (row 24), and neither path takes it. Detail: `reviews/array-design-ways.md` section 2.

History blocks of the range:

- Written by the gather: 2026-11-30 02:01Z · rewritten · from `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md`, "1. What changed, row by row" · by climb batch 37 gather: rung A's record.md, FACTS (cites [S3])

## F-180, changed

- Size: at the base 2337 characters; at the landing 2337 characters; now 2337 characters, over 600.
- Section now: "The territory map".

At the base:

- F-180 **`import java` is wired on walk through `ForeignComponentWrapper` and `ClosureMaker`, but four gaps stop it and no test uses it.** In a probe, six small Java patches closed the five gaps the tree then had, two of them for gap 4. A component with two declarations bound through `import java` then printed on walk what the compiled path prints. Gap 1, the type table, is closed on the tree: in walk's world the three-argument `NamingCzar.fortressTypeForForeignJavaType`, which walk's repository reaches for a written `import java` (`repository/GraphRepository.java:957`), reads a Java type as the one library's (`compiler/NamingCzar.java:367-370`; F-298), so a component with one such import now stops at gap 3, 'Non-top-level reference to imported …' (row 845). P-58 chose another way: a `builtinPrimitive("…")` body whose string names a static Java method in `nativeHelpers/`. Its compiled half is built, the rewrite of such a body into a call before the type checker (F-298); so is walk's half, a loader of such a method beside the glue classes (F-299). Two findings bear on any binding that both paths share. First, a helper raises a Fortress exception by naming a class of the compiled prelude, such as `fortress.CompilerBuiltin$IntegerOverflow`. Walk has no such class: its loader of a `builtinPrimitive` helper translates the raise into the library's exception (F-299), but through a written `import java` walk ends the run with a `FortressImplementationError`, unless the probe's patch for gap 5 (`gap5-helper-raise.patch`) translates the raise. Second, by reading, a helper whose parameters or results are compiled-path classes, such as `FZZ32Vector`, cannot take walk's values. The probe's closure converts only Java's numbers, booleans, strings and `BigInteger`, and the helper classes had 50 such parameters or results when read once with `javap`, before `nativeHelpers/simpleIntLiteralArith.java` was deleted; walk's loader refuses at load a binding whose declared type no Java type carries (F-299). Detail: `perf-probes/prelude/natives-shape.md` section 1 (the gaps and walk's half); `perf-probes/prelude/natives-binding-probe.md` section 1 (the compiled half; its section 2 measures the `import java` form, which P-58 did not take); `compile-ladder/rung-natives-compiled/SKEPTIC.md`, "My programs, old against new".

Now:

- F-180 **`import java` is wired on walk through `ForeignComponentWrapper` and `ClosureMaker`, but four gaps stop it and no test uses it.** In a probe, six small Java patches closed the five gaps the tree then had, two of them for gap 4. A component with two declarations bound through `import java` then printed on walk what the compiled path prints. Gap 1, the type table, is closed on the tree: in walk's world the three-argument `NamingCzar.fortressTypeForForeignJavaType`, which walk's repository reaches for a written `import java` (`repository/GraphRepository.java:957`), reads a Java type as the one library's (`compiler/NamingCzar.java:368-371`; F-298), so a component with one such import now stops at gap 3, 'Non-top-level reference to imported …' (row 845). P-58 chose another way: a `builtinPrimitive("…")` body whose string names a static Java method in `nativeHelpers/`. Its compiled half is built, the rewrite of such a body into a call before the type checker (F-298); so is walk's half, a loader of such a method beside the glue classes (F-299). Two findings bear on any binding that both paths share. First, a helper raises a Fortress exception by naming a class of the compiled prelude, such as `fortress.CompilerBuiltin$IntegerOverflow`. Walk has no such class: its loader of a `builtinPrimitive` helper translates the raise into the library's exception (F-299), but through a written `import java` walk ends the run with a `FortressImplementationError`, unless the probe's patch for gap 5 (`gap5-helper-raise.patch`) translates the raise. Second, by reading, a helper whose parameters or results are compiled-path classes, such as `FZZ32Vector`, cannot take walk's values. The probe's closure converts only Java's numbers, booleans, strings and `BigInteger`, and the helper classes had 50 such parameters or results when read once with `javap`, before `nativeHelpers/simpleIntLiteralArith.java` was deleted; walk's loader refuses at load a binding whose declared type no Java type carries (F-299). Detail: `perf-probes/prelude/natives-shape.md` section 1 (the gaps and walk's half); `perf-probes/prelude/natives-binding-probe.md` section 1 (the compiled half; its section 2 measures the `import java` form, which P-58 did not take); `compile-ladder/rung-natives-compiled/SKEPTIC.md`, "My programs, old against new".

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

Report sections that the entry cites: [S5] `compile-ladder/rung-natives-compiled/SKEPTIC.md`, "My programs, old against new".

## F-225, changed

- Size: at the base 3103 characters; at the landing 3170 characters; now 3170 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-225 **In a self-typed trait with no `comprises` clause, or one that lists only `...`, the compiled checker types `self` in the method bodies as `C[\X\] & X`, the trait met with the implementing type, read from the trait's F-bound; the methods' signatures keep `self` at the plain trait type `C[\X\]`, save in the overloading check's exclusion test (F-277) and in the Return Type check of a dotted method redeclared below the trait (row 1094), and the checker refuses an extender at another type.** It builds P-146. A self-typed trait is a trait `C[\X\]` whose parameter `X` extends `C[\X\]`. The Return Type check reads `self` as `C[\X\] & X` in the trait's signature where an object's dotted method redeclares the trait's method at the same parameter types, so it refuses a narrower return type; a getter so redeclared reads the plain type and compiles (F-394). That reading of a dotted method departs from P-146 and P-157, which keep the plain signatures for the Return Type Rule (row 1094). The checker also takes a parameter bounded by a self-typed trait that the trait extends at that parameter, as the team's `Containment` mixins are: a default of the coordinator's. In a trait whose `comprises` clause lists types, `self` in the bodies is instead the trait met with the union of those types, and, as in a self-typed trait, the signatures keep `self` at the plain trait type and the exclusion test reads the meet. P-146 names the self-typed traits only; this reading of a `comprises` trait is a default of a batch's plan, which the curator has not decided. For example, `object Bad extends Integral[\ZZ32\]` is refused, since `Bad` is not a `ZZ32`. The rule accepts every self-typed body of the library but `Integral`'s `numerator`, which each integer type declares instead (P-146). Walk has no such rule and loads what it refuses. A compiled default body that returns `self` at the self-type parameter runs, also where the parameter is an object type, as in `object Pt(…) extends Shape[\Pt\]` (row 695, fixed). F-377 gives the cast that does it, also at a conditional's arm and at a closure's result (rows 1051 and 1050, fixed). A default body that calls a method on a value of the self-type parameter runs, also where the object lists the trait first (row 1052, fixed); F-385 gives how, and the generic object for which it may not hold. The rule refuses, rightly, a team declaration, `PureList`'s `List` (row 355). The compiler's prelude writes the self type instead as `comprises T` on `StandardTotalOrder` and `Equality` (`Library/CompilerAlgebra.fsi`), and that spelling does not bind the one library, since Naden's last text puts the self-type idiom in bounds only, not as a first-class type (`Papers/Types/journal/justificationOfRTR.tex:626-630`), and Steele's own message on `655e65d53` gives the self type as the trait met with the `comprises` clause, which this rule reads from the F-bound. Gated by `compiler_tests/SelfType*` and `XXXSelfType*`. Detail: `compile-ladder/rung-self-type/REPORT.md` sections 1, 2, 4 and 7; `compile-ladder/rung-self-type-exclusion/REPORT.md` section 1.

Now:

- F-225 **In a self-typed trait with no `comprises` clause, or one that lists only `...`, the compiled checker types `self` in the method bodies as `C[\X\] & X`, the trait met with the implementing type, read from the trait's F-bound; the methods' signatures keep `self` at the plain trait type `C[\X\]`, save in the overloading check's exclusion test (F-277) and in the Return Type check of a dotted method redeclared below the trait (row 1094), and the checker refuses an extender at another type.** It builds P-146. A self-typed trait is a trait `C[\X\]` whose parameter `X` extends `C[\X\]`. The Return Type check reads `self` as `C[\X\] & X` in the trait's signature where an object's dotted method redeclares the trait's method at the same parameter types, so it refuses a narrower return type; a getter so redeclared reads the plain type and compiles (F-394). That reading of a dotted method departs from P-146 and P-157, which keep the plain signatures for the Return Type Rule (row 1094). The checker also takes a parameter bounded by a self-typed trait that the trait extends at that parameter, as the team's `Containment` mixins are: a default of the coordinator's. In a trait whose `comprises` clause lists types, `self` in the bodies is instead the trait met with the union of those types, and, as in a self-typed trait, the signatures keep `self` at the plain trait type and the exclusion test reads the meet. P-146 names the self-typed traits only; this reading of a `comprises` trait is a default of a batch's plan, which the curator has not decided. For example, `object Bad extends Integral[\ZZ32\]` is refused, since `Bad` is not a `ZZ32`. The rule accepts every self-typed body of the library but `Integral`'s `numerator`, which each integer type declares instead (P-146). Walk has no such rule and loads what it refuses. A compiled default body that returns `self` at the self-type parameter runs, also where the parameter is an object type, as in `object Pt(…) extends Shape[\Pt\]` (row 695, fixed). F-377 gives the cast that does it, also at a conditional's arm and at a closure's result (rows 1051 and 1050, fixed). A default body that calls a method on a value of the self-type parameter runs, also where the object lists the trait first (row 1052, fixed); F-385 gives how, and the generic object for which it may not hold. The rule refused, rightly, a team declaration, `PureList`'s api's `List` extending `Equality[\E\]`; the api now declares its component's header. The compiler's prelude writes the self type instead as `comprises T` on `StandardTotalOrder` and `Equality` (`Library/CompilerAlgebra.fsi`), and that spelling does not bind the one library, since Naden's last text puts the self-type idiom in bounds only, not as a first-class type (`Papers/Types/journal/justificationOfRTR.tex:626-630`), and Steele's own message on `655e65d53` gives the self type as the trait met with the `comprises` clause, which this rule reads from the F-bound. Gated by `compiler_tests/SelfType*` and `XXXSelfType*`. Detail: `compile-ladder/rung-self-type/REPORT.md` sections 1, 2, 4 and 7; `compile-ladder/rung-self-type-exclusion/REPORT.md` section 1.

History blocks of the range:

- Written by the gather: 2026-11-30 02:01Z · rewritten · from `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md`, "1. What changed, row by row" · by climb batch 37 gather: rung A's record.md, FACTS (cites [S3])

## F-240, changed

- Size: at the base 2204 characters; at the landing 2204 characters; now 2204 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 140 s and its distance stage 188 s at the last landed gate, climb batch 36b's.** At climb batch 15b's gate they took 325 s and 1,075 s; the solver's memos (F-235) make most of the difference, not load. Its rise from about 90 s at climb batch 21b's gate is the `FortressLibrary` component's check now run to its end, past its cleared type errors into the export check, not load: rung runs that stopped at those errors took 91 s and 99 s, runs past them 149 s and 151 s, one run each. Since climb batch 21b the checker checks every symbolic operator (F-281), which costs the count stage about 15 to 25 % by its rung's timings of its base and its head in one session. From climb batch 22's gate to climb batch 26's it stayed between about 150 s and 180 s. The count table records no seconds, so its time is the file times of the gate's log; the distance stage (`FortressLibrary` 119 s), over fourteen components, ran at a start load of 0.38, then beside the first minutes of `testFast`, so its time is one under that suite's load, against 117 s (75 s) at 0.29 at climb batch 36's. Both stages about halved at climb batch 27's gate, and no run measured why: each gate ran each stage once, and neither the emptied `Number` (F-324) nor the distance's check stopped at `Char` (F-54) is shown to be the cause. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at its gate, at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. Source: the file times of the gate's log and `compile-ladder/climb-batch-36b/gate/distance.txt`. Detail: `reviews/batch-31-review.md`, section 4; `reviews/batch-32-review.md`, section 4; `reviews/batch-27-review.md`, section 2; `reviews/batch-26-review.md`, section 2; `reviews/batch-25-review.md`, section 2; `reviews/batch-24-review.md`, section 2; `reviews/batch-23-review.md`, section 2; `reviews/batch-22c-review.md`, section 2; `reviews/batch-22-review.md`, section 2; `reviews/batch-21b-review.md`, section 2; `reviews/batch-17-review.md`, section 1; `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 105 s and its distance stage 196 s at the last landed gate, climb batch 37's.** At climb batch 15b's gate they took 325 s and 1,075 s; the solver's memos (F-235) make most of the difference, not load. Its rise from about 90 s at climb batch 21b's gate is the `FortressLibrary` component's check now run to its end, past its cleared type errors into the export check, not load: rung runs that stopped at those errors took 91 s and 99 s, runs past them 149 s and 151 s, one run each. Since climb batch 21b the checker checks every symbolic operator (F-281), which costs the count stage about 15 to 25 % by its rung's timings of its base and its head in one session. From climb batch 22's gate to climb batch 26's it stayed between about 150 s and 180 s. The count table records no seconds, so its time is the file times of the gate's log; the distance stage (`FortressLibrary` 123 s), over fourteen components, ran at a start load of 0.58, then beside the first minutes of `testFast`, so its time is one under that suite's load, against 188 s (119 s) at 0.38 at climb batch 36b's. Both stages about halved at climb batch 27's gate, and no run measured why: each gate ran each stage once, and neither the emptied `Number` (F-324) nor the distance's check stopped at `Char` (F-54) is shown to be the cause. Load can lengthen a stage more than twofold: climb batch 16's merged code took 217 s for the distance stage at its gate, at a load average of 3.3, and nearly the same code took 574 s at 4.6 to 5.3. So a time compares only with one taken under a like load. Source: the file times of the gate's log and `compile-ladder/climb-batch-37/gate/distance.txt`. Detail: `reviews/batch-31-review.md`, section 4; `reviews/batch-32-review.md`, section 4; `reviews/batch-27-review.md`, section 2; `reviews/batch-26-review.md`, section 2; `reviews/batch-25-review.md`, section 2; `reviews/batch-24-review.md`, section 2; `reviews/batch-23-review.md`, section 2; `reviews/batch-22c-review.md`, section 2; `reviews/batch-22-review.md`, section 2; `reviews/batch-21b-review.md`, section 2; `reviews/batch-17-review.md`, section 1; `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-11-30 03:32Z · rewritten · by climb batch 37 commit stage: count stage about 105 s from the file times of the gate's log (checker-count/javac.txt to run.txt, 107 s; step 7 ended before the stage began); distance stage from compile-ladder/climb-batch-37/gate/distance.txt, its #seconds line (196, FortressLibrary 123), its #machine line's first load (0.58) and its #distance line (14 components); compared against climb batch 36b's 188 s (119 s) at 0.38

## F-264, changed

- Size: at the base 2093 characters; at the landing 2099 characters; now 2099 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-264 **In the interpreter's library, nine `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss:33-37`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-` and `scale`. Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Five bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, and `Matrix`'s `rmul` and `lmul`. So the compiled checker accepts all these bodies (the distance stage). Under walk each cast holds at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the nine operators. When the casts landed, no walk value moved in the 42 test files that use the array family, compared value by value, or in four array demos; every test of the interpreter's suite passed, and so did microGPT's quick pair. Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` sections 2 (the four demos) and 3, finding 3 (the `CastError` case).

Now:

- F-264 **In the interpreter's library, ten `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss:33-37`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`. Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Five bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, and `Matrix`'s `rmul` and `lmul`. So the compiled checker accepts all these bodies (the distance stage). Under walk each cast holds at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the ten operators. When the casts landed, no walk value moved in the 42 test files that use the array family, compared value by value, or in four array demos; every test of the interpreter's suite passed, and so did microGPT's quick pair. Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` sections 2 (the four demos) and 3, finding 3 (the `CastError` case).

History blocks of the range:

- Written by the gather: 2026-11-30 02:01Z · rewritten · from `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md`, "1. What changed, row by row" · by climb batch 37 gather: rung A's record.md, FACTS (cites [S3])

## F-268, changed

- Size: at the base 598 characters; at the landing 1095 characters; now 1095 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-268 **The code generator emits `Any` as a static argument in an `extends` clause, but crashes on a tuple static argument that holds `Any`.** It emits `GETSTATIC fortress/AnyType$Any$RTTIc.ONLY` (`CodeGen.java:6781-6785`). For `Holder[\(Any, ZZ32)\]` it stops with 'Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null' (row 889). Test: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `XXXExtendsGenericAtTupleOfAny.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why" and "5. Programs run old against new, and the probes".

Now:

- F-268 **The code generator emits `Any` as a static argument in an `extends` clause, also as an element of a tuple or an arrow static argument, but crashes on such an element that is itself a tuple or an arrow.** It emits `GETSTATIC fortress/AnyType$Any$RTTIc.ONLY` (`CodeGen.generateAnyTypeReference`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:6693-6700`). `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. On a tuple or arrow element that is itself a tuple or an arrow, `Any` or not, it stops with 'Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null' (row 1158, `compiler_tests/XXXExtendsGenericAtNestedTuple`). Test: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why" and "5. Programs run old against new, and the probes"; `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why"; the nested form: `compile-ladder/rung-codegen-runtime-small-defects/SKEPTIC.md`.

History blocks of the range:

- Written by the gather: 2026-11-30 01:59Z · rewritten · from `explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why" · by climb batch 37 gather: rung G's record.md, "FACTS sentences made false" (cites [S1])
- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

Report sections that the entry cites: [S6] `compile-ladder/rung-codegen-walls/REPORT.md`, "1. What changed, and why"; [S1] `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why".

## F-276, changed

- Size: at the base 1430 characters; at the landing 1430 characters; now 1430 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-276 **String's four concatenation families are three top-level operators each, as juxtaposition's are; with the known fixes beside them, the full check of symbolic operators loses the library's 54 known-fix errors.** `||`, `|||`, `//` and `///` are declared at `(Any, String)`, `(String, String)` and `(String, Any)` (`Library/FortressLibrary.fsi:2662-2681`); the `(String, String)` `||` reaches `FlatString`'s and `Concatenable`'s own `||` by `typecase`, which String's api states (`Library/String.fsi:17-19`, `:29-31`), so under walk `"ab" || "cd"` stays a `FlatString` of depth 0. The known fixes beside them: `EmptyString`'s meet, `Integral`'s and `ZZ`'s `=`, String's api header extending `DelegatedIndexed`, `Maybe`'s `|self|` and subscript meets, `Float`'s `|self| : RR64` and `^` meet, and the api's six vector and matrix `+` and `-` out. With these alone on climb batch 21's base the full check went 191 to 137, the 54 of F-245 gone and none come; the stock count stayed 3 and the distance 5. Under walk, a program's own trait with a functional `||`, `|||`, `//` or `///` that can meet `String` needs `excludes { String }` or the meet, where walk analyses the library afresh (row 342). Tests: `tests/StringConcatenationFamiliesWalk.fss`; the distance stage, which checks every operator (F-281); `tests/XXXFunctionalMethodMeetOperator.fss`. Detail: `compile-ladder/rung-symbolic-library/REPORT.md` sections 1, 3 and 4.

Now:

- F-276 **String's four concatenation families are three top-level operators each, as juxtaposition's are; with the known fixes beside them, the full check of symbolic operators loses the library's 54 known-fix errors.** `||`, `|||`, `//` and `///` are declared at `(Any, String)`, `(String, String)` and `(String, Any)` (`Library/FortressLibrary.fsi:2664-2683`); the `(String, String)` `||` reaches `FlatString`'s and `Concatenable`'s own `||` by `typecase`, which String's api states (`Library/String.fsi:17-19`, `:29-31`), so under walk `"ab" || "cd"` stays a `FlatString` of depth 0. The known fixes beside them: `EmptyString`'s meet, `Integral`'s and `ZZ`'s `=`, String's api header extending `DelegatedIndexed`, `Maybe`'s `|self|` and subscript meets, `Float`'s `|self| : RR64` and `^` meet, and the api's six vector and matrix `+` and `-` out. With these alone on climb batch 21's base the full check went 191 to 137, the 54 of F-245 gone and none come; the stock count stayed 3 and the distance 5. Under walk, a program's own trait with a functional `||`, `|||`, `//` or `///` that can meet `String` needs `excludes { String }` or the meet, where walk analyses the library afresh (row 342). Tests: `tests/StringConcatenationFamiliesWalk.fss`; the distance stage, which checks every operator (F-281); `tests/XXXFunctionalMethodMeetOperator.fss`. Detail: `compile-ladder/rung-symbolic-library/REPORT.md` sections 1, 3 and 4.

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

## F-279, changed

- Size: at the base 766 characters; at the landing 740 characters; now 740 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-279 **Under walk an `Array2` or `Array3` based above zero slices like a 0-based one, except a shifted `Array2`.** `Array2.subarray` and `Array3.subarray` hand their 0-based views the offset less the base, and `Array3`'s `[:]` passes its base, as `Array1`'s do (`Library/FortressLibrary.fss:2999`, `:3401`, `:3380`; `:2711`). `SubArray2`'s own `subarray` subtracts the output base instead of its own (`:3083`, row 808), so a slice of a shifted `Array2` still reads the wrong elements, and a shift of a slice, a column, a row or a shifted `Array2` ends in Java's `ArrayIndexOutOfBoundsException`. Tests: `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `XXXArray2ShiftedSlice`. Detail: `compile-ladder/rung-slices-list-equality/REPORT.md`, sections 1 and 5.

Now:

- F-279 **Under walk an `Array2` or `Array3` based above zero slices like a 0-based one, a shifted `Array2` too.** `Array2.subarray` and `Array3.subarray` hand their 0-based views the offset less the base, and `Array3`'s `[:]` passes its base, as `Array1`'s do (`Library/FortressLibrary.fss:2999`, `:3403`, `:3382`; `:2711`). `SubArray2`'s own `subarray` subtracts its own base (`:3083`), so a slice of a shifted `Array2` and a shift of a slice, a column, a row or a shifted `Array2` read the right elements. Tests: `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice`. Detail: `compile-ladder/rung-slices-list-equality/REPORT.md`, sections 1 and 5; `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.

History blocks of the range:

- Written by the gather: 2026-11-30 02:01Z · rewritten · from `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md`, "1. What changed, row by row" · by climb batch 37 gather: rung A's record.md, FACTS (cites [S3])
- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

## F-282, changed

- Size: at the base 2506 characters; at the landing 2522 characters; now 2522 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-282 **The compiled export check matches an api's members by name and header and reads `abstract`, and the `FortressLibrary` component matches its api.** It matches an api member with a component member of the same name and header, a field by its name, its modifiers other than `var` and its type, and an object's value parameter by its modifiers other than `var` and its type, not by its name (row 839; `compiler_tests/ExportVarObjectParameter`). It matches a top-level variable by its type, its mutability, which `var` or `:=` gives, and its other modifiers (row 1028, fixed; `compiler_tests/TopLevelVarByAssignExport`). It asks the component to declare each api member written `abstract`, at its header, with a body or without one, and an abstract getter also by a field of its name and type that is neither `hidden` nor `private` (F-297); it compares the component's abstract members against the api's. `FortressLibrary.fsi` states its component's members at the component's headers: the 66 members written `abstract`, `String`'s nine among them, and the other members that the api restates at the component's headers, which the Detail's first two reports list. It leaves out the subscripts that the component never built. Where the api's type is the contract, the component takes it, as `RR64`'s `truncate` at `ZZ64`. `String`'s api writes `abstract` on the members its component's trait leaves without a body or does not declare, and its `excludes` clause is the component's (F-286). So among the members the export check reads, it finds no difference, and the distance holds no export error; it reads every top-level operator under its declared name (F-287). That zero holds with every api member counted. Gated by `compiler_tests/XXXExportMemberName`, `XXXExportFieldName`, `ExportVarFieldMatchesField`, `ExportComprisesEllipsisAbstract`, `ExportAbstractMemberDefined`, `XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `ExportAbstractMemberBodyless` and `ExportAbstractGetterField`, and by the distance stage's per-site list. Walk's values of the moved members are gated by `ProjectFortress/tests/ExportAlignedMembersWalk.fss`. Detail: `compile-ladder/rung-export-align/REPORT.md` sections 1, 5 and 6; `compile-ladder/rung-export-last/REPORT.md` sections 1 and 2; `compile-ladder/rung-string-members/REPORT.md` section 5; `compile-ladder/rung-abstract-declared/REPORT.md` sections 1 and 5; `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why", item 4.

Now:

- F-282 **The compiled export check matches an api's members by name and header and reads `abstract`, and the `FortressLibrary` component matches its api.** It matches an api member with a component member of the same name and header, a field by its name, its modifiers other than `var` and its type, and an object's value parameter by its name, its modifiers other than `var` and its type (`compiler_tests/ExportVarObjectParameter`, `XXXExportValueParameterNames`). It matches a top-level variable by its type, its mutability, which `var` or `:=` gives, and its other modifiers (row 1028, fixed; `compiler_tests/TopLevelVarByAssignExport`). It asks the component to declare each api member written `abstract`, at its header, with a body or without one, and an abstract getter also by a field of its name and type that is neither `hidden` nor `private` (F-297); it compares the component's abstract members against the api's. `FortressLibrary.fsi` states its component's members at the component's headers: the 66 members written `abstract`, `String`'s nine among them, and the other members that the api restates at the component's headers, which the Detail's first two reports list. It leaves out the subscripts that the component never built. Where the api's type is the contract, the component takes it, as `RR64`'s `truncate` at `ZZ64`. `String`'s api writes `abstract` on the members its component's trait leaves without a body or does not declare, and its `excludes` clause is the component's (F-286). So among the members the export check reads, it finds no difference, and the distance holds no export error; it reads every top-level operator under its declared name (F-287). That zero holds with every api member counted. Gated by `compiler_tests/XXXExportMemberName`, `XXXExportFieldName`, `ExportVarFieldMatchesField`, `ExportComprisesEllipsisAbstract`, `ExportAbstractMemberDefined`, `XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `ExportAbstractMemberBodyless` and `ExportAbstractGetterField`, and by the distance stage's per-site list. Walk's values of the moved members are gated by `ProjectFortress/tests/ExportAlignedMembersWalk.fss`. Detail: `compile-ladder/rung-export-align/REPORT.md` sections 1, 5 and 6; `compile-ladder/rung-export-last/REPORT.md` sections 1 and 2; `compile-ladder/rung-string-members/REPORT.md` section 5; `compile-ladder/rung-abstract-declared/REPORT.md` sections 1 and 5; `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why", item 4.

History blocks of the range:

- Written by the gather: 2026-11-30 01:58Z · rewritten · from `explorations/compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why" · by climb batch 37 gather: rung K's record.md, "FACTS sentences this change makes false" (cites [S7])

Report sections that the entry cites: [S8] `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why".

## F-285, changed

- Size: at the base 1683 characters; at the landing 1699 characters; now 1699 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-285 **The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the twelve components the distance checks; `__bigOperator2`'s fused arm casts its result to `O0`.** It follows P-78: `BIG MIN[\ZZ32\]` in `String`'s `upto` and `beyond` (`Library/FortressLibrary.fss:4665`, `:4671`), and `<|[\E\] self[i] | i <- r |>` in `List`'s range subscript (`Library/List.fss:151`), beside `SUM[\T\]` at `:2804`, `:3190`, `:3195`, `SUM[\ZZ32\]` at `:4849`, `:4866`, and the team's `transpose` (`List.fss:504`). The clause forms left unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker takes at their bound, or of `BIG LEXICO`, which has no static parameter. The fused arm (`:1670`) uses the library's cast device for an arm whose type the `typecase` cannot show (F-264), as `__builtinFactory1`'s `N[\0\]` arm does (`:2824`). So the distance holds no site of an unwritten argument or of the fused arm. The checker now infers such an unwritten argument itself (F-364); the library's sites stay written. Under walk, the written comprehension makes `List`'s strided subscript answer a `List[\E\]`; `PureList`'s, at `Library/PureList.fss:73`, answers a list of objects at their elements' run-time types, and a list of `ZZ32` or `String` at its element type (row 824). Tests: the distance stage (`explorations/coordinator/tools/distance/run.sh`, its typecheck kind 0); `tests/WrittenReductionArgumentsWalk`; `tests/NestedReductionFusion`; `tests/PureListStridedSubscriptWalk`. Detail: `compile-ladder/rung-body-arguments/REPORT.md`, sections 3, 5, 7 and 9.

Now:

- F-285 **The interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, and of every list comprehension, in the twelve components the distance checks; `__bigOperator2`'s fused arm casts its result to `O0`.** It follows P-78: `BIG MIN[\ZZ32\]` in `String`'s `upto` and `beyond` (`Library/FortressLibrary.fss:4668`, `:4674`), and `<|[\E\] self[i] | i <- r |>` in `List`'s range subscript (`Library/List.fss:151`), beside `SUM[\T\]` at `Library/FortressLibrary.fss:2804`, `:3192`, `:3197`, `SUM[\ZZ32\]` at `:4852`, `:4869`, and the team's `transpose` (`List.fss:504`). The clause forms left unwritten are of plain-bounded big operators (`BIG ||`, `BIG AND`, `BIG OR`), which the checker takes at their bound, or of `BIG LEXICO`, which has no static parameter. The fused arm (`Library/FortressLibrary.fss:1670`) uses the library's cast device for an arm whose type the `typecase` cannot show (F-264), as `__builtinFactory1`'s `N[\0\]` arm does (`:2824`). So the distance holds no site of an unwritten argument or of the fused arm. The checker now infers such an unwritten argument itself (F-364); the library's sites stay written. Under walk, the written comprehension makes `List`'s strided subscript answer a `List[\E\]`; `PureList`'s, at `Library/PureList.fss:73`, writes it too, and answers a `List[\E\]`. Tests: the distance stage (`explorations/coordinator/tools/distance/run.sh`, its typecheck kind 0); `tests/WrittenReductionArgumentsWalk`; `tests/NestedReductionFusion`; `tests/PureListStridedSubscriptWalk`, `tests/PureListStridedSubscriptObjectsWalk`. Detail: `compile-ladder/rung-body-arguments/REPORT.md`, sections 3, 5, 7 and 9.

History blocks of the range:

- Written by the gather: 2026-11-30 02:01Z · rewritten · from `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md`, "1. What changed, row by row" · by climb batch 37 gather: rung A's record.md, FACTS (cites [S3])
- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

## F-286, changed

- Size: at the base 1146 characters; at the landing 1116 characters; now 1116 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-286 **The api's `String` writes `abstract` on every member that its component's trait leaves without a body, and every string object defines them.** `Library/FortressLibrary.fsi:2583-2658` writes 14 of `String`'s members `abstract`: `size`, `depth`, `asFlatString`, `isBalanced`, `verify`, `asDebugStringIndented`, `get`, `uncheckedSubstring`, `rangeContains`, `splitWithOffsets`, `split`, `balanced`, `opr ||(self, c:Char)` and `writeOn`. The component's trait (`Library/FortressLibrary.fss:4596-4732`) declares all 14, none with a body. `FlatString`, `CatString`, `EmptyString` and `SubString` each define all 14 under walk. `String`'s `excludes` clause is `{ Number, Char, AnyMultiplicativeRing }` on both sides; `AnyList` states its exclusion of `String` itself (`Library/List.fsi:55`). So `String` has no entry in the `FortressLibrary` export error (F-282). `CatString`'s `rangeContains` answers what its flat halves answer, so it carries row 607's miss. Gated by `ProjectFortress/tests/StringMembersPromisedWalk.fss` and by the distance stage's per-site list. Detail: `compile-ladder/rung-string-members/REPORT.md`, sections 1, 2 and 5.

Now:

- F-286 **The api's `String` writes `abstract` on every member that its component's trait leaves without a body, and every string object defines them.** `Library/FortressLibrary.fsi:2585-2660` writes 14 of `String`'s members `abstract`: `size`, `depth`, `asFlatString`, `isBalanced`, `verify`, `asDebugStringIndented`, `get`, `uncheckedSubstring`, `rangeContains`, `splitWithOffsets`, `split`, `balanced`, `opr ||(self, c:Char)` and `writeOn`. The component's trait (`Library/FortressLibrary.fss:4599-4735`) declares all 14, none with a body. `FlatString`, `CatString`, `EmptyString` and `SubString` each define all 14 under walk. `String`'s `excludes` clause is `{ Number, Char, AnyMultiplicativeRing }` on both sides; `AnyList` states its exclusion of `String` itself (`Library/List.fsi:55`). So `String` has no entry in the `FortressLibrary` export error (F-282). `CatString`'s `rangeContains` answers what its flat halves answer. Gated by `ProjectFortress/tests/StringMembersPromisedWalk.fss` and by the distance stage's per-site list. Detail: `compile-ladder/rung-string-members/REPORT.md`, sections 1, 2 and 5.

History blocks of the range:

- Written by the gather: 2026-11-30 02:01Z · rewritten · from `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md`, "1. What changed, row by row" · by climb batch 37 gather: rung A's record.md, FACTS (cites [S3])
- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

## F-287, changed

- Size: at the base 1204 characters; at the landing 1204 characters; now 1204 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-287 **The export check reads every top-level operator of an api under its declared name, and the 157 top-level operator declarations of the twelve apis match their components.** It admits a name by `isCheckedName`, and only a key under which a declared function is filed by its own name, so the span key that the index also files each function under is never read (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:278`, `:600-609`). The 9 that differed are stated once on both sides, by the library's rule: the component's `#` and `:` at the api's `CompactFullRange` types, the api's `BIG ||` and `BIG |||` generic, and `List`'s api at its component's comprehension type. A narrower return type in the component is refused at the api's header, which the text accepts (row 834). Like a named function, an operator of an api is not satisfied by a functional method of the component (row 835), nor by a declaration whose static parameters the component names otherwise (row 836). Gated by `compiler_tests/XXXExportOperatorHeader`, `ExportOperatorMatch` and the distance stage's per-site list. Detail: `compile-ladder/rung-export-operators/REPORT.md` sections 1, 2 and 5.3.

Now:

- F-287 **The export check reads every top-level operator of an api under its declared name, and the 157 top-level operator declarations of the twelve apis match their components.** It admits a name by `isCheckedName`, and only a key under which a declared function is filed by its own name, so the span key that the index also files each function under is never read (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:275`, `:597-606`). The 9 that differed are stated once on both sides, by the library's rule: the component's `#` and `:` at the api's `CompactFullRange` types, the api's `BIG ||` and `BIG |||` generic, and `List`'s api at its component's comprehension type. A narrower return type in the component is refused at the api's header, which the text accepts (row 834). Like a named function, an operator of an api is not satisfied by a functional method of the component (row 835), nor by a declaration whose static parameters the component names otherwise (row 836). Gated by `compiler_tests/XXXExportOperatorHeader`, `ExportOperatorMatch` and the distance stage's per-site list. Detail: `compile-ladder/rung-export-operators/REPORT.md` sections 1, 2 and 5.3.

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

## F-288, changed

- Size: at the base 1178 characters; at the landing 1161 characters; now 1161 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-288 **The fourteen components the distance checks are closed under import, and the compiled checker checks them to their end and finds no error in them.** `List` imports `CovariantCollection` and `OneShotFlag` (`Library/List.fss:13`, `:15`). Both are in the distance stage's list (`tools/distance/run.sh:87-90`), and both import nothing. Over the fourteen, the stage reads '#total 0' and '#crash none' (F-54). `CovariantCollection`'s api states its component's members and headers, and its `upward` takes its target type from its first argument. The export check matches an object's value parameter by its modifiers other than `var` and its type, not by its name (row 839). Every `ArrayList` holds `OneShot` fields (`List.fss:253-254`) and every list comprehension goes through `covariantCompr` (`List.fss:178-179`), so after the switch-over `List` compiles only with both (the distance measures the checker, not the code generator). Tests: the distance stage; `compiler_tests/ExportVarObjectParameter`; `tests/CovariantCollectionArmsWalk.fss` for walk's values. Detail: `compile-ladder/rung-list-imports/REPORT.md`, sections 1 to 3; `reviews/batch-28-review.md`, section 1.

Now:

- F-288 **The fourteen components the distance checks are closed under import, and the compiled checker checks them to their end and finds no error in them.** `List` imports `CovariantCollection` and `OneShotFlag` (`Library/List.fss:13`, `:15`). Both are in the distance stage's list (`tools/distance/run.sh:87-90`), and both import nothing. Over the fourteen, the stage reads '#total 0' and '#crash none' (F-54). `CovariantCollection`'s api states its component's members and headers, and its `upward` takes its target type from its first argument. The export check matches an object's value parameter by its name, its modifiers other than `var` and its type. Every `ArrayList` holds `OneShot` fields (`List.fss:253-254`) and every list comprehension goes through `covariantCompr` (`List.fss:178-179`), so after the switch-over `List` compiles only with both (the distance measures the checker, not the code generator). Tests: the distance stage; `compiler_tests/ExportVarObjectParameter`; `tests/CovariantCollectionArmsWalk.fss` for walk's values. Detail: `compile-ladder/rung-list-imports/REPORT.md`, sections 1 to 3; `reviews/batch-28-review.md`, section 1.

History blocks of the range:

- Written by the gather: 2026-11-30 01:58Z · rewritten · from `explorations/compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why" · by climb batch 37 gather: rung K's record.md, "FACTS sentences this change makes false" (cites [S7])

## F-294, changed

- Size: at the base 1011 characters; at the landing 874 characters; now 874 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-294 **The specification's export rule asks a component to declare each field and method of an api's trait or object, the abstract ones at their header with a body or without one.** The Working Draft asked no declaration of an abstract method (`Specification-1.0-frozen/basic/components/source-code.tex:380-385`); the revision follows P-158 (`Specification/basic/components/source-code.tex:381-399`; Appendix I, "An abstract method of an exported trait"). `apis.tex:252-256` asks no body of an abstract member, and stays. The compiled check departs from the rule in four ways, which the Appendix I entry's Effect names: it takes an object's value parameter written `var` in the component (row 844), and compares no name of an object's value parameter (row 839); it takes only a field, not a getter, for an api trait's field (row 842); and for a method that is not abstract it asks the same header, return type included, where the rule takes a narrower return type (row 834's method half). Read in the source.

Now:

- F-294 **The specification's export rule asks a component to declare each field and method of an api's trait or object, the abstract ones at their header with a body or without one.** The Working Draft asked no declaration of an abstract method (`Specification-1.0-frozen/basic/components/source-code.tex:380-385`); the revision follows P-158 (`Specification/basic/components/source-code.tex:381-399`; Appendix I, "An abstract method of an exported trait"). `apis.tex:252-256` asks no body of an abstract member, and stays. The compiled check departs from the rule in two ways, which the Appendix I entry's Effect names: it takes an object's value parameter written `var` in the component (row 844); and for a method that is not abstract it asks the same header, return type included, where the rule takes a narrower return type (row 834's method half). Read in the source.

History blocks of the range:

- Written by the gather: 2026-11-30 01:58Z · rewritten · from `explorations/compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why" · by climb batch 37 gather: rung K's record.md, "FACTS sentences this change makes false" (cites [S7])

## F-297, changed

- Size: at the base 1680 characters; at the landing 1809 characters; now 1809 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-297 **The compiled export check asks the component to declare each member its api writes `abstract`, at the api's header, with a body or without one, and the `FortressLibrary` component declares them all.** `equalListMembers` counts every api member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:831`) and matches an abstract one through `equalAbstractMember`, `equalFnHeaders(..., true)` (`:863-875`), the team's 2009 comparison; a component that leaves one out is refused 'missing members of the trait/object in the component', one at another header 'different method'. An abstract getter is also matched by a component field of its name and type that is neither `hidden` nor `private` (`:867-873`), since a trait's field declaration declares its abstract getter (`Specification/basic/traits.tex:722-723`); an api's field met by a component's getter stays refused (row 842). The 12 members the component's traits lacked (`String`'s `depth`, `isBalanced`, `verify`, `rangeContains`, `splitWithOffsets`, `split`, `balanced`; `Range`'s `isEmpty`; `ReadableArray`'s `opr[_:TrivialOpenRange]`; `ActualReduction`'s `empty` and `join`; `AnyMaybe`'s `holds`) are declared bodyless; the compiler's prelude declares its 85. Walk compares no component with its apis (row 841). Gated by `compiler_tests/XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `ExportAbstractMemberBodyless`, `ExportAbstractMemberDefined` and `ExportAbstractGetterField`, and by the distance stage's per-site list. Detail: `compile-ladder/rung-abstract-declared/REPORT.md`, sections 1, 3 and 5; `compile-ladder/rung-abstract-declared/JUDGE.md`, section 1.

Now:

- F-297 **The compiled export check asks the component to declare each member its api writes `abstract`, at the api's header, with a body or without one, and the `FortressLibrary` component declares them all.** `equalListMembers` counts every api member (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:846`) and matches an abstract one through `equalAbstractMember`, `equalFnHeaders(..., true)` (`:879-891`), the team's 2009 comparison; a component that leaves one out is refused 'missing members of the trait/object in the component', one at another header 'different method'. An abstract getter is also matched by a component field of its name and type that is neither `hidden` nor `private` (`:883-889`), since a trait's field declaration declares its abstract getter (`Specification/basic/traits.tex:722-723`); an api's field is met by a component's getter of its name and type, and a `settable` or `var` one by a getter and a setter (`compiler_tests/ExportFieldByGetter`, `ExportSettableFieldByAccessors`). The 12 members the component's traits lacked (`String`'s `depth`, `isBalanced`, `verify`, `rangeContains`, `splitWithOffsets`, `split`, `balanced`; `Range`'s `isEmpty`; `ReadableArray`'s `opr[_:TrivialOpenRange]`; `ActualReduction`'s `empty` and `join`; `AnyMaybe`'s `holds`) are declared bodyless; the compiler's prelude declares its 85. Walk compares no component with its apis (row 841). Gated by `compiler_tests/XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `ExportAbstractMemberBodyless`, `ExportAbstractMemberDefined` and `ExportAbstractGetterField`, and by the distance stage's per-site list. Detail: `compile-ladder/rung-abstract-declared/REPORT.md`, sections 1, 3 and 5; `compile-ladder/rung-abstract-declared/JUDGE.md`, section 1.

History blocks of the range:

- Written by the gather: 2026-11-30 01:58Z · rewritten · from `explorations/compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why" · by climb batch 37 gather: rung K's record.md, "FACTS sentences this change makes false" (cites [S7])
- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

## F-301, changed

- Size: at the base 1724 characters; at the landing 1724 characters; now 1724 characters, over 600.
- Section now: "Execution model".

At the base:

- F-301 **On the compiled path a native helper is called through a generated wrapper over the box classes, and once the loop is hot C2 inlines the whole path, so the call costs nothing of its own.** A binding `builtinPrimitive("pkg.Class.method")` and a written `import java` alias call compile to the same bytes: an `invokestatic` of `native.pkg.Class.method`, a class the compiled path writes into `nativewrapper_cache/`, which unboxes each argument with `getValue`, calls the helper and boxes its result with `make`, a new box each time (`compiler/nativeInterface/FortressMethodAdapter.java:303-327`; `compiler/runtimeValues/FZZ32.java:40-48`, where `make` now calls the `make` of the number's value object, the prelude's or under the selection the one library's, through a method handle, F-388). When the prelude declared its number types as traits, a functional method such as `ZZ32`'s `+` reached the wrapper through the dispatcher, an interface call, the springboard and the trait's static body. C2 inlines all of these frames, the helper, `make` and the box's constructor chain. Escape analysis then removes every temporary box, a helper's result passed into another helper among them, and one box stays per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`. The library's form and the prelude's allocate the same. Observed once, while the prelude declared them as traits, and not since they are value objects, on one small program, `perf-probes/helper-calls/HelperCalls.fss`, by `javap`, C2's inlining log and the bytes that JFR counted, with no timing, on a machine shared at a load of 20 to 25; no test checks it. Detail: `perf-probes/helper-calls/REPORT.md` sections 2 to 5.

Now:

- F-301 **On the compiled path a native helper is called through a generated wrapper over the box classes, and once the loop is hot C2 inlines the whole path, so the call costs nothing of its own.** A binding `builtinPrimitive("pkg.Class.method")` and a written `import java` alias call compile to the same bytes: an `invokestatic` of `native.pkg.Class.method`, a class the compiled path writes into `nativewrapper_cache/`, which unboxes each argument with `getValue`, calls the helper and boxes its result with `make`, a new box each time (`compiler/nativeInterface/FortressMethodAdapter.java:306-330`; `compiler/runtimeValues/FZZ32.java:40-48`, where `make` now calls the `make` of the number's value object, the prelude's or under the selection the one library's, through a method handle, F-388). When the prelude declared its number types as traits, a functional method such as `ZZ32`'s `+` reached the wrapper through the dispatcher, an interface call, the springboard and the trait's static body. C2 inlines all of these frames, the helper, `make` and the box's constructor chain. Escape analysis then removes every temporary box, a helper's result passed into another helper among them, and one box stays per assignment to a mutable variable per iteration: 16 bytes for a `ZZ32`, 24 for an `RR64`. The library's form and the prelude's allocate the same. Observed once, while the prelude declared them as traits, and not since they are value objects, on one small program, `perf-probes/helper-calls/HelperCalls.fss`, by `javap`, C2's inlining log and the bytes that JFR counted, with no timing, on a machine shared at a load of 20 to 25; no test checks it. Detail: `perf-probes/helper-calls/REPORT.md` sections 2 to 5.

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

## F-303, changed

- Size: at the base 1485 characters; at the landing 1485 characters; now 1485 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-303 **Walk carries `RR64` in a Java `double`, so a helper binding with a parameter or result declared `RR64` loads; the object `RR64`'s 61 bindings, and the top-level `fromRawBits`, name `simpleDoubleArith`'s helpers, and every value they give under walk is the glue classes'.** `javaFor` maps `RR64` to `double` (`interpreter/glue/StaticNativeApp.java:64`); a type named `Float` is undefined. The 61 (`Library/FortressLibrary.fss:384-576`) are `asString`, `asExprString`, `|self|`, the six comparisons with `=` and `=/=`, `MIN`, `MAX`, unary `-`, `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/`, `SQRT`, `^` at an `RR64`, an `RR32` and a `ZZ32` exponent, the nine elementary functions with `atan2`, `floor`, `ceiling`, the floor and ceiling brackets, `truncate`, `round`, `isNaN`, `isInfinite`, `rawBits`, `nextUp`, `nextDown`, `narrow` and the 18 directed roundings; `fromRawBits` is at `Library/FortressLibrary.fss:4790` (`nativeHelpers/simpleDoubleArith.java`). F-299 counts the bindings that name a helper. Test: `tests/NativeHelperFloatCarriedWalk.fss`, with `tests/NativeHelperFamilyFloatWalk.fss`, `tests/NativeHelperFamilyFloatBitsWalk.fss`, `compiler_tests/NativeHelperFamilyFloatCompiled` and `compiler_tests/NativeHelperFamilyFloatBitsCompiled`. Detail: `compile-ladder/rung-natives-float/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-float-bits/REPORT.md`, "What changed and why"; `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why".

Now:

- F-303 **Walk carries `RR64` in a Java `double`, so a helper binding with a parameter or result declared `RR64` loads; the object `RR64`'s 61 bindings, and the top-level `fromRawBits`, name `simpleDoubleArith`'s helpers, and every value they give under walk is the glue classes'.** `javaFor` maps `RR64` to `double` (`interpreter/glue/StaticNativeApp.java:64`); a type named `Float` is undefined. The 61 (`Library/FortressLibrary.fss:384-576`) are `asString`, `asExprString`, `|self|`, the six comparisons with `=` and `=/=`, `MIN`, `MAX`, unary `-`, `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/`, `SQRT`, `^` at an `RR64`, an `RR32` and a `ZZ32` exponent, the nine elementary functions with `atan2`, `floor`, `ceiling`, the floor and ceiling brackets, `truncate`, `round`, `isNaN`, `isInfinite`, `rawBits`, `nextUp`, `nextDown`, `narrow` and the 18 directed roundings; `fromRawBits` is at `Library/FortressLibrary.fss:4793` (`nativeHelpers/simpleDoubleArith.java`). F-299 counts the bindings that name a helper. Test: `tests/NativeHelperFloatCarriedWalk.fss`, with `tests/NativeHelperFamilyFloatWalk.fss`, `tests/NativeHelperFamilyFloatBitsWalk.fss`, `compiler_tests/NativeHelperFamilyFloatCompiled` and `compiler_tests/NativeHelperFamilyFloatBitsCompiled`. Detail: `compile-ladder/rung-natives-float/REPORT.md`, "What changed and why"; `compile-ladder/rung-natives-float-bits/REPORT.md`, "What changed and why"; `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

Report sections that the entry cites: [S9] `compile-ladder/rung-natives-float/REPORT.md`, "What changed and why"; [S10] `compile-ladder/rung-natives-float-bits/REPORT.md`, "What changed and why"; [S11] `compile-ladder/rung-number-objects/REPORT.md`, "What changed and why".

## F-307, changed

- Size: at the base 1106 characters; at the landing 1106 characters; now 1106 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-307 **The small rest's eight native bindings name their helpers of `nativeHelpers/`, and walk's values are unchanged: `ZZ64`'s and `ZZ`'s `asString` and `asExprString`, `NN32`'s and `NN64`'s `signed`, `Char`'s `codePoint` and the top-level `char`.** They are in the objects `ZZ64`, `ZZ` and `NN64` of `Library/FortressLibrary.fss` (`:951`, `:1170`, `:1063`), in `NN32` and `Char` of `LibraryBuiltin/FortressBuiltin.fss`, and the top-level `char` of `Library/FortressLibrary.fss`; the four over `NN32`, `NN64` and `Char` name the special names that the checker reads at those types (`compiler/NamingCzar.java:371-382`). `signed` above the signed half wraps, as a low-bits name does (F-331), and `char` keeps a code point outside 0 to 1114111, as the glue classes did (row 857). The top-level `printlnWithThread` and `getProperty` are natives over `FlatString` on helpers, beside overloads over `String` that flatten (F-299). Test: `tests/NativeHelperFamilySmallWalk.fss` and `compiler_tests/NativeHelperFamilySmallCompiled`. Detail: `compile-ladder/rung-natives-small/REPORT.md`, "What changed and why".

Now:

- F-307 **The small rest's eight native bindings name their helpers of `nativeHelpers/`, and walk's values are unchanged: `ZZ64`'s and `ZZ`'s `asString` and `asExprString`, `NN32`'s and `NN64`'s `signed`, `Char`'s `codePoint` and the top-level `char`.** They are in the objects `ZZ64`, `ZZ` and `NN64` of `Library/FortressLibrary.fss` (`:951`, `:1170`, `:1063`), in `NN32` and `Char` of `LibraryBuiltin/FortressBuiltin.fss`, and the top-level `char` of `Library/FortressLibrary.fss`; the four over `NN32`, `NN64` and `Char` name the special names that the checker reads at those types (`compiler/NamingCzar.java:372-383`). `signed` above the signed half wraps, as a low-bits name does (F-331), and `char` keeps a code point outside 0 to 1114111, as the glue classes did (row 857). The top-level `printlnWithThread` and `getProperty` are natives over `FlatString` on helpers, beside overloads over `String` that flatten (F-299). Test: `tests/NativeHelperFamilySmallWalk.fss` and `compiler_tests/NativeHelperFamilySmallCompiled`. Detail: `compile-ladder/rung-natives-small/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

Report sections that the entry cites: [S12] `compile-ladder/rung-natives-small/REPORT.md`, "What changed and why".

## F-315, changed

- Size: at the base 1373 characters; at the landing 1413 characters; now 1413 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-315 **The code generator compiles a trait or object that extends a generic trait at `Any`, a `try` with a `forbid` clause, and a function or a method declared `test`.** An exception of a listed type that no catch clause took is thrown again as a `ForbiddenException` chained to it, made by the library's own constructor, and the `finally` clause does not run (row 890). The code generator's guard of modifiers, which functions and methods share, admits `test` and `override` (`CodeGen.java:3462-3465`, `fnDeclCompilableModifiers`, read in the code); a method declared `test` compiled and ran in one probe, and no test gates it. `Bottom`, `Self` or an abbreviated type as that static argument, and a tuple that holds `Any` (row 889), are still refused; the `override` modifier compiles (F-400). The library's `test stringifyChars`, which a varargs call stopped, is emitted in F-34's measure, since the code generator compiles varargs under the selection of the one library (F-390). F-34 gives what the code generator still refuses in the library. Tests: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ForbidClauseCompiled.test`, `TestModifierCompiled.test`; for row 890, `XXXFinallyOnEscape.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, sections 1, 2 and 5; `reviews/batch-25-review.md`, "Where the text, the brief or the principles split", 3 and 4.

Now:

- F-315 **The code generator compiles a trait or object that extends a generic trait at `Any`, a `try` with a `forbid` clause, and a function or a method declared `test`.** An exception of a listed type that no catch clause took is thrown again as a `ForbiddenException` chained to it, made by the library's own constructor, and the `finally` clause does not run (row 890). The code generator's guard of modifiers, which functions and methods share, admits `test` and `override` (`CodeGen.java:3462-3465`, `fnDeclCompilableModifiers`, read in the code); a method declared `test` compiled and ran in one probe, and no test gates it. `Bottom`, `Self` or an abbreviated type as that static argument are still refused; a tuple that holds `Any` compiles (`compiler_tests/ExtendsGenericAtTupleOfAny`); the `override` modifier compiles (F-400). The library's `test stringifyChars`, which a varargs call stopped, is emitted in F-34's measure, since the code generator compiles varargs under the selection of the one library (F-390). F-34 gives what the code generator still refuses in the library. Tests: `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ForbidClauseCompiled.test`, `TestModifierCompiled.test`; for row 890, `XXXFinallyOnEscape.test`. Detail: `compile-ladder/rung-codegen-walls/REPORT.md`, sections 1, 2 and 5; `reviews/batch-25-review.md`, "Where the text, the brief or the principles split", 3 and 4.

History blocks of the range:

- Written by the gather: 2026-11-30 01:59Z · rewritten · from `explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why" · by climb batch 37 gather: rung G's record.md, "FACTS sentences made false" (cites [S1])

Report sections that the entry cites: [S13] `reviews/batch-25-review.md`, "Where the text, the brief or the principles split".

## F-321, changed

- Size: at the base 1593 characters; at the landing 1593 characters; now 1593 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-321 **Against the interpreter's prelude the checker reads the whole helper class that a binding names, so a binding of a helper of `nativeHelpers/systemOps` fails it.** `systemOps.getArgs` answers an `FStringVector` (`nativeHelpers/systemOps.java:24`), which `NamingCzar` maps to `FortressBuiltin.StringVector` (`compiler/NamingCzar.java:339-340`), a type that the interpreter's `FortressBuiltin` does not declare. So a component whose binding names any `systemOps` helper stops: 'FortressBuiltin.StringVector is undefined.' A binding passes the checker only where every method of its helper class maps to the one library's types; `FlatString`'s line separator names `stringOps.lineSeparator` for this reason. No binding of the one library names `systemOps`: `System`'s `getEnvironment` and `getProperty` name `stringOps`, and its `args` names `programArgs` (F-337). `CompilerSystem` still imports `systemOps`' `getArgs` and `getProperty` (`Library/CompilerSystem.fss:13-14`). Checked alone on `ee14222d`, the checker over `System` against the one library reports no error, '### rc=0'; neither stage of the gate reads `System`. No test checks it: the compiled tests check against the compiler's prelude, which declares `StringVector`. Shown by the distance stage with `Library/FlatString.fss`'s `natLineSeparator` naming `systemOps.lineSeparator`: 'FortressBuiltin.StringVector is undefined.', 'File FlatString.fss has 1 error.' Detail: `compile-ladder/rung-string-natives/REPORT.md`, "A site that came, and went"; `compile-ladder/rung-system-natives/REPORT.md`, "The checker over System".

Now:

- F-321 **Against the interpreter's prelude the checker reads the whole helper class that a binding names, so a binding of a helper of `nativeHelpers/systemOps` fails it.** `systemOps.getArgs` answers an `FStringVector` (`nativeHelpers/systemOps.java:24`), which `NamingCzar` maps to `FortressBuiltin.StringVector` (`compiler/NamingCzar.java:340-341`), a type that the interpreter's `FortressBuiltin` does not declare. So a component whose binding names any `systemOps` helper stops: 'FortressBuiltin.StringVector is undefined.' A binding passes the checker only where every method of its helper class maps to the one library's types; `FlatString`'s line separator names `stringOps.lineSeparator` for this reason. No binding of the one library names `systemOps`: `System`'s `getEnvironment` and `getProperty` name `stringOps`, and its `args` names `programArgs` (F-337). `CompilerSystem` still imports `systemOps`' `getArgs` and `getProperty` (`Library/CompilerSystem.fss:13-14`). Checked alone on `ee14222d`, the checker over `System` against the one library reports no error, '### rc=0'; neither stage of the gate reads `System`. No test checks it: the compiled tests check against the compiler's prelude, which declares `StringVector`. Shown by the distance stage with `Library/FlatString.fss`'s `natLineSeparator` naming `systemOps.lineSeparator`: 'FortressBuiltin.StringVector is undefined.', 'File FlatString.fss has 1 error.' Detail: `compile-ladder/rung-string-natives/REPORT.md`, "A site that came, and went"; `compile-ladder/rung-system-natives/REPORT.md`, "The checker over System".

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

Report sections that the entry cites: [S14] `compile-ladder/rung-string-natives/REPORT.md`, "A site that came, and went"; [S15] `compile-ladder/rung-system-natives/REPORT.md`, "The checker over System".

## F-330, changed

- Size: at the base 1404 characters; at the landing 1404 characters; now 1404 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-330 **Walk carries `FortressLibrary`'s `JavaBufferedWriter` in a Java `FortressBufferedWriter`, and `stdOut`, `stdErr`, `Writer` and `BufferedWriter` are plain Fortress objects over it.** The trait's `write`s, `flush` and `close` and its three factories, over a file name, standard output and standard error, are natives on `nativeHelpers/fileOps` (`Library/FortressLibrary.fss:2072-2081`, `:2094-2099`); walk's loader carries the trait by its name through `FortressBuiltin`'s private native object `JavaBufferedWriterObject` (`interpreter/glue/StaticNativeApp.java:70`), and the checker's walk-world table reads `FortressBufferedWriter` and `FortressBufferedReader` as the one library's traits (`compiler/NamingCzar.java:488-489`). A missing file raises the library's `FileNotFoundException`, which a `catch` sees. `BufferedWriter` keeps no buffer of its own: each write, `flush` and `close` passes to the stream it wraps, while its api still takes a size (`Library/Writer.fss:38-44`, `Library/Writer.fsi:24`); a worker chose it, since a buffer in a `var` field would need `atomic` around I/O (climb batch 27's rung W, its decision 8). `FileWriteStream` is a plain `WriteStream` over `JavaBufferedWriter` too, with its `flush` (F-332). Test: `tests/NativeHelperWriterWalk`, `compiler_tests/NativeHelperFamilyWriterCompiled`. Detail: `compile-ladder/rung-io-writer/REPORT.md`, "What changed and why".

Now:

- F-330 **Walk carries `FortressLibrary`'s `JavaBufferedWriter` in a Java `FortressBufferedWriter`, and `stdOut`, `stdErr`, `Writer` and `BufferedWriter` are plain Fortress objects over it.** The trait's `write`s, `flush` and `close` and its three factories, over a file name, standard output and standard error, are natives on `nativeHelpers/fileOps` (`Library/FortressLibrary.fss:2072-2081`, `:2094-2099`); walk's loader carries the trait by its name through `FortressBuiltin`'s private native object `JavaBufferedWriterObject` (`interpreter/glue/StaticNativeApp.java:70`), and the checker's walk-world table reads `FortressBufferedWriter` and `FortressBufferedReader` as the one library's traits (`compiler/NamingCzar.java:489-490`). A missing file raises the library's `FileNotFoundException`, which a `catch` sees. `BufferedWriter` keeps no buffer of its own: each write, `flush` and `close` passes to the stream it wraps, while its api still takes a size (`Library/Writer.fss:38-44`, `Library/Writer.fsi:24`); a worker chose it, since a buffer in a `var` field would need `atomic` around I/O (climb batch 27's rung W, its decision 8). `FileWriteStream` is a plain `WriteStream` over `JavaBufferedWriter` too, with its `flush` (F-332). Test: `tests/NativeHelperWriterWalk`, `compiler_tests/NativeHelperFamilyWriterCompiled`. Detail: `compile-ladder/rung-io-writer/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

Report sections that the entry cites: [S16] `compile-ladder/rung-io-writer/REPORT.md`, "What changed and why".

## F-356, changed

- Size: at the base 1396 characters; at the landing 1396 characters; now 1396 characters, over 600.
- Section now: "Execution model".

At the base:

- F-356 **In the fork/join shape that the library and the compiled runtime give parallel work, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains, and 1.4 to 4.8 times slower with the matrix product stopped at blocks of 16.** The library's range stops its split at 16 elements (`grainSize`, `Library/RangeInternals.fss`; P-175), and its matrix product splits down to single elements (`Library/FortressLibrary.fss:3129-3187`). The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the library's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the library's parallel shape costs time at any thread count, and the matrix product's missing grain is the largest part of the cost. Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

Now:

- F-356 **In the fork/join shape that the library and the compiled runtime give parallel work, a Java model of microGPT's step with unboxed arrays runs 19 to 80 times slower than plain loops at the library's grains, and 1.4 to 4.8 times slower with the matrix product stopped at blocks of 16.** The library's range stops its split at 16 elements (`grainSize`, `Library/RangeInternals.fss`; P-175), and its matrix product splits down to single elements (`Library/FortressLibrary.fss:3131-3189`). The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the library's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the library's parallel shape costs time at any thread count, and the matrix product's missing grain is the largest part of the cost. Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

Report sections that the entry cites: [S17] `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

## F-369, changed

- Size: at the base 1967 characters; at the landing 1967 characters; now 1967 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-369 **A top-level tuple binding compiles: each name is a top-level variable of its element's type, and the right side is evaluated once, at the first read of any name.** The checker gives the tuple that it rebuilds from the checked elements their tuple type, from which each name's thunk reads its own (`scala_src/typechecker/impls/Decls.scala:272-277`); where only some names declare a type and the right side is no tuple expression of as many elements, it checks the right side again against each name's type (`Decls.scala:324-336`). The code generator keeps the right side's value in a hidden class `<Component>$tuple$<first name>` and gives each name its own class, whose initializer takes its element out by the tuple's typed getter (`compiler/codegen/CodeGen.java:6990`); a wildcard binds nothing. Every compiled top-level variable is initialized at its first read, not at load as under walk, so a binding of wildcards alone never evaluates its right side (row 1011). So a model line of this form compiles as written, the model's lines 17 to 19 among them, and a name bound so is typed as a single binding's is: `explorations/run-c4/src/MicroGptFlat.fss:72`, `beta1 m`, is a new checker site against the one library (F-58). Under walk the same right side runs once too: a tuple expression binds each name to its own element, and any other right side binds a temporary at the names' types (F-398). The checker checks a local tuple binding's declared names beside untyped names in the same way (row 1029, fixed; `compiler_tests/LocalTupleBindingMixedTypes`, `XXXLocalTupleBindingMixedRefused`), and a typed tuple binding over an `if` with tuple branches compiles (row 1031, fixed). Tests: `compiler_tests/TopLevelTupleBindingCompiled.test`, `TopLevelTupleBindingImport.test`, `TopLevelTupleBindingMixedTypes.test`, `XXXTopLevelTupleBindingType.test`. Detail: `compile-ladder/rung-tuple-binding/REPORT.md`, "What changed and why" and "The binding as compiled".

Now:

- F-369 **A top-level tuple binding compiles: each name is a top-level variable of its element's type, and the right side is evaluated once, at the first read of any name.** The checker gives the tuple that it rebuilds from the checked elements their tuple type, from which each name's thunk reads its own (`scala_src/typechecker/impls/Decls.scala:272-277`); where only some names declare a type and the right side is no tuple expression of as many elements, it checks the right side again against each name's type (`Decls.scala:324-336`). The code generator keeps the right side's value in a hidden class `<Component>$tuple$<first name>` and gives each name its own class, whose initializer takes its element out by the tuple's typed getter (`compiler/codegen/CodeGen.java:6999`); a wildcard binds nothing. Every compiled top-level variable is initialized at its first read, not at load as under walk, so a binding of wildcards alone never evaluates its right side (row 1011). So a model line of this form compiles as written, the model's lines 17 to 19 among them, and a name bound so is typed as a single binding's is: `explorations/run-c4/src/MicroGptFlat.fss:72`, `beta1 m`, is a new checker site against the one library (F-58). Under walk the same right side runs once too: a tuple expression binds each name to its own element, and any other right side binds a temporary at the names' types (F-398). The checker checks a local tuple binding's declared names beside untyped names in the same way (row 1029, fixed; `compiler_tests/LocalTupleBindingMixedTypes`, `XXXLocalTupleBindingMixedRefused`), and a typed tuple binding over an `if` with tuple branches compiles (row 1031, fixed). Tests: `compiler_tests/TopLevelTupleBindingCompiled.test`, `TopLevelTupleBindingImport.test`, `TopLevelTupleBindingMixedTypes.test`, `XXXTopLevelTupleBindingType.test`. Detail: `compile-ladder/rung-tuple-binding/REPORT.md`, "What changed and why" and "The binding as compiled".

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

Report sections that the entry cites: [S18] `compile-ladder/rung-tuple-binding/REPORT.md`, "What changed and why".

## F-374, changed

- Size: at the base 1770 characters; at the landing 1808 characters; now 1808 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-374 **A compiled object's `var` field lives in a cell that the object holds, and an atomic expression is its body in an atomic block.** On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor; each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or a function expression in the object's method captures the cell. The batch's planner chose the cell as a default, and the curator has not decided it. So an `atomic` block tracks a `var` field (row 319, fixed), and every access of one pays the transaction check, outside `atomic` too (row 641). A field without `var` holds its value and has no check. `atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e` (row 875, fixed), with the block's limits (row 322); a numeral as its value at a place of declared type is refused or fails verification, since the checker carries no declared type into it (row 1043). So a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s. A `value` object with a `var` field, which the specification forbids and nothing refuses (row 112), is not strictly equivalent to another built alike: `V(1) === V(1)` is `false`, since `SEQV` compares the cells by identity. The one library declares one, `Lazy` (`Library/Lazy.fss:18`). Tests: `compiler_tests/AtomicFieldCompiled`, `compiler_tests/VarFieldCapturedCompiled`, `compiler_tests/AtomicExprCompiled`. Detail: `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".

Now:

- F-374 **A compiled object's `var` field lives in a cell that the object holds, and an atomic expression is its body in an atomic block.** On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor; each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or a function expression in the object's method captures the cell. The batch's planner chose the cell as a default, and the curator has not decided it. So an `atomic` block tracks a `var` field (row 319, fixed), and every access of one pays the transaction check, outside `atomic` too (row 641). A field without `var` holds its value and has no check. `atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e` (row 875, fixed), with the block's limits (row 322); a numeral as its value, or in its body's result positions, at a place of declared type converts inside the transaction (`compiler_tests/AtomicExprNumeralArms`, `AtomicExprNumeralBody`). So a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s. A `value` object with a `var` field, which the specification forbids and nothing refuses (row 112), is not strictly equivalent to another built alike: `V(1) === V(1)` is `false`, since `SEQV` compares the cells by identity. The one library declares one, `Lazy` (`Library/Lazy.fss:18`). Tests: `compiler_tests/AtomicFieldCompiled`, `compiler_tests/VarFieldCapturedCompiled`, `compiler_tests/AtomicExprCompiled`. Detail: `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".

History blocks of the range:

- Written by the gather: 2026-11-30 01:58Z · rewritten · from `explorations/compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why" · by climb batch 37 gather: rung K's record.md, "FACTS sentences this change makes false" (cites [S7])

Report sections that the entry cites: [S19] `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why".

## F-380, changed

- Size: at the base 1366 characters; at the landing 1614 characters; now 1614 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-380 **A numeral at the end of a block, or in a tuple, converts where it stands on the compiled path.** At a declared type (a return type, a typed binding, a parameter, an `if`'s other branch) the compiled checker converts a numeral that ends a block after a local declaration, and each numeral element of a tuple, by the type's own coercion of the numeral itself, so the code generator folds it into a constant; such a numeral outside the type's range is refused statically, as at a block's end without a declaration. At a place that fixes no type, a numeral that ends a block after a local declaration or a local function takes a numeral's default type, and so does each numeral element of a tuple there (row 1060, fixed). At such a place, a `try` that ends in numerals keeps the numeral's own type and is refused (row 1074), and so is a `case` or a `try` whose branches are numeral tuples at an untyped tuple binding (row 1075). Tests: `compiler_tests/NumeralEndsBlockAfterDeclarationCompiled`, `BlockEndsInTupleOfNumeralCompiled`, `TupleBindingIfBranchesCompiled`, `NumeralJoinBeyondRange.fss` with `XXXNumeralJoinBeyondRange.test`; `NumeralEndsUntypedBlockCompiled`. Detail: `compile-ladder/rung-numeral-block-end/REPORT.md`, "What changed and why", which names the checker's members; `compile-ladder/rung-numeral-block-end/SKEPTIC.md`, "Findings and fixes".

Now:

- F-380 **A numeral at the end of a block, or in a tuple, converts where it stands on the compiled path.** At a declared type (a return type, a typed binding, a parameter, an `if`'s other branch) the compiled checker converts a numeral that ends a block after a local declaration, and each numeral element of a tuple, by the type's own coercion of the numeral itself, so the code generator folds it into a constant; such a numeral outside the type's range is refused statically, as at a block's end without a declaration. At a place that fixes no type, a numeral that ends a block after a local declaration or a local function takes a numeral's default type, and so does each numeral element of a tuple there (row 1060, fixed). At such a place, a `try` without a `finally` clause that ends in numerals takes their default, after a local declaration too, and so does each element of a `case`'s, a `try`'s or an atomic expression's numeral tuples at an untyped tuple binding (`compiler_tests/NumeralEndsUntypedTryCompiled`, `NumeralTryAfterDeclarationCompiled`, `NumeralTupleBranchesUntypedCompiled`); a `try` with a `finally` clause is typed with the finally block's `()` (row 1156). Tests: `compiler_tests/NumeralEndsBlockAfterDeclarationCompiled`, `BlockEndsInTupleOfNumeralCompiled`, `TupleBindingIfBranchesCompiled`, `NumeralJoinBeyondRange.fss` with `XXXNumeralJoinBeyondRange.test`; `NumeralEndsUntypedBlockCompiled`. Detail: `compile-ladder/rung-numeral-block-end/REPORT.md`, "What changed and why", which names the checker's members; `compile-ladder/rung-numeral-block-end/SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-11-30 01:58Z · rewritten · from `explorations/compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why" · by climb batch 37 gather: rung K's record.md, "FACTS sentences this change makes false" (cites [S7])

Report sections that the entry cites: [S20] `compile-ladder/rung-numeral-block-end/REPORT.md`, "What changed and why"; [S21] `compile-ladder/rung-numeral-block-end/SKEPTIC.md`, "Findings and fixes".

## F-399, changed

- Size: at the base 1361 characters; at the landing 1361 characters; now 1361 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-399 **The dispatch method of a trait's or an object's functional method reads each argument at its own local, wherever self stands.** The method is an instance method of the receiver's class, with self in local 0 and the other arguments after it in their order. `OverloadSet.argumentLocal`, overridden in `ForTraitOrObject`, gives an argument before self's place the local after its own place, for the type tests and the casts alike (`compiler/OverloadSet.java:2357-2363`, `:2495-2508`, `:1538`, `:1876`). A call reaches the dispatch method where the declaration that the top-level dispatch of the name chooses has a more specific one below it in the type, as an inherited one does; a declaration of the type with none below it is called at its exact signature, its body. It does not reach two forms: a generic functional method overloaded beside a plain one, on which the code generator stops first (row 724), and a generic functional method with self not first, which dies at another site (row 594). So an object or trait may overload an inherited functional method with self anywhere. Tests: `compiler_tests/FunctionalMethodOverloadSelfLast`, `FunctionalMethodCoverSelfSecond`, `FunctionalMethodSelfSecondReceiverTested`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-self-not-first-dispatch/REPORT.md`, "What changed and why".

Now:

- F-399 **The dispatch method of a trait's or an object's functional method reads each argument at its own local, wherever self stands.** The method is an instance method of the receiver's class, with self in local 0 and the other arguments after it in their order. `OverloadSet.argumentLocal`, overridden in `ForTraitOrObject`, gives an argument before self's place the local after its own place, for the type tests and the casts alike (`compiler/OverloadSet.java:2361-2367`, `:2499-2512`, `:1538`, `:1876`). A call reaches the dispatch method where the declaration that the top-level dispatch of the name chooses has a more specific one below it in the type, as an inherited one does; a declaration of the type with none below it is called at its exact signature, its body. It does not reach two forms: a generic functional method overloaded beside a plain one, on which the code generator stops first (row 724), and a generic functional method with self not first, which dies at another site (row 594). So an object or trait may overload an inherited functional method with self anywhere. Tests: `compiler_tests/FunctionalMethodOverloadSelfLast`, `FunctionalMethodCoverSelfSecond`, `FunctionalMethodSelfSecondReceiverTested`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-self-not-first-dispatch/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by climb batch 37 review: 2026-11-30 02:48Z · rewritten · by climb batch 37 review: line citations moved by climb batch 37's landed edits, re-read on the landed tree

Report sections that the entry cites: [S22] `compile-ladder/rung-self-not-first-dispatch/REPORT.md`, "What changed and why".

## F-403, changed

- Size: at the base 1749 characters; at the landing 1844 characters; now 1844 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-403 **The one library declares `EQV` (`≡`) and `NEQV` (`≢`) over two booleans, as top-level operators beside `<->`; walk and the compiled path under the one library run them, and on a program's own objects each is a type error.** `EQV`'s body is `if a then b else NOT b end`, which calls no `=`, and `NEQV`'s is `NOT (a EQV b)`, the specification's definition of `≢` (`Specification/basic-lib/Fortress.NegatedOperators.tex`). The specification and the compiler's prelude write both as methods of `Boolean`; the one library keeps its own form, top-level operators, for the boolean operators, within P-37; that form is a default of the batch's plan, which the curator has not decided. Under walk `a ≡ b` for two objects of a program's type stops at the call, 'Unification error: Closure/Constructor for EQV param 1 (a:Boolean) got arg Pt of type Pt', and compiled it is refused, 'Could not check call to operator EQV'. Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. No gated program and no line of microGPT imports `AplCore`. That one overload set is the one that P-181 asks: every visible declaration of the name. Under walk an equivalence operator that nothing declares, as `APPROX`, still loads and stops at its call with an internal error (row 1118). Tests: `tests/BooleanEquivalenceWalk.fss`, `one_library_tests/OneLibraryBooleanEquivalence.test`. Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, "What changed and why" and "Row 184's own program, and the other programs".

Now:

- F-403 **The one library declares `EQV` (`≡`) and `NEQV` (`≢`) over two booleans, as top-level operators beside `<->`; walk and the compiled path under the one library run them, and on a program's own objects each is a type error.** `EQV`'s body is `if a then b else NOT b end`, which calls no `=`, and `NEQV`'s is `NOT (a EQV b)`, the specification's definition of `≢` (`Specification/basic-lib/Fortress.NegatedOperators.tex`). The specification and the compiler's prelude write both as methods of `Boolean`; the one library keeps its own form, top-level operators, for the boolean operators, within P-37; that form is a default of the batch's plan, which the curator has not decided. Under walk `a ≡ b` for two objects of a program's type stops at the call, 'Unification error: Closure/Constructor for EQV param 1 (a:Boolean) got arg Pt of type Pt', and compiled it is refused, 'Could not check call to operator EQV'. Under walk, a program that imports the APL experiments' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library's two: its own calls give the values that they gave without the library's two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. No gated program and no line of microGPT imports `AplCore`. That one overload set is the one that P-181 asks: every visible declaration of the name. Under walk a program that applies an equivalence operator that nothing declares, as `APPROX`, is refused at load, as the compiled path refuses it statically: 'Operator APPROX is not defined.' (`tests/UndeclaredChainOperatorWalk.fss`). Tests: `tests/BooleanEquivalenceWalk.fss`, `one_library_tests/OneLibraryBooleanEquivalence.test`. Detail: `compile-ladder/rung-boolean-equivalence/REPORT.md`, "What changed and why" and "Row 184's own program, and the other programs".

History blocks of the range:

- Written by the gather: 2026-11-30 02:02Z · rewritten · from `explorations/compile-ladder/rung-front-end-build/REPORT.md`, "What changed and why, row by row" · by climb batch 37 gather: rung P's record.md, "Sentences of FACTS entries that the change makes false" (cites [S23])

Report sections that the entry cites: [S24] `compile-ladder/rung-boolean-equivalence/REPORT.md`, "What changed and why".

## F-412, added

- Size: at the base none; at the landing 1215 characters; now 1215 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-412 **The compiled export check meets an api's field by a getter, and a settable one by a getter and a setter; it compares `bool` and `opr` static arguments, and an object's value parameter names.** A field that is not `hidden` is met by a component getter of its name and type with no parameters, and one written `settable` or `var` also needs a setter of its name taking the field's type; a `hidden` field is met by a field only. Two `bool` static arguments are equal by value or name, two `opr` ones by operator; `dim` and `unit` ones never (row 26). An object's value parameters match only with the same names in the same order; a function's names do not count. So rows 842, 768 and 839 are fixed, and the export rule of `Specification/basic/components/source-code.tex`, "Export Statements", holds for these on the compiled path. Tests: `compiler_tests/ExportFieldByGetter`, `ExportFieldByGetterRead`, `ExportSettableFieldByAccessors`, `XXXExportSettableFieldGetterOnly`, `ExportBoolStaticArg`, `ExportOprStaticArg`, `XXXExportBoolStaticArgDiffers`, `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`. Detail: `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-11-30 01:58Z · added · from `explorations/compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why" · by climb batch 37 gather: rung K's record.md, For FACTS, first entry (cites [S7])

Report sections that the entry cites: [S25] `Specification/basic/components/source-code.tex`, "Export Statements"; [S7] `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why".

## F-413, added

- Size: at the base none; at the landing 1113 characters; now 1113 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-413 **A numeral that ends a `try`, a `case` or `try` of tuples, or an atomic expression's body, takes its place's type or its default on the compiled path.** At a declared type the numerals in an `atomic` or `tryatomic` body convert, inside the transaction; at an untyped binding a `try` without a `finally` clause ending in numerals, and a `case`, a `try` or an atomic expression of numeral tuples bound to a tuple of names, take the numerals' defaults (rows 1074, 1075 and 1043 fixed). The four numeral joins of `impls/Functionals.scala` each pass an atomic and a `tryatomic` expression to its body, as they pass a `do`. A `try` with a `finally` clause is still typed with the finally block's `()` (row 1156). Tests: `compiler_tests/NumeralEndsUntypedTryCompiled`, `NumeralTryAfterDeclarationCompiled`, `NumeralTupleBranchesUntypedCompiled`, `AtomicExprNumeralArms`, `AtomicExprNumeralBody`, `TryAtomicExprNumeralArms`. Detail: `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; the `tupleJoin` cases: `compile-ladder/rung-checker-small-defects/SKEPTIC.md`, "Findings and fixes".

History blocks of the range:

- Written by the gather: 2026-11-30 01:58Z · added · from `explorations/compile-ladder/rung-checker-small-defects/SKEPTIC.md`, "Findings and fixes" · by climb batch 37 gather: rung K's record.md, For FACTS, second entry, with the skeptic's tupleJoin cases (170010fb1b) and row 1156 (cites [S26])

Report sections that the entry cites: [S7] `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; [S26] `compile-ladder/rung-checker-small-defects/SKEPTIC.md`, "Findings and fixes".

## F-414, added

- Size: at the base none; at the landing 1203 characters; now 1203 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-414 **The compiled path runs an all-opr generic object, a repeated `extends` entry, a tuple-typed local `var`, a dispatched arm bounded by a generic instance, and `Any` inside a tuple or arrow static argument of an `extends` clause; the wrapper generator skips private methods.** `Op[\+\]()` prints `Op[\+\]`, and an opr that names its object's operator method runs it (row 366 fixed; walk dies on that form, row 1157); `object Twice extends { Tr, Tr }` loads as a `Tr` (row 790); `var m: (Wide, ZZ32)` holds an assigned tuple (row 396); `f[\A extends Vctr[\ZZ32,3\]\]` and `f[\A extends Vt[\ZZ32,Three\]\]` beside `f(x: Any)` dispatch (row 413); `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile (row 889; a nested tuple or arrow element still crashes, row 1158); a helper class's private method with an unmapped type no longer stops its import (row 368's private half; a public one still does). Tests: `compiler_tests/OprParamOnlyObjectCompiled`, `DuplicateExtendsEntry`, `TupleLocalVarCompiled`, `NatBoundDisp`, `TypeBoundDisp`, `ExtendsGenericAtTupleOfAny`, `NativeHelperPrivateUnmappedCompiled`. Detail: `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, sections 1 and 7.

History blocks of the range:

- Written by the gather: 2026-11-30 01:59Z · added · from `explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why" · by climb batch 37 gather: rung G's record.md, "FACTS entry earned" (cites [S1])

## F-415, added

- Size: at the base none; at the landing 908 characters; now 908 characters, over 600.
- Section now: "The library's arrays and algebra".

Now:

- F-415 **Under walk a native array's subscript checks its bounds and raises the library's `FailCalled`, and a test asserts such a library failure only as a stop at load.** `PrimitiveArray`, `PrimImmutableArray` and `PrimImmutableRR64Array` subscript through ReadableArray1's `offset` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:19`, `:29`, `:39`), so `array[\String\](2)[5]` raises 'Index of dimension 1 out of bounds; got 5 which is not in 0#2', which a `catch` sees, as a vector's does (row 932 fixed). Since `fail` prints `FAIL:` before it throws (`Library/FortressLibrary.fss:54-57`) and the harness fails a plain test whose output holds `FAIL`, a walk test of such a failure stops the load from a plain top-level initializer with `load_exception_contains=FailCalled`. Test: `tests/NativeArraySubscriptBoundsWalk`. Detail: `compile-ladder/rung-library-arrays-strings/REPORT.md`, section 1.8.

History blocks of the range:

- Written by the gather: 2026-11-30 02:01Z · added · from `explorations/compile-ladder/rung-library-arrays-strings/REPORT.md`, "1. What changed, row by row" · by climb batch 37 gather: rung A's record.md, FACTS (cites [S3])

## F-416, added

- Size: at the base none; at the landing 1887 characters; now 1887 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-416 **The front end accepts a `dim` without its `default` clause and an object expression's own members, refuses under walk an undeclared operator in a chain, and deletes a grammar run's parser folder at exit.** A `dim Length` gives the declaration no default unit (row 27); the compiled checker still refuses any `dim` (row 26). An object expression's getter at the end of a `do` block is the object's getter (row 128), and its fields are its own names, not top-level ones, so two object expressions may each declare `data` beside a top-level `data` (row 127). An object declaration's members after a method whose body is an object expression are still checked as the object's, and an object expression in a trait's method may declare a `var` field, as an object may. A local function after a nested block is checked as a local function, so `private f()` there is refused, as before any nested block. Under walk `x APPROX y` with no `APPROX` declared is refused at load, as the compiled path refuses it statically: 'Operator APPROX is not defined.' (row 1118). `RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks leaves one (row 702). The walk harness counts no refusal of the parser's syntax check as a refusal at load (row 1160). Tests: `tests/DimWithoutDefaultWalk.fss`, `tests/ObjectExprGetterInBlockWalk.fss`, `tests/ObjectExprVarFieldInTraitWalk.fss`, `compiler_tests/XXXLocalFnModifierAfterNestedBlock.test`, `tests/ObjectExprFieldNamesWalk.fss`, `tests/UndeclaredChainOperatorWalk.fss`, `compiler_tests/XXXObjectMethodAfterObjectExpr.test`, `syntax_abstractions/rats/RatsTempDirJUTest.java`. Detail: `compile-ladder/rung-front-end-build/REPORT.md`, "What changed and why, row by row"; the `inTrait` save and the `forBlock` test: `compile-ladder/rung-front-end-build/SKEPTIC.md`, "Fixes and corrections".

History blocks of the range:

- Written by the gather: 2026-11-30 02:02Z · added · from `explorations/compile-ladder/rung-front-end-build/REPORT.md`, "What changed and why, row by row" · by climb batch 37 gather: rung P's record.md, "FACTS entry" (cites [S23])

Report sections that the entry cites: [S23] `compile-ladder/rung-front-end-build/REPORT.md`, "What changed and why, row by row"; [S27] `compile-ladder/rung-front-end-build/SKEPTIC.md`, "Fixes and corrections".

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md, "1. What changed, and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md#1. What changed, and why'`

explorations/compile-ladder/rung-codegen-runtime-small-defects/REPORT.md:13-37, 3982 bytes, cut at 2500.

~~~~
## 1. What changed, and why

Each row has its own commit, test first, in the section's order.

| row | commit | file and member | change |
|---|---|---|---|
| 790 | 2cd6969a38 | `NamingCzar.extendsClauseToInterfaces` (`NamingCzar.java:914-916`) | the array of interface names goes through a `LinkedHashSet`: a repeated name is dropped, the first kept in its place. Both callers (`CodeGen.java:5029`, `:6058`) read only the array and its first element. |
| 396 | b064b44a98 | `LocalMutableVar.pushValue`, `MutableTaskVarCodeGen.pushValue` (`VarCodeGen.java:560`, `:743`), new `castCellValue` (`:455-462`) | a tuple-typed cell value is cast by `generalizedCastTo(mv, jvmBoxedTypeName(type))`, the boxed tuple class, where `CHECKCAST jvmTypeDesc(type, false)` named the element descriptors. The store side needed nothing: the test assigns and reads. |
| 413 | cdf52976b6 | `OverloadSet.generateRTTIfromStaticType`, `isGeneric` (`OverloadSet.java:1912-1922`, `:1941-1942`) | the measured six-line patch, by hand at today's lines: a literal size argument by `MethodInstantiater.sizeReference`; the stem's RTTI factory by `CodeGen.stemFromId` and `Naming.stemClassToRTTIclass` in place of the instance descriptor's; an `IntArg` holding an `IntRef` is generic. |
| 889 | b361ed31c5 | `CodeGen.generateTypeReference` (`CodeGen.java:6755-6756`, `:6784-6785`) and new `generateAnyTypeReference` (`:6693-6699`) | a tuple's or an arrow's `AnyType` element is emitted as the singleton of `Any`'s RTTI class, the plain argument's case, where it was passed back with a null name. |
| 368 | 12b36526f7 | `FortressMethodAdapter.visitMethod` (`FortressMethodAdapter.java:262-264`) | a method whose access has `ACC_PRIVATE` is skipped, as `<init>` and `<clinit>` are. No wrapper can call another class's private method. |
| 366 | c4c80302ad | `MethodInstantiater.rttiReference` (`MethodInstantiater.java:131-136`) | where no static argument is left after the opr ones are moved into the stem's name, the stem's RTTI singleton is read, as the non-generic branch reads it, where `factory()` was called. |
| spec | cc525a4713 | `Specification/appendices/changes.tex:6615-6616` | the clause on row 366 removed; the clause on bool kept. With it the new expected failure `tests/XXXOprParamMethodWalk.fss` (row 1157). |
| list | c6ce27eb19 | `explorations/compile-ladder/gate/suite-compiled.tsv` | five programs moved from the prelude to the one library (section 6). |

The tests, each promoted from its `XXX` test (old name, 
~~~~

## [S2] .claude/skills/coordinator/references/batch.md, "The checker count and the distance"

`facts-extract.sh 'doc:.claude/skills/coordinator/references/batch.md#The checker count and the distance'`

.claude/skills/coordinator/references/batch.md:58-65, 711 bytes.

~~~~
## The checker count and the distance

Until the switch-over lands, the gate of every batch reports the checker count and the distance. Neither turns the gate red.

- If a rung's test is the checker count or the distance, it takes the last landed gate's tables as its starting values.
- If every file that a rung changes lies outside what the two measures read, the rung runs neither and lists those files (`STAGE_BLIND`). Its skeptic checks the list against the branch's diff.
- The review after the batch ties every new or risen row of the count's table to a named rung edit.
- The post-batch review lists each line of the team's tests that a rung rewrote to keep its checked value, with its before and after.
~~~~

## [S3] explorations/compile-ladder/rung-library-arrays-strings/REPORT.md, "1. What changed, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-arrays-strings/REPORT.md#1. What changed, row by row'`

explorations/compile-ladder/rung-library-arrays-strings/REPORT.md:11-24, 7042 bytes, cut at 2500.

~~~~
## 1. What changed, row by row

Each row has its own commit, its test with it. Row 932 has a second commit, for its test (section 1.8), and `492acf7890` adds the expected failure of a defect that row 355's fix uncovered (section 6, D3).

1. **Row 808, a shifted `Array2`'s slice** (`c4077b9645`). `SubArray2.subarray` (`Library/FortressLibrary.fss:3083`) computed `index(on0 - bo0, on1 - bo1)`, subtracting the output's base; it now computes `index(on0 - b0, on1 - b1)`, the object's own base, as `__SimpleSubArray1.subarray` subtracts its own `b0` (`:2763`). The expected failure `tests/XXXArray2ShiftedSlice.fss` is promoted to `tests/Array2ShiftedSlice.fss`, and the test now also shifts a shifted array, a slice, a column of the plain array, a row of the plain array, and a column of the shifted array (F-279's cases, `Col` and `Row` at `:3093`, `:3104`). All pass after the fix: the fix covers every case F-279 names for `Array2`. What it does not cover: `Array3` has no `SubArray3` override of this kind (the row's own words), so nothing there was measured or changed.
2. **Row 607, `FlatString.rangeContains`** (`19b5c0ff2f`). `Library/FlatString.fss:115` is now `BIG ∨ [i ← self.bounds[r]] (self.get(i) = c)`, in the file's own spelling of the big operator and the generator (`Library/String.fss:429`). `CatString.rangeContains` (`Library/String.fss:128-133`) and `SubString`'s `∈` (`:426-436`) answer through it. `tests/StringPieces.fss:74-75` assert `true` where they pinned `false`, and `:76-77` add the row's `CatString` case.
3. **Row 603, the mapped sequential range's reverse** (`82dfaefa10`). `SimpleMappedSeqIndexed` declares `getter reverse(): Indexed[\F,I\] = SimpleMappedIndexed[\E,F,I\](g0.reverse, f0)` (`Library/FortressLibrary.fss:4584`) and its header in the api's object (`Library/FortressLibrary.fsi:2571`). `tests/RangeDeclarations.fss:58` asserts `mapped(6,4,2,0)` where it pinned `SimpleReversedIndexed(mapped(seq(0,2,4,6)))`; `:59-60` add `seq(0:6:2).map(x + 1).reverse`, `mapped(7,5,3,1)`, and its elements in order.
4. **Row 109, `Matrix`'s `pmul`** (`9ea113dd30`). `trait Matrix` declares `pmul(v: Matrix[\T,s0,s1\]): Matrix[\T,s0,s1\] = cast[\Matrix[\T,s0,s1\]\](ivmap[\T\](fn (i:(ZZ32,ZZ32), e:T):T => e v.get(i)))` beside its `scale` (`Library/FortressLibrary.fss:3129-3130`), and its header (`Library/FortressLibrary.fsi:1900`). `tests/VectorMatrixCastsWalk.fss:89-92` assert it on a 2 by 2 and `:143-145` on a 2 by 3, at the eight number types.
5. **Row 8
~~~~

## [S4] explorations/compile-ladder/rung-default-rendering/REPORT.md, "The repair round"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-default-rendering/REPORT.md#The repair round'`

explorations/compile-ladder/rung-default-rendering/REPORT.md:50-58, 4806 bytes, cut at 2500.

~~~~
## The repair round

**The finding.** The skeptic measured that the rung's first native changed two renderings that already worked: on the rung tree `x: RR32 = 1.5; println(x)` printed `RR32` and `[RR32]` where the base tree and walk print `1.5` and `[1.5]`, and a `StringVector` holding `a`, `b` printed `StringVector` where the base default printed `[a b ]` (`probes/skeptic/differentials.txt:207-208`, `:214-217`; walk `:222-223`). The cause: `FRR32` and `FStringVector` are the only 2 of the 17 value classes in `compiler/runtimeValues/` whose Fortress trait declares no `asString` (`trait RR32`, `CompilerBuiltin.fss:988-990`; `trait StringVector`, `:1150-1155`) and whose Java class declares none either (`FRR32.java`; `FStringVector.java:34` spells it `asSring`). I re-tabulated all 17 (a Java `asString()`, else the line of the trait's `getter asString`): only these two have neither. So the base default `jAsString(self)` (`a.toString()`) reached their own `toString`, and the rung's `jTypeName(self)` did not. `Specification/basic-lib/objects.tex:117-122` (read `:100-140`) settles it against the rung tree: `RR32` does not textually represent `1.5`. It also broke the batch record's interop rule (`explorations/coordinator/CLIMB-BATCH-3.md:134`), and made the first report's sentence "a Java caller's `toString()` of a Fortress object now shows what `println` shows" false for these two classes.

**The decision (the judge's, JUDGE.md section 3), executed.** A value whose class renders itself in Java keeps that rendering; every other value renders as its Fortress type name. It is detected by the declaring class of `toString`, not by a table and not by the package: `defaultAsString` is bound, and `typeName` is kept pure for row 363's future `ilkName`. The judge's three rejected alternatives, and why: a package test (`getClass().getName()` under `…runtimeValues.`) carries a hidden precondition, that every class in that package overrides `toString`; two `getter asString()` declarations on `trait RR32` and `trait StringVector` are the shape the prelude uses for their neighbours (`CompilerBuiltin.fss:930` for `RR64`, `:1112` for `ZZ32Vector`), but `CLIMB-BATCH-3.md:164` forbids a new declaration in `CompilerBuiltin` in this batch and `FStringVector` has no usable `asString` to bind; folding the fallback into `typeName` would leave no pure type-name function for row 363.

**Where the judge's native was wrong against the source.** JUDGE.md section 5 step 1 gives the helper 
~~~~

## [S5] explorations/compile-ladder/rung-natives-compiled/SKEPTIC.md, "My programs, old against new"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-compiled/SKEPTIC.md#My programs, old against new'`

explorations/compile-ladder/rung-natives-compiled/SKEPTIC.md:21-33, 3565 bytes, cut at 2500.

~~~~
## My programs, old against new

Commands, from `tmp/rung-natives-compiled/skeptic/p/`: the new code `$FORTRESS_HOME/bin/fortress compile P.fss`, `... run P` and `... P.fss` (walk) with `FORTRESS_CACHES` and `-Dfortress.caches` a private copy of the worktree's caches; the old code `/home/user/fortress-base23/explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base23 /home/user/fortress-natives-compiled/tmp/old-caches compile P.fss`, `... run P` and `... P.fss`.

- `SkBind.fss`: a zero-argument helper (`simpleOverload.bar`), a three-argument one (`stringOps.substring`), two Java overloads of different arity under one alias (`simpleOverload.duo(String)`, `duo(int,int)`), a top-level `opr OPLUS`, a trait's getter and functional `opr OTIMES`, a generic object's dotted method, an overflow caught. New, compiled, at `FORTRESS_THREADS=1` and `=4`, the same lines: 'bar', 'bc', 'baz q', 'baz 9', '7', 'Box', 'true', 'false', 'GBox[\ZZ32\]' twice, '-1', 'PASS'. Old, compiled: 'Variable builtinPrimitive is not defined.' at each binding. Walk, old: 'JavaString is undefined.' (walk's world has no `JavaString`).
- `SkBindW.fss` (`less` and `OPLUS` over `ZZ32`): walk old and new, the same, 'Native class com.sun.fortress.nativeHelpers.simpleIntArith.intLT not found.', rc 1 (the switch keeps walk off; rung W's loader is not here). New, compiled: 'true', '7', 'PASS'.
- `SkApi.fsi`, `SkApi.fss` and `SkUse.fss`: helper bindings in an exporting component, used from another. New: compile rc 0, link rc 0, run 'true', 'false', 'true', 'false', 'PASS' at 1 and 4 threads. Old: 'Variable builtinPrimitive is not defined.' twice.
- `SkMixed.fss`: a written `import java com.sun.fortress.nativeHelpers.{simpleIntArith.intLT => jLT}` beside a binding of the same helper. New, compiled: 'true', 'false', 'PASS'. Old: 'Variable builtinPrimitive is not defined.' at the binding.
- `SkErr.fss`: a misnamed class, then a misnamed method. New: 'builtinPrimitive names no static helper: com.sun.fortress.nativeHelpers.simpleIntArithX.intOverflowingAdd', 'File SkErr.fss has 1 error.' Old: 'Variable builtinPrimitive is not defined.' twice, 'File SkErr.fss has 2 errors.'
- `SkVarargs.fss`: a varargs declaration naming a helper. New and old: 'Variable builtinPrimitive is not defined.'
- `SkWalkJava.fss`: a written `import java ... {simpleIntArith.intLT => jLT}` and `println(jLT(1, 2))`, `println(jLT(3, 2))`. Compiled, old and new: 'true', 'false'. **Walk, old**: 'FortressBuiltin.ZZ32 is undef
~~~~

## [S6] explorations/compile-ladder/rung-codegen-walls/REPORT.md, "1. What changed, and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-codegen-walls/REPORT.md#1. What changed, and why'`

explorations/compile-ladder/rung-codegen-walls/REPORT.md:9-18, 3508 bytes, cut at 2500.

~~~~
## 1. What changed, and why

Three changes in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, and one helper that the second needs, nothing else of the original tree:

- `generateTypeReference`, its `AnyType` branch (base `:5795-5796`, now `:5845-5851`): it was empty and fell through to the throw 'Only handling some static args of generic types in extends clause' (base `:5802`). It now calls `generateTypeReference` with Any's own name, `NodeFactory.makeId(span, WellKnownNames.anyTypeLibrary(), WellKnownNames.anyTypeName)`, and no static arguments, and continues, as the `TraitType` branch does for a trait (`:5835-5837`). For a name without static arguments the method emits `GETSTATIC <its RTTI class>.ONLY` (`:5759-5767`), here `fortress/AnyType$Any$RTTIc.ONLY`, the field that the bootstrap class declares (`ProjectFortress/src/fortress/AnyType.java`, `RTTIc.ONLY`). The `BottomType`, `SelfType` and `AbbreviatedType` branches stay empty, each still ending in the throw (`:5833-5834`, `:5843-5844`, `:5852-5853`, throw `:5857`).
- `forTry` (base `:2019-2073`, now `:2019-2087`): the throw 'NYI: Forbid clauses are not yet implemented' (base `:2029-2030`) is gone. After the catch clauses, which are unchanged, each type of the forbid clause is tested in turn, as a catch clause tests its type (`DUP`, `FException.getValue`, `InstantiatingClassloader.generalizedInstanceOf`, `IFEQ`); on a match the exception's value is passed to `throwForbiddenException`. The rethrow (`ATHROW`) and the label `done` move out of the `if (catchClauses.isSome())` block (`:2041`, `:2078-2081`) and are emitted when the try has a catch clause or a forbid clause, so a try with neither emits what it emitted before.
- `throwForbiddenException` (new, `:2089-2122`): with the exception's value on the stack, it finds `ForbiddenException`'s constructor in the api index of `WellKnownNames.fortressLibrary()` (the component's own index when it is that library), takes its parameter type and its result, casts the value to the parameter's class, calls the constructor's static method through `idToPackageClassAndName` and `NamingCzar.jvmMethodDesc`, as a source call of `ForbiddenException(e)` is emitted, wraps the result in an `FException` as `forThrow` does (`NEW`, `DUP_X1`, `SWAP`, `INVOKESPECIAL`) and throws it. The api's own types are named unqualified in its index, so the descriptor is made with the library's api as the default: with the program's api the first run asked for `ForbidC
~~~~

## [S7] explorations/compile-ladder/rung-checker-small-defects/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-small-defects/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-small-defects/REPORT.md:11-22, 4483 bytes, cut at 2500.

~~~~
## What changed and why

Each row has its own commit, test first; the test and the fix share it.

1. **Row 842, commit f7638f1582.** `ExportChecker.scala:893-955` adds `fieldByAccessors`, `standsForField`, `needsSetter`, `isGetterFor` and `isSetterFor`. `handleOne` (`:851-853`) takes an api field that is not `hidden` as met when the component has a getter of each name, with no static or value parameters and the field's type, and, where the field is `settable` or `var`, a setter of that name with one value parameter of the field's type and no return type or `()`; `allAbstractsMadePublic` (`:811`) takes such a getter or setter as declared by the api's field. A `hidden` field keeps today's match, by a field. The base refused the pair twice: 'due to different field x' and 'Asbtract method x @ ... is not declared in the API'. Tests: `ExportFieldByGetter` (promoted from `XXXExportFieldByGetter`; its api and component gain `mk(): T` and `object O`, for the client), `ExportFieldByGetterRead` (a client of the api reads `mk().x` through the getter, compiled and run: 7, PASS), `ExportSettableFieldByAccessors`, `XXXExportSettableFieldGetterOnly` (a settable field with a getter alone stays refused).
2. **Row 768, commit b5b545755f.** `equalStaticArgs` (`ExportChecker.scala:671-682`) gains an `SBoolArg` case, through the new `equalBoolExprs` (`:685-691`: two `BoolBase`s by value, two `BoolRef`s by name), and an `SOpArg` case by `equalIdOrOps`, each with `lifted`; dimension and unit arguments stay unequal, row 26. The header's list of ignored static arguments (`:73-74`) now names only `DimArg` and `UnitArg`. The `opr` case was tested first: `ExportOprStaticArg` was refused on the base ('does not define all declarations in ExportOprStaticArg'), so the case was built. Tests: `ExportBoolStaticArg` (promoted), `ExportOprStaticArg`, `XXXExportBoolStaticArgDiffers`.
3. **Row 839, commit 3ed03028ca.** `equalOptListParams` (`ExportChecker.scala:722-734`), used only for an object's header (`:372`, `:753`), compares the two lists' parameter names in order by `equalNames`; functions keep `equalListParams`. Tests: `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`; `ExportVarObjectParameter` stays green.
4. **Row 1074, commit f6cc06a073.** `joinNumerals` (`Functionals.scala:1476-1477`) gains `case STry(_, body, catchC, _, None) => all(body :: <the catch clauses' bodies>)`. Tests: `NumeralEndsUntypedTryCompiled` (promoted, now `link` and `run`), and `NumeralTryAfte
~~~~

## [S8] explorations/compile-ladder/rung-checker-small-gaps/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-small-gaps/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-small-gaps/REPORT.md:11-20, 4087 bytes, cut at 2500.

~~~~
## What changed and why

Four gaps of the compiled checker, repaired in the order the brief gives, each test first.

1. **Row 1060, a block's numeral at an untyped binding** (commit 9df73b2d1b). The checker's default for a numeral at a place that fixes no type (`defaultNumeral`, `Functionals.scala:1259`) finds the numerals in a join's result positions through `joinNumerals`, and a tuple of them through `tupleJoin`. Neither had a case for a local declaration or a local function, whose body holds the rest of the block, so `x = do k: ZZ32 = 3; 4 end` left `x` a `NaturalNumeral[\1,10,4\]`, and `y: ZZ32 = x` died at run time. `joinNumerals` now reads a `LetExpr`'s body (`Functionals.scala:1332-1333`), and `tupleJoin` a `LocalVarDecl`'s and a `LetFn`'s (`:1290-1294`), as `numeralResult` (`:1317`) and `joinInto` (`:1373-1376`) do since row 1014's repair. The precedent's file has four members that walk a join's result positions; it repaired two, and this rung the other two.
2. **Row 1005, a subscript followed by a superscript** (commit d7ec58bdf3). The parser builds a `MathPrimary` of two or more math items for `x[5]^2`, and the checker reassociates it (`Operators.scala`, `checkExprOperators`, case `SMathPrimary`). Where every item applied in turn to the front, the reassociation left one application and no element after it; the checker then tried a juxtaposition of that one element, which no declaration takes, and returned the application unchecked, so the compile stopped: 'Result of typechecking still contains intermediate nodes.' The checker now checks that one application at the expected type (`Operators.scala:360-362`). With that, the code generator stopped on the subscript: 'Should not be a subscriptExpr here in codegen!' (`compiler/codegen/CodeGen.java:5729`), because the desugaring before the checker writes every subscript expression as a call of the subscript operator's method (`AssignmentAndSubscriptDesugarer.scala:75-80`) and the reassociation wrote a subscript expression. The reassociation now writes the call as the desugarer does (`Operators.scala:313-321`). The same repair compiles a subscript after a subscript, `g[1][2]`, which stopped the compile with the same message on the base (probe below), and `Maker.f()[5]^2`.
3. **Row 1029, a local tuple binding's declared name** (commit 102b1cd1fc). Where only some names of a local tuple binding declare a type and the right side is no tuple expression of as many elements, the checker typed the other names fr
~~~~

## [S9] explorations/compile-ladder/rung-natives-float/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-float/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-float/REPORT.md:15-21, 3035 bytes, cut at 2500.

~~~~
## What changed and why

- `ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java:51`, `javaFor`: `if (t.equals("RR64") || t.equals("Float")) return double.class;`. A `Float` is walk's run-time `RR64` (`FFloat`); `unbox` reads a Java `double` from any value by `getFloat()` (`:196`), and `box` makes an `FFloat` of a `double` whatever the declared name (`:218`), so the one line is the whole carry, for a parameter and for a result. Twelve of the 30 declare a parameter `Float`; without the line walk refuses the library at load.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:55-193`, `value object Float`, 30 strings, each the one line after its header, one line for one: `asString` and `asExprString` (`:56`, `:58`, `doubleToString`), `opr |self|` (`:80`, `doubleAbs`), `=`, `<`, `<=`, `>`, `>=` (`:82`, `:86`, `:88`, `:90`, `:92`; `doubleEQ`, `doubleLT`, `doubleLE`, `doubleGT`, `doubleGE`), the unary `-` (`:102`, `doubleNeg`), `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/` (`:104`, `:106`, `:108`, `:110`, `:113`, `:115`; `doubleAdd`, `doubleSub`, `doubleMul` three times, `doubleDiv`), `SQRT` (`:117`, `doubleSQRT`), `^` at a `Float` and at an `RR64` exponent (`:155`, `:159`, `doublePow`), `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `log`, `exp` (`:165` to `:181`, `doubleSin` to `doubleExp`), `floor`, `ceiling` (`:183`, `:187`), `truncate`, `round` (`:191`, `:193`, `doubleTruncate`, `doubleRound`, at `ZZ64`, fork 11). Each line is the families table's (`families-base.tsv`, 30 of 30 checked by script); the edit's changed lines equal the patch's, 62 of them (`diff` of the two sorted sets prints nothing).
- Left on their glue classes, as the brief gives: `isNaN`, `isInfinite`, `rawBits`, `nextUp`, `nextDown`, `narrow`, `=/=`, `MIN`, `MAX`, the 18 directed roundings, `^` at an `RR32` and at an `AnyIntegral` exponent, `atan2`, `|\self/|` and `|/self\|`: 32. The 33rd `Float$Pow` string of the file, `:329`, is `RR32`'s `^` at a `Float` exponent, not `Float`'s.
- Counted over the library's one-line strings (`git grep -h -o 'builtinPrimitive("com.sun.fortress.nativeHelpers' -- Library ProjectFortress/LibraryBuiltin | wc -l`): 21 on the base, 51 on this tree; the strings under `com.sun.fortress.interpreter`, 392 and 362. By F-32's count of 449 live bindings: 51 name a helper and 398 a glue class, with this rung alone.
- Tests: `ProjectFortress/tests/NativeHelperFamilyFloatWalk.fss` (the walk guard, 146 assertions over the 30 on the worker's head, 22
~~~~

## [S10] explorations/compile-ladder/rung-natives-float-bits/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-float-bits/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-float-bits/REPORT.md:15-23, 4107 bytes, cut at 2500.

~~~~
## What changed and why

- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleDoubleArith.java:136-246`: 28 public static helpers at the class's end, each one line that returns what its glue class's `f` returns (`ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/Float.java:94-98`, `:136-242`, `:250-254`, `:280-290`, `:394-434`): `doubleIsNaN` and `doubleIsInfinite` (`Double.isNaN`, `Double.isInfinite`), `doubleRawBits` (`Double.doubleToRawLongBits`, a `long`), `doubleNextUp` and `doubleNextDown` (`DirectedRounding.nextUp`, `nextDown`), `doubleToFloat` (`(float) a`, a `float`), `doubleNE` (`a != b`), `doubleMin` and `doubleMax` (`Math.min`, `Math.max`), the ten NaN-free roundings and roots `doubleAddUpNoNaN`, `doubleSubUpNoNaN`, `doubleMulUpNoNaN`, `doubleDivUpNoNaN`, `doubleSqrtUp`, `doubleAddDownNoNaN`, `doubleSubDownNoNaN`, `doubleMulDownNoNaN`, `doubleDivDownNoNaN`, `doubleSqrtDown` (`DirectedRounding.addUpNoNaN` to `sqrtDown`), the eight IEEE ones `doubleAddUp` to `doubleDivDown` (`DirectedRounding.addUp` to `divideDown`), and `doubleFromRawBits` (`Double.longBitsToDouble`). Each is named `double` and its glue class's name, as the sample's `doubleAddUpNoNaN`; `narrow` and `=/=` take the brief's `doubleToFloat` and `doubleNE`, beside `floatToDouble` and `doubleEQ`. `DirectedRounding` is named in full, as the sample does, so that nothing but the class's end changes. Every parameter and result is `double`, `float`, `long` or `boolean`, which the compiler prelude's wrapper maps, and the prelude's library order made its five jars with the new methods in the wrapper.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:61-153`, `value object Float`, 27 strings, each the one line after its header, one line for one: `isNaN` `:61`, `isInfinite` `:64`, `rawBits` `:67`, `nextUp` `:71`, `nextDown` `:74`, `narrow` `:78`, `=/=` `:84`, `MIN` `:96`, `MAX` `:98`, `PLUS_UP` to `SQRT_DOWN` `:119` to `:137`, `IEEE_PLUS_UP` to `IEEE_SLASH_DOWN` `:139` to `:153`.
- `Library/FortressLibrary.fss:4535`: `fromRawBits`'s string, `doubleFromRawBits`.
- Left on glue classes, as the brief gives: `Float`'s `^` at an `RR32` and at an `AnyIntegral` exponent, `atan2`, `|\self/|` and `|/self\|` (`FortressBuiltin.fss:157`, `:163`, `:177`, `:185`, `:189`), item 331; `:329` is `RR32`'s `^`, rung P's.
- Counted (`git grep -h -o 'builtinPrimitive("com.sun.fortress.nativeHelpers' <rev> -- Library ProjectFortress/LibraryBuiltin | wc -l`): 173 at `97a416b18`, 201 at `c0b8dc0ed`
~~~~

## [S11] explorations/compile-ladder/rung-number-objects/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-number-objects/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-number-objects/REPORT.md:15-75, 10096 bytes, cut at 2500.

~~~~
## What changed and why

P-178 asks that each built-in number type be one `value object` under its own name, as `NN32` and `RR32` already are, and that walk's native objects `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` go. The one library had the pattern `trait ZZ32 ... excludes {...} comprises { Int }` with `value object Int extends ZZ32` in `FortressBuiltin`; a program could not name the object as a type to good effect, but it could extend the trait (row 551), and the trait's 56 bodies through `asFloat(self)` ran only under `asif RR64`.

### The library's text, by file (`git diff --numstat -M 647163a9c4 HEAD`)

| File | Added | Deleted | What |
|---|---|---|---|
| `Library/FortressLibrary.fss` | 164 | 80 | five `trait X ... excludes ... comprises { O }` become `value object X ...`; each takes its object's members |
| `Library/FortressLibrary.fsi` | 11 | 21 | the five headers; `abstract` off the five `asFloat` |
| `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` | 1 | 186 | the five objects deleted; `RR32`'s `opr ^(self, b:Float)` names `RR64` (`:191`) |
| `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi` | 1 | 15 | the five objects' declarations deleted; `RR32`'s `^` at `RR64` (`:107`) |
| `Library/ReflectiveQuickCheck.fss` | 4 | 4 | the comment of `adaptType`: its example `Float` below `RR64` becomes `FlatString` below `String` |

The members each type took from its object (the merge was made by a script that matched members by name and parameter types, the object's `Float` read as `RR64`):

- `ZZ32` (`Library/FortressLibrary.fss:846`) from `Int`: the getters `asString` and `asExprString` (`simpleIntArith.intToString`), placed after `one`, since an object's getters stand before its methods; the body of `asFloat` (`intToDouble`) in place of the trait's abstract declaration.
- `ZZ64` (`:951`) from `Long`: `asString`, `asExprString` (`longToString`), `asFloat` (`longToDouble`).
- `ZZ` (`:1170`) from `BigNum`: `asString`, `asExprString` (`simpleArbitraryPrecisionArith.toString`), `asFloat` (`toDouble`).
- `NN64` (`:1063`) from `UnsignedLong`: the getters `zero` and `one`, which the trait lacked, and `asString`, `asExprString` (`unsignedLongToString`), before the trait's first getter; `asFloat` (`unsignedLongToDouble`).
- `RR64` (`:384`) from `Float`, 61 bindings: the getters `asString` and `asExprString` (new, after `one`); the bodies of the getters `isNaN`, `isInfinite`, `rawBits`, `signBit`, `nextUp`, `nextDown`; `asFloat(self) = self`; `nar
~~~~

## [S12] explorations/compile-ladder/rung-natives-small/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-small/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-small/REPORT.md:11-34, 2834 bytes, cut at 2500.

~~~~
## What changed and why

Under P-58, each native binding's string names a static helper of `nativeHelpers/`. The bindings move one family at a time, and from the step that moves a binding, the compiled checker reads it against the helper's Java signature. This rung moves the small rest: 8 strings, by the planner's `rung-S.patch` taken as it is.

| declaration | was | now |
|---|---|---|
| `value object Long`, `getter asString()` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:379-380`) | `Long$ToString` | `simpleLongArith.longToString` |
| `value object Long`, `getter asExprString()` (`:381-382`) | `Long$ToString` | `simpleLongArith.longToString` |
| `value object NN32`, `signed(self):ZZ32` (`:469-470`) | `NN32$ToInt` | `simpleUnsignedIntArith.makeZZ32FromNN32WithSpecialCompilerHackForNN32ArgumentType` |
| `value object BigNum`, `getter asString()` (`:566-567`) | `BigNum$ToString` | `simpleArbitraryPrecisionArith.toString` |
| `value object BigNum`, `getter asExprString()` (`:568-569`) | `BigNum$ToString` | `simpleArbitraryPrecisionArith.toString` |
| `value object Char`, `getter codePoint()` (`:616-617`) | `Char$CodePoint` | `simpleChar.charCodePointWithSpecialCompilerHackForCharacterArgumentType` |
| `trait NN64`, `signed(self):ZZ64` (`Library/FortressLibrary.fss:985-986`) | `UnsignedLong$ToLong` | `simpleUnsignedLongArith.makeZZ64FromNN64WithSpecialCompilerHackForNN64ArgumentType` |
| top-level `char(a:ZZ32):Char` (`Library/FortressLibrary.fss:4540`) | `Char$Chr` | `simpleChar.charMakeCharacterWithSpecialCompilerHackForCharacterResultType` |

Each helper computes what its glue class computed:

- `Long.toString(x)`: `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleLongArith.java:19-21`, against `interpreter/glue/prim/Long.java:262-266`.
- `b.toString()`: `simpleArbitraryPrecisionArith.java:26-28`, against `BigNum.java:274-278`.
- The identity on the `int` or `long`: `simpleUnsignedIntArith.java:231`, `simpleUnsignedLongArith.java:228`, `simpleChar.java:57` and `:63`, against `NN32.java:239-243`, `UnsignedLong.java:239-243` and `Char.java:159-169`.

Walk carries `NN32` and `Char` in an `int` and `NN64` in a `long`, and answers each by the declared result (`ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java:205-224`; F-299). So `char` answers a `Char`, and `signed` a `ZZ32` or `ZZ64`, as their glue classes did. The checker reads `int` as `NN32` or `Char`, and `long` as `NN64`, only for the six special names (`ProjectFo
~~~~

## [S13] explorations/reviews/batch-25-review.md, "Where the text, the brief or the principles split"

`facts-extract.sh 'doc:explorations/reviews/batch-25-review.md#Where the text, the brief or the principles split'`

explorations/reviews/batch-25-review.md:173-187, 5369 bytes, cut at 2500.

~~~~
### Where the text, the brief or the principles split

**1. Shared helpers repaired the prelude's values, where P-38's title says its defects are not repaired (rung U; fork 5).** P-38: "The compiler prelude's defects are not repaired: they go with it at the switch-over." (`POSITIONS.md:35`). Rung U fixed `simpleUnsignedLongArith.unsignedLongToString` and `unsignedLongWrappingNeg`, which the one library's bindings now name and the prelude binds too, so the prelude's `NN64` printing and its prefix `BOXMINUS` changed with them: 'BOXMINUS 1: 1' became 'BOXMINUS 1: 18446744073709551615' (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:825`, `:832`; `RECORD.md`, "Points to report", U; F-313). Fork 5 names the change (`CLIMB-BATCH-25.md:84`), and the record's "No question for the curator" says no fork bends a decision of his (`:72-74`); neither it nor the Fable review weighs P-38. The decision's body names the prelude's own text, its `Maybe` block, its `REM` guard and its reversed spellings, which stand; the helpers and the run-time classes `FNN32` and `FNN64` outlive the prelude, and the one library needs them right (P-58; P-37, "settles which files survive, not the designs inside them"). Climb batch 24's rung K did the same for the prelude's compiled `CHOOSE` (rows 521 and 855), read under P-37 (`reviews/batch-24-review.md`, rung K, standard 3). Default: as landed. So P-38's title is false in effect for rows 326's and 860's prelude halves, and for 521 and 855 before them; the decision stands for the prelude's text (finding 4).

**2. `nextUp` and `nextDown` at a signed zero (rungs D and P; row 880).** IEEE 754-2008's nextUp of `-0.0` is the smallest positive subnormal, as Java's `Math.nextUp` gives; the team's `DirectedRounding.nextUp`, which both glue classes and both rungs' helpers call, gives the successor in IEEE's totalOrder, `0.0` (`ProjectFortress/src/com/sun/fortress/numerics/DirectedRounding.java:111-127`, its `float` twin `:25-41`). The specification names no `nextUp`; its one word on the signed zeros, "-0 is considered to be smaller than +0", is said of `MIN` and `MAX` (`Specification/basic/operators/opr-overview.tex:252`; skeptic D, "Homes"). Row 880 is `CONTESTED`, and `ProjectFortress/tests/FloatNextUpSignedZeroWalk.fss` pins today's values. D.worker.1 with P.worker.2 (`PLAN.md:669`). Default: today's values.

**3. The `test` modifier on a method (rung C; its D6).** The specification's note gives `test` to a top-level function of type `() -> ()
~~~~

## [S14] explorations/compile-ladder/rung-string-natives/REPORT.md, "A site that came, and went"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-string-natives/REPORT.md#A site that came, and went'`

explorations/compile-ladder/rung-string-natives/REPORT.md:165-175, 1062 bytes.

~~~~
### A site that came, and went

The first distance run, on `19e9dbda5`, where `natLineSeparator` named `systemOps.lineSeparator`:

    ### target Library/FlatString.fss componentOnly=true
    Internally generated library name, in source code NamingCzar.:0:0:
        FortressBuiltin.StringVector is undefined.
    File FlatString.fss has 1 error.
    #total	none: 1 target(s) stopped with errors the stage does not count: Library/FlatString.fss rc=-1 (File FlatString.fss has 1 error.)

Traced to its binding: the checker reads the whole class that a binding names, and `systemOps.getArgs` answers an `FStringVector` (`nativeHelpers/systemOps.java:29`), which `NamingCzar` maps to `FortressBuiltin.StringVector` (`compiler/NamingCzar.java:339-340`), a type that the interpreter's prelude does not declare. The line separator moved to `stringOps` (`8b6fca9b5`), and the stage came back to 0. The count stage, which reads only `FortressLibrary`, gave 0 on both code states. `System`'s two natives name `systemOps` still, and neither stage reads `System` (row 895).
~~~~

## [S15] explorations/compile-ladder/rung-system-natives/REPORT.md, "The checker over System"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-system-natives/REPORT.md#The checker over System'`

explorations/compile-ladder/rung-system-natives/REPORT.md:92-110, 1161 bytes.

~~~~
## The checker over System

The planner's command (section 5, probe 3), with `-Djava.io.tmpdir` added, on the final code `ee14222d`:

    SCR=$PWD/tmp/sys-check; mkdir -p $SCR/classes $SCR/caches
    CP=$(bin/fortress_classpath | tail -1)
    javac -nowarn -cp "$CP" -d $SCR/classes explorations/coordinator/tools/checker-count/WorldFlip.java \
        explorations/coordinator/tools/checker-count/shadow-src/com/sun/fortress/compiler/StaticChecker.java
    java -Xmx4g -Xss64m -Djava.io.tmpdir=$PWD/tmp -Dfortress.caches=$SCR/caches -Dfortress.analyzer.overload.cache=false \
        -cp $SCR/classes:$CP WorldFlip -stop check Library/System.fss

Its last lines:

    @@PROBE checkApi System -> errors=0
    @@PROBE checkApi com.sun.fortress.nativeHelpers -> errors=0
    @@PROBE checkComponent System
    ### rc=0

No error line: the checker reads `System` whole, as control B. Its before is the record's, not run again: 'FortressBuiltin.StringVector is undefined.', 'File System.fss has 1 error.' (`plan-28/PROBES.md:93-97`); and the first half alone is control A's two errors, at `Library/System.fss:29` and `:35` (`PROBES.md:99-103`), not built apart here.
~~~~

## [S16] explorations/compile-ladder/rung-io-writer/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-io-writer/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-io-writer/REPORT.md:9-33, 5698 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-io-writer`: `3b3e83d59` (the change and its two tests), `85236bf98` (an expected failure for a defect measured on the way).

- `Library/FortressLibrary.fsi:1204-1224`, `.fss:1874-1897`, beside `IOFailure`: `object FileNotFoundException extends CheckedException`, with `asString` "File not found" (fork W4); `trait JavaBufferedWriter excludes { String, Number, Boolean, Char, JavaBufferedReader }` with `write(s: FlatString)`, `write(c: Char)`, `flush()` and `close()` as public natives on `fileOps.jbwWriteString`, `jbwWriteChar`, `jbwFlush` and `jbwClose`, and `write(s: String)`, which flattens by a `typecase` on `asFlatString` and calls the native, as `printlnWithThread` does; `trait JavaBufferedReader`, with the mirror excludes clause and no methods (fork W1); the factories `makeJavaBufferedWriter(name: FlatString)` on `jbwOpen`, and `makeJavaBufferedStdOut()` and `makeJavaBufferedStdErr()` on the new helpers.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:738-741` (the object at :740), at the component's end: `private object JavaBufferedWriterObject extends JavaBufferedWriter end`. Its native constructor, the new `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/JavaBufferedWriterObject.java`, registers itself in its Java constructor, as the glue's `Writer` does, so that it is ready when the environment is built; its nested class `Value` is walk's value of the trait and holds a `FortressBufferedWriter`. Walk makes the object's own singleton as it initialises the component (the first run of my test stopped at `FortressBuiltin.fss:740:1-741:2` while `makeNativeObject` raised an error), so `makeNativeObject` answers a `Value` that holds no writer, which no helper is passed. No `builtinPrimitive` string names the constructor.
- `ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java`: `javaFor` carries `JavaBufferedWriter` by name in `FortressBufferedWriter` (:51-69); `carried` admits that class (:97-101); `unbox` takes the writer out of a `JavaBufferedWriterObject.Value` (:292-295) and `box` makes one from a helper's result (:318). `javaForSelf(String)` already falls through to `javaFor`; only its comment names the trait (:106). A program cannot declare a type of the name, since `FortressLibrary` declares it (`interpreter.md`, "What walk checks").
- `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:490-491`: the walk-world table maps `FortressBufferedReader` to `Fort
~~~~

## [S17] explorations/java-baseline/REPORT.md, "6. Fork/join: the baseline in the shape of the library and the compiled runtime"

`facts-extract.sh 'doc:explorations/java-baseline/REPORT.md#6. Fork/join: the baseline in the shape of the library and the compiled runtime'`

explorations/java-baseline/REPORT.md:195-286, 10751 bytes, cut at 2500.

~~~~
## 6. Fork/join: the baseline in the shape of the library and the compiled runtime

`variants/forkjoin/FlatArrays.java` gives the vocabulary's loops and sums the shape that the Fortress library and its compiled runtime give parallel work, on a `java.util.concurrent.ForkJoinPool`. What a piece computes once it is no longer split is the baseline's plain loop, so its time is a floor for what compiled Fortress could reach with this structure and unboxed arrays.

| Shape | In the tree | In the variant |
|---|---|---|
| a parallel range | `Library/RangeInternals.fss:1310-1345`: a range of more than `grainSize` = 16 elements (`:20`) splits at the highest power-of-two boundary inside it; the two parts are the arms of a `do ... also do` | `forRange`, used by the model's row loops (`rows(rmsn)`, `rows(sm)`, ...), by `adam`'s loop over the 4,192 elements, by the loop over the planes and by the elementwise passes |
| a reduction | the same split, the two results joined; at most 16 elements fold left to right (`:1365-1373`) | `dot`, `sum`, `max`: no shared accumulator |
| the matrix product | `Library/FortressLibrary.fss:3044-3102`: the largest of the three dimensions is halved by `partition` (the largest power of two below it); the halves of the rows and of the columns are forked, the halves of the summed dimension run in sequence; it stops at one element | `mma`, under `mul`, `mulT`, `addMulT`, `tMul` and on each plane under the three `heads*` |
| the arms | `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1717-1770` and `runtimeSystem/BaseTask.java`: every arm but the first becomes a task object; `forkIfProfitable` forks it if the pool has more than one thread and the worker's surplus of queued tasks is at most the spawn threshold (5, `FortressExecutable.java:26`); the first arm runs in place; `joinOrRun` joins the task or runs it in place | `Arm`: the same two methods; the program's body runs as a task of the pool |

Not given the shape: `gatherAdd`, `onehotTMul`, `addInto` and the elementwise loops written in `step` itself stay plain loops, and `onehotTMul` stays a scatter where the Fortress multiplies by a 0/1 matrix.

**Grains.** `baseline.grain` is the range's grain and `baseline.mmgrain` the product's: a product whose three dimensions are all at most that is one plain block. The library's own are 16 for the range and 1 for the product, which has no grain: it forks down to single elements. Timed: the library's (16, 1); (16, 16), the product g
~~~~

## [S18] explorations/compile-ladder/rung-tuple-binding/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tuple-binding/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-tuple-binding/REPORT.md:13-24, 2543 bytes, cut at 2500.

~~~~
## What changed and why

**The checker** (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Decls.scala:272-277`). A top-level variable's type is read lazily: `Thunker.primeVariables` gives each name of a declaration a thunk that checks the whole declaration once and takes the name's element out of the right side's type (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Thunker.scala:198-205`). The checker has a case of its own for a binding of several names to a tuple expression of as many elements (`Decls.scala:250`). It checks each element against its name, then builds a new tuple from the checked elements with `ExprFactory.makeTupleExpr`, which gives the tuple no type. So the thunk read no type, for every name. That is where the names' types were lost. A reference to a name without a type returns its expression unchecked and reports nothing (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala:634`): this is row 474's "accepted anywhere" and its block that ends without an error, and the unchecked expression is the intermediate node of row 988's stop. The repair gives the rebuilt tuple the tuple type of its checked elements. The case for any other right side, a call or a variable, already typed its names; it is not changed, and neither is a single binding or a local tuple binding.

**The code generator** (`CodeGen.java:6481-6570`). `forVarDeclPrePass` threw for a left side of more than one name. It now hands such a declaration to `forTupleVarDeclPrePass`:

- the right side becomes the value of one hidden top-level variable of the right side's tuple type, a class `<Component>$tuple$<first name>` made by the same `generateVarDeclInnerClass` that makes every top-level variable's class;
- each name gets its own class, as a top-level variable has, whose initializer reads the hidden variable's field and calls the tuple's typed getter for its element; a mutable name's field holds a `MutableFValue` cell, as a single mutable variable's does;
- `addTopLevelVarBinding` registers each name's binding before any code is generated, as it does for a single variable, so a name is visible to initializers above it and to importing components under the usual class name;
- a wildcard `_` binds nothing and gets no class; the hidden class is named after the first name that is no wildcard, and a binding of wildcards only emits nothing.

`generateVarDeclInnerClass` gained an overload that takes the code that pushes the value; th
~~~~

## [S19] explorations/compile-ladder/rung-atomic-expr-field/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-atomic-expr-field/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-atomic-expr-field/REPORT.md:11-15, 2051 bytes.

~~~~
## What changed and why

1. **The atomic expression** (`CodeGen.java:1977-1984`). The parser writes `atomic do ... end` as a `Block` marked atomic (`parser/DelimitedExpr.rats:155-163`) and `atomic e`, for any other body, as an `AtomicExpr` (`parser/Expression.rats:737-738`). The code generator compiled the first and had no case for the second, so `defaultCase` refused it. The new member `forAtomicExpr` makes the atomic block that holds the body alone, the node the parser makes for `atomic do e end`, and hands it to `forAtomicBlock`. The block's value is its last expression's (`doStatements`, `CodeGen.java:1651`), so the expression's value is its body's.
2. **A var field** (`CodeGen.java:4938-4961`, `:4976-5014`; `VarCodeGen.java:202-239`, `:325`). An object's `var` value parameter and `var` field of its body are kept in a `MutableFValue` cell. The object's JVM field holds the cell, is `public final`, and is written once, by the constructor (`MutableFieldVar.firstWrite`, `VarCodeGen.java:223`). `MutableFieldVar` is now a `MutableStaticBinding` whose cell is reached through the object, so a read and a write emit the code of a top-level `var`: the check `BaseTask.inATransaction()`, then `Transaction.TXRead`/`TXWrite` on the cell inside a transaction, or the cell's `getValue`/`setValue` outside one. A field that is not `var` is a `FieldVar`, as an immutable value parameter was, with the bytecode it had.
3. **A field captured by a loop body or a function expression.** Every nested code-generation context (a task, a closure) asks `isAMutableStaticBinding()` to decide whether it captures a cell or a copy (`CodeGen.java:5282`, `:5397`, `:5462` at the base). Because `MutableFieldVar` now is one, a loop body or a function expression inside an object's method captures the field's cell. On the base it captured a copy of the value, so a write from a loop body inside the object's own method was lost at one thread too. This defect was not in the ledger; the cell repairs it, and `compiler_tests/VarFieldCapturedCompiled` asserts it.
~~~~

## [S20] explorations/compile-ladder/rung-numeral-block-end/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-block-end/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-numeral-block-end/REPORT.md:9-28, 4304 bytes, cut at 2500.

~~~~
## What changed and why

The base is 647163a9c4. The rung's commits on `wip/rung-numeral-block-end`: `7fb38bbe30` (the checker's edit and the tests), `20fe9f78c5` (Appendix I's sentence), `19e7e678e8` (the refusal test widened to `RR64`, and its new name in that sentence). One launch worked the rung.

**The cause as found.** A function's body is checked by `checkExpr(body, rt, ...)` (`scala_src/typechecker/impls/Decls.scala:230`). The block passes the expected type to its last element without converting it (`impls/Misc.scala:435`), and after a local declaration that last element is a `LocalVarDecl` (or a `LetFn`) whose own body is the rest of the block. So the block's type is the numeral's own type, `NaturalNumeral[\1,10,4\]`, and `STypeChecker.checkExpr` falls to its conversion (`scala_src/typechecker/STypeChecker.scala:538-539`): first `numeralJoinInto`, the join that converts each numeral of a result position where it stands, then `coercions.buildCoercion` of the whole expression. The join's test of whether a result position is a numeral, `numeralResult`, and its rewrite, `joinInto` (`impls/Functionals.scala:1304-1313`, `:1334-1385`), had cases for a block, `do`, `if`, `case` and `try`, and none for a `LocalVarDecl`, a `LetFn` or a tuple. So `buildCoercion` wrapped the whole `do` block in a `TraitCoercionInvocation` (the type-checked tree of `four()`, dumped by `fortress typecheck -out`, shows `(FnDecl ... _body=(Some _value=(TraitCoercionInvocation ... _arg=(Do ...`), and for a block that ends in `(1, k)` a `TupleCoercionInvocation` around the whole block. The coercion desugarer writes `_RewriteFnApp(coerce_ZZ32[\1,10,4\], block)` (`compiler/desugarer/CoercionDesugarer.scala:97-100`), or binds the tuple to fresh variables and calls the coercion on a variable (`:112-145`). The code generator folds a numeral's coercion only where its argument is the numeral itself (`numeralCoercionSiteDesc` and `isNumeralCoercionCall`, `compiler/codegen/CodeGen.java:7745-7768`); on a block or a variable it takes `emitFnApp`, whose call of a reference with static arguments is a closure call (`useClosure`, `CodeGen.java:8002-8013`), and `forFnRef` writes the reference as a function value: a `GETSTATIC` of the closure of the generic coercion at its uninstantiated arrow type, `NaturalNumeral[\n,r,v\] -> ZZ32` (`CodeGen.java:4252`). The run then loads that closure, whose body reads the static parameter `v` as a class, `fortress/CompilerBuiltin$v`. A typed binding does not tak
~~~~

## [S21] explorations/compile-ladder/rung-numeral-block-end/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-block-end/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-numeral-block-end/SKEPTIC.md:33-65, 5397 bytes, cut at 2500.

~~~~
## Findings and fixes

**1. A numeral out of range that ends a block after a local declaration compiles and dies at run time** (defect of the change: a sibling site its own repair owes). `NumeralConversion.outOfRangeAt` (`CoercionOracle.scala:591-603` at `301d40b54e`, the object beside the oracle in its file) walks the join's result positions and had no case for a `LetExpr`, which the rung added to `numeralResult` and `joinInto`. So for `nn(): NN32 = do k: ZZ32 = 3; 5000000000 end` the join declined the numeral, `buildCoercion`'s range test (`CoercionOracle.scala:186-187`) found nothing, and the oracle wrapped the whole block in the generic coercion: row 1014's crash, which the rung repairs for every numeral in range. `literals.tex`, section "Literals": "It is a static error if the numeral's value lies outside the range of that type, or rounds to an infinity there" (`Specification/basic/expressions/literals.tex:209-210`); P-173: "a numeral outside the type's range is refused statically". The ways: `outOfRangeAt` reads a `LetExpr` by its body, as the join now does (taken: one line, the pairing of the two walkers that `a26e74f5c8` made); the join returning the refusal itself (it returns an `Option` of the tree, with no message, and the error path already reads `outOfRangeAt`, `STypeChecker.scala:540-543`); a ledger row and an expected-failure test (it would leave a crash at the very place the rung repairs). Test: two cases added to `compiler_tests/NumeralJoinBeyondRange.fss` (`viaDecl` at `:20-23`, `viaDeclTuple` at `:24-27`, after `run()` so that the lines that `XXXNumeralJoinBeyondRange.test` pins do not move), and two lookaheads in its `.test`.

       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skeptic-head ProjectFortress/compiler_tests XXXNumeralJoinBeyondRange.test ...    (08:55:04Z, the worker's head, before my edit)
        Saw failure, but did not satisfy compile_err_WImatches; expected
       1) ProjectFortress/compiler_tests/NumeralJoinBeyondRange(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
       Tests run: 7,  Failures: 1,  Errors: 0
       old-fortress.sh /home/user/fortress-base36 .../tmp/old-caches junit .../XXXNumeralJoinBeyondRange.test ...    (08:55:23Z, the base's code)
       3) .../NumeralJoinBeyondRange(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skeptic-
~~~~

## [S22] explorations/compile-ladder/rung-self-not-first-dispatch/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-self-not-first-dispatch/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-self-not-first-dispatch/REPORT.md:11-21, 2649 bytes, cut at 2500.

~~~~
## What changed and why

The dispatch method of a functional method, in a trait's or an object's class, is an instance method of the receiver's class: self is the receiver, in local 0, and the other arguments follow in their order without self (its descriptor skips self, OverloadSet.java:2565; the forwarding wrapper pushes self as the receiver and then the others, CodeGen.java:3818-3862). `OverloadSet.generateCall` loaded the argument at place `j` of a member's parameters from local `j + offset` for its type test (OverloadSet.java:1538 on the base) and from local `j + firstArgIndex` for the arm's call (OverloadSet.java:1876 on the base), with `firstArg()` 0 for a functional method (OverloadSet.java:2491-2493). That is right only where self is first. With self second or last, the argument before self was read from the local before its own: the first argument from local 0, the receiver. So the type test tested the receiver, and the last arm, which has no test, cast the receiver to the argument's type: a `ClassCastException` where the receiver is not of that type (row 573), and the object's own declaration for every argument where it is (row 1038).

The edit adds `argumentLocal(j, first)`, the local of the argument at place `j`, `j + first` in `OverloadSet` (OverloadSet.java:2357-2363), overridden in `ForTraitOrObject` (OverloadSet.java:2495-2508): for a functional method, an argument before self's place is in the local after its place, `j + 1`, and one after self's place in the local at its place, `j + first` with `first` 0. The type test and the arm's call read it (OverloadSet.java:1538, :1876). For a dotted method (`selfIndex` is `NO_SELF`) and a top-level function the method gives what the two sites gave before. This is fork S1 of the batch (explorations/coordinator/CLIMB-BATCH-35.md:449).

The three other sites of the file that read an argument's local are unchanged, each for its reason:

- the inference branch, `ALOAD j` (OverloadSet.java:1846), loads the parameters of a generic arm that `getFunctionToCall` converted to a function with self first, so its locals are at their places; for a functional method no program reaches it, since an object's generic functional method beside a plain one stops the code generator in `getFunctionToCall` (OverloadSet.java:2782, row 724);
- the varargs arm's array, `firstArgIndex + p + j` (OverloadSet.java:2031), takes the arguments after the `p` plain ones, self among them, so it is right wherever self stands among the p
~~~~

## [S23] explorations/compile-ladder/rung-front-end-build/REPORT.md, "What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-end-build/REPORT.md#What changed and why, row by row'`

explorations/compile-ladder/rung-front-end-build/REPORT.md:11-22, 4378 bytes, cut at 2500.

~~~~
## What changed and why, row by row

Each row has its own commit, its test first (failing on the base through the harness, in the call of 23:17:22 UTC, before the first build of any edit), then the fix, then the test passing.

1. **Row 27** (`d489a72a32`, `14dbbef94f`). The `dim` rule (`parser/OtherDecl.rats:74-90`) took the absent `default` clause's `null` for a unit name and logged 'null is not a valid unit name.'. An absent clause now gives the declaration `Option.<Id>none()`, and only a clause that is no `Id` is logged. The second commit adds the two parsers that the build regenerates from the rule, `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`, which are tracked: the precedent is `a10f1cd591` and `5c8055dee4`, each of which committed both with its `.rats` edit. `tests/dimensionUnitDecl.fss` is unchanged and passes. Test: `tests/DimWithoutDefaultWalk.fss`.
2. **Row 128** (`7ec9f88a98`). `SyntaxChecker.forObjectExpr` set only `inObject`, and `forFnDecl` tests `inBlock` first, so a getter of an object expression that ends a do block was 'getter cannot modify a local function, data'. `forObjectExpr` now saves `inObject` and `inBlock`, clears `inBlock` for the object's members, and restores both; `forBlock` restores `inBlock`'s old value at its end instead of clearing it. Test: `tests/ObjectExprGetterInBlockWalk.fss`.
3. **Row 127** (`85b2b88189`). `ExprDisambiguator`'s `SObjectExpr` case never set `inTraitOrObject`, so its `SVarDecl` case added each field to `topVars`: 'Top-level variable data is already declared.'. The case now saves the flag, sets it while it walks the expression's declarations, and restores it, as `SObjectDecl` sets it. The same flag keeps the expression's dotted methods out of `topFns` (`:287`). Test: `tests/ObjectExprFieldNamesWalk.fss`.
4. **Row 1118** (`3f2a53fed6`). `ExprDisambiguator.walk` had no case for a chain's `Link` (`ProjectFortress/astgen/Fortress.ast:1926`), so the link's `SOpRef` went through the generic `SOpRef` case, which reports nothing. A new `SLink` case beside `SOpExpr` checks the operator by `opRefHelper` and reports 'Operator X is not defined.' as `SOpExpr` does. The compiled path desugars a chain before the disambiguator (`compiler/PreDisambiguationDesugarer.java:96-97`), so only walk changes. Promotes `tests/XXXUndeclaredChainOperatorWalk.fss` and `.test` to `tests/UndeclaredChainOperatorWalk.fss` and `.test` (`git mv`, the component line renamed, the key unchanged).
5. **Row 702** (`
~~~~

## [S24] explorations/compile-ladder/rung-boolean-equivalence/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-boolean-equivalence/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-boolean-equivalence/REPORT.md:13-28, 2561 bytes, cut at 2500.

~~~~
## What changed and why

Two lines in each of the one library's api and component, after `opr <->`:

    Library/FortressLibrary.fsi:2793  opr EQV(a: Boolean, b:Boolean):Boolean
    Library/FortressLibrary.fsi:2794  opr NEQV(a: Boolean, b:Boolean):Boolean
    Library/FortressLibrary.fss:4923  opr EQV(a: Boolean, b:Boolean):Boolean = if a then b else NOT b end
    Library/FortressLibrary.fss:4924  opr NEQV(a: Boolean, b:Boolean):Boolean = NOT (a EQV b)

The parser reads `EQV`, `EQUIV` and `≡` as one operator, named `EQV`, and `NEQV` and `≢` as one, named `NEQV`, by the alias table that `ProjectFortress/src/com/sun/fortress/parser_util/precedence_resolver/Operators.java` holds, generated from `operators.txt` beside it (`EQUIV` at `:1250`, `≡` and `≢` at `:2107-2108`). `ProjectFortress/src/com/sun/fortress/parser/Literal.rats:301-306` maps the same names only inside a character literal (`CharLiteralContent`, from `:198`). The specification gives `≡` on booleans: "returns true if both arguments are true or both arguments are false" (`Specification/basic-lib/booleans.tex:256-258`), and `≢` as `¬` of `≡` (`Specification/basic-lib/Fortress.NegatedOperators.tex:34-35`). The one library's boolean operators are top-level operators over two booleans; the two join them in that form (fork E1), and the prelude gains nothing (P-37).

Commits: `6ca6cee9f7` (the library edit, `BooleanEquivalenceWalk`, `OneLibraryBooleanEquivalence`), `b37bc43aa7` (the XXX test of 1118), and this report's.

### Why walk failed two ways on the base

`≡` is a chaining operator, so the parser builds `t ≡ t` as a `ChainExpr`. Walk turns the chain desugaring off (`ProjectFortress/src/com/sun/fortress/Shell.java:286-288`, `:491-492`), and the disambiguator checks the operator of an `OpExpr` (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:498-503`) but not a chain's links. So the undeclared `≡` loads, and `forChainExpr` (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java:437-469`) calls `getOp` (`:893-909`), which raises the bug for the unresolved reference. `≢` is not a chaining operator: it stays an `OpExpr`, which the disambiguator refuses before the run, 'Operator NEQV is not defined.' The compiled path desugars the chain first (`ProjectFortress/src/com/sun/fortress/compiler/PreDisambiguationDesugarer.java:96-97`), so its disambiguator refuses both. In the analysed tree of a probe, not kept, the `≡` link's 
~~~~

## [S25] Specification/basic/components/source-code.tex, "Export Statements"

`facts-extract.sh 'doc:Specification/basic/components/source-code.tex#Export Statements'`

Specification/basic/components/source-code.tex:288-448, 7500 bytes, cut at 2500.

~~~~
\subsection{Export Statements}
\seclabel{export-statements}
\note{
Victor's email on March 7, 2009 1:28:48 AM EST
titled "Re: Exposing a partial type hierarchy in an API"

Because the extends clause of a trait declaration in a component must be
the same as in an API exported by the component, the type hierarchy
above any trait can be determined simply by looking at the API declaring
that trait, and those APIs it imports. Fortress does not allow
components to contain private supertypes for traits in an exported API.
}

Export statements specify the APIs that a component exports.
One important restriction on components is that no \apiN\ may be both
imported and exported by the same component. This restriction helps to
avoid some (but not all) accidental cyclic dependencies.

Every component implicitly imports the Fortress core APIs;
every fortress has at least one component implementing all of these \apisN.
A \emph{preferred} component exporting these \apisN\ (configurable by the user)
is implicitly linked to
every component installed in the fortress.


A component must provide a declaration, or a set of declarations,
that \emph{satisfies} every top-level declaration in any API
that it exports, as described below.
A component may include declarations
that do not participate in satisfying any exported declaration
(i.e., a declaration of any exported API), and in particular,
no declaration modified by \KWD{private}
participates in satisfying any exported declaration.
Such declarations are not visible from outside the component.

Type aliases and dimension, unit, test and property declarations
are satisfied only by declarations that are the same.\footnote{The
declarations are compared after ASCII conversion and scanning,
and differences in the characters within whitespace elements
is permitted
provided they do not change whether the whitespace element
is line-breaking.
}
\note{Victor: what about trait/object/etc declarations with test modifier?}

A top-level variable declaration declaring a single variable
is satisfied by any top-level variable declaration
that declares the name with the same type
(in the component,
the type may be inferred).
A top-level variable declaration declaring multiple variables
is satisfied by a set of declarations (possibly just one)
that declare all the names with their respective types
(which again, may be inferred).
In either case,
the modifiers including the mutability of a variable must be the same in
the exported and satisfying 
~~~~

## [S26] explorations/compile-ladder/rung-checker-small-defects/SKEPTIC.md, "Findings and fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-small-defects/SKEPTIC.md#Findings and fixes'`

explorations/compile-ladder/rung-checker-small-defects/SKEPTIC.md:59-85, 4502 bytes, cut at 2500.

~~~~
## Findings and fixes

1. **A defect of the change: `tupleJoin` had no atomic case** (`Functionals.scala:1405-1406` on the worker's head, the `SDo` case). The rung's atomic cases went into `numeralResult`, `joinNumerals` and `joinInto`. The fourth numeral join, which carries an untyped tuple binding, still refused an atomic expression of numeral tuples, where `atomic do ... end` binds (`SkAtomicTuple` against `SkAtomicDoTuple` above).
   - The rule: P-173, "where nothing fixes one, into the machine default", and fork K2, "take an atomic and a `tryatomic` expression to their body, as they take `SDo`". `tupleJoin` takes `SDo`.
   - The test, first, as new cases of the tests of their kind. `NumeralTupleBranchesUntypedCompiled` gains `(p, q) = atomic if k > 0 then (9, 10) else (11, 12) end`. `TryAtomicExprNumeralArms` gains `(a, b) = tryatomic if g > 0 then (1, 2) else (3, 4) end`; it is a typecheck test, since row 353 stops `tryatomic` in the code generator. Each comment line names the new case.
   - The failing run, on the worker's head before my edit:
     - echoed: "Expected failure: on the worker's head eaa269f9e7, NumeralTupleBranchesUntypedCompiled red, its link refused at the atomic binding 'but left-hand side is a tuple of 2 variables'; TryAtomicExprNumeralArms red, its typecheck refused the same at the tryatomic binding; XXXTryFinallyValueCompiled green, ..."
     - then `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skhead ProjectFortress/compiler_tests NumeralTupleBranchesUntypedCompiled.test TryAtomicExprNumeralArms.test XXXTryFinallyValueCompiled.test`, which printed:

           ProjectFortress/compiler_tests/NumeralTupleBranchesUntypedCompiled.fss:20:5-58:
               Right-hand side has type OR((NaturalNumeral[\2,10,11\], NaturalNumeral[\2,10,12\]),(NaturalNumeral[\1,10,9\], NaturalNumeral[\2,10,10\])), but left-hand side is a tuple of 2 variables.
           ProjectFortress/compiler_tests/TryAtomicExprNumeralArms.fss:11:3-56:
               Right-hand side has type OR((NaturalNumeral[\1,10,3\], ...)), but left-hand side is a tuple of 2 variables.
           Tests run: 4,  Failures: 3,  Errors: 0

   - The fix, commit 170010fb1b: an `SAtomicExpr` and an `STryAtomicExpr` case in `tupleJoin`, built as its `SDo` case, passing to the body (`Functionals.scala:1407-1410`).
   - Ways listed: the case in `tupleJoin` (taken); a rewrite of the atomic expression into a `do` before the joins (not taken: it changes the tree t
~~~~

## [S27] explorations/compile-ladder/rung-front-end-build/SKEPTIC.md, "Fixes and corrections"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-front-end-build/SKEPTIC.md#Fixes and corrections'`

explorations/compile-ladder/rung-front-end-build/SKEPTIC.md:24-31, 2149 bytes.

~~~~
## Fixes and corrections

- **Correction 1, `c7ae20e5f7`:** `compiler_tests/XXXLocalFnModifierAfterNestedBlock.fss`/`.test`, a test of the section's `forBlock` restore. On the old code (`old-fortress.sh ... junit .../XXXLocalFnModifierAfterNestedBlock.test`, after `echo "Expected failure: ... 'Saw wrong failure' or a compile without 'private cannot modify a local function, f'"`), it prints ' Did not satisfy compile_err_contains', 'Can't compile a local function with this modifier yet', `Tests run: 1,  Failures: 1`. On the head (`ONE_JVM=1 .../merged-tests/junit.sh sklocalfn ProjectFortress/compiler_tests XXXLocalFnModifierAfterNestedBlock.test`), it prints ' Saw expected failure', `OK (1 test)`.
- **Fix 1, `589c756fb6`, settled:** `SyntaxChecker.forObjectExpr` also saves `inTrait`, clears it for the object expression's members and restores it. Settled by fork P1, "an object expression's members are checked and named as an object's" (`explorations/coordinator/CLIMB-BATCH-37.md:498`), with `FldMod ::= var | AbsFldMod` (`concrete-syntax.tex:645`). The test is `tests/ObjectExprVarFieldInTraitWalk.fss`. On the worker's head, `echo "Expected failure: ObjectExprVarFieldInTraitWalk red on the worker's head b2e6caf6b4, refused with 'var cannot modify fields in a trait in a component.'"` and then `harness-one.sh` print 'var cannot modify fields in a trait in a component.', `Tests run: 1,  Failures: 1`. After the build (`ant compileAll`, BUILD SUCCESSFUL), `harness-one.sh` on it and on the rung's five walk tests and `dimensionUnitDecl.fss` prints `OK (6 tests)` and ' OK Saw expected refusal at load'.
- **Correction 2, `f78a1c1078`:** record.md names the trait case, the new tests and the compiled path's static refusal in F-403's words and in the FACTS entry.
- The whole suites after fix 1, on `589c756fb6`: `ant testSystem` `BUILD SUCCESSFUL`, `Total time: 6 minutes 24 seconds`, 913 tests, 0 failures (the worker's 912 and my walk test). `ant testQuick` `BUILD SUCCESSFUL`, `Total time: 14 minutes 33 seconds`, compiler 1851 (the worker's 1850 and my compiled test), library 86, othercompiler 263, 0 failures.

None is contested.
~~~~
