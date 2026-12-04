# Answers B: record test on sizes, the class loader and template dispatchers

Answered from the copy at `/home/user/rt-sizes-p`, read only; nothing built or run. Every path below is relative to that copy. `$T` is `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-sizes-p`.

---

## 1. A size of 2^31 or more, read as a value

**Decision: none of the three steps is mine to take in this rung. I take no step on R-962 and none on R-527, and I report both as decisions not taken.**

(a) Not mine. R-962 is `CONTESTED`, and its row names the open question: "whether such a read is refused where the class loads, raises `IntegerOverflow`, or is not a `ZZ32`". Step (a) picks the second answer. F-140 also says that "no decision says where such a size is refused". The question is about what P-173 and P-40 mean for a size read as a value, so the curator settles it (`exploring.md`, "The choices that are yours"). P-180 asks a rung to fix the open rows "that ... need no decision". This row needs one. Step (a) would also turn green tests red. `tests/NatBigSizeWalk.fss` gates walk's exact reading for F-140, and its two assertions read 4294967295 and 3000000000 as `ZZ64` values (`size64(Box[\4294967295\](0))`, lines 10-17). `tests/NatArithPowerWalk.fss:24` reads `sz64(Box[\2^32 - 1\](0))` as 4294967295. Under (a), both would raise `IntegerOverflow`. Those tests gate a landed fact. A rung moves them only once a decision changes the fact, not to bring one in.

(b) Not mine either, though it lies in one area and could be undone. It commits the compiled path to the same contested answer, `IntegerOverflow`. If the curator chooses "refused where the class loads", step (b) is wrong and must be taken out again. If he chooses "not a `ZZ32`", it is wrong too. No test moves under (b) today: R-962's reproducer is `none`, and the skill says to assert no value for such a size (`references/compiler.md:147`). `compiler_tests/NatRtBigSize.fss` reads 2147483647 as a value, which is in range, and tests the larger sizes only by dispatch. So nothing gates (b) either way. Replacing an uncatchable `java.lang.Error` with a catchable error is attractive, but it still settles the open question in code.

(c) Not mine, on two grounds. First, it runs against P-40: "Wherever the array design ... creates a JVM array, it checks the length there, at run time, and refuses one over 2^31-1". R-527's own fix is a refusal with a Fortress error that names the size, not acceptance. Making `array1[\ZZ32, 3000000000\](7)` run is the opposite of the decided behaviour, and no JVM array can hold that many elements. Second, the factory is in `ProjectFortress/LibraryBuiltin/NativeArray.fss:16`, `:28` and `:38` (R-527). That is outside my files: my brief names `ProjectFortress/tests/` and `compiler_tests/`, not `LibraryBuiltin/`. P-40 also says "The JVM length check waits for the array design", which is P-85's, open with no default. Even the refusal in walk's glue is placed with the array design. Under P-180, it is a row that stays, with that reason.

What I do instead in the rung: I spend it on the rows in my files that need no decision. I read each row with `ledger.py find --cites` for `runtimeSystem/MethodInstantiater.java`, `compiler/runtimeValues/FZZ32.java` and walk's `EvalType.java` and `IntNat.java`. R-675 is one candidate. It is `NEGATIVE-VERIFIED`: the class loader makes a size beyond its kind where walk refuses it. The decided behaviour is given by F-140 and P-40 (a `nat` above 4294967295 or below 0 is refused), so it probably needs no decision. I check that against its row and its gating test, `compiler_tests/NatArithBeyondRun.test`, which "asserts today's value, red on a fix", before I plan it.

Plan, key lines:
- R-962: no code. It stays `CONTESTED`. Decision not taken, below.
- R-527: no code. It stays open, outside my files and waiting on the array design (P-40, P-85).
- R-675, if its row needs no decision: test first. Rewrite `NatArithBeyondRun` so that it asserts a refusal, see it red, then make `Naming.foldSize` check the kind (`runtimeSystem/Naming.java`), see it green, and close the row.
- No test of mine asserts a value for a size at or above 2^31 read as a value.

