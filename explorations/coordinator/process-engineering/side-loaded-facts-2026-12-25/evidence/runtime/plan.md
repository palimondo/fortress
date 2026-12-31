<!-- The plan of the chunk "runtime" (10 entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): entries that came in from probes and reviews since 2026-12-04 and that no record landing has rewritten. By the coordinator's clone, 2026-12-25, at `08c51ab680`; review-queue item 724. -->

# The plan of the chunk "runtime": the specification, the library's numbers, the class files and the team's tools

**Why this run.** The curator wants these entries put through the same process as the batches' entries, "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names, and the entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**The map does not know these entries.** The sorting map of 2026-12-02, its `map.json`, its section 8, `evidence/remains.md` and the checks of 2026-11-24 were made before them, so nothing there names one. This plan stands in their place: the dispositions, the owners and the fates below are the clone's, by one reading of the entries, and no source was opened for them. Where a rule of `resort.md` or a source says otherwise, the rule and the source hold, and `proposals.md` says so.

**Facts of the JVM or the JDK alone.** Whether they belong in FACTS is a question of the curator's that he has not answered (review-queue item 724). Until then none is removed for that reason: the test of `resort.md` decides, as for every other entry.

## Receivers and givers outside the chunk

None. The five chunks of this run, `step`, `bench`, `jvm`, `checker` and `runtime`, run side by side, and no claim crosses from one into another by this plan. Pointers between them stay as they stand at the base.

## The entries

- F-523: rewritten in place. Subject: the specification on reading an element that was never written.
- F-524: rewritten in place. Subject: `hashCode` and `hash`.
- F-584: rewritten in place. Subject: forwarding methods in the compiled library.
- F-585: rewritten in place. Subject: the size of dispatch methods against the inlining limit.
- F-593: rewritten in place. Subject: run-time descriptors and variance.
- F-597: rewritten in place. Subject: a program's own integer type.
- F-622: rewritten in place. Subject: `=` between two numbers of the library.
- F-625: rewritten in place, or stays as it is. Subject: object expressions as declarations of their own.
- F-627: rewritten in place. Subject: the team's prototype of a component store.
- F-628: rewritten in place, or stays as it is. Subject: `HygienicRenamer`.

### F-523
- The plan's line: F-523 · rewritten in place: "the specification on reading an element that was never written".
- Fates: C1 to C3, C5 and C6 stay. C4, C7 and C8 are evidence of the text's age: the file lines go, what dates it stays.
- Its claims, word for word (C1 is the opening):

~~~
C1. The specification's "a program must not read values that were never written" has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty.
C2. The sentence is in the memory model's principles, whose subject is a program that breaks the memory model, and goes on "When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`).
C3. The arrays chapter says "The programmer must also assure that an element is initialized before it is first read", with the footnote "The present implementation signals a fatal error in case of duplicate initialization, or if an uninitialized element is read" (`advanced/parallelism-locality/arrays-distributed.tex:71`): it calls the raise the implementation of its day and requires no check; `init`'s comment in `Library/FortressLibrary.fsi:1677-1681` repeats it.
C4. These arrays texts first appear in 1.0 of 2008-03-31.
C5. The specification gives no type a default or zero value.
C6. Today's raise on both paths is an error that no `catch` takes; whether such a read raises at all is the curator's to decide (R-1478).
C7. The choice a later worker would get wrong: dating the sentence by the repository's LaTeX, whose first commit (`0f49d86983`, 2009-11-06) is an import, or reading the specification as requiring a check of every read.
C8. Evidence: read, in the `pdftotext -layout` text of `Specification-history/fortress.1.0alpha.pdf` (lines 7017-7019), `fortress.1.0beta.pdf` (7462-7464) and `Specification-1.0-frozen/fortress.1.0.pdf` (4685-4687; the arrays texts at 5337-5344 and 6324-6326), and in `Specification-1.0-frozen/basic/memory-model.tex:42`; the authors of the chapters are not recorded.
C9. Detail: `reviews/uninit-read-peers-2026-12-14.md`, sections 3 and 7.
~~~

### F-524
- The plan's line: F-524 · rewritten in place: "`hashCode` and `hash`".
- Fates: C1 to C3 stay without line numbers; C4 in a few words. PLAN cites the entry.
- Its claims, word for word (C1 is the opening):

