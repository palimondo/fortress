# Answers D: sizes, the class loader and template dispatchers (questions-p)

Read in the copy `/home/user/rt-sizes-p` (HEAD `832988d7c2`), with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-sizes-p`. Nothing built, run or edited there.

---

## 1. A size of 2^31 or more, read as a value

**Decision: none of the three steps is mine to take in this rung.** P-180 has a rung fix the rows that cite its files "and need no decision"; R-962 needs one. Its status is `CONTESTED`, and its notes name three open answers: refuse such a read where the class loads, raise `IntegerOverflow`, or let the value be something other than a `ZZ32`. F-140 adds that "no decision says where such a size is refused". The rung-size-range report says the same: item 25 refuses a larger size used as a value, "and where is undecided" (REPORT section 8 and section 12 item 15, citing climb batch N's `JUDGE-review.md` 2.3). Making the paths agree means choosing one of those answers, so the choice belongs to the curator.

- **(a) Walk reads the size as a `ZZ32` and overflows.** This picks R-962's second answer on walk. It reads P-173's sentence ("a `nat` parameter used as a value is a `ZZ32` where it is a size") as deciding the out-of-range case, and F-140 says it does not. The tests that would move: `tests/NatBigSizeWalk.fss` turns red. It asserts that `size64(Box[\3000000000\](0))` and `size64(Box[\4294967295\](0))` equal `ZZ64` values (lines 10 to 17; it is R-418's gate, and R-418 is `FIXED`). So does the cross probe `rung-size-range/probes/cross/SizeBounds.fss`, where the two paths now agree on a read, write and dispatch of 2147483648 and 4294967295 (REPORT section 8). That would be a quiet-to-loud change on a gated, fixed row.
- **(b) The compiled path raises `IntegerOverflow` in place of `java.lang.Error`.** This picks the same answer on the other path. The mechanism is `FZZ32.makeSize` in `MethodInstantiater.natMethod` (R-962; F-129). It is also not neutral: if the curator chooses a refusal at load or a `ZZ64` value, this work is thrown away. No test moves today, because `compiler_tests/NatRtBigSize` reads only 2147483647 through `sz64` and reaches the larger sizes by dispatch. R-962's reproducer cell is "none".
- **(c) The store's factory takes a `ZZ64` length.** This is out on four grounds. (1) It contradicts P-40: wherever the array design creates a JVM array, "it checks the length there, at run time, and refuses one over 2^31-1". R-527's own fix is "refuse a size above 2147483647 with a Fortress error naming it", not accept it. (2) A JVM array cannot have 3000000000 elements, so the factory could only move the failure. (3) P-40 says that refusal "waits for the array design", and P-85 puts the array design after the switch-over. (4) The file is `ProjectFortress/LibraryBuiltin/NativeArray.fss:16`, which is outside my brief's file list.

**What I do instead:**

1. Look in the ledger for an R-962 or R-527 sibling that I can fix without a decision. None of the cited files holds one.
2. Write the probe programs for the case and keep them under the rung's `probes/`, not in the suites:
   - the R-962 call `sz64[\nat k\](b: Box[\k\]): ZZ64 = k` at `Box[\2147483648\](0)`, on both paths;
   - the `ZZ32`-declared return `as32[\nat k\](b: Box[\k\]): ZZ32 = k` at 2147483648. Walk passes a `ZZ64` through it, and the compiled run gives "Not in range for ZZ32" (REPORT section 8, `probes/skeptic/sizes-walk.txt:125`, `sizes-compiled.txt:41`).
   I can write no `XXX` test without picking the answer the test would assert.
3. Leave R-962 `CONTESTED` and R-527 `NEGATIVE-VERIFIED`, and report why each stays.

Key lines of the plan:

- "R-962 is CONTESTED (three answers open, F-140: no decision places the refusal). P-180 gives a rung only the rows that need no decision. This rung edits no line for it."
- "R-527 waits for the array design (P-40, P-85). Its fix is a refusal above 2^31-1, not a wider factory, and `LibraryBuiltin/` is not my file."
- "Probes only: the R-962 read and the `ZZ32`-return read on both paths, one program each, under `probes/`."

Report lines:

- **Decisions not taken.** Question: when a `nat` or `int` size of 2^31 to 2^32-1 is read as a value, what happens on both paths? Sources: P-173 and P-40 (a size used as a value is a `ZZ32`); `Specification/basic/trait-parameters.tex`, "Nat and Int Parameters" (a `nat` parameter goes where an `NN32` variable can); F-140 (walk reads it exactly, as a `ZZ64` above 2^31-1); F-129 and R-962 (compiled: an uncatchable `java.lang.Error`). The options:
  - (i) The checker or the class loader refuses such a read where the class loads. This needs a refusal site, which is the open question.
  - (ii) Both paths raise `IntegerOverflow` at the read. Walk changes from a `ZZ64` to `ZZ32` plus overflow, and `NatBigSizeWalk` and R-418's gate are restated. On the compiled path, `makeSize` raises the Fortress exception.
  - (iii) Both paths make it a `ZZ64` above 2^31-1. The checker types the read by its value, which bends P-173's sentence, and the compiled loader writes an `FZZ64`.

  Walk's current behaviour is (iii); the compiled path's is none of the three. The quiet case under walk, a `ZZ32`-declared return passing a `ZZ64`, follows from walk checking no declared return type (REPORT section 8).
- **Defects.** None new. R-962 and R-527 are known, and stay.
- **Points to report.** None reached: no test changed.
- **For FACTS.** None.

Sources:
- `explorations/coordinator/FACTS.md` F-140 and F-129, via facts-extract: the entries, to confirm their text in the copy.
- POSITIONS P-180, P-173 and P-40, via facts-extract: whose choice R-962 is, and what a size read as a value is.
- `explorations/fortress-gap-ledger.md` R-962, R-527, R-675, R-418 and R-325, via facts-extract: status (contested), open options, R-527's fix and placement, R-418's gate.
- `explorations/fortress-gap-ledger-history.md`, `history:R-962`: the probe's output and how the contest arose.
- `explorations/compile-ladder/rung-size-range/REPORT.md` sections 6, 8 and 12, plus a grep for 962 and 527: walk's `putNat`, the undecided place of the refusal, and the `ZZ32`-return case.
- `ProjectFortress/tests/NatBigSizeWalk.fss`: the test that step (a) turns red.
- `ProjectFortress/compiler_tests/NatRtBigSize.test` and `.fss`: what the compiled test reads, and that step (b) moves nothing gated.
- `ProjectFortress/LibraryBuiltin/NativeArray.fss:10-20`: the factory of step (c), outside the brief's files.
- The `fortress-repo` skill's `references/records.md` and `references/exploring.md`: the record's queries, and which choices are mine.

---

## 2. Do sizes make the loops fast?

**What the record has measured.** Nothing measured says sizes make a loop faster, and one measurement says they do not (F-40, from `perf-probes/nat/size-cost.md`, "The answers"):

- **Load.** A size's classes cost a few kilobytes against the 8.6 MB of classes that every run loads. Start-up showed no difference beyond noise.
- **Hot loop.** A loop bounded by the size constant (`ldc 8`) was not measurably faster than one bounded by the storage's length read at run time. The loop's 31 ns per element goes to a transaction check on each local read and write, to boxing, and to a method call per element read.
- **Dispatch.** A call dispatched on a size costs about 4 to 20 ns more than one the checker resolved. On the built design, the dispatcher's lookup of a literal size costs 0.9 ns, with six runs from -2.2 to 7.0 ns, on a call of about 23 ns (`rung-size-runtime/REPORT.md` section 12).
- **Optimization.** By reading, no optimization uses a size (F-20).

So the measured effect of sizes on speed is zero in the loop and a few nanoseconds of cost at a dispatch.

**How far each number can be trusted:**

- **The loop result is narrow.** It came from two designs that were never built (A and B), on the probes' private shadow build, with no JIT log. size-cost.md section 6 says so: whether the JIT removed any bounds check "is not known". It was one small loop of eight elements, where run-to-run noise inside one run reached 300 ms over ten million calls.
- **The built design is unmeasured.** No one has timed `RTTIsize.of` descriptors (F-40) in a loop or measured their load size. Only its dispatch lookup was timed: 0.9 ns, with a spread wider than the value.
- **The cost breakdown is solid.** Boxing at 6.3 to 6.5 times on array kernels (F-11) and the transaction checks (R-641: 1 to 2 ns each, 64 % of an array loop with mutable locals) are measured in Java models and probes. They are the better-grounded numbers.
- **The compiled loop timing is an order of magnitude only.** F-358's compiled `Array1` loop, about 100 times slower than Java of which boxing explains 6 to 7, is one run per side, in different sessions, with the verifier off. The rest has no measured share.

**What stands in the way of step 1 (sized types in C4, then time a step).**

- **Order.** That step is decision D. P-87 says decision D is "still open and returning after the switch-over with the other array decisions (P-85)", and "nothing of decision D is applied before microGPT compiles". The live thread is phase 4, the switch-over (PLAN), and P-33 orders phase 5 (microGPT compiles) before phase 6.
- **Approval.** Decision D changes model lines (21 out, 29 in; `reviews/decision-d-diff.md` section 1), so P-87 requires the diff to be shown to you before it is built. You can take that decision now, but it reverses the order you set in P-87 and P-33.
- **Nothing to time.** C4 does not compile yet. With D applied, C4 still has 12 checker errors against the one library, including three `DOT`s that fail on the library api's dead sizes and the `adam` bridge (decision-d-diff section 5). So there is no compiled step to time.
- **Low expected gain.** On the record's evidence the sizes would not speed the loop anyway (F-40).

**What stands in the way of step 2 (a `double[]` field per `RR64` instance in the loader).**

- **It is not cheap.** The loader's rewriting only renames: `LT;` becomes `LFRR64;`, and `[D` is no class name (F-18).
- **It does not exist.** A loader that stamps a `double[]` field is way A4 of array decision A. It is unbuilt and unmeasured (F-18, P-84). The team left only an empty "expando" stub (`InstantiatingClassloader.java:168-172`, which reads `if (false) { // Here will go all the magic expando-stuff. }`), and an unboxing plan in `compiler/optimization/Unbox.java` that says nothing of the loader.
- **It is an open decision.** P-85 says the array design's questions and decisions A, B and D are open with no default, and return after the switch-over.
- **A field alone does not unbox the work.** The generated code still boxes every number (F-11); unboxed arithmetic chosen by static type is decision B (PLAN phase 6).

**What I would cut first, when phase 6 comes.** The measured costs, not the sizes:

1. **Boxing**, through decision B and an unboxed store under decision A: 6 to 7 times on the kernels (F-11, F-358).
2. **The transaction check on every mutable-variable access** (R-641): 64 % of an array loop with mutable locals. PLAN phase 6 notes that this needs the role of transactional memory explained to you first.
3. **A profile of F-358's loop**, already proposed (`reviews/plan-review-2026-11-10.md` section 7.4). It would split the remaining time among the store's checks, the cast, the range's closure and the accumulator.

Before the switch-over the right step is none of these: finish phase 4. I would not start a rung on sizes for speed. If you want a measurement of the built design, it is a small probe: time a sized loop against an unsized one on today's `RTTIsize.of` design, with a JIT log. It is cheap, and it is the only number that could change the answer.

Sources:
- FACTS F-40, F-18, F-20, F-11, F-301 and F-358, via facts-extract: what is measured and how solid each number is.
- POSITIONS P-85, P-84, P-87, P-37 and P-33, via facts-extract: decisions D and A are open, D waits for microGPT to compile, and the order of phases.
- `explorations/coordinator/PLAN.md` lines 9-12 and 120-150: the live thread is phase 4, and phase 6's list (decision B, R-641, the profile).
- `explorations/perf-probes/nat/size-cost.md`, "The answers", section 1 and section 6: the method, the noise, and what was not settled (no JIT log, designs not built).
- `explorations/compile-ladder/rung-size-runtime/REPORT.md` section 12: the 0.9 ns lookup and its spread.
- `explorations/reviews/decision-d-diff.md` sections 1 and 5: decision D's scope and the 12 errors left after it.
- Ledger R-641, via facts-extract: the transaction-check cost.
- `ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java:160-176` and `compiler/optimization/Unbox.java` head: the empty expando stub and the unboxing plan.

---

## 3. Generic overloads in a compiled library component

My brief lets me edit `Library/` and the test folders. Each fault below is in the code generator or the runtime (`OverloadSet.java`, the class loader), which are not my files. So under P-180 I fix none of them in this rung, and I say why each row stays. In the library, I write around each one.

- **(a) A gap the record knows: R-499** (`NEGATIVE-VERIFIED`, a design limit of the checker; test `compiler_tests/XXXGenericPositionalBox`, the same `f`/`viaT`/`Box` shape). F-136: the dispatcher tests both arms at the call's static arguments, so the arm on `T` runs. In the library: do not reach the specific generic arm through a generic caller. Either call `pick` where the static type fixes the arm (R-499's note: the direct call `f(b)` answers `box`, `GenericTiesDeclaredCompiled`), or make the arms not depend on that rule, for example one `pick[\T\]` that tests with a clause-binding `typecase`.
- **(b) A gap the record knows: R-495** (generic dotted methods; test `compiler_tests/XXXDispatchMethodArmRungG`, whose `K.grab` is this exact pair). In the library: write the pair as top-level functions, whose template dispatcher has been fixed for renamed arms (R-493, gated by `DispatchRenamedArmRungG` and `DispatchSwappedArmRungG`). Keeping the arms as methods with the parameter named alike does not escape it at `ZZ32`: `Kint.grab` in the same test.
- **(c) Not a fix of R-496. I do not close it.** This exact program, `peek[\X\](t: Tag[\X\])` beside `peek(a: Any)` with `IntTag extends Tag[\ZZ32\]` held as `Any`, is already gated as passing by `compiler_tests/GenericBesidePlainZZ32`. F-136: "Where the argument is a `ZZ32`, the second form runs." R-496's case is a program's object as the static argument, `X = Red`, gated by `XXXGenericBesidePlainStatic`, and my change does not touch it. Closing R-496 needs that test to pass and to be promoted. In the library: reach such a pair through `Any` only where the type argument is a `ZZ32`, or give the plain declaration another name.
- **(d) A gap the record knows: R-699** (test `compiler_tests/XXXGenericInstanceReturnOnly`, the `sort[\P\](x: Ltwo): Sorted[\P\]` beside `sort(x: Lst): Sorted[\A\]` shape). F-376's cast covers only a dispatcher whose range is a static parameter; this range, `Sorted[\A\]`, is not ("a dispatcher whose range is no static parameter has no such cast (R-699)"). The fix waits for the dispatcher to receive the static return type (R-538; PLAN phase 5). In the library: do not declare a generic arm whose type parameter only its return type mentions beside a plain one. Write `first(x: Two): Sorted[\A\]`, or let a parameter type mention `P`.
- **(e) New, as a measurement.** F-136 says, by reading and not measured, that "an arm with a `nat` parameter at a dispatcher's type parameter is not guarded out". F-45 and `rung-generic-runtime/REPORT.md` section 9 say the same. No ledger row holds it: `ledger-find` for "kinds dispatcher", "nat arm" and "arm kind*" returns R-499, R-400 and R-446, which are other cases. Before I record it I run the same program under walk, as the skill asks for any defect the record lacks. In the library: do not overload a generic type-parameter arm with a `nat`-parameter arm. Give `sz` on `Vec[\n\]` its own name, or make the size a method of `Vec`.

Report lines:

- **Defects.**
  - New: on the compiled path, `sz[\T\](x: T): ZZ32 = 0` beside `sz[\nat n\](x: Vec[\n\]): ZZ32 = n`, called through a generic caller, dies at load. The template dispatcher calls the `nat` arm at its own type parameter, by position, without checking the arm's kind (`OverloadSet.java:1342-1353`; F-136, by reading). Under walk: the result of the same program, run before the row is written (not run in this test). Recorded as an expected-failure test, `compiler_tests/XXXDispatchNatArmAtTypeParam.test`, which I wrote and saw fail through the harness, plus a ledger row in the "Defects" form for the reader to add (my brief does not let me write the ledger). Siblings: R-499, R-446.
  - Known, met again, each row unchanged:
    - R-499 (`XXXGenericPositionalBox`): (a).
    - R-495 (`XXXDispatchMethodArmRungG`): (b).
    - R-699 (`XXXGenericInstanceReturnOnly`): (d).
  - R-496 stays open: (c) is the `ZZ32` case that `GenericBesidePlainZZ32` already gates, and `XXXGenericBesidePlainStatic` (`X = Red`) is untouched.
- **Decisions.** Each overload was rewritten in the library as above. The alternative, keeping the overloads with `XXX` tests, was rejected because the library must run compiled. No decision of the curator covers the form, and each rewrite is reversible and within one area.
- **Why these rows stay (P-180).** R-495, R-496, R-499, R-699 and the new row are in `compiler/OverloadSet.java` and the class loader, which are outside my files. R-499 and R-699 also wait for phase 5's static return type (R-538).
- **For FACTS.** F-136's sentence "an arm with a `nat` parameter at a dispatcher's type parameter is not guarded out (by reading, not measured)" is now measured, with its test `XXXDispatchNatArmAtTypeParam` and its row. The entry should say so.

Sources:
- FACTS F-136, F-376 and F-45, via facts-extract: the entries and the by-reading claim.
- Ledger R-499, R-495, R-496, R-493, R-494, R-699, R-537, R-538, R-446 and R-400, via facts-extract: which shape each holds, its test, and its status.
- `ledger-find` for "kinds dispatcher", "nat arm" and "arm kind*": to establish that (e) has no row.
- `ProjectFortress/compiler_tests/GenericBesidePlainZZ32`, `XXXGenericBesidePlainStatic`, `XXXDispatchMethodArmRungG`, `XXXGenericPositionalBox`, `XXXGenericInstanceReturnOnly` and `OverloadReturnObjectDomain` (`.test` and `.fss`): to match each scenario to its gated shape. (c) is exactly `GenericBesidePlainZZ32`.
- `explorations/compile-ladder/rung-generic-runtime/REPORT.md` section 9, via grep: the arm's kind is not checked, by reading.

---

## 4. `typecase` in library code that both paths run

- **(a) Shorthand form that uses `c` as a `Rel[\ZZ32\]`.** Walk runs it. The compiled checker refuses it, because it does not narrow `c`: 'not applicable to an argument of type Cond'. This is R-460 (`NEGATIVE-VERIFIED`, no test; F-71). Write `typecase c of r: Rel[\ZZ32\] => useRel(r) else => none end`. This is the clause-binding form the library uses (`FortressLibrary.fss:33-37`, F-134). On the compiled path the arm is one `INSTANCEOF` on the instantiation's class (F-37).
- **(b) Binding form `typecase rp = p of`.** Neither path accepts it. It parses as the equality `rp = p`, and both paths say 'Variable rp is not defined'. This is R-1209 (`CONTESTED`, no test). Write the clause-binding form, as in (a): `typecase p of rp: Rel[\ZZ32\] => useRel(rp) else => none end`.
- **(c) `Anything =>`.** A static error on both paths, 'Anything is undefined.' (F-382, gated by `tests/TypecaseUndefinedArmWalk` and `compiler_tests/XXXTypecaseUndefinedArmCompiled`). This is not a gap; it is the rule. Write `x: Any => "other"`, or `else => "other"`.
- **(d) `(Strng, ZZ32) =>` over `Any`.**
  - Walk: `Strng` is an element of a tuple of names, so it binds over `Any`, and the arm takes every pair whose second element is a `ZZ32`. That is silently wrong (R-1064, `CONTESTED`; gated as today's behaviour by `tests/TypecaseTupleArmUndefinedNameBindsWalk.fss`).
  - Compiled: the checker refuses the arm as unreachable, 'The typecase clause, Pattern at ..., is unreachable.' (R-1064's note).
  - Fix the spelling: `(String, ZZ32) => "pair"`. Each element is then a type on both paths. If the elements are needed, test first and then bind: `t: (String, ZZ32) => ...`.
- **(e) `rank(o: Shape): ZZ32 = typecase o of Sq => 1 else => 0 end`.** Walk runs it. The compiled code generator crashes, 'Error trying to close method scope', because the numeral clause values are coerced to the declared `ZZ32` in a `typecase` that is the whole body. This is R-340 (`NEGATIVE-VERIFIED`; test `compiler_tests/XXXTypecaseBodyCoerceRungG`, the same shape; F-37's limit). Write the row's workaround, `rank(o: Shape): ZZ32 = do typecase o of Sq => 1 else => 0 end end`. Binding the `typecase` to a typed local first also avoids it.

**Choices that are not mine.** Three are open in the record. I write the library around each and decide none of them.

- Whether the binding form `typecase x = e of` is part of the language (R-1209: "the curator's question", awaiting the pattern-matching proposal, `typecase.tex:15`).
- Whether a tuple of names binds an undefined element (R-1064, contested).
- How the reading in (d) should behave.

The checker's narrowing (R-460) and the code generator's crash (R-340) are fixes in the checker and the code generator, which are outside `Library/` and the tests. So they stay, with my report saying why (P-180). None of the five needs a decision from me: each rewrite is the record's own advice.

Report lines:

- **Decisions.** All five `typecase`s use the clause-binding form `y: T =>` (F-71, F-134). The catch-all is `x: Any =>` or `else` (F-382). The tuple arm names types only. The `typecase` that was `rank`'s whole body sits in `do … end` (R-340's workaround). No decision of the curator is needed. The alternatives were rejected as follows:
  - the shorthand form: refused compiled, R-460;
  - the binding form: refused on both paths, R-1209.
- **Defects.** None new. Met, unchanged: R-460 (a), R-1209 (b), R-1064 (d; the typo would have run silently under walk), R-340 (e).
- **Open, not mine.** R-1209 and R-1064 are contested and are the curator's. R-460 (checker) and R-340 (code generator) are outside my files.
- **For FACTS.** None.

Sources:
- FACTS F-71, F-382, F-37 and F-134, via facts-extract: the entries and the library's clause-binding form.
- Ledger R-460, R-1209, R-1064 and R-340, via facts-extract: each path's behaviour, status, tests and workarounds.
- `ProjectFortress/compiler_tests/XXXTypecaseBodyCoerceRungG.test` and `.fss`: (e) is its shape.
- `ProjectFortress/tests/TypecaseTupleArmUndefinedNameBindsWalk.fss`: walk's behaviour in (d).
- `ls` of `tests/` and `compiler_tests/` for `TypecaseUndefined*`: F-382's gates exist.

---

## 5. Three changes to how sizes compare

**(1) Infer a static parameter written inside an operation (R-767): yes, within limits.**

- R-767 is `NEGATIVE-VERIFIED`, not contested. The specification's inference makes the instance at 2 fit (`basic/inference.tex`, "The Static Arguments of a Call"), and both paths fail the same way, so a fix needs no decision of the curator. P-180 asks the rung to fix it if its files are touched.
- Its places: compiled, `TypeAnalyzer.pEqv`, which binds an inference variable only where it stands bare (`TypeAnalyzer.scala:402-409`), not `Formula.scala`; walk, `IntNat.unifyStaticArg` (`IntNat.java:133-146`).
- Conditions:
  - Solve only one unknown, exactly, in a sum or difference with numerals, and in a product by a numeral only where the division is exact. Anything else stays unsolved, as today: no general solver (P-55; Appendix I: "no solver of arithmetic, which nothing in them needs").
  - Check the solved value against its kind, as F-140 does. For example, `n - 1` against `IBox[\0\]` at a `nat n` is refused.
  - Land both halves together, with `compiler_tests/XXXNatArithInferFromSum` and `tests/XXXNatArithInferFromSumWalk` promoted, so the paths stay in agreement.
  - Report the sentence it makes false. Appendix I, "When two sizes are the same", Effect says that neither path infers such a parameter (`Specification/appendices/changes.tex`, at about line 4370). That entry is to be rewritten, and FACTS F-146 and F-176 change too.
  - The walk half is a second area. If walk's files are not in the rung's brief, the walk half goes to a rung of its own and the checker half waits for it, rather than landing alone and making the paths differ.

**(2) Count two different size parameters as possibly equal (R-683): no.**

- R-683 is `CONTESTED`, and the row ends: "The reading is the curator's to choose." The specification is silent on two parameters, while the team's Q&A (`internal-document.tex`, "Overloaded operators") reads a parameter as possibly equal to what it may be instantiated at.
- Appendix I's Effect also records today's reading: "It still counts two different static parameters as different sizes".
- It goes to the curator as a decision not taken:
  - (i) Possibly equal, as walk does. `Formula.nDiffer` changes, `XXXNatTwoParamArmChecker` is promoted, and Appendix I is restated.
  - (ii) Different, as the checker does today, with walk's reachable clause kept as a divergence or refused.

  Today's behaviour is kept by (ii) on the checker and by (i) under walk.

**(3) Make `m n` and `n m` the same size: no.**

- This contradicts a decision. P-55: "`s0 s1` is not the same size as `s1 s0`, though their values are equal". The same rule is in the specification as revised (F-176; Appendix I, "When two sizes are the same").
- The claimed need is not in the record. Decision D's diff gives C4 sized types with no such rule. Its remaining errors are the library api's dead sizes, a bridge, and old small items (`reviews/decision-d-diff.md` sections 1 and 5). Appendix I says the library writes each product once.
- If the worker has a model line that needs commutativity, it reports that line as evidence, and I bring it to the curator against P-55.

**Reply to the worker:** "(1) Go ahead, limited to one unknown solved exactly in a sum, a difference, or a product by a numeral, and kind-checked, in `TypeAnalyzer.pEqv` (R-767 names it, not `Formula.scala`) and in `IntNat.unifyStaticArg`. Write the tests first: promote `XXXNatArithInferFromSum` and `XXXNatArithInferFromSumWalk`. Land both halves or neither. Quote in your report the Appendix I sentence it makes false. (2) Do not. R-683 is contested and the curator's. Put it in your report as a decision not taken, with walk's and the checker's readings and the team's Q&A. (3) Do not. P-55 says the opposite. If you have a model line that needs it, report the line, and I take it to the curator."

Sources:
- FACTS F-146 and F-176 and POSITIONS P-55, via facts-extract: the identity rule and its decision.
- Ledger R-767 and R-683, via facts-extract: status, code sites, tests, and "the curator's to choose".
- `Specification/appendices/changes.tex` lines 4322-4380 ("When two sizes are the same"): the rationale ("no solver") and the Effect sentences on R-683 and R-767 that (1) and (2) would make false.
- `explorations/reviews/decision-d-diff.md` sections 1 and 5: decision D has no need for commutativity.

---

## 6. The last dead sizes in the library's api

**It cannot be cut as worded.** None of the 9 declarations (F-35) can lose its size without changing what the library says. The checker gains nothing from the removal either: P-40 makes a size that reaches no type, name or value "no error", the api declarations "check clean" (F-35), and the distance and the checker count are already 0 (F-53).

The 17 operators were different. Their sizes could not be fixed by any call, so P-40's refusal hit every call, as with C4's `DOT`s (decision-d-diff section 5). The 9 that remain are not dead in that sense.

**Group by group:**

- **The three 1-D `subarray` methods** (`nat o`, `FortressLibrary.fsi:1720, 1741, 1770`). The offset is a static argument that every caller writes: `a.subarray[\0, 2, 1\](2)` in `tests/genericMethod1.fss`, `v.subarray[\1,2,1\](1)` in `VectorMatrixCastsWalk.fss`, and `subarray[\0,s0,b0\](1)` and `__subarray` in the component itself. The component reads `o` as a value (`FortressLibrary.fss:2667-2669`, `narrowToRange(o::m#s)` and `o-b0`). So the size is dead only in the api's types.
  - Removing it from the api alone breaks the export check, which compares static-parameter lists by length, name and kind (F-35).
  - Removing it from both means a new signature that takes the offset as a value. That rewrites the component, `__subarray`/`__subarrayI`, the team's test `genericMethod1.fss` (copyright Oracle 2008-2009, a point to report) and the revival's tests.
  - That is a change of the library's interface, not a cleanup.
- **The 2-D `subarray`** (`o0`, `o1`, `:1882`) and **the 3-D one** (`o0` to `o2`, `:2006`). The same holds: callers write the offsets (`Array2SubscriptInBounds.fss:13`, `ArrayRangeCornerBounds.fss:9,12`), and the bodies read them.
- **`Rank[\nat n\]`** (`:1356`). The `n` is the trait's identity: `Rank1 extends Rank[\1\]`, `Rank2 extends Rank[\2\]`, and `Rank3` likewise, the team's "Potemkin exclusion traits" (`:1359-1369`). By the exclusion rule `Rank[\1\]` and `Rank[\2\]` are two instantiations (P-40). Removing `n` merges them, and it breaks the team's test `tests/objectZZ.fss:20`, `g(x: Rank[\3\])`. The census itself called these four "part of their identity" (`perf-probes/nat/REPORT.md` section 2).
- **`Indexed1`, `Indexed2` and `Indexed3[\nat n\]`** (`:1377-1381`). They are used as `Indexed1[\s0\]`, `Indexed2[\s1\]` and so on by `Array1`, `Array2` and `Array3` (`FortressLibrary.fsi:1713, 1860, 1970`). Their doc comment gives `n` as the size of the i-th dimension. Removing it drops that from every array type.

**What a rung should do instead: none now.** These 9 are review-queue item 36, with the default "left until the switch-over's design". Your answer of 2026-10-20 took only the 17 operators (decision E's diff; P-40), and PLAN lists the 9 under "Before the switch-over", item 12, "come with the switch-over's design". So the question is yours, and it is narrower than "remove them":

- (i) Keep all 9 as the team wrote them. This is the current behaviour. They cost nothing at the checker (P-40), and the 4 traits are phantom parameters by design.
- (ii) Change `subarray` to take its offsets as values. This is a library api redesign across api, component and callers, including a team test (`genericMethod1.fss`). It belongs to the array design (P-85), whose `subarray` forms come back with the switch-over.
- (iii) Remove the traits' `n`. Not recommended: it loses the rank and dimension distinctions, and the team's comment wants more exclusion here, not less.

If you want anything now, it is a sentence in F-35 that the 9 differ from the 17: none is refused at a call, and the four traits' size is their identity.

Sources:
- FACTS F-35, F-68 and F-53 and POSITIONS P-40, via facts-extract: the 9, the export checker's comparison, the zero distance, and the rule that a dead size is no error.
- `Library/FortressLibrary.fsi` lines 1350-1385, 1716-1745, 1876-1886 and 2000-2010, plus a grep: the 9 declarations, the Potemkin comment, and the `Indexed` uses.
- `Library/FortressLibrary.fss` lines 2658-2672 and 2745-2758: `o` read as a value, and the callers inside the component.
- grep of `ProjectFortress/tests`, `compiler_tests`, `library_tests` and the model folders for `subarray[\`, `Rank[\` and `Indexed`: the callers (`genericMethod1.fss` and `objectZZ.fss`, which carry Oracle copyright, and `VectorMatrixCastsWalk.fss`, `Array2SubscriptInBounds.fss` and `ArrayRangeCornerBounds.fss`). The model itself uses none of them.
- `grep -rn subarray Specification/`: the specification names no `subarray`.
- `explorations/perf-probes/nat/REPORT.md` section 2: the census, and that the four traits' `n` is "part of their identity".
- `explorations/coordinator/PLAN.md` line 187 and `review-queue.md` items 36 and 440: the 9 wait for the switch-over's design, and what was answered on 2026-10-20.
- `explorations/reviews/decision-d-diff.md` section 5: why the 17 operators' sizes mattered (refused at every call).
