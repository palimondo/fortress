# Cold read: two episodes

Read: `CLAUDE.md`, the `fortress-repo` core skill, and `after.txt`. Nothing else.

## 10-12-record-consolidation

**Matter:** The coordinator reads FACTS and POSITIONS whole at every start, so their size is paid each time. The curator wanted only what can influence a decision to stay, with pointers to reports for the rest. A first overnight attempt barely shrank them: FACTS went from 303K to 258K characters, and the median entry stayed the same. The coordinator had understood the wish as "cut the history", but most of the bulk was detail that still held and that the reports also held. The curator's measure (one number per entry, the one a decision rests on, with a worked example) had only been said in a reply. It was lost in later notes, so the brief had no example and no size. Every instruction and check guarded against loss, and none asked whether enough was cut.

**Way:**

1. The brief was reversed: cut by default, to about 600 characters an entry, with no loss check, since the history file and reports keep everything. It was piloted on ten large entries (36K to 6K), and the curator compared old and new.
2. A one-page definition of a good entry was written, with examples and questions to ask of each sentence. A first draft of nine principles had failed because the curator could not decide a given sentence from them.
3. Rules of work were set aside, as they were to move to skills. The rest was split into nine groups. For each, a Sonnet scout listed every entry's sources, and an Opus writer rewrote the group to the definition.
4. The size target was set per group (600 characters times the number of entries), with justified exceptions.
5. Two groups were put into the record and tested. The other writers were started early to save time, and the test passed. A script (`record.py`) saved the old text verbatim.
6. Rules of work were removed last, each only after it was found in a skill.

The test: ten decision situations, one fresh reader on the old entries and one on the new, and a blind grader. It found one real loss (which 14 errors), fixed by a sentence.

Who did steps 1, 2 and 6 is not said. From the context I take it to be the coordinator.

Result: FACTS 258K to 90K, POSITIONS 103K to 34K, with test scores no worse. What did the work was the rewriting and, for a smaller part of FACTS and most of POSITIONS, moving entries to skills. What failed was the first brief.

**Next time:**

- Write the curator's measure into the record at once, with the number "one" and the example.
- In a condensing brief, make cutting the default, give a definition with examples and sentence-level questions, and give a size for each group.
- Pilot on the largest entries and let the curator compare.
- Test by decisions, not by lost text.
- Do not send workers to keep everything a decision could rest on and to check every item for loss.

Left unable to do:

- Apply the full definition or rerun the test without opening the two paths named.
- Keep new entries short. The episode says this is still open.
- Know how `record.py` is called or where it is.

**Could not resolve** (all are wording, none is a Fortress language concept):

- "Fable": never said to be a model or an agent. I guess a model, like Sonnet and Opus.
- "the last time, Fable had wanted to keep everything as it was": which time? Nothing in this episode tells of it. The other episode has Fable doing a rewrite that did shrink the files somewhat, which may or may not be the same occasion.
- "After the first slice they also had to compare each line number": either an instruction added for the later workers once the first slice was done, or each worker's second task after its first slice. I guess the former.
- "Nobody rewrote them": I guess the rules of work were left out of the rewrite. It could be read as a complaint that they were never rewritten when they should have been.
- "Does another entry or a skill say it already? The number of that entry takes its place": what takes its place when it is a skill, which has no number?
- "took out 118K characters and wrote 78K new ones": the difference is 40K, but 303K to 258K is 45K. I guess the word count is only approximate.
- "The test was run twice more. The old record got 28 of 30, the new one 29 ... and 30": was the old record scored once and reused, or in both runs? Are these the same ten situations as in the first run? The first were run "with the ten entries of step 1" and got 27, while the later set "touch only 14" entries. I guess the later set is a new one.
- "308 entries" against "some 240 entries": I guess 308 is all entries before the rules of work left, and 240 is those to be rewritten (27 and 38 moved out, which roughly fits). The text does not say so.
- "The rules of work had not been taken out yet then": so the final record, after they left, was apparently never tested. I am not sure of that.
- "2.5M tokens written": I guess output tokens. "The first test, in the morning": which day, and is it the step 1 pilot? I guess yes, on 13 October.
- "Four of the six groups of FACTS ended within one percent of their size": I guess "their target size". The other two are not reported.
- "the new facts of each batch are brought into this form": by whom and when is not said. I guess the coordinator, after the batch.

## 09-19-boot-size

**Matter:** After each compaction the coordinator reads its boot (protocol, FACTS, POSITIONS, INDEX). The curator was willing to spend 125K tokens on it, but it reached 310K, mostly from FACTS. Text came in faster than cuts removed it. Each rung's worker wrote its whole finding into FACTS as well as into its report, which a rule on file allowed ("at the length it takes"). The consolidation before each batch worked new text in and usually made the file larger.

**Way:** Six cuts, with regrowth between them:

1. 19 and 20 September: a worker moved outdated whole entries word for word to a history file, with a script proving nothing else changed. This runs out once nothing is outdated.
2. 24 September: a worker condensed 19 entries and reordered sections by area.
3. 29 September: a pass under the standing rules, with "when unsure, keep it" and no size. It did almost nothing (333 to 326 KB).
4. 30 September: Fable rewrote FACTS and POSITIONS to what is true now. POSITIONS shrank a lot and FACTS less, because FACTS was nearly all current. The coordinator concluded that the question was where detail belongs, not old against new.
5. 2 October: a brief for the 65 entries written by rungs named what stays, what goes to the report, and a size per entry. This was the biggest gain (158 to 66 KB for those entries).

Also on 2 October the source was stopped. The coordinator showed who had written how much and gave three options, and the curator chose to limit new rung entries and shorten the old ones. The climb batch script now asks for a few lines, and the merge stage shortens longer entries.

What did the work: the named keep and drop lists with a size, and the limit on new entries, though the effect of the limit was still unknown. What failed: every September cut, within days.

**Next time:**

- Measure who is adding to the file and limit new entries where they are written, with enforcement at merge.
- Shorten old entries with a brief that names what stays, what goes and how long, leaving detail in the reports and keeping what no report holds.
- Avoid "when unsure, keep it", and do not expect removal of outdated entries to hold the size down.
- Do not propose a cap on the whole file, dropping INDEX from the boot, or a second agent that holds the record. The first two were refused by the curator, and the third by the coordinator.

Left unable to do:

- Show that a cut keeps decisions as good: no cut here was tested.
- Say whether the limit holds.
- Do anything about INDEX.

**Could not resolve** (all wording, no language concept):

- "Fable": not identified. I guess a model.
- "workers on probes and judgements": "probes" is in the skill, "judgements" is not. I guess agents asked to judge or review something.
- "at most 100 lines for a file of 184": I guess the file had 184 lines before the cut.
- "the open rows of the gap ledger, the source": "source" could be source code or where the fact comes from. I guess the latter, the report.
- "a size": whether the curator accepts sizes at all. The curator "refused one as the measure" and refused a cap on FACTS, yet briefs of 20 September and 2 October set sizes. I guess a per-entry or per-brief size is allowed and a cap on the whole file is not, but the text does not say it.
- "285K at the one before": the boot before this one, or the boot at the previous cut? I guess the last boot before the 2 October cut.
- "A second agent ... the coordinator held against it": I guess "argued against it". It is not said whether the curator then agreed.
- KB here and "K characters" in the other episode: I guess roughly the same unit.
