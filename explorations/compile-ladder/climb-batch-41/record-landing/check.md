<!-- The record-landing checker's verdicts for climb batch 41 (base 76ef521a45, landing b8fccfd90d, worktree at aab44a09c): for each change of owed.md and each line of the writers' "Not in owed.md", pass or each failure with its class, passage, source and correction, then mech-1.md's failures. -->

# The check of the first round, climb batch 41

Read: `owed.md`, both reports, `record.apply`, `rows.rewrite`, `mech-1.md`, and `git diff aab44a09c -- explorations/` (PLAN-history's moves by their reasons). Entries compared word by word with their lines at `aab44a09c`; sources opened where a change adds a claim (the review's section 6 and Part 1, RECORD.md, G's, C's and T's reports and `SKEPTIC.md`s, `gate/summary.txt:169-181`, rows.md). "Added: ... Qn" names each sentence that the round added and the question of "What an entry is" that keeps it.

15 failures: coverage 2, fidelity 8, form 4, subject 0, direction 0, routing 1.

## The entries that the batch added or changed: the pass

### C1, F-11: pass
The pointer "(F-501)" stays; the line is C44's.

### C2, F-18: pass
One subject (the class loader's instantiation), opening one sentence, evidence with its kinds, no skill, no status.

### C3, F-53: pass
Not changed by the round; the gate's figures unchanged.

### C4, F-58 split into F-487: fail
- **coverage.** The split leaves a pointer that still means the moved claim at F-58. Passage, F-450: "C4 itself carries decision D's sized form (F-58), whose views are a chain". Source: F-58 no longer holds decision D's sized form; its sentences on the vocabularies' sized declarations moved to F-487 (`record.apply`, F-487: "The vocabularies write the index bound ... (decision D, P-87)"); `facts-extract.sh 'F-58+'` lists F-450 among the entries that point to F-58. Correction: repoint that one pointer to "(F-487, decision D's programs)". F-450's other pointer, "as C4 in decision D's form has none (F-58)", means the error count and stays.
- Otherwise pass. Added in F-58: "The checker accepts the whole APL program, with the form in which its grammar writes each binding statement ... (F-493, ...)" Q2; the evidence sentence, observed in the link and in the gate's compiled check of `b8fccfd90d`, Q4. Added in F-487: the vocabularies' sentence, Q2; "Under the compiled checker ... neither program has an error site (F-58, ...); their compiled runs are F-491's (...)" Q1. The APL program's one site and R-1441 went to the history.

### C5, F-70 (and C36's receiving part): fail
- **fidelity.** Passage: "Tests: `compiler_tests/MethodStaticArgsBoundNamesOther*`, which accept a dotted call whose written arguments meet their bounds; at a top-level call, ..., observed in their runs on `8d32d70a88`." Source: the line at `aab44a09c`, "Gated by `compiler_tests/MethodStaticArgsBoundNamesOther*`". The dotted call's tests lose their kind, that the gate runs them, and the closing "observed in their runs on `8d32d70a88`" now reads as if it covered them. Correction: "Gated by `compiler_tests/MethodStaticArgsBoundNamesOther*`, which accept ...; at a top-level call, the four `XXX` tests, observed in their runs on `8d32d70a88`."
- **form.** Added sentence, question 1: "and so is a written argument that breaks the function's own `where` constraint, which the function's arrow carries as a bound" restates F-250's "A static argument written at a top-level call is checked against that bound, so `g[\String\]("s")` is refused (`compiler_tests/XXXStaticArgWhereTopLevelCall`)", and both entries cite the same test. Correction: one home. F-70 keeps the claim with its test, and F-250's sentence becomes a pointer, "a static argument written at a top-level call is checked against it (F-70, the bound check at a call)", named in the report as the sort's omission on C11. Or F-70's clause becomes "and so is a written argument that breaks the function's own `where` constraint (F-250, a `where` constraint read as a bound)".
- Otherwise pass. Opening widened (ground C5); the limits, Q2; the tests, Q4. R-1465 holds "at a top-level call" (row 1465's `pick[\String\](b, "s")`).

### C6, F-83 split into F-91: pass
Added in F-91: "`narrowToRange` completes an implicit strided subscript `[:b:c]` as `l:b:c` from the axis's left end ... (`leftCompleted`)" Q2; its test and detail, Q4. F-83 keeps a pointer with words, Q1. The search found no entry that points to F-83 for the subscript (`F-83+`); `sources.md`'s line is a skill's record of its moment.

### C7, F-99: fail
- **form.** The commit that bounds a one-time measurement is dropped. Passage: "too small once for R-640's forked recursion at four threads, a failure that no longer reproduces (R-640)". Source: the line at `aab44a09c`, "at `76ef521a45` does not (12 of 12 pass ...)"; row 640, "At 76ef521a45, 12 of 12 pass". Without the commit, "no longer reproduces" states a present that no run shows. Correction: "too small once for R-640's forked recursion at four threads, a failure that did not reproduce at `76ef521a45` (R-640)". The run counts stay the row's.

### C8, F-133: pass
Added: "Open defect, read in the code and shown by no run: the strided split's midpoint, `midAmt = ...` (`Library/RangeInternals.fss:1580`), can leave `ZZ32` ..." Q2. It holds against G's `REPORT.md`, section 11: "can leave `ZZ32` for a span beyond it with many elements; no run shows it". The R-1474 sentence is cut to its symptom and the row.

### C9, F-135: pass
The class names went to the report; the claim and its kind ("seen in that rule's run ... inferred from its name") stay.

### C10, F-240: pass
Not changed by the round.

### C11, F-250: pass
One subject, no skill. Its top-level sentence is the other half of C5's form failure.

### C12, F-256: pass

### C13, F-291: pass

### C14, F-302: pass
One subject, no skill. "now" and "no longer follows" contrast the value-object box with the trait-era measurement that the entry reports, question 3.

### C15, F-333: pass
"at one thread" restores F-497's scope.

### C16, F-350: pass
The knob's particulars and walk's numbering are cut to pointers with words (F-506, F-505); F-505 holds the citations and `tests/DrandomScheduleFreeWalk`. Added: "The two paths' trees of tasks, and so their draws, differ (F-505, the pedigree that the draws read)." Q1.

### C17, F-354: pass

### C18, F-356: pass
The opening and the conclusion are narrowed to the measurement's grains. Added: "...and its range at that knob (F-350, the forks), so of the model's cases the one stopped at blocks of 16 is the nearest to the library's shape, by reading." Q3, its kind stated.

### C19, F-358: pass
The pointer "(F-498)" stays, rewritten with C47.

### C20, F-433: pass
Repointed to F-70 with its subject; "now" cut.

### C21, F-443: pass
The false sentence is removed. The provenance names the search (`F-443+`, `git grep`) and the reader's task.

### C22, F-456: pass
Added: "read in the code (`CodeGen.openedSizeTable`)" Q4. "Open defect, read in the code and shown by no run: a later arm that the code generator compiles twice ... holds two copies of a call site's table ...; they hold the same instances, so only the table's cost doubles." Q2; T's `REPORT.md`, "Defects and their homes", item 5, holds it. "at `8f138278c7`" replaces "before this".

### C23, F-474: pass

### C24, F-487 split into F-58 and F-491: pass
The false compiled limit is cut; the checker count is a pointer to F-58 and the compiled runs a pointer to F-491. No entry points to F-487 for a moved claim (`F-487+`; PLAN.md:54 and :108 cite it for decision D, which stays). The evidence adds its kind, "observed by", Q4.

### C25, F-489: pass
The citation is to the measured commit's lines.

### C26, F-490: pass

### C27, F-491: pass
Added: the opening, at the landed tree, ground `gate/summary.txt:175-181`; "Each program compiles, links with no error and runs with no workaround." Q2; "C4's full check also runs compiled, 40 of 40, and C5's quick check also at four threads." Q2, its trees in the evidence; the limit, Q2, ground the review's finding 7; the evidence, Q4, bounded by `b8fccfd90d`. The walls per tree went to the history.

### C28, F-492: pass
The defect moved to "Limits", Q3; the pointer takes F-491's new words.

### C29, F-493: pass
The defect moved to "Limits"; the cause is cut to the row (R-1468's notes hold `NodeReflection.java:224-238`). "so a second program of the APL grammar's form is refused" is the row's claim, Q2.

### C30, F-497: fail
- **fidelity.** A condition is lost. Passage: "At one thread neither way is faster than the boxed store beyond the rounds' spread in any session, and one is slower in one". Source: the line at `aab44a09c`, "or 9 % slower (the store in the field, C4, one session, every round)". "one is slower in one" names neither the way nor the program, and drops "every round", which separates this result from the spread. Correction: "..., and the store in the field is slower for C4 in one session, every round". The percentage can stay in the report.
- Otherwise pass. The other timings are cut to the report (question 5), and F1's one definition is kept here.

### C31, F-498: pass
F1 is now a pointer to F-497, Q1. The curator's choice names its report section.

### C32, F-499: pass

### C33, F-500: pass

### C34, F-501: pass

### C35, F-502: pass

### C36, F-503 split into F-70: pass
F-503 keeps the substitution and the renaming apart. Added: "The checker's check of a written static argument against its bounds is F-70's (the bound check at a call)." Q1. "Open defect, read in the code and shown by no run: `instantiateMethodApart` (`STypesUtil.scala:2227`, R-627's renaming apart) builds its renamed static parameters with `NF.makeStaticParam`, which drops their lower bounds." Q2; C's `SKEPTIC.md`, section 3, holds it. The C5 evidence is a pointer to F-491. F-474's "how the checker keeps the names apart: F-503" stays right.

### C37, F-504: pass
Added: "Open defect, read in the code and shown by no run: `Transform.forExit` ..." Q2; A's `SKEPTIC.md`, "What I checked", item 4.

### C38, F-505: fail
- **fidelity.** Passage: "`other_compiler_tests/deterministicRandomTest` prints 'Returned : 521.7676945254582' and 'Returned : 21' with the knob at 1, at one thread". Source: G's `REPORT.md`, section 6, item 4: "old code 'Returned : 521.7676945254582 Returned : 21 PASS' at one thread, new code 'Returned : 463.24514346229864 Returned : 15 PASS' at one and four threads". The 1-run is the base's code, whose prelude ran two elements in sequence. No run of today's code at `FORTRESS_LOOP_CHUNK=1` is shown, yet the present tense lets a reader conclude one. Correction: "printed ... on the base's code, whose `parloop` ran at most two elements in sequence, as the knob at 1 gives, at one thread, and prints ... at the knob's default of 16, at one thread and at four". Choosing the base's value at one thread only is right.
- Otherwise pass. Walk's numbering citations are received from F-350; the detail is added, Q4.

### C39, F-506: fail
- **form.** Added sentence, question 1. Passage, the evidence: "C4 17.53 and 18.97 ms against 12.73 and 14.35 ms at one thread". Source: F-488 now holds F1's one-thread step, "12.7 to 14.4 ms in C4 and 12.9 to 14.1 ms in C5 at one thread, in two sessions". Two entries hold the same figures. Correction: give the four-thread figures against the one-thread step by pointer, "C4 17.53 and 18.97 ms at four threads, slower than its one-thread step on F1 (F-488, the compiled step's time), and with the product as one leaf 12.82 against 10.61 ms". Or move the step's four-thread figures to F-488 and leave F-506 the limit with a pointer.
- **form.** The sort missed this in C39's pass. The entry measures against the base, as C40's ground says of F-507. Passage: "a parallel reduction over a strided range now adds each block from left to right where it split to single elements, so a floating-point result's last bits can differ from the base's (... is `1.0`, the sequential sum, where the base gave `0.0`)". Source: "What an entry is", an entry states the present; G.reserved.1 and .2. Correction: state what the result depends on now: a parallel floating-point reduction adds each block of at most the knob from left to right, so its last bits depend on the knob (the example `1.0`, the sequential sum, at the default; `0.0` where each block holds one element, as the scalar `0#4` at `FORTRESS_LOOP_CHUNK=1` gives). The base's value goes to the history.
- Otherwise pass. Added: the limit "the product's leaf in each dimension, as in the tree, is not timed at four threads, and with the speed probe's leaf ... slower at four threads than at one" Q2, against the review's section 6 table. "longer than seventeen elements" is corrected by `parloop`'s own sentence, Q2.

### C40, F-507: fail
- **fidelity.** Passage: "Draws, every value and the task trace equal those of the arm forked as a task, but for a nested later arm at one thread, whose trace names its copy's task class (`$task2` where the forked arm's trace names `$task1`)". Source: F-507's own opening and body, "where `forkIfProfitable` would not fork, always at one thread"; the base made each later arm a task, and at one thread nothing forks (T's `REPORT.md`, item 7, "where the base prints `$task1`"). At one thread the compared arm is made a task, not forked. Correction: "equal those of the arm made a task, ... (`$task2` where the arm made a task names `$task1`)".

### C41, P-84: pass
By the fewest words. Decision, reach and requirement unchanged. Before: "a loader that would, way A4 ..., runs as a scratch prototype and is no faster than the `double[]` store chosen in `PrimitiveArray`'s field (F-497)"; after: "..., is prototyped and measured (F-497)".

### C42, P-188: pass
"`CONVERSE` is the team's later word: " cut; the case's own grounds stay (the prelude's rename with its rule, the meaning of a converse). Decision unchanged.

### C43, P-189: pass
Cut only: "`SQCAP` is the team's later word: the" became "The". `words-subset.py`: 0 add words. His words and decision unchanged.

## Entries and lines that the landing made false

### C44, F-11: pass
Added: "`one_library_tests/OneLibraryRunMatrixProductLeaf` the library's matrix product (F-506, the grain knob), and C4's compiled quick check runs all three kernels in the program (F-491, ...)" Q2 (which test to trust). The test exists and links and runs under the one library.

### C45, F-455: pass
The negative claim becomes the dispatch with F-490's exceptions by pointer, Q2.

### C46, F-41: pass

### C47, F-358: pass
Added: "The shares of these costs are measured in other programs: ... (F-460; F-489; F-498)." Q3. "this loop itself" keeps the entry's claim.

### C48, F-12: pass
Added: "Boxing's cost is measured in other programs: in Java models of microGPT's kernels (F-11, the boxes) and in microGPT's compiled step (F-489, ...; F-501, ...)." Q3.

### C49, F-302: pass

### C50, F-65: pass

### C51, F-450: pass
As its ground. F-450's pointer to F-58 for the sized form is C4's failure.

### C52, F-488: fail
- **fidelity.** Passage: "On the scratch floor F1 (F-497, ...), which holds as patches the fixes of these walls, the table per call site (F-456), the arms run in line (F-507) and a product leaf at 16". Source: the review's section 6, "F0, the four wall fixes (K's R-1435, C's R-1436, A's R-1063 and R-1441)". "these walls" has no antecedent in the entry: the walls appear only later, in the limits, and only two of them. A reader cannot tell which fixes F1 holds. Correction: "which holds as patches the fixes of the programs' four compiled walls (R-1435, R-1436, R-1063, R-1441), the table per call site (F-456), the arms run in line (F-507) and a product leaf at 16". The limit's "a tree that holds these fixes" then reads right.
- Otherwise pass. The opening is narrowed to `8f138278c7`. Added: the F1 sentence, Q2; its ratio, 113 to 127, is F1's own rows (12.73, 12.86, 14.35, 14.13 against 0.113 ms), rightly not the sort's 89, which is "F1 at `whole`". "the steady step of a tree that holds these fixes in its code is not measured" Q2; the evidence and the detail, Q4.

