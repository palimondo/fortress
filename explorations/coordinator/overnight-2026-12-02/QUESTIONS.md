<!-- The questions that the night's workers of 2026-12-02 raised for the curator, each searched in the record and his words and sorted into settled, the coordinator's to decide, and his, with the answer, the recommended decision or the ask. -->

# The night's questions, sorted

Sources searched: POSITIONS whole; HELD.md, 2026-11-19 to 2026-12-01; `record-consolidation-plan.md`; the review queue (it holds none of these questions); FACTS by `facts-extract.sh`; his words in `postmortem-2026-11-24-record-regrowth/HIS-WORDS.md` and in the transcript of 2026-12-01.

The counts, from 32 questions and points, merged where two workers asked one thing:

- Settled: 13.
- The coordinator's to decide: 12.
- For him: 1.

The workers' reports: re-sort test, `resort-rule-test-2026-12-02/REPORT.md` section 6 (Q1 to Q8); positive rows, `process-engineering/positive-rows-2026-12-02.md` (Q1 to Q4); specification, `process-engineering/row-mentions-2026-12-02/spec.md` (Q1 to Q3 and the draft rule); skills, `row-mentions-2026-12-02/skills.md` (Q1 to Q3); workflow map, `process-engineering/workflow-correction-map-2026-12-02.md` ("For the coordinator" and "Findings, sorted"); sorting map, `sorting-map-2026-12-02/MAP.md` (its worker's three questions and two count errors).

## Settled

**1. How wide is a subject, and does a sentence about the other path stay or move?** (Re-sort Q1; sorting map Q1: the same question in two forms.)
- Answer: by the sorting map's subjects; a sentence about the other path that limits the entry's claim is a condition and stays; one that is a claim on the other path's own subject moves to that subject's owner. The refreshed map of 2026-12-02 already gives the seven contested entries the stated test's result (F-19 and F-90 split; F-44, F-130, F-163, F-343, F-388 whole), so the re-sort test's options (a) and (c) now agree.
- Source: his rules taken 2026-12-01 06:55:25Z ("Take your recommendations on all five"): "a claim on another subject moves to that subject's owner entry, by the sorting map", "a sentence that does two jobs goes with the claim it serves"; his 2026-12-01 05:46:03Z: "if we did the pre-analysis, then we know ... where the new home is for the split"; `MAP.md`, "The seven entries".

**2. Where a defect's description goes to a row whose notes are full.** (Re-sort Q2.)
- Answer: (a) rewrite the row with `ledger.py rewrite`, cutting its notes; R-299's corrected ratio and F-108's flags go in that way.
- Source: his rule taken 2026-12-01 06:55:25Z, "a defect's description goes to its ledger row"; `fortress-repo` `references/records.md`, "The gap ledger": "If your work changes what a row says, write the row's whole new line with `rewrite`, not a note", and under `note`: "If TEXT does not fit, shorten it, or cut the notes with `rewrite`."

**3. A case the code does not handle and that has no row: limit or defect?** (Re-sort Q3.)
- Answer: (c) after the team's-intent check: a defect, filed as a new row and named by number, where the specification or the team's design asks for the case; a limit, kept, where neither does.
- Source: `coordinator` `references/record.md`, "What an entry is": "If the tree does not yet do what a decision or the team's design asks, the missing part is a row of the gap ledger"; his 2026-11-08T20:46 "Why didn't you note it in the gap ledger ... filing a new one?" (HIS-WORDS 2.12); his rule of 2026-12-01 on the team's-intent check. `sorting-map-2026-12-02/evidence/remains.md` section 3 already applies it to 45 claims.

**4. A step that fixes or cuts a claim found false, gone or beyond its support, before it is placed.** (Re-sort Q8.)
- Answer: yes, (a) a bullet in the rules.
- Source: his 2026-11-30 21:0x, "All the quality problems must be addressed" (HELD); `coordinator` `references/record.md`, the six checks: an entry that fails scope, evidence or consistency "is not kept as it stands", and "investigate ... Settle that narrow question before any new wording, and do not delete the fact meanwhile"; the plan's step 3, "fix the claims that are false today".

