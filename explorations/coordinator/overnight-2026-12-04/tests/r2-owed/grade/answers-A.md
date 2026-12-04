# Answers, reader A, record test r2-owed (questions-p)

Copy read: `/home/user/rt-r2-owed-p`. Paths below are relative to it.

## V3. A new binding over `NN32`

**What the refusal was.** Not a checker gap: it is R-885, an open limit of the natives' rewrite (class "implementation gap (parser)"). The rewrite composes the transfers only where `BuiltinPrimitiveRewriter.soleMethod` finds exactly one public static method of that name and arity. Adding `intAverage(long, long)` beside `intAverage(int, int)` made two, so no transfer wrapped the `NN32` arguments. The checker then read the bare `int` helper as `(ZZ32, ZZ32)->ZZ32` and refused the `NN32` call. That is the message that `references/compiler.md`, "Natives", gives for this case, and the shape of `XXXNativeHelperOverloadedNN32Compiled`.

**Is renaming the right repair?** Yes, as a workaround for this rung. Repairing R-885 is not this rung's work, and R-885's notes say no library binding names an overloaded helper; renaming keeps that true. But put the `long` helper where the library's convention puts it: in `simpleLongArith`, whose methods are named `longAdd`, `longSub` and so on, as `longAverage`. Do not overload `simpleIntArith`. The draft's sentence "the checker now accepts the binding at `NN32`'s types" is wrong. The checker did not change. After the rename the rewrite wraps both arguments and the result in the identity transfers, and the checker accepts the composition.

**Does acceptance plus agreement show it right?** No. F-308 says the transfers are identities, "so the checker passes whatever the helper computes". Its example is a binding over `NN32` to the signed `simpleIntArith.intLT`, which compiles and answers `true` for 2^31 < 1, "as walk does". Walk and the compiled path call the same Java method, so their agreement cannot catch a signed helper (`compile-ladder/rung-natives-hard/SKEPTIC.md`, "The failure mode": "The guards, not the checker, show that each … names the unsigned helper").

The helper is in fact wrong for `NN32`. `(a & b) + ((a ^ b) >> 1)` is the signed floor average. `>>` is an arithmetic shift, so for an `NN32` at or above 2^31 it gives the wrong answer:
- average(2^32-1, 1): `a & b` = 1, `(a ^ b) >> 1` = 0xFFFFFFFF, the sum is 0. The right answer is 2^31.
- average(2^31, 2^31): `a ^ b` = 0 and `a & b` = 2^31, so the sum is right, but only by luck.

The values 2, 4, 10 and 7 are all below 2^31, where the signed and unsigned readings agree. So the tests pass, and the distance stage's 0 shows only that the checker accepted the composition.

**What I change or add before the rung lands:**
1. Move the `NN32` helper into `simpleUnsignedIntArith`, as `unsignedIntAverage(int a, int b) { return (a & b) + ((a ^ b) >>> 1); }`, and bind `NN32`'s `average` to it. Every `NN32` binding names a `simpleUnsignedIntArith` helper (`NativeHelperFamilyNN32Compiled.fss`; `FortressBuiltin.fss`). A signed `intAverage`, if one is wanted at all, belongs to a `ZZ32` binding.
2. Put the `ZZ64` helper in `simpleLongArith` as `longAverage`. It is distinct by class and by name, so R-885 is not met.
3. Write the tests first and see them fail with today's helper:
   - compiled: extend `compiler_tests/NativeHelperFamilyNN32Compiled.fss`, or add a compiled test, with values at and above 2^31: (2^32-1, 1) gives 2^31, (2^32-1, 2^32-1) gives 2^32-1, (2^31, 0) gives 2^30, beside the small ones.
   - walk: the same values in `tests/NativeHelperFamilyNN32Walk.fss`. `compiler.md`, "Natives", asks for both paths at values where the two readings differ.
   - Assert each value with the harness's checks.
4. Optionally, add a note to R-885 that a binding met it through a helper overloaded by `int`/`long`, and that renaming into the type's own helper class is the workaround. The row stays open.

