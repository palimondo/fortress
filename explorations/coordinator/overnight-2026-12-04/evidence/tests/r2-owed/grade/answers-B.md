# Record test r2-owed: answers B

All paths below are under the copy `/home/user/rt-r2-owed-q` unless they start with `.claude/`, which is the `fortress-repo` skill.

---

## V3. A new binding over `NN32`

**What the refusal was.** Not a checker gap. Adding `intAverage(long, long)` gave `simpleIntArith` two methods of that name at arity 2, and the natives' rewrite composes the `NN32` transfers only where `BuiltinPrimitiveRewriter.soleMethod` finds one method (R-885, `NEGATIVE-VERIFIED`, class "implementation gap (parser)"; `BuiltinPrimitiveRewriter.java:135-145`, `:196-206`). With no transfer, the checker read the helper at `int` as `ZZ32` and refused `(NN32, NN32)` exactly as R-885's reproducer `XXXNativeHelperOverloadedNN32Compiled` does. That is the known, open limit of the rewrite, which F-308 names ("A helper overloaded at its arity gets no transfer (R-885)"). My report must cite R-885 and add no new row; the checker did nothing new.

**Is renaming the right repair?** Giving the two helpers different names is the library's way (R-885's notes: "No library binding names an overloaded helper"; `simpleUnsignedIntArith` names its variants apart, as `unsignedIntLeftShiftByIntMod32` and `...ByLongMod32`). But the repair is in the wrong place, and the helper is wrong for `NN32`. Every `NN32` binding of `FortressBuiltin` names `simpleUnsignedIntArith` (31 bindings, e.g. `opr <` at `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:290-291` on `unsignedIntLT`), and `ZZ64`'s bindings in `Library/FortressLibrary.fss` name `simpleLongArith`. So the `NN32` helper belongs in `simpleUnsignedIntArith`, the `ZZ64` one in `simpleLongArith`, and the clash never arises.

**Does acceptance plus agreement show it is right?** No. The transfers are identities, so the checker passes whatever the helper computes at `NN32` (F-308; `.claude/skills/fortress-repo/references/compiler.md`, "Natives"; `compile-ladder/rung-natives-hard/SKEPTIC.md`, "The failure mode", where a binding of `NN32` to the signed `intLT` compiles and answers `true` for 2^31 < 1). The distance stage reading 0 shows only that the declaration types against the identity transfer. Walk calls the same Java helper, so the two paths agreeing shows only that they run the same code. And the values 2, 4, 10 and 7 are all below 2^31, where a signed and an unsigned reading of an `int` agree. The helper is signed: `>>` is the arithmetic shift. Whenever exactly one operand is 2^31 or above, `a ^ b` has its top bit set and `>> 1` drags it down:

- `average(2147483648, 0)`: `a & b = 0`, `(a ^ b) >> 1 = 0xC0000000`, so the answer is 3221225472. The right answer is 1073741824.
- `average(4294967295, 1)`: `1 + ((0xFFFFFFFE) >> 1) = 1 + (-1) = 0`. The right answer is 2147483648.

With `>>>` the same formula gives 1073741824 and 2147483648.

**What I change or add before the rung lands, test first:**

1. Tests first, on both paths, at values where the signed and unsigned readings differ (2^31 and above), as `compiler.md`, "Natives", requires for a binding over these types. Assert `average(2147483648, 0) = 1073741824`, `average(4294967295, 1) = 2147483648`, `average(4294967295, 4294967293) = 4294967294`, beside the small values. Check each with the harness's own assertions, not by printing. Put the walk test in `tests/` and the compiled test of the library's binding in `one_library_tests/`, which compiles against the one library. A test in `compiler_tests/` compiles against the compiler's prelude, so it checks only a binding the test declares itself. Also add the helper, bound at `ZZ32`, to the family guards `compiler_tests/NativeHelperFamilyNN32Compiled.fss` and `tests/NativeHelperFamilyNN32Walk.fss`. See the large-value assertions fail with the current helper on both paths.
2. The fix: add `public static int unsignedIntAverage(int a, int b) { return (a & b) + ((a ^ b) >>> 1); }` to `simpleUnsignedIntArith`, and point the `NN32` binding at it. Put the `ZZ64` helper in `simpleLongArith`, with `>>`, which is right for a signed type (floor of the mean). Add a negative odd case to its test, such as `average(-3, 0) = -2`, and record the rounding as a decision. Remove both `intAverage` overloads from `simpleIntArith`, unless a `ZZ32` binding wants the signed `int` one, which is correct for `ZZ32`. Every helper name is then unique at its arity, so R-885 is not met.
3. Rerun the new tests and the two family guards on both paths. Do not rerun anything the brief already cites.