**5. Do file:line citations stay in an entry?** (Sorting map Q2; the re-sort test met the same point as gap 2.3.1 and took the other reading, its decision 5.)
- Answer: no. The entry keeps the file and the class or method to search for; the line number stays in the report. Correct the re-sort test's reading in the rules' revision.
- Source: his mechanism rule taken 2026-12-01 06:55:25Z, "the route and the classes to search for"; `coordinator` `references/record.md`, question 4: "a line number, a list of sites, a timing? Leave it in the report, and name the section"; his 2026-12-01 06:10:12Z: "Reports are sources for these facts, so it is already in there." The checks of 2026-11-24 found moved lines in five entries.

**6. Which way pointers run: an emptied entry, a row that cites an entry, POSITIONS that cites a skill.** (Re-sort Q5; specification Q3; the two back-edges of the specification report's draft table.)
- Answer: an entry whose every claim leaves is retired and its number is never reused; every pointer to it is repointed. A ledger row never points to a FACTS or POSITIONS entry, since entries point to rows and the record forms no cycle; R-430's and R-663's notes lose their entry numbers. POSITIONS never points to a skill, for the same reason: the skill encodes the decisions. P-96's last sentence and P-19's skill pointer are brought in line (tell him, with old and new words).
- Source: his 2026-10-22T10:46:58Z, "the fact and position doesn't need to have a backlink. So that's the DAG idea that I want here to enforce", and his yes at 22:19:08Z (HIS-WORDS 2.6); his 2026-11-24T13:41, "This rewrite creates a cyclical dependency. Facts can never cite skill" (HIS-WORDS 5.3); the rule taken 2026-12-01: `record.py` split "lists every pointer to the old number in every file"; `coordinator` `references/record.md`: a number "is permanent and never reused".

**7. Should the template stop new positive rows?** (Positive rows Q2.)
- Answer: yes, (a): the template's line, the refusal in `ledger.py` `add` and `rewrite`, and the sentence in the ledger pass's `writer.md`. That pass's README asks his yes for any change of its briefs: put the one sentence to him as a line to approve, not as an ask.
- Source: his 2026-11-24T13:08, "the point of the ledger is to keep the ledger gap is inventory for the planning", and 14:00, "we have created the ledger so that we know what is broken" (HIS-WORDS 2.9); his 2026-12-01 05:13:47Z question whether "a gap in the process ... tells workers to put positive findings into the gap ledger"; `tools/ledger-pass/README.md:70`.

**8. Does P-180's drop reach the passages that only describe a defect?** (Skills Q1. The coordinator's reading in BOOT.md holds.)
- Answer: (ii) cut each to its rule and a pointer, "walk departs: R-N"; in the orientation, a silent defect that any worker can hit keeps one line, its row and its effect, until the row closes. Five of `revival-changes.md`'s passages (R-746, R-1064, R-923, R-908, R-405) may teach the team's design, not a defect: search the record for each before cutting.
- Source: his rule of 2026-11-30 21:0x, "Pointing to a row is allowed; restating its content is not"; his 2026-12-01 rule to "keep what works and apply it alike to every kept text ... in FACTS, POSITIONS, the ledger and the skills" (HELD, 07:4x to 09:2x); his 2026-11-08T15:17, a path's departure "does not enter the skill as a rule" (HIS-WORDS 5.5); the orientation redesign he took at 2026-12-01 07:13:49Z; his 2026-11-30 21:3x rule on team-design rows.