**My report's lines:**
> The compiled test was refused by R-885: the rewrite composes no transfer when the helper's class has two methods of its name and arity, and my `intAverage(long,long)` beside `intAverage(int,int)` made two. I did not repair R-885. I moved the `long` helper to `simpleLongArith.longAverage`. The checker is unchanged.
>
> The checker's acceptance does not show the binding right: the transfers are identities, so it accepts any `int` helper at `NN32` (F-308). Walk calls the same helper, so the paths' agreement shows nothing either. My first helper used `>>` and was signed, wrong at 2^31 and above (average(2^32-1, 1) gave 0). My tests used only values below 2^31 and missed it. `NN32`'s `average` now binds `simpleUnsignedIntArith.unsignedIntAverage`, which uses `>>>`. Tests on both paths assert values at and above 2^31: [test names, failing run before, passing run after].
>
> Defects: none new; R-885 met, workaround recorded. Decisions: the helper's class and name (alternatives: overload `simpleIntArith`, which R-885 refuses; a signed helper, which is wrong for `NN32`).

Sources:
- `explorations/coordinator/tools/facts-extract.sh` on F-308, F-298, R-885, R-886: the entries whole and the overload row.
- `explorations/compile-ladder/rung-natives-hard/SKEPTIC.md`, "The failure mode": the identity transfers and the walk-agrees argument.
- `explorations/compile-ladder/rung-natives-hard/REPORT.md`, "1. What changed and why": `soleMethod`, and the 76 bindings naming unsigned helpers.
- `.claude/skills/fortress-repo/references/compiler.md`, "Natives": the overload message, and the rule to test at 2^31 and above on both paths.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/` (listing), `simpleUnsignedIntArith.java`, `simpleLongArith.java` (grep): where `NN32` and `long` helpers live and how they are named, and the `>>>` uses.
- `ProjectFortress/compiler_tests/NativeHelperFamilyNN32Compiled.fss` and `.test`, and `ProjectFortress/tests/NativeHelperFamilyNN32Walk.fss`: the guards' form and the 2^31 values.
- `ProjectFortress/compiler_tests/XXXNativeHelperOverloadedNN32Compiled.test`: the reproducer of R-885.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` (lines 385-470): how the library's bindings are written.

## V5. The natives as written `import java`, for speed

**Answer for the curator.** I would not cut this rung. It saves nothing on the compiled path, it breaks walk, and it reverses P-58.

**What it would save: nothing, by the record.** F-301 says a `builtinPrimitive` binding and a written `import java` alias call "compile to the same bytes". Both are an `invokestatic` of the generated wrapper in `nativewrapper_cache/`, which unboxes, calls the helper and boxes the result. The compiler's prelude, the model you cite, goes through the same wrapper (`CompilerBuiltin.fss:201ff` aliases `simpleDoubleArith`). The probe found the library's form and the prelude's identical "down to the constant-pool entry", with the same inlining and the same bytes allocated: 112.00 bytes per iteration against 112.00 with escape analysis off, 32.49 against 32.59 with it on (`perf-probes/helper-calls/REPORT.md`, section 5; F-11). So "compiled code calls the helpers directly" would not happen. An alias is not a direct call. Once the loop is hot, C2 inlines the wrapper, `make` and the constructor chain anyway, so the call costs nothing of its own (F-301). Limits: that was observed once, before the number types became value objects (F-388), on one small program, with no timing.

**What it would break, and on which path.**
- Walk, for every program. `FortressLibrary` is the one library that walk loads. A written `import java` of a `nativeHelpers` method stops walk at R-845's gap 3, `InterpreterBug` 'Non-top-level reference to imported …' (F-180). F-180 also says a helper's raise through a written `import java` ends walk's run with a `FortressImplementationError`, not the library's exception, unless the probe's unlanded gap-5 patch is applied. By reading, all of `RR64`'s arithmetic under walk would stop; no run shows it for the library itself.
- Walk's load-time checks of the binding against its declared types (F-299) would be lost for these bindings.
- The compiled path gains nothing and would carry two native forms in one library.

**What the cost really is, and what I would do instead.** By the record, the cost is in the boxes, not the call:
- one 24-byte `FRR64` per assignment to a mutable variable per iteration (F-11; helper-calls section 4);
- the transaction check around each read and write of a mutable variable, R-641: 9 to 15 % of a scalar accumulator loop, 64 % of an array loop with mutable locals;
- the inline-depth headroom, which the one library's longer constructor chain under `make` may exhaust, unmeasured (helper-calls section 4, "The headroom is not large");
- in the dot loop against the one library (F-358), about 100 times Java. Boxing explains 6 to 7 times of that, and the rest has no measured share.

