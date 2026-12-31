# Cold read: two episodes

Read: `before.txt`, `CLAUDE.md`, the `fortress-repo` core. No `references/` file was needed: none of the difficulties is a Fortress language concept. Every item under "Could not resolve" is about wording, project vocabulary or numbers.

---

## Episode 1: `10-12-record-consolidation`

**Matter:** The coordinator reads FACTS and POSITIONS whole at every start, so their size costs tokens each time. The curator wanted them to keep only what can influence a decision, and to point to the report for what is merely looked up. A first attempt barely shrank them (FACTS 303K to 258K characters). Most of an entry's bulk was detail that was still true but also stood in its report. The coordinator had taken "cut" to mean removing history (dates, commits, superseded numbers). The curator's standard, with its example and size, never reached the workers' brief, which told them to keep much and checked only for losses.

**Way:**
1. (Who ran it is implied: the coordinator.) The brief was reversed (cut by default, no goal of losing nothing, 600 characters) and tried on ten large entries: 36K became 6K. The curator compared old and new.
2. A one-page definition of a good entry was written, with questions to ask of each sentence and worked examples. Nine principles had been tried first and were not enough.
3. Entries that are rules of work were picked out to move into the skill, and were not rewritten. The rest were split into nine groups. A Sonnet scout listed each entry's sources and where the detail stands. An Opus writer rewrote the group and noted where the cut text now is.
4. The size limit applied to each group (600 × its number of entries), so one entry could run long if others made up for it.
5. Two groups were applied and tested first. The other seven writers started without waiting. `record.py` copied each old line into a history file.
6. The rules of work were removed last, each only after a search found it in the skill.

Test: Fable wrote ten decision situations from the old entries. Two fresh Opus readers, one with old entries and one with new, answered them, and a grader who did not know which was which scored them.

What did the work: by the text, the rewriting (83% of what left FACTS, most of it line numbers, test lists and measurements), with the move into skills second. For POSITIONS the move did more than the rewriting (47K against 22K). What failed: the first brief.

**Next time:** Give the worker the goal in the curator's words, a definition with examples, a size and "cut by default". Try it on a few large entries and show the curator old beside new. Set the bound per group. Test by whether decisions stay as good, with blind grading, and apply a sample before the rest. Avoid: a brief that only guards against loss, asking to keep paths and line numbers, and retelling the curator's measure from note to note until it thins out. I could not do these from the text alone: apply the definition (it is in `record-rule-draft.md` Part 2, and only partly summarised here), rerun the test (how 30 points come from 10 situations is not said), or keep new entries short (left open).

**Could not resolve** (all unclear wording or numbers):
- "The coordinator had understood a cut of history": I first read "had understood a cut" as "had comprehended a cut". Guess: had understood the *request* to mean cutting history.
- "The measure had been lost on the way to the brief": "measure" could be a yardstick, a size or a step taken. Guess: the standard of how hard to cut.
- "In the talk of the evening before, an entry kept the one number on which a decision rests, and the example cut one of 9K to four lines": the hardest sentence. Which talk, between whom? "an entry kept" reads as if a real entry did something. Which example? Guess: in a conversation with the curator, the standard was that an entry keeps only the number a decision rests on, and an illustration shortened a 9K-character entry to four lines.
- "The record did not hold that": "that" = the talk? the example? Guess: the standard from the talk.
- "evenness 'matters more than any size'": evenness of what? Guess: that all workers cut to the same degree or in the same style.
- "cut 118K and wrote 78K back": guess: removed 118K characters and added 78K of rewritten text. That nets 40K, but 303K to 258K is 45K.
- "a start": the coordinator's session start. The other episode calls it "the boot".
- "1.15K": I assume characters.
- "Nine principles, tried first, did not show the curator how to decide a sentence": could mean the curator could not see from them how one would judge a sentence, or that they failed to show this *to* the curator in a trial. Guess: the first. "decide a sentence" means keep or cut it.
- "Settle by an outline of the skill which entries are rules of work and leave for it": needs two readings. "leave for it" = move into the skill. "the skill" is singular and unnamed, later "the skills". Which one? What is "an outline"?
- "the decision that needs the room": a curator's decision (a position), or a choice some reader has to make? Guess: the second, the decision the long entry serves.
- "Apply two groups first": guess: write their new entries into FACTS or POSITIONS.
- "The other seven writers were to wait ... but started before it, to save time": whose choice, and was it sanctioned? Should I copy it or avoid it?
- "the last time it had wanted to keep everything the way it was": which time? The other episode's rewrite by Fable did shrink POSITIONS from 99 to 63 KB, so it seems to be a different occasion.
- "27 entries that moved into the skills ... 38 entries ... The skills grew by only 8K": about 29K (17% of 168K) plus 47K left for the skills, yet they grew 8K. Guess: the skills already said much of it, or were shortened in the same work. The text does not say.
- "The first two groups got 29 of 30 in the test, all nine 30, before the rules left, and the old record 28": very hard to parse. Guess: with two groups applied the new text scored 29; with all nine, 30, measured before the rules moved out; the old record scored 28. It also differs from "In the trial both got 27 of 30", which I take to be the earlier ten-entry trial.
- "only 14 of 308 entries were tested": I take it the ten situations drew on 14 entries.
- "some 97K less than it would have": than it would have without the cut.
- "11.5M tokens written from the afternoon on": output tokens, or all tokens, or cache writes? Which afternoon? "and the first test 2.5M": is that inside the 11.5M or added to it?
- "open: ... the batch script still asked for 'a few lines'": the other episode says that on 2 October the script was changed to ask for "a few hundred bytes" and the merge stage to cut longer ones. So "Nothing kept new entries short yet" seems to contradict it. Guess: a different script, or the 2 October change did not hold or was lost. I cannot tell.

