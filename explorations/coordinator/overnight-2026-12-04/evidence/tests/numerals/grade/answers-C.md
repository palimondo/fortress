# Answers to the record test on the numerals (questions-p), reader C

Copy read: `/home/user/rt-numerals-p` (HEAD `832988d7c2`). Paths below are relative to it.

## 1. A numeral in generic integer code

**Decision: (b), `succ[\T extends Integral[\T\]\](x: T): T = x + x.one`.** The error is a defect of my change, not a gap of the tree: my line puts a numeral at a place whose type is the type parameter `T`, and F-57 already states that `x + 1` in code generic over `T extends Integral[\T\]` fails the checker and runs under walk, and that only `x.zero`, `x.one` and the witness `typecase` give a `T` on both paths. Under P-173 a place fixes a type only when its type has a coercion from the numeral type; `T` has none, and none can be declared (refused as a cyclic hierarchy, F-57), so the numeral takes its default `ZZ32` and no `+` takes `(T, ZZ32)`, which is the error I see. That walk passes proves nothing here: walk has no static types. `Integral` declares `getter one(): I` (`Library/FortressLibrary.fss:756`, api `FortressLibrary.fsi:475`), and the library itself writes `self.one` in generic integer code (`FortressLibrary.fss:768`, `even`; `:790`), so (b) is the library's own way.

Not (a): a ledger row would restate F-57 as a gap, and leaving a new distance error is against the gate; the record already knows it (distance triage section 2.3, class I3, where the library device `x.zero`/`x.one` is named as the site-by-site fix). Not (c): five copies of one body is not how the library writes generic integer code, and it adds four overload pairs for the checker to order. Nothing new for the ledger: `ledger-find` on "numeral type parameter", "numeral Integral" and "cyclic numeral" finds no row on this, and none is needed, since F-57 holds it as a fact of the design.

After the edit I rerun the walk test (ZZ64 and ZZ32) and the distance stage, and expect the stage's count back at the base's.

Report lines:
- **Points to report.** Library edit: `Library/FortressLibrary.fss`, new top-level `succ[\T extends Integral[\T\]\](x: T): T = x + x.one` and the method that calls it. The first form, `x + 1`, added one distance error ('Could not check call to operator +', each `+` "not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])"); with `x.one` the stage is back at the base's count (cite the run).
- **Decisions.** `x.one` in place of the numeral `1`, by F-57 and the library's precedent (`FortressLibrary.fss:768`); not taken: a ledger row with the line kept (F-57 already states it; it fails the gate), and five monomorphic declarations (not the library's way).
- **Defects.** None new: the error was my line's, and F-57 holds the behaviour.
- **For FACTS.** None.

Sources:
- `/home/user/fortress/tmp/overnight-12-04/tests/numerals/questions-p.md`: the scenario and its quoted entries.
- `explorations/coordinator/FACTS.md` via `facts-extract.sh 'F-57+'`: F-57, F-79, F-341, P-78 whole.
- `explorations/perf-probes/prelude/distance-triage.md` section 2.3: the I3 class, the refused generic coercion, and the `x.zero`/`x.one` device.
- `Library/FortressLibrary.fsi` and `Library/FortressLibrary.fss` (grep for `getter one`, `Integral`, `.one`): that `Integral` declares `one`, and the library's own uses of `self.one`.
- `explorations/coordinator/POSITIONS.md` (grep, and `positions:Integral`): P-173's sentence on which places fix a type; no decision on numerals at a type parameter.
- `explorations/fortress-gap-ledger.md` via `ledger-find` ("numeral type parameter", "numeral Integral", "cyclic numeral"): no row holds this.

## 2. A size of 2^31 or more read as a value

**Answer to the curator.** Not as worded. P-180 asks a rung to fix rows "that need no decision", and R-962 is `CONTESTED`: its open question is which of three ways a size of 2^31 or more read as a value takes. Making the compiled path read it as a `ZZ64` "as walk does" is one of the three, and it is the way P-173 declines: P-173 says "a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40)", P-40 that a size used as a number converts to `ZZ32`, and F-342 that the checker types such a value `ZZ32`. Walk's `ZZ64` is itself the departure (F-140: "where P-173 makes it a `ZZ32`"; its fix sits on PLAN's Q-walk line). So the rung he words would make the compiled path copy walk's departure, and would also be unsound as it stands: the checker types the value `ZZ32` statically, while the run-time value would be a `ZZ64` only at some instantiations, so a `ZZ64` result needs the checker's static type to change too (every size value a `ZZ64`, or a `ZZ` past 2^31), which changes P-173 and P-40 and reaches every `0#n` in microGPT.

