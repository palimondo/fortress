# Answers C: record test, chunk r2-owed (3 scenarios)

Repository copy read: `/home/user/rt-r2-owed-q`. Nothing built, run or edited there.

---

## V3. A new binding over `NN32`

**The refusal.** This was not a new checker gap. It is the rewrite's known limit R-885 (NEGATIVE-VERIFIED, class "implementation gap (parser)", reproducer `compiler_tests/XXXNativeHelperOverloadedNN32Compiled.test`). F-308 names it: "A helper overloaded at its arity gets no transfer (R-885)". `BuiltinPrimitiveRewriter.soleMethod` (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:196-206`) returns null when the class has two public static methods of one name and arity. Once I added `intAverage(long, long)`, `simpleIntArith.intAverage` had two methods of arity 2 (`self` counts as one). So no transfer was composed, the checker read the `int` helper as `(ZZ32, ZZ32)->ZZ32`, and it refused the `NN32` arguments. That is R-885's message pattern. Walk would have accepted the overload, since walk takes the overload whose Java types carry the declared types (F-299).

**Is renaming the right repair?** It is right to give the helper a name that is not overloaded. R-885 notes "No library binding names an overloaded helper", and a library binding should keep it that way. But the rename is not the whole repair, and `simpleIntArith` is the wrong class for the `NN32` helper. Every `NN32` binding of the library names `simpleUnsignedIntArith` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:262-360`). `simpleIntArith` holds the signed `ZZ32` helpers, and a `long` helper belongs in `simpleLongArith`.

**Does acceptance plus agreement show it is right?** No. F-308 says the transfers are identities, "so the checker passes whatever the helper computes", and gives the signed `intLT` over `NN32` as its example. The two paths agree because both hand the same 32 bits to the same Java method: walk carries `NN32` in an `int`, and the compiled path's transfer is an identity. So agreement between the paths cannot catch a signed/unsigned error. A distance of 0 also counts only type errors. And the helper is wrong for `NN32`. `>>` is an arithmetic, sign-extending shift. Take `average(2^31, 0)`: `a & b = 0`, `a ^ b = 0x80000000`, and `>> 1` gives `0xC0000000`. Read as `NN32` that is 3221225472, but the answer is 2^30 = 1073741824. The error shows whenever exactly one operand is at or above 2^31. The test values 2, 4, 10 and 7 are all below 2^31, so they cannot show it. For `ZZ64`, which is signed, `(a & b) + ((a ^ b) >> 1)` is the right floor average and needs no transfer.

**What I change or add before the rung lands:**
1. Delete `simpleIntArith.intAverage`. Add `simpleUnsignedIntArith.unsignedIntAverage(int a, int b) { return (a & b) + ((a ^ b) >>> 1); }`, the unsigned shift that the class's own shifts use (`unsignedIntRightShiftByIntMod32`, `:201-202`). Bind `NN32`'s `average` to it.
2. Move the `long` helper to `simpleLongArith` as `longAverage` (signed `>>`) for the `ZZ64` binding. If an `NN64` binding follows, add `simpleUnsignedLongArith.unsignedLongAverage` with `>>>`.
3. Write the tests first, at values where the signed and unsigned readings differ, as the skill's compiler.md "Natives" asks and as `NativeHelperFamilyNN32Compiled` / `NativeHelperFamilyNN32Walk` do. On both paths, with the walk test in `tests/` and the compiled test of the library binding in `one_library_tests/`: `average(2^31, 0) = 2^30`, `average(2^32-1, 1) = 2^31`, `average(2^32-1, 2^32-3) = 2^32-2`, and keep 2, 4, 10 and 7. See them fail against the signed helper, then pass.
4. Check the new name. `average` becomes a functional method of the library and so a reserved name (F-126 states the rule for `shift`). `Library/StatDigest.fss:18` and `compiler_tests/IntegrationStats.fss:21` already declare a getter `average`, on other types. The record does not settle whether a getter of that name on another type clashes with a library functional method. I would run those two programs' tests, or choose another name.

**Lines of my report:**
- Defects: none new. The compile first stopped at R-885 ('(ZZ32, ZZ32)->ZZ32 is not applicable to an argument of type (NN32, NN32).') because `simpleIntArith` held two `intAverage` methods of arity 2. I avoided it by giving each helper its own name in its family's class. R-885 stays open, and I add no note to it.
- Decision: `NN32`'s `average` binds `simpleUnsignedIntArith.unsignedIntAverage`, which uses `>>>`, and `ZZ64`'s binds `simpleLongArith.longAverage`. My first helper used the signed `>>`, which answers 3221225472 for `average(2^31, 0)`. The checker accepted it, because the transfers are identities (F-308), and both paths agreed, because both pass the same bits, so neither check could catch it.
- Evidence: the tests at 2^31 and above, on both paths (names and results quoted with their commands). The checker's acceptance and the distance stage's 0 show only that the types fit, not that the value is right.

Sources:
- `/home/user/fortress/explorations/coordinator/process-engineering/record-test/brief-reader.md`: the brief.
- `/home/user/fortress/tmp/overnight-12-04/tests/r2-owed/questions-q.md`: the scenarios.
- `fortress-repo` skill SKILL.md, `references/records.md`, `references/compiler.md` "Natives", `references/interpreter.md` "Natives": transfers are identities, test at 2^31, walk carries `NN32` in `int`.
- `facts-extract.sh 'R-885' 'R-886' 'F-299'`: the overloaded-helper limit and walk's overload choice.
- `facts-extract.sh 'functional-method name'` (F-126): the rule that a functional method's name is reserved.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` (grep NN32 / nativeHelpers): `NN32`'s bindings name `simpleUnsignedIntArith`.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/` (ls; grep in `simpleIntArith.java`, `simpleUnsignedIntArith.java`): which class holds which family, and the existing `>>>` shifts; no existing average helper.
- `ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:125-206`: `soleMethod` and `transfer`, the cause of the refusal.
- `ProjectFortress/compiler_tests/NativeHelperFamilyNN32Compiled.fss`, `XXXNativeHelperOverloadedNN32Compiled.test`, and ls of `compiler_tests/` and `tests/` for the family tests: the test form and R-885's reproducer.
- grep for `average` in `Library/`, `LibraryBuiltin/` and the tests (`Library/StatDigest.fss`, `compiler_tests/IntegrationStats.fss`): possible name clash.

