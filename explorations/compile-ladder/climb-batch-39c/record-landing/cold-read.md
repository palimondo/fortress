# Cold read of the climb-batch-39c landing entries

File read: `explorations/compile-ladder/climb-batch-39c/record-landing/clean.txt` (43 entries: 38 facts, 5 positions).
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and, for terms, the skill's `references/records.md`, `interpreter.md` (lines 1-110), `compiler.md` (lines 1-35, 60-110), `gate.md` (step 7), `tests-writing.md` (`XXX`), `library.md` (ranges). Nothing else was read.

Tags in "Could not resolve": **(concept)** = a language or project concept that the skill does not give me; **(wording)** = the entry's sentence can be read two ways or does not parse; **(conflict)** = the entry disagrees with the skill or with another entry in this file.

## Part 1: F-12, F-27, F-250, F-69, F-123

### F-12, the scalar `RR64` loop `bench1t`, compiled
- **Established:** One session measured the compiled `bench1t` loop (20 million sequential iterations of `acc := acc 0.9999999 + 0.0000001` on a `var acc: RR64`) at 0.74 s, median of three loop-only runs at one thread. Reading its bytecode, the time goes to three things: the `seq` generator (it becomes the prelude's `countedseqloop`, a recursive split over boxed indices with one closure call per element), boxing of every value, and a transaction check at each read and write of the accumulator, which lives in a volatile cell because the loop's closure captures it.
- **Conditions:** Compiled path, apparently against the compiler's prelude (it names the prelude's `countedseqloop`). One thread. A timing is comparable only with timings from the same session. No part of the 0.74 s is attributed to any one cost.
- **Consequence:** Do not compare 0.74 s with a timing from another session. Unboxed doubles are where the four allocations per iteration, the interface call and the casts would go; the generator and the accumulator's check are separate costs.
- **Evidence:** One session's three runs; the bytecode read. Detail in `compile-ladder/rung0/REPORT.md` "The four timings" and `perf-probes/boxing/REPORT.md` sections 4-5. No commit or machine is named.
- **Could not resolve:**
  - "loop-only runs": whether start-up and compile are subtracted, or the program holds only the loop. (wording)
  - "Within the boxing and the cell, the report counts four allocations per iteration, an interface call to the native wrapper and the casts": are the interface call and the casts inside "the boxing and the cell", or listed beside them? And which "native wrapper"? (wording)
  - "unboxed doubles and `double[]` would attack": the loop has no array, so why `double[]` applies here is unclear. (wording)
  - Which library the run used is never said outright, nor the commit or machine, though the skill asks a timing to name them. (wording)
  - "with both literals written in the loop": why this matters (hoisting? numeral constants?) is not said. (wording)

### F-27, walk's load check: generic beside plain, and plain pairs covered through `comprises`
- **Established:** At load, walk takes a second look at two kinds of overload pair that its parameter-by-parameter check refuses, and accepts those that pass. (1) A generic declaration beside a plain one, read on declared domains: it passes if one declared domain lies strictly inside the other and the inner one's return type lies below the outer one's; if neither lies inside the other, it needs a cover (below) or declared domains that exclude as whole tuples (F-258). (2) Two plain top-level functions (not methods) whose overlap is covered: the overlap is cut position by position into parts along `comprises` clauses, and every combination of parts must fall inside the domain of some declaration without static parameters that lies below both; several such declarations may share the work. A search that does not settle refuses. A generic declaration's own `where` clause narrows its declared domain, so `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32` (A, B unrelated) is refused "fails the Meet Rule", and the compiled checker refuses it too. Equal declared domains are refused (F-274). Walk still refuses the POPL 2019 paper's valid three-declaration example (R-539).
- **Conditions:** Walk only, at load. The cover applies only to plain top-level functions, and the covering declarations must be plain. Pairs of two generic declarations are handled elsewhere (F-252).
- **Consequence:** A worker can rely on walk accepting a valid generic-beside-plain pair and a `comprises`-covered plain pair; must not expect walk to accept R-539's example; a `where` clause counts as part of a generic's domain at this check.
- **Evidence:** Tests `tests/ComprisesMeetWalk.fss`, `ComprisesMeetViaExclusion.fss`, `ComprisesCoverReturn.fss`, `GenericBesidePlainReturnParam.fss`, expected failure `XXXGenericBesidePlainReturnRule.fss`; the `where` case seen in runs only, no test.
- **Could not resolve:**
  - "A search that does not settle refuses": what makes the search unsettled (a step limit, a cycle) is not said here. (wording)
  - "one declaration without static parameters that lies below both": below both declarations' domains, or below both parts? I read it as a third, more specific plain declaration. (wording)
  - "It builds under walk P-46, by which a conversion never changes which declaration runs": P-46 is about dispatch with coercion, and I cannot see what part of a load check it builds. (wording)
  - "for unrelated `A` and `B`": I take "unrelated" to mean neither extends nor excludes the other, so their domains overlap; not stated. (wording)
  - The sentence on two generic declarations (F-252) and on R-539: part of this fact's subject or a pointer? The title names only two kinds of pair. (wording)

### F-250, the compiled checker reads a `where` constraint as a bound
- **Established:** Inside a declaration, the compiled checker treats a `where` clause's constraint `X extends B` on the declaration's own static parameter as part of that parameter's bound in the declaration's function type. So calls are checked against it, a method's condition on its trait's or object's parameter bounds that parameter in the method's body, and a call that breaks a function's own constraint is refused. The overloading check also reads such constraints as bounds, on the own static parameters of functions, functional methods and methods, but not on a trait's parameter or on a `where` clause's own variable. Hence: two overloads differing only in clauses over excluding traits are valid; a declaration with the clause beside the same one without it is valid; F-27's example is refused "Invalid overloading of f", matching walk.
- **Conditions:** Compiled checker only. A written static argument at a top-level call is not checked against the bound (`g[\String\]("s")` accepted, R-470). Dotted calls, type uses and `comprises` clauses are in F-256. Beyond the checker, such pairs break: the code generator stops when the two share a parameter name (R-1212), a compiled run can die (R-537), an object's two such methods fail to load (R-1389).
- **Consequence:** A test of such an overload pair asserts the checker's answer, not a compiled run. The library edits that landed with this reading (F-242's `distribute`, F-59's identities via `cast[\T\](0)`/`cast[\T\](1)`, `embiggen` typed `BigReduction[\T,T\]`) depend on it.
- **Evidence:** Tests `compiler_tests/WhereBoundMethodChecker`, `XXXWhereBoundFunctionCall`, `WhereBoundOverloadCompiled`, `WhereBoundMethodOverloadCompiledLink`, `WhereBoundBesideUnboundedCompiled`; the pair beside a plain declaration seen in a run of the rung that built the overloading check.
- **Could not resolve:**
  - "a `where` clause's own variable": a `where` clause can introduce variables of its own; the skill does not explain this form. (concept)
  - "such a pair stops the code generator where the two share a parameter name": a static parameter's name or a value parameter's name? (wording)
  - "a compiled run of it can die (R-537, two generic declarations whose bounds differ)": "it" is the pair, but R-537's gloss names a different kind of pair. (wording)
  - "`embiggen`" and why the library edits belong in a fact about the checker's reading: the worker's consequence is unclear. (wording)

### F-69, the compiled checker and an arm whose size the call cannot fix
- **Established:** If the most specific overload of a call fails only because a `nat` size cannot be inferred from the call, and that size does not occur in its parameter types, the compiled checker refuses the call: "Could not infer static argument nat n without context". With a numeral argument this happens even when every other reachable declaration takes the numeral at its default (`ee(5)` beside `ee[\nat n\](x: ZZ32)` and `ee(x: Any)`): the checker sticks with the sized declaration. But beside a declaration that only a coercion makes applicable (`ee(x: ZZ64)`), it passes over the sized one and runs the other (R-1390). If the unknown size is in the arm's parameter types, the checker silently drops the arm, where P-40 says it should refuse (R-400). A call whose argument's static type lies above the arm's domain (`ee(a)`, `a: Any`) is let through and the compiled run dies reading the size (R-446). Builds P-40: sizes are checked, and an unknown size is an error only where used.
- **Conditions:** Compiled checker. R-400, R-446, R-1390 have no tests.
- **Consequence:** A program must let every sized arm that a call can pick fix its size from the arguments. Do not rely on the checker refusing an unknown size that appears in parameter types (R-400).
- **Evidence:** Tests `compiler_tests/NatKnownSizeArm`, `XXXNatUnknownSize*`, `XXXSizedArmUnfixableRefused`.
- **Could not resolve:**
  - "arm": I read it as one declaration of an overload set; the skill uses the word only for dispatch-method tests. (concept)
  - "does not try it again without the numeral's default": try which declaration again, and without the default meaning what? (wording)
  - Is the refusal of `ee(5)` the intended answer under P-40 or a defect? It has an `XXX...Refused` test and no ledger row, yet the alternative behaviour beside `ee(x: ZZ64)` carries a row (R-1390); which of the two behaviours is the defect is not said. (wording)
  - "free of the size": the size does not appear in the parameter types; confirmed by the contrast sentence, but only implicitly. (wording)

### F-123, how a compiled object with no `asString` prints
- **Established:** A compiled object that declares no `asString` prints its bare type name, as walk does; a value whose Java class has its own `toString` (the compiled `RR32`) prints by that. Under the one library, `Object.asString` is `self.ilkName`. Walk's ilk names each type by its own name, also inside static arguments, tuples and arrows, except a string object and a `Ratio`, which it names by their traits `String` and `QQ`; the compiled path under the one library names those two by their objects (`FlatString`, `Ratio`) instead (R-1388). Through the prelude's `Object`, an object with a zero-argument member `toString` overflows the stack when printed (R-321). `asDebugString` and `asExprString` differ from walk where the specification is silent (R-363, R-1206). Static arguments print the same on both paths: `Cell[\String\]`, and `Cell(3)` is a `Cell[\ZZ32\]`.
- **Conditions:** The default printing; strings and `QQ` values differ under the one library; `toString` members break printing under the prelude.
- **Consequence:** A test can assert the default printed name on both paths, but not for strings, `QQ` values, or debug and expression forms; do not give a prelude object a zero-argument `toString`.
- **Evidence:** Gated by `compiler_tests/DefaultRenderRungS`; also `tests/LanguageTypeInstancesWalk`, `compiler_tests/LiteralDefaultCompiled`.
- **Could not resolve:**
  - "ilk", `ilkName`: the run-time type's name, I infer; the skill does not define it. (concept)
  - "bare type name": unqualified by api, or without static arguments? The next sentences say static arguments are named, so I read "without api prefix", but it is not said. (wording)
  - Under which library the title holds: `Object.asString` is given only for the one library, and the prelude is mentioned only for the `toString` overflow. (wording)