Report lines:
- **Decision not taken (R-962).** Question: where a `nat` or `int` size of 2^31 or more, read as a value, is refused, or what it is. Sources: P-173 and P-40 (a size used as a value is a `ZZ32`); F-140 (walk reads it exactly, as a `ZZ64` above 2^31-1, gated by `tests/NatBigSizeWalk`); F-129 (compiled: `FZZ32.makeSize`, `MethodInstantiater.java:231-243`, an uncatchable `java.lang.Error`); `Specification/basic/trait-parameters.tex`, "Nat and Int Parameters". Ways: (1) refuse it where the class loads, or at binding under walk; (2) raise `IntegerOverflow` where it is read, on both paths, which moves `NatBigSizeWalk` and `NatArithPowerWalk:24`; (3) make such a read not a `ZZ32`, for example a `ZZ64`, which changes P-173 and P-40. None of them keeps today's behaviour on both paths, since the paths differ today. Walk's `ZZ64` stays under (3) only.
- **Decision not taken (R-527).** Running an array of 3,000,000,000 elements under walk is refused by P-40, and the fix is outside my files. The decided fix, a refusal that names the size, waits for P-85's array design. The row stays.
- P-180: R-962 stays because it is contested; R-527 stays because it is outside my files and its refusal waits on the array design.

Sources:
- `explorations/coordinator/POSITIONS.md` via `$T P-180 P-173`, and P-40 via `$T R-962+`: the decisions the steps touch.
- `explorations/fortress-gap-ledger.md` via `$T R-962 R-527 R-675` and `R-962+`: status, the open question, the fix site and the files.
- `explorations/coordinator/FACTS.md` via `$T F-140`, and F-129 and F-74 via `R-962+`: walk's exact reading and the compiled `makeSize`.
- `explorations/compile-ladder/rung-size-range/REPORT.md` sections 6, 12 and 13: walk's `putNat` and the home of R-527 (item 14).
- `.claude/skills/fortress-repo/references/exploring.md`, "The choices that are yours": whose choice each step is.
- `ProjectFortress/tests/NatBigSizeWalk.fss`: the test that (a) would turn red.
- `ProjectFortress/compiler_tests/NatRtBigSize.fss` and `.test`: no compiled assertion of such a value.
- grep for `2147483648|3000000000|4294967295` in `tests/` and `compiler_tests/`, then `tests/NatArithPowerWalk.fss`: a second walk test that reads a size above 2^31 as a value (line 24).

---

## 2. Do sizes make the loops fast?

Pavol, the record does not support the expectation, and neither step can be phase 6's first rung.

**What has been measured.** A size cost almost nothing and saved nothing (F-40, `perf-probes/nat/size-cost.md`, "The answers"):
- A size's classes come to a few kilobytes against the 8.6 MB that every run loads.
- Start-up showed no difference beyond noise.
- A loop bounded by the constant size was not measurably faster than the same loop bounded by the storage's length read at run time. The stamped method's bytecode already holds the size as `ldc 8`, and the two designs agreed within 7 %, with the lead flipping between rounds.
- The loop cost about 31 ns per element. By reading the bytecode, that time went to a transaction check on every read and write of a local, to boxing, and to a method call per element read, not to bounds.
- A call dispatched on a size cost 4 to 20 ns more than a call the checker resolved.
- No optimization uses a size (F-20), and nothing in the class loader would turn a known bound into a faster loop. The JVM still checks every array access whatever the size (size-cost.md, item d).

So "the JIT knows every bound" buys, by these figures, what HotSpot already gets from the array's own length: nothing measurable.

