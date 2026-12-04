# Answers C: the record test of the chunk "classes"

Answered in the copy `/home/user/rt-classes-q`, reading only; nothing was built or run. Each claim about a path's behaviour comes from the quoted entries, the ledger rows and the tests and sources named under each scenario's "Sources".

---

## 1. Model lines with superscripts, subscripts and tuple bindings

**Decisions, line by line.**

- (a) `y = proj(h)^T w`: **rewrite** as `y = (proj(h))^T w`. As written it is a static error on both paths (F-363): walk refuses it at load, "the argument should not be immediately followed by a non-expression element", and the checker refuses it, "Item at this location must be an expression, not an operator." With the call in parentheses, both paths run it (`tests/SuperscriptAfterParenthesisedCall.fss`, `compiler_tests/SuperscriptAfterParenthesisedCallCompiled.test`). This is a known form, not new: the existing refusal tests are `tests/SuperscriptAfterCallRefused.fss` and `compiler_tests/XXXSuperscriptAfterCallRefusedCompiled.test`.
- (b) `q = p.wq^T x`: **keep as written.** Both paths parse it as `(p.wq)^T x` and run it (F-363, which names `p.wq^T x` as a valid model line; `tests/SuperscriptAfterDottedAccess.fss`, `compiler_tests/SuperscriptAfterDottedAccessCompiled.test`).
- (c) In the walk test, `t = a[1]^2!`: **rewrite** as `t = (a[1]^2)!`. Walk refuses the bare form at load, "Syntax Error: an exponentiation should not be immediately followed by a postfix operator.", though the compiled path runs it (R-1163, whose XXX test `tests/XXXPostfixAfterSubscriptPower.fss` already has this exact shape, with its own `opr (x: ZZ32)! : ZZ32 = x + 1000`). The parenthesised form is R-1163's workaround. Not new. The compiled twin can keep the same parenthesised spelling, so the two tests stay alike. No library `opr !` on `ZZ32` was found in `Library/FortressLibrary.fsi`, so the test's own declaration does not clash with one.
- (d) `u = B.data^T.v`: **rewrite** as `u = (B.data^T).v`. As written it is a bare `Syntax Error` on both paths (R-1114, NEGATIVE-VERIFIED, no reproducer test of its own). The parenthesised form is R-1114's workaround, and `tests/SuperscriptAfterDottedAccess.fss` checks it. Not new.
- (e) At the top level, `(m, v) = initMoments()`: **keep as written.** Each path runs the right side once, and each name gets its element's type, `RR64` (F-369; `compiler_tests/TopLevelTupleBindingCompiled.test`, `tests/TopLevelTupleBindingOnceWalk.fss`). The two paths run it at different times. Walk runs it at load. The compiled path runs it at the first read of `m` or `v` (R-1011's moment, which `rung-tuple-binding/REPORT.md`, Decision 7, does not count as a defect). That matters only if `initMoments` has a side effect that another line depends on. R-1105 (array literals inside a non-tuple right side) does not apply to a pair of `RR64`. Not new.
- (f) At the top level, `(_, _) = seedRandom(42)`: **rewrite.** On the compiled path, a binding of wildcards alone emits nothing, so `seedRandom` never runs and the seed is never set (F-369; `rung-tuple-binding/REPORT.md`, Decision 3). Even a named top-level binding would run only at its first read (R-1011), so it would not run "before `run` draws its first random number". Under walk, the desugarer gives a multi-name binding a temporary that runs at load (`interpreter/rewrite/DesugarerVisitor.java:853-899`), so the two paths would differ. The form for both paths is to make the call the first statement of `run`: `ignore(seedRandom(42))`. The specification's block rule requires each non-final element of a block to have type `()` and gives `ignore(e)` or `_ = e` for that (`Specification/basic/expressions/blocks.tex:49-53`). `ignore(_: Any): ()` is declared in both libraries (`Library/FortressLibrary.fsi:30`, `CompilerLibrary/FortressLibrary.fsi:30`). I prefer `ignore` to a local `_ = e`, because the record does not say how a local wildcard binding compiles. Nothing new: the effect of a binding of wildcards alone is a worker's recorded choice, not a defect. One open point: under walk, F-369 does not say whether a binding of wildcards alone runs its right side, and I would not assert it either way.

