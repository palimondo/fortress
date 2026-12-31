# Cold read of two episodes (`after.txt`)

Read: the brief, `after.txt`, `CLAUDE.md`, the core of the `fortress-repo` skill, and in its `references/` the part `records.md` (lines 1-130) and searches for single terms. One search showed me a few lines of other parts. Nothing else, so I opened none of the files that the episodes cite.

## 10-12-record-consolidation

**Matter.** FACTS and POSITIONS, which the coordinator reads whole at every start, were far too long. A first cut, in one night, made FACTS only 15 percent smaller and left the median entry as long as before. The cause was the brief. The coordinator had understood the request as "remove history", while most of the bulk was detail that was still true and that the reports also held. The curator's wish had been put into a sharp measure (one number per entry, with an example of 9K characters cut to four lines), but only in a chat reply. It was lost piece by piece as it was passed on. So the brief named much to keep and no size, and every check looked for loss and none for too little cutting.

**Way.**
1. The coordinator turned the brief around: cut by default, about 600 characters an entry, no check for loss. It was tried on ten of the largest entries (36K to 6K), and the curator compared old and new.
2. A one-page definition of a good entry was written, with examples and with questions to ask of each sentence. It replaced a draft of nine principles, which the curator could not apply to a given sentence.
3. Entries that were really rules of work were set aside for the skills. The rest went into nine groups. For each, a Sonnet scout listed the sources and the sections that hold the detail, and an Opus writer rewrote the entries by the definition, noting where each cut text still stands.
4. The size was set for the group (600 times the number of entries), not for each entry.
5. Two groups were put into the record and tested. The other seven writers were started before the result was in.
6. Last, the rules of work were taken out, each only once it was found in a skill.

The test compared decisions: ten situations, one reader with the old entries, one with the new, and a grader who did not know which was which. The scores were level or slightly better for the new text (27 and 27, then 28 against 29 and 30).

What did the work, as I read it: the default to cut, the questions per sentence, the size for the group, and a test of decisions in place of a check for loss. The removal of the rules of work did most of the cut in POSITIONS (47K of 69K), and little of it in FACTS (17 percent). What failed: the night's brief. The episode does not separate the effects of the default, the questions and the size, since they came together.

**Next time.** I would:
- write the curator's measure and its example into the brief word for word, and into the record on the same day;
- make cutting the default, and give a size for a group of entries;
- give the writers questions to ask of each sentence, not principles;
- try it on the ten largest entries and show the curator old beside new;
- find first the entries that belong in another home, and remove each only when it is found there;
- list for each entry where its detail stands, before the rewriting;
- test decisions with old and new readers and a blind grader, and repair the entry where the new text loses.

I would avoid a brief that only lists what to keep, checks that only ask about loss, and a review by somebody who tends to keep everything.

What the text leaves me unable to do:
- Say what to do with detail that no report holds. The scouts looked for it, but the outcome is not told. The history file seems to be the answer.
- Say when the test counts as passed. No threshold is given, only the scores.
- Judge how far the test reaches. It touches 14 of 308 entries with one reader on each side, which the text says openly. It does not say whether the readers opened the reports, which could hide a weak entry.
- Keep the files small afterwards. The text says that this was open.

**Could not resolve.**
- "the check that nothing is lost goes": "goes" can mean "is dropped" or "proceeds". Guess: it is dropped, because of the reason that follows. Unclear wording.
- "Four of the six groups of FACTS ended within one percent of their size": at first this reads as if they hardly shrank. Guess: within one percent of the size set for them in step 4. Unclear wording.
- "took out 118K characters and wrote 78K new ones", beside "from 303K to 258K": the difference is 40K, not 45K. Guess: the count of changed words is another way of measuring. The text does not say so.
- "some 6 percent of what the coordinator reads at a start": that gives about 300K tokens. The end of the text gives 238K + 97K = 335K. Guess: rough figures, or two different starts.
- "The first test, in the morning": the morning of which day is not said, and whether "test" means only the graded test or the whole trial on ten entries. Guess: the morning of 13 October, and the whole trial of step 1. Unclear wording.
- "The test was run twice more": whether with the same ten situations as the first time. Guess: a new set or a changed one, since the first concerned the ten entries of step 1 and "the ten situations" now touch 14 entries. Unclear.
- "2.5M tokens written": guess, the output tokens of all agents, without what they read. Unclear wording.
- "The old record got 28 of 30, the new one 29 with the first two groups in place and 30 with all nine": one score for the old record, but two runs. Guess: the old record was graded once, or got 28 both times.
- "Nobody rewrote them" (step 3): "them" are the entries that are rules of work. Clear on a second reading.
- "ledger rows", "history file", "batch": understood from the skill. "Scout", "Fable", "Opus" and "Sonnet" I read as an agent that only gathers, and as names of models. The core of the skill does not define them. No Fortress language concept was needed.

