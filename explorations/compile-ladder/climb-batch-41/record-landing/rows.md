<!-- The record-landing workflow's evidence of the gap ledger: each row that 76ef521a4..aab44a09c opened, closed, rewrote or noted, with its claim, written by evidence.py. -->

# The rows that the range changed

- rewritten: 202, 640, 661, 986
- noted: 286, 1287, 1462
- closed as FIXED: 290, 291, 470, 522, 609, 1063, 1177, 1202, 1435, 1436, 1441, 1455, 1457, 1458, 1460, 1461, 1463
- opened: 1464, 1465, 1466, 1467, 1468, 1469, 1470, 1471, 1472, 1473, 1474, 1475, 1476

Print a row whole with `facts-extract.sh 'ledger:N'`, from the worktree.

## Row 202, rewritten (claim, notes)

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: a name cannot be **read** through an `Id` gap as the whole template or parenthesised: neither parses as a template
- Claim at the base: a name cannot be **read** through an `Id` gap as the whole template or parenthesised, neither parsing as a template, only as a call argument, so a sub-language's reference must be one grammar alternative per name, a closed name set
- Reproducer: none
- Notes now: siblings: R-1177. As the whole template, `Parameter 'text' to the IdOrOp constructor was null` at `TemplateParser4.pExpression$AssignLeft`. Parenthesised (R-182, its duplicate): `MacroError: Could not parse '( <!@#$%^&*<Id i >*&^%$#@!> ) + 1 '`. Workaround `⍎(v)`, or the name read juxtaposed with a function, as `<[ (sameZZ32 n) ]>` (`one_library_tests/GrammarIdGapReadUse.fss`), so a reference need not be one grammar alternative per name. The paper's Fig. 5 substitutes into any term position. Probe `explorations/apl/v1-probes/q02b_g.fsi`, in the parent of 1ee3b0bc5. full text: history, R-202
- The notes gained: siblings: R-1177. As the whole template, `Parameter 'text' to the IdOrOp constructor was null` at `TemplateParser4.pExpression$AssignLeft`. Parenthesised (R-182, its duplicate): `MacroError: Could not parse '( <!@#$%^&*<Id i >*&^%$#@!> ) + 1 '`. Workaround `⍎(v)`, or the name read juxtaposed with a function, as `<[ (sameZZ32 n) ]>` (`one_library_tests/GrammarIdGapReadUse.fss`), so a reference need not be one grammar alternative per name.; they lost: As the whole template, `Parameter 'text' to the IdOrOp constructor was null` at `TemplateParser4.pExpression$AssignLeft`. Parenthesised (R-182, its duplicate): `MacroError: Could not parse '( <!@#$%^&*<Id i >*&^%$#@!> ) + 1 '`; workaround `⍎(v)`.

## Row 286, noted

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: a **template that writes the host's caret drops its right operand silently**: `<[ (1.0 (l)) ^ (r) ]>` expands to `1.0 (l)` with no diagnostic, so `apl⦇ 10*10 ⦈` is `10.0` and `apl⦇ 2*3 ⦈` is `2.0`
- Reproducer: none
- Notes now: In the template translator; `^` is also the exponent and postfix-operator character (R-133, R-144, R-158). Compiled on the one library it is the same as under walk: `<[ (1.0 (l)) ^ (r) ]>` at `skpow 10 by 2 endp` prints `10.0` on both paths, old code and new, at 23a8cdb106. To reproduce, write the `*` rule at `explorations/apl/mg/AplMgSyntax.fsi:238` so and run `explorations/apl/mg/MicroGptApl.fss`: the causal mask was `-10` instead of `-1E10`, moving every loss from the seventh digit. Workaround: a glue function, `pow` (`explorations/apl/mg/AplMg.fss:40`, `b^e`), as line 238 does. full text: history, R-286
- The notes gained: Compiled on the one library it is the same as under walk: `<[ (1.0 (l)) ^ (r) ]>` at `skpow 10 by 2 endp` prints `10.0` on both paths, old code and new, at 23a8cdb106. To reproduce, write the `*` rule at `explorations/apl/mg/AplMgSyntax.fsi:238` so and run `explorations/apl/mg/MicroGptApl.fss`: the causal mask was `-10` instead of `-1E10`, moving every loss from the seventh digit. Workaround: a glue function, `pow` (`explorations/apl/mg/AplMg.fss:40`, `b^e`), as line 238 does.; they lost: To reproduce, write the `*` rule at `explorations/apl/mg/AplMgSyntax.fsi:238` as `<[ (1.0 (l)) ^ (r) ]>` and run `explorations/apl/mg/MicroGptApl.fss`. The causal mask was `-10` instead of `-1E10`, moving every loss from the seventh digit (step 1 `3.3659665281147144` against the golden `3.365966947584851`). Workaround: a glue function, `pow` (`explorations/apl/mg/AplMg.fss:40`, `b^e`), as line...

## Row 290, closed as FIXED

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: a template's expansion arrives unparenthesized unless the template text writes the parentheses, so under `fortress compile` `println(m⦇ … ⦈)` is …
- Claim at the base: a template's expansion arrives unparenthesized unless the template text writes the parentheses, so under `fortress compile` `println(m⦇ … ⦈)` is `Argument to function must be parenthesized.` for every template that does not wrap itself
- Reproducer: `ProjectFortress/one_library_tests/GrammarWholeTemplateUse.test`
- Notes now: fixed `1c23053c8`; full text: history, R-290
- The notes gained: fixed `1c23053c8`;; they lost: siblings: R-1441. `<[ 42 ]>`, `<[ (a) ]>` and `<[ (a) + (a) ]>` fail; `<[ ((a) + (a)) ]>` compiles; bound to a variable, `x: ZZ32 = m1⦇ ⦈`, an unwrapped one compiles; `println((m1⦇ ⦈))` fails. The checker's error is `scala_src/typechecker/impls/Operators.scala:243` (at c124c6b65), against the grammar api's line 1 (R-213). Walk misses it. Workaround: every template wraps itself. Only behind R-28...