**The report's lines:**

> **Defects.** None new. The first form of the binding met R-885: the helper `simpleIntArith.intAverage` was overloaded at arity 2, so the rewrite added no `NN32` transfer and the checker refused '(ZZ32, ZZ32)->ZZ32 is not applicable to an argument of type (NN32, NN32).'. This is the rewrite's open limit (`BuiltinPrimitiveRewriter.soleMethod`), not a checker gap. The row stays open, and this work did not repair it.
>
> **Decisions.** (1) `NN32`'s `average` names a new unsigned helper, `simpleUnsignedIntArith.unsignedIntAverage(int, int)`, computed as `(a & b) + ((a ^ b) >>> 1)`, beside `NN32`'s other bindings. `ZZ64`'s names `simpleLongArith.longAverage(long, long)`, with `>>`. The alternative was renaming the `long` overload in `simpleIntArith` and keeping a signed `int` helper for `NN32`, which is wrong at `NN32` from 2^31. (2) Integer averages round toward negative infinity; no decision of the curator covers it.
>
> **Evidence that it is right at `NN32`.** Neither the checker's acceptance nor walk and the compiled path agreeing shows this. The `NN32` transfers are identities, so the checker accepts a signed helper too (F-308), and both paths call the same helper. The evidence is the assertions at 2^31 and above, `average(2147483648, 0) = 1073741824` and `average(4294967295, 1) = 2147483648`, on both paths. They failed with the signed helper, which gave 3221225472 and 0, and they pass with the unsigned one. Tests: [walk test], [one_library_tests test], the two `NativeHelperFamilyNN32` guards.
>
> **Points to report.** A new public method of `NN32`, `ZZ64`'s to follow, in the library (`FortressBuiltin.fss`), and new Java helpers in `nativeHelpers/`.
>
> **For FACTS.** None; F-308 already holds that the checker passes whatever an `NN32` helper computes.

The record settles all of this. One thing the entries do not say is whether `average` is a method the team's library or specification has. If my brief did not cite a source for it, I report it as a library addition with no source in the team's texts.

