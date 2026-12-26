<!-- The checker's report of climb batch 41's record-landing (AT aab44a09c, landing b8fccfd90): for each change of owed.md, and each line that a writer adds under "Not in owed.md", pass or each failure with its class, its passage, its source and its correction, then the mechanical checks. -->

# The check of climb batch 41's record-landing

**The state that I checked.** The worktree's diff against `aab44a09c` as it stands. All 41 entry lines of `record.apply` equal the lines in FACTS and POSITIONS. That state is later than `mech-1.md`: `mech-1.md` lists 40 rewritten entries and no F-450, and both writers' reports already hold a "fix round" that answers an earlier check. So the corrections quoted there are not mine, and I judged the text as it reads now.

"(low)" marks a failure that misleads no reader into a wrong act.

## The entries that the batch added or changed: the pass

- **C1**, F-11: pass. The pointer to F-501 holds; F-302's words follow its new opening.
- **C2**, F-18: **fail, form (low).** The range's sentence "No loader of the tree gives an instance a `double[]` field; a scratch rewrite ..." says again what the entry's second sentence says, "The rewriting only renames, so it gives no instance a `double[]` field". No question keeps the first half. Correction: "A scratch rewrite in `readAndExpandGenericThing` that gives `PrimitiveArray⟦RR64,n⟧` a `double[]` field, way A4 of array decision A, which P-85 leaves open, runs and is measured (F-497, the `double[]` stores' speed)." The rest passes: the one expansion method is in slice 3's "The hook" and at `InstantiatingClassloader.java:471-495`.
- **C3**, F-53: pass. Distance 0, count 0, `#crash none` in `gate/distance.txt` and `checker-count.txt`; not changed by the writers.
- **C4**, F-58 split into F-487: pass. Both new lines are in `record.apply`. No pointer means the moved claim at F-58 any more (F-450's is repointed to F-487; PLAN and the queue cite F-58 for the sites only). C5's 'crashes 0' on `d78f3e4b8f` is in `rung-model-vocabularies-checker/REPORT.md:49`; the APL link rc=0 in `rung-grammar-templates-compiled/REPORT.md`, section 3. Sentences added: the APL program accepted whole (question 2), the evidence (4).
- **C5**, F-70: pass. The opening covers both call forms. The message, R-1465 and R-1467 stand as rung C's report, section 1, and the rows give them. Sentences added: the top-level refusal and the limits (2), the three tests (4).
- **C6**, F-83 split into F-91: the split passes (`leftCompleted` at `RangeInternals.fss:148`, `:1136`, `:1234`, `:1322`; the test's seven asserts). Sentences added: the completion (2), its test (4), F-83's pointer (1). F-83 **fails, subject (low):** its opening says where the string types are declared, and its body also says how `left`, `right`, `rangeContains` and `IN` answer. `facts-extract.sh 'titles:'` finds no opening for `rangeContains`. Correction: widen the opening with "and `rangeContains`, `left` and `right` of a string answer by the character at any index of the range and by `Just`", or move those claims to a new entry on a string's `left`, `right` and `rangeContains`.
- **C7**, F-99: the row's runs are cut and the claim is bound to `76ef521a45`: right. The entry **fails, subject:** its opening names only the thread count, and the claims that this change edits are on `JAVA_FLAGS`, the heap and the 1 MB stacks, which a search by those words does not find in any opening. F-107 sends its reader here for them. Correction, one opening for both: "The gate's thread count, and the heap and stacks of a compiled test's run, are pinned in `build.xml`, not taken from the calling shell."
- **C8**, F-133: R-1474's cut and the `midAmt` defect pass (`RangeInternals.fss:1580`; G's `REPORT.md`, section 11). Sentence added: the defect (2). The entry **fails, subject,** whatever `owed.md` says ("one subject"): "When the compiled checker reads the one library, a `case` with no comparison operator ... never matches (R-480 ...); over the compiler library the checker picks ∈" answers another question than the ranges' element type, and no opening leads to it. Correction: split it into a new entry, opening "When the compiled checker reads the one library, a `case` with no comparison operator compares by `=`, not by ∈". The entries writer lists the split as a decision not taken; the brief's test takes it.
- **C9**, F-135: pass (slice 2, section 2, item 4). The class names are in the report.
- **C10**, F-240: pass. 165 s, 102 s and load 0.09 are in `gate/distance.txt`; not changed by the writers.
- **C11**, F-250: pass. `XXXStaticArgWhereTopLevelCall` shows the refusal.
- **C12**, F-256: pass. Only R-470's case left the "Not read" list.
- **C13**, F-291: **fail, subject.** "a bound that names a static parameter that the call does not write, as a generic functional method's bound naming its type's parameter, is not checked (R-1465)" says nothing of the bound `Any`, a tuple or an arrow. It is F-70's claim, which F-70 states. Correction: cut the clause.
  **Fail, fidelity.** "they are refused, also where the static argument is written at a top-level or a dotted call" names no evidence, and it stands under a Detail (`perf-probes/bound-any-compiled/REPORT.md`) whose run shows the opposite for the written form (`:12`, `:234`: `id[\(ZZ32,ZZ32)\]` compiled and ran). The run that shows it is rung C's `SKEPTIC.md`, "2. My programs, old code against new", `SkBoundTuple` and `SkBoundArrow`, at a top-level call only. Correction: "refused, also where the static argument is written at a top-level call (observed once, on rung C's code)", with that section in the Detail, and F-70 for the dotted call.