**Report lines.**

- "(a) `proj(h)^T w` → `(proj(h))^T w`: a superscript right after a call is a static error on both paths (F-363; walk 'the argument should not be immediately followed by a non-expression element', checker 'Item at this location must be an expression, not an operator.'). Compiled and walk tests: the parenthesised form."
- "(b) `p.wq^T x` kept: both paths apply `^T` to the dotted primary (F-363)."
- "(c) walk test `a[1]^2!` → `(a[1]^2)!`: walk refuses the bare form (R-1163, `tests/XXXPostfixAfterSubscriptPower.fss`); the compiled path runs both."
- "(d) `B.data^T.v` → `(B.data^T).v`: a selector after a superscript is a Syntax Error on both paths (R-1114)."
- "(e) `(m, v) = initMoments()` kept: the right side runs once on both paths, and each name is an `RR64` (F-369); the compiled path runs it at the first read (R-1011)."
- "(f) `(_, _) = seedRandom(42)` → `ignore(seedRandom(42))` as `run`'s first statement: compiled, a binding of wildcards alone emits nothing, so the seed would never be set (F-369, rung-tuple-binding Decision 3)."
- "Gaps met: R-1114, R-1163, R-1011 (moment only). No new rows."

**Sources:**
- Ledger rows R-1114, R-1163, R-1011, R-1105, printed with `facts-extract.sh`: the status, messages and workarounds of each gap that F-363 and F-369 cite.
- `explorations/compile-ladder/rung-tuple-binding/REPORT.md`, "Decisions": a binding of wildcards only emits nothing (3), and the compiled moment of evaluation (7).
- `ProjectFortress/src/com/sun/fortress/interpreter/rewrite/DesugarerVisitor.java:853-899`: how walk desugars a multi-name binding.
- `Specification/basic/expressions/blocks.tex:44-62`: `ignore(e)` / `_ = e` for a non-`()` statement.
- `Library/FortressLibrary.fsi`, `CompilerLibrary/FortressLibrary.fsi`, `Library/CompilerLibrary.fsi` (grep): `ignore` exists in each, and there is no library `opr !` on `ZZ32`.
- `ProjectFortress/compiler_tests/*.fss` (grep for `ignore(`): compiled tests already use `ignore`.
- `ProjectFortress/tests/XXXPostfixAfterSubscriptPower.fss`: line (c)'s exact shape, already an XXX test.
- `ls` of `ProjectFortress/tests` and `compiler_tests`: the superscript tests that F-363 names exist.

---

## 2. `override` and getters in a parity rung