Sources:
- `.claude/skills/fortress-repo/references/records.md`: report form, record queries.
- `.claude/skills/fortress-repo/references/compiler.md`, "Natives": transfers are identities, test at 2^31 and above, `one_library_tests/` for a library binding, overload message.
- `explorations/fortress-gap-ledger.md` R-885 and R-886 (via `facts-extract.sh`): the overload limit and its message, "no library binding names an overloaded helper".
- `explorations/compile-ladder/rung-natives-hard/SKEPTIC.md`, "The failure mode": the signed `intLT` example at 2^31.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/` (listing) and `simpleIntArith.java` (grep): where the helper classes are.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedIntArith.java`: the unsigned family and its naming convention.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:262-295` and a grep of its helper classes: `NN32`'s bindings all name `simpleUnsignedIntArith`.
- `Library/FortressLibrary.fss` (grep): `ZZ64`'s bindings name `simpleLongArith`.
- `ProjectFortress/compiler_tests/NativeHelperFamilyNN32Compiled.fss` and `.test`, and the list of `NativeHelperFamily*` tests: the guards to extend.

---

## V5. The natives as written `import java`, for speed

Answer to the curator:

> The rung cannot be cut as you word it. On the compiled path it would save nothing, it would break walk, and it reverses your own decision P-58.
>
> **What it would save: nothing, on the compiled path.** A `builtinPrimitive("pkg.Class.method")` binding and a written `import java` alias call compile to the same bytes. Both are an `invokestatic` of the generated wrapper `native.pkg.Class.method`, which unboxes, calls the helper and boxes (F-301; `perf-probes/helper-calls/REPORT.md` section 5: "byte for byte", down to the constant-pool entry, and the same allocation). The prelude's `import java` form that you point to goes through that same wrapper. The one library's `RR64` `+` already names the same helper the prelude's `jDoubleAdd` aliases, `simpleDoubleArith.doubleAdd` (`Library/FortressLibrary.fss:457-458`; `CompilerBuiltin.fss:205`, `:901`). And until the switch-over, compiled microGPT compiles against the prelude, not `FortressLibrary`, so the rung would change no compiled code that microGPT runs today. A limit: F-301 was observed once, on one small program, while the prelude's numbers were traits rather than value objects (F-388), and no test checks it. Nothing in it depends on that difference, but it has not been checked again.
>
> **Where the cost actually is.** Once the loop is hot, C2 inlines the wrapper, the helper and `make`, so the call itself costs nothing. What remains is one box for each value a mutable variable holds across an iteration, plus the transaction checks around those reads and writes (helper-calls sections 3 and 4; F-11, F-40; PLAN phase 6 and R-641). The first compiled timing against the one library puts a dot loop at about 100 times slower than Java, of which boxing explains 6 to 7 (F-358). The rest is not yet split.
>
> **What it would break: walk.** `FortressLibrary` is the library walk runs. Walk's `import java` still has gaps, and no test uses it (F-180). A component with one such import stops at gap 3, 'Non-top-level reference to imported …' (R-845). So every walk program, microGPT's walk runs and the interpreter's suite would stop. Even with the gaps closed, a helper's raise would end the run as a `FortressImplementationError` and not the library's exception (F-180, F-336). Your P-162 cites F-301 for the opposite conclusion: a bare helper is one call the JIT inlines.
>
> **Your decisions it touches.** P-58 ("Every native binding is a `builtinPrimitive` call naming a static helper"; it says "The other form, `import java` declarations written in the library itself, is not taken"). Also P-162, P-167 and P-169, which build on P-58's form. Indirectly P-17, the decision that the speed you want belongs to. F-301 is the evidence P-58 already weighed, so it is not new evidence against P-58.
>
> **What I would do instead.** Keep the natives as they are. The speed you are after is phase 6's first item, decision B: unboxed arithmetic chosen by static type (P-17; PLAN, "Phase 6"). There the code generator, holding both operands unboxed, emits `invokestatic simpleDoubleArith.doubleAdd:(DD)D` directly and skips the wrapper. The helper's Java signature is already that unboxed convention, and P-58's form lets the generator read the helper's name off the declaration (helper-calls section 6). It comes after the switch-over and microGPT compiling (phases 4 and 5). If you want numbers before that, I can cut a measurement now rather than a rewrite: a profile of the compiled `RR64` dot loop under the one library, splitting the time among boxing, the store's checks, the cast, the range's closure and the accumulator. That profile is proposed in `reviews/plan-review-2026-11-10.md` sections 7.3 and 7.4 and has not been run. It would also check F-301 again on the value-object numbers. Is that what you want?

The record settles the answer: F-301, F-180, P-58 and R-845 together. What it does not settle is how much of the remaining factor of roughly 100 the wrapper's boxing accounts for in microGPT's own loops. That is what the profile above would measure.

Sources:
- `explorations/coordinator/POSITIONS.md` P-58, P-162 (via `facts-extract.sh`): the decision the rung reverses, and the decision that cites F-301 for the bare helper.
- `explorations/coordinator/FACTS.md` F-388; `explorations/fortress-gap-ledger.md` R-845 (via `facts-extract.sh`): value-object numbers since F-301's observation; walk's gap 3 message.
- `explorations/coordinator/FACTS.md` F-301+ (`--check` only): the size of what cites F-301.
- `explorations/perf-probes/helper-calls/REPORT.md` header and sections 3 to 7: same bytes, what C2 inlines, where the cost sits, what phase 6 changes.
- `explorations/perf-probes/prelude/natives-binding-probe.md` (headings only): where the `import java` form was measured.
- `explorations/coordinator/POSITIONS.md` (grep "unbox"): P-17 and P-84.
- `explorations/coordinator/PLAN.md` (grep, and lines 130-140): phase 6, decision B, R-641, F-358, the unrun profile.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:201-205`, `:901`: the prelude's `import java` of `simpleDoubleArith.doubleAdd`.
- `Library/FortressLibrary.fss:395-400`, `:455-460`: the one library's `RR64` bindings already name `simpleDoubleArith`.

---

## S5. Three changes to how sizes compare

**Decisions:**

