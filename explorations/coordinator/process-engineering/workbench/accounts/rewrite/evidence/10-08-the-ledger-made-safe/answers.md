<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 10-08-the-ledger-made-safe

## 10-08-ledger-rewrite

**anew.** The new account is at `/home/user/fortress/tmp/rewrite/episodes/10-08-ledger-rewrite.yaml`, and `episode.py` finds it sound. It has some 1,750 words and is not yet cut. Nothing is committed.

**What changed against the old account**
- It is told in the order of time:
  - the curator's question about the skill and the study of how rows were written;
  - the decisions, and the check of the reports against the ledger;
  - the curator's choice of topic sections, and the restart without a separate stage for duplicates;
  - the landing.
- The curator's part is now told: the check of the reports was the "insurance" that they asked for, and their question about two tools led to one parser for both.
- "The ledger never consolidated" is corrected. It had been sorted into topic sections once, and that sorting decayed because the batches put every new row at the end of one section.
- It says that the study wanted the tool to refuse notes to a full row, and that it proposed no command to rewrite one.
- It says that the curator heard nothing at the landing of the cost, the changed meaning of `none`, the refused note or the unread remarks.
- The form of a row, the method and what went wrong have fields of their own.

**What I left out that somebody may still look for**
- the median length of a row before and after, and most of the breakdown of the saved characters;
- that the sorter's candidates were refused in two cases and added to in two;
- that the notice at the end of the run shows only the beginning of the remarks. I could not check this;
- the three mismatches one by one, which are in `ledger-check.md`.

**About later days, for `later.yaml`**
- `later.yaml` already has the follow-up from 9 October to 29 November, with the refused notes, the stale rows and the closing of row 102. I have three additions:
  - 2026-10-22: 117 notes of batches 11 to 20 had been refused. The coordinator named the limit without a rewrite command as the root cause, and said that it had carried the tool fix from batch to batch as review item 165 (96d21c88-2083.2,3). The command came the same day (`1ac7028b43`).
  - 2026-11-29: row 44 was closed too (`5657631793`). The rewriter of 8 October had already found both rows 44 and 102 repaired, by a commit of 27 September (`d846e3644c`).
  - 2026-11-30: about one open row in seven held more than one defect, and the tool had no command to split a row (f968c3f5-4976.2,4).

The cut: fits

**cut.** The account now has 1,168 words, down from 1,763, and `episode.py` finds it sound. That is still above the 1,000, because I kept the faults of the run whole.
Mended after the reader: the study's cheaper first phase and the choice to cut the open rows, the curator's own reasoning about row numbers, and the tool builder's early count of failing rows.
Left as it was: what became of the open points after 8 October, since the brief ends the account with its day.
Given up, though I would have liked to keep it: how decision D6 was asked and misunderstood, the numbers of the three repaired rows (their workers are still listed), the 92 and 312 rows with `none`, and the 183 repointed citations.

## 10-08-revival-changes-part

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/10-08-revival-changes-part.yaml`. `episode.py` calls it sound. It has about 1,360 words, so the cut is still to come.

**What changed against the old account**
- It tells the day in order of time: the curator's request, the chronology, the page, the reading, the decision, the outline.
- The correction about the flat number types is the curator's now, not the coordinator's. The account also says that the chronology's worker had already reported it.
- New in it:
  - the page under its name, and the curator's two purposes for it;
  - the writer that was started too early and stopped;
  - the reason for the flat types that was withdrawn because the dates did not fit;
  - the outline and the rewrite that went ahead unread;
  - the curator's remark that some things must be known beforehand, with the question of which left open;
  - the three rules for pages made for the curator.
- It no longer says that the form "contradiction, resolution, why" simply stayed. On the page the reason was folded into the resolution, and the part has it in a line of its own again.
- The tracing and the form of an entry have fields of their own, `tracing` and `entry`.

**What I left out of the old account**
- The cause in the brief of the quiz's grader: it asked for the difference between the language of 2012 and today's tree in the grading, but not in the draft of the section. Of the other accounts of that day I read `10-08-reports-into-the-skill` and `10-08-skill-rewrite`, and neither tells this. The first is where it belongs.
- The names of the two answers from the team's specification (`Monoid[\T, ⊕\]` and `fortress run Foo.fss`), the bound `Any` against `Object`, and the example of `comprises`.

**For `later.yaml`**
- 2026-10-09: climb batch 11 was the first to add to the part, five entries, cold-read the same night (369982d850, 2d22d3a35d, b872d65a16, 9928f59d87).
- 2026-10-10: the entries that batches wrote had brought the coordinator's open questions and "his answer is pending" into the skill. An audit followed, and the agenda was taken out (d3eff67f-ec0e, a1eb4a1eef).
- 2026-10-10: the curator refused an update of the page by a Sonnet worker, since it copied from a batch's landing report and made no synthesis (48533437-2f43).
- 2026-10-12 and 10-13: that update had been reverted. Version 19 of the page brought the six parts up to batch 13 at the old length (985730ae-4bf4, 3a1727e2-41ab).
- 2026-10-22: the part had grown to 62K characters by 10-19 (475be9b389). It was replaced by a short account that each worker reads whole before work, so it is no longer loaded only on a disagreement (b1c54a47b3). On 11-03 the scope of that rule was set (59cc138815).

The cut: fits. The quiz and the section "Fortress as a language" are told in `10-08-reports-into-the-skill`, the rewrite of the skill in `10-08-skill-rewrite`, and the one-thread suites in `10-08-suites-on-one-thread`; step 7 of the first tells this episode once more in short.

**cut.** The fields of text have 1,077 words now, and `episode.py` calls the file sound.
Mended after the reader: the evening's test for what stands in `SKILL.md` and the curator's approval of the section without marks are in, and the sentence on what models had learned is out.
Given up, and missed: the coordinator's withdrawn reason for the flat number types (library flat by 2009, rule from 2010), and the faults of the page's sixth part beside the missing reasons, such as unexplained point numbers and `SUM` listed under loops.
Also out: the rules for pages made for the curator, and the pointer to the suites on one thread, which has its own account.
What the reader says of the part's later weeks is not in the account, since it ends with its day; that belongs in `later.yaml`, with `reviews/revival-part-use-2026-10-21.md`.