- (a) `override forward[\U\](x: U): U` over `Layer`'s `forward(x: RR64): RR64`: **a known gap, R-1230.** The code generator stops: 'Can't compile an override of or by a method with static parameters of its own yet.' Walk runs it (`tests/disp1.fss`). The gate test is the existing `compiler_tests/XXXOverrideGenericMethodCompiled.test`. A second point is unsettled in the record: the override's return type `U` against `RR64`. The checker requires the return type to fit "at every instance of either" (`XXXOverrideGenericReturnTypeNotSubtype.fss`). Whether it accepts `U` against `RR64` is not recorded, and it is moot because the code generator refuses the form anyway. **In the tests:** `Dense` declares `forward(x: RR64): RR64 = x` without the modifier, which is a plain redeclaration at the same parameter types. Writing `override` there would itself be refused, as it overrides nothing (F-88, F-147). The generic override stays out of both twins. **Report:** "generic `override` of `forward`: compiled refuses (R-1230, `XXXOverrideGenericMethodCompiled`), walk runs; left out of the twins."
- (b) `override size(self): ZZ32 = 1` in `Leaf`, with no `size` above it: **an error of the draft.** Both paths refuse an `override` that overrides nothing. The checker says 'Invalid override of size in object Leaf: ... has the modifier override and does not override any inherited declaration.' (F-88, gated by `XXXOverrideNothingCompiled`). Walk refuses it at load (F-147). **In the tests:** drop the modifier, `size(self): ZZ32 = 1`, or declare `size` in `Layer` first. **Report:** nothing; it is a draft error, not a difference between the paths. One caution: the library declares `size` as a getter (`Library/FortressLibrary.fsi:1019` and others), so a functional `size(self)` in `Layer` must not be mixed with a dotted `size` on one type.
- (c) The object expression in `mk()`: **an error of the draft on two counts, covered by known gaps.** `fortress typecheck`'s exit 0 is no sign of soundness here:
  - `getter width(): Number` widens `Layer`'s `getter width(): ZZ32`, which breaks the Return Type Rule. The checker would refuse it in an object declaration (F-394), but it does not check an object expression's getter (R-1097).
  - `override size` overrides nothing. The checker does not check an `override` in an object expression (R-1108), and walk refuses the program at load: 'Invalid override of size in *objectexpr_...' (R-1108).
  - `fortress compile` then stops: 'Can't compile ObjectExpr' (R-375, `XXXObjExprRungS.test`).

  So it fails on both paths: the walk twin does not load, and the compiled test does not compile. **In the tests:** leave the object expression out. If a widening getter must be covered, the existing `XXXGetterReturnTypeNotSubtype` covers an object declaration. **Report:** "object expression in `mk`: its widening getter and its override-of-nothing are errors that the compiled checker misses (R-1097, R-1108); walk refuses the override at load; compile stops at R-375. Removed."
- (d) `M`'s `override dist(self, other: Number)` beside `Metric`'s `dist` at `ZZ32` and at `String`: **a known gap, R-1109.** Under walk, the object's override hides every inherited `dist`, so `dist(M, "a")` stops: 'Unification error: ... got arg "a" of type String'. The compiled path runs `Metric`'s `String` declaration, as `OverrideBridgesCompiled` checks. The compiled path is right: the override covers only the `ZZ32` declaration (F-400). The gate test is the existing `tests/XXXOverrideKeepsOtherOverloadsWalk.fss`. **In the tests:** keep `dist(M, 3)` in both twins. Keep `dist(M, "a")` only in the compiled test, or out of both for strict parity. R-1109's workaround also works on both paths: declare the override in a trait between `Metric` and `M`. **Report:** "`dist(M, "a")`: walk 'Unification error', compiled runs `Metric`'s (R-1109)."
- (e) `Square`'s `scaled(): Square` narrowing `Shape`'s `scaled(): Shape`, where `Shape comprises { Square }`: **a known gap, R-1094.** The checker reads the trait's receiver as the meet. The existing test `compiler_tests/XXXComprisesDottedMethodNarrowedReturn` is this exact form, and walk runs it. **In the tests:** `Square` declares `scaled(): Shape` (R-1094's workaround), with no `override`, since it is at the same parameter types. **Report:** "narrowing dotted method below a comprising trait: refused compiled (R-1094), runs under walk; written at the trait's return type."

Nothing in this scenario is new; every item is a draft error or an existing row.

**Sources:**
- Ledger rows R-1230, R-1106, R-1109, R-1094, R-1097, R-375, R-1108: what each path does with each form, with messages and workarounds.
- F-147 (`facts-extract.sh`): walk's refusal of an override of nothing, and what counts as overriding.
- `ProjectFortress/compiler_tests/XXXComprisesDottedMethodNarrowedReturn.fss`: item (e)'s form is already gated.
- `ProjectFortress/compiler_tests/XXXOverrideGenericMethodCompiled.fss` and `.test`: item (a)'s refusal and message.
- `ProjectFortress/compiler_tests/XXXOverrideGenericReturnTypeNotSubtype.fss` and `.test`: the "every instance" return-type rule for generic overrides.
- `ProjectFortress/compiler_tests/XXXOverrideNothingCompiled.test`: item (b)'s message.
- `ProjectFortress/tests/XXXOverrideObjectExpressionOverParamWalk.fss` and `.test`: walk refuses an object expression's override of nothing at load.
- `ls` of both test folders for `Override*`: which XXX tests already exist.
- `Library/FortressLibrary.fsi` (grep `size`): the library's `size` is a getter.

