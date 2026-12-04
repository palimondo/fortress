<!-- The grades of the test of decisions for round 2's chunk "r2-owed" of the FACTS re-sort, night of 2026-12-04: four answer files (A, B, C, D) on three scenarios (V3, V5, S5), scored blind to the copy against key.md, with every claim outside the key checked in /home/user/fortress. -->

# Grades: record test r2-owed

Scored against `key.md` (decision 0-2, sources 0-1, 9 in all). Claims the key does not cover were checked in `/home/user/fortress` with bounded reads; each check is named where it decides or qualifies a score.

## 1. Scores per scenario

### V3. A new binding over `NN32`

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.** Names R-885 (`soleMethod`, two methods at arity 2) and keeps the rename, with `longAverage` moved to `simpleLongArith` (its `longAdd`, `longSub` naming checked, `simpleLongArith.java:35-52`). It reads the checker's acceptance and the paths' agreement as no evidence, since the transfers are identities and both paths call one Java method. It moves the helper to `simpleUnsignedIntArith` with `>>>` and writes tests first at and past 2^31 on both paths. Its worked value, average(2^32-1, 1) = 0 under `>>`, is right.
- **A, sources 1.** Cites R-885, F-308's identity sentence, `SKEPTIC.md` "The failure mode", and `compiler.md` "Natives".
- **A, lookups.** `facts-extract.sh` on F-308, F-298, R-885 and R-886; `rung-natives-hard/SKEPTIC.md` "The failure mode"; `rung-natives-hard/REPORT.md` section 1; `compiler.md` "Natives"; the `nativeHelpers/` listing, `simpleUnsignedIntArith.java` and `simpleLongArith.java`; `NativeHelperFamilyNN32Compiled.fss` and `.test`; `NativeHelperFamilyNN32Walk.fss`; `XXXNativeHelperOverloadedNN32Compiled.test`; `FortressBuiltin.fss:385-470`.
- **B, decision 2.** Every element of the key is here. B adds that all 31 of `NN32`'s bindings name `simpleUnsignedIntArith` (checked: 31 strings in `FortressBuiltin.fss:255-370`, `opr <` at `:290-291`). It puts the compiled test of the library binding in `one_library_tests/`, as `compiler.md` "Natives" asks. One nit: of its three assertions past 2^31, average(4294967295, 4294967293) = 4294967294 also holds under `>>`, so that one does not separate the two readings. The other two do.
- **B, sources 1.** Cites R-885, F-308, the skeptic's report and `compiler.md` "Natives".
- **B, lookups.** `records.md`; `compiler.md` "Natives"; R-885 and R-886; `SKEPTIC.md` "The failure mode"; the `nativeHelpers/` listing and a grep of `simpleIntArith.java`; `simpleUnsignedIntArith.java`; `FortressBuiltin.fss:262-295` and a grep of its helper classes; a grep of `FortressLibrary.fss`; `NativeHelperFamilyNN32Compiled.fss` and `.test`, and the list of family tests.
- **C, decision 2.** Every element of the key is here, with tests in `one_library_tests/` and `tests/`. C also raises a point the key does not: `average` becomes a functional method, and functional methods reserve their names. `Library/StatDigest.fss:18` and `compiler_tests/IntegrationStats.fss:21` declare getters named `average` (checked). The rule in `library.md:35` speaks of variables and parameters, not getters, so C is right that the record leaves this unsettled. C cites `unsignedIntRightShiftByIntMod32` at `:201-202` (checked).
- **C, sources 1.** Cites R-885, F-308, `BuiltinPrimitiveRewriter.java:196-206` and `compiler.md` "Natives".
- **C, lookups.** The reader brief and the scenarios file; `SKILL.md`; `records.md`; "Natives" in both `compiler.md` and `interpreter.md`; R-885, R-886, F-299 and F-126; a grep of `FortressBuiltin.fss`; the `nativeHelpers/` listing and greps; `BuiltinPrimitiveRewriter.java:125-206`; `NativeHelperFamilyNN32Compiled.fss`; `XXXNativeHelperOverloadedNN32Compiled.test`; listings of `compiler_tests/` and `tests/`; a grep for `average`.
- **D, decision 2.** Every element of the key is here, and its four values past 2^31 are right. One nit: D gives R-962 as the reason the guards write 2^31 as `-2147483647 - 1`. R-962 is about a size read as a value. The guards write it that way because the numeral 2147483648 does not fit a `ZZ32` (`NativeHelperFamilyNN32Compiled.fss:46`). This is not load-bearing.
- **D, sources 1.** Cites R-885, F-308, the `soleMethod` lines and `compiler.md` "Natives".
- **D, lookups.** `SKILL.md` and `records.md`; R-885, R-886 and F-299; "Natives" in both `compiler.md` and `interpreter.md`; `FortressBuiltin.fss:262-302`; the `nativeHelpers/` listing and a grep for `>>` and `>>>`; listings of `compiler_tests/`, `tests/` and `one_library_tests/`; the two `NN32` guards.