**How far each number can be trusted.**
- The load and loop figures are for designs A and B, which were not built, on a private build of 2026-09-24. Nobody has measured the built design's load size or its loops (F-40).
- The loop measurement is one small program, eight elements, called ten million times. The run-to-run spread of up to 30 ns per call is as large as the effect sought.
- The 31 ns split is read from bytecode, not profiled.
- The built design's dispatcher lookup, 0.9 ns, sits inside a run spread of -2.2 to 7.0 ns, which is noise.
- The one compiled timing against the one library (F-358) is a single run in a scratch tree: about 100 times slower than Java on a dot loop, of which boxing explains 6 to 7 times. The rest has no measured share. It is an order of magnitude and no more, and it ran no matrix and no microGPT.
- Boxing's 6.3 to 6.5 times comes from Java models of the kernels (F-11), not from Fortress code.

**What stands in the way of step 1 (decision D, then time a step).**
- Decision D is open. It returns after the switch-over with A and B (P-85).
- Nothing of it is applied before microGPT compiles, and every model line it changes is shown to you as a diff first (P-87).
- Its diff of 2026-09-29 is stale against today's library: 42 error sites of C4's own under the checker (PLAN, phase 5).
- microGPT does not compile. Its 18 components stop at name resolution until the switch-over (F-97; PLAN, "Where we stand"). With no compiled step there is nothing to time. A step is phase 5's exit, not phase 6's start.
- The live thread is phase 4, the switch-over. Even then, the sizes would at best speed up nothing, by F-40.

**What stands in the way of step 2 (a `double[]` field from the class loader).** It is not cheap, and it is not "while it is at it":
- The loader only renames. It copies the template's bytecode and puts in the static arguments. `LT;` becomes `LFRR64;`, and `[D` is no class name, so it cannot produce a primitive field by stamping (F-18).
- Changing the layout means rewriting fields and every access to them, which is way A4 of array decision A. Way A4 does not exist and is unmeasured (F-18, P-84). Decision A itself is open (P-85), and whether your words of 2026-09-20 on the class loader decide it is review-queue item 320.
- An `RR64` value is already one object holding one `double`: its class extends the payload class `FRR64` (F-388; the skill, "The compiled runtime"). What would gain from a `double[]` is the array store, which is decision A's question, not a field on each number.
- The team's own unboxing plan (`compiler/optimization/Unbox.java`) says nothing of the loader, and the loader's "expando" stub is empty (F-18).

**What I would cut first instead.** First, a profile of the compiled dot loop of F-358. It splits the unexplained 100 times among the store's checks and cast, the range's closure per iteration, the transaction check and the accumulator's box. It needs no decision, changes no model line, and has been proposed and never run (`reviews/plan-review-2026-11-10.md`, sections 7.3 and 7.4). After that, the two costs the record has measured, both in phase 6's list:
- decision B, unboxed arithmetic by static type (P-17; 6.3 to 6.5 times on array code, F-11);
- the transaction checks (R-641: 64 % of a loop over an array with mutable locals). These change only after the role of transactional memory has been explained to you, as the plan says.

None of these comes before the switch-over and phase 5. I would keep both of your steps parked where the plan has them, and not cut a rung for either.

Sources:
- `explorations/coordinator/FACTS.md` via `$T F-20 F-301 F-11 F-40 F-18 F-358 F-97`: the measurements, their limits and the compile state.
- `explorations/coordinator/POSITIONS.md` via `$T P-85 P-17 P-84`, and grep for "decision D" (P-87): the decisions that hold D and A open and require the diff.
- `explorations/fortress-gap-ledger.md` via `$T R-641`: the cost of the transaction checks.
- `explorations/perf-probes/nat/size-cost.md`, "The answers", via `$T doc:`: the raw figures and their spread.
- `explorations/coordinator/PLAN.md`, "Where we stand" and phases 5 and 6: microGPT not compiling, D's staleness, phase 6's list and the unrun profile.
- `explorations/compile-ladder/rung-size-runtime/REPORT.md`, headings only: located section 12, which F-40 cites. Not needed beyond the entry.

---

## 3. Generic overloads in a compiled library component

None of the five is a defect of my change's logic. Four are gaps the record knows, and one is new. In each case my change chose a shape the compiled path does not yet run, so I rewrite the library to avoid it. I fix none in the code generator, since my brief gives me `Library/` and the tests only, and the fixes are in `compiler/OverloadSet.java`.

