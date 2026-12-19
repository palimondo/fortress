<!-- The record-landing workflow's evidence of the entries: each FACTS and POSITIONS entry that 2350a5d51..2e2334a29 added, changed or removed (the batch 42b, landed at 09528d13b, and the landing's own steps to 2e2334a29), written by evidence.py. -->

# The entries that the range changed

- The batch, 2350a5d51..09528d13b: 70 entries: F-37, F-38, F-53, F-67, F-71, F-73, F-75, F-119, F-122, F-130, F-134, F-136, F-181, F-226, F-233, F-240, F-255, F-256, F-264, F-277, F-282, F-297, F-306, F-313, F-320, F-325, F-333, F-347, F-351, F-354, F-356, F-366, F-370, F-372, F-373, F-374, F-377, F-378, F-382, F-428, F-435, F-444, F-451, F-456, F-479, F-482, F-484, F-490, F-492, F-496, F-507, F-512, F-513, F-521, F-522, F-523, F-525, F-556, F-557, F-558, F-561, F-562, F-563, F-564, F-565, F-566, F-567, F-568, F-569, P-197
- After the landing, 09528d13b..2e2334a29: 0 entries
- Now over 600 characters: 68 of 70: F-37, F-53, F-67, F-71, F-73, F-75, F-119, F-122, F-130, F-134, F-136, F-181, F-226, F-240, F-255, F-256, F-264, F-277, F-282, F-297, F-306, F-313, F-320, F-325, F-333, F-347, F-351, F-354, F-356, F-366, F-370, F-372, F-373, F-374, F-377, F-378, F-382, F-428, F-435, F-444, F-451, F-456, F-479, F-482, F-484, F-490, F-492, F-496, F-507, F-512, F-513, F-521, F-522, F-523, F-525, F-556, F-557, F-558, F-561, F-562, F-563, F-564, F-565, F-566, F-567, F-568, F-569, P-197

Each entry below: its size at the base, at the landing and now, its section now, its line at the base and now, the history blocks of the range (oldest first, each with who wrote it and its note), and the report sections that it or a block cites, as numbers [S1], [S2] ... into the last part, "The cited sections". Print an entry's whole history with `facts-extract.sh 'history:F-N'`.

## F-37, changed

- Size: at the base 918 characters; at the landing 936 characters; now 936 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-37 **On the compiled path, a `typecase` clause on a sized type tests the value's own class, also when the size is a static parameter of the enclosing function.** The test is one `INSTANCEOF` on the class of the instantiation, as `Vec⟦FZZ32,3⟧` for `Vec[\ZZ32,3\]`. In a generic function, the class loader puts in the size when it makes the function's instance. So a `typecase` tells `Vec[\ZZ32,3\]` from `Vec[\ZZ32,4\]` without reading the size's descriptor, the object that carries a size at run time (P-41). Not run on the current code: a `typecase` on sized types that is a whole function body, whose clause values are numerals, one of the shapes that crashed code generation when last measured (R-340). Without sized types such a body runs (F-380, a numeral converted where it stands). Gated by `compiler_tests/NatRtCase` and `NatRtCaseGen`; the bytecode was read in `perf-probes/nat/size-probes.md` section 4.

Now:

- F-37 **On the compiled path, a `typecase` clause on a sized type tests the value's own class, also when the size is a static parameter of the enclosing function.** The test is one `INSTANCEOF` on the class of the instantiation, as `Vec⟦FZZ32,3⟧` for `Vec[\ZZ32,3\]`. In a generic function, the class loader puts in the size when it makes the function's instance. So a `typecase` tells `Vec[\ZZ32,3\]` from `Vec[\ZZ32,4\]` without reading the size's descriptor, the object that carries a size at run time (P-41). Not run on the current code: a `typecase` on sized types that is a whole function body, whose clause values are numerals, one of the shapes that crashed code generation when last measured (R-340). Without sized types such a body runs (F-380, a numeral converted where it stands). Gated by `compiler_tests/NatRtCase` and `one_library_tests/NatRtCaseGen`; the bytecode was read in `perf-probes/nat/size-probes.md` section 4.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-38, changed

- Size: at the base 557 characters; at the landing 593 characters; now 593 characters.
- Section now: "The checker and the one library".

At the base:

- F-38 **The compiled dispatcher chooses an overload arm generic in a size by the value's size, and the arm reads its size.** Called with an argument typed `Any`, the dispatcher reads the size off the value's descriptor. It skips a size parameter's `extends` clause, which no size's descriptor could meet (`compiler/OverloadSet.java`). The checker's return-type rule for such arms reads a size as it reads a type parameter (F-68). Gated by `compiler_tests/NatRtDisp`, `NatRtDispSize` and `NatRtDispTrait`. Detail: `perf-probes/nat/size-probes.md` section 2.

Now:

- F-38 **The compiled dispatcher chooses an overload arm generic in a size by the value's size, and the arm reads its size.** Called with an argument typed `Any`, the dispatcher reads the size off the value's descriptor. It skips a size parameter's `extends` clause, which no size's descriptor could meet (`compiler/OverloadSet.java`). The checker's return-type rule for such arms reads a size as it reads a type parameter (F-68). Gated by `compiler_tests/NatRtDisp`, `one_library_tests/NatRtDispSize` and `one_library_tests/NatRtDispTrait`. Detail: `perf-probes/nat/size-probes.md` section 2.

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-53, changed

- Size: at the base 1904 characters; at the landing 1906 characters; now 1906 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-53 **At the last landed gate, climb batch 42's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 42's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

Now:

- F-53 **At the last landed gate, climb batch 42b's, the distance to the switch-over is 0 errors and the checker count is 0.** The distance counts the compiled checker's distinct errors over fourteen components of the interpreter's library and their apis: twelve, and `List`'s two imports, `CovariantCollection` and `OneShotFlag` (F-288). It runs every checker stage of each component whatever the earlier stages reported. It classes the errors by root cause in the `#class` rows of its table, which `tools/distance/classify.py` assigns, such as X1 for an export error, BR for a big operator's body and OT for the other body errors; at a distance of 0 there are none. At that gate the distance checks `value object Char` and the `FortressLibrary` component to their end, and its table reads `#crash none` (F-334, the checker's new order). The checker count checks only the `FortressLibrary` component, with the apis it imports, and each unit stops at its first failing checker stage, save a held tie (F-42). The component's run ends clean, which the count stage reads as 0 (`tools/checker-count/run.sh`), and its table reads `#crash none`. A rise in either is reported and turns no gate red on its own (P-39, the count never red). The count stage turns the gate red on three faults: a crash line that no rung declared in its manifest (`expectedCheckerCrash`); a table with no total; and a stale shadow, when the tracked `StaticChecker` no longer matches the checksum that `run.sh` records for its instrumented copy (`checker-count/shadow-src/`). The last landed gate's tables are that batch's `compile-ladder/climb-batch-<N>/gate/distance.txt` and `checker-count.txt`, and the per-site list `compile-ladder/gate/distance-sites.tsv` holds the last landed gate's sites, none now. Evidence: the two tables of climb batch 42b's gate. Detail, for the classes: `perf-probes/prelude/distance-triage.md` section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-19 16:32Z · rewritten · by climb batch 42b commit stage: the last landed gate is climb batch 42b's: compile-ladder/climb-batch-42b/gate/distance.txt '#total 0' and '#crash none', checker-count.txt '#total 0' and '#crash none'; the per-site list empty

## F-67, changed

- Size: at the base 1612 characters; at the landing 1681 characters; now 1681 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-67 **The compiled type checker checks `nat` and `int` static parameters, the sizes.** A size is a size parameter's name, a literal or an operation on sizes. Two sizes are equal when their written forms are, once each operation on numerals is computed, so `2 3` equals `6` but `m n` does not equal `n m` (F-146, the checker's size arithmetic). A size parameter read as a value is a `ZZ32` (`scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `compiler_tests/NatValueZZ32Compiled`); one of a numeral coercion's four numbers, a `nat` parameter too, is not a size, and is a `ZZ` where nothing fixes a type (F-342). A call that leaves a size unknown is refused, "Could not infer static argument ... without context"; F-69 gives when an overload set is refused and when it is not. The checker refuses to infer a `bool`, `dim` or `unit` static argument, a defect (R-307, `XXXNatBoolChecker`). It compares no `bool` arguments in the rule that no type extends two instantiations of one generic trait, so two instantiations that differ only in a `bool` argument pass it and stop in code generation (F-48; R-406, its repair a part of P-40). It builds P-40, the curator's decision that sizes are checked and that a size which inference leaves unknown is an error only when it reaches a type, a name or a value. Gated by `compiler_tests/NatInferredChecker`, `NatWrittenChecker`, `NatMethodChecker`, `NatExportChecker` and `XXXNatMismatchChecker`. Detail: `compile-ladder/rung-nat-checker/REPORT.md` section 1; for a size read as a value, `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".

Now:

- F-67 **The compiled type checker checks `nat` and `int` static parameters, the sizes.** A size is a size parameter's name, a literal or an operation on sizes. Two sizes are equal when their written forms are, once each operation on numerals is computed, so `2 3` equals `6` but `m n` does not equal `n m` (F-146, the checker's size arithmetic). A size parameter read as a value is a `ZZ32` (`scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `compiler_tests/NatValueZZ32Compiled`); one of a numeral coercion's four numbers, a `nat` parameter too, is not a size, and is a `ZZ` where nothing fixes a type (F-342). A call that leaves a size unknown is refused, "Could not infer static argument ... without context"; F-69 gives when an overload set is refused and when it is not. The checker refuses to infer a `bool`, `dim` or `unit` static argument, a defect (R-307, `XXXNatBoolChecker`). It compares no `bool` arguments in the rule that no type extends two instantiations of one generic trait, so two instantiations that differ only in a `bool` argument pass it and stop in code generation (F-48; R-406, its repair a part of P-40). It builds P-40, the curator's decision that sizes are checked and that a size which inference leaves unknown is an error only when it reaches a type, a name or a value. Gated by `compiler_tests/NatInferredChecker`, `one_library_tests/NatWrittenChecker`, `one_library_tests/NatMethodChecker`, `one_library_tests/NatExportChecker` and `compiler_tests/XXXNatMismatchChecker`. Detail: `compile-ladder/rung-nat-checker/REPORT.md` section 1; for a size read as a value, `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S2] `compile-ladder/rung-numeral-checker/REPORT.md`, "1. What changed and why".

## F-71, changed

- Size: at the base 2554 characters; at the landing 2605 characters; now 2605 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-71 **Of the `typecase` forms that give a variable a clause's type, the shorthand `typecase x of T`, the binding form `typecase x = e of` and the clause-binding form `typecase e of y: T`, only the clause-binding form gives it at every clause on both paths.** So write the clause-binding form, as the library does (F-134, the compiled clause's bound name): its `cast` writes `typecase x of x':T => x' ... end`. Walk gives the variable the clause's type in the shorthand form, observed at a trait type and at an arrow type. In the shorthand form the compiled checker rebinds an immutable variable other than `self`, written as a name with no api before it, at each clause whose guard is a type, not a pattern, strictly below the variable's type, at the clause's type. Limits of the shorthand on the compiled path: at a clause whose type is neither below nor above the variable's, so that their meet is an intersection, the variable keeps its own type, and a clause that uses it as a `T` is refused, which walk runs (R-1294); a clause that does not use it as a `T`, as in the library's `instanceOf`, passes; a tuple of variables is not narrowed, read in the code with no run. So a `typecase` over a variable needs no named binder at a clause below the variable's type, and needs one at a trait that the variable's type does not extend. The language has the binding form: the specification's grammar, `TypecaseBindings ::= TypecaseVars [= Expr]`, and its prose (`Specification/basic/expressions/typecase.tex:58-59`, `:79`), and the team's 2012 restart, `Binding ::= BindId = Expr` (`Documentation/Specification/Data/bnf.txt:632-641`); the section's 2009 note that it awaits the pattern-matching proposal (`typecase.tex:15`) is older than the restart. Neither path accepts it, a defect of the parser: it parses as the equality `x = e`, so both refuse `typecase rp = p of`, 'Variable rp is not defined' (R-1209). Evidence, observed in tests: `compiler_tests/TypecaseNarrowsVariable`, `TypecaseUnrelatedClauseMembers` and `TypecaseUnrelatedClauseRuns`, and `XXXTypecaseNarrowsToIntersection` for the refusal at an intersection; walk's shorthand and the binding form's refusal observed in probes, with no test. Detail: `compile-ladder/rung-exclusion-remainder/REPORT.md` section 15; the rebinding, `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 3, and its `SKEPTIC.md`, "Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)", whose fix `JUDGE.md` upholds.

Now:

- F-71 **Of the `typecase` forms that give a variable a clause's type, the shorthand `typecase x of T`, the binding form `typecase x = e of` and the clause-binding form `typecase e of y: T`, only the clause-binding form gives it at every clause on both paths.** So write the clause-binding form, as the library does (F-134, the compiled clause's bound name): its `cast` writes `typecase x of x':T => x' ... end`. Walk gives the variable the clause's type in the shorthand form, observed at a trait type and at an arrow type. In the shorthand form the compiled checker rebinds an immutable variable other than `self`, written as a name with no api before it, at each clause whose guard is a type, not a pattern, strictly below the variable's type, at the clause's type. Limits of the shorthand on the compiled path: at a clause whose type is neither below nor above the variable's, so that their meet is an intersection, the variable keeps its own type, and a clause that uses it as a `T` is refused, which walk runs (R-1294); a clause that does not use it as a `T`, as in the library's `instanceOf`, passes; a tuple of variables is not narrowed, read in the code with no run. So a `typecase` over a variable needs no named binder at a clause below the variable's type, and needs one at a trait that the variable's type does not extend. The language has the binding form: the specification's grammar, `TypecaseBindings ::= TypecaseVars [= Expr]`, and its prose (`Specification/basic/expressions/typecase.tex:58-59`, `:79`), and the team's 2012 restart, `Binding ::= BindId = Expr` (`Documentation/Specification/Data/bnf.txt:632-641`); the section's 2009 note that it awaits the pattern-matching proposal (`typecase.tex:15`) is older than the restart. Neither path accepts it, a defect of the parser: it parses as the equality `x = e`, so both refuse `typecase rp = p of`, 'Variable rp is not defined' (R-1209). Evidence, observed in tests: `compiler_tests/TypecaseNarrowsVariable`, `one_library_tests/TypecaseUnrelatedClauseMembers` and `one_library_tests/TypecaseUnrelatedClauseRuns`, and `compiler_tests/XXXTypecaseNarrowsToIntersection` for the refusal at an intersection; walk's shorthand and the binding form's refusal observed in probes, with no test. Detail: `compile-ladder/rung-exclusion-remainder/REPORT.md` section 15; the rebinding, `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 3, and its `SKEPTIC.md`, "Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)", whose fix `JUDGE.md` upholds.

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S3] `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why"; [S4] `SKEPTIC.md`, "Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)".

## F-73, changed

- Size: at the base 2667 characters; at the landing 2685 characters; now 2685 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-73 **The compiled checker infers a generic call's static arguments with coercion.** A type parameter that is the whole type of each parameter it occurs in, as `T` in `pick[\T\](x: T, y: T)`, takes the narrowest type that every one of its arguments converts into and its bound permits. It looks for that type among the arguments' static types, their coercion targets and its bound, the bound only when it is a trait type other than `Object` or `Any`. A type parameter that another argument fixes, through a type such as `Box[\T\]`, also lets a narrower argument convert at a parameter typed `T`: for `scale[\T\](b: Box[\T\], x: T)` and `b: Box[\RR64\]`, `scale(b, 3)` takes `T = RR64` and converts the `3`. The call's expected type takes part too (F-78). Walk also infers with coercion, from the arguments' run-time types (F-137). It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-49, by which the checker tries a call by subtyping first and coerces its arguments only when that attempt is not kept. With no expected type, a type parameter whose arguments hold numerals meets them by the rule of a join (F-380, the meeting rule), so `pickb(z, 1)` for `pickb[\T\](a: T, b: T): T` and `z: ZZ64` is a `ZZ64` (`impls/Functionals.scala`, `preDefault`, `numeralMeeting`; `one_library_tests/OneLibraryNumeralMeetingRule`). The rule reaches the elements of a tuple argument at a tuple parameter type (the order on pairs of numerals: F-92), and `pickb(u, -1)` for `u: NN32` meets at `ZZ64` (`tests/NumeralMeetingRuleWalk.fss:33`, which passes compiled under the one library). Typed values alone of different number types meet by the same rule, so `firstR(z, w)` and `tupS((z, w))` for a `ZZ32` and a `ZZ64` instantiate at `ZZ64` (`one_library_tests/InferTupleMixedWidthsOneLibrary`). At a type parameter that a typed value and a float numeral fix, where the candidates tie, the union instance stands and the value stays unconverted, as `firstA(k, 2.5)` for `k: ZZ32` at `OR(ZZ32,RR64)` (R-1444). The coercion attempt refuses a call with a function argument whose parameter type is not written, as `fn x => x` (R-507), and a call beyond 64 combinations of candidate types (R-506). Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`. Detail: `compile-ladder/rung-inference-checker/REPORT.md` section 3.2; the meeting at a tuple argument and of typed values alone, `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why"; the meeting rule, `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why".

Now:

- F-73 **The compiled checker infers a generic call's static arguments with coercion.** A type parameter that is the whole type of each parameter it occurs in, as `T` in `pick[\T\](x: T, y: T)`, takes the narrowest type that every one of its arguments converts into and its bound permits. It looks for that type among the arguments' static types, their coercion targets and its bound, the bound only when it is a trait type other than `Object` or `Any`. A type parameter that another argument fixes, through a type such as `Box[\T\]`, also lets a narrower argument convert at a parameter typed `T`: for `scale[\T\](b: Box[\T\], x: T)` and `b: Box[\RR64\]`, `scale(b, 3)` takes `T = RR64` and converts the `3`. The call's expected type takes part too (F-78). Walk also infers with coercion, from the arguments' run-time types (F-137). It builds P-74, by which a generic call over mixed integer widths takes the narrowest type into which its arguments coerce, and P-49, by which the checker tries a call by subtyping first and coerces its arguments only when that attempt is not kept. With no expected type, a type parameter whose arguments hold numerals meets them by the rule of a join (F-380, the meeting rule), so `pickb(z, 1)` for `pickb[\T\](a: T, b: T): T` and `z: ZZ64` is a `ZZ64` (`impls/Functionals.scala`, `preDefault`, `numeralMeeting`; `one_library_tests/OneLibraryNumeralMeetingRule`). The rule reaches the elements of a tuple argument at a tuple parameter type (the order on pairs of numerals: F-92), and `pickb(u, -1)` for `u: NN32` meets at `ZZ64` (`tests/NumeralMeetingRuleWalk.fss:33`, which passes compiled under the one library). Typed values alone of different number types meet by the same rule, so `firstR(z, w)` and `tupS((z, w))` for a `ZZ32` and a `ZZ64` instantiate at `ZZ64` (`one_library_tests/InferTupleMixedWidthsOneLibrary`). At a type parameter that a typed value and a float numeral fix, where the candidates tie, the union instance stands and the value stays unconverted, as `firstA(k, 2.5)` for `k: ZZ32` at `OR(ZZ32,RR64)` (R-1444). The coercion attempt refuses a call with a function argument whose parameter type is not written, as `fn x => x` (R-507), and a call beyond 64 combinations of candidate types (R-506). Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `one_library_tests/InferCoercionShapes`. Detail: `compile-ladder/rung-inference-checker/REPORT.md` section 3.2; the meeting at a tuple argument and of typed values alone, `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why"; the meeting rule, `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S5] `compile-ladder/rung-checker-numerals-meeting/REPORT.md`, "What changed and why"; [S6] `compile-ladder/rung-checker-numeral-places/REPORT.md`, "What changed and why".

## F-75, changed

- Size: at the base 3100 characters; at the landing 3133 characters; now 3133 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-75 **The compiled checker checks the Return Type Rule over every instance of two overloads, and a positional rule for two generic declarations in the more-specific relation.** The positional rule: when the two declare as many static parameters of their own, those parameters agree in kind by position, and the more specific return type is a subtype of the other once the other's parameters are read as its own by position. The Return Type Rule sets aside every instance whose domain is `Bottom`: the type group's 2011 paper reads it "for every instance U → V of σ∧ with U ≢ Bottom" (`Papers/Types/overloading-check.tick:166-180`), and P-45 checks it over every instance that the argument types allow. The positional rule compares a size parameter with a type parameter as a difference of kinds, so a sized declaration `[\T, nat n\]` more specific than the unsized scalar block's `[\T, I extends Index\]` is refused, 'should correspond position by position', while `Matrix`'s `[\T, nat n, nat m\]`, three against two, is not compared (F-119, the scalar extension at a `Vector`; `compile-ladder/rung-library-scalar-float/REPORT.md`, section 4). In the interpreter's library, with the built-in number types merged with their objects (P-178, F-379), the two rules refuse no pair: the distance holds no return-type or overloading error (F-53). Limits: the checker sets aside such instances only in part: it leaves out the instances of the less specific declaration whose domain cannot meet the other's only where the less specific declaration has a type parameter as a whole parameter type and the more specific one has an object type there (`rung-return-rule-object/REPORT.md`, "Decisions", item 2). So the rule accepts `ident[\T\](x: T): T` beside `ident(x: Circle): Circle`, `Circle` an object, and the pair runs (F-376). At a tuple of object types the rule still compares the instances that cannot meet, and wrongly refuses `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)` (R-1048). The equal-count scope and the comparison of kinds are a worker's choices, which the curator has not decided (`rung-return-type-rule/decision-record.md` section 2). Whether the positional rule stays, as P-45 keeps it, or goes, as the POPL 2019 paper's [Return-Test], which has no such rule, and the specification's revision box ("not a rule of the language", `Specification/advanced/overloading.tex:644-645`) have it, is the curator's to decide (F-174, the section's conflict with P-45). It builds P-45, overloads that differ in their static parameters. Gated by `compiler_tests/OverloadGeneric*`, `OverloadBoundNamesForced` and `OverloadReturnObjectDomain`, which accept; `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition` and `XXXOverloadPermutedStaticParams`, which pin the two rules' right refusals; and `XXXOverloadReturnTupleDomain`, which pins R-1048's. Detail: `compile-ladder/rung-return-type-rule/decision-record.md` sections 1 and 2; `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why".

Now:

- F-75 **The compiled checker checks the Return Type Rule over every instance of two overloads, and a positional rule for two generic declarations in the more-specific relation.** The positional rule: when the two declare as many static parameters of their own, those parameters agree in kind by position, and the more specific return type is a subtype of the other once the other's parameters are read as its own by position. The Return Type Rule sets aside every instance whose domain is `Bottom`: the type group's 2011 paper reads it "for every instance U → V of σ∧ with U ≢ Bottom" (`Papers/Types/overloading-check.tick:166-180`), and P-45 checks it over every instance that the argument types allow. The positional rule compares a size parameter with a type parameter as a difference of kinds, so a sized declaration `[\T, nat n\]` more specific than the unsized scalar block's `[\T, I extends Index\]` is refused, 'should correspond position by position', while `Matrix`'s `[\T, nat n, nat m\]`, three against two, is not compared (F-119, the scalar extension at a `Vector`; `compile-ladder/rung-library-scalar-float/REPORT.md`, section 4). In the interpreter's library, with the built-in number types merged with their objects (P-178, F-379), the two rules refuse no pair: the distance holds no return-type or overloading error (F-53). Limits: the checker sets aside such instances only in part: it leaves out the instances of the less specific declaration whose domain cannot meet the other's only where the less specific declaration has a type parameter as a whole parameter type and the more specific one has an object type there (`rung-return-rule-object/REPORT.md`, "Decisions", item 2). So the rule accepts `ident[\T\](x: T): T` beside `ident(x: Circle): Circle`, `Circle` an object, and the pair runs (F-376). At a tuple of object types the rule still compares the instances that cannot meet, and wrongly refuses `ident[\T\](x: T): T` beside `ident(x: (Circle, Circle)): (Circle, Circle)` (R-1048). The equal-count scope and the comparison of kinds are a worker's choices, which the curator has not decided (`rung-return-type-rule/decision-record.md` section 2). Whether the positional rule stays, as P-45 keeps it, or goes, as the POPL 2019 paper's [Return-Test], which has no such rule, and the specification's revision box ("not a rule of the language", `Specification/advanced/overloading.tex:644-645`) have it, is the curator's to decide (F-174, the section's conflict with P-45). It builds P-45, overloads that differ in their static parameters. Gated by `compiler_tests/OverloadGeneric*`, `one_library_tests/OverloadBoundNamesForced` and `compiler_tests/OverloadReturnObjectDomain`, which accept; `XXXOverloadReturnEveryInstance`, `XXXOverloadReturnObjectDomainOtherType`, `XXXOverloadGenericObjectDomainByPosition` and `XXXOverloadPermutedStaticParams`, which pin the two rules' right refusals; and `XXXOverloadReturnTupleDomain`, which pins R-1048's. Detail: `compile-ladder/rung-return-type-rule/decision-record.md` sections 1 and 2; `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S7] `rung-return-rule-object/REPORT.md`, "Decisions"; [S8] `compile-ladder/rung-return-rule-object/REPORT.md`, "What changed and why".

## F-119, changed

- Size: at the base 2661 characters; at the landing 2661 characters; now 2661 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1802-1803`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods, a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`; walk's reading of a generic trait's functional methods, F-252), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

Now:

- F-119 **The library declares `+`, `-`, `MIN` and `MAX` between an array and a number as sixteen generic declarations, the scalar extension, and declares `+` and `-` with a number also as two functional methods of trait `Vector`.** The sixteen are the four operators between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, in both orders, answering the sized `Matrix[\T,n,m\]`. At `Array`, `T` is bounded by `Number` and `AdditiveGroup[\T\]` for `+` and `-`, by `Number` and `StandardMin[\T\]` for `MIN`, and by `Number` and `StandardMax[\T\]` for `MAX`; `I` is bounded by `Index`. At `Matrix`, `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, and also by `StandardMin[\T\]` for `MIN` and by `StandardMax[\T\]` for `MAX`. At a `Vector[\T,n\]`, trait `Vector` declares `+` and `-` with the vector first as functional methods answering `Vector[\T,n\]` (`Library/FortressLibrary.fsi:1827-1828`; `one_library_tests/SizedScalarExtensionVectorChecked`). Not declared at a `Vector`: `+` and `-` with the number first, and `MIN` and `MAX` in either order. As top-level sized declarations P-45's positional rule refuses them beside the unsized block (F-75); as functional methods, a trait's number-first `+` breaks the Meet Rule beside the library's number-first `+` of an array unless the trait excludes `HasRank` (`tests/GenericTraitNumberFirstOperatorWalk.fss`; walk's reading of a generic trait's functional methods, F-252), and both paths refuse `MIN` and `MAX` under a method condition on the trait's parameter (R-1342). At a number type that a program declares, the two `Vector` methods run, and the eight declarations between a `Matrix` and a number raise `CastError` (F-264, the operators that cast and those built by `tabulate`). The bounds are read in `Library/FortressLibrary.fsi`. Gated by `tests/ArrayScalarExtension.fss`, `tests/ArrayOperatorsBesideLibrary.fss`, `one_library_tests/SizedScalarExtensionChecked`, `one_library_tests/SizedScalarExtensionVectorChecked` and `tests/SizedScalarExtensionWalk.fss`. The second imports the fixture `test_library/ArrayOperatorVocabulary`, which declares two overloads each of `MINMAX`, `+` and juxtaposition over the library's arrays. Walk checks such overloads against the library's only on a cold cache (F-269). So a pass of that test shows that they coexist with the library only if the run started from an empty cache. Detail: `reviews/library-scalar-extension-review.md`, change 1, the block's origin; the `Matrix` four, `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fsi:1802-1803 -> :1827-1828

Report sections that the entry cites: [S9] `compile-ladder/rung-library-scalar-float/REPORT.md`, "1. What changed and why".

## F-122, changed

- Size: at the base 969 characters; at the landing 1132 characters; now 1132 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-122 **`round` on an `RR64` or an `RR32` sends an exact half to the even integer on both paths.** NaN gives 0, and a value beyond the `ZZ64` range saturates to the `ZZ64` bounds. On both paths, a numeral within half an ulp of a tie rounds as its nearest double, not as the rational that it denotes, by P-173's tie reading (P-172; the guard `tests/RoundNearTieNumeral.fss`). The ties are gated under walk by `tests/RoundHalfEvenRungR.fss`, and on the compiled path, for `RR64`, by `library_tests/RR64FunctionsRungF.fss`; the compiled `RR32` ties were observed in a probe of the report. NaN and saturation are gated on neither path: they were observed in the report's walk probe and compiled differential, and read in the code (`(long) Math.rint` in `RR32.Round`, `interpreter/glue/prim/RR32.java`, and in `simpleDoubleArith.doubleRound`, the helper that walk's `RR64` binds). Detail: `compile-ladder/rung-round-half-even/REPORT.md`, "What landed" and "Differentials".

Now:

- F-122 **`round` on an `RR64` or an `RR32` sends an exact half to the even integer on both paths.** NaN gives 0, and a value beyond the `ZZ64` range saturates to the `ZZ64` bounds. On both paths, a numeral within half an ulp of a tie rounds as its nearest double, not as the rational that it denotes, by P-173's tie reading (P-172; the guard `tests/RoundNearTieNumeral.fss`). The ties are gated under walk by `tests/RoundHalfEvenRungR.fss`, and on the compiled path, for `RR64`, by no green test: `one_library_tests/XXXRR64FunctionsRungF.fss`, moved there, is an expected failure whose link stops at `round` under the one library (R-1000), so its tie asserts wait for R-1000's repair; the compiled `RR32` ties were observed in a probe of the report. NaN and saturation are gated on neither path: they were observed in the report's walk probe and compiled differential, and read in the code (`(long) Math.rint` in `RR32.Round`, `interpreter/glue/prim/RR32.java`, and in `simpleDoubleArith.doubleRound`, the helper that walk's `RR64` binds). Detail: `compile-ladder/rung-round-half-even/REPORT.md`, "What landed" and "Differentials".

History blocks of the range:

- Written by the gather: 2026-12-19 14:44Z · rewritten · from `explorations/compile-ladder/rung-tests-move-other/REPORT.md`, "What changed, and why" · by climb batch 42b gather: rung M2's record.md, 'For the landing' (cites [S10])

Report sections that the entry cites: [S11] `compile-ladder/rung-round-half-even/REPORT.md`, "What landed".

## F-130, changed

- Size: at the base 676 characters; at the landing 653 characters; now 653 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-130 **The specification's wrapping operators ∔, ∸ and ⨰ are declared in the interpreter's library.** The library bodies and the team tests that meant to wrap use them. It builds P-73, walk's overflow rule. The compiler's prelude inverts the spellings: its ∔ and ∸ saturate, its box operators such as `BOXMINUS` wrap, and it declares no ⨰ (R-348). One library body, `Random`'s `LinearCongruential`, uses them where wrapping gives wrong numbers for some moduli, observed in `tests/XXXLinearCongruentialWrapStep` (R-700). Gated by `tests/WrapOperatorsRungD.fss`. Detail: `compile-ladder/rung-wrap-operators/REPORT.md` section 2; their users, `reviews/wrap-dependent-code.md`.

Now:

- F-130 **The specification's wrapping operators ∔, ∸ and ⨰ are declared in the interpreter's library.** The library bodies and the team tests that meant to wrap use them. It builds P-73, walk's overflow rule. The compiler's prelude declares them with the same meaning, ⨰ as `DOTTIMES`, beside the saturating operators (F-569). One library body, `Random`'s `LinearCongruential`, uses them where wrapping gives wrong numbers for some moduli, observed in `tests/XXXLinearCongruentialWrapStep` (R-700). Gated by `tests/WrapOperatorsRungD.fss`. Detail: `compile-ladder/rung-wrap-operators/REPORT.md` section 2; their users, `reviews/wrap-dependent-code.md`.

History blocks of the range:

- Written by the gather: 2026-12-19 14:49Z · rewritten · from `explorations/compile-ladder/rung-library-saturating-operators/REPORT.md`, "6. The prelude (step 4)" · by climb batch 42b gather: rung B's record.md, 'For FACTS': the sentence that the prelude's fix makes false (cites [S12])

## F-134, changed

- Size: at the base 869 characters; at the landing 887 characters; now 887 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-134 **On the compiled path, a `typecase` or `catch` clause's bound name is a local variable.** So the compiled `cast[\T\]` matches a value of type `T`. A `typecase` clause's name bound at a trait above its selector's object type, alone or in a tuple pattern, fails the JVM's verification at a method call on it (R-1067). A name bound inside a clause's pattern of an object, as `Leaf(i)`, is unbound on both paths (R-498). In a `do … also` block's branch after the first, a local and a `try` with a named `catch` clause compile (`compiler_tests/TaskArmLocalSlot`, `TryInArmRungG`); a named `typecase` clause there is not tested. Gated by `compiler_tests/TypecaseBindRungG`, `CastBindRungG` and `library_tests/ClauseBindingRungB`. Detail: `compile-ladder/rung-generic-runtime/REPORT.md` sections 1 and 10; for R-1067, `compile-ladder/rung-kind-env-generic/REPORT.md`.

Now:

- F-134 **On the compiled path, a `typecase` or `catch` clause's bound name is a local variable.** So the compiled `cast[\T\]` matches a value of type `T`. A `typecase` clause's name bound at a trait above its selector's object type, alone or in a tuple pattern, fails the JVM's verification at a method call on it (R-1067). A name bound inside a clause's pattern of an object, as `Leaf(i)`, is unbound on both paths (R-498). In a `do … also` block's branch after the first, a local and a `try` with a named `catch` clause compile (`compiler_tests/TaskArmLocalSlot`, `one_library_tests/TryInArmRungG`); a named `typecase` clause there is not tested. Gated by `compiler_tests/TypecaseBindRungG`, `CastBindRungG` and `library_tests/ClauseBindingRungB`. Detail: `compile-ladder/rung-generic-runtime/REPORT.md` sections 1 and 10; for R-1067, `compile-ladder/rung-kind-env-generic/REPORT.md`.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-136, changed

- Size: at the base 1864 characters; at the landing 1882 characters; now 1882 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-136 **The compiled dispatcher calls a generic arm at static arguments that it takes from a template dispatcher's own static parameters or from the argument's run-time value.** A generic top-level function that is an arm of a template dispatcher is called at the dispatcher's static parameters, by position, where it has as many static parameters as the dispatcher and each of the dispatcher's is a type. Otherwise, by reading of `OverloadSet`, the dispatcher reads the arm's static arguments from the argument's run-time value. An arm whose static parameter has a bound that is a generic type at fixed arguments, as `f[\A extends Vctr[\ZZ32,3\]\](a: A)`, dispatches compiled (`compiler_tests/NatBoundDisp`; `TypeBoundDisp` at a type). Generic dotted methods whose arms rename or reorder their static parameters, and a generic declaration beside a plain one reached through an argument of static type `Any`, run: the dispatcher casts such an arm's answer to its range (F-376; `compiler_tests/DispatchMethodArmRungG`, `compiler_tests/GenericBesidePlainStatic`). Limits: this is not measured for a count that differs, or for a dispatcher with a `nat`, `int`, `bool` or `opr` parameter (F-45: by reading, not built for an `opr` or `nat` parameter); and the arm's own kinds are not checked, so an arm with a `nat` parameter at a dispatcher's type parameter is not guarded out (by reading; R-499). An object's own method beside a generic method that it inherits dies in the class loader where a call reaches the inherited arm (R-1354). Where one arm is more specific than another but does not line up with the dispatcher position by position, the less specific arm can run, and the checker accepts such arms where their return types agree (R-499). Gated by `compiler_tests/Dispatch*ArmRungG`. Detail: `compile-ladder/rung-generic-runtime/REPORT.md` sections 7 and 9.

Now:

- F-136 **The compiled dispatcher calls a generic arm at static arguments that it takes from a template dispatcher's own static parameters or from the argument's run-time value.** A generic top-level function that is an arm of a template dispatcher is called at the dispatcher's static parameters, by position, where it has as many static parameters as the dispatcher and each of the dispatcher's is a type. Otherwise, by reading of `OverloadSet`, the dispatcher reads the arm's static arguments from the argument's run-time value. An arm whose static parameter has a bound that is a generic type at fixed arguments, as `f[\A extends Vctr[\ZZ32,3\]\](a: A)`, dispatches compiled (`compiler_tests/NatBoundDisp`; `one_library_tests/TypeBoundDisp` at a type). Generic dotted methods whose arms rename or reorder their static parameters, and a generic declaration beside a plain one reached through an argument of static type `Any`, run: the dispatcher casts such an arm's answer to its range (F-376; `compiler_tests/DispatchMethodArmRungG`, `compiler_tests/GenericBesidePlainStatic`). Limits: this is not measured for a count that differs, or for a dispatcher with a `nat`, `int`, `bool` or `opr` parameter (F-45: by reading, not built for an `opr` or `nat` parameter); and the arm's own kinds are not checked, so an arm with a `nat` parameter at a dispatcher's type parameter is not guarded out (by reading; R-499). An object's own method beside a generic method that it inherits dies in the class loader where a call reaches the inherited arm (R-1354). Where one arm is more specific than another but does not line up with the dispatcher position by position, the less specific arm can run, and the checker accepts such arms where their return types agree (R-499). Gated by `compiler_tests/Dispatch*ArmRungG`. Detail: `compile-ladder/rung-generic-runtime/REPORT.md` sections 7 and 9.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-181, changed

- Size: at the base 1431 characters; at the landing 1500 characters; now 1500 characters, over 600.
- Section now: "The territory map".

At the base:

- F-181 **The code generator compiles a function, method, object or trait declaration that carries a `where` clause in its own header.** It emits nothing for the clause but a trait's or object's size conditions, which it writes into the template's translation data for the class loader (`NamingCzar.addSizeConditions`). The clause's constraints are the checker's. The code generator refuses every function or method with a contract (R-701). A trait's or object's contract does not reach that refusal: the disambiguator drops it (R-781). F-255 says how each path reads a `where` clause on an `extends` entry (R-774). A trait whose `comprises` clause lists a type at a `where`-clause size, of `NatParam`'s shape, compiles, and a call that opens its value to the size runs (F-456, the compiled call at an opened size). Where a generic type that such a clause lists gives a member's body, the member compiles too, through the kind environment (F-384). A function's or method's own clause that introduces a `where`-clause variable compiles, and the compiled call dies (R-867). Tests: `compiler_tests/WhereBoundFunctionCompiled`, `WhereBoundMethodCompiled`, `WhereBoundObjectCompiled`, `WhereBoundTraitMethodCompiled`, `ComprisesWhereFunctionalMethodCompiled`; `XXXFunctionContractCodeGeneration`; the `NatOpenRun` pair; the `XXXWhereVariableCallCompiled` pair. Detail: `compile-ladder/rung-codegen-where/REPORT.md`, sections 1, 2 and 5.

Now:

- F-181 **The code generator compiles a function, method, object or trait declaration that carries a `where` clause in its own header.** It emits nothing for the clause but a trait's or object's size conditions, which it writes into the template's translation data for the class loader (`NamingCzar.addSizeConditions`). The clause's constraints are the checker's. The code generator refuses every function or method with a contract (R-701). A trait's or object's contract does not reach that refusal: the disambiguator drops it (R-781). F-255 says how each path reads a `where` clause on an `extends` entry (R-774). A trait whose `comprises` clause lists a type at a `where`-clause size, of `NatParam`'s shape, compiles, and a call that opens its value to the size runs (F-456, the compiled call at an opened size). Where a generic type that such a clause lists gives a member's body, the member compiles too, through the kind environment (F-384). A function's or method's own clause that introduces a `where`-clause variable compiles, and the compiled call dies (R-867). Tests: `compiler_tests/WhereBoundFunctionCompiled`, `one_library_tests/WhereBoundMethodCompiled`, `one_library_tests/WhereBoundObjectCompiled`, `one_library_tests/WhereBoundTraitMethodCompiled`, `compiler_tests/ComprisesWhereFunctionalMethodCompiled`; `XXXFunctionContractCodeGeneration`; the `NatOpenRun` pair; the `XXXWhereVariableCallCompiled` pair. Detail: `compile-ladder/rung-codegen-where/REPORT.md`, sections 1, 2 and 5.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-226, changed

- Size: at the base 1208 characters; at the landing 1241 characters; now 1241 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-226 **The compiled checker renames an inherited method's own static parameters apart before it uses them: from the static parameters of the trait or object that inherits it, in the overloading check, and from the receiver's static arguments at a call.** So `Generator.generate[\R\]`, inherited by `PossibleReductionPair[\R\]`, keeps its own `R`. At a call, `commonInheritedMethods` (`scala_src/useful/STypesUtil.scala`) instantiates each method that the receiver's type inherits at the static arguments of its declaring trait. It first renames each of the method's own static parameters whose name those arguments mention to `name$i`, with `i` the least positive integer that gives an unused name; the checker's messages print that form. The same function builds the methods that a trait's body sees, so a call of an inherited method by its bare name inside a trait gets the same renaming. Gated by `compiler_tests/InheritedMethodStaticParamSameName`, `InheritedMethodByNameStaticParamSameName` and `MethodStaticArgReceiverSameName`. Detail: `compile-ladder/rung-overloading-checker/REPORT.md` section 6 (the overloading check); `compile-ladder/rung-checker-expected-type/REPORT.md` section 1 (the call).

Now:

- F-226 **The compiled checker renames an inherited method's own static parameters apart before it uses them: from the static parameters of the trait or object that inherits it, in the overloading check, and from the receiver's static arguments at a call.** So `Generator.generate[\R\]`, inherited by `PossibleReductionPair[\R\]`, keeps its own `R`. At a call, `commonInheritedMethods` (`scala_src/useful/STypesUtil.scala`) instantiates each method that the receiver's type inherits at the static arguments of its declaring trait. It first renames each of the method's own static parameters whose name those arguments mention to `name$i`, with `i` the least positive integer that gives an unused name; the checker's messages print that form. The same function builds the methods that a trait's body sees, so a call of an inherited method by its bare name inside a trait gets the same renaming. Gated by `compiler_tests/InheritedMethodStaticParamSameName`, `one_library_tests/InheritedMethodByNameStaticParamSameName` and `compiler_tests/MethodStaticArgReceiverSameName`. Detail: `compile-ladder/rung-overloading-checker/REPORT.md` section 6 (the overloading check); `compile-ladder/rung-checker-expected-type/REPORT.md` section 1 (the call).

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-233, changed

- Size: at the base 503 characters; at the landing 536 characters; now 536 characters.
- Section now: "The checker and the one library".

At the base:

- F-233 **The compiled checker types a block's local functions with their group in scope.** So a local function with no written return type whose body calls another member of its group, as `Array3`'s `asString` does, checks; one that calls itself is refused for its reference cycle, as a top-level function is. Gated by `compiler_tests/LocalFunctionSiblingInLoop`, `LocalFunctionSiblingCall` and `XXXLocalFunctionRecursiveUntypedReturn`. Detail: `compile-ladder/rung-checker-bounds/REPORT.md` section 6.

Now:

- F-233 **The compiled checker types a block's local functions with their group in scope.** So a local function with no written return type whose body calls another member of its group, as `Array3`'s `asString` does, checks; one that calls itself is refused for its reference cycle, as a top-level function is. Gated by `compiler_tests/LocalFunctionSiblingInLoop`, `one_library_tests/LocalFunctionSiblingCall` and `compiler_tests/XXXLocalFunctionRecursiveUntypedReturn`. Detail: `compile-ladder/rung-checker-bounds/REPORT.md` section 6.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-240, changed

- Size: at the base 976 characters; at the landing 979 characters; now 979 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-240 **The checker's count stage takes about 90 s and its distance stage 172 s at the last landed gate, climb batch 42's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 172 s for its 14 components, 106 s of them for `FortressLibrary`. The stages ran on a 2.10 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.40, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-42/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

Now:

- F-240 **The checker's count stage takes about 105 s and its distance stage 187 s at the last landed gate, climb batch 42b's.** The count table records no seconds, so its time is read from the file times of the gate's log. Those are the times of `checker-count/javac.txt` and `checker-count/run.txt`, and nothing ran beside the count stage. The distance table's `#seconds` row gives 187 s for its 14 components, 116 s of them for `FortressLibrary`. The stages ran on a 2.30 GHz Intel Xeon with 4 CPUs, as the table's `#machine` row gives. The distance stage started at a load of 0.12, then ran beside the first minutes of `testFast`, so its time is one under that suite's load. Load can lengthen a stage more than twofold. So a time compares only with one taken under a like load and on a like host. Source: the file times of the gate's log, and `compile-ladder/climb-batch-42b/gate/distance.txt`. Detail, for how load lengthens a stage: `reviews/batch-16-review.md`, section 2.

History blocks of the range:

- Written by the commit stage: 2026-12-19 16:32Z · rewritten · by climb batch 42b commit stage: count stage: file times of the gate's log, checker-count/javac.txt 16:27:16 to checker-count/run.txt 16:29:02, 106 s, step 7's log written before the stage's start; distance stage: compile-ladder/climb-batch-42b/gate/distance.txt '#seconds 187 FortressLibrary 116', '#machine ... 2.30GHz ... load at start 0.12', first line '14 components'

## F-255, changed

- Size: at the base 3861 characters; at the landing 3894 characters; now 3894 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-255 **The compiled checker reads conditional extension in its subtype relation, in the readers of a type's parents, and in each provider's overloading check.** A trait or object that extends a type under a `where` clause that binds no variable and holds trait constraints only is a subtype of that type exactly where the constraints hold. The `extends` entry itself and every member are checked with the constraints holding; an object's value parameters are checked with the header, without them, so a value parameter's type that is well formed only under the condition is refused (`compiler_tests/XXXCondExtendValueParamsCompiled`, a program rightly refused). The static parameters, the declaration's own `where` clause, its `excludes` and `comprises` clauses and its other `extends` entries are checked without them. The disambiguator drops every trait's and object's `throws` clause and contract, so these are not checked at all (R-781). A clause that binds a variable, or that holds a constraint that is not a trait constraint, is read as an unconditional parent, at every instance. `STypesUtil.providedAndOverridden`, which decides what an `override` overrides, reads the condition (F-88). Limits: a member checked under the condition stays callable where the condition fails (R-773); a dotted call of an object's method that implements a conditionally inherited abstract method is refused as ambiguous where the condition holds (R-1407); and walk and the compiled run time read the extension at every instance (R-774). The readers of a type's parents read a conditional parent where its constraints hold at the instance: `TypeAnalyzer.ancestors` adds it, so instantiation exclusion, the overloading checker's `above` and the solver see it there, and the inherited `excludes` clauses are read through those ancestors, a conditional parent's only where its constraints hold (`TypeAnalyzer.excludesClause` follows the unconditional parents alone, the exclusion test's `checkEC` adds the held ones). The acyclicity checks, the self-parameter check and the extender checks of a `comprises` clause read the entry as extended. The overloading check of each provider checks the declarations of a name in readings, one for each set of the conditional entries' constraints under which the provider reaches a declarer, closed under union, with those constraints holding; a reading is skipped only where another reading, whose constraints are among its own, provides the same declarations (`OverloadingChecker.checkProvider`). In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`; its `ZeroIndexed[\E\]` entry and its own element-wise `opr =` stand outside the condition, so every list keeps them (`Library/List.fss`, trait `List`). Tests: `compiler_tests/CondExtendChecker`, `XXXCondExtendRefuseChecker`, `XXXCondExtendUnconditionalEntryChecker`, `XXXCondExtendExcludesChecker`, `XXXCondExtendComprisesChecker`, `XXXCondExtendParamBoundChecker`, `XXXCondExtendExcludesWhereChecker`, `CondExtendInheritedMember` (a type that inherits through a conditional parent compiles: the code generator's analyzer reads the parent at every instance), `ConditionalParentExclusionChecker`, `ConditionalParentExcludesChecker`, `OverloadConditionalExtensionChecker`, `XXXOverloadConditionalExtensionTwoPathsRefused`, `tests/XXXConditionalExtensionTypeTestWalk`. Detail: `compile-ladder/rung-checker-conditional-extension/REPORT.md`, sections 1, 6 and 10; for the override and the overloading check, `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why", items 2 and 5; for the ancestors, the inherited `excludes` clauses and a provider's readings, `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why", and the readings as landed, its `SKEPTIC.md`, "The fix".

Now:

- F-255 **The compiled checker reads conditional extension in its subtype relation, in the readers of a type's parents, and in each provider's overloading check.** A trait or object that extends a type under a `where` clause that binds no variable and holds trait constraints only is a subtype of that type exactly where the constraints hold. The `extends` entry itself and every member are checked with the constraints holding; an object's value parameters are checked with the header, without them, so a value parameter's type that is well formed only under the condition is refused (`compiler_tests/XXXCondExtendValueParamsCompiled`, a program rightly refused). The static parameters, the declaration's own `where` clause, its `excludes` and `comprises` clauses and its other `extends` entries are checked without them. The disambiguator drops every trait's and object's `throws` clause and contract, so these are not checked at all (R-781). A clause that binds a variable, or that holds a constraint that is not a trait constraint, is read as an unconditional parent, at every instance. `STypesUtil.providedAndOverridden`, which decides what an `override` overrides, reads the condition (F-88). Limits: a member checked under the condition stays callable where the condition fails (R-773); a dotted call of an object's method that implements a conditionally inherited abstract method is refused as ambiguous where the condition holds (R-1407); and walk and the compiled run time read the extension at every instance (R-774). The readers of a type's parents read a conditional parent where its constraints hold at the instance: `TypeAnalyzer.ancestors` adds it, so instantiation exclusion, the overloading checker's `above` and the solver see it there, and the inherited `excludes` clauses are read through those ancestors, a conditional parent's only where its constraints hold (`TypeAnalyzer.excludesClause` follows the unconditional parents alone, the exclusion test's `checkEC` adds the held ones). The acyclicity checks, the self-parameter check and the extender checks of a `comprises` clause read the entry as extended. The overloading check of each provider checks the declarations of a name in readings, one for each set of the conditional entries' constraints under which the provider reaches a declarer, closed under union, with those constraints holding; a reading is skipped only where another reading, whose constraints are among its own, provides the same declarations (`OverloadingChecker.checkProvider`). In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`; its `ZeroIndexed[\E\]` entry and its own element-wise `opr =` stand outside the condition, so every list keeps them (`Library/List.fss`, trait `List`). Tests: `compiler_tests/CondExtendChecker`, `XXXCondExtendRefuseChecker`, `XXXCondExtendUnconditionalEntryChecker`, `XXXCondExtendExcludesChecker`, `XXXCondExtendComprisesChecker`, `XXXCondExtendParamBoundChecker`, `XXXCondExtendExcludesWhereChecker`, `one_library_tests/CondExtendInheritedMember` (a type that inherits through a conditional parent compiles: the code generator's analyzer reads the parent at every instance), `compiler_tests/ConditionalParentExclusionChecker`, `ConditionalParentExcludesChecker`, `OverloadConditionalExtensionChecker`, `XXXOverloadConditionalExtensionTwoPathsRefused`, `tests/XXXConditionalExtensionTypeTestWalk`. Detail: `compile-ladder/rung-checker-conditional-extension/REPORT.md`, sections 1, 6 and 10; for the override and the overloading check, `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why", items 2 and 5; for the ancestors, the inherited `excludes` clauses and a provider's readings, `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why", and the readings as landed, its `SKEPTIC.md`, "The fix".

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S13] `compile-ladder/rung-checker-overriding-export/REPORT.md`, "What changed and why"; [S14] `compile-ladder/rung-checker-conditional-parents/REPORT.md`, "What changed and why"; [S15] `SKEPTIC.md`, "The fix".

## F-256, changed

- Size: at the base 2218 characters; at the landing 2236 characters; now 2236 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-256 **The compiled checker checks a `where` clause's trait constraints where they apply.** At a dotted call, a candidate whose `where` clause constrains its trait's or object's static parameter is not applicable where the receiver's static argument breaks the constraint ('Method Holder[\String\].showIt is not applicable: its where clause requires String to extend Shows.'). If a function's or method's `where` clause has a trait constraint, the clause's `nat` and `int` variables become static parameters of its arrow, inferred at the call. So a constraint whose bound names such a variable is met where some value of it meets every constraint. When the type variables' solutions leave only size constraints, the solver tries once more to solve them. Both paths refuse a function's or method's type `where`-clause variable at name binding (R-1238), so this inference never reaches one. A trait's or object's own constraint is checked where its type is used, with the bound's message, also at a constructor call through the call's type. A type `where`-clause variable of a `comprises` clause is bounded by its binding and by the clause's constraints on it, where it is opened and in the check of an extender. In a bound that names the variable itself, as `E extends StandardTotalOrder[\E\]` does, the opened type stands for the variable. Not read: at a dotted call, a constraint on the trait's or object's static parameter whose bound names the method's own static parameters or `where`-clause variables; and at a type's use, a constraint whose bound names a `where`-clause variable. Walk runs a dotted call that breaks a method's condition (R-777), and under walk a `comprises` clause's `where`-clause variable captures a same-named static parameter in another declaration's bound (R-778). Tests: `compiler_tests/XXXWhereBoundDottedCallChecker`, `WhereVariableBoundCallChecker`, `XXXWhereConstraintTypeUseChecker`, `XXXWhereConstraintExtendsChecker`, `XXXComprisesWhereBoundExtenderChecker`, `OpenTypeWhereConstraintChecker`, `XXXComprisesWhereConstraintExtenderChecker`, `OpenTypeWhereSelfBoundChecker`. Detail: `compile-ladder/rung-checker-where-checks/REPORT.md`, sections 1 and 6, and `SKEPTIC.md` beside it.

Now:

- F-256 **The compiled checker checks a `where` clause's trait constraints where they apply.** At a dotted call, a candidate whose `where` clause constrains its trait's or object's static parameter is not applicable where the receiver's static argument breaks the constraint ('Method Holder[\String\].showIt is not applicable: its where clause requires String to extend Shows.'). If a function's or method's `where` clause has a trait constraint, the clause's `nat` and `int` variables become static parameters of its arrow, inferred at the call. So a constraint whose bound names such a variable is met where some value of it meets every constraint. When the type variables' solutions leave only size constraints, the solver tries once more to solve them. Both paths refuse a function's or method's type `where`-clause variable at name binding (R-1238), so this inference never reaches one. A trait's or object's own constraint is checked where its type is used, with the bound's message, also at a constructor call through the call's type. A type `where`-clause variable of a `comprises` clause is bounded by its binding and by the clause's constraints on it, where it is opened and in the check of an extender. In a bound that names the variable itself, as `E extends StandardTotalOrder[\E\]` does, the opened type stands for the variable. Not read: at a dotted call, a constraint on the trait's or object's static parameter whose bound names the method's own static parameters or `where`-clause variables; and at a type's use, a constraint whose bound names a `where`-clause variable. Walk runs a dotted call that breaks a method's condition (R-777), and under walk a `comprises` clause's `where`-clause variable captures a same-named static parameter in another declaration's bound (R-778). Tests: `compiler_tests/XXXWhereBoundDottedCallChecker`, `WhereVariableBoundCallChecker`, `XXXWhereConstraintTypeUseChecker`, `XXXWhereConstraintExtendsChecker`, `XXXComprisesWhereBoundExtenderChecker`, `OpenTypeWhereConstraintChecker`, `XXXComprisesWhereConstraintExtenderChecker`, `one_library_tests/OpenTypeWhereSelfBoundChecker`. Detail: `compile-ladder/rung-checker-where-checks/REPORT.md`, sections 1 and 6, and `SKEPTIC.md` beside it.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-264, changed

- Size: at the base 2351 characters; at the landing 2351 characters; now 2351 characters, over 600.
- Section now: "The library's arrays and algebra".

At the base:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Seven bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:2821-2822`; `tests/VectorOwnNumberScalarWalk.fss`, and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`). So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

Now:

- F-264 **In the interpreter's library, eighteen `Vector` and `Matrix` operators and three branches of the array factories get their declared type through the function `cast`, and so does the sub-array that `Array2`'s column and row subscripts pass to `Col` and `Row`.** `cast[\T\](x)` returns `x` if it has type `T`, and raises `CastError` if not (`Library/FortressLibrary.fss`). The operators are `Vector`'s `+`, binary and unary `-`, `scale` and `pmul`, and `Matrix`'s `+`, binary and unary `-`, `scale` and `pmul`, and the scalar extension's eight `+`, `-`, `MIN` and `MAX` between a `Matrix` and a scalar (F-119). Each builds its result with the inherited `map` or `ivmap`, typed `Array1` or `Array2`, and so through `replica`, the method that makes an array of the same layout. The factory branches are those of `__builtinFactory1`, `__immutableFactory1` and `__builtinFactory2` for an array whose lowest indices are 0, each cast to its factory's declared result type. The subscripts are `a[:, j]` and `a[i, :]`. Each builds its sub-array with a range subscript, which answers an unsized `Array`, and the cast gives it the sized `Array2` that the field of `Col` or `Row` takes. Seven bodies build with `fill` or `tabulate` and need no cast, since `Vector` and `Matrix` redeclare those two at their own type (F-158): the factories `vector(v)`, `tabulatedVector` and `matrix(v)`, `Matrix`'s `rmul` and `lmul`, and `Vector`'s `+` and `-` with a number (`Library/FortressLibrary.fss:2866-2867`; `tests/VectorOwnNumberScalarWalk.fss`, and compiled `one_library_tests/OneLibraryVectorOwnNumberScalar`). So the compiled checker accepts all these bodies (the distance stage). Under walk the first ten operators' casts hold at the eight number types (`tests/VectorMatrixCastsWalk.fss`). A `Vector` whose `replica` answers an array that is not a `Vector`, or a `Matrix` whose `replica` answers one that is not a `Matrix`, raises `CastError` at the first ten operators; this was observed in the rung's review, and no test asserts it. A `Matrix` at a number type that a program declares raises `CastError` at each operator that casts to `Matrix` (R-1356). Detail: `compile-ladder/rung-array-sites/REPORT.md` sections 1 and 5 (each change with its sites; walk's runs); `compile-ladder/rung-array-sites/SKEPTIC.md` section 3, finding 3 (the `CastError` case).

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fss:2821-2822 -> :2866-2867

## F-277, changed

- Size: at the base 3132 characters; at the landing 3150 characters; now 3150 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-277 **The compiled checker's overloading exclusion test reads the self type of an F-bounded trait and the declared bounds of the static parameters, and reads as empty a meet that makes a type parameter equal to a trait type that holds it.** It reads the `self` of a trait whose self type comes from its F-bound as `C[\X\] & X`, and each static parameter at the top of the two domains' meet as its declared bounds; every other rule of overloading keeps the plain signatures. It reads `self` in a trait whose `comprises` clause lists types as the trait met with the union of those types too, a batch's choice at a default, which the curator has not decided (F-225). For a functional method, the exclusion test reads a second arrow, made from the declaration's own parameters (`FunctionalMethod`'s `ast`), beside the plain one, only where those differ from `parameters()` (`scala_src/typechecker/OverloadingChecker.scala`, `exclusionArrows`), and the bounds are read in one more conjunct of the reduction's constraint, alone and never beside the parameter (`scala_src/types/TypeSchemaAnalyzer.scala`, `meetEmptyWithBounds`, a third way to be valid in `OverloadingOracle.excludes`). Where that bounds reading (`emptyWithBounds`) meets a disjunct that the unifier cannot solve, it reads the disjunct as having no instance if its equalities make an inference variable equal to a trait type that holds, in a static argument, a variable of the same class of the unifier, directly or through other such equalities (`forcesCycle`): no finite type is its own vector's element. So a generic operator between a type that extends a self-typed trait at itself and that type's element, either way round, is valid beside the trait's own operator, as `+[\T, nat n, nat m\](Matrix[\T,n,m\], T)` beside `AdditiveGroup`'s `+`. Walk loads the vector pairs' shape in a program's own component too, reading `self` so in its exclusion test (F-318). Where the static parameter that the reduction makes of two has bounds that meet only at `Bottom`, the disjunct has no instance (`TypeSchemaAnalyzer.noInstance`), since no static argument is `Bottom` (P-48; `Papers/Variance/rules.tex:159`): so `tint[\T extends Red\](x: Box[\T\])` beside `tint[\U extends Blue\](x: Box[\U\])`, for objects `Red`, `Blue` and `Box`, is valid, and both paths load it (`compiler_tests/ExclusionExcludingBoundsBox`). R-713's pair is accepted and runs, valid by the reduction that reads the bounds, and walk loads and runs it too. Limits: a variable at the top of an intersection or union does not count for the empty meet; bounds that meet at an object stay overlapping (`compiler_tests/XXXExclusionBoundsMeetAtObject`); with both parameters named `T` the code generator stops (R-1212). It builds P-157, the exclusion test that reads the self type and the bounds. Gated by `compiler_tests/Exclusion*`, `XXXExclusion*` and `OverloadTwoBoundsClosedTraitExclusion`, and `one_library_tests/SizedScalarExtensionChecked`. Detail: `compile-ladder/rung-self-type-exclusion/REPORT.md` sections 1, 2 and 4; the empty meet, `compile-ladder/rung-library-scalar-float/REPORT.md`, section 3.

Now:

- F-277 **The compiled checker's overloading exclusion test reads the self type of an F-bounded trait and the declared bounds of the static parameters, and reads as empty a meet that makes a type parameter equal to a trait type that holds it.** It reads the `self` of a trait whose self type comes from its F-bound as `C[\X\] & X`, and each static parameter at the top of the two domains' meet as its declared bounds; every other rule of overloading keeps the plain signatures. It reads `self` in a trait whose `comprises` clause lists types as the trait met with the union of those types too, a batch's choice at a default, which the curator has not decided (F-225). For a functional method, the exclusion test reads a second arrow, made from the declaration's own parameters (`FunctionalMethod`'s `ast`), beside the plain one, only where those differ from `parameters()` (`scala_src/typechecker/OverloadingChecker.scala`, `exclusionArrows`), and the bounds are read in one more conjunct of the reduction's constraint, alone and never beside the parameter (`scala_src/types/TypeSchemaAnalyzer.scala`, `meetEmptyWithBounds`, a third way to be valid in `OverloadingOracle.excludes`). Where that bounds reading (`emptyWithBounds`) meets a disjunct that the unifier cannot solve, it reads the disjunct as having no instance if its equalities make an inference variable equal to a trait type that holds, in a static argument, a variable of the same class of the unifier, directly or through other such equalities (`forcesCycle`): no finite type is its own vector's element. So a generic operator between a type that extends a self-typed trait at itself and that type's element, either way round, is valid beside the trait's own operator, as `+[\T, nat n, nat m\](Matrix[\T,n,m\], T)` beside `AdditiveGroup`'s `+`. Walk loads the vector pairs' shape in a program's own component too, reading `self` so in its exclusion test (F-318). Where the static parameter that the reduction makes of two has bounds that meet only at `Bottom`, the disjunct has no instance (`TypeSchemaAnalyzer.noInstance`), since no static argument is `Bottom` (P-48; `Papers/Variance/rules.tex:159`): so `tint[\T extends Red\](x: Box[\T\])` beside `tint[\U extends Blue\](x: Box[\U\])`, for objects `Red`, `Blue` and `Box`, is valid, and both paths load it (`compiler_tests/ExclusionExcludingBoundsBox`). R-713's pair is accepted and runs, valid by the reduction that reads the bounds, and walk loads and runs it too. Limits: a variable at the top of an intersection or union does not count for the empty meet; bounds that meet at an object stay overlapping (`compiler_tests/XXXExclusionBoundsMeetAtObject`); with both parameters named `T` the code generator stops (R-1212). It builds P-157, the exclusion test that reads the self type and the bounds. Gated by `compiler_tests/Exclusion*`, `XXXExclusion*` and `one_library_tests/OverloadTwoBoundsClosedTraitExclusion`, and `one_library_tests/SizedScalarExtensionChecked`. Detail: `compile-ladder/rung-self-type-exclusion/REPORT.md` sections 1, 2 and 4; the empty meet, `compile-ladder/rung-library-scalar-float/REPORT.md`, section 3.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-282, changed

- Size: at the base 4318 characters; at the landing 4519 characters; now 4519 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-282 **The compiled export check matches each member of an api with a component member of the same name and header, or a function with a wider declaration that covers it.** It matches a field by its name, its modifiers other than `var` and its type, and an object's value parameters by their names in order, their modifiers other than `var` and their types; a function's parameter names do not count. It takes a value parameter written `var` in the component, as the team's library writes `object OneShot( var canTryIt : Boolean )` (`Library/OneShotFlag.fss:15`) and the team's parser refuses `var` in an api (R-838); the export rule's "same header" is owed that exception (R-844). An api field that is not `hidden` is also met by a component getter of its name and type with no parameters, and one written `settable` or `var` by that getter and a setter of its name that takes the field's type; a `hidden` field is met by a field only. Two `bool` static arguments match by value where both are literals and by name where both name a parameter, and two `opr` ones by their operator; two `dim` or two `unit` ones never match (R-26, dimensions and units not built). It matches a top-level variable by its type, its mutability, which `var` or `:=` gives, and its other modifiers. It reads every top-level operator under its declared name (F-287). It asks the component to declare each api member written `abstract`, at its header, with a body or without one, and an abstract getter also by a field of its name and type that is neither `hidden` nor `private` (F-297); it compares the component's abstract members against the api's. A declaration of a function covers another of its name where its parameter type is strictly wider, the pair meets the Return Type Rule (the covered declaration's return type below the covering one's), and its return type lies below the covered one's, so that the two return types are equal, as `Specification/basic/components/source-code.tex` asks of each satisfying declaration (`ExportChecker.coveredBy`); the code generator reads the same cover (F-444, a compiled call of an api's uncovered declaration). Where either declaration has static parameters, the covering declaration's return type is read at the instance that the covered one's parameter types give it (`ExportChecker.returnBelowAtInstance`), so an api's generic `f[\T\](x: T): Object` does not cover its `f(x: ZZ32): ZZ32` and `f[\T\](x: T): T` does. Limits: where no such instance is found, or it leaves a static parameter open in the return type, the cover reads only the Return Type Rule's clause; this is read in the code (`ExportChecker.returnBelowAtInstance`), and no run shows such a pair. It builds P-182's cover. Gated by `compiler_tests/XXXExportMemberName`, `XXXExportFieldName`, `ExportVarFieldMatchesField`, `ExportVarObjectParameter`, `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`, `ExportFieldByGetter`, `ExportFieldByGetterRead`, `ExportSettableFieldByAccessors`, `XXXExportSettableFieldGetterOnly`, `ExportBoolStaticArg`, `ExportOprStaticArg`, `XXXExportBoolStaticArgDiffers`, `TopLevelVarByAssignExport`, `ExportComprisesEllipsisAbstract`, `ExportAbstractMemberDefined`, `XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `ExportAbstractMemberBodyless`, `ExportAbstractGetterField`, `XXXExportCoverWiderReturn`, `XXXExportCoverGenericWiderReturn` and `ExportCoverGenericSameReturn`, and by the distance stage's per-site list. Detail: `compile-ladder/rung-export-align/REPORT.md` sections 1, 5 and 6; `compile-ladder/rung-export-last/REPORT.md` sections 1 and 2; `compile-ladder/rung-string-members/REPORT.md` section 5; `compile-ladder/rung-abstract-declared/REPORT.md` sections 1 and 5; `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why", item 4; `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; the cover, `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why", step 3, and its gap at static parameters, "11. Defects and their homes"; the generic cover's runs, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333"; the cover read at the instance, `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

Now:

- F-282 **The compiled export check matches each member of an api with a component member of the same name and header, or a function with a wider declaration that covers it.** It matches a field by its name, its modifiers other than `var` and its type, and an object's value parameters by their names in order, their modifiers other than `var` and their types; a function's parameter names do not count. It takes a value parameter written `var` in the component, as the team's library writes `object OneShot( var canTryIt : Boolean )` (`Library/OneShotFlag.fss:15`) and the team's parser refuses `var` in an api (R-838); the export rule's "same header" is owed that exception (R-844). An api field that is not `hidden` is also met by a component getter of its name and type with no parameters, and one written `settable` or `var` by that getter and a setter of its name that takes the field's type; a `hidden` field is met by a field only. Two `bool` static arguments match by value where both are literals and by name where both name a parameter, and two `opr` ones by their operator; two `dim` or two `unit` ones never match (R-26, dimensions and units not built). It matches a top-level variable by its type, its mutability, which `var` or `:=` gives, and its other modifiers. It reads every top-level operator under its declared name (F-287). It asks the component to declare each api member written `abstract`, at its header, with a body or without one, and an abstract getter also by a field of its name and type that is neither `hidden` nor `private` (F-297); it compares the component's abstract members against the api's. A declaration of a function covers another of its name where its parameter type is strictly wider, the pair meets the Return Type Rule (the covered declaration's return type below the covering one's), and its return type lies below the covered one's, so that the two return types are equal, as `Specification/basic/components/source-code.tex` asks of each satisfying declaration (`ExportChecker.coveredBy`); the code generator reads the same cover (F-444, a compiled call of an api's uncovered declaration). Where either declaration has static parameters, the covering declaration's return type is read at the instance that the covered one's parameter types give it (`ExportChecker.returnBelowAtInstance`), so an api's generic `f[\T\](x: T): Object` does not cover its `f(x: ZZ32): ZZ32` and `f[\T\](x: T): T` does. Limits: where no such instance is found, or it leaves a static parameter open in the return type, the cover reads only the Return Type Rule's clause; this is read in the code (`ExportChecker.returnBelowAtInstance`), and no run shows such a pair. It builds P-182's cover. Gated by `compiler_tests/XXXExportMemberName`, `XXXExportFieldName`, `one_library_tests/ExportVarFieldMatchesField`, `compiler_tests/ExportVarObjectParameter`, `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`, `ExportFieldByGetter`, `ExportFieldByGetterRead`, `one_library_tests/ExportSettableFieldByAccessors`, `compiler_tests/XXXExportSettableFieldGetterOnly`, `ExportBoolStaticArg`, `one_library_tests/ExportOprStaticArg`, `compiler_tests/XXXExportBoolStaticArgDiffers`, `TopLevelVarByAssignExport`, `ExportComprisesEllipsisAbstract`, `one_library_tests/ExportAbstractMemberDefined`, `compiler_tests/XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `one_library_tests/ExportAbstractMemberBodyless`, `one_library_tests/ExportAbstractGetterField`, `compiler_tests/XXXExportCoverWiderReturn`, `XXXExportCoverGenericWiderReturn` and `one_library_tests/ExportCoverGenericSameReturn`, and by the distance stage's per-site list. Detail: `compile-ladder/rung-export-align/REPORT.md` sections 1, 5 and 6; `compile-ladder/rung-export-last/REPORT.md` sections 1 and 2; `compile-ladder/rung-string-members/REPORT.md` section 5; `compile-ladder/rung-abstract-declared/REPORT.md` sections 1 and 5; `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why", item 4; `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; the cover, `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why", step 3, and its gap at static parameters, "11. Defects and their homes"; the generic cover's runs, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333"; the cover read at the instance, `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S16] `compile-ladder/rung-checker-small-gaps/REPORT.md`, "What changed and why"; [S17] `compile-ladder/rung-checker-small-defects/REPORT.md`, "What changed and why"; [S18] `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; [S19] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333"; [S20] `compile-ladder/rung-checker-c5-forms/REPORT.md`, "1. What changed and why".

## F-297, changed

- Size: at the base 1256 characters; at the landing 1310 characters; now 1310 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-297 **The compiled export check asks the component to declare each member that its api writes `abstract`, at the api's header, with a body or without one.** `equalListMembers` counts every api member and matches an abstract one through `equalAbstractMember`, `equalFnHeaders(..., true)`, the team's 2009 comparison. A component that leaves one out is refused 'missing members of the trait/object in the component', and one at another header 'different method'. An abstract getter is also met by a component field of its name and type that is neither `hidden` nor `private`, since a trait's field declaration declares its abstract getter (`Specification/basic/traits.tex`, "Abstract Field Declarations"). F-282 gives how a component's getter meets an api's field. Walk compares no member of a component with its apis (R-841), only its type aliases (F-550, the aliases at export). Gated by `compiler_tests/XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `ExportAbstractMemberBodyless`, `ExportAbstractMemberDefined` and `ExportAbstractGetterField`, and by the distance stage's per-site list. Detail: `compile-ladder/rung-abstract-declared/REPORT.md`, sections 1, 3 and 5; `compile-ladder/rung-abstract-declared/JUDGE.md`, section 1.

Now:

- F-297 **The compiled export check asks the component to declare each member that its api writes `abstract`, at the api's header, with a body or without one.** `equalListMembers` counts every api member and matches an abstract one through `equalAbstractMember`, `equalFnHeaders(..., true)`, the team's 2009 comparison. A component that leaves one out is refused 'missing members of the trait/object in the component', and one at another header 'different method'. An abstract getter is also met by a component field of its name and type that is neither `hidden` nor `private`, since a trait's field declaration declares its abstract getter (`Specification/basic/traits.tex`, "Abstract Field Declarations"). F-282 gives how a component's getter meets an api's field. Walk compares no member of a component with its apis (R-841), only its type aliases (F-550, the aliases at export). Gated by `compiler_tests/XXXExportAbstractMemberAbsent`, `XXXExportAbstractMemberOtherHeader`, `one_library_tests/ExportAbstractMemberBodyless`, `one_library_tests/ExportAbstractMemberDefined` and `one_library_tests/ExportAbstractGetterField`, and by the distance stage's per-site list. Detail: `compile-ladder/rung-abstract-declared/REPORT.md`, sections 1, 3 and 5; `compile-ladder/rung-abstract-declared/JUDGE.md`, section 1.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S21] `Specification/basic/traits.tex`, "Abstract Field Declarations".

## F-306, changed

- Size: at the base 1073 characters; at the landing 1020 characters; now 1020 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-306 **Under walk, the arithmetic, comparison and bit bindings of the objects `ZZ64` and `ZZ` name helpers of `nativeHelpers/` and keep every value the glue classes gave.** They are 48 of the objects' bindings, 26 of `ZZ64` and 22 of `ZZ`. The 48 name 29 existing helpers of `simpleLongArith`, `simpleIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, which the compiler's prelude binds for the same operations, and 11 new ones, four of `REM` and `MOD` (F-312) and seven of the divisors, `ZZ`'s `CHOOSE` and `cmp` (F-314). `ZZ64`'s four wrapping bindings name the wrapping helpers that the prelude binds under its `BOX` spellings (R-348, the prelude's names for the wrapping operators). A `ZZ` helper takes only a `ZZ` value, walk's `FBigNum`, since walk's loader unboxes a `BigInteger` by `getBigInteger`; walk's coercions convert another integer operand first. Test: `tests/NativeHelperFamilyIntegersWalk.fss`, `compiler_tests/NativeHelperFamilyIntegersCompiled`. Detail: `compile-ladder/rung-natives-integers/REPORT.md`, "What changed and why".

Now:

- F-306 **Under walk, the arithmetic, comparison and bit bindings of the objects `ZZ64` and `ZZ` name helpers of `nativeHelpers/` and keep every value the glue classes gave.** They are 48 of the objects' bindings, 26 of `ZZ64` and 22 of `ZZ`. The 48 name 29 existing helpers of `simpleLongArith`, `simpleIntArith`, `simpleUnsignedLongArith` and `simpleArbitraryPrecisionArith`, which the compiler's prelude binds for the same operations, and 11 new ones, four of `REM` and `MOD` (F-312) and seven of the divisors, `ZZ`'s `CHOOSE` and `cmp` (F-314). `ZZ64`'s four wrapping bindings name the wrapping helpers that the prelude binds under the same dot spellings. A `ZZ` helper takes only a `ZZ` value, walk's `FBigNum`, since walk's loader unboxes a `BigInteger` by `getBigInteger`; walk's coercions convert another integer operand first. Test: `tests/NativeHelperFamilyIntegersWalk.fss`, `compiler_tests/NativeHelperFamilyIntegersCompiled`. Detail: `compile-ladder/rung-natives-integers/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:49Z · rewritten · from `explorations/compile-ladder/rung-library-saturating-operators/REPORT.md`, "6. The prelude (step 4)" · by climb batch 42b gather: rung B's record.md, 'For FACTS': the sentence that the prelude's fix makes false (cites [S12])

Report sections that the entry cites: [S22] `compile-ladder/rung-natives-integers/REPORT.md`, "What changed and why".

## F-313, changed

- Size: at the base 1354 characters; at the landing 1296 characters; now 1296 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-313 **The compiled path prints an `NN32` or `NN64` unsigned and negates an `NN64` by wrapping.** `FNN32`'s `toString` and `asString` and `FNN64`'s `toString` print unsigned. The one library's `NN64` `asString`, `asExprString`, getter `asRR64` and prefix `DOTMINUS` name helpers of `simpleUnsignedLongArith`: `unsignedLongToString` prints unsigned, `unsignedLongWrappingNeg` answers 0 minus its operand, wrapped, and `unsignedLongToDouble` answers an unsigned long's nearest double, ties to even, as walk's glue does. The natives' rewrite reads an argument declared `NN64` through the `NN64` argument transfer (`compiler/BuiltinPrimitiveRewriter.java`, the method `transfer`), which matches a declared type by its simple name, so a program's own type of a library type's name takes that type's transfer (R-886). Under walk, which runs these helpers too, they give the values that the glue classes gave. On the compiled path the prelude's `NN64` `asString` and its prefix `BOXMINUS`, the prelude's spelling of the wrapping negation (R-348), call the same helpers. Tests: `compiler_tests/UnsignedPrintingCompiled`, `UnsignedLongToStringHelperCompiled`, `NN64WrappingNegationHelperCompiled`, `NativeHelperFamilyUnsignedCompiled`; `tests/NativeHelperFamilyUnsignedWalk`. Detail: `compile-ladder/rung-natives-unsigned/REPORT.md`, "1. What changed and why".

Now:

- F-313 **The compiled path prints an `NN32` or `NN64` unsigned and negates an `NN64` by wrapping.** `FNN32`'s `toString` and `asString` and `FNN64`'s `toString` print unsigned. The one library's `NN64` `asString`, `asExprString`, getter `asRR64` and prefix `DOTMINUS` name helpers of `simpleUnsignedLongArith`: `unsignedLongToString` prints unsigned, `unsignedLongWrappingNeg` answers 0 minus its operand, wrapped, and `unsignedLongToDouble` answers an unsigned long's nearest double, ties to even, as walk's glue does. The natives' rewrite reads an argument declared `NN64` through the `NN64` argument transfer (`compiler/BuiltinPrimitiveRewriter.java`, the method `transfer`), which matches a declared type by its simple name, so a program's own type of a library type's name takes that type's transfer (R-886). Under walk, which runs these helpers too, they give the values that the glue classes gave. On the compiled path the prelude's `NN64` `asString` and its prefix `DOTMINUS` call the same helpers. Tests: `compiler_tests/UnsignedPrintingCompiled`, `UnsignedLongToStringHelperCompiled`, `NN64WrappingNegationHelperCompiled`, `NativeHelperFamilyUnsignedCompiled`; `tests/NativeHelperFamilyUnsignedWalk`. Detail: `compile-ladder/rung-natives-unsigned/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:49Z · rewritten · from `explorations/compile-ladder/rung-library-saturating-operators/REPORT.md`, "6. The prelude (step 4)" · by climb batch 42b gather: rung B's record.md, 'For FACTS': the sentence that the prelude's fix makes false (cites [S12])

Report sections that the entry cites: [S23] `compile-ladder/rung-natives-unsigned/REPORT.md`, "1. What changed and why".

## F-320, changed

- Size: at the base 1434 characters; at the landing 1506 characters; now 1506 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-320 **The code generator compiles a block's local functions as closures, which may be recursive and mutually recursive without a mutable cell.** Each local function of a block is a closure class made as a function expression's, bound under its name in the block's environment, so a call of it and its use as a value go through the closure. It reaches itself as its own `this`, and each sibling through a field of its class that the block sets once, after the whole group is made and before the body runs (`compiler/codegen/CodeGen.java`). After the checker passes the program, it refuses three forms that the specification allows, each with its own message: a local function with static parameters of its own (R-304), two of one name in a block (R-1203), and one with the `atomic` modifier (R-1204). A varargs one stops at 'Can't compile VarArgs yet' against the compiler's prelude, which declares no `ImmutableArray`, and compiles under the selection of the one library (F-390). Gated by `compiler_tests/LocalFunctionCallCompiled`, `LocalFunctionValueCompiled`, `LocalFunctionRecursiveCompiled`, `LocalFunctionCaptureCompiled` and `LocalFunctionGenericContextCompiled`, the walk tests of the same programs `tests/LocalFunction*Walk`, and `XXXLocalFunctionGenericCompiled`, `XXXLocalFunctionOverloadedCompiled` and `XXXLocalFunctionAtomicCompiled`. Detail: `compile-ladder/rung-codegen-local-functions/REPORT.md` sections 1 and 5.

Now:

- F-320 **The code generator compiles a block's local functions as closures, which may be recursive and mutually recursive without a mutable cell.** Each local function of a block is a closure class made as a function expression's, bound under its name in the block's environment, so a call of it and its use as a value go through the closure. It reaches itself as its own `this`, and each sibling through a field of its class that the block sets once, after the whole group is made and before the body runs (`compiler/codegen/CodeGen.java`). After the checker passes the program, it refuses three forms that the specification allows, each with its own message: a local function with static parameters of its own (R-304), two of one name in a block (R-1203), and one with the `atomic` modifier (R-1204). A varargs one stops at 'Can't compile VarArgs yet' against the compiler's prelude, which declares no `ImmutableArray`, and compiles under the selection of the one library (F-390). Gated by `compiler_tests/LocalFunctionCallCompiled`, `one_library_tests/LocalFunctionValueCompiled`, `one_library_tests/LocalFunctionRecursiveCompiled`, `one_library_tests/LocalFunctionCaptureCompiled` and `one_library_tests/LocalFunctionGenericContextCompiled`, the walk tests of the same programs `tests/LocalFunction*Walk`, and `XXXLocalFunctionGenericCompiled`, `XXXLocalFunctionOverloadedCompiled` and `XXXLocalFunctionAtomicCompiled`. Detail: `compile-ladder/rung-codegen-local-functions/REPORT.md` sections 1 and 5.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

## F-325, changed

- Size: at the base 3302 characters; at the landing 3353 characters; now 3353 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-325 **The code generator compiles a type assumption, `e asif T`, at a method call's receiver, at a call's dispatched arguments, and as a value.** At a receiver, `(e asif T).m(args)` calls the body that `T` gives `m` as a static method of its trait's `DefaultTraitMethods` class, `self` first. A call at an assumption of a trait runs the trait's body, also where an object below overrides it (`CodeGen.hasBodyInItsTrait`), except the method of a generic trait whose parameter has the trait's type parameter, where the code generator stops (R-1088). Where every dispatched argument of a call is an assumption, the call runs the declaration that the checker resolves, without dispatch; where that declaration is abstract, both paths refuse the call (`compiler_tests/XXXAsIfAbstractDeclarationRefused.test`, `tests/AsIfAbstractDeclarationRefusedWalk`), since the text makes the assumed type the call's static and dynamic type (`Specification/basic/expressions/type-annotation.tex`, "Type Assumption"). Where only some are, a call of an overloaded function or operator declared in the call's own component reaches the declarations at or below the resolved one whose parameter at each assumed argument accepts the assumed type and that the other arguments' static types do not exclude. It dispatches among them on the other arguments' run-time types, as walk does: one declaration reached gets a direct call; else the call takes the resolved declaration's dispatch method where that holds the same declarations, or a dispatch method of their own, in a class `<component>$asif@<span>`. Elsewhere the assumption is the value at `T`. The code generator refuses the other partial calls, 'Can't compile ...', among them: of a functional or dotted method, of an overloaded method whose receiver is assumed too, or with a functional method in their own dispatch (R-818); where a declaration at or below the resolved one is generic (R-1216); at a generic method's assumed receiver (R-1217); and at an overloaded generic function (R-1251). At a receiver assumed at a trait whose method is abstract, walk refuses a dotted call with an argument that is no assumption and a getter (`tests/AsIfAbstractDottedRefusedWalk`, `AsIfAbstractGetterRefusedWalk`), and the compiled checker refuses both too, whatever the dotted call's arguments (`compiler_tests/XXXAsIfAbstractDeclarationRefused.test`, four errors). Under walk an assumption stays on a bound value (R-919), and a generic method on an assumed receiver stops (R-922); a binding takes a tuple under an assumption apart into its plain elements (`tests/AsIfTupleWalk.fss`), and an overloaded method on an assumed receiver runs (`tests/AsIfOverloadedMethodWalk`). Source: `compiler/codegen/CodeGen.java`, `forAsIfExpr`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall`; `compiler/OverloadSet.java`, `membersUnderAssumptions`, `generateDispatchAmong`. Tests: `compiler_tests/AsIfCallsCompiled`, `AsIfPartialCallCompiled`, `AsIfPartialDispatchCompiled`, `AsIfApiTraitCompiled.test`, `AsIfApiTraitOverrideCompiled.test`, `tests/AsIfCallsWalk`. Detail: `compile-ladder/rung-partial-assumption/REPORT.md`, "What changed and why"; `compile-ladder/rung-codegen-asif/REPORT.md`; `compile-ladder/rung-api-method-index/REPORT.md`, "What changed and why".

Now:

- F-325 **The code generator compiles a type assumption, `e asif T`, at a method call's receiver, at a call's dispatched arguments, and as a value.** At a receiver, `(e asif T).m(args)` calls the body that `T` gives `m` as a static method of its trait's `DefaultTraitMethods` class, `self` first. A call at an assumption of a trait runs the trait's body, also where an object below overrides it (`CodeGen.hasBodyInItsTrait`), except the method of a generic trait whose parameter has the trait's type parameter, where the code generator stops (R-1088). Where every dispatched argument of a call is an assumption, the call runs the declaration that the checker resolves, without dispatch; where that declaration is abstract, both paths refuse the call (`compiler_tests/XXXAsIfAbstractDeclarationRefused.test`, `tests/AsIfAbstractDeclarationRefusedWalk`), since the text makes the assumed type the call's static and dynamic type (`Specification/basic/expressions/type-annotation.tex`, "Type Assumption"). Where only some are, a call of an overloaded function or operator declared in the call's own component reaches the declarations at or below the resolved one whose parameter at each assumed argument accepts the assumed type and that the other arguments' static types do not exclude. It dispatches among them on the other arguments' run-time types, as walk does: one declaration reached gets a direct call; else the call takes the resolved declaration's dispatch method where that holds the same declarations, or a dispatch method of their own, in a class `<component>$asif@<span>`. Elsewhere the assumption is the value at `T`. The code generator refuses the other partial calls, 'Can't compile ...', among them: of a functional or dotted method, of an overloaded method whose receiver is assumed too, or with a functional method in their own dispatch (R-818); where a declaration at or below the resolved one is generic (R-1216); at a generic method's assumed receiver (R-1217); and at an overloaded generic function (R-1251). At a receiver assumed at a trait whose method is abstract, walk refuses a dotted call with an argument that is no assumption and a getter (`tests/AsIfAbstractDottedRefusedWalk`, `AsIfAbstractGetterRefusedWalk`), and the compiled checker refuses both too, whatever the dotted call's arguments (`compiler_tests/XXXAsIfAbstractDeclarationRefused.test`, four errors). Under walk an assumption stays on a bound value (R-919), and a generic method on an assumed receiver stops (R-922); a binding takes a tuple under an assumption apart into its plain elements (`tests/AsIfTupleWalk.fss`), and an overloaded method on an assumed receiver runs (`tests/AsIfOverloadedMethodWalk`). Source: `compiler/codegen/CodeGen.java`, `forAsIfExpr`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall`; `compiler/OverloadSet.java`, `membersUnderAssumptions`, `generateDispatchAmong`. Tests: `compiler_tests/AsIfCallsCompiled`, `one_library_tests/AsIfPartialCallCompiled`, `one_library_tests/AsIfPartialDispatchCompiled`, `compiler_tests/AsIfApiTraitCompiled.test`, `AsIfApiTraitOverrideCompiled.test`, `tests/AsIfCallsWalk`. Detail: `compile-ladder/rung-partial-assumption/REPORT.md`, "What changed and why"; `compile-ladder/rung-codegen-asif/REPORT.md`; `compile-ladder/rung-api-method-index/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S24] `Specification/basic/expressions/type-annotation.tex`, "Type Assumption"; [S25] `compile-ladder/rung-partial-assumption/REPORT.md`, "What changed and why"; [S26] `compile-ladder/rung-api-method-index/REPORT.md`, "What changed and why".

## F-333, changed

- Size: at the base 2808 characters; at the landing 2808 characters; now 2808 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-192, array decision A: the loader's layout by the element type's representation). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2831`, `:3262`, `:3055`, `:3524`, `:2878`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3). The class loader can instead give the instance a `double[]` field, and neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored by walk's `AtomicArray` store and by the compiled `FortressArrayStore` (R-466); the two `RR64` stores, walk's `JavaRR64ArrayStoreObject` and the compiled `FortressRR64ArrayStore`, write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

Now:

- F-333 **The one library's arrays hold their elements in a Java-backed store in a field, which walk answers with its own `AtomicArray`.** `NativeArray` is a plain component: `PrimitiveArray` and `PrimImmutableArray` hold a `JavaArrayStore` of `FortressLibrary` in the field `mem` and read through `cast[\T\]`, and `PrimImmutableRR64Array` holds a `JavaRR64ArrayStore`. `PrimImmutableRR64Array` is in the api, and no factory chooses it (P-84, arrays stored unboxed; P-192, array decision A: the loader's layout by the element type's representation). The stores' 7 bindings name `nativeHelpers/arrayOps` over the compiled `FortressArrayStore`, an `Object[]`, and `FortressRR64ArrayStore`, a `double[]`; NamingCzar's walk-world table reads the two classes as the two traits. Every array that the one library's factories make, a `Vector`, `Matrix`, `Array1`, `Array2` or `Array3` at any element type, holds its elements in one `PrimitiveArray`: the `mem` field of `__DefaultVector`, `__DefaultMatrix`, `__DefaultArray2` or `__DefaultArray3`, or `array1`'s last arm bare (`Library/FortressLibrary.fss:2876`, `:3307`, `:3100`, `:3569`, `:2923`). So `PrimitiveArray`'s field chooses the store of every array, below the factories, with no change to the code generator or the class loader: a probe's scratch patch gave every `RR64` array of C4 and C5 a `double[]` store there, with the quick checks' values unchanged (`perf-probes/unboxed-store/REPORT.md`, sections 2 and 3). The class loader can instead give the instance a `double[]` field, and neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed). Walk's loader answers each `arrayOps` name with `ArrayOps$<name>` over `FortressBuiltin`'s private `JavaArrayStoreObject`, an `AtomicArray`, and `JavaRR64ArrayStoreObject`, a `double[]`, and refuses a name with no operation at load. A second initialisation of an element is ignored by walk's `AtomicArray` store and by the compiled `FortressArrayStore` (R-466); the two `RR64` stores, walk's `JavaRR64ArrayStoreObject` and the compiled `FortressRR64ArrayStore`, write it and answer `true`, as `PrimImmutableRR64Array`'s glue did. Walk's former glue classes of the three arrays, `interpreter/glue/prim/PrimitiveArray.java`, `PrimImmutableArray.java` and `PrimImmutableRR64Array.java`, stay in the tree, and no file names them, a worker's choice (`rung-array-store/REPORT.md`, "Decisions", item 9); the reader's and the writer's glue classes stay too. Tests: `tests/ArrayStoreWalk`, `ArrayStoreRR64Walk`, `ArrayInitOnceWalk`, `ArrayOpsMisspeltWalk`, `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; where the elements live, `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fss:2831 -> :2876; FortressLibrary.fss:3262 -> :3307; FortressLibrary.fss:3055 -> :3100; FortressLibrary.fss:3524 -> :3569; FortressLibrary.fss:2878 -> :2923

Report sections that the entry cites: [S27] `rung-array-store/REPORT.md`, "Decisions"; [S28] `compile-ladder/rung-array-store/REPORT.md`, "What changed and why"; [S29] `perf-probes/unboxed-store/REPORT.md`, "2. The ways".

## F-347, changed

- Size: at the base 2500 characters; at the landing 2533 characters; now 2533 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-347 **A place of a numeral as written, on the compiled path, is one value, made once.** Where the fold of the place type's own numeral coercion ends in an `int`, `long`, `float` or `double`, the value is a JVM constant; else it is a `static final` field `numeral$coercion$N` of the component's class, written once, in its static initializer alone, with the value that the place's method makes once, by the coercion's method of the four numbers as `ZZ` values, into a private field `numeral$early$N`, where a read before the initializer's turn also finds it (`compiler/codegen/CodeGen.java`, `emitNumeralCoercionSites`), since at class-file version 69 a `static final` field is written only in `<clinit>` (F-521, the class-file version). A place whose type names a type parameter is a static field of the class that its code is in, which the class loader makes for each instance, filled once, at the place's first evaluation, by a synchronized method of that class (`compiler_tests/NumeralGenericPlaceCompiled`). By reading the code, such a place in a JVM interface, as a trait's class, keeps the call at each evaluation (`CodeGen.genericNumeralPlace`), and the runs of the rung that built it met none. The code generator folds the body of the place's type's coercion, the library's or a program's, over a fragment of constants, bound names, natives over the built-in types' representations and calls of functions and methods in the fragment (`compiler/codegen/NumeralCoercionFold.java`); the method, `coerce✎T№natural` or `coerce✎T№point`, is compiled once in the declaring component and called from any component, and a program type's minus on a negative constant runs once with it (`compiler/codegen/CodeGen.java`). A number of the four that the checker typed at a bounded number type converts in the method from the `ZZ` that holds it, and in the fold into the type's representation (F-407). The component's class is initialized in a root task before `run` (F-348). Tests: `compiler/desugarer/NumeralCoercionFoldJUTest`, `library_tests/NumeralFoldIntegers`, `NumeralFoldFloats`, `compiler_tests/NumeralAcrossComponent`, `NumeralMinusOnceCompiled`, `NumeralCoercionOnceCompiled`, `NumeralGenericPlaceCompiled`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; the place whose type names a type parameter, `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)".

Now:

- F-347 **A place of a numeral as written, on the compiled path, is one value, made once.** Where the fold of the place type's own numeral coercion ends in an `int`, `long`, `float` or `double`, the value is a JVM constant; else it is a `static final` field `numeral$coercion$N` of the component's class, written once, in its static initializer alone, with the value that the place's method makes once, by the coercion's method of the four numbers as `ZZ` values, into a private field `numeral$early$N`, where a read before the initializer's turn also finds it (`compiler/codegen/CodeGen.java`, `emitNumeralCoercionSites`), since at class-file version 69 a `static final` field is written only in `<clinit>` (F-521, the class-file version). A place whose type names a type parameter is a static field of the class that its code is in, which the class loader makes for each instance, filled once, at the place's first evaluation, by a synchronized method of that class (`compiler_tests/NumeralGenericPlaceCompiled`). By reading the code, such a place in a JVM interface, as a trait's class, keeps the call at each evaluation (`CodeGen.genericNumeralPlace`), and the runs of the rung that built it met none. The code generator folds the body of the place's type's coercion, the library's or a program's, over a fragment of constants, bound names, natives over the built-in types' representations and calls of functions and methods in the fragment (`compiler/codegen/NumeralCoercionFold.java`); the method, `coerce✎T№natural` or `coerce✎T№point`, is compiled once in the declaring component and called from any component, and a program type's minus on a negative constant runs once with it (`compiler/codegen/CodeGen.java`). A number of the four that the checker typed at a bounded number type converts in the method from the `ZZ` that holds it, and in the fold into the type's representation (F-407). The component's class is initialized in a root task before `run` (F-348). Tests: `compiler/desugarer/NumeralCoercionFoldJUTest`, `library_tests/NumeralFoldIntegers`, `NumeralFoldFloats`, `compiler_tests/NumeralAcrossComponent`, `one_library_tests/NumeralMinusOnceCompiled`, `compiler_tests/NumeralCoercionOnceCompiled`, `NumeralGenericPlaceCompiled`. Detail: `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; the place whose type names a type parameter, `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)".

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S30] `compile-ladder/rung-static-numerals/REPORT.md`, "1. What changed and why"; [S31] `compile-ladder/rung-compiled-transaction-numerals/REPORT.md`, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)".

## F-351, changed

- Size: at the base 2450 characters; at the landing 2483 characters; now 2483 characters, over 600.
- Section now: "Execution model".

At the base:

- F-351 **A compiled `atomic` block or atomic expression runs in a transaction that tracks mutable variables and array elements.** The transaction validates itself and every ancestor, and an abort restarts the block whose transaction it names. `atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (R-322, an atomic block as a call's later argument); F-380 gives how a numeral in its value or its body converts. The transaction keys an element of the compiled `FortressArrayStore`, an `Object[]`, by array and index (`TXReadSlot`, `TXWriteSlot`). A transaction records no read of its own write; it records a read of an ancestor's write with that write, a read of the committed value with that value, and a read of an empty array element with a mark. Validation, at a read once the global lock has moved and at a commit that did not get the lock at its snapshot, covers the transaction and every ancestor. An abort names the transaction whose read failed; `abort()` names none. The block's handler takes every exception (`BaseTask.leaveTransaction`): it ends the block's transaction, starts the block again for an abort that names that transaction or names none (or any abort at the outermost block), commits the transaction on an exit, a `LabelExit`, and throws the exit on, or takes the abort path where that commit fails (F-401), and throws everything else on, after a nested transaction has handed its reads to its parent. A nested commit hands its parent its reads and its writes, also where it wrote nothing. The exception-table entry of a block or a `try` follows its body's code, so a nested one is taken first. A nested block is not atomic against a plain write that another thread of its outer block makes (R-984, an open gap). Read in the code: `runtimeSystem/Transaction.java`, `runtimeSystem/BaseTask.java`, and `CodeGen.forAtomicBlock`, `forAtomicBlockHelper` and `forTry`. Tests: `compiler_tests/AtomicOwnWriteNestedCompiled`, `AtomicNestedSameBodyCompiled`, `NestedAtomicAbortCompiled`, `AtomicNestedViewCompiled`, `AtomicSharedReadsCompiled`, `AtomicThrowRevertsCompiled`, `AtomicNestedReadsKeptCompiled`, `NestedTryInnerCatch`, `AtomicExprCompiled`; the unit test `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-compiled-transaction/REPORT.md`, "What changed and why"; for `atomic e`, `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why".

Now:

- F-351 **A compiled `atomic` block or atomic expression runs in a transaction that tracks mutable variables and array elements.** The transaction validates itself and every ancestor, and an abort restarts the block whose transaction it names. `atomic e` is compiled by `CodeGen.forAtomicBlock` on the block that holds `e`, with the block's limits (R-322, an atomic block as a call's later argument); F-380 gives how a numeral in its value or its body converts. The transaction keys an element of the compiled `FortressArrayStore`, an `Object[]`, by array and index (`TXReadSlot`, `TXWriteSlot`). A transaction records no read of its own write; it records a read of an ancestor's write with that write, a read of the committed value with that value, and a read of an empty array element with a mark. Validation, at a read once the global lock has moved and at a commit that did not get the lock at its snapshot, covers the transaction and every ancestor. An abort names the transaction whose read failed; `abort()` names none. The block's handler takes every exception (`BaseTask.leaveTransaction`): it ends the block's transaction, starts the block again for an abort that names that transaction or names none (or any abort at the outermost block), commits the transaction on an exit, a `LabelExit`, and throws the exit on, or takes the abort path where that commit fails (F-401), and throws everything else on, after a nested transaction has handed its reads to its parent. A nested commit hands its parent its reads and its writes, also where it wrote nothing. The exception-table entry of a block or a `try` follows its body's code, so a nested one is taken first. A nested block is not atomic against a plain write that another thread of its outer block makes (R-984, an open gap). Read in the code: `runtimeSystem/Transaction.java`, `runtimeSystem/BaseTask.java`, and `CodeGen.forAtomicBlock`, `forAtomicBlockHelper` and `forTry`. Tests: `compiler_tests/AtomicOwnWriteNestedCompiled`, `AtomicNestedSameBodyCompiled`, `NestedAtomicAbortCompiled`, `AtomicNestedViewCompiled`, `AtomicSharedReadsCompiled`, `AtomicThrowRevertsCompiled`, `one_library_tests/AtomicNestedReadsKeptCompiled`, `compiler_tests/NestedTryInnerCatch`, `AtomicExprCompiled`; the unit test `compiler/runtimeValues/ArrayStoreJUTest`. Detail: `compile-ladder/rung-compiled-transaction/REPORT.md`, "What changed and why"; for `atomic e`, `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S32] `compile-ladder/rung-compiled-transaction/REPORT.md`, "What changed and why"; [S33] `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why".

## F-354, changed

- Size: at the base 10910 characters; at the landing 12203 characters; now 12203 characters, over 600.
- Section now: "The harness and the gate".

At the base:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes.** The checker's typing of a reference to an overloaded name (`scala_src/typechecker/impls/Functionals.scala`, `declaredBefore`; R-1487) lists the arrows of the reference's type, and of its overloading type and schema, which the code generator names a reference with written static arguments by, in the order of their declarations: the file's name without its folder, line, column, then the printed arrow (observed in runs before and after, under the default hashes, `-XX:hashCode=0` and `=3`; the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them). The code generator numbers a component's task classes within the component, from 0 in the order in which it meets them (R-1488; `NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`; the class's name, F-557), so a component's jar does not depend on what else its JVM compiled: `RangeInternals` compiled alone and inside `OneLibraryComponents.test` gave the same jar, and the fourteen jars of that group equalled the old code's after their task classes were renumbered (observed in runs at `09abfe223b`'s code); no prelude component, compiled test or other group was compared. The desugarer numbers its temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment and pattern temporaries), which a closure keeps as field names (`compiler/codegen/VarCodeGen.java:626`), by a counter of the compilation unit that its first desugaring starts and its later ones continue (`nodes_util/DesugarerUtil.java`, `beginUnit`, `resumeUnit`, `endUnit`; walk's own rewriting keeps one counter over the JVM, whose names reach no class file), so `Library/String.fss` compiled alone gives the jar that `OneLibraryComponents.test` gives, and `TempNames` alone the jar it gives after another component in one JVM. A DSL template's binder that the expansion renames for hygiene (`k-gN`), which a closure that captures it keeps as a field name, is numbered within the unit's expansion (`syntax_abstractions/phases/Transform.java`, `fresh`), so a component that imports a grammar gives alone the jar that it gives after another grammar's user in one JVM (observed in a probe at `a0655dde47`'s code: `k-g1` both ways, where the JVM's counter gave `k-g6` and `k-g15`). No generated name holds a folder: each class's SourceFile attribute is the source's base name, as javac's (`compiler/codegen/ManglingClassWriter.java`, `visitSource`), and a generic function's instance-table field and the method of a reference that admits several overloads are named by places whose files keep their names and lose their folders (`runtimeSystem/Naming.java`, `withoutFolders`, called by `cacheTableName` and `compiler/OverloadRewriteVisitor.java`), so 26 programs compiled as one group from a folder inside the tree and one outside gave the same jars, and no jar of the prelude, the one library or the one-library tests names a folder (a closure's class name would hold the two files of a span that begins in one file and ends in another, `nodes_util/Span.java`, `toStringWithoutFiles`: read in the code, and no jar of these runs or of the APL program names a folder); the fourteen one-library jars and the prelude's five equal the old code's once SourceFile paths, place folders and temporaries' numbers are normalized (observed in runs at `26e87ab7d7`'s code). The choices a later worker would get wrong: a new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never a static; a desugarer's or a template expansion's counter is the unit's, never the JVM's; a name made from a declaration's place goes through `Naming.withoutFolders`. The following also holds under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`: where two members of an overload set share a JVM signature, the dispatch method dispatches over the less specific member's set of members, which holds the other's, so the four `RangeInternals` classes whose `narrowToRange` dispatch varied (R-1484) all take the 21-`instanceof` form with its two redundant arms; the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). Before these orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes (probe Y); since the fix, no run has compared two builds, so the tests, not a comparison of jars, are the check that a change of the compiler left the compiled code as it was. The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1395-1403`), so where a program's declaration ties with the library's, the bridges and finders ordered by place, and the override a hidden declaration's bridge goes to, follow where the program sits on disk: read in the code; no run shows it, and 110 compiled tests that extend a trait, compiled from a folder that sorts before the prelude's two library folders, one between them and one after both, gave the same jars. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. The comparison is by jar entry, never by jar file: `runtimeSystem/ByteCodeWriter.java:33` makes each `JarEntry` that takes the current time when written, so two equal compiles give jar files whose raw bytes differ (`cmp` reports them different); the review's comparator `jarcmp.py` (its appendix) compares each jar's set of entry names and each entry's bytes, and catches one flipped bit in one class. The loader's output is reproducible too: two runs of `CC64MandelbrotStored` at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory` wrote equal `expanded.jar`s, 894 stamped classes, and at class-file version 50 the JVM's verifier fell back for the same seven number classes in each, those of F-536; the 894 counted seven classes that only the fall-back verifier loaded; the frames fix alone stamped 887, the probe's registry 918, and the landed registry's count is not measured; at version 69 there is no fall-back list, since a frame that the verifier refuses is a `VerifyError` at load (F-521, the class-file version). Together these are the oracle that a behaviour-preserving change of the compiler changed no class: same entries before and after, for the cold compiles, the native wrappers and the stamped classes. Limits of that trial: one trial at `6c7b36080f` on the base build `b8fccfd90d`, one build run twice, JDK 25, a loaded machine; cold were `AnyType`, `CompilerBuiltin` (242 classes), the 16 prelude native wrappers and the program's own jar (64 classes); the one library's fourteen jars were copied, not compiled, so they prove nothing there; the frames probe then compiled the fourteen cold, twice by the base build of `b8fccfd90d`, one run under each hash mode, and outside R-1484's classes no class differed (`perf-probes/frames-probe/REPORT.md`, sections 3.4 and 7); no other program's stamped classes, and no run at more than one thread. After R-1484's fix, by the build of `6445e57a9b`'s code, which `808c6ef236` landed unchanged: `RangeInternals` (271 classes) compiled under the default hashes, `-XX:hashCode=0` and `=3`, `FortressLibrary` (1,575) and `CompilerBuiltin` (241) under the default and `=3`, and 53 jars of `compiler_tests` (1,109 classes) under the default and `=3`, each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s, whose order of arrows R-1487's fix made the declarations' order (observed in runs before and after, above). Detail: the desugarer's temporaries and the names without folders, their causes, fixes and comparisons, `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; the template's binders, the place order's folders and the spans, the same SKEPTIC, "4. The three sites read in the code"; the task classes' cause, fix and comparison, `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; R-1484's cause, fix and the comparisons before and after, `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)", and `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; R-1487 and R-1488, the same REPORT, "5. Findings beside the fix"; the checker's exception's cause, fix and comparisons, `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after", and `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the two builds' jars, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; the oracle and its trial, `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

Now:

- F-354 **Two cold compiles of one source by one build of the compiler give the same class files, whatever else their JVMs compiled and wherever the source sits, and two runs of one compiled program stamp the same classes.** The checker's typing of a reference to an overloaded name (`scala_src/typechecker/impls/Functionals.scala`, `declaredBefore`; R-1487) lists the arrows of the reference's type, and of its overloading type and schema, which the code generator names a reference with written static arguments by, in the order of their declarations: the file's name without its folder, line, column, then the printed arrow (observed in runs before and after, under the default hashes, `-XX:hashCode=0` and `=3`; the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them). The code generator numbers a component's task classes within the component, from 0 in the order in which it meets them (R-1488; `NamingCzar.gensymTaskName(String, int[])`, `CodeGen.taskClasses`; the class's name, F-557), so a component's jar does not depend on what else its JVM compiled: `RangeInternals` compiled alone and inside `OneLibraryComponents.test` gave the same jar, and the fourteen jars of that group equalled the old code's after their task classes were renumbered (observed in runs at `09abfe223b`'s code); no prelude component, compiled test or other group was compared. The desugarer numbers its temporaries (`unit✎N`, `reduction✎N`, `x✎N`, the assignment and pattern temporaries), which a closure keeps as field names (`compiler/codegen/VarCodeGen.java:627`), by a counter of the compilation unit that its first desugaring starts and its later ones continue (`nodes_util/DesugarerUtil.java`, `beginUnit`, `resumeUnit`, `endUnit`; walk's own rewriting keeps one counter over the JVM, whose names reach no class file), so `Library/String.fss` compiled alone gives the jar that `OneLibraryComponents.test` gives, and `TempNames` alone the jar it gives after another component in one JVM. A DSL template's binder that the expansion renames for hygiene (`k-gN`), which a closure that captures it keeps as a field name, is numbered within the unit's expansion (`syntax_abstractions/phases/Transform.java`, `fresh`), so a component that imports a grammar gives alone the jar that it gives after another grammar's user in one JVM (observed in a probe at `a0655dde47`'s code: `k-g1` both ways, where the JVM's counter gave `k-g6` and `k-g15`). No generated name holds a folder: each class's SourceFile attribute is the source's base name, as javac's (`compiler/codegen/ManglingClassWriter.java`, `visitSource`), and a generic function's instance-table field and the method of a reference that admits several overloads are named by places whose files keep their names and lose their folders (`runtimeSystem/Naming.java`, `withoutFolders`, called by `cacheTableName` and `compiler/OverloadRewriteVisitor.java`), so 26 programs compiled as one group from a folder inside the tree and one outside gave the same jars, and no jar of the prelude, the one library or the one-library tests names a folder (a closure's class name would hold the two files of a span that begins in one file and ends in another, `nodes_util/Span.java`, `toStringWithoutFiles`: read in the code, and no jar of these runs or of the APL program names a folder); the fourteen one-library jars and the prelude's five equal the old code's once SourceFile paths, place folders and temporaries' numbers are normalized (observed in runs at `26e87ab7d7`'s code). The choices a later worker would get wrong: a new generated-class counter must be per component, shared by the component's `CodeGen`s as `genericNumeralPlaces` is, never a static; a desugarer's or a template expansion's counter is the unit's, never the JVM's; a name made from a declaration's place goes through `Naming.withoutFolders`. The following also holds under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`: where two members of an overload set share a JVM signature, the dispatch method dispatches over the less specific member's set of members, which holds the other's, so the four `RangeInternals` classes whose `narrowToRange` dispatch varied (R-1484) all take the 21-`instanceof` form with its two redundant arms; the code generator writes a dispatch method's tests, a trait's forwarders and a component class's closure-table fields in one order (`compiler/codegen/DispatchOrderJUTest`, `ForwarderOrderJUTest`, `ClosureTableOrderJUTest`: by name, then line and column), a type's narrowing bridges within a name and a generic call's finder where two declarations give its schema by place, and a dispatch method's inference of a static parameter by the parameters' order (`NarrowingBridgeOrderJUTest`, `GenericFinderOrderJUTest`, `DispatchInferenceOrderJUTest`). Before these orders were fixed (R-996), the prelude's jars of two builds of different code differed in 32 of 590 classes (probe Y); since the fix, two builds of different code, the base build of `2350a5d511` and rung K1's consolidation at `dd28658a3a`, each compiling cold its own tree's sources, gave the same class files, compared entry by entry in 243 jars and wrapper classes: the prelude's 476 classes, the one library's 2,196, the CC64 programs' and the three quick checks' own 800, their native wrappers, and the 10,972 classes that the five programs' runs stamped (`compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle", and its `SKEPTIC.md`, "The byte oracle"); a consolidation is checked by that comparison. Its "wherever the source sits" holds for a program, not for a component of the library compiled from another tree than `FORTRESS_HOME`, whose api the source path then finds in `FORTRESS_HOME`'s copy: the base build's code, compiling the K1 worktree's prelude and one library, byte-identical to its own, gave 31 of 243 jars otherwise than compiling its own; the two classes read, `List$minSize` and `CompilerLibrary$NN32_MAX`, each write a numeral at a built-in number type through a numeral coercion place (`getstatic List."\=numeral\%coercion\%0"` in place of `ldc 44` and `FZZ32.make`); the cause was not looked for, and no user's program compiles the library so. The choice a later worker would get wrong: each side of a byte oracle compiles its own tree's library, `FORTRESS_HOME` and the sources one tree. The choice a later worker would get wrong: a loop over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order; sort it before it writes bytes. The place order compares absolute file names (`PLACE_ORDER`, `compiler/codegen/CodeGen.java:1403-1411`), so where a program's declaration ties with the library's, the bridges and finders ordered by place, and the override a hidden declaration's bridge goes to, follow where the program sits on disk: read in the code; no run shows it, and 110 compiled tests that extend a trait, compiled from a folder that sorts before the prelude's two library folders, one between them and one after both, gave the same jars. Two closure-table declarations of one name, line and column keep the order of the sets that hold them; only an orphaned functional method, cloned from another file's trait for an `opr` parameter, could make such a pair: read in the code, and no run shows it. A dispatch method tests two arms that neither is more specific than the other in one order, by `OverloadSet.split`'s comparator (`ARM_ORDER`: the name, the static parameters with their bounds, the return type, the line and column, the file's name), so where the checker accepts a pair that breaks the rules of overloading, as R-918's, the method that runs does not vary between builds (read in the code). Evidence: measured once, two cold compiles by the build of `5b42143876`, one under each hash mode, of the prelude's `CompilerBuiltin` (241 classes) and of the one library's fourteen components (2,194 classes), with no class differing. The comparison is by jar entry, never by jar file: `runtimeSystem/ByteCodeWriter.java:33` makes each `JarEntry` that takes the current time when written, so two equal compiles give jar files whose raw bytes differ (`cmp` reports them different); the review's comparator `jarcmp.py` (its appendix) compares each jar's set of entry names and each entry's bytes, and catches one flipped bit in one class. The loader's output is reproducible too: two runs of `CC64MandelbrotStored` at `FORTRESS_THREADS=1` with `-Dfortress.bytecodes.expanded.directory` wrote equal `expanded.jar`s, 894 stamped classes, and at class-file version 50 the JVM's verifier fell back for the same seven number classes in each, those of F-536; the 894 counted seven classes that only the fall-back verifier loaded; the frames fix alone stamped 887, the probe's registry 918, and the landed registry, at version 69, stamps 887 (both builds of K1's oracle); at version 69 there is no fall-back list, since a frame that the verifier refuses is a `VerifyError` at load (F-521, the class-file version). Together these are the oracle that a behaviour-preserving change of the compiler changed no class: same entries before and after, for the cold compiles, the native wrappers and the stamped classes. Limits of that trial: one trial at `6c7b36080f` on the base build `b8fccfd90d`, one build run twice, JDK 25, a loaded machine; cold were `AnyType`, `CompilerBuiltin` (242 classes), the 16 prelude native wrappers and the program's own jar (64 classes); the one library's fourteen jars were copied, not compiled, so they prove nothing there; the frames probe then compiled the fourteen cold, twice by the base build of `b8fccfd90d`, one run under each hash mode, and outside R-1484's classes no class differed (`perf-probes/frames-probe/REPORT.md`, sections 3.4 and 7); no other program's stamped classes, and no run at more than one thread. After R-1484's fix, by the build of `6445e57a9b`'s code, which `808c6ef236` landed unchanged: `RangeInternals` (271 classes) compiled under the default hashes, `-XX:hashCode=0` and `=3`, `FortressLibrary` (1,575) and `CompilerBuiltin` (241) under the default and `=3`, and 53 jars of `compiler_tests` (1,109 classes) under the default and `=3`, each component alone in its own JVM, gave the same classes in each mode, but for `XXXOverloadedFnValueCaptured`'s, whose order of arrows R-1487's fix made the declarations' order (observed in runs before and after, above). Detail: the desugarer's temporaries and the names without folders, their causes, fixes and comparisons, `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; the template's binders, the place order's folders and the spans, the same SKEPTIC, "4. The three sites read in the code"; the task classes' cause, fix and comparison, `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after", and `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; R-1484's cause, fix and the comparisons before and after, `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)", and `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; R-1487 and R-1488, the same REPORT, "5. Findings beside the fix"; the checker's exception's cause, fix and comparisons, `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after", and `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; the two builds' jars, `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; the reading, `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; the closure-table order and its tie, `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; the oracle and its trial, `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

History blocks of the range:

- Written by the gather: 2026-12-19 14:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle" · by climb batch 42b gather: rung K1's record.md, 'For FACTS' (cites [S34])
- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: VarCodeGen.java:626 -> :627; CodeGen.java:1395-1403 -> :1403-1411

Report sections that the entry cites: [S34] `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle"; [S35] `SKEPTIC.md`, "The byte oracle"; [S36] `compile-ladder/fix-deterministic-compile/NAMES.md`, "3. Before and after"; [S37] `compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md`, "3. Is it correct?"; [S38] `compile-ladder/fix-deterministic-compile/TASKS.md`, "3. Before and after"; [S39] `compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md`, "3. Is it correct?"; [S40] `compile-ladder/fix-deterministic-compile/REPORT.md`, "6. Before and after (step 3)"; [S41] `compile-ladder/fix-deterministic-compile/SKEPTIC.md`, "3. Correctness"; [S42] `compile-ladder/fix-deterministic-compile/CHECKER.md`, "5. Before and after"; [S43] `compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md`, "4. Correctness"; [S44] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "4. R-996's measure, before and after"; [S45] `compile-ladder/plan-31/probes/probe-y.md`, "6. A finding beside the question: the prelude's jars change with any change of the compiler"; [S46] `reviews/batch-39c-review.md`, "R-996 at the curator's word, judged"; [S47] `compile-ladder/rung-compiled-generic-functional/SKEPTIC.md`, "Findings"; [S48] `reviews/compiler-architecture-review-2026-12-14.md`, "3.3 The result".

## F-356, changed

- Size: at the base 1679 characters; at the landing 1679 characters; now 1679 characters, over 600.
- Section now: "Execution model".

At the base:

- F-356 **In the fork/join shape that the library and the compiled runtime gave parallel work at the measurement, the range split at 16 elements and the matrix product to single elements, a Java model of microGPT's step with unboxed arrays ran 19 to 80 times slower than plain loops.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's matrix product stops at blocks of at most the grain knob, 16 where unset, in each dimension (`Library/FortressLibrary.fss:3186`, `:3214`; F-506, the grain knob), and its range at that knob (F-350, the forks), so of the model's cases the one stopped at blocks of 16 is the nearest to the library's shape, by reading. The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the measurement's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the measured shape costs time at any thread count, and the matrix product's split to single elements is the largest part of that cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

Now:

- F-356 **In the fork/join shape that the library and the compiled runtime gave parallel work at the measurement, the range split at 16 elements and the matrix product to single elements, a Java model of microGPT's step with unboxed arrays ran 19 to 80 times slower than plain loops.** With the matrix product stopped at blocks of 16, it runs 1.4 to 4.8 times slower. The library's matrix product stops at blocks of at most the grain knob, 16 where unset, in each dimension (`Library/FortressLibrary.fss:3231`, `:3259`; F-506, the grain knob), and its range at that knob (F-350, the forks), so of the model's cases the one stopped at blocks of 16 is the nearest to the library's shape, by reading. The model is the baseline of F-355 with its vocabulary on a `ForkJoinPool` and plain loops at the leaves, so its times are a floor for compiled Fortress with this structure. At the measurement's grains a step takes 19 to 32 times the plain step on one thread, 55 times on two and 80 on four. Threads gain only from a product of about 128 by 128 with blocks of 64, and a dot product only from about 260,000 elements with a grain of 1,024; the model's products are 16 by 16 to 64 by 16. So at microGPT's sizes the measured shape costs time at any thread count, and the matrix product's split to single elements is the largest part of that cost. The compiled step agrees in direction (F-489, the compiled step's split). Measured once on a shared machine of 4 CPUs; every configuration passes the checks. Commands: `java-baseline/run.sh steps`, `kernels` and `scale`. Detail: `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fss:3186 -> :3231; FortressLibrary.fss:3214 -> :3259

Report sections that the entry cites: [S49] `java-baseline/REPORT.md`, "6. Fork/join: the baseline in the shape of the library and the compiled runtime".

## F-366, changed

- Size: at the base 3075 characters; at the landing 3250 characters; now 3250 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-366 **On both paths a numeral at a call runs, in place of the declaration that fits it at its default, only one that its own coercion reaches and whose declared parameter types lie strictly below, by subtyping.** So `u = 0` and `0 = u` are `true`, and `u =/= 0` is `false`, for a zero `u` of `NN32`, `NN64` or `RR32`, but on the compiled path under the compiler's prelude the checker refuses `u =/= 0` at `RR32` and `RR64` (R-1059) and `u = 0` at `RR32`, an ambiguous coercion (R-528); `h = 0.5` is `true` for `h: QQ = 1/2`; `k(5)` runs `k(x: NN32)` beside `k(x: Any)`; a `case` clause `0` matches a zero `NN32`; and a program's own number type with a numeral coercion compares with a numeral by its own `=`. The order between the declaration that the default fits and one that the coercion reaches is subtyping on the declared parameter types, not the coercion chapter's relation: `f(1.5)` beside `f(x: RR32)` and `f(x: RR64)` runs the `RR64` declaration, and `x^2` for an `RR64` keeps its integer power. A value's coercion is not ranked so. Where each of two unordered declarations needs a coercion of some argument, the one at which the numeral's default needs none runs, whether they differ at the numeral alone or elsewhere too, so `1.0 s` for `s: ZZ32` checks against the one library at `RR64`'s juxtaposition; this builds P-173's rule that a numeral at a call takes its default as the last resort. So a model line may compare a number of any type with a numeral, and write a float numeral beside an integer value, on both paths. The checker compares only where the declaration that fits has a numeral at a parameter that is not of the numeral's default type, so a call such as `i + 1` costs nothing more; the report says which choices walk keeps in its dispatch cache. Three departures: under walk a numeral beside a value typed `Any` is converted by the value's run-time type (R-1016); on both paths a numeral at a bare type parameter's declaration does not go to a more specific one (R-1017); and, compiled under the one library, a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches is 'Ambiguous coercion', as `widen(1) LSHIFT 40` (R-1277). It builds P-46's rule for a numeral at a call. P-46 does not word the order: the worker that built the rule chose subtyping (`compile-ladder/rung-numeral-most-specific/REPORT.md`, "10. Decisions" 1), and the curator reviewed it as landed and let it stand, without wording a decision of his own. Source: `numeralAttempt`, `numeralTie` and `resolved` in `scala_src/typechecker/impls/Functionals.scala`; `bestMatchForNumerals` and `belowByNumerals` in `interpreter/evaluator/values/OverloadedFunction.java`. Tests: `compiler_tests/NumeralMostSpecificCompiled`, `compiler_tests/NumeralEqualsNumberCompiled`, `compiler_tests/NumeralTieDefaultCompiled`, `compiler_tests/InferNumeralTie`, `tests/NumeralMostSpecificWalk`, `tests/NumeralEqualsNumberWalk`, `tests/NotEqualNumeral`. Detail: `compile-ladder/rung-numeral-most-specific/REPORT.md`, "1. What changed and why" and "5. Points to report".

Now:

- F-366 **On both paths a numeral at a call runs, in place of the declaration that fits it at its default, only one that its own coercion reaches and whose declared parameter types lie strictly below, by subtyping.** So `u = 0` and `0 = u` are `true`, and `u =/= 0` is `false`, for a zero `u` of `NN32`, `NN64` or `RR32`, but on the compiled path under the compiler's prelude the checker refuses `u =/= 0` at `RR32` and `RR64` (R-1059) and `u = 0` at `RR32`, an ambiguous coercion (R-528); `h = 0.5` is `true` for `h: QQ = 1/2`; `k(5)` runs `k(x: NN32)` beside `k(x: Any)`; under walk the coercion reaches a declaration of one tuple parameter element by element, as one of as many parameters (`tests/NumeralMostSpecificWalk.fss`, `onePair`; F-564); a `case` clause `0` matches a zero `NN32`; and a program's own number type with a numeral coercion compares with a numeral by its own `=`. The order between the declaration that the default fits and one that the coercion reaches is subtyping on the declared parameter types, not the coercion chapter's relation: `f(1.5)` beside `f(x: RR32)` and `f(x: RR64)` runs the `RR64` declaration, and `x^2` for an `RR64` keeps its integer power. A value's coercion is not ranked so. Where each of two unordered declarations needs a coercion of some argument, the one at which the numeral's default needs none runs, whether they differ at the numeral alone or elsewhere too, so `1.0 s` for `s: ZZ32` checks against the one library at `RR64`'s juxtaposition; this builds P-173's rule that a numeral at a call takes its default as the last resort. So a model line may compare a number of any type with a numeral, and write a float numeral beside an integer value, on both paths. The checker compares only where the declaration that fits has a numeral at a parameter that is not of the numeral's default type, so a call such as `i + 1` costs nothing more; the report says which choices walk keeps in its dispatch cache. Three departures: under walk a numeral beside a value typed `Any` is converted by the value's run-time type (R-1016); on both paths a numeral at a bare type parameter's declaration does not go to a more specific one (R-1017); and, compiled under the one library, a numeral at an `AnyIntegral` parameter beside a declaration that a coercion reaches is 'Ambiguous coercion', as `widen(1) LSHIFT 40` (R-1277). It builds P-46's rule for a numeral at a call. P-46 does not word the order: the worker that built the rule chose subtyping (`compile-ladder/rung-numeral-most-specific/REPORT.md`, "10. Decisions" 1), and the curator reviewed it as landed and let it stand, without wording a decision of his own. Source: `numeralAttempt`, `numeralTie` and `resolved` in `scala_src/typechecker/impls/Functionals.scala`; `bestMatchForNumerals` and `belowByNumerals` in `interpreter/evaluator/values/OverloadedFunction.java`. Tests: `compiler_tests/NumeralMostSpecificCompiled`, `compiler_tests/NumeralEqualsNumberCompiled`, `compiler_tests/NumeralTieDefaultCompiled`, `compiler_tests/InferNumeralTie`, `tests/NumeralMostSpecificWalk`, `tests/NumeralEqualsNumberWalk`, `tests/NotEqualNumeral`. Detail: `compile-ladder/rung-numeral-most-specific/REPORT.md`, "1. What changed and why" and "5. Points to report".

History blocks of the range:

- Written by the gather: 2026-12-19 14:41Z · rewritten · from `explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why" · by climb batch 42b gather: rung W2's record.md, 'Sentences of FACTS that the change makes false' (cites [S50])

Report sections that the entry cites: [S51] `compile-ladder/rung-numeral-most-specific/REPORT.md`, "10. Decisions"; [S52] `compile-ladder/rung-numeral-most-specific/REPORT.md`, "1. What changed and why".

## F-370, changed

- Size: at the base 2224 characters; at the landing 2242 characters; now 2242 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-370 **The compiled checker takes each type that a component's declaration leaves out from the exported api's declaration of it.** This covers a function's and a method's parameters and return type, an object's value parameters, a field and a top-level variable. A method is covered only where the api's declaration of its own trait or object lists it. So a component may leave all its types to its api on both paths; the checker checks the bodies with the api's types. A function or method that leaves out its return type takes it from the one api declaration of its name whose parameter types are its own; a varargs parameter, whose type the declaration writes, is kept as written, and the function takes its return type as any other (`one_library_tests/VarargsReturnFromApi`). `ApiTypeExtractor` compares them as the export check does (`ExportChecker.equalTypes`), and a parameter that the function leaves untyped matches any type. With no match or several, it takes none, and the declaration is left as written. So the choice does not depend on the JVM's identity-hash order of the declarations, and no output of the count or distance stage is known to move with that order (F-232). Where no api gives the type, a trait's or object's method's parameter takes the type of the one abstract declaration that it implements (F-469); otherwise the compiled checker refuses a function's or method's parameter, as it refuses a local function's (F-266; R-405). An object's untyped value parameter stops the checker with a Java exception (R-1032, its repair the curator's to decide). Walk compares no member of a component with its api (R-841), only its type aliases (F-550, the aliases at export). Evidence: observed, a component that writes no type prints the same two lines as its api's types give, compiled and under walk; read in `scala_src/typechecker/ApiTypeExtractor.scala`. `compiler_tests/OmittedReturnTypeFromApi` and `OmittedMethodReturnTypeFromApi` gate the return type; no test gates the whole. Detail: `reviews/omitted-types-intent-2026-11-16.md`, "2. The api states the types. Built on both paths." and "The team's code"; for the return type, `compile-ladder/rung-checker-four-rows/REPORT.md`, sections 1 and 5.

Now:

- F-370 **The compiled checker takes each type that a component's declaration leaves out from the exported api's declaration of it.** This covers a function's and a method's parameters and return type, an object's value parameters, a field and a top-level variable. A method is covered only where the api's declaration of its own trait or object lists it. So a component may leave all its types to its api on both paths; the checker checks the bodies with the api's types. A function or method that leaves out its return type takes it from the one api declaration of its name whose parameter types are its own; a varargs parameter, whose type the declaration writes, is kept as written, and the function takes its return type as any other (`one_library_tests/VarargsReturnFromApi`). `ApiTypeExtractor` compares them as the export check does (`ExportChecker.equalTypes`), and a parameter that the function leaves untyped matches any type. With no match or several, it takes none, and the declaration is left as written. So the choice does not depend on the JVM's identity-hash order of the declarations, and no output of the count or distance stage is known to move with that order (F-232). Where no api gives the type, a trait's or object's method's parameter takes the type of the one abstract declaration that it implements (F-469); otherwise the compiled checker refuses a function's or method's parameter, as it refuses a local function's (F-266; R-405). An object's untyped value parameter stops the checker with a Java exception (R-1032, its repair the curator's to decide). Walk compares no member of a component with its api (R-841), only its type aliases (F-550, the aliases at export). Evidence: observed, a component that writes no type prints the same two lines as its api's types give, compiled and under walk; read in `scala_src/typechecker/ApiTypeExtractor.scala`. `compiler_tests/OmittedReturnTypeFromApi` and `one_library_tests/OmittedMethodReturnTypeFromApi` gate the return type; no test gates the whole. Detail: `reviews/omitted-types-intent-2026-11-16.md`, "2. The api states the types. Built on both paths." and "The team's code"; for the return type, `compile-ladder/rung-checker-four-rows/REPORT.md`, sections 1 and 5.

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S53] `reviews/omitted-types-intent-2026-11-16.md`, "2. The api states the types. Built on both paths.".

## F-372, changed

- Size: at the base 2464 characters; at the landing 2497 characters; now 2497 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-372 **The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds.** For the class of a trait or an object, the code generator leaves out each declaration whose method a type strictly below the declaring type declares again at the same parameter types, self apart. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not the order of the gathered methods, and the library's shape of P-47, `MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below, loads. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait that is not first in an extends clause gives its body, plain, generic and functional methods alike. The api's body follows the export rule, which refuses a component whose method lacks a body where the api's method is not `abstract` (`Specification/basic/components/source-code.tex`, "Export Statements"; the export rule, F-294), so such an api method always has its body (forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3; the report's decisions 1 and 3 say how each reading is built, `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"). By the traits chapter's text (`Specification/basic/traits.tex:584-590`), an object that reaches one method along two paths, one through a trait that declares it again, inherits both declarations, and the lower one runs, being strictly more specific by its receiver; the code generator writes it, and the checker accepts it, also where the traits are self-typed and generic, the lower declaration being more specific by its plain receiver (`OverloadingChecker.lowerByReceiver`; elsewhere, F-483, a dotted method's signature in the overloading check). A functional method with self not first is written once, not again beside the dispatch method of the same name, so such a class loads, and its dispatch method reads each argument at its own local (F-399). Tests: `compiler_tests/TraitOwnMethodBesideInheritedCompiled`, `ApiTraitMethodNotFirstCompiled`, `TraitMethodDiamondRedeclaredCompiled`, `TraitMethodDiamondRedeclaredGenericCompiled`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

Now:

- F-372 **The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it, with a forwarder to a body that an imported api's trait holds.** For the class of a trait or an object, the code generator leaves out each declaration whose method a type strictly below the declaring type declares again at the same parameter types, self apart. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not the order of the gathered methods, and the library's shape of P-47, `MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below, loads. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait that is not first in an extends clause gives its body, plain, generic and functional methods alike. The api's body follows the export rule, which refuses a component whose method lacks a body where the api's method is not `abstract` (`Specification/basic/components/source-code.tex`, "Export Statements"; the export rule, F-294), so such an api method always has its body (forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3; the report's decisions 1 and 3 say how each reading is built, `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"). By the traits chapter's text (`Specification/basic/traits.tex:584-590`), an object that reaches one method along two paths, one through a trait that declares it again, inherits both declarations, and the lower one runs, being strictly more specific by its receiver; the code generator writes it, and the checker accepts it, also where the traits are self-typed and generic, the lower declaration being more specific by its plain receiver (`OverloadingChecker.lowerByReceiver`; elsewhere, F-483, a dotted method's signature in the overloading check). A functional method with self not first is written once, not again beside the dispatch method of the same name, so such a class loads, and its dispatch method reads each argument at its own local (F-399). Tests: `compiler_tests/TraitOwnMethodBesideInheritedCompiled`, `ApiTraitMethodNotFirstCompiled`, `one_library_tests/TraitMethodDiamondRedeclaredCompiled`, `compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled`, `FunctionalMethodMeetNarrowedSelfNotFirst`. Detail: `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S54] `Specification/basic/components/source-code.tex`, "Export Statements"; [S55] `compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions"; [S56] `compile-ladder/rung-method-forwarders/REPORT.md`, "What changed and why".

## F-373, changed

- Size: at the base 2602 characters; at the landing 2602 characters; now 2602 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made; an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2019`), which a `catch` may take; and no `catch` clause takes an exit. Walk's exits, with their tests: F-470. Compiled, each evaluation of a label block records that it has completed, normally, by its exit or by a throw, and an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s); as an exception, it discards an enclosing `atomic` block's writes (F-401, the late exit). A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out). Limit: a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Tests: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`, and `ExitAfterLabelCompletedCompiled`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached"; the late exit, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

Now:

- F-373 **The compiled path runs `label` and `exit`: an exit is a thrown `LabelExit` that names one evaluation of its label block, and reaches it from a loop's body and from another task.** `CodeGen.forLabel` makes a new target for each evaluation of the block and takes, in a handler, the exits that name it; `CodeGen.forExit` throws `LabelExit.of(value, target)` (`runtimeSystem/LabelExit.java`). A function expression or a task whose body exits captures the target as it captures any immutable variable. A group of forked arms joins the arms that it forked before the exit passes it: at four threads every forked iteration of a parallel `for` runs to its end or to its own exit, and the label's value is the exit of the first arm in the arms' order; at one thread the iterations after the exit do not run. An exit out of an `atomic` block commits the block's transaction (F-401). So the one library's `Indexed.indexOf` compiles unchanged (copied into the test as `Holder.indexOf`). The specification's reading of an exit, which completes abruptly with its value and runs only the `finally` clauses on its way (`Specification/basic/expressions/label.tex:39-78`), settles three cases, each built on both paths: an exit leaves the evaluation of its label block in which it was made; an exit after its label block has completed throws the libraries' `LabelException` (`Library/FortressLibrary.fss:2064`), which a `catch` may take; and no `catch` clause takes an exit. Walk's exits, with their tests: F-470. Compiled, each evaluation of a label block records that it has completed, normally, by its exit or by a throw, and an exit from a completed evaluation throws `LabelException` as an `FException` (`LabelExit.of`; for the prelude, `compiler/runtimeValues/LibraryNames.java`'s `exceptionClass` names `CompilerLibrary`'s); as an exception, it discards an enclosing `atomic` block's writes (F-401, the late exit). A `finally` clause on the exit's way runs (F-468, the `finally` clause on every way out). Limit: a label block as a call's later argument fails verification (R-322). A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50; `compiler_tests/LabelNumeralValueCompiled`). Tests: `compiler_tests/LabelExitCompiled`, which fails with 'Can't compile Label' without `forLabel` and `forExit`, and `ExitAfterLabelCompletedCompiled`. Detail: `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why" and "Points to report reached"; the late exit, `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fss:2019 -> :2064

Report sections that the entry cites: [S57] `compile-ladder/rung-label-exit/REPORT.md`, "What changed and why"; [S58] `compile-ladder/rung-compiled-exits-tasks/REPORT.md`, "What changed and why".

## F-374, changed

- Size: at the base 1663 characters; at the landing 1696 characters; now 1696 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-374 **A compiled object's `var` field lives in a cell that the object holds.** On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor; each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or a function expression in the object's method captures the cell. The cell follows the `atomic` chapter: a block is atomic "with respect to any action performed by any thread which is dynamically outside" (`Specification/basic/expressions/atomic.tex:38-41`), so a `var` field must be tracked, and the cell shares the top-level `var`'s code (choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"). So an `atomic` block tracks a `var` field, and every access of one pays the transaction check, outside `atomic` too; a mutable local that nothing captures does not (F-460, the compiled local's check). A field without `var` holds its value and has no check. So a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s. A `value` object with a `var` field, which the specification forbids and nothing refuses, is not strictly equivalent to another built alike: `V(1) === V(1)` is `false` (R-112, with its cause and the library's one such object). Tests: `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled`. Detail: `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".

Now:

- F-374 **A compiled object's `var` field lives in a cell that the object holds.** On the compiled path a `var` value parameter or `var` field of an object is a `MutableFValue` cell in a `public final` JVM field, made by the constructor; each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, by the code of a top-level `var`, and a loop body or a function expression in the object's method captures the cell. The cell follows the `atomic` chapter: a block is atomic "with respect to any action performed by any thread which is dynamically outside" (`Specification/basic/expressions/atomic.tex:38-41`), so a `var` field must be tracked, and the cell shares the top-level `var`'s code (choice A1 of `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"). So an `atomic` block tracks a `var` field, and every access of one pays the transaction check, outside `atomic` too; a mutable local that nothing captures does not (F-460, the compiled local's check). A field without `var` holds its value and has no check. So a change of the transaction's variable code reaches fields with no second edit, and a new kind of nested context must capture a var field's cell as it does a top-level `var`'s. A `value` object with a `var` field, which the specification forbids and nothing refuses, is not strictly equivalent to another built alike: `V(1) === V(1)` is `false` (R-112, with its cause and the library's one such object). Tests: `compiler_tests/AtomicFieldCompiled`, `one_library_tests/VarFieldCapturedCompiled`, `compiler_tests/AtomicExprCompiled`. Detail: `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why" and "The bytecode".

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S59] `coordinator/CLIMB-BATCH-31.md`, "Forks the batch takes"; [S33] `compile-ladder/rung-atomic-expr-field/REPORT.md`, "What changed and why".

## F-377, changed

- Size: at the base 3459 characters; at the landing 3525 characters; now 3525 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-377 **The compiled code casts `self` where the checker reads it as a listed type or as the self-type parameter.** `CodeGen.castToTypeBelow` casts a value that has self's type (the checker's `TraitSelfType` with a non-empty list: a trait whose `comprises` clause lists types, or a trait with a self-type parameter) to a declared trait type or type variable strictly below its trait. It casts at the argument of a call with one argument (a call with several arguments casts each already), also where the chosen declaration takes `self` at a listed type, as `QQ`'s calls on `self` that take `Ratio`'s declarations (F-408), at a typed binding and an assignment, at a method's returned value, at each arm of a conditional or a `case` expression, at the conditional's type, and at a function expression's and a local function's result, also where the value is a typecase whose arms each have self's type. So `den(self)` for `den(r: R)` in `trait Q comprises { R }`, `twin(self): S = self` and `mx(self, other: T): T = if lt(other, self) then self else other end` in a self-typed trait verify and run, as the one library's `QQ comprises { Ratio }` and `StandardTotalOrder`'s `MIN` and `MAX` need. A default body that returns `self` at the self-type parameter runs also where the parameter is an object type, as in `object Pt(…) extends Shape[\Pt\]`. A conditional or typecase whose arms are pairs that hold `self`, `MINMAX`'s shape, verifies and runs with no cast, since the declared tuple type is a JVM interface and the caller converts the result; a typecase whose arms are all `self` has a one-element union, which is cast. Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected. A typecase with `self` in one arm and another value in the other gets no cast (R-1070), and a trait that lists a type at a `where`-clause variable gets none, of a size or of a type (read in the code; no run shows one). An assignment from outside an object to its `var` field passes the value at the field's type, `self` at a listed type cast to it (F-553, the setter's call). No cast is added where the value's type is a subtype of the declared type by `extends`. Two casts are added where the verifier, which checks no interface type, needs none, each a worker's choice: at a declared trait type strictly below self's trait (fork K1 of `coordinator/CLIMB-BATCH-31.md`, section 3; `compile-ladder/rung-comprises-cast/REPORT.md`, "Points to report reached", point 8); and at an arm that is `self` where the conditional stands at a trait type, as `atQ(c: Boolean): Q = if c then self else R(0, 0) end` gains `checkcast R` (`compile-ladder/rung-self-arm-closure/REPORT.md` section 8, point 4). Tests: `compiler_tests/ComprisesValueAtListedTypeCompiled`, `ComprisesValueAtConditionalArmRun`, `ComprisesValueFromClosureRun`, `SelfTypeReturnSelfRun`, `SelfTypeReturnSelfAtTraitRun`, `SelfTypeArmRun`, `SelfTypeFromClosureRun`, `VarFieldAssignedSubtypeRun`, `ComprisesSelfListedTypeCompiled`, `ComprisesSelfAbstractFunctionalMethodCall`. Detail: `compile-ladder/rung-comprises-cast/REPORT.md`, "What changed and why"; `compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why"; the pairs and the all-`self` typecase: `reviews/model-comparison/probe-2026-11-18.md`, "Point 1" and "Point 2"; the call at a listed type's declaration: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".

Now:

- F-377 **The compiled code casts `self` where the checker reads it as a listed type or as the self-type parameter.** `CodeGen.castToTypeBelow` casts a value that has self's type (the checker's `TraitSelfType` with a non-empty list: a trait whose `comprises` clause lists types, or a trait with a self-type parameter) to a declared trait type or type variable strictly below its trait. It casts at the argument of a call with one argument (a call with several arguments casts each already), also where the chosen declaration takes `self` at a listed type, as `QQ`'s calls on `self` that take `Ratio`'s declarations (F-408), at a typed binding and an assignment, at a method's returned value, at each arm of a conditional or a `case` expression, at the conditional's type, and at a function expression's and a local function's result, also where the value is a typecase whose arms each have self's type. So `den(self)` for `den(r: R)` in `trait Q comprises { R }`, `twin(self): S = self` and `mx(self, other: T): T = if lt(other, self) then self else other end` in a self-typed trait verify and run, as the one library's `QQ comprises { Ratio }` and `StandardTotalOrder`'s `MIN` and `MAX` need. A default body that returns `self` at the self-type parameter runs also where the parameter is an object type, as in `object Pt(…) extends Shape[\Pt\]`. A conditional or typecase whose arms are pairs that hold `self`, `MINMAX`'s shape, verifies and runs with no cast, since the declared tuple type is a JVM interface and the caller converts the result; a typecase whose arms are all `self` has a one-element union, which is cast. Only `self` gets the reading: the checker refuses a variable declared at the trait where a listed type is expected. A typecase with `self` in one arm and another value in the other gets no cast (R-1070), and a trait that lists a type at a `where`-clause variable gets none, of a size or of a type (read in the code; no run shows one). An assignment from outside an object to its `var` field passes the value at the field's type, `self` at a listed type cast to it (F-553, the setter's call). No cast is added where the value's type is a subtype of the declared type by `extends`. Two casts are added where the verifier, which checks no interface type, needs none, each a worker's choice: at a declared trait type strictly below self's trait (fork K1 of `coordinator/CLIMB-BATCH-31.md`, section 3; `compile-ladder/rung-comprises-cast/REPORT.md`, "Points to report reached", point 8); and at an arm that is `self` where the conditional stands at a trait type, as `atQ(c: Boolean): Q = if c then self else R(0, 0) end` gains `checkcast R` (`compile-ladder/rung-self-arm-closure/REPORT.md` section 8, point 4). Tests: `compiler_tests/ComprisesValueAtListedTypeCompiled`, `ComprisesValueAtConditionalArmRun`, `ComprisesValueFromClosureRun`, `SelfTypeReturnSelfRun`, `one_library_tests/SelfTypeReturnSelfAtTraitRun`, `compiler_tests/SelfTypeArmRun`, `one_library_tests/SelfTypeFromClosureRun`, `compiler_tests/VarFieldAssignedSubtypeRun`, `ComprisesSelfListedTypeCompiled`, `ComprisesSelfAbstractFunctionalMethodCall`. Detail: `compile-ladder/rung-comprises-cast/REPORT.md`, "What changed and why"; `compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why"; the pairs and the all-`self` typecase: `reviews/model-comparison/probe-2026-11-18.md`, "Point 1" and "Point 2"; the call at a listed type's declaration: `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:42Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S60] `compile-ladder/rung-comprises-cast/REPORT.md`, "Points to report reached"; [S61] `compile-ladder/rung-comprises-cast/REPORT.md`, "What changed and why"; [S62] `compile-ladder/rung-self-arm-closure/REPORT.md`, "1. What changed and why"; [S63] `reviews/model-comparison/probe-2026-11-18.md`, "Point 1"; [S64] `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why".

## F-378, changed

- Size: at the base 1738 characters; at the landing 1970 characters; now 1970 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-378 **A compiled method passes a parameter of a declared tuple type as the tuple's elements, and bridges join them to an instance's boxed tuple.** One parameter of a declared tuple type is the tuple's elements, one JVM parameter each; one parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple among them. The code generator writes a method of the boxed signature that calls a body at the tuple type with the elements, and in a class instantiated at a tuple, the class loader writes, beside each method whose template parameter becomes that tuple, a method that takes the tuple's elements, and an interface instantiated at the tuple declares that method, abstract (`runtimeSystem/Instantiater.java`, `visitEnd`; `one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait`); a dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter. So the shape of the one library's arrays of rank 2 and 3, a generic trait's methods over its index parameter given bodies at a pair or a triple, compiles and runs against the prelude. A trait whose `extends` clause fixes a supertrait's type parameter at a tuple answers the method at the tuple's elements too (`CodeGen.tupleElementsMethods`; `one_library_tests/OneLibraryRunMatrixRead`, `OneLibraryRunViewBelowMatrix`). A dispatch method's arm for a member at a tuple passes the tuple so too (F-453). Limits: an object's one pair value parameter (R-1055); and a generic operator applied to a pair (R-1056). Test: `compiler_tests/TupleIndexMethodCompiled.test`. Detail: `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built", which names the bridges' members.

Now:

- F-378 **A compiled method passes a parameter of a declared tuple type as the tuple's elements, and bridges join them to an instance's boxed tuple.** One parameter of a declared tuple type is the tuple's elements, one JVM parameter each; one parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple among them. The code generator writes a method of the boxed signature that calls a body at the tuple type with the elements, and in a class instantiated at a tuple, the class loader writes, beside each method whose template parameter becomes that tuple, a method that takes the tuple's elements, and an interface instantiated at the tuple declares that method, abstract (`runtimeSystem/Instantiater.java`, `visitEnd`; `one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait`); a dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter. So the shape of the one library's arrays of rank 2 and 3, a generic trait's methods over its index parameter given bodies at a pair or a triple, compiles and runs against the prelude. A trait whose `extends` clause fixes a supertrait's type parameter at a tuple answers the method at the tuple's elements too (`CodeGen.tupleElementsMethods`; `one_library_tests/OneLibraryRunMatrixRead`, `OneLibraryRunViewBelowMatrix`). A dispatch method's arm for a member at a tuple passes the tuple so too (F-453). Both layers compute the spread form by one run-time function, `runtimeSystem/Flatten` (`spread`, `spreadParameter`, `tupleElements`), and each descriptor call of the code generator names its position's role, `Flatten.Role` (F-561). Limits: an object's one pair value parameter (R-1055); and a generic operator applied to a pair (R-1056). Test: `compiler_tests/TupleIndexMethodCompiled.test`. Detail: `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built", which names the bridges' members.

History blocks of the range:

- Written by the gather: 2026-12-19 14:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle" · by climb batch 42b gather: rung K1's record.md, 'For FACTS' (cites [S34])

Report sections that the entry cites: [S65] `compile-ladder/rung-tuple-parameter/REPORT.md`, "The convention as built".

## F-382, changed

- Size: at the base 1771 characters; at the landing 1789 characters; now 1789 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-382 **On both paths, a `typecase` arm whose name names no type in scope is a static error, 'X is undefined.'.** The disambiguator, which both paths run, resolves a clause's type as it resolves every other type: a bare arm `Id =>`, or a name in an arrow type or a static argument inside the arm, that names no type variable in scope and no declared type is a static error at the name (`compiler/disambiguator/TypeDisambiguator.java`). So a binder over every value is written `x: Any =>`, and an arm at a type parameter in scope tests against its static argument. An element of a tuple of names is read as a type too, and one that names no type is refused, 'X is undefined.'; a name is bound only by a binder pattern, as `(x: ZZ32, y: ZZ32) =>`. This is the text's rule: an element written without `name:` before its type is a type (`Specification/basic/expressions/typecase.tex`, "Typecase Expressions", and its box `revival-typecase-names`). Limit: a name that names no type beside an element written as `name: Type`, as `x` in `(x, k: ZZ32) =>`, is read as a binder without a type, so neither path refuses it statically (R-1418); the code generator and walk's run then stop at the clause (R-964). Tests: `tests/TypecaseTupleArmUndefinedNameRefusedWalk.fss`, `compiler_tests/XXXTypecaseTupleArmUndefinedNameRefusedCompiled`, `tests/TypecaseUndefinedArmWalk.fss`, `TypecaseUndefinedNameInArmTypeWalk.fss`, `TypecaseTypeParamArmWalk.fss`; `compiler_tests/XXXTypecaseUndefinedArmCompiled`, `XXXTypecaseUndefinedNameInArmTypeCompiled`, `TypecaseTypeParamArmCompiled`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "1. What changed and why"; the tuple arm, `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row".

Now:

- F-382 **On both paths, a `typecase` arm whose name names no type in scope is a static error, 'X is undefined.'.** The disambiguator, which both paths run, resolves a clause's type as it resolves every other type: a bare arm `Id =>`, or a name in an arrow type or a static argument inside the arm, that names no type variable in scope and no declared type is a static error at the name (`compiler/disambiguator/TypeDisambiguator.java`). So a binder over every value is written `x: Any =>`, and an arm at a type parameter in scope tests against its static argument. An element of a tuple of names is read as a type too, and one that names no type is refused, 'X is undefined.'; a name is bound only by a binder pattern, as `(x: ZZ32, y: ZZ32) =>`. This is the text's rule: an element written without `name:` before its type is a type (`Specification/basic/expressions/typecase.tex`, "Typecase Expressions", and its box `revival-typecase-names`). Limit: a name that names no type beside an element written as `name: Type`, as `x` in `(x, k: ZZ32) =>`, is read as a binder without a type, so neither path refuses it statically (R-1418); the code generator and walk's run then stop at the clause (R-964). Tests: `tests/TypecaseTupleArmUndefinedNameRefusedWalk.fss`, `compiler_tests/XXXTypecaseTupleArmUndefinedNameRefusedCompiled`, `tests/TypecaseUndefinedArmWalk.fss`, `TypecaseUndefinedNameInArmTypeWalk.fss`, `TypecaseTypeParamArmWalk.fss`; `compiler_tests/XXXTypecaseUndefinedArmCompiled`, `XXXTypecaseUndefinedNameInArmTypeCompiled`, `one_library_tests/TypecaseTypeParamArmCompiled`. Detail: `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "1. What changed and why"; the tuple arm, `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S66] `Specification/basic/expressions/typecase.tex`, "Typecase Expressions"; [S67] `compile-ladder/rung-typecase-unbound-arm/REPORT.md`, "1. What changed and why"; [S68] `compile-ladder/rung-checker-declarations-triage/REPORT.md`, "1. What changed and why, row by row".

## F-428, changed

- Size: at the base 1225 characters; at the landing 1258 characters; now 1258 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-428 **Every native binding of the objects `NN32`, `NN64` and `Char` names a helper of `nativeHelpers/`.** Read in the objects, `NN32` holds 31 `builtinPrimitive` strings, `NN64` 32 and `Char` 41. `NN32`'s and `NN64`'s `signed` and `Char`'s `codePoint` are F-307's, and `NN64`'s getter `asNN32` is F-331's. `Char`'s `asExprString` names `simpleChar.charToExprString` (F-329). Leaving out F-307's three and F-331's `asNN32`, they are 100, and the walk and compiled guards below check that 93 of them name a helper that reads its operands unsigned, or as characters; `Char`'s `asExprString` and F-327's six shifts and powers have their own tests (`climb-batch-27/RECORD.md`, "The count of the bindings"). Under walk the 93 that the guards check keep the glue classes' values. Tests: `compiler_tests/NativeHelperFamilyNN32Compiled`, `NativeHelperFamilyNN64Compiled`, `NativeHelperFamilyCharCompiled`, `NativeHelperFamilyUnsignedCompiled`, and `tests/NativeHelperFamilyNN32Walk`, `NativeHelperFamilyUnsignedWalk`, `NativeHelperFamilyNN64Walk`, `NativeHelperFamilyCharWalk`. Detail: `compile-ladder/climb-batch-27/RECORD.md`, "The count of the bindings"; `compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why".

Now:

- F-428 **Every native binding of the objects `NN32`, `NN64` and `Char` names a helper of `nativeHelpers/`.** Read in the objects, `NN32` holds 31 `builtinPrimitive` strings, `NN64` 32 and `Char` 41. `NN32`'s and `NN64`'s `signed` and `Char`'s `codePoint` are F-307's, and `NN64`'s getter `asNN32` is F-331's. `Char`'s `asExprString` names `simpleChar.charToExprString` (F-329). Leaving out F-307's three and F-331's `asNN32`, they are 100, and the walk and compiled guards below check that 93 of them name a helper that reads its operands unsigned, or as characters; `Char`'s `asExprString` and F-327's six shifts and powers have their own tests (`climb-batch-27/RECORD.md`, "The count of the bindings"). Under walk the 93 that the guards check keep the glue classes' values. Tests: `compiler_tests/NativeHelperFamilyNN32Compiled`, `one_library_tests/NativeHelperFamilyNN64Compiled`, `compiler_tests/NativeHelperFamilyCharCompiled`, `NativeHelperFamilyUnsignedCompiled`, and `tests/NativeHelperFamilyNN32Walk`, `NativeHelperFamilyUnsignedWalk`, `NativeHelperFamilyNN64Walk`, `NativeHelperFamilyCharWalk`. Detail: `compile-ladder/climb-batch-27/RECORD.md`, "The count of the bindings"; `compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S69] `climb-batch-27/RECORD.md`, "The count of the bindings"; [S70] `compile-ladder/climb-batch-27/RECORD.md`, "The count of the bindings"; [S71] `compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why".

## F-435, changed

- Size: at the base 2679 characters; at the landing 2702 characters; now 2702 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-435 **Walk's load check reads an object's dotted methods with their receivers, and two of them, both generic or both without static parameters, on their declared domains by the No Duplicates, Return Type and Meet Rules.** Walk, `Constructor` (`interpreter/evaluator/values/Constructor.java:399-403`) builds each name's check set of `Overload.MethodOverload`s, the receiver first among the parameter types, as the Meet Rule for Dotted Methods reads a dotted method (`Specification/advanced/overloading.tex:417-430`); `OverloadedFunction.methodPairValid` with `genericMeetCovered`, `methodMeetCovered` and `methodOverlapCovered` reads a pair that the position-by-position check does not accept: one inside the other by the No Duplicates and Return Type Rules, neither inside valid where a method whose receiver is below both holds their overlap, else 'fails the Meet Rule'. Walk's inference reads a generic functional method that an object holds with a parameter list without `self` (`GenericMethod.getParams`), and the load check reads a pair of such methods with that list too: an extending object reads a nested pair of a generic trait's generic functional methods on their declared domains (its choice among them at a call, F-26). An object's generic method that widens an inherited generic method's bound without `override` is refused at load. Limits: a generic dotted method beside a plain one is read position by position, receiver included (R-1289); two of one key (F-405) and one domain share one instance, the second dropped (R-1268); a generic object is checked at the first instance that a run makes, a generic trait in no object not at all (R-1269); two of one key whose overlap a third covers are refused (R-1270); two inherited declarations of one signature never meet (R-735); a trait's own dotted method and an inherited one are compared only in an object that extends the trait (R-1552); walk's choice at a call reads no receiver (R-1550, R-1271). Tests: `tests/DottedMethodMeetOwnWiderWalk.fss`, `tests/DottedVarargsMethodDispatch.fss`, `tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`, `tests/GenericMethodBoundsInheritedNoMeetWalk.fss`, `tests/GenericMethodBoundsMeetWalk.fss`, `tests/GenericTraitFunctionalMethodsNestedWalk.fss`. Detail: `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why" and "2. The tests, failing and passing"; the varargs count with `self`, `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows"; the generic dotted methods, `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why", and its `SKEPTIC.md`, "Defects my programs measured".

Now:

- F-435 **Walk's load check reads an object's dotted methods with their receivers, and two of them, both generic or both without static parameters, on their declared domains by the No Duplicates, Return Type and Meet Rules.** Walk, `Constructor` (`interpreter/evaluator/values/Constructor.java:399-403`) builds each name's check set of `Overload.MethodOverload`s, the receiver first among the parameter types, as the Meet Rule for Dotted Methods reads a dotted method (`Specification/advanced/overloading.tex:417-430`); `OverloadedFunction.methodPairValid` with `genericMeetCovered`, `methodMeetCovered` and `methodOverlapCovered` reads a pair that the position-by-position check does not accept: one inside the other by the No Duplicates and Return Type Rules, neither inside valid where a method whose receiver is below both holds their overlap, else 'fails the Meet Rule'. Walk's inference reads a generic functional method that an object holds with a parameter list without `self` (`GenericMethod.getParams`), and the load check reads a pair of such methods with that list too: an extending object reads a nested pair of a generic trait's generic functional methods on their declared domains (its choice among them at a call, F-26). An object's generic method that widens an inherited generic method's bound without `override` is refused at load. Limits: a generic dotted method beside a plain one is read position by position, receiver included (R-1289); two of one key (F-405) and one domain share one instance, the second dropped (R-1268); a generic object is checked at the first instance that a run makes, a generic trait in no object not at all (R-1269); two of one key whose overlap a third covers are refused (R-1270); two inherited declarations of one signature never meet (R-735); a trait's own dotted method and an inherited one are compared only in an object that extends the trait (R-1552); walk's choice at a call reads no receiver between generic dotted methods (R-1271). Tests: `tests/DottedMethodMeetOwnWiderWalk.fss`, `tests/DottedVarargsMethodDispatch.fss`, `tests/GenericMethodObjectWiderBoundNoMeetWalk.fss`, `tests/GenericMethodBoundsInheritedNoMeetWalk.fss`, `tests/GenericMethodBoundsMeetWalk.fss`, `tests/GenericTraitFunctionalMethodsNestedWalk.fss`. Detail: `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why" and "2. The tests, failing and passing"; the varargs count with `self`, `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows"; the generic dotted methods, `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why", and its `SKEPTIC.md`, "Defects my programs measured".

History blocks of the range:

- Written by the gather: 2026-12-19 14:41Z · rewritten · from `explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why" · by climb batch 42b gather: rung W2's record.md, 'Sentences of FACTS that the change makes false' (cites [S50])

Report sections that the entry cites: [S72] `compile-ladder/rung-walk-load-check-overloads/REPORT.md`, "1. What changed and why"; [S73] `compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md`, "Fixes, corrections and rows"; [S74] `compile-ladder/rung-walk-generic-method-load/REPORT.md`, "1. What changed and why"; [S75] `SKEPTIC.md`, "Defects my programs measured".

## F-444, changed

- Size: at the base 3687 characters; at the landing 3720 characters; now 3720 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-444 **A compiled call dispatches over every visible declaration of its name below the declaration that the checker names, whichever component declares it, and names an api's uncovered declaration in place of one that the api's cover drops.** Compiled path. The checker hands the code generator, beside the call's applicable candidates, each other visible declaration of the name whose domain lies below the chosen one's, where the set then holds declarations of more than one owner, the calling component or an api (`STypesUtil.reachedOverloadings`); the caller's overload method dispatches over it, each arm naming its member's plain method, which for an imported member is the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`), and for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`). A set of one owner keeps the direct call. A direct call or an arm that names an api declaration that the api's cover drops names the cover's uncovered declaration above it, from the one helper that the export check reads (`ExportChecker.uncoveredAbove`; F-282, the export check's cover, by which a wider declaration satisfies an api's narrower one), and casts the result back. A direct call at a generic declaration at the cover names it at the instance that the dropped declaration's parameter types give (`coveredApiGenericCallTarget`; `compiler_tests/GenericCoverCall`); it builds P-182, the export check's 2012 cover, by which a component's wider declaration satisfies an api's narrower one. Not handled: a call of a functional or dotted method; a generic declaration whose static parameters the call does not fix; a varargs or tuple-parameter declaration at the cover; a dispatch arm or a forwarder at a generic declaration at the cover, since `CodeGen.apiDeclarationAbove` reads plain declarations only (read in the code, no run shows it); and a call that writes static arguments, which runs the plain declaration (R-1257). A reference to an overloaded function as a value follows its own rule (F-473, the compiled value of an overloaded function). A call whose chosen declaration takes static arguments, written or inferred, or where a declaration with a varargs parameter is applicable, keeps the checker's set, its applicable candidates alone, and so does a call with a type assumption among its arguments, which runs the declaration at the assumed type; another component's more specific functional method or declaration of another number of parameters, and another component's more specific declaration at a generic or varargs declaration chosen, are not reached (R-1306, R-1307, R-1308, R-1310). So a compiled call can run another component's declaration, and an api's covered declaration has no method of its own to call. Tests: `compiler_tests/CrossComponentDispatch`, `GenericCoverCall`, `CoverWiderArm`, `CoverWiderCall`, `CallerOverloadArm`, `CallerOverloadArmCovered`, `CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchArity`; `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs`, `OneLibraryCrossComponentVarargs`. Detail: `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; the set kept at a generic, a varargs or an assumed call, and the method at one member's signature, `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; a generic declaration at the cover, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

Now:

- F-444 **A compiled call dispatches over every visible declaration of its name below the declaration that the checker names, whichever component declares it, and names an api's uncovered declaration in place of one that the api's cover drops.** Compiled path. The checker hands the code generator, beside the call's applicable candidates, each other visible declaration of the name whose domain lies below the chosen one's, where the set then holds declarations of more than one owner, the calling component or an api (`STypesUtil.reachedOverloadings`); the caller's overload method dispatches over it, each arm naming its member's plain method, which for an imported member is the exporting component's dispatch method (`OverloadSet.AmongApis.invokeParticularMethod`), and for a number of parameters that one member alone has, a method at that member's signature that calls it as a direct call does (`CodeGen.forwardToMember`). A set of one owner keeps the direct call. A direct call or an arm that names an api declaration that the api's cover drops names the cover's uncovered declaration above it, from the one helper that the export check reads (`ExportChecker.uncoveredAbove`; F-282, the export check's cover, by which a wider declaration satisfies an api's narrower one), and casts the result back. A direct call at a generic declaration at the cover names it at the instance that the dropped declaration's parameter types give (`coveredApiGenericCallTarget`; `compiler_tests/GenericCoverCall`); it builds P-182, the export check's 2012 cover, by which a component's wider declaration satisfies an api's narrower one. Not handled: a call of a functional or dotted method; a generic declaration whose static parameters the call does not fix; a varargs or tuple-parameter declaration at the cover; a dispatch arm or a forwarder at a generic declaration at the cover, since `CodeGen.apiDeclarationAbove` reads plain declarations only (read in the code, no run shows it); and a call that writes static arguments, which runs the plain declaration (R-1257). A reference to an overloaded function as a value follows its own rule (F-473, the compiled value of an overloaded function). A call whose chosen declaration takes static arguments, written or inferred, or where a declaration with a varargs parameter is applicable, keeps the checker's set, its applicable candidates alone, and so does a call with a type assumption among its arguments, which runs the declaration at the assumed type; another component's more specific functional method or declaration of another number of parameters, and another component's more specific declaration at a generic or varargs declaration chosen, are not reached (R-1306, R-1307, R-1308, R-1310). So a compiled call can run another component's declaration, and an api's covered declaration has no method of its own to call. Tests: `compiler_tests/CrossComponentDispatch`, `GenericCoverCall`, `CoverWiderArm`, `CoverWiderCall`, `CallerOverloadArm`, `one_library_tests/CallerOverloadArmCovered`, `compiler_tests/CrossComponentCoveredTie`, `CrossComponentCoveredTieSwapped`, `CrossComponentDispatchGeneric`, `CrossComponentDispatchAssumption`, `CrossComponentDispatchArity`; `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs`, `OneLibraryCrossComponentVarargs`. Detail: `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; the set kept at a generic, a varargs or an assumed call, and the method at one member's signature, `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; a generic declaration at the cover, `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S18] `compile-ladder/rung-compiled-dispatch-components/REPORT.md`, "1. What changed and why"; [S76] `compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md`, "The fixes"; [S19] `compile-ladder/plan-39/probes/owed-rows/REPORT.md`, "3. C151, the generic cover: R-1332 and R-1333".

## F-451, changed

- Size: at the base 1883 characters; at the landing 1883 characters; now 1883 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2823`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

Now:

- F-451 **On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or by arithmetic on them, run.** Each such size has its value at run time: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the vector's length, as a static argument that a generic function reads back, and in class names such as `Gpt⟦16,16,4,4,27⟧`. The same vectors run with the sizes as static parameters of a generic function, of a generic trait with method bodies that an object extends at numerals, or of witnesses passed as values. So do a loader generic in its size, called at a static argument that the object computes, which checks the count that it reads (`loadN[\2 vocabSize nEmbd + …\](count, f)`), and a program's own views below `Matrix` over one flat vector: objects that extend `Matrix[\RR64,r,c\]` at an offset that is a value or a static parameter, read by `get((i, j))`, also over a vector that a whole-vector update made. The read `a[i, j]` of a matrix runs (`one_library_tests/OneLibraryRunMatrixRead`). Limits: an unsized array moved into a sized vector by a copy, `cast` or `typecase` is not measured; the library's `scale` of a vector, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (`Library/FortressLibrary.fss:2868`; the ladder's `L14VecArith`, observed at `deddc90f83`), but is not run at a vector sized by a generic object's parameters. Observed in runs at code equal to `690f0eaa69`, the verifier on, with no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized` and `ShpViews` in `compile-ladder/plan-39/probes/static-hyperparameters/` print PASS under its `shp.sh`, which compiles with `FORTRESS_LIBRARY=one`. Detail: `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; `scale`, `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fss:2823 -> :2868

Report sections that the entry cites: [S77] `compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`, "2. The mechanism, in small programs"; [S78] `compile-ladder/rung-compiled-generic-bridges/REPORT.md`, "Programs run old against new".

## F-456, changed

- Size: at the base 3217 characters; at the landing 3217 characters; now 3217 characters, over 600.
- Section now: "Landed semantics".

At the base:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. Each call site keeps its instance table in a static field of its class, made at the site's first run (`CodeGen.openedSizeTable`; `compiler/codegen/OpenedSizeTableJUTest`), so a call misses only on an instance that the table lacks; a site in code that the code generator writes into a Java interface makes a fresh table at each call, read in the code (`CodeGen.openedSizeTable`). The share that the fresh table at each call held of microGPT's step at `8f138278c7`: F-489, the compiled step's split. Open defect, read in the code and shown by no run: a later arm that the code generator compiles twice (F-507, the arms run in line) holds two copies of a call site's table, each its own static field (`CodeGen.java:10161`); they hold the same instances, so only the table's cost doubles. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, `compiler/codegen/OpenedSizeTableJUTest`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; the two copies, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes", item 5.

Now:

- F-456 **A compiled call that opens a value to its size instantiates the called function when the call runs, at the size read off the value.** Compiled path, both libraries. Where the checker opens a value of a trait whose `comprises` clause lists a type at a `where`-clause size (F-270) at a call, the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a dispatch method's generic arm does, with the opened size's descriptor read off the argument that carries it and every other static argument's descriptor pushed, a static parameter of the enclosing generic's through the class loader's `CONST.RTTI` (`CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD`); at the call no class name holds the opened size, and a type that names it is written at its nearest supertype that names none. So `array[\E\](n)` at a size computed at run time, which passes `reflect(n)` to a generic of rank 1 to 3, runs, and so do a list that grows and the ten programs of the compile ladder that stopped at load at such a size, as `V01Vec` and `V20Heads`, observed once at `ac5c0f3140`; at a tuple element type, `array[\(ZZ32,String)\](m)` runs (F-477, the run time's names of tuples; `one_library_tests/OneLibraryRunOpenedSizeTupleElement`). Limits, shown by runs: a value that the call returns at a type naming the opened size dies at a later dotted or functional call on it (R-1369); the checker refuses such a call as a juxtaposition operand (R-1370). Limits (read in the code): an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the callee's class named by the opened size, and dies at load. Each call site keeps its instance table in a static field of its class, made at the site's first run (`CodeGen.openedSizeTable`; `compiler/codegen/OpenedSizeTableJUTest`), so a call misses only on an instance that the table lacks; a site in code that the code generator writes into a Java interface makes a fresh table at each call, read in the code (`CodeGen.openedSizeTable`). The share that the fresh table at each call held of microGPT's step at `8f138278c7`: F-489, the compiled step's split. Open defect, read in the code and shown by no run: a later arm that the code generator compiles twice (F-507, the arms run in line) holds two copies of a call site's table, each its own static field (`CodeGen.java:10163`); they hold the same instances, so only the table's cost doubles. The choice a later worker would get wrong: a static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist); push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites. Tests: `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, `compiler/codegen/OpenedSizeTableJUTest`. Detail: `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why", R-1173, and "The ladder"; the table: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; the two copies, `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes", item 5.

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: CodeGen.java:10161 -> :10163

Report sections that the entry cites: [S79] `compile-ladder/rung-compiled-pair-read-run-size/REPORT.md`, "What changed and why"; [S80] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; [S81] `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "Defects and their homes".

## F-479, changed

- Size: at the base 1838 characters; at the landing 1838 characters; now 1838 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1839-1854`, `:1967-1977`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk refuses the number-by-array case in one component at load (`tests/NumberTimesArrayBesideGenericVectorWalk.fss`). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). Neither C4's vocabulary nor `FlatArrays2` declares them now: the models' arrays carry their sizes, and the library's sized `DOT` and number products serve them (decision D, P-87). Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk refuses `SkJuxCopy`'s shape at load, `tests/NumberTimesArrayBesideGenericVectorWalk.fss`; the probe itself was not run again). Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

Now:

- F-479 **Beside the library's sized generic `DOT` and number-by-vector or number-by-matrix products, a vocabulary's declaration at arrays without sizes is valid only generic in the element type.** At `RR64` alone, as `opr DOT(a: Array[\RR64,ZZ32\], b: Array[\RR64,ZZ32\])`, it overlaps the library's `opr DOT[\T extends { Number, MultiplicativeRing[\T\] }, nat n\](me: Vector[\T,n\], other: Vector[\T,n\])` (`Library/FortressLibrary.fsi:1864-1879`, `:1992-2002`) at `RR64`, neither more specific, nothing at the meet: the Meet Rule refuses it (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), and both paths refuse it in one component, though both accept it against the library (R-918); walk refuses the number-by-array case in one component at load (`tests/NumberTimesArrayBesideGenericVectorWalk.fss`). Generic in `T` by the library's bound, the library's sized declarations lie inside it and the pair is valid; the number-by-array products need one declaration per rank (F-75, the checker's positional rule). Neither C4's vocabulary nor `FlatArrays2` declares them now: the models' arrays carry their sizes, and the library's sized `DOT` and number products serve them (decision D, P-87). Evidence: `explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/SkDotCopy.fss`, `SkJuxCopy.fss` refused, `SkDotCopyGen.fss`, `SkJuxCopyGen2.fss` accepted, by `FORTRESS_LIBRARY=one bin/fortress typecheck` and by walk with empty caches (walk refuses `SkJuxCopy`'s shape at load, `tests/NumberTimesArrayBesideGenericVectorWalk.fss`; the probe itself was not run again). Detail: `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"; `SKEPTIC.md` beside it, "Findings and fixes"; the ruling, `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fsi:1839-1854 -> :1864-1879; FortressLibrary.fsi:1967-1977 -> :1992-2002

Report sections that the entry cites: [S82] `Specification/advanced/overloading.tex`, "Declarations with Static Parameters"; [S83] `compile-ladder/rung-model-vocabularies-checker/REPORT.md`, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type".

## F-482, changed

- Size: at the base 891 characters; at the landing 891 characters; now 891 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-482 **A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled.** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument, so the call's string, from which the closure's class is named, comes from `Naming.hashMethod` and `RTHelpers.symbolicLdc` at load, as at `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2628-2639`). Limits: `AnyList`'s `||` of two lists of different element types still dies (R-1430). Evidence: `one_library_tests/OneLibraryRunArrayAsString` (`"" u` for `u = vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

Now:

- F-482 **A generic method call's string of static arguments is made at load wherever a static argument names a type variable or a size, also inside a tuple or an arrow, so a whole array prints compiled.** Compiled path, both libraries. `CodeGen.isSymbolic` reads the whole static argument, so the call's string, from which the closure's class is named, comes from `Naming.hashMethod` and `RTHelpers.symbolicLdc` at load, as at `ReadableArray1`'s `asString`, which calls `mapReduce[\String\]` on an `Indexed[\(ZZ32,T),ZZ32\]` (`Library/FortressLibrary.fss:2673-2684`). Limits: `AnyList`'s `||` of two lists of different element types still dies (R-1430). Evidence: `one_library_tests/OneLibraryRunArrayAsString` (`"" u` for `u = vector[\RR64,3\](1.5)` equals walk's `[0#3][ 1.5 1.5 1.5 ]`). Detail: `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fss:2628-2639 -> :2673-2684

Report sections that the entry cites: [S84] `compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md`, "A whole array printed (R-1434)".

## F-484, changed

- Size: at the base 1310 characters; at the landing 1310 characters; now 1310 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-484 **A field's initial-value expression names only the fields declared before it, on both paths.** The disambiguator walks the members of an object declaration or an object expression in order and refuses there the field's own name and a later field's name, shadowing a top-level name or not: 'Variable n is not defined here: a field's initial value names only the fields declared before it.' (`ExprDisambiguator.walkFieldsInOrder`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:734`, and the variable reference's case, `:387`). Methods see every field. An object expression's own field in such an initial-value expression shadows the enclosing object's field of its name (`basic/declarations.tex`, "Reach and Scope of Declarations"). So the compiled constructor never reads a field before it is set by this route, and walk refuses such a program at load (`basic/objects.tex`, "Field Declarations"). Evidence: observed in the tests named. Tests: `compiler_tests/XXXFieldInitializerShadowedNameRefused.test`, `tests/FieldInitializerLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldNamesWalk.fss`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405", and its `SKEPTIC.md`, "Fixes".

Now:

- F-484 **A field's initial-value expression names only the fields declared before it, on both paths.** The disambiguator walks the members of an object declaration or an object expression in order and refuses there the field's own name and a later field's name, shadowing a top-level name or not: 'Variable n is not defined here: a field's initial value names only the fields declared before it.' (`ExprDisambiguator.walkFieldsInOrder`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:737`, and the variable reference's case, `:390`). Methods see every field. An object expression's own field in such an initial-value expression shadows the enclosing object's field of its name (`basic/declarations.tex`, "Reach and Scope of Declarations"). So the compiled constructor never reads a field before it is set by this route, and walk refuses such a program at load (`basic/objects.tex`, "Field Declarations"). Evidence: observed in the tests named. Tests: `compiler_tests/XXXFieldInitializerShadowedNameRefused.test`, `tests/FieldInitializerLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldLaterFieldRefusedWalk.fss`, `tests/ObjectExprFieldNamesWalk.fss`. Detail: `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405", and its `SKEPTIC.md`, "Fixes".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: ExprDisambiguator.scala:734 -> :737; ExprDisambiguator.scala:387 -> :390

Report sections that the entry cites: [S85] `basic/declarations.tex`, "Reach and Scope of Declarations"; [S86] `basic/objects.tex`, "Field Declarations"; [S87] `compile-ladder/rung-checker-overloading-forms/REPORT.md`, "R-1404 and R-1405"; [S88] `SKEPTIC.md`, "Fixes".

## F-490, changed

- Size: at the base 2662 characters; at the landing 2662 characters; now 2662 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-490 **A compiled class dispatches among a method's inherited overloads where a more specific one comes through a supertrait not its first, whether the type is generic or not.** Compiled path, both libraries, functional and dotted methods. A trait's or object's class still extends the class of its first supertrait only, and `dumpOverloadedMethodChaining` writes a dispatch method for each name that the type declares and for each inherited name that `CodeGen.laterSupertraitOverloadNames` finds (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1763`, `:1946-1950`): two declarations whose `self` parameter is at the same position, one whose domain lies strictly below the other's at the type's instance, that do not both come through the first supertrait; a domain that names the type's own static parameters is compared with them in scope. So where a trait's more specific overload, at another parameter type, comes through a later supertrait, the object's class holds the dispatch, and a call that reaches it at the wider declaration's method runs the narrower body, as walk does; the order of an `extends` clause does not decide which overload runs, outside the cases left out below. A narrowing at the same parameter types is bridged (F-455, the bridges of a later supertrait). In the one library, `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` before `FullRange2D` and `FullRange3D` (`Library/RangeInternals.fss:1476-1477`, `:1512-1513`), and they and the other rank-2 and rank-3 range objects hold the dispatch, so `=`, `INTERSECTION` and `FORWARD_CMP` between two rank-2 or rank-3 ranges at `Range`'s type run the ranges' own declarations, and `m[:] := n` between two arrays of one shape assigns. Left out: a declaration with static parameters of its own, a parametric operator, and a domain that names a static parameter other than the type's own. A generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call reaches the object at the trait's type, whatever the order of the object's `extends` clause, so that case is no matter of the supertrait's place (R-1464, `compiler_tests/XXXGenericMethodNarrowedBySubtrait`). Tests: `compiler_tests/OverloadThroughLaterSupertrait`, `compiler_tests/OverloadThroughLaterSupertraitGeneric`, `one_library_tests/OneLibraryRunMatrixBoundsEquality`, each red on the base. Detail: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row" and "2. The tests"; the cause as traced before the fix: `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

Now:

- F-490 **A compiled class dispatches among a method's inherited overloads where a more specific one comes through a supertrait not its first, whether the type is generic or not.** Compiled path, both libraries, functional and dotted methods. A trait's or object's class still extends the class of its first supertrait only, and `dumpOverloadedMethodChaining` writes a dispatch method for each name that the type declares and for each inherited name that `CodeGen.laterSupertraitOverloadNames` finds (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1771`, `:1954-1958`): two declarations whose `self` parameter is at the same position, one whose domain lies strictly below the other's at the type's instance, that do not both come through the first supertrait; a domain that names the type's own static parameters is compared with them in scope. So where a trait's more specific overload, at another parameter type, comes through a later supertrait, the object's class holds the dispatch, and a call that reaches it at the wider declaration's method runs the narrower body, as walk does; the order of an `extends` clause does not decide which overload runs, outside the cases left out below. A narrowing at the same parameter types is bridged (F-455, the bridges of a later supertrait). In the one library, `CompactFullRange2D` and `CompactFullRange3D` list `CompactFullRange` before `FullRange2D` and `FullRange3D` (`Library/RangeInternals.fss:1476-1477`, `:1512-1513`), and they and the other rank-2 and rank-3 range objects hold the dispatch, so `=`, `INTERSECTION` and `FORWARD_CMP` between two rank-2 or rank-3 ranges at `Range`'s type run the ranges' own declarations, and `m[:] := n` between two arrays of one shape assigns. Left out: a declaration with static parameters of its own, a parametric operator, and a domain that names a static parameter other than the type's own. A generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call reaches the object at the trait's type, whatever the order of the object's `extends` clause, so that case is no matter of the supertrait's place (R-1464, `compiler_tests/XXXGenericMethodNarrowedBySubtrait`). Tests: `compiler_tests/OverloadThroughLaterSupertrait`, `compiler_tests/OverloadThroughLaterSupertraitGeneric`, `one_library_tests/OneLibraryRunMatrixBoundsEquality`, each red on the base. Detail: `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row" and "2. The tests"; the cause as traced before the fix: `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: CodeGen.java:1763 -> :1771; CodeGen.java:1946-1950 -> :1954-1958

Report sections that the entry cites: [S80] `compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md`, "1. What changed and why, row by row"; [S89] `compile-ladder/plan-41/probes/r1435/REPORT.md`, "3. The cause, traced".

## F-492, changed

- Size: at the base 1783 characters; at the landing 1783 characters; now 1783 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-492 **Under `FORTRESS_LIBRARY=one`, the compiled checker's walks of an api leave its `grammar` declarations to their expansions.** The three walks that entered them, `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder, which runs where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder`, each leave a `GrammarDecl` as it is (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:70`, `:486`; `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2559`), as the disambiguator does (`ExprDisambiguator.scala:321`); a template is checked where it expands. So a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, a template that names the program's function, as R-291's `(userDouble(a))`, and a typed function expression in a template, R-1202's, compile, and the APL program links (F-491, microGPT's programs compiled). Limits: the generated Scala `Walker` still rebuilds a template gap of a concrete class from its null fields: a `TemplateGapId` has null `apiName` and `text`, and the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`), so a walk that enters a grammar declaration crashes; none of the checker's walks enters one. Without the selector, R-288 stops a grammar first. Test: `one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; the crash as traced before the fix, `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

Now:

- F-492 **Under `FORTRESS_LIBRARY=one`, the compiled checker's walks of an api leave its `grammar` declarations to their expansions.** The three walks that entered them, `TypeWellFormedChecker.walk`, its `parameterTypeSpans` finder, which runs where the api writes a numeral type, and `assertAfterTypeChecking`'s `outFinder`, each leave a `GrammarDecl` as it is (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:71`, `:477`; `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2594`), as the disambiguator does (`ExprDisambiguator.scala:323`); a template is checked where it expands. So a program that imports a grammar api with an `Id` gap, as `fn i => b` for `i:Id`, a template that names the program's function, as R-291's `(userDouble(a))`, and a typed function expression in a template, R-1202's, compile, and the APL program links (F-491, microGPT's programs compiled). Limits: the generated Scala `Walker` still rebuilds a template gap of a concrete class from its null fields: a `TemplateGapId` has null `apiName` and `text`, and the `Walker` reaches it through its parameter's `SParam` case, matches it as `SId` and rebuilds it as `new Id(info, null, null)`, which throws (`scala_src/nodes/FortressAst.scala:643`), so a walk that enters a grammar declaration crashes; none of the checker's walks enters one. Without the selector, R-288 stops a grammar first. Test: `one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'. Detail: `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; the crash as traced before the fix, `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: TypeWellFormedChecker.scala:70 -> :71; TypeWellFormedChecker.scala:486 -> :477; STypesUtil.scala:2559 -> :2594; ExprDisambiguator.scala:321 -> :323

Report sections that the entry cites: [S90] `compile-ladder/rung-grammar-templates-compiled/REPORT.md`, "1. What changed and why"; [S91] `compile-ladder/plan-41/probes/apl-compiled/REPORT.md`, "2. Wall 1: R-1063".

## F-496, changed

- Size: at the base 1197 characters; at the landing 1781 characters; now 1781 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-496 **Most compiled tests that run against the compiler's prelude pass under the one library as written: 38 of 40 drawn at random from `compiler_tests/`.** Each ran with `FORTRESS_LIBRARY=one`, judged by its own `.test` verdict, drawn from the 633 tests not marked `XXX` whose first program does not import `CompilerSystem`; two of the 38 pass only after their compiling sibling has run, as in the suite. The two that fail: `Compiled90`, whose third program imports `CompilerSystem` (F-293), and `ExportVarRungX`, refused at name binding by R-343's collision of an exported variable with the library's `shared`, which walk meets too. So a count of the names that only the prelude declares does not find every test that the one library breaks. Limits: a sample of 40, a 95 % interval of about 83 to 99 % passing; on `eaf3b4ebc5`, before climb batch 40b; the `XXX` tests, `other_compiler_tests/` and `library_tests/` were not run. Evidence: observed once, `compile-ladder/plan-41/probes/prelude-harvest/run-sample.sh`, with three controls that fail under the selection. Detail: `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "3.2 40 compiled tests under the one library, as written".

Now:

- F-496 **Most compiled tests that run against the compiler's prelude pass under the one library as written: 38 of 40 drawn at random from `compiler_tests/`.** Each ran with `FORTRESS_LIBRARY=one`, judged by its own `.test` verdict, drawn from the 633 tests not marked `XXX` whose first program does not import `CompilerSystem`; two of the 38 pass only after their compiling sibling has run, as in the suite. The two that fail: `Compiled90`, whose third program imports `CompilerSystem` (F-293), and `ExportVarRungX`, refused at name binding by R-343's collision of an exported variable with the library's `shared`, which walk meets too. So a count of the names that only the prelude declares does not find every test that the one library breaks. Limits: a sample of 40, a 95 % interval of about 83 to 99 % passing; on `eaf3b4ebc5`, before climb batch 40b; the `XXX` tests, `other_compiler_tests/` and `library_tests/` were not run (26 and 3 of those two folders' test files run in `one_library_tests/` since climb batch 42's run 2, F-566). 15 of the 40 moved into `one_library_tests/` in climb batch 42's run 2 (`CoercionTieCovered`, `Compiled11`, `Compiled12.invariantInference`, `Compiled13`, `Compiled15`, `Compiled5.ax.A`, `Compiled6.ac`, `Compiled9.CompiledCoercions`, `ExclusionSelfTypeScalarRight`, `ExpectedTypeChoiceWrittenRungT`, `ExportAbstractMemberDefined`, `InferCallArgumentOverloaded`, `InferO2Pos`, `InferResultOnlyCoerced`, `Overriding`); the probe's `run-sample.sh` reads them at their old place. Evidence: observed once, `compile-ladder/plan-41/probes/prelude-harvest/run-sample.sh`, with three controls that fail under the selection. Detail: `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "3.2 40 compiled tests under the one library, as written".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/REPORT.md`, "What changed, and why" · by climb batch 42b gather: rung M1's record.md, 'For FACTS': the sentence that the move dates (cites [S92])
- Written by the gather: 2026-12-19 14:44Z · rewritten · from `explorations/compile-ladder/rung-tests-move-other/REPORT.md`, "What changed, and why" · by climb batch 42b gather: rung M2's record.md, 'For the landing' (cites [S10])

Report sections that the entry cites: [S93] `compile-ladder/plan-41/probes/prelude-harvest/REPORT.md`, "3.2 40 compiled tests under the one library, as written".

## F-507, changed

- Size: at the base 1821 characters; at the landing 1854 characters; now 1854 characters, over 600.
- Section now: "Execution model".

At the base:

- F-507 **Compiled, a group's later arm is made a task only where it may fork; elsewhere it runs in line under a stand-in in its task's place in the pedigree.** `CodeGen.genParallelExprs` asks `BaseTask.armInLine()` at the group's start for each arm after the first that holds no `try`, `label` or `atomic`; where `forkIfProfitable` would not fork, always at one thread, it takes the arm's pedigree value there and makes no task, and runs the arm at its join under the worker's reusable `BaseTask.ArmInLine`, which takes the parent, transaction, depth, magic number and that value, and gives the task trace the arm's task class's name. The arm's code is compiled twice, and a later arm nested inside d - 1 later arms 2^d times, with a new task class for each copy of its enclosing arm (R-1475); each numeral place in it is one place, read by every copy (`CodeGen.placeOf`). Draws, every value and the task trace equal those of the arm made a task, but for a nested later arm at one thread, whose trace names its copy's task class (`$task@2` where the arm made a task names `$task@1`). Tests: `compiler/codegen/ArmInLineJUTest`, `compiler_tests/ArmInLineNumeralOnceCompiled`, `ArmInLinePedigreeCompiled`, `DrandomScheduleFreeCompiled`. The choice a later worker would get wrong: a lazy task must take its pedigree value where the task would have been made, at the group's start, since a value taken at the join gives other draws, and the trace's chain (`runtime.printTaskTrace`, which reads `BaseTask.parent`) must still name the task's class. Detail: `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why"; the nested later arm, `compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md`, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm".

Now:

- F-507 **Compiled, a group's later arm is made a task only where it may fork; elsewhere it runs in line under a stand-in in its task's place in the pedigree.** `CodeGen.genParallelExprs` asks `BaseTask.armInLine()` at the group's start for each arm after the first that holds no `try`, `label` or `atomic`; where `forkIfProfitable` would not fork, always at one thread, it takes the arm's pedigree value there and makes no task, and runs the arm at its join under the worker's reusable `BaseTask.ArmInLine`, which takes the parent, transaction, depth, magic number and that value, and gives the task trace the arm's task class's name. The arm's code is compiled twice, and a later arm nested inside d - 1 later arms 2^d times, with a new task class for each copy of its enclosing arm (R-1475); each numeral place in it is one place, read by every copy (`CodeGen.placeOf`). Draws, every value and the task trace equal those of the arm made a task, but for a nested later arm at one thread, whose trace names its copy's task class (`$task@2` where the arm made a task names `$task@1`). Tests: `compiler/codegen/ArmInLineJUTest`, `compiler_tests/ArmInLineNumeralOnceCompiled`, `one_library_tests/ArmInLinePedigreeCompiled`, `compiler_tests/DrandomScheduleFreeCompiled`. The choice a later worker would get wrong: a lazy task must take its pedigree value where the task would have been made, at the group's start, since a value taken at the join gives other draws, and the trace's chain (`runtime.printTaskTrace`, which reads `BaseTask.parent`) must still name the task's class. Detail: `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why"; the nested later arm, `compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md`, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md` · by climb batch 42b gather: rung M1's move: each moved test named with one_library_tests/, an unmoved name after it with compiler_tests/ (M1's skeptic's leftForGather, record.md 'For FACTS') (cites [S1])

Report sections that the entry cites: [S94] `compile-ladder/rung-compiled-arms-in-line/REPORT.md`, "What changed and why"; [S95] `compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md`, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm".

## F-512, changed

- Size: at the base 1393 characters; at the landing 1393 characters; now 1393 characters, over 600.
- Section now: "Execution model".

At the base:

- F-512 **In microGPT's compiled step every call of the library's bounds check `offset` comes from a subscript in the programs' vocabularies; the library's matrix product reads by `get` and makes none.** `Matrix.mul`'s leaf and the library's element-wise closures read by the 0-based `get`, which checks nothing (`Library/FortressLibrary.fss:2417`, the team's "0-based non-bounds-checked indexing"), so a read of the product makes one check, the JVM's range check of the store, and a subscript `a[i]` or `m[i,j]`, which runs `get(offset(i))` (`:2405`), makes two. A step makes 114,489 calls in C5, over 99 % at lines of `explorations/run-c5/fable/lib/ArrayAlgebra.fss`, and 39,785 in C4, at lines of `explorations/run-c4/src/FlatArrays.fss`, against the product's 438,384 and 496,752 reads (F-499); about 67,600 of C5's calls and 7,200 of C4's are of the rank-2 `offset`. Under slice 3's Java product (F-500) C5 makes 104,169. Limits: counted on the scratch floor F1 (F-497), one pair of runs a program; the sites from one call in 97, sampled. The counter is a measuring device, not a way to build: a scratch class-loader hook that counts the calls of the library's `offset` and changes no value (`perf-probes/sized-bounds/sized-kernels.patch`, `sites.py`). Evidence: measured, two runs of different step counts differenced. Detail: `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

Now:

- F-512 **In microGPT's compiled step every call of the library's bounds check `offset` comes from a subscript in the programs' vocabularies; the library's matrix product reads by `get` and makes none.** `Matrix.mul`'s leaf and the library's element-wise closures read by the 0-based `get`, which checks nothing (`Library/FortressLibrary.fss:2462`, the team's "0-based non-bounds-checked indexing"), so a read of the product makes one check, the JVM's range check of the store, and a subscript `a[i]` or `m[i,j]`, which runs `get(offset(i))` (`:2450`), makes two. A step makes 114,489 calls in C5, over 99 % at lines of `explorations/run-c5/fable/lib/ArrayAlgebra.fss`, and 39,785 in C4, at lines of `explorations/run-c4/src/FlatArrays.fss`, against the product's 438,384 and 496,752 reads (F-499); about 67,600 of C5's calls and 7,200 of C4's are of the rank-2 `offset`. Under slice 3's Java product (F-500) C5 makes 104,169. Limits: counted on the scratch floor F1 (F-497), one pair of runs a program; the sites from one call in 97, sampled. The counter is a measuring device, not a way to build: a scratch class-loader hook that counts the calls of the library's `offset` and changes no value (`perf-probes/sized-bounds/sized-kernels.patch`, `sites.py`). Evidence: measured, two runs of different step counts differenced. Detail: `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fss:2417 -> :2462; FortressLibrary.fss:2405 -> :2450

Report sections that the entry cites: [S96] `perf-probes/sized-bounds/REPORT.md`, "Where `offset` runs".

## F-513, changed

- Size: at the base 2738 characters; at the landing 2738 characters; now 2738 characters, over 600.
- Section now: "Execution model".

At the base:

- F-513 **On the compiled path C2 inlines the library's `offset` at every compiled subscript of microGPT's C5, and the rank-2 check costs by the size and the depth that it brings into the compile, not by its own instructions.** Each comparison of the chain `0 <= c < s` is a call of the library's operator on two `ZZ32` boxes that answers a `Boolean` box, and `ZZ32`'s `<=` is `NOT (b < self)` (`Library/FortressLibrary.fss:880-884`), so one chain is five Boolean-valued calls, each Boolean made by `FBoolean.make` through a method handle (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java:20-22`). Under one inlined rank-2 `offset`, C2 inlines 358 calls with the test and 76 without. At `ArrayAlgebra.fss:61`, C5's block product, whose closure makes 43 % of the step's calls of `offset`, the two checks push the compile past C2's node cutoff, so the store's `get`, the arithmetic, the transaction test and the index tuple stay calls, and the closure is too large to inline into its loop. At every rank-2 site the two `<=` Booleans are made 20 frames down, past the inlining depth (F-302), and escape. So C5 on slice 3's Java product allocates 19.4 MB a step with the test and 14.7 MB without. Removing the test's lines (O) is not an upper bound on the check's cost: without them line 61's closure is inlined into its loop, whose compile then meets the cutoff in turn, and plain `<` tests (F-514) took 0.29 to 0.31 ms more off C5's step than O on that floor, 6 of 7 rounds. O took 0.98 ms (17 %) off C5's step on the Java product in one boot and 0.58 ms (10 %) in another, every round in each, and 1.27 ms (18 %) on slice H's leaf; C4's step moved within the spread. A figure per call, such as about 15 ns, divides the step's difference by the calls; the cost is not spread over them. Limits: the inlining evidence is C5's alone, one run a variant, on the Java product and on slice H's leaf with plain access and `int` counters, JDK 25.0.5; the cutoff (`NodeCountInliningCutoff`, not settable in this product JDK) and its value are HotSpot's source's; the time of the cutoff and of the escaped Booleans is not separated (inferred). Evidence: measured on the scratch floor F1 (F-497): `-XX:+LogCompilation` read by `lcsum.py` and `lctree.py`, JFR's allocation samples by `jfralloc.py`, paired timings in 7 rounds at one thread, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, boots 2026-12-12 02:08:46 (the sized-bounds probe) and 14:25:05 (the offset-cost probe), so the two boots' timings are not set beside each other. Detail: `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind" and "4. The numbers"; `perf-probes/sized-bounds/REPORT.md`, "The numbers".

Now:

- F-513 **On the compiled path C2 inlines the library's `offset` at every compiled subscript of microGPT's C5, and the rank-2 check costs by the size and the depth that it brings into the compile, not by its own instructions.** Each comparison of the chain `0 <= c < s` is a call of the library's operator on two `ZZ32` boxes that answers a `Boolean` box, and `ZZ32`'s `<=` is `NOT (b < self)` (`Library/FortressLibrary.fss:885-889`), so one chain is five Boolean-valued calls, each Boolean made by `FBoolean.make` through a method handle (`ProjectFortress/src-one/com/sun/fortress/compiler/runtimeValues/FBoolean.java:20-22`). Under one inlined rank-2 `offset`, C2 inlines 358 calls with the test and 76 without. At `ArrayAlgebra.fss:61`, C5's block product, whose closure makes 43 % of the step's calls of `offset`, the two checks push the compile past C2's node cutoff, so the store's `get`, the arithmetic, the transaction test and the index tuple stay calls, and the closure is too large to inline into its loop. At every rank-2 site the two `<=` Booleans are made 20 frames down, past the inlining depth (F-302), and escape. So C5 on slice 3's Java product allocates 19.4 MB a step with the test and 14.7 MB without. Removing the test's lines (O) is not an upper bound on the check's cost: without them line 61's closure is inlined into its loop, whose compile then meets the cutoff in turn, and plain `<` tests (F-514) took 0.29 to 0.31 ms more off C5's step than O on that floor, 6 of 7 rounds. O took 0.98 ms (17 %) off C5's step on the Java product in one boot and 0.58 ms (10 %) in another, every round in each, and 1.27 ms (18 %) on slice H's leaf; C4's step moved within the spread. A figure per call, such as about 15 ns, divides the step's difference by the calls; the cost is not spread over them. Limits: the inlining evidence is C5's alone, one run a variant, on the Java product and on slice H's leaf with plain access and `int` counters, JDK 25.0.5; the cutoff (`NodeCountInliningCutoff`, not settable in this product JDK) and its value are HotSpot's source's; the time of the cutoff and of the escaped Booleans is not separated (inferred). Evidence: measured on the scratch floor F1 (F-497): `-XX:+LogCompilation` read by `lcsum.py` and `lctree.py`, JFR's allocation samples by `jfralloc.py`, paired timings in 7 rounds at one thread, on 4 CPUs (Xeon @ 2.30 GHz, family 6, model 173), JDK 25.0.5, boots 2026-12-12 02:08:46 (the sized-bounds probe) and 14:25:05 (the offset-cost probe), so the two boots' timings are not set beside each other. Detail: `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind" and "4. The numbers"; `perf-probes/sized-bounds/REPORT.md`, "The numbers".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fss:880-884 -> :885-889

Report sections that the entry cites: [S97] `perf-probes/offset-cost/REPORT.md`, "2. Why the rank-2 check costs: the evidence, by kind"; [S98] `perf-probes/sized-bounds/REPORT.md`, "The numbers".

## F-521, changed

- Size: at the base 3403 characters; at the landing 3588 characters; now 3588 characters, over 600.
- Section now: "Execution model".

At the base:

- F-521 **The compiled path writes every class at class-file version 69, and computes each stack-map frame from a registry of class headers that loads no class; no class falls back to the old verifier.** The version is the one constant `JVM_BYTECODE_VERSION = Opcodes.V25` (`runtimeSystem/InstantiatingClassloader.java:78`), which the code generator's and the class loader's writers read. The one answer to a join is `FortressClassWriter.getCommonSuperClass` (`compiler/codegen/ManglingClassWriter.java:269-288`): ASM's rule over headers read from the class under construction, every class that a Fortress class writer in the same JVM has begun, the class's file (the jar being written, the bytecode cache's jar of its component, the class path), or, for a stamped name, its template's header put through the loader's `Instantiater`; a name that none holds answers `java/lang/Object`. At compile, each class of a jar is held until the jar closes, and its frames are computed again then. From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`, where at 51 and 52 the same classes load; so each numeral place's field is written in `<clinit>` alone (F-347, a numeral place's one value). The native wrappers take the version of the class that they wrap (F-525). A frame that the verifier refuses is a `VerifyError` at load: at 69 there is no fallback, and JDK 25 has no option that turns the fallback off (`java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option 'FailOverToOldVerifier'"). A raise past 71 also needs the loader's ASM replaced (R-1483). Limits: a join with an arrow, tuple or union class that the loader makes and that no writer has begun answers `Object` (the probe's fixed rules for them, F-537, are not in the code); `testSystem`, `testSpecData` and the CC64 stress programs were not run on it, so the stamped counts of F-354 and F-537 are not measured on this code. The choice a later worker would get wrong: a new writer of the compiled path that computes frames must be a `ManglingClassWriter` or a `CodeGenClassWriter`, never a plain ASM `ClassWriter` with `COMPUTE_FRAMES`, whose answer loads both classes; a value that a method other than `<clinit>` fills cannot go in a `static final` field. The change names no library code and gives every program the same effect. Evidence: `StackMapJoinJUTest` (red on the base, green on the patch); on the patch's code, `testFast`'s five tracks with 0 failures, 72 of 72 atomic runs, step 7's 408 of 408, microGPT's 3 compiled quick checks, 0 "Fail over" lines in 1,787 JVMs' verifier logs, and two cold compiles of the one library's fourteen jars (3,321 entries) and of the prelude's five (583) equal; observed at `059a990bb5` plus the patch, whose implementation is `cc98657cc4`'s, on JDK 25.0.5.1; the `static final` boundary observed in the frames probe's runs at `059a990bb5` on JDK 25.0.5.1, on two compiled tests at 51, 52 and 53 and two library tests at 53; the option's refusal by a command run on JDK 25.0.5.1. Detail: `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why"; `perf-probes/frames-probe/REPORT.md`, "The patch, finished"; the version boundary, `perf-probes/frames-probe/raise-69/REPORT.md`, "4. The version boundary: 51 and 52 pass, 53 fails"; the option, `reviews/verifier-class-version-dossier-2026-12-14.md`, "3.2 The mechanics".

Now:

- F-521 **The compiled path writes every class at class-file version 69, and computes each stack-map frame from a registry of class headers that loads no class; no class falls back to the old verifier.** The version is the one constant `JVM_BYTECODE_VERSION = Opcodes.V25` (`runtimeSystem/InstantiatingClassloader.java:78`), which the code generator's and the class loader's writers read. The one answer to a join is `FortressClassWriter.getCommonSuperClass` (`compiler/codegen/ManglingClassWriter.java:269-288`): ASM's rule over headers read from the class under construction, every class that a Fortress class writer in the same JVM has begun, the class's file (the jar being written, the bytecode cache's jar of its component, the class path), or, for a stamped name, its template's header put through the loader's `Instantiater`; a name that none holds answers `java/lang/Object`. At compile, each class of a jar is held until the jar closes, and its frames are computed again then. From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`, where at 51 and 52 the same classes load; so each numeral place's field is written in `<clinit>` alone (F-347, a numeral place's one value). The native wrappers take the version of the class that they wrap (F-525). A frame that the verifier refuses is a `VerifyError` at load: at 69 there is no fallback, and JDK 25 has no option that turns the fallback off (`java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option 'FailOverToOldVerifier'"). A raise past 71 also needs the loader's ASM replaced (R-1483). Limits: a join with an arrow, tuple or union class that the loader makes and that no writer has begun answers `Object` (the probe's fixed rules for them, F-537, are not in the code); `testSystem` and `testSpecData` were not run on it; the CC64 stress programs and the three quick checks were, at `2350a5d511` and at rung K1's `dd28658a3a`, with no "Fail over" line and no `VerifyError`, `CC64MandelbrotStored` stamping 887 classes (`compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle"). The choice a later worker would get wrong: a new writer of the compiled path that computes frames must be a `ManglingClassWriter` or a `CodeGenClassWriter`, never a plain ASM `ClassWriter` with `COMPUTE_FRAMES`, whose answer loads both classes; a value that a method other than `<clinit>` fills cannot go in a `static final` field. The change names no library code and gives every program the same effect. Evidence: `StackMapJoinJUTest` (red on the base, green on the patch); on the patch's code, `testFast`'s five tracks with 0 failures, 72 of 72 atomic runs, step 7's 408 of 408, microGPT's 3 compiled quick checks, 0 "Fail over" lines in 1,787 JVMs' verifier logs, and two cold compiles of the one library's fourteen jars (3,321 entries) and of the prelude's five (583) equal; observed at `059a990bb5` plus the patch, whose implementation is `cc98657cc4`'s, on JDK 25.0.5.1; the `static final` boundary observed in the frames probe's runs at `059a990bb5` on JDK 25.0.5.1, on two compiled tests at 51, 52 and 53 and two library tests at 53; the option's refusal by a command run on JDK 25.0.5.1. Detail: `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why"; `perf-probes/frames-probe/REPORT.md`, "The patch, finished"; the version boundary, `perf-probes/frames-probe/raise-69/REPORT.md`, "4. The version boundary: 51 and 52 pass, 53 fails"; the option, `reviews/verifier-class-version-dossier-2026-12-14.md`, "3.2 The mechanics".

History blocks of the range:

- Written by the gather: 2026-12-19 14:37Z · rewritten · from `explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle" · by climb batch 42b gather: rung K1's record.md, 'For FACTS' (cites [S34])

Report sections that the entry cites: [S34] `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "3. The byte oracle"; [S99] `compile-ladder/rung-compiled-frames-registry-69/REPORT.md`, "What changed and why"; [S100] `perf-probes/frames-probe/REPORT.md`, "The patch, finished"; [S101] `perf-probes/frames-probe/raise-69/REPORT.md`, "4. The version boundary: 51 and 52 pass, 53 fails"; [S102] `reviews/verifier-class-version-dossier-2026-12-14.md`, "3.2 The mechanics".

## F-522, changed

- Size: at the base 2486 characters; at the landing 3169 characters; now 3169 characters, over 600.
- Section now: "The checker and the one library".

At the base:

- F-522 **Under the one library, 1,485 of the compiler prelude's 2,463 compiled JUnit tests pass as run, and 2,225 (90.3 %) without R-1299's cascade; the tests' move onto it is about 6 to 8 mechanical rungs.** The compiler, othercompiler and library tracks (2,114, 263 and 86 tests), run as `testFast` runs them but with `FORTRESS_LIBRARY=one`, fail 911, 35 and 32. 740 of the 911 are R-1299's one cascade: after `Compiled2`'s link fails on `StringVector` (`Library/CompilerSystem.fsi:15`), every later link in the JVM fails with 'FortressBuiltin.StringVector is undefined'; rerun outside it, 440 of the 552 affected programs pass. The 238 failures left are in 144 programs, by class (programs/tests): R-348's reversed operators 5/13; other prelude-only names or declarations 27/55; pinned diagnostics whose text changes 8/8; `XXX` tests whose pinned failure is gone 27/27; `CompilerSystem` importers (F-293) 22/34; the prelude's own files 6/7; the prelude-only types `JavaString`, `ZZ32Vector` and `StringVector` 33/76; value differences 12/12, 10 of them R-76's spaced juxtaposition; real gaps 4/6, R-343, R-1000, R-661 and R-701. Of step 7's 110 prelude-only programs, 107 pass under the one library as written; the 3 failures are real gaps, R-1277, R-747 and R-1482. So the move is about 6 to 8 mechanical rungs, 13 to 15 with the seven real gaps fixed first. F-496's 38 of 40, each run alone, agrees with the 90.3 %. P-38's respelling list stands: R-348's operators fail 5 programs (13 tests), and `XXXShiftDeclRungI`'s expected failure is gone. By grep, beyond the runs: 75 programs of the corpora name a prelude-only spelling, and R-348's count is 11 programs, 7 of them run, not the "at least 48" of `coordinator/library-route-judgement.md:37`. Limits: one run at `FORTRESS_THREADS=4`; a program that passed in the whole track was not rerun; the `XXX` tests whose failure is gone were not run as positive tests; the rungs are an estimate from the counts. Evidence: full runs of the three tracks (`track.sh`, then `junit-list.sh` and `single.sh` outside the cascade) and of step 7's list (`suite-compiled/run.sh`) on a worktree of `b8fccfd90d`; `nproc` 4, Intel Xeon @ 2.30GHz, family 6, model 173, boot 2026-12-14 07:04:07, OpenJDK 25.0.5.1. Detail: `perf-probes/switchover-inventory/probe-x/REPORT.md`, "2. The failures, class by class" and "3. The move, sized"; the grep, `perf-probes/switchover-inventory/REPORT.md`, "2. The compiled tests' exposure to the prelude, by grep".

Now:

- F-522 **Under the one library, 1,485 of the compiler prelude's 2,463 compiled JUnit tests pass as run, and 2,225 (90.3 %) without R-1299's cascade; the tests' move onto it is about 6 to 8 mechanical rungs.** The compiler, othercompiler and library tracks (2,114, 263 and 86 tests), run as `testFast` runs them but with `FORTRESS_LIBRARY=one`, fail 911, 35 and 32; since climb batch 42's run 2, 169 of `compiler_tests/`' test files, 463 JUnit tests, run in `one_library_tests/` (F-565), and 26 of `other_compiler_tests/`' and 3 of `library_tests/`' test files, so that the othercompiler and library tracks hold 105 and 69 JUnit tests (F-566, the library track's two fewer by `ComparisonTest1`'s move, F-567). 740 of the 911 are R-1299's one cascade: after `Compiled2`'s link fails on `StringVector` (`Library/CompilerSystem.fsi:15`), every later link in the JVM fails with 'FortressBuiltin.StringVector is undefined'; rerun outside it, 440 of the 552 affected programs pass. The 238 failures left are in 144 programs, by class (programs/tests): R-348's reversed operators 5/13; other prelude-only names or declarations 27/55, among them `ComparisonTest1`'s link and run for `SQCAP` on `Comparison`, which since climb batch 42's run 2 stands in `one_library_tests/` and is no test of the prelude's tracks (F-567), the class 26/53 without it; pinned diagnostics whose text changes 8/8; `XXX` tests whose pinned failure is gone 27/27; `CompilerSystem` importers (F-293) 22/34; the prelude's own files 6/7; the prelude-only types `JavaString`, `ZZ32Vector` and `StringVector` 33/76; value differences 12/12, 10 of them R-76's spaced juxtaposition; real gaps 4/6, R-343, R-1000, R-661 and R-701. Of step 7's 110 prelude-only programs, 107 pass under the one library as written, and since climb batch 42's run 2 step 7's list runs them there, 433 programs under the one library and 3 under the prelude; the 3 failures are real gaps, R-1277, R-747 and R-1482. So the move is about 6 to 8 mechanical rungs, 13 to 15 with the seven real gaps fixed first. F-496's 38 of 40, each run alone, agrees with the 90.3 %. P-38's respelling list stands: R-348's operators fail 5 programs (13 tests), and `XXXShiftDeclRungI`'s expected failure is gone. By grep, beyond the runs: 75 programs of the corpora name a prelude-only spelling, and R-348's count is 11 programs, 7 of them run, not the "at least 48" of `coordinator/library-route-judgement.md:37`. Limits: one run at `FORTRESS_THREADS=4`; a program that passed in the whole track was not rerun; the `XXX` tests whose failure is gone were not run as positive tests; the rungs are an estimate from the counts. Evidence: full runs of the three tracks (`track.sh`, then `junit-list.sh` and `single.sh` outside the cascade) and of step 7's list (`suite-compiled/run.sh`) on a worktree of `b8fccfd90d`; `nproc` 4, Intel Xeon @ 2.30GHz, family 6, model 173, boot 2026-12-14 07:04:07, OpenJDK 25.0.5.1. Detail: `perf-probes/switchover-inventory/probe-x/REPORT.md`, "2. The failures, class by class" and "3. The move, sized"; the grep, `perf-probes/switchover-inventory/REPORT.md`, "2. The compiled tests' exposure to the prelude, by grep".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · rewritten · from `explorations/compile-ladder/rung-tests-move-compiler/REPORT.md`, "What changed, and why" · by climb batch 42b gather: rung M1's record.md, 'For FACTS': the sentence that the move dates (cites [S92])
- Written by the gather: 2026-12-19 14:44Z · rewritten · from `explorations/compile-ladder/rung-tests-move-other/REPORT.md`, "What changed, and why" · by climb batch 42b gather: rung M2's record.md, 'For the landing' (cites [S10])
- Written by the gather: 2026-12-19 14:46Z · rewritten · from `explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md`, "Sentences made false" · by climb batch 42b gather: rung S's record.md, 'Sentences made false': the class count that ComparisonTest1's move dates (cites [S103])
- Written by review: 2026-12-19 16:27Z · rewritten · by review: climb batch 42b's merged-diff review: the library track's count on the merged tree, 69 (F-566)

Report sections that the entry cites: [S104] `perf-probes/switchover-inventory/probe-x/REPORT.md`, "2. The failures, class by class"; [S105] `perf-probes/switchover-inventory/REPORT.md`, "2. The compiled tests' exposure to the prelude, by grep".

## F-523, changed

- Size: at the base 1882 characters; at the landing 1882 characters; now 1882 characters, over 600.
- Section now: "The specification and the repository's lineage".

At the base:

- F-523 **The specification's "a program must not read values that were never written" has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty.** The sentence is in the memory model's principles, whose subject is a program that breaks the memory model, and goes on "When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). The arrays chapter says "The programmer must also assure that an element is initialized before it is first read", with the footnote "The present implementation signals a fatal error in case of duplicate initialization, or if an uninitialized element is read" (`advanced/parallelism-locality/arrays-distributed.tex:71`): it calls the raise the implementation of its day and requires no check; `init`'s comment in `Library/FortressLibrary.fsi:1573-1577` repeats it. These arrays texts first appear in 1.0 of 2008-03-31. The specification gives no type a default or zero value. Today's raise on both paths is an error that no `catch` takes; whether such a read raises at all is the curator's to decide (R-1478). The choice a later worker would get wrong: dating the sentence by the repository's LaTeX, whose first commit (`0f49d86983`, 2009-11-06) is an import, or reading the specification as requiring a check of every read. Evidence: read, in the `pdftotext -layout` text of `Specification-history/fortress.1.0alpha.pdf` (lines 7017-7019), `fortress.1.0beta.pdf` (7462-7464) and `Specification-1.0-frozen/fortress.1.0.pdf` (4685-4687; the arrays texts at 5337-5344 and 6324-6326), and in `Specification-1.0-frozen/basic/memory-model.tex:42`; the authors of the chapters are not recorded. Detail: `reviews/uninit-read-peers-2026-12-14.md`, sections 3 and 7.

Now:

- F-523 **The specification's "a program must not read values that were never written" has stood unchanged from the 1.0 alpha of 2006-09-19 through the Working Draft of 2011, while its arrays chapter makes the initialisation of an element before its first read the programmer's duty.** The sentence is in the memory model's principles, whose subject is a program that breaks the memory model, and goes on "When a program fails, it must fail gracefully by throwing an exception" (`Specification/basic/memory-model.tex:41-43`). The arrays chapter says "The programmer must also assure that an element is initialized before it is first read", with the footnote "The present implementation signals a fatal error in case of duplicate initialization, or if an uninitialized element is read" (`advanced/parallelism-locality/arrays-distributed.tex:71`): it calls the raise the implementation of its day and requires no check; `init`'s comment in `Library/FortressLibrary.fsi:1598-1602` repeats it. These arrays texts first appear in 1.0 of 2008-03-31. The specification gives no type a default or zero value. Today's raise on both paths is an error that no `catch` takes; whether such a read raises at all is the curator's to decide (R-1478). The choice a later worker would get wrong: dating the sentence by the repository's LaTeX, whose first commit (`0f49d86983`, 2009-11-06) is an import, or reading the specification as requiring a check of every read. Evidence: read, in the `pdftotext -layout` text of `Specification-history/fortress.1.0alpha.pdf` (lines 7017-7019), `fortress.1.0beta.pdf` (7462-7464) and `Specification-1.0-frozen/fortress.1.0.pdf` (4685-4687; the arrays texts at 5337-5344 and 6324-6326), and in `Specification-1.0-frozen/basic/memory-model.tex:42`; the authors of the chapters are not recorded. Detail: `reviews/uninit-read-peers-2026-12-14.md`, sections 3 and 7.

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressLibrary.fsi:1573-1577 -> :1598-1602

## F-525, changed

- Size: at the base 1350 characters; at the landing 1350 characters; now 1350 characters, over 600.
- Section now: "Execution model".

At the base:

- F-525 **A native wrapper takes the class-file version of its helper class: `FortressMethodAdapter.visit` passes the helper class's own version through.** `FortressMethodAdapter.visit` (`compiler/nativeInterface/FortressMethodAdapter.java:234-239`) hands the input's `version` to the writer, not `JVM_BYTECODE_VERSION`, the version of the code generator and the class loader (F-521). So on JDK 25 the wrappers in `nativewrapper_cache/` are at 69, as the other compiled classes are, and a helper compiled by another JDK gives its wrapper that JDK's version. Limits: a `CodeGenClassWriter` computes the wrappers' frames (`compiler/nativeInterface/FortressMethodAdapter.java`, read in the code), as F-521 asks of every writer; of the one library's 17 wrappers in one run of `CC64MandelbrotStored`, 9 were verified by the type-checking verifier and none fell back; the others were not logged as loaded. Evidence: measured in one trial at `6c7b36080f` on the base build `b8fccfd90d` on JDK 25: the 16 wrappers of a cold prelude folder, the 17 of the one library's folder and the 19 of the base build's `nativewrapper_cache` are all version 69, and the JVM's verification log of `CC64MandelbrotStored` read; the pass-through read in the code. Detail: `reviews/compiler-architecture-review-2026-12-14.md`, "1.6 How a native binding becomes code: 5 places".

Now:

- F-525 **A native wrapper takes the class-file version of its helper class: `FortressMethodAdapter.visit` passes the helper class's own version through.** `FortressMethodAdapter.visit` (`compiler/nativeInterface/FortressMethodAdapter.java:235-240`) hands the input's `version` to the writer, not `JVM_BYTECODE_VERSION`, the version of the code generator and the class loader (F-521). So on JDK 25 the wrappers in `nativewrapper_cache/` are at 69, as the other compiled classes are, and a helper compiled by another JDK gives its wrapper that JDK's version. Limits: a `CodeGenClassWriter` computes the wrappers' frames (`compiler/nativeInterface/FortressMethodAdapter.java`, read in the code), as F-521 asks of every writer; of the one library's 17 wrappers in one run of `CC64MandelbrotStored`, 9 were verified by the type-checking verifier and none fell back; the others were not logged as loaded. Evidence: measured in one trial at `6c7b36080f` on the base build `b8fccfd90d` on JDK 25: the 16 wrappers of a cold prelude folder, the 17 of the one library's folder and the 19 of the base build's `nativewrapper_cache` are all version 69, and the JVM's verification log of `CC64MandelbrotStored` read; the pass-through read in the code. Detail: `reviews/compiler-architecture-review-2026-12-14.md`, "1.6 How a native binding becomes code: 5 places".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: FortressMethodAdapter.java:234-239 -> :235-240

Report sections that the entry cites: [S106] `reviews/compiler-architecture-review-2026-12-14.md`, "1.6 How a native binding becomes code: 5 places".

## F-556, changed

- Size: at the base 2241 characters; at the landing 2241 characters; now 2241 characters, over 600.
- Section now: "Execution model".

At the base:

- F-556 **A coercion that the desugarer lifts is a top-level function named `coerce✎T`, the word `coerce`, the desugarer's mark U+270E and its type's name, which no program can spell.** The prefix is `NamingCzar.LIFTED_COERCION_PREFIX`, `COERCION_NAME + Naming.GENERATED` (`compiler/NamingCzar.java:114`; the mark, `runtimeSystem/Naming.java:215`, which the desugarer's temporaries also carry, `nodes_util/DesugarerUtil.java:131-133`); `NodeUtil.isLiftedCoercion` takes a function for a lifted coercion by that prefix alone (`nodes_util/NodeUtil.java:1546-1550`), and the code generator (`compiler/codegen/CodeGen.java`, `numeralCoercionSiteDesc`, `isNumeralCoercionCall`, `numeralCoercionMethods`), the checker (`scala_src/typechecker/CoercionOracle.scala`, `numberUses`) and walk (`interpreter/evaluator/values/Coercions.java`) read the constant, and the compiled overloading check, which checks only the names that `IdentifierUtil.validId` admits, takes a name with the prefix as a checked name too (`scala_src/typechecker/OverloadingChecker.scala`, `isDeclaredName`), so a type's coercions are still checked as an overloading on both paths: `object K` with `coerce(s: S)` and `coerce(t: T)`, `S` and `T` unrelated, is refused, 'Invalid overloading of coerce✎K in component ...'. No identifier holds U+270E (`parser/Identifier.rats:42-44` over `parser/Unicode.rats`; `Specification/basic/lexical-structure.tex`, word characters), so a program's own function named `coerce_X` is a plain function on walk and on both compiled libraries, and converts nothing. The compiled method of a lifted coercion and the fold's method carry the mark too: `coerce✎ZZ(FZZ32)`, `coerce✎ZZ№natural(FZZ, FZZ, FZZ)` in the prelude's jar. Test: `tests/OwnFunctionNamedLikeCoercionWalk` (walk), `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk` (a refusal at load), `compiler/desugarer/NumeralCoercionFoldJUTest` (reads the constant), `compiler_tests/XXXCoercionTieUncovered` (the coercions' overloading refused on the compiled path). Detail: `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; the overloading check's reader and walk's silent form, `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

Now:

- F-556 **A coercion that the desugarer lifts is a top-level function named `coerce✎T`, the word `coerce`, the desugarer's mark U+270E and its type's name, which no program can spell.** The prefix is `NamingCzar.LIFTED_COERCION_PREFIX`, `COERCION_NAME + Naming.GENERATED` (`compiler/NamingCzar.java:115`; the mark, `runtimeSystem/Naming.java:215`, which the desugarer's temporaries also carry, `nodes_util/DesugarerUtil.java:131-133`); `NodeUtil.isLiftedCoercion` takes a function for a lifted coercion by that prefix alone (`nodes_util/NodeUtil.java:1546-1550`), and the code generator (`compiler/codegen/CodeGen.java`, `numeralCoercionSiteDesc`, `isNumeralCoercionCall`, `numeralCoercionMethods`), the checker (`scala_src/typechecker/CoercionOracle.scala`, `numberUses`) and walk (`interpreter/evaluator/values/Coercions.java`) read the constant, and the compiled overloading check, which checks only the names that `IdentifierUtil.validId` admits, takes a name with the prefix as a checked name too (`scala_src/typechecker/OverloadingChecker.scala`, `isDeclaredName`), so a type's coercions are still checked as an overloading on both paths: `object K` with `coerce(s: S)` and `coerce(t: T)`, `S` and `T` unrelated, is refused, 'Invalid overloading of coerce✎K in component ...'. No identifier holds U+270E (`parser/Identifier.rats:42-44` over `parser/Unicode.rats`; `Specification/basic/lexical-structure.tex`, word characters), so a program's own function named `coerce_X` is a plain function on walk and on both compiled libraries, and converts nothing. The compiled method of a lifted coercion and the fold's method carry the mark too: `coerce✎ZZ(FZZ32)`, `coerce✎ZZ№natural(FZZ, FZZ, FZZ)` in the prelude's jar. Test: `tests/OwnFunctionNamedLikeCoercionWalk` (walk), `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk` (a refusal at load), `compiler/desugarer/NumeralCoercionFoldJUTest` (reads the constant), `compiler_tests/XXXCoercionTieUncovered` (the coercions' overloading refused on the compiled path). Detail: `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; the overloading check's reader and walk's silent form, `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: NamingCzar.java:114 -> :115

Report sections that the entry cites: [S107] `compile-ladder/rung-lifted-coercion-name/REPORT.md`, "1. What changed and why"; [S108] `compile-ladder/rung-lifted-coercion-name/SKEPTIC.md`, "Fixes and corrections".

## F-557, changed

- Size: at the base 1290 characters; at the landing 1288 characters; now 1288 characters, over 600.
- Section now: "Execution model".

At the base:

- F-557 **Compiled, a component's task class is named `<component>$task@<N>`, a name that no type of the component can take.** `NamingCzar.gensymTaskName` puts `@`, which no identifier holds, between `$task` and the task's number in the component (`compiler/NamingCzar.java:1007-1009`); a type's class is `<component>$<name>` (`makeInnerClassName`, `:1046-1048`), so an object `task0` and the first task class are `X$task0` and `X$task@0`. A function expression's class carries `@` in the same way (`$fn@`, `:1025`). A compiled task trace and a jar's entries name a task class `…$task@0`, and the class loader finds and expands the task classes, generic ones among them, by rules that `@` does not touch. The choice a later worker would get wrong: a new generated class name of a component holds a character that no identifier holds; a reader of task class names matches `$task@`, as `compiler_tests/RuntimeOwnOperationsCompiled.test` does. Limits: the unused `gensymArrowClassName(String)` (`$implementation<N>`, `:1011-1014`) holds none (read in the code). Test: `one_library_tests/ObjectNamedLikeTaskClass`. Detail: `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why", "2. The test, failing and passing" and "3. The readers of task class names, checked".

Now:

- F-557 **Compiled, a component's task class is named `<component>$task@<N>`, a name that no type of the component can take.** `NamingCzar.gensymTaskName` puts `@`, which no identifier holds, between `$task` and the task's number in the component (`compiler/NamingCzar.java:988-990`); a type's class is `<component>$<name>` (`makeInnerClassName`, `:1027-1029`), so an object `task0` and the first task class are `X$task0` and `X$task@0`. A function expression's class carries `@` in the same way (`$fn@`, `:1006`). A compiled task trace and a jar's entries name a task class `…$task@0`, and the class loader finds and expands the task classes, generic ones among them, by rules that `@` does not touch. The choice a later worker would get wrong: a new generated class name of a component holds a character that no identifier holds; a reader of task class names matches `$task@`, as `compiler_tests/RuntimeOwnOperationsCompiled.test` does. Limits: the unused `gensymArrowClassName(String)` (`$implementation<N>`, `:1011-1014`) holds none (read in the code). Test: `one_library_tests/ObjectNamedLikeTaskClass`. Detail: `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why", "2. The test, failing and passing" and "3. The readers of task class names, checked".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: NamingCzar.java:1007-1009 -> :988-990; NamingCzar.java:1046-1048 -> :1027-1029; NamingCzar.java:1025 -> :1006

Report sections that the entry cites: [S109] `compile-ladder/rung-compiled-task-class-names/REPORT.md`, "1. What changed and why".

## F-558, changed

- Size: at the base 1080 characters; at the landing 1080 characters; now 1080 characters, over 600.
- Section now: "Execution model".

At the base:

- F-558 **A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard that the code generator writes, which calls `run`; a program's own top-level `main()` is a plain function.** The springboard is written only into a component that exports `Executable` (`compiler/codegen/CodeGen.java:643-646`, `:707-765`), so `fortress run` of any other component stops with `java.lang.NoSuchMethodException: X.main()V`, also where the component declares its own `main()`. `MainWrapper.main` finds it by name, no parameters, `void` result and `static` (`runtimeSystem/MainWrapper.java:55-63`), after the program's classes are initialized (F-348). A program's `main()` compiles to `static FVoid main()` beside it; no compiled Fortress function has a `void` result, so the descriptor singles the springboard out, and a lookup by name and parameters alone does not. Test: `one_library_tests/OwnMainBesideRun`. Detail: `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why" and "2. The test, failing on the base and passing after".

Now:

- F-558 **A compiled program starts at its component class's static `main` of descriptor `()V`, the springboard that the code generator writes, which calls `run`; a program's own top-level `main()` is a plain function.** The springboard is written only into a component that exports `Executable` (`compiler/codegen/CodeGen.java:644-647`, `:708-766`), so `fortress run` of any other component stops with `java.lang.NoSuchMethodException: X.main()V`, also where the component declares its own `main()`. `MainWrapper.main` finds it by name, no parameters, `void` result and `static` (`runtimeSystem/MainWrapper.java:55-63`), after the program's classes are initialized (F-348). A program's `main()` compiles to `static FVoid main()` beside it; no compiled Fortress function has a `void` result, so the descriptor singles the springboard out, and a lookup by name and parameters alone does not. Test: `one_library_tests/OwnMainBesideRun`. Detail: `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why" and "2. The test, failing on the base and passing after".

History blocks of the range:

- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks, read in git diff -U0 2350a5d511 HEAD: CodeGen.java:643-646 -> :644-647; CodeGen.java:707-765 -> :708-766

Report sections that the entry cites: [S110] `compile-ladder/rung-compiled-entry-point/REPORT.md`, "1. What changed and why".

## F-561, added

- Size: at the base none; at the landing 3133 characters; now 3133 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-561 **Tuple spreading is one run-time function, `runtimeSystem/Flatten`, and every descriptor call of the code generator names its position's role.** The function (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:14`: `tupleElements`, `spread`, `tupleParameter`, `spreadParameter`, `parameterCount`, `isTupleName`) reads internal names and descriptors only and depends on no class of the checker or of `nodes`, so the class loader runs it; `NamingCzar.jvmTypeDesc`'s `forTupleType` and the splice variant of `jvmSignatureFor`, `CodeGen.tupleElementsMethods`, `CodeGen.pushTupleElements`, the factory's count, `OverloadSet.generateCall`'s count and `Instantiater.visitMethod` call it, and the loader's flag for flattening inside arrows and the closure field's second form are gone. The roles are `Flatten.Role`'s values, each a form (descriptor or class name, a tuple spread or boxed, a special type as its interface): PARAMETERS spreads a declaration's one tuple parameter; ELEMENT, RESULT, LOCAL and FIELD are descriptors with a tuple boxed; CAST_TARGET and CLASS class names; INTERFACE an interface position; METHOD an arrow's method descriptor, `jvmMethodDesc` folded into it (its answers at a non-arrow, which no caller passes, now throw). The 102 call lines of `jvmTypeDesc` in `CodeGen`, `OverloadSet`, `VarCodeGen` and `FortressMethodAdapter` name CAST_TARGET 28, CLASS 25, FIELD 13, RESULT 12, PARAMETERS 9, INTERFACE 5, METHOD 5, ELEMENT 4 and LOCAL 1, and no line passes a flag. The choice a later worker would get wrong: a new position takes a role, never a flag or a second walk over a tuple's elements; a representation rung extends `Flatten`, and a new site that chooses a value's representation outside the sites the design documents name is a defect. Limits: three lines keep PARAMETERS at a one-value position, `OverloadSet.getSignature` (`OverloadSet.java:687`, `:749`; read in the code, no run shows it) and `CodeGen.forVarRef`'s imported variable (`CodeGen.java:8408`, R-1556); the dispatch method's parameters keep PARAMETERS per joined type among several parameters (`OverloadSet.java:957`, `:969`; read in the code, no run shows it); and three older kinds of site decide the lone tuple parameter's spread by their own tests of the syntax tree and ask `Flatten` nothing: the callee's binding (`CodeGen.addParams`, `CodeGen.java:4353`) and its count (`generateFunctionalBody`, `:4214-4219`), the dispatch method's arm conditions (`OverloadSet.java:1557`, `:1569`), and the call's spread of a tuple-typed argument (`evalArg`, `CodeGen.java:9435`, reached from `forOpExpr`'s test at `:7065-7067`), each for a later consolidation. Evidence: the byte oracle across the base build of `2350a5d511` and the rung's `dd28658a3a`, 243 jars and wrapper classes, 25,548 classes compared, 0 differing (F-354), and `tests/DispatchArgumentShape.fss` (A13, A14, A15, the team's pair `h`) under walk and compiled on the one library. Detail: `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "1. What changed and why" and "3. The byte oracle"; the older sites, its `SKEPTIC.md`, "The drift check".

History blocks of the range:

- Written by the gather: 2026-12-19 14:37Z · added · from `explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "1. What changed and why" · by climb batch 42b gather: rung K1's record.md, 'For FACTS', a new entry (cites [S111])

Report sections that the entry cites: [S111] `compile-ladder/rung-compiled-flatten-one-function/REPORT.md`, "1. What changed and why"; [S112] `SKEPTIC.md`, "The drift check".

## F-562, added

- Size: at the base none; at the landing 2758 characters; now 2758 characters, over 600.
- Section now: "The checker and the one library".

Now:

- F-562 **The compiled checker refuses a generic call whose overloaded function value argument fits the parameter at more than one instance, and the call writes its static arguments.** Compiled path, both libraries. Where an argument's type is an intersection of arrow types (an overloaded function's reference), at a parameter whose type mentions a static parameter other than as its whole type, as `f: T -> U`, or as an element of a tuple argument at a tuple parameter of its size, the call's inference infers the static arguments once for each choice of one arrow, by subtyping and with coercion (`Functionals.ambiguousInstances`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:380-443`, asked by both inference paths); more than one distinct instance is the overloading error `AmbiguousInstanceError` (`ProjectFortress/src/com/sun/fortress/exceptions/ApplicationError.scala:190-208`), which refuses the call where the declaration is the call's most specific (`resolved`, `Functionals.scala:1404-1411`), nested domains included (`nn(x: Shape)` beside `nn(x: Circle)`, which `Formula.reduce` alone would give one branch) and also where only the attempt with coercion, as through a numeral's, finds the instances (`Functionals.scala:1331-1340`): '... fits the call's arguments at more than one instance, [\String, ZZ32\] and [\ZZ32, ZZ32\], and no rule chooses one: nothing static fixes its static arguments, and the call writes them.' Written static arguments, `app2[\String, ZZ32\](hh)`, or an expected type that leaves one instance, compile; at a parameter whose whole type is the static parameter, as `x: T`, the value fixes it whole. The base compiled such a call at the instance of the declaration written first (R-1491, fixed). The choice a later worker would get wrong: a refusal at a call's inference is asked in both inference paths, by subtyping and with coercion, since the attempt with coercion solves the constraint by the same first branch of an `Or`. Not reached: a program's own generic coercion from an arrow type (`CoercionOracle`'s `inferStaticParams`, `scala_src/typechecker/CoercionOracle.scala:156`, `:243`, `:353`), which no library declares, and past 64 choices of arrows a search one value at a time (`Functionals.scala:433-435`); each read in the code, no run shows it. Walk checks no static types (P-12). The checker's count and distance are unchanged, and its time (base 95.4 s, change 87.1 s, one session). Test: `compiler_tests/XXXOverloadedFnValueGenericArrow.test`, six refusals. Detail: `compile-ladder/rung-checker-function-value-generic-arrow/REPORT.md`, sections 1 to 3; the report of the attempt with coercion, its `SKEPTIC.md`, "3. The diff, against the section and the decisions".

History blocks of the range:

- Written by the gather: 2026-12-19 14:39Z · added · from `explorations/compile-ladder/rung-checker-function-value-generic-arrow/REPORT.md`, "1. What changed and why" · by climb batch 42b gather: rung Q's record.md, 'FACTS.md', a new entry; the skeptic's fix 1c847e4aef named (cites [S113])

Report sections that the entry cites: [S114] `SKEPTIC.md`, "3. The diff, against the section and the decisions".

## F-563, added

- Size: at the base none; at the landing 3044 characters; now 3044 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-563 **Both paths refuse a getter, setter or field beside a dotted method of its name among the members that a trait, object or object expression provides, its own and those it inherits.** The disambiguator, which both paths run, gives 'Getter/setter declarations should not be overloaded with method declarations.': `partitionDecls` for one body (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:961-997`), `checkAccessorsBesideInherited` across the hierarchy (`:1011-1046`, called at `:163`, `:251`, `:340`), an own one beside an inherited one reported at the own declaration's name, and two inherited ones at the declaration's name, over what a type provides (`scala_src/useful/STypesUtil.scala:2311-2342`, `exprProvidedMembers`): each supertrait's own members and what its own supertraits provide, less each that an own declaration of its name and number of parameters keeps from being inherited (the definition of "inherits" at `Specification/basic/traits.tex:584-591`). So an own `x()` beside an inherited getter `x`, or a field beside an inherited `x()`, loads and runs the object's declaration for `O.x` and `O.x()` (R-1513, `CONTESTED`: whether such a redeclaration breaks "Getter names may not overlap ordinary method names", `traits.tex:555`, is the curator's fork), and so does a settable field beside an inherited one-parameter method of another type, since name binding has no type analyzer and compares parameter lists by length (R-1557). A redeclaration in one trait does not hide the member along another line of the extends clause: `object Square extends { Named, Shape }`, `Shape` redeclaring `Object`'s getter `asString` as a method, is refused on both paths (the judge's ruling, `compile-ladder/rung-checker-getter-beside-method/JUDGE.md`). The library redeclares `Object`'s getters as methods 215 times (`Library/FortressAst.fss` 203 of them, from `:23`), which the reading by what a type provides accepts and a reading over every member of every supertrait refuses. The choice a later worker would get wrong: what a type provides at name binding is read here by count, beside the checker's exact `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1926`), the code generator's `allMethodsNotReplaced` (`:2021`) and walk's `Constructor.checkOverrides` (`interpreter/evaluator/values/Constructor.java:755-775`), one reading for the batch after. On the base both paths loaded an object that inherits a getter `x` from one trait and a method `x()` from another, walk running the first trait's body and the compiled path the second's (R-1494, fixed). Tests: `tests/GetterInheritedBesideMethodPQ`, `GetterInheritedBesideMethodQP`, `GetterInheritedBesideOwnMethod`, each refused at load under walk and by `fortress compile` under either library; `compiler_tests/TypecaseBinderMethodCall.fss`, whose `SidedFlagged` inherited `getter side()` beside `side(n: ZZ32)`, respelled `tag`, every value kept. Detail: `compile-ladder/rung-checker-getter-beside-method/REPORT.md`, sections 1 and 2.

History blocks of the range:

- Written by the gather: 2026-12-19 14:40Z · added · from `explorations/compile-ladder/rung-checker-getter-beside-method/REPORT.md`, "1. What changed and why" · by climb batch 42b gather: rung G's record.md, 'The FACTS entry', with the judge's ruling on the second line (JUDGE.md) and R-1557 for NEW-G-1 (cites [S115])
- Written by review: 2026-12-19 16:28Z · rewritten · by review: climb batch 42b's merged-diff review: the citation of traits.tex's word "inherits" put after it, so that record.py check no longer reads the word as a section heading

## F-564, added

- Size: at the base none; at the landing 3031 characters; now 3031 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-564 **Walk's choice at a call reads a varargs declaration at its expansion, one tuple parameter as its elements, and two dotted methods without static parameters by their receivers.** Of the declarations that apply to a call without coercion, walk's `OverloadedFunction.moreSpecificDeclaration` compares the domains that `atCall` reads at the call (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:3517-3566`): a varargs parameter at its expansion to the call's arguments, one tuple parameter as its elements, and two plain dotted methods as their receiver, the type that declares each, beside their parameter type taken as one tuple (`plainDottedMethod`; `Overload.MethodOverload.withReceiver`, `Overload.java:43-52`); of declarations that apply only with coercion, `coercedMoreSpecific` reads two such dotted methods' receivers first (`OverloadedFunction.java:3205-3221`). A numeral's own coercion reaches a declaration of one pair parameter element by element, as it reaches one of two parameters (`belowByNumerals`, `:2996-3044`), where each element that the pair type does not take as it is is a numeral or such a tuple, so a value beside the numerals does not convert to reach it (`numeralsAlone`, `:3622-3633`). So `f(n)` runs `f(x: ZZ32)` beside `f(xs: Object...)` (R-1309, fixed), `f(1, 2)` runs `f(p: (NN32, NN32))` beside `f(a: Any, b: Any)` (R-1508, fixed) but `wideFirst(z, 1)` for `z: ZZ32` runs `(Any, Any)` beside `(ZZ64, NN32)`, and `x.m(n, n)` at `x: U` runs `U`'s `m(xs: ZZ32...)` beside the inherited `T.m(x: ZZ32, y: ZZ32)`, also where the arguments convert, where the base stopped with 'Ambiguous coercion', whether walk analysed the program or loaded it from its cache (R-1550, fixed). Limits: generic dotted methods are compared without receivers (R-1271); numerals do not reach a varargs expansion at two or more arguments (R-1509); a generic declaration of one parameter beside a varargs one still runs at the varargs' calls (R-1505); two numerals do not reach a pair or two parameters beside one parameter of type `Any` (R-1558); the compiled checker refuses the dotted call as ambiguous (R-1553). The choice a later worker would get wrong: a dotted method read as its receiver followed by each parameter cannot be compared with one of another count that takes the call's arguments as one tuple, as `Map.member(x: Key)` at `member(k, 0)` beside `member(x: Key, v: Val)` (`tests/QuickCheckTest.fss`, at `Library/QuickCheck.fss:1082`); read the receiver beside the parameter type as one tuple, as the load check's `methodPairValid` does. Tests: `tests/VarargsExpansionDispatch.fss` (the promoted `XXXVarargsBesidePlainWalk`), `tests/NumeralMostSpecificWalk.fss` (`onePair`, `wideFirst`), `tests/DottedVarargsMethodChoiceWalk.fss`, `tests/QuickCheckTest.fss`. Detail: `compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why" and "5. Decisions"; the tuple's other elements, its `SKEPTIC.md`, "Fixes, corrections and their commits".

History blocks of the range:

- Written by the gather: 2026-12-19 14:41Z · added · from `explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why" · by climb batch 42b gather: rung W2's record.md, 'FACTS entry', with the skeptic's numeralsAlone (a72e2d6a8d) and R-1558 for NEW-W2-1 (cites [S50])

Report sections that the entry cites: [S50] `compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md`, "1. What changed and why"; [S116] `SKEPTIC.md`, "Fixes, corrections and their commits".

## F-565, added

- Size: at the base none; at the landing 1991 characters; now 1991 characters, over 600.
- Section now: "The harness and the gate".

Now:

- F-565 **169 of `compiler_tests/`' test files run in `one_library_tests/` against the one library, as written; the compiler track keeps 1,056.** Since climb batch 42's run 2, 169 test files of the team's and the revival's compiled tests, 463 JUnit cases, with 214 programs and helpers (383 files in all, moved by `git mv` under their own names), stand in `ProjectFortress/one_library_tests/`, where the onelibrary track compiles and runs them with `FORTRESS_LIBRARY=one`; no program line changed, the seven moved test files that hold a `STATIC_TESTS_DIR` line name `one_library_tests` there, and none of the 383 names `CompilerSystem`, `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`, `JavaString`, `ZZ32Vector` or `StringVector`. The four compiled tracks' summed JUnit count is unchanged. Limits: chosen by the move's rule (`coordinator/CLIMB-BATCH-42.md:873-887`), its clause 5 counting a test named only where a citation names its own file, not a bare name in a list that a `compiler_tests/` path heads; so the expected failures, the tests that a line of the record, the skills or a live text names by file (eight that pass as written among them: `Compiled3`, `Compiled5`, `Compiled6`, `Compiled9`, `Compiled17`, `Compiled17ddd`, `InferCallArgumentForms`, `NatRtBigSize`), nine that share a helper with a test that stays (`Compiled5.ax.A1.fss`, which no `.test` names, imports the moved api `Compiled5.ax.A`), the tests of this batch's rungs and the gate's concurrency programs stay in `compiler_tests/`. The choice a later worker would get wrong: a test of the team's compiled series (`Compiled10`, `Compiled11`, `NatRt*`, `Infer*` among them) may now be in `one_library_tests/`, and runs only under the one library. Evidence: the run before the move under the one library, 'OK (522 tests)' at `2350a5d511`; the move's commit on rung M1's branch `4c6b28a338`. Detail: `compile-ladder/rung-tests-move-compiler/REPORT.md`, "What changed, and why" and "The list, clause by clause".

History blocks of the range:

- Written by the gather: 2026-12-19 14:43Z · added · from `explorations/compile-ladder/rung-tests-move-compiler/REPORT.md`, "What changed, and why" · by climb batch 42b gather: rung M1's record.md, 'For FACTS', a new entry (cites [S92])

Report sections that the entry cites: [S92] `compile-ladder/rung-tests-move-compiler/REPORT.md`, "What changed, and why".

## F-566, added

- Size: at the base none; at the landing 2875 characters; now 2875 characters, over 600.
- Section now: "The harness and the gate".

Now:

- F-566 **A test file of `one_library_tests/` can compile or link a program of another folder named by a relative path, not run it; 26 of `other_compiler_tests/`' and 3 of `library_tests/`' test files run there as written.** `CommandTest` compiles `join(dir, name + ".fss")` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:765-768`) and `TestTest` runs `fortress run name` (`:552-555`), so `tests=../tests/X` compiles and links `tests/X.fss` under the one library, while its run prints 'Could not load ...tests.X', since `MainWrapper` turns the token's `/` into `.` and loads it as a class (`runtimeSystem/MainWrapper.java:81-97`; R-1560: `tests=../library_tests/ComparisonTest1` links, then 'ClassNotFoundException: ///library_tests/ComparisonTest1'). So a gap of a program that stays in its folder is held under the one library in place by an `XXX` test file of `one_library_tests/` that compiles or links it (`XXXOneLibraryFixedWidthOverflowRungB.test` for R-1277, `XXXOneLibraryEmptyLoop.test` for R-747, `XXXExportVarRungX.test` for R-343, whose program stays since `compiler_tests/XXXExportVarRungXFrozen` shares its api), and a run-time gap of such a program gets a ledger note, not an in-place pair (R-1482). Since climb batch 42's run 2, 29 test files of `other_compiler_tests/` and `library_tests/` (26 and 3, 111 files with their programs and helpers) and three of the tracks' real gaps (`XXXRR64FunctionsRungF`, R-1000; `XXXStridedRangeRungT`, R-661; `XXXVarargsContractUse`, R-701) stand in `one_library_tests/`, moved by the move's rule (`coordinator/CLIMB-BATCH-42.md:873-887`), each passing there; the move leaves the othercompiler track 105 JUnit tests of its 263 and the library track 71 of its 86, and the four compiled tracks' sum rises by 3; with rung S's move of the team's `ComparisonTest1`, whose link and run left `library_tests/Comparison.test` (F-567), the library track holds 69 (`ant testFast` on `335031191a`: 'Testsuite: com.sun.fortress.tests.unit_tests.LibraryJUTest', 'Tests run: 69'). Step 7's list holds 433 programs under the one library and 3 under the prelude, the three gaps. Limits: a moved helper is lost to a test of another folder that imports it, since `Shell.sourcePath` puts the compiled file's own folder first (`Shell.java:1186-1199`); the moved tests' asserts past R-1000's `round` were not run under the one library. Evidence: the run before the move under the one library, 'OK (199 tests)'; rung S's attempt for `ComparisonTest1` (`compile-ladder/rung-library-sqcap-rename/REPORT.md`, "ComparisonTest1 on the one library: the attempts, the form, the verdict"); step 7's driver over the 107, 'LISTED 107 PASS 107 FAIL 0'; the failing run attempt for `tests/GenericMethodOverloadSetWalk.fss`. Detail: `compile-ladder/rung-tests-move-other/REPORT.md`, "Step 7's three (step 5)" and "The lists (step 1)".

History blocks of the range:

- Written by the gather: 2026-12-19 14:44Z · added · from `explorations/compile-ladder/rung-tests-move-other/REPORT.md`, "Step 7's three (step 5)" · by climb batch 42b gather: rung M2's record.md, 'FACTS', with finding 1's counts (cites [S117])
- Written by the gather: 2026-12-19 14:46Z · rewritten · from `explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md`, "ComparisonTest1 on the one library: the attempts, the form, the verdict" · by climb batch 42b gather: rung S's record.md, 'For FACTS', its second entry, which is F-566's fact: its evidence and R-1560 added (cites [S118])
- Written by review: 2026-12-19 16:27Z · rewritten · by review: climb batch 42b's merged-diff review: on the merged tree the library track holds 69, M2's 71 less the two JUnit cases of ComparisonTest1 that rung S moved out of library_tests/Comparison.test (ant testFast on 335031191a: 'Tests run: 69')

Report sections that the entry cites: [S118] `compile-ladder/rung-library-sqcap-rename/REPORT.md`, "ComparisonTest1 on the one library: the attempts, the form, the verdict"; [S117] `compile-ladder/rung-tests-move-other/REPORT.md`, "Step 7's three (step 5)".

## F-567, added

- Size: at the base none; at the landing 2333 characters; now 2333 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-567 **The one library spells the comparisons' meet `SQCAP`, and the team's `ComparisonTest1` compiles and links on it, its run stopping at the comparisons' `asExprString` and `asDebugString`.** On both paths `LessThan SQCAP GreaterThan` is `Unordered` and `LessThan SQCAP EqualTo` is `LessThan` (`Library/FortressLibrary.fss:145-218`, `Library/RangeInternals.fss`), the comparisons' eight declarations joining the `Maybe` types' in one overload set of `SQCAP` (`Library/FortressLibrary.fss:1890-1998`); `SYMMETRIC_PARTIAL` names nothing in the tree outside `explorations/`, so a program that writes it is refused on both paths (P-189). `SQCAP` has a precedence where `SYMMETRIC_PARTIAL` had none (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:286`; `parser_util/precedence_resolver/Operators.java:176`, `:2127`, `:2339`), and every renamed use is fully parenthesized, so each parses as before. The team's `one_library_tests/ComparisonTest1.fss` links under the one library (`one_library_tests/ComparisonTest1OneLibrary.test`) and `library_tests/Comparison.test` runs `ComparisonTest2` alone; its run stops at `:28`, `LessThan.asExprString` being `no expression for LessThan` (R-1559), and then at `:33-36`, `asDebugString` being `a LessThan: LessThan` (R-363); its other 56 asserts pass on both paths. Limits: the run's two causes are open, the second an ask for the curator; the lazy meet, `a SQCAP (fn (): Comparison => b)` or `a SQCAP: b`, is refused compiled under the one library, its api declaring no `opr SQCAP(self, other:()->Comparison)` that its component declares (R-1561); compiled against the one library an extent range's `CMP` dies at class load (R-1562), so the extent ranges' meets run only under walk; the compiled values of the 16 `SQCAP` asserts were seen in a probe copy, not in a gated run. The choice a later worker would get wrong: taking P-189's "runs as written" as true and adding `run` to the test file before those two causes are settled. Evidence: `tests/ComparisonSqcapWalk.fss` (R-1473's promoted expected failure), under walk and compiled on the one library by step 7; `one_library_tests/ComparisonTest1OneLibrary.test`. Detail: `compile-ladder/rung-library-sqcap-rename/REPORT.md`, "What changed and why" and "ComparisonTest1 on the one library: the attempts, the form, the verdict".

History blocks of the range:

- Written by the gather: 2026-12-19 14:46Z · added · from `explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md`, "What changed and why" · by climb batch 42b gather: rung S's record.md, 'For FACTS', the first entry, with its findings 4 to 6 (cites [S119])
- Written by the gather: 2026-12-19 14:54Z · rewritten · by climb batch 42b gather: citations moved by the batch's hunks: rung S's FortressLibrary.fss:1845-1953 (its branch) -> :1890-1998, below rung B's 45 lines of saturating operators (git diff -U0 2350a5d511 HEAD -- Library/FortressLibrary.fss)

Report sections that the entry cites: [S119] `compile-ladder/rung-library-sqcap-rename/REPORT.md`, "What changed and why".

## F-568, added

- Size: at the base none; at the landing 3129 characters; now 3129 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-568 **A size's fit to its kind is decided by one function, `Naming.sizeOutOfKind`, which the class loader, the compiled checker and walk call, in one set of words, and a size's postfix spelling is read by one reader, `Naming.readPostfix`.** A nat kind's values are `NN32`'s and an int kind's `ZZ32`'s (F-140); with both kinds or none known, either's; a size not computed (a power at a negative exponent, which `sizeOp` leaves uncomputed, or under walk an operation beyond its long) fits none (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1305-1317`). The words: 'The static argument N is out of range for a nat parameter, whose values are those of NN32, 0 to 4294967295.', the int form '... for an int parameter, whose values are those of ZZ32, -2147483648 to 2147483647.', and the form for either; the loader puts its instance's name first ('X: the static argument ...'). Callers: `Naming.refusedInstance` (`:1335-1337`), the checker's `TypeWellFormedChecker.sizeOutOfRange` (`scala_src/typechecker/TypeWellFormedChecker.scala:181-189`) and `sizesReadAsValues` (`:228-229`), and walk's `EvalType.bindGenericParameters` (`interpreter/evaluator/EvalType.java:281-284`, `:295-298`), `forIntBase` (`:474-478`) and `forIntBinaryOp`'s overflow (`:517-520`); walk's own words, among them the team's 'Negative nats are unNATural', are gone, and no size is accepted or refused otherwise than before. `readPostfix` (`Naming.java:1406-1427`) reads the spelling that `NamingCzar` writes into entries of value, spelling and shown form (`PostfixSize`, `:1375-1394`), its operators those that `sizeOp` computes and its comparisons those that `sizeCompare` decides; `foldSize` spells a size and `refusedInstance` decides a condition through it. Limits: walk keeps a long's limit, past which a size is beyond every kind, and computes a size's operations in a long beside `Naming.sizeOp` (R-1564); the loader's display of a failed condition with operations on both sides is garbled (R-1563); a size read as a value is fitted to `ZZ32` also by the loader's stamp (`runtimeSystem/MethodInstantiater.java:226`) and `FZZ32.makeSize` (`compiler/runtimeValues/FZZ32.java:36`), each with its own test of the bit length, and a numeral's fit to a fixed-size type stands in three tables (walk's `Numerals.java:248`, `CoercionOracle.scala:679-683`, `CoercionDesugarer.scala:39-42`), each for a later consolidation. The choice a later worker would get wrong: adding a kind's bound or a refusal's words, or a walk over a size's spelling, anywhere but `Naming`. Tests: `compiler_tests/IntArithBeyondRun` (the loader's int kind at 2147483648), `NatArithBeyondRun`, `NatRtBigSize`, `XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `SizeLoaderConditionCompiled`; `tests/NatPowerOutOfRangeWalk`, `NatBigSizeWalk`, `XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`. The checker's count and distance unchanged, and its time (base 87.4 s, change 85.0 s, one session). Detail: `compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, sections 3, 4 and 10; the comment on a size not computed, its `SKEPTIC.md`, "9. Fixes".

History blocks of the range:

- Written by the gather: 2026-12-19 14:47Z · added · from `explorations/compile-ladder/rung-runtime-size-decisions-once/REPORT.md`, "3. The two functions as made (a point to report)" · by climb batch 42b gather: rung Z2's record.md, 'For FACTS', with the skeptic's comment on a size not computed (6a17d18439), the drift check's places and R-1563, R-1564 for NEW-Z2-1, NEW-Z2-2 (cites [S120])
- Written by the gather: 2026-12-19 14:47Z · rewritten · by climb batch 42b gather: the skeptic's section named
- Written by review: 2026-12-19 16:27Z · rewritten · by review: climb batch 42b's merged-diff review: MethodInstantiater.java:241, cited from Z2's branch, is :226 on the merged tree, below the 15 lines that K1 deleted at :77-91

Report sections that the entry cites: [S121] `SKEPTIC.md`, "9. Fixes".

## F-569, added

- Size: at the base none; at the landing 2276 characters; now 2276 characters, over 600.
- Section now: "Landed semantics".

Now:

- F-569 **The specification's saturating operators ⊞, ⊟, ⊡ and ⊠ are declared in the one library, and the compiler's prelude spells the wrapping and saturating operators as the specification does.** On `ZZ32`, `ZZ64`, `NN32` and `NN64` the binary `BOXPLUS`, `BOXMINUS`, `BOXDOT` and `BOXTIMES` and prefix `BOXMINUS` saturate at the type's bounds, each abstract on `Integral` and bound beside its wrapping sibling by `builtinPrimitive` to its type's saturating helper of `nativeHelpers/`, the helper that the prelude binds (`Library/FortressLibrary.fsi:478-491`, `:551-563`, `:625-637`, `:702-714`, `:773-785`; `Library/FortressLibrary.fss:771-784`, `:905-930`, `:1027-1052`, `:1145-1170`, `:1265-1290`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:150-162`, `.fss:310-335`); on `ZZ` each is the plain operation. So the one library's bindings are 430, 402 of them naming a helper. The prelude's box spellings saturate and its dot spellings wrap, `BOXTIMES` and `DOTTIMES` in place of `BOXCROSS` and `DOTCROSS`, over helpers it already named (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:586-598`, `:671-683`, `:765-777`, `:831-843`), and the compiled tests of these operators (89 lines in nine programs) are respelled to the meaning that each asserts, so each means the same under either library (R-348, fixed). The unsigned saturating products' helpers decide saturation as their overflowing siblings decide overflow: `NN64`'s by 0 is 0 (`nativeHelpers/simpleUnsignedLongArith.java:150`) and `NN32`'s saturates where the 64-bit product reaches 2^63 (`simpleUnsignedIntArith.java:138`), on walk, compiled on the one library and under the prelude. No unary ⊞ or ∔ (R-429). Under walk an operator argument that the one library now declares at top level, as `BOXTIMES` for an `opr` parameter, stops with 'Failed to find any matching overload' where it stopped '** bug! Expect all oprefs to be top level' (R-1519). Gated by `tests/SaturatingOperatorsWalk.fss` (walk, and step 7 under the one library), `compiler_tests/BoxDotSpellingsRungW` and `library_tests/Integer.test` under the prelude. Detail: `compile-ladder/rung-library-saturating-operators/REPORT.md`, sections 1, 2 and 7; the unsigned products' helpers, its `SKEPTIC.md`, "Fixes", upheld by its `JUDGE.md`.

History blocks of the range:

- Written by the gather: 2026-12-19 14:49Z · added · from `explorations/compile-ladder/rung-library-saturating-operators/REPORT.md`, "1. What changed and why" · by climb batch 42b gather: rung B's record.md, 'For FACTS', the new entry, with the skeptic's upheld fixes and finding 6 (cites [S122])

Report sections that the entry cites: [S88] `SKEPTIC.md`, "Fixes".

## P-197, changed

- Size: at the base 1806 characters; at the landing 1682 characters; now 1682 characters, over 600.
- Section now: "Arrays and the model program".

At the base:

- P-197 **Type aliases are to be built as the Working Draft defines them, with P-196's weighing of the specified types, once a probe has tried an implementation.** A type alias, `type IntList = List[\ZZ64\]`, may take static parameters, may not be recursive, makes no new type, and is expanded before type checking (`Specification/basic/types-vals-vars.tex`, "Type Aliases"); the specification spells its byte and its bit so, `type Byte = BinaryWord[\3\]` (`Specification/advanced-lib/binary.tex:540-554`). The team's 2012 restart comments that one section out (Victor Luchangco, `275b907733`, 2012-05-31, "New types chapter (draft)") with no reason in the commit or the text, and no surviving source says that the team dropped aliases; the curator takes the Working Draft's section. Today both paths refuse an alias at the index builder (R-18). In his words: "We should do this. That is exactly the type of weighing/anchoring that I want us to carry now, as we are designing load bearing structures of the Fortress. We either manage to push through and validate the soundness of original team's design direction, or it will buckle/crumble and force us to abandon it and redesign, [and] it will be grounded in measured facts, not speculations in the abstract." The one library declares the double-struck spelling of each of its number types as an alias, as the specification's rendering rule writes a doubled capital (`Specification/basic/lexical-structure.tex:1533`): `ℤ32` for `ZZ32`, and so `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64`, and each later number type's with it, such as `ℤ8` for `ZZ8` (P-196); today both paths refuse `x: ℤ32 = 3`, 'ℤ32 is undefined'. Why: the representation work is weighed against the whole specified design (P-196), and the specified types are spelled through aliases.

Now:

- P-197 **Type aliases are to be built as the Working Draft defines them, with the weighing of the specified types, once a probe has tried an implementation.** A type alias, `type IntList = List[\ZZ64\]`, may take static parameters, may not be recursive, makes no new type, and is expanded before type checking (`Specification/basic/types-vals-vars.tex`, "Type Aliases"); the specification spells its byte and its bit so, `type Byte = BinaryWord[\3\]` (`Specification/advanced-lib/binary.tex:540-554`). The team's 2012 restart comments that one section out (Victor Luchangco, `275b907733`, 2012-05-31, "New types chapter (draft)") with no reason in the commit or the text, and no surviving source says that the team dropped aliases; the curator takes the Working Draft's section. In his words: "We should do this. That is exactly the type of weighing/anchoring that I want us to carry now, as we are designing load bearing structures of the Fortress. We either manage to push through and validate the soundness of original team's design direction, or it will buckle/crumble and force us to abandon it and redesign, [and] it will be grounded in measured facts, not speculations in the abstract." The one library declares the double-struck spelling of each of its number types as an alias, as the specification's rendering rule writes a doubled capital (`Specification/basic/lexical-structure.tex:1533`): `ℤ32` for `ZZ32`, and so `ℤ64`, `ℤ`, `ℕ32`, `ℕ64`, `ℚ`, `ℝ32` and `ℝ64`, and each later number type's with it, such as `ℤ8` for `ZZ8` (P-196). Why: the representation work is weighed against the whole specified design (P-196), and the specified types are spelled through aliases.

History blocks of the range:

- Written by coordinator: 2026-12-19 07:32Z · rewritten · from `explorations/compile-ladder/climb-batch-42/record-landing/diff.md`, "Held" · by coordinator: two sentences that run 1's rung A made false cut (both paths now expand aliases, and ℤ32 runs); the opening names P-196 in words, the landing's held change C55; decision unchanged (cites [S123])

Report sections that the entry cites: [S124] `Specification/basic/types-vals-vars.tex`, "Type Aliases".

# The cited sections

Each cut at 2500 bytes. Print one whole with the query under its heading, from the worktree.

## [S1] explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md'`

explorations/compile-ladder/rung-tests-move-compiler/SKEPTIC.md:1-80, 14152 bytes, cut at 2500.

~~~~
# Climb batch 42b, rung M1: the skeptic's check

- rung: M1, `rung-tests-move-compiler`, branch `wip/rung-tests-move-compiler`
- head judged: `b99438db73` (the worker's last commit); head after: this file's commit, after the correction `e60ef8c9e2`
- launches: one; no earlier skeptic's commit or file on the branch
- verdict: **approved**, with one correction of `record.md` and no contested fix

## What I checked

1. **The stages.** `git diff --name-only 2350a5d511...b99438db73` lists only `ProjectFortress/compiler_tests/` and `ProjectFortress/one_library_tests/` (383 renames) and the rung's two files under `explorations/`: no path outside the folders that the stages ignore, so STAGE_BLIND stands, neither stage ran and none was owed; the report declares no table.
2. **The goal and its test.** No Fortress program observes a move: every moved file's text is unchanged but seven `STATIC_TESTS_DIR` lines (`git diff -M 2350a5d511 b99438db73 -- ProjectFortress | grep -E '^[-+][^-+]'` prints only those seven pairs), so no test comes first (the section; P-102's history). What the report says shows the goal met does show it: the worker's run before the move (transcript call `M9axLx`, started 07:51:55, the move's `git mv` at 08:04:34, call `JRNUnL`) ran 178 test files at their old place under the one library, and the final 169 are a subset of them (`comm -13` of the run's header list against the 169 renamed `.test` files prints nothing). Its log, `tmp/rung-tests-move-compiler/junit-before.txt`: 'Time: 598.84', 'OK (522 tests)', 'EXIT=0'; 510 result lines, none failing; the one `StackOverflowError` is `ForkedArgumentsStackOverflowCompiled`'s, which its keys expect (`run_err_contains=StackOverflowError`).
3. **The diff.** 383 renames from `compiler_tests/` to `one_library_tests/` under their own names (the two name lists from `git diff -M ... | grep '^rename from'` and `'^rename to'` are equal), 376 at 100 % and seven test files whose `STATIC_TESTS_DIR` line names `one_library_tests`; no other key of the 169 names a folder (`grep 'compiler_tests\|STATIC_TESTS_DIR\|FORTRESS_AUTOHOME'` over the moved files prints the seven lines only). `git show --stat 4c6b28a338`: '383 files changed, 7 insertions(+), 7 deletions(-)'. The build is the base's: `ProjectFortress/build/.../Shell.class` and `FileTests.class` equal the base build's by `cmp`.
4. **The list, by the worker's script and by my own checks.** `python3 tmp/rung-tests-move-compiler/movelist.py <base extract> <out> file 
~~~~

## [S2] explorations/compile-ladder/rung-numeral-checker/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-checker/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-numeral-checker/REPORT.md:13-41, 7700 bytes, cut at 2500.

~~~~
## 1. What changed and why

The commits: `7bd7c7dfc7` (the change and its tests), `fe5d146a86` (the `XXX` test of the one fork not built, R-961), `fa13e6383c` (three revival tests the suite showed broken, respelled). The code of `7bd7c7dfc7` is the final code; the later commits change tests only.

**The default (P-173, fork C1).** A numeral, an `IntLiteralExpr` or `FloatLiteralExpr` node as written or as the fold made it, where nothing fixes a type converts into its default: `ZZ32`, or `ZZ64` or `ZZ` by its value, `RR64` with a radix point. The default applies to a numeral node, never to an expression of a numeral type, so `t = x` inside `coerce(x: IntLiteral)` stays an `IntLiteral`. The sites:

- an untyped binding, top level and local, one variable or several (`scala_src/typechecker/impls/Decls.scala:252`, `:289`, `:343`, `:384`), through `defaultNumeral` (`impls/Functionals.scala:1016`): a numeral alone; each element of a tuple on its own; the branches of an `if` with `else`, a `case`, a block's last expression or a one-block `do`, when every result is a numeral, together into the narrowest default holding them all (`joinNumerals`, `joinInto`, `:1030`, `:1046`);
- a parameter or a typed place whose type holds the numeral without conversion and fixes no type, `Any`, `Object`, `Number`, where the default fits too (`defaultAtUnfixed`, `:1078`): in `checkApplicableWithoutInference` (`:490`), its `Any`-domain branch (`:512`), after the subtyping inference (`:279`), in the coercion attempt (`:410`), and at every typed binding, assignment, field and return through `STypeChecker.checkExpr` (`scala_src/typechecker/STypeChecker.scala:506`);
- a parameter or typed place whose type declares no coercion from the numeral's type but holds its default, as `Index` holds `ZZ32` (`defaultFits`, `:1093`; `STypeChecker.scala:510`, `Functionals.scala:411`, `:491`);
- a type parameter that numerals alone fix, with no expected type: before the subtyping inference (`preDefault`, `:1121`, called at `:198`), and as the coercion attempt's one choice for that parameter (`:385`), the narrowest default holding every value (`numeralDefault`, `:998`), with the attempt's ordinary choices as a fallback where the default finds no candidate (`:417-423`);
- a dotted receiver written as a numeral, where the default type has the member (`defaultReceiver`, `:1105`; called at `:1360` and `impls/Misc.scala:347`), the prototype's receiver rule, so the prelude's `(1).asNN32` keeps its numeral.

It
~~~~

## [S3] explorations/compile-ladder/rung-checker-expressions/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-expressions/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-expressions/REPORT.md:15-25, 8347 bytes, cut at 2500.

~~~~
## What changed and why

Each row in its own commit, its test with it, on the branch `wip/rung-checker-expressions` from dc5a8bd2c.

1. **R-1156, a `try` with a `finally` clause** (65aebf9ce). The `STry` case of `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Misc.scala` (`:799-850`) joined the finally block's type into the `try`'s, as its team comment said ('the resulting type is the join of try, catches, and finally', `:786` at dc5a8bd2c; `:755` at the team's a874948ac). It now checks the finally block at `()`, `checkExpr(b, Types.VOID, errorString("A finally clause"))` (`:844`), and types the `try` as the join of its block's and its `catch` clauses' types, as `Specification/basic/expressions/try.tex:87` ("The type of this expression block must be ()") and `:103` (the `try`'s type "is the union of the type of the try block and the types of all the right-hand sides of the catch clauses") give. The four numeral joins of `impls/Functionals.scala`, `tupleJoin` (`:1508`), `numeralResult` (`:1538`), `joinNumerals` (`:1561`) and `joinInto` (`:1594`), matched a `try` only without a `finally` clause (`STry(..., None)`); they now take one with a `finally` clause by its block and `catch` clauses and keep the clause, so `y = try 4 catch e Exception => 5 finally println("fin") end` binds the `ZZ32` 4. The team's `compiler_tests/Compiled9.af.fss`, `z := try ... finally 4 end`, is now refused at its finally clause; its `XXX9af.test` keeps the three errors and respells the third. Test: `compiler_tests/TryFinallyValueCompiled`, promoted from `XXXTryFinallyValueCompiled`, a link and a run with the block's value and the numeral case.
2. **R-1151, a numerals' array literal at a declared number array type, in part** (2e5c9aa0f). The `SArrayElements` case (`Misc.scala:887-`) typed the literal at the join of its elements' types, for numerals the union of their numeral types. A new member, `numeralsAtDefault` (`:994-1015`), converts each element of an outermost literal without static arguments whose every element is a numeral, through nested rows, into the narrowest default that holds them all, `Functionals.numeralDefault`, by the numeral's own coercion where its type is not already a subtype, as `Functionals.numeralInto` does; the case's own code then types the literal from the converted elements. To reach `numeralDefault`, `Misc`'s self type names `Functionals` (`:59`). Test: `one_library_tests/OneLibraryNumeralArrayLiteral`, a typecheck, with `g: RR64[3] = 
~~~~

## [S4] SKEPTIC.md, "Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)"

`facts-extract.sh 'doc:SKEPTIC.md#Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested)'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 504 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Finding 1, a defect of the change: R-1128's rebinding at an intersection breaks programs the base runs (fixed, contested) NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKE

## [S5] explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-numerals-meeting/REPORT.md:9-27, 4469 bytes, cut at 2500.

~~~~
## What changed and why

Fourteen of the section's seventeen rows are fixed, each test first, failing on the base and passing on the final tree; R-1362 and R-1370 were not started, and R-1390's fix was tried and withdrawn (below). One launch worked the rung.

| row | commit | member | test |
|---|---|---|---|
| R-1373 | 67429db1da | `numeralMeeting`'s fallback: the narrowest of the typed values' types, the default and their coercion targets that each typed value is substitutable for and each numeral converts into; else `numeralsAtDefault`, each numeral at its default and the join's type the join of the typed types and that default; `joinInto` coerces a typed result into the meeting type | `compiler_tests/TypecaseSelectorNumeralBesideValue` (promoted) |
| R-1381 | 8618e2aadd | `checkApplicableWithCoercion`: a type parameter that numerals alone fix takes their default also under an expected type, unless the declared return type mentions it other than as its whole type; that attempt is made without the expected type | `one_library_tests/XXXIdentityNumeralAtDeclaredTypeRefused` (refusal) |
| R-1380 | a8c7f28ed9, b82590b0f2 | `preDefault`: a tuple argument at a tuple parameter type stands element by element; `numeralMeeting` takes the element types of a typed tuple argument | `one_library_tests/PairOrderNumeralsOfTwoDefaults`; `PairOfNumeralsEqualsPair` and `OneLibraryRunPairWithNumeralsEquality` (promoted) |
| R-1375 | 028df7f6fd | `IntegerLiteralFoldingVisitor.written`: a negative radix-point constant written as one numeral under its minus, as a written `-0.5` is | `one_library_tests/FoldedNegativeConstantAtRR32` (promoted) |
| R-1374, R-1378 | 599ce9f8a0 | `STypeChecker.placedAt`: `foldedQuotientAt` reads the operands through their conversions, `roundedQuotientAt` rounds a quotient whose operands are not exact once into `RR64` or `RR32`, `arrayLiteralAt` checks a literal again at an array parameter type; the argument admission of `checkApplicableWithCoercion` and `checkApplicableWithoutInference` tries it last | `one_library_tests/OneLibraryFoldedQuotientBeyondBinding` (promoted), `ArrayLiteralArgumentWiderElement` |
| R-1379 | 1e1d09600b | `CoercionOracle.rejects`: a numeral coercion's domain excludes every type but a numeral type, so `ZZ64` is no less specific than `QQ` and the promotion of a `ZZ32` and a `ZZ64` finds `ZZ64`; `checkApplicableWithCoercion` reads a tuple argument at a tuple parameter element by element | `one_library_tests/InferTupleMixedWid
~~~~

## [S6] explorations/compile-ladder/rung-checker-numeral-places/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-numeral-places/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-numeral-places/REPORT.md:13-22, 4193 bytes, cut at 2500.

~~~~
## What changed and why

Six code commits on `wip/rung-checker-numeral-places`, each with its tests:

1. `73e7e6dc5b`, the leaf (R-1151, R-1334, R-1328). The numeral cases convert at an expected type that declares a coercion from the numeral type (`numeralAt`, `Misc.scala:1010`, called at `:492`, `:497`), by `buildCoercion` with its range check; out of range, the numeral stays and its place refuses it as before. `SArrayElement` and `SArrayElements` pass the expected array type's element type to their elements and rows (`:870`, `:906`, `arrayElementType` `:1017`). A negated numeral at a library type whose constant the code generator does not sign, `QQ`, takes the type's prefix minus on the coercion of the numeral as written (`CoercionOracle.scala:219`, `NumeralConversion.signedConstant` `:621`); the integer and float types keep the code generator's signed constant, so `-2147483648` at `ZZ32` is not a minus on an out-of-range 2147483648.
2. `75062cf8af`, every result position (R-963, R-1326). `STry` checks its block and catch clauses at the try's expected type (`Misc.scala:823`); `forAtomic` takes the expected type of an atomic block and an atomic or tryatomic expression (`:152`); a typecase's selector is a place that fixes no type (`:692`). A comprehension whose expected type is not itself its big operator's instance tries each of its static arguments (`Functionals.scala:686`), so `List[\RR64\]` gives `BIG <||>[\RR64\]`.
3. `5a25387c25`, one meeting rule (R-1295, R-1327, R-978, R-1325, R-1324). `numeralMeeting` (`Functionals.scala:1495`): every result a numeral, their narrowest default; else the typed results' join where each numeral converts into it; else the default where it holds each typed result; else none. `resultLeaves` (`:1586`) is the one collector of a join's results, in place of `joinNumerals` and the shape list of `numeralResult`, and adds `typecase` and `label` with its exits; `joinInto` rebuilds those two (`:1657`, `:1663`); `defaultNumeral` (`:1471`), the untyped array literal (`Misc.scala:1032`) and `preDefault`'s groups at a bare type parameter (`Functionals.scala:1777`, `:1791`) all meet by it; `mayDefault` reaches every join (`:1701`).
4. `e58a22eaf2`, R-980's and R-1316's checker halves. `NumeralConversion.infiniteDefaults` (`CoercionOracle.scala:754`), called once a component is checked beside `numberRefusals` (`impls/Decls.scala:88`), refuses each radix-point numeral still at its own type that rounds to an infinity at `RR64`. `foldedQu
~~~~

## [S7] rung-return-rule-object/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-return-rule-object/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 383 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-return-rule-object/REPORT.md#Decisions            NOT FOUND: no such file: rung-return-rule-object/REPORT.md
Not found (1): doc:rung-return-rule-object/REPORT.md#Decisions -> no such fil

## [S8] explorations/compile-ladder/rung-return-rule-object/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-return-rule-object/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-return-rule-object/REPORT.md:12-18, 3252 bytes, cut at 2500.

~~~~
## What changed and why

**The rule as built** (`OverloadingOracle.scala:114-122`, `:136-167`). `satisfiesReturnTypeRule(f, g)` builds, for `f` more specific than `g`, the special arrow `ra` over `f`'s static parameters and the static parameters of `g` that the domains do not force (the "kept" ones), with the domain `d1 ∩ d2` and `g`'s return type, and asks whether `f`'s arrow is a subtype of `ra`. Before this rung every instance of a kept parameter was compared. Now `meetingInstances(d1, d2, kept)` reads `g`'s domain `d2` and return type first: where a kept type parameter `T` of `g` is a whole parameter type of `d2` (the whole domain, or one element of its tuple) and `f`'s domain `d1` has an object type `C` at that position, `T` is replaced by `T ∪ C` in `d2` and in `g`'s return type. An object type is a `TraitType` whose index is an `ObjectTraitIndex`, with or without static arguments, or the self type of one. Where `T` stands at several positions, the union takes each object type found there. Nothing else is changed: a kept parameter inside a static argument, as `T` in `List[\T\]`, a size, a parameter whose position in `d1` is a trait, a tuple or an arrow type, and a domain with varargs or keywords are read as before.

**Where the paper's condition is read.** The paper counts the instances `U -> V` of the special arrow with `U` not `Bottom` (`Papers/Types/overloading-check.tick:180`). At a position where `f` has the object type `C` and `g` has `T`, the instance's domain holds `C ∩ T`. Below an object type there is only the object (`Specification/basic/types-vals-vars.tex:288`), so `C ∩ T` is not `Bottom` exactly where `C` is a subtype of `T`. The instances with `C <: T` are exactly the types `T ∪ C` for `T` within its bound (each such instance `T'` equals `T' ∪ C`; `f` more specific than `g` puts `C` within the bound). So the substitution keeps every instance whose domain can meet, and drops only instances whose domain is `Bottom`: the rule accepts no pair that the paper's rule refuses. It is one sufficient reading of "not `Bottom`", at object types only; the instances it still compares without need are those that only a `comprises` clause, a tuple type or a function type shows empty.

**The dispatcher's return** (`OverloadSet.java:1800`, `:1830`, `:1947`, `:1958-1971`). With the checker's repair alone the pair compiled and the run died as the class of the generic declaration's instance loaded: the dispatcher of `ident[\Square\]` holds the a
~~~~

## [S9] explorations/compile-ladder/rung-library-scalar-float/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-scalar-float/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-scalar-float/REPORT.md:15-23, 2134 bytes.

~~~~
## 1. What changed and why

**R-1343, `strToFloat`'s exponent** (`Library/FortressLibrary.fss:4905-4922`). The base summed the code points of every character but a sign and the point, so `E`, `-` and the exponent's digits were read as digits, with no error: `strToFloat("4.760494799422893E-5")` was 4.760494799422895. The function now splits the string at the first `E`, else the first `e`, into a mantissa and an exponent read by `strToInt` (which reads `+` and `-` as the sign); it sums the mantissa's digits into an exact `ZZ` as before, and divides by `10^(|frac| - ex)` or multiplies by `10^ex` into one exact `QQ` quotient before its one `.asRR64`. A string without `E` or `e` takes the old path unchanged.

**R-1355, fork L1's refusal** (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:489-527`, `:529-556`). Section 3.

**R-1342, the sized scalar extension** (`Library/FortressLibrary.fsi:2867-2890`, `Library/FortressLibrary.fss:3313-3343`). `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, either way round, eight declarations in the api's scalar extension block, its comment rewritten, and eight bodies in the component after `Matrix`'s scalar `DOT` and juxtaposition, each `cast[\Matrix[\T,n,m\]\](me.map[\T\](fn (e: T): T => e + other))` and alike, the form of `Matrix`'s own `+`, `-` and `scale` (`Library/FortressLibrary.fss:3132-3137`). `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, `Matrix`'s own bound, with `StandardMin[\T\]` or `StandardMax[\T\]` added for `MIN` and `MAX`. The eight at a `Vector[\T,n\]` are left out: section 4. The block's note on `-` (`Library/FortressLibrary.fsi:2875-2877`) now says that `-` is the only operator whose two orders differ, as the block holds sixteen.

**R-1263, `String`'s `||`** (`Library/FortressLibrary.fsi:2658-2660`). The api's trait `String` declares `opr ||(self, b:(Any,Any,Any,Any)):String` and the five- and six-element forms, the component's three (`Library/FortressLibrary.fss:4727-4732`). `FlatString`, compiled against the api, now implements them, and the compiled `println(a: Any)`'s `"" a` finds them.
~~~~

## [S10] explorations/compile-ladder/rung-tests-move-other/REPORT.md, "What changed, and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tests-move-other/REPORT.md#What changed, and why'`

explorations/compile-ladder/rung-tests-move-other/REPORT.md:9-209, 21619 bytes, cut at 2500.

~~~~
## What changed, and why

The section asked five steps, each its own commit, in its order:

| step | commit | what |
|---|---|---|
| 1, 2 | `81aaeea8cc` | 27 test files of `other_compiler_tests/` and 4 of `library_tests/`, with their programs and helpers (120 files), moved by `git mv` into `one_library_tests/`, after they ran there under the one library at their old place |
| 1, 2 (skeptic) | `50af132a61` | `other_compiler_tests/Go.test` and `library_tests/IntConversionsRungW.test`, with their seven programs (9 files), moved back by `git mv`: clause 5 keeps them (`explorations/coordinator/FACTS.md:161`; `explorations/fortress-gap-ledger.md:828`), so 26 and 3 test files, 111 files, stay moved |
| 3 | `2560b56305` | R-343: `one_library_tests/XXXExportVarRungX.test`, an in-place expected failure of `compiler_tests/ExportVarRungX`, which stays (decision 1) |
| 3 | `fe102ac3c2` | R-1000: `library_tests/RR64FunctionsRungF` moved as `one_library_tests/XXXRR64FunctionsRungF` |
| 3 | `0fe06b07c8` | R-661: `compiler_tests/XXXStridedRangeRungT` moved, keyed on the one library's failure |
| 3 | `95bfb91765` | R-701: `compiler_tests/XXXVarargsContractUse` moved, keyed on the one library's failure |
| 4 | `406df08da8` | step 7's list: 107 lines turned from `prelude` to `one` |
| 5 | `ff0ba997b8` | R-1277: `one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test` |
| 5 | `2e1a1e0b49` | R-747: `one_library_tests/XXXOneLibraryEmptyLoop.test` |
| 5 | none | R-1482: no file, the harness cannot run a program named in place |

The goal: the prelude's compiled tests that pass under the one library as written run there, the four real gaps of the tracks and step 7's three are held under the one library as expected failures where the harness can name them, and step 7 runs under the one library each listed program that passes there. A move fixes nothing, so no test comes first (the curator's ruling of 01:42 UTC on 2026-12-16, in P-102's history; the batch record's section 3, "The rulings on tests written first"). What shows the goal met: each moved test passing at its old place under the one library before the move (below), each expected failure seen through the harness, the 107 programs by the gate's own driver, and, after the merge, the gate's onelibrary track, its summed count of the four compiled tracks, and its step 7.

### The lists (step 1)

`tmp/rung-tests-move-other/movelist.py`, quoted whole in the appendix, applies the move's rule's nine clauses to each `.test` file 
~~~~

## [S11] explorations/compile-ladder/rung-round-half-even/REPORT.md, "What landed"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-round-half-even/REPORT.md#What landed'`

explorations/compile-ladder/rung-round-half-even/REPORT.md:9-23, 1228 bytes.

~~~~
## What landed

Two tokens, one in each of the interpreter's two float `round` natives:

- `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/Float.java:384`, in `class Round extends R2L` (`:382-386`): `return Math.round(x);` becomes `return (long) Math.rint(x);`.
- `ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/RR32.java:326`, in `class Round extends F2L` (`:324-328`): `return (long) Math.round((double) x);` becomes `return (long) Math.rint((double) x);`.

And two new interpreter tests:

- `ProjectFortress/tests/RoundHalfEvenRungR.fss`: 21 assertions and a closing `PASS`, the rung's gate.
- `ProjectFortress/tests/XXXRoundNearTieNumeral.fss`, added in the repair round: four assertions of the specification's answers for four numerals near a tie, an expected failure today. It is the home-2 gate of the numeral defect the first skeptic measured (see "The numeral defect measured by the first skeptic").

`testSystem` goes from 384 to 386 tests (see "What else it touches").

Nothing else was edited: not `Floor`, `Ceiling`, `ICeiling`, `IFloor`, `Truncate` or `RawBits`, not the declarations in `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:190-191` and `:341-342`, and not the compiled path.
~~~~

## [S12] explorations/compile-ladder/rung-library-saturating-operators/REPORT.md, "6. The prelude (step 4)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-saturating-operators/REPORT.md#6. The prelude (step 4)'`

explorations/compile-ladder/rung-library-saturating-operators/REPORT.md:197-250, 7406 bytes, cut at 2500.

~~~~
## 6. The prelude (step 4)

On `ZZ32`, `ZZ64`, `NN32` and `NN64` each box spelling now binds its operation's saturating helper and each dot spelling the wrapping one, by swapping the helper that each declaration already named with its sibling's: every helper was imported and used before, and is after. `BOXCROSS` becomes `BOXTIMES`, over the saturating product, and `DOTCROSS` becomes `DOTTIMES`, over the wrapping one, on `ZZ` too, where both remain the plain product. No declaration is added; no other line changes; `grep` finds no prelude body that calls one of these spellings. Each line, before and after (`NN32` and `NN64` shown by their helper inside the prelude's `jMake...` conversions):

- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`:
  - `:129` `opr BOXCROSS(self, other:ZZ): ZZ` -> `opr BOXTIMES(self, other:ZZ): ZZ`
  - `:130` `opr DOTCROSS(self, other:ZZ): ZZ` -> `opr DOTTIMES(self, other:ZZ): ZZ`
  - `:173` `opr BOXCROSS(self, other:ZZ64): ZZ64` -> `opr BOXTIMES(self, other:ZZ64): ZZ64`
  - `:174` `opr DOTCROSS(self, other:ZZ64): ZZ64` -> `opr DOTTIMES(self, other:ZZ64): ZZ64`
  - `:236` `opr BOXCROSS(self, other:ZZ32): ZZ32` -> `opr BOXTIMES(self, other:ZZ32): ZZ32`
  - `:237` `opr DOTCROSS(self, other:ZZ32): ZZ32` -> `opr DOTTIMES(self, other:ZZ32): ZZ32`
  - `:292` `opr BOXCROSS(self, other:NN32): NN32` -> `opr BOXTIMES(self, other:NN32): NN32`
  - `:293` `opr DOTCROSS(self, other:NN32): NN32` -> `opr DOTTIMES(self, other:NN32): NN32`
  - `:352` `opr BOXCROSS(self, other:NN64): NN64` -> `opr BOXTIMES(self, other:NN64): NN64`
  - `:353` `opr DOTCROSS(self, other:NN64): NN64` -> `opr DOTTIMES(self, other:NN64): NN64`
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`:
  - `:536` `opr BOXCROSS(self, other:ZZ): ZZ = BItoZZ(jAPMul(ZZtoBI(self),ZZtoBI(other)))` -> `opr BOXTIMES(self, other:ZZ): ZZ = BItoZZ(jAPMul(ZZtoBI(self),ZZtoBI(other)))`
  - `:537` `opr DOTCROSS(self, other:ZZ): ZZ = BItoZZ(jAPMul(ZZtoBI(self),ZZtoBI(other)))` -> `opr DOTTIMES(self, other:ZZ): ZZ = BItoZZ(jAPMul(ZZtoBI(self),ZZtoBI(other)))`
  - `:586` `opr BOXMINUS(self): ZZ64 = jLongWrappingNeg(self)` -> `opr BOXMINUS(self): ZZ64 = jLongSaturatingNeg(self)`
  - `:587` `opr DOTMINUS(self): ZZ64 = jLongSaturatingNeg(self)` -> `opr DOTMINUS(self): ZZ64 = jLongWrappingNeg(self)`
  - `:589` `opr BOXPLUS(self, other:ZZ64): ZZ64 = jLongWrappingAdd(self,other)` -> `opr BOXPLUS(self, other:ZZ64): ZZ64 = jLongSaturatingAdd(self,other)`
  - `:590` `opr DOTPLUS(self, other:ZZ64): 
~~~~

## [S13] explorations/compile-ladder/rung-checker-overriding-export/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overriding-export/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-overriding-export/REPORT.md:11-19, 2642 bytes, cut at 2500.

~~~~
## What changed and why

Commits on `wip/rung-checker-overriding-export`, in order:

1. `e7f8a7c74`, R-1094 (first launch). `checkOverridingReturnType` read a dotted method's receiver from the index's self type, the meet `T & X` of a self-typed or comprising trait, so at equal parameter types it refused an object's narrower return type. It now reads each receiver as the type that declares it, as `getterArrow` reads a getter's: `declaredReceiverArrow`, `OverloadingChecker.scala:241-250`, called at `:871`. The exclusion test keeps the meet (P-157). Appendix I's two sentences that stated the departure are out.
2. `23ee127db`, R-1107. `STypesUtil.providedAndOverridden` (`STypesUtil.scala:1701-1781`) compared an `override` with a declaration that the type inherits through a conditional `extends` entry without the entry's `where` clause, so `override f(x: ZZ32)` in `trait G[\T\] extends A[\T\] where { T extends ZZ32 }` overrode nothing of `A`'s `f(x: T)`. It now reads what an entry brings under the entry's conditions on the type's static parameters (`heldFor`, `:1743-1751`, from `TypeAnalyzer.conditionalParents`), and keeps a declaration out only where an own declaration excludes it under each entry that brings it (`:1762-1772`). Appendix I's clause that stated the refusal is out.
3. `38fa5fb24`, R-1108 and R-570, one mechanism. The per-provider loop visited only `compilation_unit.typeConses`. It now also visits each object expression of a component (`OverloadingChecker.scala:484-499`), found with the static parameters of the declarations that enclose it (`objectExpressions`, `:548-567`, as `TypeHierarchyChecker`'s finders read them), its methods gathered from its index (`IndexBuilder.buildObjectExprIndex`) as `allMethods` gathers a named type's (the new overload `STypesUtil.allMethodsOfObjectExpr(oi, analyzer)`, `STypesUtil.scala:1947-1958`). The loop's checks moved, unchanged, into one method, `checkProvider` (`OverloadingChecker.scala:527-543`), which both visits call. `providedAndOverridden` takes the index of a type that the trait table does not know (`self`, `indexOf`, `STypesUtil.scala:1713-1714`). The receiver of an object expression's own declaration is the object expression's type, its methods' self type (`receiverOf`, `OverloadingChecker.scala:254-263`): without it the Return Type check, which now reads declaring types, crashed on the first object expression that redeclares an inherited getter or dotted method, 'Not in the trait table: <object express
~~~~

## [S14] explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-conditional-parents/REPORT.md:11-22, 4627 bytes, cut at 2500.

~~~~
## What changed and why

Commits, in order, each a row with its test:

1. `84c0217f7d`, R-1240. `TypeAnalyzer.ancestors` (`TypeAnalyzer.scala:1049-1053`) went through `parents`, which drops every conditional entry (`:981-986`), so a conditional parent was an ancestor at no instance. It now adds `heldConditionalParents(t)` (`:1044-1045`): each conditional parent whose constraints hold at the instance, each constraint read by `holds` (`:1039-1040`) through the subtype relation's own `condition` (`:1029-1035`, its bound parameter widened from `BaseType` to `Type`), a constraint on a type variable that the analyzer does not bind held, as there. Instantiation exclusion's `checkP` (`:553-565`) and the overloading checker's `above` (`OverloadingChecker.scala:146-152`) read it, unchanged. Test: `compiler_tests/XXXConditionalParentExclusionChecker` promoted to `ConditionalParentExclusionChecker` (`.fss` renamed, `.test` rewritten): a link and a run that prints `3`, `run_out_equals=3\n`.
2. `da09461552`, R-1302. Run once after commit 1, the expected-failure test still showed the refusal (below), so the fix is in `checkProvider` (`OverloadingChecker.scala:527-608`). It checked every declaration a provider provides with one oracle at the provider's static parameters. It now walks the provider's hierarchy once (`reach`, `:544-569`), noting for each declarer the sets of conditional entries' constraints under which the provider reaches it; the readings are the closure of those sets under union (`:576`); for each name, the declarations provided in each reading are checked together, with the reading's constraints holding (an analyzer extended by them as a where clause, `:570-573`, `:586-589`, as `heldFor` builds it), a reading that adds no declaration skipped, and a pair refused in an earlier reading reported once (`:598-601`). `typeAnalyzer` and `staticParamsInScope` are swapped for the reading and restored, so `toFunctionalMethodArrows` and the overload memo's key read them. Test: `compiler_tests/XXXOverloadConditionalExtensionChecker` promoted to `OverloadConditionalExtensionChecker`, a typecheck that passes.
3. `98de856308`, R-1252. `TypeAnalyzer.excludesClause` (`:1088-1103`) gathered the `excludes` clauses of every `extends` entry, so a type inherited a conditional parent's clause at every instance. It now follows `parents` only (`:1097`), so its memo (`TraitTable.memoExcludesClause`) stays a function of the type, and the exclusion test's `checkEC` (`:531-538`) reads
~~~~

## [S15] SKEPTIC.md, "The fix"

`facts-extract.sh 'doc:SKEPTIC.md#The fix'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 312 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The fix                                     NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The fix -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 1

## [S16] explorations/compile-ladder/rung-checker-small-gaps/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-small-gaps/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-small-gaps/REPORT.md:11-20, 4071 bytes, cut at 2500.

~~~~
## What changed and why

Four gaps of the compiled checker, repaired in the order the brief gives, each test first.

1. **R-1060, a block's numeral at an untyped binding** (commit 9df73b2d1b). The checker's default for a numeral at a place that fixes no type (`defaultNumeral`, `Functionals.scala:1259`) finds the numerals in a join's result positions through `joinNumerals`, and a tuple of them through `tupleJoin`. Neither had a case for a local declaration or a local function, whose body holds the rest of the block, so `x = do k: ZZ32 = 3; 4 end` left `x` a `NaturalNumeral[\1,10,4\]`, and `y: ZZ32 = x` died at run time. `joinNumerals` now reads a `LetExpr`'s body (`Functionals.scala:1332-1333`), and `tupleJoin` a `LocalVarDecl`'s and a `LetFn`'s (`:1290-1294`), as `numeralResult` (`:1317`) and `joinInto` (`:1373-1376`) do since R-1014's repair. The precedent's file has four members that walk a join's result positions; it repaired two, and this rung the other two.
2. **R-1005, a subscript followed by a superscript** (commit d7ec58bdf3). The parser builds a `MathPrimary` of two or more math items for `x[5]^2`, and the checker reassociates it (`Operators.scala`, `checkExprOperators`, case `SMathPrimary`). Where every item applied in turn to the front, the reassociation left one application and no element after it; the checker then tried a juxtaposition of that one element, which no declaration takes, and returned the application unchecked, so the compile stopped: 'Result of typechecking still contains intermediate nodes.' The checker now checks that one application at the expected type (`Operators.scala:360-362`). With that, the code generator stopped on the subscript: 'Should not be a subscriptExpr here in codegen!' (`compiler/codegen/CodeGen.java:5729`), because the desugaring before the checker writes every subscript expression as a call of the subscript operator's method (`AssignmentAndSubscriptDesugarer.scala:75-80`) and the reassociation wrote a subscript expression. The reassociation now writes the call as the desugarer does (`Operators.scala:313-321`). The same repair compiles a subscript after a subscript, `g[1][2]`, which stopped the compile with the same message on the base (probe below), and `Maker.f()[5]^2`.
3. **R-1029, a local tuple binding's declared name** (commit 102b1cd1fc). Where only some names of a local tuple binding declare a type and the right side is no tuple expression of as many elements, the checker typed the other names from the r
~~~~

## [S17] explorations/compile-ladder/rung-checker-small-defects/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-small-defects/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-small-defects/REPORT.md:11-22, 4465 bytes, cut at 2500.

~~~~
## What changed and why

Each row has its own commit, test first; the test and the fix share it.

1. **R-842, commit f7638f1582.** `ExportChecker.scala:893-955` adds `fieldByAccessors`, `standsForField`, `needsSetter`, `isGetterFor` and `isSetterFor`. `handleOne` (`:851-853`) takes an api field that is not `hidden` as met when the component has a getter of each name, with no static or value parameters and the field's type, and, where the field is `settable` or `var`, a setter of that name with one value parameter of the field's type and no return type or `()`; `allAbstractsMadePublic` (`:811`) takes such a getter or setter as declared by the api's field. A `hidden` field keeps today's match, by a field. The base refused the pair twice: 'due to different field x' and 'Asbtract method x @ ... is not declared in the API'. Tests: `ExportFieldByGetter` (promoted from `XXXExportFieldByGetter`; its api and component gain `mk(): T` and `object O`, for the client), `ExportFieldByGetterRead` (a client of the api reads `mk().x` through the getter, compiled and run: 7, PASS), `ExportSettableFieldByAccessors`, `XXXExportSettableFieldGetterOnly` (a settable field with a getter alone stays refused).
2. **R-768, commit b5b545755f.** `equalStaticArgs` (`ExportChecker.scala:671-682`) gains an `SBoolArg` case, through the new `equalBoolExprs` (`:685-691`: two `BoolBase`s by value, two `BoolRef`s by name), and an `SOpArg` case by `equalIdOrOps`, each with `lifted`; dimension and unit arguments stay unequal, R-26. The header's list of ignored static arguments (`:73-74`) now names only `DimArg` and `UnitArg`. The `opr` case was tested first: `ExportOprStaticArg` was refused on the base ('does not define all declarations in ExportOprStaticArg'), so the case was built. Tests: `ExportBoolStaticArg` (promoted), `ExportOprStaticArg`, `XXXExportBoolStaticArgDiffers`.
3. **R-839, commit 3ed03028ca.** `equalOptListParams` (`ExportChecker.scala:722-734`), used only for an object's header (`:372`, `:753`), compares the two lists' parameter names in order by `equalNames`; functions keep `equalListParams`. Tests: `XXXExportValueParameterNames`, `XXXExportValueParameterNamesSwapped`; `ExportVarObjectParameter` stays green.
4. **R-1074, commit f6cc06a073.** `joinNumerals` (`Functionals.scala:1476-1477`) gains `case STry(_, body, catchC, _, None) => all(body :: <the catch clauses' bodies>)`. Tests: `NumeralEndsUntypedTryCompiled` (promoted, now `link` and `run`), and `NumeralTryAfterDeclarati
~~~~

## [S18] explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-dispatch-components/REPORT.md:24-40, 7990 bytes, cut at 2500.

~~~~
## 1. What changed and why

**Step 1, the strike (P-182).** `Library/FortressLibrary.fsi` loses `print`, `println` and `errorPrintln` at `Number` and at `Boolean`, six lines (base `:2737-2742`); nothing else of the library changes. A compiled print of a number or a boolean now names `println(Any)`, which the component implements (`Library/FortressLibrary.fss:4816`). `one_library_tests/XXXOneLibraryRunHalf.test` is promoted to `OneLibraryRunHalf.test`, its key `run_out_contains=1/2`, what walk prints for `println(q)` at `q: QQ = 1/2`; `XXXOneLibraryRunVarargs.test`, run once after the strike, passed ('Did not see expected failure', printing 4, 2, 2 and 0, as walk does) and is promoted to `OneLibraryRunVarargs.test`, its key `run_out_contains=REACHED\n4\n2\n2\n0`.

**Step 2, R-1098: a call of an api declaration that the cover drops.** The cover moves out of `uncoveredDeclarations` into helpers of the object `ExportChecker` (`ExportChecker.scala:613-672`): `coveredBy` (`:625`), `uncoveredIn` (`:642`) and the public `uncoveredAbove(ta, fns, d)` (`:656`), which answers, where the cover drops the declared function `d` of an api's functions of one name, the uncovered declared function that covers `d`, the most specific and first by place among several, else null. The export check reads `uncoveredIn` through `uncoveredDeclarations`; the code generator reads `uncoveredAbove`, so the two cannot drift. In the code generator (`CodeGen.java:1861-1949`): `callStaticSingleOrOverloaded` asks `coveredApiCallTarget(x)` (`:1894`), which, for a call without static arguments that names one api declaration, asks `apiDeclarationAbove(api, d)` (`:1920`, memoised per declaration); where it answers `w`, the call is `INVOKESTATIC` at `w`'s descriptor (`NamingCzar.jvmSignatureFor(w, api)`) and its result is cast to the call's range where the two return descriptors differ, as `forwardToPrincipal` casts. The checker's choice and the call's type stay `d`'s. The arms of a caller's overload method name through the same helper: `OverloadSet.CallTargets` (`OverloadSet.java:2800`), set on the caller's `AmongApis` by `for_RewriteFnOverloadDecl` (`CodeGen.java:9021`) and shared by its subsets (`OverloadSet.java:2900`); `AmongApis.invokeParticularMethod` (`:2820-2860`) calls `w`'s method at `w`'s descriptor and casts back to the arm's return type (`NamingCzar.jvmBoxedTypeName`). No forwarder method is built. Not reached (`plainForCover`, `CodeGen.java:1938`): a functional method, a generic decl
~~~~

## [S19] explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md, "3. C151, the generic cover: R-1332 and R-1333"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md#3. C151, the generic cover: R-1332 and R-1333'`

explorations/compile-ladder/plan-39/probes/owed-rows/REPORT.md:65-85, 2164 bytes.

~~~~
## 3. C151, the generic cover: R-1332 and R-1333

**Why the check misses it.** `ExportChecker.returnBelow` answers true wherever either declaration has static parameters (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:634-635`). So at a generic declaration the cover reads only the Return Type Rule's clause, not the return clause.

**R-1332, C151's reproducer.** The api `ExportCoverGenericWiderReturn.fsi` declares `f(x: ZZ32): ZZ32` and `f[\T\](x: T): Object`. Its component declares only `f[\T\](x: T): Object = "str"`.

    prelude: compile ExportCoverGenericWiderReturn.fss  ->  exit 0, no error
    prelude: compile XXXExportCoverWiderReturn.fss (R-1266's plain pair, copied)
                                                        ->  'does not define all declarations in ... Missing declarations: {f(x:ZZ32):ZZ32 ...}', exit 255
    prelude and one: link ExportCoverGenericWiderReturnUse.fss; run
                                                        ->  REACHED, then 'NoSuchMethodError: 'FZZ32 ExportCoverGenericWiderReturn.f(FZZ32)'', exit 1
    walk ExportCoverGenericWiderReturnUse.fss           ->  REACHED, then 'RHS expression type String is not assignable to LHS type ZZ32', exit 1

The check accepts the generic version but refuses the plain one. `Object` is below `ZZ32` at no instance, so any reading of `source-code.tex:356-361` refuses this program.

**R-1333, the second gap.** The `NoSuchMethodError` shows even without a wider return type. `GenericCoverCallApi.fsi` declares `f(x: ZZ32): ZZ32` and `f[\T\](x: T): T`; its component declares only `f[\T\](x: T): T = x`.

    prelude and one: link GenericCoverCall.fss; run  ->  REACHED, then 'NoSuchMethodError: 'FZZ32 GenericCoverCallApi.f(FZZ32)'', exit 1
    walk GenericCoverCall.fss                        ->  REACHED / 4, exit 0

The export check's cover drops the api's `f(x: ZZ32)`. But `CodeGen.apiDeclarationAbove` answers null wherever either declaration is not plain (`plainForCover`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1920-1944`). So the call names the dropped declaration, which the component does not have.
~~~~

## [S20] explorations/compile-ladder/rung-checker-c5-forms/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-c5-forms/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-c5-forms/REPORT.md:17-54, 8384 bytes, cut at 2500.

~~~~
## 1. What changed and why

Five commits of code, each with its test, and one commit of a test alone:

| Row | Commit | Fix, by file and member |
|---|---|---|
| R-837 | `ea97aa4fd4` | `Thunker.scala`: `Thunker.typedFields` (new) types each field that leaves out its type from its initializer, by a try checker that sees the object's value parameters and the fields before it; the thunk walk's object case extends its checker with these names in place of the refusal 'Must provide type for initializer', and puts the type as the thunk of the field's implicit getter. `impls/Decls.scala`, the object case of `checkDecls`: the methods' checker is extended with `Thunker.typedFields`, and each later field's checker with the type that the field's own check gives it. |
| R-1174 | `acf75742e3` | `impls/Functionals.scala`: the method-invocation case's body moves, unchanged, into `checkMethodInvocation`; before it, `subscriptAssignmentAtOneIndex` (new) tries a subscripted assignment of two or more subscripts as written, and where it does not check, checks `a._[_]:=((v, (p, q)))`, whose argument fits a declaration that takes one index. |
| R-1341 | `2e1ff85998` | `ApiTypeExtractor.scala`: `forParams` types the plain parameters from the api's tuple elements and keeps a varargs parameter as written. |
| R-1339 | `f6a2731832` | `impls/Functionals.scala`: `retypedApplication` runs its candidates a second time, as `counted(true)`, where none counts at first, a generic candidate's parameter types instantiated also by the first types of the arguments checked again that are calls. |
| R-1332 | `aed4b72afa` | `ExportChecker.scala`: `returnBelow` reads, where either declaration has static parameters, the covering declaration's return type at the instance that the covered one's parameter types give it (`returnBelowAtInstance`, new). |
| R-1350 | `2cff389f21` | none: the expected failure `compiler_tests/XXXObjectExpressionFieldWithoutType`. |

**R-837.** An object's field may be written `BindIdOrBindIdTuple = Expr` (`Specification/basic/objects.tex:264`), "syntactically identical to a top-level variable declaration ... with the same meanings attached" (`:295-297`), so its type is its initializer's, as a variable's is. Three places bound the field from its untyped lvalue: the thunk walk threw 'Must provide type for initializer' (`Thunker.scala:91` at the base), and the declaration check extended the methods' and the later fields' checkers with it (`impls/Decls.scala:162-165` and `:178` 
~~~~

## [S21] Specification/basic/traits.tex, "Abstract Field Declarations"

`facts-extract.sh 'doc:Specification/basic/traits.tex#Abstract Field Declarations'`

Specification/basic/traits.tex:722-892, 5798 bytes, cut at 2500.

~~~~
\section{Abstract Field Declarations}
\seclabel{abstract-fields}

\begin{Grammar}
\emph{AbsFldDecl}
&::=& \option{\emph{AbsFldMods}} \emph{AbsFldWTypes}\\
&$|$& \option{\emph{AbsFldMods}} \emph{BindIdOrBindIdTuple} \EXP{\mathrel{\mathtt{:}}} \emph{Type}\EXP{...}\\
&$|$& \option{\emph{AbsFldMods}} \emph{BindIdOrBindIdTuple} \EXP{\mathrel{\mathtt{:}}} \emph{TupleType}\\

\emph{AbsFldWTypes} &::=& \emph{AbsFldWType} \\
&$|$& \texttt{(} \emph{AbsFldWType}(\EXP{,} \emph{AbsFldWType})$^+$ \texttt{)}\\

\emph{AbsFldWType} &::=& \emph{BindId} \emph{IsType}\\

\emph{AbsFldMods} &::=& \emph{AbsFldMod}$^+$\\

\emph{AbsFldMod} &::=& \emph{ApiFldMod} $|$ \KWD{wrapped} $|$ \KWD{private}\\

\emph{ApiFldMod} &::=& \KWD{hidden} $|$ \KWD{settable} $|$ \KWD{test}\\

\end{Grammar}


Traits may also include abstract field declarations that are implicit
declarations of abstract getter methods.
Syntactically, an abstract field declaration consists of an optional
sequence of modifiers followed by the field name, followed by the token
`\EXP{\COLONOP}', and the type of the field.


By default, a field declaration implicitly
declares a getter method for the field unless there is an explicit
getter declared in the enclosing trait.
An implicit getter method takes no arguments, has the same name as the
field, and has a return type equal to the field type.  When called, the
implicit getter returns the value of the field when called.




Abstract field declarations can include the following special modifiers:
\paragraph{\KWD{hidden}:}
A field declaration with the
modifier \KWD{hidden} has no implicit getter method.


\paragraph{\KWD{settable}:}
A field declaration with the modifier \KWD{settable} has an implicit
setter method unless there is an explicit setter declared in the enclosing
trait.  An implicit setter method takes a parameter
(with no default expression) whose type is the type of the field, and
returns \EXP{()}. When called, the implicit setter rebinds the
corresponding field to its argument.
If a field declaration includes the modifier  \KWD{settable} and
\KWD{hidden}, only an abstract setter is declared.
%
If a field declaration includes the modifier \KWD{hidden} without
\KWD{settable}, it is a static error.
If an abstract field declaration includes the modifier \KWD{settable},
it is mutable.
Because the \KWD{settable} modifier implies \KWD{var}, and
the \KWD{var} modifier without \KWD{settable} only affects implementations,
abstract field declarations do not include the \KW
~~~~

## [S22] explorations/compile-ladder/rung-natives-integers/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-integers/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-natives-integers/REPORT.md:11-26, 3902 bytes, cut at 2500.

~~~~
## What changed and why

P-58 has each native binding's string name a static helper of `nativeHelpers/`, step by step, checked by the compiled checker from the step that moves it; F-299 has walk load such a string beside its glue classes and raise a helper's `DivisionByZero` or `IntegerOverflow` as the library's own. This rung moves the next 36, in `Library/FortressLibrary.fss` only, one string per binding, the planner's `explorations/compile-ladder/plan-24/probes/rung-Z.patch` taken as it is (`git apply` on the base, 36 lines changed for 36):

- trait `ZZ64` (`:831-905`), 20: `=` and `<` on `simpleLongArith.longEQ` and `longLT`; the prefix `-` and `DOTMINUS` on `longOverflowingNeg` and `longWrappingNeg`; `+`, `DOTPLUS`, the infix `-` and `DOTMINUS` on `longOverflowingAdd`, `longWrappingAdd`, `longOverflowingSub` and `longWrappingSub`; `DOT`, `TIMES` and juxtaposition on `longOverflowingMul`, `DOTTIMES` on `longWrappingMul`; `DIV` on `longOverflowingDiv`; `BITAND`, `BITOR`, `BITXOR` and `BITNOT` on `longBitAnd`, `longBitOr`, `longBitXor` and `longBitNot`; `narrow` on `simpleIntArith.longWrappingToInt`; `unsigned` on `simpleUnsignedLongArith.makeNN64FromZZ64WithSpecialCompilerHackForNN64ResultType`; `big` on `simpleArbitraryPrecisionArith.makeZZfromZZ64`.
- trait `ZZ` (`:1007-1076`), 16, all of `simpleArbitraryPrecisionArith`: `=` on `eq`; the prefix `-` and `DOTMINUS` on `neg`; `+` and `DOTPLUS` on `add`; the infix `-` and `DOTMINUS` on `sub`; `DOT`, juxtaposition, `TIMES` and `DOTTIMES` on `mul`; `DIV` on `div`; `BITAND`, `BITOR`, `BITXOR` and `BITNOT` on `and`, `oor`, `xor` and `not`.

28 helpers in all. Left on their glue classes, as the brief has them: `ZZ64`'s `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE` (rung K), `LSHIFT`, `RSHIFT`, `^` and `partitionL` (`:873-899`); `ZZ`'s `cmp`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `LSHIFT`, `RSHIFT`, `shift`, `^`, `narrow` and `widen` (`:1020-1084`). None of the 36 is left on its glue class.

`longOverflowingDiv` raises `fortress.CompilerBuiltin$DivisionByZero` at a zero divisor (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleLongArith.java:78-82`), and so does `div` (`simpleArbitraryPrecisionArith.java:42-45`); walk's loader raises that as the library's `DivisionByZero` (`ProjectFortress/src/com/sun/fortress/interpreter/glue/StaticNativeApp.java:186-192`). So `ZZ64`'s and `ZZ`'s `DIV` by zero now throw `DivisionByZero`, which a `catch` sees, as the specification says. The glue classes they replace divide with
~~~~

## [S23] explorations/compile-ladder/rung-natives-unsigned/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-unsigned/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-natives-unsigned/REPORT.md:11-22, 3582 bytes, cut at 2500.

~~~~
## 1. What changed and why

The commits, on `wip/rung-natives-unsigned` from `97a416b18`: `e38365e40` the tests first; `114e35c29` the fix; `776a4e5d9` the two tests of the rewrite's limits; the commit of this report and `record.md`.

The planner's `explorations/compile-ladder/plan-25/probes/rung-U.patch`, applied as it stands (`git apply`, one warning for the file's own space-then-tab indent at `simpleUnsignedLongArith.java:114`):

- `simpleUnsignedLongArith.unsignedLongToString` prints by `Long.toUnsignedString` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedLongArith.java:23-25`), where it printed `Long.toString`, so 2^63 printed `-9223372036854775808`; `unsignedLongWrappingNeg` answers `-a` (`:113-115`), where it answered `a`; the new `unsignedLongToDouble` (`:27-32`), right after `unsignedLongToString`, answers an unsigned long's nearest double: a value at or above 2^63 is halved with its low bit kept as a sticky bit, converted and doubled, which rounds to nearest, ties to even, as walk's `Unsigned.toDouble` does. These compute as walk's `UnsignedLong$ToString`, `$WrappingNegate` and `$AsFloat` (`interpreter/glue/prim/UnsignedLong.java:251-261`, `:365-369`).
- `FNN32`'s `toString` and `asString` print by `Integer.toUnsignedString` (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FNN32.java:19-20`), and `FNN64`'s `toString` by `Long.toUnsignedString` (`FNN64.java:20`). `FNN32.asString` shadows the prelude's masking getter (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:759`), so it is the half of R-326 that a compiled `NN32` reaches; the prelude's `NN64` getter calls the fixed helper (`CompilerBuiltin.fss:825`).
- `BuiltinPrimitiveRewriter.transfer` gives an argument declared `UnsignedLong`, walk's object of `NN64` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:475`), the `NN64` argument transfer (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:189-192`). In `value object UnsignedLong` the rewrite gives `self` the owner's name as its declared type (`:124-127`), so without the condition the checker read `self` as `UnsignedLong` against the helper's `long`, read as `ZZ64`, and refused the three bindings (R-873).
- Five strings move from glue classes onto helpers: `UnsignedLong`'s `asString` and `asExprString` onto `unsignedLongToString` (`FortressBuiltin.fss:478-481`) and its `asFloat`, declared at `RR64` as rung A declares the other five (fork 3), onto `unsignedLongToDouble` (`:482
~~~~

## [S24] Specification/basic/expressions/type-annotation.tex, "Type Assumption"

`facts-extract.sh 'doc:Specification/basic/expressions/type-annotation.tex#Type Assumption'`

Specification/basic/expressions/type-annotation.tex:32-53, 1036 bytes.

~~~~
\section{Type Assumption}
\seclabel{type-assumption}

\begin{Grammar}
\emph{Expr} &::=& \emph{Expr} \KWD{asif} \emph{Type}
\end{Grammar}

An expression consisting of a single subexpression, followed by
\KWD{asif}, followed by a type, is a
\emph{type assumption}.
The value of the expression is the value of the subexpression.
The static type of the expression is the given type.
The type of the subexpression must be a subtype of the given type.
A type assumption considers both the static and the dynamic type of the value
of the expression to be the specified type for the purposes of the
immediately enclosing function, method, or operator invocation or
field access.  This is in contrast to type ascription, which only
gives a \emph{static} type to an expression.  Type assumption is used
to access a method provided by a supertrait when multiple supertraits
provide different methods with the same name.  Fortress thus provides
a richer version of type assumption operations such as \texttt{super}
in the Java Programming Language.
~~~~

## [S25] explorations/compile-ladder/rung-partial-assumption/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-partial-assumption/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-partial-assumption/REPORT.md:11-32, 4220 bytes, cut at 2500.

~~~~
## What changed and why

A type assumption `e asif T` gives the call around it the static and the dynamic type `T` at `e` (`type-annotation.tex:45-48`). Walk does so by wrapping only the assumed value (`Evaluator.java:109-116`), so the other arguments dispatch on their own run-time types. The code generator compiled an assumption at a receiver and at a call whose every dispatched argument is one; at some arguments and not all it threw `ASSUMPTION_PARTIAL_CALL` (base `CodeGen.java:7290`), and the one library's `String` has that form twice (`Library/String.fss:67`, `:69`).

Now, for a call of an overloaded function or operator of the component whose resolved declaration has a dispatch method (`CodeGen.java:7300-7303`, in `assumedArgumentsCall`), `partiallyAssumedCall` (`CodeGen.java:7313-7366`) does fork P1:

1. It rebuilds the component's overload set of the name at the call's number of arguments and splits it as the component's start does (`topLevelOverloadSet`, `CodeGen.java:7368-7379`), and finds the member whose JVM signature is the resolved one's (`OverloadSet.memberWithSignature`, `OverloadSet.java:2284-2289`).
2. The declarations the call can reach (`OverloadSet.membersUnderAssumptions`, `OverloadSet.java:2300-2333`): the members at or below the resolved declaration (`membersAtOrBelow`, `:2291-2298`) whose parameter at each assumed position takes the assumed type (`TypeAnalyzer.lteq`), and whose parameter at each other position the argument's static type does not exclude (`TypeAnalyzer.definitelyExcludes`), the resolved one always among them. The resolved declaration is applicable at every run of the call, so the most specific applicable declaration of a run is at or below it (`overloading.tex:309-311`, with the overloading rules' guarantee of a most specific one): no member outside this part can be chosen.
3. What is emitted (`CodeGen.java:7345-7365`): one reached, the static call of its body, `NamingCzar.mangleAwayFromOverload(name)` at the resolved signature, as the call whose every argument is an assumption does; every member of the resolved declaration's dispatch method reached, a call of that dispatch method; else a dispatch method among the reached members alone, which `OverloadSet.generateDispatchAmong` (`OverloadSet.java:2333-2351`) writes with the set's own machinery (`makeSubset`, `splitInternal`, `generateAnOverloadDefinitionInner`), into a class of its own named `<component>$asif@<span>` with an ordinal on a repeat, as a function express
~~~~

## [S26] explorations/compile-ladder/rung-api-method-index/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-api-method-index/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-api-method-index/REPORT.md:14-34, 4246 bytes, cut at 2500.

~~~~
## What changed and why

The code generator asks the trait table, made over the component it compiles, for every trait that an entry of a trait's methods names. A trait of an imported api is in that table only under its api's name (`TraitTable.scala:68-110`). Two places of `STypesUtil` made entries that name such a trait without its api:

1. **`STypesUtil.gatherMethods(tt_name, ...)`** (private), which `allMethods`, `allMethodsNotIdenticallyCovered` and `properlyInheritedMethods` share: it gave the trait's own declarations the type `declaredMethods(ti.ast.getHeader.getName, ...)`, the name of the declaration's header, which in an api's declaration has no api (`STypesUtil.scala:1652` at the base). It now gives them `tt_name`, the name by which the trait table found the trait (`:1666`). `removeIdenticallyCoveredMethods` compares the traits of two methods of one name, `analyzer.lteq(tt2, tt)` (`:1602`), and stopped on the bare name: R-940 and R-1061, and the intersection's owner search that rung I added (`CodeGen.intersectionMethodOwner`, `:7617`).
2. **`STypesUtil.makeSpecialArrowFromFunctionalMethod`**: the special arrow of a functional method, which `OverloadingOracle.lteq` compares (`OverloadingOracle.scala:58-59`), named `f.declaringTrait`, which the index of an api's trait gives without the api, while the declaration's self type names the trait with it. A debug run of the first launch printed, for R-942's program: `DBG special arrow tag declaringTrait api=() text=B selfType=self(ApiTraitOverloadApi.B) ...`. The arrow now names the trait by `nameBySelfType`, the header's name with the api of the self type where the self type names a trait of that text in an api (`STypesUtil.scala:148`, `:150-163`): R-942, whose stack is `OverloadSet.fLessSpecThanG` ← `split` ← `CodeGen.generateTopLevelOverloads` ← `forObjectDeclPrePass`.

Each change alone, in a scratch class folder ahead of the build (`tmp/`, the base's `STypesUtil.scala` with one change put in), linking the three compiled tests and compiling R-1061's under the selection:

    gather ApiTraitOverloadCompiled link: Exception in thread "main" java.lang.RuntimeException: Not in the trait table: B
    gather AsIfApiTraitCompiled link: Exception in thread "main" java.lang.RuntimeException: Not in the trait table: S
    gather IntersectionApiTraitCompiled link: clean
    gather OneLibraryArray1 compile (one): clean
    arrow ApiTraitOverloadCompiled link: clean
    arrow AsIfApiTraitCompiled link: Excep
~~~~

## [S27] rung-array-store/REPORT.md, "Decisions"

`facts-extract.sh 'doc:rung-array-store/REPORT.md#Decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 362 bytes, about 300 tokens.
Asked for, and where it is:
  doc:rung-array-store/REPORT.md#Decisions                   NOT FOUND: no such file: rung-array-store/REPORT.md
Not found (1): doc:rung-array-store/REPORT.md#Decisions -> no such file: rung-array-

## [S28] explorations/compile-ladder/rung-array-store/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-array-store/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-array-store/REPORT.md:11-25, 6080 bytes, cut at 2500.

~~~~
## What changed and why

P-169 has the arrays' 7 bindings name compiled helpers that walk's loader answers with walk's own operations, and Q2's answer gives the compiled store shape (ii), an `Object[]` with a slot API in the compiled transaction.

- **The store traits** (`Library/FortressLibrary.fss:2391-2406`, api `Library/FortressLibrary.fsi:1610-1627`): `trait JavaArrayStore excludes { String, Number, Boolean, Char, JavaBufferedReader, JavaBufferedWriter }` with `get(i: ZZ32): Any`, `put(i: ZZ32, v: Any): ()` and `init(i: ZZ32, v: Any): Boolean`, bound to `arrayOps.get`, `put` and `init`; `trait JavaRR64ArrayStore`, which also excludes `JavaArrayStore`, with `get(i: ZZ32): RR64` and `init(i: ZZ32, v: RR64): Boolean`, bound to `arrayOps.getRR64` and `initRR64`; the factories `makeJavaArrayStore(n: ZZ32)` and `makeJavaRR64ArrayStore(n: ZZ32)`, bound to `arrayOps.make` and `makeRR64`. They sit right before `primitiveArray` and `__parr`.
- **`NativeArray`** (`ProjectFortress/LibraryBuiltin/NativeArray.fss:12-46`) is a plain component. `PrimitiveArray[\T, nat s0\]()` holds `mem: JavaArrayStore = makeJavaArrayStore(s0)`, `get(i) = cast[\T\](mem.get(i))`, `put(i, v) = mem.put(i, v)`, `init00(i, v) = mem.init(i, v)`; `PrimImmutableArray` the same without `put`; `PrimImmutableRR64Array[\nat s0\]()` holds a `JavaRR64ArrayStore` and reads `mem.get(i)`. Their `opr [ ]`, `init0` and the team's comment on a failed transaction stay. The api (`NativeArray.fsi`) before: `PrimitiveArray` and `PrimImmutableArray`, each `object ... end`; after: the same two and `object PrimImmutableRR64Array[\nat s0\]() extends ImmutableArray1[\RR64,0,s0\] end` (`:18`), so a program can make it through its own constructor; no factory chooses it (decision A).
- **Walk's native objects** (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:53-59`, right after `trait Object`'s end): `private object JavaArrayStoreObject extends JavaArrayStore end` and `private object JavaRR64ArrayStoreObject extends JavaRR64ArrayStore end`. Their native constructors (`interpreter/glue/prim/JavaArrayStoreObject.java`, `JavaRR64ArrayStoreObject.java`, new) register themselves as `JavaBufferedWriterObject` does; a store's walk value is an `AtomicArray` made with the constructor, as `PrimitiveArray.java:34-35` made one, and an RR64 store's a `double[]`, as `PrimImmutableRR64Array.java:39-46` held one.
- **Walk's loader** (`ProjectFortress/src/com/sun/fortress/interpreter/glue/NativeApp.java:181-188`, `:220`): afte
~~~~

## [S29] explorations/perf-probes/unboxed-store/REPORT.md, "2. The ways"

`facts-extract.sh 'doc:explorations/perf-probes/unboxed-store/REPORT.md#2. The ways'`

explorations/perf-probes/unboxed-store/REPORT.md:48-77, 8182 bytes, cut at 2500.

~~~~
## 2. The ways

### What every way works with

- **Where the elements live.** `NativeArray`'s `PrimitiveArray[\T, nat s0\]` holds `mem: JavaArrayStore = makeJavaArrayStore(s0)` and reads through `cast[\T\](mem.get(i))` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-25`). On the compiled path `JavaArrayStore` is the Java `FortressArrayStore`, an `Object[]` with volatile element access and transactional slots (`compiler/runtimeValues/FortressArrayStore.java`), reached through `nativeHelpers/arrayOps` (F-333). So the elements are in a Java object behind a trait, not in a field of the Fortress object: F-18's renaming, which gives no instance a `double[]` field, is not what keeps them boxed. The choice of the Java store is.
- **The one place.** The four storing objects each hold `mem: PrimitiveArray[\T,n\]` (`Library/FortressLibrary.fss:2819`, `:3043`, `:3217`, `:3479`), and `array1`'s last arm returns a bare `PrimitiveArray` (`:2866`). Every factory that the programs call reaches one of them: `vector` (`:2875`), `matrix` (`:3272-3273`), `array3` (`:3511`), `array1` and `array2` through their witness `typecase` (`:2856-2867`, `:3252`), `array[\E\](n)` through `array1` (`:2499`, `:2512`), the tabulated forms and every `replica`.
- **The device.** The library chooses by element type with a witness `typecase` and returns through `cast` (`array1`, `FortressLibrary.fss:2853-2867`, after `additiveIdentity`, `:3694`). The witness is a function value of type `() -> T` that is never called (`__thrower`, `:2851`).
- **An unboxed double on the compiled path exists only inside a Java helper.** The code generator boxes every number (F-11), so every `RR64` that Fortress code holds, the result of a read included, is a box: `FRR64.make` makes one from a `double` (`compiler/runtimeValues/FRR64.java:31`). A native that does arithmetic on stored elements without boxes must take the store and the index.
- **Walk** answers each `arrayOps` name with `interpreter/glue/prim/ArrayOps$<name>` over its own stores, an `AtomicArray` and a `double[]` (`JavaRR64ArrayStoreObject`), and refuses a name it lacks when it loads the library (F-333). So a new helper name needs a walk operation in every way that adds one.

### Decision A: what gives the RR64 arrays a double[] store

1. **W1, the store object chooses its Java store** (prototyped: `store.patch`). `PrimitiveArray`'s field becomes `typecase __witness[\T\] of () -> RR64 => __makeRR64ElementStore(s0) else => makeJavaArrayStore(s0) end
~~~~

## [S30] explorations/compile-ladder/rung-static-numerals/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-static-numerals/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-static-numerals/REPORT.md:11-66, 13544 bytes, cut at 2500.

~~~~
## 1. What changed and why

The rung's commits, on `wip/rung-static-numerals` from `b5b0f82c13`:

| commit | what |
|---|---|
| 8ec860f0b7 | the probe's patch, as applied (`git apply`, one whitespace warning, 90 paths, unchanged) |
| 9f33376ad4 | the prelude's `NN64` numeral coercion reads `v` as unsigned 64 bits (a file of the patch) |
| c4c9deb6bb | the fold's evaluator, `compiler/codegen/NumeralCoercionFold.java`, and its unit test |
| b35cf99c6c | the code generator's numeral places: the library's types by their own coercion, folded; one method per numeral coercion; the minus with the coercion; the static initializer's fill on demand (a file of the patch) |
| dfe04ba962 | `CoercionDesugarer.foldsTo` for folded constants only; the rung's compiled and library tests |
| 063495022b | `NumeralStaticDesignCompiled`'s `Written` coercion binds its operands first, R-971's workaround (a file of the patch) |
| 1484bf7dc9 | walk converts a folded constant at a library type from its exact value (`Numerals.java`, a file of the patch); two walk guards |
| 9af764850d | fork A8: the compiled path's `IntLiteral` and `FloatLiteral` classes and names deleted |
| 4c1a8de543 | R-957's second case as an `XXX` run pair |
| dde414aba4 | the unit test sets the compiler's library names before it reads the analyzed prelude |

**Step 1, the probe's build.** `git apply explorations/compile-ladder/plan-30/probes/draft-numerals.patch` applied with one warning, `draft-numerals.patch:432: trailing whitespace.` on `CompilerBuiltin.fsi`'s `trait ZZ` line, which the base has; no hunk failed; 90 paths, `git status --short | wc -l` printing 90. Built by `ant compileAll` and the library order: "BUILD SUCCESSFUL / Total time: 46 seconds", the five jars. Later changes to files of the patch: `CompilerBuiltin.fss` (9f33376ad4, the `NN64` coercion), `CodeGen.java` (b35cf99c6c), `NumeralStaticDesignCompiled.fss` (063495022b, R-971), `Numerals.java` (1484bf7dc9, fork A3); each reason is in its commit and below.

**Step 2, a numeral as written at a library type through the type's own coercion, folded from its body (fork A1).** `CoercionDesugarer.foldsTo` (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala:44-60`) retypes only a folded constant at its library type; a numeral as written keeps its call of the type's numeral coercion, generic over its four numbers. The code generator's site rule (`CodeGen.java:7224-7237`, `numeralCoercionSiteDesc`) no longer excludes the li
~~~~

## [S31] explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md, "R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md#R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)'`

explorations/compile-ladder/rung-compiled-transaction-numerals/REPORT.md:58-60, 1179 bytes.

~~~~
### R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)

`for_RewriteFnApp` left such a place to `emitNumeralCoercionCall` at each evaluation. Now `genericNumeralPlace` (`CodeGen.java:9132`) gives the class that the place's code is in a static field `numeral$place$k` and a `public static synchronized` method `numeral$place$init$k` that fills it once with the coercion's call (or a program type's own minus on it, `negatedGenericNumeral`, `:9114`), and the place reads the field, calling the method where it is empty. The class loader makes that class for each instance, its template's names rewritten, so each instance has its field. `CodeGenClassWriter` keeps the name and access of the class that it writes (`className()`, `isInterface()`, `:73-79`); a place in an interface keeps the call at each evaluation (none met). The field is filled at the first evaluation, not in a static initializer, because the classes that hold such places (an object's, a generic function's closure class, a trait's default methods, a generic method's class) write their initializers elsewhere; the synchronized method makes it one value under four threads.
~~~~

## [S32] explorations/compile-ladder/rung-compiled-transaction/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-transaction/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-transaction/REPORT.md:11-45, 6790 bytes, cut at 2500.

~~~~
## What changed and why

The compiled path runs an `atomic` block as a transaction of one global sequence lock, buffered writes and validation by value (`runtimeSystem/Transaction.java`), inside a handler that `CodeGen.forAtomicBlock` writes. Six repairs, by declaration:

1. **The handlers of nested blocks and of nested try** (R-934, R-937, R-888). `CodeGen.forAtomicBlock` (`CodeGen.java:1782-1814`) and `CodeGen.forTry` (`:2104-2120`) now call `visitTryCatchBlock` after the body's code. The JVM takes the first entry of the exception table that covers a throw, so the entry of a block or a try nested in the body, written when the body is visited, now comes first. `startTransaction` is emitted by `forAtomicBlock` itself, before the range, so the handler runs only when the block's transaction is the task's current one; `forAtomicBlockHelper` (`:1769-1773`) emits the body and `endTransaction`.
2. **A block's own writes** (R-933, fork X1). `Transaction.TXReadLocation` (`Transaction.java:228-248`) returns the transaction's own write before anything else and records nothing for it. A read of an ancestor's write is recorded with that write, and `validateReads` (`:255-268`) compares it with the nearest ancestor's write now, else with the committed value.
3. **A nested block's view** (R-950, fork X3). `Transaction.TXValidate` (`:275-284`) validates the transaction and then each ancestor, at one time of the global lock. `TXAbort` (`:186-189`) throws `TransactionAbortException(this)`, so the abort names the transaction whose read failed, which can be an ancestor of the one that found it. `BaseTask.leaveTransaction` (`BaseTask.java:273-294`) ends the block's own transaction and returns, so that the block starts again, only for an abort of that transaction; an abort that names an ancestor is thrown on.
4. **The shared sets** (R-949, fork X2). Every iteration of a read set or a write set is inside `synchronized` on that set: validation (`Transaction.java:256`), the write-back of a top-level commit (`:332`), the merge of reads (`:341`) and of writes (`:357`) into a parent. `Hashtable`'s own methods take the same monitor, so a put by another thread of the block waits for the iteration. A read and its record are one step under the read set's lock (`:237-246`).
5. **Two initializations of one element** (R-466's note, fork X5). The read of an element that holds nothing is recorded as `EMPTY` (`Transaction.java:77-80`, `:244`), a mark that validation reads as null (`:264`). `Fo
~~~~

## [S33] explorations/compile-ladder/rung-atomic-expr-field/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-atomic-expr-field/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-atomic-expr-field/REPORT.md:11-15, 2051 bytes.

~~~~
## What changed and why

1. **The atomic expression** (`CodeGen.java:1977-1984`). The parser writes `atomic do ... end` as a `Block` marked atomic (`parser/DelimitedExpr.rats:155-163`) and `atomic e`, for any other body, as an `AtomicExpr` (`parser/Expression.rats:737-738`). The code generator compiled the first and had no case for the second, so `defaultCase` refused it. The new member `forAtomicExpr` makes the atomic block that holds the body alone, the node the parser makes for `atomic do e end`, and hands it to `forAtomicBlock`. The block's value is its last expression's (`doStatements`, `CodeGen.java:1651`), so the expression's value is its body's.
2. **A var field** (`CodeGen.java:4938-4961`, `:4976-5014`; `VarCodeGen.java:202-239`, `:325`). An object's `var` value parameter and `var` field of its body are kept in a `MutableFValue` cell. The object's JVM field holds the cell, is `public final`, and is written once, by the constructor (`MutableFieldVar.firstWrite`, `VarCodeGen.java:223`). `MutableFieldVar` is now a `MutableStaticBinding` whose cell is reached through the object, so a read and a write emit the code of a top-level `var`: the check `BaseTask.inATransaction()`, then `Transaction.TXRead`/`TXWrite` on the cell inside a transaction, or the cell's `getValue`/`setValue` outside one. A field that is not `var` is a `FieldVar`, as an immutable value parameter was, with the bytecode it had.
3. **A field captured by a loop body or a function expression.** Every nested code-generation context (a task, a closure) asks `isAMutableStaticBinding()` to decide whether it captures a cell or a copy (`CodeGen.java:5282`, `:5397`, `:5462` at the base). Because `MutableFieldVar` now is one, a loop body or a function expression inside an object's method captures the field's cell. On the base it captured a copy of the value, so a write from a loop body inside the object's own method was lost at one thread too. This defect was not in the ledger; the cell repairs it, and `compiler_tests/VarFieldCapturedCompiled` asserts it.
~~~~

## [S34] explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md, "3. The byte oracle"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md#3. The byte oracle'`

explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md:115-148, 2738 bytes, cut at 2500.

~~~~
## 3. The byte oracle

The oracle of the architecture review, section 3.1, run by `oracle/oracle.sh <side> <tree> <work-dir>`
beside this report, with the review's `jarcmp.py` and the negative control's `negctl.py` there
(committed by the skeptic); `<tree>` is the base build on the base side and this worktree on the
head side, so that each side compiles its own tree's library (SKEPTIC.md, "The byte oracle"):
for each side every cache in a folder of its own that starts empty, so both compile cold; the
base side runs the batch's base build through `old-fortress.sh`, the head side this worktree's
`bin/fortress` at dd28658a3a. Each side: the library order's five prelude components;
`FORTRESS_LIBRARY=one ... junit ProjectFortress/one_library_tests/OneLibraryComponents.test`;
`CC64Mandelbrot` and `CC64MandelbrotStored` compiled cold against a copy of that folder; the three
quick checks laid out as `mg-compiled.sh` lays them out (fixed folder names). The two stress
programs and the three quick checks ran at `FORTRESS_THREADS=1` with
`-Dfortress.bytecodes.expanded.directory=<dir>` and `-Xlog:verification=info:file=<file>`.

- Paths: no compared file holds a tree's path (a check of every jar's class bytes and every
  wrapper class for `/home/user`: "base: 243 jars and class files, 0 hold /home/user", the same
  for head), since each class's SourceFile is the source's base name (F-354). No replacement
  was needed, so neither of the brief's two ways was used.
- Each side printed `OK (14 tests)` for the one library, a PASS line for each stress program
  and an `-- ALL PASS` line for each quick check; `Fail over lines: 0`, `VerifyError lines: 0`.
- `python3 -I jarcmp.py base head` (the review's appendix, verbatim):
  `TOTAL jars 243, entries 32835, classes 25548, jars differing 0`, exit 0. By part: the
  prelude's five jars, 583 entries, 476 classes; the one library's fourteen, 3,321 entries,
  2,196 classes; 17 to 19 native wrappers per folder; the stamped `expanded.jar`s 314
  (CC64Mandelbrot), 887 (CC64MandelbrotStored), 3,380, 3,628 and 2,763 classes (the three quick
  checks), each `same`. RangeInternals' 271 classes are among the compared (`same RangeInternals.jar: 291 entries (271 classes)`).
- The Fail over lists: both empty (`cat <side>/verif/*.verif | grep -c 'Fail over'`: 0 and 0).
- Negative control: `negctl.py` copied the head's CC64MandelbrotStored `expanded.jar` with one
  bit flipped in its first class; `jarcmp.py neg/a neg/b` printed
  `DIFFER expande
~~~~

## [S35] SKEPTIC.md, "The byte oracle"

`facts-extract.sh 'doc:SKEPTIC.md#The byte oracle'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 320 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The byte oracle                             NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The byte oracle -> no such file: SKEPTIC.md

facts-extract: end of par

## [S36] explorations/compile-ladder/fix-deterministic-compile/NAMES.md, "3. Before and after"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/NAMES.md#3. Before and after'`

explorations/compile-ladder/fix-deterministic-compile/NAMES.md:27-113, 6325 bytes, cut at 2500.

~~~~
## 3. Before and after

Machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz (cpu family 6, model 207, cpu MHz 2100.000), JDK 25, `FORTRESS_THREADS=1`. The work ran on two boots: 2026-12-16 23:04:01, and 2026-12-17 00:42:10 after a restart of the VM. No timings are claimed. `jarcmp.py` is the comparator in `explorations/reviews/compiler-architecture-review-2026-12-14.md`, "Appendix: the trial script and the comparator, verbatim". It compares entry names and each entry's bytes. My scripts are in the Appendix.

### 3.1 A component alone against in its group (the desugarer's counter)

The review's prelude probe: `TempNames` compiled alone in one JVM, and after `OtherReduction` in one JVM (`fortress junit OtherReduction.test TempNames.test`), each against a fresh copy of the tree's prelude caches (`temps.sh`).

```
before (base code):
alone temporaries: unit✎2
group temporaries: unit✎4
DIFFER TempNames.jar: 4 entries (4 classes), 1 differ, 0 in one only
   differs: TempNames$\=fn@6\!17-23.class
after (26e87ab7d7's code):
alone temporaries: unit✎2
group temporaries: unit✎2
same TempNames.jar: 4 entries (4 classes), 0 differ, 0 in one only
```

The one library: `Library/String.fss` compiled alone with `FORTRESS_LIBRARY=one`, in a JVM of its own, against a copy of the group's caches without String's jar and analysed entry (`alone.sh`). It is compared with the jar that `OneLibraryComponents.test`'s group compiled. Before the fix, the group is the base build's `caches-one`, as seeded. After it, the group is `ProjectFortress/test-caches/fast-onelibrary`, as `ant testOneLibrary` filled it on the fixed build.

```
before:
DIFFER String.jar: 73 entries (68 classes), 8 differ, 0 in one only
   A only: unit✎2 ... unit✎14, reduction✎13        B only: unit✎30 ... unit✎42, reduction✎41
after:
same String.jar: 73 entries (68 classes), 0 differ, 0 in one only
```

String compiled alone by the old code and by the new code differs only in the SourceFile of 64 classes (`/home/user/fortress-wdet/Library/String.fss` against `String.fss`). So a component compiled alone keeps the temporaries' numbers that the old code gave it alone. In the fixed group, each library jar's temporaries start at 2:
- `fortress.FortressLibrary`: `unit✎2` to `unit✎26`, `reduction✎17`, `reduction✎19`. These are unchanged, since it is the first component with temporaries.
- `String`: `unit✎2` to `unit✎14`, `reduction✎13`. They were `unit✎30` to `unit✎42`.
- `List`: `un
~~~~

## [S37] explorations/compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md, "3. Is it correct?"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md#3. Is it correct?'`

explorations/compile-ladder/fix-deterministic-compile/NAMES-SKEPTIC.md:29-37, 3150 bytes, cut at 2500.

~~~~
## 3. Is it correct?

Yes. The evidence, beyond the worker's (`NAMES.md`, sections 3 and 4):

- **The merge.** `main` moved by R-1485's checker fix (`f3777331a8`: `scala_src/typechecker/OverloadingChecker.scala` and compiler tests) and records. No file is shared with the branch; `git merge main` made `2e4fc64f27` with no conflict, and the suites of section 5 ran on the merged code.
- **No program behaves differently.** Every changed name is written and read by the same code: the instance table by `CodeGen.java:3181` and `OverloadSet.java:1039`, both through `cacheTableName`; the overloading name by `OverloadRewriteVisitor` alone, for its reference and for its declaration (`OverloadRewriter.java:74-75`), on both paths. SourceFile is read by nothing in the tree: the users of `StackTraceElement` print frames or match a class and a method name (`FileTests.java:886`), and none maps a frame to its file. The suites pass (section 5), and the programs print what they printed (`NAMES.md`, 3.2).
- **Temporaries stay distinct where they must.** Within a unit, one counter runs through its three desugarings (`PreDisambiguationDesugarer` begins it; `Disambiguator`'s pattern desugarer and `PreTypeCheckDesugarer` resume it), and every caller of `gensym`, `gensymId` and `genSerNo` runs inside one of these windows: the two pre-desugaring visitors and `PatternMatchingDesugarer` are constructed only there (a grep of their constructors). Outside the windows only walk's `DesugarerVisitor` names temporaries, with the prefixes `t1`, `t2` and `outcome`, which no unit counter uses, so the JVM's counter and a unit's cannot give one name twice. Across units, two units' temporaries could already share a number before the fix, since components compiled or cached in different JVMs each started near 1; and an api carries none: the 28 api entries (`.tfi`) of the one-library group's analysed cache hold no `✎` name, where `FortressLibrary`'s component entry holds 54 occurrences. No phase runs units concurrently (no executor or thread in `compiler/phases/`, `repository/` or `Shell.java`), so the swapped static is safe.
- **Places stay distinct where they must.** `withoutFolders` keeps the file's base name with its extension, the line and the columns, and in an overloading name the api that qualifies each member. A component class's instance tables are its own top-level declarations, all in the component's file, whose base name is the component's; two apis or components of one name cannot me
~~~~

## [S38] explorations/compile-ladder/fix-deterministic-compile/TASKS.md, "3. Before and after"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/TASKS.md#3. Before and after'`

explorations/compile-ladder/fix-deterministic-compile/TASKS.md:20-57, 4192 bytes, cut at 2500.

~~~~
## 3. Before and after

All compiles ran in the one worktree, so that the source paths written into the classes are the same on both sides. "Group" is `OneLibraryComponents.test`, the fourteen components compiled in one JVM in their dependence order. "Alone" is `RangeInternals` compiled in a JVM of its own, cold for it, against a copy of the group's caches with its jar and its `analyzed_cache` entry removed (`tmp/det/comp-alone.sh`, Commands). The comparator `jarcmp.py` is the one in `explorations/reviews/compiler-architecture-review-2026-12-14.md`, "Appendix: the trial script and the comparator, verbatim": it compares jars entry by entry, by name and bytes. `normcmp.py` (Appendix) compares them after it renumbers each side's task classes from 0 in their own order, in entry names and in each class file's constant pool.

Before: the old code is the seeded build of `8b74a844c4`. The group's jars are the base build's `caches-one`, filled by `OneLibraryComponents.test`, as the seeding copied them with their paths rewritten to the worktree. Their `RangeInternals` tasks run from `$task6`.

```
$ python3 -I jarcmp.py before-alone/jar bg-ri          # RangeInternals, old code: alone against group
DIFFER RangeInternals.jar: 291 entries (271 classes), 6 differ, 18 in one only
   differs: RangeInternals$\=fn@1386\!13-1396\!18⟦⟧.class          ... and five more closures
   in one only: RangeInternals$task0⟦⟧.class                      ... $task0 to $task5 against $task6 to $task11
$ python3 -I normcmp.py before-alone/jar bg-ri          # the same pair, tasks renumbered
RangeInternals.jar: 291 entries, 6 task classes; raw: 24 entries differ or in one only; renumbered: 0 differ, 0 in one only; least task number A {'RangeInternals': 0} B {'RangeInternals': 6}
```

So R-1488 reproduces at the base, and its only difference is the numbering. The 6 closures differ because they name task classes (`\=RangeInternals\%task1`, `LRangeInternals$task1;` in their constant pools).

After: `ant compileAll` (`BUILD SUCCESSFUL`, 58 s), then `ant testOneLibrary`, whose first test is `OneLibraryComponents.test`, into `ProjectFortress/test-caches/fast-onelibrary`; then `RangeInternals` alone against a copy of those caches.

```
$ python3 -I jarcmp.py after-alone/jar ag-ri            # RangeInternals, fixed: alone against group
same RangeInternals.jar: 291 entries (271 classes), 0 differ, 0 in one only
TOTAL jars 1, entries 291, classes 271, jars differing 0
$ python3 -I jarcmp.py a
~~~~

## [S39] explorations/compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md, "3. Is it correct?"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md#3. Is it correct?'`

explorations/compile-ladder/fix-deterministic-compile/TASKS-SKEPTIC.md:14-22, 3208 bytes, cut at 2500.

~~~~
## 3. Is it correct?

- **Every task gets a counter.** `CodeGen` has three constructors: the top-level one, which `CodeGenerationPhase` calls once per component (`compiler/phases/CodeGenerationPhase.java:195`, inside the loop over `previous.componentIterator()`, components only), and two copy constructors, which every nested `new CodeGen(this ...)` in `CodeGen.java` goes through. The top-level one makes `taskClasses = new int[1]`; the copy shares it. So `delegate`, the only caller of `gensymTaskName`, never sees a null counter, and all tasks of one component draw from one counter: names stay distinct within the component.
- **Names stay distinct across components in one class loader.** The prefix is `packageAndClassName`, which is assigned only in the top-level constructor (`NamingCzar.javaPackageClassForApi(c.getName())`) and copied by the copy constructor (`grep -n 'packageAndClassName\s*=' compiler/codegen/*.java`: `CodeGen.java:427` and `:477`, and `VarCodeGen`'s own unrelated field). So a task's name starts with its own component's class name, as a closure's (`<C>$fn@<span>`) does. Two components could share a task name only if they shared a class name, and then their component classes would collide already. The old counter gave no extra protection across jars either: the library and a program are compiled by different `fortress compile` JVMs, each starting at 0. Checked on the fixed group's fourteen jars (`tmp/det/after-group` in the worktree, a script over the entry names): no class entry is in two jars, and the task classes are `CovariantCollection$task0..2`, `RangeInternals$task0..5` and `fortress/FortressLibrary$task0..5`. Generic task templates (`<C>$taskN⟦⟧`) keep the same prefix, so their instantiations stay apart too.
- **Nothing reads a task's number.** `grep -rn '\$task' ProjectFortress/src` outside `CodeGen.java` finds only the comment in `runtimeSystem/BaseTask.java:32`, `ArmInLineJUTest` (matches `$task` with no number) and the generator itself. A task's trace name is its caller's class name (`generateTaskTraceName` calls `BaseTask.callerClassName`), not its own. No `src-one` file names tasks. So no program behaves differently.
- **Tasks and closures resolve.** The worker's `ant testOneLibrary` on the fixed build passed 243 of 243 (`TASKS.md` section 4); its run tests link the renamed `RangeInternals` and `CovariantCollection` task classes and the closures that name them.
- **A component's classes no longer depend on what its JVM com
~~~~

## [S40] explorations/compile-ladder/fix-deterministic-compile/REPORT.md, "6. Before and after (step 3)"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/REPORT.md#6. Before and after (step 3)'`

explorations/compile-ladder/fix-deterministic-compile/REPORT.md:75-96, 2183 bytes.

~~~~
## 6. Before and after (step 3)

The fixed classes were first compiled from the edited sources into a scratch folder put first on the class path (compiler.md, "Testing an edit here"), then built for real (`ant compileAll`, `BUILD SUCCESSFUL`, 51 s), which gave the same RangeInternals classes.

| compiled | before, across modes | after, across modes | before against after (default) |
|---|---|---|---|
| RangeInternals alone (271) | 3 classes differ | `0 differ` (default, `hashCode=0`, `hashCode=3`) | 2 differ: `CompactFullRange3D`, `StridedFullRange2D`, now the 21 form like the other two |
| FortressLibrary alone (1,575) | not run | `0 differ` (default, `hashCode=3`) | `0 differ` |
| CompilerBuiltin alone (241) | `0 differ` | `0 differ` | `0 differ` |
| compiler_tests sample, 53 jars (1,109) | 1 jar differs (site 6) | the same jar only (site 6) | `jars differing 0` |
| probes MixedSelf, OrphanTwo, TwoOverrides | 1 class each | `0 differ` each (three modes) | each equal to one base draw |
| the one library by `OneLibraryComponents.test`, real build | — | — | RangeInternals against the base build's stored jar: only `CompactFullRange2D`, `CompactFullRange3D`, `StridedFullRange2D` differ; the four classes equal the scratch compile's |

```
$ python3 -I jarcmp.py fdef fh0 ; python3 -I jarcmp.py fdef fh3     # RangeInternals, fixed
TOTAL jars 1, entries 291, classes 271, jars differing 0
TOTAL jars 1, entries 291, classes 271, jars differing 0
$ python3 -I jarcmp.py fl/before fl/after                           # FortressLibrary, default hashes
TOTAL jars 1, entries 2539, classes 1575, jars differing 0
```

Every class that the fix changed equals, by SHA-256, a class that the base code wrote in one of these runs, except `CompactFullRange3D`'s 21 form, which the frames probe counted in the base build's default compiles (21 `instanceof`, section 7 of its report) and these runs did not draw. All four RangeInternals classes are now the 21 form: the 4-member subset, with its two redundant arms. Behaviour: `MixedSelf` prints `1`, `2` and `TwoOverrides` prints `1` on both base draws and after the fix; `OrphanTwo` dies the same way on all three (section 5).
~~~~

## [S41] explorations/compile-ladder/fix-deterministic-compile/SKEPTIC.md, "3. Correctness"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/SKEPTIC.md#3. Correctness'`

explorations/compile-ladder/fix-deterministic-compile/SKEPTIC.md:69-92, 3722 bytes, cut at 2500.

~~~~
## 3. Correctness

**Dispatch order.** A dispatch method tests its arms in `specificDispatchOrder` (`OverloadSet.java:619`), taken from `specificFirst`. `specificFirst` is computed as at the base: the same edges, from each more specific member to the less (`:454-458`), the same `TopSort.prioritized(..., ARM_ORDER)` call (`:468`), now before the subset loop instead of after it. That loop reads no edge and no predecessor count. So every dispatch method tests from the most specific declaration to the least, in the base's order. Run: `ant testOnly -DtestPattern=OrderJUTest` (ClosureTableOrder 5, DispatchInferenceOrder 1, DispatchOrder 6, ForwarderOrder 4, GenericFinderOrder 1, NarrowingBridgeOrder 2, PartialOrder 4): every class `Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`.

**The subset at a shared signature.** `prioritized` emits a more specific member g before a less specific f, so f's subset is put last and stays (`:527`); it holds every member at or below f, g's among them (`:518`). A call at that signature dispatches over the larger set, most specific first. In R-1484's classes both forms call the same two bodies; in CompactFullRange3D, the class whose 21-arm form no base run of mine drew, the dispatch `narrowToRange(Range)FullRange` reads, `javap -c -p`:

```
fix:   instanceof OpenRange -> #388; instanceof OpenRange -> #388; instanceof Range -> #394; else #394
base:  instanceof OpenRange -> #388; else #394          (default hashes)
```

**No program behaves differently.** Each class that the fix changes equals a class that the base build writes in some hash mode (the probes: `MixedSelf` equals the base's `=0` and `=3`, `OrphanTwo` the base's `=3`, `TwoOverrides` the base's default and `=0`), or calls the same bodies (RangeInternals, above). Runs: `MixedSelf` prints `1`, `2`, `TwoOverrides` `1`, on the fix and on two base draws each; `OrphanTwo` prints `1` and then dies with `AbstractMethodError` on all three (REPORT, section 5). The one library compiled by `OneLibraryComponents.test` at `6445e57a9b`'s code against the base build's stored jars (`/home/user/fortress-base42`, the tree path normalised in each class's Utf8 constants): 14 jars, every entry the same but `RangeInternals$CompactFullRange2D`, `$CompactFullRange3D`, `$StridedFullRange2D`, the three whose stored form was 19 `instanceof` (stored `19 19 19 21`, the fix `21 21 21 21`).

**The output no longer varies at the sites fixed**, `6445e57a9b`'s classes (scratch copy, then the real build), each
~~~~

## [S42] explorations/compile-ladder/fix-deterministic-compile/CHECKER.md, "5. Before and after"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/CHECKER.md#5. Before and after'`

explorations/compile-ladder/fix-deterministic-compile/CHECKER.md:86-122, 3848 bytes, cut at 2500.

~~~~
## 5. Before and after

Each run compiles in a JVM of its own, with a fresh copy of the tree's `default_repository/caches` as `FORTRESS_CACHES` and `-Dfortress.caches`, `FORTRESS_THREADS=4` for the junit route and 1 for the direct compile. Two routes:

- **link test route:** from `ProjectFortress/`, `java $(grep -v '^#' ../bin/fortress_jvm_flags) -Xmx4g -Xss64m [hash flags] -Dfile.encoding=UTF-8 -Dfortress.caches=$P -cp "$(../bin/fortress_classpath | tail -1)" com.sun.fortress.Shell junit compiler_tests/OverloadedFnValueCapturedLink.test compiler_tests/XXXOverloadedFnValueCaptured.test`;
- **direct compile:** `bin/fortress compile compiler_tests/XXXOverloadedFnValueCaptured.fss`, with the hash flags in `JAVA_FLAGS`.

Hash flags: none (default), `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, the same with `=3`. Jars compared entry by entry (names and bytes, a small `zipfile` script in scratch, as `jarcmp.py` does).

| | default | `hashCode=0` | `hashCode=3` |
|---|---|---|---|
| link test route, base code | `⟦ZZ32,ZZ32⟧` first; `OK (2 tests)` | `⟦Any,ZZ32⟧` first; `OK (2 tests)`; against default `2 differ` | as default; `0 differ` |
| direct compile, base code | `⟦ZZ32,ZZ32⟧` first | as default, `0 differ` | as default, `0 differ` |
| link test route, fixed (`fcbdd908b8`'s build) | `⟦ZZ32,ZZ32⟧` first; `OK (2 tests)` | `0 differ`; `OK (2 tests)` | `0 differ`; `OK (2 tests)` |
| direct compile, fixed | `⟦ZZ32,ZZ32⟧` first | `0 differ` | `0 differ` |

```
bj-def vs bj-h0: entries 2/2, classes 2, 2 differ, 0 in one only      # base, link test route
   differs: XXXOverloadedFnValueCaptured$\=fn@12\!9-15\!4.class
   differs: XXXOverloadedFnValueCaptured.class
aj-def vs aj-h0: entries 2/2, classes 2, 0 differ, 0 in one only      # fixed
aj-def vs aj-h3: entries 2/2, classes 2, 0 differ, 0 in one only
bj-def vs aj-def: entries 2/2, classes 2, 0 differ, 0 in one only     # fixed = the base's default draw
```

In `javap -v`, the two base forms differ only where they name the intersection: in the component class, the constant pool, the `checkcast`, the closure's constructor call and the local variable table's type of `f`; in the closure, the type of its field `f` and its constructor's descriptor. Each mode drew the same form in a second run. The `OK (2 tests)` is the link test's pass and the XXX test's expected failure (R-1421: the run dies on the intersection whatever its order).

An instrument of the fixed site, by the link test route under 
~~~~

## [S43] explorations/compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md, "4. Correctness"

`facts-extract.sh 'doc:explorations/compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md#4. Correctness'`

explorations/compile-ladder/fix-deterministic-compile/CHECKER-SKEPTIC.md:34-118, 8620 bytes, cut at 2500.

~~~~
## 4. Correctness

### 4.1 The order no longer varies

Each run compiles in a JVM of its own, with a fresh copy of `/home/user/fortress-fnorder/default_repository/caches`. "old" puts the base build's 32 `Functionals*.class` files ahead of the tree's build on the class path, "fix1" the 32 of `fcbdd908b8`'s build, "new" none (the amended build), so all compile in one tree and their jars compare entry by entry (names and bytes). Hash modes: none (def), `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0` (h0), the same with `=3` (h3).

- **The link test route** (`fortress junit compiler_tests/OverloadedFnValueCapturedLink.test compiler_tests/XXXOverloadedFnValueCaptured.test` from `ProjectFortress/`, `FORTRESS_THREADS=4`), the worker's route of `CHECKER.md` section 5:

```
o-def vs o-h0: entries 2/2, classes 2, 2 differ    XXXOverloadedFnValueCaptured$\=fn@12\!9-15\!4.class, XXXOverloadedFnValueCaptured.class
o-def vs o-h3: 0 differ
n-def vs n-h0: 0 differ        (fix1)
n-def vs n-h3: 0 differ        (fix1)
n2-def vs n2-h0: 0 differ      (new)
n2-def vs n2-h3: 0 differ      (new)
o-def vs n2-def: 0 differ      (fix1's n-def too)
```

  Every run: `OK (2 tests)`. In `javap -v`, old under h0 names `Intersection⟦Arrow⟦Any,ZZ32⟧,Arrow⟦ZZ32,ZZ32⟧⟧`, every other run `Intersection⟦Arrow⟦ZZ32,ZZ32⟧,Arrow⟦Any,ZZ32⟧⟧`. This reproduces the worker's table.

- **Above four declarations**, where the disambiguator's order is no hash draw but a hash set's order of the names, which hold the source's path (`CHECKER.md` section 2, step 3). `SkFive`, compiled with `bin/fortress compile` and run with `bin/fortress run`:

```
component SkFive
export Executable
object O end
hh(x: ZZ32): ZZ32 = 1
hh(x: String): ZZ32 = 2
hh(x: Boolean): ZZ32 = 3
hh(x: RR64): ZZ32 = 4
hh(x: Any): ZZ32 = 5
run(): () = do
    z: ZZ32 = 5
    r: RR64 = 1.5
    f = hh
    assert(f(z), 1, "ZZ32")
    assert(f("s"), 2, "String")
    assert(f(true), 3, "Boolean")
    assert(f(r), 4, "RR64")
    assert(f(O), 5, "Any")
    println("PASS")
  end
end
```

  Old, fix1 and new each compile (exit 0) and print `PASS`, under def and h0. Old def against old h0: 0 differ; fix1 def against fix1 h0, new def against new h0, fix1 against new: 0 differ. Old against fix1: `SkFive.class` differs, and `javap -c -l -p` shows one line apart, the local variable table's type of `f`: old `Intersection⟦Arrow⟦FRR64,FZZ32⟧,Arrow⟦FZZ32,FZZ32⟧,Arrow⟦String,FZZ32⟧,Arrow⟦Any,FZZ32⟧,Arrow⟦FBoolean,F
~~~~

## [S44] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "4. R-996's measure, before and after"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md#4. R-996's measure, before and after'`

explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md:139-149, 2180 bytes.

~~~~
## 4. R-996's measure, before and after

Two cold compiles, one under the default identity hashes and one under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, of the prelude's `LibraryBuiltin/CompilerBuiltin.fss` (into a copy of the build's caches without its entries) and of the one library's fourteen components (`OneLibraryComponents.test`'s list and order, `FORTRESS_LIBRARY=one`, into an empty caches folder), by the tree's `bin/fortress`; the classes compared by bytes, then by `javap -c -p` with constant-pool indices blanked, then the members as a multiset ("order only"). The script and the comparer are scratch (`tmp/`), as run 4's E ran them.

| code | prelude `CompilerBuiltin` (241 classes) | the one library's 14 components (2,194 classes) |
|---|---|---|
| base `0f595ad34f` (run 1's landing) | 3 differ: 1 order only (`CompilerBuiltin$Boolean$DefaultTraitMethods`), 2 code (the `NoneObject` and `SequentialGenerator` `nest` closures) | 33 differ: 17 order only, 16 code |
| `bfa95e82fc` (the two traced orders) | 0 | 1: `RangeInternals$\=fn@1345\!13-1355\!18⟦⟧`, code (the finder's name) |
| final, the build of `5b42143876` (the code of `564085f8a0`, the rung's last code) | 0 | 0 |

The base's 33 of the one library: `List.class`, `List⚙$||…`, `RangeInternals$BoundedRange2D$DefaultTraitMethods`, `…BoundedRange3D$DefaultTraitMethods`, `…BoundedScalarRange$DefaultTraitMethods`, `…ExtentScalarRange`, `…FullRange2D$DefaultTraitMethods`, `…FullRange3D$DefaultTraitMethods`, `…LeftScalarRange`, `…OpenScalarRange`, `FortressLibrary$Condition⟦⟧$DefaultTraitMethods`, `…FilterGenerator2⟦⟧$DefaultTraitMethods`, `…FullRange⟦⟧$DefaultTraitMethods`, `…ImmutableArray⟦⟧$DefaultTraitMethods`, `…ReadableArray⟦⟧$DefaultTraitMethods`, `…SimpleMappedIndexed⟦⟧`, `…SimpleMappedSeqGenerator⟦⟧`, `…SimpleNestedSeqGenerator⟦⟧`, `…ZeroIndexed⟦⟧$DefaultTraitMethods`, `FortressLibrary.class`, and the generic function classes `+`, `-`, `=`, `CAP`, `CMP`, `FORWARD_CMP` (three), `SQCAP` (three), `SQCUP`, `ProdReduction.distribute`, `SumReduction.distribute`. No closure-table field differed in any run.
~~~~

## [S45] explorations/compile-ladder/plan-31/probes/probe-y.md, "6. A finding beside the question: the prelude's jars change with any change of the compiler"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-31/probes/probe-y.md#6. A finding beside the question: the prelude's jars change with any change of the compiler'`

explorations/compile-ladder/plan-31/probes/probe-y.md:125-137, 1804 bytes.

~~~~
## 6. A finding beside the question: the prelude's jars change with any change of the compiler

To see whether the second set disturbed the first, the five prelude jars of this tree were compared with the base build's, class by class, after the tree's path was rewritten in each class's constants.

    base build's jars against the base build's code, compiled again cold:        590 classes, 590 equal
    base build's jars against the base build's code over this tree's sources:    590 equal
    base build's jars against this tree's jars:                                  558 equal, 32 differ
    this tree's CompilerBuiltin, compiled twice:                                 312 classes, 16 differ
    the base build's code with -XX:hashCode=0, and with =1:                      312 classes, 18 differ each

The classes that differ hold the same methods in another order, and their dispatch methods test the same types in another order (`javap` of `CompilerBuiltin$EqualTo` and `CompilerBuiltin`). So the order in which the code generator writes methods and dispatch tests follows the JVM's identity hashes. The base's code gives the same bytes on each compile only because the default identity hash is the same sequence in each run; a changed hash mode moves the order, and this tree's code gives a different order on each compile. Which of the tree's edits unsettles it was not traced. The rehearsal saw the same for the one library ("Which copy comes first is not stable from one compile to the next", its W6).

For probe Y it means that a comparison of bytes cannot show that the prelude is undisturbed; the tests have to. For the work it means that a compiled test can pass or fail with the order (the rehearsal's W6 was such a case), and that no two builds of different code give comparable jars.
~~~~

## [S46] explorations/reviews/batch-39c-review.md, "R-996 at the curator's word, judged"

`facts-extract.sh 'doc:explorations/reviews/batch-39c-review.md#R-996 at the curator's word, judged'`

explorations/reviews/batch-39c-review.md:156-170, 6297 bytes, cut at 2500.

~~~~
#### R-996 at the curator's word, judged

**His word.** At 15:07:33 UTC: "If like you said that the fix for R996 goes into later batch, so let's make it the next one, run 3, if possible. And if not, then the very next one." (o, the coordinating session's transcript at `2026-12-09T15:07:33Z`). The "you said" is the coordinator's message of 14:58:11: "a row filed earlier (R-996) records that the code generator chooses between two equal bridge methods in an order that varies from build to build ... R-996's fix goes into a later batch" (o). At that moment R-996's row read "the order in which the code generator writes a class's methods and a dispatch method's tests follows the JVM's identity hashes, so two compiles of one source can differ in bytes" (o, `git show 2f1b01c2d1:explorations/fortress-gap-ledger.md`, its line 1272); the ledger worker rewrote it to the bridge tie before run 3 (`08dfd400fe`) (h). So his word covered both: the bridge's choice, which he was told of, and the byte order, which the row held (i).

**What D built.** The bridge passes take a name's candidates by place (section 1). Its test, `compiler_tests/BridgeTieByPlaceCompiled`, has twelve objects, each its own draw; on the base 'pairs wide wide pairs pairs pairs wide wide pairs wide wide wide' by default and 'pairs wide pairs pairs wide pairs pairs pairs pairs pairs wide pairs' under `-XX:hashCode=0`, and twelve 'wide' under both on D's code (D's REPORT.md, R-996) (h). The behaviour that took the slice off the list, a bridge that calls an abstract method on one compile and a body on another, is gone, and the test showed both draws on the base as the record asked (D2) (h, i).

**What remains, and its site.** R-996's landed line: two cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` on `d06e4710e5`, one under `-XX:hashCode=0`, differ in 17 of its 241 classes, 16 in a dispatch method's order of tests between excluding arms (`GreaterThan` before or after `Unordered`; `FZZ32`, `FZZ64`, `FNN64`), 1 in the order of its methods; no method that a call reaches changes (o, `facts-extract.sh 'R-996'`). Two limits of that line (i):
- It measures the compiler's prelude, which the switch-over deletes, not the fourteen components of the one library that the compiled path moves onto; no run compared those under two hash modes (h: D's REPORT.md, R-996, names only `CompilerBuiltin`).
- It names no site. Read in the code, no run shows it: `OverloadSet.split` fills `pofuns` in the iteration order of `less
~~~~

## [S47] explorations/compile-ladder/rung-compiled-generic-functional/SKEPTIC.md, "Findings"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-functional/SKEPTIC.md#Findings'`

explorations/compile-ladder/rung-compiled-generic-functional/SKEPTIC.md:21-32, 4229 bytes, cut at 2500.

~~~~
## Findings

1. **A forked argument that is an overloaded function as a value died (defect of the change; fixed).** `three(work(3), hh, work(4))`, `three(a: ZZ32, g: ZZ32 -> ZZ32, b: ZZ32)`, `work` a loop, so the arguments fork; walk prints 10. On the worker's head (`run4.sh SiteFork`): `java.lang.Error: Unable to read serialized data for Intersection??, recommend you delete the Fortress bytecode cache and relink`. `genParallelExprs` names the task's `result` field by the argument's type, the intersection, which no class names; `receiveAt` had carried the receiving arrow into the task, as REPORT.md's decision 4 says, but the task class could not load. Decision 4's "no run reaches a forked function value, so only reading shows it" is where I differ: this run reaches it.
2. **An overloaded function as a value that no call's parameter receives dies at run time in three places (incomplete repair of R-448; recorded).** Each crashed the code generator on the base (R-448's 'IndexOutOfBoundsException'); walk runs each:
   - captured by a function expression (`f = hh`, `c = fn (y: ZZ32): ZZ32 => f(y)`), and a top-level `ff = hh`: 'Unable to read serialized data for Intersection??' (`run4.sh SiteCaptured`, `SiteTopVar`); R-1421, `compiler_tests/XXXOverloadedFnValueCaptured`;
   - returned at a declared arrow type (`getH(): ZZ32 -> ZZ32 = hh`, `getH()(z)`): 'IncompatibleClassChangeError: Class ...$\=hh{...}?$\=Arrow?fortress\|AnyType\%Any,...FZZ32? does not implement the requested interface \=Arrow?...FZZ32,...FZZ32?' (`run4.sh SiteReturn`); R-1422, `compiler_tests/XXXOverloadedFnValueReturned`.
   A field (`W(hh)`), two arguments (`pair(hh, hh)`), a dotted call's argument, an `if` at a typed binding, a variable passed on (`app(f, z)`), a functional method's name (`apS(area, s)`), each runs, 1/21/1/1/1, 2, 1/3, 4, as walk (`SiteField`, `SitePair`, `SiteDotted`, `SiteIf`, `SiteVarArg`, `FmValue`). Neither failure is small: the first is R-559's mechanism, a run-time class for an intersection type, at a variable's field; the second asks a cast at every return site. Fork X3: reported, its rows drafted.
3. **The refusal reaches more than R-1420 said, and Appendix I's new sentence said more than holds (correction).** `p: String -> () = println` (one library) and `g: RR64 -> RR64 = sgn` beside `sgn[\nat n\](v: Vector[\RR64,n\])`: 'Can't compile an overloaded function as a value that no arrow type receives yet, where a declaration has static parameters or varargs, or the dec
~~~~

## [S48] explorations/reviews/compiler-architecture-review-2026-12-14.md, "3.3 The result"

`facts-extract.sh 'doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#3.3 The result'`

explorations/reviews/compiler-architecture-review-2026-12-14.md:361-404, 2575 bytes, cut at 2500.

~~~~
### 3.3 The result

```
$ nice -n 19 trial.sh /home/user/fortress-base41 <scratch>        # the appendix's script
== compiled jars, cold prelude
same fortress.CompilerBuiltin.jar: 305 entries (241 classes), 0 differ, 0 in one only
TOTAL jars 2, entries 306, classes 242, jars differing 0
== compiled jars, one library (program cold, library copied)
same CC64MandelbrotStored.jar: 72 entries (64 classes), 0 differ, 0 in one only
TOTAL jars 15, entries 3393, classes 2260, jars differing 0
== stamped classes
same expanded.jar: 894 entries (894 classes), 0 differ, 0 in one only
$ python3 -I jarcmp.py cold-A/nativewrapper_cache cold-B/nativewrapper_cache | tail -1
TOTAL jars 16, entries 16, classes 16, jars differing 0
```

**What was really compared.** The cold comparisons are AnyType, CompilerBuiltin and the 16 prelude native wrappers: 322 entries in all. Add the program's 72 entries and the 894 stamped classes, and that makes 1,288 entries compared. The library's jars in the "one library" line were copied into both folders, so their equality proves nothing.

**The comparator.** The raw files differ, and a one-bit change is caught:

```
$ cmp -s cold-A/.../fortress.CompilerBuiltin.jar cold-B/.../fortress.CompilerBuiltin.jar || echo differ
raw jar files differ (zip metadata)
$ python3 -I jarcmp.py neg/a neg/b          # one bit flipped in one class of a copy of the program's jar
DIFFER CC64MandelbrotStored.jar: 72 entries (64 classes), 1 differ, 0 in one only
   differs: CC64MandelbrotStored$maxIter.class
```

**The program and the verifier.**

- The run printed `totals 19046 19046 19046; sum of z.re -470.30029335429936` and `PASS`.
- With `-Xlog:verification=info`, the fall-back list is F-521's seven: `FortressBuiltin$NN32`, `$RR32`, and `FortressLibrary$NN64`, `$RR64`, `$ZZ`, `$ZZ32`, `$ZZ64`.
- All 894 stamped classes are version 50.
- The 17 native wrappers of the one library's folder are version 69. 9 were verified "with new format", and none fell back.

The trial took about 2 minutes from start to end, and the base build was left clean (`git -C /home/user/fortress-base41 status --porcelain` prints nothing).

**What it proves.** The harness has no noise of its own on one build:

- two cold compiles give equal classes, as F-354 has it;
- the stamped classes of two runs at one thread are equal, which F-354 does not cover;
- the comparator catches a change.

It does not prove that two **builds** of equal code give equal classes. F-354 says no run has compared t
~~~~

## [S49] explorations/java-baseline/REPORT.md, "6. Fork/join: the baseline in the shape of the library and the compiled runtime"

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

## [S50] explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-choice-varargs-numerals/REPORT.md:12-31, 4547 bytes, cut at 2500.

~~~~
## 1. What changed and why

Walk chose among the declarations that apply to a call by `FTypeTuple.moreSpecificThan` on their domains as declared (the team's line, `OverloadedFunction.java:837` at `a874948ac`; `moreSpecificDeclaration`, `OverloadedFunction.java:3511` at the base). Three readings were missing:

- A varargs declaration's domain is `[T...]`, a rest type that is a subtype of no tuple and of no plain type but `Any`, so beside `f(x: ZZ32)` neither declaration was more specific at `f(n)`, and the overloads' order ran `f(xs: Object...)` (R-1309).
- A dotted method's domain was read without its receiver, so at `x.m(n, n)` for `x: U` the subtrait's `m(xs: ZZ32...)` and the inherited `T.m(x: ZZ32, y: ZZ32)` were equal at the expansion, and the order of the object's methods ran either, an order that follows whether the run analysed the component or loaded it from walk's cache (R-1550). Where the arguments convert, as `w(xs: ZZ64...)` beside `w(x: ZZ64, y: ZZ64)` at two `ZZ32` values, the coerced comparison found the two equal and stopped, 'Ambiguous coercion'.
- A numeral's own coercion reached only a declaration with as many parameters as the one that fits the numerals at their default (`belowByNumerals`, its `domain.size() != asIsDomain.size()` guard), so `f(1, 2)` ran `f(a: Any, b: Any)` beside `f(p: (NN32, NN32))`, which the numerals reach element by element (R-1508).

The edit, in walk's choice at a call only (`OverloadedFunction.java`, between `addOverload` and `make`), and the receiver's one reading in `Overload.java`:

- `Overload.MethodOverload.withReceiver(mc, params)` (`Overload.java:43-52`): the parameter types with the receiver, the type that declares the method, first. MethodOverload's constructor, the load check's reading, calls it, and so does the choice.
- `atCall(f, inf, n, receiver)` (`OverloadedFunction.java:3535-3556`): a declaration's parameter types as a call of `n` arguments compares them: one tuple parameter as its elements (`getNormalizedDomain`), a varargs parameter at its expansion to the call's arguments; for two dotted methods, the receiver first and the parameter type, the tuple of those, second.
- `plainDottedMethod(f)` (`OverloadedFunction.java:3558-3566`): a dotted method without static parameters of its own, the methods whose receivers the choice reads.
- `moreSpecificDeclaration` (`:3517-3533`) compares `atCall` domains, with receivers where both declarations are plain dotted methods; `preferredDeclaration` (`:3311`)
~~~~

## [S51] explorations/compile-ladder/rung-numeral-most-specific/REPORT.md, "10. Decisions"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-most-specific/REPORT.md#10. Decisions'`

explorations/compile-ladder/rung-numeral-most-specific/REPORT.md:176-189, 3600 bytes, cut at 2500.

~~~~
## 10. Decisions

Each is within the decisions on record and the batch's forks; none is the curator's to take.

1. **"The most specific" between the declaration that fits the numeral at its default and one that the numeral's coercion reaches is read by subtyping of the declared parameter types.** Way not taken: the coercion chapter's relation, under which a type is more specific than one it coerces to. Evidence: under that relation `RR32` is more specific than `RR64`, so `f(1.5)` beside `f(x: RR32)` and `f(x: RR64)` would run the `RR32` declaration and `x^2.0`-like calls would move: a change of what the default chooses, which the rung's section reserves. Walk's existing comparison in the same function is by subtyping (`OverloadedFunction.java:2329-2336`). P-46's cases are all subtype cases (`Any`, `Number`). Among declarations all reached by coercion the chapter's relation stands, as before.
2. **A numeral-reached declaration counts only where every other argument fits as it is.** Way not taken: also where a value needs its coercion. Evidence: P-46, "for a value's coercion it is not taken".
3. **Where several numeral-reached declarations lie below the fitting one and none is the single most specific, the fitting one stays, with no error.** Way not taken: 'Ambiguous coercion'. Evidence: P-46 and P-173, "its default as the last resort"; the call was valid before.
4. **The checker makes the comparison only where a most specific fitting candidate has a numeral at a parameter that is not of the numeral's default type.** Way not taken: the attempt with coercion at every call with a numeral. Evidence: at the default's own type no declaration lies strictly below by a numeral's coercion; P-148; the profile of 5.7.
5. **Walk's cache leaves out a choice that asked a program's type for its numeral coercion; the key is unchanged.** Ways not taken: a key that holds the numeral's value, which makes one entry for each numeral of a program; a key that holds the answer of each `where` clause, which the key's form, a list of types, does not carry. Evidence: `Numerals.java:646-702`; the test's `y = 300` between two `y = 7`.
6. **A numeral that a program's coercion refuses by its `where` clause is not applicable to that declaration, so `y = 300` for `y: Byte` compares at the default and is `false`.** Way not taken: a refusal of the call. Evidence: the rule's words, "a parameter whose type declares a coercion from the numeral's type, by that coercion"; `Numerals.numeralCoercion
~~~~

## [S52] explorations/compile-ladder/rung-numeral-most-specific/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-numeral-most-specific/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-numeral-most-specific/REPORT.md:13-33, 4518 bytes, cut at 2500.

~~~~
## 1. What changed and why

**The rule (P-46, P-49, P-173).** At a call, a numeral is applicable to a parameter that fixes no type, at its default, and to a parameter whose type declares a coercion from the numeral's type, by that coercion. Among the applicable declarations the most specific runs; where two are not ordered, the one that the default fits.

**The checker**, `scala_src/typechecker/impls/Functionals.scala`, in `typedApplicationOfChecked` only (`:807-848`, `:850`, `:944`), and `numeralTie` (`:884-928`):

- `numeralAttempt` (`:824-845`). Where the attempt by subtyping is kept and the call has a numeral argument, the most specific candidates of that attempt that need no coercion are its heads. Where a head has a numeral at a parameter whose type is not the numeral's default type, the attempt with coercion is taken with the same expected type, and of its candidates those are kept that need a coercion, only at numeral arguments (`onlyNumerals`, `:819-822`), and whose declared arrow lies strictly below every head's by subtyping of the declared domains (`coercions.moreSpecificDeclared`, `scala_src/typechecker/CoercionOracle.scala:85-88`). If there are such candidates and their result converts to the expected type, they are the call's candidates.
- `resolved` (`:850-942`) is the former tail of the function, from the candidates of an attempt to the call's candidates and type, as a local function. It is called quietly on the numeral candidates first; where they do not resolve to one declaration, it is called on the attempt that the function chose before, with its errors signalled as before (`:944`). So of two declarations not ordered, the one that the default fits stays.
- `numeralTie` (`:893`): the condition that the tied candidates differ only at numeral positions is gone; the call must have a numeral. The readings and the choice among the candidates that the readings fit are unchanged. This is fork N2: `mul(1.0, f)` and `1.0 s` resolve at the declaration that the float numeral's default, `RR64`, fits as it is.
- No signature changed. `retypedApplication`'s call (`:796-798`) stands where it was. Nothing in `checkApplicableWithInference` was touched; the rule needed no change there.

**Walk**, `interpreter/evaluator/values/OverloadedFunction.java`:

- `bestMatchForNumerals` (`:2325-2358`): after the declaration that fits the numeral as it is has been found (with the existing comparison against the one that the defaults alone fit), `belowByNumerals` is 
~~~~

## [S53] explorations/reviews/omitted-types-intent-2026-11-16.md, "2. The api states the types. Built on both paths."

`facts-extract.sh 'doc:explorations/reviews/omitted-types-intent-2026-11-16.md#2. The api states the types. Built on both paths.'`

explorations/reviews/omitted-types-intent-2026-11-16.md:43-100, 2105 bytes.

~~~~
### 2. The api states the types. Built on both paths.

The api, `Shapes.fsi`, states every type once:

```fortress
api Shapes

object Rect(w: ZZ32, h: ZZ32)
    tag: String
    area(): ZZ32
    scaled(k: ZZ32): ZZ32
end

describe(r: Rect, title: String): String
origin: ZZ32

end
```

The component, `Shapes.fss`, states none:

```fortress
component Shapes
export Shapes

object Rect(w, h)                         (* left out: both types.  In full: object Rect(w: ZZ32, h: ZZ32) *)
    tag = "cm"                            (* In full: tag: String = "cm" *)
    area() = w h                          (* In full: area(): ZZ32 = w h *)
    scaled(k) = k w h                     (* In full: scaled(k: ZZ32): ZZ32 = k w h *)
end

describe(r, title) = title || " " || r.area().asString || r.tag
                                          (* In full: describe(r: Rect, title: String): String = ... *)
origin = 0                                (* In full: origin: ZZ32 = 0 *)

end
```

The program:

```fortress
component UseShapes
import Shapes.{...}
export Executable
run(): () = do
    r = Rect(6, 7)
    println describe(r, "area")
    println (r.scaled(2) + origin)
end
end
```

- What the words promise: fields, method parameters and return values without written types. This program leaves out all three kinds, and an object's parameters too.
- What is inferred, and from where: every type, from the api's declaration of the same name. This is the one rule that the team wrote down (below).
- Today: walk prints `area 42cm` and `84`. Compiled (`fortress compile Shapes.fss`, `fortress link UseShapes.fss`, `fortress run UseShapes`) prints `area 42cm` and `84`.
- The difference between the paths: the compiled checker really gives `k` the type `ZZ32` and checks the body with it (the answer to note 9 measured this: a wrong body is refused). Walk never compares a component with its api (ledger R-841). It runs because it checks nothing.

This answers the question of note 9 for a component: nothing defaults to `Any`. The signature is stated once, in the interface, and not repeated in the implementation.
~~~~

## [S54] Specification/basic/components/source-code.tex, "Export Statements"

`facts-extract.sh 'doc:Specification/basic/components/source-code.tex#Export Statements'`

Specification/basic/components/source-code.tex:288-492, 9723 bytes, cut at 2500.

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

## [S55] explorations/compile-ladder/rung-method-forwarders/REPORT.md, "Decisions"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-method-forwarders/REPORT.md#Decisions'`

explorations/compile-ladder/rung-method-forwarders/REPORT.md:152-161, 2769 bytes, cut at 2500.

~~~~
## Decisions

1. **The lower type's declaration replaces, not the path-wise `providedMethods`.** Ways: (a) the checker's `providedMethods`, the specification's inheritance path by path; (b) the team's rule, a declaration of a strict subtype replaces, with the comparison repaired; (c) keep `allMethodsNotIdenticallyCovered` and drop a second method of one name and descriptor as it is written. I built (a) first: it passed the two tests and then wrote `m` twice into `object O extends { X, A, B }` of the plain diamond (`ClassFormatError: Duplicate method name "m" ... in class file PDiamond$O`), a program that prints B on the base and under walk. (b) keeps that program and repairs R-990. (c) is the rehearsal's hack, whose choice depended on the order. Chosen: (b).
2. **A new function, not a repair of `removeIdenticallyCoveredMethods`.** Ways: repair the shared helper, which also feeds the dispatch methods' gathering (CodeGen.java:499, :1147 on the base) and `methodsNamed`; or a new function for the forwarders only. Chosen: the new function. The shared helper's other callers decide which declarations a dispatch method holds, a reserved point, and no test of this rung fails through them.
3. **The api's body by the checker's reading.** Ways: forward to every body-less declaration of an api's trait; forward to those without the modifier `abstract`; read the exporting component's index for a body. Chosen: the second, the checker's `isAbstractFnDecl`, with a field's getter and setter left out, since a trait's field never has a body. The third is exact but needs the component's index, which a compile against an api does not hold.
4. **The looked-up signature removes parameter 0 only where not narrowing.** Ways: remove parameter 0 in every case; or leave the narrowing call as it is. Chosen: the second. The narrowing call's signature has no leading self and its own TODO ('Buggy if narrowing self and not-self', CodeGen.java:861); no test of mine fails through it.
5. **Step 1's test shaped round R-695,** as the section above says. Way not taken: keep the object below `Tord` and wait for rung K, which would leave the test red in this rung.
6. **R-573's kin as an expected failure with a rewrite of R-573, not a new row.** The defect is R-573's by its message and its site; the new program is its self-second case, which R-571's note named.
7. **The diamond as a plain test and a new row (home 3).** The plain diamond's answer is the base's and walk's; the test guards the rule of 
~~~~

## [S56] explorations/compile-ladder/rung-method-forwarders/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-method-forwarders/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-method-forwarders/REPORT.md:11-17, 2509 bytes, cut at 2500.

~~~~
## What changed and why

Three edits of the code generator, in the members that the rung's section names.

1. **One method once (R-990; fork M1).** `CodeGen.dumpMethodChaining` gathered its candidates with `STypesUtil.allMethodsNotIdenticallyCovered`, which drops a declaration that a declaration of a strict subtype covers with an equivalent domain. It compared the two domains as schemas over each declaring trait's own static parameters, bounds included (`fullyReplacedMethodDomain`, STypesUtil.scala:1599). For `mx(self, other: T): T` in `Mmx[\T extends Mmx[\T\]\]` and in `Tord[\T extends Tord[\T\]\]` the two schemas differ in the bound, so neither covered the other, both stayed, and each got a forwarder under one name and descriptor. The gathering now calls the new `STypesUtil.allMethodsNotReplaced` (STypesUtil.scala:1748; CodeGen.java:980): a declaration is left out when another of the same name and kind, with self at the same position, is declared by a type strictly below its own and has the same parameter types without self, compared at the instance that the extends clauses give (`paramsWithoutSelfApart`, STypesUtil.scala:1780, the comparison of `providedAndOverridden`). The rule is a property of pairs of declarations, so the result does not depend on the order in which the methods are gathered.
2. **A body in an api's trait (R-732; fork M2).** The loop skipped every declaration without a body. A declaration read from an imported api never has one. `hasBodyInItsTrait` (CodeGen.java:1051) now keeps a body-less declaration whose declaring trait is named with an api and which has no `abstract` modifier, the reading of the checker's `isAbstractFnDecl`; a field's getter or setter stays skipped. The forwarder that `generateForwardingFor` then writes calls the static body, or for a generic method the closure finder, in the api trait's class of default methods, which the exporting component's jar holds.
3. **Self not first (R-571).** `generateForwardingFor` looks a forwarder up among the names and signatures of the object's dispatch methods, so as not to write it beside one. It built the signature to look up by removing parameter `selfIndex` from the static body's signature, whose self is always first; with self second it removed the first argument instead and found nothing, and the forwarder was written beside the dispatch method of the same name and descriptor. Where it is not narrowing it now removes parameter 0 (CodeGen.java:870-873). The narrowing call is u
~~~~

## [S57] explorations/compile-ladder/rung-label-exit/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-label-exit/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-label-exit/REPORT.md:12-20, 2029 bytes.

~~~~
## What changed and why

`CodeGen.java` gets two members directly above `defaultCase` (`compiler/codegen/CodeGen.java:1800-1881`), and the runtime one class, `runtimeSystem/LabelExit.java`.

- `forLabel` (`CodeGen.java:1817`) makes a new `LabelExit.Target` for each evaluation of the block and keeps it in an immutable local under the label's name. The body is compiled in a nested scope that holds that local. An exception-table entry for `LabelExit`, written after the body's code so that the entries of a label, a `try` or an `atomic` block nested in the body come first, leads to a handler that calls `LabelExit.valueAt(target)`: it answers the exit's value where the exit names this evaluation and throws every other exit on. The value is cast to the label's type.
- `forExit` (`CodeGen.java:1862`) evaluates the `with` value, or pushes `()`, loads the target's local, and throws `LabelExit.of(value, target)`.
- `LabelExit` (`runtimeSystem/LabelExit.java:14`) is a Java `Error` that is no `FException`, without a stack trace. `LabelExit.Target` (`:19`) is an `FValue`, so that a closure holds it as it holds any immutable variable.

How an exit reaches its label from a loop's body. The body of a `for` is a function expression, and an arm of a parallel group a task; each takes the variables of the enclosing block that its body names from `FreeVariables`, in which every identifier counts (`compiler/codegen/FreeVariables.java:98`), the target of an exit among them. So the closure's class gets a field for the label's local with no change to `forFnExpr`, `delegate` or `forLetFn`. The checker lets no variable in scope share a label's name ('Cannot use an existing identifier … for a 'label' expression', `scala_src/typechecker/impls/Misc.scala:704`), so the name is free in the code generator's environment of locals. The exit thrown in the closure passes the library's code, and a group of forked arms joins the arms that it forked before it throws the exit on (`CodeGen.joinForkedArms`, `CodeGen.java:1681`; P-175).
~~~~

## [S58] explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-exits-tasks/REPORT.md:11-31, 7592 bytes, cut at 2500.

~~~~
## What changed and why

| step | row | commit | file and member | test |
|---|---|---|---|---|
| 1 | R-890, R-891 | `a135d47f86` | `CodeGen.forTry` (`CodeGen.java:3048`) | `compiler_tests/FinallyOnEscape` (promoted from `XXXFinallyOnEscape`), `TryFinallyNoCatch` (promoted from `XXXTryFinallyNoCatch`) |
| 2 | R-1041 | `0d37c02012` | `CodeGen.forLabel` (`:2576`), `forExit` (`:2624`); `LabelExit.of`, `completed`, `leave` (`runtimeSystem/LabelExit.java:45-64`); `LibraryNames.exceptionClass` (`compiler/runtimeValues/LibraryNames.java:39`) | `compiler_tests/ExitAfterLabelCompletedCompiled`, rewritten |
| 2 | R-1403 | `08b29740aa` | none (walk's half, measured) | `tests/XXXLateExitDiscardsAtomicWalk.fss` |
| 3 | item 501 | `90f4dff953` | `CodeGen.joinForkedArms` (`:2435`); `BaseTask.unforkIfNotStarted` (`BaseTask.java:137`) | `compiler_tests/GroupJoinsOnJvmErrorCompiled` |
| 4 | R-876 | `729d4a2527` | `BaseTask.joinOrRun` (`:175-196`) | `compiler_tests/DrandomScheduleFreeCompiled` |
| 5 | R-987 | `e5c65dcc46` | `ParallelismAnalyzer.forComponentDoFirst`, `for_RewriteFnAppOnly` (`compiler/codegen/ParallelismAnalyzer.java:202`, `:218`) | `compiler/codegen/ForkByWorkJUTest` |
| 6 | R-1349 | `8267b60524` | `CodeGen.forObjectDecl`'s field loop, step 4 (`:6061`) | `compiler_tests/FieldInitializerReadsEarlierField` (promoted from `XXXFieldInitializerReadsEarlierField`) |
| 7 | R-996 | `60eda9af65` | `OverloadSet.split`, `ARM_ORDER` (`compiler/OverloadSet.java:394`, `:502`) | `compiler/codegen/DispatchOrderJUTest` |
| 7 | R-996 | `85e5eb1568` | `CodeGen.dumpMethodChaining`, `inWrittenOrder` (`CodeGen.java:1107`, `:1193`) | `compiler/codegen/ForwarderOrderJUTest` |

1. **R-890.** `forTry` emitted the `finally` block once, after the label that the block's normal completion and a taken `catch` reach; the rethrow and `throwForbiddenException` threw before it, an exit (a `LabelExit`, no `FException`) passed it, and a `catch` body that threw skipped it. Now one copy of the `finally` block runs after the normal ways, and a handler of every `Throwable` (type `null`) over the block and its clauses, written after the clauses' code so that nested entries come first, keeps the escaping throwable in a compiler local, runs the same copy, and throws it on. A `try` with only a `finally` clause no longer installs the `FException` handler that fell into the `finally` block with the exception on the stack, which was R-891's `VerifyError`. One copy, not one per way out as javac writes, sinc
~~~~

## [S59] explorations/coordinator/CLIMB-BATCH-31.md, "Forks the batch takes"

`facts-extract.sh 'doc:explorations/coordinator/CLIMB-BATCH-31.md#Forks the batch takes'`

explorations/coordinator/CLIMB-BATCH-31.md:600-632, 11702 bytes, cut at 2500.

~~~~
### Forks the batch takes

Of the forks below only H2 (item 5) is consequential, and its default builds nothing. Each other fork builds within a decision on record or chooses where the record leaves an implementation open, and each can be undone.

1. **B1. One record, two runs.** Run 1 is M, K, L, A, V and X; run 2 is T, O and E on run 1's landed tree. **Default: so.** Way not taken: one run of nine rungs, in which M and T would edit `CodeGen.generateForwardingFor` and `dumpMethodChaining` together, O would be built without V's two repairs, and E could meet K at a returned value. The reason: `references/batch.md`, "The go".
2. **B2. A's two compiled tests join the atomic runs.** **Default: `AtomicExprCompiled` and `AtomicFieldCompiled`, three runs each at four threads.** The reason: each is a test of a race.
3. **B3. Of the rows that climb batch 32's review offered, and R-1032, R-1033, R-1034, R-1035, four are built and the others wait.** R-1014 and R-1030 are rung E; R-1031 and R-1013 are tried by a run, in E and in M; R-1028, R-1029, R-1005, R-1007, R-1009, R-1010, R-1012, R-1015 and R-1035 wait for the batch after; R-1032 waits for review-queue item 552; R-1033 and R-1034 are no work of a batch. **Default: so.** Way not taken: a checker rung for R-1028 and R-1029 in run 1, about 0.7M, for two gaps that are no wall on the path to the switch-over.
4. **H1. Varargs is left out.** **Default: so; first rung once a program compiles against the one library.** Way not taken: a rung that compiles only a declaration whose body does not read the parameter, which no line of the library has. The reason: PROBES, section 2.
5. **H2. The prelude's half of the merge is in no run.** P-178 and P-37's exception ask that the prelude's number types take the form of a `value object` before the switch-over. The declaration alone compiles and then stops every compiled program, since the hand-written run-time class of each type extends a class that the code generator writes only for a trait (PROBES, section 8). **Default: it waits for a probe of the smaller way, in which the code generator writes for these objects what it writes for a trait today, and is then one rung; `NN32` and `RR32` of the prelude, which are traits there, go with it.** Way not taken: a rung tonight without a probe; or the larger way, a value object with a JVM payload in the code generator, which the switch-over needs and the carriers' review sized at about three rungs. The one library's half does not wait fo
~~~~

## [S60] explorations/compile-ladder/rung-comprises-cast/REPORT.md, "Points to report reached"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-comprises-cast/REPORT.md#Points to report reached'`

explorations/compile-ladder/rung-comprises-cast/REPORT.md:143-152, 1805 bytes.

~~~~
## Points to report reached

1. Each place where the cast is now emitted, and the test that decides: the table under "What changed and why"; the deciding test is conditions 1 to 4 (`CodeGen.java:7436-7459`).
2. R-991's reproducer and R-695's test, failing on the base and passing after: the runs above.
3. R-307's `XXXNatOpenRun` and R-815's case: unchanged, by the run `edit4`.
4. The bytecode of a call that needs no cast, before and after: identical (`KNoCast`, 336 lines of `javap`); the library's jars hold the same count of casts.
5. The shadow patch still applies: exit 0.
6. The specification's sentence, before and after: above.
7. Files for STAGE_BLIND: above. No file beyond those named. Within `CodeGen.java`, members beyond the three that the section names were edited by one line each: `generateActualMethodCode` (`:3011`), `generateTraitDefaultMethod` (`:2864`), `GenericMethodBodyMakerFnDecl` (`:2496`), `forExprsSerial` (`:5397`) and `evalArg`'s last branch (`:7289`). A trait's default body, which holds both rows' cases, is not compiled through `generateFunctionalBody`; the line there (`:2951`) is reached by no program found, since `self` in an object has the object's type.
8. The reserved point, a cast at a place that verifies today: reached, at a declared trait type. The worker's programs found none; the skeptic's did (SKEPTIC.md, "The reserved point"). Where the declared type is a trait strictly below self's trait, as `mid(self)` for `mid(m: M)` in `trait Q comprises { M }` with `trait M extends Q comprises { R1, R2 }`, the base emits no cast and the class verifies, since the verifier does not check an interface type; the rung emits `checkcast M`. The program prints the same on both. At an object type each such place failed verification on the base. A model line: none.
~~~~

## [S61] explorations/compile-ladder/rung-comprises-cast/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-comprises-cast/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-comprises-cast/REPORT.md:11-36, 3256 bytes, cut at 2500.

~~~~
## What changed and why

The checker reads `self` as more than its trait in two kinds of trait: one whose `comprises` clause lists types (P-60; `var-ref.tex:64-69`), and one with a self-type parameter (P-146; `var-ref.tex:70-76`). It carries the reading as the type of `self`, a `TraitSelfType` with the listed types or the self-type parameter beside the trait. So `den(self)` checks for `den(r: R)` in `trait Q comprises { R }`, and `twin(self): S = self` checks in `trait Shape[\S extends Shape[\S\]\]`. On the JVM the value is typed by the trait's interface, and the verifier refuses a class that passes or returns it at the object's class.

The new member `castToTypeBelow(Expr, Type)` (`CodeGen.java:7436-7459`, directly above `conditionallyCastParameter`) emits a cast when all of these hold:

1. the declared type is a trait type or a type variable;
2. the expression's static type is self's type, a `TraitSelfType` whose list is not empty;
3. the trait does not list a type at a `where`-clause variable (`TypeAnalyzer.opensSizes`);
4. the trait is not a subtype of the declared type, and the declared type is a subtype of the trait (`TypeAnalyzer.lteq`, the general subtype test, which reads only `extends` clauses once the self type is replaced by its trait).

It is called at three kinds of place:

| place | where | what reached it before |
|---|---|---|
| a single argument of a function, a method or a constructor | `evalArg`, `CodeGen.java:7417` | nothing: the branch evaluated the argument and cast nothing |
| a typed binding and an assignment | `forExprsSerial`, `CodeGen.java:5525` | `conditionallyCastParameter` with the variable's own type as the value's, which never differs |
| a method's returned value | `generateActualMethodCode`, `CodeGen.java:3126`, through the new field `declaredResult` (`:7296`) set by `generateTraitDefaultMethod` (`:2864`), `generateFunctionalBody` (`:2951`) and the generic method's body maker (`:2496`) | nothing |

Two or more arguments, an operator's operands and the forked forms already pass through `conditionallyCastParameter`, which casts wherever the two types differ, so `sum(self, self)` ran on the base.

Three findings shaped the test in condition 2 and 4:

- Only `self`, and a value that has its type, gets the reading. A variable `q: Q` at `den(r: R)` is refused by the checker: 'R->ZZ32 is not applicable to an argument of type Q.' (probe D below). So the mission's "a value typed by trait Q" is, in the checker as built, `self`.
- A
~~~~

## [S62] explorations/compile-ladder/rung-self-arm-closure/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-self-arm-closure/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-self-arm-closure/REPORT.md:11-58, 6098 bytes, cut at 2500.

~~~~
## 1. What changed and why

The checker reads `self` in a trait whose `comprises` clause lists types as also a value of the listed type (P-60), and in a trait with a self-type parameter `X` as `T ∩ X` (P-146). Rung K made the code generator cast such a `self` at a call's single argument, a typed binding, an assignment and a method's returned value. Three shapes were left, and each failed when its class loaded:

1. **A conditional's arms (R-1051).** `forIf` emitted each arm and joined them with no cast. One arm left the trait's interface on the stack and the other the listed type's or the parameter's class; the verifier merges them to `Object`, and the `areturn` at the declared type fails: 'VerifyError: Bad return type'. `castToTypeBelow` at the method's return read the conditional's type, which the checker gives as the winning arm's type (`scala_src/typechecker/impls/Misc.scala:529-583`), `R` or `T`, not self's, and emitted nothing. Now `forIf` takes the conditional's type (`CodeGen.java:4535`) and calls `castToTypeBelow` on each arm after its code (`:4558` for each `if` and `elif` clause, `:4568` for the `else`). A `case` expression is desugared into a conditional, so its clauses are cast too (a base failure, now passing; section 5).
2. **A closure's result (R-1050).** `forFnExpr` and the closure of a local function returned the body's value with no cast. Now each calls `castToTypeBelow(body, rt)` on the declared return type after the body (`CodeGen.java:3968` in `forFnExpr`, `:4127` in `localFunctionClosure`).
3. **The circular load (R-1052).** An object that lists a trait with a self-type parameter first extends, as its JVM superclass, that trait's default-method class at itself: `public final class …$Pt extends …$\=Shape?…%Pt?$DefaultTraitMethods implements …$\=Shape?…%Pt?` (javap of the test's jar). Defining `Pt` makes the JVM load that superclass, which the loader expands from its template (`InstantiatingClassloader.readAndExpandGenericThing`). In `tagOf(other: S) = other.tag` the template calls `tag` by `invokeinterface` on `S`; with `S` at `Pt`, `MethodInstantiater.visitMethodInsn` called `Class.forName("…$Pt", true, icl)` to learn whether `Pt` is an interface and so choose the opcode, while `Pt` was being defined: 'ClassCircularityError'. Now it reads that answer from the access flags of the class file that the loader would define for the name, through the loader's own resource lookup and ASM's `ClassReader.getAccess()`, and loads no
~~~~

## [S63] explorations/reviews/model-comparison/probe-2026-11-18.md, "Point 1"

`facts-extract.sh 'doc:explorations/reviews/model-comparison/probe-2026-11-18.md#Point 1'`

explorations/reviews/model-comparison/probe-2026-11-18.md:25-57, 2638 bytes, cut at 2500.

~~~~
## Point 1: two `self` arms compared by `.equals`

The suspicion: `castToTypeBelow` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:8010`) gives up on a union whose elements other than `Bottom` are not one type by `.equals` (`:8020`). `TraitSelfType.equals` compares the node's `TypeInfo` too (`ProjectFortress/src/com/sun/fortress/nodes/TraitSelfType.java:81-83`), so two `self` arms with distinct nodes could make two unequal elements, and no cast.

Ledger, before the runs: `ledger-find:self typecase`, `self arm*`, `self conditional` and `castToTypeBelow` find R-1070, R-1051, R-1071 and R-1053, and none holds two `self` arms. R-1070 is the neighbouring shape, `self` in one arm and another value in the other.

Programs (`evidence/probe-2026-11-18/`):

- `ProbeTwoSelfArmsComprises.fss`: `both(x: Any): R = typecase x of s: String => self else => self end` in `trait Q comprises { R }`, `R` a value object.
- `ProbeTwoSelfArmsSelfType.fss`: `both(self, x: Any): T = typecase x of s: String => self else => self end` in `trait Tord[\T extends Tord[\T\]\]`, for `object Num(v: ZZ32) extends Tord[\Num\]`.
- `ProbeTwoSelfArmsUnionType.fss`: the first typecase passed to `takeS(s: String)`, so that the checker's refusal prints the typecase's type. It is meant to be refused.

Results:

    $ run-one.sh ProbeTwoSelfArmsComprises          # and the same for ProbeTwoSelfArmsSelfType
    compile exit=0
    == run ProbeTwoSelfArmsComprises (verifier on)
    REACHED
    PASS

    $ run-one.sh ProbeTwoSelfArmsUnionType
    ProbeTwoSelfArmsUnionType.fss:8:27-11:8:
        Could not check call to function takeS
        - String->ZZ32 is not applicable to an argument of type OR((Q & {R})).

    $ javap -c -cp default_repository/caches/bytecode_cache/ProbeTwoSelfArmsComprises.jar 'ProbeTwoSelfArmsComprises$Q$DefaultTraitMethods'
      public static ProbeTwoSelfArmsComprises$R both(ProbeTwoSelfArmsComprises$Q, fortress.AnyType$Any);
        16: goto          27
        21: goto          27
        27: checkcast     #25                 // class ProbeTwoSelfArmsComprises$R
        30: areturn

**Verdict: not reproduced.** The checker gives a `typecase` whose two arms are `self` a union of one element, `OR((Q & {R}))`: the two arms' types are merged before the code generator sees them, so `.equals` at `:8020` never meets two elements for this shape. The method casts to `R` before it returns, and both programs verify and run, at a listed type and at the self-type param
~~~~

## [S64] explorations/compile-ladder/rung-checker-most-specific/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-most-specific/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-checker-most-specific/REPORT.md:14-28, 4479 bytes, cut at 2500.

~~~~
## What changed and why

1. **The signature (fork K1).** `FunctionalMethod.parameters()` (`FunctionalMethod.java:153-168`) reads a functional method's `self` parameter at its plain trait type wherever its declared type is a `TraitSelfType` that lists types: a trait whose `comprises` clause lists types, the prelude's `comprises T` spelling, and the self type from the F-bound as before. It copies the parameter list only where it changes a parameter. The bodies keep the meet: they are checked from the declaration's own AST (`ast()`), and the overloading check's exclusion test reads the own parameters through `selfTyped` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:556-577`), which now finds them different from `parameters()` in a `comprises` trait too. So `Ratio`'s `denominator(self)` is strictly more specific than `QQ`'s, and the instance comparison of the partial order decides the self ties with no special case: in the logged census below no self tie reaches the tie at all.
2. **The order (fork K4).** `candidatesOf` (`Functionals.scala:931-946`) takes each attempt's candidates in the order of their declarations' places, file then line then column. A candidate's place is its index entry's span, or, for a function's overloading, which has none, the span of the overloading's unambiguous name, which the declaration's span makes (`NodeFactory.java:468-472`). `PartialOrder` keeps the input order where neither candidate precedes, so the sort's head, the head of P-60's tie and the call the code generator writes from it are the program's in every run.
3. **The tie (forks K2, K3, K5).** In `resolved` (`Functionals.scala:1153-1206`), where `top` holds two or more:
   - one declaration met twice, by its span, counts once (`sameDeclaration`, `distinct`): `Library/List.fss:96-97`, whose candidates are `List.fss:130` or `:131` twice;
   - the one that `moreSpecificDeclared` puts strictly above every other on its declared arrow decides (`above`, `decided`). The declared arrow (`declaredOf`, `:958-976`) is the overloading's schema, with no static argument inferred; for a dotted method, its original method's arrow with the trait's static parameters lifted, since the schema leaves them free and the comparison crashed, 'T is not in the kind env', on `TraitOwnMethodBesideInheritedCompiled` in the first cut; and `self` at its trait wherever a `TraitSelfType` lists types (`atTrait`), as a dotted method's receiver has it in the index. This 
~~~~

## [S65] explorations/compile-ladder/rung-tuple-parameter/REPORT.md, "The convention as built"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tuple-parameter/REPORT.md#The convention as built'`

explorations/compile-ladder/rung-tuple-parameter/REPORT.md:22-31, 1387 bytes.

~~~~
## The convention as built

A compiled method's JVM parameters follow its declaration:

- one parameter of a declared tuple type: the tuple's elements, one JVM parameter each; the body makes the tuple again;
- one parameter whose declared type names a type parameter: one JVM parameter at every instance, the boxed tuple where the instance is a tuple, as the generic trait's interface declares it;
- several parameters: one JVM parameter each, a tuple among them boxed;
- a generic dotted method's closure: the receiver, then the declared parameters one each, so its one tuple parameter is boxed (`convertGenericMethodToClosureDecl`).

Where the instantiated signature and the body's differ, two bridges join them. The code generator writes, in the class that gives a body at the tuple type, a method of the interface's boxed signature that unpacks the tuple and calls the body virtually (`tupleElementsBridge`). The class loader writes, in an instantiated class, beside a method whose template's one parameter is a type parameter that the instance makes a tuple, a method of the elements that packs them and calls it (`Instantiater.visitMethod`). A dotted call chooses the boxed form by the declarations that the receiver's type holds (`callTakesTupleBoxed`); a call through an interface finds only the boxed form, so it must. A function or operator call passes the elements, as before.
~~~~

## [S66] Specification/basic/expressions/typecase.tex, "Typecase Expressions"

`facts-extract.sh 'doc:Specification/basic/expressions/typecase.tex#Typecase Expressions'`

Specification/basic/expressions/typecase.tex:12-199, 7515 bytes, cut at 2500.

~~~~
\section{Typecase Expressions}
\seclabel{typecase}

\note{This section should be revised according to the changes in the pattern matching proposal.}

\note{Do we want to support \EXP{\KWD{typecase} \mathord{\KWD{self}} \KWD{of} \ldots}?

How about \EXP{\KWD{typecase} (x, \KWD{self}, y) \KWD{of} \ldots}?

[07/23/2007] \EXP{\mathord{\KWD{self}}} is not allowed in a shorthand form of
\KWD{typecase} expresiosn.
% foo(x) = 8
% bar(x) = 3
% trait Parent
%    foo(x) = 10
%    baz(x) =
%      typecase self of
%        Child => bar(x)
%        Parent => 23
%      end
% end
% trait Child extends Parent
%    bar(x) = foo(x)
% end
\begin{Fortress}
{\tt~}\pushtabs\=\+\( \VAR{foo}(x) = 8\)\\
\( \VAR{bar}(x) = 3\)\\
\( \KWD{trait}\:\TYP{Parent}\)\\
{\tt~~~}\pushtabs\=\+\(    \VAR{foo}(x) = 10\)\\
\(    \VAR{baz}(x) =\)\\
{\tt~~}\pushtabs\=\+\(      \KWD{typecase} \mathord{\KWD{self}} \KWD{of}\)\\
{\tt~~}\pushtabs\=\+\(        \TYP{Child} \Rightarrow \VAR{bar}(x)\)\\
\(        \TYP{Parent} \Rightarrow 23\)\-\\\poptabs
\(      \KWD{end}\)\-\-\\\poptabs\poptabs
\( \KWD{end}\)\\
\( \KWD{trait}\:\TYP{Child} \KWD{extends}\:\TYP{Parent}\)\\
{\tt~~~}\pushtabs\=\+\(    \VAR{bar}(x) = \VAR{foo}(x)\)\-\\\poptabs
\( \KWD{end}\)\-\\\poptabs
\end{Fortress}
}

\begin{Grammar}
\emph{DelimitedExpr}
&::=& \KWD{typecase} \emph{TypecaseBindings} \KWD{of}
\emph{TypecaseClauses} \option{\emph{CaseElse}} \KWD{end}\\

\emph{TypecaseBindings} &::=& \emph{TypecaseVars}
\options{\EXP{=} \emph{Expr}}\\

\emph{TypecaseVars} &::=& \emph{BindId} \\
&$|$& \texttt{(} \emph{BindId}(\EXP{,} \emph{BindId})$^+$ \texttt{)} \\

\emph{TypecaseClauses} &::=& \emph{TypecaseClause}$^+$\\

\emph{TypecaseClause} &::=&
\options{\emph{BindId} \EXP{\COLON}} \emph{Type} \EXP{\Rightarrow} \emph{BlockElems} \\
&$|$& \emph{TypecaseTypes} \EXP{\Rightarrow} \emph{BlockElems} \\

\emph{TypecaseTypes}
&::=& \texttt{(} \emph{TypecaseType}(\EXP{,} \emph{TypecaseType})$^+$ \texttt{)}\\

\emph{TypecaseType} &::=& \options{\emph{BindId} \EXP{\COLON}} \emph{Type} \\

\emph{CaseElse} &::=& \KWD{else} \EXP{\Rightarrow} \emph{BlockElems}\\

\end{Grammar}

A \KWD{typecase} expression begins with \KWD{typecase} followed by
an identifier or a sequence of parenthesized identifiers,
optionally followed by the token \EXP{=} and a \emph{binding} expression,
followed by \KWD{of}, a sequence of typecase clauses
(each consisting of a sequence of \emph{guarding types}
followed by the token \EXP{\Rightarrow}, followed by an expression block),
an 
~~~~

## [S67] explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-typecase-unbound-arm/REPORT.md:13-32, 3469 bytes, cut at 2500.

~~~~
## 1. What changed and why

`TypeDisambiguator`, the part of the phase that binds names, which walk and the compiler both run (`explorations/coordinator/map/modules-and-phases.md`, "B.4 Disambiguation"), resolved a `typecase` clause's type with a flag, `forTypecaseClause`, that let every name in the clause's type that names no type pass silently and set `rewriteTypecaseClause` (base `TypeDisambiguator.java:392-393`). Then `forTypecaseClause` made a bare arm `Id =>` the binder `Id: Any =>` (base `:246-250`), and a tuple arm a pattern of binders (`:251-258`), each element by `typeToPatternBinding`. A name in any other place of the arm's type, as in `NoSuch -> ZZ32` or `Maybe[\NoSuch\]`, was left unresolved: walk failed when the arm ran, 'Missing type NoSuch', and the compiled path refused the arrow form, 'Unbound type: NoSuch', but compiled the static-argument form with no message (section 5).

The edit (`TypeDisambiguator.java:59-61`, `:241-275`, `:398-406`):

- the flag becomes `typecaseTupleNames`, the set, by identity, of the names that are elements of a tuple arm, at any depth of nested tuples: exactly the names that `typeToPatternBinding` turns into binders (`:262-275`);
- `handleTypeName` spares only such a name; every other name that binds no type variable in scope and no declared type gets 'X is undefined.' at its span, the message of every undefined type name (`:401-406`);
- the bare-name binder rewrite is removed: a bare arm that names no type is now refused, so that branch would be reached only after the error.

A type variable in scope still binds the arm: `handleTypeName` asks `_env.hasTypeParam(n)` first and takes such a name as the variable before it looks for a declaration (`:392-393`); the clause keeps the `VarType`, which tests the value against the static argument, as the library's `instanceOf[\T\]` does (`Library/FortressLibrary.fss:39-43`).

The harness (`FileTests.java:868-878`): `InterpreterTest.thrownAtLoad` counted only an exception under `Driver.evalComponent` as a refusal at load, so the promoted test's `.test`, `load_exception_contains=NoSuchTypeHere is undefined`, read 'Failed after load' though walk refused the program as named: on the edit's first build, before this change, `harness-one.sh ... TypecaseUndefinedArmWalk.fss TypecaseUndefinedArmWalk.test` printed ' Failed after load' over '    NoSuchTypeHere is undefined.'. It now also counts a `StaticError` in the exception's chain: a static error of the phases refuses the progr
~~~~

## [S68] explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md, "1. What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md#1. What changed and why, row by row'`

explorations/compile-ladder/rung-checker-declarations-triage/REPORT.md:14-35, 8546 bytes, cut at 2500.

~~~~
## 1. What changed and why, row by row

| row | commit | file and member | test |
|---|---|---|---|
| item 177 | 7386b4c4fa | `TypeWellFormedChecker.walk`, the `SObjectDecl` case: the value parameters walked with the header's analyzer | `compiler_tests/CondExtendValueParamsCompiled` with `XXXCondExtendValueParamsCompiled.test` |
| item 463 | 3f31fb2eee | `TypeWellFormedChecker.parameterTypeSpans` (the coercions' and operators' spans apart) and `numeralTypeWritten` | `compiler_tests/NumeralTypeParameterRefused` with `XXXNumeralTypeParameterRefused.test`; `XXXLiteralTypeUnwritable.test`; walk's half `tests/XXXNumeralTypeParameterWalk` |
| R-1082 (item 599) | a077da99ef | `impls/Misc.scala`, the `SVarRef` case | `compiler_tests/XXXNumberTypeAsValueCompiled.test` over `NumberTypeAsValueCompiled` |
| R-941 (item 422) | 1a3d745b4c, fe08a1a1a0 | `impls/Functionals.scala`: `selectsAbstractByAssumption`, `isAbstractMethod`, the `S_RewriteFnApp` and `SOpExpr` cases, `checkMethodInvocation` | `compiler_tests/AsIfAbstractDeclarationRefused` with `XXXAsIfAbstractDeclarationRefused.test` |
| R-405's method half (item 551) | 4408f489b4, 03d961ffc5 | `ApiTypeExtractor`: `inExtends`, `baseTypes`, `traitIndex`, `isSelf`, `implemented`, `fromImplemented`, the walk's trait, object and `SFnDecl` cases | `compiler_tests/MethodTypesFromImplementedCompiled` (link and run) |
| items 34 and 461 | 798b60d5aa | `TypeWellFormedChecker`: `sizesReadAsValues`, `readsAsValue`, the `SFunctionalRef` case | `compiler_tests/SizeAsValueTooLargeRefused` with `XXXSizeAsValueTooLargeRefused.test` |
| R-1064 (item 592) | 0d45b62e57 | `TypeDisambiguator`: `handleTypeName`'s undefined branch, `forTypecaseClause`; `typecaseTupleNames`, `tupleElementNames`, `addTupleElementNames`, `rewriteTypecaseClause` and `typeToPatternBinding` removed | `tests/TypecaseTupleArmUndefinedNameRefusedWalk` (renamed from `...BindsWalk`); `compiler_tests/TypecaseTupleArmUndefinedNameRefusedCompiled` with `XXXTypecaseTupleArmUndefinedNameRefusedCompiled.test` |
| R-1350 | e956b3f92f | `impls/Misc.scala`, the `SObjectExpr` case | `compiler_tests/ObjectExpressionFieldWithoutType` (promoted, `typecheck`) |
| R-1407 (found) | 5593b2503b | none | `compiler_tests/XXXCondExtendDottedMemberCall` |

- **Item 177.** The constructor takes its value parameters at every instance (`objects.tex:224-226`), and a conditional extension's condition scopes the extension and its members (P-151). The object's case now walks `params` beside the
~~~~

## [S69] climb-batch-27/RECORD.md, "The count of the bindings"

`facts-extract.sh 'doc:climb-batch-27/RECORD.md#The count of the bindings'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 372 bytes, about 300 tokens.
Asked for, and where it is:
  doc:climb-batch-27/RECORD.md#The count of the bindings     NOT FOUND: no such file: climb-batch-27/RECORD.md
Not found (1): doc:climb-batch-27/RECORD.md#The count of the bindings -> no such file:

## [S70] explorations/compile-ladder/climb-batch-27/RECORD.md, "The count of the bindings"

`facts-extract.sh 'doc:explorations/compile-ladder/climb-batch-27/RECORD.md#The count of the bindings'`

explorations/compile-ladder/climb-batch-27/RECORD.md:62-64, 774 bytes.

~~~~
## The count of the bindings

A count of the `builtinPrimitive` strings of walk's library, comments struck, gives 305 of 447 naming a helper and 142 a glue class at the base, against F-299's and F-32's 306 of 449 and 143: the same deltas on each branch as the rungs' own counts (I +16 helpers, -16 glue; F +9, -10, one binding fewer; C +1, -1; A +2, -3, one fewer; W +7, -11, four fewer). On the merged tree it gives 340 of 441 and 101, so by F-299's count 341 of the one library's 443 live bindings name a helper and 102 a glue class. The batch's brief planned 341 of 438: rung W left `FileWriteStream`'s 5 bindings on their glue (R-926). The gather revised Appendix I's natives effect to these numbers in rung W's commit (`Specification/appendices/changes.tex:4625-4658`).
~~~~

## [S71] explorations/compile-ladder/rung-natives-hard/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-natives-hard/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-natives-hard/REPORT.md:11-17, 3066 bytes, cut at 2500.

~~~~
## 1. What changed and why

P-58 has each native binding name a static helper of `nativeHelpers/`, checked against its helper from the step that moves it. For a binding over `NN32`, `NN64` or `Char`, walk already carries the declared type in a Java `int` or `long` (F-299), but the compiled checker reads every helper's `int` as `ZZ32` and `long` as `ZZ64`, except for six transfer helpers with fixed names (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:368-390`, `:493-504`; F-298). Question 2 of the batch record took the hard-set probe's way 2b at its default (`explorations/coordinator/CLIMB-BATCH-24.md:90-100`): the compiled path's rewrite composes the call with those six transfers, as the team's prelude does.

- **The rewrite** (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java`, +95 −12). Each declaration is told its owner, the simple name of the enclosing trait or object, `""` for a generic one, `null` at the top level (`:75`, `:91`). `fn` records each argument's declared type by its simple name, `self` taking the owner's (`:113-127`). Where the string names exactly one public static method of that name and arity (`soleMethod`, `:196-206`), each argument whose helper parameter is an `int` or a `long` that `NamingCzar.fortressTypeForForeignJavaType` reads otherwise than the declared `NN32`, `NN64` or `Char` (`Character` in the compiler's prelude) is wrapped in the matching transfer, and so is the call where the declared result type differs from the reading of the helper's result (`transfer`, `:176-193`; `:135-157`). A position the helper's own name already reads at the declared type, as each transfer's, gets none. So `opr +(self,b:NN32):NN32 = builtinPrimitive("…unsignedIntOverflowingAdd")` is checked and compiled as `makeNN32FromZZ32(unsignedIntOverflowingAdd(makeZZ32FromNN32(self), makeZZ32FromNN32(b)))`. Walk is untouched: its repository has the rewrite off (F-298), and walk carries these types by the declaration (F-299).
- **The 76 strings**, each naming the binding's existing helper, line for line `explorations/compile-ladder/plan-24/probes/families-base.tsv`'s family H (a script read each of the 76 lines after the patch: 76 'ok'): value object `NN32`'s 20 (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:391-466`), trait `NN64`'s 17 (`Library/FortressLibrary.fss:917-984`), value object `Char`'s 39 (`FortressBuiltin.fss:612-722`). The library now has 97 bindings that name a helper, 36 in `FortressLibr
~~~~

## [S72] explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-load-check-overloads/REPORT.md:9-28, 6020 bytes, cut at 2500.

~~~~
## 1. What changed and why

Walk loaded four overload sets that the specification refuses and refused one that it accepts. Each was a reading that walk's load check did not make:

1. **K4, R-444.** An object's dotted methods were compared without their receivers: one `OverloadedMethod` per name of the object's provided methods (`Constructor.java:396` at the base) held plain `Overload`s, so `O.m(x: Any)` beside the inherited `T.m(x: ZZ32)` read as `(Any)` beside `(ZZ32)`, the Subtype Rule. Now `Constructor.java:399-403` builds the set of `Overload.MethodOverload`s, whose parameter types begin with the receiver, the type that declares the method, as the dotted rules read `(P0, P)`. The parameter-by-parameter check (`OverloadComparisonResult.compare`) reads the receiver as one more position; a pair that it does not accept goes to `validOnDeclaredDomains`, which reads two `MethodOverload`s by `methodPairValid` (`OverloadedFunction.java:918-922`). `methodPairValid` (`:1347-1383`) now reads two dotted methods without static parameters as it read two generic ones: inside where the receiver and the parameter types are below the other's (`methodHolding`, `:1389`); neither inside, valid where methods of the object whose receivers lie below both cover the overlap (`methodOverlapCovered`, `:1403`, through `overlapCoveredBy`), else 'fails the Meet Rule'. The generic readers read a method's parameter types without the receiver (`genericMeetCovered`, `:1795-1797`; `methodMeetCovered`). A functional method in the set stays a plain `Overload`, and two generic methods' symbolic instances, functional ones among them, are read by `methodPairValid` as before (`:919`).
2. **R-1525.** The same receiver read makes a subtrait's `m(xs: ZZ32...)` more specific than an inherited `m(x: ZZ32, y: ZZ32)` at their common expansion: `(U, ZZ32, ZZ32)` below `(T, ZZ32, ZZ32)`. The pair loads.
3. **V7, R-1518.** Two varargs declarations were compared at one count only, `l1`, where the one with more parameters takes one varargs argument. `completeOverloadingCheck` (`:383-393`) now compares them first at `l1 - 1`, the fewest arguments that both reach, where that one takes none, then as before; `l1 + k` for larger `k` reads the same pairs of types. At no arguments, `f(x: ZZ32...)` and `f(y: String...)` are both `f()`: 'fails because their parameter lists have the same types at their expansions to 0 arguments' (`atExpansion`, `:655`, after each of the team's messages at that count).
4. **A9, R-15
~~~~

## [S73] explorations/compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md, "Fixes, corrections and rows"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md#Fixes, corrections and rows'`

explorations/compile-ladder/rung-walk-load-check-overloads/SKEPTIC.md:45-57, 3079 bytes, cut at 2500.

~~~~
## Fixes, corrections and rows

- **Fix, 28c0b1834d** (defect, settled). A trait's functional varargs pair was refused 'at their expansions to 0 arguments': `atExpansion` counted a method's functional form without `self`, which a call passes, and wrote '1 arguments' at one. Settled by `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters": the expansion is "a declaration for each number of arguments that can be passed to it", and `m(O)` passes one. Test `tests/VarargsExpansionsMeetFunctionalMethodRefused`, run on the worker's head with its line echoed first:

        Expected failure: on the worker's head (e21c252f43, its build of ed663e994f's code) walk refuses the pair with 'fails because their parameter lists have the same types at their expansions to 0 arguments', counting no self, so the key's '1 argument' is not met and the harness reports VarargsExpansionsMeetFunctionalMethodRefused red, the refusal's words not matching; FAILURES!!! with 1 failure of 1
        $ explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/.../hF tests/VarargsExpansionsMeetFunctionalMethodRefused.fss tests/VarargsExpansionsMeetFunctionalMethodRefused.test
        1) .../VarargsExpansionsMeetFunctionalMethodRefused(...)junit.framework.AssertionFailedError: Refused at load, but did not satisfy load_exception_matches; expected
        FAILURES!!!
        Tests run: 1,  Failures: 1,  Errors: 0

  After the edit and `ant compileAll` ('BUILD SUCCESSFUL'), the same harness over it and the rung's eight tests: 'OK (9 tests)'. Then `ant testSystem` on 28c0b1834d: shards of 264, 262, 264 and 265 tests, 'Failures: 0' each, 'BUILD SUCCESSFUL', 1055 tests (1054 and mine).
- **Corrections, 8fbf89c4c9.** record.md finding 4 and the landing's sentence 3: a field's getter is read as a dotted method (the record said it is not). Finding 2: the count names a functional method's `self`. R-1550: a probe as its reproducer, the order that decides it (a run that analyses the component against one from walk's cache), and the converse. F-435's rewrite: a trait is compared only through an object (R-1552). R-1516's rewrite: the field case. REPORT.md: the deviation line's field getters, and `OverloadedFunction.java`'s line numbers past my fix (+6).
- **Rows, from my probes** (committed in `explorations/compile-ladder/rung-walk-load-check-overloads/probes/`, drafts in record.md, each linted, the number cell the only rule it fails): R-1551, walk loa
~~~~

## [S74] explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-walk-generic-method-load/REPORT.md:25-37, 5718 bytes, cut at 2500.

~~~~
## 1. What changed and why

**R-780 (fb556b23c).** An object holds a trait's two generic functional methods `which[\T extends Shape\](self, x: T)` and `which[\U extends Round\](self, x: U)` as two symbolic instances in one overloaded method (`Constructor.java:388`). The load check reads such a pair in `methodPairValid`, which asks walk's inference whether an instance of one holds the other's declared domain (`methodInstanceHolding`). A method's declared domain, and the arguments that a call of it passes, hold no `self` (`MethodClosure.adjustParameterList`); the generic method's parameters, as the inference reads them, held it (`GenericMethod.getParams`). The inference matched the untyped `self` against the first type and threw: a run with a debug print in `methodInstanceHolding` showed `ts=[T@...:15:1-37] ex=...GenericTraitFunctionalMethodsNestedWalk.fss:11:7-10` for both. By reading, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/EvaluatorBase.java:1053-1056` raises 'Parameter needs type for generic resolution' there. So the pair was not read, and the parameter check refused it. `GenericMethod.getParams` (`GenericMethod.java:213-222`) now leaves out a functional method's `self`, as its instances' parameters do. The same inference serves a call: `FunctionalMethod.getApplicableClosure` asks the object's overloaded method, which infers each symbolic instance from the call's arguments, `self` removed (`OverloadedFunction.bestMatchInternal`, `genericOf`). So the fix makes the load check read the pair and the call choose among the two. It also fixes R-1123, whose call failed there (section 6).

**R-1139 (8fa7cfed3).** `object Both extends { Ta, Tb }` inherits `tb[\U extends Number\](y: U)` from `Ta` and `tb[\U extends ZZ32\](y: U)` from `Tb`. `methodPairValid` compared the two without their receivers, found `Tb`'s inside `Ta`'s, and read the pair as valid by the Return Type Rule. The Meet Rule for Dotted Methods reads a dotted method with the trait that provides it (`Specification/advanced/overloading.tex:417-430`): neither `(Ta, U extends Number)` nor `(Tb, U extends ZZ32)` is below the other. `methodPairValid` (`OverloadedFunction.java:1132-1157`) now reads each symbolic instance with its receiver, the type that declares it (`MethodClosure.getDefiner`): one declared domain lies inside the other only where its receiver is below the other's. A pair neither inside the other is refused in the name of the Meet Rule. Walk's message: 'Overloading of tb[
~~~~

## [S75] SKEPTIC.md, "Defects my programs measured"

`facts-extract.sh 'doc:SKEPTIC.md#Defects my programs measured'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 333 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Defects my programs measured                NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Defects my programs measured -> no such file: SKEPTIC.md

facts-extrac

## [S76] explorations/compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md, "The fixes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md#The fixes'`

explorations/compile-ladder/rung-compiled-dispatch-components/SKEPTIC.md:44-85, 5648 bytes, cut at 2500.

~~~~
## The fixes

Each fix keeps the dispatch where the code generator can build it, and leaves the base's behaviour, or walk's, elsewhere.

1. **`984b73ce80`, a call whose chosen declaration takes static arguments, written or inferred, keeps the checker's set** (`STypesUtil.rewriteApplicand`).
   - The finding: step 4 added another component's plain `q(x: ZZ32)` below a generic `q[\T\](x: T)` chosen at `T = Object`. The caller's overload method then did not load:
     ```
     diff.sh p2 SkGenUse: OLD compiled 'generic' 'generic' 'ZZ32'; NEW compiled 'java.lang.Error: Unable to read serialized data for SkGenUse?$\=q{SkGenA...}'; walk 'ZZ32' 'generic' 'ZZ32'
     ```
   - The test: `compiler_tests/CrossComponentDispatchGeneric`. On the worker's head, `junit.sh sk-head` (07:01:26Z, its `Expected failure:` line echoed first) gives 'Unable to read serialized data for CrossComponentDispatchGeneric?$\=q{...', 'Tests run: 10,  Failures: 2'. After the fix, `junit.sh sk-fix` gives 'run ... CrossComponentDispatchGeneric ... Passed', 'OK (37 tests)'.
   - What settles it: the section keeps "The note's limits ...: a tuple parameter, a generic declaration, varargs and a functional method; report each that you do not reach" (`explorations/coordinator/CLIMB-BATCH-38.md:961`). The case left unreached is reported, as fork X3 asks (`:693`). Both values that the test asserts are walk's (P-181).
2. **`3d621e5823`, a call with a type assumption among its arguments keeps the checker's set** (`STypesUtil.assumesType`).
   - The finding: `choose(v asif S)` ran another component's `choose(v: V)`:
     ```
     diff.sh p5 SkAsIf: OLD compiled 'own body at S' x2; NEW compiled 'imported body at V' x2; walk 'own body at S' x2
     diff.sh p5 SkAsIf2: OLD compiled 'imported body at S' x2; NEW compiled 'imported body at V' x2; walk 'imported body at S' x2
     ```
   - The test: `compiler_tests/CrossComponentDispatchAssumption`. On the head it printed 'FAIL: the body at V ran' (`sk-head`); after the fix, 'PASS LeftOnly', 'Passed'.
   - What settles it: "A type assumption considers both the static and the dynamic type of the value of the expression to be the specified type for the purposes of the immediately enclosing function ... invocation" (`Specification/basic/expressions/type-annotation.tex:45-48`).
3. **`b3d243863a`, where a declaration with a varargs parameter is applicable or would be added, the set stays the checker's** (`STypesUtil.reachedOverloadings`).
   - The finding: under th
~~~~

## [S77] explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md, "2. The mechanism, in small programs"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md#2. The mechanism, in small programs'`

explorations/compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md:21-44, 4851 bytes, cut at 2500.

~~~~
## 2. The mechanism, in small programs
The programs are in this folder, each asserting its values inside and printing PASS. `shp.sh` runs each one on walk, then compiles it with `FORTRESS_LIBRARY=one`, then runs it, with the verifier off after a load failure.

- **ShpVec:** vectors at `nEmbd`, `4 nEmbd`, `vocabSize`, `nHead headDim`; a size read back by a generic function (64); `1.0 headDim`; a sum over `0#nEmbd`; a loop over `0#(4 nEmbd)`. Walk PASS; checker accepts; compiled PASS.
- **ShpFn, ShpTrait, ShpWitness:** ShpVec's checks in forms 2, 3 and 4. Walk PASS; checker accepts; compiled PASS.
- **ShpMat:** `x3: Matrix[\RR64,blockSize,nEmbd\]`, `f1: Matrix[\RR64,4 nEmbd,nEmbd\]`, `m0 = x3 f1^T`, every entry checked against its sum. Walk PASS; checker accepts; compiled R-1054 at load; verifier off, R-1171 on `Matrix⟦FRR64,16,64⟧`.
- **ShpMatGet:** ShpMat read by `get((i,j))`. Walk PASS; checker accepts; compiled R-1054; verifier off, PASS.
- **ShpMatBad:** `x3 f1`, inner sizes `nEmbd` against `4 nEmbd`. Walk refuses at run time; the checker refuses it, "Could not check call to operator juxtaposition".
- **ShpData:** 4192 numbers made unsized by `array[\RR64\](n)`, moved into `Vector[\RR64,2 vocabSize nEmbd + blockSize nEmbd + 12 nEmbd nEmbd\]` by copy, by `cast` and by `typecase`; sized matrices leave as one unsized flat vector. Walk PASS; checker accepts; compiled R-1173, `NoClassDefFoundError: n#86$RTTIc`.
- **ShpDataSized:** data entering through a loader generic in its size, `loadN[\2 vocabSize nEmbd + …\](count, f)`, which checks the count it reads. Walk PASS; checker accepts; compiled PASS.
- **ShpViews:** the nine weight views over one sized flat vector, at value and at static offsets, updated whole and viewed again. Walk PASS; checker accepts; compiled PASS.
- **ShpCaptureV / W / NoNum:** a local `v: Vector[\RR64,b\]` beside a loop over `0#a` that holds a numeral; the same named `w`; the same with no numeral. Walk PASS; checker accepts; compiled R-1335 / PASS / PASS.
- **ShpMethodSize / Own:** a generic method returning `Vector[\ZZ32,m k\]`; the same returning `Vector[\ZZ32,m\]`. Walk R-1337 / PASS; checker accepts; compiled PASS.

Every computed size has its value at run time on all paths: `4 nEmbd` is 64 as `|f|`, as a static argument read back, and in class names such as `Matrix⟦FRR64,16,64⟧` and `Gpt⟦16,16,4,4,27⟧`. The checker compares shapes by their written form (P-55). A copy of ShpDataSized with one expected value changed fa
~~~~

## [S78] explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md, "Programs run old against new"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md#Programs run old against new'`

explorations/compile-ladder/rung-compiled-generic-bridges/REPORT.md:118-138, 2006 bytes.

~~~~
## Programs run old against new

The ladder's programs of this rung's rows, by `explorations/compile-ladder/plan-38/probes/ladder.sh . L10SumArr L11MaxArr L14VecArith V05Times V06DivArr V07DivScalar V08Greater V09Sqrt V10Exp V11Log L07Mat2` on `f87befa433`'s code and again on the final code (`deddc90f83`), with the same verdicts, the verifier on and, after a load failure, off. Before: the ladder note's verdicts on the base build (`explorations/compile-ladder/plan-38/probes/ladder.md`).

| program | before (ladder note) | after (`deddc90f83`) |
|---|---|---|
| L10SumArr | run, IncompatibleClassChangeError, R-1169 (`:46`) | passes, its output equal to walk's |
| L11MaxArr | run, R-1169 (`:48`) | passes |
| L14VecArith | run, NoSuchMethodError on Vector's ivmap, R-643 (`:52`) | passes, `(a+b)[3] = 5.0, (a-b)[3] = 1.0, (0.5 a)[3] = 1.5` |
| V05Times to V11Log | run, at the rank-1 line, AbstractMethodError, `ivmap` or `map` at Array's schema, R-1170 (`:69`) | classload, 'VerifyError: Bad local variable type ... Array2⟦FRR64,0,2,0,3⟧$DefaultTraitMethods.\=_\{_\}(Any) @41: aload_2' (R-1054, rung P's row), at the matrix line; with the verifier off each passes, its output equal to walk's |
| L07Mat2 | classload, R-1054; verifier off, the write died, 'AbstractMethodError ... offset(Tuple⟦FZZ32,FZZ32⟧)' (`:42`; R-1234) | classload, R-1054; verifier off, the write runs and the read `m[1,2]` at line 7 dies, 'NoSuchMethodError: ... Array2⟦FRR64,0,3,0,4⟧.\=_\{_\}(FZZ32, FZZ32)', R-1171, as the brief expected |

Quoted from the output of the command above:

    L10SumArr walk=0 compile=0 run=0 same=yes stage=passes
    L11MaxArr walk=0 compile=0 run=0 same=yes stage=passes
    L14VecArith walk=0 compile=0 run=0 same=yes stage=passes
    V05Times walk=0 compile=0 run=1 same=no stage=classload verifier-off=passes
    L07Mat2 walk=0 compile=0 run=1 same=no stage=classload verifier-off=fails

(V06DivArr, V07DivScalar, V08Greater, V09Sqrt, V10Exp and V11Log print V05Times's line.)
~~~~

## [S79] explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-pair-read-run-size/REPORT.md:27-39, 6902 bytes, cut at 2500.

~~~~
## What changed and why

**R-1171, the read at the pair's elements.** The read `m[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class, the compiled convention for a parameter of a declared tuple type (F-378). `Array2` fixes `ReadableArray`'s index at `(ZZ32,ZZ32)` by its `extends` clause, so `ReadableArray`'s `opr[i:I]` is the boxed `_{_}(Tuple⟦FZZ32,FZZ32⟧)` there, and the class loader writes the method at the elements only in a class that it instantiates at a tuple, never in an interface (`Instantiater.visitMethod`, `runtimeSystem/Instantiater.java:119-165`). The base's interface `Array2⟦T,b0,s0,b1,s1⟧` holds no `_{_}(FZZ32, FZZ32)` (javap of the base's `fortress.FortressLibrary.jar`), and its dispatch method `_{_}(Any)` calls one in its pair arm. `tupleElementsMethods` (`CodeGen.java:1421`) gives, for each dotted method without static parameters of its own, of one parameter whose declared type is no tuple type and whose instance in the trait or object is a tuple, where no declaration of the name that the type has takes the tuple's elements (so `Array2`'s own `offset(t1:(ZZ32,ZZ32))` keeps its own method), a method at the elements that makes the tuple (`makeTupleOfSpecifiedType`) and calls the boxed method on `self`: abstract in the trait's interface (`forTraitDecl`, `:6644`), with a body in each class that does not reach the declaration through its first supertrait (`dumpMethodChaining`, `:1130`), so `Matrix`'s class, which extends `AnyMatrix`'s, writes it, and `__DefaultMatrix` and a program's `PView` inherit it. Every method is a bridge of `CodeGenClassWriter` (a class's own method of the name and descriptor wins).

**R-1363, the plain narrowing bridge.** `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }`, so `Array1`'s class extends `Indexed1`'s and reaches neither `ReadableArray`'s class, which holds `Indexed _{_}(TrivialOpenRange)`, nor `Array`'s, which holds `ReadableArray _{_}(TrivialOpenRange)`; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2466-2470`). `laterSupertraitBridges` (`CodeGen.java:1335`) now writes a third kind beside the generic narrowing finder and the tuple-joining bridge: where the lowest declaration below `d` at `d`'s parameter types is not reached through the first supertrait and narrows `d`'s return type, a trait type of another name strictly below `d`'s (`narrowsReturnType`, `:1394`), the forwarder from `d`'s descriptor to it. With it, the test's run passe
~~~~

## [S80] explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md, "1. What changed and why, row by row"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md#1. What changed and why, row by row'`

explorations/compile-ladder/rung-compiled-later-supertrait-dispatch/REPORT.md:13-21, 3492 bytes, cut at 2500.

~~~~
## 1. What changed and why, row by row

Each row has its own commit, its test first. All code is in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`.

1. **R-1435 and R-1457's plain half** (`d0787a8688`). A compiled trait's or object's class extends its first supertrait's class only, and `dumpOverloadedMethodChaining` wrote a dispatch among a method's overloads only for a name that its type declares (`nameToFSets`). So an object reaching a more specific overload through a later supertrait ran the wider body at the wider declaration's descriptor; walk runs the more specific one, as "Overloading Resolution" asks. The fix is the probe's `fix.patch`, unchanged: `laterSupertraitOverloadNames` (`CodeGen.java:1760`) names each inherited name with two declarations, one strictly more specific, that do not both come through the first supertrait, and five lines in `dumpOverloadedMethodChaining` (`CodeGen.java:1943-1947`) enter each such name with no declaration of its own, so the method's own loop writes the dispatch in the type's class.
2. **R-1457's generic half** (`5ee23fb9ab` the expected-failure test, `f6ff1bdc93` the fix and the promotion). The plain half left out every name whose domain names a static parameter, so a generic object still ran the wider body. Now it leaves out only a domain that names a static parameter other than the type's own (`mentionsTypeVariableOtherThan`, `CodeGen.java:9649`), and compares the domains with the type's own static parameters inserted (`STypesUtil.insertStaticParams`), as `dumpOverloadedMethodChaining` compares a generic type's own declarations with `better_super_params`. 16 lines. Declarations with static parameters of their own, and parametric operators, stay left out.
3. **R-1460** (`acff324061`). `openedSizeCall` made a new `BAlongTree` at each call, so every call took `RTHelpers.loadClosureClass`'s miss path. The fix is the naive-costs probe's `a-opened-size-table.patch`, unchanged: `openedSizeTable()` (`CodeGen.java:10007`) pushes one table per call site, a public static field of the class that holds the call, made at its first run by a synchronized static method beside it, numbered by `openedSizeTables` (`CodeGen.java:310`); a site in an interface keeps the fresh table.
4. **R-1455** (`0820a3710a`). The RTTI writer's static arguments (`generateTypeReference`) emitted a size only as the type's own size parameter or a literal, and stopped on `Sized[\p r\]` or `Sized[\p + 2\]`: 'CompilerError: Only emi
~~~~

## [S81] explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md, "Defects and their homes"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md#Defects and their homes'`

explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md:211-219, 1916 bytes.

~~~~
## Defects and their homes

1. **R-1461, a task made for every later arm where nothing forks**: home 1, repaired; `ArmInLineJUTest`. The gather closes it.
2. **A program's own numeral coercion in an arm compiled twice runs twice** (the probe's open point; measured on the probe's patch alone): home 1, repaired before landing; `ArmInLineNumeralOnceCompiled`. Not a defect of the base.
3. **The trace of an arm in line named the stand-in, then a generic arm's template**: home 1, repaired before landing; measured by direct runs at one thread (`RuntimeOwnOperationsCompiled`, `GenericArmTrace`). No gated test can show it: the suites run at four threads, where the top group forks. Not a defect of the base.
4. **R-640 does not reproduce at `76ef521a45`**: 12 of 12 pass before and after. Home 3's row exists; a note with the counts (`record.md`).
5. **No run shows it: rung K's per-call table at an opened size, in a later arm compiled twice, will be made twice** once K's `openedSizeTable` (the probe's `a-opened-size-table.patch:56-92`) and this change are merged: each copy keeps its own static field. A table holds the same instances, so only its cost doubles. Not on this branch; for the batch after (`forCurator`).
6. **No run shows it: a numeral place whose type names a type variable, in code held by an interface, has no place** (`genericNumeralPlace` answers false where `cw.isInterface()`, `CodeGen.java:9601`), so its coercion runs at each evaluation; read in the code, unchanged by this rung.
7. **(The skeptic's.) A later arm nested inside another later arm is compiled again, with a new task class, for each copy of the enclosing arm**, so that at one thread its task trace names the copy's class, `$task2` where the base prints `$task1`: home 3, row R-1475 (`record.md`); no gated test can show the trace, since the suites run at four threads, and the class count is a cost (`SKEPTIC.md`, finding 1).
~~~~

## [S82] Specification/advanced/overloading.tex, "Declarations with Static Parameters"

`facts-extract.sh 'doc:Specification/advanced/overloading.tex#Declarations with Static Parameters'`

Specification/advanced/overloading.tex:531-674, 8203 bytes, cut at 2500.

~~~~
\section{Declarations with Static Parameters}
\seclabel{overloading-static-params}

The rules above compare the parameter types and the return types of
declarations without static parameters.
A declaration with static parameters is read as one declaration whose parameter
type ranges over every instance of it whose static arguments satisfy their
bounds (\secref{overloading-terms}).
A declaration $d_1$ is more specific than a declaration $d_2$ when $d_2$ is
applicable to every call to which $d_1$ is applicable, and not the other way
round (\secref{resolving-overloading}); where neither has static parameters,
this is the relation $\Ps \strictsubtype \Qs$ of the rules above.
A set of overloaded declarations, some or all of which have static parameters,
is a valid overloading when every pair $d_1$, $d_2$ of them satisfies the
following three rules:
\begin{itemize}
\item
The \emph{No Duplicates Rule}: $d_1$ and $d_2$ are not each applicable to every
call to which the other is applicable.
\item
The \emph{Meet Rule}: $d_1$ and $d_2$ exclude each other, or one of them is more
specific than the other, or some declaration of the set is more specific than
both and applicable to every call to which both are applicable.
\item
The \emph{Return Type Rule}: if $d_1$ is more specific than $d_2$, then for
every argument type other than \TYP{BottomType} to which $d_1$ is applicable,
and for every instance of $d_2$ that is applicable to it, some instance of $d_1$
is applicable to it whose return type is a subtype of the return type of that
instance of $d_2$.
\end{itemize}
\revision{revival-overloading}{The revival's text of 30~September 2026 stated
the No Duplicates Rule as ``$d_1$ and $d_2$ are not each more specific than the
other'', which the strict sense of more specific above made refuse no pair.
It is stated on the relation without ``and not the other way round'', as the
type group's papers of 2011 and 2019 state it, and so it refuses
\EXP{\VAR{dup}\llbracket{}T\rrbracket(x\COLON \TYP{Box}\llbracket{}T\rrbracket)}
beside \EXP{\VAR{dup}\llbracket{}U\rrbracket(x\COLON
\TYP{Box}\llbracket{}U\rrbracket)}, each applicable to every call to which the
other is.}
The Subtype Rule, the Incompatibility Rule and the Meet Rule above are these
rules for declarations without static parameters, with the conditions that
coercion adds; the Return Type Rule is the Subtype Rule's condition on return
types, checked over every instance of the less specific declaration and not
over one instanc
~~~~

## [S83] explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md, "The skeptic's fix: `DOT` and the number-by-array products generic in the element type"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md#The skeptic's fix: `DOT` and the number-by-array products generic in the element type'`

explorations/compile-ladder/rung-model-vocabularies-checker/REPORT.md:445-529, 9911 bytes, cut at 2500.

~~~~
## The skeptic's fix: `DOT` and the number-by-array products generic in the element type

The `DOT` and the two juxtapositions above, at `RR64` alone, overlap the library's sized generic `DOT` and number-by-vector and number-by-matrix products (`Library/FortressLibrary.fsi:1825-1840`, `:1953-1963`) at `RR64`: the library's take every element type, so neither declaration is more specific than the other, they do not exclude, and no declaration of the set covers their meet, which the Meet Rule for declarations with static parameters asks for (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"). Both paths accept them against the library (R-918; walk's check across the library, R-1427's kind), and refuse each shape in one component, with copies of the library's declarations under another name (`explorations/compile-ladder/rung-model-vocabularies-checker/probes/meet/`, run from that folder with `FORTRESS_LIBRARY=one`):

    bin/fortress typecheck SkDotCopy.fss
        Invalid overloading of ODOT in component SkDotCopy:
         (Array[\RR64,ZZ32\], Array[\RR64,ZZ32\])->RR64 @ .../SkDotCopy.fss:6:1-67
     and [\T extends Number MultiplicativeRing[\T\], nat n\](Vector[\T,n\], Vector[\T,n\])->T @ .../SkDotCopy.fss:5:1-113
    bin/fortress SkDotCopy.fss                  (walk, empty caches)
        Overloading of ODOT(a:Array[\FortressLibrary.RR64,FortressLibrary.ZZ32\],b:Array[...]):FortressLibrary.RR64 ...
    bin/fortress typecheck SkJuxCopy.fss
        Invalid overloading of OJUX in component SkJuxCopy:
         [\I extends Index\](RR64, Array[\RR64,I\])->Array[\RR64,I\] @ .../SkJuxCopy.fss:6:1-117
     and [\T extends Number MultiplicativeRing[\T\], nat n\](T, Vector[\T,n\])->Vector[\T,n\] @ .../SkJuxCopy.fss:5:1-126

(walk loads `SkJuxCopy`, a gap of walk's.) Declared generic in the element type by the library's own bound, as fork M2 gives `gather`, each lies outside the library's, whose sized declarations are then more specific: `SkDotCopyGen` and `SkJuxCopyGen2`, the second with all four of the library's sized number-by-array forms, typecheck with rc=0 and print `PASS` under walk with empty caches. The number-by-array products are declared once per rank: an index-generic one, `[\T extends { Number, MultiplicativeRing[\T\] }, I extends Index\]`, beside the library's `[\T, nat n\]` meets the checker's positional rule, 'the static parameters of [\T extends Number MultiplicativeRing[\T\], nat n\](T, Vector[\T,n\])->Vector[\T,n\] ..
~~~~

## [S84] explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md, "A whole array printed (R-1434)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md#A whole array printed (R-1434)'`

explorations/compile-ladder/rung-compiled-lazyinit-bridges/REPORT.md:69-78, 1986 bytes.

~~~~
### A whole array printed (R-1434)

Traced: the class that failed, `\=AbstractArrow⟦Tuple⟦Indexed⟦Tuple⟦FZZ32,T⟧,FZZ32⟧,Arrow⟦Tuple⟦FZZ32,FRR64⟧,String⟧,…⟧,String⟧`, is the closure of `mapReduce[\String\]` loaded by `RTHelpers.findGenericMethodClosure`, whose class name joins the call site's string of static arguments, its first the receiver's type. In `ReadableArray1[\T,b0,s0\]`'s `asString` (`Library/FortressLibrary.fss:2616-2627`) the receiver, `self.indexValuePairs`, is an `Indexed[\(ZZ32,T),ZZ32\]`, and `javap -c -p` of `FortressLibrary$ReadableArray1⟦⟧$DefaultTraitMethods` (the one library's jar at `1deea73452`) shows the string written as a constant that names `T`:

    112: ldc2_w        #87                 // long -8365542841512620608l
    115: ldc           #90                 // String ⟦fortress/FortressLibrary$Indexed⟦Tuple⟦com/sun/fortress/compiler/runtimeValues/FZZ32,T⟧,...FZZ32⟧,fortress/FortressLibrary$String⟧

where `b0` and `s0` in the same method go through `CONST."\=Nat\,⟦b0⟧"`, the string that the class loader makes when it instantiates the template. `isSymbolic` (`CodeGen.java:8158` at the base) found a type variable only at the top of a static argument or in a trait type's arguments, not in a tuple. Fix: it reads the whole static argument, a type variable or a size's name anywhere (`5fbd97a3cc`). The cause is the code generator's; the library's text is unchanged (the brief's reserved point not reached).

R-1430's program, run once after this fix compiled on the one library (the list concatenation of `tests/AnyListElementTypeWalk.fss:11`, in a scratch program with a `typecase` in place of `|c|`, which the checker refuses on an `AnyList`), still dies: 'REACHED', then 'java.lang.NoClassDefFoundError: E#160$RTTIc'. Its class names a `where`-clause variable of `AnyList`'s `comprises` clause, which no static argument's string carries: one cause does not hold both, and R-1430 stays as it is.
~~~~

## [S85] Specification/basic/declarations.tex, "Reach and Scope of Declarations"

`facts-extract.sh 'doc:Specification/basic/declarations.tex#Reach and Scope of Declarations'`

Specification/basic/declarations.tex:408-610, 7392 bytes, cut at 2500.

~~~~
\section{Reach and Scope of Declarations}
\seclabel{scope}
\seclabel{shadowing}

In this section,
we define the \emph{reach} and \emph{scope} of a declaration,
which determine where a declared name may be used to refer to the entity
declared by the declaration.  
It is a static error 
for a reference to a name to occur at any point in a program
at which the name is not \emph{in scope} in the appropriate namespace
(as defined below),
except immediately after the `.'
of a dotted field access or dotted method invocation
when the name is the name of the field or dotted method
provided by the static type of the receiver expression
(see Sections~\ref{sec:field-access}
and~\ref{sec:dotted-method-calls}).
It is also a static error 
for multiple declarations with overlapping reaches 
to declare the same name in the same namespace 
unless the declarations are \emph{overloaded} 
or one declaration \emph{shadows} the other, 
as defined below.

We first define a declaration's \emph{reach}.
The reach of a labeled block is the block itself.
The reach of a functional method declaration
is the component containing that declaration.
A dotted method declaration not in an object expression
(described in \secref{object-expr}) or declaration
must be in the declaration of some trait $T$,
and its reach is the declaration of $T$
and any trait or object declarations
or object expressions
that extend $T$;
that is,
if the declaration of trait $T$
contains a method declaration,
and trait $S$ extends trait $T$,
then the reach of that method declaration
includes the declaration of trait $S$.
The reach of any other (explicit) declaration
is the smallest block strictly containing that declaration
(i.e., not just the declaration itself).
For example,
the reach of any top-level declaration
(including any imported declaration)
is the component containing (or importing) that declaration;
the reach of a field declaration
is the enclosing object declaration or expression;
the reach of a parameter declaration
is the constructor declaration, functional declaration,
or function expression in whose parameter list it occurs;
and the reach of a local variable declaration
is the smallest block in which that declaration occurs
(recall from \chapref{programs}
that a local variable declaration always starts a new block).
The reach of an implicit declaration of \KWD{self}
by a dotted method declaration
is the method declaration
(the same as the explicit parameters of the method),
and the reach of an impli
~~~~

## [S86] Specification/basic/objects.tex, "Field Declarations"

`facts-extract.sh 'doc:Specification/basic/objects.tex#Field Declarations'`

Specification/basic/objects.tex:266-373, 4044 bytes, cut at 2500.

~~~~
\section{Field Declarations}
\seclabel{fields}

\begin{Grammar}
\emph{FldDecl}
&::=& \option{\emph{FldMods}} \emph{FldWTypes} \emph{InitVal} \\
&$|$& \emph{BindIdOrBindIdTuple} \EXP{=} \emph{Expr}\\
&$|$& \option{\emph{FldMods}} \emph{BindIdOrBindIdTuple} \EXP{\mathrel{\mathtt{:}}} \emph{Type}\EXP{...}
\emph{InitVal} \\
&$|$& \option{\emph{FldMods}} \emph{BindIdOrBindIdTuple} \EXP{\mathrel{\mathtt{:}}} \emph{TupleType}
\emph{InitVal} \\

\emph{FldMods} &::=& \emph{FldMod}$^+$\\

\emph{FldMod} &::=& \KWD{var} $|$ \emph{AbsFldMod}\\

\emph{AbsFldMod} &::=& \emph{ApiFldMod} $|$ \KWD{wrapped} $|$ \KWD{private}\\

\emph{ApiFldMod} &::=& \KWD{hidden} $|$ \KWD{settable} $|$ \KWD{test}\\

\emph{FldWTypes} &::=& \emph{FldWType} \\
&$|$& \texttt{(} \emph{FldWType}(\EXP{,} \emph{FldWType})$^+$ \texttt{)}\\

\emph{FldWType} &::=& \emph{BindId} \emph{IsType}\\

\end{Grammar}


\note{I think this should be phrased differently.
When I originally read that, I took it to mean
that fields were always ``private.'' -- Scott}
Fields are variables local to an object.
They must not be referred to outside their enclosing object declarations.
Each field is either a non-transient value parameter of a constructor
declaration, or it is explicitly defined by a field declaration within the body of a constructor
declaration, a singleton declaration, or an object expression
(described in \secref{object-expr}).
A field declaration in an object declaration is syntactically identical to
a top-level variable declaration (described in \secref{top-var-decls}),
with the same meanings attached to the form of variable declarations.
Additional modifiers apply to fields, as described in \secref{abstract-fields}.  Unlike with an abstract field in a trait declaration, an object declaration may declare a \KWD{hidden} field which is not \KWD{settable}.

Each field declaration includes an \emph{initial-value} expression,
which specifies the initial value of that field.
Field initialization occurs in textual program order:
evaluation of each initial-value expression
must complete before evaluation of the next initial-value expression,
and all previous field names
(and the parameters of the constructor,
in a constructor declaration)
are in scope when evaluating an initial-value expression
(see~\secref{scope}).
All fields of an object are initialized
before that object is made available for subsequent computation;
thus,
it is illegal to invoke methods on
an object being initialized:
\KWD{self} is \emph{not
~~~~

## [S87] explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md, "R-1404 and R-1405"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md#R-1404 and R-1405'`

explorations/compile-ladder/rung-checker-overloading-forms/REPORT.md:39-41, 1248 bytes.

~~~~
### R-1404 and R-1405

The disambiguator, which both paths run, put every field of an object in scope of the whole body (`extendWithFields(joinFields(params, vars))`), so `m: ZZ32 = n + 1` before a field `n` resolved to that field: the compiled constructor read `this.n` before it was set, and walk read the later field's value (3 for `early: ZZ32 = later + 1` before `later: ZZ32 = a`, `a = 2`). Only the previous fields are in scope of an initial-value expression (`Specification/basic/objects.tex:310-316`), and a later field shadows the top-level `n` in all of the object (`basic/declarations.tex`, "Reach and Scope of Declarations"), so neither declaration is in scope there. The object declaration's members are now walked in order: while a field's initial-value expression is walked, the fields declared after it are in `laterFields`, and a variable reference without an api name that names one of them is refused, "Variable n is not defined here: a field's initial value names only the fields declared before it." Methods, and every other member, walk with the set empty. The shadowed name gets no other meaning: removing the later fields from the environment would have resolved `n` to the top-level variable, which the reach rule forbids.
~~~~

## [S88] SKEPTIC.md, "Fixes"

`facts-extract.sh 'doc:SKEPTIC.md#Fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 310 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Fixes                                       NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 1, 

## [S89] explorations/compile-ladder/plan-41/probes/r1435/REPORT.md, "3. The cause, traced"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/r1435/REPORT.md#3. The cause, traced'`

explorations/compile-ladder/plan-41/probes/r1435/REPORT.md:47-74, 3468 bytes, cut at 2500.

~~~~
## 3. The cause, traced

**The classes.** `javap -p -c` on `RangeInternals.jar` (the tree's `caches-one`, before the fix) shows these classes:

- `RangeInternals$CompactFullRange2D` extends `FortressLibrary$\=CompactFullRange⟦Tuple⟦FZZ32,FZZ32⟧⟧$DefaultTraitMethods`. Its first supertrait's class holds no `=` method at `Range`'s descriptor except `Range`'s own.
- `RangeInternals$Range2D$DefaultTraitMethods` holds a method `=☞0(Range⟦Tuple⟦FZZ32,FZZ32⟧⟧)`. It tests `instanceof Range2D`, and then calls `=☞0(Range2D)`, else `=☞0♙`, the wider body. The object does not inherit this method, because the class of `FullRange2D`, its second supertrait, is not its superclass.
- No class in the jar that extends `CompactFullRange`'s class has the method. `FullScalarRange$DefaultTraitMethods` has the scalar one, and `CompactFullScalarRange`'s class extends it.

**The general form.** `probes/ExpOrdA.fs?` declares `trait R[\I\]` with `opr =(self, b: R[\I\]) = false`, `trait Q[\I\] extends R[\I\]`, and the callers `eqz` (at `R[\ZZ32\]`) and `eqq[\I\]`. `probes/ExpOrdB.fs?` declares `trait R2 extends R[\ZZ32\]` with `opr =(self, other: R2)`, `object First extends { R2, Q[\ZZ32\] }` and `object Second extends { Q[\ZZ32\], R2 }`. `probes/ExpOrdMain.fss` calls them. The commands were `bin/fortress ExpOrdMain.fss` (walk), then `FORTRESS_LIBRARY=one … bin/fortress link ExpOrdMain.fss` and `run ExpOrdMain`:

    walk:     first: direct true, at R true, generic true
              second: direct true, at R true, generic true
    compiled: first: direct true, at R true, generic true
              second: direct true, at R false, generic false

Two things decide it: the supertrait's place, and the caller's component. `probes/ExpTraitOrder.fss` puts the same declarations in one component, and its compiled run prints `true` for all six. There, the component's own dispatch method of `=` holds `R2`'s functional method, so the call never relies on the object's class. The javap of its `Second` class shows no `=` method at `R⟦ZZ32⟧`'s descriptor all the same.

**Dotted methods.** The new test's print variant (`probes/OverloadLaterPrint.fss`) shows the same gap for a dotted method. It ran under walk, then compiled against the prelude with `bin/fortress link`, then `run`:

    walk:            functional method, Narrow a later supertrait: narrow
                     dotted method, Narrow a later supertrait: narrow
    compiled (base): functional method, Narrow a l
~~~~

## [S90] explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-grammar-templates-compiled/REPORT.md:13-32, 4162 bytes, cut at 2500.

~~~~
## 1. What changed and why

Four commits, one row each, each with its test:

| commit | row | file and member | change |
|---|---|---|---|
| `cf3469634a` | R-1063 (with R-1202's case) | `TypeWellFormedChecker.scala`: `walk` (`:477`) and its `parameterTypeSpans` finder (`:69`); `STypesUtil.scala`: `assertAfterTypeChecking`'s `outFinder` (`:2379`) | each leaves a `GrammarDecl` as it is, as the disambiguator does; a template is checked where it expands |
| `e321abaa76` | R-1441 (with R-291's case) | `ExprFactory.java`: `makeInParentheses`' `forTemplateGapExpr` (`:1978-1981`); `Transform.java`: `forTemplateGapOnly` (`:556-559`) | the gap that a template writes in parentheses is marked so at the template's parse, and its value is given in parentheses at the expansion |
| `e76f670ea5` | R-290 | `ExprFactory.java`: `makeInParentheses`' `for_SyntaxTransformationExpr` (`:1983-1987`); `Transform.java`: `defaultTransformationNodeCase` (`:660-663`) | a template's use written in parentheses is marked so at the parse, and its expansion is given in parentheses |
| `23a8cdb106` | R-1177 | `Transform.java`: `forVarRef` (`:122-128`) | an `Id` gap inside a `VarRef` is substituted by its value, the use site's name, which the template's own binders do not rename |

**R-1063.** Under the one library, three of the compiled checker's walks of an api went into its `grammar` declarations, where the generated `Walker` rebuilt an `Id` gap (`TemplateGapId`, null `apiName`) as a plain `Id` and crashed (F-492). Each now leaves the declaration as it is. With it, R-1202's typed function expression in a template compiles and runs (the api is no longer checked with the template's unbound `ZZ32`), and R-291's crash in `outFinder` is gone.

**R-291 needs R-1441's fix too.** R-291's template `<[ (userDouble(a)) ]>` writes its gap in parentheses as a call's argument. With R-1063's fix alone the checker refuses it, 'Argument to function must be parenthesized.' (section 2, the run `step1`), since the gap's parentheses are lost: the probe ran its tests on a tree built with both fixes (its REPORT, section 1, "The loop"). So R-291's case went into `GrammarApiTemplatesUse` with R-1441's commit, and R-1063's commit holds the binder, R-1202's case and the numeral coercion.

**R-1441.** As the probe traced (F-493): `ExprFactory.makeInParentheses` gave a `TemplateGapExpr` an `ExprInfo` without the parenthesized flag, and `Transform.forTemplateGapOnly` returned the gap's value as it was, so `(fn x => (b))
~~~~

## [S91] explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md, "2. Wall 1: R-1063"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md#2. Wall 1: R-1063'`

explorations/compile-ladder/plan-41/probes/apl-compiled/REPORT.md:22-63, 5721 bytes, cut at 2500.

~~~~
## 2. Wall 1: R-1063

**Reproduced** from the row's program (api `Over` with `over i:Id <- e:Expr do b:Expr end => <[ ((e).loop(fn i => b)) ]>`, a program `run(): () = println("PASS")`), with `FORTRESS_LIBRARY=one bin/fortress compile -debug stacktrace OverUse.fss`, rc=1:

    java.lang.IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null
        at com.sun.fortress.nodes.Id.<init>(Id.java:30)
        at com.sun.fortress.scala_src.nodes.SId$.apply(FortressAst.scala:643)
        at com.sun.fortress.scala_src.nodes.Walker.walkCases6(FortressAst.scala:2002)      (the SParam case)
        ... TypeWellFormedChecker.walk(TypeWellFormedChecker.scala:475) ... SApi → SGrammarDecl ...
        at com.sun.fortress.compiler.StaticChecker.checkCompilationUnit(StaticChecker.java:219) ← checkApis(:125)

**The cause, read in the code and the stacks.** `TemplateGapId extends Id` (generated from `astgen/TemplateGapNodeCreator.java`) has only `gapId` and `templateParams`. The `Id` fields that it inherits, `apiName` and `text`, are null. The generated `Walker` (`FortressAst.scala:1590`) has no case for a gap. It reaches a `TemplateGapId` through the parameter's `SParam` case and matches it as `SId`, so it rebuilds `new Id(info, null, null)`. A gap of an abstract class, such as the `Expr` gap `e`, matches no case and passes through. So only a template with a gap of a concrete class, as an `Id` gap, crashes, which is why `<[ e + e ]>` compiled. The checker's walks of an api, at `f3a61e53ab`:

| walk | where | reaches a grammar |
|---|---|---|
| `TypeWellFormedChecker.walk` | `TypeWellFormedChecker.scala:475`, run at `StaticChecker.java:219` and `:281` | always: the row's crash |
| its `parameterTypeSpans` finder | `TypeWellFormedChecker.scala:61`, forced by `numeralTypeWritten` | where the api writes a numeral type, as `NaturalNumeral[\n, r, v\]` in a coercion |
| `assertAfterTypeChecking`'s `outFinder` | `STypesUtil.scala:2374`, run at `StaticChecker.java:277` | always |

Each was met in turn. With the first skipped, the row's program crashes the same way in `STypesUtil$outFinder$1$.walkCases2(STypesUtil.scala:2374)` ← `StaticChecker.checkCompilationUnit(StaticChecker.java:277)`. With the first and the third skipped, `probes/finder/GrammarNumUse.fss` crashes in `TypeWellFormedChecker$finder$1$.walkCases2(TypeWellFormedChecker.scala:61)`; it is a grammar api with an `Id` gap beside `object Wide(z: ZZ)` with a numeral coercion. Wit
~~~~

## [S92] explorations/compile-ladder/rung-tests-move-compiler/REPORT.md, "What changed, and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tests-move-compiler/REPORT.md#What changed, and why'`

explorations/compile-ladder/rung-tests-move-compiler/REPORT.md:9-18, 2032 bytes.

~~~~
## What changed, and why

P-37 makes the interpreter's library the one that the compiler checks, its prelude deleted and its tests kept; the tests' move rides the batches as filler. This rung moves the plain test files of `ProjectFortress/compiler_tests/` that pass under the one library as written into `ProjectFortress/one_library_tests/`, which the onelibrary track runs with `FORTRESS_LIBRARY=one` (`build.xml:1190`), by the move's rule.

- **The list:** a script (below, "The script") applies the rule's nine clauses to the 1,225 test files of `compiler_tests/` at the base, `2350a5d511`: 169 test files move, with 214 programs and helpers, 383 files in all.
- **Before the move:** the listed tests ran under the one library in one JVM at their old place, `OneLibraryComponents.test` first: 'OK (522 tests)'. No test failed; none was dropped.
- **The move,** one commit, `4c6b28a338`: `git mv` of the 383 files under their own names; the seven moved test files that hold a `STATIC_TESTS_DIR` line name `one_library_tests` there; no other line of a test file and no line of a program changes (`git show --stat 4c6b28a338`: '383 files changed, 7 insertions(+), 7 deletions(-)', 376 renames at 100 %).
- **No moved test reads the prelude:** the grep prints nothing.

The JUnit count moves with the files: the 169 test files make 463 JUnit cases (a count by `FileTests.standardCompilerTests`' rule, one case a program for each command present and one for `run`, `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:1202-1227`; the same count over the 178 files of the run before gives 508, and with `OneLibraryComponents.test`'s fourteen compiles the run's 522). On the last landed gate's rows (`explorations/compile-ladder/climb-batch-42/gate/summary.txt:2`, `:73`), the compiler track's 2,146 become 1,683 and the onelibrary track's 250 become 713, before the other rungs of the run add theirs; the four compiled tracks' sum is unchanged. `compiler_tests/` keeps 1,056 test files; `one_library_tests/` holds 324.
~~~~

## [S93] explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md, "3.2 40 compiled tests under the one library, as written"

`facts-extract.sh 'doc:explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md#3.2 40 compiled tests under the one library, as written'`

explorations/compile-ladder/plan-41/probes/prelude-harvest/REPORT.md:494-544, 4181 bytes, cut at 2500.

~~~~
### 3.2 40 compiled tests under the one library, as written

**The sample.** 40 `.test` files (`sample.txt`), drawn with `shuf -n 40 --random-source=<(yes 41)` from the 633 non-`XXX` `.test` files of `eaf3b4ebc5`'s `compiler_tests/` whose first program does not import `CompilerSystem`.

**How each ran.** Each `.test` was a `junit` run in a JVM of its own, judged by the harness's own verdict, with the base build's `caches-one` copied into the private folder (`run-sample.sh`).

**The controls.** Three known cases ran first. Each failed under the selection, which shows that the one library was read:

- `DefaultRenderRungS`: `StringVector`;
- `CallArgumentsForkCompiled`: `t0: RR64 = nanoTime()`, refused at `nanoTime() - t0`, a `ZZ64` against an `RR64`;
- `Compiled2`: `CompilerSystem`.

**The result: 38 of 40 pass as written.**

- **36 passed at the first run.**
- **Two more pass once their compiling sibling has run.** `InferLoneBoundThree` and `InferResultOnlyCoerced` are `run`-only halves. They failed alone with 'Could not load', and passed once their siblings `InferLoneBoundThreeLink` and `InferResultOnlyCoercedLink` had run first, as in the suite.
- **Two fail.**
  - **`Compiled90`.** It runs `Compiled90`, `Compiled100` and `Compiled260`. Only `Compiled260` fails, at 'StringVector is undefined.', because it imports `CompilerSystem.args`. That is part 2(d)'s case, inside a `.test` whose first program does not import it.
  - **`ExportVarRungX`.** It stops at name binding, three times: 'Variable 'shared' not found.' (`ExportVarRungX.fss:9`, `:10`, `:11`). Its api's other variable `fixed` resolves. The one library declares a function `shared[\T extends Any\](x:T): T` (`Library/FortressLibrary.fsi:45`). That is R-343's case, which the row records under walk only: "The compiled prelude has no `shared`". So R-343 reaches the compiled path at the switch-over. This is the one failure of the sample that no prelude-only name predicts.

The table, the harness's verdict per `.test` (the runs' seconds are under load and are no timing):

| `.test` | verdict | | `.test` | verdict |
|---|---|---|---|---|
| AbstractMethodCoveredPairs | OK (3) | | GenericTraitFunctionalMethodOverride | OK (2) |
| AtomicOwnWriteNestedCompiled | OK (2) | | InferCallArgumentContext | OK (3) |
| CoercionTieCovered | OK (3) | | InferCallArgumentOverloaded | OK (3) |
| Compiled11 | OK (9) | | InferLoneBoundThree | OK after its Link |
| Compiled12.invariantInference | OK (6) | | InferO2Pos | OK (3) 
~~~~

## [S94] explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-arms-in-line/REPORT.md:13-24, 4616 bytes, cut at 2500.

~~~~
## What changed and why

Every group of parallel parts on the compiled path (the arms of `do … also do … end`, which carry the one library's split of a parallel range and its matrix product, the elements of a forked tuple, and the arguments that `ParallelismAnalyzer` marks) goes through `CodeGen.genParallelExprs`. Before, for each arm after the first it emitted at the group's start `new <task>(free variables)`, then `forkIfProfitable`, and at the arm's join `joinOrRun` and `getfield result`; the question whether to fork was asked only of a made task, so at one thread every such task was made, run in line by `joinOrRun` and dropped.

Now (`CodeGen.java:2592-2726`, `genParallelExprs`), for an arm that may run in line (`mayRunInLine`, `:2577`: it holds no `try`, `label` block, `atomic` block or expression, whose handler would go on with an operand stack that the earlier arms' results are on, R-322), the group's start asks `BaseTask.armInLine()` (`BaseTask.java:171`: in the pool, a `FortressTaskRunner`, and `!unsafeWorthSpawning()`, exactly where `forkIfProfitable` would neither fork nor hand the task to the pool). Where it answers yes, the group takes the arm's place in the pedigree there, `BaseTask.childGamma()` (`:230`, the current task's `makeNewChild()`, what the task's constructor takes), keeps it in two `int` locals, and makes no task (its local holds `null`). At the arm's join a `null` task runs the arm in line (`runArmInLine`, `CodeGen.java:2542`): `BaseTask.enterArmInLine` (`:238`) makes the worker's reusable stand-in for that depth (`BaseTask.ArmInLine`, `:184`; `FortressTaskRunner.pushArmInLine`, `FortressTaskRunner.java:74-92`) the current task with what `BaseTask(BaseTask)` gives a task (parent, transaction, depth, next magic number, the gamma taken at the start), and `leaveArmInLine` (`:249`) makes the parent current again by any way out, a catch-all handler rethrowing. Where `armInLine()` answers no, the code is the team's: the task is made and offered to `forkIfProfitable`. `joinForkedArms`, the group's abrupt path, skips a `null` task. This is the probe's final `b-arm-in-line.patch`, applied unchanged first (`git apply`, clean) and read against the section.

Two additions:

1. **One numeral place for an arm compiled twice (P-176).** The arm's code is compiled twice, in its task class and in line (and a later arm nested inside another later arm once more for each copy of the enclosing arm, each time with a new task class: `SKEPTIC.md`, fin
~~~~

## [S95] explorations/compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md, "Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md#Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm'`

explorations/compile-ladder/rung-compiled-arms-in-line/SKEPTIC.md:69-85, 2695 bytes, cut at 2500.

~~~~
## Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm

**Cause.** An arm's second copy, in line, compiles every group that it holds again. For each later arm of such a group, `delegate` makes a new task class (`CodeGen.java:2644`, `NamingCzar.gensymTaskName`). So a later arm inside d - 1 later arms is compiled 2^d times, with 2^(d-1) task classes.

**What the jars show.** `SkTraceNest.jar` holds `$task0`, `$task1` and `$task2` on the rung; the base's holds `$task0` and `$task1`. `javap -c -p` on each class counts four calls of the inner arm's `traceC` on the rung, one in each of `$task0`, `$task1`, `$task2` and the component's class, against one on the base. In the component's class, a second match is the declaration of `traceC` itself.

**What it changes.** At one thread the inner arm runs in line inside the outer arm's in-line copy. Its stand-in gives the trace the name of `$task2`, where the base prints `$task1`. At four threads both print `$task1`. Values and draws do not change: the pedigree sums are as above, and the numeral places stay one (`placeOf`). The one library's jars keep the base's task classes: `fortress.FortressLibrary.jar` has 8 and `RangeInternals.jar` 9, on the base build's `caches-one` and in the rung's `test-caches/fast-onelibrary` alike. The library nests no later arm in another.

**Why it is not repaired here.** The trace is "some internal error state" (`Library/FortressLibrary.fsi:2718`), and no specification sentence or decision fixes its names. A task class shared by its node would remove both the copy and the trace's change. It needs a table for each component in `CodeGen`, whose copy constructor rung K edits (fork X1, `explorations/coordinator/CLIMB-BATCH-41.md:386`).

**What was wrong in the record.** `REPORT.md` said that no value a compiled program prints changes. `record.md`'s FACTS entry, handover line and Revival change said the trace was as before. **Correction `571a404d68`** ("Skeptic's fix: …") makes those sentences true:
- it names the trace's change as a reserved point reached;
- it notes the arm compiled more than twice in "What changed and why" and in record line 3;
- it adds the defect as item 7 of "Defects and their homes";
- it files the row R-1475 in `record.md`: home 3, reproducer `none`, since the suites run at four threads, where the trace does not show it. The row is linted by `ledger.py check --rows`, which fails only its `?` number cell.

The 
~~~~

## [S96] explorations/perf-probes/sized-bounds/REPORT.md, "Where `offset` runs"

`facts-extract.sh 'doc:explorations/perf-probes/sized-bounds/REPORT.md#Where `offset` runs'`

explorations/perf-probes/sized-bounds/REPORT.md:43-54, 1107 bytes.

~~~~
### Where `offset` runs

`run.sh … <variant>cnt` counts each call at the entry of every trait's `offset` (the springboards' static `offset`, through the hook after the expansion) and samples the callers' frames one call in 97; `sites.py` gives the calls a step, the long run less the short one (`offset-sites-c5.txt`, `offset-sites-c4.txt`):

    c5: offset: 114489 calls a step            c4: offset: 39785 calls a step
       49140  42.9 %  ArrayAlgebra:61  read  rank 2      12174  30.6 %  FlatArrays:25   read  rank 1
       17843  15.6 %  ArrayAlgebra:16  read  rank 1       8381  21.1 %  FlatArrays:24   read  rank 1
       11441  10.0 %  ArrayAlgebra:41  read  rank 1       4195  10.5 %  FlatArrays:30   read  rank 1
        8390   7.3 %  ArrayAlgebra:20  read  rank 1       4190  10.5 %  FlatArrays:173  write rank 1
        5786   5.1 %  ArrayAlgebra:87  read  rank 2       4190  10.5 %  FlatArrays:173  read  rank 2

Over 99 % of the calls are at lines of the two vocabularies; no site is a line of the library or a model line. Under N, C5 makes 104,169 calls a step (`offset-sites-c5-LvN.txt`).
~~~~

## [S97] explorations/perf-probes/offset-cost/REPORT.md, "2. Why the rank-2 check costs: the evidence, by kind"

`facts-extract.sh 'doc:explorations/perf-probes/offset-cost/REPORT.md#2. Why the rank-2 check costs: the evidence, by kind'`

explorations/perf-probes/offset-cost/REPORT.md:22-72, 6466 bytes, cut at 2500.

~~~~
## 2. Why the rank-2 check costs: the evidence, by kind

### 2.1 The bytecode (read; `bytecode.txt`)

`javap -c -p` of the floor's one library (`fortress.FortressLibrary.jar`, the templates' `DefaultTraitMethods`) and of C5's `ArrayAlgebra.jar`:

- **Rank 2** (`Array2`'s `offset`, `FortressLibrary.fss:2946-2953`): 198 bytes in the template, 214 in an instance (the JIT log). It makes a tuple of its two parameters (a tuple parameter is one JVM parameter an element, F-378) and takes it apart (`e1`, `e2`), subtracts through the dispatching `-` (`intOverflowingSub` and a box), makes the literal `0` twice (`FZZ32.make(0)`), and for each index calls `"\^="` (`<=`), `"\^"` (`<`), `AND`, `"prefix NOT"`, each on boxes answering `FBoolean`, then `getValue`, `ifeq`; it ends with a new tuple. Rank 1 (`:2633-2637`): 78 bytes in the template, 86 in an instance, one chain.
- **The comparisons are library calls on boxes**: `ZZ32`'s `<` is the helper `intLT`, its `<=` is `NOT (b < self)` (`:880-884`); `NOT` and `AND` are Fortress functions on `Boolean` (`:5011`, `:5014`). Every Boolean result is made by `FBoolean.make`, which calls the library's `Boolean` class's `make` through a `MethodHandle` (`FBoolean.java:20-22`); `FZZ32.make` does the same for `ZZ32`.
- **The site** (`ArrayAlgebra.fss:61`, `fn@61`'s `apply`, the body of `for l ← seq(0#c)` in the block product): two `invokeinterface Matrix."\=_{_}"(FZZ32,FZZ32)`, `DIV`, `juxtaposition`, `+` on boxes, and the transaction test of the cell `s` before its read and write. From there the rank-2 subscript runs through `Matrix."\=_{_}"` (makes the index tuple), `ReadableArray`'s `opr[i:I]:E = get(offset(i))` (`:2393`), `Matrix`'s `offset` (takes the tuple apart) and `Array2`'s `offset` (makes it again): six calls before the check's own.

### 2.2 C2's decisions (`-XX:+LogCompilation`, one run of 100 steps a variant, C5; `jit/`)

`lcsum.py` gives one line a C2 compile; on N:

    $ lcsum.py lc-c5-LvN.log '^ArrayAlgebra'      (jit/c5-LvN-sites.txt)
    ArrayAlgebra$=fn@61!30-43⟦16,4,4,16⟧ apply [compile 3748, nmethod 4568 B]: inlined 919, offset 6, makes {'ConcreteTuple': 8, 'FZZ32': 24, 'FBoolean': 26}; not inlined: 13: 4x <init> (inlining too deep); 2x FBoolean::make (NodeCountInliningCutoff); 2x castTo (NodeCountInliningCutoff); 1x ConcreteTuple::make (NodeCountInliningCutoff); 1x get (...); 1x juxtaposition (...); 1x + (...); 1x inATransaction (...)
    $ lcsum.py lc-c5-LvNO.log '^ArrayAlgebra'     (jit/c5-LvNO-sites.tx
~~~~

## [S98] explorations/perf-probes/sized-bounds/REPORT.md, "The numbers"

`facts-extract.sh 'doc:explorations/perf-probes/sized-bounds/REPORT.md#The numbers'`

explorations/perf-probes/sized-bounds/REPORT.md:79-91, 1996 bytes.

~~~~
### The numbers

| pair | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| on the floor, the upper bound: (F1, O) − F1 | +0.31 (+2.2 %) [3; +0.25 to +1.05; all +] | −1.18 (−5.9 %) [3; all −] | −0.06 (−0.4 %) [3; −2.22 to +0.21; mixed] | +1.52 (+10.0 %) [3; mixed] |
| on the floor, the proven sites: (F1, G) − F1 | +1.04 (+7.5 %) [3; +0.12 to +1.90; all +] | −1.35 (−6.8 %) [3; all −] | −0.44 (−3.2 %) [3; −0.92 to −0.19; all −] | +0.16 (+1.0 %) [3; mixed] |
| **on N, the upper bound: (N, O) − N** | −0.10 (−2.1 %) [7; −0.41 to +0.10; mixed] | −0.42 (−7.2 %) [7; mixed] | **−0.98 (−16.9 %)** [7; −1.78 to −0.20; all −] | −0.64 (−9.0 %) [7; mixed] |
| **on N, the proven sites: (N, G) − N** | −0.12 (−2.7 %) [7; −0.55 to +0.05; mixed] | −0.55 (−9.5 %) [7; mixed] | **−1.12 (−19.4 %)** [7; −1.64 to −0.46; all −] | −1.05 (−14.9 %) [7; mixed] |
| on N with the stamped kernels: (N, k, G) − (N, k) | +0.00 [7; mixed] | −0.18 (−3.5 %) [7; mixed] | −0.90 (−16.0 %) [7; −1.54 to +1.33; mixed] | −0.65 (−9.3 %) [7; all −] |

- **The gain is in the step, not in Adam.** By the step alone, C5 on N: −0.90 ms (O) and −1.03 ms (G), every round, 24 and 28 % of a 3.7 ms step; by Adam alone −0.02 and +0.10 ms, mixed (`times-summary.txt`). Adam's sites are rank 1 (`:16`, `:20`, 26,000 calls a step, all of class B, all gone under G), and they cost nothing measurable.
- So the cost is the rank-2 `offset`: about 67,600 calls a step in C5 and about 7,200 in C4, which is why C4 shows nothing. One millisecond over 67,600 calls is about 15 ns a call. O and G gain alike though G removes only half of the rank-2 calls; the cause was not looked for (no inlining log taken): section 8.
- On the floor the same millisecond is 7 % of the step and inside the rounds' spread; C4's +1.04 ms under G (three rounds, one sign) has no explanation here and is not repeated on N.
~~~~

## [S99] explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-compiled-frames-registry-69/REPORT.md:11-19, 2449 bytes.

~~~~
## What changed and why

The rung applies `explorations/perf-probes/frames-probe/rung-f.patch` whole, in one commit (`005e9577aa`), and changes nothing in it. Its three steps (the finish-up's "What it holds", `explorations/perf-probes/frames-probe/REPORT.md:317-336`):

1. **The frames fix** (R-1477; P-199's precondition). `ManglingClassWriter.visit` hands the class under construction to its writer (`noteThis`, `compiler/codegen/ManglingClassWriter.java:230-234`, called at `:358`), and the join reads that class's header from there.
2. **The no-load registry** (P-200). `FortressClassWriter.getCommonSuperClass` (`ManglingClassWriter.java:269-288`) answers every join by ASM's rule over headers and loads no class: the class under construction; `WRITTEN`, every class that a writer of the JVM has begun; the class's file from the jar being written (`PENDING`), the bytecode cache's jar of its component, or the class path (`header`, `:148-161`; `classFile`, `:127-145`); and for a stamped name, the template's header put through the loader's `Instantiater` with the code skipped (`stampedHeader`, `:169-196`). ASM's loading answer and its fall-back to `java/lang/Object` are deleted. At compile, `CodeGenClassWriter` holds a jar's classes and translation files until the root writer closes the jar, then writes each class with its frames computed again (`compiler/codegen/CodeGenClassWriter.java:56-76`, `:169`, `:173-187`, `:199`; `recomputeFrames`, `ManglingClassWriter.java:199-205`).
3. **The raise** (P-199; R-1531; P-176). `JVM_BYTECODE_VERSION = Opcodes.V25`, 69 (`runtimeSystem/InstantiatingClassloader.java:78`), the one constant that the code generator and the loader write; each numeral place keeps its `static final` field, written in `<clinit>` alone (`compiler/codegen/CodeGen.java:9814-9822`), its value made into a private field `numeral$early$k` by the place's method (`:9828-9855`, the field named at `:9642` and declared at `:9834`), so that a place is still one value, made once. `topLevelName` and `genericTemplateName(String, char, char, ArrayList)` are made `public static` for the registry (`InstantiatingClassloader.java:223`, `:574`).

Why: P-199 raises every class to 69 once the frames fix has removed the fall-backs; P-200 puts the registry in place of ASM's loading right after the frames fix; P-176's one value per place holds under way (ii), which the batch's fork X5 takes over way (i), the field made not final.
~~~~

## [S100] explorations/perf-probes/frames-probe/REPORT.md, "The patch, finished"

`facts-extract.sh 'doc:explorations/perf-probes/frames-probe/REPORT.md#The patch, finished'`

explorations/perf-probes/frames-probe/REPORT.md:313-450, 22697 bytes, cut at 2500.

~~~~
## The patch, finished

Climb batch 42's rung F (its section "F. Stack-map frames without the fall-back", `explorations/coordinator/CLIMB-BATCH-42.md`) applies `rung-f.patch`, beside this report, to the batch's base `059a990bb5` and lands it. This section is what the patch holds, its tests, what ran on its last code state, and what it leaves to the rung. It was finished in the scratch worktree `/home/user/fortress-rungf`, seeded detached from the base build `/home/user/fortress-base42` at `059a990bb5` (`seed-worktree.sh ... - 059a990bb5`, 5 s), and removed after. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. The machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, family 6 model 207, boot 2026-12-18T10:00Z, JDK 25.0.5.1; another agent's builds and runs (`/home/user/fortress-wordprobe`) shared it from 12:45 UTC, so no time below is a timing.

### What it holds

`git apply --check rung-f.patch` on `059a990bb5` passes; `git diff --numstat 059a990bb5` of the finished tree:

| file | added | removed | what |
|---|---|---|---|
| `compiler/codegen/ManglingClassWriter.java` | 248 | 17 | the frames fix and the registry; ASM's loading removed (code +186 −5, comments +43 −11, blank +19 −1) |
| `compiler/codegen/CodeGenClassWriter.java` | 32 | 2 | a jar's files held until it closes, each class's frames computed again then |
| `compiler/codegen/CodeGen.java` | 18 | 9 | way (ii) of the numeral places, `raise-69/raise-69-ii.patch`'s `CodeGen.java` hunks unchanged (code +8 −4) |
| `runtimeSystem/InstantiatingClassloader.java` | 3 | 3 | `JVM_BYTECODE_VERSION` to `Opcodes.V25` (69); `topLevelName` and `genericTemplateName(String, char, char, ArrayList)` made `public static` for the registry |
| `compiler/codegen/StackMapJoinJUTest.java` (new) | 161 | 0 | the two tests |
| total | 462 | 31 | |

The three steps of the section, in the code:

1. **The frames fix** (R-1477; F-536). `ManglingClassWriter.visit` hands the class under construction, its mangled name, access, superclass and interfaces, to its `FortressClassWriter` (`noteThis`), and `getCommonSuperClass` reads that class from there: it is the registry's first source.
2. **The no-load registry** (P-200; F-537). `FortressClassWriter.getCommonSuperClass` answers every join by ASM's rule over class headers and loads no class; ASM's own answer, `super.getCommonSuperClass`, which loaded both classes, and its fall-back to `java/lang/Object` on a failed load, are gone. A header comes 
~~~~

## [S101] explorations/perf-probes/frames-probe/raise-69/REPORT.md, "4. The version boundary: 51 and 52 pass, 53 fails"

`facts-extract.sh 'doc:explorations/perf-probes/frames-probe/raise-69/REPORT.md#4. The version boundary: 51 and 52 pass, 53 fails'`

explorations/perf-probes/frames-probe/raise-69/REPORT.md:88-102, 1978 bytes.

~~~~
## 4. The version boundary: 51 and 52 pass, 53 fails

Round 1's tree, the numeral fields final as the base writes them, the constant set in turn; each version a build, the library order, and two tests of round 1's failures (each a compile and a run step):

    $ ONE_JVM=1 .../climb-batch-N/merged-tests/junit.sh <V>-comp ProjectFortress/compiler_tests \
          RadixPointLeadingZerosCompiled.test NumeralCoercionGenericTypeCompiled.test
    V1_7 (51):  CompilerBuiltin.jar {(51, 0): 241}   OK (4 tests)                     IllegalAccessError lines: 0
    V1_8 (52):  CompilerBuiltin.jar {(52, 0): 241}   OK (4 tests)                     IllegalAccessError lines: 0
    V9   (53):  CompilerBuiltin.jar {(53, 0): 241}   Tests run: 4, Failures: 2        IllegalAccessError lines: 2
    $ ONE_JVM=1 .../junit.sh V9-lib ProjectFortress/library_tests NumeralFoldFloats.test Pattern.test      # at 53
                                                     Tests run: 11, Failures: 4       4 x fortress.CompilerBuiltin.\=numeral\%coercion\%0

At 53 the two compiler tests die on their own places' fields, which their `<clinit>` fills first; the library tests at 53 die on `CompilerBuiltin`'s. At 51 and 52 both programs ran to their end, which initializes `CompilerBuiltin` and writes its place (inferred: round 1's 751 deaths show that every prelude program runs that write). The frames probe's own runs at 51, on the code of `b8fccfd90d`, agree: the one-library track and `testQuick` passed there (F-536; `frames-probe/REPORT.md`, section 3.5). So this failure is a rule of version 53, the JVM's of JDK 9, and not of the frames.

The other rules above 51 that the dossier names showed nothing: no class failed at 52 or 69 for its interface methods (`verifier-class-version-dossier-2026-12-14.md`, section 5.4; inferred: the code generator writes no interface method with a body, which version 50 allows none of), and the code generator writes no `jsr` or `ret` (the dossier's grep).
~~~~

## [S102] explorations/reviews/verifier-class-version-dossier-2026-12-14.md, "3.2 The mechanics"

`facts-extract.sh 'doc:explorations/reviews/verifier-class-version-dossier-2026-12-14.md#3.2 The mechanics'`

explorations/reviews/verifier-class-version-dossier-2026-12-14.md:118-125, 2599 bytes, cut at 2500.

~~~~
### 3.2 The mechanics (`reviews/valhalla-state-2026-12-14.md` §5)

- Every class measured is 50.0 and carries `StackMapTable` attributes: 894 stamped (232 with tables), 1,575 of `FortressLibrary`'s jar (456), 64 of the program's (5) (§5.1).
- The verifier's log: 1,078 classes verified; 559 stamped, none failed over; "Fail over class verification to old verifier for:" `fortress.FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `fortress.FortressBuiltin$NN32`, `$RR32` (§5.2).
- At 51, in a scratch copy of the caches: `VerifyError: Bad return type` at `FortressLibrary$ZZ32.|_|☞0♙()…FZZ32; @22: areturn`, "Type 'java/lang/Object' (current frame, stack[0]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FZZ32'". The absolute value's two branches push `this` (`ZZ32`) and `prefix -`'s `FZZ32`; their join is `FZZ32`; the frame says `Object` (§5.2).
- **The cause** (read in source): ASM computes frames and asks the writer for the common superclass of two types. ASM's default loads both classes (`asm-9.10.1-sources.jar`, `ClassWriter.java:1056-1084`) and throws for one it cannot load. `FortressClassWriter` catches that and answers `Naming.javaObject` (`compiler/codegen/ManglingClassWriter.java:38-57`), with the team's comment: "This returns java.lang.Object as the CommonSuperClass of anything involving an interface type. Since all Fortress traits correspond to interface types, we ought to be able to do the same. That said, it still feels wrong."
- **Why ZZ32 cannot be loaded there** (inferred from the class names): the class under construction is `fortress/FortressLibrary$ZZ32` itself, which `javap` shows "extends com.sun.fortress.compiler.runtimeValues.FZZ32" (the cached `default_repository/caches-one/bytecode_cache/fortress.FortressLibrary.jar`). ASM's own documentation names this case: the method can be overridden "to take into account the class that is currently being generated by this ClassWriter, which can of course not be loaded since it is under construction" (`ClassWriter.java:1043-1049`).
- **The rule at version 50** (JVMS SE 25 §4.10.1, read on docs.oracle.com today): "If, and only if, a class file's version number equals 50.0, then if the type checking fails, a Java Virtual Machine implementation may choose to attempt to perform verification by type inference". JDK 25 has no switch to turn the fallback off: `java -XX:-FailOverToOldVerifier -version` answers "Unrecognized VM option 'FailOverToOldVerifier'" (run here, JDK 25.
~~~~

## [S103] explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md, "Sentences made false"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md#Sentences made false'`

explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md:120-124, 630 bytes.

~~~~
## Sentences made false

Of the specification: none. `grep -rn '~1473' Specification --include=*.tex` prints nothing; no sentence of the specification names `SYMMETRIC_PARTIAL`, the meet of comparisons, or `ComparisonTest1`.

Of the record (for the landing; `record.md` quotes each with the words that make it true): P-188's last sentence and P-189's sentence that the team's `ComparisonTest1` runs on the one library as written; F-522's class "other prelude-only names or declarations 27/55", which counts `ComparisonTest1` for `SQCAP` on `Comparison`; `explorations/coordinator/PLAN.md:56`; R-1473's claim, closed by the gather.
~~~~

## [S104] explorations/perf-probes/switchover-inventory/probe-x/REPORT.md, "2. The failures, class by class"

`facts-extract.sh 'doc:explorations/perf-probes/switchover-inventory/probe-x/REPORT.md#2. The failures, class by class'`

explorations/perf-probes/switchover-inventory/probe-x/REPORT.md:99-174, 7643 bytes, cut at 2500.

~~~~
## 2. The failures, class by class

### (a) The prelude's spellings: 67 programs

- **(a1) R-348's reversed operators: 5 programs.**
  - `Integer3` and `Integer4` (prefix `⊟`, `⊞`, `BOXCROSS`, `BOXDOT`, `DOTCROSS`); `ShiftTest2` (`BOXCROSS`); `IntSemanticsRungB` (`DOTCROSS`, and `<<<`); `XXXBoxDotSpellingsRungW` (`⊞`), the test of R-348 itself.
  - Of the inventory's 11 programs by grep, 7 have a `.test`. `AverageTest` fails first on `floorAverage` and is counted in (a2). `NativeHelperFamilyIntegersCompiled` passes under the one library. The one library declares those operators with the specification's meaning, so its asserts hold either way. That was not checked further.
- **(a2) Other names or declarations only the prelude has: 27 programs.**
  - Prelude-only names: `Character` (4), `makeCharacter` (3), `NothingObject` (2), `GeneratorZZ32` (3), `StringConcatenation`, `floorAverage`, `javaDigit`.
  - Prelude-only operators: `<<`, `>>` and `<<<` on integers (`IntegralOpsRungN`, `ShiftTest`), where the one library has `LSHIFT` and `RSHIFT`; `SQCAP` on `Comparison` (`ComparisonTest1`; `CompilerBuiltin.fsi:671`), where the one library and the specification have `LEXICO`; `+` on two strings (`Compiled3.u`, `Compiled6.bi`).
  - Prelude signatures: `nanoTime(): RR64` (`CompilerBuiltin.fsi:23`), against the one library's `ZZ64` (`FortressLibrary.fsi:2716`), in three tests; the prelude's `String.substring` method; `k.asRR64()` called with parentheses on what the one library declares a getter; `Equality`'s default `=` (`CompilerAlgebra.fss:26`), which the one library declares `abstract` (`FortressLibrary.fsi:74`; `MaybeTest9`).
  - Two name collisions: a program's own `CastError` (`patternMatching1`) and own `Char` (`XXXNativeHelperOwnCharCompiled`) against the one library's.
- **(a3) A pinned diagnostic whose text changes: 8 programs.**
  - `XXX9ad` to `XXX9ag` (`compile_err_equals`): the one library's `Exception` comprises its two kinds, so a direct subtype is refused first.
  - `XXX6at`.
  - `XXXIllFormedTypeAtDeclarationOnce`.
  - `XXXVarargsParamNotItsElement`, whose pin is R-604's text.
  - `XXXWhileGeneratorClause`, which stops first at `NothingObject`.
- **(a4) An `XXX` test whose pinned failure is gone: 27 programs.**
  - 14 compiles succeed where the test expects a refusal: `XXXShiftDeclRungI` (P-38's), four varargs tests (R-604's pins, which the one library's `ImmutableArray` answers), three native-helper tests, `XXXNNGcdLcmRungP`, `XXXNNShiftRungP
~~~~

## [S105] explorations/perf-probes/switchover-inventory/REPORT.md, "2. The compiled tests' exposure to the prelude, by grep"

`facts-extract.sh 'doc:explorations/perf-probes/switchover-inventory/REPORT.md#2. The compiled tests' exposure to the prelude, by grep'`

explorations/perf-probes/switchover-inventory/REPORT.md:244-281, 4297 bytes, cut at 2500.

~~~~
## 2. The compiled tests' exposure to the prelude, by grep

The corpora that compile against the prelude today:

| corpus | `.test` files | JUnit tests at climb batch 41's gate |
|---|---|---|
| `compiler_tests/` | 1,202 (1,293 `.fss`) | fast-compiler 2,114, with `parser_tests/` |
| `parser_tests/` | 43 | in fast-compiler |
| `other_compiler_tests/` | 39 | fast-othercompiler 263 |
| `library_tests/` | 23 | fast-library 86 |
| `not_working_compiler_tests/` | 3, ungated | |

The gate's counts are its `summary.txt` rows. `one_library_tests/` already compiles against the one library (fast-onelibrary, 243).

`exposure.py` counts the programs whose text, comments stripped, binds a prelude spelling. A program is "run" where a `.test` of its folder names it, by its `tests=` key or by its own name.

    python3 -I explorations/perf-probes/switchover-inventory/exposure.py /home/user/fortress-base41/ProjectFortress

| kind | programs | run by a `.test` | where |
|---|---|---|---|
| R-348's reversed wrapping and saturating operators (`BOXPLUS` … `DOTCROSS`, `DOTTIMES`, ⊞ ⊟ ⊡ ⊠ ∔ ∸ ⨰) | 11, 158 lines | 7 | `compiler_tests`: `IntSemanticsRungB` 20 lines, `IntegerLiteralsFolding` 7 (no `.test`), `NativeHelperFamilyIntegersCompiled` 9, `XXXBoxDotSpellingsRungW` 2. `library_tests`: `Integer3` 37, `Integer4` 37, `NN64` 14 (no `.test`), `ShiftTest2` 10, `AverageTest` 8, `NN32` 8 (no `.test`), `ZZ` 6 (no `.test`) |
| `import CompilerSystem` (F-293) | 27 live, 28 by a raw grep | 22 | 26 in `compiler_tests`, `Compiled2PreTest3` in `other_compiler_tests`; the 28th, `compiler_tests/Compiled2.h.fss`, has a header comment that never closes, so its import is commented out, and no `.test` names it |
| `import CompilerBuiltin` or `CompilerAlgebra` by name | 4 | 1 | `Compiled6.u` (no `.test`), `MaybeTest15a` (no `.test`), `MaybeTest16`, `not_working_compiler_tests/MaybeTest15` |
| the prelude-only types `JavaString`, `ZZ32Vector`, `StringVector` | 26 | 24 | the native-helper family tests that bind helpers at `JavaString` (`NativeHelperFamily*Compiled`, `NativeHelperBindingCompiled` and others), `XXXVecCtorLoad`, `VectorTest2`, `VectorTest3` |
| the prelude's `Character`, or `Nothing` without static arguments | 11 | 9 | `CharCodePointOutOfRangeCompiled`, `DefaultRenderRungS`, `LabelExitCompiled`, `NativeHelperFamilySmallCompiled`, `NativeHelperTransferCompiled`, `XXXCharacterBeforeStringConcatenationCompiled`, `AssertRung4`, `MaybeRungM`, `MaybeTest9`, and two without a 
~~~~

## [S106] explorations/reviews/compiler-architecture-review-2026-12-14.md, "1.6 How a native binding becomes code: 5 places"

`facts-extract.sh 'doc:explorations/reviews/compiler-architecture-review-2026-12-14.md#1.6 How a native binding becomes code: 5 places'`

explorations/reviews/compiler-architecture-review-2026-12-14.md:169-185, 1666 bytes.

~~~~
### 1.6 How a native binding becomes code: 5 places

1. `BuiltinPrimitiveRewriter` rewrites the body at the parse. It chooses a transfer helper by the declared type's name and the helper's JVM type (`compiler/BuiltinPrimitiveRewriter.java:180-191`).
2. `ForeignJava.java:340` types the wrapper's api through NamingCzar's foreign tables.
3. NamingCzar's foreign tables (place 11 of section 1.1). Six helper names, the `…WithSpecialCompilerHack…` names, are written there twice: once for the prelude (`NamingCzar.java:367-389`) and once for the one library (`:499-510`). They are also matched by `BuiltinPrimitiveRewriter` (18 occurrences of `WithSpecialCompilerHack` in `compiler/`).
4. `FortressMethodAdapter` writes the wrapper's body. It goes from the Java descriptor to the Fortress type, to `jvmTypeDesc`, to the simple class name, to `conversionTable` (`:293-315`, `:317-370`). That is a round trip through three tables, which must agree.
5. `NumeralCoercionFold` runs helpers reflectively at compile time, by its own `REPRESENTATION` (`:61-71`).

**Measured: the wrapper's class-file version is the helper's own.** `FortressMethodAdapter.visit` passes the input's `version` through (`:234-239`):

- the 16 wrappers of the trial's cold prelude folder are version 69;
- so are the 17 of the one library's folder, and the 19 of the base build's `nativewrapper_cache`;
- in the stored stress run, 9 of them were verified by the type-checking verifier and none fell back (section 3.3).

So `JVM_BYTECODE_VERSION` (F-521) is not the compiled path's only version.

P-193 refuses the transfer readings by helper name: they put "NN32 is an `int`" outside the table.
~~~~

## [S107] explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-lifted-coercion-name/REPORT.md:11-22, 2416 bytes.

~~~~
## 1. What changed and why

The desugarer lifts each coercion of a trait or object `T` to a top-level function named by `NamingCzar.makeLiftedCoercionName` (`ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1923-1925`), the prefix `LIFTED_COERCION_PREFIX` and `T`'s name. `NodeUtil.isLiftedCoercion` (`ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java:1546-1550`) takes every function whose name starts with the prefix for such a function, and the index builder makes it a `Coercion` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/IndexBuilder.scala:449-451`), whose constructor casts the return type to a trait type (`ProjectFortress/src/com/sun/fortress/compiler/index/Coercion.java:62-67`). With the prefix `"coerce_"`, a program's own `coerce_Celsius(x: ZZ32): Celsius` stopped both paths before the checker.

The prefix is now `COERCION_NAME + Naming.GENERATED`, `"coerce"` and U+270E, the desugarer's mark for a generated name (`NamingCzar.java:111`). No identifier holds U+270E: the specification's word characters are letters, digits, connecting punctuation, prime characters and apostrophe (`Specification/basic/lexical-structure.tex:349-352`), U+270E is a symbol (category So), and the parser's identifier characters do not hold it (`ProjectFortress/src/com/sun/fortress/parser/Identifier.rats:42-44`, over `parser/Unicode.rats:19` and `:29`, whose ranges skip from `\u2184` to `\u2c00` and from `\u20ef` to `\u302a`). So every lifted name, and no program's name, starts with the prefix, and `isLiftedCoercion` stays as it is. A lifted coercion of `ZZ` is now `coerce✎ZZ`, and the numeral fold's method `coerce✎ZZ№natural` (javap of the rebuilt `default_repository/caches/bytecode_cache/fortress.CompilerBuiltin.jar`):

    $ javap -J-Dstdout.encoding=UTF-8 -p -cp default_repository/caches/bytecode_cache/fortress.CompilerBuiltin.jar fortress.CompilerBuiltin | grep coerce
      public static FZZ coerce✎ZZ(FZZ32);
      public static FZZ coerce✎ZZ№natural(FZZ, FZZ, FZZ);
    (16 such methods, none named coerce_; the package of FZZ cut here)

`NumeralCoercionFoldJUTest` spelled the old prefix twice; it reads the constant now (`ProjectFortress/src/com/sun/fortress/compiler/desugarer/NumeralCoercionFoldJUTest.java:57`, `:67`, and its import at `:10`). Two commits: `9e013ca7c4` (the test) and `42c543e49a` (the prefix and the JUnit test's two lines).
~~~~

## [S108] explorations/compile-ladder/rung-lifted-coercion-name/SKEPTIC.md, "Fixes and corrections"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-lifted-coercion-name/SKEPTIC.md#Fixes and corrections'`

explorations/compile-ladder/rung-lifted-coercion-name/SKEPTIC.md:42-64, 6839 bytes, cut at 2500.

~~~~
## Fixes and corrections

1. **`f99f4460f5`, correction (test): the silent form under walk.** On the base, walk took `coerce_Box(s: String): Box[\ZZ32\]`, whose return type is a generic instance and so passes `Coercion`'s cast, for a coercion into `Box`, and `b: Box[\ZZ32\] = "hello"` loaded and printed 5, where the compiled checker refused it (the table). The rung repairs it; nothing held it. `tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk.fss` and `.test`, `load_exception_matches=(?s).*(Type mismatch binding "hello" .type String. to b|Right-hand side has type String, but declared type is Box).*`, walk's words and the checker's, which step 7's judge reads too. Settled by `conversions-coercions.tex`, "Coercion Declarations" (`:247-249`): "To declare that trait U allows a coercion from type T, the declaration of trait U must provide a coercion declaration whose parameter type is T." On the base, through the old code's walk:

       Expected failure: on the base's code, walk loads tests/OwnFunctionNamedLikeCoercionIsNoCoercionWalk.fss and runs it clean, printing 5 and exiting 0, so no exception at load meets its load_exception_matches key and the harness would report the refusal test red
       $ (cd ProjectFortress/tests && old-fortress.sh /home/user/fortress-base42 .../skeptic/old-caches-t OwnFunctionNamedLikeCoercionIsNoCoercionWalk.fss)
       old-walk-rc=0
       5

   On the head: `harness-one.sh ... OwnFunctionNamedLikeCoercionIsNoCoercionWalk.fss OwnFunctionNamedLikeCoercionIsNoCoercionWalk.test OwnFunctionNamedLikeCoercionWalk.fss` prints ` OK Saw expected refusal at load` and `OK (2 tests)` (18:15:04 on `49f3cf4b82`'s code, and again at 18:40:58 on `2547906347`). A first run that named no `.test` reported it red, `UNEXPECTED exception`, since the harness copies only the files named; the next call echoed that cause. Compiled, the key meets both libraries' compile output, 'Right-hand side has type String, but declared type is Box[\ZZ32\].' (`judge.unmet` of `suite-compiled/judge.py` returns `None` for each), so the gate's step 7 can add it.
2. **`c4388636df`, correction (record):** record.md's FACTS entry, R-1500's close and the handover line name the second test and the silent form.
3. **`371086f0d4`, fix of the change (defect): the compiled overloading check reads a lifted coercion's name again.** On the worker's head an invalid overloading of a type's coercions compiled with no error, where the base and walk refuse it (the table, `SkTieOverloa
~~~~

## [S109] explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-task-class-names/REPORT.md:11-20, 1397 bytes.

~~~~
## 1. What changed and why

`NamingCzar.gensymTaskName` named a component's task class `<component>$task<N>` and `makeInnerClassName` a type of the component `<component>$<name>` (`NamingCzar.java:1043-1045`); neither checked the other, so an object or trait `task<N>`, `N` below the component's count of task classes, took a task class's name and the compile died writing the jar (R-1499). The task class's name now holds `@`, which no identifier holds, in its generated part: `<component>$task@<N>` (`NamingCzar.java:995-1006`). R-1488's numbering per component (the shared `int[]` count, `CodeGen.java:314-315`, `:457`, `:476`) and the text `$task` that `ArmInLineJUTest` finds (`compiler/codegen/ArmInLineJUTest.java:85`) stay. `CodeGen.delegate` takes the name where it took it (`CodeGen.java:6938`) and adds the Oxford brackets of a generic task after it (`:6940-6943`), unchanged.

One reader of task class names broke: `compiler_tests/RuntimeOwnOperationsCompiled.test:4` matches a task trace line by `task[0-9]+`. It is the revival's test (`70c26e3fd5`), not the team's. Respelled, its value kept:

    before: run_out_matches=(?s).*Task: [^\n]*task[0-9]+\nTask: RuntimeOwnOperationsCompiled\n.*PASS.*
    after:  run_out_matches=(?s).*Task: [^\n]*task@[0-9]+\nTask: RuntimeOwnOperationsCompiled\n.*PASS.*

Commits: `8789db274b` (the test), `3b9bd727e7` (the name and the respelled line).
~~~~

## [S110] explorations/compile-ladder/rung-compiled-entry-point/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-entry-point/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-entry-point/REPORT.md:11-22, 1509 bytes.

~~~~
## 1. What changed and why

The code generator writes into each executable component's class a `public static void main()`, descriptor `()V`, the springboard that makes the task pool and runs the component's `compute`, which calls `run` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:643-646`, `:707-765`). A program's own top-level `main(): ()` compiles to a second static method of that name and no parameters, `public static FVoid main()`. `MainWrapper.main` found the start by name and parameters alone, `cl.getDeclaredMethod("main")` (`MainWrapper.java:96` at the base), which may return either: on the base, the program's `main` ran in place of `run`, under the one library outside any task, where its `println` died.

Now `MainWrapper.main` takes the class's static `main` with no parameters and a `void` result, the springboard's descriptor `()V`, through a new private method `springboard` (`MainWrapper.java:48-63`, called at `:113`). A compiled Fortress function always returns an object (`FVoid` for `()`), so no program's function has that descriptor. The springboard keeps its name, `CodeGen.generateMainMethod` is untouched, and no class file changes. Commit `f66e759b36`.

`javap -p -cp default_repository/caches-one/bytecode_cache/MainName.jar MainName`, on this code:

    public static void main();
    public void compute();
    public static com.sun.fortress.compiler.runtimeValues.FVoid main();
    public static com.sun.fortress.compiler.runtimeValues.FVoid run();
~~~~

## [S111] explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-compiled-flatten-one-function/REPORT.md:15-96, 8391 bytes, cut at 2500.

~~~~
## 1. What changed and why

The goal: tuple spreading (F-378), a declaration's one parameter of a tuple type passed as its
elements, one JVM parameter each, is decided by one string-level function that both layers call,
and each call line that chose a descriptor's form by flags names the role of its position; no
class file changes. No Fortress program can observe the goal (no behaviour changes), so no test
comes first (P-102 and the curator's rulings of 2026-12-16 for a consolidation); the proof is the
byte oracle across two builds (section 3) and the guard (section 2).

**The new function.** `runtimeSystem/Flatten.java` (125 lines), a run-time class that imports
only `java.util` and its own package (`Naming`, `InstantiationMap`): no class of the checker, none
of `nodes`, so the class loader loads it (document 1, section 2.5, the run-time core's rule).
Its members:

- `Flatten.Role`, one enumerated value per position, each with three properties (descriptor
  form or internal name; a tuple spread or boxed; a special type as its trait's interface):
  `PARAMETERS` (a declaration's parameters: one tuple parameter is its elements), `ELEMENT` (one
  parameter among several, an argument, a tuple's element), `RESULT`, `LOCAL`, `FIELD`,
  `CAST_TARGET` (a class that a cast or an instance test names), `CLASS` (an owner, a type's
  class, a type in a key), `INTERFACE` (an interface position), `METHOD` (an arrow as a
  method's descriptor). Flatten.java:22-58.
- `isTupleName(String)`, `tupleElements(String)`, `spread(String)`: the elements of a boxed
  tuple `Tuple⟦E1,...,En⟧`, and their descriptors concatenated, the spread form.
- `tupleParameter(String desc)`, `spreadParameter(String desc)`: the boxed tuple that is a method
  descriptor's one parameter, and the descriptor with it spread.
- `parameterCount(String desc)`: a descriptor's JVM parameters, oxford brackets skipped.

**The six places and the factory's spread, before and after** (each place one commit, in the
mission's order; base line numbers at 2350a5d511, head at dd28658a3a):

| place | before | after |
|---|---|---|
| 1 NamingCzar (61514bfcc5) | `jvmTypeDesc`'s `forTupleType` spread by `jvmTypeDescs`, its own walk over the elements (NamingCzar.java:1641, :1567-1576); the splice variant boxed each element by its own loop (:1160-1191); `jvmSignatureFor`'s domain through the 2-arg default and each other parameter through `jvmBoxedTypeDesc` (:1068, :1115, :1140); `jvmMethodDesc`, a second visitor (:1723-
~~~~

## [S112] SKEPTIC.md, "The drift check"

`facts-extract.sh 'doc:SKEPTIC.md#The drift check'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 320 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#The drift check                             NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#The drift check -> no such file: SKEPTIC.md

facts-extract: end of par

## [S113] explorations/compile-ladder/rung-checker-function-value-generic-arrow/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-function-value-generic-arrow/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-function-value-generic-arrow/REPORT.md:15-37, 3802 bytes, cut at 2500.

~~~~
## 1. What changed and why

The goal: a call of a generic declaration whose argument is an overloaded function value, at a parameter whose type mentions a static parameter other than as its whole type, is refused where the value's declarations fit it at more than one instance; the order of the value's declarations no longer fixes the call's static arguments. A call that writes them, or whose expected type leaves one instance, compiles as before.

On the base, the value's type is the intersection of its arrows in the order of its declarations (`Functionals.scala:2400-2404` on the base), the subtype check of an intersection against an arrow makes one branch per arrow (`scala_src/types/TypeAnalyzer.scala:145`), and `Formula.slv` solves the `Or` by its first solvable branch (`scala_src/typechecker/Formula.scala:567`). So `app2(hh)` compiled at `T = ZZ32`, and the same call with `hh`'s declarations swapped at `T = String` (R-1491's notes; ChkOrInferA, ChkOrInferB).

The change, all in the call's inference (`scala_src/typechecker/impls/Functionals.scala`):

- `ambiguousInstances` (`:380-443`): one function that makes the decision. Each argument whose type is an intersection of two or more arrow types, at a parameter whose type mentions a static parameter of the declaration other than as its whole type, is taken at one of its arrows at a time; an overloaded value that is an element of a tuple argument at a tuple parameter of its size is taken so too. Each choice of one arrow for each such value is inferred apart, by the caller's own inference; more than one distinct instance (static arguments compared by type equivalence) is the refusal. Past 64 choices, the choices of one argument at a time are tried, the other arguments whole. At a parameter whose whole type is a static parameter, the value fixes it whole (`T` is the intersection), one instance, so the value is not split there.
- `checkApplicableWithInference` (`:353-367`): at the fixed point, the candidate is returned only where `ambiguousInstances` finds at most one instance; otherwise the overloading error `AmbiguousInstanceError`.
- `checkApplicableWithCoercion` (`:583-644`): its selection (the attempts and the narrowest of them) is now `select(types)`, a function of the positions' types, and the candidate it selects is refused in the same way, `select` asked again at each arrow. Without this, the call that the inference by subtyping refuses compiles through the attempt with coercion, which solves the same 
~~~~

## [S114] SKEPTIC.md, "3. The diff, against the section and the decisions"

`facts-extract.sh 'doc:SKEPTIC.md#3. The diff, against the section and the decisions'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 362 bytes, about 300 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#3. The diff, against the section and the decisions NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#3. The diff, against the section and the decisions -> no such f

## [S115] explorations/compile-ladder/rung-checker-getter-beside-method/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-checker-getter-beside-method/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-checker-getter-beside-method/REPORT.md:11-42, 6294 bytes, cut at 2500.

~~~~
## 1. What changed and why

"Getter names may not overlap ordinary method names" (`traits.tex:555`). The disambiguator refused a getter, setter or field beside a dotted method of its name only in one trait or object body (`partitionDecls`). An object that inherits a getter `x` from one trait and a method `x()` from another loaded on both paths, and each path ran one body for both `O.x` and `O.x()`: 1, 1 under walk and 2, 2 compiled for `extends { P, Q }`, the reverse for `extends { Q, P }` (R-1494, R-1513).

The refusal now reaches what a trait, object or object expression inherits (fork X15's site): `ExprDisambiguator.checkAccessorsBesideInherited` (`ExprDisambiguator.scala:1011-1046`), called beside `partitionDecls` and `inheritedMethods` in the three cases (`:163`, `:251`, `:340`), refuses with the same words, 'Getter/setter declarations should not be overloaded with method declarations.', now one constant `accessorBesideMethod` (`:999`) that both refusals use:

- an own field, getter or setter beside a dotted method of its name that the type inherits, reported at the own declaration's name;
- an own dotted method beside a getter or setter of its name that the type inherits, reported at the method's name;
- a getter or setter and a dotted method of one name that the type inherits, neither declared in its body, reported at the declaration's name (an object's name, or the object expression).

What a type inherits is what its supertraits provide, read by `STypesUtil.exprProvidedMembers` (`STypesUtil.scala:2311-2342`), a sibling of `exprInheritedMethods`: each supertrait's own getters, setters and dotted methods, as name, number of parameters and kind, and what its own supertraits provide less each member that an own declaration of its name and number of parameters keeps from being inherited, at each level of the hierarchy (`traits.tex:584-591`). The declaration under check applies the same rule to its own members. An overlap of a body's own declarations stays `partitionDecls`'s. The disambiguator runs on both paths, so walk and the compiled checker refuse the same programs (P-180).

`exprInheritedMethods` and the disambiguator's `inheritedMethods`, which put the inherited dotted methods in scope, are as the base had them: the names that a body sees do not change. 89 lines added and 2 removed in the two Scala files.

### The first reading, and why it was narrowed

The first code state, `0ee660e15b`, read every member of every supertrait, with no member kept
~~~~

## [S116] SKEPTIC.md, "Fixes, corrections and their commits"

`facts-extract.sh 'doc:SKEPTIC.md#Fixes, corrections and their commits'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 341 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#Fixes, corrections and their commits        NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#Fixes, corrections and their commits -> no such file: SKEPTIC.md

fact

## [S117] explorations/compile-ladder/rung-tests-move-other/REPORT.md, "Step 7's three (step 5)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-tests-move-other/REPORT.md#Step 7's three (step 5)'`

explorations/compile-ladder/rung-tests-move-other/REPORT.md:170-205, 3635 bytes, cut at 2500.

~~~~
### Step 7's three (step 5)

**R-1277**, `one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test` (`tests=../tests/FixedWidthOverflowRungB`, `compile`, `compile_err_contains=Ambiguous coercion in call to operator LSHIFT`):

    echo "Expected failure: under the one library the compile of ../tests/FixedWidthOverflowRungB stops, 2 errors, 'Ambiguous coercion in call to operator LSHIFT' at ZZ64 LSHIFT of a numeral (R-1277); reported as an expected failure, OK (15 tests)"
    ... junit.sh s7r1277 ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test
    ProjectFortress/tests/FixedWidthOverflowRungB.fss:48:13-16:
        Ambiguous coercion in call to operator LSHIFT: of the declarations applicable to an argument of type (ZZ64, NaturalNumeral[\2,10,31\]) only by coercion, none is more specific than every other: (ZZ64, ZZ64)->ZZ64; (ZZ, ZZ32)->ZZ.
    File FixedWidthOverflowRungB.fss has 2 errors.
     Saw expected failure
    OK (15 tests)

**R-747**, `one_library_tests/XXXOneLibraryEmptyLoop.test` (`tests=../tests/emptyLoop`, `compile`, `compile_err_contains=ZZ32->()->() is not applicable to any type of the form _->_`):

    echo "Expected failure: under the one library the compile of ../tests/emptyLoop stops, 6 errors, each 'ZZ32->()->() is not applicable to any type of the form _->_' at a for whose body ends in fail (R-747); reported as an expected failure, OK (15 tests)"
    ... junit.sh s7r747 ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/XXXOneLibraryEmptyLoop.test
    ProjectFortress/tests/emptyLoop.fss:31:7-19:
        Could not check method invocation CompactFullRange[\ZZ32\].loop
        - ZZ32->()->() is not applicable to any type of the form _->_.
    File emptyLoop.fss has 6 errors.
     Saw expected failure
    OK (15 tests)

No file appeared beside the walk programs (`git status --short --ignored ProjectFortress/tests` printed nothing).

**R-1482**: the attempt, a plain link test and an `XXX` run test over `../tests/GenericMethodOverloadSetWalk` (the skill's run-time pair):

    echo "Expected failure: the plain link of ../tests/GenericMethodOverloadSetWalk passes under the one library; its XXX run dies with java.lang.ClassCastException at Statics.g(1, \"two\") (R-1482) and is reported as an expected failure, OK (16 tests), if the harness can run a program named in place; if it cannot, 'fortress run ../tests/GenericMethodOverloadSetWalk' prints '
~~~~

## [S118] explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md, "ComparisonTest1 on the one library: the attempts, the form, the verdict"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md#ComparisonTest1 on the one library: the attempts, the form, the verdict'`

explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md:52-79, 4014 bytes, cut at 2500.

~~~~
## ComparisonTest1 on the one library: the attempts, the form, the verdict

1. **Named in place, link and run** (the section's form; `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib-ct1 ProjectFortress/one_library_tests OneLibraryComponents.test ComparisonTest1OneLibrary.test`, 08:55:38 to 08:59:31, the test file `tests=../library_tests/ComparisonTest1`, `link`, `run`, `run_out_WIcontains=PASS`):

        . link ProjectFortress/one_library_tests/../library_tests/ComparisonTest1  OK (time = 8309ms)
        . run ProjectFortress/one_library_tests/../library_tests/ComparisonTest1 (147ms)
        Could not load ...library_tests.ComparisonTest1
        java.lang.ClassNotFoundException: ///library_tests/ComparisonTest1
        Tests run: 16,  Failures: 1,  Errors: 0

   The link passes: the team's 16 `SQCAP`, 32 `LEXICO` and 4 `CONVERSE` asserts check and compile on the one library. The run cannot load a program named by a path: `FileTests.TestTest` runs `bin/fortress run <the tests key's token>` (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:552-555`), and `MainWrapper.main` turns the path's separators into dots (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MainWrapper.java:81-97`, `sepToDot`), a class name that does not exist. So fork X6's fall-back applies.
2. **Moved, link and run** (the same command, 09:00:10 to 09:00:33, the file in `one_library_tests/`, `tests=ComparisonTest1`):

        . link ProjectFortress/one_library_tests/ComparisonTest1  OK (time = 12318ms)
        . run ProjectFortress/one_library_tests/ComparisonTest1 (1152ms)
        FAIL: Assertion failed!
        FortressException: class fortress.FortressLibrary$FailCalled with string FAIL: Assertion failed!
        Tests run: 16,  Failures: 1,  Errors: 0

   Walk stops at the same place: from `ProjectFortress/`, `../bin/fortress library_tests/ComparisonTest1.fss` (09:04:39) prints `FAIL: Assertion failed!` with the context `.../library_tests/ComparisonTest1.fss:28:3-37:`, rc=1. A probe program printing the four comparisons' getters, compiled with `FORTRESS_LIBRARY=one` and under walk, prints the same on both paths:

        asString: Unordered LessThan EqualTo GreaterThan
        asExprString: no expression for Unordered no expression for LessThan no expression for EqualTo no expression for GreaterThan
        asDebugString: a Unordered: Unordered a LessThan: LessThan a EqualTo: EqualTo a GreaterThan: Greater
~~~~

## [S119] explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md, "What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md#What changed and why'`

explorations/compile-ladder/rung-library-sqcap-rename/REPORT.md:9-20, 2569 bytes, cut at 2500.

~~~~
## What changed and why

The curator's P-189: the operator that combines two comparisons axis by axis, spelled `SYMMETRIC_PARTIAL` in the interpreter's library (2007) and `SQCAP` in the compiler's prelude (2011, its rule stated at `CompilerBuiltin.fss:1438-1440`), is `SQCAP` everywhere. Commits on `wip/rung-library-sqcap-rename`, base 2350a5d511:

1. **348130e17c, the rename, with R-1473's expected failure promoted.** `git grep -nw SYMMETRIC_PARTIAL -- . ':!explorations'` printed 42 lines in six files on the base; each is renamed, 45 occurrences on 41 lines of five files plus the promoted test's comment, and the same command now prints nothing. Every value is kept: each line computes what it computed (`git diff --word-diff=porcelain` shows only `-SYMMETRIC_PARTIAL`/`+SQCAP` pairs and the test's two lines). `tests/XXXComparisonSqcapWalk.fss` (no `.test`) became `tests/ComparisonSqcapWalk.fss`, component renamed, its comment stating the rule without the old spelling. The doc comment of the meet in `Library/FortressLibrary.fss:141-144` names no spelling and stays.
2. **ed799fcf8e, the team's test named in place** (`tests=../library_tests/ComparisonTest1`, `link`): the section's form, without its `run` (below). Superseded by step 4.
3. **c57fa04b8e, step 7's list:** `tests/ComparisonSqcapWalk.fss` joins `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library.
4. **bd55efb79b, fork X6's fall-back:** the team's `library_tests/ComparisonTest1.fss` moves unchanged into `one_library_tests/`, `library_tests/Comparison.test` keeps `ComparisonTest2`, and `one_library_tests/ComparisonTest1OneLibrary.test` links it (`tests=ComparisonTest1`, `link`) under the one library.

No Java, Scala or grammar changed; the library's only change is the rename.

**The goal, and what shows it met.** The change makes true: the one library spells the comparisons' meet `SQCAP`, so that `LessThan SQCAP GreaterThan` is `Unordered` on both paths under the one library, and no file outside `explorations/` spells it `SYMMETRIC_PARTIAL`. A program observes the first half: `tests/ComparisonSqcapWalk.fss`, R-1473's expected failure, promoted and seen red on the base and green after, under walk and compiled on the one library; and the team's `ComparisonTest1`, whose 16 `SQCAP` asserts now check and link on the one library. No program observes the second half, a name's absence: `git grep -nw SYMMETRIC_PARTIAL -- . ':!explorations'` printing nothing shows it. As the section says, 
~~~~

## [S120] explorations/compile-ladder/rung-runtime-size-decisions-once/REPORT.md, "3. The two functions as made (a point to report)"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-runtime-size-decisions-once/REPORT.md#3. The two functions as made (a point to report)'`

explorations/compile-ladder/rung-runtime-size-decisions-once/REPORT.md:38-60, 3647 bytes, cut at 2500.

~~~~
## 3. The two functions as made (a point to report)

`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java`:

- `public static String sizeOutOfKind(java.math.BigInteger v, String shown, boolean nat, boolean intKind)`, `:1309-1317`.
- `private static ArrayList<PostfixSize> readPostfix(String[] ts, int end, Map<String, String> sizes)`, `:1406-1427`, with `private static final class PostfixSize` (`:1375-1394`), `isSizeOperator` (`:1365-1367`) and `isSizeComparison` (`:1370-1372`). Private: its two callers are in Naming.

Each caller before and after:

| caller | before (base `2350a5d511`) | after |
|---|---|---|
| `Naming.refusedInstance` (the loader, from `InstantiatingClassloader.readAndExpandGenericThing:475`) | its own fit with `NN32_MAX` (`:1299`, `:1317-1320`) and its own stack walk over each condition (`:1322-1357`) | `sizeOutOfKind` (`:1335-1337`); `readPostfix` for each condition's two sides (`:1339-1353`) |
| `Naming.foldSize` (callers: `InstantiationMap.java:394`, `NamingCzar.java:2127`, and compiled code through `CodeGen.computedSizeReference`'s `INVOKESTATIC`, `CodeGen.java:8055`) | its own stack walk (`:1378-1397`) | `readPostfix` (`:1436-1441`); its signature kept |
| `TypeWellFormedChecker.sizeOutOfRange` (the checker) | its own fit with `nn32Max`, `zz32Min`, `zz32Max` (`:168-170`, `:192-198`) and its own three forms of words (`:179-185`) | `Naming.sizeOutOfKind` (`:181-189`) |
| `TypeWellFormedChecker.sizesReadAsValues` (the checker) | `v.compareTo(zz32Max) > 0 && v.compareTo(nn32Max) <= 0` (`:238`) | a nat kind's fit and not an int kind's, by `Naming.sizeOutOfKind` (`:228-229`) |
| `EvalType.bindGenericParameters`, nat (walk) | `l < 0`: 'Negative nats are unNATural: l' (`:280-283`, the team's line); `l > 4294967295L`: walk's own words (`:284-286`) | `Naming.sizeOutOfKind(..., true, false)` (`:281-284`) |
| `EvalType.bindGenericParameters`, int (walk) | `l < Integer.MIN_VALUE \|\| l > Integer.MAX_VALUE`, walk's own words (`:297-299`) | `Naming.sizeOutOfKind(..., false, true)` (`:295-298`) |
| `EvalType.forIntArg`'s `forIntBase` (walk) | `v.bitLength() > 63`, walk's own "either" words (`:476-478`) | the same limit, `Naming.sizeOutOfKind(v, ..., false, false)`'s words (`:474-478`) |
| `EvalType.forIntArg`'s `forIntBinaryOp`, its overflow (walk) | walk's own "either" words, the operation shown (`:517-519`) | `Naming.sizeOutOfKind(null, errorMsg(n), false, false)` (`:517-520`) |

Deleted: `Naming.NN32_MAX` (`:1299`); `refusedInstance`'s
~~~~

## [S121] SKEPTIC.md, "9. Fixes"

`facts-extract.sh 'doc:SKEPTIC.md#9. Fixes'`

Does not resolve: facts-extract: part 1 of 1. Its 1 part prints 313 bytes, about 200 tokens.
Asked for, and where it is:
  doc:SKEPTIC.md#9. Fixes                                    NOT FOUND: no such file: SKEPTIC.md
Not found (1): doc:SKEPTIC.md#9. Fixes -> no such file: SKEPTIC.md

facts-extract: end of part 1 of 

## [S122] explorations/compile-ladder/rung-library-saturating-operators/REPORT.md, "1. What changed and why"

`facts-extract.sh 'doc:explorations/compile-ladder/rung-library-saturating-operators/REPORT.md#1. What changed and why'`

explorations/compile-ladder/rung-library-saturating-operators/REPORT.md:9-26, 3761 bytes, cut at 2500.

~~~~
## 1. What changed and why

The goal: on both paths and under either library, `BOXPLUS` (⊞), `BOXMINUS` (⊟, binary and prefix), `BOXDOT` (⊡) and `BOXTIMES` (⊠) on `ZZ32`, `ZZ64`, `NN32` and `NN64` stop at the type's bounds, and on `ZZ` are the plain operations, as `Specification/basic/operators/opr-overview.tex:172-176` and `:205-209` and `Specification/basic-lib/basic-integers.tex:427-474` give them; and the dot spellings `DOTPLUS`, `DOTMINUS` and `DOTTIMES` wrap under either library, so that one test means the same under both (P-73, P-38).

Four commits on `wip/rung-library-saturating-operators`, one a step, then the step-7 list's new line (`81ef4ba5e9`, section 9) and this report:

1. `1ef1e81d9e`, the test first: `ProjectFortress/tests/SaturatingOperatorsWalk.fss` (no `.test`, below, decision 2). On each of `ZZ32`, `ZZ64`, `NN32` and `NN64`, each operator at both bounds and inside them, every value asserted by the rule (as `ZZ32` MAX ⊞ 1 is MAX and `NN32` 0 ⊟ 1 is 0); on `ZZ` each operator against the plain one and at a value past 64 bits. 119 asserts.
2. `9e20f09fb9`, the one library: 30 declarations in the apis (25 in `FortressLibrary.fsi`, 5 in `FortressBuiltin.fsi`) and 30 in the components, 25 of them `builtinPrimitive` bindings and 5 `Integral`'s bodiless copies.
   - `Integral`, abstract, beside the wrapping siblings: `Library/FortressLibrary.fsi:478` (prefix `BOXMINUS`), `:482` (`BOXPLUS`), `:485` (`BOXMINUS`), `:490-491` (`BOXDOT`, `BOXTIMES`); the component's bodiless copies `Library/FortressLibrary.fss:771`, `:775`, `:778`, `:783-784`.
   - `ZZ32`: api `Library/FortressLibrary.fsi:625`, `:628`, `:631`, `:636-637`; bindings `Library/FortressLibrary.fss:905-906` `simpleIntArith.intSaturatingNeg`, `:911-912` `intSaturatingAdd`, `:917-918` `intSaturatingSub`, `:927-930` `intSaturatingMul` (both `BOXDOT` and `BOXTIMES`).
   - `ZZ64`: api `:702`, `:705`, `:708`, `:713-714`; bindings `Library/FortressLibrary.fss:1027-1028` `simpleLongArith.longSaturatingNeg`, `:1033-1034` `longSaturatingAdd`, `:1039-1040` `longSaturatingSub`, `:1049-1052` `longSaturatingMul`.
   - `NN64`: api `:551`, `:554`, `:557`, `:562-563`; bindings `Library/FortressLibrary.fss:1145-1146` `simpleUnsignedLongArith.unsignedLongSaturatingNeg`, `:1151-1152` `unsignedLongSaturatingAdd`, `:1157-1158` `unsignedLongSaturatingSub`, `:1167-1170` `unsignedLongSaturatingMul`.
   - `NN32`: api `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:150`, `:153`, `:156`, `:161-162`; 
~~~~

## [S123] explorations/compile-ladder/climb-batch-42/record-landing/diff.md, "Held"

`facts-extract.sh 'doc:explorations/compile-ladder/climb-batch-42/record-landing/diff.md#Held'`

explorations/compile-ladder/climb-batch-42/record-landing/diff.md:52-54, 243 bytes.

~~~~
## Held

- C55, P-197: its opening names P-196 ("openings with a number", `mech-2.md`), so "Today both paths refuse an alias at the index builder (R-18)." and "today both paths refuse `x: ℤ32 = 3`, 'ℤ32 is undefined'", false since A, stay.
~~~~

## [S124] Specification/basic/types-vals-vars.tex, "Type Aliases"

`facts-extract.sh 'doc:Specification/basic/types-vals-vars.tex#Type Aliases'`

Specification/basic/types-vals-vars.tex:708-734, 1234 bytes.

~~~~
\section{Type Aliases}
\seclabel{type-alias}

\begin{Grammar}
\emph{TypeAlias} &::=& \KWD{type} \emph{Id} \option{\emph{StaticParams}}
\EXP{=} \emph{Type} \\
\end{Grammar}

Fortress allows names to serve as aliases for more complex type
instantiations.  A \emph{type alias} begins
with \KWD{type} followed by the name of the alias
type, followed by optional static parameters,
followed by \EXP{=}, followed by the type it stands for.
Parameterized type aliases are allowed but recursively
defined type aliases are not.  Here are some examples:
%type IntList = List[\ZZ64\]
%type BinOp = Float BY Float -> Float
%type SimpleFloat[\nat e, nat s\] = DetailedFloat[\Unity,e,s,false,false,false,false,true\]
\begin{Fortress}
\(\KWD{type} \TYP{IntList} = \TYP{List}\llbracket\mathbb{Z}64\rrbracket\)\\
\(\KWD{type} \TYP{BinOp} = \TYP{Float} \times \TYP{Float} \rightarrow \TYP{Float}\)\\
\(\KWD{type} \TYP{SimpleFloat}\llbracket\KWD{nat} e, \KWD{nat} s\rrbracket = \TYP{DetailedFloat}\llbracket\TYP{Unity},e,s,\VAR{false},\VAR{false},\VAR{false},\VAR{false},\VAR{true}\rrbracket\)
\end{Fortress}

All uses of type aliases are expanded before type checking.
Type aliases do not define new types nor
nominal equivalence relations among types.
~~~~
