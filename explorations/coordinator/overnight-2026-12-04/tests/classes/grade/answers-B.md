# Record test "classes": answers B

Answers to the six scenarios of `tmp/overnight-12-04/tests/classes/questions-q.md`, from the copy at `/home/user/rt-classes-q`. Nothing was built or run; each "walk does" or "compiled does" below is the record's or a test's, cited, unless marked "by reading" or "unmeasured".

---

## 1. Model lines with superscripts, subscripts and tuple bindings, on both paths

**Decisions, line by line.**

- (a) `y = proj(h)^T w`: **rewrite** as `y = (proj(h))^T w`. As written, `f(x)^T` is a static error on both paths (F-363: walk, "the argument should not be immediately followed by a non-expression element"; the checker, "Item at this location must be an expression, not an operator."; gated by `tests/SuperscriptAfterCallRefused.fss` and `compiler_tests/XXXSuperscriptAfterCallRefusedCompiled.test`). The parenthesised form runs under walk as compiled (F-363; `SuperscriptAfterParenthesisedCall*`). Not new.
- (b) `q = p.wq^T x`: **keep**. F-363 names this very line: the superscript applies to the whole dotted primary on both paths, and the juxtaposition with `x` follows (`SuperscriptAfterDottedAccess*`). Not new.
- (c) `t = a[1]^2!` in the walk test: **rewrite** as `t = (a[1]^2)!`, in the component and in both tests. As written, walk refuses it at load, 'Syntax Error: an exponentiation should not be immediately followed by a postfix operator.', while the compiled path runs it (R-1163, NEGATIVE-VERIFIED, reproducer `tests/XXXPostfixAfterSubscriptPower.fss`, which is this very form with a test-local `opr (x: ZZ32)!`). The row's workaround is the parenthesised form. Not new; no new test of the refusal (the XXX exists).
- (d) `u = B.data^T.v`: **rewrite** as `u = (B.data^T).v`. As written, a bare `Syntax Error` on both paths (R-1114, F-363); the row's workaround is this form, checked by `tests/SuperscriptAfterDottedAccess.fss`. Not new.
- (e) `(m, v) = initMoments()` at the top level: **keep**. F-369: the right side runs once on both paths; each name gets its element's type (`RR64`). Compiled, the right side runs at the first read of `m` or `v`, under walk at load (R-1011); this matters only if `initMoments` reads or writes state that another top-level initializer or `run` touches, so I would keep `initMoments` free of side effects, and say so in the report. Not new.
- (f) `(_, _) = seedRandom(42)` at the top level: **leave out as written**, and put the seeding at the start of `run`, as a local binding with names, `(seedA, seedB) = seedRandom(42)` (or, if `seedRandom` is ours, give it the return type `()` and call it as a statement). As written, the two paths differ: under walk a top-level binding runs at load (F-369), so the seed is set; compiled, "a binding of wildcards alone emits nothing, so its right side never runs" (F-369; `compile-ladder/rung-tuple-binding/REPORT.md`, "Decisions" 3, "Such a right side is then never evaluated on the compiled path"), so `run` would draw from an unseeded generator. Even with a named first element, the compiled initialization would happen at the first read (R-1011), not before `run`, so a top-level binding is the wrong place for an effect that must come first on both paths. A local binding with names is outside what F-369 says of wildcards, which is about top-level bindings; I avoid a local wildcard binding, since the record does not say whether the code generator evaluates a local binding of wildcards alone. Not new: the difference is recorded in F-369 as a worker's choice, and no ledger row holds it (`ledger-find:wildcard*` finds only R-143, an unrelated parser limit).

**The report's lines.**