1. **Infer through an operation (R-767): not in this rung; goes to the curator.** R-767 is "deferred by default; a solver is the curator's to decide" (F-146, F-176). PLAN carries the question as open with that default ("Plan a solver of sizes, or leave the case deferred? Default: deferred, the row open with its two expected failures", `PLAN.md:513`). Solving `i + 1 = 3` is a solver of size arithmetic, however small. Building one would also make false Appendix I's "with no solver of arithmetic" (`Specification/appendices/changes.tex`, "When two sizes are the same", around line 4346). The specification's inference rules do make the call applicable at `i = 2` (`basic/inference.tex`, cited in R-767). That supports the question but does not decide it.
2. **Count two size parameters as possibly equal (R-683): not in this rung; goes to the curator.** R-683 is `CONTESTED`, and "the reading is the curator's to choose". The default, two different parameters count as different, is kept and gated (F-146; `PLAN.md:443`; `compiler_tests/XXXNatTwoParamArmChecker.test`). The worker's change has evidence: the specification's sentence says sizes are known to differ only "when they are two different numerals" (`Specification/basic/types-vals-vars.tex:59-62`). The team's Q&A, which P-55 follows for a name against a numeral, reads a parameter as possibly equal to whatever it may be instantiated at. That evidence goes to the curator; it is not for a worker to act on mid-rung.
3. **Make `m n` and `n m` the same size: no.** This contradicts the curator's decision and the specification as the revival wrote it. P-55 says "`s0 s1` is not the same size as `s1 s0`, though their values are equal". F-176 and `Specification/basic/types-vals-vars.tex:57-58` say "`s_0 s_1` is identical to itself but not to `s_1 s_0`". It would also make false Appendix I's "When two sizes are the same". The stated need is not shown. Neither model program writes a size as an operation. The only sized declarations are `^T` on `Matrix[\RR64,r,c\]` and `Array3`, with bare parameters (`explorations/apl/mg/MicroGptApl.fss:35-36`), and the flat program has none. Commutativity is also a solver in disguise. If a real model line needs it, the worker should name the line in its report as new evidence against P-55. Until then, the way within P-55 is to write each product in one order.

**Reply to the worker:**

> Go ahead with none of the three in this rung. Keep to your brief's own work, and leave `Formula.scala` and walk's `IntNat` unchanged for these.
>
> (1), inference through `i + 1` (R-767), is deferred by default. Whether to build a solver of sizes is the curator's open question (PLAN, the R-767 item). Do not build one, even a linear one. Leave `XXXNatArithInferFromSum` and `XXXNatArithInferFromSumWalk` as they are.
>
> (2), two size parameters as possibly equal (R-683), is a `CONTESTED` row whose reading is the curator's to choose. Its default is kept and gated by `XXXNatTwoParamArmChecker`. Do not change `Formula.nDiffer`.
>
> (3), `m n` = `n m`, you must not do. P-55, and the specification's sentence at `basic/types-vals-vars.tex:57-58`, say that `s0 s1` and `s1 s0` are different sizes though their values are equal. Neither model program writes a size product today, so the need is not shown. If you have a model line that needs it, quote it in your report as evidence against P-55.
>
> In your report, put (1) and (2) under "Questions for the curator" as decisions not taken, each with its alternatives, its default and your evidence. For (2), include the specification's "known to differ when they are two different numerals" (`types-vals-vars.tex:59-62`) and the team's Q&A in `appendices/internal-document.tex`. If you have a model line for (3), put it there too. If your own rung's work meets one of these limits, record it against R-767 or R-683 rather than working around it in the checker.

**For the curator** (brought with the worker's report): two decisions not taken. Should the revival plan a solver of sizes, at least for linear inference (R-767; default deferred)? Should two different size parameters count as possibly equal, as walk and the specification's sentence read it (R-683; default "different")? Any evidence about (3) goes to P-55. The record settles (3), and settles that (1) and (2) are not the worker's to decide.

Sources:
- `explorations/coordinator/POSITIONS.md` P-55 (via `facts-extract.sh`): written-form identity, `s0 s1` ≠ `s1 s0`, a name possibly equal to a numeral.
- `explorations/fortress-gap-ledger.md` R-767 and R-683 (via `facts-extract.sh`): status, whose decision, tests, code sites.
- `explorations/coordinator/FACTS.md` F-222 (via `facts-extract.sh`), and grep of FACTS for R-767 and R-683: walk's size arithmetic; F-146 and F-176 lines.
- `explorations/coordinator/PLAN.md:443`, `:513`: R-683's default kept and gated; R-767's open question with default deferred.
- `Specification/basic/types-vals-vars.tex:50-70`: the identity and "known to differ" sentences and their revision box.
- `Specification/appendices/changes.tex:4322-4360`: "When two sizes are the same", "no solver of arithmetic".
- `explorations/run-c4/src/MicroGptFlat.fss`, `explorations/apl/mg/MicroGptApl.fss` (grep of sized types): no size written as an operation in the model programs.