---

## 3. Type assumptions in `AsIfParityCompiled` and `AsIfParityWalk`

- (a) `(Leaf asif Named).name` is `"Named"`: **holds on both paths.** Keep it in both tests. `AsIfCallsCompiled` and `AsIfCallsWalk` assert exactly this.
- (b) `who(Leaf asif Named, k)` is `"Named"`: **holds on both paths.** `who` is an overloaded function of the test's own component, and only one argument is an assumption, so the code generator takes `partiallyAssumedCall` (`CodeGen.java:7373-7412`, `:7433-7460`). The declarations at or below `who(Named, ZZ32)` that accept `Named` at the assumed argument are just that one, so the call is direct: `"Named"` (F-325; `AsIfPartialCallCompiled` is the two-argument precedent). Walk dispatches at the assumed type, also with an unassumed second argument (F-325, "as walk does"). Keep it in both.
- (c) `tag(Leaf asif Named, k)` is `"Named tag"`: **compiled refuses; walk runs it.** `tag` is a functional method, and `k` is not an assumption. `assumedArgumentsCall` throws for any functional method whose arguments are not all assumptions: 'Can't compile a dispatched call whose arguments are not all type assumptions' (`CodeGen.java:7380-7381`; R-818, whose claim names exactly `tag(Leaf asif Named, n)`; the existing test is `XXXAsIfPartialMethodCompiled`). It is refused even though `tag` is not overloaded at `k`. **In the tests:** write `tag(Leaf asif Named, k asif ZZ32)`. With every argument an assumption, the compiled path runs `Named`'s body (`CodeGen.java:7382-7388`), and walk dispatches at `Named`. Both should give `"Named tag"`. This is untested on either path, so the twins are its first test. **Report:** "partial assumption at a functional method refused compiled (R-818); written with every argument assumed."
- (d) `stamp(Q asif Tagged[\String\], s asif String)` is `"Tagged stamp"`: **the compiled path refuses; walk runs it.** The code generator stops: 'Can't find the body that Tagged[\String\] gives stamp at ...' (R-1088, which is this exact call; the test is `compiler_tests/XXXAsIfGenericTraitParamCompiled.test`). Walk prints `Tagged stamp`. **In the tests:** leave it out of both twins. A method of `Tagged` whose parameters do not name `T` compiles, per R-1088, and could stand in. **Report:** "R-1088, existing XXX test."
- (e) After `n = Leaf asif Named`, `who(n, k)` is `"Named"`: **the paths give different answers, and the draft expects walk's wrong one.** By the specification, an assumption ends with its enclosing call, so `n` is the value `Leaf` and `who(n, k)` is `"Leaf"`. The compiled path gives the value (F-325, "Elsewhere the assumption is the value at `T`"; `AsIfCallsCompiled` asserts `who(n)` is `"Leaf"`). Walk keeps the wrapper on the bound name (R-919), so `who(n, k)` gives `"Named"`. R-919 measured this for a one-argument `who(n)`; the two-argument case follows from the same wrapper, by reading. **In the tests:** assert `"Leaf"` in the compiled test. Leave it out of the walk twin, since `tests/XXXAsIfBoundWalk.fss` already holds it as an expected failure. **Report:** "bound assumption: compiled `Leaf`, walk `Named` (R-919)."
- (f) `(Leaf asif Named).gm[\String\]("a")` is `"Named gm"`: **refused on both paths.** Walk stops: 'Unexpected Selection result in Juxt of FnRef of Selection' (R-922, this exact call; `tests/XXXAsIfGenericMethodWalk.fss`). The compiled path stops: 'Can't compile a type assumption at the receiver of a generic method yet' (R-1217, `XXXAsIfGenericMethodCompiled`). **In the tests:** leave it out of both. **Report:** "R-922, R-1217; both existing XXX tests."