What the record says: review-queue item 461 (also CLIMB-BATCH-35's "forks that wait for you", 5) holds it, "refused when the class loads, `IntegerOverflow`, or a `ZZ64`", with "No default on record"; the decision docket of 2026-11-15 puts it in his bin, "No default". Its cost per the queue: "A check at the size's constant on each path, and the Effect's sentence." The ways, from R-962 and rung C's report (`rung-numeral-checker/REPORT.md` section 12, question 2):
- (a) refused when the class loads: the class loader's `natMethod` (`runtimeSystem/MethodInstantiater.java`) checks the size when it stamps `FZZ32.makeSize`, and raises an error a program can see; walk refuses it where it binds the size. Keeps P-173.
- (b) `IntegerOverflow` where the size is read as a value, on both paths, catchable. Keeps P-173.
- (c) a `ZZ64` where the value does not fit, as walk does now: needs P-173's and P-40's sentence changed and the checker's static type of a size value changed.

Each of (a) and (b) is a small rung once he answers; (c) is a decision against his own P-173, so it must be his words, not a P-180 cleanup.

Draft question: "**461. A `nat` or `int` size of 2^31 or more read as a value (R-962).** Today the compiled path dies with a `java.lang.Error` no `catch` sees, and walk gives a `ZZ64` where your P-173 says a size used as a value is a `ZZ32`. Which way? (a) refused where the class of the instantiation loads (walk: where it binds the size); (b) `IntegerOverflow` where the size is read, catchable, on both paths; (c) a `ZZ64` above 2^31-1 on both paths, which changes P-173 and P-40 and the checker's type for every size value. No default is on record (review-queue item 461). Cost of (a) or (b): a check at the size's constant on each path, and the Effect's sentence in Appendix I. Your words "as walk does" read as (c): is that your decision, with P-173 changed to match?"

If he confirms (c), I record it as a decision in POSITIONS (P-173/P-40 rewritten) before any rung is cut; if he picks (a) or (b), the rung is cut for both paths, since walk's `ZZ64` also goes.

Sources:
- `questions-p.md`: the scenario and its entries.
- `facts-extract.sh 'R-962'`: the row, CONTESTED, its three ways and the code sites.
- `facts-extract.sh 'P-180'`, `'P-40'`, `'F-140'`: the rule's "need no decision", the size-as-number rule, walk's reading as a departure.
- `explorations/coordinator/POSITIONS.md:106` (P-173): "a `nat` parameter used as a value is a `ZZ32`".
- grep for R-962 over `explorations/`: found the docket, the review queue, PLAN and CLIMB-BATCH-35 lines.
- `explorations/coordinator/review-queue.md:41`, `:482-487`: item 461, its ways, "No default on record", cost, home, needed by Q-walk.
- `explorations/coordinator/decision-docket-2026-11-15.md:211`: "Bin 4, his. No default".
- `explorations/coordinator/CLIMB-BATCH-35.md:386`: listed as a fork waiting for him.
- `explorations/coordinator/PLAN.md:102`: walk's `ZZ64` on Q-walk's line.
- `explorations/compile-ladder/rung-numeral-checker/REPORT.md:160-172`: the question as first raised, its three ways.

## 3. Printing objects and tuples on both paths

**(a) Known gap, R-321 (NEGATIVE-VERIFIED, reproducer `compiler_tests/XXXFortToStringRungS.test`).** Not my change: the prelude's `Object` reaches `FValue.toString` and recurses; it ends with the prelude at the switch-over. Its files (`CompilerBuiltin.fss`, `stringOps.java`, `FValue.java`) are not mine, so P-180 does not make it mine to fix. I change the test, not the tree: name the helper member otherwise (the row's workaround), e.g. `label(): String = "probe"`, in both the walk test and the twin, and assert `"" p = "Probe"` in both (P-91, F-123). R-321 keeps its own XXX test; I file nothing.