- **C14**, F-302: pass. 783 and 374 bytes, 325, "callee is too large": slice H, section 7.
- **C15**, F-333: pass. "at one thread" is F-497's scope. The rewording of the second initialisation agrees with `FortressRR64ArrayStore.init` and walk's `initRR64`.
- **C16**, F-350: pass. The knob and the pedigree are pointers. "16 where unset" stays for the reader of the vectors' widths (question 3).
- **C17**, F-354: pass. `PLACE_ORDER` is at `CodeGen.java:1369-1377`.
- **C18**, F-356: pass. The opening and the conclusion are bound to the measurement's grains. Sentence added: the case nearest the library's shape, "by reading" (3).
- **C19**, F-358: pass, with C47.
- **C20**, F-433: pass.
- **C21**, F-443: pass. The false sentence is gone, and no line restates it. "typed at `Indexed`'s declaration" is row 1273's.
- **C22**, F-456: pass. `CodeGen.openedSizeTable` makes a new table where `cw.isInterface()`. The defect and "only the table's cost doubles" are T's report's, "Defects and their homes", item 5. Sentence added: the defect (2).
- **C23**, F-474: pass.
- **C24**, F-487: the split and the cut of the false compiled limit pass. **Fail, form (low):** the rewritten opening says the checks pass "with today's values", which measures against the day of the rung (`rung-model-sized-types/REPORT.md:91`, "the quick checks 7 of 7 with today's values"). Correction: "with the values that they gave before the sizes".
- **C25**, F-489: the citation passes (`8f138278c7:Library/FortressLibrary.fss:3141-3193` holds `mul`). **Fail, coverage,** of C27's cut: "a one-line change to its vocabulary that took it past its compiled wall (F-488, F-491)" still points to F-491 for the walls, which F-491 now leaves to its history. Correction: "(F-488, the compiled step's time)".
- **C26**, F-490: the cut passes. **Fail, form:** "each red on the base" measures the tests against the batch's base, which the entry does not name; C39 and C40 cut the same words elsewhere. Correction: "each fails without the dispatch".
- **C27**, F-491: the opening and the limits pass (`gate/summary.txt:175-181`). Sentences added: the opening, the programs with no workaround, the limits (2), the evidence (4). Two failures:
  **fail, fidelity:** "C5's at four threads on rung C's tree by `run3.sh <tree> c`, where `MicroGptAgainstC4` also compiles". That command runs one thread (`run3.sh <tree> <label> [threads]`, 1 by default). Rung C's `REPORT.md`, section 7, gives `run3.sh <tree> c4t 4` for the four threads, and `FULL=1 run3.sh <tree> cfull` for `MicroGptAgainstC4`. Correction: name those two commands.
  **fail, form:** "rung K's tree", "rung C's tree", "before the landing" and "the landed tree" bound two one-time runs by names that need the batch. Correction: `36bc0e594e` for C4's full check (K's `REPORT.md`, section 5), `8d32d70a88` for C5's runs (C's `REPORT.md`, section 7), and "not on `b8fccfd90d`".