## Row 291, closed as FIXED

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled, a template naming a function of the using component crashes the post-typecheck assertion: the type checker has no rules for template ASTs
- Reproducer: `ProjectFortress/one_library_tests/GrammarApiTemplatesUse.test`
- Notes now: fixed `1c23053c8`; Under the prelude, R-288 stops any grammar first and goes with the prelude.; full text: history, R-291
- The notes gained: fixed `1c23053c8`; Under the prelude, R-288 stops any grammar first and goes with the prelude.;; they lost: `ClassCastException: scala.runtime.BoxedUnit cannot be cast to AbstractNode` from `STypesUtil.scala:2150` (c124c6b65) ← `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java:264` ← `:126` ← `TypeCheckPhase.java:43`: a `<[ … ]>` body still holds `OutAfterTypeChecking` nodes. `scala_src/typechecker/` has no `TemplateGap` or `_SyntaxTransformation` case. No import fixes it. It runs on...

## Row 470, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker does not check a static argument written at a top-level function call against its parameter's bound: it accepts …
- Claim at the base: the compiled checker does not check a static argument written at a top-level function call against its parameter's bound: it accepts `n[\String\]("d")` for `n[\T extends Number\](s: String): T` and `k[\(ZZ32, ZZ32)\]((1, 2))` for `k[\T extends Object\](x: T)`; walk accepts them too
- Reproducer: `ProjectFortress/compiler_tests/XXXStaticArgBoundTopLevelCall.test`
- Notes now: fixed `cd55a3573`; With XXXStaticArgWhereTopLevelCall. A bound naming a parameter the call does not write is R-1465; walk's half is R-1467.; full text: history, R-470
- The notes gained: fixed `cd55a3573`; With XXXStaticArgWhereTopLevelCall. A bound naming a parameter the call does not write is R-1465; walk's half is R-1467.;; they lost: A dotted call checks it (`staticInstantiationForApp`, `scala_src/useful/STypesUtil.scala:729-741`, at d4d454f9d). A top-level call takes `staticInstantiation` (`scala_src/typechecker/impls/Functionals.scala:1774`), which matches kinds only (`STypesUtil.scala:782-801`), so a `where` constraint goes unchecked too. The bound is checked where the argument is inferred and in a type. So `id[\(ZZ32,ZZ...

## Row 522, closed as FIXED

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: under walk, a strided range whose elements all fit raises `IntegerOverflow` at construction when a difference of its bounds leaves `ZZ32`: `MAX:MIN:1` …
- Claim at the base: under walk, a strided range whose elements all fit raises `IntegerOverflow` at construction when a difference of its bounds leaves `ZZ32`: `MAX:MIN:1` (empty), `MIN:MAX:3` and `0:MIN:MIN` (two elements) raise
- Reproducer: `ProjectFortress/tests/StridedSpanWalk.fss`
- Notes now: fixed `47804212c`; full text: history, R-522
- The notes gained: fixed `47804212c`;; they lost: In `Library/RangeInternals.fss` at c124c6b65: `imposeStride` computes `dist = r-l` before it tests the stride's sign (`:1045-1055`, `:1048`); `ScalarRange.check()` computes `(l-r) MOD str` (`:195-202`, `:199`), which `fullScalarRange` (`:1713-1719`) reaches for every stride, 1 included; by reading, `StridedFullScalarRange.size`'s `right.get-left.get` (`:1458-1460`) overflows on a nonempty span...