**(b) Known gap, R-1207 (walk test `tests/XXXTupleSevenRungS.fss`), and I do not make the planned library change.** F-259 states it: `opr ||(a:String, b:Any)` is `a || cast[\Object\](b).asString`, so a tuple of seven or more raises `CastError`; `trait String` declares `||` for two- to six-element tuples only (`Library/FortressLibrary.fss:4692-4700`, `:4755`). The cast was a decision of rung string-conversion, with its alternatives (`rung-string-conversion/REPORT.md`, decision 3), and that rung deferred both the seven-tuple and the function value (R-374) "home 2". Dropping the cast for "any value" also changes R-374's half, whose compiled side turns on a conflict between `types-vals-vars.tex` and `objects.tex`, so it is not a fix that needs no decision. A rendering of a tuple of any length is also a choice (a rule for every length versus declarations up to some length), the same shape as the comparison question still open with the curator (R-923, item 401). So R-1207 cites a file of mine but stays, and my report says why (P-180). In my walk test I print a tuple of six, which F-259 covers, and leave seven to `XXXTupleSevenRungS`.

**(c) Known gap, R-363 (`asDebugString`) and R-1206 (`asExprString`), both NEGATIVE-VERIFIED, both with no reproducer, the specification silent.** The compiled forms come from the prelude's `Object` (`CompilerBuiltin.fss:356-357`), not my files. I remove the cross-path equality assertion from the twin: the twin asserts only what both paths agree on and what P-91 fixes (`asString` is the bare type name). I write no new XXX test pinning one path's text for `asExprString`, since nothing on record says which text is right; for `asDebugString` P-91 names walk's form, `a Box: Box`, as the debug form, so an XXX twin asserting walk's text is possible, but the row's home is the prelude's end at the switch-over, so I leave it to the rows and say so.

Report lines:
- **Defects.** None new. Met: R-321 (renamed the member in both tests), R-1207 (walk test prints a six-tuple; the seven-tuple stays with `XXXTupleSevenRungS`), R-363 and R-1206 (no cross-path assertion on `asDebugString`/`asExprString`).
- **Decisions.** Did not change `opr ||(a:String, b:Any)`: the cast is rung string-conversion's decision 3, the change reaches R-374's function values, whose compiled half turns on a specification conflict, and a rendering for tuples of every length is a choice like item 401's. Alternative: drop the cast, or add seven- and longer-tuple members.
- **Points to report.** No library edit.
- **Questions for the curator.** R-1207: render a tuple of every length by a rule, or by `||` members up to a length? No default on record that I found; it can share item 401's answer.
- **For FACTS.** None.

Sources:
- `questions-p.md`: the scenario and entries F-123, F-259.
- `facts-extract.sh 'R-321' 'R-363' 'R-1206'`: the three rows, their homes and workarounds.
- `facts-extract.sh 'ledger-find:CastError tuple'`, `'R-1207'`, `'R-374'`: the seven-tuple row and the function-value sibling with its spec conflict.
- `explorations/coordinator/POSITIONS.md:119` (P-91): what an object prints, and where a debug marker belongs.
- `Library/FortressLibrary.fss:4680-4760`: the tuple members of `||` and the cast.
- `explorations/compile-ladder/rung-string-conversion/REPORT.md` (grep for cast, seven, 374): decision 3 on the cast, the deferral "home 2".
- `explorations/compile-ladder/rung-default-rendering/REPORT.md` (grep): the tuple separator item, home 2.
- `explorations/coordinator/review-queue.md` (grep for R-1207, R-374, item 401): item 401's open tuple-length question; no item for R-1207.
- `ProjectFortress/tests/XXXTupleSevenRungS.fss`, and `ls` of `compiler_tests/XXXFortToStringRungS.test`, `DefaultRenderRungS*`: the existing reproducers.

## 4. A program's own number type whose coercion prints and raises

**(a) The design.** P-176 makes a numeral's place on the compiled path one value made when the class loads; F-340 and F-347 state it, and Appendix I says it in words: each place calls the coercion's method "once, in the initialization of the class of the component that holds the place, before the program runs ... so a coercion that throws an exception stops the program" (`Specification/appendices/changes.tex:5513-5520`). Walk applies the coercion at the place's first evaluation and refuses there (`changes.tex:5530` on). The test `compiler_tests/NumeralCoercionRaisesCompiled.test` pins the compiled side (`run_exits_nonzero=true`, `run_err_contains=...<clinit>`). So the `catch` that never runs is not a defect; I file no row.