- **C28**, F-492: the opening and the limits pass. **Fail, form:** "red on the base with 'Parameter 'apiName' ...'". Correction: "which fails with 'Parameter 'apiName' ...' where a walk enters the grammar".
- **C29**, F-493: the opening and the limit pass (row 1468). **Fail, form:** "the team's seventeen grammar programs print the same, old code and new" compares with the code before the batch. Correction: cut it to the report, section 7, "The team's programs, old against new".
- **C30**, F-497: the cut of the timings passes against slices 2, 3 and H. Sentence added: decision A's owner (3). **Fail, form:** "On the programs hacked past their walls at main's code then" gives no code state for a one-time measurement. Correction: "at `f3a61e53ab`" (`perf-probes/unboxed-store/REPORT.md:5`).
- **C31**, F-498: pass. "five for each program" is slice 3's table.
- **C32**, F-499: pass. 47 and 23 products, 5 and 7, 496,752 and 438,384 reads, the shares, 94 and 46 products: slices 2, 3 and H.
- **C33**, F-500; **C34**, F-501: pass.
- **C35**, F-502: pass. The harness's lines are slice H's, "The mechanism"; the traces are the plan's, section 5; `future.tex:29-44` holds the note.
- **C36**, F-503 split into F-70: the split passes. **Fail, subject:** the defect was written into an entry that does not own it. `instantiateMethodApart` is called by `commonInheritedMethods` alone, with functional methods left out (`STypesUtil.scala:2211-2218`, `bs = (true, true, true, false)`). It renames an inherited dotted method's parameters, and F-503's opening is on a generic functional method. F-226 owns it: "The compiled checker renames an inherited method's own static parameters apart before it uses them", and it describes that function. Correction: move the sentence and its Detail clause from F-503 to F-226. The sort named the wrong home.
- **C37**, F-504: the defect passes (`Transform.java:261-274`; A's `SKEPTIC.md`, item 4). Sentence added: the defect (2). **Fail, form:** "red on the base with the compiled checker's crash on the grammar api (F-492), green after; under walk the old code dies on its program, rc=1, and the new prints `PASS`" is an account of the change. Correction: "Test: `one_library_tests/GrammarIdGapReadUse.test`; its program also runs under walk."
- **C38**, F-505: pass. G's `REPORT.md`, section 6, item 4, gives the earlier value at one thread only, as the entry says; the sort's "at one thread and at four" for both was wrong. Sentence changed: the limit's evidence (4).
- **C39**, F-506: the prelude's seventeen, the floating-point limit and the figures pass (G's `REPORT.md`, section 6, items 11 and 12; the review's section 6 table). Sentences added: the limits (2), the evidence (4). Two failures:
  **fail, fidelity:** "the product's leaf in each dimension, as in the tree, is not timed at four threads" lets a reader conclude that it was timed at one. No run times it at any thread count: the review calls the landed tree's steady step not measured (section 6; finding 6), and F-488 says so. Correction: "is not timed at any thread count".
  **fail, form (low):** "to stay parallel at the new default". Correction: "at the default of 16".
- **C40**, F-507: pass (T's `SKEPTIC.md`, finding 1).
- **C41**, P-84: pass. Before: "runs as a scratch prototype and is no faster than ..."; after: "is prototyped and measured (F-497)". Decided, both: every number type's array unboxed, sizes as `nat` parameters. Reach and requirement the same.
- **C42**, P-188: pass. Decided, both: `CONVERSE` in the one library, `INVERSE` renamed everywhere.
- **C43**, P-189: the decision, its reach and its requirement are the same before and after. **Fail, form (low):** the cut took the subject of the next sentence, "The compiler's prelude declares it on `Comparison`, ...", which now follows a sentence on `LessThan` and `Unordered`. Correction: "The compiler's prelude declares `SQCAP` on ...", and P-189 leaves `cut-only.txt`.

## Entries and lines that the landing made false

- **C44**, F-11: pass. C4's step holds `x DOT x`, the matrix products and `rows(rmsn, x)` (`MicroGptFlat.fss:24-54`). Sentence added: which test runs which kernel (2).
- **C45**, F-455: pass. Sentence changed: the dispatch, its exceptions at F-490 (3).
- **C46**, F-41: pass. `NatRtDot.test` checks the four cases.
- **C47**, F-358: pass. Sentence added: where each cost's share is measured (3).
- **C48**, F-12: boxing's cost and where it is measured pass (3). **Fail, fidelity:** "the report counts four allocations per iteration, an interface call to the native wrapper and the casts; these three are the part that unboxed doubles and `double[]` would attack". The report names four things, the volatile transacted cell first: "the volatile transacted cell, the four allocations, the interface hop ..., and the `checkcast`s — and *that* is what unboxed doubles and `double[]` would attack" (`perf-probes/boxing/REPORT.md:240-244`). Correction: "these three and the cell are the part that ...".
- **C49**, F-302; **C50**, F-65; **C51**, F-450: pass, as the sort reads them.
- **C52**, F-488: the opening, the footing sentence and the limits pass. Sentences added: F1's step (2), the two footings (3). 113 to 127 is right for the two sessions; the sort's 89 is F1 with the product as one leaf. **Fail, fidelity (low):** "12.9 to 14.1 ms in C5 at one thread, in two sessions, about 113 to 127 times" leaves out the third session of F1, slice 2's, in the same measure: C4 12.93 ms, C5 12.61 ms (`perf-probes/unboxing-slice2/REPORT.md`, section 1, row `f1`). F-497 counts the three slices' sessions. Correction: "12.6 to 14.1 ms in C5 ..., in three sessions, about 112 to 127 times", slice 2 added to the evidence and the Detail, and PLAN.md:124 brought in line.
- **C53**, F-32: the count passes (RECORD.md, 'helper 377 glue 28 total 405'). **Fail, form (low):** "At `a1f8c4b8b`, before any binding moved, the library had 449 live bindings: 154 ...; 59 ...; 158 ...; 36 ...; and 42 ..." to "... for the numeral types of F-79" is the count's earlier value and what became of it. Question 6 sends it to the history. Keep the pointers to F-333 and F-335 only where a claim of today needs them.
- **C54**, P-186: "covered" passes; decision, reach and requirement the same. **Fail, fidelity (low):** the pointer list "(F-350, F-356, F-489)" for ranges and `mul` split to single elements still names F-350, which since this batch says that both stop at the knob. Correction: "(F-356, F-489)".
- **C55**, P-187: pass. "had", the stale line cut.
- **C56**, P-188: "spelled" passes. **Fail, fidelity:** the citation of the old name, "`Library/FortressLibrary.fsi:109`, `:117`, `:140`, `:151`", now opens on `CONVERSE`. P-187's citation of the same kind was cut (C55). Correction: `76ef521a4:Library/FortressLibrary.fsi:109`, `:117`, `:140`, `:151`, where `INVERSE` stands.
- **C57**, row 1471: pass, read whole. The status and the other cells are the same; its claim agrees with F-505; no entry is named.

## PLAN.md and PLAN-history

- **C58**, PLAN.md:9: the times, the 7 of 7 and the owed runs pass. **Fail, routing:** a clause of the line is stale, "its count on climb batch 40's run-2 build is the coordinator's step after the landing (`compile-ladder/climb-batch-40b/RECORD.md`, ...)". The ladder is now owed on the landed tree (climb batch 41's RECORD.md, "Left for the coordinator"; the review's steps, 5), as PLAN.md:12 says. Correction: "its count on the landed tree is owed (\"Next.\")".
- **C59** to **C68**: pass. C61's new line names the steps due and moves the old one; C62 states what stands and gives no verdict; C65's landed line has the fixed form, 17 rows closed, 13 opened, nine reserved points.
- **C69**, PLAN.md:52: the last sentence is cut. **Fail, routing (low):** the rewritten line still says "the other walls ... that F-443 names: R-1161 ... and R-995". F-443 names R-995 and not R-1161; F-279 names R-1161. Correction: "R-1161 (F-279), ...; and R-995 (F-443), ...".
- **C70** to **C86**: pass. C74 keeps `ReflectTest.fss:175`; C75 holds the pedigree condition of row 1462; C76's three clauses are gone; C80's parser line stands; C85 makes no claim on the APL program's full check; C86's ratio agrees with F-488's text.
- **C87**, PLAN.md:126: **fail, routing.** The line opens "since climb batch 41 one grain knob, `FORTRESS_LOOP_CHUNK`, 16 where unset, stops the scalar ranges, the strided ranges and `mul` (F-506; P-186). What stays: ...". The change asks for the open part and "not plan-change.md section 5's clause that tells what G built", and the routing's rule is a line with no clause that tells what closed. Correction: "The library's own splits (the grain knob, F-506; P-186): P-186's dynamic grain at each point of use; the knob's value measured ...; and what N means for `mul`, review-queue item 658."
- **C88** to **C96**: pass.

## The review queue

- **C97**, item 657; **C98**, item 662; **C99**, item 660; **C100**, item 658: pass. Each has what is asked, its default or "no default on record", its cost and its "Needed by". No item moved to (a); 658 stays open, being consequential.
- **C101**: pass. **C102**: pass: 2+1+1+1+1+5+1+9+1+11 = 33. **C103** to **C107**: pass.

## INDEX

- **C108**, **C109**, **C110**: pass.

## The other entries, and the coordinator's list

- **C111** to **C148**: weight none; nothing owed. A note, not a failure of this landing: F-107 (C119) names "the `fortress-repo` skill's setup lines", which the direction rule forbids. The batch did not change it.
- **C149** to **C162**, **C164** to **C168**, **C172** to **C175**: for the coordinator; pass.
- **C163** (R-640's status, T.worker.3), **C169** (`instantiateMethodApart`), **C170** (`Transform.forExit`), **C171** (`midAmt`): **fail, coverage (low), four.** Each stands in RECORD.md under "Left for the coordinator" and is not done. The routing writer gave the other items of that heading a PLAN line (C.worker.4, A.worker.2, gather.1), and T's two probes stand on PLAN.md:83. These four have no PLAN line, and the routing report's "Left for the coordinator, not done" does not name them. Correction: one line under "Work that can start now, with no decision" for R-640's status and the ledger's template; the three probes added to phase 4's lines of the checker, the parser or expansion, and the library; all four named in the report.

## Not in owed.md: the entries writer

- F-350, "at `8f138278c7`": pass.
- F-490, "hold the dispatch", "does not decide": pass (the entry's other failure is C26's).
- F-492, "none of the checker's walks enters one": pass.
- F-58, the two sentences merged: pass.
- F-450, the pointer to F-487: pass.

## Not in owed.md: the routing writer

- PLAN.md:181 (climb batch 39b's judge-gate.3): pass. The script's three later commits are the ones named.
- PLAN.md:184 (climb batch 40b's review.1): pass. The script's step 10 runs only programs that the list does not hold.
- PLAN.md:185 (C.worker.4), PLAN.md:186 (A.worker.2; `junit.sh:25`), PLAN.md:187 (gather.1): pass.

## The failures of mech-1.md

- None: every check passes. `words-subset.py`'s exit 1 over all POSITIONS lines is information: "prototyped", "measured" (C41), "covered" (C54), "had" (C55), "spelled" (C56), each asked for.
- Its four `LOOK` lines, PLAN.md:9, :76, :82 and :185, each have a reason in the routing report that holds.
- `mech-1.md` predates the present text. I ran the read-only checks again on it: `record.py check` 0 failures, `ledger.py check` 0 fail, `plan-moves.py` pass with the same four `LOOK` lines, `queue-check.py` pass (33 open), `check-index.sh` no missing line.

## Counts

175 changes: 147 pass, 28 fail, with 31 failures: coverage 5, fidelity 7, form 11, subject 5, direction 0, routing 3. The ten lines under "Not in owed.md" pass.