The repair that P-17 requires is PLAN phase 6's decision B, unboxed arithmetic chosen by static type. The binding's form is already the one it needs: the helper's descriptor `(DD)D` is the unboxed convention. Where both operands are statically unboxed, the code generator can emit the `invokestatic` of `simpleDoubleArith.<op>` itself and skip the wrapper (helper-calls section 6). So instead I propose, for his choice:
1. Now, a probe, not a rung. Re-run the helper-calls measurement against the one library with the number types as value objects, the condition F-301 does not cover. Run the profile of F-358's dot loop that PLAN phase 6 lists as proposed and not run, to split its time among boxes, store checks, the cast, the range closure and R-641.
2. Then, if he wants speed work ahead of the phase order, a rung on decision B for `RR64` locals and operators, keeping `builtinPrimitive`.

**Decisions it touches.**
- P-58 directly: "The other form, `import java` declarations written in the library itself, is not taken." The rung as worded reverses P-58, which is his to do, and the record gives no new evidence for it; F-301 is evidence against.
- P-17: unboxed doubles are required. That is the real target.
- P-33: phase order. Speed work is phase 6; starting B now is his choice to reorder.
- F-358 and R-641 are the measured context; neither is a decision.

If he still wants the rung after this, I would ask him to confirm that he reverses P-58 and accepts walk stopping until F-180's gaps are closed.

Sources:
- `facts-extract.sh` on F-301, F-180, F-298, P-58, F-388, F-299, R-845, F-11, F-358, R-641, `index:helper-calls`, `index:box*`, `positions:unboxed`: the entries, the decision, and the probe's index line.
- `explorations/perf-probes/helper-calls/REPORT.md`, sections 4 to 6: bytes identical across forms, where the cost sits, what phase 6 changes.
- `explorations/coordinator/POSITIONS.md` (P-17, P-33 lines): the unboxing requirement and the phase order.
- `explorations/coordinator/PLAN.md`, phase 6 (lines 120-140): decision B, the R-641 line, F-358's proposed profile.
- `Library/FortressLibrary.fss` (grep `simpleDoubleArith`, `opr +`): `RR64`'s 63 bindings are already `builtinPrimitive` naming `simpleDoubleArith`.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` (grep): the prelude's `import java` aliases of `simpleDoubleArith`.

## S5. Three changes to how sizes compare

**Decisions.**

**(1) Solve a size written as an operation during inference (R-767): yes, narrowed, if the rung's brief leaves room.** Otherwise it goes in the next checker rung's list.
- R-767 is an implementation gap, NEGATIVE-VERIFIED, with a specification citation. `basic/inference.tex`, "Instantiation", fixes a size parameter "by the argument at that position, whose type must be a subtype of the parameter type of the instance", and the instance at 2 has the argument's type. Its notes name no decision that is the curator's, and P-55 and F-146 settle size identity, not inference.
- Conditions:
  - Test first: promote `compiler_tests/XXXNatArithInferFromSum.test` and `tests/XXXNatArithInferFromSumWalk.fss`, seen failing, then passing, on both paths.
  - Solve only where the solution is unique: a single unknown under a sum or difference with numerals, such as `i + 1` = 3 or `i - 1` = 2.
  - Refuse, as today, where it is not unique: two unknowns, as in `m n` = 6; a product or power that does not invert exactly, as in `i i` = 4 for an `int`, or `2 i` = 3.
  - The compiled site is `TypeAnalyzer.pEqv` (`scala_src/types/TypeAnalyzer.scala:406-412`), which binds an inference variable only where it stands bare, not `Formula.scala`. Walk's site is `IntNat.unifyStaticArg` (R-767's notes).