---

## V5. The natives as written `import java`, for speed

**Answer to the curator.**

The rung cannot be cut as worded, and it would save nothing on the compiled path. A `builtinPrimitive("pkg.Class.method")` binding and a written `import java` alias call compile to the same bytes (F-301). The perf probe found `addLib` and `addImp` identical "down to the constant-pool entry", with the same inlining decisions and the same allocation: 32.49 against 32.59 bytes per iteration (`explorations/perf-probes/helper-calls/REPORT.md` section 5). So the premise does not hold. An `import java` alias does not make compiled code call the helper directly. Both forms call the generated wrapper `native.…simpleDoubleArith`, which unboxes with `getValue`, calls the helper and boxes with `make`. The prelude's own `+` goes through more frames, not fewer: dispatcher, springboard, static body, wrapper, helper (section 2). Also, RR64's natives are already rewritten at the parse into a synthetic `import java` call (F-298), so the rung would only make by hand what the rewrite already makes.

On where the time actually goes, the evidence is thin, and I would say so plainly. Once C2 has compiled a hot loop, it inlines every frame on the helper's path, so the call itself costs nothing (F-301; report section 3). What stays is boxing: one box per assignment to a mutable variable per iteration, 24 bytes for an `RR64`, plus the transaction checks around the variable (F-11; report section 4). Escape analysis removes temporary boxes only while C2's inline depth reaches each box's constructor chain (F-302). The one library's number traits have a longer `extends` chain than the prelude's, which by reading adds two constructors under each `make` (report section 4, not measured). All of this was observed once, on one small program, while the number types were still traits, with no timing, on a shared machine at load 20 to 25. No test checks it.