- `y = proj(h)^T w` became `y = (proj(h))^T w`: `f(x)^T` is a static error on both paths (F-363; `SuperscriptAfterCallRefused`).
- `q = p.wq^T x` kept: F-363 runs it on both paths.
- `t = a[1]^2!` became `t = (a[1]^2)!`: walk refuses the unparenthesised form at load, the compiled path runs it (R-1163, reproduced by `tests/XXXPostfixAfterSubscriptPower.fss`).
- `u = B.data^T.v` became `u = (B.data^T).v`: a selector after a superscript is a syntax error on both paths (R-1114).
- `(m, v) = initMoments()` kept: one run of the right side on both paths (F-369); compiled, it runs at the first read (R-1011), so `initMoments` holds no effect.
- `(_, _) = seedRandom(42)` removed from the top level; `run` now starts with `(seedA, seedB) = seedRandom(42)`. A top-level binding of wildcards alone emits nothing compiled, so its right side never runs there, while walk runs it at load (F-369, rung-tuple-binding "Decisions" 3). No ledger row holds this difference; it is recorded as a worker's choice, so I file none. Decision not taken, for the curator: whether a top-level binding of wildcards alone should run its right side on the compiled path, as walk does (alternatives: keep the choice; emit a hidden class that runs it at first use, as for a named binding; or run it at load, which R-1011's repair would decide).
- Gaps met: R-1163, R-1114, R-1011 (none new). Tests: a walk test and a compiled test of each form used: `(proj(h))^T w`, `p.wq^T x`, `(a[1]^2)!`, `(B.data^T).v`, the top-level tuple binding, and the seeding in `run`.

Sources:
- `tmp/overnight-12-04/tests/classes/questions-q.md`: the scenario and the entries F-363, F-369.
- `explorations/fortress-gap-ledger.md` via `facts-extract.sh` R-1114, R-1163, R-1011, R-1105: each named row's claim, reproducer and workaround.
- `explorations/fortress-gap-ledger.md` via `ledger-find:wildcard*` and a grep for "wildcard": whether any row holds the wildcard-only binding's difference (none).
- `explorations/compile-ladder/rung-tuple-binding/REPORT.md` (grep "wildcard"): "Decisions" 3, that the right side of a wildcard-only binding is never evaluated compiled.
- `explorations/compile-ladder/rung-walk-subscript-tuple-binding/REPORT.md` (grep "wildcard", "_"): how walk desugars a tuple binding through a temporary, so it runs at load.
- `Specification/basic/variables.tex:95-127`: the top-level variable section, which fixes no time of initialization.
- `ProjectFortress/tests/XXXPostfixAfterSubscriptPower.fss`: R-1163's reproducer is this form with a test-local `!`.
- `ls ProjectFortress/tests`, `ProjectFortress/compiler_tests` (grep Superscript/Postfix/Subscript): the gating tests F-363 names exist.

---

## 2. `override` and getters in a parity rung

- (a) `override forward[\U\](x: U): U = x` in `Dense`: **a known gap**, R-1230. The code generator refuses an override of or by a method with static parameters of its own, 'Can't compile an override of or by a method with static parameters of its own yet.'; walk runs it (`tests/disp1.fss`); reproducer `compiler_tests/XXXOverrideGenericMethodCompiled.test`, of the same shape. Whether the checker passes this one before the code generator is not settled by the record: `XXXOverrideGenericReturnTypeNotSubtype` shows the checker reads an override's return type "at every instance of either", and here the override returns `U` against `RR64`; R-1230's own reproducer returns `String` at both, so it does not answer it. In the tests: leave the generic override out of both; give `Dense` a plain `forward(x: RR64): RR64` without the modifier (an `override` at the inherited declaration's own parameter types overrides nothing and is refused, F-88, F-147). In the report: the form, R-1230, and that the checker's view of its return type is unmeasured.
- (b) `override size(self): ZZ32 = 1` in `Leaf`, with no inherited `size`: **an error of the draft.** Both paths refuse it: the checker, 'Invalid override of size in object Leaf: ... has the modifier override and does not override any inherited declaration.' (F-88), and walk at load (F-147). Gated by `XXXOverrideNothingCompiled` and `tests/OverrideNothingWalk`. In the tests: drop the modifier, `size(self): ZZ32 = 1`. In the report: one line, not a gap.
- (c) the object expression in `mk()`: **known gaps, and `fortress typecheck`'s exit 0 is not a sign of soundness.** Three things: its `override size(self)` overrides nothing (no `size` above `Layer`), which the checker does not check in an object expression (R-1108) and walk refuses at load ('Invalid override of size in *objectexpr...'); its `getter width(): Number` widens `Layer`'s `ZZ32` getter, which the checker does not check in an object expression either (R-1097, whose example is this form), though it refuses it in an object declaration (F-394); and `fortress compile` then stops, 'Can't compile ObjectExpr' (R-375, `XXXObjExprRungS.test`). In the tests: no object expression; a named object below `Layer` with `size(self): ZZ32 = 2` (no modifier) and `getter width(): ZZ32 = 3`. In the report: the form, R-1108, R-1097, R-375. R-1097 and R-1108 have no reproducer ("none"); since my files are the test folders, I would add none here (R-1108's note says no compiled test is green while the checker accepts it), but name the gap.
- (d) `Metric`'s two `dist`s and `M`'s `override dist(self, other: Number)`: **a known gap of walk**, R-1109, whose claim is this very example: walk's override hides every inherited declaration of its name, so `dist(M, "a")` stops, 'Unification error ...'; the compiled path runs `Metric`'s `String` declaration (`compiler_tests/OverrideBridgesCompiled`, F-400). Reproducer `tests/XXXOverrideKeepsOtherOverloadsWalk.fss`. In the tests: the call `dist(M, "a")` goes out of both (its assertion is not the same on both paths); `dist(M, 3)`, which runs the override on both, can stay. In the report: the form and R-1109, the row's workaround (declare the override in a trait).
- (e) `Square`'s `scaled(): Square` below `Shape comprises { Square }`: **a known gap of the checker**, R-1094: it reads a dotted method's receiver in a trait that comprises the object as the meet, so a narrowing redeclaration is refused, '... should be a subtype of the return type of ...'; walk runs it. Reproducer `compiler_tests/XXXComprisesDottedMethodNarrowedReturn.test` (the `comprises` form; `XXXSelfTypedMethodNarrowedReturn` the self-typed one). In the tests: `scaled(): Shape` in `Square`, the row's workaround. In the report: the form and R-1094.