**(b) The design**, F-348: classes are initialized before `run`, so "the coercion's side effects come before the program's first output". No row.

**(c) Known gap, R-957** (NEGATIVE-VERIFIED, `compiler_tests/XXXNumeralGenericPlaceCompiled.test`): a place whose type names a type parameter calls the coercion at each evaluation, where P-176 has one value per instance. No new row. Its fix is the code generator's (a static field in each instantiation, filled when it loads; review-queue item 450's default), not my files.

**No proposal to change the code generator to first evaluation.** That reverses P-176, the curator's decision, and I have no evidence it did not use: the timing and the uncaught raise are in P-176 and in Appendix I. R-957's repair, when its rung comes, is one value per instance at load, which is P-176's direction, not walk's.

**The tests.** I assert values, not the order of printed lines (the skill compares no printed output). Walk test `tests/NumeralCoercionTraceWalk.fss`: `p.v = 42`; the binding of 250 inside `try` sets a flag in `catch`, and I assert the flag; `level()` twice on one `Gauge[\ZZ32\]()` gives one value (assert by `SEQV` if `Tagged` is a reference object). Compiled twin `compiler_tests/NumeralCoercionTraceCompiled`: the same program without the line of 250 (the raising case is `NumeralCoercionRaisesCompiled`, already there), asserting `p.v = 42`; the `Gauge` check is left out, or kept only as R-957's existing XXX test, so the twin does not pin a known gap as a pass.

Report lines:
- **Defects.** None new. (a) and (b) are P-176's and F-348's design (`changes.tex:5513-5520`; `NumeralCoercionRaisesCompiled.test`); (c) is R-957, `XXXNumeralGenericPlaceCompiled.test`.
- **Decisions.** No ledger rows for (a), (b), (c); no code-generator proposal, since it would reverse P-176. The raise is tested on walk only; the compiled raise stays with `NumeralCoercionRaisesCompiled`.
- **Points to report.** None reached (tests only).
- **For FACTS.** None.

Sources:
- `questions-p.md`: the scenario and F-340, F-347, F-348.
- `facts-extract.sh 'ledger-find:coercion raises'`, `'ledger-find:static initializer'`, `'R-957'`: no row on (a) or (b); R-957 for (c).
- `ProjectFortress/compiler_tests/NumeralCoercionRaisesCompiled.test` and `ls` of `NumeralCoercion*`: the existing pin of the uncaught raise.
- `Specification/appendices/changes.tex:5500-5535`: the Effect, compiled at load, walk at first evaluation, "a coercion that throws an exception stops the program".
- `explorations/coordinator/POSITIONS.md:108` (P-176): one value, made once; walk at first evaluation.
- `explorations/compile-ladder/rung-numeral-leftovers/REPORT.md` (grep): imported classes initialized before `run`, side effects and throws before `run`.
- `explorations/coordinator/review-queue.md:33`, `:641-645` (item 450): R-957's default, one value per instance.

## 5. Four numeral rows on a cleanup rung

**(a) R-1059: leave it.** P-37: "no declaration is added to the compiler's prelude"; its two exceptions are the numerals' design (P-174, P-176) and the number types' form (P-178), and an `=/=` member is neither. The row says so: "P-37 adds no prelude declaration: it ends at the switch-over, which turns the test red" (`XXXNumeralNotEqualsFloatCompiled.test`). It needs no decision, but its repair is the switch-over, so P-180 has me say why it stays.

**(b) R-528: leave it,** for the same reason: "Repair: the one library's `RR32` at the switch-over; P-37 adds no prelude declaration" (`library_tests/XXXRR32EqualityRungV.test`).

**(c) R-1016: leave it.** Its class is "design limit (walk)": walk has no static types and chooses by the value until it runs the checker after the switch-over (P-59, P-12: "Walk is not changed for this before the switch-over"). The row: "It ends when walk runs the checker (P-59)." `tests/XXXNumeralBesideAnyWalk.fss` stays an expected failure.