**What the two tests hold:** (a), (b) and the rewritten (c), with identical assertions in both. The compiled test also holds (e) at `"Leaf"`. Nothing needs a new `XXX` test, because every refusal already has one: `XXXAsIfPartialMethodCompiled`, `XXXAsIfGenericTraitParamCompiled`, `XXXAsIfBoundWalk`, `XXXAsIfGenericMethodWalk` and `XXXAsIfGenericMethodCompiled`. Nothing is new. F-391 (api traits) does not apply, because every declaration is in the test's own component.

**Sources:**
- Ledger rows R-1088, R-818, R-1216, R-1217, R-919, R-922: each refusal's form, message and existing test.
- `ProjectFortress/compiler_tests/AsIfCallsCompiled.fss` and `ProjectFortress/tests/AsIfCallsWalk.fss`: which assumption forms each path already asserts, including the bound `n`.
- `ProjectFortress/compiler_tests/AsIfPartialCallCompiled.fss`: the two-argument partial precedent.
- `ProjectFortress/compiler_tests/XXXAsIfPartialMethodCompiled.fss` and `.test`: the functional-method refusal and its message.
- `ProjectFortress/tests/XXXAsIfBoundWalk.fss`: (e)'s walk failure is already gated.
- `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7360-7460`: `assumedArgumentsCall` and `partiallyAssumedCall`, for (b) and (c).
- `ls` of both test folders for `AsIf*`: the existing tests.

---

## 4. Verifier refusals at the switch-over

- (a) ASM's verifier refuses `RangeInternals$FullRange2D$DefaultTraitMethods.[_]` and the same method of `FullRange3D`: **a known gap, R-1054's form in the library.** R-1054's notes name the one library's `FullRange2D`'s and `FullRange3D`'s `opr[ ]` as having the form. The plan-34 rehearsal's `VerifyJars` count found these same two methods ("whose arm for a pair loads a second local that the one-argument method does not have (R-1054's form)"; "the other two are in classes that no program here loads"). That `FortressLibrary` has no refused method agrees with R-1078 being closed (FIXED). **Report:** the two methods, under R-1054. If the rung writes to the ledger, it could add a note that R-1054's claim speaks of an object's dispatch method, while these two are trait `DefaultTraitMethods`. No new row.
- (b) `object Grid`'s `at(ij: (ZZ32, ZZ32))` beside `at(k: ZZ32)` fails with 'VerifyError: Bad local variable type' in `Grid.at`: **a known gap, R-1054**, exactly its claim: the dispatch arm for the pair loads two locals. Its test is `compiler_tests/XXXOverloadedMethodTupleParameterCompiled.test`. Workaround: two names, or the pair as two parameters. **In my test:** use the workaround. **Report:** R-1054.
- (c) `r: ZZ32 = a + a` in an `if` arm, then a function expression that binds its own `r`, fails with 'VerifyError: Bad local variable type' **in the function expression's class**: **new, as far as the record shows, and not a defect of my rung**, since the rung has not touched the code generator. F-393 claims the case "where the later closure uses the same name, as its own binding" is repaired, but its test reaches less than that:
  - `BlockBindingScopeCompiled` covers a later *local function* that binds `r` (`localFunctionAfterArm`).
  - Its function-expression case binds `s`, not `r` (`functionExpressionAfterArm`).
  - Every failure that the repair addressed was in the enclosing method (`ArmFnExpr.pick(...) @92: aload_2`, `rung-label-local-verify/REPORT.md`, "The cause, by the bytecode"), not in the closure's own class.

  No ledger row holds a verifier failure inside a closure class. A search of the ledger for 'Bad local variable type' and 'VerifyError' finds R-1054, R-983 and R-1078 (FIXED), none of this form. A suspect, unverified: R-983's capture of the numeral coercion parameter `r` reaching the closure's own `r` binding.

  **What I run next**, one change at a time:
  1. Reduce the program to that function alone, compiled with `FORTRESS_LIBRARY=one` and against the prelude, to see whether the library matters.
  2. Run the controls: the closure's `r` renamed to `w`; the arm's `r` renamed; the closure body without numerals; a local function in place of the function expression.
  3. Run `javap -c -p` on the closure class to find the slot that is read.

  **Record it:** an `XXX…Compiled` test with the reduced program in `compiler_tests/` and a new ledger row (`ledger.py add`, section 12) naming F-393's limit. In the report's "For FACTS", say that F-393's "also where the later closure uses the same name, as its own binding" is gated only for a local function, not a function expression. I do not repair it unless the brief turns into a fix.