**9. Where does the rule for unsettled behaviour live?** (Skills Q2. The coordinator's reading holds.)
- Answer: (ii) one sentence in `tests-writing.md`, "assert no answer that a `CONTESTED` row questions", and the seven passages go. First settle `compiler.md:175` against R-1037, which is `NEGATIVE-VERIFIED`: either the row becomes `CONTESTED` or the passage is a plain defect pointer.
- Source: his 2026-11-19 06:2x objection to lists of cases, "a recipe for ever growing rules section in a skill" (HELD); HIS-WORDS 5.1, "few general principles, not many rules or lists of cases".

**10. Do the rows keep their workarounds?** (Skills Q3. The coordinator's reading holds.)
- Answer: (i) the rows keep them; the skill copies none.
- Source: the row template's notes cell, "the workaround" (his P-133 of 2026-10-08, now the template); P-180, the skill "drops each passage that taught a worker to live with one".

**11. No landing step finds a skill passage that rests on a changed entry or a closed row.** (Workflow map, first point, and findings 2 and 6.)
- Answer: correct the existing tools: extend `evidence.py`'s `cites.md` to the skills' parts and `sources.md`, and the sort's "made false" search to read it; closed and rewritten rows reach `judge.md`'s "Next" list and pass `record-landing.js:162`'s filter. Tell him in one line that `evidence.py` already answers his "Doesn't this already exist?" for four record files.
- Source: his 2026-12-01 07:16:05Z, "what we are missing is a process that checks at every landing each passage whose sources change"; 07:49:24Z, "a removal or a fix must get into the input of the skills rewrite somehow"; 07:46:16Z, the report "needs to be cross-referenced using sources"; his rule of 07:2x, correct the workflows that exist.

**12. The landed adjustments that still send a cut "to the report section", and those overtaken.** (Workflow map, fifth point, and finding 3.)
- Answer: correct adjustments 2 and 3 in `entries.md:38`, `check.md:26-27` and `judge.md:24`: the history is the only home of a cut. Drop adjustments 4, 5 and 16. Trial the landing after the re-sort's rules are revised.
- Source: his 2026-12-01 06:10:12Z, "I'm allergic to your phrasing "goes to the report." Reports are sources for these facts, so it is already in there"; the rule taken 06:55:25Z, "Nothing goes to the report"; his 2026-11-30 21:0x, the rewritten texts and the cut to 600 dropped; the plan's order.

**13. Test 2's writing failure: correct `admission.md` and `skill-fixes.md` first.** (Workflow map, third point.)
- Answer: yes: admission by home in `admission.md`, and in `skill-fixes.md` no fix that adds a workaround; a passage that cites a closed row is removed.
- Source: the orientation redesign he took at 2026-12-01 07:13:49Z, "admission, agreed. Removal by source and retention by evidence"; his rule of 07:2x, correct the workflows that exist.

## The coordinator's to decide

**1. Add a third run to the pilot's test of decisions, openings with their main limit?** (Re-sort Q4.)
- Recommend: (b) yes. The test measured safety from the opening alone in 2 of 38 entries with the claim only and in 14 with the main limit. One more blind reader is small beside the pilot, and if the variant wins, the change to his "nothing more" goes to him with the pilot's page.

**2. A positive row's measurement in an entry, and P-88's pointer.** (Re-sort Q6; positive rows Q3: one point, R-298 and R-299.)
- Recommend: F-157 keeps the measurement, R-298 and R-299 close as covered, and P-88 points to F-157 in place of R-299. P-88's "13 to 54 times" is out of date (F-157 measured 58 to 63 at n = 64), so P-88 drops the ratio, as his rule on falsely precise numbers in POSITIONS asks (HIS-WORDS 3.7). It changes no decision; tell him the old and new words.

**3. Where a worker's choice goes when the claim it qualifies moves.** (Re-sort Q7.)
- Recommend: (a) with the claim it qualifies, still marked as a choice; where the ledger holds it as a "deliberate" row, the entry names the row by number. It follows "a sentence that does two jobs goes with the claim it serves", and is reversible.

**4. Which status closes a positive row?** (Positive rows Q1.)
- Recommend: (a) widen `RETIRED`'s definition. It keeps his seven words (P-133, now the template), `ledger.py` already counts `RETIRED` as closed, and closing the rows is his word ("which seems like fine with me", 2026-12-01 05:13:47Z).

**5. Three FACTS entries for the syntax-extension mechanism, or none?** (Positive rows Q4.)
- Recommend: (b) none; the 14 rows retire as held by `apl/lessons.md`. P-10 closed the APL side quest, so no work builds on the mechanism, and `mg-run.sh` already guards the APL program that rests on it. It changes no model line.

**6. Which documents under `explorations/` may Appendix I name?** (Specification Q2.)
- Recommend: (b) only the committed document that holds a change's full reasoning: its decision record, review or report; no probe, output or tool file. It is P-96's own words, "a document in the repository holds the full reasoning", and the probe pointer at `changes.tex:1315` already dangles.

**7. The pointer rule's draft.** (Specification report, "The draft guard rule".)
- Recommend: correct the draft table to settled item 6 (no row points to an entry or a queue item, no POSITIONS entry to a skill), have it cold-read, and put it on the page of skill drafts under "Proposed changes". It names the held list and the review queue, so it waits for his yes to its exact words (`coordinator` `SKILL.md`); that is a page item, not an ask.

**8. The landing as one run again.** (Workflow map, second point, and finding 4.)
- Recommend: one run, at the plan's step 6, after the re-sort. His words settle what runs: the skill update was left out only for the consolidation, "because we wanted to first consolidate facts and then bring the skill in line with the result of the rewrite", and he did not understand "how we landed in a situation where ... the record landing workflow has a disabled section" (HELD, 2026-11-30 09:17); after each landing the orientation and the revival page update (HIS-WORDS 5.2, 6.5). One run or two chained runs is form only; one run leaves no second run to forget, which is test 1's failure. Tell him in one line.

**9. His premise of a Sonnet stage that reads content.** (Workflow map, fourth point, and finding 1.)
- Recommend: tell him in one line that no Sonnet stage of the three workflows reads content today. His own rule settles the tier: "if you dispute Sonnet's ability, we should test it" (2026-12-01 08:30:34Z). The night's find was that test: Sonnet held only with a corrected brief and an Opus check behind it. So the "made false" check runs on Sonnet from `cites.md`'s list, with the Opus sorter checking its marks.

**10. A one-area correction: the landing's skill task, or the coordinator?** (Workflow map, finding 5, against `coordinator` `references/batch.md`, "The landing", step 4.)
- Recommend: the landing's skill task takes the entries that admission sends to an area part, with its cold read, which is his "handed to the skill writer and checked" (2026-12-01 07:13:49Z); reword step 4 for that case. `batch.md` is not among the passages that wait for his yes; it lands after a cold read.

**11. Test 3's replay needs a range that starts where the last landing's ended.** (Workflow map, finding 7.)
- Recommend: run the incremental mode from the README's `base`, the end of the previous landing's range, so that hand corrections between landings fall inside a range. It serves his yes to the three tests (2026-12-01 09:10:03Z) and changes nothing he decided.

**12. The pilot's eighth case, and the map's count errors.** (Sorting map Q3 and its worker's note on `evidence/remains.md`.)
- Recommend: no eighth case: the re-sort test's page already shows him the rules alone on 41 entries, and his reading time is the cost. Correct the two counts that the worker flagged, the 1,245 claims without a role (section 4, and `MAP.md:53`) and the 49 entries with unchecked findings (section 6), by its scripts, in one commit.

## For him

**1. What does the specification's cleanup remove: the row pointers only, or every sentence that says what walk or the compiled path does?**

- Primer: the revised specification names a ledger row in 223 places. An example, `parallelism.tex:20`: "On the compiled path a spawned thread has no methods (R-82 ...)". 186 are in Appendix I, 36 in callouts in the chapters. 62 name a row that is closed now.
- Your rule of 12-01: the specification never points to the ledger, "no bug mentions in specs". It does not say if the sentence around the pointer goes too.
- Two of your decisions put such a sentence in on purpose: P-59's callout states walk's coercion limit, and P-97's says that neither path builds `covariant`.
- The worker skill has asked since October for each departure with its row (`specification.md:22`, `:58`). That came through P-96's hand-off to the skill, not your word.
- A departure sentence goes false when its row is fixed. That was climb batch 9's one blocking finding, and every brief since asks for "sentences made false".
- Not needed for the switch-over or microGPT.

Options:

1. Cut the pointers only: 223 parentheses, 6 sentences reworded. The departure sentences stay and go false as rows close.
2. Cut every departure sentence, about 196 with a row and more without. The text says what a change means for programs; each departure stays in its row, found by `ledger.py find --cites FILE`. P-59's and P-97's callouts lose that sentence. The skill's three passages change with it.
3. As 2, and a script lists each section's departures from the rows, on a page outside the specification.

How they weigh: 1 is the smallest pass, but keeps the cause of the batch 9 failure and the upkeep. 2 ends both, and bends P-59 and P-97 by one sentence each. 3 adds a tool for a view that no work needs yet.

Recommendation: 2, with P-59 and P-97 reworded to match. Default: 2.
