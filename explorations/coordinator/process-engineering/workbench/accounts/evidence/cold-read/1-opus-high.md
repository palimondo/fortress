# Cold read of `before.txt`: two episodes

Read: the brief, `before.txt`, `CLAUDE.md`, the core of the `fortress-repo` skill, and two word searches in its `references/` (without `revival-changes.md` and `sources.md`) for the terms below, plus one search of `records.md`. Nothing else of the record. Sums marked "my sum" are arithmetic on the text's own numbers, not checked elsewhere.

## 1. 10-12-record-consolidation

**Matter:** The coordinator reads FACTS and POSITIONS whole at each start, so each character in them costs context every time. The curator wanted only what can influence a decision to stay, with a pointer to the report for the rest. A first try, by seven Opus workers with a slice each, took FACTS only from 303K to 258K characters, and the typical entry stayed as long as it was. The cause was the brief:

- The coordinator took the task to be removing history (dates, commits, old numbers). Most of the bulk was detail that was still true, and that the report held too.
- The curator's measure, that an entry keeps the one number on which a decision rests, was given in a talk with an example. It was not recorded, and faded with each retelling.
- The brief had no example and no size. It listed much to keep, and every check asked "was something lost?", none "was enough cut?".

**Way:** In order:

1. The brief was turned round: cutting is the default, with 600 characters for an entry. It was tried on ten of the largest entries (36K to 6K), and the curator compared old and new.
2. A one-page definition of a good entry was written, as questions to ask of each sentence, with worked examples. A list of nine principles had been tried first, and had not shown the curator how to decide a sentence.
3. Entries that are rules of work were set apart, to leave for a skill. The others were split into nine groups. For each group a Sonnet scout listed the sources and where the detail stands, then an Opus writer rewrote the group and noted where the cut text now is.
4. The size was set for the group (600 times its entries), so that one entry could be long if others were shorter.
5. Two groups were to be applied and tested before the other seven began. The seven began early, to save time. A script kept every old line in the history file.
6. The rules of work were removed, each after a search had found it in the skill.

The test was blind: ten situations that call for a decision, one reader with the old entries, one with the new, and a grader who did not know which was which. The new entries did as well as the old (27 and 27 in the trial, then 29 and 30 against 28). It found one real loss, which one sentence repaired.

What did the work, as I read it: the default to cut, the questions for each sentence with examples, a size that binds a group, and a test of decisions in place of a check for loss. What failed: the first brief. The text does not separate the parts of the method, so I cannot say which of them mattered most. The text itself limits the test: 14 of 308 entries, one reader on each side.

**Next time:** I would

- write the curator's measure and example down at once, in the curator's words, and put them into the brief;
- make cutting the default, and give a size for a group;
- try it on ten large entries and show old beside new before launching many workers;
- ask the five questions of each sentence, keep the old text in a history file, and test by blind decisions;
- move a rule of work out only after finding it in the skill;
- bound new entries at their source in the same piece of work, since this episode left that open.

I would avoid a list of things to keep with no size, checks that look only for loss, and a review by somebody inclined to keep everything.

What the text leaves me unable to do:

- Find the definition page: `record-rule-draft.md` has no folder. The kit, `tools/record-test/`, has none that I can be sure of either (my guess: `explorations/coordinator/tools/record-test/`).
- Reuse the brief that worked, for the writers or for the scouts: no path is given.
- Say what the early start of the seven writers cost, or whether it did any harm. So I don't know whether to wait next time.
- Say what to do with a sentence that a newcomer cannot follow. The last question has no answer beside it, while the others do. My guess: reword it, or explain the term.

**Could not resolve:**

- "The first try, in the night" and "the evening before": which night? The dates are 12 to 13 October. Guess: the night from the 11th to the 12th, or from the 12th to the 13th, and the talk just before it. Unclear wording.
- "cut 118K and wrote 78K back": that is a net 40K, while 303K to 258K is 45K (my sum). Guess: the rest came from another step, or the counts differ in what they include. Unclear.
- "that evenness 'matters more than any size'": evenness of what? Guess: that the seven slices are treated alike. Unclear wording.
- "had understood a cut of history": I first read this as a cut made in the past. Guess: a cut that removes history from the entries. Two readings.
- "an outline of the skill": which skill? Guess: a skill that was being written or rewritten at the time, `fortress-repo` or `coordinator`, since the cost includes "the rewriting of the skills". "Three waited until the skill had them" has the same gap. Unclear.
- "since some 240 were to stay in 145K": two readings, 240 entries that remain within a total of 145K, or 240 out of a set of 145K. Guess: the first, since 240 times 600 is 144K. Also unclear is whether 145K was a target from the curator.
- "In the trial both got 27 of 30": which trial? Guess: the ten entries of step 1. It could also be the two groups of step 5, but those got 29. How 30 points come from ten situations is not said either; guess: three points each.
- "The first two groups got 29 of 30 in the test, all nine 30, before the rules left": guess: the new record scored 29 after two groups were applied, and 30 after all nine, both while the rules of work were still in it. So the final state, without the rules, was not tested. The text does not say this outright.
- "its 14 errors": of what? An example from the content of an entry. It does not hinder understanding.
- "the first test 2.5M": included in the 11.5M or on top of it? And is "the first test" the trial? Guess: the trial, on top. "Tokens written" could also mean output tokens alone or all tokens. Unclear.
- "The skills grew by only 8K", although 27 and 38 entries moved there, 47K from POSITIONS alone: guess: the skills already held most of these rules, so "moved" mostly means "deleted here". The text does not explain it.
- "the batch script" and "each batch": climb batches are in the skill. The script is not; guess: the workflow script that launches the rungs and merges them.
- "Fable", "Opus", "Sonnet": tiers of the model, and clear. "Ledger rows" and "report" are in the skill.

