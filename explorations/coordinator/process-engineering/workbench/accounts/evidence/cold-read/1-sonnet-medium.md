# Cold read of `before.txt` (two episodes)

Read: the text, `CLAUDE.md` and the `fortress-repo` core. No `references/` lookup was needed, since no Fortress language term appears.

## 10-12-record-consolidation

**Matter:** The coordinator reads FACTS and POSITIONS in full at every start, so their size costs context. The curator wanted only what can change a decision to stay, with a pointer to a report for the rest. A first attempt (seven Opus workers) took FACTS only from 303K to 258K characters and left the median entry at 1.15K. The coordinator had taken the job to be removing history (dates, commits, old numbers), but most of the bulk was detail that was still true and was also in the reports. The curator's measure (such as the example of a 9K entry cut to four lines) was never written down and faded in retelling. The brief gave no size and no example, told workers to keep many kinds of detail, and checked only for loss.

**Way:**
1. The brief was reversed (cut by default, 600 characters, loss is covered by history and reports) and tried on ten large entries: 36K to 6K. The curator compared old and new.
2. A one-page definition of a good entry was written, with questions for each sentence and worked examples. Nine principles, tried first, had not worked.
3. Entries that are rules of work were marked to move into the skills. The rest went in nine groups: a Sonnet scout listed sources, an Opus writer rewrote.
4. The size bound applied to the group, not to each entry.
5. Two groups were to be applied and tested first. The other seven writers did not wait.
6. The rules of work were removed once found in the skill.

A test checked that decisions stayed as good: Fable wrote the situations, one Opus reader had the old entries and one the new, and the grader did not know which was which. Result: FACTS 258K to 90K, POSITIONS 103K to 34K. What did the work: the reversed default, the definition and the size. What failed: the first brief.

**Next time:** Write down the curator's example and size before briefing. Make cutting the default, give a size per group and worked examples, try on ten large entries and show old beside new, then test decisions and not text. Avoid keep-lists, "evenness matters more than any size", checks that look only for loss, and a review by someone inclined to keep everything. I could not fully rerun it from this text alone: the definition (`record-rule-draft.md`) and `record.py` have no paths. Keeping new entries short is left open.

**Could not resolve:**
- "cut 118K and wrote 78K back" against "from 303K to 258K": 118 − 78 = 40K, but 303 − 258 = 45K. I guess rounding or another step. Unclear.
- "in the night": which night. I guess the night of 10-12. Unclear wording.
- "the coordinator had understood a cut of history": I read "had understood the task to be a cut of history". It reads oddly.
- "The measure had been lost" / "The record did not hold that": "measure" is the standard of how much to cut, and "that" the example from the talk. I had to infer both.
- "The median entry stayed at 1.15K": characters, presumably. "a start": a session start with its reading load. Guessed.
- "Nine principles, tried first, did not show the curator how to decide a sentence": I guess a draft of nine general principles was shown to the curator, who could not apply it to a sentence.
- "which entries are rules of work and leave for it": "leave the record to go into the skill". I needed two readings.
- "Apply two groups first and test them. The other seven writers were to wait...": an instruction and then a report that it was not followed, inside "method". Who chose to skip the wait, and whether it did harm, is not said.
- "both got 27 of 30. One real loss was found": if both scored the same, I cannot tell how the loss showed. I guess a situation failed on the new side only.
- "The first two groups got 29 of 30 in the test, all nine 30, before the rules left, and the old record 28": hard to parse. I guess: the first two groups scored 29, all nine scored 30, both measured before the rules moved out, and the old record scored 28. Also unclear whether this is the same test as the trial's 27.
- "Four of the six groups of FACTS": that six of the nine groups were FACTS is never said.
- "POSITIONS lost ... 47K by 38 entries that moved. The skills grew by only 8K": far more left for the skills than the skills gained. I guess the skills already held most of it, or it was condensed. Not said.
- "97K less than it would have": than without the consolidation. Guessed.
- "the batch script": the script that runs a climb batch. Guessed.

## 09-19-boot-size

**Matter:** What the coordinator loads after each compaction grew from 124K to 310K tokens in nine days, mostly from FACTS, although the model works worse with a fuller context. New text arrived faster than cuts removed it: each rung wrote its whole finding into FACTS as well as into its report, the rule allowed any length, and the consolidation before each batch merged new text in without shrinking the file.

**Way:** Six cuts:
- 19 and 20 Sep: stale whole entries moved verbatim to a history file, checked by script. This worked while stale entries existed.
- 24 Sep: 19 entries condensed and sections reorganised by area of the tree (100 to 79 KB).
- 29 Sep: the existing rules, "keep when unsure", no size. Nearly nothing (333 to 326 KB).
- 30 Sep: Fable rewrote to present truth. Good for POSITIONS, little for FACTS (328 to 284), whose entries were current.
- 2 Oct: a brief naming what stays, what goes to the report, and a size. The largest gain (311 to 219 KB). The same day the batch script was changed to ask for short facts, with the merge stage cutting long ones, which addresses the cause.

No cut was tested for decision quality, and no September cut lasted more than a few days. The boot after the last cut took 250K tokens instead of 285K.

**Next time:** Bound the entry where it is written (the batch script and the merge), and give any cutting brief explicit keep and go lists with a size, moving detail to cited reports. Keep what no report holds. Avoid "keep it when unsure", and do not expect removal of history to help when entries are current. Also test that decisions stay as good. The text leaves me unable to say whether the new rule holds, or what to do about INDEX.

**Could not resolve:**
- "boot": defined in "matter" and clear after that. The title "Boot size" is opaque before it.
- "With it the curator need not be the project's memory, and accepted 125K tokens for that": "it" is the boot, and the curator is who "accepted". Readable on a second pass.
- "KB" here, "characters" in the other episode, "tokens" for the boot: I assume KB is file size, roughly thousands of characters.
- "batches brought 244 KB, workers with probes 98, the coordinator 44": I read these as text added to FACTS, but the sentence does not name the file. "workers with probes" could be "workers who ran probes" (my guess) or "workers, together with probes".
- "102 to 71 KB, and a day later 108 to 53": the file grew from 71 to 108 in one day. Believable, but it looks like a typo. "the file ended at 100": 100 lines, while the sizes around it are in KB.
- "So much goes only while old entries stand in the file": I guess "that large a share can be removed only while stale entries remain". It reads at first as "so, much goes only...". Unclear wording.
- "by the rules on file": the consolidation rules already written down. Guessed.
- "since the curator had refused one" (a size) on 29 Sep, then a size on 2 Oct: the text does not say whether the curator changed their mind or who allowed it.
- "in the curator's picture an optimized build beside the debug build of the history": an analogy (FACTS lean, history file full). Guessed. The syntax is hard.
- "scope and not provenance": which details belong in FACTS, as against where a statement came from. Understood from the clause that follows.
- "open rows": open gap-ledger rows. Guessed.
- "The same day, the source.": two readings: the source of the growth (my guess) or the "source" field of a fact, which the next sentence also names. Unclear wording.
- "from rungs": entries written by rungs. "a few hundred bytes": no exact bound.
- "Targets of 25K and 40K tokens": for which part (FACTS or the whole boot) is not said. I guess FACTS.
- "what had gone wrong before had come from questions that nobody knew to ask": understood, though "before" points to incidents the text does not give.
