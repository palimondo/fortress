<!-- The checker's report on the re-sort's chunk "overloading" (31 entries of FACTS, kind facts), 2026-12-04: fidelity, comprehension, coverage and rule findings for each entry, the rows and the repoints, the concepts the cold reader lacked, and what the text adds, each failure classed. -->

# Check of the chunk "overloading"

Base: `main` at `54cd5a759`; FACTS and the ledger are unchanged since the assessment's base `a8e937ab8`. Read: `proposals.md`, `proposals.apply`, `clean.txt`, `proposals.rewrite`, `proposals.add`, `splits/F-281/`, `repoint.md`, `concepts.md`, `cold-read.md`, `assessment.md`, `plan.md`, `tools/record-clarity/resort.md`; each old entry at the base; each row named; the report sections, tests and code named below. Nothing was run. F-405 is the assessment's `keep` and is not checked here.

Classes: **coverage** and **rule** (`resort.md`, "The checker's part"); **concept**, **wording** and **uncertain fidelity** (`check.md`, step 3). Each failure of class rule is owed to the fix round.

## Verdicts

| Entry | Old | New | Verdict |
|---|---|---|---|
| F-26 | 2075 | 1876 | wording (R-1134 stated as behaviour; "save two generic ones"); rule (the `where`-clause case held only by a FIXED row) |
| F-27 | 1767 | 1928 | pass; concept (an `XXX` test that pins a right refusal) |
| F-269 | 1190 | 1110 | coverage (claim 6); wording ("Both", the commit) |
| F-291 | 1314 | 1258 | pass; concept (arm) |
| F-49 | 646 | 929 | wording (a reason beyond the source; which probe) |
| F-50 | 1031 | 1012 | pass; concept (arm) |
| F-75 | 1993 | 2078 | rule (opening); wording (the width's pointer) |
| F-76 | 1553 | 1590 | wording (the intersection sentence) |
| F-77 | 618 | 788 | uncertain fidelity, settled: wording (the measured stop is not R-589's) |
| F-80 | 1247 | 1127 | wording (dropped condition "in the same trait") |
| F-245 | 1326 | merged | rule (two live citers not in `repoint.md`) |
| F-265 | 1261 | 907 | pass |
| F-277 | 1525 | 1393 | wording ("the second arrow"); concept (existential reduction) |
| F-281 | 1523 | 1049 | wording (claim 9 lost its `where`-clause condition) |
| F-292 | 917 | merged | pass |
| F-296 | 1145 | 1621 | pass; concept (the distance stage's setting) |
| F-142 | 956 | 1118 | wording (a probe read as a landed widening); rule (bare pointer F-145) |
| F-145 | 1407 | 1174 | pass |
| F-147 | 1447 | 1364 | pass |
| F-252 | 4320 | 4502 | wording (four sentences); rule (a live citer not repointed) |
| F-253 | 2239 | 1971 | rule (the quoted message disagrees with its source and with R-?1); concept (method and member environments) |
| F-257 | 2188 | 1862 | rule (a bare list of numbers) |
| F-258 | 2824 | 2371 | wording; concept (existential reduction) |
| F-274 | 1194 | 1039 | pass |
| F-275 | 1811 | 1810 | pass |
| F-318 | 2088 | 1842 | pass; concept (`comprises { ... }`) |
| F-375 | 2480 | 2458 | rule (opening holds a second claim); concept (Subtype Rule) |
| F-419 | 684 | 1019 | rule (opening holds two claims: the move needs a new entry) |
| F-155 | 1113 | 894 | rule (opening covers neither R-416's pair nor the `k` pair); wording |
| F-174 | 2189 | 1956 | pass |
| F-223 | 1894 | 1402 | uncertain fidelity, settled: wording (P-26 cut) |
| new imports entry | — | 1730 | wording (R-814 broadened; the tests' scope) |

Characters: the 31 entries 49,965 old; the 29 lines and the new entry 47,178 new.

## Each entry

### F-26
- **Fidelity, wording.** "A generic dotted method among its receiver's overloads is chosen the same way, the inner declared domain first, and two whose bounds differ only in the api of a type of one simple name keep the object's (F-405)." The base said "except two whose bounds differ ... of which the object's is kept (R-1134)". R-1134 is a NEGATIVE-VERIFIED defect (the trait's method is dropped, and a call on the api's type stops). The new sentence states the defect's behaviour as the rule, with no "except" and no row, and the cold reader could not parse it. Proposed: "A generic dotted method among its receiver's overloads is chosen the same way, the inner declared domain first, except two whose bounds differ only in the api of a type of one simple name, which walk wrongly reads as one (R-1134; F-405, the generic dotted methods)."
- **Comprehension, wording.** "save two generic ones one inside the other" was read two ways (R-780 or R-779). R-780 is two functional methods with static parameters of their own in a generic trait. Proposed: "save two with static parameters of their own, one inside the other, in a generic trait, which stop ... (R-780)".
- **Claim 9 removed, rule.** The case (two generic overloads alike in static parameters, `where` clauses differing, share one symbolic instance) stands only in the notes of R-478, which is FIXED. The team's own comment marks it wrong (`FGenericFunction.getSymbolic`, "TODO This is not quite right, because we risk identifying two functions whose where clauses are interpreted differently"). `resort.md`, "Defects and ledger rows": a case that the code does not handle and that no row holds is filed as a defect where the team's design asks for the case. A closed row's notes do not hold an open defect for a reader who searches open rows. No live file cites the claim (`GenericOverloadBoundsApart.fss` cites R-478 for the fixed half). Removing the sentence from F-26 passes the decision test, because no test or library declaration reaches the case. The defect still needs a new row in section 4, with the claim "under walk, two generic overloads of one name whose static parameters agree in name, kind and bounds share one symbolic instantiation though their `where` clauses differ", reproducer `none`, and the team's TODO in the notes. The writer's question 4 asks this; the rule answers it.
- Coverage: claims 1 to 8 and 10 are where `proposals.md` says. F-252's claim 17 is here. F-253's claims 2 and 3 have one home here.

### F-27
- Pass. Settled: the five tests exist (`ProjectFortress/tests/`); section 6 of `rung-walk-dispatch/REPORT.md` runs `ComprisesMeetWalk`, `ComprisesMeetViaExclusion` and `ComprisesCoverReturn`, and section 4 names the two `GenericBesidePlain*` files.
- Comprehension, concept: the reader could not tell what `XXXGenericBesidePlainReturnRule` pins. Its comment says "Must be refused at load", a right refusal. An `XXX` test can pin a refusal that the specification asks for, not only a defect. Define in `tests-writing.md`, the part on `XXX` tests, for every worker (F-75, F-80 and F-223 use it too).
- The reader also asked how a load check "builds P-46". The source has the same words. Not a fidelity failure.

### F-269 (investigate)
- **Coverage.** The map keeps claim 6 ("The check runs only when walk analyses the library itself again: deleting the program's own cache entries does not bring it back"). `proposals.md` cuts it to R-342. The kept sentence, "skips the check on a component that it reads back", then misled the cold reader: he took the component to be the program's, against `interpreter.md` and R-342 ("only when walk analyses the library again"). By the test of "What stays", the sentence stays, because a reader misreads the entry without it. It is also a property, not the row's description. `proposals.md` also says claim 5 is cut, but the clean line keeps it word for word. That is right, as the route of the entry's own claim, but `proposals.md` should say so. Proposed: "The cold cache is R-342's: walk runs this check only when it analyses the library afresh, not when it reads the library back from its cache, so a test that depends on this check must run from an empty caches folder; deleting the program's own entries does not bring the check back."
- **Wording.** "Both were observed before `c41c3d2b0`, which fixed R-341" has no clear referent, and the cold reader asked whether the opening still holds. The commit belongs in the history. Proposed: "The refusal and the probe's were observed before R-341 was fixed, by admitting a program's generic operator beside a self-typed trait's functional method; the probe was not run since."
- Kept for the coordinator: `tools/orientation/regression/key.md:339` records a program with one declaration of `+` that is refused through the harness (`NumberOpenTraitPlusBesideArrayWalk`). That is evidence on the writer's question 3, against claim 1's "only when the program declares two or more".

### F-291
- Pass. Concept: "arm", one declaration of an overload set as the compiled dispatcher reads it (also F-50). Define it in `compiler.md`. The reader's "`()` fails at which stage" is R-339's to hold.

### F-49
- **Fidelity, wording.** "in a trait as an invalid overloading, since an arrow is an instance of `E`". The review (`reviews/fill-overloads-ways.md`, "2. What each path does today, measured") gives the trait's refusal, 'Invalid overloading of fill in trait Filler', with no reason. Its arrow-as-instance reason is for `array1`, whose `T` is the function's own parameter, not the trait's `E`. Proposed: "in a trait as an invalid overloading ('Invalid overloading of fill in trait Filler')". The narrowing of the top-level refusal to the written bound holds (`OverloadingChecker.checkBoundAny`; the review: "it looks for a *written* `Any`").
- **Comprehension, wording.** The reader took "the probe's pair" for walk's probe and asked why walk did not refuse it under F-174. Proposed: "The compiled checker refused the compiled probe's pair (`FillBoxAny`, `Filler[\E extends Any\]`)".

### F-50 (investigate)
- Pass. The cut example is false today: `ScalarRange` and `Range2D` take no static parameters (`Library/RangeInternals.fsi:48`, `:66`). The writer's question on `DifferMIE` stands. Concept: arm (as F-291).

### F-75
- **Rule, opening.** The opening carries a limit, "save those whose domain cannot meet an object type". It is broader than the body, which limits it to a type parameter as a whole parameter type opposite an object type; the cold reader flagged the mismatch. The opening also holds the positional rule's whole definition. Proposed: "The compiled checker checks the Return Type Rule over every instance of two overloads, and a positional rule for two generic declarations in the more-specific relation." The limit and the definition then go in the body.
- **Wording, a pointer.** "that width is a worker's choice (the decision record, section 1, and `rung-return-rule-object/REPORT.md`)". Section 1 of the decision record is the construction of the rule over every instance. The width (only an object type at a whole parameter position) is `rung-return-rule-object/REPORT.md`, "Decisions", item 2. The decision record's section 5 put the question to the curator. Proposed: "that width is a worker's choice (`rung-return-rule-object/REPORT.md`, "Decisions", item 2)". The note line's "`review-queue.md:240` holds the item" names item 60, the positional rule. The width is item 568, "Settled or stale".
- Concept: "rung" and "batch", the units of the record's work. Define in the short orientation.

### F-76
- **Comprehension, wording.** The reader stumbled on where "by the intersection" attaches. Proposed: "When a call's most specific declarations tie without coercion, and the argument's static type lies below closed traits and above the types that they list, the checker types the call by the intersection of their return types."
- Coverage: the two sentences kept for the chunk comprises stand alone in the giver's line, word for word as `proposals.md` quotes them.

### F-77
- **Uncertain fidelity, settled: wording.** "Marker traits instead would give two ordered types several minimal common supertypes, and walk finds no generic declaration applicable to arguments that have several (R-589); the report measured a marker copy stopping walk on `same[\T\](a: T, b: T)` at a `ZZ32` and a `String`." The measured stop was walk's join, '** bug! Join(Int, FlatString) not a singleton: [AnyStandardMin, AnyStandardMax]' (`rung-overload-families/REPORT.md` line 176, decision D1, which cites R-555). That stop was fixed at `669b77d03` (R-555's fixed half; `tests/InferTwoCommonParentsWalk.fss` now runs such a call at the bound). The sentence reads the measurement as R-589's and in the present. Proposed: "Marker traits instead would give two ordered types several minimal common supertypes, and walk does not find a generic declaration applicable at dispatch to arguments that have several (R-589). The report's marker copy stopped walk at its join, a stop fixed since." Or cut the measurement: the decision rests on R-589.
- **Comprehension, wording.** "its refused overload families": refused by the compiled checker (the rung's count stage, sections 6 and 7). Say so.

### F-80
- **Fidelity, wording, a dropped condition.** "The No Duplicates Rule refuses an abstract functional method beside a concrete one with the same parameter types (F-223)." The base said "in the same trait". Without that condition, the sentence covers an object that inherits the two from two traits. The checker refuses that case by the Meet Rule, 'Invalid overloading of pick in', not by the No Duplicates Rule. F-80's own test `XXXFunctionalMethodMeetAbstractSibling` pins it, and `XXXNoDuplicatesRuleAbstract` declares both in one trait. Proposed: "The No Duplicates Rule refuses an abstract functional method beside a concrete one in the same trait with the same parameter types (F-223)."
- Comprehension, wording: the memo sentence (from the base) reads as if dotted-ness alone keeps a top-level verdict from a trait. F-43's key holds the context's signatures too. Proposed: "The checker's overloading memo keys a verdict on the context's signatures and on whether the pair is of dotted methods (F-43), so ...".

### F-245 (merged into F-281)
- Coverage: claim 2 is F-281's opening; claim 5 and claim 6's measurement are in F-142; claim 7's sections went with their claims. Claims 1, 3 and 4 are removed as one run's history. F-53 holds the values, and the decision of a worker who weighs the library's errors does not change. Pass.
- **Rule, repoint.** `explorations/coordinator/tools/orientation/regression/key.md:258` ("its distance stage finds no overloading error in the library (F-81, F-245)") and `:264` ("for the scope, F-281, F-81, F-245 and R-584") cite F-245 in a live tool. `repoint.md` lists neither. Both cite F-281 beside it, so each should cut its "F-245".

### F-265
- Pass. The route of the stop is R-471's (`abm.meetPut`, its notes). R-471's notes add that an `Index` bound stops too. The entry limits its claim to the `Object` bound, as the base did.

### F-277
- Pass on fidelity. "a batch's choice at a default (F-225)" and the two contested rows are marked as the rules ask.
- **Comprehension, wording.** "The second arrow" has no first. From the checker's comment above `exclusionArrows` (`OverloadingChecker.scala`): an arrow made from the declaration's own parameters is kept beside the plain arrow. Proposed: "For a functional method, the exclusion test reads a second arrow, made from the declaration's own parameters (`FunctionalMethod`'s `ast`), beside the plain one, only where those differ from `parameters()`".
- Concept: "existential reduction", its "constraint" and "first premise" (F-258, F-277). Define it in the area part on overloading, with the POPL 2019 paper's section 4.2.

### F-281
- **Fidelity, wording, a dropped condition.** "A program whose self type's `comprises` clause lists a generic type that gives a member's body also compiles (F-384)." The base's "such a program" carried the condition that the clause lists types at a `where`-clause variable (R-812: "a trait whose `comprises` clause lists a type at a `where`-clause type"; F-384: "a generic trait's member under a `where`-clause `comprises`"). Standing alone, the sentence drops it, and "also" lost its referent. The cold reader could not parse it. Proposed: "A program whose trait's `comprises` clause lists types at a `where`-clause variable compiles where a listed generic type gives a member's body (F-384)."
- Coverage: the two sentences kept for the chunks export and comprises are word for word in the line. The imports are in the new entry. Claims 2 and 10 are removed (F-53 holds the values). Pass.
- Comprehension: "each under its declared name only" is F-287's to explain; the pointer serves.

### F-292 (merged into F-296)
- Pass. Claims 1 to 3 are removed as one tree's run; claim 3 is false today (no `.test` file names `CompilerSystem`). Claims 4 to 6 are in F-296. `key.md:172` is in `repoint.md`.

### F-296
- Pass. The commands are "among them" and the prelude's lines are cut to the file. The refusal of `g`'s pair has one home here, with its test.
- Concept: the distance stage's "default setting, `compile`". Define the stage's settings in `gate.md`.

### F-142
- **Fidelity, wording.** "Widened to them at `d212b2c1f`, the check refused only `EmptyString`'s `||` at load". The widening was a shadow patch of a probe, not a change to walk (`perf-probes/symbolic-operators/REPORT.md` section 1.5: "It was shadowed to admit every `Op`"; `d212b2c1f` is "BOOT.md: the two probes running"). The base's "Checked, they would refuse" kept it hypothetical. The new words read as a landed widening and contradict the sentence before them, as the cold reader found. Proposed: "A probe that widened the check to them, on the tree of `d212b2c1f`, refused only `EmptyString`'s `||` at load; the library declares that meet, `EmptyString`'s `opr ||(self, _: EmptyString)` (`Library/String.fss`)." This also cuts "now".
- **Rule, pointer.** "A type with static parameters is checked through one type that stands for all its instances (F-145)". F-145 holds no stand-in, at the base or in its history, and the pointer carries no words. The stand-in's source is `BuildEnvironments.java` (the history's note of 2026-10-22). Cut "(F-145)", or name the method.

### F-145
- Pass. The search limits hold in the code. R-725 is a bare verdict. Removing the back-pointers to F-147 and F-142 changes no decision.

### F-147
- Pass. "Method Declarations" holds "strict subtype" (`Specification/basic/traits.tex:677`, in the section from `:424`).

### F-252
- Pass on fidelity. Settled: `GenericOverloadInstancesApartWalk` pins the `o` pair's refusal ('fails the Meet Rule'). The `h` pair's run is `coordinator-work-2026-11-05.md` item 260 ("`loaded 1 2`, exit 0"). The size unification is `rung-walk-overload-if/SKEPTIC.md` section 2 (commit `aa4b46d6e`).
- **Comprehension, wording**, four sentences the cold reader could not resolve:
  - "two generic functions of one name and one list of static parameters": proposed "two generic functions of one name whose static parameters agree in name, kind and bounds".
  - "Instances of one generic type exclude only where ... Any other exclusion stands where ... Or, read at the shared instantiation, it stands where ...": proposed "Walk keeps the exclusion in three cases: two instances of one generic type whose static arguments cannot be equal; a pair that still excludes with its static parameters renamed apart; and a pair read at the shared instantiation where every generic type that both extend forces their static arguments to be equal, since no type extends two instances of one generic trait."
  - "This search reads a bound that names its own parameter from the declarations, so two such bounds meet": the reader could not parse it. The writer should reword it from `rung-walk-overload-if/REPORT.md` section 9, the sentence's source.
  - The `SymbolicNat.unifyStaticArg` sentence does not say what it is for. Proposed: "Two declarations over sizes, one inside the other, load: walk's inference unifies a symbolic size with a size parameter (`SymbolicNat.unifyStaticArg`), so it finds the instance of one declaration that holds the other's declared domain (`rung-walk-overload-if/SKEPTIC.md` section 2; `GenericSizePairNestedWalk`)."
- **Rule, repoint.** `.claude/skills/fortress-repo/references/sources.md:711` cites "FACTS F-26 and F-252" for "a functional method of a generic trait or object compared on its instance". That is claim 17, which leaves F-252 for F-26. `repoint.md` does not list it: cut F-252 there.

### F-253
- **Rule.** The quoted object message, '** bug! Meet(ZZ32, Shape) not a singleton: []', joins the skeptic's capture ("** bug! ... : []") to the base's "ZZ32". The capture reads `Meet(Int, Shape)` (`rung-walk-trait-method-bounds/SKEPTIC.md:59`), and so does the new row R-?1. A later pass changed the entry's `Int` to `ZZ32` (`history:F-253`), with no new run named. The entry and the row must quote one message. Quote the capture as it stands, or drop the type names: "'** bug! Meet(..., Shape) not a singleton: []'".
- Comprehension, concept: "the trait's method environment" and "member environment, which has no parent", walk's environments. Define them in `interpreter.md`. "(R-?1)" is the new row's label, which the coordinator numbers; it is not a failure.

### F-257
- **Rule, pointer.** "in the cases that F-252, F-27, F-318 and F-375 give" is a bare list of numbers. Proposed: "in the cases that four entries give: two declarations with static parameters of their own (F-252), a generic one beside a plain one (F-27), an own generic beside a generic trait's functional method (F-318), and a plain one inside an own generic at object types (F-375)".

### F-258
- Pass on fidelity. "In the rung's measure" bounds the 691.
- Comprehension, wording: "an object type apart from a type that neither it nor a supertype of it may be, and no `comprises` clause". Proposed: "where one is an object type and the other a type that neither the object type nor any of its supertypes can be, and no `comprises` clause is involved". The writer should check this against `excludesAtMeet` before using it.
- Concept: existential reduction (as F-277).

### F-274, F-275
- Pass. F-274's claim 2 is a condition, as the assessment settled. F-275's opening is one claim.

### F-318
- Pass. Removing claim 5 (the scratch copy) changes no decision: the gate runs the four programs on today's library.
- Concept: a `comprises` clause that lists only `...`. Define it in the library or specification part.

### F-375
- **Rule, opening.** "... by the Return Type Rule, and its check of value types passes a type parameter" holds a second claim with its own mechanism (`FTraitOrObject.enforceValueness`), which the body states. Proposed opening: "Walk's load check reads a generic declaration beside a plain one over an object type by the Return Type Rule."
- Coverage: F-379's claims 7 and 8 are here (`proposals.md` gives the reason for leaving the map). The choices are marked by actor and section, and claim 10 is removed. Pass.
- Concept: the "Subtype Rule" (R-697) is not the Return Type Rule; the fill review uses both. Define both in the area part on overloading. Wording: "the repair of both directions in one step" names no directions. The writer should take them from the report's "Decisions".

### F-419
- **Rule, a move into an opening that needs a second claim.** "Walk refuses at load two kinds of ill-formed program ...: a cyclic type hierarchy, and an operator that nothing declares." `resort.md`, "Where a claim goes": where the owner's opening could cover the claim only by holding a second claim, the claim gets a new entry. The two refusals change apart (`FTraitOrObject.visitTrait` against the operator's lookup), as the assessment found. Keep F-419's base opening, and make the new entry that `proposals.md` gives as the alternative: "Under walk, an operator that nothing declares, used in a chain such as `x APPROX y`, is refused at load, with the compiled path's message 'Operator APPROX is not defined.'", with `tests/UndeclaredChainOperatorWalk.fss` (it exists) and `rung-front-end-build/REPORT.md`, "What changed and why, row by row".

### F-155 (investigate)
- **Rule, opening.** "Under walk, overloads of one name over arrays that differ only in their element type load only where the declarations are generic." R-416's pair, `Tg[\3\]` beside `Tg[\4\]`, is not an array and differs in a size argument, and the `k` pair is an `Array` beside a `Vector`. The opening therefore covers neither, as the cold reader found. The base's third claim, "a rank-specialised declaration beside an index-generic one loads where it lies inside it", has lost its general words and stands as a bare example. Proposed opening: "Under walk, two declarations of one name over instances of one generic type that differ only in a static argument, such as an array's element type, load only where the declarations are generic." Body: "A rank-specialised declaration beside an index-generic one loads where it lies inside it: `k[\I\](...)` beside `k[\nat n\](...)` loads and dispatches, in the rung's run of old against new, with no test."
- Coverage: claim 5's first half and its source moved to the new entry. "So two such vocabularies cannot stand in one component" is removed. The removal passes: the new entry's "checked as one family" and "an import alias ... does not separate two imported families" lead a worker to the same decision.

### F-174
- Pass. The reader's question about "override" is settled by R-398: the case is a subtrait's method overriding its parent's (`Dn.sub` over `Up.sub`), so "override" is right.

### F-223
- **Uncertain fidelity, settled: wording.** "(P-26)" is cut. The assessment read it as the team's later word given as a reason. But `rung-popl-examples/REPORT.md` section 4 restated the specification's rule (R-696) under P-26: "POSITIONS P-26 ... governs". So the entry states a revival text that builds P-26. Proposed: after the body's first sentence, "It builds P-26, by which the papers' later rule governs (`rung-popl-examples/REPORT.md` section 4)." Comprehension: "non-strict" contrasts with the earlier wording, "not each more specific than the other". Saying so would help the reader.

### The new imports entry (`splits/F-281/new-1.md`)
- Coverage: F-281's claims 5 to 7, F-155 claim 5's half with `NOTES-swap.md` item 6, and F-403's claims 7 to 9 are all here. Settled: the filled-cache condition (`rung-boolean-equivalence/REPORT.md`, "R-184's own program, and the other programs"), R-1147 and R-1181 hold as the entry gives them. F-403's two tests test `EQV`, not the import, so leaving them out is right.
- **Wording.** "an `except` that lists an operator leaves it imported on both paths (R-814)": R-814's claim is an infix operator. The base's F-281 had the same breadth. Proposed: "an infix operator".
- **Wording.** "Gated by `compiler_tests/OperatorPrefixInfixImport` and `ImportExceptOverload`" gates only the compiled sentences. The walk sentences rest on runs that no test keeps. Proposed: "The compiled claims are gated by ...; the walk claims are observed, with no test."

## Rows

- R-539, R-936, R-499, R-572: each keeps its claim, status and class, and cuts its `F-N` only. Each is within 1,200 characters, with notes within 700 (`wc`). Pass.
- **R-416, rule.** "Generic pairs so typed load." The entries that name the case limit it: they load "where the reading of the whole parameter type finds the instances apart" (F-252), observed once (F-252, F-155). Proposed: "Generic pairs so typed can load, where walk's reading of the whole parameter type finds the instances apart." The notes are at 682 of 700 characters, so the writer must cut elsewhere to fit.
- **R-?1 (new), rule.** The found-by cell, "rung-walk-trait-method-bounds skeptic", should name the stream as the template does: "climb batch 18 rung W's skeptic", as R-780 has it. Its message (`Int`) disagrees with F-253's (`ZZ32`); see F-253. The row is within the limits (1,108; notes 638; claim 273), and the skeptic's probes were never committed, so `none` is right.

## Repoints

- Missing: `tools/orientation/regression/key.md:258` and `:264` (F-245, cut); `.claude/skills/fortress-repo/references/sources.md:711` (F-252, cut, since claim 17 is F-26's). Possibly also `sources.md:721` ("the functional methods of a generic trait unchecked at load, F-26, F-252 and ledger R-780"); the writer should read it.
- `key.md:172` (F-292 to F-296), `sources.md:1001` (NEW1), and the applier's F-81, F-276 and F-278 are right.
- For the judge: F-281 both splits and takes a merge. `proposals.md` gives the order (split, then merge). A scratch run settles it.

## Concepts the cold reader lacked that `concepts.md` does not list

- **arm, generic arm** (F-50, F-291): one declaration of an overload set in the compiled dispatcher. Define in `compiler.md`.
- **existential reduction**, its constraint and first premise (F-258, F-277): define in the area part on overloading.
- **Subtype Rule beside the Return Type Rule** (F-375): define in the area part on overloading.
- **an `XXX` test that pins a right refusal** (F-27, F-75, F-80, F-223): define in `tests-writing.md`.
- **`comprises { ... }`** (F-318): define in the library or specification part.
- **walk's method environment and member environment** (F-253): define in `interpreter.md`.
- **rung, batch, planner** (F-75, F-277, F-375): define in the short orientation.
- **the distance stage's setting** (F-296): define in `gate.md`.

## What the text adds

Entries that grew: F-27 (+161: the tests named, settled from the map's section 8); F-49 (+283: the corrected refusal and the evidence's kind; "since an arrow is an instance of `E`" fails, see F-49); F-75 (+85: the choices' pointers, one of them wrong); F-76 (+37: the specification's path moved to the body); F-77 (+170: the measurement, misattributed, see F-77); F-142 (+162: the library's meet declared, a correction that a worker widening walk's check needs); F-252 (+182: the refusal pinned by `GenericOverloadInstancesApartWalk`, the `h` pair's evidence, the size unification re-attached: each corrects a claim to its support); F-296 (+476: F-292's claims 4 to 6, which `key.md:172` cites); F-419 (+335: F-416's claim, see F-419); the new entry (1,730: moved claims, plus R-1147's sentence and the filled-cache condition, each of which changes a worker's decision on imports). F-26 adds the generic dotted method's rule, moved from F-253, and shrinks overall. No added sentence fails the decision test, apart from the reason in F-49 that its source does not hold.