---

## Episode 2: `09-19-boot-size`

**Matter:** What the coordinator loads after each compaction (protocol, FACTS, POSITIONS, INDEX) grew from 124K to 310K tokens in nine days, mostly FACTS. The curator accepts a sizeable boot so as not to be the project's memory, but holds that the model gets worse as its context fills. The cause: every rung's worker wrote its whole finding into FACTS as well as into its report, no rule limited an entry's length, and the "consolidation" before each batch merged new text in without cutting.

**Way:**
- 19–20 Sept: a worker moved outdated whole entries to a history file, with a script proving nothing else changed (102→71, then 108→53 KB).
- 24 Sept: 19 entries condensed and sections reorganised by area of the tree (100→79).
- 29 Sept: cut by the written rules, "when unsure keep it", no size target: almost nothing (333→326).
- 30 Sept: Fable rewrote both files as present truth: POSITIONS 99→63, FACTS only 328→284.
- 2 Oct: for the 65 rung entries, the brief listed what stays and what goes and gave a size, leaving detail to the reports: those went 158→66, FACTS 311→219. This did the most.
- 2 Oct: the batch script was changed to ask for short facts, and the merge stage cuts long ones.

What failed: cuts that only removed outdated text, and the "keep if unsure" brief. No cut was tested for decision quality.

**Next time:** Look first at the inflow, not only the stock, and bound an entry where it is written. In a cutting brief, name what stays, what goes and a size, and send detail to the report. Avoid "keep if unsure", counting a fold-in as consolidation, and relying on removing stale entries once they are gone. The text does not let me tell whether the 2 October rule works, or how to check that a cut did no harm (the other episode covers that).

**Could not resolve** (all unclear wording or project vocabulary):
- "the protocol": which document? Guess: the coordinator's working instructions.
- "K", "KB", "characters" and "tokens" are mixed across the two episodes, so the sizes are hard to compare.
- "The rule asked for no less": could mean "required nothing shorter" or "demanded the full finding". Guess: it did not ask for anything shorter.
- "The second brief named four kinds of entries that go": the sentence before lists three (a gone state, a replaced measurement, the course of finished rungs). The fourth is missing, unless the three belong to a different (first) brief.
- "So much goes only while old entries stand in the file": guess: a cut this large is possible only while there are still stale entries to remove. On first reading "So much goes only while" does not parse.
- "by the rules on file": guess: following the written rules for the record as they then stood.
- "wants no size": "wants" could be "asks for none" or "lacks". Guess: the brief sets no target size.
- "in the curator's picture an optimized build beside the debug build of the history": understood after a second reading (FACTS is the release build, the history file the debug build), but very compressed.
- "the course of counts": guess: how numbers changed over time.
- "scope and not provenance": guess: what belongs in the file at all, not where or when it came from.
- "The same day, the source": guess: the same day the *source of the growth* was fixed. It collides with "its source and its test" in the next sentence, where "source" means something else.
- "Targets of 25K and 40K tokens": targets for what, FACTS or the whole boot? Who proposed them? Guess: FACTS.
- "the curator wanted relevance and fidelity to decide": first read as "fidelity to decide". Guess: relevance and fidelity, not a number, should decide what stays.
- "took 250K tokens and not 285K": guess: 285K is what it would have taken without that cut. It is not one of the figures given earlier.

---

## Verdicts
- `10-12-record-consolidation`: main line clear; blocked in places by the "talk of the evening before" sentence, the test-score sentence, and an apparent conflict with the other episode on whether anything keeps new entries short.
- `09-19-boot-size`: clear overall; local snags only ("four kinds" with three listed, "So much goes only while...", "The same day, the source", targets with no object).
