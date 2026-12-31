# Cold read: two episodes

Source read: `/tmp/claude-0/s/942566632896/scratchpad/coldread/before.txt` (two episodes).

Context read, per the brief: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and a term lookup in the skill's `references/` (excluding `revival-changes.md` and `sources.md`). Not read: the record, its history, git, any report, `record-rule-draft.md`, `tools/record-test/`, the coordinator skill.

Terms resolved from the skill:
- curator, brief, record, probe, climb batch, rung, gate, ledger row, report: `SKILL.md` ("The record", "Rules for every task", "climb batch", "probe").
- FACTS, POSITIONS, INDEX: `SKILL.md`, "The record".
- coordinator: `SKILL.md` says the coordinating session boots by the `coordinator` skill. That skill is not readable for me, so its contents are unknown.
- Opus, Sonnet, Fable: named as model tiers in `references/committing.md`, line 21.
- history file: `references/records.md` (lines 93, 154–155) uses "history files" for files that keep old rows and lines whole. The skill's own "history" means git history, so the episodes' "history" is the record's history file, not git.
- Not found anywhere in the skill: skeptic, protocol, record.py, batch script, "a few lines", compaction (only named in passing in `SKILL.md`'s description, not defined).

---

## 1. 10-12-record-consolidation

**Matter:** The coordinator reads FACTS and POSITIONS whole at each start, and they had reached 361K characters. The curator wanted what can influence a decision kept there, with a pointer to the report for what is only looked up. The first cut, from a brief that only guarded against loss, took FACTS from 303K to 258K. That saved little: the median entry stayed at 1.15K, and each start read about 6% less. The reason given: the coordinator had read the task as a cut of history (dates, commits, superseded numbers). Most of each entry was detail that still held and was also in its report. The measure (keep what a decision could rest on) was lost on the way to the brief, and every check looked for loss, none for size.

**Way:** In order, with what did the work and what failed:
1. A brief turned around: default to cut, a size of 600 characters per entry, loss-checking not the goal because history and reports keep everything. Tried on the ten largest entries: 36K became 6K, and the curator read old beside new. This set the measure. (Worked.)
2. A one-page definition of a good entry (`record-rule-draft.md`, Part 2) with questions for each sentence. Nine principles tried first had not shown how to decide a sentence; the questions did. Questions in the text: does a reader who has only the entry act otherwise without it; does it say how the fact came about (then the history); is it needed only while doing the work (then the report, and the entry names the section); does another entry or a skill say it (then its number); can a newcomer follow each word and tell what each number counts?
3. An outline of the skill chose which entries are rules of work and leave for it; those were not rewritten. The rest split into nine groups of 19–42 entries. A Sonnet scout listed each entry's sources, whether they still exist, and the section with the detail. An Opus writer, given the curator's goal and told to follow the definition "exactly", rewrote each group and noted under each entry where its cut text now stands.
4. The bound is per group, not per entry: 600 characters times its entries. One entry may run longer if others pay, and the writer names the decision that needs the room.
5. Two groups were applied first and tested. The other seven writers were meant to wait, but started before the result, to save time. `record.py` copied each old line word for word into the history.
6. At the end the rules of work left the record, each only after a search found it in the skill. Three waited until the skill had them.

Test: not whether text was lost, but whether decisions stay as good. Ten situations, written by Fable from the old entries, were answered by a fresh Opus reader with the old entries and another with the new ones; both could open the reports; the grader did not know which was which. Both scored 27 of 30. One real loss was found (an entry no longer said what its 14 errors were) and one sentence repaired it.

Result: FACTS 258K → 90K characters; POSITIONS 103K → 34K; the median fact 1,149 → 576. The next start took 238K tokens. A review by Fable was offered and refused by the curator.

**Next time:** The episode has no explicit next-time section. From the method and the open item:
- Do: give the rewriting brief a size and a default to cut; use a definition with questions and examples; test decisions, not losses; keep the rules of work in the skill, and move them only after a search finds them there.
- Avoid: a brief that only guards against loss; retelling the measure in notes (each retelling dropped part of it).
- Fix first: the batch script still asks for "a few lines", so new entries will grow again. The text says the coordinator's skill asks for the short form, but the script does not.
- The text does not let me: say whether the 600-character size fits entries outside the ten largest; say how strong the test is (only 14 of 308 entries were tested, one reader per side); see the nine principles or the definition (both in a file I may not read).

**Could not resolve:**
- "The record did not hold that" (Why): either the record (files) did not contain the one-number measure, or the report did not. I guess: the measure was written down nowhere. Unclear wording.
- "each retelling in a note": a note is either a file in the record or a message. Guess: a note file under `explorations/`, since INDEX lists notes. Unclear.
- "36K became 6K": the ten entries together, or one entry. Guess: the ten together. Unclear wording.
- "cut 118K and wrote 78K back": guess: 118K removed, 78K new text written. Unclear, minor.
- "some 240 were to stay in 145K": 240 × 600 ≈ 145K fits. Reads two ways: one group, or all groups. Unclear wording.
- "the section with the detail" / "names the section": which section of the report. Guess: a heading in the worker's report. Unclear.
- "where the cut text now stands": guess: the place where the removed text is now kept (the report or the history). Unclear.
- "its 14 errors": is 14 the number of errors that the entry listed, or a kind of error. Guess: the entry listed 14 cases. Unclear.
- "27 of 30", "all nine 30": 30 is the maximum; the text does not say how points were given (ten situations times three?). "All nine 30" is unclear: guess, all nine groups reached 30 of 30 in the later test.
- "since the last time it had wanted to keep everything": "it" is the curator or the review. Two readings.
- "a start" and "the next start": the coordinator's reload after compaction. Guess. Unclear wording.
- Nine groups versus "six groups of FACTS": the split between FACTS and POSITIONS is not given. Guess: six FACTS, three POSITIONS.
- "11.5M tokens written": output (generated) tokens, or context tokens. Guess: output. Unclear.
- "record.py": a script; the text says only that it copies each old line word for word into the history. Not in the skill.
- "Nine principles" and "Part 2": in `record-rule-draft.md`, which I may not read. Not a language concept.
- Fable: a model tier (`committing.md`). Resolved.

---

## 2. 09-19-boot-size

**Matter:** The boot is what the coordinator reads after each compaction: the protocol, FACTS, POSITIONS and INDEX. The curator accepted 125K tokens for it, so the curator need not be the project's memory. But the curator also held that the model works worse as its context fills. The boot grew from 124K tokens (20 September) to 245K (27th) and 310K (29th), and FACTS drove it: 53 KB, 155 KB, 333 KB on those dates. The cause: new text came in faster than any cut took old text out. Each landed batch added about 14 KB, because every rung's worker wrote its whole finding into FACTS and again into its report. The rule asked for no less: a fact "at the length it takes".

**Way:** In order, with what did the work and what failed:
1. 19–20 September, sorting out (worked in part): a worker moved whole entries into a history file, word for word, and a script proved nothing else changed. What goes: a state the tree no longer has, a measurement that a later one replaced, or the course of finished rungs. FACTS 102 → 71 KB, then a day later 108 → 53. The second brief named four kinds of entries that go and a target of 100 lines; the file ended at 100. The text says such cuts last only while old entries remain.
2. 24 September, condensing (worked): 19 entries became the fact or rule as it stands; sections followed the areas of the tree, not the events. 100 → 79 KB.
3. 29 September, by the rules on file (weak): "When unsure whether a detail is still relevant, keep it", with no size, since the curator refused one. Only what later work overtook went. 17 of 160 entries changed; 333 → 326 KB.
4. 30 September, a rewrite by Fable as what is true now (worked for POSITIONS, not FACTS): dates, origins, counts and incident stories went. POSITIONS 99 → 63 KB; FACTS only 328 → 284, because its 160 entries were nearly all current. The coordinator then said the question was scope, not provenance: which numbers and details belong in FACTS and which in the report.
5. 2 October, detail to the report (the one that worked most): for the 65 entries from rungs, the brief named what stays (title, what is true now, place in the code, tests, open rows, source) and what goes (how it was measured, the run's numbers, the skeptic's story, timings, anything the cited report holds), with a size of a few hundred bytes. What no report holds stays. These entries went from 158 → 66 KB; the file from 311 → 219. The same day, the batch script asked each rung for the fact, its source and its test in a few hundred bytes, and the merge stage cut a longer one.

Not taken: targets of 25K and 40K tokens (the curator wanted relevance and fidelity to decide); INDEX out of the boot (the curator wanted all three files in context); a second agent holding the record and answering questions (questions only get asked if someone thinks of them, and past failures came from questions nobody knew to ask).

Result: no cut was tested for whether decisions stay as good. The largest, 92 KB, came from the 2 October brief. No cut of September held more than some days. The boot after the last cut took 250K tokens, not 285K, nearly all of it from the shorter FACTS.

**Next time:** The text has no explicit next-time section. From the method and open item:
- Do: write each entry as the fact at a few hundred bytes, with detail in the report; set a size and a list of what stays and what goes in the brief; cut what later work overtook; measure the boot after each batch.
- Avoid: folding new text into FACTS before a cut (eight of ten consolidation passes grew the file); cuts with no target; each rung writing its whole finding into FACTS.
- The text does not let me: say whether the new entry rule keeps FACTS small (the episode says this is open); say whether the cuts keep decisions as good (not tested); list the four kinds of entries that go (see below); decide whether INDEX should leave the boot (declined, with no test of the alternative).

**Could not resolve:**
- "The four kinds of entries that go": the text lists three (a state the tree no longer has, a replaced measurement, the course of finished rungs). The fourth is not given. Unclear, and it blocks a "Next time" that depends on the list.
- "the file ended at 100": the target was 100 lines, while every other figure in the cut is in KB. Unit change without comment. Guess: lines. Unclear wording.
- "So much goes only while old entries stand in the file": guess: the removable text exists only while old entries remain, so such cuts shrink over time. Two readings.
- "the protocol" (a boot file): not defined in the text or the skill. Guess: the coordinator's procedure document. Lacking concept.
- "the skeptic's story": not defined in the text or the skill. Guess: the account from an agent whose job was to check claims. Lacking concept.
- "all three files in its context": which three? Guess: FACTS, POSITIONS and INDEX (the protocol is not a file in the text). Unclear.
- Numbers that do not reconcile: batches brought 244 KB, of which "workers with probes 98, the coordinator 44", leaving 102 KB unattributed. FACTS was 71 KB at the end of 19 September and 108 KB at the start of 20 September, with no cut between them. It ended 29 September at 326 KB and began 30 September at 328 KB. It ended 30 September at 284 KB and began 2 October at 311 KB. The text gives no batch or cause for these rises. Unclear.
- "one by 28 KB": guess: that one of the eight growing passes added 28 KB. Minor.
- "compaction": named in the skill's description but not defined. Guess: the context is summarised and the coordinator restarts from its boot files. Lacking concept.
- "the boot": defined in the text. Resolved.
- "the stage that merges": the merge stage of a climb batch. Resolved by the skill's definition of climb batch.
- "probes", "rungs", "open rows", "ledger": resolved by the skill.
- "the debug build of the history", "optimized build": guess: FACTS is the release form (what is true now, short), the history is the debug form (everything). Resolved by a software analogy; the text uses it as a picture.
- "Opus", "Sonnet", "Fable": model tiers (`committing.md`). Resolved.

---

## Summary for the coordinator

- 10-12-record-consolidation: clear in the main. Several phrases read two ways (listed above); none stops the meaning of the decision or the method.
- 09-19-boot-size: clear in the main, but blocked on two points: the "four kinds" of entries that go (only three are given), and the undefined "skeptic" and "protocol". The unreconciled sizes and the "100" unit do not block the decision.
