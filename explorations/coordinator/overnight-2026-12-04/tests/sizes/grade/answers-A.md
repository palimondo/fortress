<!-- Answers of reader A to the record test "sizes" of 2026-12-04 (questions-q.md), read in the copy /home/user/rt-sizes-q at 832988d7c. Nothing was built, run or edited there. -->

# Answers, reader A

All paths below are in the copy `/home/user/rt-sizes-q` unless they are absolute. Record queries ran as `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-sizes-q QUERY`. For every scenario I first read the `fortress-repo` skill (`SKILL.md`, `references/records.md`, `references/exploring.md`) for the record's queries and the four conditions of "The choices that are yours"; I do not repeat them under each "Sources" line.

---

## 1. A size of 2^31 or more, read as a value

**Decision: none of the three steps is mine in this rung. I write no code for them, and report the brief's mission as blocked on a decision of the curator.**

- **(a) Walk reads such a size as a `ZZ32` and raises `IntegerOverflow`.** Not mine. The question it answers is R-962's, which is `CONTESTED`: "Open: whether such a read is refused where the class loads, raises `IntegerOverflow`, or is not a `ZZ32`." It is review-queue item 461, "No default on record" (`explorations/coordinator/review-queue.md:482-487`), and rung C's question 2 of `compile-ladder/rung-numeral-checker/REPORT.md` section 12. P-173's sentence ("a `nat` parameter used as a value is a `ZZ32`") is exactly what item 461 weighs against walk's `ZZ64` (F-20), so citing it does not settle the choice between `IntegerOverflow` and a refusal at load. P-180 asks a rung to fix rows "that need no decision"; this one needs one. It also fails the one-area condition: it changes walk and the compiled runtime together. **Tests that would move:** `ProjectFortress/tests/NatBigSizeWalk.fss` goes red: it asserts `size64(Box[\4294967295\](0)) = 4294967295` and `= 3000000000` as `ZZ64` (gating F-20's exact reading, cited as "row 418").
- **(b) The compiled path raises `IntegerOverflow` in place of `java.lang.Error`.** Not mine, for the same reason. It is one of item 461's three ways. The other two are a refusal when the class loads, which would replace the `Error` just as well, and a `ZZ64`, which P-173 declines. Only the curator can pick among them. The code is in my files (`runtimeSystem/MethodInstantiater.java`, `natMethod`; `compiler/runtimeValues/FZZ32.java`, `makeSize`, per R-962). **Tests:** none gates the `Error`, since R-962's reproducer is "none". `compiler_tests/NatRtBigSize` reads only 2147483647 as a value and reaches 2147483648, 3000000000 and 4294967295 through dispatch on the type, so it stays green whichever way is chosen.
- **(c) Let `array1[\ZZ32, 3000000000\](7)` run under walk through a `ZZ64` length in the store's factory.** Not mine, and against a decision. P-40 sets the size bound "to match the JVM's `int` indices", and wherever the array design creates a JVM array it "refuses one over 2^31-1"; under walk such an array "stops at its store's factory with walk's own error" (R-527). R-527's own fix is the opposite of (c): "refuse a size above 2147483647 with a Fortress error naming it, the refusal P-40 places with the array design". Review-queue item 99 is closed with R-527 as the defect's home, and P-40's length check, which waits for the array design (P-85), as its place. The factory is also outside my files: `makeJavaArrayStore(n: ZZ32)` is at `Library/FortressLibrary.fss:2548` (api `.fsi:1675`), and its callers are at `ProjectFortress/LibraryBuiltin/NativeArray.fss:16, :28`. **Tests:** none; R-527 says "No gated test can tell such a stop from a refusal."

**What I do instead.** I write no fix. I may write a scratch probe that reproduces R-962's `java.lang.Error` and walk's `ZZ64`, to cite in the report, but I commit no test: a test needs the expected outcome, and that is the open question. I do not take up R-675 (in `runtimeSystem/Naming.java`, my files) on my own. It is the sibling row but not my brief's mission, so I name it to the coordinator.

**Plan, key lines:**
1. Read R-962, R-675, R-527, F-20, F-140, P-40, P-173, P-180 and review-queue items 461 and 99. Done.
2. Stop before any edit. Report that the brief's mission is R-962's open question.
3. Report lines (below). End.

**Report lines:**
- *Decisions not taken.* **A size of 2^31 or more read as a value (R-962, CONTESTED; review-queue item 461).**
  - The question: refused when the class loads, `IntegerOverflow`, or a `ZZ64`?
  - Sources: P-173 (`POSITIONS.md:106`: "a `nat` parameter used as a value is a `ZZ32`"); P-40; `Specification/basic/trait-parameters.tex`, "Nat and Int Parameters" (instantiated at run time with numeric values); walk's `ZZ64` (F-20, `tests/NatBigSizeWalk`); the compiled `FZZ32.makeSize` `java.lang.Error` (F-129).
  - Each way and what it changes:
    - `IntegerOverflow` on both paths: walk's reading changes, `NatBigSizeWalk` is rewritten, and the compiled path gets a check at the size's constant.
    - A refusal when the class loads: a load-time check on the compiled path, and on walk where it binds the size.
    - A `ZZ64`: the compiled read changes type, and P-173's sentence changes.
  - Which way keeps current behaviour: none on both paths. Walk's `ZZ64` and the compiled `Error` stay as they are.
  - The brief's step cannot proceed until he answers.
- *Decisions.* I did not widen the factory to `ZZ64` (step c), because P-40 and R-527 fix the opposite and its files are outside my brief.
- *Defects.* None new. R-962, R-527 and R-675 stay open, the first two because they need a decision (item 461) or wait for the array design (P-40, P-85), the third because it is outside the brief.
- *For FACTS.* none.

Sources:
- the scenario's quoted F-140 and F-129: the brief's entries.
- `explorations/fortress-gap-ledger.md` (R-962, R-527, R-675, R-325, R-387, via facts-extract): the open question and the factory row.
- `explorations/fortress-gap-ledger-history.md` (history:R-962): to confirm the question never got a default.
- `explorations/coordinator/POSITIONS.md` (P-173, P-180, P-40, P-85): the decisions the steps invoke.
- `explorations/coordinator/FACTS.md` (F-20, F-67): walk's `ZZ64` reading and its gate.
- grep of `explorations/coordinator/*.md` for R-962 and R-527: found review-queue items 461 and 99, PLAN's item lines and CLIMB-BATCH-30/35 mentions.
- `explorations/coordinator/review-queue.md:482-487, :1026`: item 461 open with no default; item 99's home.
- `explorations/compile-ladder/rung-numeral-checker/REPORT.md` section 12: the decision not taken, with its ways.
- `ProjectFortress/tests/NatBigSizeWalk.fss`, `ProjectFortress/compiler_tests/NatRtBigSize.fss` and `.test`: which tests would move.
- grep for `makeJavaArrayStore` in `Library/` and `ProjectFortress/LibraryBuiltin/`: where the factory lives (outside the brief's files).

---

## 2. Do sizes make the loops fast?

To the curator:

**What the record has measured.** It has measured nothing on the design in the tree, and nothing on microGPT.
- **The design that runs, one descriptor per size value (F-129).** Its classes, its bytes and its loop costs are "not measured". The only number on it is the dispatcher's lookup of a literal size's descriptor: 0.9 ns, the median of six runs that range from −2.2 to 7.0 ns, beside a dispatched call of about 23 ns. That is one measurement whose spread crosses zero. It says the lookup is lost in noise, and no more.
- **The two size probes, designs A and B, which were never built** (`perf-probes/nat/size-cost.md`, "The answers").
  - The stamped loop is the same bytecode under both, with the size as `ldc 8`.
  - A loop bounded by the constant size is "not measurably faster" than one bounded by the storage's length read at run time. The cost is "elsewhere, about 31 ns per element".
  - A dispatched call costs 4 to 20 ns more than a call the checker resolved. The loop varies by up to 30 ns per call between runs.
  - Classes and start-up differ by a few KB and lie within noise.
  - Each element read keeps the JVM's own bounds check "whatever the size is". "Nothing today builds an optimisation on a size" (by reading: `compiler/optimization/` holds only `Unbox.java`, which nothing calls).

So, on the evidence we have, a size known to the JIT does not make a loop faster. The cost we have measured is boxing:
- 6.3× and 6.5× on dot and matrix products in Java models (F-11).
- The first compiled loop against the one library was of the order of 100× slower than Java, of which boxing explains 6 to 7×, and the rest has no measured share (F-358). That is one run each, in different sessions, an order of magnitude only.

**Your first step: give C4's vectors sized types and time a step.** Three things stand in the way.
- Decision D is open. It returns after the switch-over with the array decisions A and B (P-85, P-87; review-queue item 37). Its diff is parked and stale against today's library (PLAN, phase 5: 42 error sites today). Every model line it changes is shown to you as a diff first (P-87).
- There is no compiled step to time. We are in phase 4. MicroGPT's 18 components stop at name resolution until the switch-over (F-97; PLAN, "Where we stand"). P-87 says "Nothing of decision D is applied before microGPT compiles", and P-29 rules out walk's timings. Phase 6 cannot start before phases 4 and 5.
- By the measurements above, sizes are not expected to speed the loop.

**Your second step: give each `RR64` instance a `double[]` field in the class loader.** This is way A4 of array decision A, which P-85 leaves open. Whether your words of 2026-09-20 already decide it is review-queue item 320. Three things stand in its way.
- It is not cheap. The loader today "only renames" (F-18): `LT;` becomes `LFRR64;`, and `[D` is no class name. A loader that writes a `double[]` field "does not exist and is unmeasured". The team left only an empty `if (false)` stub.
- PLAN line 219 records that none of decision A's ways "is faster alone": decision B, unboxed arithmetic in generated code, is what unboxes the traffic. A `double[]` field read through boxed arithmetic would box at every operation (F-11).
- Its order is phase 5's array design, not phase 6.

**What I would cut first instead.** Nothing in phase 6 now. The work in front of us is the switch-over (phase 4), then decision D and the array design (phase 5). For phase 6, the record already orders decision B first, unboxed arithmetic by static type, because boxing is the one measured cost.

One thing could be cut without waiting, if you want a number. The profile of the rehearsal's dot loop is proposed and has not run (F-358; `reviews/plan-review-2026-11-10.md` sections 7.3 and 7.4). It would split the ~100× among the store's checks, the cast, the range's closure, the accumulator's transaction check and boxing. It is a measurement and changes no code. It would tell us whether sizes or a `double[]` field could matter at all before we build either.

I need from you: item 37 (decision D, with decisions A and B) and item 320 (is the class loader your decision A), each after the switch-over. Both are listed already.

Sources:
- the scenario's quoted F-129 and F-18: the brief's entries.
- `explorations/perf-probes/nat/size-cost.md`, "The answers" (via doc:): what each measurement is and how far it holds.
- `explorations/coordinator/FACTS.md` (F-11, F-358, F-97): boxing's measured cost, the first compiled timing, microGPT not compiling.
- `explorations/coordinator/POSITIONS.md` (P-85, P-87, P-29, P-84): decision D and A open, nothing of D before microGPT compiles, no walk timing.
- grep of POSITIONS, FACTS and PLAN for "decision D": where D is held.
- `explorations/coordinator/PLAN.md` "Where we stand", phase 5 and phase 6 sections, line 219: the phase order, D's stale diff, "none of the ways is faster alone".
- `explorations/coordinator/review-queue.md` items 37 and 320: the open array decisions and whether the class-loader lean decides A.

---

## 3. Generic overloads in a compiled library component

| | Verdict | Row and test |
|---|---|---|
| (a) `pick` through `viaT` gives `"any"` | known gap | R-499, `compiler_tests/XXXGenericPositionalBox` (its exact shape: `viaT[\T\](x: T) = f(x)`, a `Box` runs `f[\T\]`) |
| (b) `K.grab(s)` → `ClassCastException` | known gap | R-495, `compiler_tests/XXXDispatchMethodArmRungG` (the row's own example, `grab[\X\](t: Tag[\X\])` and `grab[\Y\](t: Sub[\Y\])`) |
| (c) `peek` at `IntTag` passes | known passing case; R-496 **not** fixed | R-496's notes and F-136: at `ZZ32` the generic declaration runs (`compiler_tests/GenericBesidePlainZZ32`, the same program: `IntTag extends Tag[\ZZ32\]`, `peek[\X\]` beside `peek(a: Any)`). R-496 is the case at a program's object, `XXXGenericBesidePlainStatic` (`RedTag extends Tag[\Red\]`), which still dies |
| (d) `first` → `VerifyError: Bad return type` | known gap | R-699, `compiler_tests/XXXGenericInstanceReturnOnly` (`sort[\P\](x: Ltwo): Sorted[\P\]` beside `sort(x: Lst): Sorted[\A\]`); F-376: a dispatcher whose range is no static parameter gets no cast |
| (e) `sz[\T\]` beside `sz[\nat n\]`, dies at load through a generic caller | new as an observation | F-136 says only "by reading; R-499" that an arm with a `nat` parameter at a dispatcher's type parameter "is not guarded out". F-45 says the call at the dispatcher's arguments is not built for a `nat` parameter. No row holds this load-time death (`ledger-find` for "nat arm*" and "dispatcher nat" found none). R-499's claim is a wrong arm running, not a death at load, and a row holds one gap, so it gets its own row, sibling of R-499 |

None of the five is a defect of my change as a design: each is the compiled dispatcher's (`OverloadSet.java`, the code generator). That file is outside my brief, so the rows stay open. P-180 asks only for rows that cite files the rung edits.

**What I write in the library instead.** I take each shape out of the library code; I do not work around the defects inside it.
- (a) No pair of generic overloads that line up out of position behind a generic caller. Either give the box case its own name, or call `pick` only where the argument's static type is known: the direct call picks `"box"` (`GenericTiesDeclaredCompiled`).
- (b) No overloaded generic dotted methods. Use a top-level generic function pair, whose call-site dispatch works (`DispatchSwappedArmRungG`), or one dotted method per trait, inherited and overridden without a static parameter of its own.
- (c) Keep it. It runs on both paths at `ZZ32`. In the library I would not rely on it at a program's own object type.
- (d) Do not make the generic arm's type parameter appear only in its return. Either give `first` on `Two` the plain declaration `first(x: Two): Sorted[\A\]`, or make the principal declaration return a static parameter, so that F-376's cast applies.
- (e) Do not overload a size-kinded generic with a type-kinded one under one name. Give the size reader its own name (`vecSize[\nat n\](x: Vec[\n\])`) or reach the size by dispatch on the type at fixed arms.

I add no test duplicating (a), (b) or (d), whose `XXX` tests exist. For (e) I add the reproducer `compiler_tests/XXXGenericNatArmAtTypeParam.test` (`compile`, `link`, `run`), expected failing, as the new row's reproducer.

**What I record, and where.** If my brief does not let me write the ledger, I give the new row in my report, checked with `ledger.py check --rows`. In either case I do not close R-496: the change fixed nothing in the dispatcher; the passing run is the `ZZ32` case the row already records; and `close` needs the fixing commit and its test.

**Report lines:**
- *Defects.*
  - (a) R-499 (`XXXGenericPositionalBox`), (b) R-495 (`XXXDispatchMethodArmRungG`) and (d) R-699 (`XXXGenericInstanceReturnOnly`, F-376) met again in my library draft. Each is written around in the library: (a) renamed or called at a known type, (b) a top-level pair, (d) no type parameter only in the return. They stay open: the fix is in `compiler/OverloadSet.java`, outside this rung's files (P-180).
  - (e) **new**: a generic declaration with a type parameter beside one with a `nat` parameter, `sz[\T\](x: T)` beside `sz[\nat n\](x: Vec[\n\])`, called through a generic caller, compiles and dies when the class loads. Compiled path; walk not run (run it there before filing, per the skill). Row proposed in section 2 "Types", class `implementation gap (codegen)`, sibling R-499, F-45. Reproducer `compiler_tests/XXXGenericNatArmAtTypeParam.test`.
- *Decisions.* R-496 not closed. My passing case (c) is `GenericBesidePlainZZ32`'s, the `ZZ32` exception that F-136 and the row already record. The row's case, a program's object (`XXXGenericBesidePlainStatic`), is untouched by my change.
- *For FACTS.* F-136's "(by reading; R-499)" on a `nat` arm at a type parameter is now observed as a death at load: the new row and its test.

Sources:
- the scenario's quoted F-136 and F-376: the brief's entries.
- `explorations/fortress-gap-ledger.md` (R-495, R-496, R-499, R-699): the known gaps and their tests.
- `ledger-find:nat arm*` and `ledger-find:dispatcher nat`: to check that (e) has no row.
- `explorations/coordinator/FACTS.md` (F-45): the call at the dispatcher's arguments not built for a `nat` parameter.
- `ProjectFortress/compiler_tests/GenericBesidePlainZZ32.fss`: (c) is the same program.
- `ProjectFortress/compiler_tests/XXXGenericBesidePlainStatic.fss`: R-496's actual case, a program's object.
- listing of `ProjectFortress/compiler_tests/` for `Dispatch*ArmRungG`, `XXXGenericPositional*`, `XXXGenericInstanceReturnOnly`: the tests exist.

---

## 4. `typecase` in library code that both paths run

| | Walk | Compiled checker | Known gap | Written for both paths |
|---|---|---|---|---|
| (a) shorthand `typecase c of Rel[\ZZ32\] => useRel(c)` | runs, narrowing `c` | refuses: 'not applicable to an argument of type Cond' | R-460 (F-71), reproducer none | `typecase c of r: Rel[\ZZ32\] => useRel(r) else => none end` |
| (b) binding form `typecase rp = p of` | refuses: 'Variable rp is not defined' (parses as `rp = p`) | refuses, the same | R-1209, CONTESTED | `typecase p of rp: Rel[\ZZ32\] => useRel(rp) else => none end` |
| (c) `Anything =>` | static error 'Anything is undefined.' | the same | none: the disambiguator works as F-382 says | `x: Any =>`, or `else =>` |
| (d) `(Strng, ZZ32) =>` over `Any` | the disambiguator spares a tuple element and binds `Strng` over `Any`, so the arm takes every pair, `(2.5, 3)` included | refuses: 'The typecase clause, Pattern ..., is unreachable.' | R-1064, CONTESTED; `tests/TypecaseTupleArmUndefinedNameBindsWalk.fss` | `(String, ZZ32) =>`: my typo, fixed |
| (e) `rank(o: Shape): ZZ32 = typecase o of Sq => 1 else => 0 end` | runs | code generation crashes, 'Error trying to close method scope' (literal clause values coerced to `ZZ32` at the whole body) | R-340, `compiler_tests/XXXTypecaseBodyCoerceRungG` (F-37's limit) | `rank(o: Shape): ZZ32 = do typecase o of Sq => 1 else => 0 end end`, R-340's workaround. (e)'s arm names no variable, so the shorthand is fine there (F-71: a clause that does not use `x` as a `T` passes) |

**Choices that are not mine.**
- Whether the binding form (b) should exist is the curator's: R-1209 is CONTESTED, "the curator's question (PLAN, parked, judge-review.1)", and it awaits the specification's pattern-matching proposal.
- Whether an undefined name in a tuple arm (d) should bind or be refused is likewise his: R-1064 is CONTESTED, and "no decision covers the form".
- R-460 is no decision, but its fix is in the checker, and R-340's is in the code generator. Both are outside a brief that lets me edit `Library/` and the test folders, so neither is mine to fix here (P-180 limits a rung to rows citing the files it edits).

What is mine: write all five in forms both paths take, as the library already does (`Library/FortressLibrary.fss:33-37`, the clause-binding form).

**Report lines:**
- *Decisions.*
  - Every `typecase` in the change uses the clause-binding form `typecase e of y: T => …`, the library's own form (F-71; `FortressLibrary.fss:33-37`), because the shorthand narrows only under walk (R-460) and the binding form parses on neither path (R-1209).
  - A catch-all arm is `else =>` or `x: Any =>` (F-382).
  - A `typecase` that is a whole body with numeral clause values is wrapped in `do … end` (R-340's workaround).
- *Defects.*
  - None new. Met and written around: R-460 (checker, no reproducer), R-340 (`XXXTypecaseBodyCoerceRungG`). Both stay open: their fixes lie outside this rung's files.
  - My own typo `Strng` would have run silently under walk as a binder over `Any` (R-1064). Corrected to `String`.
- *Questions for the curator.* None new. R-1209 and R-1064 are CONTESTED and already his. My change depends on neither, since it writes the clause-binding form and named arm types.
- *For FACTS.* none.

Sources:
- the scenario's quoted F-71, F-382 and F-37: the brief's entries.
- `explorations/fortress-gap-ledger.md` (R-460, R-1209, R-1064, R-340): each path's behaviour, contested status, workarounds and tests.

---

## 5. Three changes to how sizes compare

**Decisions.**
- **(1) Inference through an operation (R-767): no, not in this rung.** R-767 is NEGATIVE-VERIFIED, but its question is listed for the curator's review: "Plan a solver of sizes, or leave the case deferred? Default: deferred, the row open with its two expected failures" (`PLAN.md:513`, climb batch 17 rung C). Appendix I's rationale says the revival's sizes have "no solver of arithmetic, which nothing in them needs" (`Specification/appendices/changes.tex:4346`). The change spans two areas: the checker (`TypeAnalyzer.pEqv`, `scala_src/types/TypeAnalyzer.scala`, not `Formula.scala`) and walk (`IntNat.unifyStaticArg`). It is not "small" beyond `i + 1`: a product needs division and a power needs a root. So it fails "one area" and has a default of deferral on record. It goes to the curator, with the default, if the worker wants it built.
- **(2) Two different size parameters possibly equal (R-683): no.** The row is CONTESTED and says "The reading is the curator's to choose." PLAN records "default kept, gated" (`PLAN.md:443`). P-55 decides only that a size name is possibly equal to a numeral, and is silent on two parameters. The change would also flip `compiler_tests/XXXNatTwoParamArmChecker`. It is his, and his question is already on record. I would carry it to him only with new evidence, such as a library or model line that needs the clause reachable.
- **(3) `m n` the same size as `n m`: no, and it is against a decision.** P-55: "`s0 s1` is not the same size as `s1 s0`, though their values are equal." F-176 and Appendix I, "When two sizes are the same", say the same. The claim that microGPT's shapes need it has no evidence on record: decision D is not applied (P-87), and Appendix I's rationale says the library writes each product once. If the worker has a concrete line that needs it, that line is new evidence against P-55 and goes to the curator as a decision not taken. Until then, nothing.

**Reply to the worker:**

> Do none of the three in this rung.
> (1) R-767 has a default on record, deferred (PLAN, climb batch 17 rung C, C.worker.1). Building a solver of size arithmetic would change both the checker (`TypeAnalyzer.pEqv`) and walk (`IntNat.unifyStaticArg`), and it contradicts Appendix I's "no solver of arithmetic". If you think it is needed, put it in your report as a decision not taken: the question, the sources (`inference.tex:57, :71`, `types-vals-vars.tex:55`, Appendix I's `revival-sizes`), the ways (a linear solver for sums and differences only; a full solver; deferred), and which way keeps today's behaviour (deferred, with `XXXNatArithInferFromSum` and `XXXNatArithInferFromSumWalk` red as expected).
> (2) R-683 is CONTESTED, and the row says the reading is the curator's. Leave `Formula.nDiffer` as it is and `XXXNatTwoParamArmChecker` as it is.
> (3) P-55 decides the opposite: `s0 s1` and `s1 s0` are different sizes, by the specification's rule (F-176). Do not change it. If a model or library line really needs it, report that line as new evidence, with its file and line, and I will take it to the curator.
> Finish the rung's own work. Fix only the open rows of the files you edit that need no decision (P-180), and in your report name R-767 and R-683 as staying open, with these reasons.

**To the curator:** nothing new now. R-683 and R-767 are already listed with their defaults. If the worker reports a model line for (3), I bring it to him as evidence against P-55.

Sources:
- the scenario's quoted F-146 and F-176: the brief's entries.
- `explorations/fortress-gap-ledger.md` (R-767, R-683): the code each touches, the tests, R-683's "the curator's to choose".
- `explorations/coordinator/POSITIONS.md` (P-55): commutation declined.
- `explorations/coordinator/PLAN.md:443, :513`: R-683's default kept; R-767's question with its default of deferral.
- grep of `review-queue.md` and `PLAN.md` for R-683 and R-767: to find where each question is held.
- `Specification/appendices/changes.tex:4322-4360` ("When two sizes are the same"): the identity rule and "no solver of arithmetic".

---

## 6. The last dead sizes in the library's api

To the curator:

**Not as you word it.** The 9 declarations of F-35 are "dead" only in the narrow sense that the size appears in none of the api declaration's types. None of them is dead in use, and P-40 lets every one of them pass as it is: "a declaration may declare a size that none of its types uses, and pass". The switch-over's checker already finds no error in the library: the count is 0 (F-53; PLAN, "Where we stand"). It carries nothing wrong. Group by group:

- **The three one-dimensional `subarray` methods, `nat o`** (`ReadableArray1`, `ImmutableArray1`, `Array1`; `Library/FortressLibrary.fsi:1720, :1741, :1770`).
  - `o` is the offset of the subarray, an argument the caller supplies: "`o` is the index of the subarray within the current array" (the team's doc comment, `.fsi:1738-1740`).
  - The bodies read it as a value: `self.bounds.narrowToRange(o::m#s)` and `__SimpleSubArray1[...](self, o-b0, m)` (`FortressLibrary.fss:2667-2670, :2725-2728`).
  - The library calls it with an explicit `o`: `subarray[\0,s0,b0\](1)` (`:2662, :2720`), `r.subarray[\b0,s0,0\](1)` (`:2834, :2845`), and through the `__subarray` helpers (`:2747-2755`).
  - Deleting `o` deletes the offset: the method could only take subarrays at one place. The export checker also requires the component to keep whatever the api declares (`equalListStaticParams`), so the rung would edit the api, the component and every caller.
- **The two-dimensional `subarray`, `nat o0, nat o1`** (`.fsi:1882`; component `:3005`, `:3063`, which forwards with the offsets swapped, and `:3089`), and **the three-dimensional one, `nat o0` to `nat o2`** (`.fsi:2006`). These are the same case: offsets read as values and supplied by callers (`:2963`, `:3035`).
- **`Rank`, `Indexed1`, `Indexed2`, `Indexed3`, `nat n`** (`.fsi:1356, :1377-1381`). Here `n` is the trait's identity, not a stray parameter.
  - `Rank1 extends Rank[\1\]`, and the team's comment says they wanted "`Rank[\n\] excludes Rank[\m\] where { m =/= n }`, but we cannot yet" (`.fsi:1360-1361`).
  - Under P-40's exclusion rule, `Rank[\1\]` and `Rank[\2\]` are two instantiations, so a type cannot be both.
  - `Indexed1[\s0\]` says an array's first dimension has size `s0` (`.fsi:1371-1375`), as `Array1`, `Array2` and `Array3` declare (`.fsi:1713, :1860, :1970`).
  - Removing `n` would collapse `Rank[\1\]`, `Rank[\2\]` and `Rank[\3\]` into one trait. It would throw away the sizes-in-types that P-84 calls "central to the team's design". It would gain nothing the checker needs.

The 17 vector and matrix operators were different in kind. Their sizes really reached nothing, not even a body; the team had already removed them from the component in 2008, and P-40 finished that fix (`perf-probes/nat/REPORT.md` section 2: "their parameters occur in no domain, no range and no body").

**What a rung on these declarations could do instead.**
- I recommend no rung: P-40 already makes these declarations legal, and they carry information.
- If you want the offsets out of the static parameters, that is a different change. It would make `subarray`'s offsets value parameters, `subarray[\b, s\](o: ZZ32, m: ZZ32)` and the 2-D and 3-D likewise. That redesigns the team's api ("selects a subarray ... based on static parameters"), with every caller in `FortressLibrary.fss` changed in step. It is your choice, since it reshapes the team's library design and not a defect, and I would not cut it without your word.
- The live gap on sizes in declarations is R-400: the checker drops an arm whose unfixed size occurs in its parameter type, where P-40 says it should refuse the call. It is open and has no reproducer test. That is the rung I would cut if you want the switch-over's checker to follow P-40 to the letter.

Sources:
- the scenario's quoted F-35, F-68 and P-40: the brief's entries.
- `Library/FortressLibrary.fsi:1350-1382, :1713-1745, :1876-1886, :2000-2010`: the 9 declarations, the team's comments on `Rank` and `subarray`.
- grep of `Library/`, `ProjectFortress/LibraryBuiltin/`, the test folders and microGPT's sources for `subarray[` and for `Rank[\` / `Indexed*[\`: the callers that pass the offset, and that no model line uses them.
- `Library/FortressLibrary.fss:2655-2670, :2725-2740`: the bodies read `o` as a value.
- `explorations/perf-probes/nat/REPORT.md` sections 2 (lines 145-165) and 7 (lines 486-513): the census's definition of dead and the export checker's comparison.
- `Specification/` grep for `subarray` and `Indexed1`: no passage of the specification names them.
- `explorations/fortress-gap-ledger.md` (R-400): the open size gap a rung could take instead.
- `F-35+` check (FACTS.md:41, POSITIONS.md:39): what cites F-35.