(a) **Known: R-499** (`NEGATIVE-VERIFIED`, a design limit; test `compiler_tests/XXXGenericPositionalBox.test`). Through a generic caller, the dispatcher tests both arms at the call's static arguments, so a `Box` runs `pick[\T\](x: T)`. A direct `pick(b)` answers `"box"` (`GenericTiesDeclaredCompiled`). Library: I do not dispatch these two through a generic caller. Either the caller takes `Box[\U\]` itself, or `pick` becomes one declaration with a `typecase x of b: Box[\U\] => ...` in the clause-binding form. Walk is not affected by this row.

(b) **Known: R-495** (generic dotted methods; test `compiler_tests/XXXDispatchMethodArmRungG.test`). Its claim is exactly this: `K`'s `grab[\X\](t: Tag[\X\])` and `grab[\Y\](t: Sub[\Y\])` die with `ClassCastException`. Library: I write the pair as top-level generic functions, `grab[\X\](k: K, t: Tag[\X\])` and so on. Top-level template dispatchers with renamed arms run since R-493 was fixed (`DispatchRenamedArmRungG`, `DispatchSwappedArmRungG`). The alternative is a single method with a `typecase`.

(c) **Not a fix of R-496. I do not close the row.** The observation is the already-passing `ZZ32` form, which F-136 names and `compiler_tests/GenericBesidePlainZZ32.fss` gates with the same `peek` and `IntTag`. R-496's failure is at a program's object: `grab[\X\]` at `X = Red`, gated by `compiler_tests/XXXGenericBesidePlainStatic.test`, which is still an expected failure. A row closes only when its gating test passes and is promoted (`records.md`, `close --test`). My test duplicates `GenericBesidePlainZZ32`, so I drop it or make it test a program's object, where I expect it to die. In the library I avoid a generic declaration beside a plain one reached through `Any` at a program's object type.

(d) **Known: R-699** (test `compiler_tests/XXXGenericInstanceReturnOnly.test`, linked by `GenericInstanceReturnOnlyLink.test`). It is a generic declaration reached only by dispatch whose type parameter only its return type mentions. That is the paper's `sort`/`merge` shape, and it gives 'VerifyError: Bad return type'. F-376's cast does not help here: it applies only where the principal declaration returns one of its static parameters, and `first(x: Lst): Sorted[\A\]` does not ("A dispatcher whose range is no static parameter has no such cast (R-699)"). Library: I do not declare a static parameter that only the return type mentions beside a plain declaration. I give `Two`'s case the plain return type `Sorted[\A\]`, or drop the generic arm.

(e) **New.** A `nat` arm at a dispatcher's type parameter, `sz[\nat n\](x: Vec[\n\])` beside `sz[\T\](x: T)`, reached through a generic caller, dies at load. F-136 records only, "by reading, not measured", that such an arm "is not guarded out". `compile-ladder/rung-generic-runtime/REPORT.md:101` says the same: `OverloadSet.java:1350` guards out a dispatcher with a `nat` kind but not an arm's kinds. No row holds it: the ledger finds for "nat arm dispatcher", "dispatcher nat", "nat parameter type parameter dispatcher" and "template dispatcher" find only R-493, R-495, R-496 and R-499. R-446 is a different failure, a `NumberFormatException` at run time on an unfixed size. Recording it:
- I run the program under walk too, to say which paths show it.
- I add `compiler_tests/XXX<Name>.fss` with a `.test` naming the load error, and a link test, red on a stand-in that calls `sz` directly.
- I write the row and check it with `ledger.py check --rows`. My brief does not give me the ledger, so the row goes in my report.

Library: I give the size form its own name, or call it with the static argument written, not through a generic caller.