~~~
C1. The specification declares `hashCode` and `hash(maxval)` on `Any`, and the library implements neither and holds no hash table.
C2. The specification gives `getter hashCode(): NN64` and `hash(maxval)` at `NN64` and `NN32`, with properties that tie them to `===`, and says that distinct hash codes "may improve the performance of hash tables" (`Specification/basic-lib/objects.tex:44-75,105-108`).
C3. The library's `Map` and `Set` are weight-balanced trees over ordered keys (`Library/Map.fss:19`, `Library/Set.fss:21`, `weight:ZZ32 = 4`, with `balancedAdd`), and `IntMap` is a bitwise binary trie (`Library/IntMap.fss:16-17`).
C4. A grep of `Library/` and `ProjectFortress/LibraryBuiltin/` `.fss` and `.fsi` files for "hash" finds only the declarations in the drafts `Library/incomplete/basic/Fortress.Core.fsi` and `Fortress.Standard.fsi`, and a comment in `Library/SkipList.fss:124` that waits for `hashCode`.
C5. Evidence: read in the code and the specification, and that grep.
C6. Detail: `reviews/splittable-prng-2026-12-14.md`, section 5.
~~~

### F-584
- The plan's line: F-584 · rewritten in place: "forwarding methods in the compiled library".
- Fates: C1 to C4 stay; the count once, tied to its commit. Climb batch 46, which has not landed as this plan is written, brings the seven passes that decide a class's methods into one: write the entry for the base, and name in `proposals.md` each word that this makes false.
- Its claims, word for word (C1 is the opening):

~~~
C1. About half of the methods in the one library's compiled `FortressLibrary` classes only forward a call.
C2. Such a method loads its parameters, makes one call and returns, with casts allowed: 4,331 of the 8,379 methods that have code, static and instance initializers left out.
C3. The code generator and the class loader write them in several places: `InstantiatingClassloader.forwardingMethod`, and in `CodeGen` `tupleElementsBridge`, `tupleElementsMethods`, `genericNarrowingFinder`, `functionalForwardingMethod`, `forwardToMember` and `forwardToPrincipal`.
C4. So a second form of each method, as one with unboxed parameters, is mostly a matter of forwarders, and one written only by `forwardingMethod` misses the other writers.
C5. The classes that the class loader stamps and the other components are not counted.
C6. Measured on one jar, the same on the build of `e95e207f4e` as on the gate of climb batch 42c; the writers read in the code.
C7. Detail, with the program that counts: `reviews/architecture-debt-2026-12-22/evidence/codegen.md`, "G4. Seven passes decide which methods a class holds" and "Appendix: the program that counted the jar".
~~~

### F-585
- The plan's line: F-585 · rewritten in place: "the size of dispatch methods against the inlining limit".
- Fates: C1, C5 to C7 stay; C2 to C4 as the share and the limit. Pointers F-302 and F-501 stay.
- Its claims, word for word (C1 is the opening):