## 2. 09-19-boot-size

**Matter:** The boot, what the coordinator reads after each compaction, went from 124K tokens on 20 September to 310K on the 29th. The curator had accepted about 125K, and held that the model works worse as its context fills. FACTS caused most of the growth. Text came in faster than any cut took it out: each rung's worker wrote its whole finding into FACTS and again into its report, and the rule allowed any length. The consolidation before each batch folded new text in, and mostly made the file larger.

**Way:** Six cuts, then a change at the source:

1. 19 September: a worker moved outdated entries whole into a history file, with a script proving that nothing else changed. 102 to 71 KB.
2. 20 September: the same, with four kinds of entries named and a target of 100 lines. 108 to 53 KB. This works only while outdated entries are there to move.
3. 24 September: entries condensed to what holds now, and the sections ordered by area. 100 to 79 KB.
4. 29 September: a brief that said to keep a detail when unsure, with no size. 333 to 326 KB, so close to nothing.
5. 30 September: Fable rewrote the record as what is true now, without dates and stories. POSITIONS 99 to 63 KB, FACTS only 328 to 284, since its entries were nearly all current.
6. 2 October: the detail of 65 entries from rungs went to the reports, by a brief that named what stays, what goes and a size. 311 to 219 KB.
7. The same day the batch script began to ask each rung for a fact of a few hundred bytes, and the merging stage to shorten longer ones.

The sixth cut did the most. The fourth failed for its "keep when unsure". The first five share a limit: they removed what was outdated, while the bulk was current detail that a report also held. No cut was tested for its effect on decisions, and those of September were overtaken by new text within days.

**Next time:** I would first measure what comes in and from whom, and bound a new entry at its source before I cut the stock. Then I would cut by scope (what belongs in FACTS, and what in the report), with a brief that names what stays, what goes and a size, and keep whatever no report holds. I would avoid "when unsure, keep it", a consolidation that only folds text in, and cuts by age once the entries are current. I would also not propose again what the curator refused: a token target, INDEX out of the boot, a second agent that holds the record.

What the text leaves me unable to do:

- Know whether the bound at the source worked. The text leaves it open, and does not point to a later episode. From episode 1 I can infer that it did not work well enough: FACTS stood at 303K characters ten days later.
- Find any of the six briefs, the script that proves a move, or the batch script. No path is given.
- Decide whether to propose a size. The curator refused a size on 29 September and token targets, yet the cuts of 20 September and 2 October had a target or a size. Guess: the curator refuses a target for the whole file and accepts a size for an entry. The text does not say it.

**Could not resolve:**

- "19 entries become the fact or rule as it stands": two readings: 19 of the entries were rewritten, or the file was reduced to 19 entries. Guess: 19 were rewritten. Unclear wording.
- "by the rules on file": which rules? Guess: rules for consolidation that the project had already written down. Unclear.
- "Targets of 25K and 40K tokens": for what, the whole boot or FACTS? Guess: FACTS. Unclear.
- "in the curator's picture an optimized build beside the debug build of the history": a comparison. Guess: the record is to be the lean version for daily use, and the history file the full one. It took a second reading.
- "scope and not provenance": the clause after the colon in the text explains scope. Guess for provenance: how an entry came about, or whether it is old.
- "all three files in its context": the boot was listed as four things. Guess: FACTS, POSITIONS and INDEX, without the protocol, and "its" is the coordinator's. Two readings.
- "accepted 125K tokens for that": guess: a cost that the curator agreed to, not a limit that was set.
- "the skeptic's story": "skeptic" is not in the skill. Guess: an agent that tries to refute a rung's result, and the account of what it found. A term of the project that I lack.
- "the protocol": not explained. Guess: the coordinator's own rules of work, today the `coordinator` skill.
- "compaction": not explained in the parts I read. I know it as the summarizing of a full context.
- "workers with probes 98": "probe" is in the skill. Clear after a lookup.
- "open rows": guess: open rows of the gap ledger. Clear enough.
- "250K tokens and not 285K": guess: 285K is what the boot would have taken without the cut of 2 October. It could also be the size measured before it.

## Across the two

- Episode 2 says that from 2 October the batch script asks for "a few hundred bytes". Episode 1 says that on 13 October the batch script "still asked for 'a few lines'". I cannot tell whether the script was changed back, whether these are two scripts, or whether both phrases mean the same.
- The units differ: characters in episode 1, KB in episode 2, tokens in both. "K" alone in episode 1 means characters in one sentence and tokens in the next, though the word mostly stands beside it.
- Neither names the other, although episode 1 continues episode 2, and answers part of its "open".