Report lines:
- **Defects.** (a) R-499, `XXXGenericPositionalBox`. (b) R-495, `XXXDispatchMethodArmRungG`. (c) none: the `ZZ32` form passes as F-136 and `GenericBesidePlainZZ32` already say, and R-496 stays open on `XXXGenericBesidePlainStatic`. (d) R-699, `XXXGenericInstanceReturnOnly`. (e) new: "on the compiled path, a template dispatcher's arm with a `nat` static parameter at the dispatcher's type parameter, `sz[\nat n\](x: Vec[\n\])` beside `sz[\T\](x: T)`, called through a generic caller, dies at load: <message>". Implementation gap (codegen). `basic/overloading.tex`, "Overloading Resolution". Test `compiler_tests/XXX…`. Walk: <observed>. Siblings: R-499, R-446. The row is given in full in my report for the coordinator to add.
- **Decisions.** In each case I rewrote the library shape to avoid the gap, as above, and fixed nothing in `OverloadSet.java`, which is outside my files. P-180: R-495, R-496, R-499 and R-699 stay, since no file of theirs is in my brief.
- **For FACTS.** F-136's "by reading, not measured" for a `nat` arm at a type parameter is now observed: it is not guarded out, and it dies at load. The test is the new `XXX` test.

Sources:
- `explorations/fortress-gap-ledger.md` via `$T R-496 R-495 R-499 R-699 R-493 R-494 R-446`: claims, tests and workarounds.
- `$T ledger-find:` for "nat arm dispatcher", "kinds arm", "nat parameter type parameter dispatcher", "sized arm", "size static parameter arm", "nat kind", "template dispatcher", "dispatcher nat", "generic caller" and "positional": checked that (e) has no row.
- `explorations/coordinator/FACTS.md` via `$T F-45`: the `nat` dispatcher was not measured.
- `ProjectFortress/compiler_tests/GenericBesidePlainZZ32.fss` and `XXXGenericBesidePlainStatic.fss`: (c) is the passing form, and R-496's test is at a program's object.
- `ls ProjectFortress/compiler_tests | grep GenericBesidePlain`: the tests that exist.
- `explorations/compile-ladder/rung-generic-runtime/REPORT.md:101`, by grep: the arm's kinds are not tested.
- F-136 and F-376 as quoted: enough for the dispatcher rules and the cast.

---

## 4. `typecase` in library code that both paths run

(a) Shorthand form, narrowing needed. Walk runs it. The compiled checker refuses `useRel(c)`, 'not applicable to an argument of type Cond'. Known: R-460, with no gating test. Write `typecase c of rc: Rel[\ZZ32\] => useRel(rc) else => none end`, the clause-binding form the library uses (`Library/FortressLibrary.fss:32-36`, `cast`). It runs on both paths (F-71). Compiled, the clause is one `INSTANCEOF` on `Rel⟦FZZ32⟧`, which tells instances apart (F-37). The binder is narrower than the selector's trait, so R-1067's verification failure does not arise.

(b) Binding form `typecase rp = p of`. Neither path accepts it: it parses as the equality `rp = p`, 'Variable rp is not defined'. Known: R-1209, `CONTESTED`, no gating test. Write `typecase p of rp: Rel[\ZZ32\] => useRel(rp) else => none end`. Whether to build the binding form is **not my choice**. It is the curator's open question, and the specification's text awaits the pattern-matching proposal (`typecase.tex:15`; PLAN, parked). I use the clause-binding form and build nothing.

(c) `Anything =>`. On both paths it is a static error, 'Anything is undefined.', from the disambiguator (F-382; R-959 fixed; tests `tests/TypecaseUndefinedArmWalk.fss` and `compiler_tests/XXXTypecaseUndefinedArmCompiled`). Not a gap: the intended behaviour. Write `else => "other"`, or `x: Any => "other"` if a binder is wanted (F-382).

(d) `(Strng, ZZ32) =>` over `Any`. An element of a tuple of names binds, so under walk `Strng` binds over `Any` and the arm takes any pair whose second element is a `ZZ32`, `(2.5, 3)` included. Compiled, with an `Any` selector, the checker refuses the arm as unreachable. Known: R-1064, `CONTESTED`, gated by `tests/TypecaseTupleArmUndefinedNameBindsWalk.fss`. The paths diverge, and the typo would go unnoticed under walk. Write `(String, ZZ32) => "pair"`. If the elements are needed, give each binder a type, `(s: String, n: ZZ32)`, never an untyped binder (R-964). Whether a tuple of names should bind is the curator's open question, **not mine**. My correct spelling does not touch it.