## Part 2: F-227, F-232, F-274, F-318, F-347

### F-227, a closed trait in an intersection, compiled checker
- **Established:** When an intersection's conjuncts include a closed trait (one with a `comprises` list), the compiled checker replaces it by those of its listed types that no other conjunct excludes, but only if that excluding conjunct names no type variable or inference variable; so `K ∩ R[\T\]` stays as written. When the right side is a union, an inference variable takes the whole union as one upper bound, and a type variable is tried through its bound as well as against each member. Result: a call through a parameter bounded by a closed trait and by a bound that excludes one of its listed types checks, and a generic declaration so bounded beside a declaration on the closed trait is a valid overload (also loaded by walk, F-258).
- **Conditions:** Compiled checker (`normConjunct`, `pSubInner` in `TypeAnalyzer.scala`). A call whose argument's type carries the parameter only inside `Box[\T\]`, under a ground second bound, stays refused (R-712). No library bound meets this case now that `Number` has no `comprises` clause (F-151).
- **Consequence:** A program may bound a type parameter by a closed trait plus an excluding trait and overload on it; the case does not arise in the library's array family.
- **Evidence:** Tests `compiler_tests/OverloadTwoBoundsClosed*`, `*TwoBoundsClosedTrait`, `*TwoGroundBounds*ClosedTrait`; the library claim "(read)".
- **Could not resolve:**
  - "closed trait": I infer a trait with a `comprises` clause; not defined in the skill. (concept)
  - "Below a union": as the supertype side of a subtype test? (wording)
  - "only carries the parameter, `Box[\T\]`" and "ground second bound": I guess "mentions `T` only as a static argument" and "a bound with no variables". (wording)
  - "valid by the reduction that reads the static parameters' bounds (P-157)": which reduction is meant (of overloading rules to a check?) is not said. (concept)
  - "Appendix I lists the question among the passages not yet revised": which question? (wording)
  - "(read)": I take it to mean read in the code, no run; the abbreviation is not explained. (wording)
  - "the array family": the library's array traits, presumably. (wording)

### F-232, the syntax tree's node hashes
- **Established:** Every generated AST node's hash starts from the hash of its class name, not from a JVM identity hash (written by makeAST's post-processing of ASTGen output and by the in-repo generators in `build.xml`); fields holding an `Option` are hashed by `NodeHash.of`, because the PLT `Option` classes hash by identity. So hash maps and sets of such nodes iterate in a fixed order, and so does the sequence of apis that `StaticChecker.checkApis` takes. Still hashed by identity: an inference variable's id (a bare `Object`), walk's `_WrappedFValue` (R-430), and the checker's index entries such as `DeclaredFunction`, which are not nodes. Their order affects no choice of `ApiTypeExtractor` (F-370), of a call's declaration (F-408) or of a bridge's candidate (F-455), but it does set the order in which the code generator writes a dispatch method's tests between arms neither more specific than the other (`OverloadSet.split`, via `TaggedFunctionName` hashes and `TopSort.depthFirstArray`), and the order of a class's methods (site not traced; F-354, R-996).
- **Conditions:** Nodes containing neither identity-hashed kind. The count stage's output does not depend on the inference variables' hash.
- **Consequence:** A worker can expect deterministic iteration over plain nodes, but not over index entries; the bytes of a dispatch method can vary between builds (see F-354).
- **Evidence:** Gated by `NodeHashJUTest`; `ApiTypeExtractor`'s choice by `OmittedReturnTypeFromApi`; the dispatch site read in the code.
- **Could not resolve:**
  - "Two kinds of value still hash through identity hashes": the two are the inference variable's id and `_WrappedFValue`, then index entries come as a third case; the count is confusing. (wording)
  - "nodes that hold neither kind of value below": a forward reference to the two kinds; readable after a second pass. (wording)
  - "Their hashes set the order": "their" = the index entries' (`DeclaredFunction`s), I take it. (wording)
  - makeAST, ASTGen, PLT `Option`: tool names the skill does not explain; not needed to use the fact. (concept)

### F-274, walk's No Duplicates Rule at equal declared domains
- **Established:** Walk refuses two declarations whose declared domains are equal, when at least one has static parameters of its own: "fails because their parameter lists have the same types". This holds even when the parameter-by-parameter check would order them; that check reads a type parameter as strictly below its bound, so it orders `h[\T extends Number\](x: T, y: T)` before `h(x: Number, y: Number)`, though both cover all pairs of numbers. A type parameter bounded by `Any` counts: `g[\T\](a: T)` beside `g(a: Any)` is refused by walk and by the compiled checker (F-296). A declaration with its own `where` clause `T extends A` beside the same declaration without it lies strictly inside and loads.
- **Conditions:** Walk, at load; one declaration generic, the other generic or plain.
- **Consequence:** Do not write a generic declaration beside a plain one (or another generic) over the same declared domain; add a `where` clause or change a parameter type to make one strictly inside.
- **Evidence:** Tests `tests/GenericBesideGenericSameDomain`, `GenericBesidePlainSameDomain`, `NoDuplicatesRuleWalk`, `NoDuplicatesRuleSizeWalk` (refused), `tests/GenericWhereBesideUnboundedWalk` (loads).
- **Could not resolve:**
  - "static parameters of its own": defined only later, in F-26; readable here as "generic". (wording)
  - Otherwise clear.

### F-318, walk's load check: a generic function beside a generic trait's functional method
- **Established:** At load, where the parameter-by-parameter check refuses a generic top-level function beside a functional method of a generic trait (the method has no static parameters of its own), walk instead reads the pair as two generics, the trait's static parameters standing for the method's (`genericPairValid`). In the exclusion test, the `self` parameter of a directly self-typed trait (parameter `X` bounded by the trait at `X`, and no `comprises` clause or one listing only `...`) is read as `C[\X\] & X`, so it excludes a type where either the trait's instance or `X` does. So a program's generic operators between an array of a number type and a number load beside a self-typed additive group's own, and run as compiled. If the pair is valid but the top-level generic's declared domain lies strictly inside the method's, walk refuses it: "the top-level function is more specific than the functional method", as the checker does, citing the specification as making this a static error.
- **Conditions:** Walk, load check. Not for a trait self-typed through another self-typed trait, nor a method with its own static parameters (refusal kept: R-999, R-1221). No extender rule of P-146: an object extending a self-typed trait at a type it is not loads and runs one of two fitting declarations (R-893). A plain top-level function beside a functional method, and a generic one beside a method of a trait without static parameters, still load (R-1385).
- **Consequence:** A worker can rely on walk accepting the library-shaped array/number operators beside `AdditiveGroup`'s; must not declare a top-level function more specific than a functional method of its name.
- **Evidence:** Tests `tests/ExclusionVectorScalarWalk`, `ExclusionArrayScalarLibraryShapeWalk`, `GenericBesideTraitMethodInsideWalk`; refusals `ExclusionVectorScalarOverlapWalk`, `GenericInsideTraitMethodReturnRuleWalk`, `GenericInsideTraitMethodRefusedWalk`.
- **Could not resolve:**
  - "own generic": I read "a declaration with static parameters of its own" (from F-26, later in the file). (wording)
  - "a `comprises` clause ... that lists only `...`": the `...` form of a `comprises` clause is not in the skill. (concept)
  - "`C[\X\] & X`": `C` is not introduced; presumably the trait. (wording)
  - "extender rule of P-146": not explained. (concept)
  - "still load (R-1385)": still load in general, or still load even where the top-level function is more specific (the defect)? (wording)
  - (conflict) The skill's `interpreter.md` says walk *loads* a generic top-level function inside a self-typed trait's functional method (R-894) and that the specification does not state the check; this entry says walk refuses it and cites `Specification/basic/overloading.tex:80-84` as stating it.