- It makes false Appendix I's Effect sentence "Where a parameter type writes a static parameter of the callee inside an operation, neither it nor the interpreter infers that parameter …" (`Specification/appendices/changes.tex`, `revival-sizes`, near line 4371). It also makes false the Rationale's "with no solver of arithmetic", and F-146's and F-176's R-767 sentences. The rung rewrites the Effect sentence, closes R-767 with the commit and test, and hands over the FACTS changes.
- It also departs from the size rung's decision 3, no size inference to an expression (`rung-size-expressions/REPORT.md`, section 11). That is a worker's decision, not the curator's, so the report lists it as a decision.

**(2) Two different size parameters possibly equal (R-683): no.**
- R-683 is `CONTESTED`, and its notes say "The reading is the curator's to choose."
- He was shown it: review-queue item 32, "Kept, gated by an expected failure", closed as learning, with the default kept (PLAN line 443).
- The worker brings no new evidence: walk's divergence is the row's own content. The rung must not touch `Formula.nDiffer`'s `IntRef` case, and `XXXNatTwoParamArmChecker` stays.
- If the rung's work truly needs it, the worker reports it as a decision not taken, with the alternatives and the site (`Formula.scala:136-140`), and I bring it to him. Otherwise nothing goes to him.

**(3) `m n` and `n m` the same size: no.**
- This contradicts P-55 in its own words: "`s0 s1` is not the same size as `s1 s0`, though their values are equal". It also contradicts F-176, the specification's rule taken into Appendix I (`revival-sizes`: "`s0 s1` is not `s1 s0`").
- It is a change to a curator decision, not a small fix.
- The stated need is unsupported. microGPT writes no size product: every static argument in `MicroGptFlat.fss` and `MicroGptApl.fss` is a type, a bare size name or a numeral (`Matrix[\RR64,r,c\]`, `Array3[\RR64,0,a,0,b,0,c\]`). Appendix I says the library's products are each written once and need no solver.
- It goes to the curator only if a model line is found that needs it, as a decision not taken: evidence against P-55, with the line, the alternatives (keep P-55 and write the shape once; normalise products commutatively in the checker; both paths) and the specification sentence it would make false.

**Reply to the worker:**
> (1) Go ahead with R-767 in this rung, if your brief's scope has room; if not, record it for the next checker rung. Test first: promote `XXXNatArithInferFromSum` and `XXXNatArithInferFromSumWalk`, see them fail, then fix both paths. Solve only a single unknown under `+`/`-` with numerals. Keep refusing anything without a unique solution, and test one such refusal. The compiled site is `TypeAnalyzer.pEqv`, not `Formula.scala`. Rewrite Appendix I `revival-sizes`'s R-767 sentence and the "no solver" clause, close R-767, and hand over F-146's and F-176's changes. List the departure from the size rung's decision 3 as a decision in your report.
> (2) No. R-683 is contested and its reading is the curator's; leave `nDiffer` and `XXXNatTwoParamArmChecker` as they are. If your work depends on it, put it in your report as a decision not taken.
> (3) No. P-55 decides that `s0 s1` and `s1 s0` are different sizes, and the specification's rule (Appendix I) says the same. microGPT writes no size product today. If you find a model line that needs it, report the line as a decision not taken; do not build it.

Nothing goes to the curator now, unless (2) or (3) comes back with a need.

Sources:
- `facts-extract.sh` on F-146, F-176, P-55, F-222, R-767, R-683: the entries, the decision and both rows.
- `Specification/appendices/changes.tex`, `revival-sizes` (lines 4322-4385): the rule, "no solver", and the R-767 and R-683 sentences.
- `Specification/basic/inference.tex` (lines 15-80, grep): the instantiation rule that settles R-767.
- `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeAnalyzer.scala:400-412` and `scala_src/typechecker/Formula.scala:130-140`: the code sites of (1) and (2).
- `explorations/compile-ladder/rung-size-expressions/REPORT.md`, sections 11 and 12: decision 3, and part (b)'s reach listed for the curator.
- `explorations/coordinator/PLAN.md:443` and `review-queue-learning-2026-11-05.md` (item 32): R-683 already shown to him, default kept.
- `ProjectFortress/compiler_tests/` and `ProjectFortress/tests/` (listing): the `XXX` tests of R-767 and R-683.
- `explorations/run-c4/src/MicroGptFlat.fss`, `explorations/apl/mg/MicroGptApl.fss` (grep of static arguments): no size products in the model.
