# Answers, record test r2-owed, scenarios file `questions-p.md` (reader D)

All paths below are in the copy `/home/user/rt-r2-owed-p`. Record queries were run with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-r2-owed-p`.

---

## V3. A new binding over `NN32`

**What the refusal was.** It was R-885, which the record already holds. It is not a new checker gap. The rewrite composes the `NN32` transfers only where `BuiltinPrimitiveRewriter.soleMethod` finds exactly one method of the helper's name and arity (`ProjectFortress/src/com/sun/fortress/compiler/BuiltinPrimitiveRewriter.java:135-145`, `:196-206`, cited by R-885). Adding `intAverage(long, long)` gave `simpleIntArith` two two-argument `intAverage` methods. So the rewrite added no transfer, and the checker saw the helper's raw signature, `(ZZ32, ZZ32)->ZZ32`, against `(NN32, NN32)`. The row is class "implementation gap (parser)", so it is the rewrite's gap. F-308 says it too: "A helper overloaded at its arity gets no transfer (R-885)". The XXX test `compiler_tests/XXXNativeHelperOverloadedNN32Compiled` already records it, so no new row and no new test are needed for the refusal.

**Is renaming the right repair?** Yes, as a workaround: one method per name and arity is what the rewrite needs, and R-885's notes say "No library binding names an overloaded helper." Renaming keeps that true. It does not repair R-885, which stays open, and the report must not say that the checker changed. Two more points on placement:
- The `long` overload has no place in `simpleIntArith`. `ZZ64`'s bindings name `simpleLongArith` helpers, so `longAverage` belongs there, beside them.
- The `NN32` helper has no place in `simpleIntArith` either. `NN32`'s bindings in `FortressBuiltin.fss` name `simpleUnsignedIntArith` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:262-300`: `unsignedIntLT`, `unsignedIntEQ`, `unsignedIntToString`).

**Do the checker's acceptance and the two paths' agreement show the binding right?** No. F-308 says the transfers are identities, "so the checker passes whatever the helper computes", and its example is a signed `intLT` bound over `NN32` that answers `true` for 2^31 < 1. The paths agree because both call the same Java helper (F-299 for walk, F-298 for the compiled path). A wrong helper is wrong on both paths alike. The distance stage reading 0 shows only that the declaration fits the helper's Java signature.

**The helper is wrong for `NN32`.** `(a & b) + ((a ^ b) >> 1)` is the signed average: `>>` is an arithmetic shift. An `NN32` of 2^31 or more is carried in a negative `int` (`references/interpreter.md`, "Natives": `NN32` in `int`). Take `average(2^31, 0)`: `a ^ b` is `0x80000000`, and `>> 1` gives `0xC0000000`, so the answer reads as 3221225472, not 1073741824. The unsigned form uses `>>>`, as `simpleUnsignedIntArith`'s shifts do (`simpleUnsignedIntArith.java:202`, `:210`). The test values 2, 4, 10 and 7 are all below 2^31, where the signed and unsigned readings agree, so the tests could not see the error. The skill's `references/compiler.md`, "Natives", says what to do: when you move a binding over these types onto a helper, test it on both paths at values where a signed and an unsigned reading differ, 2^31 and above for `NN32`.

**Before the rung lands:**
1. Write the failing cases first, through the harness, on both paths: `average` at (2^31, 0) gives 1073741824, at (2^32-1, 2^31) gives 3221225471, at (2^32-1, 2^32-1) gives 4294967295, and at (2^32-1, 0) gives 2147483647. Write the large values as `NativeHelperFamilyNN32Walk.fss` and `NativeHelperFamilyNN32Compiled.fss` do (`-2147483647 - 1`; R-962 keeps a nat parameter of 2^31 or more out of a compiled test). The walk test goes in `tests/`. The test of a binding of the one library goes in `one_library_tests/` (`references/compiler.md`, "Natives").
2. Move the helper to `simpleUnsignedIntArith` as `unsignedIntAverage(int a, int b) { return (a & b) + ((a ^ b) >>> 1); }`, point the `NN32` binding at it, and see the new cases pass on both paths.
3. Put `longAverage` in `simpleLongArith`, with its own test when the `ZZ64` binding comes. A later `NN64` average needs `>>>` and tests at 2^63 and above.
4. Keep every method of each touched class at Fortress-mappable types (`references/compiler.md`, "Natives", on the wrapper generator).