## Row 609, closed as FIXED

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (library).
- Claim: an implicit strided range `:b:c` used as a subscript is completed by counting back from `b` in steps of `c`, not as `l:b:c`: under walk …
- Claim at the base: an implicit strided range `:b:c` used as a subscript is completed by counting back from `b` in steps of `c`, not as `l:b:c`: under walk `<\|a,b,c,d,e,f\|>[:3:2]` is `<\|b, d\|>` and `"abcdef"[:3:2]` is `bd`
- Reproducer: `ProjectFortress/tests/SubscriptImplicitStridedRange.fss`
- Notes now: fixed `47804212c`; full text: history, R-609
- The notes gained: fixed `47804212c`;; they lost: `RightScalarRange`'s `opr IN` tests `stride DIVIDES (r-n)` and `atMost` builds `r-(n-1)str` up to `r` (`Library/RangeInternals.fss:873-877` at c124c6b65), so `(0#6).narrowToRange(:3:2)` is `[1,3]` where `0:3:2`, the indices 0 and 2, is meant; an array's `[:3:2]` gives its elements 1 and 3. String inherits the completion through `self.bounds.narrowToRange(r0)` in its `opr[r0]` (`Library/Fortress...

## Row 640, rewritten (claim, notes)

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-BOUNDED. Class: implementation gap (runtime).
- Claim: on the compiled path at four threads with the JVM's default 1 MB thread stacks, a 1,000-deep recursion whose operands fork, `one() + countDown(n - one())`, overflowed a worker thread's stack in 8 of 12 runs; at 76ef521a45 it passes 12 of 12, before and after the arm-in-line change
- Claim at the base: on the compiled path at four threads, a 1,000-deep recursion whose operands are forked, `one() + countDown(n - one())`, overflows a worker thread's stack in 8 of 12 runs under the JVM's default 1 MB thread stacks; at one thread, or with `-Xss64m`, 12 of 12 pass
- Reproducer: `ProjectFortress/library_tests/TimingRungT.fss`
- Notes now: The test's run step with `FORTRESS_THREADS=4` and no `JAVA_FLAGS` (`bin/run`'s `-Xmx1536m`): `StackOverflowError` at `TimingRungT.fss:39` via `BaseTask.joinOrRun` and `ForkJoinTask.join`; `add(one(), countDown(n - 1))` met it in 9 of 12 runs at 728c0fde79. At 76ef521a45, 12 of 12 pass, no `StackOverflowError`, on the base (`old-fortress.sh`) and after the arm-in-line change (182e188f7e): it does not reproduce, and that change did not remove it. Workaround: `fastTrack` pins `JAVA_FLAGS` to `-Xmx4g -Xss64m` (`build.xml`, `840368f92`).
- The notes gained: and `ForkJoinTask.join`; `add(one(), countDown(n - 1))` met it in 9 of 12 runs at 728c0fde79. At 76ef521a45, 12 of 12 pass, no `StackOverflowError`, on the base (`old-fortress.sh`) and after the arm-in-line change (182e188f7e): it does not reproduce, and that change did not remove it. Workaround: `fastTrack` pins `JAVA_FLAGS` to `-Xmx4g -Xss64m` (`build.xml`, `840368f92`).; they lost: (`runtimeSystem/BaseTask.java:190`) and `ForkJoinTask.join`. The frames per Fortress call were not measured. Workaround: `fastTrack` pins `JAVA_FLAGS` to `-Xmx4g -Xss64m` (`build.xml`, `840368f92`). `explorations/coordinator/process-engineering/build-efficiency.md` section 6.1. A call's arguments fork as an operator's operands do (`CodeGen.evalArg`), so `add(one(), countDown(n - 1))`, 1,000 dee...

## Row 661, rewritten (claim, notes)

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED. Class: library gap vs spec (library).
- Claim: against the one library a strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator and has no size, so the compiled checker refuses `seq(a:b:c)`, a `for` or a reduction over it, and `\|a:b:c\|`, where walk runs each
- Claim at the base: against the one library a strided range `a:b:c` is declared `Range[\ZZ32\]`, which is no generator, so the compiled checker refuses `seq(a:b:c)` where walk runs it: 'Could not check call to function seq ... not applicable to an argument of type Range[\ZZ32\]'
- Reproducer: none
- Notes now: siblings: R-514. `opr :[\I\](r: Range[\I\], stride:I): Range[\I\]` (`Library/FortressLibrary.fsi:2421` at c124c6b65), under the team's comment that a `FullRange` form "doesn't obey the subtyping rule"; `Range` extends no `Generator` (`:2189`), while walk builds a strided full range, which `RangeInternals` gives `seq`. Measured at `SUFFIX_SUM`, now written over `seq((0 # (\|x\| - 1)).reverse)` (`Library/FortressLibrary.fss:4944`). Step 7 at de505ec51f: 'Could not check call to function seq', 'No such method Range[\ZZ32\].loop.' (`tests/StridedGrainWalk.fss:10`), 'Could not check call to operator \|_\|' (`tests/StridedSpanWalk.fss:10`). Workaround, for stride -1: `seq((0 # n).reverse)`.
- The notes gained: `SUFFIX_SUM`, now written over `seq((0 # (\|x\| - 1)).reverse)` (`Library/FortressLibrary.fss:4944`). Step 7 at de505ec51f: 'Could not check call to function seq', 'No such method Range[\ZZ32\].loop.' (`tests/StridedGrainWalk.fss:10`), 'Could not check call to operator \|_\|' (`tests/StridedSpanWalk.fss:10`).; they lost: `SUFFIX_SUM` (`explorations/compile-ladder/gate/distance-sites.tsv` at f9d3ec826), now written over `seq((0 # (\|x\| - 1)).reverse)` (`Library/FortressLibrary.fss:4944`); `Library/Shuffle.fss:23` writes one outside the distance's units. No program compiles against the one library yet.

## Row 986, rewritten (claim, notes)

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-BOUNDED. Class: design limit (tests).
- Claim: the team demo `Generator2Demo` stops with `IntegerOverflow` on some of its random data: it draws 400 numbers from -5 to 4 and multiplies each prefix and each suffix, so a run whose first or last fifty or so numbers hold no zero overflows; the 52 demos then reach 51 ends
- Claim at the base: the team demo `Generator2Demo` stops with `IntegerOverflow` on some of its random data: it draws 400 numbers from -5 to 4 and multiplies each prefix, so a run whose first fifty or so numbers hold no zero overflows; the 52 demos then reach 51 ends
- Reproducer: none
- Notes now: siblings: R-640. `ProjectFortress/demos/Generator2Demo.fss:62` fills `xit` with `\|\\random(10)-5/\|`, and `:121` takes `PROD` of each prefix (`inits`), then of each suffix (`tails`); the team's arithmetic wrapped, the revival's raises. Seen at a prefix once in four runs on 594da41299, and at a suffix once in three runs on cb726a8a86, after the Array's prefix lines, 'IntegerOverflow' at `Library/FortressLibrary.fss:3797`, `PROD`'s join. A walk program that takes `PROD[\Number\]` of sixty `4`s stops so on the base 9d0147ff9e. By reading, about one run in 100. Workaround: run it again.
- The notes gained: prefix (`inits`), then of each suffix (`tails`); the team's arithmetic wrapped, the revival's raises. Seen at a prefix once in four runs on 594da41299, and at a suffix once in three runs on cb726a8a86, after the Array's prefix lines, 'IntegerOverflow' at `Library/FortressLibrary.fss:3797`, `PROD`'s join. A walk program that takes `PROD[\Number\]` of sixty `4`s stops so on the base 9d0147ff9e. By reading, about one run in 100.; they lost: prefix; the team's arithmetic wrapped, the revival's raises. Seen once in the gather's run of the 52 demos on 594da41299, 'IntegerOverflow' at `Library/FortressLibrary.fss:3634` under 'Applying GGs to Array'; two more runs there and one on the base reached their end. Not the batch's: a walk program that takes `PROD[\Number\]` of a list of sixty `4`s stops with the same error at the same line on...

## Row 1063, closed as FIXED

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: under `FORTRESS_LIBRARY=one`, a program that imports a grammar api whose template binds an `Id` gap as a function's parameter, as `fn i => b` for …
- Claim at the base: under `FORTRESS_LIBRARY=one`, a program that imports a grammar api whose template binds an `Id` gap as a function's parameter, as `fn i => b` for `i:Id`, crashes the compiled checker on the api: 'IllegalArgumentException: Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'
- Reproducer: `ProjectFortress/one_library_tests/GrammarApiTemplatesUse.test`
- Notes now: fixed `1c23053c8`; full text: history, R-1063
- The notes gained: fixed `1c23053c8`; full text: history, R-1063; they lost: siblings: R-288, R-291, R-1202. Its compile, rc=1, at e795b7e487; walk prints PASS. Three of the checker's walks of an api enter its `GrammarDecl`, where the disambiguator stops (`ExprDisambiguator.scala:321`): `TypeWellFormedChecker.walk` and its `parameterTypeSpans` finder (`TypeWellFormedChecker.scala:475`, `:61`) and `assertAfterTypeChecking`'s `outFinder` (`STypesUtil.scala:2374`). The gen...

## Row 1177, closed as FIXED

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: a name cannot be **read** through an `Id` gap juxtaposed, as in `<[ q03ref n ]>`: the template parses, but `Transform.forVarRef` never substitutes a …
- Claim at the base: a name cannot be **read** through an `Id` gap juxtaposed, as in `<[ q03ref n ]>`: the template parses, but `Transform.forVarRef` never substitutes a gap inside a `VarRef`, so a sub-language's reference must be one grammar alternative per name
- Reproducer: `ProjectFortress/one_library_tests/GrammarIdGapReadUse.test`
- Notes now: fixed `1c23053c8`; full text: history, R-1177
- The notes gained: fixed `1c23053c8`; full text: history, R-1177; they lost: siblings: R-202. `Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null`: `Transform.forVarRef` (`Transform.java:122-124`) looks a `VarRef`'s id up in the hygiene environment, never substituting a gap inside it. As a call argument a name reads. The paper's Fig. 5 substitutes into any term position. Probe `explorations/apl/v1-probes/q03_g.fsi`, in the parent of 1ee3b0bc5.

## Row 1202, closed as FIXED

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled, a typed lambda written in a template is `Unbound type: ZZ32`: the type checker has no rules for template ASTs, and a template's type is …
- Claim at the base: compiled, a typed lambda written in a template is `Unbound type: ZZ32`: the type checker has no rules for template ASTs, and a template's type is never disambiguated
- Reproducer: `ProjectFortress/one_library_tests/GrammarApiTemplatesUse.test`
- Notes now: fixed `1c23053c8`; Under the prelude, R-288 stops any grammar first and goes with the prelude.; full text: history, R-1202
- The notes gained: fixed `1c23053c8`; Under the prelude, R-288 stops any grammar first and goes with the prelude.; full text: history, R-1202; they lost: siblings: R-291. `Unbound type` is `TypeWellFormedChecker.scala:252` (c124c6b65), a template's type the disambiguator never entered. `scala_src/typechecker/` has no `TemplateGap` or `_SyntaxTransformation` case. No import fixes it. It runs on walk; R-285 holds under walk only. Probes `explorations/perf-probes/grammar-compile/shim/G_lamp.fsi` and `G_app.fsi`, in the parent of fc89ee7a5. Under FO...

## Row 1287, noted

- Section: 4. Operators and overloading under walk. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: `Library/QuickCheck.fss` imports `List` and `Set` on demand and refers to `singleton`, so its overload set holds `List`'s and `Set`'s `singleton[\E\](e: E)`, two declarations of one signature, which the No Duplicates Rule refuses; walk loads it
- Reproducer: none
- Notes now: siblings: R-1147, R-101, R-1448. QuickCheck's call writes `singleton[\K,V\]`, `Map`'s (`Library/QuickCheck.fss:478`). Walk compares no import that declares a name once (R-1147); with that check (dae037f67) five programs that import QuickCheck stopped at load: 'Overloading of singleton[\E\](e:E):List.List[\E\] ... and singleton[\E\](x:E):Set.Set[\E\] ... fails because their parameter lists have the same types'. Compiled on the one library at 23a8cdb106, `syntax_abstraction_tests/ForUse.fss` is refused, 3 errors at `Library/List.fsi:132` and `Library/Set.fsi:52`, 'For singleton, the return type of ... should be a subtype of ...'. Workaround: `except { singleton }` on the imports.
- The notes gained: R-101, R-1448. QuickCheck's call writes `singleton[\K,V\]`, `Map`'s (`Library/QuickCheck.fss:478`). Walk compares no import that declares a name once (R-1147); with that check (dae037f67) five programs that import QuickCheck stopped at load: 'Overloading of singleton[\E\](e:E):List.List[\E\] ... and singleton[\E\](x:E):Set.Set[\E\] ... fails because their parameter lists have the same types'. Compiled on the one library at 23a8cdb106, `syntax_abstraction_tests/ForUse.fss` is refused, 3 errors at `Library/List.fsi:132` and `Library/Set.fsi:52`, 'For singleton, the return type of ... should be a subtype of ...'. Workaround: `except { singleton }` on the imports.; they lost: R-101. QuickCheck's call writes `singleton[\K,V\]`, `Map`'s (`Library/QuickCheck.fss:478`). Walk compares no import that declares a name once (R-1147); with that check (dae037f67), `ant testSystem` on 9dd37a250 stopped five programs that import QuickCheck at load, tests/QuickCheckTest.fss among them: 'Overloading of singleton[\E\](e:E):List.List[\E\] ... and singleton[\E\](x:E):Set.Set[\E\] ......

## Row 1435, closed as FIXED

- Section: 9. Arrays, vectors and matrices. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled against the one library, the bounds of two matrices of one shape compare unequal, so `m[:] := n` fails, 'Can't assign indexed with bounds …
- Claim at the base: compiled against the one library, the bounds of two matrices of one shape compare unequal, so `m[:] := n` fails, 'Can't assign indexed with bounds ([0,1] BY [0,1]) to differently-sized subarray ([0,1] BY [0,1])'; walk compares them equal and assigns
- Reproducer: `ProjectFortress/one_library_tests/OneLibraryRunMatrixBoundsEquality.test`
- Notes now: fixed `c731a5355`; full text: history, R-1435
- The notes gained: fixed `c731a5355`; full text: history, R-1435; they lost: siblings: R-1457, R-1300, R-481. R-1457 in the library: `CompactFullRange2D` and `CompactFullRange3D` reach `Range2D`'s and `Range3D`'s `=` through a supertrait not their first (`Library/RangeInternals.fss:1420-1421`, `:1456-1457`), and their classes write no dispatch among `=`'s overloads, so `a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`) runs `Range`'s `=`, `false` (`:4344`), at...

## Row 1436, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: compiled, a generic type's generic functional method dies at a call whose own static argument names one of the type's static parameters, 'Unable to …
- Claim at the base: compiled, a generic type's generic functional method dies at a call whose own static argument names one of the type's static parameters, 'Unable to read serialized data for' a template of the calling component: C5's `a v` in `Gpt.step`, `e := c` beside `Blocks`' own `c`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled.test`
- Notes now: fixed `cd55a3573`; full text: history, R-1436
- The notes gained: fixed `cd55a3573`; full text: history, R-1436; they lost: siblings: R-1458, R-1402, R-627. `STypesUtil.isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1193-1204` at f3a61e53ab) instantiates the method's own static params, then the type's lifted ones, so the second substitution captures an own argument named as a lifted param: the overloading is dropped, the call keeps none, and the code generator names `<caller>⚙$<name>⟦<own args>⟧` at th...

## Row 1441, closed as FIXED

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (parser).
- Claim: the compiled checker refuses the APL grammar's binding template, `(fn (a, b) => (r))((e))` as expanded, in the APL program's sized `step` and `adam`: …
- Claim at the base: the compiled checker refuses the APL grammar's binding template, `(fn (a, b) => (r))((e))` as expanded, in the APL program's sized `step` and `adam`: 'Could not determine all parameter types of function expression.' at `AplMgSyntax.fsi:1:2-66`, though the form written in a program checks
- Reproducer: `ProjectFortress/one_library_tests/GrammarParenGapUse.test`
- Notes now: fixed `1c23053c8`; An api read back from the analyzed cache in a later JVM loses the gap's parentheses: R-1468.; full text: history, R-1441
- The notes gained: fixed `1c23053c8`; An api read back from the analyzed cache in a later JVM loses the gap's parentheses: R-1468.; full text: history, R-1441; they lost: siblings: R-1428, R-1063, R-290. The expansion drops the parentheses that the template writes round a gap, so `((e))` arrives unparenthesized and the tight juxtaposition's rule for an applied function expression (`impls/Operators.scala:341-348`) does not fire: `ExprFactory.makeInParentheses` makes a `TemplateGapExpr` unparenthesized (`ExprFactory.java:1978-1981`), and `Transform.forTemplateGapO...

## Row 1455, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: the code generator stops on a generic object whose `extends` clause gives a trait a size computed from the object's own sizes, as `Sized[\p r\]` or …
- Claim at the base: the code generator stops on a generic object whose `extends` clause gives a trait a size computed from the object's own sizes, as `Sized[\p r\]` or `Sized[\p + 2\]`: 'CompilerError: Only emitting RTTI for types right now'; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/ExtendsClauseSizeArithCompiled.test`
- Notes now: fixed `c731a5355`; full text: history, R-1455
- The notes gained: fixed `c731a5355`; full text: history, R-1455; they lost: siblings: R-1361, R-406. Step 7 of climb batch 40b's gate, both libraries: `object Blocks[\nat p, nat r\]() extends Sized[\p r\] end` and `object Padded[\nat p\]() extends Sized[\p + 2\] end` stop `fortress compile` in the RTTI class writer's static arguments (`compiler/codegen/CodeGen.java:7745`, at 8f138278c7), which emit an `IntArg` only as a size parameter of the type or a literal size, not...

## Row 1457, closed as FIXED

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: on the compiled path an object that reaches a trait's more specific overload of an inherited method through a supertrait not its first runs the wider …
- Claim at the base: on the compiled path an object that reaches a trait's more specific overload of an inherited method through a supertrait not its first runs the wider body where a call reaches it at the wider declaration from another component: `pairKind(self, other: Narrow)` loses to `pairKind(self, other: Wide)`
- Reproducer: `ProjectFortress/compiler_tests/OverloadThroughLaterSupertraitGeneric.test`
- Notes now: fixed `c731a5355`; Its plain half by OverloadThroughLaterSupertrait; a generic dotted method narrowed by a subtrait stays, R-1464.; full text: history, R-1457
- The notes gained: fixed `c731a5355`; Its plain half by OverloadThroughLaterSupertrait; a generic dotted method narrowed by a subtrait stays, R-1464.; full text: history, R-1457; they lost: siblings: R-1435, R-1307. A type's class extends its first supertrait's class only (`CodeGen.java:5970`, `:7017` at f3a61e53ab) and writes a dispatch among a method's overloads only for a name it declares itself (`dumpOverloadedMethodChaining`, `:1850-1867`). Functional and dotted methods, either library: the probe's `probes/OverloadLaterPrint.fss` (prelude) and `probes/ExpOrdMain.fss` (one lib...

## Row 1458, closed as FIXED

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (checker).
- Claim: the compiled checker refuses a call of a generic type's generic functional method whose receiver's static argument names one of the method's own …
- Claim at the base: the compiled checker refuses a call of a generic type's generic functional method whose receiver's static argument names one of the method's own static parameters: `glue(a, b)` at `a: Bx[\e,m\]` in `glueAt[\nat e, nat m\]`, for `Bx[\nat p, nat r\]`'s `glue[\nat e\]`; walk runs it
- Reproducer: `ProjectFortress/compiler_tests/GenericFunctionalMethodReceiverArgOwnName.test`
- Notes now: fixed `cd55a3573`; full text: history, R-1458
- The notes gained: fixed `cd55a3573`; full text: history, R-1458; they lost: siblings: R-1436, R-627. '[\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\])', for `glue` and for `a b`, both libraries, at e795b7e487; walk prints PASS. Read in the code, not traced: `inferLiftedStaticParams` (`scala_src/useful/STypesUtil.scala:1103` at f3a61e53ab) puts the receiver's arguments into an arrow that still binds the method's...

## Row 1460, closed as FIXED

- Section: 15. Performance and program shape. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: implementation gap (codegen).
- Claim: compiled, a call of a generic function at a size opened at run time, as `reflect(n)` gives, makes a fresh instance table at each call, so each call …
- Claim at the base: compiled, a call of a generic function at a size opened at run time, as `reflect(n)` gives, makes a fresh instance table at each call, so each call finds its callee's class by `RTHelpers.loadClosureClass`'s miss path: 21 % of C4's compiled step
- Reproducer: none
- Notes now: fixed `c731a5355`; test is the unit-test class compiler/codegen/OpenedSizeTableJUTest, 'Tests run: 2, Failures: 0' on the merged tree by ant testOnly; full text: history, R-1460
- The notes gained: fixed `c731a5355`; test is the unit-test class compiler/codegen/OpenedSizeTableJUTest, 'Tests run: 2, Failures: 0' on the merged tree by ant testOnly; full text: history, R-1460; they lost: `CodeGen.openedSizeCall` emits `NEW BAlongTree` at the call (`CodeGen.java:9795-9797` at f3a61e53ab), where the team's tables are static fields (`:2942-2979`, `:3786-3871`). 40 steps of C4h: 'calls 603852 misses 9628 distinct miss keys 24 distinct trees 9623'; with one static table per call site made at its first run (`naive-costs/a-opened-size-table.patch`), 'misses 24 ... distinct trees 16',...

## Row 1461, closed as FIXED

- Section: 15. Performance and program shape. Status: NEGATIVE-BOUNDED at the base, FIXED. Class: design limit (codegen).
- Claim: compiled, every arm of a parallel group after the first is made a task before `forkIfProfitable` decides, so where nothing forks, always at one …
- Claim at the base: compiled, every arm of a parallel group after the first is made a task before `forkIfProfitable` decides, so where nothing forks, always at one thread, each arm's task is made, run in line and dropped: 10 to 12 % of C4's and C5's step at one thread
- Reproducer: none
- Notes now: fixed `2afa47988`; test is the unit-test class compiler/codegen/ArmInLineJUTest, 'Tests run: 3, Failures: 0' on the merged tree by ant testOnly; full text: history, R-1461
- The notes gained: fixed `2afa47988`; test is the unit-test class compiler/codegen/ArmInLineJUTest, 'Tests run: 3, Failures: 0' on the merged tree by ant testOnly; full text: history, R-1461; they lost: `CodeGen.genParallelExprs` (`CodeGen.java:2544-2597` at f3a61e53ab), `BaseTask.java:26-37`, the team's order: make the task, then ask. Asking first and running the arm in line under a stand-in that takes the task's pedigree at the group's start (`naive-costs/b-arm-in-line.patch`) saves 2.7 ms of C4h's 26.9 and 2.2 of C5h's 20.0 at one thread, nothing at four. Taken at the join, the pedigree's o...

## Row 1462, noted

- Section: 15. Performance and program shape. Status: NEGATIVE-BOUNDED. Class: implementation gap (walk).
- Claim: under walk, every block of a `do … also do … end` group becomes a `TupleTask` (`Evaluator.forDo`), with no `TupleTask.worthSpawning` test, while a tuple's elements and a call's arguments ask it, and the compiled path asks `forkIfProfitable` for each arm
- Reproducer: `explorations/perf-probes/naive-costs/walk-session.sh`
- Notes now: `Evaluator.java:252-295` at f3a61e53ab against `:350-376`; the test came in 426b7f10e0 for tuples only. The test in `forDo` (`naive-costs/c-walk-do-worth-spawning.patch`) leaves walk's quick checks within the rounds' spread at one thread and slower at four in 5 of 6 pairs: the difference is in speed only, and no Fortress program can observe it, since a group's blocks may run in any order. Walk's blocks now take places in the tasks' pedigree, which drandom reads: a fix that runs a block in sequence runs it in the child's place its task would take, as evalExprListParallel's sequential path does (`Evaluator.java:357-371`), or a draw depends on the schedule.
- The notes gained: Walk's blocks now take places in the tasks' pedigree, which drandom reads: a fix that runs a block in sequence runs it in the child's place its task would take, as evalExprListParallel's sequential path does (`Evaluator.java:357-371`), or a draw depends on the schedule.

## Row 1463, closed as FIXED

- Section: 14. Contracts, tests and tools. Status: NEGATIVE-VERIFIED at the base, FIXED. Class: library bug (tests).
- Claim: the full checks of C4 and the APL program are ill-typed under the static rules, which walk does not check: `if s = 0 then g0.assign(fn (i: ZZ32): RR64 …
- Claim at the base: the full checks of C4 and the APL program are ill-typed under the static rules, which walk does not check: `if s = 0 then g0.assign(fn (i: ZZ32): RR64 => g[i]) end`, an `if` without `else` whose clause is not of type `()`
- Reproducer: none
- Notes now: fixed `c731a5355`; C4's full check compiled on the one library, 40 of 40, by explorations/compile-ladder/plan-41/probes/composition/run3.sh with FULL=1 on rung K's tree; the APL program's full check compiled is the coordinator's run after the landing.; full text: history, R-1463
- The notes gained: fixed `c731a5355`; C4's full check compiled on the one library, 40 of 40, by explorations/compile-ladder/plan-41/probes/composition/run3.sh with FULL=1 on rung K's tree; the APL program's full check compiled is the coordinator's run after the landing.; full text: history, R-1463; they lost: At `explorations/run-c4/src/MicroGptFlatCheck.fss:71` and `explorations/apl/mg/MicroGptAplCheck.fss:73`. The compiled checker, `FORTRESS_LIBRARY=one`, on 734c73269f with the four wall fixes of plan 41's probes: 'An 'if' clause without corresponding 'else' has type Array1[\RR64,0,4192\] instead of type ()', so neither full check links; written `if s = 0 then ignore(g0.assign(fn (i: ZZ32): RR64 =...

## Row 1464, opened

- Section: 5. Overloading on the compiled path: checker and dispatch. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: on the compiled path a trait's generic dotted method that a subtrait declares again at a narrower parameter type runs the trait's body where a call reaches an object of the subtrait at the trait's type: `w.kind[\String\](Only, "s")` gives `"wide"` for `w: Wide = Only`
- Reproducer: `ProjectFortress/compiler_tests/XXXGenericMethodNarrowedBySubtrait.test`
- Notes: siblings: R-1457, R-724, R-1389. Prelude, on 76ef521a45 and on b612414ea2, with the subtrait first or later in the object's extends clause, and from the declaring component or another; the later-supertrait dispatch (`CodeGen.laterSupertraitOverloadNames`) leaves out a declaration with static parameters of its own. A call on the object's own type, `Only.kind[\String\](Only, "s")`, runs the narrower one. Walk runs the narrower one. A generic functional method so narrowed stops the compile (R-724). Not traced.

## Row 1465, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (checker).
- Claim: the compiled checker does not check a static argument written at a generic functional method's call against a bound that names its type's static parameter: it accepts `pick[\String\](b, "s")` for `pick[\U extends T\](self, u: U)` of `object Bx[\T extends Object\]`, `b: Bx[\ZZ32\]`; walk runs it
- Reproducer: none
- Notes: siblings: R-470. The written arguments' check (`unmetStaticArgBound`, `scala_src/useful/STypesUtil.scala`, at 8d32d70a88) leaves a bound that names a parameter the call writes no argument for, here the lifted `T`, since `inferLiftedStaticParams` fixes it afterwards, and nothing reads the bound then. A program of that object whose `run()` is `println(pick[\String\](Bx[\ZZ32\](3), "s"))` compiles against the prelude at f4be6a26b6, rc=0, and its run prints 's'; walk prints 's'. Not traced: where a check after the lifted inference belongs.

## Row 1466, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: the one library's `Set` writes static arguments that break their bounds: `singleton[\E\]`'s `NodeSet[\E\](x,e,e)` for `NodeSet[\E extends StandardTotalOrder[\E\]\]`, `E` unbounded, and `fromCopiedArray`'s `quicksort[\T\](a)` for `quicksort[\T extends StandardTotalOrder[\T\]\]`, `T extends E`
- Reproducer: none
- Notes: From `Library/`, `FORTRESS_LIBRARY=one bin/fortress typecheck Set.fss` at 8d32d70a88: 'Set.fss:73:5-74:1: Ill-formed call of NodeSet: The static argument E does not satisfy the corresponding bound StandardTotalOrder[\E\].', 'Set.fss:86:5-20: Could not check call to function quicksort', 'File Set.fss has 8 errors.'; the base, 76ef521a45, also gave 8, two at :72 naming `NodeSet[\E\]` and `EmptySet[\E\]` ill-formed, and accepted :86. The api's `singleton[\E\]` and `trait Set[\E\]` (`Library/Set.fsi:52`, `:24`) are unbounded, the component's `Set` bounded. No program compiles `Set` today.

## Row 1467, opened

- Section: 2. Types: generics, static parameters, inference and coercion. Status: NEGATIVE-VERIFIED. Class: implementation gap (walk).
- Claim: under walk, a top-level call that writes a static argument outside the bound of the generic function's one declaration runs it: `g[\Boolean\](true)` for `g[\T extends String\](x: T): T` gives `true`, where walk refuses the dotted form, 'a bound is not met', and the compiled checker refuses it
- Reproducer: `ProjectFortress/tests/XXXStaticArgBoundTopLevelWalk.fss`
- Notes: siblings: R-470. Walk reads the bounds of a written argument at a top-level call only between instances of equal domain (`OverloadedFunction.Factory.make`, `boundsHold`). Its test is green while walk loads and runs it ('loaded and ran, not refused at load'), and was red with the call made the dotted `Q.n[\Boolean\](true)`: 'No matches for instantiation of method n[\T extends FortressLibrary.String\](x:T):T ... a bound is not met'.

## Row 1468, opened

- Section: 13. Syntax extension: grammars, templates and sub-languages. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: a grammar api's entry in the analyzed cache keeps no template gap's info, so a gap that the template writes in parentheses arrives unparenthesized where a later JVM reads the api back: a second program of R-1441's form is refused, 'Could not determine all parameter types of function expression.'
- Reproducer: none
- Notes: siblings: R-1441, R-290. `NodeReflection.getPrintableFields` gives a `TemplateGap` only its declared fields (`nodes_util/NodeReflection.java:224-238`), so the printer writes no `_info` and the reader gives the gap `makeExprInfo(span)`, unparenthesized (`:106-120`), at 23a8cdb106. Two copies of `one_library_tests/GrammarParenGapUse.fss`, compiled one after the other with `FORTRESS_LIBRARY=one bin/fortress compile` in one caches folder: the first rc=0, the second 'GrammarParenGap.fsi:1:2-66: Could not determine all parameter types of function expression.' rc=255. One JVM compiles both: no gated test shows it. A gap's `_info` added to its printed fields compiles both (rung A's REPORT).

## Row 1469, opened

- Section: 11. Parallelism, exceptions and control flow. Status: CONTESTED. Class: implementation gap (walk).
- Claim: `drandomZZ32`'s draws differ between the paths: the team's tree of draws, `draws(12)` of `DrandomScheduleFreeCompiled`, sums to 4093851 under walk and 4114035 compiled, each the same at every schedule, since each path numbers tasks by its own fork tree
- Reproducer: `DrandomScheduleFreeWalk`
- Notes: Walk numbers a child at each block of a `do … also do` and each element of a list of two or more, forked or not (`interpreter/evaluator/Evaluator.java:355-371`, `tasks/BaseTask.java:77`, at 873cef6244); compiled, a group's first arm stays in its parent and arguments fork only where `ParallelismAnalyzer` marks them. `tests/DrandomRangeWalk`'s sum: 489792 walk, 502372 compiled. It turns on which tree places a draw: the text's implicit threads, every element and argument one, or each path's forks; the text defines no draw, the paths' duty to agree names no tree, and the overloading rules (`source-code.tex`, "Import Statements") do not reach it. Repair: the curator's.

## Row 1470, opened

- Section: 1. Syntax: lexing, expressions and declarations. Status: NEGATIVE-VERIFIED. Class: implementation gap (parser).
- Claim: a static parameter named `Self` cannot take a bound, on either path: `leftOf[\Self extends Number\](x: Self, y: Self): Self` is a `Syntax Error` at the parse, since the parser keeps `Self` for a self-type parameter that takes no bound, though the specification's reserved words do not hold `Self`
- Reproducer: `XXXStaticParameterNamedSelf`
- Notes: siblings: R-8. The parser lists `Self` among its keywords (`parser/Keyword.rats:28`, `:130`) and parses it only as a type (`parser/Type.rats:203-204`, `:499-501`) or a static parameter without a bound, `(Variance w)? SelfTypeId` (`parser/NoNewlineHeader.rats:343-347`), at 4c73033bb1; the specification's list, built from `SpecData/tables/fortress-keywords`, has no `Self`, and neither the text nor the type papers name a self type `Self`. So the team's `compiler_tests/Compiled17ee.fss:21`, `trait Equality[\Self extends Equality[\Self\]\]`, is a 'Syntax Error' at 21:22, which no `.test` runs. Open: whether a self type `Self` joins the language.

## Row 1471, opened

- Section: 11. Parallelism, exceptions and control flow. Status: NEGATIVE-VERIFIED. Class: implementation gap (runtime).
- Claim: a draw of `drandom` or `drandomZZ32` inside an `atomic` block that a conflict makes run again draws again, so its value, and on the compiled path every later draw of its task, depends on the schedule, on both paths
- Reproducer: none
- Notes: An abandoned evaluation's effects are discarded (the section), and a draw depends on its task's place, not on the schedule (P-187); the draw advances the dot product outside the transaction (`runtimeSystem/BaseTask.java:108-111`, walk's `interpreter/evaluator/tasks/BaseTask.java:61-64`, at 6cc4619103). `for i <- 0#4000 do atomic do acc := acc + drandomZZ32(1000) end end`: walk 1980748 at `FORTRESS_THREADS=1`, 1983783, 1980139, 1979103 at 4; compiled, one library, 1981790 at 1, 1996417, 1973448, 1993774 at 4. No gated test fails reliably, since only contention shows it. Workaround: draw before the block.

## Row 1472, opened

- Section: 12. The compiled path: constructs, crashes and the switch-over. Status: NEGATIVE-VERIFIED. Class: implementation gap (codegen).
- Claim: compiled against the one library, `CMP` of a bounded range and a left range dies at run time, `NoSuchMethodError: ... Union$RTTIc.factory(RTTI, RTTI, RTTI)`, in `LeftScalarRange`'s `FORWARD_CMP`: `(0#3) CMP (1:)` and `(2:) CMP (0#5)`; walk answers `Unordered` for each
- Reproducer: `ProjectFortress/one_library_tests/XXXOneLibraryRunRangeAgainstLeftRange.test`
- Notes: siblings: R-512. The binding `if otherLeft <- other.left then typecase ... end` of `LeftScalarRange.FORWARD_CMP` (`Library/RangeInternals.fss:717-730`, at 6cc4619103) answers one of three comparison objects, and the arrow class of its closure calls `Union$RTTIc.factory` with three RTTIs, which no method of that class takes. The old code at 76ef521a45 dies the same way, so the rename at `Library/FortressLibrary.fss:4456`, which `(0#3) CMP (1:)` passes through, neither causes nor repairs it; it is the wall that keeps `tests/RangeTest.fss` off the compiled list.

## Row 1473, opened

- Section: 7. Numerals, floats and comparisons. Status: NEGATIVE-VERIFIED. Class: implementation gap (library).
- Claim: the one library names the product order's meet of two comparisons only `SYMMETRIC_PARTIAL`, not the team's later `SQCAP`, so `LessThan SQCAP GreaterThan` finds no declaration on either path and the team's `library_tests/ComparisonTest1` does not compile on it
- Reproducer: `XXXComparisonSqcapWalk`
- Notes: The prelude declares `SQCAP` on `Comparison` and its objects and states its rule, the product order (`LibraryBuiltin/CompilerBuiltin.fss:1438-1440`, `:1459-1460`; Steele, 2011); the one library's `SYMMETRIC_PARTIAL` (`Library/FortressLibrary.fss:145-146`, `:192-193`, `:203-204`, `:218`; 2007) is that operation, body for body. `ComparisonTest1` with `FORTRESS_LIBRARY=one` at 080ccf9dd6: 16 errors, 'Could not check call to operator SQCAP', the first at :72:10; walk: 'Failed to find any matching overload, args = (LessThan,LessThan)'. Its form is decided: `SYMMETRIC_PARTIAL` renamed `SQCAP` everywhere, the curator's answer to fork P0, after the rung; the rename is the batch after's.

## Row 1474, opened

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED. Class: library bug (library).
- Claim: under walk, a strided range whose elements fit in `ZZ32`, which R-522's fix builds, raises `IntegerOverflow` in `IN`, `indexOf`, `opr[]` and `indices` where an element's distance from the left end leaves `ZZ32`, and in a parallel `SUM` or `for` where its stride is `MIN`
- Reproducer: `ProjectFortress/tests/XXXStridedRangeWideMembersWalk.fss`
- Notes: siblings: R-522. In `Library/RangeInternals.fss` at 6afc21e972, `StridedFullScalarRange`: `opr IN` tests `stride DIVIDES (n-l)` (`:1553`), `indexOf` takes `(n - self.left.get) DIV self.stride` (`:1555`), `opr[]` `i self.stride + self.left.get` (`:1549`), `indices` and `indexValuePairs` `(i-self.left.get) DIV self.stride` (`:1542`, `:1544`); `StridedFullParScalarRange.generate` and `.loop` take `str' = -str` (`:1593`, `:1642`) before any split. So `2^30 IN MIN:MAX:2^30`, `MAX IN MIN:MAX:3`, `(MIN:MAX:2^30)[3]` and a parallel `SUM` over `0:MIN:MIN` raise; size, `seq` and `MIN IN 0:MIN:MIN` answer. Workaround: iterate with `seq`.

## Row 1475, opened

- Section: 15. Performance and program shape. Status: NEGATIVE-BOUNDED. Class: design limit (codegen).
- Claim: compiled, a later arm of a parallel group nested inside another later arm is compiled again, with a new task class, for each copy of the enclosing arm: at nesting depth d, 2^d copies and 2^(d-1) task classes; at one thread the task trace names the copy's class
- Reproducer: none
- Notes: `CodeGen.genParallelExprs` compiles a later arm in its task class (`delegate`, `CodeGen.java:2644`) and in line (`runArmInLine`, `:2542`); the enclosing arm's second copy compiles the nested group again, and `delegate` names a new task class each time, at 182e188f7e. A later arm holding `do c := n + 2 also do printTaskTrace(); d := n + 3 end`: the jar holds `$task0` to `$task2` (base: `$task0`, `$task1`) and four copies of the inner arm (base: one); at `FORTRESS_THREADS=1` the trace prints `Task: P$task2` where the base prints `P$task1`. Numeral places stay one (`CodeGen.placeOf`). Not tried: one task class for each arm node.

## Row 1476, opened

- Section: 8. Generators, reductions and ranges. Status: NEGATIVE-VERIFIED. Class: library bug (tests).
- Claim: `tests/RangePrototype.fss` is ill-typed under the static rules, which walk does not check: its `firstMeetingPointAbove` declares `Maybe[\ZZ32\]`, returns a `ZZ32` and is passed where `ZZ32` is expected, and it lists left ranges at `Range2D`, so the compiled checker refuses it
- Reproducer: `ProjectFortress/tests/RangePrototype.fss`
- Notes: A team test; walk runs it to its end. Step 7 at de505ec51f, one library, 11 errors: 'Could not check call to function trimRight - (ZZ32, ZZ32)->ZZ32 is not applicable to an argument of type (Maybe[\ZZ32\], ZZ32).' (:98, and eight such calls of `trimRight`, `trimLeft`, `leftScalarRange` and `rightScalarRange` at :104 to :146), 'Function body has type OR(RangeInternals.ScalarRange,()), but declared return type is RangeInternals.ScalarRange.' (:156), and `<\|_\|>` at `Range2D` 'not applicable to an argument of type (LeftRange[\(ZZ32, ZZ32)\], LeftRange[\(ZZ32, ZZ32)\])' (:261). No error at `firstMeetingPointAbove`'s body (:67-81), not traced. Fix: respell the test at its static types.