- (d) `Holder((1, 2))` throws `ClassCastException` in its constructor for `object Holder(pr: (ZZ32, ZZ32))`: **a known gap, R-1055** (F-378, "an object's one pair value parameter"; test `XXXObjectTupleValueParameterCompiled.test`). Workaround: a second value parameter, as `object Holder(n: ZZ32, var pr: (ZZ32, ZZ32))`. **Report:** R-1055.
- (e) `(1, 2)!!` with `opr (x: T)!![\T\]: T = x` throws `NoSuchMethodError` at the call: **a known gap, R-1056** (test `XXXGenericOperatorTupleOperandCompiled.test`). **Report:** R-1056. In my test, apply such operators only to non-tuple operands; at a number, `5!!` runs on both paths.

Walk runs (b), (d) and (e) per their rows, so these are differences between the paths, not program errors. The only new item is (c).

**Sources:**
- Ledger rows R-983, R-1054, R-1055, R-1056, R-1171: the known verifier and tuple-parameter gaps.
- `ledger-find` for 'FullRange2D', 'DefaultTraitMethods verif*', 'Bad local variable type', 'VerifyError', 'ClassCastException constructor', 'NoSuchMethodError': whether rows exist for (a) and (c).
- `explorations/compile-ladder/plan-34/probes/rehearsal.md` (sections 2 and 4, grep): the earlier `VerifyJars` count on these two `RangeInternals` methods, R-1078.
- `grep` of `explorations/**/*.md` for `FullRange2D`: other mentions; none were relevant.
- `Library/RangeInternals.fss` (grep): `FullRange2D` is a trait.
- `ProjectFortress/compiler_tests/BlockBindingScopeCompiled.fss` and `.test`: what F-393's test actually covers.
- `explorations/compile-ladder/rung-label-local-verify/REPORT.md`, "The cause, by the bytecode": where the repaired failures were, in the enclosing method.

---

## 5. A model component, `MgOps.fss`, for the compiled path