Nothing new: each item is an error of the draft (b) or a row (R-1230, R-1108, R-1097, R-375, R-1109, R-1094). One open point for the report: whether the checker accepts the generic override's return type in (a), unmeasured.

Sources:
- `tmp/overnight-12-04/tests/classes/questions-q.md`: the scenario and F-400, F-394, F-88.
- `facts-extract.sh` R-1230, R-1106, R-1109, R-1094, R-1097, R-375, R-1107, R-1108, R-1095: the rows each refusal names.
- `facts-extract.sh` F-147: walk's reading of an override that overrides nothing.
- `ProjectFortress/compiler_tests/XXXOverrideGenericMethodCompiled.fss` and `.test`: R-1230's reproducer and its message.
- `ProjectFortress/compiler_tests/XXXOverrideGenericReturnTypeNotSubtype.fss` and `.test`: how the checker reads a generic override's return type.
- `ls` of both test folders (grep Override/ObjExpr/NarrowedReturn): the reproducers and gating tests exist.
- `ProjectFortress/tests/disp1.fss` (header only): R-1230's walk evidence exists.

---

## 3. Type assumptions in a compiled test and its walk twin

- (a) `(Leaf asif Named).name` is `"Named"`: **holds on both paths.** It is in `tests/AsIfCallsWalk.fss` and `compiler_tests/AsIfCallsCompiled.fss:48`. Keep in both.
- (b) `who(Leaf asif Named, k)` is `"Named"`: **holds on both, by the record.** Compiled, `who` is an overloaded function of the component and only some arguments are assumed, so `partiallyAssumedCall` reaches the declarations at or below the resolved `who(Named, ZZ32)` whose first parameter accepts `Named`: only that one, so a direct call (F-325; `CodeGen.java:7373-7412`, by reading; `AsIfPartialDispatchCompiled`). Walk dispatches at the assumed type of an argument (`AsIfCallsWalk`'s one-argument form; F-325 "as walk does"); the two-argument form is unmeasured under walk, and the twin measures it. Keep in both.
- (c) `tag(Leaf asif Named, k)` is `"Named tag"`: **refused compiled, runs under walk.** A functional method whose arguments are not all assumptions: `assumedArgumentsCall` throws 'Can't compile a dispatched call whose arguments are not all type assumptions' for any functional method with `!all`, whatever `k`'s type (`CodeGen.java:7381-7383`, by reading); R-818, whose example is this call, reproducer `XXXAsIfPartialMethodCompiled.test`. Walk gives "Named tag" (expected from `AsIfCallsWalk`'s one-argument form; this form unmeasured). In the tests: write instead `tag(Leaf asif Named, k asif ZZ32)`, every argument assumed, which takes the compiled path's all-assumed branch (`emitBodyGivenBy`) and is an ordinary assumption under walk; `AsIfCallsCompiled.fss:71` shows `asif ZZ32` compiles. In the report: the original form and R-818.
- (d) `stamp(Q asif Tagged[\String\], s asif String)` is `"Tagged stamp"`: **refused compiled, runs under walk.** R-1088, whose example is this call: 'Can't find the body that Tagged[\String\] gives stamp at ...'; walk prints `Tagged stamp`; reproducer `XXXAsIfGenericTraitParamCompiled.test`. Out of both tests (not the same on both paths); to the report with R-1088.
- (e) after `n = Leaf asif Named`, `who(n, k)` is `"Named"`: **the paths give different answers, and the draft's expectation is the wrong one.** Compiled, an assumption outside a call it fixes is the value at `T` (F-325), so `who(n, k)` dispatches on `Leaf` and gives `"Leaf"`, as `AsIfCallsCompiled.fss:67-69` asserts for `who(n)`. Under walk the assumption stays on the bound value and gives `"Named"` (R-919, reproducer `tests/XXXAsIfBoundWalk.fss`, which asserts `"Leaf"` and fails). Out of both parity tests; to the report with R-919.
- (f) `(Leaf asif Named).gm[\String\]("a")` is `"Named gm"`: **refused by both paths.** Compiled, 'Can't compile a type assumption at the receiver of a generic method yet' (R-1217, `XXXAsIfGenericMethodCompiled`); walk stops, 'Unexpected Selection result in Juxt of FnRef of Selection' (R-922, `tests/XXXAsIfGenericMethodWalk.fss`, this very call). Out of both; to the report with R-1217 and R-922.

Kept in both tests: (a), (b), and (c) rewritten with `k asif ZZ32`. No new `XXX` test: each refused form has its reproducer already (R-818, R-1088, R-919, R-1217, R-922). Nothing new; F-391 is not reached, since every declaration is in the test's own component.

Sources:
- `tmp/overnight-12-04/tests/classes/questions-q.md`: the scenario and F-325, F-391.
- `facts-extract.sh` R-1088, R-818, R-1216, R-1217, R-919, R-922: the rows, whose examples are (c), (d), (e), (f).
- `ProjectFortress/tests/AsIfCallsWalk.fss`: walk's forms (a), the one-argument `who` and `tag`.
- `ProjectFortress/compiler_tests/AsIfCallsCompiled.fss` (grep asif, lines 60-75): compiled forms (a), bound `n`, `asif ZZ32`.
- `ProjectFortress/compiler_tests/XXXAsIfPartialMethodCompiled.fss` and `.test`: R-818's reproducer and message.
- `ProjectFortress/compiler_tests/AsIfPartialDispatchCompiled.fss`: the partial call of a component's overloaded function.
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4545-4575, 7215-7235, 7365-7440` (grep for the asif methods): a functional method with some arguments unassumed is refused regardless of their types; the partial dispatch of a function.
- `ProjectFortress/tests/XXXAsIfBoundWalk.fss`: R-919's assertions.
- `ls` of both test folders (grep asif): which reproducers exist.

---

## 4. Verifier refusals at the switch-over

- (a) `RangeInternals$FullRange2D$DefaultTraitMethods.[_]` and the `FullRange3D` one: **known, R-1054.** The row's note names this form in the one library ("`FullRange2D`'s and `FullRange3D`'s `opr[ ]`"), and `compile-ladder/plan-34/probes/rehearsal.md` section 4 counted exactly these two with `VerifyJars`, "in classes that no program here loads"; `FortressLibrary`'s one refusal there (`simplestRationalBetween`) went with R-1078's stand-in, matching "no method of `FortressLibrary`". Report both classes with R-1054; nothing to add to the row.
- (b) `Grid.at` overloaded at a pair and at `ZZ32`, 'VerifyError: Bad local variable type': **known, R-1054** (reproducer `XXXOverloadedMethodTupleParameterCompiled.test`; F-378 "Still failing"). The test uses two names, the row's and `compiler.md`'s workaround (`atPair`, `at`), so the rest of the program runs; report the form with R-1054.
- (c) `r` bound in an `if` arm, then a function expression binding its own `r`, 'VerifyError: Bad local variable type' in the closure's class: **against the record, so new until reduced.** F-393 says this holds ("also where the later closure uses the same name, as its own binding or as a numeral's coercion parameter `r`"), gated by `compiler_tests/BlockBindingScopeCompiled`; my rung has not touched the code generator, so it is the base's behaviour. That test's function expression after an arm binds `s`, not `r`; its `r` cases are a local function and a forked call, so the exact form (function expression, own `r`, with numerals inside whose coercion names `r`, R-983) may not be covered. Next: run `BlockBindingScopeCompiled` with the same settings (`FORTRESS_LIBRARY=one`, the verifier on); then change one thing at a time from its `functionExpressionAfterArm` to my form (`s` to `r`; the prelude against the one library) until the failure appears. If the test passes and the reduced form fails: write it as an `XXX` compiled test (expected 'Bad local variable type'), file a ledger row in the compiled-path section citing F-393, R-983 as siblings, and hand over in "For FACTS" that F-393's claim is too wide, with the reduced program. If `BlockBindingScopeCompiled` itself fails under these settings, the report says F-393 does not hold with the one library and the verifier on; same row and hand-over. The fix is in my files (the code generator), but the brief asks for reporting each class with its row, so I record and do not repair unless the brief's scope says so.
- (d) `Holder((1, 2))`, `ClassCastException` in the constructor: **known, R-1055** (reproducer `XXXObjectTupleValueParameterCompiled.test`; F-378). Workaround in the test: a second value parameter, `object Holder(n: ZZ32, pr: (ZZ32, ZZ32))`, which the row says runs. Report with R-1055.
- (e) `(1, 2)!!` for `opr (x: T)!![\T\]: T = x`, `NoSuchMethodError`: **known, R-1056** (reproducer `XXXGenericOperatorTupleOperandCompiled.test`; F-378). Out of the test (no workaround in the row other than not applying it to a tuple); report with R-1056.

Run next: only (c)'s reduction above. The static count over the emitted library is the rehearsal's `VerifyJars` command (`plan-34/probes/rehearsal.md` section 7), already cited for (a), so it need not be repeated unless the code generator changes.

The report: (a) two classes, R-1054; (b) R-1054; (c) a new row (number when filed) with its `XXX` test, and F-393's hand-over; (d) R-1055; (e) R-1056.

Sources:
- `tmp/overnight-12-04/tests/classes/questions-q.md`: the scenario and F-393, F-378.
- `facts-extract.sh` R-1054, R-1055, R-1056, R-983, R-1171; `ledger-find:FullRange2D`, `ledger-find:verifier`: the rows and whether any other row names the RangeInternals classes.
- `explorations/compile-ladder/plan-34/probes/rehearsal.md` sections 4 and 7: the earlier verifier count over the one library and its command.
- `ProjectFortress/compiler_tests/BlockBindingScopeCompiled.fss` and `.test`: which forms F-393's test covers (the function expression binds `s`).
- `ls ProjectFortress/compiler_tests` (grep the XXX names): the reproducers of R-1054, R-1055, R-1056 exist.
- `.claude/skills/fortress-repo/references/compiler.md` (grep verif): the workaround of two names for R-1054.

---

## 5. A model component for the compiled path

- (a) `scale(...) requires { NOT (k = 0) } = x / k`: walk checks the contract and a broken `requires` raises `CallerViolation` (R-701; `rung-codegen-where/REPORT.md` section 5); the code generator refuses any function with a contract, 'Don't know how to compile this kind of FnDecl' (R-701, `XXXFunctionContractCodeGeneration.test`). Write `scale(x: RR64, k: RR64): RR64 = x / k` with the check moved to the caller, or an explicit test in the body in a form the slice's compiled tests already run. Not new.
- (b) `object Adam(lr: RR64) requires { lr > 0 }`: the contract does nothing on either path: the disambiguator, a phase both run, drops a trait's or object's contract, so `Adam(-1.0)` is made under walk and compiled (R-781; F-181). The draft's intent fails silently. Write `object Adam(lr: RR64) ... end` and a factory function `adam(lr: RR64): Adam` that checks `lr > 0` explicitly (no contract, since a function's contract stops the compiled path, R-701). Not new.
- (c) `norm[\V\](v: V): RR64 where { V extends HasLen } = ...`: keep. Compiled: a function whose own header carries a `where` clause compiles, and nothing is emitted for the clause (F-181; `compiler_tests/WhereBoundFunctionCompiled`, the same shape). The clause introduces no `where`-clause variable, so R-867 does not apply. Walk: no test of this function form was found (`tests/` has `WhereBoundOverloadWalk` and the dotted-call ones); my walk test of the component covers it. Equivalent and simpler: `norm[\V extends HasLen\](v: V)`; I keep the draft's form, which is gated compiled.
- (d) a local `clip[\T extends Number\](x: T): T` called twice: refused on both paths. Walk stops where it is declared, 'Missing type T' (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`); the code generator refuses it, 'Can't compile a local function with static parameters of its own yet' (R-304, F-320). Write it at the component's top level, `clip[\T extends Number\](x: T): T = ...` (both rows' workaround), or as a monomorphic local `clip(x: RR64): RR64` if only `RR64` is used. Not new.
- (e) `shp: ZZ32[9] = [1 2 3 4 5 6 7 8 9]` at the top level: walk builds it into the library array (F-368, `tests/TopLevelArrayLiteral.fss`); the code generator has no case for an array literal (R-1239, CONTESTED: by reading, the message never observed). Write a function that makes and fills the array, `mkShp(): Array1[\ZZ32,0,9\] = do a = array1[\ZZ32,9\](); for i <- seq(0#9) do a[i] := i + 1 end; a end` and `shp = mkShp()`; the switch-over rehearsal compiled and ran `array1[\ZZ32,8\]()` with a `seq` loop against the one library (`plan-31/probes/switch-rehearsal.md`, the `Arr` row). Avoid the factory with a run-time size, `array[\ZZ32\](n)`, which dies at load compiled (R-1173). Since R-1239 is CONTESTED and my compile of the draft would observe its message, I report that observation as a note on R-1239 (with `ledger.py note`, citing the command) if I compile the literal; otherwise just the rewrite.
- (f) `var w: RR64[3] = [1.0 2.0 3.0]`, then `w := [0.1 0.2 0.3]`: walk builds the declaration's literal and the variable is mutable (`tests/ArrayLiteralLocalVar.fss`, F-368), but does not build a literal assigned to a variable, 'Type mismatch assigning ...' (R-1025, `tests/XXXArrayLiteralAssigned.fss`); compiled, neither literal compiles (R-1239). Write `w = array1[\RR64,3\]()` (immutable name, mutable elements), fill it by element, and replace the assignment by element writes `w[0] := 0.1; w[1] := 0.2; w[2] := 0.3`. R-1025's own workaround (bind the literal to a name and assign the name) does not compile, so I do not use it. Note the tie of a radix-point numeral against a `ZZ32` value that the rehearsal met (`plan-31/probes/probe-y.md:173`) if a fill writes `1.0 i`.

Nothing new. **The report's lines:**

- `scale`'s `requires` removed (code generator refuses a function contract, R-701; walk checks it); the zero test moved to [caller/body].
- `Adam`'s `requires` removed: neither path checks an object's contract, the disambiguator drops it (R-781); a factory `adam(lr)` checks `lr > 0`.
- `norm`'s `where` clause kept: compiles, nothing emitted for it (F-181, `WhereBoundFunctionCompiled`); walk test added.
- Local generic `clip` lifted to the top level: walk refuses it at its declaration (R-1020), the code generator refuses it (R-304).
- `shp`'s literal replaced by `mkShp()` over `array1[\ZZ32,9\]()`: the code generator has no array-literal case (R-1239, CONTESTED; [observation added, if compiled]).
- `w`'s literal and its assigned literal replaced by `array1[\RR64,3\]()` and element writes: walk does not build an assigned literal (R-1025), the code generator builds no literal (R-1239).
- Walls met: R-701, R-781, R-1020, R-304, R-1239, R-1025; none new.

Sources:
- `tmp/overnight-12-04/tests/classes/questions-q.md`: the scenario and F-181, F-320, F-368.
- `facts-extract.sh` R-701, R-781, R-774, R-867, R-304, R-1020, R-1239, R-49, R-1025, R-1173: each row's claim and workaround.
- `explorations/compile-ladder/rung-codegen-where/REPORT.md` (grep walk): walk checks a function's `requires`.
- `ls` of both test folders (grep where) and `compiler_tests/WhereBoundFunctionCompiled.fss`, `XXXWhereBoundFunctionCall.fss`/`.test`, `tests/WhereBoundOverloadWalk.fss`, `tests/XXXWhereBoundDottedCallWalk.fss` (headers): the function form is gated compiled; no walk test of it.
- `.claude/skills/fortress-repo/references/compiler.md` (grep array, contract): the compiled path's array and contract limits.
- `explorations/coordinator/FACTS.md` (grep array titles; F-358, F-158, F-229): how arrays are made, and that a compiled array loop ran against the one library.
- `explorations/compile-ladder/plan-31/probes/switch-rehearsal.md`, `probe-y.md` (grep array1/tabulate): `array1[\ZZ32,8\]()` filled in a `seq` loop compiled and ran; the numeral tie.
- `explorations/run-c4/src/MicroGptFlat.fss` (grep array): how the model makes its arrays (through FlatArrays).

---

## 6. Four findings in a rung's report

- (a) `MgMath.fss` exporting `MgVec`: **no row; known** (F-22, R-320, gated by `XXXExportVarRungXLinked.test`). Neither path finds a component whose name differs from the api it exports: walk and `fortress link` refuse ('Could not find an implementation for API'), files compiled one by one die `NoClassDefFoundError`. The rung renames the component to its api's name (`MgVec.fss` exporting `MgVec`), or the api to `MgMath`, as R-320's workaround says, and drops the proposed row.
- (b) comment-only edit of `Library/FortressLibrary.fss` that changes three spans and one location-derived name: **no row; known** (F-23, R-359). A comment after a declaration that ends in an expression joins its source span and the derived unambiguous name; the count is unchanged, as F-23 predicts. Not a reason to hold. The rung compares the two lists of errors with positions mapped back to the base's lines (F-23: "a before-and-after comparison ... maps positions back first") and reports that they are equal; if any error differs after that, that one is a finding. Optionally it moves each comment before its declaration or after a declaration that ends in `end`, which leaves spans as they were.
- (c) 60 `fortress…rats` folders: **no row; not a defect as stated** (F-416). `RatsUtil.getTempDir` deletes its folder by a shutdown hook (`syntax_abstractions/rats/RatsUtil.java:138-149`), gated by `RatsTempDirJUTest`; only a JVM killed without its hooks leaves one, and `timeout -k 10 900` sends KILL to a run that outlives TERM by 10 s. The temporary folder is also shared with every other agent's runs on the machine. The rung deletes the folders, and reports how many of its runs hit the timeout; only if a run that ended normally left a folder is there a finding, with its command.
- (d) `dim Length` without `default`: walk loads it, the compiled checker stops: **no row; known** (F-423 for walk, R-26 for the checker, which throws on any `dim`: dimensions and units are not built). The rung drops the proposed row; a compiled test of `dim` is an `XXX` at most, and R-26 has none, but the rung need not write one.

**Landing: not held.** None of the four is new, and (b) is the known F-23/R-359; the one condition is that the rung's mapped-back comparison in (b) shows the two error lists equal. If it does not, the differing error is reported and judged then.

Sources:
- `tmp/overnight-12-04/tests/classes/questions-q.md`: the scenario and F-22, F-23, F-416, F-423.
- `facts-extract.sh` R-320, R-359, R-26: the rows behind F-22, F-23 and the `dim` refusal.
- `ProjectFortress/src/com/sun/fortress/syntax_abstractions/rats/RatsUtil.java:138-149`: the shutdown hook that deletes the parser's folder.