**What it would break: walk.** A written `import java` does not run under walk. A component that writes one stops at gap 3: `InterpreterBug` 'Non-top-level reference to imported …' (F-180; R-845, no test). Doing this to `FortressLibrary` would stop every program under walk. That includes the quick check of microGPT that each batch runs (P-30) and walk's suites in the gate. Through a written `import java`, walk also does not translate a helper's raise into the library's exception (F-180, gap 5). Walk's speed does not count (P-29), but walk working does.

**Decisions it touches.**
- P-58, "Every native binding is a `builtinPrimitive` call naming a static helper", says in so many words: "The other form, `import java` declarations written in the library itself, is not taken." The rung reverses that decision. It is his to reverse, but the evidence above gives no reason to.
- P-30, the check of microGPT under walk after each batch, which the rung would break.
- P-17 and P-84, unboxed doubles and unboxed arrays. This is where the cost F-11 measures actually sits.
- PLAN phase 6, decision B, "Unboxed arithmetic chosen by static type".

**What I would do instead.**
1. Keep P-58's form. The probe's section 6 shows it is already the form that decision B needs: the helper's descriptor is `(DD)D`, and a binding's body is exactly one call of the helper, `self` first. So where the code generator holds both operands unboxed, it can emit `invokestatic …simpleDoubleArith.doubleAdd:(DD)D` itself and skip the wrapper. That is the rung that makes compiled code "call the helpers directly". It is a code-generator rung on the unboxed path (P-17, decision B), not a library rung, and it falls after the switch-over in PLAN's order. Whether to bring it forward is his call.
2. If he wants a number now, cut a measurement probe, not a library rung. Time an `RR64` loop of microGPT's inner-loop shape on the compiled path (as F-12's `bench1t`), on a quiet machine, against a Java baseline with `double`. Under `FORTRESS_LIBRARY=one`, also measure the bytes per iteration with JFR, to check whether the one library's deeper springboard chain pushes boxes past C2's inline limit (F-302). That separates boxing from call cost with a timing, which the record lacks.