**Lines of the report:**
- Defects: none new. The first compile stopped at R-885: '(ZZ32, ZZ32)->ZZ32 is not applicable to an argument of type (NN32, NN32).' The cause was the second `intAverage` overload at the same arity in `simpleIntArith`, which made the rewrite add no `NN32` transfer. It is a known gap of the rewrite (`BuiltinPrimitiveRewriter.soleMethod`), not of the checker, and `XXXNativeHelperOverloadedNN32Compiled` records it. R-885 stays open.
- Decisions:
  - I gave each helper its own name rather than overload it, so the rewrite adds the transfers. No library binding names an overloaded helper (R-885's notes).
  - I moved the `NN32` helper to `simpleUnsignedIntArith` as `unsignedIntAverage`, with `>>>`, beside `NN32`'s other bindings. The first draft in `simpleIntArith` used `>>`, which gives 3221225472 for `average(2^31, 0)`.
  - `longAverage` goes in `simpleLongArith`, beside `ZZ64`'s bindings.
- Evidence: the checker's acceptance shows only that the declaration fits the helper's Java signature. The transfers are identities (F-308), and both paths run the same helper, so their agreement does not test the helper's arithmetic. Correctness at `NN32` rests on the new cases at 2^31 and above, on walk and compiled (test names, with the command and the pass lines).
- For FACTS: none, unless the record should hold the `average` binding and its tests (handed over in F-308's family form).

Sources:
- `/home/user/fortress/.claude/skills/fortress-repo/SKILL.md` and `/home/user/rt-r2-owed-p/.claude/skills/fortress-repo/references/records.md`: required by the brief, for the queries.
- `facts-extract.sh 'R-885' 'R-886' 'F-299'`: the refusal's row, its cause in `soleMethod`, its XXX test, "no library binding names an overloaded helper"; walk's loader.
- `.claude/skills/fortress-repo/references/compiler.md`, "Natives": the transfers are identities; test at 2^31 and above; where a one-library binding test goes; overload message.
- `.claude/skills/fortress-repo/references/interpreter.md`, "Natives": walk carries `NN32` in `int`.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:262-302`: `NN32`'s bindings name `simpleUnsignedIntArith`.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/` (listing, and a grep of `>>`/`>>>` in `simple*IntArith.java` and `simple*LongArith.java`): the unsigned class uses `>>>`; where `ZZ64` helpers live.
- `ProjectFortress/compiler_tests/` and `ProjectFortress/tests/` listings, and `NativeHelperFamilyNN32Compiled.fss` / `NativeHelperFamilyNN32Walk.fss` (grep for 2^31 values): the existing guards and how they write large `NN32` values.
- `ProjectFortress/one_library_tests/` listing: the home for a one-library binding test.

---

## V5. The natives as written `import java`, for speed

**Answer to the curator.**

The rung cannot be cut as you word it. On the record it would save nothing on the compiled path, it would break walk, and it reverses one of your decisions.

**What it would save: nothing measurable on the compiled path.** `RR64`'s natives in `FortressLibrary` are already `builtinPrimitive` bodies naming `simpleDoubleArith` (`Library/FortressLibrary.fss:457-458`, `opr +` at `doubleAdd`; 63 such strings in the file). In every compile, the rewrite turns each of them into a call through a synthetic `import java` of the helper (F-298). F-301 says that a `builtinPrimitive` binding and a written `import java` alias call "compile to the same bytes": an `invokestatic` of the generated wrapper `native.<pkg>.<Class>`, which unboxes, calls the helper and boxes with `make`. The probe found them identical "down to the constant-pool entry", with the same allocation (`perf-probes/helper-calls/REPORT.md` section 5). Writing the aliases by hand would emit the bytes the compiler already emits. Compiled code would still go through the wrapper. Today's compiled microGPT does not even read `FortressLibrary`: until the switch-over it compiles against the compiler's prelude, unless `FORTRESS_LIBRARY=one` is set.

**Where the cost actually is.** F-301 adds that once the loop is hot, C2 inlines the wrapper, the helper, `make` and the box's constructor chain, "so the call costs nothing of its own". The same probe found that escape analysis removes every temporary box. What remains is one box per value assigned to a mutable variable per iteration, with its transaction checks (report section 4). The limits: observed once, on one small program, while the number types were still traits (before F-388's value objects). It was counted in allocated bytes, with no timing, and no test checks it. So it is the best evidence we have, not a settled number for microGPT. The unboxing that would remove the remaining cost is phase 6's decision B, "Unboxed arithmetic chosen by static type" (`PLAN.md:132`). P-17 requires it, and P-84 covers the arrays. The probe notes that the helper's own descriptor, `(DD)D`, is already the unboxed convention decision B needs. With both operands unboxed, the code generator can `invokestatic` the helper itself and skip the wrapper (report section 6). That works with the binding form as it is.

**What it would break: walk.** `FortressLibrary` is the interpreter's library, so every walk program loads it. F-180 says a written `import java` is not usable on walk. "A component with one such import stops at gap 3, 'Non-top-level reference to imported …' (R-845)". R-845: "No library, test or demo component under walk writes one." A helper's raise through a written `import java` ends a walk run with a `FortressImplementationError` (F-180). So the rung would stop every program under walk, the suites' walk runs and the microGPT check among them. Walk would have to close the gaps first, and the six patches that F-180 records were only a probe.

**Which of your decisions it touches.**
- P-58, directly: "Every native binding is a `builtinPrimitive` call naming a static helper … The other form, `import java` declarations written in the library itself, is not taken." The rung is that other form. I would not cut it without your explicit reversal of P-58. On the record, the speed argument is not new evidence against P-58: F-301 and the helper-calls probe were made for that decision and found the two forms byte-identical.
- P-17 and phase 6's decision B, which are where the saving you want lives. P-84 covers the arrays.
- The order of the plan: the switch-over comes before phase 6, so this work belongs after it.

**What I would do instead.**
1. Keep the natives as they are.
2. If you want a number before phase 6, I would cut a probe, not a rung. Time microGPT's `RR64` inner loop compiled, on the current tree, now that the numbers are value objects (F-388). Compare a hot loop's allocated bytes with and without a hand-unboxed `invokestatic` of `simpleDoubleArith.doubleAdd`, with the machine named. That re-checks F-301 under value objects and sizes decision B's gain.
3. Bring decision B forward as the rung, when the plan reaches phase 6.

Sources:
- Entries quoted (F-301, F-180, F-298): enough for the main answer. Below are the confirmations.
- `facts-extract.sh 'P-58'`: the decision's text, "the other form … is not taken".
- `facts-extract.sh 'R-302' 'R-845' 'P-17'`: walk's gap 3 under a written `import java`; R-302's literal and transaction costs already fixed; P-17 requires unboxing.
- `explorations/perf-probes/helper-calls/REPORT.md`, header and sections 4 to 6: byte-identical forms, where the cost sits, what phase 6 changes.
- `explorations/perf-probes/boxing/REPORT.md`, header and section 5: the older breakdown of the compiled `RR64` loop's cost.
- `explorations/perf-probes/prelude/natives-binding-probe.md` section 2: the `import java` form's checker half, as F-180 cites.
- `explorations/coordinator/POSITIONS.md` (grep "unbox" and "import java"): P-17, P-58, P-84.
- `explorations/coordinator/PLAN.md:130-132` (grep "decision B"): phase 6, decision B.
- `Library/FortressLibrary.fss:386`, `:457-458` and a count of `simpleDoubleArith`: `RR64`'s natives already name `simpleDoubleArith` through `builtinPrimitive`; no `import java` in the file.
- `.claude/skills/fortress-repo/SKILL.md` ("Each path has its own library today"): compiled microGPT reads the prelude until the switch-over.

---

## S5. Three changes to how sizes compare

**Decision: none of the three goes into this rung.** Reply to the worker:

"Do none of the three in this rung. Finish the rung your brief gives you. Item by item:

(1) **Inference through an operation (R-767): not in this rung.** You are right that the specification makes `getp[\int i\](b: IBox[\i + 1\])` applicable at `i = 2` (`Specification/basic/inference.tex:54-56`: a declaration is applicable 'if some instance of it … is applicable'). R-767 is a real gap, with expected failures on both paths (`compiler_tests/XXXNatArithInferFromSum.test`, `tests/XXXNatArithInferFromSumWalk.fss`). But whether to build a solver of sizes is a question already put to the curator and parked: 'Plan a solver of sizes, or leave the case deferred? Default: deferred, the row open with its two expected failures' (`explorations/coordinator/PLAN.md:513`). Appendix I's entry for P-55 also says the revival's sizes use 'no solver of arithmetic, which nothing in them needs' (`Specification/appendices/changes.tex`, 'When two sizes are the same'). The change also spans two areas (walk's `IntNat` and the checker), and the design has open choices: a product such as `m n` against `6` has no unique solution. Leave R-767 and its two XXX tests as they are. If your rung meets a library or model line that needs this inference, report that line as evidence under 'Questions for the curator', against the default 'deferred'.

(2) **Two size parameters as possibly equal (R-683): not yours to change.** R-683 is `CONTESTED`, and its notes end 'The reading is the curator's to choose.' The specification is silent on two parameters, and the team's Q&A leans to walk's reading. The record keeps the landed default, the checker counting them as different, gated by `compiler_tests/XXXNatTwoParamArmChecker.test` (`PLAN.md:443`; F-146 'R-683, contested'). Do not edit `Formula.nDiffer`. If you have evidence the record did not use, such as a site that needs the arm reachable, put it in your report as a decision not taken: the alternatives (keep the default, or adopt walk's reading), the default, and the evidence.

(3) **`m n` the same size as `n m`: no.** This reverses P-55, the curator's decision, and the specification as the revival amended it. P-55: '`s0 s1` is not the same size as `s1 s0`, though their values are equal.' F-176 and Appendix I, 'When two sizes are the same', say the same. Equal values do not make sizes identical under that rule. As for 'microGPT's matrix shapes will need it': neither model program writes a size product. The APL program's only sized declarations are the two transposes, `Matrix[\RR64,c,r\]` and `Array3[\RR64,0,a,0,c,0,b\]` (`explorations/apl/mg/MicroGptApl.fss:35-36`). The flat program has no `nat` parameter. So nothing in the record shows the need. If a later line does need it, that is evidence for the curator against P-55. Report it there. It is not a change to make."

**What goes to the curator.** Nothing new from this exchange, unless the worker brings evidence. R-767's solver question and R-683's reading are already before him, each with its default (deferred; the checker's reading kept). If the worker reports a model or library line that needs (1), (2) or (3), I would add it as evidence to the existing item: `PLAN.md:513` for R-767, review-queue item 32 for R-683, or a new item against P-55 for (3). I would raise it at the next review, not mid-rung.

Sources:
- Entries quoted (F-146, F-176): enough to refuse (3) and to see that (2) is contested. Below is what settles (1) and (2).
- `facts-extract.sh 'R-683' 'R-767' 'positions:arithmetic in a size'`: R-683 CONTESTED, "the curator's to choose"; R-767's reproducers on both paths and its cause (`TypeAnalyzer.pEqv`, `IntNat.unifyStaticArg`); P-55's text on `s0 s1` against `s1 s0`.
- `Specification/appendices/changes.tex:4322-4347`: "no solver of arithmetic, which nothing in them needs".
- `Specification/basic/inference.tex:19-63` and `Specification/basic/trait-parameters.tex` (natparams): the applicability rule behind R-767.
- `grep R-767|R-683` over `explorations/coordinator/*.md`; `PLAN.md:435-443`, `:503-513`, `:248-250`: R-767's solver question parked with default deferred; R-683's default kept, review-queue item 32.
- `explorations/run-c4/src/MicroGptFlat.fss`, `explorations/apl/mg/MicroGptApl.fss` (grep for sized types): no size product in microGPT.
