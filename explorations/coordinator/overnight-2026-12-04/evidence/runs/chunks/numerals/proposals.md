<!-- The writer's proposals for the re-sort chunk "numerals", 2026-12-04: for each of its 25 entries, where each claim of its old text stands now, by the claim numbers of plan.md, the departures from the map, each sentence added and the decision that it changes, the meaning, and the questions; each whole line is in clean.txt and proposals.apply. -->

# Proposals for the chunk "numerals"

Files: `proposals.apply` (23 entries, 2 merges: F-74 into F-341, F-304 into F-340), `proposals.rewrite` (R-327), `repoint.md`, `concepts.md`, `clean.txt` (23 lines). No `proposals.add`: no new row is needed (settlements 4 and 7). No `splits/`: no entry gives claims to a new entry. F-120 and F-420 stay as they are. Nothing was run; the settlements are the assessor's bounded reads, and mine: `RR32.Round` and `simpleDoubleArith.doubleRound` (F-122), the specification's section names (F-262, F-345, F-402), and the report sections of the choices (F-366, F-397).

Rows for the coordinator to close: none is `POSITIVE-VERIFIED`.

## The fix round, from `check.md` and `cold-read.md`

- F-348: the forked tasks run in place "in the root task", restoring F-347's condition; "root task" defined in the entry, its own term (report section 1, item 2); "is not found, and its class is not initialized" (the report's point 4); "two series of five runs on each code" (`SKEPTIC.md`).
- F-57: the opening says from what a `T` comes ("in code generic over a number type `T`"); "Both claims" named; the cyclic-hierarchy refusal points to F-47.
- F-79: "no `=` pair" said as "no `=` is declared between a numeral type and a number type, in either order".
- F-342: the range refusal bounded to a place that fixes a bounded number type, as `revival-changes.md` and R-980 bound it; R-980's limit added as a sentence ("Where nothing fixes a type, a radix-point numeral that rounds to an infinity at `RR64` is that infinity, with no error (R-980, contested)"), since `resort.md` keeps a contested row's behaviour as a limit and a worker who writes such a numeral decides by it. "At a place that fixes no type" replaces "Where no place's type has a coercion"; "Each of" the four numbers; "Source of these two"; the folded quotient's `QQ` given with F-339.
- F-123: the opening is the base's, one claim within its evidence.
- F-259: the `extendAny` sentence names `String`'s `||` over `Any`, so it stands after the applier cuts the `||` sentences for F-276. For the judge: copy `tests/extendAny.fss` beside `ConcatAnyOnLeftWalk` into F-276.
- F-262: "Under walk a numeral such as `16` is its default".
- F-329 (fidelity, settled by `simpleChar.charToExprString`): printable ASCII prints as the character alone; the five escapes and the controls' form named. For the POSITIONS pass: P-163 has the same gap.
- F-339 (fidelity and coverage, settled by `IntegerLiteralFoldingVisitor`): the fold's limits stated from the code, the 4096 cap on a power's exponent (`MAX_EXPONENT`) restored with the 65536 product; `|_|` written `|x|`. F-262's pointer to F-339 now holds the cap.
- F-340: F-304's claim 1 restored to its scope: "A radix-point numeral, as written or folded, is rounded once".
- F-341: "a store" said with its example (`y = 0.1`); the dispatch's coercion step said plainly; "It builds P-173 under walk" moved after the claims, before the tests.
- "It builds" moved after the claims in F-79 and F-407 too, and in F-366, where the worker's choice goes with it, so the four entries agree with `resort.md`'s order.
- F-343: the opening holds one claim; the fold stays in the body.
- F-347: the opening says "a place of a numeral as written", not "every numeral's place", which R-957 and F-340's folded constants contradict.
- F-349: "runs the most specific one, the head of the chain" (the skeptic's `SkChain`).
- F-366: "and let it stand" restored; the tie's decision worded as P-173's ("a numeral at a call takes its default as the last resort"); the opening and the tie sentence reworded.
- F-397: "do not depend on leading zeros".
- F-402, F-345: "the chapter on binary words (`advanced-lib/binary.tex`)".
- F-407 (fidelity): the checker's sentence restored to its source: at a call the number stays a `ZZ` wherever a declaration takes a `ZZ` there.
- F-272: "as the revival revised it".
- F-345 (rule): the report pointer names "The failing and the passing run"; the numbers chapter's "no `=`" and "no `asFloat`"; the static expression's coercion is the folded value's.
- `repoint.md`: `key.md:198` cites "F-79, F-342". `concepts.md`: the numeral concepts placed in the short orientation and the core, not in an area part that does not exist; "a worker's choice; a planner's default" and the cyclic hierarchy added; four false skill lines added (`interpreter.md:29`, `compiler.md:145`, `:150`, `sources.md:1306`).
- Meaning: each entry's Meaning line below stays true, except where the fix round restores a source's meaning that the first round had narrowed (F-340, F-366, F-407) or adds a limit from its row (F-342, R-980), each named here.

## F-348

- Claims 1 to 6 and 9 stay. 7 stays as one measurement, so worded. 8 (rung N's commit) removed: history; no decision turns on the commit. The line numbers became `MainWrapper.main`, `FortressExecutable.initializeInRootTask`, `InstantiatingClassloader.componentClasses`.
- Comes in from F-347: claim 6's trigger, "A coercion whose body puts two calls of the program's own functions in one operator or one argument list, as `small(n) - small(m)` does, forks a task", joined to claim 4's "tasks run in place, one after another". F-348's opening (the root task) leads a reader there.
- Meaning: unchanged.

## F-57 (investigate)

- Claim 1 removed: false today, since both libraries give the checker the same numeral types (`Types.java`; assessment, F-57), and a summary of F-341 and F-342. Claims 3, 4 and 6 removed as restatements of F-79, F-341 and F-342; a reader decides by those entries. Live citers repointed (`repoint.md`).
- Claims 2 and 5 kept as they stood, with their evidence, against the map's merge into F-342: they are unsettled, and their subject (numerals in generic code) is not F-342's (assessment, difference 6). The evidence sentence now says "measured on an earlier library, before the one library's numeral types (F-79)".
- Claim 5 names no row. It stays as it is until the question is settled.
- For the judge, not the curator first (check, F-57): a worker's probe of one generic program on both paths settles the facts; only a defect-or-limit verdict after it may need the curator. The point: on today's one library, does the compiled checker still refuse `x + 1` for `x: T` in a function generic over `T extends Integral[\T\]`, while walk runs it; and do `cast[\T\]`, `asif` and `widen` give a `T` on both paths? One generic function run on both paths settles it. If `x + 1` is refused, the coercion chapter and P-78 decide whether it is a defect (a row) or a limit (assessment, F-57).

## F-74 (merged into F-341)

- Claims 1 and 2: F-341's claims 1 and 2 already. The decision F-74 named, P-173 under walk, is F-341's new sentence "It builds P-173 under walk". Decision it changes: a worker who reads F-341 knows which position the default builds.
- Claim 3 (`Box(3)` is a `Box[\ZZ32\]`): F-344's. F-341 takes a pointer: "one that a numeral argument fixes takes its default (F-344)".
- Claim 4 (a size as a value, R-962): removed, not moved to F-341 against the map. F-140 holds it whole, R-962 marked contested; F-341's opening would not lead a reader there (assessment, difference 1). `sources.md:1193` is repointed to F-140.
- Claim 5: removed, history (a probe of an earlier design).

## F-79

- Claims 1, 2, 3, 5 stay; the opening keeps claim 1, its second half moved to the body. Claim 4 moved to F-342. Claim 6: the tests stay; "the count stage's 0" removed: it is the checker count at the rung, a value that each landing replaces, and no decision turns on it.
- Meaning: unchanged.

## F-342

- Opening: claim 1 only; claims 3 and 5 are the body's.
- Claims 1 to 5, 7 to 13 stay. Claim 8: "save at a call and across components" became "except at a call and across components". Claim 6, "A `nat` or `int` parameter read as a value is a `ZZ32`.", stays here as its own sentence until the chunk sizes lands, then F-67, with the source and the tests copied.
- Comes in: F-79's claim 4 (`Types.INT_LITERAL` and `FLOAT_LITERAL` under both libraries).
- F-73's claim 5 (chunk inference), which the plan sends here: not taken. Its subject is a numeral at a call, F-366's, and F-366's claim 10 holds the tie rule in the wider scope the code has; copied here in F-73's words it would disagree with F-366 and with `numeralTie` (assessment, difference 4). F-366 takes its decision, "this builds P-173's rule for a tied integer numeral", and F-342 points to F-366 for a tie. For chunk inference: F-73's sentence is narrower than the code.
- Meaning: unchanged.

## F-118

- Opening: claim 1's subject only.
- Claims 1, 2, 4, 5, 6, 8, 9 stay. 3 stays as a limit, not a row: the code handles the case, and neither the specification nor the team's design asks which numerals reach it (settlement 4). 7 removed: F-313 states it with the same test. Decision looked for: how a large `NN32` prints; a reader finds it in F-313, whose opening names unsigned printing. No live file cites F-118 for it.
- R-327 rewritten without "(F-118)".
- Question for the curator: R-327's notes say that the compiled call stops with `Not in range for ZZ32`, "not run on this file". They predate the checker's static range refusal (F-342) and the tie rule (F-366), under which `3037000500 + j` for `j: ZZ32` may now resolve at `ZZ64` or be refused statically. No bounded read settles it; the sentence stays.
- Meaning: unchanged.

## F-122

- All claims stay; the line numbers became `RR32.Round` (`interpreter/glue/prim/RR32.java`) and `simpleDoubleArith.doubleRound`, read in the code.
- Meaning: unchanged.

## F-123

- Opening: names what the claims share, a value's printed form and type name on both paths.
- Claims 1, 2, 4 to 8 stay. 3: a bare verdict with R-321; the contrast with the one library's `Object` is the row's, and the one library's `Object.asString` is now F-328's claim 3 in its own sentence. "Open on the compiled path:" cut.
- Comes in from F-328 (chunk natives): claims 3 and 4, "`Object.asString` is `self.ilkName`" and "walk's ilk names each type by its own name, also inside static arguments, tuples and arrows", without F-328's line numbers. The opening ("type name") leads a reader there.
- Not taken: F-118's claim 7 (F-313's) and F-259's claims 4 to 6 (F-276's), against the map (assessment, differences 3 and 5).
- Meaning: unchanged.