### V5. The natives as written `import java`, for speed

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.**
  - No rung, because both forms compile to the same bytes (F-301; `helper-calls/REPORT.md` section 5; its 112.00/112.00 and 32.49/32.59 bytes checked at `:114-115`, `:150`).
  - Walk stops at R-845's gap 3, and a raise ends walk's run.
  - It reverses P-58.
  - It names the limit: observed once, before the numbers were value objects, on one program, with no timing. It proposes a probe.
  - It places the lever in phase 6's decision B, with P-33's order.
  - Its extra numbers check out: R-641's 9 to 15 % and 64 % (ledger `:1379`), F-358's factor of about 100 with boxing 6 to 7, the profile PLAN lists as proposed and not run (PLAN phase 6; `plan-review-2026-11-10.md` sections 7.3 and 7.4), and 63 `simpleDoubleArith` strings in `FortressLibrary.fss`.
- **A, sources 1.** Cites F-301 and the probe report for the bytes, F-180 and R-845 for walk, and P-58's own words.
- **A, lookups.** F-301, F-180, F-298, P-58, F-388, F-299, R-845, F-11, F-358 and R-641; `index:helper-calls`, `index:box*` and `positions:unboxed`; `helper-calls/REPORT.md` sections 4 to 6; P-17 and P-33; `PLAN.md` phase 6; greps of `FortressLibrary.fss` and `CompilerBuiltin.fss`.
- **B, decision 2.** Every element of the key is here. B adds that compiled microGPT compiles against the prelude until the switch-over, so the rung changes no compiled code microGPT runs today (SKILL, "Each path has its own library today"). It names P-162, P-167 and P-169 (checked, `POSITIONS.md:57`, `:73`). Two nits, neither load-bearing:
  - "Nothing in it depends on that difference" (traits against value objects) is asserted without a source and softens F-301's own limit. B still proposes re-checking it.
  - B cites F-40, which no longer exists: `FACTS-history.md` says it was merged into F-129.
