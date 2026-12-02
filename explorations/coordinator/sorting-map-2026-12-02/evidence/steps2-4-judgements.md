<!-- The judgements of steps 2 to 4 of the sorting map's refresh of 2026-12-02: each claim of the kinds detail, history and plan, each defect on another subject that the map of 2026-11-24 left in its entry, and each claim of a part that it split off, in the 254 entries that step 1 did not read again, with its role and its fate under the re-sort's rules of 2026-12-01; written at base 274357bd3 from the claims files of 2026-11-24, without reading the entries again. -->

# Claims judged again in steps 2 to 4

Step 2. On 2026-11-24 the map put every claim of the kinds detail, history and plan "out", to the history or to the report. The rules of 2026-12-01 send nothing to a report and keep a sentence that is a condition, a mechanism a worker needs, what the claim means for the work, or its evidence. So each claim of those kinds was judged from its sentence in the claims file: its role, and whether it stays (or goes with its merge or part) or is cut.

Step 3. The map of 2026-11-24 left in its entry a defect whose subject is another entry's, unless it went with a part. Under the rules its bare verdict stays only where it limits the entry's own claim (a condition); otherwise it moves, as a pointer, to the owner of its subject. Each such defect was judged from its sentence.

Step 4. The map of 2026-11-24 split off, as a part, every property and choice claim that an entry makes on another subject. Under the rules a sentence that does two jobs goes with the claim it serves. So each claim of those parts was judged from its sentence and the entry's own claims: does it serve the entry's claim (it stays, or goes with the entry's merge), or is it a claim of its own (it moves, as the map said)?

A claim that moves goes to another subject's entry. The sentence is the claims file's, its row citations put in the `R-N` form.

| step | entry | claim | kind | role | fate | sentence | note |
|---|---|---|---|---|---|---|---|
| 2 | F-9 | c3 | detail | mechanism | stays | `Shell.java` calls `useCompilerLibraries()` for the command, which follows the selection (F-381). |  |
| 3 | F-9 | c6 | defect | claim | move F-7 | Walk cannot run the checker as it stands: type checking and the Scala checker are off, and the Java checker is gone (`StaticChecker.java:228-229`). | walk's running of the checker is F-7's subject, with c7 |
| 3 | F-9 | c7 | defect | condition | move F-7 | Walk has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833). | with c6 |
| 2 | F-11 | c4 | detail | evidence | stays | In Java models of three kernels, boxed elements cost 6.3x, 6.5x and 2.6x over `double[]`. |  |
| 2 | F-12 | c1 | detail | claim | stays | `bench1t` ran in 0.74 s compiled, median of three loop-only runs at one thread, in one session. |  |
| 2 | F-12 | c2 | detail | condition | stays | `bench1t` is a 20-million-iteration `seq` loop on a `var acc: RR64`. |  |
| 4 | F-12 | c6 | property | mechanism | stays | A mutable local is a volatile cell whose read and write each call `BaseTask.inATransaction` first. | why the loop pays a check per element |
| 2 | F-12 | c7 | detail | mechanism | stays | The report counts four allocations per iteration, an interface call to the native wrapper and casts. |  |
| 2 | F-17 | c2 | history | requirement | stays | Running the same commands again, one at a time, made the jars. |  |
| 4 | F-18 | c3 | property | mechanism | stays | A size is part of the made class's name, as in `pNatMeth$Box⟦3⟧`, and inside the class its descriptor is `RTTIsize.of("<n>")` (F-129). | how the made class is named |
| 2 | F-18 | c4 | detail | mechanism | stays | A field of type `T` becomes `LFRR64;` in `Box⟦FRR64⟧`. |  |
| 4 | F-18 | c5 | property | evidence | stays | `Unbox.java` holds the team's plan of what to unbox, and says nothing of the loader. | the team's plan, evidence of its intent |
| 4 | F-18 | c6 | property | evidence | stays | The loader has an empty "expando" stub (`InstantiatingClassloader.java:168-172`). |  |
| 2 | F-18 | c7 | plan | history | cut | A loader that stamps a `double[]` field, way A4 of array decision A (P-85), does not exist and is unmeasured. | plan: P-85 holds the open array decision |
| 4 | F-18 | c8 | property | condition | stays | Walk instantiates generics in its evaluator, not by classes. | limits the claim to the compiled path |
| 4 | F-20 | c1 | property | claim | stays | Sizes are values at run time; they check shapes. | the opening's claim |
| 4 | F-20 | c2 | property | condition | stays | No optimization uses them (F-40). |  |
| 2 | F-20 | c7 | detail | evidence | stays | Source: `trait-parameters.tex:96`. |  |
| 4 | F-21 | c4 | property | requirement | stays | Today's specification refuses the form by instantiation exclusion and marks it "Not allowed" (F-167). | why the form is not built |
| 2 | F-21 | c5 | plan | requirement | stays | P-90 calls the bare `Nothing` future work that waits for such `where` clauses. | a pointer to P-90, not a plan of the entry |
| 2 | F-22 | c4 | detail | mechanism | cut | `Linker.whoIsImplementingMyAPI` looks this way, so `fortress link` and walk print "Could not find an implementation". | R-320's cause and message, to the row |
| 2 | F-22 | c7 | plan | history | cut | The report names two repairs, neither built: a source-path search, or api-named forwarders. | the repairs are R-320's |
| 2 | F-23 | c2 | detail | mechanism | stays | `createSpan` trims back over spaces only; a declaration ending in `end` is unaffected. |  |
| 2 | F-24 | c2 | history | evidence | stays | `ZZ32.overflow()` does so for `IntegerOverflow` (F-132; R-347 fixed). |  |
| 4 | F-24 | c4 | property | requirement | stays | So `DIV`, `REM`, `MOD` by zero on five integer types raise `DivisionByZero` (F-299, F-306, F-308, F-312). | what the raise means at a zero divisor, with its pointers |
| 2 | F-25 | c2 | history | requirement | stays | Without the lock two threads could race and the run died with a `NullPointerException` (R-417, fixed). | why the lock stays |
| 2 | F-25 | c4 | history | history | cut | It failed 5 of 5 before the lock and passed 5 of 5 after, at four threads. |  |
| 4 | F-25 | c5 | property | evidence | stays | It is one of the gate's atomic runs at four threads. | the gate runs it |
| 2 | F-28 | c2 | history | mechanism | stays | `MakeInferenceSpecific` treats `Any` as a trait type (R-157, fixed). |  |
| 4 | F-29 | c3 | property | condition | stays | An extender is allowed in three cases (below a listed type; a trait whose own clause lists allowed types; a generic trait whose extenders lie below a listed type). | what the load check allows |
| 2 | F-29 | c7 | plan | history | cut | Their repairs come first and are the curator's. | plan |
| 2 | F-269 | c3 | history | history | cut | It refused C4's former `MAX` pair, which C4 dropped for F-119's scalar extension. |  |
| 2 | F-269 | c4 | detail | evidence | cut | It refuses the `Matrix`-specialised `×` of `elemwise_nat_probe.fss` (F-155). | F-155 holds it |
| 2 | F-291 | c4 | detail | evidence | stays | Measured once over these shapes; the loader made the same classes and the jars read the same under `javap`. |  |
| 2 | F-291 | c6 | history | condition | stays | A generic dotted method with one tuple-typed parameter runs (R-832, fixed since). | a present property; drop the fixed row |
| 2 | F-291 | c7 | plan | evidence | stays | Not run: several shapes (the one library's own instantiations, longer and nested tuples, ...). | what was not run, the limit of the evidence |
| 3 | F-291 | c8 | defect | condition | stays | With `extends Object` written they are refused or pass unchecked (R-470). |  |
| 2 | F-291 | c10 | detail | evidence | stays | No gated test. |  |
| 2 | F-302 | c1 | detail | claim | stays | In those loops C2 inlined down to depth 12, against 16 by default. | the opening's claim |
| 2 | F-302 | c3 | detail | mechanism | stays | At `MaxInlineLevel=15` a frame at depth d inlines when d is at most 16. |  |
| 2 | F-302 | c4 | history | evidence | stays | With numbers as traits, `+` reached `Object.<init>` at depth 12, a top-level binding at 10. | the configuration the depth was measured in |
| 2 | F-302 | c5 | detail | evidence | stays | With the limit at 8, a loop of two nested helper calls rose from 33 to 96 bytes per iteration. |  |
| 2 | F-302 | c9 | plan | evidence | stays | The value-object form's depth is not measured; observed once. |  |
| 2 | F-348 | c7 | detail | claim | stays | It adds about 40 ms to start: 249 to 313 ms against 214 to 263, five runs twice. | the measured cost of the claim |
| 2 | F-348 | c8 | history | history | cut | Measured on rung N's code, landed as `f36a651243`. |  |
| 4 | F-351 | c6 | property | mechanism | stays | The exception-table entry of a block or `try` follows its body, so a nested one is taken first. | the handler order that a restart relies on |
| 2 | F-351 | c8 | detail | mechanism | stays | Source lines in `Transaction.java`, `BaseTask.java`, `CodeGen.java`. | the files are the route; the lines are the writer's to drop |
| 2 | F-355 | c2 | detail | claim | stays | One step at batch 1 takes about 0.10 ms without Adam, 0.113 ms with it. | the opening's claim |
| 2 | F-355 | c4 | detail | evidence | stays | Measured once on a shared 4-CPU machine with JDK 25: fork medians, cold-process times. |  |
| 2 | F-355 | c6 | detail | claim | stays | In one session, a step took 0.20 ms in NumPy, 13 ms under dzaima/APL, 132 ms in pure Python. |  |
| 2 | F-355 | c9 | detail | evidence | stays | No test checks the timings; commands `run.sh` and `run.sh bench`. |  |
| 2 | F-357 | c2 | detail | mechanism | stays | It accumulates digits in a double and scales once. |  |
| 2 | F-357 | c5 | detail | evidence | stays | Shown on the Java port by `run.sh parse`; no Fortress run. |  |
| 2 | F-358 | c3 | detail | claim | stays | The loop's shape and its 1.4 s, 39.8 s, 0.8 s, 36 s, 7.5 ms, 4.4 ms times. | the opening's numbers |
| 2 | F-395 | c2 | detail | mechanism | stays | `BuildNativeEnvironment` and `BuildEnvironments` apply the constructors of eleven named objects in the first pass, before any top-level variable is initialised. |  |
| 2 | F-32 | c3 | history | history | cut | At `a1f8c4b8b` the 449 bindings split 154 / 59 / 158 / 78 by how much work each needed to reach a helper, 23 of the 59 under a prelude name for another helper (R-348). |  |
| 2 | F-32 | c4 | history | history | cut | 29 of the 449 were `IntLiteral`'s and left with it. |  |
| 2 | F-32 | c7 | detail | condition | stays | Of the 42 with no compiled analogue: `NativeArray`'s 7, `Thread`'s 4, `abort`, `printTaskTrace` name helpers, `getProgramArgsPrim` is deleted, `Reflect`'s 28 name glue classes. | which 28 still name glue classes |
| 2 | F-34 | c2 | detail | evidence | stays | The measure counted 0 refused and 754 emitted on `f3439cf7ce` without its patch, as on `285efad802` with it. |  |
| 4 | F-34 | c4 | property | condition | stays | The measure's script skips dispatch methods and so does not reach `String`'s two calls with a type assumption; `String`'s real compile ends clean and both call the `(String, String)` body. | the measure's limit |
| 2 | F-34 | c5 | detail | condition | stays | A declaration counts at its first wall. |  |
| 2 | F-34 | c7 | detail | evidence | stays | Measured once on each code; the command and that its patch no longer applies whole. |  |
| 4 | F-36 | c3 | property | mechanism | stays | A size symbol stays in the mangled name and needs no descriptor; only a literal size reaches the class loader, which takes its descriptor from `RTTIsize.of`. |  |
| 3 | F-37 | c3 | defect | claim | move F-382 | A `typecase` that is a whole function body with clauses that need a coercion fails in code generation (R-340). | a typecase defect of the code generator, not a limit of the sized typecase |
| 4 | F-38 | c2 | property | condition | stays | The checker's return-type rule compares the arms' own sizes (R-410). |  |
| 2 | F-40 | c1 | history | history | cut | On 2026-09-24, two size designs that were not built cost a few kilobytes at load and nothing in a hot loop. |  |
| 2 | F-40 | c3 | detail | history | cut | A loop bounded by the size constant was not faster than one bounded by the storage's length. | a design not built |
| 2 | F-40 | c4 | detail | history | cut | The loop cost about 31 ns per element, to a transaction check per local, boxing and a call per read. | a design not built |
| 2 | F-40 | c6 | detail | claim | move F-129 | A call dispatched on a size cost about 4 to 20 ns more than a resolved one. | the built dispatcher's cost, goes with the merge |
| 2 | F-40 | c7 | detail | claim | move F-129 | The built dispatcher's lookup of a literal size's descriptor measured 0.9 ns (2.6 ns on an earlier build). | the built dispatcher's cost, goes with the merge |
| 2 | F-41 | c2 | detail | evidence | stays | In `NatRtDot`, sizes 3 and 4 reach the catch-all, statically and dispatched, in both orders; walk printed the same. |  |
| 4 | F-41 | c3 | property | condition | stays | A static mismatch compiles with no error: the checker gives it the catch-all's signature. |  |
| 2 | F-41 | c5 | plan | evidence | stays | The library's `DOT` was not run compiled; by reading, the matrix product takes the same check. |  |
| 2 | F-46 | c2 | plan | requirement | stays | Going back to a nested tower under route C needs work beyond the checker. | what the route not built would need |
| 2 | F-46 | c3 | history | evidence | stays | Built as a shadow checker on 2026-09-24, route C refused 25 pairs at 21 of the nested tower's declarations. |  |
| 2 | F-46 | c4 | plan | requirement | stays | Completing the tower needs seven more declarations and the identification of `Integral[\ZZ32\]` with `ZZ32`. |  |
| 2 | F-46 | c6 | plan | requirement | stays | Leaving route A needs the tower nested again, the call-site fix in every dispatcher, a method per middle level in the code generator, walk's acceptance without overflow, and a way past the overflow. |  |
| 2 | F-48 | c6 | detail | evidence | stays | The code is `TypeAnalyzer.scala:548-555`, "Todo: Handle bool args". | the team's own TODO, evidence of its intent |
| 4 | F-49 | c2 | property | condition | stays | The checker refuses such a pair under the bound `Any`. | limits the claim to walk |
| 4 | F-51 | c2 | property | requirement | move F-73 | So under walk the library's array-scalar and matrix-scalar operators take a `ZZ32` scalar with `RR64` elements. | goes with the merge |
| 4 | F-52 | c2 | property | evidence | stays | The checker refuses `conditionalExtension.fss`'s declaration as a cyclic type hierarchy. |  |
| 4 | F-52 | c3 | property | condition | stays | Walk runs that test only because nothing instantiates the trait; a probe that does fails. |  |
| 2 | F-52 | c4 | history | evidence | stays | Measured by probes that `84aef6a4f` removed. |  |
| 2 | F-56 | c2 | detail | requirement | move F-87 | Only desugarings reach the `fnApp = true` path of `Operators.scala:88-90`, so an edit of that path alone changes nothing for `f(x)`. |  |
| 4 | F-57 | c2 | property | requirement | move F-342 | In generic code only `x.zero`, `x.one` and the witness `typecase` give a `T` on both paths (P-78). | goes with the merge |
| 2 | F-58 | c1 | detail | claim | stays | On `c0c35b4f9e`, C4 has 42 distinct checker error sites of its own (31, 3, 8, 0 by file), each a floor. | the opening's count |
| 2 | F-58 | c2 | detail | condition | stays | 23 of them are the index bound that the helpers do not write (P-156). |  |
| 2 | F-58 | c3 | history | evidence | stays | The model's four later diffs add and remove no site. |  |
| 2 | F-58 | c4 | detail | evidence | cut | `MicroGptFlat`'s 8 are at the lines listed. | line numbers |
| 2 | F-58 | c5 | detail | condition | stays | Numeral powers, `1.0 s`, `matShape`'s `if` and line 38's sum are no sites. |  |
| 2 | F-58 | c7 | history | condition | stays | The APL program held 54 sites on `832f7d0d91`; none counted since. | the other model program, bounded to its day |
| 2 | F-58 | c8 | history | history | cut | In a scratch tree before batch 32, the compile command reported 17, 15 of them the model's unsized arrays (P-87). |  |
| 2 | F-58 | c9 | detail | evidence | stays | Measured once; no test; the command. |  |
| 2 | F-61 | c1 | history | history | cut | A report named three steps to make the interpreter's library the compiler's: sizes in the checker, the tower's errors, the natives. |  |
| 2 | F-61 | c2 | plan | history | cut | The first two are done. | status |
| 2 | F-61 | c4 | history | history | cut | The report's run stopped in the library's apis. |  |
| 3 | F-62 | c3 | defect | condition | stays | Walk does not read the library's `comprises` clauses (R-595, R-596). | limits the claim to the compiled checker |
| 3 | F-62 | c4 | defect | claim | move F-29 | The compiler library's `comprises I` idiom passes the checker and overflows walk's exclusion test (R-407). | the compiler library's idiom under walk is F-29's subject |
| 4 | F-64 | c4 | property | condition | stays | The specification allows `...` in an api and a listed extender; only a draft note refuses it, and a release build leaves draft notes out. | the specification's reading that the refusal departs from |
| 2 | F-65 | c2 | detail | mechanism | stays | `FORTRESS_ANALYZER_CLAUSES_CACHE=false` turns it off. |  |
| 2 | F-65 | c4 | history | evidence | stays | A differential on climb batch 7C's tree gave the same 626 and 75 errors with the memo off and on. |  |
| 2 | F-65 | c5 | detail | requirement | stays | With the memo off the count stage took 1,149 s against 112 s. | why the memo matters |
| 2 | F-66 | c3 | detail | condition | stays | Step 8 of a batch's gate compares it with the newest landed table. |  |
| 3 | F-67 | c4 | defect | condition | stays | It does not compare `bool` arguments, so `Flag[\true\]` beside `Flag[\false\]` passes and code generation stops (R-406). | what the checker does not compare |
| 2 | F-68 | c2 | detail | requirement | stays | So `Dn[\T,3,s\]` over `Up[\T,b,s\]` is refused, and the library's `subarray` override passes. |  |
| 4 | F-70 | c4 | property | evidence | stays | R-470 can have no gated test, since the harness has no form for a program the specification refuses and the checker accepts. | why no test holds it |
| 2 | F-73 | c2 | detail | mechanism | stays | It looks among the arguments' types, their coercion targets and its bound, the bound only when a trait other than `Object` or `Any`. |  |
| 4 | F-73 | c3 | property | claim | move F-408 | A coerced declaration ranks below one that needs no coercion; a tie among coerced ones is refused, "Ambiguous coercion", outside three cases. |  |
| 4 | F-73 | c5 | property | claim | move F-342 | Where tied declarations differ only at numeral positions, the checker reads the numeral as `ZZ32`, `ZZ64` or `ZZ` (P-173). |  |
| 2 | F-74 | c5 | history | history | cut | The detail is a probe of an earlier design. |  |
| 4 | F-75 | c5 | property | evidence | stays | The 2011 paper sets aside every instance whose domain is `Bottom`. | the source of the claim's limit |
| 3 | F-76 | c6 | defect | claim | move F-377 | A generic declaration instantiated at an intersection type dies as it loads (R-559). | a run-time death at an intersection, F-377's subject |
| 3 | F-76 | c7 | defect | claim | move F-72 | The checker checks `comprises` only at the closed trait's immediate subtypes (R-487). | R-487 is F-72's subject |
| 2 | F-77 | c3 | detail | condition | stays | `StandardMin`, `StandardMax`, `SequentialGenerator`, `FilterGenerator` exclude `HasRank`, `String` excludes `AnyMultiplicativeRing`, `TotalComparison` extends `StandardMinMax` (P-98). | which exclusions |
| 3 | F-77 | c4 | defect | requirement | stays | Marker traits instead would give two ordered types several minimal common supertypes, which walk mishandles (R-555, R-589). | why the library uses exclusions, not marker traits |
| 3 | F-78 | c6 | defect | condition | stays | The run time has no class for an intersection, so such an instance dies as it loads (R-559). |  |
| 4 | F-81 | c3 | property | requirement | stays | `String`'s juxtaposition is three top-level operators, since functional methods with `self` at different positions have no meet. | why `String`'s juxtaposition is top-level |
| 2 | F-81 | c5 | history | history | cut | `Indexed`'s three subscripts were invalid in 17 types, valid since the index bound (F-278). | F-278 holds it |
| 2 | F-81 | c6 | history | history | cut | The rung also set declared types to what bodies answer. |  |
| 2 | F-84 | c2 | history | history | cut | The same rung repaired 25 of the checker's 60 one-off sites, in forms the library already uses. |  |
| 4 | F-84 | c3 | property | mechanism | stays | P-48 gives a result-only parameter the intersection of its bounds, narrowed by the expected type, so where `()` is expected it is `()`. | why an unbounded result-only parameter works |
| 2 | F-84 | c7 | history | condition | stays | The compiler's prelude has instead `fail(s: String): Zilch`, put there in `0886e9654` (2011). | the prelude's form; drop the commit |
| 3 | F-91 | c2 | defect | requirement | stays | The checks are named by rank, since walk refuses overloads of one name over two instantiations of `Range` (R-416). | why the checks are named by rank |
| 3 | F-92 | c3 | defect | condition | stays | Numbers of two run-time types at one position are refused, walk taking their join (R-511). |  |
| 2 | F-94 | c2 | history | history | cut | Its refusals and crashes there (R-686, R-687, R-689, R-690), `squaredNorm(me)` among them, had one cause, the normal form's expansion of the closed trait. |  |
| 4 | F-94 | c3 | property | claim | move F-65 | A memo on the trait table keeps the count stage within its 900-second limit (R-688). |  |
| 3 | F-221 | c5 | defect | condition | stays | Walk gives such an argument no expected type (R-705). |  |
| 2 | F-227 | c5 | history | history | cut | The overloading on a question Appendix I leaves open was accepted, then refused, then accepted again since the exclusion test reads the bounds (F-277). |  |
| 3 | F-227 | c6 | defect | condition | stays | Walk refuses that overloading at load (R-713, contested). |  |
| 2 | F-231 | c2 | history | requirement | stays | As one method of 31,704 bytes it ran interpreted, and every substitution and normalization goes through it. | why the walker is split |
| 2 | F-231 | c3 | detail | evidence | stays | The split took the count stage from 911 s to about 340 s and the distance stage from 2,375 s to 931 s, on climb batch 15's code. |  |
| 2 | F-231 | c4 | history | history | cut | About 95 % of the remaining type-check time was the solver reducing formulas again, which the memos now answer (F-235). |  |
| 2 | F-235 | c3 | detail | mechanism | stays | Each memo has a switch, default on (`fortress.analyzer.reduce.cache`, `.exclusion.cache`, `.typecons.cache`). |  |
| 2 | F-235 | c4 | detail | evidence | stays | The count stage went from 437 s to 97 s with equal outputs, and audits found 0 differences. |  |
| 2 | F-236 | c3 | detail | condition | stays | The twelve are named, with `HygienicRenamer.walk` never constructed and four test-data methods that no suite runs. |  |
| 2 | F-237 | c7 | detail | mechanism | stays | Source: `TypeWellFormedChecker.scala`, `check`, `error`, `outside`, `within`, `SLocalVarDecl`. |  |
| 2 | F-242 | c5 | history | requirement | stays | The team's commented text with `PossibleReductionPair[\R\]` would only move the two errors to the generic. | the team's commented text would not help |
| 2 | F-242 | c7 | history | history | cut | R-433 is fixed, and F-250 gives the landing and test. |  |
| 2 | F-243 | c1 | history | history | cut | The 13 distance errors filed as waiting on `where` clauses, at the gates of batches 15b and 16, are all cleared. |  |
| 2 | F-243 | c4 | history | condition | move F-242 | 2 by a `cast` at `additiveIdentity`'s and `multiplicativeIdentity`'s fallbacks (R-436). | a present cast, goes with the merge |
| 2 | F-243 | c6 | history | history | cut | Library edits without new language would also have cleared 12 of them. |  |
| 2 | F-244 | c5 | plan | history | cut | Swift, Rust and Haskell scope such a member to the condition, which P-151 holds as still to build. | plan: P-151 holds it |
| 2 | F-245 | c1 | history | history | cut | With every symbolic operator checked, the checker found 5 library errors on climb batch 21's first run's code, where the base gave 191. |  |
| 2 | F-245 | c3 | history | history | cut | The 191 came from a full-check stage, a copy of the checker whose edits no longer match the tree; it caught the `AnyList` crash on `\|\|` (R-809). |  |
| 2 | F-245 | c4 | detail | history | cut | Of the 186 beyond the 5, the known fixes clear 54 (F-276), the index bound 124 (F-278) and the exclusion test 8 (F-277); together nothing comes. |  |
| 2 | F-245 | c6 | history | history | cut | Widened the same way, walk's check refused only `EmptyString`'s `\|\|` (F-142). | F-142 holds it |
| 2 | F-250 | c5 | history | history | cut | The library edits that landed with this reading are F-242's and F-85's. |  |
| 4 | F-251 | c2 | property | requirement | stays | `AnyList`'s `comprises { List[\E\] } where [\E\]`, once a comment, is in the library. | the library's use of the opening |
| 4 | F-251 | c6 | property | condition | stays | Walk binds the variable as a symbolic type at load. |  |
| 2 | F-251 | c7 | history | history | cut | On the rung's tree the distance went 49 to 45 (R-636's four sites), with `addLeft`, `addRight` and the comprehension's unwrap respelled. |  |
| 4 | F-254 | c4 | property | condition | move F-370 | So the choice does not follow identity-hash order, and no stage output is known to move with it (F-232). | goes with the merge |
| 2 | F-254 | c5 | history | history | cut | The error at `FortressLibrary.fss:131` (`BIG LEXICO`'s omitted return type), which came and went, is gone from both stages. |  |
| 2 | F-254 | c6 | detail | evidence | move F-370 | Evidence read in `ApiTypeExtractor.scala:77-126`, `:193-209`. |  |
| 3 | F-255 | c6 | defect | condition | stays | Walk and the compiled run time read the extension at every instance (R-774). |  |
| 4 | F-255 | c8 | property | requirement | stays | In the library, `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`, with `ZeroIndexed[\E\]` and its `=` outside the condition. | the library's use of the reading |
| 2 | F-255 | c9 | history | history | cut | On the rung's tree this cleared the distance's `a CMP b` site and added none. |  |
| 3 | F-256 | c7 | defect | condition | stays | Walk runs a dotted call that breaks a method's condition (R-777). |  |
| 2 | F-256 | c9 | history | history | cut | These checks moved no site of the count or distance. |  |
| 2 | F-265 | c5 | detail | condition | stays | Six functions write `extends Any`: `cast`, `instanceOf`, `identity`, `shared`, `localize`, `copy`. |  |
| 2 | F-265 | c7 | detail | evidence | stays | R-471 has no test; evidence by `git grep`. |  |
| 4 | F-266 | c2 | property | requirement | stays | Write the type: the specification asks for inference of a left-out type and does not describe it. |  |
| 2 | F-266 | c3 | history | history | cut | Such a local function crashed the checker before the fix (R-620, R-621). |  |
| 2 | F-266 | c7 | detail | evidence | stays | The code is `STypeEnv.scala:75` and `:200`. |  |
| 4 | F-267 | c2 | property | condition | stays | The specification and walk substitute the name. |  |
| 2 | F-267 | c3 | detail | mechanism | stays | The abstract-method check matches by name and does not first put in the operator argument (`AbstractMethodChecker.scala:100-101`, by reading). |  |
| 2 | F-267 | c4 | history | evidence | stays | Observed in probes `OprSingle` and `OprInstancesOplus`; no row or test holds it. | no row holds it |
| 2 | F-277 | c5 | detail | mechanism | stays | The second arrow is built from the declaration's own parameters only where they differ from `parameters()`, and the bounds are read in one more conjunct, `meetEmptyWithBounds`. |  |
| 2 | F-277 | c6 | history | history | cut | With the full check on, the 8 pairs between `AdditiveGroup`'s `+` and `-` and the generic scalar block clear (191 to 183), and the count stage is 98. |  |
| 3 | F-277 | c8 | defect | condition | stays | R-713's pair is accepted and runs, and walk refuses it at load. |  |
| 2 | F-278 | c3 | history | history | cut | Under the full check the 124 subscript errors are gone (191 to 67 with this alone, batch 21's base). |  |
| 2 | F-281 | c3 | detail | mechanism | stays | Its three loops read `isCheckedName`, which admits every operator. |  |
| 4 | F-281 | c4 | property | claim | move F-282 | The export check reads every operator too, each under its declared name only (F-287). |  |
| 4 | F-281 | c5 | property | claim | move a new entry | An on-demand import adds an api's declarations once and leaves out an `except`-listed name. |  |
| 4 | F-281 | c6 | defect | claim | move a new entry | The check still reads an on-demand api's declaration of a name imported by name from another api (R-813). |  |
| 4 | F-281 | c7 | defect | claim | move a new entry | An `except` that lists an operator leaves it imported on both paths (R-814). |  |
| 4 | F-281 | c8 | property | claim | move F-250 | Outside its trait, a self type whose `comprises` lists types at a `where` variable is read as the trait type (`selfComprised`), so `AnyList`'s `\|\|` is checked. |  |
| 2 | F-289 | c2 | detail | mechanism | move F-111 | `run.sh`'s default setting `compile` takes the extends-`Object` switch from `useCompilerLibraries()`'s first line at each run, which turns it off. |  |
| 2 | F-289 | c3 | history | history | cut | With the switch on, the twelve gave 685 errors, 580 on the bound `Object`, on batch 22's code. |  |
| 2 | F-290 | c1 | detail | claim | stays | On batch 22's code, outside the twelve, the checker found 624 component errors in 30 of 40 components, at least 92 api errors in 10 apis, and 25 crashes. | the opening's count, bounded to its day |
| 2 | F-290 | c2 | detail | condition | stays | The driver, the exclusions, and an api counted up to its first failing stage. |  |
| 2 | F-290 | c4 | detail | requirement | stays | MicroGPT's imports on that code: `System` 2, `File` 4, `FileSupport` 24, `FortressAst` 1. | what it means for microGPT's imports |
| 2 | F-290 | c5 | detail | claim | stays | On `832f7d0d91`, `System` reads no error (F-321), `File` 1 export error, `FileSupport` 24; none is among the fourteen. |  |
| 2 | F-290 | c6 | history | condition | stays | `CovariantCollection` (12 errors, 2 crashes) and `OneShotFlag` (1) are among the fourteen since batch 22c, at 0 there (F-288). |  |
| 2 | F-290 | c7 | detail | evidence | stays | No test checks it. |  |
| 2 | F-292 | c1 | history | history | cut | Under the bound `Any` the compiled test tracks pass: library 86, othercompiler 263, compiler 1318, on rung B's tree. | the suites gate it now |
| 2 | F-292 | c2 | history | history | cut | The ten tests that pinned the bound `Object` keep their values respelled. |  |
| 2 | F-292 | c3 | history | history | cut | The 23 `.test` files that import `CompilerSystem` pass. |  |
| 4 | F-293 | c2 | property | condition | stays | No program imports it by default; the default imports are the prelude's three files and `AnyType`, or the one library's under its selection (F-381). |  |
| 2 | F-293 | c3 | detail | condition | stays | 27 programs of `compiler_tests/` and one of `other_compiler_tests/` import it. |  |
| 2 | F-296 | c2 | detail | mechanism | stays | The twelve commands of `Shell.java:411-469` that call `useCompilerLibraries()`, named, read an empty `extends` as `Any`. |  |
| 4 | F-298 | c4 | property | mechanism | stays | In walk's world the checker reads the Java types as the one library's, `int` as `ZZ32`, as a written `import java` (F-180; R-845). |  |
| 2 | F-309 | c5 | history | evidence | stays | Observed with a prototype that read a helper at its binding's types: the reading changed with import order, and `javap` showed the wrapper rewritten. |  |
| 2 | F-309 | c6 | detail | evidence | stays | No test checks it. |  |
| 2 | F-320 | c5 | history | evidence | stays | By F-34's measure on `dbf4825e0`'s code, once, all nine library declarations that stopped at 'Can't compile LetFn' emit. |  |
| 4 | F-322 | c2 | property | condition | stays | Walk refuses a helper parameter declared `String` at load, since a Java `String` cannot carry a string that is not flat (F-299). | the contrast that claim 3 needs |
| 2 | F-322 | c4 | plan | requirement | stays | The two readings differ, which bears on the design of the switch-over. |  |
| 2 | F-322 | c5 | detail | evidence | stays | Read in the code. |  |
| 4 | F-328 | c1 | property | condition | stays | The one library binds `Object.ilkName` to `stringOps.typeName` and `SEQV` over `Any` to `equality.sEquiv`. | the binding that claim 2's mapping replaces |
| 4 | F-328 | c3 | property | claim | move F-123 | `Object.asString` is `self.ilkName`. |  |
| 4 | F-328 | c4 | property | claim | move F-123 | Walk's ilk names each type by its own name, also inside static arguments, tuples and arrows. |  |
| 2 | F-333 | c2 | plan | condition | stays | `PrimImmutableRR64Array` is in the api with no factory choosing it (P-84, P-85). | a present property of the api |
| 4 | F-333 | c4 | property | claim | move F-351 | The compiled transaction keys an `FortressArrayStore` element by array and index (`TXReadSlot`, `TXWriteSlot`). |  |
| 4 | F-333 | c5 | property | mechanism | stays | NamingCzar's walk-world table reads the two classes as the two traits. |  |
| 4 | F-333 | c6 | property | mechanism | stays | Walk answers each `arrayOps` name with `ArrayOps$<name>` over private objects, an `AtomicArray` and a `double[]`, and refuses an unknown name at load. |  |
| 2 | F-334 | c2 | detail | mechanism | stays | `PartialOrder.scala` gives `minimal` and `linear`, used at `Functionals.scala:972`, `:1101-1121`, `CoercionOracle.scala:363-382`, `Formula.scala:610`. |  |
| 2 | F-334 | c5 | history | evidence | stays | On the one library the results are those of the sort it replaced. |  |
| 4 | F-335 | c1 | property | claim | stays | The one library binds `Thread`'s `wait`, `ready`, `stop`, a private `valAny` under `val(): T = cast[\T\](valAny())`, `abort` and `printTaskTrace` to six `runtime` helpers. | half of the opening |
| 4 | F-335 | c2 | property | claim | stays | Walk maps the six names to its glue by `OWN_OPERATIONS`, so walk's `spawn`, transactions and trace do not change. | half of the opening |
| 2 | F-337 | c4 | detail | evidence | stays | Shown by a run that printed `count =  0` over a helper's static and `count =  2` over `MainWrapper.cachedArgs`; `InstantiatingClassloader.java:2969-2991`. |  |
| 2 | F-338 | c2 | detail | mechanism | stays | `dumpMethodChaining` reads the first supertrait's methods through `CodeGen.firstSupertraitMethods`, naming each declaration's trait as the extends clause writes it. |  |
| 2 | F-338 | c3 | history | history | cut | `STypesUtil.allMethods` already gives them that name (F-391), so the renaming changes no entry. |  |
| 4 | F-344 | c2 | property | requirement | stays | Walk's type text prints each of the four by its trait. |  |
| 2 | F-344 | c3 | detail | mechanism | stays | Told by its declaring component (`LanguageTypes.java:13-33`), at `EvaluatorBase`'s three reads and `FTraitOrObject.toString`. |  |
| 4 | F-344 | c6 | property | condition | stays | The ilk still names a string object by its own name. |  |
| 2 | F-352 | c1 | history | history | cut | A scratch tree with twelve hacks on `832f7d0d91`'s code pointed the compiled path at the one library, and a one-line program passed the checker and the code generator. |  |
| 2 | F-352 | c3 | detail | history | cut | The run needed the fourteen components as bytecode, compiled in about 200 s. |  |
| 2 | F-352 | c4 | history | history | cut | Three programs ran and printed walk's output: a line, an `Array1` build and read, a dot loop. |  |
| 2 | F-352 | c5 | history | history | cut | Rank 2 and 3 arrays, `DOT`, `SUM` and microGPT were not run; microGPT is stopped by the checker (F-58). |  |
| 2 | F-352 | c6 | history | history | cut | The runs met sixteen walls; the first kind shows against the prelude (R-624, R-81, R-315, R-990, R-991, R-992, R-732), all fixed since or, for 624, under the selection. |  |
| 4 | F-352 | c8 | property | claim | move F-372 | The trait table's search by the prelude's api names stays, and no compiled test reaches it (F-391). |  |
| 2 | F-352 | c10 | history | history | cut | Every run had the verifier off, so the number of emitted methods the verifier refuses was not known. |  |
| 2 | F-352 | c11 | history | history | cut | Measured once; the hacks did not land, and no test holds the runs. |  |
| 4 | F-364 | c5 | property | requirement | stays | The library still writes it (F-285), and the model's one clause-form sum does not (F-59). |  |
| 2 | F-364 | c9 | history | evidence | stays | Observed once in copies without the argument: the library's two `BIG MIN` sites, its list comprehension and the model's sum give no error. |  |
| 2 | F-364 | c10 | detail | mechanism | stays | `reductionApplication` in `Functionals.scala`; `MicroGptFlat.fss:38`. |  |
| 4 | F-365 | c7 | property | claim | move F-65 | The memo of normalized arrow types keys an arrow type by its static parameters too. |  |
| 2 | F-365 | c8 | plan | evidence | stays | No test compiles the model's row-lift form, `rows(rmsn, x)`, a generic callee whose sizes its other argument fixes. | what no test compiles |
| 2 | F-370 | c8 | detail | evidence | stays | Observed by a component that writes no type; read in `ApiTypeExtractor.scala:52-188`. |  |
| 4 | F-376 | c4 | property | evidence | stays | The test's call at `Box[\Square\]` takes `Box`'s `keep(self)` by F-408's rules, read and not observed in a run. |  |
| 2 | F-376 | c5 | detail | mechanism | stays | `OverloadSet`, `generateCall`, `generateLeafCall`. |  |
| 4 | F-390 | c8 | property | mechanism | stays | Each element's index, made by `FZZ32.make`, agrees with `init`, since the one library's `ZZ32` is `FZZ32` in every descriptor. |  |
| 4 | F-390 | c9 | property | evidence | stays | With the verifier on, a program that calls a varargs declaration runs, each class holding a method once (F-409). |  |
| 4 | F-390 | c10 | defect | condition | stays | Except where it prints a number by `println` (R-1098). |  |
| 2 | F-390 | c11 | detail | mechanism | stays | `NamingCzar.varargsParamType`, `CodeGen.evalVarargsArgs`, `emitVarargsArray`. |  |
| 4 | F-391 | c4 | property | claim | move F-325 | A call at an assumption runs the trait's body, also over an object's override (`hasBodyInItsTrait`). |  |
| 4 | F-391 | c5 | defect | claim | move F-325 | Except a method of a generic trait whose parameter has the trait's type parameter, where the code generator stops (R-1088). |  |
| 3 | F-392 | c3 | defect | condition | stays | A bound that is another type variable is not read, since the checker refuses the call first (R-1093). |  |
| 2 | F-393 | c2 | history | history | cut | Before, such a closure captured an arm's slot, unset on the other path, and failed 'VerifyError: Bad local variable type' (R-1078, with R-983's coercion parameter `r`). |  |
| 2 | F-393 | c3 | history | evidence | stays | In one run on a scratch copy with the rehearsal patch less its stand-in for R-1078, `Hello` ran against the one library with the verifier on. | the run that c4 was measured on |
| 2 | F-393 | c4 | detail | claim | stays | Over that copy, ASM's verifier refused none of `FortressLibrary`'s 4,694 methods and 2 in all, both in `RangeInternals` (R-1054), with 1,092 template classes skipped. | a measurement bounded to its day, with R-1054 |
| 2 | F-393 | c6 | detail | evidence | cut | `CodeGen.java:4904-4910`. | line numbers |
| 3 | F-394 | c3 | defect | condition | stays | A dotted method so redeclared reads the trait's receiver as the intersection and is refused where it narrows, against P-146 and P-157 (R-1094). |  |
| 3 | F-394 | c5 | defect | condition | stays | The code generator stops at 'Can't compile ObjectExpr' (R-375), so no compiled program reaches R-1097. |  |
| 2 | F-409 | c3 | detail | mechanism | stays | The class writer keeps the record and holds those methods to the class's end (`CodeGenClassWriter.java`). |  |
| 2 | F-409 | c5 | history | evidence | stays | The one library's 2208 classes held 25 methods twice on the base and hold none. |  |
| 2 | F-97 | c4 | history | history | cut | The list began with 197 programs, from the count on `4b0e3abd6a`. |  |
| 2 | F-97 | c5 | history | condition | stays | MicroGPT's 18 components are no longer compiled there; at climb batch 35b's gate all 18 stopped at disambiguate under the prelude. | step 7 holds none of microGPT's components |
| 2 | F-98 | c5 | detail | evidence | stays | Source: `FileTests.java` lines. |  |
| 2 | F-100 | c2 | detail | mechanism | stays | It compares a folder's `implementation.stamp` with the new build's. |  |
| 2 | F-102 | c5 | detail | evidence | stays | Source: `FileTests.java` lines; skill pointer. |  |
| 4 | F-104 | c1 | property | claim | move F-98 | The harness checks three streams of a command: output, error output and a thrown exception. |  |
| 4 | F-104 | c2 | property | mechanism | stays | `Shell` does not catch a `CompilerError` from the code generator, such as a code-generator wall. | why the exception reaches the harness |
| 2 | F-107 | c7 | history | history | cut | `IntSemanticsRungI.fss`, before its repair, passed at 4 GB and 768 MB and died at 256 MB. |  |
| 4 | F-108 | c4 | property | requirement | stays | The harness reads only that the `XXX` test fails, and no gate stage compares the message (P-103). | what the varying order means for the gate |
| 2 | F-111 | c3 | detail | claim | stays | The count stage runs `PhaseOrder.compilerPhaseOrder`; the distance stage its first six phases. |  |
| 2 | F-111 | c6 | detail | evidence | stays | Evidence read in the code, not measured; file lines. |  |
| 2 | F-112 | c4 | detail | evidence | stays | The grep over five corpora prints nothing; one bare `:400-401` stays in `IntLiteralWrapRepairR2.fss`. |  |
| 2 | F-112 | c5 | history | history | cut | Source: the one-time strip, commit `dc0eee2fe`. |  |
| 2 | F-203 | c4 | detail | mechanism | stays | The ladder's drivers source it, each sets its own `JAVA_FLAGS` after, and step 7 gives its copies their tree's `env.sh`. |  |
| 4 | F-203 | c5 | property | condition | stays | The two stages' `run.sh` do not source it; their headers tell the caller to. |  |
| 2 | F-234 | c3 | detail | claim | stays | Over 267 worker transcripts, one-off commands took 17.5 % of shell wall time, suites, builds and stages 47.8 %. |  |
| 2 | F-234 | c5 | plan | evidence | stays | What runs inside the suites and stages was not measured. |  |
| 2 | F-283 | c2 | detail | condition | stays | `wordcount2` runs from the tree's root and `tennisRanking` gets three files. |  |
| 2 | F-283 | c6 | detail | evidence | stays | No gated test; the driver's output on `4445d848b` is 'demos: 52 run, 52 reached their end'. |  |
| 2 | F-295 | c2 | detail | mechanism | stays | `table.py` turns `#total` into `none:` for an api with `errors=` above 0 and no `@@SC` line of its own. |  |
| 2 | F-354 | c4 | detail | evidence | stays | Under another hash mode 18 of `CompilerBuiltin`'s 312 classes differ. |  |
| 2 | F-354 | c6 | detail | evidence | stays | Measured once on `832f7d0d91`'s code. |  |
| 2 | F-404 | c3 | history | requirement | stays | Without the copy, the first target rebuilds the Scala and empties both caches, and a compiled run under the one library stops with a `java.lang.Error`. | why the copy matters |
| 2 | F-404 | c4 | detail | evidence | stays | No test; in such a worktree the first `ant compileAll` prints '... left them? yes' (`88f286dc30`). |  |
| 4 | F-118 | c1 | property | mechanism | stays | A numeral that no place types becomes its default through that type's own coercion, which the checker inserts (`defaultNumeral`). | why few numerals reach the fallback |
| 4 | F-118 | c7 | property | claim | move F-123 | The compiled path prints an `NN32` or `NN64` value above its signed half unsigned. |  |
| 4 | F-119 | c4 | property | condition | stays | Walk checks a program's overloads against the library's only on a cold cache (F-269). |  |
| 2 | F-121 | c6 | history | condition | move F-62 | Neither variant is reachable on `main`; the probe's fix and clause are at the end of its report. | a present property |
| 2 | F-121 | c7 | plan | requirement | move F-62 | Whether the clause becomes live is an open question whose default leaves it a comment; of the commented clauses P-151 builds only `AnyList`'s. | the P-151 pointer; its "open question" is the writer's to drop |
| 4 | F-122 | c3 | property | condition | stays | A numeral within half an ulp of a tie rounds as its nearest double, by P-173's tie reading (P-172). |  |
| 2 | F-122 | c5 | detail | evidence | stays | Compiled `RR32` ties, NaN and saturation were observed in a probe and read at `RR32.java:326` and `simpleDoubleArith.java:148-150`, and are not gated. |  |
| 4 | F-123 | c5 | property | requirement | stays | For a string static argument both paths give `Cell[\String\]` (F-344). | what the printed type shows |
| 4 | F-123 | c6 | property | requirement | stays | For a numeral argument both paths give its default: `Cell(3)` is a `Cell[\ZZ32\]` (F-341, F-342). | what the printed type shows |
| 4 | F-124 | c2 | property | claim | move F-331 | `ZZ64`'s and `NN64`'s `narrow` keeps the low 32 bits. |  |
| 4 | F-124 | c4 | property | claim | move F-132 | Negation, absolute value and division overflow only at the minimum value, so `\|0\|`, `-0` and `0 DIV -1` answer 0. |  |
| 4 | F-124 | c5 | property | claim | move F-132 | Addition, subtraction and multiplication raise `IntegerOverflow` on every overflow, by sign tests and exact products. |  |
| 2 | F-124 | c6 | detail | mechanism | move F-132 | Multiplication uses `Math.multiplyExact` on `ZZ64` and a range-checked product on `ZZ32`. | multiplication's overflow is F-132's subject |
| 2 | F-126 | c4 | history | requirement | stays | So the library's parameters that `shift` would shadow are named `amount`. |  |
| 4 | F-131 | c3 | property | condition | stays | The compiled checker gives a numeral its numeral type and converts it where it stands (F-342). | a pointer to the checker's side |
| 4 | F-131 | c4 | property | condition | stays | Walk gives a numeral its default and converts it where its place fixes a type (F-341). | a pointer to walk's side |
| 2 | F-131 | c7 | plan | condition | stays | `NN32` does not yet convert into `RR64`, and P-75 decides that it will. | a gap that names no row |
| 4 | F-131 | c9 | property | claim | move F-228 | Under walk `SUM <\|1, 2, 3\|>` is 6, its list read at `ZZ32` (F-344). |  |
| 4 | F-131 | c10 | defect | claim | move F-228 | An empty `SUM` over an additive group that is not a number dies (R-436). |  |
| 3 | F-132 | c6 | defect | condition | stays | The compiled `^` saturates, throws an uncatchable Java exception or adds (R-523, R-524, R-525). |  |
| 4 | F-135 | c4 | property | condition | stays | Walk makes no task classes. | limits the claim to the compiled path |
| 2 | F-136 | c8 | history | history | cut | For template dispatchers both forms are fixed (R-493, R-494). |  |
| 2 | F-137 | c3 | detail | requirement | stays | So `ZZ32` with `ZZ64` gives `ZZ64`, and `ZZ64` with `RR64` gives the declared bound. |  |
| 3 | F-139 | c3 | defect | condition | stays | A typed binding converts an `RR32`, but a declared return does not (R-387). |  |
| 4 | F-140 | c3 | property | condition | stays | Walk refuses such a size at run time, where it binds it to a static parameter. | the contrast with walk |
| 4 | F-140 | c4 | property | claim | move F-20 | Walk reads and computes a size exactly: as a value, a `ZZ32` up to 2^31-1 and a `ZZ64` above. |  |
| 3 | F-140 | c6 | defect | condition | stays | The class loader checks no size it computes: `next[\nat k\]()` answers 4294967296 at `k = 4294967295` (R-675; F-222). |  |
| 4 | F-140 | c8 | defect | claim | move F-20 | An array of a static size from 2^31 to 2^32-1 stops at its store's factory where no catch sees it (R-527). |  |
| 3 | F-140 | c9 | defect | condition | stays | A size of 2^31 or more read as a value raises an uncatchable `java.lang.Error` compiled, and is a `ZZ64` under walk, where P-173 makes it a `ZZ32` (R-962, contested). |  |
| 2 | F-140 | c10 | plan | history | cut | No decision says where such a size is refused. | no decision is held in an entry |
| 4 | F-140 | c11 | defect | claim | move F-20 | Under walk a `ZZ32`-declared return passes such a size on as a `ZZ64`. |  |
| 4 | F-141 | c6 | property | claim | move F-228 | A reduction or comprehension with no static argument is fixed by its value's declared type, else its elements' join (F-228). |  |
| 4 | F-141 | c7 | choice | claim | move F-228 | That rule is the coordinator's call. |  |
| 2 | F-141 | c14 | plan | history | cut | R-589's repair changes which declaration runs, and is the curator's to decide. | the curator's to decide; plan |
| 2 | F-142 | c5 | detail | evidence | stays | Checked, they would refuse only `EmptyString`'s `\|\|`, which one declaration clears (F-245, measured at `d212b2c1f`). |  |
| 4 | F-143 | c2 | property | claim | move F-228 | A reduction or comprehension is first instantiated by its declared type or its elements' join (F-228), so the open parameter reaches only the cases neither fixes. |  |
| 4 | F-143 | c3 | defect | claim | move F-228 | An empty `SUM` or `PROD` that no declared type directs takes `ZZ32`'s identity whatever its body's type (R-716). |  |
| 2 | F-143 | c5 | detail | evidence | move F-141 | In a skeptic's probe, a method over an open `T` was the most specific and chosen for every argument; no gated test holds it. |  |
| 4 | F-144 | c1 | property | claim | move F-59 | `AssociativeReduction[\R\]` lifts to `Maybe[\R\]`, and its `simpleJoin` and every `lift` take `R`. |  |
| 4 | F-144 | c4 | property | claim | move F-59 | A static argument that names the lifted type is `Maybe[\R\]`; with `AnyMaybe` the program stops under walk. |  |
| 2 | F-144 | c7 | detail | evidence | stays | `BIG SQCUP` and `BIG SQCAP` ran in one measurement each with no test; `PrefixSet`'s `BIG UNION` and `PureList`'s `BIG CONCAT` were not measured. |  |
| 4 | F-145 | c6 | property | condition | stays | The compiled checker covers the same way within the same bounds. | both paths cover alike |
| 4 | F-145 | c7 | defect | condition | stays | Where the abstract method or a body has static parameters of its own, the checker does not split, and refuses an object whose cover needs a split (R-725). |  |
| 3 | F-146 | c6 | defect | condition | stays | Neither path infers a static parameter that a parameter type writes inside an operation (R-767). |  |
| 3 | F-146 | c7 | defect | condition | stays | The class loader can make a size outside its kind's range, where walk refuses it (R-675). |  |
| 2 | F-148 | c2 | detail | mechanism | stays | The bound goes into the parameter's own extends list, since every unbounded parameter of a load shares the top type's one list. |  |
| 3 | F-222 | c4 | defect | condition | stays | The class loader checks no size it computes against its kind, and stops on a negative exponent with a Java exception (R-675). |  |
| 4 | F-228 | c6 | property | requirement | stays | So instantiated, the library types `__bigOperator`'s local `body(i: I)` at the element type `I`. |  |
| 2 | F-228 | c7 | history | condition | stays | A big operator whose declared result is a trait of its own is read through the trait it extends (R-718, fixed). | a present property; drop the fixed row |
| 2 | F-230 | c3 | detail | mechanism | stays | The paths are `NodeIM`'s `UPLUS` with a `SingletonIM` (`IntMap.fss:520`) and `nodeNode` for two many-entry maps. |  |
| 2 | F-248 | c4 | history | evidence | move F-242 | With that inference, on the tree that holds both, `NestedReductionFusion`'s `SUM` of `SUM`s is 11. |  |
| 2 | F-249 | c6 | history | history | cut | A probe's top-level meet with `Concatenable`'s body gave a `CatString` of depth 1. |  |
| 3 | F-252 | c11 | defect | condition | stays | The parameter check does not find `Tg[\3\]` and `Tg[\4\]` excluding, so two plain declarations so typed are refused (R-416). |  |
| 4 | F-252 | c17 | property | claim | move F-26 | At a call, walk compares a functional method of a generic type on the call's instance; F-253 gives the generic dotted method. |  |
| 2 | F-258 | c3 | detail | mechanism | stays | Walk's Meet branches ask `domainsExcludeTogether` (`OverloadedFunction.java:935`), which reads bounds and no `where` clause, varargs or lengths that differ, and `excludesAtMeet` (`:1041`). |  |
| 4 | F-258 | c4 | property | mechanism | stays | The checker's `OverloadingOracle.excludes` asks `emptyED` beside `subtypeED`, the reduction's first premise without bounds, and `meetEmptyWithBounds` (F-277). |  |
| 2 | F-258 | c5 | detail | evidence | stays | On the interpreter's library `emptyED` is never reached: `subtypeED` shows all 691 meets the count stage tests empty. |  |
| 4 | F-258 | c6 | defect | condition | stays | The paths differ on two type parameters whose bounds exclude (R-786). |  |
| 4 | F-259 | c4 | property | claim | move F-123 | `opr \|\|(a:Any, b:String)` is `("" \|\| a) \|\| b`, and `opr \|\|(a:String, b:Any)` is `a \|\| cast[\Object\](b).asString` (top-level since F-276). |  |
| 4 | F-259 | c5 | property | claim | move F-123 | `FlatString`'s api states its component's header, with no `opr \|\|(a:FlatString, self)`. |  |
| 4 | F-259 | c6 | property | claim | move F-123 | So a tuple or `()` concatenates on the left of a string, and a function or a tuple of seven or more elements beside one raises `CastError`. |  |
| 2 | F-259 | c7 | history | evidence | stays | The team test `extendAny` prints `Infinity`, and the distance's three `String` sites are gone: 34 to 31, the count 30 to 28. | the team test; the counts are the writer's to drop |
| 4 | F-261 | c2 | property | claim | move F-263 | So a negative exponent converted for an unsigned power overflows: `2^unsigned(-1)` raises `IntegerOverflow`, not a sign error. |  |
| 4 | F-261 | c3 | defect | evidence | move F-263 | No test checks it. |  |
| 4 | F-262 | c1 | property | claim | stays | A numeral's sign does not reach its type on either path, so no overload on a numeral exponent's type can tell `x^16` from `x^(-16)`. | the opening's claim |
| 4 | F-262 | c2 | property | evidence | stays | The numeral itself has no sign (`lexical-structure.tex:1053-1080`). |  |
| 4 | F-262 | c3 | property | mechanism | stays | The checker types every integer numeral by `NaturalNumeral[\n, r, v\]`, whose static arguments hold no sign, under both libraries (`Misc.scala:469-472`). |  |
| 2 | F-262 | c8 | detail | evidence | stays | That no overload can tell the two exponents apart is by reading. |  |
| 2 | F-263 | c7 | detail | requirement | stays | microGPT's only integer power is in `strToInt`, at a nonnegative exponent. |  |
| 4 | F-274 | c5 | property | condition | stays | The compiled checker refuses that pair too (R-759; `XXXNoDuplicatesRuleUnboundedBesideAny.test`). | both paths refuse the pair |
| 4 | F-275 | c6 | property | evidence | stays | The two `Shape`/`Round` example pairs are refused by walk and by the compiled checker. |  |
| 2 | F-304 | c2 | detail | mechanism | move F-340 | Compiled, `CodeGen.forFloatLiteralExpr` rounds the exact quotient once (`roundToDouble`, `roundToFloat`; F-340). |  |
| 2 | F-304 | c3 | detail | mechanism | move F-340 | Walk rounds once through `numeralToDouble` and `numeralToFloat` (F-79). |  |
| 4 | F-304 | c4 | property | evidence | move F-340 | The specification asks "at most one floating-point rounding error" (`literals.tex`). | goes with the merge |
| 2 | F-318 | c5 | history | history | cut | In a scratch copy with `Number`'s `comprises` removed, before F-324 removed it, walk loaded and ran `BooleanOps`, `ArrayScalarExtension`, `ArrayOperatorsBesideLibrary`, `extendNumber`. |  |
| 3 | F-318 | c8 | defect | condition | stays | The checker refuses a generic function more specific than such a method, which walk loads (R-894). |  |
| 2 | F-326 | c2 | detail | mechanism | stays | Walk does it in its value classes and `FTypeObject`'s field list. |  |
| 4 | F-326 | c5 | property | requirement | stays | Under walk a float numeral bound to `RR64` converts, so it is `SEQV` a computed `RR64` of the same bits (F-341). |  |
| 2 | F-331 | c2 | detail | condition | stays | Of the 25 getters, 5 are identities, 7 equal the coercions, 13 can raise (8 Fortress bodies, 5 bare helper bindings). |  |
| 2 | F-339 | c2 | detail | mechanism | stays | The fold phase is in walk's phase order too, INTEGERLITERALFOLDING after PRETYPECHECKDESUGAR (`PhaseOrder.java`). |  |
| 2 | F-340 | c3 | detail | mechanism | stays | The coercion desugarer types a folded constant at the place's type and leaves a numeral as written its coercion call (`CoercionDesugarer.scala`). |  |
| 2 | F-340 | c4 | detail | mechanism | stays | The code generator emits `make` for the first, a float from `roundToDouble`/`roundToFloat`, and folds the coercion's body for the second, so `x: RR64 = 0.9999999999999999` is below 1.0. |  |
| 2 | F-347 | c2 | detail | mechanism | stays | The code generator folds the coercion's body over a fragment of constants, bound names, natives and calls (`NumeralCoercionFold.java`). |  |
| 4 | F-347 | c6 | property | condition | stays | A coercion body with two calls of the program's functions in one operator or argument list spawns a task, which runs in place inside the root task initializing the class (F-348). |  |
| 4 | F-347 | c7 | property | condition | stays | Under walk a folded constant at a library type converts from its exact value. | walk's side |
| 4 | F-349 | c2 | property | evidence | stays | That rule is the specification's, in "Coercion Resolution" |  |
| 2 | F-349 | c6 | detail | mechanism | stays | Source lines `OverloadedFunction.java:2545`, `:2608-2628` | the file is the route; the lines are the writer's to drop |
| 4 | F-362 | c7 | property | requirement | stays | On both paths a model line can write `∑` for `SUM`, and the helper file's api can declare `^T` | what the claim means for the model's lines |
| 2 | F-362 | c8 | detail | requirement | stays | C4 does both, at `MicroGptFlat.fss:23`, `:38`, `:47` and `FlatArrays.fsi:30-31` | what the claims mean for the model's lines |
| 2 | F-362 | c9 | detail | evidence | stays | No test applies the sign to an array; the model's lines 23 and 47 do, and its quick check passes under walk |  |
| 4 | F-366 | c7 | property | claim | move F-280 | `Equality[\T\]` declares `=/=` as the negation of the type's `=` (`FortressLibrary.fss:102`), reached before the `=/=` over `Any` (`:98`) |  |
| 4 | F-366 | c11 | property | requirement | stays | So a model line may compare a number of any type with a numeral and write a float numeral beside an integer value, on both paths | what the claim means for the model's lines |
| 2 | F-366 | c16 | detail | mechanism | stays | Source: `numeralAttempt` and `numeralTie` in `Functionals.scala`, `bestMatchForNumerals` and `belowByNumerals` in `OverloadedFunction.java`, with lines |  |
| 2 | F-372 | c3 | history | requirement | stays | So the choice is a relation between two declarations, and the library's shape of P-47 (`MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below) does not stop a class at load (R-990, fixed) |  |
| 3 | F-372 | c6 | defect | condition | stays | By the traits chapter, an object that reaches one method along two paths, one through a trait that redeclares it, inherits both declarations, and the checker refuses that form where the traits are self-typed and generic (R-1037) |  |
| 2 | F-372 | c7 | history | claim | stays | A functional method with self not first is written once, not again beside the dispatch method of its name (R-571, fixed), so such a class loads | a present property; drop the fixed row |
| 2 | F-373 | c2 | detail | mechanism | stays | `CodeGen.forLabel` makes a new target for each evaluation and takes the exits that name it in a handler; `CodeGen.forExit` throws `LabelExit.of(value, target)` |  |
| 2 | F-373 | c7 | history | requirement | stays | So the one library's `Indexed.indexOf` compiles in its own form, and R-81 is fixed |  |
| 2 | F-375 | c10 | history | history | cut | Walk's suite loads every pair that it loaded before, and none of its expected-failure tests moves between a refusal at load and a failure at run time |  |
| 4 | F-378 | c4 | property | mechanism | stays | The class loader writes, in an instantiated class, a method of the elements beside a method whose template's parameter the instance makes a tuple |  |
| 4 | F-384 | c2 | property | claim | stays | `forTypecase` binds each name of a clause's tuple pattern to its element on the compiled path | half of the opening |
| 2 | F-384 | c3 | history | claim | stays | So a generic trait's member under a `where`-clause `comprises`, a call of it in a generic body, and a `typecase` of `app`'s form whose arms call no method on an intersection-typed name compile and run (R-812, R-822, R-1066, fixed) | a present property; drop the fixed rows |
| 2 | F-384 | c5 | detail | evidence | stays | No test calls such a method on a tuple pattern's name, the form of `app`'s arms 2 and 3 |  |
| 4 | F-384 | c7 | defect | condition | stays | A clause's name bound at a trait above its selector's object type fails verification at a method call on it (R-1067) |  |
| 2 | F-385 | c2 | history | requirement | stays | So an object that lists a self-typed trait first runs a default body that calls a method on a value of the self-type parameter (R-1052, fixed) |  |
| 4 | F-386 | c2 | property | condition | stays | Such a type comes from a call typed by the intersection of its candidates' return types (P-60) and from a `typecase` binder whose arm's type is neither below nor above the selector's | where such types come from |
| 2 | F-386 | c6 | detail | evidence | stays | On the one library this emits `__filter` |  |
| 4 | F-386 | c7 | defect | condition | stays | The checker refuses a method of a type parameter's bound on such a value where a conjunct is the parameter (R-1072) |  |
| 2 | F-389 | c2 | detail | condition | stays | Closures share a span in three forms: a conditional operator's thunk and a reduction that is its operand, a binding `if`'s else thunk over a reduction, and an arrow coercion's wrapper around a function expression; the thunk or wrapper keeps the plain name |  |
| 2 | F-389 | c4 | history | evidence | stays | So F-34's measure emits the one library's `LexicographicOrder` |  |
| 2 | F-400 | c3 | detail | mechanism | stays | Source names and lines: `overriddenNotProvided`, `overrideBridges`, `dumpOverloadedMethodChaining` |  |
| 4 | F-400 | c4 | property | claim | move F-88 | The checker refuses an `override` in no overriding pair of `providedAndOverridden`, equal parameter types included, as the traits chapter and walk do, with its message |  |
| 4 | F-400 | c6 | defect | condition | move F-88 | The checker refuses an override that overrides a declaration inherited under a conditional extension only by the clause's bound, which walk runs (R-1107) |  |
| 4 | F-400 | c7 | defect | condition | move F-88 | The checker does not check an override in an object expression (R-1108) |  |
| 3 | F-400 | c8 | defect | condition | stays | Under walk an object's override hides every inherited declaration of its name (R-1109) |  |
| 4 | F-402 | c2 | property | evidence | stays | This follows the constant chapter (`constant.tex:80-82`), and the constant chapter's revision box states it |  |
| 2 | F-402 | c3 | detail | mechanism | stays | The fold is in `IntegerLiteralFoldingVisitor.java` |  |
| 4 | F-402 | c4 | property | condition | stays | P-174 leaves out the binary chapter's numeral coercion and its `opr \|\|` with a numeral, and does not name this concatenation |  |
| 2 | F-402 | c6 | history | history | cut | The way not taken drops it, so that `deadc_16 \|\| 0de_16` finds no `\|\|`, as on the base under walk |  |
| 2 | F-406 | c6 | detail | evidence | stays | The one library's `FortressLibrary` holds the overload methods `numerator{...}` and `denominator{...}` |  |
| 4 | F-406 | c7 | property | claim | move F-225 | A comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait (F-408) |  |
| 2 | F-154 | c4 | history | evidence | stays | Observed for a mismatched `DOT` (R-254) and in a probe of the model's sized declarations, where a `try` caught nothing. |  |
| 2 | F-155 | c4 | history | evidence | stays | The probe's rank-specialised `×` passes its own pair, then is refused beside the library's `MultiplicativeRing.×` (R-341). |  |
| 2 | F-156 | c3 | plan | requirement | stays | Such an operation belongs in the library (the skill's `library.md`). |  |
| 2 | F-156 | c4 | detail | evidence | stays | Read by a search of `Library/*.fsi`. |  |
| 2 | F-157 | c3 | history | evidence | stays | The override was measured under walk only. |  |
| 2 | F-158 | c6 | detail | condition | stays | The factories are `tabulatedArray1` to `tabulatedArray3` and `tabulatedVector`. |  |
| 2 | F-159 | c1 | history | evidence | move F-229 | In probes of 2026-09-29, a generic factory selected an `RR64`-only store through a witness `typecase` whose branch result was cast, on both paths. |  |
| 2 | F-159 | c3 | detail | history | cut | The probes declared their own `Arr[\T\]`, `DStore` and `BStore`, and used the prelude for compiled runs. |  |
| 2 | F-159 | c4 | history | requirement | move F-229 | The compiled checker refused the uncast body, typed `OR(DStore,BStore[\T\])`, and accepted it with the branch result through `cast[\Arr[\T\]\]`. | the cast the checker needs |
| 2 | F-159 | c5 | history | evidence | move F-229 | Both paths then gave `DStore` at `RR64` and `BStore` at `ZZ32`. |  |
| 2 | F-159 | c6 | history | condition | move F-229 | A plain `RR64` factory beside the generic one was accepted by the checker and dispatched to the plain one; walk refused that pair at load. |  |
| 2 | F-159 | c7 | plan | evidence | move F-229 | Walk's present load check (F-27) has not been run on that pair. |  |
| 2 | F-159 | c9 | plan | requirement | move F-229 | It bears on array decision A, how a number array gets its unboxed store, which is open (P-85). | the pointer to P-85 |
| 2 | F-159 | c10 | history | evidence | move F-229 | No gated test holds it, and the probes are in the history before `84aef6a4f`. |  |
| 4 | F-229 | c4 | property | condition | stays | `Number` and `AnyIntegral` get a plain array, since `Vector[\Number,n\]` is not well-formed (F-151). |  |
| 4 | F-229 | c6 | property | condition | stays | Under walk a type parameter inferred from a `ZZ32`, `ZZ64` or `RR64` value is that type, so it gets a vector. |  |
| 2 | F-229 | c7 | history | requirement | stays | The witness is of the result type because a witness of the element type failed while walk's `ZZ32` values were of a native object `Int`, now gone (R-722). | why the witness is of the result type, which may now change |
| 2 | F-284 | c3 | detail | evidence | stays | `Generator22D.fss:144`, `:145`, `:150`; `opr-overview.tex:125-128`. |  |
| 4 | F-317 | c2 | property | claim | stays | The comment says a static checker loses a sized argument's rank and size in the block's result. |  |
| 2 | F-317 | c4 | plan | requirement | stays | So a claim of the team's intent on per-type array storage cites that commit. |  |
| 2 | F-317 | c5 | detail | evidence | stays | Read by `git blame` and `git show`. |  |
| 2 | F-361 | c1 | history | history | cut | In a scratch tree on `832f7d0d91`, the merge of five number traits with their objects kept the checker count and distance at 0 and microGPT's quick checks passing. |  |
| 2 | F-361 | c2 | detail | history | cut | The merge touched 12 files, the library and 78 lines of walk's Java, no checker or code generator file and no model line. |  |
| 2 | F-361 | c3 | history | history | cut | Of 830 `testSystem` tests 829 passed, and `XXXGenericBesidePlainReturnParam` passed for a wrong reason (R-550, R-998). |  |
| 2 | F-361 | c4 | history | history | cut | Two other gaps were widened: R-997 and R-542. |  |
| 2 | F-361 | c5 | history | history | cut | On that code a `typecase` arm naming a removed object matched every value (R-959). |  |
| 2 | F-361 | c7 | history | history | cut | Measured once; no test holds it; the compiled tests and `testFast` were not run. |  |
| 2 | F-165 | c1 | history | claim | stays | The repository is a 2018 fork of `sirinath/fortress` | the opening's claim |
| 2 | F-165 | c2 | history | claim | stays | `main` descends from `8fe1daa8f`, which copied a third-party Java 9 port onto the team's last commit, `a874948ac` |  |
| 2 | F-165 | c5 | plan | requirement | stays | `lineage.md` lists what can go with no change of behaviour: that fix, replaced by `clean-ladder`'s two-line repair, and the port's dead jars, dead files and cosmetic edits |  |
| 2 | F-165 | c6 | history | claim | stays | The branch `clean-ladder` (`8332bd34f`) rebuilds on `a874948ac` without the port and never replaced `main` |  |
| 2 | F-166 | c2 | history | claim | stays | The restart, `Documentation/Specification/`, was never adopted |  |
| 3 | F-167 | c6 | defect | condition | stays | Except `Nothing[\String\]` on the compiled prelude (R-331) | a departure that the specification's entry names |
| 3 | F-167 | c8 | defect | condition | stays | The checker does not refuse an object that extends two instantiations differing only in a `bool` argument (R-406) | a departure that the specification's entry names |
| 3 | F-167 | c9 | defect | condition | stays | Nor one that extends two instantiations of one trait where one argument is the object's own static parameter (R-414) | a departure that the specification's entry names |
| 2 | F-170 | c5 | detail | evidence | stays | The two examples that built `ZZ64` ranges run over ℤ32, and `ant testSpecData`, a gate step, runs both (F-114) |  |
| 3 | F-171 | c7 | defect | condition | stays | Walk overflows its stack on a bare type variable listed (R-407) | a departure that the specification's entry names |
| 3 | F-171 | c8 | defect | condition | stays | The checker checks only the closed trait's immediate subtypes (R-487) | a departure that the specification's entry names |
| 3 | F-171 | c9 | defect | condition | stays | The checker reads the clause in the subtrait's own type-variable names (R-489) | a departure that the specification's entry names |
| 3 | F-171 | c10 | defect | condition | stays | The checker finds extenders by the simple text of a name (R-490) | a departure that the specification's entry names |
| 3 | F-173 | c7 | defect | condition | stays | The compiled prelude lacks the coercion of `NN32` into `ZZ64`, so a `ZZ32` and an `NN32` instantiate at `ZZ`; no callout names this (R-442, `XXXInferPromoteNN32`) | a departure that the specification's entry names |
| 3 | F-173 | c8 | defect | condition | stays | The callouts at `inference.tex:285-347` and `:448-512` give walk's departures, such as the return type `BottomType` of a function expression that declares none (R-587) | a departure that the specification's entry names |
| 4 | F-174 | c5 | property | condition | stays | The more specific one's return type must be a subtype of the other's with static parameters matched by position, so the checker refuses an override whose return type reorders them (R-398, fixed) | how an implementation follows the specification's rule |
| 4 | F-174 | c7 | property | condition | stays | Both paths refuse such an overload: the checker in `OverloadingChecker.checkBoundAny`, walk since R-534's fix | how an implementation follows the specification's rule |
| 4 | F-174 | c9 | defect | condition | stays | The checker refuses a generic declaration beside a plain one over a tuple of object types (R-1048) | a departure that the specification's entry names |
| 3 | F-174 | c10 | defect | condition | stays | The code generator fails on two generic declarations whose bounds differ (R-537) | a departure that the specification's entry names |
| 3 | F-174 | c11 | defect | condition | stays | Walk refuses at load the 2019 paper's valid set over an array list and a list (R-539) | a departure that the specification's entry names |
| 3 | F-174 | c12 | defect | condition | stays | Walk fails on two generic functional methods one of whose declared domains lies inside the other's: refused at load without static parameters, stopped at an extending object's first instance with them (R-779, R-780) | a departure that the specification's entry names |
| 3 | F-176 | c9 | defect | condition | stays | When walk infers a size parameter from a call's argument type, it matches a numeral and binds a name, and solves no size written as an operation, read in `IntNat.unifyStaticArg` and observed in R-767 |  |
| 2 | F-176 | c10 | detail | evidence | stays | Source: `types-vals-vars.tex:49-62` and the grammar's `IntExpr` |  |
| 4 | F-223 | c2 | property | condition | stays | The compiled checker applies it to functional methods wherever their `self` parameters stand, abstract ones included, with its message naming the first declaration's domain | how an implementation follows the specification's rule |
| 4 | F-223 | c3 | property | condition | stays | It checks symbolic operators too (F-281): `opr \|\|(self, y: S)` beside `opr \|\|(x: S, self)` is refused | how an implementation follows the specification's rule |
| 4 | F-223 | c4 | property | condition | stays | Walk refuses at load such a pair of two generic declarations whose parameter types mention their static parameters, as `dup[\T\](x: Box[\T\])` beside `dup[\U\](x: Box[\U\])` | how an implementation follows the specification's rule |
| 4 | F-223 | c5 | property | condition | stays | Walk refuses too a generic declaration beside one whose parameter types are its bounds, with its message | how an implementation follows the specification's rule |
| 2 | F-272 | c4 | detail | evidence | stays | In the rung's probe, with the traits renamed `S32`, `S64`, `S128`, the revised example ran on both paths: `f(S32Of)` chose `f` on `S64` and gave 1 |  |
| 2 | F-272 | c6 | history | evidence | stays | R-394, fixed, names `tests/CoercionMostSpecificRungC.fss`, a walk test of the choice over three traits of the example's shape, each excluding both others |  |
| 4 | F-273 | c6 | property | condition | stays | The dispatch paragraph's callout says both paths take the argument's run-time type there instead; walk always will, having no static types (P-48) |  |
| 3 | F-273 | c7 | defect | condition | stays | The compiled path does so because its dispatcher is not given the call's static type (R-538, `XXXGenericInstanceUnfixed`) | a departure that the specification's entry names |
| 3 | F-273 | c8 | defect | condition | stays | The compiled path does not yet run the paragraph's second example, a generic declaration beside a plain one, reached through an argument of static type `Any` (R-496) | a departure that the specification's entry names |
| 4 | F-319 | c7 | property | condition | stays | The team's restart's `operator-overview.tick` still says both comparisons raise | the restart differs |
| 2 | F-319 | c8 | history | condition | stays | The rung that revised `Specification/` left the restart as the team wrote it, outside its files (batch 26's rung S) |  |
| 2 | F-359 | c1 | history | claim | move F-388 | The prelude's built-in number types were objects when first written: `object ZZ32 extends Number`, with `ZZ64`, `RR32` and `RR64`, of 2009-03-03, the shape of the interpreter's library | the team's design history, evidence of its intent |
| 2 | F-359 | c2 | history | claim | move F-388 | They became traits on 2009-03-30, to nest them and to hold the literal objects, and stayed traits when the tower was flattened on 2009-08-31; later built-in types followed the pattern | the team's design history, evidence of its intent |
| 4 | F-359 | c3 | property | evidence | move F-388 | Both reasons are gone from both libraries | evidence of the team's intent, goes with the merge |
| 4 | F-359 | c4 | property | evidence | move F-388 | A paper on the mapping calls the hand-written classes that carry these traits at run time special cases "for the time being" (`TypeMapping.tex:91-92`), and gives as the rule that a trait is an interface and an object a final class | evidence of the team's intent, goes with the merge |
| 4 | F-359 | c5 | property | evidence | move F-388 | The plan for unboxing (`Unbox.java`) is written over objects and `comprises` clauses and has no case for an open trait | evidence of the team's intent, goes with the merge |
| 2 | F-359 | c7 | detail | evidence | move F-388 | Read in the history and the texts, with a `git log -S` command |  |
| 4 | F-371 | c3 | property | evidence | stays | The Working Draft's chapter on whole-program inference is a heading and notes (F-169) |  |
| 4 | F-371 | c4 | property | evidence | stays | The 2012 restart's chapter is a heading, and the type group's papers infer only a call's type arguments and write every parameter type |  |
| 3 | F-371 | c5 | defect | requirement | stays | So R-405's gap, and a parameter whose type only its uses could give, as in the overview's `f(x) = x^2 + sin x - cos 2 x`, have no design of the team to build |  |
| 2 | F-371 | c7 | detail | evidence | stays | Read in the specification, the restart and `Papers/`; not searched: the 2012 patents, the printed 1.0 alpha and beta, and an email of 2007 |  |
| 2 | F-182 | c4 | history | evidence | stays | The rows observe walk; compiled, the type alias was observed to stop alike, the other two by reading. |  |
| 3 | F-183 | c5 | defect | condition | stays | A native helper cannot take a Java array, since the wrapper generator skips such methods. | why the vectors are hand-written |
| 2 | F-184 | c2 | detail | evidence | stays | `b: Box[\ZZ32\] = Box` fails as an ill-formed type, and a bare `Empty` as an argument or a field's default as `T is not in the kind env`. |  |
| 2 | F-185 | c2 | detail | evidence | stays | `tests/` shares no file name with `compiler_tests/`, and its 11 names shared with `other_compiler_tests/` are other programs. |  |
| 2 | F-185 | c5 | detail | claim | stays | By the map's one count, 121 `.fss` files run in no test, and some directories are orphaned. |  |