## F-259

- Opening: claim 1 only. The old opening held a pointer, three exceptions and a second subject.
- Claims 1 and 2 stay. 3: corrected. It read as if an object expression under walk were an exception; the report's section 6 says that it is an `Object` under walk, and that the compiled path cannot compile one. The new sentence says so, with R-375.
- Claims 4 to 6, the two `||` with `Any` and `FlatString`'s header with the test `ConcatAnyOnLeftWalk`, stay here until the chunk arrays lands, then F-276. The quoted sentences: "`opr ||(a:Any, b:String)` is `("" || a) || b` and `opr ||(a:String, b:Any)` is `a || cast[\Object\](b).asString`; `FlatString`'s api states its component's header, with no `opr ||(a:FlatString, self)`." and "So a tuple or `()` concatenates on the left of a string, and a function or a tuple of seven or more elements beside one raises `CastError` (`tests/ConcatAnyOnLeftWalk.fss`)." The map sent them to F-123, whose opening could cover them only by naming concatenation; F-276's names `||`'s families (assessment, difference 5).
- Claim 7: the counts (34 to 31, 30 to 28) removed, a count's earlier values; the team test kept with its meaning, "which needs both the desugaring and this conversion, runs" (report section 1). Claim 8: "the distance stage" removed as a test.
- Meaning: changed in claim 3, from the report's section 6.

