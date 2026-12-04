<!-- The assessment of the re-sort's chunk "numerals" (27 entries of FACTS), night of 2026-12-04: the settlement of each item that plan.md, remains.md, the map's section 8 and the checks of 2026-11-24 raise for the chunk's entries, each failing check with its quoted passage, and each place where the map and resort.md's rules differ; by tools/record-clarity/assess.md in re-sort mode (resort.md, "The assessor's part"). Read at HEAD 6a2e54fbd; nothing run, no transcript searched. -->

# Assessment: chunk numerals

Mode: re-sort (`plan.md` present). Entries read at HEAD `6a2e54fbd`, each with its row citations, the cited code, tests and report sections, by bounded reads only.

Checks: S scope, PM present meaning, E evidence, C comprehension, O ownership, K consistency; and the re-sort's shape rules on the opening (OP), line numbers (LN) and restated rows (RR). A check that passes has no line.

Totals, 27 of 27: keep 2 (F-120, F-420); reword 13; reorganize 11; investigate 1 (F-57). To rewrite: 25, every entry but F-120 and F-420.

| Entry | Disposition | Why, in short |
|---|---|---|
| F-348 | reword | line numbers; history clause; its two unchecked clauses hold by reading |
| F-57 | investigate | claims 2 and 5 measured on an earlier library; claim 1 false today |
| F-74 | reorganize | merge into F-341; claim 4 is F-140's, claim 3 is F-344's |
| F-79 | reorganize | split (claim 4 to F-342); line numbers; "the count stage's 0" |
| F-342 | reorganize | split (claim 6 kept for F-67); takes F-57, F-79 claim 4; opening of three claims; a line number |
| F-118 | reorganize | split; claim 7 is F-313's, not F-123's; claim 3 is a limit, not a row |
| F-120 | keep | every check passes |
| F-122 | reword | line numbers |
| F-123 | reorganize | takes F-328's claims 3 and 4; restates R-321; status word |
| F-259 | reorganize | split; opening unreadable and holds a pointer; claims 4 to 6 belong with `||` (F-276) |
| F-262 | reword | line numbers; example in the opening |
| F-304 | reorganize | merge into F-340 |
| F-329 | reword | a line number |
| F-339 | reword | scope: the fold's size limits left out |
| F-340 | reorganize | takes F-304; opening of two claims with a pointer; repeats F-347 |
| F-341 | reorganize | takes F-74 |
| F-343 | reword | opening of two claims; the choice's pointer; claim 4 settled as a limit |
| F-347 | reorganize | claim 6 is F-348's subject, claim 7 F-341's; opening carries a limit |
| F-349 | reword | stale line numbers |
| F-366 | reorganize | split (claim 7 kept for F-280); stale line numbers; plan words |
| F-380 | reword | the opening carries a limit |
| F-397 | reword | line numbers; example in the opening; choice without pointer |
| F-402 | reword | a line number; batch handles; history |
| F-407 | reword | comprehension of the checker's sentence |
| F-420 | keep | every check passes |
| F-272 | reword | line numbers; a closed row cited |
| F-345 | reword | marks in the opening; line numbers; evidence kind |

## The open items of the chunk, settled

From `plan.md`'s "Points of the map's section 8", `remains.md` and the checks of 2026-11-24 (`stale-claims.md`; only F-348 and F-57 have findings there).

