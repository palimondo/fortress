<!-- The check of the re-sort chunk "numerals" (25 FACTS entries), 2026-12-04: each rewritten entry against FACTS at HEAD 54cd5a759 (FACTS unchanged since the assessment's 6a2e54fbd), plan.md, assessment.md and the code, tests and report sections it cites; the cold reader's answers against the source meaning; coverage, rule and what the text adds, by resort.md, "The checker's part". Nothing run; bounded reads only. -->

# Check: chunk numerals

Read: `proposals.md`, `clean.txt` (identical to the entry lines of `proposals.apply`), `proposals.rewrite`, `repoint.md`, `concepts.md`, `cold-read.md`, `assessment.md`, `plan.md`, the base entries by `facts-extract.sh`, and the sources named below. The cold reader could not print POSITIONS or the ledger; where a confusion comes only from that, it is noted and not counted.

## Summary by entry

| Entry | Verdict |
|---|---|
| F-348 | wording (forked tasks lose "in the root task"; "is not initialized so"; "five runs twice"); concept (root task, defined in the entry) |
| F-57 | wording ("give a `T`", "Both claims"); concept (witness `typecase`; cyclic-hierarchy refusal) |
| F-74 | pass (merge; every claim placed) |
| F-79 | wording ("no `=` pair"); concept (the four numbers) |
| F-342 | wording (range sentence and R-980; "Where no place's type has a coercion"; "One of"; the "Source:" sentence's scope) |
| F-118 | pass |
| F-122 | pass |
| F-123 | wording (opening broader than the evidence, and two claims: fidelity and rule); concept (ilk) |
| F-259 | rule ("this conversion" dangles once the receiver's cut lands); wording (the `||` sentences, for chunk arrays) |
| F-262 | coverage ("up to 4096" lost, see F-339); wording ("Walk's numeral is its default, a `ZZ32` value") |
| F-304 | wording, in F-340 (claim 1 narrowed to "a float constant") |
| F-329 | uncertain fidelity, settled by the code (printable ASCII is the character alone); wording ("the five escapes", "the code alone") |
| F-339 | uncertain fidelity, settled by the code, and coverage (the 4096 exponent cap is real and now stated nowhere); wording (`|_|`) |
| F-340 | wording (one rounding for a numeral as written, from F-304); concept (folded constant against numeral as written) |
| F-341 | wording ("a store keeps its default alone"; the dispatch clause); rule (minor: "It builds" placed second) |
| F-343 | rule (the opening holds a second claim, the fold) |
| F-347 | wording ("Every numeral's place") |
| F-349 | wording ("runs the first", settled by the skeptic's probe) |
| F-366 | wording (fidelity: "let it stand" dropped; the added "for a tied integer numeral" narrower than the claim it labels); wording (the opening's "leaves ... for"; "only by coercion") |
| F-380 | pass (the reader's conflict is the skill's: R-1074, R-1075, R-1043 are FIXED) |
| F-397 | wording ("read as before") |
| F-402 | wording ("the binary chapter"); concept (a planner's default, a worker's choice) |
| F-407 | wording (fidelity: the checker's at-a-call sentence changed meaning) |
| F-272 | wording (minor: "declares" is the revival's revision) |
| F-345 | rule (the pointer "The build" names no section); wording ("no conversion into `RR64`", "the binary chapter", "any other static expression") |

Files: `repoint.md` misses one repoint (`key.md:198`, rule); `concepts.md` lacks four skill sentences that the cold reader found false, and names "the area part on numbers", which does not exist.

## The entries

### F-348 (1444 to 1523 characters)

**Fidelity.** Claims 1 to 7 and 9 stand; claim 8 (the commit) is removed, and the report pointer keeps it (`rung-numeral-leftovers/REPORT.md`), so a worker who compares a compiled start time across that commit still finds it: no coverage failure. The method names hold (`MainWrapper.main` sets the arguments, then calls `initializeInRootTask`: report section 1, item 2). The incoming trigger from F-347 claim 6 drops its condition. F-347 at the base: "spawns a task, which runs in place inside the root task that initializes the component's class (F-348)"; the specification's sentence (report section 8, `changes.tex:5259-5264`): "the tasks that a coercion spawns there run one after another". The new sentence, "A coercion whose body puts two calls of the program's own functions in one operator or one argument list, as `small(n) - small(m)` does, forks a task, and such tasks run in place, one after another", reads on its own as true of every such coercion, also one run at each evaluation of a place whose type names a type parameter (R-957, F-347). Class: wording. Proposed: "..., forks a task; in the root task such tasks run in place, one after another."

**Comprehension.** The reader inferred "root task" correctly, read "is not initialized so" as leaving open what happens instead, and could not parse "five runs twice each".
- root task: a concept the reader lacked, which belongs to this entry alone (F-347 points here). Define it in the entry, from the report's section 1, item 2: "in a root task, one task that initializes every class in turn, on a pool of one thread made for it and shut down after".
- "A component that is imported and whose declarations no class names is not initialized so." Wording, from the report's point 4 ("is not found, and its class is not initialized"): "... is not found, and its class is not initialized."
- "five runs twice each". Wording, from `rung-numeral-leftovers/SKEPTIC.md` (the timings line): "two series of five runs on each code".

### F-57 (1466 to 736 characters)

**Fidelity.** Claim 1 is removed as false and the fix holds: `compiler/Types.java` names `NaturalNumeral` and `RadixPointNumeral` under `useCompilerLibraries` and `useFortressLibraries` alike. Claims 3, 4 and 6 are held by F-342, F-341 and F-123 (walk's printed names, from F-328). Claims 2 and 5 are kept as they stood. The added "before the one library's numeral types (F-79)" holds by the dates: `evidence-B.md` and `distance-triage.md` were added on 2026-09-27, the numeral types (`rung-numeral-types`, `rung-static-numerals`) on 2026-11-09. Pass.

**Comprehension.**
- "give a `T`": the reader could not tell from what. Source: `evidence-B.md` section 6.2, "The library's devices for a number of type T in generic code". Wording: "In code generic over a number type `T`, only the getters `x.zero` and `x.one` and the witness `typecase` give a number of type `T` on both paths."
- "Both claims were measured": which two. Wording: "The opening and the refusal of `x + 1` were measured on an earlier library ...".
- the witness `typecase`: a concept the reader lacked (P-78 alone defines it). `concepts.md` lists it for the library part: agreed.
- "refused as a cyclic hierarchy": a concept the reader lacked; F-47 holds the refusal. Wording: "(F-47)" after the clause.
- `proposals.md` calls the open point a "Question for the curator"; it is settled by one program run on both paths, a worker's probe, and only a defect-or-limit verdict after it may need him. A note for the judge, not an entry failure.

### F-74, merged into F-341 (806 characters, retired)

**Coverage.** Claims 1 and 2: F-341's opening and first body sentence. Claim 3: F-341's "one that a numeral argument fixes takes its default (F-344)"; F-344 holds `Cell(3)`, `<|1, 2, 3|>` and the run-time classes (F-379). Claim 4: F-140 holds it whole, with "(R-962, contested)" and walk's `ZZ64` reading. Claim 5 (a probe of an earlier design): no decision turns on it. The decision F-74 named becomes F-341's "It builds P-173 under walk". `sources.md:1193` repointed to F-140; `record.py merge` repoints F-263 and P-76. Pass.

### F-79 (1360 to 1168 characters)

**Fidelity.** Claims 1, 2, 3, 5 and 6 stand; claim 4 stands in F-342; "the count stage's 0" is removed (a value that each landing replaces). Pass.

**Comprehension.**
- "the four numbers": the reader saw three static parameters on `NaturalNumeral` and no definition. A concept the reader lacked, used by F-79, F-341, F-342, F-345, F-347, F-407. Define it once for every worker in the short orientation, under numbers (P-174 gives it: the digit count `n`, the digits after the radix point `m`, the radix `r`, the digits read as one integer `v`; a natural numeral has no `m`). See "concepts.md" below on where.
- "no `=` pair ties them to a number type" (also F-345): wording. Source: `rung-static-numerals/REPORT.md`, the line on the old F-79 ("converts from them with an `=` pair both ways"). Proposed: "and no `=` is declared between a numeral type and a number type, in either order".

### F-342 (2147 to 2358 characters)

**Fidelity.** Every claim stands; F-79's claim 4 stands; claim 6 is kept as its own sentence for F-67, quoted in `proposals.md` in the clean text's words. "save at a call" became "except at a call", which matches R-1131 and R-1132. Two sentences say more than their sources:
- "A numeral outside a bounded number type's range, or rounding to an infinity, is a static error, ...". Unchanged from the base, but the cold reader read it, rightly, as also covering a place that fixes no type. R-980 (CONTESTED): a radix-point numeral that no place types and that rounds to an infinity at `RR64` is that infinity on both paths, with no error; the skill's `revival-changes.md`, "Numbers", limits the refusal to "a numeral ... that rounds to an infinity there", at a place that fixes a type. Class: wording. Proposed: "A numeral at a place that fixes a bounded number type, outside that type's range or rounding to an infinity there, is a static error, also ...". Whether to add the R-980 limit ("where nothing fixes a type, a radix-point numeral that rounds to an infinity at `RR64` is that infinity, with no error (R-980, contested)") is the fix round's call: resort.md keeps a CONTESTED row's behaviour as a limit, and no FACTS entry cites R-980 today.
- "Source: `scala_src/typechecker/staticenv/KindEnv.scala`, `getType`; `CoercionOracle.buildCoercion`." At the base it was the parenthesis of the `nat` and four-numbers sentence (plan.md, claim 10: "mechanism of c6, c7"). As a sentence labelled "Source:" it reads as the source of the whole entry. Wording: "Source of these two: ...".

**Comprehension.**
- "Where no place's type has a coercion from the numeral's type (an untyped binding, `Any`, ...)" against "a program's type with no coercion from the numeral's type refuses a numeral": the reader found the two in conflict. P-173 defines the default by the places, not by the coercion's absence. Wording: "At a place that fixes no type (an untyped binding, `Any`, ...)".
- "One of a numeral coercion's four numbers is a `ZZ`": read as "one of them". Wording: "Each of a numeral coercion's four numbers ...".
- `(1/256).asRR64` is `QQ`'s, though `QQ` is not in the list of defaults: wording, "a folded quotient of numerals is a `QQ` (F-339)".
- conflict 3 of the cold read is the first point above.

### F-118 (1363 to 1137 characters)

**Fidelity.** Claims 1 to 6, 8 and 9 stand; claim 3 stays a limit (settlement 4); claim 7 is removed, F-313 holding it with `UnsignedPrintingCompiled`, and no live file cites F-118 for it. R-327's rewrite cuts only "(F-118)": 1,086 bytes, notes 675, no `F-` or `P-`. The writer's question on R-327 is kept as resort.md asks. Pass.

**Comprehension.** The reader's two readings of "where they are" do not change a decision. Pass.

### F-122 (934 to 969 characters)

**Fidelity.** The methods hold: `RR32.Round` is `(long) Math.rint((double) x)` (`interpreter/glue/prim/RR32.java`), `simpleDoubleArith.doubleRound` is `(long) Math.rint(a)`. Pass.

**Comprehension.** "P-173's tie reading" was opaque only because the reader could not print POSITIONS. Pass.

### F-123 (1089 to 1213 characters)

**Fidelity.** The new opening, "A value's printed form and its type name agree on both paths: a compiled object with no `asString` of its own prints its bare type name, as walk does", says more than the entry's sources: the body itself gives R-363 and R-1206 (`asDebugString` and `asExprString` print differently from walk's) and R-321 (the prelude's `Object` overflows where walk prints a name). It is also two claims, a general one and its instance (rule: the opening). The incoming F-328 claims 3 and 4 hold (`ObjectPrims.java`); claims 1 to 8 stand; R-321 is now a bare verdict. Class: wording. Proposed opening, the base's: "A compiled object with no `asString` of its own prints its bare type name, as walk does." It names printing and the type name, which is what a search for the incoming claims uses.

**Comprehension.** "ilk" and `ilkName`: a concept the reader lacked; `concepts.md` puts it in the interpreter part: agreed. "bare type name": the report (`rung-default-rendering`, "The specification") says it "depends only on the class"; not worth a change.

### F-259 (1236 to 1206 characters)

**Fidelity.** Claims 1 and 2 stand; claim 3's correction holds against `rung-string-conversion/REPORT.md` section 6 ("an object expression declared `extends Any` ... are `Object`s ... Compiled: `ExtendsAnyIsObject`, without the object expression, which is a code-generator wall"), and R-375 is that wall. The counts are removed (a count's earlier values); `extendAny` keeps its meaning from section 1 ("with both, it prints `Infinity`").

**Rule.** The `||` sentences are kept for F-276 (chunk arrays), quoted in `proposals.md` in the clean text's words. But the sentence that stays, "The team test `tests/extendAny.fss`, which needs both the desugaring and this conversion, runs", leans on the `||` sentence before it: once the applier cuts the quoted sentences, "this conversion" has no antecedent. A test that serves claims on both sides is copied (resort.md, "Where a claim goes"). Proposed: "The team test `tests/extendAny.fss`, which needs both this desugaring and `String`'s `||` over `Any`, runs." and the judge lists `extendAny` beside `ConcatAnyOnLeftWalk` for F-276.

**Comprehension.** The reader could not link the `||` sentences to the `extends` rule, nor parse the `FlatString` clause or "beside one": these belong to F-276's subject and are its chunk's to word. For the judge: `sources.md:741` cites F-259 for "A string's `||` with a value of any type" and must follow the claims to F-276 when chunk arrays lands.

### F-262 (1329 to 1301 characters)

**Coverage.** "`^` of numerals by an integer numeral up to 4096" is cut "here: F-339 now points to the fold's real limits". The 4096 cap is real: `IntegerLiteralFoldingVisitor`, the power case, returns no fold where `e.abs()` exceeds `MAX_EXPONENT`, which is 4096, before it tests the product of the exponent and the base's bits against 65536. F-339 no longer states it, and the report section it points to (`rung-literal-fold/REPORT.md`, "Decisions" 4) gives only the 65536 product. A worker who expects `2^5000` to fold decides otherwise with it. Class: coverage, fixed in F-339 (below); F-262's "(F-339)" then suffices.

**Comprehension.** "Walk's numeral is its default, a `ZZ32` value": the reader asked whether always. The sentence is about the exponent numerals of the example. Wording: "Under walk a numeral such as `16` is its default, a `ZZ32` value (F-341)".

### F-304, merged into F-340 (579 characters, retired)

**Coverage.** Claims 2 to 6 stand in F-340 (`forFloatLiteralExpr`, `roundToDouble`, `roundToFloat`; the pointer to F-79; the specification's words; the test; the report section). Claim 1, "On both paths a numeral with a radix point becomes its `RR64` or `RR32` by one rounding of its exact value", stands in F-340 as "A float constant is rounded once from its exact value", which in F-340 means a folded constant. Its own test, `compiler_tests/FloatNumeralOneRounding.fss`, binds numerals as written ("On the compiled path, a numeral with a radix point becomes an RR64 or an RR32 by one rounding of its rational value, also below the least normal value"). The claim is narrowed. Class: wording, in F-340: "A radix-point numeral, as written or folded, is rounded once from its exact value, as the specification asks, ...".

### F-329 (833 to 852 characters)

**Fidelity.** The rule `UnicodeHexChar` holds (`parser/Literal.rats`). One claim says more than the code, unchanged from the base and missed by the assessment: "else the character, a space and its code, `'é 00e9'`" covers every other character, but `simpleChar.charToExprString` returns a printable ASCII character (U+0020 to U+007E) as itself alone (`if (0x20 <= x && x < 0x7F) return "'" + ((char) x) + "'"`), as `rung-char-expr-string/REPORT.md`, "What changed and why", item 1 ("the printable-ASCII line moves after it") confirms. A reader would expect `'a 0061'` for `'a'`. Class: uncertain fidelity, settled by the code. Proposed: "..., printable ASCII as the character alone, else the character, a space and its code, `'é 00e9'`." For the POSITIONS pass: P-163 has the same gap ("writes a printable character as itself with its code").

**Comprehension.** "the five escapes" and "the code alone": wording, from the same method: "the five escapes `'\b'`, `'\t'`, `'\n'`, `'\f'` and `'\r'`, the code alone, as `'0007'`, for the other controls, ...".

### F-339 (1090 to 1263 characters)

**Fidelity.** The added sentence, "A power, `CHOOSE` and `p.0 / d` fold only within size limits (`compile-ladder/rung-literal-fold/REPORT.md`, "Decisions" 4)", is right for `CHOOSE` and `p.0 / d`, but `proposals.md` says "'up to 4096' was wrong for a power (the limit is exponent times base bits at most 65536)". The code has both limits (see F-262); the report states one. So the fix replaced a true limit with a pointer to a source that lacks it. Class: uncertain fidelity, settled by the code, and coverage. Proposed: "A power folds only where its exponent is at most 4096 in magnitude and the exponent times the base's bits is at most 65536, `CHOOSE` only where `min(k, n - k)` is at most 4096 and `n` has at most 64 bits, and `p.0 / d` only where both are exact doubles (`IntegerLiteralFoldingVisitor`; `rung-literal-fold/REPORT.md`, "Decisions" 4); an integer base at a negative exponent is left (F-262)."

**Comprehension.** `|_|`: read as absolute value or floor. The fold's case `op.equals("|_|")` answers `c.num.abs()`: absolute value. Wording: "`|x|`". `p.0 / d` and "a possible `-0.0`" are the report's terms; the reader guessed both right.

### F-340, taking F-304 (1348 to 1473 characters)

**Fidelity.** The opening is claim 1; claims 3, 4, 7 and 8 stand; the static field's name and R-957 are F-347's alone, and F-340 keeps "filled before `run()` (F-347)". F-304's claim 1 is narrowed (above). Class: wording.

**Comprehension.** Whether a lone numeral is a "folded constant": the entry's "for the first ... for the second" turns on it. A concept the reader lacked, used by F-339, F-340, F-341, F-347, F-397: define in the core, at phase 4, that a folded constant is the fold's result for an operation on numerals, and that a numeral alone stays a numeral as written, which converts through its coercion.

### F-341, taking F-74 (2737 to 2830 characters)

**Fidelity.** Claims 1 to 10 stand, with F-74's decision and pointer. Pass.

**Comprehension.**
- "a store keeps its default alone": the reader could not tell what a store is. `rung-numeral-types/REPORT.md`, "What changed and why" (`Numerals.plain`) and decision 1 ("`y = 0.1` then a `QQ` place sees the plain `RR64`"). Wording: "a numeral that is stored, as by `y = 0.1`, keeps its default value alone, so a later typed place sees a plain `RR64`".
- "else by its own type's coercions only, and reads a tie at the default". The report (dispatch): "with no fit, the coercion attempt, each numeral converting only from its own type; and a tie among those, an ambiguous coercion, reads each numeral at its default". Wording: "where no declaration fits, by the coercions from the numeral's own type only, and a tie among those reads the numeral at its default".
- conflict 1 of the cold read: the skill is wrong, not F-341. R-1135 is FIXED, and `tests/NumeralTypeBoundWalk.fss` and `NumeralTypeTypecaseWalk.fss` with their `.test` files exist; `interpreter.md:29` still says such a numeral type "loads and runs". For the skill writer.

**Rule (minor).** The added "It builds P-173 under walk." is placed second, before the further claims; resort.md's order puts the decision that an entry builds after the claims, limits, mechanism and meaning. F-79, F-366 and F-407 keep the same placement from the base, so the fix round may move all four or none.

### F-343 (1532 to 1587 characters)

**Rule.** The opening, "On both paths a string literal is one object for each text, also where it is a concatenation by `||` of string and character literals, which is folded into one literal before the checker", still holds the second claim, the fold, in its relative clause; the body states the fold with its desugaring. Proposed: "On both paths a string literal, or a concatenation by `||` of string and character literals, is one object for each text."

**Fidelity.** The choice's pointer holds: section 11, decision 4 is "What the fold folds", with `'a' || 'b'` as a way not taken. Pass.

**Comprehension.** "a worker left it so": whether a worker may change it. See the concept under F-402.

### F-347 (1733 to 1560 characters)

**Fidelity.** Claims 1 to 5, 8 and 9 stand; claim 6's trigger is in F-348, the pointer kept; claim 7 is removed as F-341's sentence; no live file cites F-347 for either (`sources.md:1569` and `:1653` cite it for the coercion's body). Pass, but:

**Comprehension.** The reader found the opening "Every numeral's place on the compiled path is one value made before the program runs" overclaiming against R-957 in the body, and could not tell whether it covers a folded constant (F-340's `make`). resort.md lets the opening drop the limit, but "Every" asserts the opposite of the limit. Class: wording. Proposed: "A place of a numeral as written, on the compiled path, is one value made before the program runs."

### F-349 (965 to 1043 characters)

**Fidelity.** `bestMatchWithCoercion` falls to `mostSpecificThroughOthers` (`OverloadedFunction.java`). Pass.

**Comprehension.** "a call with three declarations in a chain of coercions runs the first": first in the source, or the head of the chain. `rung-numeral-leftovers/SKEPTIC.md`, `SkChain`: `p(A1)`, `p(A2)`, `p(A3)` with `A1` into `A2` into `A3`; new walk and compiled print 'p A1', "the most specific one" (its item 11). Uncertain fidelity, settled. Wording: "runs the most specific one, the head of the chain".

### F-366 (2936 to 3016 characters)

**Fidelity.**
- Claim 3 lost a part. Base: "the curator has read that choice as landed and let it stand, without wording a decision of his own"; plan.md, claim 3: "the curator read the choice as landed and let it stand". New: "the curator reviewed that choice as landed without wording a decision of his own". Settlement 8 says the present wording stands, and review-queue item 528 records "Subtyping stays as landed ...; the other way ... is not taken". Without "let it stand" the reader could not tell whether a worker may revisit the order, which is the decision the clause serves. Class: wording. Proposed: "and the curator reviewed it as landed and let it stand, without wording a decision of his own".
- The added "this builds P-173's rule for a tied integer numeral" closes a sentence whose example is a radix-point numeral (`1.0 s`), and whose rule covers every numeral (`numeralTie`). The phrase is F-73's, whose own claim is about integer numerals; P-173's words are "a numeral argument goes to the most specific declaration that takes it, by its own conversion if need be, with its default as the last resort". Class: wording. Proposed: "; this builds P-173's rule that a numeral at a call takes its default as the last resort". The judge records that F-73's claim 5 now stands here, not in F-342.
- "under the compiler's prelude" for "until the switch-over" holds: R-528 and R-1059 are the prelude's rows. The methods exist (`numeralAttempt`, `resolved`, `numeralTie`; `bestMatchForNumerals`, `belowByNumerals`). The `Equality` sentence is quoted in `proposals.md` in the clean text's words, for F-280.

**Comprehension.**
- the opening's "leaves the declaration ... only for one that ...": readable only with effort. Wording: "On both paths a numeral at a call runs, in place of the declaration that fits it at its default, only one that its own coercion reaches and whose declared parameter types lie strictly below, by subtyping."
- "Where a call reaches two declarations only by coercion ... the one whose parameter the numeral's default fits as it is runs": the reader saw a contradiction. Each declaration needs a coercion of some argument (`s` in `1.0 s`); the numeral needs none at one of them. Wording: "Where each of two unordered declarations needs a coercion of some argument, the one at which the numeral's default needs none runs, ...".

### F-380 (2114 to 2087 characters)

**Fidelity.** The opening drops "without a `finally` clause", which the body keeps with R-1156; resort.md lets the opening drop a limit. Pass.

**Comprehension.** Conflict 2 of the cold read is the skill's: R-1074, R-1075 and R-1043 are FIXED, and the tests that F-380 names exist (`NumeralEndsUntypedTryCompiled`, `NumeralTupleBranchesUntypedCompiled`, `AtomicExprNumeralArms`, `AtomicExprNumeralBody`); `compiler.md:145` and `:150` still describe the refusals. For the skill writer. The entry passes.

### F-397 (1219 to 1198 characters)

**Fidelity.** The choice's pointer holds (`rung-radix-point-leading-zeros/REPORT.md`, "Decisions" 6, "The fold's `result` left as it is"). Pass.

**Comprehension.** "the value, `m` and `v` are read as before": "before" is a state the reader never saw. Wording: "the value, `m` and `v` do not depend on leading zeros".

### F-402 (994 to 819 characters)

**Fidelity.** Claim 6 is removed as the map cuts it; the choice's pointer holds (`CLIMB-BATCH-29.md`, "The three points with no default on record", point 2); the sentence "One may also concatenate two natural numerals" is in `constant.tex`, `\section{Static Expressions}`, under its subsection "Types of Static Expressions". Pass.

**Comprehension.**
- "the binary chapter" (also F-345): wording. P-174 names it: `Specification-1.0-frozen/advanced-lib/binary.tex`, "Memory Sequences and Binary Words". Proposed: "the chapter on binary words (`advanced-lib/binary.tex`)".
- "a planner's default" (and "a worker's choice" in F-343, F-366, F-397): whether it binds a worker. A concept the reader lacked: what a choice made at a default is, that it holds until the curator decides otherwise, and who may revisit it. Define in `references/records.md` (core reading for every task).

### F-407 (1312 to 1362 characters)

**Fidelity.** The rewrite of the checker's sentence changed its meaning. Base: "keeps it so at a call that a declaration takes so", that is, at a call the number stays a `ZZ` wherever some declaration takes it as a `ZZ`. Source, `rung-numeral-coercion-body/REPORT.md`, "What changed and why", the checker: "At a call, `Functionals.typedApplication` ... first resolves the call in a try checker with the numbers read as `ZZ` ..., and converts them only where no declaration takes them so: `v / r^m` keeps `ZZ`'s `^` and `/`, `Byte(v)` and `numeralRR64(v, r, 0)` convert." New: "At a call to a declaration whose parameter is a `ZZ`, the number stays a `ZZ`", which narrows it to a parameter declared `ZZ`. R-1132's own case is `tag(x: Number)`, a parameter that takes a `ZZ` without being one, so the cold reader rightly found the departure restating the rule. The assessment's reading was the cause. Class: wording. Proposed: "At a call the checker first reads the number as a `ZZ`, and converts it only where no declaration takes a `ZZ` there, so `v / r^m` keeps `ZZ`'s `^` and `/` and `Byte(v)` converts; where its place fixes a bounded number type, ...".

**Comprehension.** "a byte type's `Byte(v)`": the skill's example type; minor, no change.

### F-272 (1146 to 1135 characters)

**Fidelity.** R-394's cut holds: `tests/CoercionMostSpecificRungC.fss` exists and is gated without a `.test` (`tests-writing.md`). Pass.

**Comprehension.** "declares" against "the revised example": the exclusions are the revival's (`rung-spec-integer-rules/decision-record.md`, decision 6). Wording (minor): "The coercion example ..., as the revival revised it, declares ...".

### F-345 (1639 to 1800 characters)

**Rule.** "Detail: `compile-ladder/rung-static-numerals-spec/REPORT.md`, "What changed and why" and "The build"." The report has no section "The build" (its sections: "The failing and the passing run", which holds "BUILD SUCCESSFUL" twice and the grep's `0`, and "Points to report", whose item "The build" repeats it). The assessment's settlement 10 named it so. Proposed: "... "What changed and why" and "The failing and the passing run"."

**Comprehension.**
- "no conversion into `RR64` on a numeral type": the reader's second reading contradicts F-79. The report's "Decisions" 2, the dates: "no `asFloat`, no `=` pairs". Wording: "with no `=` between a numeral type and a number type and no `asFloat` on a numeral type".
- "the binary chapter": as F-402.
- "any other static expression through its coercion from the default's type": wording, from P-174: "any other expression of numerals alone, folded first, through its coercion from the folded value's type, such as `QQ` for `1/2`".

## Coverage

Every claim number of `plan.md` was found where `proposals.md` places it, with these exceptions:
- F-262 claim 4 and F-339 claim 3, "up to 4096": removed on a false premise; the cap is in the code (`MAX_EXPONENT`) and now in no entry. Coverage.
- F-304 claim 1: stands narrowed in F-340 (wording, above).
- F-73's claim 5 (giver, chunk inference): placed in F-366's claim 10 with its decision, against the plan head's F-342, for the assessment's difference 4. Its words, "reads the numeral as `ZZ32`, or as `ZZ64` or `ZZ`", are claim 10's "the one whose parameter the numeral's default fits as it is runs". Covered; the judge lists it for chunk inference.
- Claims kept for receivers, each quoted in `proposals.md` in the clean text's words: F-342 claim 6 (F-67, chunk sizes), F-366 claim 7 (F-280, chunk integers), F-259 claims 4 to 6 (F-276, chunk arrays, a home outside the plan head). F-259's `extendAny` sentence needs the copy above.
- Removals, each tested: F-348 claim 8 (the report keeps the commit); F-57 claims 1, 3, 4, 6 (false, or held by F-342, F-341, F-123); F-74 claim 5; F-79's count stage; F-118 claim 7 (F-313); F-259's counts and "the distance stage"; F-347 claim 7 (F-341); F-402 claim 6. None changes a decision except "up to 4096".

## Rule

- Openings: F-123 (two claims, one broader than the evidence) and F-343 (the fold in a relative clause) fail. The others pass; F-342's opening is claim 1 alone, so a search for the range refusal finds no opening in the chunk, which resort.md accepts.
- Rows: R-327's line keeps its claim, status and class, holds no `F-N` or `P-N`, 1,086 bytes, notes 675 bytes. No `proposals.add`, rightly (settlements 4 and 7).
- No line number, no state word, no handle remains (a scan of `clean.txt`; "fork L3" is a section title of `rung-walk-load-check-generic-numeral`).
- Pointers: F-345's "The build" names no section. `repoint.md` repoints `key.md:198` wrongly: the line cites "(F-79, F-57 ...)" for "under the prelude as under the one library, the checker types the numeral by its own numeral type, `NaturalNumeral[\1, 10, 3\]`, which `NN32` converts from by its coercion generic over the four numbers". The first half left both F-57 (claim 3) and F-79 (claim 4) for F-342. It should cite "F-79, F-342", not only cut F-57.
- No entry outside the chunk is written.

## What the text adds

Lengths in characters of the whole line, `- F-N` included, old to new: F-348 1444 to 1523; F-57 1466 to 736; F-74 806 to merged; F-79 1360 to 1168; F-342 2147 to 2358; F-118 1363 to 1137; F-122 934 to 969; F-123 1089 to 1213; F-259 1236 to 1206; F-262 1329 to 1301; F-304 579 to merged; F-329 833 to 852; F-339 1090 to 1263; F-340 1348 to 1473; F-341 2737 to 2830; F-343 1532 to 1587; F-347 1733 to 1560; F-349 965 to 1043; F-366 2936 to 3016; F-380 2114 to 2087; F-397 1219 to 1198; F-402 994 to 819; F-407 1312 to 1362; F-272 1146 to 1135; F-345 1639 to 1800. The 25 entries: 35,351 to 33,636 in 23. Openings: F-57 176 to 106, F-79 319 to 171, F-342 179 to 84, F-118 121 to 51, F-123 88 to 150, F-259 245 to 89, F-262 178 to 56, F-340 255 to 138, F-343 164 to 187, F-347 325 to 85, F-380 164 to 137, F-397 185 to 139, F-402 120 to 90, F-345 111 to 90; the others unchanged.

Sentences that are new, not reworded, with their reason and the test:
- F-348: the forked-task sentence, a claim that came in from F-347. Keeps.
- F-57: "before the one library's numeral types (F-79)", the evidence's kind. Keeps: a worker reruns the probe because of it.
- F-342: F-79's claim 4, a claim that came in. "A tie among declarations at a numeral is F-366's.", a pointer for a condition of the default. Both keep.
- F-123: F-328's claims 3 and 4, which came in; keep. The opening's "A value's printed form and its type name agree on both paths": fails (above).
- F-259: the object-expression sentence, the correction of claim 3; keeps. The `extendAny` sentence's meaning; keeps, reworded as above.
- F-339: the size-limit sentence, the fix of a claim beyond its support; keeps, completed as above.
- F-340: F-304's claims, which came in; keep.
- F-341: "It builds P-173 under walk." and the pointer to F-344, from F-74; keep.
- F-345: "Evidence: one measurement at the rung, not a gated test", the part of the shape that names the evidence's kind; keeps.
- F-347: "The component's class is initialized in a root task before `run` (F-348).", a condition that the moved claim leaves; keeps (the order of a coercion's side effects).
- F-366: the decision from F-73; keeps, reworded as above.
No added sentence fails the removal test.

## The fixes of claims found false

- F-57 claim 1 removed as false: holds (`Types.java`).
- F-259 claim 3 corrected: holds (report section 6, R-375).
- F-339 "up to 4096" and `CHOOSE`: half right; see F-339.
- F-349, F-366 stale lines replaced by methods: hold (each method found).
- F-345 "Test:" to one measurement: holds, but its section pointer is wrong.
- F-272 R-394 cut for its gated test: holds.

## The files

- `repoint.md`: all lines checked against the tree; `key.md:198` needs "F-79, F-342" (Rule). `sources.md:1089` and `:1190` kept as dated provenance: accepted, since each records what was folded into a skill text then. `tools/plan-consolidate/brief-A.md:23` cites F-304; it is the brief of PLAN's finished consolidation of 2026-11-03 and keeps its citation.
- `concepts.md`: its "area part on numbers" does not exist (the areas are the interpreter, the compiled path, the library and the specification). The numeral concepts span both paths and the library: the four numbers, a numeral's default, a place that fixes a type, the numeral coercion, a folded constant against a numeral as written. Put them in the short orientation, beside the core's "Numbers are siblings" point, or in the core's phase 4 for the fold. "root task" is F-348's alone, so define it there, not in the skill.
- `concepts.md`, "For the skill writer", lacks:
  - `references/interpreter.md:29`: "A numeral type written as a static parameter's bound or a `typecase` arm's type loads and runs" is false: R-1135 is FIXED; F-341, `tests/NumeralTypeBoundWalk.fss`, `NumeralTypeTypecaseWalk.fss`.
  - `references/compiler.md:145`: the refusals of R-1074 and R-1075 are false: both FIXED; F-380.
  - `references/compiler.md:150`: the refusal of R-1043 and "Write `atomic do ... end`" are false: FIXED; F-380.
  - `references/sources.md:1306`: `Functionals.scala:980-1021`, `:1066`, `:1117` and `OverloadedFunction.java:2325-2428` are stale, as `:1305` is (`numeralAttempt` is near `Functionals.scala:1062`, `belowByNumerals` near `OverloadedFunction.java:2597`); F-366.