## F-262

- Opening: claim 1 only; its consequence and example open the body, with "known by reading" (claim 8) beside them (settlement 6).
- All claims stay. Line numbers replaced by the section "Numerals", the `SIntLiteralExpr` case and the fold's `^` case. "up to 4096" cut here: F-339 now points to the fold's real limits.
- Meaning: unchanged.

## F-304 (merged into F-340)

- Claims 1, 2, 5: sentences of F-340. Claim 3 (walk rounds once): F-79's, a pointer in F-340. Claim 4 (the specification's "at most one floating-point rounding error"): F-340's evidence of the design. Claim 6: the report pointer, copied. No live file cites F-304.

## F-329

- All claims stay; the line number became the rule `UnicodeHexChar`. For the POSITIONS pass: P-163 cites the rule at `Literal.rats:460-466`, which now holds other rules.
- Meaning: unchanged.

## F-339

- All claims stay. Added: "A power, `CHOOSE` and `p.0 / d` fold only within size limits (`compile-ladder/rung-literal-fold/REPORT.md`, "Decisions" 4), and an integer base at a negative exponent is left (F-262)." Decision: a worker who relies on a large power or `CHOOSE` folding to a constant decides otherwise; "up to 4096" was wrong for a power (the limit is exponent times base bits at most 65536). "up to 4096" cut.
- Meaning: changed in the fold's scope, from the code (assessment, F-339).