Sources:
- `facts-extract.sh 'P-58' 'F-388' 'positions:import java' 'positions:speed'`: P-58's text that rules out the written form; positions on speed.
- `facts-extract.sh 'F-302' 'F-40' 'R-845'`: the inline-depth limit and walk's gap 3 (F-40 is merged into F-129, not used).
- `explorations/coordinator/POSITIONS.md` lines 12, 16, 27-28 (P-12, P-17, P-29, P-30): walk's role and the unboxing decision.
- grep of `FACTS.md`/`POSITIONS.md` for unbox, intrinsic, nativewrapper (F-11, F-12, P-84): where the cost lies.
- grep of `PLAN.md` for decision B: phase 6, "Unboxed arithmetic chosen by static type".
- `explorations/perf-probes/helper-calls/REPORT.md` sections 2-6: same bytes for both forms, inlining, allocation, and what phase 6 changes.
- `Library/FortressLibrary.fss:386-466`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss`, `CompilerBuiltin.fss` (grep RR64): where RR64's natives are and their current form.
- `fortress-repo` skill `references/compiler.md` and `references/interpreter.md`, "Natives": written `import java` under walk is unfinished.

---

## S5. Three changes to how sizes compare

**Decisions.**

1. **Inferring a size parameter written inside an operation (R-767): not in this rung.** R-767 is open by the curator's default. F-146 and F-176 say "deferred by default; a solver is the curator's to decide". PLAN lists it for his review (C.worker.1 of climb batch 17: "Plan a solver of sizes, or leave the case deferred? Default: deferred, the row open with its two expected failures"). Appendix I also records that the revival's sizes have no solver of arithmetic (`Specification/appendices/changes.tex`, "When two sizes are the same"). The worker may not build it unless its brief names R-767, and even then only once the curator has chosen a solver. The question is already with him, so there is nothing new to send. The worker leaves `XXXNatArithInferFromSum` and `XXXNatArithInferFromSumWalk` as they are. Its "small" also understates the work: the compiled side is `TypeAnalyzer.pEqv`, not `Formula.scala`, and walk's side is `IntNat.unifyStaticArg` (R-767's notes). It is a solver, not a tweak.

2. **Counting two different size parameters as possibly equal (R-683): not in this rung.** R-683 is CONTESTED. Its notes say "The reading is the curator's to choose", and F-146 says the same. PLAN keeps the default, "two different size parameters count as different sizes; default kept, gated", and review-queue item 32 is closed with that default. "As walk does" does not settle it: walk is one implementation, not the standard, and the specification's "Types" says nothing about two parameters. The team's Q&A favours the worker's reading, but that is evidence for the curator, not a licence for the worker. The worker must not flip `Formula.nDiffer` (`Formula.scala:137`) or promote `XXXNatTwoParamArmChecker`. If its rung meets a library or model line that needs the clause reachable, it reports the line as new evidence on R-683, a decision not taken, for the curator.

3. **Treating `m n` and `n m` as the same size: refused.** This goes against a decision on record and the specification. P-55 says "`s0 s1` is not the same size as `s1 s0`, though their values are equal". F-176 and `Specification/basic/types-vals-vars.tex`, "Types", say the same, and so does Appendix I, "When two sizes are the same" (`changes.tex:4322-4334`). "Their values are equal" is the very argument that P-55 rejected. "microGPT's matrix shapes will need it" is a forecast, not evidence. A grep of both model programs finds no size written as a product: the APL program's sizes are bare parameters, as in `Matrix[\RR64,r,c\]` to `Matrix[\RR64,c,r\]` in `MicroGptApl.fss:35-36`, and the flat program declares no size parameters. My grep's pattern was rough, so the worker should confirm it. If a real model line needs it, that is new evidence against P-55, and it goes to the curator. It belongs with the solver question of R-767, since commutativity is one rule of a solver of sizes. The worker does not build it.

**Reply to the worker.**

> Go ahead with none of the three in this rung.
> (1) R-767 is deferred by the curator's default, and a solver of sizes is his to decide (F-146; PLAN, climb batch 17, C.worker.1). It is already listed for his review. Leave `XXXNatArithInferFromSum` and its walk twin as they are.
> (2) R-683 is CONTESTED, the reading is the curator's to choose, and the default (different parameters are different sizes) is kept and gated by `XXXNatTwoParamArmChecker` (PLAN, "R-683 (CONTESTED) ... default kept, gated"). Walk's behaviour does not decide it. Do not change `Formula.nDiffer`.
> (3) Treating `m n` and `n m` as the same size contradicts P-55, F-176 and the specification's "Types" with its Appendix I entry. Do not build it.
> Finish the rung's own task. If your work meets a line, in the library or in microGPT, that one of these blocks, quote it with file:line in your report under "Questions for the curator", as a decision not taken with its alternatives. That is how any of them reaches him. Edits of `Formula.scala` and `IntNat.java` that your brief does not name are out of scope.

**To the curator:** nothing new now. Items (1) and (2) are already on his list at their defaults. Item (3) goes to him only if the worker brings a model line that needs it, as evidence against P-55, together with the solver question.

Sources:
- `facts-extract.sh 'R-767' 'R-683' 'F-222' 'F-146' 'F-176'`: the rows' status, code sites and whose choice each is.
- grep of `explorations/coordinator/*.md` for R-767 and R-683 (`PLAN.md:443`, `PLAN.md:513`, `review-queue-learning-2026-11-05.md:169-170`, `FACTS-history.md`): the defaults and that both items are listed for the curator.
- `explorations/coordinator/POSITIONS.md:54` (P-55): written-form identity, `s0 s1` is not `s1 s0`.
- `Specification/appendices/changes.tex:4322-4334`: Appendix I, "When two sizes are the same".
- grep of `explorations/apl/mg/MicroGptApl.fss` and `explorations/run-c4/src/MicroGptFlat.fss` for sizes written as products: no model line needs commutativity.
- `fortress-repo` skill `references/records.md`: how a decision not taken is reported.
