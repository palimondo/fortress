<!-- The record-landing workflow's check of climb batch 40b's first round: each change of owed.md, and each line that a writer lists as not in owed.md, against the sort and its grounds, by coverage, fidelity, form, subject, direction and routing, with each failure's correction. -->

# The check of climb batch 40b's record-landing, round 1

Read in the worktree `/home/user/fortress-landing-40b` at AT `9f5ddbc47`, by `git diff 9f5ddbc47 -- explorations/` (PLAN-history's gained lines left out), `facts-extract.sh`, `ledger.py show` and the run's files. "Q1" to "Q6" are the questions of "What an entry is"; for each entry that the round changed, each added sentence is named with the question that keeps it. Totals at the end.

## FACTS

### C1, F-11 split into F-489: fail

- **coverage.** The split leaves a pointer that still means the moved claim at F-11. `PLAN.md:128`: "in the compiled step box construction takes 10 % (C4) and 15 % (C5) of the samples, and the boxes about half of the bytes allocated (F-11)". After the split F-11 holds none of these figures; F-489 holds them. owed.md's C87 says that `:127` to `:131` hold, which C1 made false for this line. Correction: the routing writer repoints `PLAN.md:128`'s "(F-11)" to "(F-489, the compiled step's split)", the earlier line word for word to PLAN-history.
- The rest stands. F-11 new: the opening is one claim; the step's figures, their evidence and their two Detail sections are in F-489. F-489's "about 52 MB a step in C4 and 39 MB in C5, number boxes are 53 and 61 %, about 20 to 30 MB a step" matches [S1] (`microgpt-compiled/REPORT.md:29`, `:195`, "about 52 MB per C4h step and 39 MB per C5h step") and [S2] ("about 20 to 30 MB a step"). The second probe's 9 and 15 %, 52 and 61 % match `unboxed-store/REPORT.md:34-38` (9.4 %, 14.6 %; 32.2 of 61.8 and 32.0 of 52.5 MB), its load 18.7 to 23.3 (`:145`). F-489's "(F-11, the boxes)" points at F-11's subject, the boxing, not at the moved share. Each scratch tree's commit stays.
- Added sentences. F-11: "In microGPT's compiled step most boxes escape (inferred; F-489, …)", Q3. F-489: "A second probe's recordings … 52 and 61 % of the bytes", Q4; "Most boxes escape: …", Q2; "The whole cost of boxing … (inferred)", Q3; the second probe in Evidence and Detail, Q4.

### C2, F-12: pass

Weight none. One subject, `bench1t`'s time and what its loop pays for; the opening is one claim; evidence and kind stated ("read in its bytecode", the median of three runs); no skill named; "compare only times from one session" is what the fact means (Q2), not a rule of work.

### C3, F-18: pass

The sentence that named the `fortress-repo` skill is cut. Nothing added.

### C4, F-22: pass

Weight none. One subject; "(R-320, the messages and the workaround)" points to the row and restates none of it; the added sentence says it is read in the tree.

### C5, F-53: pass

Weight none. Unchanged by the round; the gate's figures stand.

### C6, F-58: pass

The loaders' and vocabularies' sentences moved into F-487, the restated C4 count cut (named in "Not in owed.md"). The sites, the floor, "behind R-1441 nothing of the APL program's step and Adam is read" and "Counted on `cbcf11f28c`" stay. Added: "The programs' sized form, and the arrays that stay unsized: F-487, decision D's programs.", Q1.

### C7, F-59: pass

"read in the code" added to the two sums; no other change.

### C8, F-73: pass

The pair order's clause cut to "(the order on pairs of numerals: F-92)", Q1; F-92 holds the test and the prelude's limit. The restatements of F-380's rule that F-73 keeps are C46's correction.

### C9, F-92: pass

Weight none. One subject; the one library's checker acceptance with its test and the prelude's limit; evidence named.

### C10, F-119: pass

The walk clause on another trait's methods moved to F-252; the Meet Rule clause that says why `Vector` declares no number-first `+` and `-` stays, with "(…; walk's reading of a generic trait's functional methods, F-252)", Q1.

### C11, F-232: pass

"no test, its program test refused by the Meet Rule" becomes "tested where it orders a type's narrowing bridges and a call's finder, F-354; no valid program reaches a tie, so the tie's choice has no test, F-483", as the review's finding 9 corrected F-455. The tests exist (`compiler/codegen/NarrowingBridgeOrderJUTest.java`, `GenericFinderOrderJUTest.java`). Added words: Q2.

### C12, F-240: pass

Weight none. Unchanged by the round.

### C13, F-250: pass

The history sentence on the library edits cut by Q6; the provenance names the task and why the reader acts the same; the writer's search found only reports and histories.

### C14, F-268: pass

Weight none. One subject; limits marked "read in … and not run"; rows by number with words. Its quoted 'Not in the trait table: CompilerLibrary.Array1' is this entry's own case (an `extends` clause), not R-1087's message (a return type, `Array2`).

### C15, F-294: pass

Weight none. One subject; "the curator's to decide" is the form the rule gives; evidence stated.

### C16, F-318 split into F-486: pass

The two sentences on a more specific top-level function, their two refusal tests and two Detail sections moved to F-486. The pointers to F-318 that `facts-extract.sh 'F-318+'` lists (F-252, F-257, P-160) mean the own-generic reading that F-318 keeps. Added: "A top-level function more specific than such a method is refused at load (F-486, …)", Q3.

### C17, F-325: pass

Weight none. One subject; rows by number with words; source and tests named.

### C18, F-333: pass

Weight none. One subject; the added sentence cites its five lines and the probe's sections; the probe's run stated as such.

### C19, F-339: fail

- **fidelity.** "Limits, against the one library: at a call among two or more declarations, at a join and at an array literal's element, the checker types a folded quotient as a `QQ` value" narrows R-1452's "at a call" and leaves out the row's own generic call at one declaration: "`two(7/2, 2.5)` for `two[\T\](a: T, b: T)` … on climb batch 40b's merged code … 'two(7/2, 2.5): QQ'" (row 1452's notes). owed.md's C19 gave the same narrowing. Correction: "at a call among two or more declarations or at a type parameter, as `two(7/2, 2.5)` for `two[\T\](a: T, b: T)`, at a join and at an array literal's element".
- R-1456's limit matches its row. Added: the limits sentence, Q2.

### C20, F-341: pass

R-1453 kept once, under "Limits". Nothing added.

### C21, F-350: pass

The step's figures cut to F-489. Added: "Compiled, a group makes a task object for each arm after the first, forked or not, so a split makes them also at one thread (their share of microGPT's step: F-489, …)", Q2; it follows the entry's own `genParallelExprs` sentence and [S2]'s "a task object for each split, also at one thread, where none is forked".

### C22, F-354: fail

- **fidelity.** The new opening, "… and no run has compared the compiles of one source by two builds", and "A change of the compiler makes a second build, so a comparison of jars across it rests on no measurement" are false as stated. Probe Y compared two builds' compiles of one source: "base build's jars against this tree's jars: 558 equal, 32 differ", and concluded "no two builds of different code give comparable jars" (`compile-ladder/plan-31/probes/probe-y.md`, section 6, which the old Detail cited and the round cut). What holds is bounded by the code: since R-996's orders were fixed (the build of `5b42143876`), no run has compared two builds. owed.md's C22 ground, "'cannot show' stands on no measurement", is the same error. Correction: the opening keeps its first claim; the body says that before R-996's fix two builds' prelude jars differed in 32 of 590 classes (probe Y), and that since the fix no run has compared two builds, so the tests are the check; probe Y's Detail section comes back.
- The rest stands: the evidence "measured once, … the build of `5b42143876`, … with no class differing" matches [S58]'s table ("final, the build of `5b42143876` … 0 … 0"); the one-build counts are a count's earlier values (Q6). Added: the "second build" sentence, Q2 once corrected; the Evidence sentence, Q4.

### C23, F-356: pass

"The compiled step agrees in direction (F-489, …)", Q1, as [S2] says it.

### C24, F-358 split into F-460: pass

The 64 % with its figures and its section moved to F-460; P-183's timing and the step's 3 % cut as held by F-460 and F-489; "Boxing does not explain that distance" untouched. Added in F-358: the pointer sentence to F-460 and F-489, Q3 (without it "No share of this loop was measured" reads as no share anywhere). Added in F-460: "Before the change, measured in pairs …, the checks took 64 % of `TxArray`'s loop …", Q4; its Detail section, Q4.

### C25, F-364: pass

"and the flat program has no clause-form sum (F-59)" cut by Q6, with the task and reason in the provenance.

### C26, F-368: pass

Weight none. One subject; P-185 with its words; rows with their symptoms; tests named.

### C27, F-372 split into F-483: pass

F-483 holds `plainReceiver`, `toMethodArrows`, `XXXSelfTypedDottedReceiverRefused` and R-1438. Added words: "elsewhere, F-483, a dotted method's signature in the overloading check", Q1.

### C28, F-376: pass

"no compiled run reaches such an arm", beside walk's run of the `bool` arm.

### C29, F-380: pass

The three steps from before rung N are gone; the rule with its fallback is rung N's (`rung-checker-numerals-meeting/REPORT.md`, rows R-1379 and R-1415: `CoercionOracle.rejects`, "a tie of a numeral's conversions, as 2.5's into `QQ` and `RR64`, read at its default"). The `typecase` example now matches its test (`compiler_tests/TypecaseSelectorNumeralBesideValue.fss`: a `String` beside `1`, the `ZZ32` clause). Added: the rule sentence, Q2; "So numerals alone meet at their narrowest default.", Q3; the tie sentence, Q2; the fallback sentence, Q2; R-1452's sentence, Q2; the libraries' scope, Q2. The type parameter's cases are C46's failure.

### C30, F-433: pass

Weight none. One subject; R-470 and the choice by bounds with their tests. Its "which no tuple type meets" lost its ground with C47's cut; see C47.

### C31, F-436: pass

The opening states what the two claims share; the two claims open the body word for word. Added: "Evidence: observed in the tests named, and read in `CodeGen`.", Q4.

### C32, F-443: fail

- **fidelity.** "A run gives another value where an object reaches a trait's more specific overload through a supertrait not its first: it runs the wider body (R-1457; F-490)." drops the condition of its ground. R-1457: "runs the wider body where a call reaches it at the wider declaration from another component"; F-490: "a dotted call through the wider trait, or a functional call from a component whose own dispatch method lacks the narrower declaration. Within the component that declares both, … a functional call is right." owed.md's C32 gave it without the condition. Correction: "where a call reaches the object at the wider declaration's method, a dotted call through the wider trait or a functional call from another component, it runs the wider body (R-1457; F-490)".
- R-1436's, R-1459's and R-1458's clauses match their rows. Added: R-1436's and R-1459's departures, Q2; R-1457's sentence, Q2 once corrected; "MicroGPT's three programs stop at such walls (F-491, …)", Q1; R-1458 among the refusals, Q2; the three Detail sections, Q4.

### C33, F-448: pass

R-1452's limit matches its row (`b: RR64[2] = [1/2 1]` refused). Added sentence: Q2.

### C34, F-450: pass

C4's landed form moved to F-487. Added words: "whose views and Adam differ from this copy's (F-487, decision D's programs)", Q3.

### C35, F-453: pass

Weight none. One subject; R-1437 with its words; tests named.

### C36, F-455: pass

The restatements of F-483 and F-354 cut to pointers with their words, Q1; the tie's refused test's section left with F-483.

### C37, F-456: pass

R-1460's mechanism and F-489's share cut to "The call makes its instance table afresh at each call, so every call misses (R-1460); its share of microGPT's step: F-489, …", Q1.

### C38, F-474: pass

R-1436's cause and the two rows' messages cut to the symptoms with their rows; "the substitution read in the code" leaves the evidence with the cause. Nothing added.

### C39, F-477 / C40, F-478 / C41, F-479: pass

Weight none. Each holds one subject, states its evidence ("observed in tests"; "Measured on `2bf480581b`"; the probe "not run again" said so), names no skill and quotes no row's message.

### C42, F-481 / C43, F-482: pass

The code before the fix cut to the history. Nothing added.

### C44, F-483: pass

Added: "Evidence: the refusals observed in the tests named, and the members read in `OverloadingChecker.scala`.", Q4.

### C45, F-484: pass

"walk refuses such a program at load" for the history wording; added Evidence, Q4. F-416 holds the member's scope, so no merge.

### C46, F-485 merged into F-380: fail

- **subject.** The merge writes a type parameter's cases into F-380, whose opening covers "the results of its join, or the elements of its array literal": "at a type parameter that a typed value fixes beside the numeral, the union instance stands and the value stays unconverted (R-1444)" and "Typed values alone meet by the rule too in an array literal and at a type parameter, so a `ZZ32` and a `ZZ64` meet at `ZZ64`". F-73, whose opening is "The compiled checker infers a generic call's static arguments with coercion", states both: "At a type parameter that a typed value and a float numeral fix, … the union instance stands and the value stays unconverted, as `firstA(k, 2.5)` … (R-1444)" and "Typed values alone of different number types meet as a type parameter's arguments do, … instantiate at `ZZ64`". F-73 also restates F-380's fallback, "Where the rule finds no type, each numeral takes its default beside the typed value.", right after its pointer to F-380. Two homes for each claim. Correction: F-380 keeps the rule, its scope sentence with "(F-73)", and its join and array-literal cases, and cuts "at a type parameter …, the union instance stands … (R-1444)" and "and at a type parameter" to "(a type parameter's case: F-73)"; F-73 cuts its fallback sentence, which its pointer to F-380 covers.
- The merge itself is done: `record.apply` holds "merge F-485 into F-380" with F-380's new line; no entry pointed to F-485 (`facts-extract.sh 'F-485+'`).

### C47, F-486 split into F-252 and F-258: fail

- **fidelity.** "Limits: beside a library trait's method such a function loads, and a call runs the method (R-1425), since walk checks a program's operator against the library's only on an empty cache (R-342)." The old text gave the cache as a second claim ("and walk checks …"); "since" makes it the cause. R-1425's notes give two conditions: "Walk checks a program's declarations of a library operator name against the library's only where the program declares two or more of the name, and only on a cold cache (R-342)". A program with one such function loads on an empty cache too. Correction: "beside a library trait's method such a function loads, and a call runs the method (R-1425)", the R-342 clause kept as its own limit with its words, or cut; no cause stated, which the row holds.
- **subject.** "a top-level function that overlaps a self-typed trait's functional method, with neither more specific and no declaration at their meet, loads (R-1446)" is not covered by F-486's opening, a function more specific than a method. Row 1446 is `glom(x: Ww, y: Any)` beside `trait AddG[\T extends AddG[\T\]\]`'s `glom(self, other: T)`: a declaration without static parameters beside a generic trait's functional method, judged by the Meet Rule, which is F-252's opening after the move. Correction: the limit moves into F-252, after "A declaration without static parameters beside such a functional method is read …".
- **fidelity.** The cut of R-470's walk half "since F-433 holds it word for word" lost its ground: F-486's "writing `(String,Type)` for `BIG {}`'s `T extends StandardTotalOrder[\T\]` (`Library/Set.fss:110`), a bound that no tuple type meets (`Specification/basic/types-vals-vars.tex:327-340`)". F-433 has only "the library relies on that at a tuple type (`Library/Set.fss:86`, `:110`; `tests/ReflectTest.fss:175`), which no tuple type meets", with no bound and no source; no FACTS entry now cites those specification lines. Correction: F-433's clause names the bound and cites `Specification/basic/types-vals-vars.tex:327-340`.
- **coverage.** F-257 lists "the cases that four entries give" in which walk reads a pair on its declared domains, with F-252 as "two declarations with static parameters of their own (F-252)". After the move F-252 also holds two generic traits' functional methods and a declaration beside a generic trait's functional method. owed.md lists no change to F-257; the entries writer named it under "Decisions not taken" and left it. Correction: F-257's F-252 item names the three cases.
- The moves are done: F-252 and F-258 hold the moved sentences with their tests and the W1 report's and `SKEPTIC.md`'s sections; every test of F-486's old list is cited by an entry (F-252, F-258, F-433, F-474, F-376, F-486); the bare list of limits went to the history, R-1393 in F-446, R-1395 in F-250, R-1445 in F-474, R-1367 in F-376. Added sentences: F-486's "The trait may have static parameters or none.", Q3; the refusal's message and the Return Type Rule's case, Q2; the limits, Q2 once corrected; "How it works", Q2 (where to change the check); Evidence, Q4. F-252's two moved sentences, Q2. F-258's moved sentence, Q2.

### C48, F-487 split into F-58: fail

- **fidelity.** F-487's Evidence, "observed in runs of `explorations/coordinator/tools/mg-run.sh`, its full form, and `explorations/run-c5/fable/walk.sh ... MicroGptAgainstC4` on `cbcf11f28c`", covers the walk checks only. Two claims are read in the code and their kind is not stated: "In C4 the views are a chain (`view`, `next`), Adam is a top-level function, and the training loop is `Gpt`'s method `train`" (true: `explorations/run-c4/src/MicroGptFlat.fss:45-47`, `:68`, `:82`) and the vocabularies' index and ring bounds and sized declarations. Correction: Evidence adds "C4's form and the vocabularies' declarations read in their source", with the lines.
- The split is done: F-58 holds the sites and the limit behind R-1441; "no compiled run was measured", false since F-491, is a pointer to F-491. Added sentences: C4's form, Q2; the vocabularies' sentence, Q2; the two pointers, Q1; the Limits sentence, Q2; Evidence, Q4.

### C49, F-488: pass

The opening keeps the step's time; the four-thread times stay in the body beside "Where the time goes: F-489".

### C50, F-489: pass

The scratch leaf's sentence cut with its section; `PLAN.md:125` cites the report's section 8. The sentences moved from F-11 are under C1.

### C51, F-490: pass

Weight none. One subject; the general mechanism is a fact that R-1457 and R-1435 rest on; rows by number with their words; evidence with `javap`.

### C52, F-491: fail

- **direction.** F-491 restates two rows' messages: "'Can't assign indexed with bounds …' (R-1435; …)" and "'Unable to read serialized data for MicroGpt⚙$juxtaposition…' (R-1436; …)". Row 1435's and row 1436's claims hold both; C38 cut the same message of R-1436 from F-474. Correction: "C4 stops in its first step at `FlatArrays.fss:123`, the `[:] :=` of the rank-3 product `qh kh^T` (R-1435; …)" and "C5 dies at `Blocks`' generic functional `juxtaposition` called in `Gpt.step` (R-1436; …)".

### C53, F-492 / C54, F-493: pass

The rows' messages cut to the rows.

### C55, F-494 removed: fail

- **coverage.** `INDEX.md:798` still names the removed entry: "nothing recommended (F-333, F-494)". owed.md's C55 gave its repoint to the entries writer, whose home INDEX is not, and C99 gave INDEX no writer; the entries writer left it, with that reason. Correction: the routing writer repoints `INDEX.md:798`'s "F-494" to "R-1459".
- The removal stands: every claim is R-1459's, two contradicted the row, and F-443 names R-1459 (C32).

### C56, F-495: pass

Weight none. One subject; "inferred" marked; observed once on `eaf3b4ebc5`.

### C57, F-496: fail

- **direction.** "`ExportVarRungX`, refused at name binding, 'Variable 'shared' not found.', since the one library declares a function `shared` (`Library/FortressLibrary.fsi:45`) beside the program's exported variable: R-343's collision" restates R-343's message and cause, which row 343's notes hold word for word ("Compiled under `FORTRESS_LIBRARY=one` too: `compiler_tests/ExportVarRungX`, 'Variable 'shared' not found.'"; "the library's function `shared` (`Library/FortressLibrary.fsi:45`)"). Correction: "`ExportVarRungX`, refused at name binding by R-343's collision of an exported variable with the library's `shared`".

## POSITIONS

### C58, P-17: pass

- Decided, before and after: "Unboxed doubles and arrays of unboxed doubles are required: without them the revival misses its point." Why, before and after: "a language meant for high performance cannot box its numbers." Where it applies, before and after: "Today the code generator boxes every number: an `RR64` value is an object of the class `FRR64`." and "How arrays store doubles, as `double[]`, is P-84's decision." What it requires: the same.
- The cut, "and in microGPT's compiled step box construction takes 10 to 15 % of the sampled time and the boxes are about half of the bytes allocated", leaves "(F-11 holds the measurements)" true after C1. The Java models' figures stay, a choice that the report names with its reason. `words-subset.py`: 0 add words.

### C59, F-342: pass

R-1449's limit matches its row. Added sentence: Q2.

### C60, P-185: pass

- Decided, before and after: "An array literal's written static arguments may give its element type alone, as `[[\RR64\] 1 2 3]`, or the array type's whole list, … where the list's lower bounds and sizes match the literal's own." Requires, before and after: "Walk and the compiled checker are to accept the same forms." Applies, before and after: walk and the compiled checker.
- Cut: "The compiled checker refuses the element-type form (R-1410).", false since R-1410's fix (`3b3156b10`; F-448), the fewest words.

## The gap ledger

### C61, rows 1436, 1457 to 1460, 1063, 1441, 290, 291, 1202: pass

Weight none; `ledger.py landing-check 0f595ad34`: no finding (mech-1).

## PLAN

### C62, `PLAN.md:48`: pass

The batch's line is in PLAN-history, with the landed line "- **Climb batch 40b**, phase 4's 31st batch, landed 2026-12-11 at `f0dc7e8ab`; its review is `reviews/batch-40b-review.md`.", in the form of earlier landings (PLAN-history at AT, `:4840`, `:4912`); the rungs, the 40 rows, R-918's and R-1427's wait and C94's lines are named. PLAN keeps no line of the batch in its phase.

### C63, `PLAN.md:12`: pass

Moved; the new "Next." is the review's steps due and its first walls (F-491); his go of 15:07:33 UTC on 2026-12-09 is said to cover the two runs, so the launch takes his go.

### C64, `PLAN.md:10`: pass

### C65, `PLAN.md:9`: pass

"the APL program, C4 and C5 took 47, 42 and 33 s" matches the gate's `summary.txt` (`MicroGptAplQuick` 47, `MicroGptFlatQuick` 42 with `jvms-beside=1`, `MicroGptQuick` 33); item 657 named; F-491's walls stated.

### C66, `PLAN.md:46` / C67, `:53` / C68, `:55`: pass

### C69, `PLAN.md:82`: pass

The closed rows' clauses removed (R-1372, R-1373, R-1374, R-1375's older clause, R-1378 to R-1382, R-1391, R-1395's checker half, R-1396, R-1404, R-1411, R-1415, R-1416, R-1428); R-1441 traced; R-1436's clause moved in.

### C70, `PLAN.md:83`: fail

- **coverage.** The new `PLAN.md:82` (Walk) keeps the clause of R-1399 and R-1400, both on owed.md's list and both fixed (`6c678da92`; their tests promoted, `ProjectFortress/tests/FoldedQuotientAtParameterWalk.fss`, `NumeralJoinQuotientWalk.fss`): "a folded quotient at a parameter of `RR64`, refused, and an `if` of `1` and `7/2`, which keeps the `ZZ32` 1, their expected failures `tests/XXXFoldedQuotientAtParameterWalk.fss` and `XXXNumeralJoinQuotientWalk.fss` (W.skeptic.5, …), beside R-1374, the checker's argument case." The clause names no row number, and the routing report does not name it. Correction: remove the clause, word for word into PLAN-history.
- The rest is done: R-1376, R-1384 to R-1386, R-1392, R-1405, R-1412, R-1413, R-1423, R-1424, R-1429 and item 539's clause removed; R-1367 narrowed to `XXXGenericArmOprWalk.fss`, which exists; R-1427's wait replaced, as row 1427's notes give it; items 34 and 461 stay (the LOOK line).

### C71, `PLAN.md:84`: pass

R-1430's "unchanged" is row 1430's note ("Unchanged by 5fbd97a3cc"); R-1460 and F-456 for S.worker.3's table; R-1435 traced to R-1457.

### C72, `:85` / C73, `:86` / C74, `:87`: pass

### C75, `PLAN.md:77`: pass

Weight none; the LOOK line `PLAN.md:76` stays with this reason.

### C76, `:64` / C77, `:97`: pass

`PLAN.md:83` holds R-1354's settled clause.

### C78, `:105` / C79, `:107` / C80, `:108` / C81, `:109`: pass

"since no size forces it" is the record's own words (`climb-batch-40b/RECORD.md:194`; the review's "For your sight (P-87)").

### C82, `PLAN.md:158`: pass

Answered: his direction of 19:1x UTC on 2026-12-10 and P-87, built by rung Z.

### C83, `:126` / C84, `:137`: pass

Item 523 is in (a), "Settled 2026-12-08 by the triage"; item 524 is under "Before microGPT runs fast".

### C85, C86: pass

Weight none.

### C87, the other lines: fail

- **coverage.** `PLAN.md:111` (`:112` at AT): "P-85's three questions, open with no default, return after the switch-over with decisions A, B and D". Decision D no longer returns after the switch-over: P-87 gives it now and rung Z built it, as the routing writer's own `:104` says ("Decision D came first"). C87 says the line holds; the routing report sees it and leaves it. Correction: the routing writer narrows it to "with decisions A and B (decision D came first: P-87, rung Z)", the earlier line to PLAN-history.
- `:128` is C1's failure. The other lines hold.

## The review queue

### C88, item 634: pass

Rewritten to the array design; "Landed: decision D, by his answer (P-87); for the array design, nothing. No default on record."; its "Needed by" marked as set by the workflow.

### C89, item 320 / C90, item 522 / C91, item 422 / C92, item 651: pass

### C93, item 657: pass

Filed in (b) and in the head's new group with its count (29 open; `queue-check.py`: pass). What is asked, the three ways, "Default: (a), as landed", which is P-30 as written, and "Needed by: the next landing's commit stage, which runs the walk check (set by the landing workflow)". Its figures match the gate's `summary.txt` and the review's finding 1.

### C94: pass

Weight none; named in PLAN-history's landing line.

## INDEX and the other notes

### C95, `CLIMB-BATCH-40.md:1113`: pass

The five entries' fates match `facts-extract.sh 'history:F-457'` and the others.

### C96, `:599`, `:775` / C97, `:498` / C98, the meeting rung's `REPORT.md`: pass

C.worker.4's grep found no JUnit test of the place order before run 2 (`climb-batch-40b/RECORD.md:264`).

### C99, INDEX: pass

Weight none; `:798` is C55's failure.

## For the coordinator

### C100 to C127: pass

Writer none: skill passages, process findings, the base build, housekeeping, the boot note and the held list are the coordinator's. Each line holds its ground.

## The entries writer's "Not in owed.md"

- F-489, the bytes a step: pass. Kind the pass; ground [S1], `microgpt-compiled/REPORT.md:29` and `:195`.
- F-486, the bare list of limits: pass. "A bare list of numbers goes to the history"; R-1394 and R-1360 are in their rows.
- F-252's opening: pass. "a declaration beside" covers the moved pairs.
- F-380's example: pass. `TypecaseSelectorNumeralBesideValue.fss` is a `String` beside `1`.
- F-354, "does not vary": pass.
- F-474, "the two calls": pass.
- F-58, the restated C4 count: pass.

## The routing writer's "Not in owed.md"

- `PLAN.md:165`, item 13's fork 5, answered and moved: fail. **coverage.** The move leaves item 13's head stale: `PLAN.md:157`, "13. The array questions of phase 5, six forks in the order the clean list gives", and `:111`, "in the six forks of PLAN item 13". Correction: "five forks", or "the forks below", in both, the earlier text to PLAN-history.
- `PLAN.md:156`, the heading of item 103: pass.
- `PLAN.md:355`: pass.
- `PLAN.md:188`, judge-gate.3: pass. `git log` gives `0f595ad34f` as the script's last change.
- The new line of "Work that can start now", review.1: pass. Ground: `climb-batch-40b/RECORD.md`, "Left for the coordinator", and the review's process finding 3.
- Item 37: pass. Decision D answered (P-87) and built; the element width and decision A stay open.

## A writer's change that no list names

- `PLAN.md:11`, "Landed.": fail. **coverage.** "thirty-one batches, … to climb batch 40's run 2, climb batch 40b (`f0dc7e8ab`, 2026-12-11)" is in neither owed.md nor the routing report (PLAN-history's landing note names it). The text is right. Correction: the routing report names it under "Not in owed.md", kind built, ground the landing at `f0dc7e8ab`.

## mech-1.md

No check fails ("Every check passes."). `plan-moves.py`'s two LOOK lines, `PLAN.md:76` and `:82`, name items 34 and 461 as the triage's answer: C75 and C70 give the reason that they stay. `lengths.py`'s growth is reported, not failing. Three failures above pass every mechanical check: `check-index.sh` and `record.py check` do not read an INDEX line's entry numbers (C55), and `plan-moves.py` reads no stale clause inside a line that stays (C70, C87).

## Totals

Blocks: 127 changes, 7 entries lines and 6 routing lines not in owed.md, 1 change that no list names. Passed: 115 changes (counting C39 to C41, C42 and C43, C53 and C54, C66 to C68, C72 to C74, C76 and C77, C78 to C81, C83 and C84, C85 and C86, C89 to C92, C96 to C98 and C100 to C127 each), 7 entries lines, 5 routing lines. Failed: 12 changes (C1, C19, C22, C32, C46, C47, C48, C52, C55, C57, C70, C87), 1 routing line, 1 unnamed change.

Failures by class, 17 in all: coverage 7 (C1, C47 for F-257, C55, C70, C87, item 13's forks, `PLAN.md:11`); fidelity 6 (C19, C22, C32, C47's R-342 cause, C47's lost bound, C48); subject 2 (C46, C47's R-1446); direction 2 (C52, C57); form 0; routing 0.