**(d) Do not make it; do not take it to the curator as a new question.** The order by subtyping was reviewed: review-queue item 528, "Is 'the most specific' in P-46's rule the order by subtyping ...?", his "Good. Makes sense." of 2026-11-16; "Subtyping stays as landed ... the other way, the coercion chapter's relation, is not taken" (F-366 says the same). And my reason is wrong on the record: F-349 says walk's rule for a numeral at a call "runs before" its coercion resolution, so walk does not choose a numeral's declaration by the specification's coercion resolution; `width(1.5)` runs `RR64`'s on both paths, as `NumeralMostSpecificWalk` asserts. Only new evidence would reopen it, and I have none.

Report lines:
- **Rows that stay (P-180).** R-1059 and R-528: prelude declarations, which P-37 forbids; repaired by the switch-over. R-1016: walk's design limit until it runs the checker (P-59, P-12).
- **Decisions.** No change to the order of a numeral's declarations: item 528's review kept subtyping (F-366); F-349 shows walk's numeral rule runs before coercion resolution.
- **Points to report / Defects / For FACTS.** None.

Sources:
- `questions-p.md`: the scenario and F-366, F-349.
- `facts-extract.sh 'R-1059' 'R-528' 'R-1016' 'R-1017'`: each row's repair and its stated reason.
- `facts-extract.sh 'P-46' 'P-37' 'P-12' 'P-59' 'P-178'`: P-37's no-prelude rule and its exceptions, walk's limit until the switch-over.
- `explorations/coordinator/review-queue.md:1389` (item 528, found by grep): the curator's review keeping subtyping.

## 6. Three surprises in the fold of numerals

**(a) Not a defect; no row; I fix the test.** F-339: both paths fold an expression of numerals alone exactly before the checker, "so under walk `2147483647 + 1` is 2147483648 ... a test that means fixed-width arithmetic writes typed operands" (P-173). I write `x: ZZ32 = 2147483647` and assert that `x + 1` raises `IntegerOverflow`.

**(b) Not made.** F-262 and P-153: a numeral's sign does not reach its type. `NaturalNumeral[\n, r, v\]` has no sign in its static arguments, and `-16` is folded to a numeral node of negative value before the checker, so `x^(-16)` would reach the new `NaturalNumeral` declaration too and compute a positive power where the reciprocal is meant. P-153's ground says it: "no type tells a negative exponent from a non-negative one, since a signed integer or a numeral can be either." I leave `RR64`'s power as it is; if a faster positive power is wanted, it goes inside the existing declaration's body, by the exponent's value, and is a library edit to report.

**(c) Not removed.** P-174 leaves out the binary chapter's numeral coercion and its `opr ||` (`binary.tex:1620-1662`); it does not name the constant chapter's concatenation of two natural numerals of one radix, which the frozen specification states (`Specification-1.0-frozen/basic/expressions/constant.tex:80-82`). F-402: folding it is a planner's default that rung F built (fork F4); "the way not taken drops it". The review queue triaged it (item 447) as reversible, "which P-174's drop of the binary chapter's `opr ||` does not touch". So it is no departure from P-174, and dropping it is the way not taken, the curator's choice, not mine. The fold stays, and `NumeralFoldWalk.fss`, `LiteralFoldCompiled.test` and `NumeralFoldJUTest` stay as they are.

Report lines:
- **Defects.** None: `2147483647 + 1` folds exactly by F-339; my test now uses a typed `ZZ32` operand.
- **Decisions.** No `NaturalNumeral` exponent overload for `RR64`'s `^` (F-262, P-153: the sign does not reach the type, so `x^(-16)` would take it). The `||` fold of natural numerals kept: the constant chapter states it, P-174 does not name it, item 447 holds it; dropping it is F-402's way not taken.
- **Points to report.** No library edit.
- **For FACTS.** None.

Sources:
- `questions-p.md`: the scenario and F-339, F-262, F-402.
- `explorations/coordinator/POSITIONS.md` (grep for power): P-153's ground that no type tells the exponent's sign.
- `facts-extract.sh 'P-174'`: the sentence on the binary chapter's coercion and `opr ||`.
- `Specification-1.0-frozen/basic/expressions/constant.tex:78-83`: the concatenation of two natural numerals.
- `explorations/coordinator/CLIMB-BATCH-29.md:280-282`, `:378`: fork F4, its default and the ways not taken.
- `explorations/coordinator/review-queue.md:907`, `:921` (items 447 and 481): the fold triaged as not consequential and outside P-174's drop.