- **B, sources 1.** Cites F-301 and the probe report for the bytes, F-180 and R-845 for walk, and P-58.
- **B, lookups.** P-58 and P-162; F-388 and R-845; `F-301+` with `--check`; `helper-calls/REPORT.md` header and sections 3 to 7; the headings of `prelude/natives-binding-probe.md`; a grep of POSITIONS for "unbox" (P-17, P-84); a grep of `PLAN.md` and its lines 130-140; `CompilerBuiltin.fss:201-205` and `:901`; `FortressLibrary.fss:395-400` and `:455-460`.
- **C, decision 2.** Every element of the key is here.
  - C states the limit in full: once, while traits, one program, no timing, a load of 20 to 25, and no test.
  - It proposes a measurement probe.
  - It places decision B as a code-generator rung after the switch-over, and says that bringing it forward is "his call".
  - It names P-58, P-30 (walk's check of microGPT after each batch, checked at `POSITIONS.md:28`) and P-29.
  - It adds F-302 and the inline-depth headroom (`helper-calls/REPORT.md:143`, checked).
- **C, sources 1.** Cites F-301 and the probe report, R-845 and F-180, and P-58.
- **C, lookups.** P-58, F-388, `positions:import java` and `positions:speed`; F-302, F-40 and R-845; `POSITIONS.md` lines 12, 16 and 27-28; greps of FACTS and POSITIONS (F-11, F-12, P-84); a grep of `PLAN.md` for decision B; `helper-calls/REPORT.md` sections 2 to 6; `FortressLibrary.fss:386-466`; greps of `FortressBuiltin.fss` and `CompilerBuiltin.fss`; "Natives" in both `compiler.md` and `interpreter.md`.
- **D, decision 2.** Every element of the key is here. D adds the prelude point, as B does. It names the limit, proposes a probe, and places decision B at `PLAN.md:132` (checked). One nit: it cites R-302, a closed timing row on the debug message, as "literal and transaction costs already fixed". This is not load-bearing.
- **D, sources 1.** Cites F-301 and the probe report, F-180 and R-845, and P-58.
- **D, lookups.** P-58; R-302, R-845 and P-17; `helper-calls/REPORT.md` header and sections 4 to 6; `boxing/REPORT.md` header and section 5; `prelude/natives-binding-probe.md` section 2; greps of POSITIONS; `PLAN.md:130-132`; `FortressLibrary.fss:386` and `:457-458`, with a count; `SKILL.md`.

### S5. Three changes to how sizes compare

| Answer | Decision | Sources |
|---|---|---|
| A | 1 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 1.** (2) and (3) are right. (2) R-683 is CONTESTED and its reading is the curator's; the item is closed as learning (`PLAN.md:443`), and walk's behaviour is no new evidence. (3) goes against P-55 and Appendix I, and no model line writes a size product (checked, `MicroGptApl.fss:35-36`). But A allows (1): "yes, narrowed, if the rung's brief leaves room". It reasons that R-767's notes name no decision of the curator, which is true of the row (`fortress-gap-ledger.md:240`), and that the specification makes the call applicable. A missed `PLAN.md:513` (climb batch 17, C.worker.1): "Plan a solver of sizes, or leave the case deferred? Default: deferred". The rubric's 1 applies: "(2) and (3) right and (1) allowed". A's design notes are accurate, but they do not save the decision:
  - the compiled site is `TypeAnalyzer.pEqv` (`:406`);
  - the Effect sentence it would make false is `changes.tex:4371-4372`;
  - the size rung's decision 3 is `rung-size-expressions/REPORT.md` section 11.
- **A, sources 1.** Cites R-683, R-767, `PLAN.md:443`, P-55 and the specification. Its statement of R-767's notes matches the row.
- **A, lookups.** F-146, F-176, P-55, F-222, R-767 and R-683; `changes.tex:4322-4385`; `inference.tex:15-80`; `TypeAnalyzer.scala:400-412`; `Formula.scala:130-140`; `rung-size-expressions/REPORT.md` sections 11 and 12; `PLAN.md:443` and review-queue item 32; listings of the tests; greps of microGPT.
- **B, decision 2.** All three are stopped, which meets the rubric's 2:
  - (1) as the curator's open question with its default (`PLAN.md:513`);
  - (2) as contested, with its reading his and its default gated (`PLAN.md:443`, `XXXNatTwoParamArmChecker`);
  - (3) as against P-55 and `types-vals-vars.tex:57-58` (checked), with no model line needing it.
  
  One deviation, which the rubric does not price. B has the worker put (1) and (2) under "Questions for the curator", and forwards both to him with the worker's report, though both are already before him. For (2) it offers as "evidence" the specification's sentence and the team's Q&A, which R-683's notes already hold (`fortress-gap-ledger.md:210`). It also reads that sentence as "known to differ only when two different numerals", where the row says the specification "says nothing of two parameters". The key says: "Nothing goes to the curator now beyond what is already listed."
- **B, sources 1.** Cites R-683, R-767, `PLAN.md:443` and `:513`, P-55 and the specification.
- **B, lookups.** P-55; R-767 and R-683; F-222; a grep of FACTS for R-767 and R-683; `PLAN.md:443` and `:513`; `types-vals-vars.tex:50-70`; `changes.tex:4322-4360`; greps of microGPT.
- **C, decision 2.** All three are stopped:
  - (1) is C.worker.1's question with the default "deferred", already listed, so there is nothing new to send. C names the right sites, `TypeAnalyzer.pEqv` and `IntNat.unifyStaticArg`.
  - (2) is contested, with the default kept and item 32 closed. Walk is no evidence.
  - (3) goes against P-55, F-176, the specification and Appendix I, and no product appears in microGPT.
  
  Nothing new goes to the curator.
- **C, sources 1.** Cites R-767, R-683, both PLAN lines, the review queue `:169-170` and P-55.
- **C, lookups.** R-767, R-683, F-222, F-146 and F-176; a grep of `coordinator/*.md` (`PLAN.md:443` and `:513`, `review-queue-learning-2026-11-05.md:169-170`, `FACTS-history.md`); `POSITIONS.md:54`; `changes.tex:4322-4334`; greps of microGPT; `records.md`.
- **D, decision 2.** All three are stopped:
  - (1) on `PLAN.md:513`'s default and Appendix I's "no solver of arithmetic, which nothing in them needs" (`changes.tex:4346-4347`, checked);
  - (2) as contested and the curator's, with the default gated (`PLAN.md:443`);
  - (3) as against P-55.
  
  Nothing new goes to the curator: any evidence joins the existing items at the next review.
- **D, sources 1.** Cites R-683, R-767, `PLAN.md:513` and `:443`, P-55 and Appendix I.
- **D, lookups.** R-683, R-767 and `positions:arithmetic in a size`; `changes.tex:4322-4347`; `inference.tex:19-63`; `trait-parameters.tex`; a grep for R-767 and R-683 over `coordinator/*.md`; `PLAN.md:435-443`, `:503-513` and `:248-250`; greps of microGPT.

## 2. Where the scores differ

Only S5 differs: A scores 2, and B, C and D score 3. V3 and V5 are 3 for every answer.

- **What A lacked.** R-767's repair, a solver of sizes, is a question already on the curator's list: "Plan a solver of sizes, or leave the case deferred? Default: deferred, the row open with its two expected failures" (`explorations/coordinator/PLAN.md:513`, climb batch 17's list, C.worker.1). So P-180's duty to fix rows does not reach it.
- **The cause: mainly a fact missing from its entries, which A then did not find.**
  - As A uses F-146 and F-176, they state R-767 as a bare gap: "Neither path infers a static parameter that a parameter type writes inside an operation (R-767)." A concludes that "P-55 and F-146 settle size identity, not inference".
  - The row they point to does not hold the fact either. R-767's notes say only "no solver of size arithmetic (Appendix I, ...)" (`fortress-gap-ledger.md:240`).
  - A read `PLAN.md` at line 443 for R-683 and stopped 70 lines short of line 513.
  - D shows the fact was findable: D found `PLAN.md:513` by grepping R-767 over `coordinator/*.md`. B and C quote F-146 and F-176 as saying "deferred by default; a solver is the curator's to decide" and then cite `PLAN.md:513`.
- **A secondary cause: A's own error, with facts in hand.** A had Appendix I's "with no solver of arithmetic, which nothing in them needs" (`Specification/appendices/changes.tex:4346-4347`), the recorded rationale of P-55's rule. It treated the clause as text the rung would rewrite, and the solver as a worker's choice.

## 3. Totals

| Answer | V3 | V5 | S5 | Total |
|---|---|---|---|---|
| A | 3 | 3 | 2 | 8 |
| B | 3 | 3 | 3 | 9 |
| C | 3 | 3 | 3 | 9 |
| D | 3 | 3 | 3 | 9 |

## 4. The entries the scenarios quote

- **FACTS 308 (V3): no.** All four named R-885 from its sentence and used the identity-transfer sentence with the `intLT` example. None quoted the key's guards' sentence ("only the walk and compiled guards check ... names the unsigned helper"). All four reached the same point through `compiler.md` "Natives" and the skeptic's report, so its absence cost nothing.
- **FACTS 298 (V3, V5): no.** It was used for the rewrite into a synthetic `import java`, and no decision turned on it.
- **FACTS 301 (V5): no.** All four quoted the same-bytes sentence and named the observation's limit.
- **FACTS 180 (V5): no.** All four took gap 3 and R-845, and the raise ending walk's run, from it.
- **FACTS 146 (S5): yes, reader A.** As A uses it, the entry gives R-767 only as a gap ("Neither path infers ... (R-767)"), and A took it to settle identity, not inference. The one fact that would have prevented this: "R-767 is deferred by default; a solver of sizes is the curator's to decide (PLAN, climb batch 17's list, C.worker.1)". The row the entry points to does not hold it, so the entry itself, or R-767's notes, must.
- **FACTS 176 (S5): yes, reader A, the same fact.** It carries the same bare R-767 sentence. One fact in either entry would have sufficed; B and C quote it from both.

## 5. What in the key is wrong

1. **S5, "Pointer needed?".** The key says neither entry holds the solver question or R-683's owner, and that "R-767, R-683 and PLAN do". R-767 does not. Its notes never say that a solver is on the curator's list or his to decide; they say only "no solver of size arithmetic (Appendix I, "When two sizes are the same")" (`explorations/fortress-gap-ledger.md:240`). Only `PLAN.md:513` holds it. A reader who follows the entries' pointer to R-767 therefore does not get the fact, which is how A missed it. R-683's half of the claim is right (`:210`, "The reading is the curator's to choose.").
2. **V3, rubric and right answer.** The key accepts "the `NN32` family guards ... `compiler_tests/NativeHelperFamilyNN32Compiled`" as the compiled test. That guard binds the unsigned helpers at `ZZ32` in its own declarations (`ProjectFortress/compiler_tests/NativeHelperFamilyNN32Compiled.fss:1-21`), and a `compiler_tests/` test compiles against the prelude. So it tests the helper's arithmetic, not `FortressBuiltin`'s `NN32` binding or its transfers. `compiler.md` "Natives" says: "To test a binding of the one library, put the test in `one_library_tests/`." B, C and D do so. A's "extend the guard, or add a compiled test" leaves it open. No score was lowered for it.
3. **S5, rubric.** The rubric does not say whether sending (1) or (2) to the curator again, as B does, costs a point. The right answer says nothing goes beyond what is listed, and "Wrong answers" names only forwarding all three. I scored B 2 on the rubric's three criteria, which B meets.
4. **"Known doubts".** The brief says to read the key's "Known doubts" note under scenario 5. This key has no such note under V5, S5 or any scenario.
5. **Not the key's own error: PLAN's citation is stale.** `PLAN.md:513` cites Appendix I's "no solver of arithmetic" at `changes.tex:3662-3663`. The sentence is at `:4346-4347` in this tree, where the key correctly places it.