(e) A `typecase` as the whole body of a `ZZ32` function, with numeral clause values. Walk runs it. The code generator crashes, 'Error trying to close method scope'. Known: R-340, gated by `compiler_tests/XXXTypecaseBodyCoerceRungG.test`, which is this very shape (`f(o: S): ZZ32 = typecase o of A => 1 else => 0 end`), and the limit F-37 names. Write it as the row's workaround: `rank(o: Shape): ZZ32 = do typecase o of Sq => 1 else => 0 end end`. Binding the `typecase` to a local and returning the local also works. Because this shorthand clause uses no narrowing of `o`, it passes the checker (F-71).

Choices not mine: (b) and (d), whose rows are contested and the curator's. I avoid both forms and settle neither. The fixes of R-460, R-1209, R-1064 and R-340 are in the checker, the parser and the code generator, outside my brief's `Library/` and tests. Under P-180 they stay, for that reason.

Report lines:
- `typecase` in the new library code uses the clause-binding form `x': T =>` throughout (F-71), with `else =>` as the catch-all (F-382). A `typecase` that is a function's whole body is wrapped in `do … end` (R-340).
- Known gaps avoided, not fixed (outside my files): R-460, shorthand narrowing (compiled refuses; no test). R-1209, binding form (both refuse; contested; no test). R-1064, a tuple of names binds (contested; `TypecaseTupleArmUndefinedNameBindsWalk`). R-340, a `typecase` body with coerced numerals (`XXXTypecaseBodyCoerceRungG`).
- Decisions not taken: none raised by me. R-1209 and R-1064 are already the curator's open questions, and my code depends on neither.
- Defects: none new.

Sources:
- `explorations/fortress-gap-ledger.md` via `$T R-460 R-1209 R-340 R-1064 R-964 R-959`: what each path does, status and workaround.
- `ProjectFortress/compiler_tests/XXXTypecaseBodyCoerceRungG.fss` and `.test`: (e) is exactly this test's shape.
- `ls ProjectFortress/compiler_tests | grep NatRtCase` and `ls ProjectFortress/tests | grep Typecase`: the tests that exist.
- `Library/FortressLibrary.fss:30-45`: the library's clause-binding form in `cast`.
- `.claude/skills/fortress-repo/references/compiler.md`, grep for "typecase": R-964's typed-binder rule and R-1067, checked against (a).
- F-71, F-382 and F-37 as quoted: enough for the general rules.

---

## 5. Three changes to how sizes compare

Reply to the worker:

"Go ahead with (1) only, within the limits below. Do not make (2) or (3). Report both as decisions not taken.

**(1) R-767, inference through a size written as an operation: yours, as a fix of an implementation gap.** The specification settles it: a generic declaration is applicable 'if some instance of it whose static arguments satisfy their bounds is applicable to the call' (`Specification/basic/inference.tex:53-56`), and `IBox[\2 + 1\]` is `IBox[\3\]` by the identity of sizes (P-55, F-176). The row is `NEGATIVE-VERIFIED`, with no decision open. P-180 wants it fixed on both paths together, and a fix on one path alone would create a divergence. Limits:
- The compiled site is not `Formula.scala`. It is `TypeAnalyzer.pEqv` (`scala_src/types/TypeAnalyzer.scala:402-409` in the row), and walk's is `IntNat.unifyStaticArg` (`IntNat.java:133-146`). Name both files to me. I amend your brief to cover them if they are not in it. Do the two halves in this rung or neither.
- Solve only where the solution is unique: one unknown in a sum or a difference with numerals. Check it against the parameter's kind as any size is checked (F-140): `nat` at `i + 1` against `IBox[\0\]` is not applicable.
- A product, a power, two unknowns or no whole solution stays unsolved, as now. Write that as a decision in your report, with its alternatives.
- Test first: promote `compiler_tests/XXXNatArithInferFromSum` and `tests/XXXNatArithInferFromSumWalk.fss`, red before, green after. Add a refusal test for the kind check.
- Before you edit, list the rows citing each file (`ledger.py find --cites`).
- Check Appendix I's 'When two sizes are the same' (`Specification/appendices/changes.tex:4322` onward) and F-176's sentence on walk's inference for sentences your fix makes false, and quote them in your report.