1. **F-348, claims 5 and 6** (stale-claims: "the two clauses on top-level initializers and unnamed imports were not re-checked"). Both hold, by reading. Claim 5: each top-level variable is a singleton inner class whose own `<clinit>` computes the value (`CodeGen.generateVarDeclInnerClass`; the component's `<clinit>` comment: "all top-level fields and singleton objects are singleton inner classes, this does nothing for these"), so the JVM runs the initializer when that class is first used. Claim 6: `InstantiatingClassloader.componentClasses` lists the program's class and then only the components that a `CONSTANT_Class` entry of a class in each jar names; `FortressExecutable.initializeInRootTask` initializes exactly that list in one `BaseTask` on `new FortressTaskRunnerGroup(1)`. Claim 3 too: `MainWrapper.main` sets `cachedArgs` before `initializeInRootTask`.
2. **F-57, claim 5** (`x + 1` under `T extends Integral[\T\]`) and **claim 2** (only `x.zero`, `x.one` and the witness `typecase` give a `T`): not settled. Since the measurement (`evidence-B.md`, on an earlier library), the one library gives `AnyIntegral`, which `Integral[\I\]` extends, a coercion from `NaturalNumeral` (`Library/FortressLibrary.fsi`, `trait AnyIntegral`). That coercion yields an `AnyIntegral`, not a `T`, so the claim may still hold, but no test and no row holds it on today's library (`ledger-find`; the only generic `Integral` test, `tests/InferCoercionRungK.fss`, has no numeral). The question for investigate is under F-57.
3. **F-74, its R-962** (map section 8: CONTESTED, which F-74 does not say; whether its content belongs to F-341). R-962 is CONTESTED now. F-140 already holds F-74's claim 4 whole, with "(R-962, contested)" and walk's `ZZ64` reading; F-344 and F-379 hold claim 3; F-341 holds claims 1 and 2. So nothing of F-74 needs F-341 but a pointer and the decision it builds, P-173 (see F-74).
4. **F-118, claim 3** ("which numerals do is not measured"; the map sends it to a new row). Not a defect: the code handles the case (`CodeGen.forIntLiteralExpr`'s fallback), and neither the specification nor the team's design asks which numerals reach it. It is a limit, "what is not tested", which stays in the entry (resort.md, "Defects and ledger rows": a limit where neither asks). No new row.
5. **F-259, claims 1 and 2** (no other entry or skill sentence holds them; the cited section of `revival-changes.md` is missing). Both hold by reading `PreDisambiguationDesugaringVisitor` (its class comment, `namesOnlyAnyOrIndex`, `isLibraryIndex`, and `forTraitDecl`, which leaves `Any`, `Object` and the library's `Index` as written). F-259 is their only home. The skill's `references/sources.md:740` and `:749` cite a section "An object or trait declared `extends Any`" of `revival-changes.md` that does not exist (grep finds none): for the writer's `concepts.md`, "For the skill writer".
6. **F-262, claim 1** ("known by reading or by the distance stage only"). The entry already says so: "That no overload can tell the two exponents apart is by reading." The sign's absence is read in the code (`Misc.scala`'s `SIntLiteralExpr` case types a numeral by `Types.numeralType` of `NumeralNumbers.of`; the fold's `^` case in `IntegerLiteralFoldingVisitor` returns no fold for an integer base at a negative exponent). Settled: keep "by reading".
7. **F-343, claims 4 and 5** (`'a' || 'b'`: no row, and a worker chose to leave it). Not a defect: a limit with the worker's choice. The specification's sentence, "One may concatenate mixed string and character literals, producing a string literal" (`Specification/basic/expressions/constant.tex`, "Constant Expressions"), does not say whether two character literals are "mixed"; the rung put that question to the curator (`rung-string-literals/REPORT.md`, section 17), and the review-queue triage closed item 464 as not consequential (`review-queue.md:914`: "the library as the team wrote it declares no `||` on two characters, both paths refuse it alike, and it can be undone"). The team's library declares `||` on `String` with a `Char` (`FortressLibrary.fsi`, `abstract opr ||(self, c:Char)`) and none on two characters. The choice's source: `rung-string-literals/REPORT.md`, section 11, decision 4. No new row.
8. **F-366, claim 3** (whether the curator's "Good. Makes sense." makes the subtyping order a decision). It does not, by the record: `FACTS-history.md:7817` (2026-11-16 07:45Z) records his words to the landing report's point 2 and the coordinator's reading, "his review of a choice that the batch landed, not a decision that he stated, so POSITIONS takes nothing of it and P-46 is unchanged", and P-46 today does not word the order. The entry's present wording stands: a worker's choice that the curator reviewed.
9. **F-272, claim 6** (no `.test` beside `tests/CoercionMostSpecificRungC.fss`). None is needed: "Every `.fss` file there is gated, with no `.test` file needed" (`fortress-repo/references/tests-writing.md`, "Where a test goes, and how it passes"). The test is gated.
10. **F-345, claim 8** (the specification's build and its warnings not run again). The report holds the measurement: "BUILD SUCCESSFUL" twice, `EXIT=0`, warnings `0`, with its grep and its commands (`rung-static-numerals-spec/REPORT.md`, "The build" and the commands above it). It is one measurement at the rung, not a gated test; the entry's "Test:" label says otherwise (see F-345).
11. **The behavioural claims of F-349, F-366, F-402, F-407 and F-272** (never read against the tree). Read now, by bounded reads:
    - F-349: walk's choice is `OverloadedFunction.bestMatchWithCoercion`, which falls to `mostSpecificThroughOthers` before "Ambiguous coercion". Holds. Its cited lines `:2545` and `:2608-2628` no longer point there (`:2548` is `bestMatchForNumerals`).
    - F-366: `numeralAttempt` (`Functionals.scala:1062`), `numeralTie` (`:1131`), the `resolved` line (`:1224`), `bestMatchForNumerals` (`OverloadedFunction.java:2548`) and `belowByNumerals` (`:2597`) exist; the cited `:980-1021`, `:1066`, `:1143` and `:2422-2525` are stale. `numeralTie`'s comment matches claim 10: "whether the tied candidates differ only where the argument is a numeral or elsewhere too". R-528, R-1059, R-1016 and R-1017 are NEGATIVE-VERIFIED and agree.
    - F-402: `IntegerLiteralFoldingVisitor` folds `CONCAT = canon("||")` through `concatenated`. Holds.
    - F-407: `Numerals.number` binds a coercion's number as a static number whose plain value is an `FBigNum`, "where nothing fixes a type it is an exact integer, a ZZ". Holds. `CoercionOracle.numberRefusals` and `FZZ.numberAsZZ32`/`numberAsRR64`, which R-1131 names, exist; R-1131 and R-1132 agree with claims 7 and 8.
    - F-272: the definitions of "rejects" and "no less specific" match `conversions-coercions.tex`, "Coercion Resolution"; the example's two `excludes` clauses are there. Holds.
12. **`remains.md`, section 1** (what goes with each part that moves). F-118 claim 7: its test `UnsignedPrintingCompiled` is already F-313's. F-259 claims 4 to 6: `tests/ConcatAnyOnLeftWalk.fss` serves claim 6 and goes with it; the report pointer (`rung-string-conversion/REPORT.md`, section 1) is copied. F-366 claim 7: F-280 already has its own tests and report; nothing travels but the claim.
13. **`remains.md`, section 2** (bare verdicts). Bare already: F-123's R-363/R-1206, F-340's and F-347's R-957, F-342's R-963, F-366's R-528, R-1059, R-1016, R-1017, F-380's R-353 and R-1156, F-407's R-1131 and R-1132, F-420's R-912 and R-931. Not bare: F-74's R-962 sentence (the row's case, whole) and F-123's R-321 clause (the row's message and its contrast with the one library).
14. **Coverage of the giver F-73's claim 5** (plan head: to F-342). F-366's claim 10 holds the tie rule in the scope the code has today (item 11); F-73's sentence, "When the tied declarations differ only at positions where the call passes a numeral", is narrower than the code. See "Where the map and the rules differ", 4.
15. **R-327**, the one ledger row that names an entry of the chunk (F-118). Its notes say the compiled `verifyChoose(3037000500+j, 2)` "stops with `Not in range for ZZ32`" and were "not run on this file"; they predate P-173's static refusal (F-342) and F-366's tie rule, under which `3037000500 + j` for `j: ZZ32` may now resolve at `ZZ64` or be refused statically. No bounded read settles it: the writer keeps the sentence, cuts "(F-118)" and writes the question in `proposals.md`.

## Where the map and the rules differ

1. **F-74, claim 4 → F-341** (map). A size read as a value is not F-341's subject (walk: a numeral's type at its place), and F-341's opening would not lead a reader who searches for it there. F-140 (chunk sizes) already holds it whole, with R-962 marked contested. By "What stays, and what is removed", it is a restatement of F-140: removed from F-74, not moved. The pointers to F-74 for R-962 (`sources.md:1193`, "R-962 (F-74, F-140)") go to F-140 in `repoint.md`.
2. **F-74, claim 3 → F-341** (map). F-344 holds it ("so `Cell(3)` is a `Cell[\ZZ32\]` and `<|1, 2, 3|>` an `ArrayList[\ZZ32\]`") and F-379 the run-time objects. F-341 takes at most a pointer to F-344 for what walk infers from a numeral argument.
3. **F-118, claim 7 → F-123** (map). F-313 (chunk integers) owns unsigned printing ("The compiled path prints an `NN32` or `NN64` unsigned", with `UnsignedPrintingCompiled`), and F-118 already points to it. The claim is a restatement: removed from F-118, its "(F-313)" pointer enough; F-123 takes nothing.
4. **F-73, claim 5 → F-342** (plan head). Its subject is a numeral at a call, F-366's (group O33), and F-366's claim 10 holds it in its present, wider scope. Copied into F-342 in F-73's words, it would make F-342 disagree with F-366 and with `numeralTie`. Its home by the rules is F-366: F-342 takes at most a pointer to F-366 for a tie, and F-366's claim 10 may take "It builds P-173's rule for a tied integer numeral". F-73's own sentence is narrower than the code: a line for chunk inference.
5. **F-259, claims 4 to 6 → F-123** (map). They say what `||` does with a non-string operand: `opr ||(a:Any, b:String)` and `opr ||(a:String, b:Any)` convert it by a cast to `Object` and its `asString`, so a function or a tuple of seven or more raises `CastError`. A reader who searches for this looks for `||` and concatenation; F-123's opening ("a value's printed form and type name") could cover it only by naming concatenation, a second claim. F-276 (chunk arrays), whose opening names `||`'s families at `(Any, String)` and `(String, Any)`, is the owner. So by the rules: kept in F-259 until the chunk arrays lands, then F-276; else a new entry if chunk arrays does not take it.
6. **F-57, claims 2 and 5 → F-342** (map). They are unresolved (investigate), so the writer keeps them as they stand. Claim 2's subject, numerals in code generic over a number type and the witness `typecase` (P-78, F-59), is not F-342's: F-342's opening would not lead a reader who asks how generic code gets a `T`-typed one. Until the question is settled, F-57 stays as a reduced line holding claims 2 and 5 with their evidence, not merged; claims 1, 3, 4 and 6 leave it (see F-57).
7. **F-118, claim 3 → a new row** (map section 8). A limit, not a defect (settlement 4): no row.
8. **F-343, claim 4 → a new row** (map section 8). A limit with a worker's choice (settlement 7): no row.
9. **F-347, claim 7 stays** (map). "Under walk a folded constant at a library type converts from its exact value" is F-341's claim 3 word for word and does not limit F-347's claim about compiled places: removed as a restatement of F-341.
10. **F-347, claim 6 stays** (map). It states when a numeral coercion forks a task in the root task, which is F-348's subject (its claim 4: "the tasks that its coercion forks run in place one after another"). Its trigger, two calls of the program's own functions in one operator or argument list, goes to F-348's claim 4; F-347 keeps a pointer at most.
11. **F-259, claim 7 stays as evidence** (map). "the distance's three `String` sites are gone: 34 to 31, the count 30 to 28" gives a count's earlier values, which the removal test cuts; "The team test `extendAny` prints `Infinity`" is evidence only if the entry says what it shows. Cut the counts; keep the team test only with its meaning.
12. **F-348, claim 7 stays** (map) as a measurement: it may stay, but bounded to its one measurement, with its review section, and without the history of claim 8.

## The entries

### F-348: reword
- LN, fail: "`runtimeSystem/MainWrapper.java:30-46`, `:92-95`, `runtimeSystem/FortressExecutable.java:113-141`, `runtimeSystem/InstantiatingClassloader.java:185-248`". Name `MainWrapper.initializeInRootTask`, `FortressExecutable.initializeInRootTask`, `InstantiatingClassloader.componentClasses`.
- PM, fail: "on rung N's code, which landed as `f36a651243`" (claim 8, history; the map cuts it).
- Settled: claims 3, 5 and 6 hold by reading (item 1). Claim 7 stays as one measurement (difference 12). It takes the trigger of F-347's claim 6 (difference 10).

### F-57: investigate
- The narrow question: on today's one library, does the compiled checker refuse `x + 1` for `x: T` in a function generic over `T extends Integral[\T\]`, and does walk run it; and do `cast[\T\]`, `asif` and `widen` give a `T` on both paths? One generic function, run under walk and compiled against the one library, settles both; if `x + 1` is refused, the specification's coercion chapter and P-78 decide whether it is a defect (a row) or a limit.
- E, unresolved: "measured on an earlier library (F-79); `x.zero` by reading, not measured". Claims 2 and 5 rest on `evidence-B.md` of an earlier library; `AnyIntegral` has since gained a coercion from `NaturalNumeral` (item 2).
- K, fail: "A numeral's type depends on the path and on the library in scope". Under both libraries the checker types a numeral by `NaturalNumeral` or `RadixPointNumeral` (`Types.java`, `useCompilerLibraries` and `useFortressLibraries` name both; F-79, F-262), so the library no longer changes it. Claim 1 is removed as false and as a summary of F-341 and F-342.
- OP, fail: two claims joined, "..., and in generic code only the getters `x.zero` and `x.one` and the witness `typecase` give a `T` on both paths."
- O, fail: claims 3, 4 and 6 restate F-79, F-341 and F-342 ("The checker types a numeral by its own numeral type ... (F-342)"; "walk converts it (F-341)"; "The checker refuses a numeral outside a bounded number type's range ... (F-342, F-341)"): removed, each held by its owner.
- The writer keeps claims 2 and 5 as they stand (difference 6).

### F-74: reorganize
- Merge into F-341 as the map says, with differences 1 and 2: claims 1 and 2 are F-341's claims 1 and 2; claim 3 is F-344's; claim 4 is F-140's; claim 5 is history.
- K, fail: "A size used as a value is a `ZZ32` up to 2^31-1 and a `ZZ64` above, where P-173 makes it a `ZZ32` (F-140; R-962)". R-962 is CONTESTED; the entry does not say so (F-140 does).
- RR, fail: the same sentence states R-962's case and walk's reading, which the row and F-140 hold.
- OP, fail: "(P-173)" and the example "a `ZZ32` if it fits 32 bits, a `ZZ64` if it fits 64 bits, a `ZZ` above that". Moot on the merge.
- F-341 must keep the decision that F-74 names and F-341 lacks: it builds P-173 under walk.

### F-79: reorganize
- Split: claim 4 ("The compiled checker's `Types.INT_LITERAL` and `FLOAT_LITERAL` name these two types under both libraries") to F-342. Holds: `Types.java`, `useCompilerLibraries` and `useFortressLibraries`.
- LN, fail: "`Library/FortressLibrary.fsi:458-466`", "`compiler/Types.java:85-95`".
- C, fail: "and the count stage's 0". The reader cannot tell what is counted. It is the checker count's `#total 0` at the rung (`rung-static-numerals/REPORT.md`, section 9), a value that each landing replaces: cut, or name it as the checker count of that rung.
- OP, fail: the opening holds the second claim and its detail: "traits whose static parameters are the four numbers, below `Numeral`, a sibling of the number types under `Number`, and each number type converts from them by a coercion generic over the four numbers."
- Read: "The five integer types" agrees with `AnyIntegral comprises { ZZ, ZZ64, ZZ32, NN64, NN32 }`.

### F-342: reorganize
- Split: claim 6 ("A `nat` or `int` parameter read as a value is a `ZZ32`") stays in F-342 until the chunk sizes lands, then F-67, with claims 10 and 11 copied (plan head). Takes F-79's claim 4 and nothing of F-57 but what its investigation settles (difference 6); F-73's claim 5 at most as a pointer to F-366 (difference 4).
- OP, fail: three claims, "converts a numeral where nothing fixes a type into its default, refuses one out of range, and refuses a numeral type written other than as a parameter's type."
- LN, fail: "(`tests/expTest.fss:22`)".
- C, fail: "P-174's four numbers save at a call and across components (F-407)". "save" reads as a verb; it means "except at a call and across components", the exceptions R-1132 and R-1131 that F-407 holds.

### F-118: reorganize
- Split: claim 7 ("The compiled path prints an `NN32` or `NN64` value above its type's signed half unsigned") is F-313's (difference 3).
- OP, fail: two claims, "A numeral's value reaches the compiled code intact, and the compiled path prints a large `NN32` or `NN64` value unsigned."
- Settled: claim 3 stays as a limit, not a row (settlement 4). `Functionals.defaultNumeral` and `CodeGen.forIntLiteralExpr` exist.
- R-327 cites F-118: the writer rewrites it without "(F-118)" (settlement 15).

### F-120: keep
- Every check passes. Its opening is one claim; its route ("the checker asks the declaring api whether the name is mutable") serves a worker; both tests exist; the report section "What the rung landed" holds the methods. No line number, no row, nothing comes or leaves.

### F-122: reword
- LN, fail: "`RR32.java:326` and `simpleDoubleArith.java:148-150`". Name the methods (the `RR32` rounding and `simpleDoubleArith`'s helper that walk's `RR64` binds).

### F-123: reorganize
- Takes F-328's claims 3 and 4 (plan head); claim 3 is already in its R-321 clause; claim 4 (walk's ilk names each type by its own name, also inside static arguments, tuples and arrows) is new, without F-328's line numbers. Takes neither F-118's claim 7 (difference 3) nor F-259's claims 4 to 6 (difference 5).
- RR, fail: "through the prelude's `Object`, an object that declares or inherits a zero-argument Fortress member named `toString` overflows the stack when it is printed (R-321), though not through the one library's `Object`, whose `asString` is `self.ilkName`". R-321 holds all of it; a bare verdict stays.
- PM, fail: "Open on the compiled path:" is a status word.
- The opening must name what the incoming claims share with it (a value's printed form and type name on both paths); claims 5 and 6 (`Cell[\String\]`, `Cell[\ZZ32\]`) stay as the map says, as printed type names.

### F-259: reorganize
- Split as the map says, with difference 5 for claims 4 to 6, and difference 11 for claim 7.
- OP and C, fail: "but the library's `Index` (F-278), and such an object expression under walk, and `String`'s two top-level `||` over `Any` convert by the library's own way". It holds a pointer, three exceptions and a second subject, and "convert by the library's own way" says nothing a reader can act on.
- S, fail: the same passage reads as if an object expression under walk were an exception. The report says the opposite: "On both paths, an object, a trait, an object of such a trait and an object expression declared `extends Any` ... are `Object`s ... Compiled: `ExtendsAnyIsObject`, without the object expression, which is a code-generator wall" (`rung-string-conversion/REPORT.md`, section 6). The writer states: an object expression is an `Object` under walk, and the compiled path cannot compile one; the library's `Index` is left as written.
- PM, fail: "(top-level since F-276)" and "the distance's three `String` sites are gone: 34 to 31, the count 30 to 28" (history and a count's earlier values).
- E: cite section 6 of the report, which holds claims 1 to 3, beside sections 1, 4 and 5.

### F-262: reword
- LN, fail: "`Specification/basic/lexical-structure.tex:1053-1080`", "`scala_src/typechecker/impls/Misc.scala:469-472`", "`compiler/desugarer/IntegerLiteralFoldingVisitor.java:315-325`". Name the section ("Numerals"), the `SIntLiteralExpr` case, and the fold's `^` case.
- OP, fail: an example and a consequence, "so no overload on a numeral exponent's type can tell a positive exponent from a negative one, as in `x^16` and `x^(-16)`."
- Settled: claim 1 by reading, as the entry says (settlement 6).

### F-304: reorganize
- Merge into F-340 as the map says. Claim 1's walk half and claim 3 are F-79's ("`RR64` and `RR32` from both by one rounding through `simpleDoubleArith.numeralToDouble` and `numeralToFloat`"): a pointer to F-79 in F-340, not a copy. Claim 4 (the specification's "at most one floating-point rounding error", `literals.tex`, "Literals") goes with it as evidence of the design; claim 6, `rung-natives-float/REPORT.md`, "Defects, each with its home", is copied. Claim 5's test is already F-340's.

### F-329: reword
- LN, fail: "(`parser/Literal.rats:467-473`)". Name the rule, `UnicodeHexChar` (read: it is at those lines, and reads four to six digits in either case).
- Outside the chunk: P-163 cites the same rule as `Literal.rats:460-466`, which now holds `SupplementaryCharacter` and `UnicodeCharLiteralContent`; a line for the POSITIONS pass, not written here.

### F-339: reword
- S, fail: "`^` by an integer numeral up to 4096" and "`CHOOSE` ... over integers" claim more than the code folds. `IntegerLiteralFoldingVisitor` folds a power only where the exponent's magnitude times the base's bits is at most 65536, `CHOOSE` only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits, and `p.0 / d` only where both are exact doubles (`rung-literal-fold/REPORT.md`, decision 4, "Limits on what folds"); an integer base at a negative exponent is left (F-262). The writer adds the limits by a pointer to that decision and to F-262.

### F-340: reorganize
- Takes F-304 (merge).
- OP, fail: a pointer and a second claim, "and a numeral as written there is its type's own coercion folded (F-347)."
- O, fail: claims 5 and 6 restate F-347's claims 1 and 5: "A place whose value is no JVM constant is a static field `numeral$coercion$N` ..." beside F-347's "else a static final filled once"; and R-957 in both ("A place whose type names a type parameter is not hoisted (R-957)"). One entry states each, the other points to it. The two agree with the code (`CodeGen`, `numeral$coercion$` and `numeral$init$`).

### F-341: reorganize
- Takes F-74 (merge), per differences 1 and 2: a pointer to F-344 for a numeral argument where walk infers a static argument, and "It builds P-173" under walk.
- Nothing else fails: no line number, its opening is its main claim, and its claims agree with F-342, F-366 and F-407.

### F-343: reword
- OP, fail: two claims joined, "Two string literals of one text are one object on both paths, and a concatenation by `||` of string and character literals is one string literal before the checker." The map judged them one subject; the opening states what they share, or the main claim.
- C, fail: "a worker left it so (climb batch 29's rung S, its decision 4)". Mark the choice by its source: `rung-string-literals/REPORT.md`, section 11, decision 4.
- Settled: claim 4 is a limit with the worker's choice, not a defect (settlement 7). The refusal's message, "(walk: 'Failed to find any matching overload')", may stay as the limit's words, since no row holds it.

### F-347: reorganize
- Claim 6's trigger to F-348 (difference 10); claim 7 removed as F-341's (difference 9); R-957 and the static final shared with F-340 (see F-340).
- OP, fail: a limit and mechanism in the opening, "whose type names no type parameter" (R-957's case) and "else a static final filled once by the coercion's method of the four numbers as `ZZ` values".

### F-349: reword
- E and LN, fail: "Source: `interpreter/evaluator/values/OverloadedFunction.java:2545`, `:2608-2628`." The lines no longer point at the choice (settlement 11); name `bestMatchWithCoercion` and `mostSpecificThroughOthers`.
- Claim 5 (the numeral rule runs first, F-366) is a condition of the claim and stays as a pointer.

### F-366: reorganize
- Split: claim 7 stays in F-366 until the chunk integers lands, then F-280 (plan head). May take "It builds P-173's rule for a tied integer numeral" from F-73 (difference 4).
- E and LN, fail: "`scala_src/typechecker/impls/Functionals.scala:980-1021`, `:1066`, `:1143`; ... `OverloadedFunction.java:2422-2525`" and "`Library/FortressLibrary.fss:102`", "(`:98`)". The first four are stale (settlement 11); name the methods only.
- PM, fail: "on the compiled path until the switch-over the checker refuses". "until the switch-over" is a plan word; the condition is the compiler's prelude.
- Settled: claim 3 is a worker's choice reviewed by the curator, not a decision (settlement 8). It is marked by a few words and its pointer.

### F-380: reword
- OP, fail: a limit in the opening, "a `try` without a `finally` clause". The excluded case is R-1156's; the opening names the places without it, and the body keeps the limit.

### F-397: reword
- LN, fail: "(`nodes_util/ExprFactory.java:1640-1641`)", "(`nodes_util/NumeralNumbers.java:71-100`)". The methods `ExprFactory.makeFloatLiteralExpr` and `NumeralNumbers.of` stay.
- OP, fail: an example, "`00.5` is `RadixPointNumeral[\3, 1, 10, 5\]`."
- C, fail: "This rule for folded constants is a worker's choice, not a decision of the curator" has no pointer; add the report section that holds the choice.

### F-402: reword
- LN, fail: "`Specification-1.0-frozen/basic/expressions/constant.tex:80-82`". Name the section; the current specification holds the sentence too (`constant.tex`, "One may also concatenate two natural numerals").
- C, fail: "a planner's default that rung F built (climb batch 29's fork F4, with rung T's text, fork T2)". Batch handles; mark the choice by its pointer, `coordinator/CLIMB-BATCH-29.md`, point 2.
- PM, fail: "the way not taken drops it, so that `deadc_16 || 0de_16` finds no `||`, as on the base under walk" (history; the map cuts it).
- OP, fail: "as the constant chapter says" is evidence, which the opening does not carry.

### F-407: reword
- C, fail: "The checker types it `ZZ`, keeps it so at a call that a declaration takes so". The reader cannot restate "keeps it so at a call that a declaration takes so": it means that at a call to a declaration whose parameter is a `ZZ`, the number stays a `ZZ`.
- Settled: claims 3, 7 and 8 read against the tree and the rows (settlement 11).

### F-420: keep
- Every check passes: one claim in its opening, bare verdicts with R-912 and R-931 (both NEGATIVE-VERIFIED), the tests and the report section exist, no line number, nothing comes or leaves. "still" and "as before" do not hide the present property.

### F-272: reword
- LN, fail: "`Specification/basic/conversions-coercions.tex:558-574` (the definitions) and `:641` onward (the example)". Name the section, "Coercion Resolution".
- E, fail: "R-394, fixed, names `tests/CoercionMostSpecificRungC.fss`". A closed row is cut unless it is the evidence; the test is, and it is gated as a `.fss` in `tests/` (settlement 9). Cite the test, not the row.

### F-345: reword
- OP, fail: marks in the opening, "the static numerals (P-174, P-176) and P-171's string literals".
- LN, fail: "`literals.tex:98-302`", "`constant.tex:80-126`", "`basic-lib/numbers.tex:47-71`". Name the sections.
- E, fail: "Test: the specification's build (`ant genSource`, `ant tex`), 0 warnings by the skill's grep". It is one measurement at the rung (settlement 10), not a test that gates anything; say so.