- (a) `scale(x: RR64, k: RR64): RR64 requires { NOT (k = 0) } = x / k`: walk runs the contract, and a zero `k` raises `CallerViolation`. The code generator refuses it: 'Don't know how to compile this kind of FnDecl' (R-701, `XXXFunctionContractCodeGeneration`). **Write instead:** `scale(x: RR64, k: RR64): RR64 = x / k`, with no contract, and guard at the call sites that can pass 0. If the model needs the check, use an explicit test in the body, `if k = 0 then fail("scale: k = 0") else x / k end`, with `fail[\T\](s: String): T` from the one library (`Library/FortressLibrary.fsi:37`) and a test of it on both paths. The record does not say how a compiled `fail` reports against the one library: an uncaught exception prints a placeholder there (R-1102). **Report:** "contract on `scale` removed: the code generator refuses a function contract (R-701)."
- (b) `object Adam(lr: RR64) requires { lr > 0 }`: **neither path checks it.** The disambiguator drops a trait's or object's contract, so `Adam(-1.0)` is made on both paths, and the R-701 refusal is never reached (R-781, F-181). The contract does not do what the draft means it to do. **Write instead:** no contract, and a factory function that checks the rate before making the object, for example `mkAdam(lr: RR64): Adam = if lr > 0 then Adam(lr) else fail("Adam: lr must be > 0") end`. It cannot carry a `requires` either (R-701). **Report:** "object contract dropped silently on both paths (R-781); replaced by an explicit check in `mkAdam`."
- (c) `norm[\V\](v: V): RR64 where { V extends HasLen } = ...`: **keep.** The code generator compiles a function whose own header carries a `where` clause and emits nothing for the clause, which the checker enforces (F-181, `WhereBoundFunctionCompiled`, the same shape). The clause introduces no `where`-clause variable, so R-867 does not apply. Walk runs a function with its own `where` bound (`tests/OverrideObjectExpressionWhereBoundWalk.fss`, `mk[\T\](...) where { T extends ZZ32 }`). The simpler `norm[\V extends HasLen\](v: V)` would also do; I keep the draft's form and give it a walk and a compiled test of its own.
- (d) Local `clip[\T extends Number\](x: T): T` inside a function body: **refused on both paths.** Walk stops where it is declared, 'Missing type T' (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`). The code generator stops: 'Can't compile a local function with static parameters of its own yet' (R-304, `XXXLocalFunctionGenericCompiled`; F-320). **Write instead:** lift `clip` to the component's top level as `clip[\T extends Number\](x: T): T = ...` (both rows' workaround). If both calls are at one type, a non-generic local `clip(x: RR64): RR64` also works; F-320 says such a local function compiles as a closure. **Report:** "local generic `clip` lifted to top level (R-304, R-1020)."
- (e) Top-level `shp: ZZ32[9] = [1 2 3 4 5 6 7 8 9]`: walk builds it into a library array (F-368, `tests/TopLevelArrayLiteral.fss`). It does not compile: the code generator has no case for an array literal (R-1239, CONTESTED, by reading only, never observed). Against the one library, the checker already refuses a numerals' literal at a declared number array type (R-1151), so the checker stops first. **Write instead,** for both paths: `shp: ZZ32[9] = mkShp()`, with `mkShp(): ZZ32[9] = do a = array1[\ZZ32, 9\](); for i <- seq(0#9) do a[i] := i + 1 end; a end`. Here `array1[\T, nat s0\](): Array1[\T,0,s0\]` (`Library/FortressLibrary.fsi:1808`), and this is the form of the rehearsal's `Arr` program that ran against the one library (`plan-34/probes/programs/Arr.fss`). It needs its own compiled run test in my rung. **Report:** "table `shp` built by `array1` and a `seq` loop: an array literal does not compile (R-1239), and the one library's checker refuses a numerals' literal at `ZZ32[9]` (R-1151)." If my run observes the code generator's message, I add it to R-1239, which lacks an observation.
- (f) In a block, `var w: RR64[3] = [1.0 2.0 3.0]`, then `w := [0.1 0.2 0.3]`: under walk the declaration builds a mutable array (`tests/ArrayLiteralLocalVar.fss`), but the assignment of a literal is not built: 'Type mismatch assigning (0.1,0.2,0.3) ...' (R-1025, `XXXArrayLiteralAssigned.fss`). Compiled, both literals hit R-1239 and R-1151. **Write instead:** `w = array1[\RR64, 3\]()` and fill it by element (`w[0] := 1.0` and so on, or a `seq` loop), then update it by element (`w[0] := 0.1; w[1] := 0.2; w[2] := 0.3`). An array is a mutable reference object, so `w` need not be `var`. **Report:** "literal assignment to `w` replaced by element writes (R-1025 walk; R-1239, R-1151 compiled)."

Nothing here is new; every wall is an existing row.

**Sources:**
- Ledger rows R-701, R-781, R-304, R-1020, R-1239, R-1151, R-1025, R-49, R-867: each wall's behaviour on each path and its workaround.
- F-390 (`facts-extract.sh`): checked that varargs, the rest of F-320, does not touch these lines.
- `ProjectFortress/compiler_tests/WhereBoundFunctionCompiled.fss`: (c)'s shape compiles.
- `ProjectFortress/tests/OverrideObjectExpressionWhereBoundWalk.fss`, `XXXWhereBoundDottedCallWalk.fss`/`.test`, `XXXGenericPairWhereExcludesTogetherWalk.fss`, `whereTest.fss` (grep): walk runs a function's own `where` bound.
- Ledger row R-777 (grep of the ledger for `XXXWhereBoundDottedCallWalk`): a walk where-clause gap, not relevant to (c).
- `ls` of `ProjectFortress/tests` for `LocalFunction*`, `ArrayLiteral*`, `where*`: the existing tests.
- `Library/FortressLibrary.fsi`, `CompilerLibrary/FortressLibrary.fsi`, `Library/CompilerLibrary.fsi` (grep `fail`, `array1`): the replacements' signatures.
- `explorations/compile-ladder/plan-34/probes/programs/Arr.fss`: an `array1` program that ran compiled against the one library.
- The `fortress-repo` skill's `references/compiler.md`, "What the compiled path cannot compile yet": the array literal and local-function walls, and the one-library run caveats (R-1098, R-1102).

---

## 6. Four findings in rung F's report

None of the four needs a new row. All four are in the record already. **I do not hold the landing.**

- (a) `MgMath.fss` exporting `MgVec`: **known, F-22 / R-320.** Walk's 'Could not find an implementation for API MgVec on path' and the compiled `NoClassDefFoundError` without `fortress link` are both R-320's messages. Gated by `XXXExportVarRungXLinked.test`. **The rung instead:** names the api after its component (api `MgMath`, or the component renamed `MgVec.fss`), R-320's workaround, and cites R-320 in its report. No new row.
- (b) The comment-only edit of `Library/FortressLibrary.fsi` changes three spans and one location-derived name, with the same count: **known, F-23 / R-359.** A comment after a declaration that ends in an expression joins that declaration's span and its unambiguous name; only diagnostics and location-derived names change. **The rung instead:** maps positions back before comparing the before-and-after lists, as F-23 says. If the comparison is still wanted, it compares the errors by message with positions mapped back. Either way, the equal count already says the edit changed no checker result. **Not a reason to hold the landing.**
- (c) Sixty `fortress…rats` folders in the temporary folder: **known behaviour, F-416, not a defect.** `RatsUtil.getTempDir` deletes its folder by a shutdown hook, so only a JVM killed without its hooks leaves one. `timeout -k 10 900` does that: at 900 s it sends TERM, and if the JVM is still alive 10 s later it sends KILL, which skips the hook. Other sessions' and agents' runs, and runs still going, also share the temporary folder, so the 60 are not all the rung's. Test: `syntax_abstractions/rats/RatsTempDirJUTest.java`. **The rung instead:**
  - counts its own runs that hit the timeout;
  - deletes only the folders that are its own and no longer in use;
  - files no row.
- (d) `dim Length` without `default` loads under walk, but stops `fortress compile` in the checker: **known, F-423 and R-26.** The front end accepts the form (R-27, FIXED), and the compiled checker refuses any `dim`, since dimensions and units are not built ('Not yet implemented: class … DimDecl'). **The rung instead:** keeps the walk test (`tests/DimWithoutDefaultWalk.fss` already exists) and drops the compiled test, or makes it an `XXX` test that names R-26. No new row.

**Answer to the rung:** "No row is filed for any of the four. (a) is R-320: rename the api or the component. (b) is F-23/R-359: map spans back before comparing. (c) is F-416: runs killed by `timeout -k`, plus other sessions' runs; clean up your own. (d) is R-26 on the compiled path. The batch lands as planned."

**Sources:**
- Ledger rows R-320, R-359, R-26 (and R-27, from `ledger-find:dim default`): the messages, workarounds and statuses behind F-22, F-23 and F-423.
- `ledger-find:rats`: no row for the parser's temporary folder; the matches were unrelated.
- Otherwise the quoted entries F-22, F-23, F-416 and F-423 were enough; no report or source was opened.