### F-347, a numeral's one value per place, compiled
- **Established:** On the compiled path, each place where a numeral is written holds one value made ahead of time. If folding the place type's numeral coercion gives an `int`, `long`, `float` or `double`, it is a JVM constant; otherwise a static field `numeral$coercion$N` of the component's class, filled once in its static initializer. If the place's type names a type parameter, the field belongs to the class its code is in, one per instance made by the class loader, filled once at first evaluation by a synchronized method. The code generator folds the coercion's body over a limited fragment (constants, bound names, natives on built-in representations, calls inside the fragment); the coercion's method `coerce_T№natural` or `coerce_T№point` is compiled once in the declaring component and called from any component; a program type's `-` on a negative constant runs once with it. The component's class is initialized in a root task before `run` (F-348).
- **Conditions:** Compiled path. By reading the code only: such a place inside an interface keeps the call at every evaluation, and no run met one.
- **Consequence:** A program's own numeral coercion runs once per place, not per evaluation, so side effects or cost in it happen once.
- **Evidence:** Tests `compiler/desugarer/NumeralCoercionFoldJUTest`, `library_tests/NumeralFoldIntegers`, `NumeralFoldFloats`, `compiler_tests/NumeralAcrossComponent`, `NumeralMinusOnceCompiled`, `NumeralCoercionOnceCompiled`, `NumeralGenericPlaceCompiled`.
- **Could not resolve:**
  - "the four numbers" of a numeral coercion: the skill core never says what they are (it points to `revival-changes.md`, which a cold reader may not read). (concept)
  - "filled once in its static initializer by the coercion's method of the four numbers as `ZZ` values": does "as `ZZ` values" qualify the four numbers or the result? (wording)
  - "such a place in an interface": a JVM interface (a trait's class) or a Fortress api? (wording)
  - "A number of the four that the checker typed at a bounded number type": "bounded number type" could mean a fixed-width number type or a type parameter with a number bound. (wording)
  - (wording) The title says the value is made "before the program runs", but the type-parameter place is filled at first evaluation and the interface place at every evaluation; the title overstates.

## Part 3: F-349, F-354, F-358, F-374, F-401

### F-349, walk's choice among declarations applicable only with coercion
- **Established:** When several declarations apply only with coercion and none is directly more specific than all the others, walk reads specificity through the other applicable declarations (`mostSpecificThroughOthers`) before it gives up with "Ambiguous coercion". It compares the declarations' instances at the call, except that, where one of two is generic and exactly one declared domain lies inside the other, the inner one wins. Without generics and without cycles this is the specification's choice. So a call with three declarations in a chain of coercions runs the head of the chain, as the compiled path does, and a float numeral left of an `RR32` operand runs `RR32`'s operator. Walk's numeral rule (F-366) runs first. So `pick(i, b)` (`i: ZZ32`, `b: Box[\RR64\]`) runs `pick(x: RR64, b: Box[\RR64\])` beside `pick[\T extends Number\](x: T, b: Box[\T\])`, as the specification and P-46 ask.
- **Conditions:** Walk, coercion-only candidates. The chain case is shown by a probe, no test.
- **Consequence:** A worker can expect walk to pick the most specific coerced declaration where the compiled path does, including the generic case.
- **Evidence:** `OverloadedFunction.bestMatchWithCoercion` read in code; tests `tests/NumeralLeftOfRR32Walk`, `CoercedTieGenericInstanceWalk`.
- **Could not resolve:**
  - "specificity read through other applicable declarations, where none wins directly": I guess a transitive reading of "more specific", but the rule is not stated. (wording)
  - "three declarations in a chain of coercions", "the head of the chain": which way the chain runs and which end is the head. (wording)
  - (conflict) The skill's `interpreter.md` lists this exact `pick(i, b)` call as a departure in which walk stops, 'Ambiguous coercion' (R-1359); the entry says it now runs the plain declaration.

### F-354, comparing jars cannot show that compiled code is unchanged
- **Established:** Two compiles of the same source by different builds may produce different bytes, because the order of a class's methods and of a dispatch method's tests follows JVM identity hashes (R-996). One build compiling twice cold gave equal classes on `832f7d0d91`; with probe Y's patch, two compiles of `CompilerBuiltin` by one build differed in 16 of 312 classes; on `d06e4710e5`, two cold compiles (one under `-XX:hashCode=0`) differed in 17 of 241 classes (16 dispatch-test orders between excluding arms, 1 method order). By reading the code, the order changes no method that runs for an overload set the rules accept; for a pair the checker wrongly accepts, whose overlap no arm covers, the order could decide which method runs (as R-918's pair), though no run shows it.
- **Conditions:** Measured on the compiler's prelude only; the one library's components were not compared.
- **Consequence:** Use tests, not byte comparison of jars, to show that a compiler change left code undisturbed; expect order-dependent results to flicker between builds.
- **Evidence:** Measured on `832f7d0d91` with and without probe Y's patch, and on `d06e4710e5`; the "which method runs" part read in `OverloadSet.split`.
- **Could not resolve:**
  - "probe Y": not explained; enough as a pointer to evidence. (concept)
  - Why probe Y's patch makes one build's two compiles differ when the base did not is not said. (wording)
  - Otherwise clear.

### F-358, the first compiled array-loop timing against the one library
- **Established:** In a scratch tree switched onto the one library by hand, a compiled loop `s += a[i] b[i]` over two `Array1` of 1,000 `RR64`, 5 million iterations in the program's own `seq` loop, took 1.4 s as a process (about 0.8 s after subtracting a one-line program's time) against 39.8 s (about 36 s) under walk, so about 45 times faster than walk; a Java loop over `double[]` took 7.5 ms cold and 4.4 ms warm, so the compiled loop is of the order of 100 times slower than Java. Boxing accounts for a factor of 6 to 7 (F-11, from Java models). The rest is unmeasured: the store wrapper's read with checks and `cast`, the range's closure per iteration, the accumulator's transaction check and box.
- **Conditions:** One run each; Fortress and Java in different sessions and loads; JIT warm-up inside the 0.8 s; verifier off. An order of magnitude only. Says nothing about microGPT's kernels (no matrix, library reduction or parallel loop).
- **Consequence:** Quote it only as an order of magnitude; do not use it to rank costs or to predict microGPT's time.
- **Evidence:** One run per measurement; a loop of this shape runs untimed on `main` in `one_library_tests/OneLibraryDot.test`.
- **Could not resolve:**
  - "Boxing explains 6 to 7 of that factor": a multiplicative 6-7 out of about 100, I take it; could be misread as additive. (wording)
  - "the store's wrapper": the one library's array store, presumably `FortressArrayStore`. (wording)
  - Otherwise clear.

### F-374, a compiled object's `var` field
- **Established:** On the compiled path an object's `var` field, or `var` value parameter, is a `MutableFValue` cell held in a `public final` JVM field made by the constructor. Every read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, with the same code as a top-level `var`; a loop body or function expression in the object's method captures the cell. A field without `var` holds its value directly with no check. This follows the `atomic` chapter, which requires a block to be atomic against all outside actions, so `var` fields must be tracked.
- **Conditions:** Compiled path. Every access pays the check, inside `atomic` or not; a mutable local that nothing captures does not (F-460). A `value` object with a `var` field (forbidden, not refused) is not strictly equivalent to another built alike: `V(1) === V(1)` is `false` (R-112).
- **Consequence:** A change of the transaction's variable code reaches fields with no second edit; a new kind of nested context must capture a `var` field's cell just as it does a top-level `var`'s. Do not give a `value` object a `var` field.
- **Evidence:** Tests `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled`.
- **Could not resolve:**
  - "choice A1 of `coordinator/CLIMB-BATCH-31.md`": is it a curator's decision (it has no P- number) or a worker's choice that could be revisited? (wording)
  - "`var` value parameter": an object's constructor parameter declared `var`; the skill does not describe value parameters. (concept)
  - `===` / "strictly equivalent": not defined in the skill core (it mentions `SEQV`). (concept)

### F-401, an exit out of an `atomic` block
- **Established:** On both paths, leaving an `atomic` block by an exit to a label commits the block's transaction and keeps its writes (compiled: `BaseTask.leaveTransaction` commits on `LabelExit`; walk: `FortressTaskRunner.doItOnce` commits on `LabelException`). A failed commit reruns the block; any other exception discards the writes. A nested block's commit passes its writes to the outer block, whose commit on the same exit stores them. Under walk a `tryatomic` runs the same `doItOnce`, nested inside `atomic`, and passes exits and Fortress exceptions out unchanged: the exit reaches its label with writes kept, a surrounding `catch` takes an exception with writes discarded.
- **Conditions:** Neither path tells an exit to an enclosing label from an exit to a label block that has already completed, so such a late exit also commits the atomic blocks it passes (R-1041). The `tryatomic` part is walk only.
- **Consequence:** A program may exit out of an `atomic` block and keep its writes.
- **Evidence:** Tests `tests/ExitOutOfAtomicWalk.fss`, `compiler_tests/ExitOutOfAtomicCompiled`, `tests/ExitOutOfTryAtomicWalk.fss`, `tests/ThrowOutOfTryAtomicWalk.fss`; the specification's "Atomic Expressions".
- **Could not resolve:**
  - `label` / `exit`: Fortress's labelled blocks and exits are not described in the skill; I read them as a break to a named block. (concept)
  - "a label block that has completed": how an exit can target a finished label block (a captured closure?) is not said. (concept)
  - The title says "on both paths", but the `tryatomic` half is walk only (the compiled path cannot compile `tryatomic`, per F-466). (wording)

## Part 4: F-433, F-443, F-446, F-450, F-452

### F-433, a call that writes static arguments
- **Established:** A call that writes static arguments (`f[\ZZ32\](n)`) can reach only declarations whose static parameters take those arguments by number and kind (and, for a dotted call under walk, by bound); a plain declaration of the name is never a candidate. The compiled checker types top-level and dotted calls this way, and walk runs them this way: beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is typed, and under walk run, at the generic instance. Under walk a dotted call drops generic methods whose bounds the written arguments break, prefers of two equal-domain instances the one whose declaration lies strictly inside, and refuses a single generic method whose bound is broken: 'a bound is not met'. The specification's overloading chapter assumes this substitution.
- **Conditions:** Departures: the compiled run time runs the plain declaration where the checker typed the generic instance (R-1257); walk runs a plain functional method at a call of a functional method with written static arguments (R-1290); walk's dotted call ignores a method's own `where` clause (R-1313); walk's top-level call ignores declarations' bounds, so two generics differing only in bounds are refused at the call as duplicates (R-1386). Tested with one plain and one generic declaration at a type argument only; not with `nat` arguments, several kinds of generic declarations, or `FORTRESS_LIBRARY=one`.
- **Consequence:** On the compiled path, do not rely on a written static argument to run the generic instance beside a plain declaration: the checker and the run disagree.
- **Evidence:** Runs at `0920e46a3b` (compiled refuses `s: String = f[\ZZ32\](n)` with 'Right-hand side has type Any'; walk prints 'generic'; compiled prints 'plain'); tests `tests/DottedStaticArgsPlainBesideGenericWalk.fss`, `GenericMethodWrittenBoundsWalk`, `GenericMethodWrittenBoundBrokenWalk`, `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`.
- **Could not resolve:**
  - "by their number and kinds": kinds of static parameters are in the skill (type, size, `bool`, `opr`); clear.
  - The evidence example gives the generic `f` a return type `Any` that the body's example lacks; the two examples are different programs, which is fine but not said. (wording)
  - Otherwise clear.