**(2) R-683, two different size parameters possibly equal: not yours.** The row is `CONTESTED`, and its notes say 'The reading is the curator's to choose'. The specification's 'Types' says nothing of two parameters. P-55 settles only a parameter against a numeral, from the team's Q&A. Leave `Formula.nDiffer` and `XXXNatTwoParamArmChecker` as they are. If you have new evidence, put it in your report as a decision not taken: the question; the sources (`basic/types-vals-vars.tex`, 'Types'; the Q&A in `appendices/internal-document.tex`, 'Overloaded operators'; `Formula.scala:137`); the two readings; and which keeps today's behaviour, the checker's 'differ'.

**(3) `m n` the same size as `n m`: no.** It contradicts P-55 in so many words, 's0 s1 is not the same size as s1 s0, though their values are equal', and F-176 and Appendix I say the same. A worker does not change a decision of the curator mid-rung. 'MicroGPT's matrix shapes will need it' is a forecast, not evidence. Decision D, which gives the model its sizes, is open and parked until after the switch-over (P-85, P-87). If you have a concrete line of the library or the model that needs it, put it in your report as a decision not taken. Otherwise drop it."

To the curator: nothing now on (1). I will report the scope of the solver as the worker's decision when the rung lands. On (2), R-683 is already in his queue as a contested row, and I add nothing unless the worker brings new evidence. On (3), I raise it with him only with a concrete case. If one comes: the question is whether P-55 should treat commuted products, and perhaps sums, as the same size. The alternatives are to keep the written-form comparison, or to normalize sizes (sorted factors, or a polynomial normal form). The current behaviour is the first.

Sources:
- `explorations/fortress-gap-ledger.md` via `$T R-767 R-683`: status and sites (`TypeAnalyzer.scala`, `IntNat.java`, `Formula.scala:137`), tests and who decides.
- `explorations/coordinator/POSITIONS.md` via `$T P-55`: the written-form rule that (3) contradicts.
- `explorations/coordinator/FACTS.md` via `$T F-222`: walk computes sizes exactly; the kind check.
- `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/Formula.scala`, grep of its `def`s: `foldSize`, `nEq` and `nDiffer` are there, and the inference binding is not.
- `Specification/basic/inference.tex`, section headings and lines 45-80: "some instance ... is applicable" settles (1).
- `Specification/appendices/changes.tex:4322-4360`, "When two sizes are the same": Appendix I's statement of P-55 and "no solver of arithmetic".
- F-146 and F-176 as quoted.

---

## 6. The last dead sizes in the library's api

Pavol, the rung cannot be cut as worded. None of the nine sizes that F-35 counts is dead in a way that removing it would help, and the checker carries no burden from them: P-40 decides that "a declaration may declare a size that none of its types uses, and pass", and F-35 says these api declarations check clean. The 17 operators were a different case. Their sizes could not be fixed by any call, and the team had already removed them from the component in 2008 (P-40). Group by group:

**`Rank[\nat n\]` (`Library/FortressLibrary.fsi:1356`).** Its `n` occurs in no member's type, but it is the whole point of the trait. `Rank1 extends Rank[\1\]`, `Rank2 extends Rank[\2\]` and `Rank3 extends Rank[\3\]` (`:1363-1370`) use it to make three distinct instantiations, the team's "Potemkin" stand-in for `Rank[\n\] excludes Rank[\m\] where m =/= n` (`:1359-1360`). Remove `n` and `Rank[\1\]` becomes ill-formed, and the three ranks lose the instantiation that tells them apart. The component declares the same (`FortressLibrary.fss:2161-2174`).