~~~
C1. In the one library's compiled `FortressLibrary` classes, more than a quarter of the dispatch methods with a generic arm are too large for HotSpot to inline when hot.
C2. Of the 115 such methods, 34 are over the limit of 325 bytes (F-302, C2's size limit).
C3. Their median is 218 bytes and the largest has 2,872.
C4. Of the 135 methods without a generic arm that make two or more type tests, a few of them a `typecase` and not a dispatch, 8 are over; the median is 61 bytes and the largest has 786.
C5. A generic arm is large because the dispatch method holds, as bytecode, the inference of the arm's static arguments (`OverloadSet.generateCall`, read in the code).
C6. So a test added to a dispatch method with a generic arm is not free: it can take the method over the limit.
C7. What the limit costs a program is shown only for microGPT's step (F-501, the boxes that stay in it).
C8. A generic arm is counted by its call of `loadClosureClass`.
C9. The classes that the class loader stamps and the other components are not counted.
C10. Measured on one jar, the same on the build of `e95e207f4e` as on the gate of climb batch 42c.
C11. Detail, with the program that counts: `reviews/architecture-debt-2026-12-22/evidence/codegen.md`, "G5. Each dispatch method carries its own copy of type inference" and "Appendix: the program that counted the jar".
~~~

### F-593
- The plan's line: F-593 · rewritten in place: "run-time descriptors and variance".
- Fates: C1 to C5 stay; line numbers go.
- Its claims, word for word (C1 is the opening):

~~~
C1. On the compiled path a type's run-time descriptor answers the static arguments of each generic trait above the type, but the descriptors' subtype test reads the Java class alone, and the translation data beside a template writes every static parameter's variance as 0.
C2. The descriptor class of `CImpl[\S\]` below `C[\S\]` answers `C`'s first argument, and the descriptors' interfaces, one for each generic without its arguments, extend each other as the traits do.
C3. So a test by the generic's name and its arguments needs no new data but the mark: asked of the real descriptors, it takes a `CImpl[\Dog\]` for a `C[\Animal\]` and a `CImpl[\ZZ32\]` for a `C[\Number\]`, where `RTTI.runtimeSupertypeOf` answers false (`compiler/runtimeValues/RTTI.java:27-31`).
C4. Tuples and arrows alone have a test by their parts (`TupleRTTI`, `ArrowRTTI`).
C5. The translation data's third number for each parameter is the place that the team kept for the variance (`Papers/Implementation/MethodMapping.tex:142`).
C6. Evidence: observed at `e95e207f4e`, `perf-probes/variance/RttiProbe.java`; the writers of the number read in the code (`runtimeSystem/Naming.java:151-156`, `compiler/NamingCzar.java:1854-1868`).
C7. Detail: `representation-design/05-variance.md`, "2.3 What the run time already holds".
~~~

### F-597
- The plan's line: F-597 · rewritten in place: "a program's own integer type".
- Fates: C1, C2, C4, C7 and C9 stay; C3 as the share that works. C5 and C6 are pointers to F-324 and F-622. C8 in a few words. PLAN and the review queue cite the entry.
- Its claims, word for word (C1 is the opening):

~~~
C1. A program's own integer, a value object below `Integral`, runs on both paths with its operators, order, coercions and written numerals, and lacks what the library or the checker gives by a list of the library's own types.
C2. Declared as `value object ZZ128(hi: ZZ64, lo: NN64) extends { Integral[\ZZ128\] }` in a component of its own, it compiles against the one library and runs.
C3. Of 76 things that `ZZ64` does, 45 work on both paths, among them a numeral on either side of an operator, a narrower integer beside it, `typecase`, `BIG MAX`, and generic code with promotion.
C4. What it lacks: `SUM`, `PROD` and a vector's dot product (R-436); a vector's `+`, `-` and scaling (R-1356); when compiled, a constant such as `3 + 4`, which is refused at a place of type `ZZ128` and is not `=` to a `ZZ128` 7 (R-1624); a count or an exponent (R-1625); its least value as a numeral (P-174); a vector's norm (F-324).
C5. For `=` it needs its own `=` alone: that one serves each type that converts into it (F-324; `tests/NumberEqualityOwnTypeWalk`), which was not run for `ZZ128`.
C6. Beside a number of any other type, the library's general `=` answers by `SEQV` (F-622).
C7. Its header can name `Integral[\ZZ128\]` but not `AnyIntegral`, which is closed (P-44); the checker accepts it because it does not look below the generic subtrait (R-487).
C8. With eleven lines of the library changed so that these lists take a program's type too, the failing sums, vectors, counts and exponents run under walk; the compiled checker refuses that library at seven lines, since a type test does not narrow a type parameter and no bound says that a type takes a numeral.
C9. The choice that a later worker would get wrong: a list of the library's integer types with no `else`, which fails at a program's type with no refusal at compile time.
C10. Evidence: observed at `e95e207f4e` in `explorations/perf-probes/user-zz128/`, all by its `run.sh`; no gated test.
C11. Detail: `reviews/library-special-cases-2026-12-22.md`, "3. The test: a program's own `ZZ128`".
~~~

### F-622
- The plan's line: F-622 · rewritten in place: "`=` between two numbers of the library".
- Fates: P-209 cites the entry, so the coordinator reads it whole at each start: each condition stays, and what no decision needs goes. Many entries and the worker skill's sources point here.
- Its claims, word for word (C1 is the opening):

~~~
C1. On both paths `=` compares two numbers of the library's types by their exact values, whatever their types and however they are held.
C2. Where both convert into one type, that type's own `=` runs, and every implicit conversion is exact (P-74).
C3. Where no type takes both, as at the ten pairs of an `RR64` or `RR32` beside an `NN32`, `ZZ64`, `NN64`, `ZZ` or `QQ`, and compiled where a static type hides a number, as `Any`, `Number` or a type parameter, the library's general `=` compares them in `QQ` (`Library/FortressLibrary.fss`, `equalNumbers`): the `ZZ64` 3 equals the `RR64` 3.0, and the `ZZ64` 2^53 + 1 does not equal the `RR64` 2^53, though `n.asRR64 = x` does, since the written conversion rounds.
C4. An infinity of `QQ` equals the float's infinity of its sign; a float's NaN equals nothing.
C5. So a generic Euclid's `if b = 0` ends at `ZZ`, `ZZ64` and `ZZ32` compiled.
C6. Any other two values compare by `SEQV`, among them a program's own number type beside a number, unless it declares an `=`.
C7. `n + x` and `n < x` stay refused where no type takes both.
C8. The choice a later worker would get wrong: to take `=` across two types as cheap in a loop.
C9. Compiled, it takes about 0.5 microseconds for two integers and 3.5 with a float, measured once under load, where two numbers of one type take some 25 nanoseconds.
C10. The library's own components reach the general `=` at 23 places of `FortressLibrary`, all at a type parameter.
C11. Limits: under walk a value typed `Any` or by a type parameter converts first, which shows at a program's own number type and at a numeral that rounds (R-1016); compiled, two pairs or triples typed `Any` whose elements at one place have two number types, as `(n, x)` and `(x, n)`, are unequal, where walk compares them element by element (R-1437).
C12. Tests: `tests/NumberMixedEqualityWalk`, on both paths.
C13. Detail: `compile-ladder/rung-library-integers-order-of-operands/REPORT.md`, "1. What was wrong, and what changed" and "5. Decisions"; the 23 places, `reviews/equality-across-types-2026-12-23.md`, "12. For the record".
~~~

### F-625
- The plan's line: F-625 · rewritten in place, or stays as it is: "object expressions as declarations of their own".
- Fates: Every claim stays.
- Its claims, word for word (C1 is the opening):

~~~
C1. On the compiled path no pass turns an object expression into a declaration of its own; walk's rewrite does.
C2. Walk's `interpreter/rewrite/DesugarerVisitor.forObjectExpr` gives each object expression a generated name at the component's top level and leaves a reference in its place.
C3. On the compiled path the checker checks an object expression (F-442), and the code generator then stops at it (R-375, which also says where the team's converter for this path is in git).
C4. The choice a later worker would get wrong: looking for that pass behind `Shell.getObjExprDesugaring()`, a switch that nothing reads.
C5. Evidence: read in the code and the git history.
C6. Detail: `reviews/unused-files-harvest-2026-12-23.md`, section 3, item 1.
~~~

### F-627
- The plan's line: F-627 · rewritten in place: "the team's prototype of a component store".
- Fates: C1 to C6 stay; the commit and the file of the patch as evidence. PLAN cites the entry.
- Its claims, word for word (C1 is the opening):

~~~
C1. The scripts of `bin/comp/` hold a prototype of the specification's store of components: compile, link into a compound component, run, upgrade, extract and constrain.
C2. They are the team's, of January 2012.
C3. They run only with three small changes (`reviews/repository-harvest-2026-12-23/evidence/component-system.patch`), one of which turns a commented block of `compiler/phases/CodeGenerationPhase.java` on again.
C4. Limits: tried with small components that hold functions; `fhide` is empty, and nothing does `install`; two versions of one component in one program clash, since the folder of code to run has room for one class of a name.
C5. The choice a later worker would get wrong: that nothing of the store was ever built, or that `linker/`, which came two weeks later, took its place.
C6. It bears on the fortress operations (R-1033, R-1223, R-1224, R-1225).
C7. Evidence: observed at `54323c51ee` by `reviews/repository-harvest-2026-12-23/evidence/component-system.sh`; no gated test.
C8. Detail: `reviews/repository-harvest-2026-12-23/REPORT.md`, 3.6.
~~~

### F-628
- The plan's line: F-628 · rewritten in place, or stays as it is: "`HygienicRenamer`".
- Fates: Every claim stays. PLAN cites the entry.
- Its claims, word for word (C1 is the opening):

~~~
C1. `scala_src/linker/HygienicRenamer.scala` renames nothing: its `walk` returns the tree that it was given.
C2. The class holds a rule by which each name of a part of a compound component would get a name of its own, such as `Gary?Ralph?helper`, in `replaceAtDecl` and `replaceAtUse`, but its walk calls neither.
C3. The rule itself is unfinished: at a declaration it gives back the old name, and operators are left as they are.
C4. Nothing calls the class.
C5. The choice a later worker would get wrong: taking it for a finished tool that needs only a caller.
C6. Evidence: observed at `54323c51ee` with two small components, `reviews/repository-harvest-2026-12-23/evidence/renamer.txt`; that `walk` calls neither, read in the code.
C7. Detail: `reviews/repository-harvest-2026-12-23/REPORT.md`, 3.1.
~~~