### F-443, the one library's walls on the compiled path
- **Established:** Against the one library, a compiled program can die, give a different value, or be refused where walk runs it. Dies: a `String` read through `Indexed[\Char,ZZ32\]` at `indices` (R-1357); a list comprehension after collecting (R-1352); `tests/StrictEquivalenceRuleWalk.fss` (R-1279). Wrong value: `tupS((z, w))` for `tupS[\T\](p: (T, T))` leaves the `ZZ32` element unconverted (R-1379); a string's or `QQ`'s ilk names `FlatString`/`Ratio` (R-1388). Refused: a `List`'s or `PureList`'s `l[#]` (R-1273, R-1159) and `l[1#2]` (R-1283); importing `QuickCheck` (R-1233); a numeral at a trait-typed parameter such as `AnyIntegral` beside a coercion-reached declaration (R-1277); `truncate(-2.5)`, ambiguous (R-1396); `sumA([1 2 3])` at `RR64[3]` (R-1378); `(1,2) < (1,2.5)` under both libraries (R-1380). A hand-written Java built-in type, other than a payload object, has two names at run time (R-995, no program shows it). A hand rehearsal met the walls one behind another.
- **Conditions:** Compiled path with the one library (the last refusal also under the prelude). R-1283 has no reproducer; R-995 has no program.
- **Consequence:** Walk passing does not mean the compiled run passes; a fix of one wall may expose another behind it.
- **Evidence:** Runs at each row's reproducer; R-1378, R-1379, R-1380 at step 7 of climb batch 39b's gate, R-1396 at step 7 of 39c's; the rehearsal in its scratch tree.
- **Could not resolve:**
  - `tests/StrictEquivalenceRuleWalk.fss` dies with no cause given; a worker cannot tell what construct to avoid. (wording)
  - "an open-range subscript `l[#]`, typed at `Indexed`'s": typed at `Indexed`'s declaration of the subscript? (wording)
  - "A call that opens a value to its size" (F-456): the idea of opening a value to its size is not in the skill. (concept)
  - "has two names at run time": what the two names are. (wording)
  - "ilk" again. (concept)

### F-446, walk checks a generic function's own `where` clause
- **Established:** Under walk, a generic function's own `where` clause bounds its instances: an instance whose static argument breaks `T extends S` is refused 'X must subtype S'. The check runs at every instance whose static arguments are not symbolic, inferred or written (`FGenericFunction.Factory.make`, `checkWhere`). A declaration so refused is not applicable, so two generic overloads differing only in clauses over excluding traits load, and each runs where its clause holds. The load check reads the clause beside a plain declaration (F-27) and as a bound when comparing declared domains (F-274). The compiled checker refuses such calls and accepts such overload pairs too (F-250).
- **Conditions:** Not checked for a `where` clause that introduces variables, for a dotted generic method's own clause (R-1313), or for a dotted method's condition on its object's parameter (R-777). A generic functional method's own clause is checked when alone (refused 'Failed to find any matching overload') but not among overloads, where a call runs a declaration whose clause is broken (R-1393).
- **Consequence:** A program may overload generic functions on `where` clauses over excluding traits; do not rely on it for dotted methods or overloaded functional methods under walk.
- **Evidence:** Tests `tests/WhereBoundFunctionCallWalk.fss`, `tests/GenericWhereOverloadsSameParamNameWalk.fss`.
- **Could not resolve:**
  - "the clause keys the function's symbolic instance": does the clause become part of a cache key, or does it bound the symbolic instance? (wording)
  - "a `where` clause that introduces variables": not in the skill. (concept)

