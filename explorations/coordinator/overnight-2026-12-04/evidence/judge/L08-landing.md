<!-- L08's ruling for the night of 2026-12-04, by Fable 5.1: whether the corrected record-landing workflow (local branch workflow-corrections-draft at 43771ba62) and the entry's new form in the skills (local branch skills-2026-12-04 at fe3cd3d21) land on main tonight, from the second replay of climb batch 37b's landing (trial-L02/landing-37b-replay, commits 9ba6d5c3f and a0ea9458a) against GOAL.md's gates, the three tests' second round, the two branches' whole diffs, and the pilot's judgement R07; each place where a later landing would not keep the gates, with its smallest correction. -->

# The corrected landing and the entry's form, ruled on before they land

Read: `GOAL.md`, `00-common.md`, the brief; `git diff main...workflow-corrections-draft` whole (29 files, +1584 -103) and `git diff main...skills-2026-12-04` whole (4 files, +62 -31), and the resulting `record.md` and `records.md` whole; `process-engineering/workflow-correction-drafts-2026-12-02.md`; `reports/L01-landing.md`, `L03-trial.md`, `L04w-landing.md`, `L03-trial-l04w.md`, `L07-landing.md`; `judge/LF1-landing.md`, `R07-pilot-2.md`; the postmortem's `REPORT.md`, section 1; the skills' second cold reads (`fortress-skills-1204/tmp/overnight-12-04/skills/cold-read-*-2.md`); the second replay's `diff.md`, `owed.md`, `entries-report.md`, `routing-report.md`, `check.md`, `mech-final.md`, `final.rewrite`, the commit messages and the record diff of `9ba6d5c3f`; the first replay's commits for comparison; `main`'s drift since each branch's base. Nothing run but `git`, `grep`, `awk` and `sed`.

Verdicts: the landing's branch **LAND AFTER CORRECTIONS**; the skills' branch **LAND AFTER CORRECTIONS**. The skills' branch lands first (section 5).

A note on the inputs: `trial-out/landing-37b-replay/` and `trial-out/landing-37b-replay-L02/` are empty folders. The two replays' outputs are only in the run folders committed on their branches (`trial-L02/landing-37b-replay` at `a0ea9458a`, `trial-L02/landing-37b-replay-L02` at `71adeb59c`); I read them there. The logs went with the worktrees.

## 1. The second replay against the gates

The second replay ran L04w's briefs (`67f00894a`) at `fc9b75abb`, with the old `record.md` in its worktree. So it tests LF1's corrections 1 to 26 as L04w worded them, and not L07's changes (`43771ba62`), which point the briefs at the new `record.md`. The first replay's figures are LF1's; the landing of 2026-11-30 is the third column.

### Measured

| | second replay | first replay (LF1) | landing of 2026-11-30 |
|---|---|---|---|
| FACTS characters, from 441,368 | 441,012 (-356) | +1,485 | -186 |
| openings' characters, from 61,773 | 61,611 (-162) | +119 | not measured |
| entries, from 348 | 349 (F-422 split off F-325) | 348 | 348 |
| entries over 600, from 311 | 312 | 311 | not measured |
| FACTS entries rewritten | 37, 11 of them by citations alone | 24 | 10 |
| POSITIONS | 4 rewritten, P-182 added | 4 rewritten | P-174 |
| rows rewritten | 1163, 1036 | 1163 | 1163 |
| splits and merges | 7 (F-19, F-285, F-314, F-323, F-329, F-325, F-398) | 0 | 0 |
| held | 1 (F-420) | 0 | 0 |

The growth is gone: the postmortem's mode (FACTS grows at each landing "each by an owed change") does not show here. Thirteen entries grew (`mech-final.md`; F-363 +680 and F-369 +885 the largest, the second a merge), and `diff.md`'s "Measures" names each with its added sentences and the decision each changes, as LF1's item 20 asked.

### Gate 2, no claim lost: holds