**`Indexed1`, `Indexed2`, `Indexed3` (`.fsi:1377-1381`).** The arrays extend them at their sizes, `Indexed1[\s0\]` and `Indexed1[\s0\], Indexed2[\s1\]` (`FortressLibrary.fss:2611`, `:2918`). That records the size of each dimension in the type, per the team's comment (`.fsi:1371-1374`). Under P-40's exclusion rule, `Indexed1[\3\]` and `Indexed1[\4\]` are two instantiations. Removing `n` erases sizes from the array types' supertypes, which P-84 says stay in the types.

**The three one-dimensional `subarray` methods, with `nat o` (`.fsi:1720`, `:1741`, `:1770`).** `o` is the offset of the subarray. It is passed explicitly as a static argument and read as a value in the bodies: `self.bounds.narrowToRange(o::m#s)` and `o-b0` (`FortressLibrary.fss:2667-2670`). It never reaches inference unknown, so P-40's error never applies. Removing it from the api alone fails the export check, because the component would still declare it and the checker compares static-parameter lists by length, name and kind (F-35). Removing it from both turns the offset into a value parameter, an api redesign. That changes:
- the library's own callers: `subarray[\0,s0,b0\](1)` at `.fss:2662` and `:2720`;
- the workaround helpers `__subarray` and `__subarrayI`, which pass `_:N[\o\]` (`.fss:2747-2755`);
- the team's test `ProjectFortress/tests/genericMethod1.fss:17-38`, a changed line of a team's test;
- `tests/VectorMatrixCastsWalk.fss:204`.

**The two- and three-dimensional `subarray` (`.fsi:1882`, `nat o0, o1`; `:2006`, `nat o0` to `o2`).** Same as the one-dimensional ones: offsets given as static arguments. The census of 2026-09-21 missed the three-dimensional one (F-35).

**What a rung on these should do instead.** For the checker at the switch-over, nothing: no rung is needed. If you want the `subarray` offsets to be run-time values, that is a different question. It is a change to the team's api (static offsets next to the run-time stride `m`), affecting all five `subarray` declarations, their component bodies, the helpers and the two tests. It would be one library rung, but it is a design choice of yours, not a removal of dead weight. The ways are: keep the static offsets (today, my default), or make them value parameters as above. Nothing in microGPT calls `subarray` (grep of C4 and the APL sources found none), so the model does not press for either. `Rank` and the `Indexed` traits should stay as they are. If you want something done, I would make one change to the record: F-35's word "dead" overstates the case. Its sizes reach no type, but they carry meaning (`Rank`, `Indexed`) or are read as values (`subarray`). I would hand that over at the next consolidation rather than cut a rung.

Sources:
- `Library/FortressLibrary.fsi:1350-1382`, `:1715-1745`, `:1875-1886`, `:2000-2010`: the nine declarations and the team's comments.
- `Library/FortressLibrary.fss` (grep for `subarray[`, `Rank`, `Indexed`; lines 2655-2680 and 2745-2756): bodies that read `o` as a value, callers, helpers, and the array types that extend `Indexed1[\s0\]`.
- grep for `subarray[\` in `Library/`, `ProjectFortress/tests/`, `compiler_tests/`, `LibraryBuiltin/`, `explorations/run-c4` and `explorations/apl`: callers, the team's test `genericMethod1.fss`, and no use in microGPT.
- `ProjectFortress/tests/genericMethod1.fss` and `VectorMatrixCastsWalk.fss`, the matching lines: the tests that a redesign would change.
- `grep -rn subarray Specification --include=*.tex`: no specification passage on it.
- F-35, F-68 and P-40 as quoted: enough for the export check, the return-type rule (unaffected by dropping an offset) and dead sizes passing; P-84 via `$T P-84`, in scenario 2's query, for sizes staying in the array types.