### F-450, C4 with sizes as static parameters (a probe)
- **Established:** A probe's copy of C4 (not the model's files) writes the training step and Adam as methods of one generic object, `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with every array sized from those parameters, arithmetic on them, a method's own inferred size, or a witness such as `N[\nb nHead\]`. Under walk, its loss, gradient and Adam state equal C4's exactly (difference 0.0), in two variants (`MicroGptStatic`, `MicroGptViews`). The compiled checker, against the one library, reports no error site in the copy's vocabulary, loaders and model (C4 has 42), and does report planted errors at the ends of `step`, `adam` and the training loop.
- **Conditions:** The vocabulary is decision D's sized one, plus four more edits not about sizes. Under walk, a generic method whose declared type does arithmetic on its own size stops where its object is made (R-1337), so corpus keys take their size as a written static argument; relations between sizes such as `nEmbd = nHead headDim` are checked only at run time (R-767); a view's shape is written at its call. Compiled: the vocabulary and model compile, but a run stops first at R-1172 (the loaders import `File`); what lies behind is unmeasured; a copy whose loaders read no file reached the mask; passing the mask is unmeasured.
- **Consequence:** Model-line changes along this route go to the curator as diffs (`c4s/*.diff`) before any is built (P-87). Sized C4 type-checks; a compiled run of it is still blocked.
- **Evidence:** Runs at code equal to `690f0eaa69`, no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick` (17 of 17 checks each), and F-58's count command with `sites.py`.
- **Could not resolve:**
  - "a witness made at those sizes, such as `N[\nb nHead\]`": what a witness is and does. (concept)
  - "corpus keys": not explained. (concept)
  - "decision D's sized one (P-87, decision D's diff)": "decision D" is a label not defined here. (concept)
  - "four more edits ... are needed to reach no site": were they made in the copy (so "no site" holds), or still needed? (wording)
  - "a view whose shape each call writes", "`matShape`'s run-time index": the view mechanism is not explained. (concept)
  - "though the size read at run time runs compiled (F-456, the compiled call at an opened size)": what this adds to "unmeasured" is unclear. (wording)
  - "Past them": past R-1172 and the unknown wall, or past the loaders? (wording)

### F-452, a subscripted assignment in the compiled checker
- **Established:** Under the compile command, with either library (not under walk), `AssignmentAndSubscriptDesugarer` rewrites `a[p,q] := v` (compound and tuple assignments included) to the method call `a._[_]:=((v, p, q))` before the checker. So the checker's subscript-assignment case in `impls/Operators.scala` is reached by no compile. In the method call's check, two or more subscripts are tried as written, and if that fails, again as `a._[_]:=((v, (p, q)))`, a single tuple index, which a declaration taking one index at a tuple of `Index` types accepts (P-156), as the read `a._[_]((p, q))` is accepted (`subscriptAssignmentAtOneIndex`). A declaration that takes the subscripts apart keeps them apart.
- **Conditions:** Compiled checker. Whether a compiled run of the test's write into an unsized rank-2 array runs is not measured. Walk also passes the pair as one index (F-464).
- **Consequence:** Fix a subscripted assignment's checking in the method invocation's check, never in the Operators case, which no compile reaches.
- **Evidence:** Test `one_library_tests/UnsizedRankTwoSubscriptAssign`.
- **Could not resolve:**
  - "Compiled path, both libraries' checks.": a fragment; I read it as the scope. (wording)
  - "though the size read at run time runs compiled": as in F-450, unclear what it supports. (wording)
  - Otherwise clear.

## Part 5: F-455, F-89, F-460, F-464, F-466

### F-455, a compiled class's bridges for every supertrait
- **Established:** A compiled trait's or object's class extends its first supertrait's class; for every other supertrait it forwards the declared methods and writes the generic narrowing finders, tuple-joining bridges and plain narrowing bridges that the supertrait's class holds, each to the lowest declaration below with the same parameter types (and, for a generic, the same bounds at the type's instance, since by P-45 different bounds overload). So a call through any supertrait finds the declaration the type provides. A dotted call of an inherited generic method names its finder as the declaration does; an override reached through a later supertrait is bridged at its own instance. If two candidates tie (neither return type below the other), the bridge goes to the first by declaration place (file, line, column), as the checker breaks ties (F-408). By reading the code, a type that satisfies the Meet Rule for dotted methods has no tie, so the one library's rank-2 and rank-3 ranges have none.
- **Conditions:** Compiled path. A payload object's class (number objects, and under the one library `Boolean`, `Char`, `FlatString`) gets none of these bridges (R-1357). A declaration whose return type is not below the inherited one is not bridged even when it is the only candidate. The tie test `BridgeTieByPlaceCompiled` uses a program that breaks the Meet Rule and passes only while the checker accepts it (R-1382).
- **Consequence:** When R-1382 is fixed, `BridgeTieByPlaceCompiled` must change; do not count on bridges for payload objects.
- **Evidence:** Tests `compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `TupleBridgeThroughLaterSupertrait.test`, `InheritedGenericMethodCalledByName.test`, `OverrideBridgeInheritedTarget.test`, `other_compiler_tests/GenMet567.test`, `one_library_tests/OneLibraryRunArrayMapThroughArray.test`, `OneLibraryRunAssertMessage.test`, `OneLibraryRunVectorSum.test`, `OneLibraryRunWholeVectorAssign.test`, `compiler_tests/BridgeTieByPlaceCompiled.test`.
- **Could not resolve:**
  - "bridge", "finder", "generic narrowing finder", "tuple-joining bridge", "plain narrowing bridge": code-generator concepts the skill does not define; I guess JVM bridge methods that narrow a return type or join a tuple of arguments, and a finder as a method that locates a generic method's instance. (concept)
  - "to the lowest declaration below with the same parameter types": below what (the supertrait's declaration, in the type)? (wording)

### F-89, the one library's rank-2 and rank-3 ranges
- **Established:** In the one library, the left, right and full ranges of rank 2 and 3 extend `BoundedRange` through `BoundedRange2D` and `BoundedRange3D`, which are the meets of `Range2D`/`Range3D` and `BoundedRange`. The generic range traits declare `CMP`, `FORWARD_CMP` and the compact kinds' size abstract; the `ZZ32` kinds of rank 1 to 3 define them. `BoundedRange2D`/`3D` declare their own `every` and `atMost` per dimension, below both inherited declarations, which is the meet declaration the Meet Rule for dotted methods requires, so each bridge of these classes has one narrowest candidate (F-455). `#0`, `#(0,n)` and `#(0,n,m)` are empty.
- **Conditions:** One library. `#(0,n,m)` is asserted by no test, only measured in the rung's review. Compiled, `every` and `atMost` run on a left range of rank 2.
- **Consequence:** A worker can use `every` and `atMost` on these ranges on both paths.
- **Evidence:** `tests/RangeKindBodies.fss`, `tests/RangeDeclarations.fss` (`|#(0,3)|` is 0); `one_library_tests/OneLibraryRunRangeEvery`, `OneLibraryRunRangeAtMost`.
- **Could not resolve:**
  - "left, right and full ranges", "compact kinds": kinds of range not in the skill (`library.md` mentions only scalar `ZZ32` ranges and `CompactFullRange`). (concept)
  - `CMP`, `FORWARD_CMP`, `every`, `atMost`: what these members mean. (concept)
  - "which answer a `BoundedRange2D` or `BoundedRange3D` and a `FullRange2D` or `FullRange3D`": their return types, or their parameter types? (wording)
  - "The left and right ranges give the bodies from their parts, and the full ranges at their own type": which bodies. (wording)

### F-460, the compiled transaction check at a mutable local
- **Established:** A compiled mutable local keeps the `BaseTask.inATransaction()` check only (a) at every access, when a closure, local function or task names it, and (b) at accesses standing outside every atomic block, when an atomic block of its scope names it. `CodeGen.forLocalVarDecl` reads the scope once (`mutableLocalUses`): a use in a function expression's or local function's body, in a `do` block of several arms, or in a node the parallelism analysis marks worth a task, is a capture. Otherwise an access inside an atomic block goes straight to the transaction, and an access to a local no atomic block names goes straight to the cell. Case (b) is needed because a nested block's commit hands writes to the enclosing transaction, not the cell: without the check, a function with such a local, called inside an outer `atomic`, spun for ever in `Transaction.TXReadLocation`. The reading errs toward keeping the check.
- **Conditions:** Compiled path. A `for` loop's accumulator is captured by the loop's closure, so it keeps its check.
- **Consequence:** Locals in a loop that nothing captures lose the check (the probe's `TxArray`: 9 and 8 checks to none; one timing, under other agents' load, 20.75 to 8.03 ns per element); an accumulator in a parallel `for` still pays it.
- **Evidence:** Tests `compiler/codegen/LocalTransactionCheckJUTest` (bytecode), `compiler_tests/LocalRevertsInAtomicCompiled` (one and four threads); a probe of the spinning variant; one smoke-test timing.
- **Could not resolve:**
  - "It builds P-?1": P-?1 is a placeholder, not a permanent number; it cannot be cited or looked up. (wording)
  - "a `do` block of several arms": I take it as `do ... also do`, from F-467. (concept)

### F-464, walk's subscripted assignment with a tuple index
- **Established:** Under walk, `m[i, j] := v` passes `(i, j)` as one tuple index when the receiver's `_[_]:=` takes one index and no declaration takes the indices apart. Walk reads the arities of the operator's declarations on the receiver (`LHSEvaluator.takesOneIndex`), and packs the indices as the read `m[i, j]` does. The library's `Array2` and `Array3` declare forms that take the indices apart, so for them walk passes them apart. Builds P-156 (a tuple of indices is an `Index`); the compiled checker does the same (F-452).
- **Conditions:** Walk; depends on what the receiver's type declares.
- **Consequence:** A program's own indexed type may declare `_[_]:=` with one tuple index and still be written `m[i, j] := v`.
- **Evidence:** Test `tests/SubscriptAssignTupleIndexWalk.fss`; arities read in code.
- **Could not resolve:**
  - "where none takes the value and each index apart, or varargs, and one takes the value and one index": does "or varargs" mean "none takes varargs" or "none takes them apart or by varargs"? (wording)

### F-466, walk's nested transactions
- **Established:** Under walk an `atomic` or `tryatomic` block inside an open transaction runs as a nested transaction. It records each cell it reads; at its commit, or when an exception leaves it, it makes its parent a reader of each such cell (under the cell's lock, while the parent is active), so a writer outside both aborts the parent. A block that does not commit has its writes discarded at once. A nested block aborted by a writer before its exception reruns instead of throwing; a top-level block's exception passes out. Every `tryatomic` runs through `doItOnce`: a conflict inside it throws `TryAtomicFailure`, an abort of the enclosing transaction restarts the enclosing block. An exception out of a `tryatomic` inside `atomic` discards its writes, and `abort()` inside throws `TryAtomicFailure` for that `tryatomic` alone.
- **Conditions:** Walk. Array elements keep their own records (`AtomicFTypeArray.java`); a probe on `a[0]` kept 1,100 of 1,100 updates in three runs at four threads. The compiled path cannot compile `tryatomic` (R-353). Read in code, not run: `ReadSet(ReadSet)` copies nothing, so `ReferenceCell.cleanup` keeps none of the readers it means to keep; the readers it drops are ended transactions or the writer's ancestors.
- **Consequence:** A test that counts `tryatomic` successes inside `atomic` must also count the failures (`tests/nestedTransactions3.fss`).
- **Evidence:** Tests at four threads, failing before the change: `tests/AtomicNestedReadsKeptWalk.fss` (also two deep), `tests/TryAtomicInsideAtomicWalk.fss` (also exception and `abort()`).
- **Could not resolve:**
  - "so a writer outside both aborts the parent until it ends": until the parent ends, or until the writer ends? (wording)
  - "a probe of the lost reads' shape on `a[0]`": what "the lost reads' shape" names. (wording)
  - The `ReadSet` paragraph: is the defect harmless (the dropped readers are ended or ancestors) or a gap to record? Not said; no ledger row given. (wording)
  - "must add the failures": add them to the count (successes plus failures equal the attempts)? (wording)

## Part 6: F-467, F-26, F-405, F-380, F-37

### F-467, walk's uncaptured mutable local
- **Established:** Under walk, a mutable local that only one thread can reach keeps no transaction bookkeeping for the transaction current at its declaration. `UncapturedLocals` reads the scope when walk first binds the local: it is uncaptured if no closure, local function, object expression, `spawn` or `do ... also do` arm names it, and every atomic block naming it stands where nothing else in the scope runs beside it (not in an argument, operand, tuple element or subscript). `BaseEnv.putVariable` gives it a `ReferenceCell.Local`, which reads and replaces the value in place at the declaration's transaction, and keeps bookkeeping at any other transaction (inside a block that does not enclose the declaration), so the local still reverts.
- **Conditions:** Walk. A task-captured local keeps bookkeeping; typed immutable locals keep a plain `ReferenceCell`. No program result shows the difference, only the transaction log. Read in code: an aborted transaction runs on through such locals until it touches a shared cell, begins a nested block or reaches its commit (which fails and reruns); no value escapes.
- **Consequence:** An atomic block that runs beside another part of the scope must count as a capture: without that rule a probe saw torn reads (128, 93 and 27 in three runs). The log shrinks: a local declared in a block and written 20,000 times there holds 54 live `ValueNode`s at the block's end instead of 20,054 (declared outside the block: 20,054 both before and after).
- **Evidence:** Class histograms of a probe at `229ff3c188` (before) and `7307463f5f` (after), one thread; test `tests/LocalRevertsInAtomicWalk.fss`, a guard that passes before and after.
- **Could not resolve:**
  - "It builds P-?1": placeholder number. (wording)
  - "a local declared in a block": an `atomic` block, I assume, but not said. (wording)
  - `ValueNode`: a log entry, I infer. (concept)

### F-26, walk's choice between a generic and another declaration
- **Established:** Under walk, when one of two applicable declarations has static parameters of its own, the call chooses on declared domains where exactly one lies inside the other, not by written order. "Own static parameters": a generic function or constructor, or a functional method with static parameters in a trait or object that has none. The declared domain (walk's symbolic instance) is the parameter types with each type parameter standing for itself under its bounds. Generic dotted methods are chosen the same way (F-405). Where neither domain lies inside the other, each lies inside the other, or neither declaration has own static parameters, walk compares the instances' domains at the call. So a functional method of a generic trait or object is compared on its instance, except a generic trait's two generic functional methods with their own static parameters, which an extending object reads on declared domains (F-435). With coercion only, the same rule applies through the other declarations (F-349).
- **Conditions:** Walk dispatch. Builds P-45.
- **Consequence:** A worker can predict which declaration walk runs in a generic/plain pair from the declared domains, independent of order.
- **Evidence:** Gated by `tests/DispatchDeclaredDomain.fss`.
- **Could not resolve:**
  - The definition says a functional method has "own" static parameters only in a trait or object without static parameters; the exception sentence then speaks of a generic trait's generic functional methods "each with static parameters that the method declares". Whether those count as "own" for the main rule is left to the exception sentence; readable on a second pass. (wording)
  - Otherwise clear.

### F-405, walk's generic dotted methods of one name
- **Established:** Walk makes one symbolic instance per key for an object's generic methods, alone or beside others of the name. The key is the method's name and, for each static parameter, its kind and bounds; the method's own static parameters are compared by position, not name, and each type in a bound is qualified by its api (`Constructor.genericKey`). So an object's redeclaration of a trait's generic method at the same bounds hides it even with renamed parameters, and two with different bounds (including same-named types from two components) are overloads. At load, two instances are judged by the three overloading rules (F-435). A call without static arguments infers them and dispatches among the instances, inner declared domain first, read without the receiver, so where the declared parameter types are equal the inherited method can run before the object's (R-1271). A call with static arguments behaves as in F-433. A call on a receiver assumed at the trait runs as on the object; a generic method that is the only one of its name stops on such a receiver (R-922).
- **Conditions:** Walk. Refused at load: a generic dotted method beside a plain one of its name whose parameter type is a trait inside the generic's declared domain (`g[\U\](x: U)` beside `g(x: Number)`, R-1289). An object stops where made, 'Missing api name', when an inherited generic method's bound names an api its component does not import (R-1272).
- **Consequence:** Import every api that an inherited generic method's bound names; do not rely on the object's method winning over an inherited one with equal parameter types.
- **Evidence:** Tests `tests/GenericMethodOverloadArity.fss`, `GenericMethodOverloadSetWalk.fss`, `GenericOverloadStaticArgKindsWalk.fss`, `GenericMethodBoundsDifferWalk.fss`, `GenericMethodBoundSameNameWalk.fss`, `GenericFunctionalMethodsExcludingWalk.fss`, `tests/AsIfGenericMethodOverloadsWalk.fss`, `tests/AsIfDottedStaticArgsWalk.fss`.
- **Could not resolve:**
  - "that a trait or an object declares together": declared in one type, or overloaded together? (wording)
  - "a receiver assumed at the trait": an `asif` assumption (from `compiler.md`); clear after lookup.

### F-380, where a compiled numeral converts
- **Established:** On the compiled path, a numeral converts where it stands. At an expected type that declares a coercion from the numeral type (return type, typed binding, parameter, the static type of an `if`'s other typed branch), the checker converts the numeral itself (not its default) through that type's coercion, so the code generator folds it into a constant; out of range is a static error. This reaches every result position: block ends (also after a local declaration), `case`, `typecase`, `label` and its exits, `try`, `atomic`/`tryatomic` (inside the transaction), and each numeral element of a tuple or array literal. Where no type reaches, a join's results meet by one rule: numerals alone at their narrowest default; else the typed results' join, if each numeral converts into it; else the numerals' default, if each typed result's type lies below it. Type parameters' numerals meet the same way (F-73). A `typecase` selector fixes no type (F-342).
- **Conditions:** Compiled checker; code generation stops at `tryatomic` (R-353). A join that neither rule holds keeps a union with a numeral type (`k: ZZ32` beside `2.5`), so as a `typecase` selector a clause of the numeral's default is refused as unreachable (R-1373).
- **Consequence:** A worker can write numerals in any result position at a typed place and get exact constants; with no type, expect the default.
- **Evidence:** Read in `Misc.scala` (`numeralAt`) and `Functionals.scala` (`numeralMeeting`, `resultLeaves`); tests `compiler_tests/NumeralEndsBlockAfterDeclarationCompiled`, `BlockEndsInTupleOfNumeralCompiled`, `TupleBindingIfBranchesCompiled`, `NumeralJoinBeyondRange.fss`/`XXXNumeralJoinBeyondRange.test`, `NumeralEndsUntypedBlockCompiled`, `NumeralEndsUntypedTryCompiled`, `NumeralTryAfterDeclarationCompiled`, `NumeralTupleBranchesUntypedCompiled`, `AtomicExprNumeralArms`, `AtomicExprNumeralBody`, `TryAtomicExprNumeralArms`, `TypecaseBodyCoerceRungG`, `TryCompareCoerceRungE`, `LabelNumeralValueCompiled`, `one_library_tests/OneLibraryNumeralTypecaseLabel`, `OneLibraryNumeralMeetingRule`, `OneLibraryNumeralComprehension`, `OneLibraryNegatedNumeralAtQQ`.
- **Could not resolve:**
  - "where each typed result's type lies below it": number types are siblings (SKILL), so "below" by subtyping would almost never hold; does "below" mean subtype or "converts into"? (wording)
  - "the join" of results: the branches' results; inferable. Otherwise clear.

### F-37, a compiled `typecase` on a sized type
- **Established:** On the compiled path, a `typecase` clause on a sized type tests the value's own class with one `INSTANCEOF` on the instantiation's class (`Vec⟦FZZ32,3⟧` for `Vec[\ZZ32,3\]`), even when the size is a static parameter of the enclosing function, since the class loader puts the size in when it makes the function's instance. So it tells `Vec[\ZZ32,3\]` from `Vec[\ZZ32,4\]` without reading the size's descriptor (P-41).
- **Conditions:** Compiled path. Not run on the current code: a `typecase` on sized types that is a whole function body with numeral clause values crashed code generation when last measured (R-340); without sized types such a body runs (F-380).
- **Consequence:** A `typecase` on sizes is a cheap class test; avoid the sized whole-body shape of R-340 until re-measured.
- **Evidence:** Gated by `compiler_tests/NatRtCase`, `NatRtCaseGen`; bytecode read in `perf-probes/nat/size-probes.md` section 4.
- **Could not resolve:** none; clear.

## Part 7: F-73, F-342, F-368, F-448, F-339

### F-73, the compiled checker infers static arguments with coercion
- **Established:** For a type parameter that is the whole type of each parameter it occurs in (`T` in `pick[\T\](x: T, y: T)`), the compiled checker picks the narrowest type that every argument converts into and the bound allows, searching the arguments' static types, their coercion targets, and the bound (only if the bound is a trait other than `Object` or `Any`). A type parameter fixed by another argument through `Box[\T\]` lets a narrower argument convert at a `T` parameter (`scale(b, 3)` takes `T = RR64`). The expected type takes part (F-78). With no expected type, numerals meet by F-380's join rule: `pickb(z, 1)` for `z: ZZ64` is a `ZZ64`. Builds P-74 and P-49.
- **Conditions:** Compiled checker. Where neither join rule holds, the numeral keeps its own type: `pickb(u, -1)` for `u: NN32` runs at the `ZZ32` -1 (R-1373). Numerals inside a tuple argument are not reached: `(1,2) < (1,2.5)` is refused under both libraries (R-1380). Refused: a function argument with an unwritten parameter type, `fn x => x` (R-507); a call beyond 64 combinations of candidate types (R-506).
- **Consequence:** A generic call over mixed widths gets the narrowest common type; write parameter types on function-expression arguments and keep candidate combinations small.
- **Evidence:** Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC`, `InferCoercionShapes`; `one_library_tests/OneLibraryNumeralMeetingRule`.
- **Could not resolve:**
  - "the numeral keeps its own type: `pickb(u, -1)` ... runs at the `ZZ32` -1": "its own type" (the numeral type?) versus "the `ZZ32`" (its default); and what `T` becomes and what the call returns is not said. (wording)

### F-342, the compiled checker's numeral default
- **Established:** The compiled checker types a numeral by its own numeral type (`NaturalNumeral` or `RadixPointNumeral`, under both libraries). Where nothing fixes a type (untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a result with no declared return type, a `typecase` selector) it becomes `ZZ32`, or `ZZ64`/`ZZ` by value, or `RR64` with a radix point. So `(2.5).asRR64` is `RR64`'s getter and `(1/256).asRR64` is `QQ`'s, the folded quotient being a `QQ`. Numerals alone fixing a type parameter, or ending the branches of an `if` or `try`, take the narrowest default holding all (`either(true)` is a `ZZ64`). In choosing a declaration, conversion to the default ranks as no coercion. A numeral at a bounded number type out of range or rounding to infinity is a static error, also inside tuples and result positions; with no type fixed, a radix numeral that rounds to infinity at `RR64` is refused. A program type with no coercion from the numeral type refuses it. The numeral types may be written only as parameter types, never extended.
- **Conditions:** Compiled checker; builds P-173's checker and P-174's rules, P-174's four numbers except at a call and across components (F-407).
- **Consequence:** A worker can predict a numeral's type with no context; must not write `NaturalNumeral`/`RadixPointNumeral` as an extended type.
- **Evidence:** Read in `KindEnv.scala` (`getType`), `CoercionOracle.buildCoercion`; tests `compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `NumeralTypecaseSelector`, `RadixNumeralInfinityRefused`, `XXXLiteralTypeUnwritable.test`, `XXXNumeralBeyondZZ32Range.test`, `XXXNumeralBeyondRangeInTuple.test`, `XXXNumeralJoinBeyondRange.test`, `XXXNumeralTypeExtendedRefused.test`, `NumeralStaticDesignCompiled`; `tests/expTest.fss` passes compiled against the one library.
- **Could not resolve:**
  - "the four numbers" (a numeral coercion's): not defined in the skill core. (concept)
  - "a bounded number type": a fixed-width type, or a type parameter bounded by a number type? (wording)
  - "P-174's four numbers except at a call and across components (F-407)": does the exception mean the four numbers are not yet built at calls and across components? (wording)

### F-368, walk's array literal
- **Established:** Under walk an array literal becomes a library array, at the element type its place declares, else at the narrowest type holding its elements (else their join). Places that declare it: typed binding, top-level variable, field, parameter, assignment, declared return type, and a tuple element whose tuple type names the array type (also through an `if`, also with non-default numerals: `t: (RR64[2], ZZ32) = ([1 2], 3)`). As a call argument it is built where the parameter type converts it (`sumA([1 2 3])` at `RR64`); an overloaded call builds it at its elements' default before choosing. A `var` bound in a block to a literal is mutable. At top level the literal is built in the variable's cell (lazily for an immutable variable, so earlier readers, importers and `forVarDecl4`'s check see it). The declared size is checked at top level and in blocks with one message.
- **Conditions:** Walk. Written static arguments of a literal are ignored: `[[\RR64\] 1 2 3]` is a `ZZ32` array (R-12). The compiled code generator has no array-literal case (R-1245). Two questions are open for the curator: a rank-3 literal puts its horizontal elements on index 1, where the specification puts them on the last index (R-1387); the untyped literal's meeting departs from the specification's union typing, a worker's choice not decided (`rung-walk-numeral-places/REPORT.md` section 9, decision 4).
- **Consequence:** A model table can be a typed top-level literal under walk (`shp: ZZ32[9] = [...]`), but such a line will not compile; do not rely on the rank-3 index order or the untyped meeting rule.
- **Evidence:** Tests `tests/ObjectFieldArrayLiteral.fss`, `TopLevelArrayLiteral.fss`, `TopLevelArrayLiteralSize.fss`, `TopLevelArrayLiteralElement.fss`, `TypedTupleArrayLiteralWalk.fss`, `ArrayLiteralAssigned.fss`, `ArrayLiteralReturnDeclaredWalk.fss`, `ArrayLiteralArgument.fss`, `ArrayLiteralUntypedWalk.fss`, `ArrayLiteralLocalVar.fss`, `BlockArrayLiteralSize.fss`.
- **Could not resolve:**
  - "horizontal elements" of a rank-3 literal: the literal syntax (spaces, semicolons, newlines) for ranks 2 and 3 is not in the skill. (concept)
  - "the narrowest type that holds its elements": for typed elements of sibling number types, "holds" must mean "converts into"; not said. (wording)

### F-448, the compiled checker's array literal of numerals
- **Established:** Against the one library, the compiled checker types an array literal of numerals, alone or beside typed elements, at the expected array type's element type when one reaches it, else at the type where its elements meet (F-380's join rule). So `[k 2 3]` for `k: ZZ32` is a `ZZ32` literal, typed or not; `g: RR64[3] = [0 1 3]` and `q: QQ[2] = [0.5 1.5]` are accepted, as walk binds them; a literal as a tuple element at a tuple type naming an array type is accepted; `[-1 2 3]` passes `fortress compile` and `fortress typecheck`.
- **Conditions:** One library; checker only, since the code generator has no array-literal case (R-1245). A numerals' literal as a call argument at a wider element type is refused (`sumA([1 2 3])`, R-1378), where walk builds it.
- **Consequence:** Tests of these literals can assert only the checker's answer; pass a typed array, not a literal, to a wider parameter.
- **Evidence:** Read in `Misc.scala` and `Functionals.scala`; tests (checker only) `one_library_tests/OneLibraryNumeralArrayLiteral`, `NumeralArrayLiteralWiderElement`, `NumeralArrayLiteralMixedElement`, `OneLibraryNumeralArrayInTuple`; the negated numeral in the numerals audit's runs.
- **Could not resolve:** none; clear.

### F-339, both paths fold numeral expressions before the checker
- **Established:** Both paths fold an expression of numerals alone exactly into a numeral, in the phase `INTEGERLITERALFOLDING` after `PRETYPECHECKDESUGAR`; every phase order that runs the checker (`compile`, `typecheck`, a test's `typecheck` key, `desugar`) folds first. Folded exactly: `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/` by a nonzero numeral, `^` by an integer numeral, prefix `-`, `|x|`, `MIN`, `MAX`, comparisons; over integers `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `MINMAX`. Left alone: wrapping, saturating and bitwise operators, shifts, division by zero, a possible `-0.0`, an integer base at a negative exponent, and powers and `CHOOSE` beyond stated size limits. A result is an integer numeral, a decimal or prefix minus on one, `n / d`, `p.0 / d`, or a boolean: under walk `2147483647 + 1` is 2147483648 and `0.1 + 0.2` is `0.3`. Against the one library, the compiled checker converts a folded quotient `n / d` at a declared `RR64` or `RR32` by the type's own `/` on the exactly converted numerals, rounding once.
- **Conditions:** A folded quotient at a parameter, or one whose operand is wider than 53 or 24 bits, stays a `QQ` and is refused (R-1374).
- **Consequence:** A test that means fixed-width (overflowing or rounding) arithmetic must use typed operands, not bare numerals.
- **Evidence:** Tests `ProjectFortress/tests/NumeralFoldWalk.fss`, `compiler_tests/LiteralFoldCompiled.test`, `NumeralFoldJUTest`, `one_library_tests/TypecheckFoldsNumerals`, `OneLibraryFoldedQuotientAtRR64`.
- **Could not resolve:**
  - "`p.0 / d`": a radix-point numeral with a zero fraction over an integer? The notation is not explained. (wording)
  - "a decimal or prefix minus on one": "a decimal" = a radix-point numeral, I take it. (wording)

## Part 8: F-137, F-341, F-458, P-76, P-45

### F-137, walk infers static arguments with coercion
- **Established:** Under walk, a generic call's static arguments are inferred with coercion, also for the declaration an overloaded call has chosen. A lone type parameter (the whole type of each parameter it occurs in) takes the narrowest of its arguments' run-time types, their coercion targets and its bounds that admits every argument: `ZZ32` with `ZZ64` gives `ZZ64`; `ZZ64` with `RR64` gives the declared bound. With no narrowest candidate, it takes the bound or the arguments' join (F-141). `Box[\T\]` fixes `T` and lets a narrower argument convert, as compiled (F-73). Values at one type parameter, varargs and tuple elements among them, meet at the narrowest type holding them, each numeral converted from its exact value. A typed binding, top-level variable, field, assignment or declared return type passes its type to a call that is its whole value: that type fixes a parameter that the return type mentions other than as its whole type, and bounds one that only the return type mentions. So `i: ZZ64 = idK(3)` runs at `ZZ32` and converts the result; `q: QQ = idg(0.5)` runs at `RR64` and is refused (observed once). Builds P-74 and P-46.
- **Conditions:** Walk; run-time types, so where a static type is wider than the value the paths instantiate differently, a deliberate departure under P-59 (R-509). The expected type does not pass through `if`, `case`, tuples, array literals, a supertype of the return type, or a field setter called from outside; an overloaded generic call takes none (R-706). Read in code: a numeral fitting `ZZ32` passed alone at a parameter whose bound `ZZ32` neither extends nor coerces into is not reached by the inference.
- **Consequence:** Walk and compiled may instantiate a generic call differently when static and run-time types differ; write the expected type directly on the call's binding.
- **Evidence:** Gated by `tests/InferCoercionRungK.fss`, `NumeralMeetingRuleWalk`, `InferVarargs`, `InferTupleMixedWidthsWalk`, `CoercionTupleOverload`, `NumeralVarargsConvertsWalk`, `NumeralListDisplayDeclaredWalk`, `InferExpectedTypeCall`, `ExpectedTypeFixMethodField`, and the `XXXExpectedType*Walk.fss` tests.
- **Could not resolve:**
  - "a `ZZ64` goes into `RR64` only when written out (P-74)": needs an explicit conversion call? (wording)
  - "it takes its bound or the arguments' join, as F-141 says": which of the two, when, is left to F-141. (wording)
  - `q: QQ = idg(0.5)` refused: intended or a defect? No ledger row is given, and by P-76/F-341 a numeral at `QQ` would give 1/2. (wording)
  - "rung W's code, `5e2db81f39`", "the numerals audit's cell gen.16": labels not defined; fine as evidence pointers. (concept)

### F-341, walk's numeral
- **Established:** Walk evaluates a numeral to its default (integer: `ZZ32`, `ZZ64` or `ZZ` by value; radix point: the nearest `RR64`), carrying its four numbers, one value per site. At a typed binding, assignment, field, parameter, declared return type or coercion, it converts through the place type's coercion from `NaturalNumeral` or `RadixPointNumeral`, run with the four numbers, one result per site and type. A folded constant at a library number type converts from its exact value outside the coercion (a folded quotient only at a typed binding, assignment or declared return type). Out of range, rounding to infinity, no coercion, or outside the coercion's `where` clause: refused when the place runs. A stored numeral (`y = 0.1`) keeps only its default. At its default (untyped binding, untyped parameter or varargs element), a radix numeral that rounds to infinity at `RR64` is refused. A join of numerals alone gives the taken numeral at the narrowest default of all. Dispatch: F-366 and F-344. At load walk refuses a numeral type written anywhere but as a parameter type. Builds P-173 under walk.
- **Conditions:** Limits: a function expression's declared return type converts no numeral (R-1384); a folded constant rounding to infinity at `RR64` is that infinity with no error (R-1376); a folded quotient at a parameter is not converted (R-1399); where a join's result is typed the numeral keeps its default (R-1317), also an integer joined with a folded quotient (R-1400).
- **Consequence:** `q: QQ = 0.1` is exactly 1/10; `h = 0.5` is `true` for `h: QQ = 1/2`; but binding a numeral untyped first loses the exact value.
- **Evidence:** Tests `tests/NumeralTypesWalk.fss`, `NumeralOwnTypeWalk.fss`, `NumeralNoCoercionRefusedWalk.fss`, `NumeralAtReturnWalk.fss`, `NumeralWhereRefusedWalk.fss`, `NumeralFoldedConstantLibraryWalk.fss`, `NumeralRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityWalk.fss`, `NumeralPointRoundsToInfinityAtParameterWalk.fss`, `NumeralFoldedRoundsToInfinityWalk.fss`, `NumeralType*Walk.fss`, `FoldedQuotientAtRR64Walk.fss`, `RadixNumeralInfinityRefusedWalk`, `NumeralJoinNarrowestWalk.fss`, `NumeralEqualsNumberWalk`.
- **Could not resolve:**
  - "the numeral's four numbers": not defined in the skill core. (concept)
  - "and a coercion" in the list of places: a coercion as a place? (wording)
  - "`SEQV` a computed 0.5": `SEQV` is named in the skill but defined only in `revival-changes.md`. (concept)
  - "with the four numbers bound as numbers that convert where they stand, a `ZZ` where nothing fixes a type": which numbers are `ZZ`, and where they "stand" inside a coercion body. (wording)

### F-458, a tuple assignment, compiled and under walk
- **Established:** The compiled path desugars a tuple assignment before the checker (`AssignmentAndSubscriptDesugarer`, run by `PreTypeCheckDesugarer` only when `use_scala` and `assignment_desugar` both hold, so under the compile command, not walk). When the right side is a tuple expression of the same arity, elements that are literals or literal operators that the fold makes one constant are assigned directly, so their numerals convert at the variables' types; all other elements go to temporaries first, so everything that can raise or read a variable is evaluated before any assignment (the specification's two phases). So `(c, d) := (1, 0.5)` for `var d: QQ` compiles and gives 1/2. Walk evaluates the assignment itself (`Evaluator.forAssignment`) and refuses that example (R-1318). `PreDisambiguationDesugaringVisitor.forAssignment` returns the node unchanged on both paths.
- **Conditions:** A non-constant element (a call, `1 DIV 0`, a program's own operator) is bound to a temporary at its own type and assigned from it as from a variable.
- **Consequence:** Fix tuple assignment in `AssignmentAndSubscriptDesugarer` (compiled) or `Evaluator.forAssignment` (walk), never in `PreDisambiguationDesugaringVisitor`, which changes nothing.
- **Evidence:** Tests `one_library_tests/TupleAssignNumeralsCompiled`, `compiler_tests/TupleAssignRightSideFirstCompiled`, `tests/XXXTupleAssignNumeralsWalk`, the team's `compiler_tests/XXX6at`; the switches read in code.
- **Could not resolve:**
  - (wording) The title says each element "that reads no variable" is assigned directly; the body narrows it to literals and folded constants, and a call with no variables keeps a temporary.
  - What happens to a numeral inside a non-constant element at a `QQ` variable (refused?) is not said. (wording)

### P-76, the integer numeral's type `NaturalNumeral`
- **Decided:** An integer numeral has the type `NaturalNumeral` (the Working Draft's name), and each of the eight number types converts from it: exactly into the five integer types and `QQ`, with one rounding into `RR64` and `RR32`. Where nothing fixes a type it is `ZZ32`, else `ZZ64` or `ZZ` by value (P-173). `NaturalNumeral` replaces `IntLiteral`, the name the prelude and the interpreter's library used, and `IntLiteral`'s arithmetic is dropped, because numeral-only expressions fold before the checker.
- **Applies:** Both paths, every integer numeral. Walk, until it runs the checker (P-12), converts at each place that fixes a type and uses the default elsewhere (F-341).
- **Requires:** Do not use or reintroduce `IntLiteral` or arithmetic on the numeral type; rely on the fold for numeral expressions.
- **Unfinished:** Not stated. Walk's static checking waits for P-12.
- **Could not resolve:**
  - "the Working Draft": which document (a draft of the specification?) is not said. (concept)
  - "exactly into the five integer types": only within range, I assume (F-342 refuses out of range); the position does not say. (wording)
  - Whether `IntLiteral` is already gone from both libraries, or is still to remove. (wording)

### P-45, overloads may differ in their static parameters
- **Decided:** Overloaded declarations may differ in their static parameters. The specification drops its sentence forbidding this (kept as superseded text) and states the type group's 2011 overloading model instead, with three rules: No Duplicates, Meet, Return Type. The Return Type Rule is checked over every instance of a generic declaration that the argument types allow. One old rule survives: if one generic declaration is more specific than another, their static parameters must line up position by position, as for Java's overriding of a generic method. Walk chooses among overloads by declared parameter types, not written order, and at load judges each pair of generics by the checker's rules on declared domains, not refusing a pair merely because no parameter types exclude. Walk and the checker must accept the same pairs. The library repairs by its own declarations the overload sets the checker refused; no microGPT line changes.
- **Applies:** All overload sets with generic declarations, both paths. The surviving rule is tested by the checker only when both have equally many own static parameters (F-75).
- **Requires:** Keep walk's and the checker's verdicts on overload pairs equal; fix overload sets in the library, not in the model program.
- **Unfinished:** Walk compares two functional methods of a generic trait on the call's instance, except two generic functional methods (F-26); both paths refuse the paper's valid example (R-539); walk refuses two generic functional methods nested in a type without static parameters (R-779); walk loads a duplicate pair of generic dotted methods, dropping the second (R-1268); checks a generic trait's pair only when an object is made (R-1269); refuses a triple where the third covers the overlap (R-1270); walk and checker disagree on two kinds of pair (R-787, R-788).
- **Could not resolve:**
  - "their static parameters must line up position by position": same kinds, same bounds, or just correspondence by index? (wording)
  - "The library repairs ... the overload sets that the checker refused": done, or still required? (wording)

## Part 9: P-176, P-175, P-?1, and the summary

### P-176, a numeral at a place is one value, made once
- **Decided:** A numeral at a place denotes one value, the same on both paths and made once. The compiler folds the coercion instantiated for it (P-174): a JVM `int`, `long`, `float` or `double` becomes a class-file constant; anything else (a `QQ`, a program's own type) is built once per place by the constructor call on constants into a `static final` field filled at class load, together with a program type's own `-` on the numeral. Walk fixes the coercion's static arguments from the numeral's four numbers, runs it at the place's first evaluation, and keeps the result; until it runs the checker (P-12), it refuses a numeral only when the place runs. Before the switch-over the compiler's prelude carries this design (P-37). Why: a numeral is a program constant, and a field filled once at load is the nearest a class file comes to an object constant.
- **Applies:** Every numeral place, both paths, both libraries. The tree departs at a place whose type names a type parameter: one field per instance, filled at first evaluation (F-347).
- **Requires:** Do not re-evaluate a numeral's coercion per evaluation; keep walk and compiled values at a place equal.
- **Unfinished:** Walk's static refusal (waits for P-12). Whether the type-parameter departure is accepted or to be fixed is not said.
- **Could not resolve:**
  - "the numeral's four numbers", "the coercion instantiated for it": the numeral coercion's static parameters and the four numbers are not defined in the skill core. (concept)
  - "The tree departs": an accepted departure or a gap to close? (wording)

### P-175, compiled call arguments in parallel; the range's grain size
- **Decided:** On the compiled path, a call's arguments run in parallel where `ParallelismAnalyzer` judges them worth a task, as a tuple's elements do, so a reduction's two halves (`red.join(loop'(lo, mid-1), loop'(mid, hi))`) run in parallel. The one library's parallel range stops splitting at a grain size, a chunk that runs efficiently in sequence, not at single elements. A group of forked arms must join every arm before it completes abruptly. Declined: having the library bind the halves as a tuple, and leaving reductions sequential. Why: the specification evaluates each argument in its own implicit thread, walk forks a call's arguments, and microGPT's parallelism is its reductions; otherwise every `SUM`, `DOT` and `BIG MAX` would run one body at a time once compiled programs use the one library.
- **Applies:** Compiled path; the one library's parallel ranges and reductions.
- **Requires:** Do not serialise call arguments in the code generator; do not split ranges down to single elements; join every forked arm on abrupt completion too (F-350 says what the code does now).
- **Unfinished:** Not stated whether the grain size is built or what its value is; the abrupt-completion join is described as missing in the past tense, with F-350 for the present.
- **Could not resolve:**
  - "and split down to single elements when the curator decided": at the time of the decision, or whenever the curator decides? (wording)
  - "in his words": whose (the curator's, presumably)? (wording)
  - "`loop'`": a library-internal function, not explained; not needed. (concept)

### P-?1, no transaction check at a local that nothing captures
- **Decided:** A mutable local that no closure, local function or task captures takes no transaction check, on both paths: compiled code does not ask whether a transaction is open, and walk keeps no bookkeeping for it. An access inside an atomic block that does not enclose the local's declaration still goes to the transaction, so the local reverts. Walk's repair of its nested transactions is made in the same change, since it touches the same code. Why: an atomic block undoes and isolates only what existed before it began, and an uncaptured local is reached by one thread only.
- **Applies:** Mutable locals, both paths.
- **Requires:** Do not add a transaction check or bookkeeping at an uncaptured local; keep it at captured ones; keep the revert inside atomic blocks that do not enclose the declaration.
- **Unfinished:** Not stated; F-460 and F-467 describe it as built.
- **Could not resolve:**
  - "P-?1": a placeholder, not a permanent number, so this entry cannot be cited, and F-460 and F-467 cite it by that placeholder. (wording)
  - (conflict) The position lists closure, local function or task as captures; F-460 also counts a `do` block of several arms, and F-467 an object expression, a `spawn`, and an atomic block that runs beside another part of the scope; F-460 also keeps the check at accesses outside an atomic block that names the local. The position does not mention these, so "takes no transaction check" reads broader than the built rule.
  - "Walk's repair of its nested transactions goes with it": part of what the decision requires, or a note on how it landed? (wording)

## Summary

| Entry | Verdict |
|---|---|
| F-12 | Mostly clear; "loop-only", the scope of "within the boxing and the cell", why `double[]`, and the library/commit/machine unstated |
| F-27 | Mostly clear; why it "builds P-46", "below both", unsettled search, F-252/R-539's place in the subject |
| F-250 | Mostly clear; "a `where` clause's own variable" (concept), "share a parameter name", "it" in R-537 |
| F-69 | Blocked in part: whether the `ee(5)` refusal or R-1390's behaviour is the defect; "does not try it again without the numeral's default"; "arm" |
| F-123 | Mostly clear; "ilk" (concept), "bare type name", which library the title covers |
| F-227 | Blocked in part: "closed trait", "below a union", "only carries the parameter", "ground", P-157's "reduction", "the question" in Appendix I, "(read)" |
| F-232 | Clear on a second read; the count of "two kinds" of identity-hashed values is confusing |
| F-274 | Clear |
| F-318 | Mostly clear; the `...` comprises form and "extender rule of P-146" (concept); R-1385's scope; conflicts with the skill's R-894 statement |
| F-347 | Blocked in part: "the four numbers" (concept); title overstates "before the program runs"; "interface"; "bounded number type" |
| F-349 | Mostly clear; "through other applicable declarations", the chain's head; conflicts with the skill's R-1359 departure |
| F-354 | Clear |
| F-358 | Clear |
| F-374 | Clear; status of "choice A1" unclear |
| F-401 | Mostly clear; label/exit and a completed label block (concept); title's "both paths" vs the walk-only `tryatomic` half |
| F-433 | Clear |
| F-443 | Mostly clear; the cause of R-1279's death, "opens a value to its size" (concept), "two names at run time" |
| F-446 | Mostly clear; "the clause keys the function's symbolic instance", variable-introducing `where` (concept) |
| F-450 | Blocked in part: "witness", "corpus keys", "decision D", views (concept); whether the four edits were made; "Past them" |
| F-452 | Clear |
| F-455 | Blocked in part: bridges, finders and their kinds (concept); "the lowest declaration below" |
| F-89 | Blocked in part: left/right/full ranges, compact kinds, `CMP`, `FORWARD_CMP`, `every`, `atMost` (concept); "which answer ..." |
| F-460 | Clear, apart from citing the placeholder P-?1 |
| F-464 | Clear; one parse of "or varargs" is ambiguous |
| F-466 | Mostly clear; "until it ends", "the lost reads' shape", the `ReadSet` defect's status, "add the failures" |
| F-467 | Clear; "a block" unspecified; cites P-?1 |
| F-26 | Clear on a second read |
| F-405 | Clear; "declares together" |
| F-380 | Mostly clear; "lies below" for sibling number types |
| F-37 | Clear |
| F-73 | Mostly clear; "keeps its own type ... runs at the `ZZ32` -1" |
| F-342 | Mostly clear; "four numbers" (concept), "bounded number type", the exception "at a call and across components" |
| F-368 | Mostly clear; "horizontal elements" of a rank-3 literal (concept) |
| F-448 | Clear |
| F-339 | Clear; `p.0 / d` notation |
| F-137 | Mostly clear; whether `q: QQ = idg(0.5)` refused is intended; "only when written out" |
| F-341 | Blocked in part: "four numbers" and how they convert inside the coercion (concept); `SEQV` |
| F-458 | Mostly clear; title's "reads no variable" broader than the body's constants |
| P-76 | Mostly clear; "the Working Draft"; whether `IntLiteral` is gone; range limit unstated |
| P-45 | Clear; "line up position by position"; whether the library repair is done |
| P-176 | Mostly clear; "four numbers" (concept); whether the type-parameter departure is accepted |
| P-175 | Mostly clear; "when the curator decided", "his"; whether the grain size is built |
| P-?1 | Blocked in part: placeholder number; the position's captures are narrower than F-460's and F-467's built rules |