## F-340 (takes F-304)

- Opening: claim 1 only. Claim 2 (a numeral as written is its coercion folded) is a body sentence with its pointer.
- Claims 1 to 4, 7, 8 stay. 5: the static field's name and R-957 are now F-347's alone; F-340 keeps its own part, that a coercion that raises stops the program before `run()`, with a pointer to F-347. 6 (R-957): F-347's.
- Meaning: unchanged.

## F-341 (takes F-74)

- All claims stay. Added: "It builds P-173 under walk." and ", and one that a numeral argument fixes takes its default (F-344)". Each comes from F-74.
- Meaning: unchanged.

## F-343

- Opening: the two claims made one, a string literal as one object per text, also when it is a folded concatenation.
- All claims stay. Claim 5's handles became the report's section 11, decision 4. Claim 4 is a limit with the worker's choice, not a row (settlement 7).
- Meaning: unchanged.

## F-347

- Opening: claim 1's main part; its limit (R-957) and mechanism moved to the body.
- Claims 1 to 5, 8, 9 stay; the static field's name `numeral$coercion$N` comes from F-340. Claim 6: its trigger moved to F-348; F-347 keeps a pointer to F-348 for the root task. Claim 7 removed: F-341's sentence word for word. Decision looked for: how walk converts a folded constant; F-341 states it. No live file cites F-347 for it.
- Meaning: unchanged.

## F-349

- All claims stay; the stale line numbers became `bestMatchWithCoercion` and `mostSpecificThroughOthers` (settlement 11).
- Meaning: unchanged.

## F-366

- Claims 1 to 6, 8 to 18 stay. 3: the worker's choice marked by its report section ("10. Decisions" 1); "the curator reviewed that choice as landed without wording a decision of his own" keeps the record's reading (settlement 8). 5: "until the switch-over" became "under the compiler's prelude". 16: the stale line numbers cut, the methods named, with `resolved`.
- Claim 7 stays here until the chunk integers lands, then F-280: "`Equality[\T\]` declares `opr =/=(self, other:T)` as the negation of the type's `=` (`Library/FortressLibrary.fss`), which a type that extends `Equality` reaches before the `=/=` over `Any`." F-280 already states it. Its line numbers `:102` and `:98` are cut.
- Comes in from F-73: "this builds P-173's rule for a tied integer numeral", after claim 10 (see F-342).
- Meaning: unchanged.

## F-380

- Opening: "a `try` without a `finally` clause" became "a `try`"; the limit stays in the body with R-1156.
- Meaning: unchanged.

## F-397

- Opening: claim 1 without its example, which opens the body. Line numbers cut for the methods. Claim 6: marked with the report's "Decisions" 6; "not a decision of the curator" cut.
- Meaning: unchanged.

## F-402

- Opening: claim 1 without "as the constant chapter says", which is now evidence in the body, with the current section in place of the frozen copy's lines. Claim 5: the handles became the choice's pointer, `coordinator/CLIMB-BATCH-29.md`, point 2. Claim 6 removed as history (the map's cut).
- Meaning: unchanged.

## F-407

- Claim 4 rewritten: "The checker types each number `ZZ`. At a call to a declaration whose parameter is a `ZZ`, the number stays a `ZZ`; where its place fixes a bounded number type, ... the checker converts it ...". All other claims stay.
- Meaning: unchanged.

## F-272

- Claim 6: R-394 (fixed) cut; its test named as the gated evidence (a `.fss` in `tests/` is gated with no `.test`; settlement 9). Claim 7: the line numbers became the section.
- Meaning: unchanged.

## F-345

- Opening: the marks moved to a body sentence, "The static numerals are P-174's and P-176's, and the string literals P-171's." Line numbers replaced by the sections ("Literals"; "Types of Static Expressions"; the numbers chapter's file). Claim 8: "Test:" became "Evidence: one measurement at the rung, not a gated test", with the report's section "The build" (settlement 10).
- Meaning: unchanged.

## Rows

- R-327: "(F-118)" cut. Nothing else changed; its question is under F-118.