Each cut has its home: the history (F-35, F-63, F-276's measurement, F-316's handle and status words, F-327, F-332, F-367, F-379), the entry that owns the claim (F-350, F-85, F-316, F-420, F-422, F-369), or a row's history (F-421's `CMP`, `LEXICO` and `isNothing`, which state the specification's rule that the library follows). F-245's pointer to F-276 was repointed to the report section when the list it meant left F-276 (the checker's C9, fixed). F-420's cut was held because its gloss said less than its ground. Nothing that a decision needs left.

### Gate 3, one subject: kept where the sort saw it; two entries pass by the agents' reading

The sort chose "split" or "merged into" seven times where the first replay chose "the pass" with a remark, and the writer did each (LF1's items 1 and 7 work). The checker's new class "subject" failed nothing. Two entries that LF1 named stay as one: F-341 (the sort's C27: "one subject: walk's numeral: its default, its conversion where a place fixes a type, its dispatch, and where its type may be written"; the writer kept it for want of a whole list in rung L's report) and F-363, whose opening is "A superscript follows a dotted access and a parenthesised call on both paths" while its body now holds walk's postfix operator after an exponentiation (+680). The sort read F-363's subject as "what a superscript or a postfix operator may follow" (C29), the checker passed it, the judge applied it. Under the pilot's form (R07, rule 1 and rule 9: the opening is what all the claims share, and a claim moves only to an owner whose opening would lead a searcher to it), a searcher for `n^2!` is not led to F-363 by its opening. The class exists and the agents applied it; the test that the class gives ("claims that answer different questions and change apart") did not decide these two. Correction 3 below gives the class the owner's-opening test, which the skill's new text should hold too (section 4, correction S2).

### Gate 4, pointers one way: kept by the new class, but for one entry that no stage may touch

The class "direction" caught four: F-363's restated workaround (cut), F-299's skill source (rewritten whole, the sort's omission), row 1169's "(F-52)" (the row withdrawn), and F-53's "(the `coordinator` skill's `references/batch.md`, ...)". F-53's stands in the landed record: `entries.md`, "What stays as it is", and `sort.md`'s bullet on F-53 and F-240 let a sentence of those entries change only where the commit stage named it false, so the checker routed it to the coordinator (C98), who runs no step in a landing. At every landing F-53 fails gate 4 and nobody may fix it. Correction 2. The other pointers hold the form: rows by number with a few words (F-367's row 1036, F-363's row 1163, F-417's row 1164 "stops when the clause is taken", F-422's rows 919 and 922), no row names an entry, the skill is cited by no entry but F-53.

### Gate 5, true: holds

Checked against the replay's own sources and the checker's citations: F-419 now says what the code shows and names each evidence's kind (rung L's report for walk, `TypeHierarchyChecker.scala:195-201` read for the checker), and the row for it was withdrawn because nobody ran the pair (C56); F-363's `n^2!` and `n^T!` rest on `tests/PostfixAfterExponentiation.fss` and row 1006's reproducer, and the helper's second refusal, which nothing ran, went to row 1163's notes as a refusal that "went with row 1006's fix; no test holds it" (LF1's item 9 met); F-383 names `fail` from `FileTests.java:383-386`, "read in the harness's code", and the red `try` run as observed; F-85's title keeps "that the compiled checker refused" after the checker's fidelity failure; row 1163's probe keeps `V`'s definition; P-182 condenses his message of 2026-11-30T05:38:52Z, which the history quotes whole after the checker asked for it. F-396 widened to row 1151's rewritten claim, which is its ground.

### Gate 6, the opening: not in the pilot's form, as expected

The replay ran before the form reached the briefs: F-422's opening holds two claims and a defect ("... and a generic method called on an assumed receiver stops"), F-421's and F-85's two claims each. L07's `check.md` class "form" now checks "its opening, its body's parts in their order" against the new `record.md`, and `entries.md` has the writer rewrite a whole entry in that form. No run has tried it. R07 (section 3, item 2; rule 11) showed an agent checker passing numbered openings twice, and asked for a mechanical check; the landing has none. Correction 1.

### Gate 7, the checks: holds

`mech-final.md`: every check passes at `fc9b75abb`, with `lengths.py`'s FACTS line in the summary (LF1's item 20), `plan-moves.py`'s two LOOK lines answered (C81, C82), `check-index.sh`'s two unresolved paths the base's.

### LF1's corrections, as the replay shows them

Worked: 1, 2 (two weight-none passes in the first test's sort, 21 against 23 here, each with its ground), 3, 4 (one passage a bullet in `owed.md`'s C92 to C94), 5, 6 and 15 (each grown entry's sentences judged in `check.md` under form, with the question), 7, 9, 10 (the fix round reworded 27 cold-read points and named each point left with the record's reason), 11 (the headings "Not in owed.md", "For the skill writer", "Decisions not taken", "Questions for the curator" stand in `entries-report.md`), 12, 13 (the routing writer's four "Not in owed.md" lines), 14 (subject 0, direction 4), 16, 19, 20, 21, 24. Not shown by this replay: 22 and 23 (the admission; shown by the tests' second round, section 2), 25 and 26 (the skill writer and the one run; no run yet).

### Smaller faults

- The entries writer and the routing writer could run neither `record.py`, `ledger.py`, `python3` nor `git` in their headless sessions ("each call needed an approval that the session does not get"), so `checks.sh` was the first to apply and check. Known since the trial of 2026-11-24; the chain held.
- P-182: a landing wrote a new POSITIONS entry from the curator's recorded words (kind "answered", `owed.md` C52), where no entry held his ruling of 2026-11-30 on row 932. `record.md`'s rule ("Write a decision into POSITIONS in the next commit after the curator states it") is the coordinator's duty, done here by the workflow with his words in the history and "he is told" in `diff.md`. It is his decision, not a proposal, and the entry condenses the message faithfully. For his information (section 5), not a bend.

## 2. The three tests' second round

L03's ruling holds: PASS 3 of 3 on L04w's briefs, each passage in the output it names, and the second round is better than the first on LF1's points: the admission finds `:93` and `:116` by the search by subject (item 23), cuts the prelude sentence instead of writing a one-area claim into the orientation (item 22, L03's note 1 answered), cuts `:85`'s pointer-less limit by P-180 where round 1 kept it for the curator, and the sorts split and merge where round 1 passed entries whole. Two of L03's notes bear on the briefs:

- Test 3's sort put four skill passages (`L41`, `L112`, `L116`, `L93`) in one bullet, C49, as a "backlog" of kind stale; `skills.sh` copies the bullet whole. Item 4's "one passage to a change" binds a passage found false; the reminder slips past it. Correction 5.
- Test 2's admission added a silent-defect line for row 1 under "Implementation limits". It is the brief's own exception (home 1), with its row and no workaround; the orientation's judge decides it. No correction.

The first live landing in one run is still the only test of the chain from Land to the skill's commits (LF1, section 2; L04w): `check-landing.js` stub-runs it, 28 checks, and the fixes stage of test 2 ran as a Workflow agent, not the headless writer.

## 3. The landing's branch: does each later landing keep gates 2 to 7 on what it writes?

Yes where a run has shown it (gates 2, 5, 7; gates 3 and 4 on what the sort lists and the classes catch), with L07's changes consistent with the new `record.md` (its question numbers 2 and 6, "The pass" step 5, `writer.md`'s steps 4 and 10 on `main` are the state line and the 600) but unrun, and with these places where it would not:

1. **No mechanical check of an opening** (gate 6; R07 rule 11, section 3 item 2: the agent check missed numbered openings in two runs). The landing's `checks.sh` runs `record.py check`, which does not report it, and the form class is an agent's. Correction: `checks.sh` adds one step after `lengths.py`: for each entry line of the applied file (`record.apply`, or `final.apply` at `final`), the bold opening is grepped for `R-[0-9]+`, `P-[0-9]+` and `F-[0-9]+`, and a summary line "openings with a number: F-N, ..." joins `mech-ROUND.md`'s head; `judge.md`, "The verdicts": an entry that `mech-final.md` lists there is held. Files: `tools/record-landing/checks.sh`, `judge.md`.
2. **F-53 and F-240 may not be brought to the form** (gate 4 fails on F-53 at every landing; the replay's C3 and C98). Correction: in `entries.md`, "What stays as it is", first bullet, and `sort.md`'s bullet "The gate's figures in F-53 and F-240 are the commit stage's": the figures and the sentences that carry them are the commit stage's; a pointer to a skill, or an account of earlier gates, in these entries is the pass's to cut, and gets a change of kind "the pass" with that cut alone. C98's finding on the commit stage's form stays for the coordinator, since the next gate writes the entries again. Files: `tools/record-landing/entries.md`, `sort.md`.
3. **The subject class has no test that decides F-363 and F-341** (gate 3). Correction: `check.md`, class "subject", one sentence after "its claims answer one question and change together": "A claim that the entry's opening does not cover, so that a search by the claim's words would not lead to the entry, is another subject: it moves to the entry whose opening covers it, or to a new entry." The same test in `sort.md`'s first bullet of "What decides a line", after "Its home follows its subject". Files: `tools/record-landing/check.md`, `sort.md`.
4. **A rewritten row is checked only against the entries that name it** (gate 5 on rows; R07 section 5, item 3, from R-1008 in the pilot). Correction: `check.md`, class "fidelity", one sentence: "A row of `rows.rewrite` is read whole, also one rewritten only to cut a number, and each sentence of it that states a behaviour is checked against the entry that owns that behaviour's subject (`facts-extract.sh 'ledger-find:WORDS'`, the openings), not only against the entries that name the row." File: `tools/record-landing/check.md`.
5. **A skill bullet of another kind reaches the writer with several passages** (test 3's C49). Correction: `sort.md`, the bullet "Check the skill in the same way", after "Give it no other home": "This holds for every bullet of "For the coordinator" that names a passage of the skill, whatever its kind: one passage a bullet." File: `tools/record-landing/sort.md`.

Not corrections, for the first live landing to show: L07's pointers into the new `record.md` (the briefs assume the skills' branch on `main`: section 5); the one run from Land to the skill's commits; the `late` run for climb batches 36b, 37 and 37b, whose stages after the landing never ran.

## 4. The skills' branch: does the text say the form that the pilot proved, and nothing more?

Against R07, section 6, rules 1 to 12, and its sections 2 and 3:

- Rule 1 (the opening), rule 2 (read whole), rule 3 (the body's parts in his order, the evidence and its kind), rule 4 (the one test, as questions 1 to 6, with question 4 keeping the evidence and the report section, L04w's decision 3), rule 5 (the few words of a pointer and a mark: the subject and whose decision it is, never the status word; R07's section 3, item 1, and section 2, item 6), rule 6 (one way: no row names an entry, no entry names a skill), rule 7 (a term to the concepts list), rule 8 (as long as its claims need; the 600 a measure), rule 10 and 12 (the consolidation's steps, the chunks side by side, a crossing claim kept twice and never nowhere, the test of decisions with the trace by the two texts' sentences, every landing by the same form), the search before a removal with its provenance: all stand in `record.md`, in the register of the part, and the second cold read's twelve flags are answered (the glossary's pointer, the two sentences of the pointer rule, "deliberate (R-N)", the status words set apart from whose decision a choice is, the replacement by "It builds P-N" when he decides, the trace's partial case, two readers a side). `records.md`'s hand-over carries the opening's words, the limits, the defects by row with whose decision their repair is (R07's correction), the evidence's kind, and no skill cited.
- Rule 11 (two mechanical checks in the tools) is a tool change, not a skill sentence; `record.md` claims nothing false about the tools ("Its list of entries over 600 characters is a measure"). Correction 1 of section 3 carries it into the landing.

Two places say less or more than the pilot proved:

- **S1. `records.md`, "Writing to the record", the hand-over's third item: "the choice that a later worker would get wrong without it. If you can name none, leave the fact out."** The pilot proved the removal test on entries, by the pass, with the search before a removal and the whole text kept in the history (GOAL, gate 2; R07 rule 4). A hand-over has no history: a fact left out there is gone, and the rung worker, in building mode with its one area in view, is not who sees which decision of the coordinator's a fact bears on. "A lost decision is the failure" (GOAL). Correction: "If you can name none, say so: the pass decides by its questions." File: `.claude/skills/fortress-repo/references/records.md`.
- **S2. `record.md`, "What an entry is", the split bullet: "Before you split, look for an entry that already holds the claim, and move the text there."** R07's rule 9, proven on F-59, F-422 and F-143: a claim moves only to an owner whose opening would lead a searcher to it, else to a new entry. The bullet's test ("already holds the claim") is narrower than the proven one and lets a claim join an entry that mentions it without owning it (the replay's F-363). Correction: "Before you split, move the claim to the entry whose opening would lead a searcher for it there; where no opening would, it is a new entry." File: `.claude/skills/coordinator/references/record.md`.

Nothing else in the two files says what the pilot did not prove. `sources.md`'s line on R07 names the file without a commit (the cold read's flag 6, low); not a form fault.

## 5. What bends a decision of the curator's

Nothing bends one. Four readings and facts for him, each the coordinator's reading that keeps his decisions:

- **His rule of 2026-12-03 at every landing** (`entries.md:38`, `check.md:26`, `judge.md:24`; L04w's item 1). GOAL's last section makes gates 2 to 7 every landing's by his rule of 2026-12-01, and gate 2 carries the removal rule. The replay removed by it (F-421's three specification restatements, F-276's measurement) and FACTS shrank where it grew before. The reading to confirm with him stays as L04w put it.
- **A false orientation passage whose true words belong to one area** (`admission.md`, item 22): the true claim goes to the area's part through the skill writer, which he does not see first. His word of 2026-11-30, 21:3x, is about passages already in the orientation, which keep their place; this is a new sentence that a rewrite would have brought in. The test's second round shows it working (test 1's prelude sentence). The other reading, that he also sees where such a claim goes, is L04w's item 2.
- **P-182** (section 1): a landing wrote his ruling of 2026-11-30 into POSITIONS from his recorded words, him told. The record acted on the ruling already (the check removed, rows 932 and 939 retired, F-415 removed); the entry gives it its one home.
- **`README.md:28`, "The briefs change only at the curator's yes"**, stands on the branch while the night lands the briefs on his word that gave the night to the landing workflow (`00-common.md`). No bend tonight; the sentence is for him to keep or drop in the morning.

## 6. For L09

- Order: the skills' branch first, then the landing's. L07's briefs name question 2 and question 6 of "What an entry is" and "The pass", step 5, which exist only in the new `record.md`; a live landing's worktree is at `main`'s head. If the skills' branch does not land, the landing's briefs point at the wrong questions and the landing's branch holds with it.
- Rebase: `main` since the landing branch's base `109a14946` changed `tools/record-clarity/*` (seven files), `tools/orientation/regression/key.md` and `fortress-repo`'s `sources.md`, none of which the branch touches; since the skills branch's base `832988d7c`, `main` changed `fortress-repo`'s `sources.md` at lines 725 and 790, where the branch appends at its end. No conflict is expected on either.
- The replays' outputs are on the two trial branches only (above); the empty `trial-out/landing-37b-replay*` folders hold nothing to keep.
- The first live landing in one run is the trial of what no run tried: L07's pointers, the chain from Land to the skill's commits, and the five corrections above once worded.

## Final message

LAND AFTER CORRECTIONS
LAND AFTER CORRECTIONS
checks.sh (with judge.md): grep each applied entry's opening for R-N, P-N and F-N into mech-ROUND.md's summary, and the judge holds an entry listed there (R07 rule 11; the replay's F-422 and F-421 openings hold two claims and a defect, and no mechanical check sees an opening).
entries.md "What stays as it is" and sort.md's F-53/F-240 bullet: the commit stage owns the gate's figures only; a skill pointer or an account of earlier gates in F-53 and F-240 is the pass's to cut (F-53's skill pointer fails direction at every landing and no stage may touch it, C3/C98).
check.md class subject (and sort.md's first "What decides a line" bullet): a claim that the entry's opening does not cover is another subject and moves to the entry whose opening covers it or to a new one (F-363's postfix clause and F-341 passed subject 0 where LF1 found two subjects each).
check.md class fidelity: a rewritten row is read whole, each behaviour sentence checked against the entry that owns that behaviour's subject, not only the entries that name the row (R07 section 5, item 3).
sort.md "Check the skill in the same way": one skill passage a bullet whatever the bullet's kind (test 3's second round, C49 bundled four passages that skills.sh copies whole).
records.md, the hand-over's third item: "If you can name none, leave the fact out" becomes "If you can name none, say so: the pass decides by its questions" (a hand-over has no history; the pilot proved removal by the pass with the history, not by a rung worker).
record.md "What an entry is", the split bullet: a claim moves to the entry whose opening would lead a searcher for it there, else to a new entry (R07 rule 9; "an entry that already holds the claim" is narrower than the proven rule).
Land skills-2026-12-04 first: the landing's briefs name questions 2 and 6 and "The pass" step 5 of the new record.md; neither branch's files moved on main since its base, so no rebase conflict is expected.
The second replay keeps gates 2, 5 and 7, and 3 and 4 where the sort listed and the classes caught: FACTS -356 against +1,485 in the first replay, openings -162, seven splits and merges, F-420 held; the three tests' second round PASS 3 of 3 holds; nothing bends a decision of his, with L04w's two readings and P-182 for his information.
DONE