## 09-19-boot-size

**Matter.** The boot, what the coordinator reads again after each compaction, grew from 124K to 310K tokens in nine days, mostly through FACTS. The cause was the inflow, not the lack of cuts. Every rung's worker wrote its whole finding into FACTS as well as into its report, as the rule on file told it to ("at the length it takes"). A batch added about 14 KB each time. The consolidation before each batch mostly worked new text in, and so made the file larger.

**Way.** FACTS was cut six times:
- 19 and 20 September: outdated entries were moved word for word into a history file, with a script as proof. It worked well while there were outdated entries.
- 24 September: 19 entries were condensed, and the sections ordered by area.
- 29 September: a pass by the old rules, "when unsure, keep it", with no size. It gained 7 KB of 333.
- 30 September: Fable rewrote both files to the present state. POSITIONS shrank by a third, FACTS by 44 KB, since most of its entries were current. This showed that the question was what belongs in FACTS and what in the report.
- 2 October: a brief that named what stays, what goes and a size took 92 KB out of 65 entries that rungs had written.

On 2 October the inflow was limited too. The coordinator showed the curator who had written how much and offered three options. The curator chose the limit on new entries together with the shortening of the old ones. From then on the batch script asked for a few lines, and the merging stage shortens what is longer.

What did the work: the brief of 2 October for the size, and perhaps the limit at the source for keeping it. What failed: every cut without a limit on the inflow, and above all the pass that kept whatever was in doubt.

**Next time.** I would first measure who writes how much into the file, and limit that before or together with any cut. For the cut, I would write a brief that names what stays, what goes to the report and a size per entry, and that keeps what no report holds. I would test whether decisions stay as good, which nobody did here. I would avoid "when unsure, keep it", repeated cuts with the inflow open, and moving out old entries once none are left.

What the text leaves me unable to do:
- Know whether the limit works. The text says that this is open. The other episode, read beside it, suggests that it did not hold FACTS down: the file was 219 KB on 2 October and is given as 303K characters before the night to 13 October. Neither episode draws this line.
- Know whether I may set a size. The curator refused a number for the whole of FACTS and refused one as the measure. Yet the cuts of 20 September and 2 October had sizes, and the other episode set one for both files together. Guess: a size as a help in a worker's brief is allowed, and a size as the ground for what stays is not.
- Know whether the size per entry was kept. "A few hundred bytes" was asked, but 66 KB for 65 entries is about 1 KB each. The text does not remark on it.

**Could not resolve.**
- "After the last cut the boot took 250K tokens, and 285K at the one before": "the one before" can be the boot before or the cut before. Guess: the boot before the last cut, since 92 KB is about 35K tokens. Unclear wording.
- "the workers on probes and judgements": "probe" is in the skill, "judgements" is not explained. Guess: tasks in which an agent weighs an open question and gives a verdict. A project term that I lack.
- "This way ends when no outdated entries are left": guess, the method has nothing more to give then. Slightly unclear.
- "nothing limited a new entry until the day of the last cut": clear after "done".
- "optimized build" and "debug build": guess, the files keep only what is needed to run, and the history keeps everything for tracing. Clear enough.
- "a pass by the rules that stood on file for a consolidation": which file is not said. Not needed to follow the episode.
- The sizes come in KB, in tokens and once in lines, and the other episode counts characters. I took KB and thousands of characters as nearly the same. Comparing with the boot in tokens needs a guess of about 2.5 characters a token.
- "Rung", "batch", "gap ledger" and "compaction": understood from the skill and the text. No Fortress language concept was needed.