### C53, F-32: pass
Today's count with its commit, 377 of 405 at `47804212ca` (RECORD.md:124, 'helper 377 glue 28 total 405'); "The other 28" holds.

### C54, P-186: pass
"covered", by the fewest words; the decision, its reach and its requirement unchanged.

### C55, P-187: pass
"had", the stale citation cut; decision unchanged.

### C56, P-188: pass
"spelled"; decision unchanged. Keeping the citation is the writer's stated choice, within the fewest words.

### C57, row 1471: pass
Read whole. The claim and the runs hold against F-505's limit (R-1471). "the curator decided that a draw depends on its task's place, not on the schedule" states P-187's decision in words, with no pointer. The mechanism (`BaseTask.java:108-111`) is the row's.

## PLAN.md and PLAN-history

### C58, PLAN.md:9, "Runs.": fail
- **coverage.** `plan-moves.py` lists the rewritten line to look at: "LOOK PLAN.md:9 ... it names items in (a) among open ones: 649". Neither `owed.md` nor `routing-report.md` gives the reason that it stays (the report's LOOK list names :12, :52, :83, :89, :114, :115 and :133 only). Correction: the routing report names the reason: item 649 is cited as its answer, the form of the check (`6151fdbc4d`), a settled rule beside the open items 657 and 662, as C81 and C82 give for items 34 and 461.
- Otherwise pass. 35, 30 and 24 s, 89 s and the compiled 50, 40 and 52 s match `gate/summary.txt:169-181`. The compiled sentence states the landed state and the owed full checks.

### C59, PLAN.md:10: pass

### C60, PLAN.md:11: pass

### C61, PLAN.md:12, "Next.", moved: pass
Built: the batch it named landed at `b8fccfd90`. The new line takes the review's steps due before the next launch. `/home/user/fortress-base41` at `734c73269f` holds climb batch 40b's code.

### C62, PLAN.md:42: pass
The sentence states what stands; whether the milestone is reached is left to the coordinator, as the ground says.

### C63, PLAN.md:46, moved: pass
Built: the target is reached at the landing (`gate/summary.txt:175-181`).

### C64, PLAN.md:48: pass
Cut to its open part; it joins step 2's steps, not a batch's line.

### C65, PLAN.md:50, moved: pass
PLAN-history opens with the landed line (phase 4's 32nd batch, `b8fccfd90`). The defaults closed as landed (X1 to X3, K1, C1, A1, T1, P1, P2, G2, G3, the nine reserved points) are the review's "Record defaults" (`batch-41-review.md:447`); G1 and R1 stay open.

### C66, PLAN.md:52, moved: pass
Every row it names is closed.

### C67, PLAN.md:53, moved: pass
Built: applied by `7e315dfe7e` and run at this landing.

### C68, PLAN.md:55: pass

### C69, PLAN.md:59: pass

### C70, PLAN.md:61: pass
The open part takes the owed run, expected 40, 40 and 14, and a new row if the APL program's full check fails.

### C71, PLAN.md:70: pass
Cut to its open part, with no clause on what closed.

### C72: pass

### C73, PLAN.md:88: pass
The R-1441 and R-1436 clauses are dropped; R-1465 and R-1468 stay.

### C74, PLAN.md:89: pass
R-470's walk half is joined under R-1467, with `ReflectTest.fss:175`'s respelling kept.

### C75, PLAN.md:89: pass
R-1462's clause holds against row 1462's notes ("the difference is in speed only, and no Fortress program can observe it"; the child's place).

### C76, PLAN.md:90: pass
The R-1460, R-1435 with R-1457, and R-1455 clauses are dropped; `PLACE_ORDER` is at `:1369-1377`; "or a repair on the merged tree" is cut.

### C77, C78, C79: pass

### C80, PLAN.md:93 and after: pass
A parser line with R-1470, its text from row 1470 and RECORD.md's P.worker.5; the report names the form as the coordinator's (C164).

### C81, C82, C83: pass

### C84, PLAN.md:114: pass

### C85, PLAN.md:115: pass
plan-change.md's false clause is not applied.

### C86, PLAN.md:130: fail
- **fidelity.** Passage, new PLAN.md:124: "The probes' floor F1, which holds climb batch 41's fixes as patches, gave 12.7 to 14.4 ms at one thread, about 89 to 127 times the Java step". Source: the review's section 6 table. F1's one-thread rows are 12.73, 14.35, 12.86 and 14.13 ms, which is 113 to 127 times 0.113 ms. 89 is "F1 at `whole`", the product as one leaf, 10.05 to 10.61 ms. The line pairs F1's milliseconds with a ratio that F1 does not give, and it contradicts F-488 (C52). Correction: "gave 12.7 to 14.4 ms at one thread, about 113 to 127 times the Java step". Or name the leaf: "and 10.1 to 10.6 ms with the product as one leaf, about 89 to 127 times in all".

### C87, PLAN.md:132: fail
- **fidelity.** Passage, new PLAN.md:126: "In a Java model of the model's step in the library's fork/join shape, that costs 19 to 80 times at the library's grains, and 1.4 to 4.8 times with the product stopped at blocks of 16 (F-356; ...)". Source: F-356 after C18, "ran 19 to 80 times slower ... at the measurement, the range split at 16 elements and the matrix product to single elements". The sentence once followed the split to single elements. Now "that" has no referent, and "at the library's grains" reads as today's knob, the misreading that C18 removed from F-356. Correction: "In a Java model of the model's step, the fork/join shape with the product split to single elements cost 19 to 80 times, and 1.4 to 4.8 times with the product stopped at blocks of 16, the case nearest the knob (F-356; ...)".
- Otherwise pass: the open part (P-186's second half, the knob's value at one and four threads, item 658) as the ground gives.

### C88, PLAN.md:133, moved: pass
Built: R-1460 closed by K (`c731a5355`).

### C89, PLAN.md:134, moved: pass
Built: R-1461 closed by T (`2afa47988`); R-1462 is on walk's line.

### C90, PLAN.md:135: pass

### C91, PLAN.md:136: pass

### C92, PLAN.md:137: pass

### C93, PLAN.md:142: pass
`RangeInternals.fss:21` holds the knob's read.

### C94, PLAN.md:203: pass
The line states row 640's present at `76ef521a45`.

### C95, PLAN.md:227: pass

### C96: pass

## The review queue

### C97, item 657: fail
- **fidelity.** Passage: "Rung G's leaf for the matrix product about halved walk's second step (`reviews/batch-41-review.md`, section 6, and Part 1, finding 1)". Source: the review, finding 1, "about halved walk's second step by a clock-scaled reading (section 6) (i)", and section 6, which compares two hosts (2.30 and 2.10 GHz) scaled by the clock and notes that "two hosts of one CPU family can differ beyond their clocks". The item drops the condition and the kind, so it reads as measured. Correction: "about halved walk's second step, by a reading scaled by the clock across the two hosts (inferred)".
- Otherwise pass. It stays open; the 89 s and the 97 s estimate are added; the review's way "kept open until a landing on the 2.10 GHz host" and its recommendation (a) are added; "Needed by" is kept.

### C98, item 662, new: pass
Filed with the question, ways (a) to (c), the default "(a), as landed", the cost, the home, "Needed by: the next landing's commit stage ... (set by the landing workflow)", and marked consequential. No answer of his on record.

### C99, item 660: pass
Stays open. "Landed" is now rung P's (a) with R-1469 `CONTESTED`. The second question has "no default on record; as landed, the draws depend on it". The new "Needed by" is set by the workflow. Its head line is C102's failure.

### C100, item 658: pass
Stays open, a consequential default, not his answer; "Landed" and the new "Needed by" are set.

### C101: pass

### C102, review-queue.md:3-23, the head: fail
- **routing.** A group heading is lost into item 660's line. Passage, new review-queue.md:33: "- **660.** Fork R1: ... Default: (a), as landed by climb batch 41's rung P; for the knob, no default on record, and as landed the draws depend on it. (PLAN, phase 4: the names batch, which moves the compiled path onto the one library, and its line "His answers needed before the switch-over")." Source: review-queue.md at `aab44a09c`, line 31, "**Before the switch-over** (PLAN, phase 4: the names batch, ...)". No line of the new file opens that group (`grep 'Before the switch-over'` finds only the count, `:13`). Items 21, 30, 35, 212 and 281 now stand under "Before the rung that takes R-1469's repair or P-186's dynamic grain", so their "When each item is needed" is wrong, though the count still says "Before the switch-over: 5". Correction: end item 660's line at "as landed the draws depend on it.", and restore the line "**Before the switch-over** (PLAN, phase 4: the names batch, which moves the compiled path onto the one library, and its line "His answers needed before the switch-over")." before item 21.
- Otherwise pass: the groups and counts (33) agree with the items' "Needed by" lines.

### C103, item 634: pass

### C104, C105, C106, C107: pass

## INDEX

### C108, INDEX.md:803: pass

### C109, INDEX.md:804: pass

### C110: pass

## The other entries that name a changed entry or row

### C111 to C148: pass
Each pointer holds as its line says. C141's T item 6 is F-347's.

## For the coordinator

### C149 to C175: pass
Writer none; no writer touched them. The skill's lines (C149 to C156) are unchanged in the worktree, as they should be. The routing writer's PLAN lines for C162, C164 (gather.1) and C165 are checked below, under "Not in owed.md".

## The entries writer's "Not in owed.md"

### F-350, "(their share of microGPT's step before this: ...)" to "at `8f138278c7`": pass
Within C16's pass of the entry. Ground: F-489's measured commit.

### F-490, "now hold the dispatch" and "no longer decides" to the present: pass
Within C26's pass.

### F-492, "none of the checker's does now" to "none of the checker's walks enters one": pass
Within C28's pass.

### F-58, the two sentences on C4's zero merged: pass
Within C4's pass. The merged sentence keeps both claims and the pointer to F-450.

## The routing writer's "Not in owed.md"

### PLAN.md:189 (new :181), climb batch 39b's judge-gate.3: pass
`git log 0f595ad34f..aab44a09c -- climb-batch-workflow.js` gives `7e315dfe7e`, `21e8e44f3c` and `9de45034c5`, as the line now says.

### PLAN.md:192 (new :184), climb batch 40b's review.1: pass
`9de45034c5` gave rungs K, C, A and T the run. The price is the review's process finding 1.

### New PLAN.md:185, C.worker.4 and C.skeptic.4: pass
An item left for the coordinator gets its PLAN line (`brief-routing.md:33`). The `XXX` test, `FileTests.java:420` and `CLIMB-BATCH-41.md:443` hold; the manual's last change is `73427e0f66`, before the launch.

### New PLAN.md:186, A.worker.2 and A.skeptic.2: pass
`junit.sh:25` cleans `default_repository/caches` only; its last change is `4e0f344216`.

### New PLAN.md:187, gather.1: pass
Its text is RECORD.md's gather.1.

## mech-1.md

- No check fails ("Every check passes").
- `words-subset.py`, every POSITIONS line, exit 1, information: P-84 adds "prototyped, measured" (C41), P-186 "covered" (C54), P-187 "had" (C55), P-188 "spelled" (C56). Each is the fewest words by his rule of 2026-10-31. No failure.
- `plan-moves.py`, LOOK PLAN.md:9: caused by C58's rewrite, which names the open items 657 and 662 beside item 649's answer. No reason is given; C58's coverage failure above.
- `plan-moves.py`, LOOK PLAN.md:76 and :82: items 34 and 461 cited as a settled rule (C81, C82). Reason given.
- `plan-moves.py`, LOOK PLAN.md:185: the routing writer's new line for C.worker.4 names R-470 (closed). It holds a step still owed, which the routing report names under "Left for the coordinator, not done". Reason given.
- `lengths.py`: information. F-70 (+710), F-488 (+731), F-505 (+641) and F-506 (+578) grew most, by C5/C36, C52, C38 and C39.
