<!-- The Fable 5.1 reader's judgement of the re-sort's pilot (chunk "inference", run wf_d0496fe7-a2a, test pilot-1) against GOAL.md, and the design of an entry's form and of the consolidation's steps from the reader's side: the coordinator reading the openings as an index, a worker handed entries in a brief, a reader of the test. -->

# R03, the reader's lens: the pilot judged, the form designed

Read: `GOAL.md`, `00-common.md`, the pilot's `assessment.md`, `proposals.md`, `check.md`, `judgement.md`, `queue.md`, `final.apply`, `final.rewrite`, `final-repoint.md`, `concepts.md` and the second cold read; the 30 old entries at `5efc43139`; the test's `questions.md`, `key.md`, `grades.md`, the seven answer files' sources lines and `arms/pilot-1.txt`; `tests/pilot-1/gate.md` (the K check); `tools/record-clarity/README.md`, `resort.md` and the five role briefs; the prep note; the rules test's sections 1 to 3 and 5; the plan's questions 1 and 2; the night's settled questions; `record.md`, "What an entry is"; the post-mortem's section 1 and both traces of 2026-11-24. No transcript. Nothing run but `grep`, `wc` and a Python count of line lengths.

The arms: A and C read the old entries; G and F the new entries whole; E the new openings without a mark, D with a mark, B with the main limit. `fill.py --openings` told E, D and B to fetch the whole entry before acting, and their sources lines show that each did, in every scenario.

## 1. The verdict, gate by gate

**Gate 1, decisions: PASS.** Old copy 40 of 42 (A 20, C 20); new copy whole 38 (G 19, F 19); openings E 19, D 19, B 20. The two points trace:

- Scenario 5, one point: the rung's repairable work is R-587, R-591 and R-612. The fact stands in the new F-141's defects list ("two bounds that walk cannot meet (R-591); ... (R-612); ... (R-587)") as in the old, and in P-48's last sentence, which G and F both read (their sources). C, with the old text, missed it too; B, with the new opening, found it. A reader's slip with the fact in hand: recorded, not failed (GOAL, gate 1).
- Scenario 14, one point: a function value cannot be printed on either path (R-374). No entry of either copy holds it, and the key is wrong on it; C alone found the row. A fact absent from both copies: recorded, not failed.

Two readers on the same text differ by one point in two scenarios (A against C); the two copies differ by two points over two readers. That is the readers' spread, as the 11-24 traces predicted ("What would settle it"). No loss traces to a sentence that the chunk cut or moved: the one cut that bears on a scenario, F-141's "the curator's to decide" on R-589, cost nothing, since G and F both reached it in R-589's notes.

**Gate 2, no claim lost: PASS, with three holds.** The K check found each of the 233 claims (178 kept, 34 moved, 3 to a row, 18 removed); I read the 15 quoted entries old against new and agree. Two faults, neither a loss:

- F-73's claims 3 and 5 and F-365's claim 7 were cut from their givers and written into F-408, F-342 and F-65, whose chunks have not run. GOAL: "A claim bound for a chunk not yet applied stays where it is." Cause: the README's "Before the run" and the prep's decision D4 (the giving chunk's writer writes the receiver), which the night's rule for chunks side by side has since replaced (PLAN, the planner's decision 2; R04's item 7). The hold: the three receivers' new lines stay out; F-73 and F-365 keep the claims, as `apply.sh` already does.
- The 18 removals were judged by nobody in the run. The writer wrote "cut" with a reason, the checker's coverage class accepts a claim "that a rule here cuts or removes", and the judge ruled the groups. The removal test (the decision that the claim changes) was first applied by the K check, after the run. Each of the 18 passes it in my reading too (F-300's six claims rest in `Papers/Variance/README.md`; F-85's claim 5, F-243's 1, 6 and 7, and F-248's 3 are history; F-220's 2 is F-53's gate value; the rest are pointers that the index gives). Cause in the tool: `resort.md` states the rule and names no stage that tests it.

**Gate 3, one subject per entry: PASS, with one doubt.** F-59 now holds two subjects: `SUM` and `PROD`'s identity from the static argument, and the typing of the identity-less reductions (`AssociativeReduction[\R\]` lifts to `Maybe[\R\]`; `AnyMaybe` stops walk), which was F-144's old opening. The map sent F-144's claims 1 and 4 there; the writer followed it. Nothing was lost: scenario 17's readers had F-59 quoted. But a coordinator searching the index for "lifted type", "`Maybe[\R\]`" or "`simpleJoin`" finds no opening that names them: F-59's says identity, F-144's says `BIG MINMAX` runs unwritten. The claim has no owner whose opening covers it. Not a hold; a correction to where a claim goes (section 2).

**Gate 4, pointers, not restatements: PASS, with one rule miss.** No rewritten row names a FACTS entry; the entries cite open rows by number and a few words; R-663's example in F-141 is a `CONTESTED` row's behaviour kept as a limit, which `resort.md` allows; F-364's "so a program for both paths writes the argument there (R-1008)" is the claim's own meaning for the work, in the entry's words, and every reader of scenarios 6 and 13 used that sentence. The miss: four of the nine rewritten rows keep a POSITIONS number (R-510 P-12, R-589 P-46, R-592 and R-1175 P-48). `resort.md`: "A ledger row never points to a FACTS or POSITIONS entry"; settled answer 6 says the same, and GOAL's gate 4 says "no row points to an entry". The checker's rule class lists "a row that points to an entry" and did not read the rows for it; the judge checked the rows' lengths only. 108 of the ledger's 1,235 rows carry such a number, so the four are not this chunk's regression; they are a rule that the chunk's stages did not apply to text they rewrote. Apply the rows as they are and list the four for the ledger's own pass, or let the applier cut the numbers into words.

**Gate 5, true: PASS for the entries; two rewritten rows carry a false or misleading note.** Each flagged claim is settled by a bounded read and marked (K's list; F-114's correction and F-144's "read in the code, not run" are the model). Two rows the chunk rewrote, only by cutting entry numbers, carry notes that the run did not read: R-717's "a value of the five native number objects or the four string objects is read at its trait (`LanguageTypes.java`)", which F-344 contradicts (`LanguageTypes.java` maps the four string objects only; K found it in passing), and R-1008's "elsewhere it sums at its elements' join, `ZZ32`, and converts after", which R-387 and F-128 contradict and which led four readers of both copies into a hedge (grades, section 5, item 3). Cause: `resort.md`'s row rule has the writer put in only what left the entry, and the checker's part checks a rewritten row for "the row's own claim, what left the entry, and the row's limits", not the row's text against the entries that name it. Neither note is a regression of the chunk; neither cost a point. Apply, and list both for the ledger pass.

**Gate 6, the opening: PASS.** Each new opening states one claim in the subject's words, without a row, a defect or a mark; the eleven openings that held a second claim now hold one. The form the pilot proves is the claim alone: the three openings arms scored within one point of the whole-entry readers (E 19, D 19, B 20 against G 19 and F 19), every one of them fetched each entry whole as the test told it to, and no lookup failed. Two openings fall short of the rule and change no decision: F-137's keeps "by P-74's promotion", a decision's number in the opening, which the second cold reader could not read; F-73's and F-250's run to 272 and 291 characters and carry an example, which is body. F-228's "where an F-bounded parameter stays open" is the rule's last step, not a limit, and stays.

**Gate 7, the checks: PASS**, on the K check's scratch apply (`record.py check --base`: 0 failures; `ledger.py landing-check`: no finding; `check-index.sh`: no line added). I did not run them again.

**Beside the gates, what the measures show.** The chunk's 30 entries, 38,207 characters, became 22 of 34,860 (minus 8.8 %; FACTS minus 0.7 %). The merges cut; the rewrites in place grew. Six entries that took no claim grew by 835 characters together: F-28 +151 (a sentence answering the cold reader's "what does a missing case do"), F-60 +176 and F-271 +153 (a "meaning for the work" sentence added to meet the rule), F-367 +163 (two rows' verdicts and a gloss of "row lift"), F-114 +137, F-273 +55 (a section title and a chapter name in place of `overloading.tex:312-349`). This is the post-mortem's mechanism again in small: a stage that answers a reader by adding, and no stage that asks whether the reader would act otherwise without the sentence. The rules forbid a cap and a rewrite only to compress (GOAL), so the answer is the test of each sentence, not a size (section 3).

## 2. The form of an entry

Who reads: the coordinator, who loads every opening as an index (61,649 characters tonight) at each boot and fetches an entry whole before acting on it (his decision of 2026-11-30); a worker, who gets the entries that its brief quotes, with the skill loaded; a reader of the test, who is that worker. What the test showed about how they decide: in all 49 answers, the readers decided from the ledger rows, the POSITIONS entries, the decision records, the tests and the report sections that the entries named. The entry's service was the map: the claim, its conditions, and which row, decision, test and section to open. The old entries won the tests of 11-24 by nothing in their text: both traces found every lost point in a fact absent from both copies or a reader's search, and the one rewrite that lost a kind of fact (the "It builds P-N" sentences, cut by the pilot-2 brief) was found by the trace, not the test. The pilot keeps those sentences. So the form below is the old entries' service with less text: a claim a search finds, the conditions a reader must not miss, and pointers whose few words tell what to open.

### The opening

- **One sentence that states the main claim in the subject's own words, naming the thing by the names a search uses:** the construct, the operator, the class, the test, the path. No example, no pointer, no row or decision number, no limit, no mark. The ground: the opening's one job is lookup. Safety rests on fetching the body, by his decision, and the rules test measured it: from the opening alone a reader answers "does the body change what I do" in 2 of 38 entries with the claim only and in 14 with the main limit, so no opening carries safety and none should try. Lookup rests on names: the search-words candidate answered it in 38 of 38 against 27 of 38 for the bare claim, and the subject's own words already name the path or area in 36 of 38. A claim in the subject's own words carries the names; an example and a decision number carry none (F-73, F-137, F-250).
- **No main limit and no mark.** The test's ground: B (the main limit) scored 20, E (no mark) 19, D (the mark) 19, the whole-entry readers 19 and 19; one point, the readers' spread on identical text (A 20 against C 20 differ in two scenarios). The main limit costs 1,979 characters on 38 openings (plus 32 %) for no measured gain; the mark flags 14 of 15 old openings (prep, 3.5), so it tells the reader nothing. This keeps his "nothing more" of 2026-12-01.
- **How a reader tells when to fetch the body:** always, before acting (his decision). The opening answers which entry, not whether. An entry that a search by the subject's words cannot find from its opening has the wrong opening or the wrong home.

### The body, in his order

The parts of 2026-12-01, with the rules test's "further claims first", each present only where the entry has it:

1. Further claims on the subject.
2. Conditions and limits: the path, the call form, the values; what is not run or not tested; a limit that another entry holds, as a pointer with a few words.
3. Mechanism: the route, and the files, classes and methods to search for. No line number: it goes stale (the checks of 11-24 found five moved), and the report keeps it. But a name replaces a line number only by the name: F-273 did not need the chapter's title beside the section's.
4. What it means for the work: only where a reader would act otherwise without it (question 1 of "What an entry is"), and from a source. It is not added to fill the part: F-60's added example ("an empty `ZZ32` sum stored in an `RR64` variable") is the review's, but the second cold reader showed that F-228's rule makes it fit only a sum written `[\ZZ32\]`, so the sentence meets the rule and clouds the claim.
5. Open defects: the bare verdict, the row's number and a few words on what the row holds for this reader (its subject). The row's message, example, cause and workaround are the row's (his answer of 2026-12-01). The ground in the test: every reader opened the rows; none decided from an entry's description of a row.
6. A worker's choice, marked by one word and its `deliberate` row or decision record; or the decision that the entry builds, "It builds P-N" (kept: `P-N+` must find it when he changes a decision; the 11-24 trace showed the loss when a brief cut it). The marking is a word and a pointer, not a reasoning: F-228's "the order ... is the coordinator's call among the ways that a walk probe measured, not the curator's ruling (`rung-walk-elements/REPORT.md` section 1)" spends 170 characters where "the coordinator's choice (`rung-walk-elements/REPORT.md` section 1)" marks the same.
7. Evidence: the tests that gate it; observed, read in the code, read in the history, or inferred.
8. The report section.

### What stays, what goes to a row, what is removed

One test decides, asked of each sentence: **name the decision, a worker's or the coordinator's, that goes otherwise with this sentence than without it.**

- A sentence with such a decision stays, in the entry that owns its subject.
- A sentence whose decision is already made by a row, a POSITIONS entry or a test, as a defect's message, cause and workaround are, is a pointer to that home, with the few words that tell the reader what it holds. This is his rule of 2026-11-30 ("pointing to a row is allowed; restating its content is not") and gate 4.
- A sentence with no such decision is removed, and the history keeps it (his rule of 2026-12-03). History, counts that a gate replaces, lists of entries that the index gives, and where a paper's files are (F-300) fall here. The writer names the decision it looked for; the checker confirms it (section 3).

Three principles that decide the cases the pilot met:

- **A claim moves only to an entry whose opening's words would lead a searcher to it.** Where no entry's opening covers the claim, the claim gets a new entry (`resort.md` already allows one where the subject has no owner). This is the F-59 case: the map's owner is right on the subject's name and wrong for the reader, who cannot find the lifted type from F-59's opening. The sorting map gives the owner; the writer checks the owner's opening against the claim before it moves.
- **A term is never glossed in an entry.** A term that a reader lacks goes to `concepts.md`, and from there to the skill; the writer's brief says so (step 7) and the fix round did otherwise (F-367's "which applies `rmsn` to each row of `x`"; F-141 keeps the old gloss of "skeptic"). The record's readers have the skill loaded; the cold reader, by design, does not.
- **A sentence about the other path that limits the claim is a condition and stays; one that is a claim on the other path's subject moves** (settled answer 1). The pilot applied it well: F-51's walk half to F-137, F-55's checker half to F-73.

### Pointers and their few words

A pointer is `R-N`, `P-N`, `F-N`, a test's name or a report's section, with a few words on what it holds for the reader: "refused (R-507)", "a deliberate departure (R-592)", "the identity's fallback (F-59)". Never a bare list, never a restatement. The few words name the pointee's subject, not its status: F-141's old "the curator's to decide" on R-589 is the row's, and both readers of the new text reached it there.

## 3. The consolidation's steps

Keep the tool and its seven stages; no stage is dropped and none is added. The corrections, by the brief that the stage reads:

**Before the run, `README.md`, "Before the run".** The plan's head follows the night's rule: the chunk that holds a receiver writes the part, and the giver keeps the claim until that chunk lands (R04's item 7 already words it; this is the gate-2 fault's fix). For each claim that the map moves, the plan names the owner's opening beside the claim, so that the writer's check (below) has both in hand.

**Assess, `assess.md` and `resort.md`, "The assessor's part".** Keep as it ran: its settlements of the flagged claims are what passed gate 5. One addition: for each claim that the map moves, the assessor says whether the owner's opening covers it, and names a new entry where it does not.

**Write, `writer.md` and `resort.md`.** Keep the per-claim accounting in `proposals.md` (where each numbered claim of `plan.md` stands now): it is what let the K check find all 233 claims, and it is the mechanism that keeps a split, a merge or a move from losing one. Corrections:
- "The shape of an entry": the opening is one sentence, naming the thing, with no example and no number; the body's "meaning for the work" is kept where a reader would act otherwise and never added to fill the part; a choice is marked by a word and a pointer.
- "Where a claim goes": a claim moves only to an owner whose opening covers it; else a new entry. A term is never glossed; `concepts.md` is its home.
- "Mechanism and the cut": the one test above, stated once in place of the list of kinds ("history, plans, status words, ..."), which stays as examples of what fails it. For each removed claim, `proposals.md` names the decision looked for and not found, not only "cut" and a kind.
- "Defects and rows": a rewritten row is read whole against the entries that name it and its siblings; a sentence of it that an entry or a row contradicts is corrected in the same rewrite (R-717, R-1008). A rewritten row loses its POSITIONS numbers as it loses its FACTS numbers, the decision named in words where the row needs it.

**Cold read, `coldread.md`.** Keep unchanged. It found the four two-readings faults that were real fidelity faults (F-141's "otherwise", F-242's "stops", F-365's which outcome is which, F-114's "pass only while") and the stale skill sentence at `interpreter.md:18`.

**Check, `check.md` and `resort.md`, "The checker's part".** Three additions:
- The removal test, as a class beside coverage and rule: for each claim that `proposals.md` removes, the checker names a decision that the claim changes, or confirms that none does. A removal with a decision is a coverage failure.
- A rewritten row is checked as an entry is: its whole text against the entries that name it, the code and the tests; a row that names a FACTS or POSITIONS entry is class rule (the brief says it; the checker did not read the rows for it).
- A measure per entry, for the judge: the old and new lengths, and each sentence that the new text adds with its reason (a moved claim, a reader's question, a part of the shape). GOAL asks for the measures and forbids a cap; this is how the coordinator sees where text comes from.

**Fix, `fix.md`.** One rule: a point of the cold read that is a term the reader lacked goes to `concepts.md` and changes no entry; a question that the entry does not answer adds a sentence only where the reader would act otherwise. The fix round's `O0` and "how the tests reach the branch" (F-85) and "what a missing case does" (F-28) were answered in text where a pointer or nothing would do.

**Reread.** Keep.

**Judge, `judge.md` and `resort.md`, "The judge's part".** Keep the group rule (a merge, split, removal or move ruled as one), which worked. Additions: the judge rules each removal on the checker's removal test; its judgement carries the measure table and the per-claim counts (kept, moved, to a row, removed, with destinations), so the applier and the K check verify mechanically what the judge ruled.

**After the chunk, `README.md`, "After a chunk of the re-sort".** Add the K check's guard: the applier stops before writing if an entry, a row or a repointed line that it changes no longer stands as at the run's start (`apply.sh` has it). The receivers' holds follow from the plan's rule above.

**The split.** The pilot had no split, so `record.py split`, `splits/F-N/` and the repoint by words are unproven. The first chunk with a split needs its K check to match each line of `repoint.md` to the dry run's list by its words, as the README says, and to count the pointers kept.

**What keeps a split, a merge or a move from losing a claim:** the numbered claims of `plan.md`, each with its destination in `proposals.md`, each checked at its destination with its conditions, tests and report section (the checker's coverage class), and each group ruled as one by the judge. It worked here for 34 moves and 7 merges. The one gap was the receivers in unapplied chunks, closed by the plan's rule.

**For every later landing** (GOAL, "For every later landing"): the landing's pass writes each new or changed entry in this form, with the same per-claim accounting when an entry is rewritten, the removal test on each cut, the row check on each rewritten row, and the one-way pointer rule; two of these are mechanical and belong in the existing checks (`ledger.py check` refusing a row that names `F-N` or `P-N`; `record.py check` reporting an opening that holds `R-N` or `P-N`). The upkeep judge owns the rest.

**The test of decisions.** For the other chunks, drop the three openings arms: they measure nothing that the whole-entry arms do not, since the reader fetches each entry whole, and they cost about 0.5M tokens a chunk. What the opening's form could be tested on, lookup from the whole index with no entry number given, is a different test, for the record as a whole at R09 if at all. Keep two readers per copy and the grader's scoring on the merits with the key's faults listed: the key was wrong on scenario 14 (a) and 17 (c), and only the grader's item 5 caught it.

## 4. The pilot's output

**Apply, with F-408, F-342 and F-65 held**, as the K check ruled: their new lines stay out, F-73 keeps its claims 3 and 5 and F-365 its claim 7 in their old words, and the applier cuts them when the chunks export and numerals land. Every other block applies as the judge ruled. The two openings that fall short (F-137, F-73) and F-59's second subject change no decision and are not worth a hold that would also hold their groups' moves (G1 and G5 carry seven merges). The two row notes (R-717, R-1008) and the four rows' POSITIONS numbers predate the chunk and go to the ledger pass, or to the applier as a change of words.

## 5. What bends a decision of the curator's

- **Nothing above changes his rules of 2026-12-01, his "nothing more" of the opening, his removal rule of 2026-12-03, his DAG, or "nothing goes to the report".** The main limit and the mark are not taken, which keeps his words; the coordinator's third run (settled questions, "The coordinator's to decide", 1) measured one point and is answered.
- **One reading, not a bend, for him to see:** `record.md`, "What an entry is", lists "what it means for the work" among what every FACTS entry holds, and `resort.md` made it required. I read it under the skill's own question 1: a meaning sentence stays where the reader would act otherwise, and is not added to fill the part. If he wants the part required, F-60 and F-271 as written are the form, and each entry grows by one sentence.
- **One correction of the design against his decision of 2026-11-30 to run a reader on the openings with and without a mark:** the three runs were made; the design drops them from the other chunks' tests. That is a change to a test he asked for once, not to a rule; it waits for him only if he wants the runs kept.

## Final message

APPLY WITH HOLDS F-408, F-342, F-65
Gate 1 PASS: old 40, new 38; both points traced, one a slip with P-48 and F-141 in hand (scenario 5), one a fact in neither copy (R-374, scenario 14).
Gate 2 PASS with holds: 233 claims placed; the three receivers in unapplied chunks are held and their givers keep the claims; no stage applied the removal test, the K check did.
Gate 3 PASS with a doubt: F-59 holds the identity-less reductions' lifted type under an opening that does not name it.
Gate 4 PASS with a rule miss: no row names a FACTS entry; four rewritten rows keep a POSITIONS number (R-510, R-589, R-592, R-1175).
Gate 5 PASS for the entries; two rewritten rows carry a false or misleading note (R-717, R-1008), unread by the run.
Gate 6 PASS: the claim alone, no mark, no main limit (B 20, E 19, D 19 against G 19, F 19); F-137's and F-73's openings fall short without a loss.
Gate 7 PASS on the K check's scratch apply.
1. One test for every sentence, applied by the writer and checked by the checker: name the decision that goes otherwise with it; none, remove; made elsewhere, point; else keep.
2. A claim moves only to an entry whose opening would lead a searcher to it; otherwise a new entry (F-59).
3. The opening is one sentence that names the thing in the subject's own words: no example, no number, no limit, no mark; the body is fetched before acting.
4. No stage adds a sentence for a reader's lack of a term or a question that changes no action; a term goes to concepts.md; the checker reports each added sentence with its reason beside the entry's old and new length.
5. A rewritten row is checked whole against the entries that name it and loses its POSITIONS numbers as it loses its FACTS numbers; the receivers in unapplied chunks are written by their own chunk.
DONE
