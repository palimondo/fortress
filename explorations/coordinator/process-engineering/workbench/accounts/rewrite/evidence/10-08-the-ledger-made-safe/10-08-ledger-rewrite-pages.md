# The gap ledger on 8 October 2026

## What the days were

The gap ledger (`explorations/fortress-gap-ledger.md`) is the project's issue tracker in one file: one numbered line for each defect. On this morning the curator was reviewing the part of the worker's skill that tells how to keep the record. At the ledger's section they stopped: it did not say how to work with the file, and reading it was probably unsafe, because its lines are extremely long (159c1bc4). The coordinator measured: 1.25M characters, 638 rows, about 400K tokens, rows of up to 12K characters, and no text that says how to find a row (677eabcb). It proposed a search query and a reading rule, and both were in place within minutes (aa69032c; commits `324101232`, `917b37939`).

The curator agreed, and went to the cause: the file only grows, it probably holds duplicates, and nobody ever defined what belongs in a row or how workers learn to write one. They asked for an archaeology of how workers had really read and written it, and what should go into the skill and what into a tool (37d1d6d3). One Sonnet worker answered in half an hour (bf5163ef; `process-engineering/gap-ledger-archaeology.md`). At least 21 agents had learned the form by counting words in existing rows, 27% of the status cells and 65% of the class cells lay outside the legend, and fixed rows were marked in five ways. After entry, rows had gained 308K characters and lost 814. The suspicion of many duplicates was wrong: 9 rows repeated an earlier one, while 196 rows were siblings, the same mechanism at another place. The note proposed a row template, a history file for the full old text, a tool, and eight decisions, D1 to D8.

The curator shaped the work before the decisions. It must be split among many small workers (6f0d2814), and could the rows be grouped by topic, or is that "too utopic of a dream" (f184c698)? The coordinator found it feasible, because the starts of all rows together are only about 40K tokens, so one agent can sort them (3936de41). After a compaction came the decisions. D1, seven status words with one in each row, went through as recommended (b34fcdf9, 3d8e05a6). With that yes the curator asked for an insurance: check the batches' reports against the ledger. Four Sonnet workers compared about 490 rows and found three small mismatches (5cfc910a; `ledger-check.md`). The rewrite waited for them and carried their results.

D2 to D5 passed as defaults, but the curator did not know what D6 was (d571c7be). The first explanation failed too (14b2f926, 754ade01). The curator then told what they believed: that a row's key was its line number. It was not; the key is the number written in the row, so rows can move freely. From there the curator decided against the recommendation: sort the rows into topic sections again, and let a tool check and place each new row (754ade01, 004c014c). They also asked how the new tool and the existing query script would live together (6fc9990d). The answer was one parser: `ledger.py` owns the format and is the only writer, and `facts-extract.sh` reads through it (afe3f943).

The workflow started at 09:58. In the same minute the curator remarked that the worker who groups the rows can spot the duplicates as well, and each rewriter can then close them (f8ccfaed). The coordinator stopped the run, dropped the separate duplicate stage and started it again (4e497b60, 0a1c9d95). One agent built the tool first, one sorted the rows into 40 groups and named the duplicate sets, 40 rewriters each wrote their group to a file of its own, and one merged by script. The rewriters did confirm by reading: the first one refused one of the two sets it was given, because the two rows had different causes (report of a841ada2).

## What came of it

It landed at 14:06 (`ae4f8e38a`; told in 08b5a277). The ledger went from 1.25M to 0.54M characters, in 15 topic sections, with every number kept: 108 rows closed to one line, 24 made pointers to another row, 506 rewritten. All old text is in `fortress-gap-ledger-history.md`, and the check passed for all 638 rows. The merger also repointed 183 citations that had named the ledger by line. The run took 4 hours 8 minutes and wrote about 7.2M tokens in 43 workers; the coordinator had estimated 3.5 hours and 2.5M (afe3f943). About 2M of it was the workers' starting context.

Some things stayed open or went wrong:

- The skill still described the old ledger that afternoon. It was rewritten the same night (`24af7743b`, 22:54), with the rule to search before investigating a defect, and to list the rows that cite a file before editing it.
- Whether findings that batches had kept out of the ledger should get rows was asked (5cfc910a) and was still held that evening (99b765d9, 98237d41). D7, numbering rows in parallel batches, also stayed open.
- The tool had `add`, `note`, `close` and `duplicate`, but nothing that rewrites a row, while every row had a hard limit. FACTS said so that same day (`8220eb1f4`), and nobody drew the consequence. The morning after, two notes were refused. By 22 October, 117 notes of batches 11 to 20 had been refused, and about 180 of 439 open rows were estimated to need repair, mostly because their claims were out of date. The coordinator traced it to this day's design (6628ac96, 96d21c88).

To a colleague I would say: the order was good (measure, find out how the thing is really used, decide the form, build the tool, then rewrite in topical groups with a script that proves nothing is lost). What was missing was the life of a row after the rewrite: a limit needs a way to rewrite what has filled up, and a landing needs a step that reads the rows it has touched.

# The account held against the days

I read `episodes/10-08-ledger-rewrite.yaml` after the page above was saved. I recounted its figures from the two versions of the ledger (`052a7c3fe` and `ae4f8e38a`), and checked its main claims against the workers' answers and the coordinator's calls after the landing. I found no wrong figure. Recounted and right are: the median row, the 658K characters and how they divide, 312 rows with `none`, 298 of 506 rows without room, 17 sets of duplicates, and 167K characters of remarks.

## What it has better than my page

- **The template's rule that could not be kept.** The cleaning of 30 September had deleted the programs that many rows cite. The first rewriter asked what to write, nobody answered, and the last worker changed the meaning of `none` alone. I had read that rewriter's question and the merger's 92 rows, and did not see that the two together were a failure of the run. For a reader with a like task this is the best lesson in the account: try the template on a few rows first.
- **The unread answers.** The coordinator opened only the merger's answer. I found no later call to the run's record until noon of the next day. So the remark that the defects of rows 44 and 102 no longer show was lost. The remark was right: today both rows are closed as fixed by `d846e3644`, a commit of 27 September, so the defects were gone before the rewrite began.
- **Rows 73, 422 and 467,** which were repaired but stood open, and why a check that goes from the reports to the rows cannot find such rows.
- **The limit of the tool's check.** My page says that a script proved that nothing was lost. It proved only that the old text is in the history. The account says correctly that no second reader compared the new rows with the old ones.

## What it lacks, the weightiest first

1. **It stops before the consequence of its own main finding.** It says that full rows take no more notes and that the tool cannot change an open row, and then that "nothing had been decided". Two weeks later, 117 notes of batches 11 to 20 had been refused, and about 180 of 439 open rows were estimated to need repair, mostly because their claims were out of date (6628ac96, 96d21c88). The command that was missing came on 22 October (`1ac7028b43`). Somebody who was not there reads the gap as a small leftover, although it was the most expensive mistake of the day. They may also believe that the tool still lacks the command. One sentence in `open` would be enough.
2. **It does not say that the refusal was intended.** The study wanted `note` to refuse at the limit, "so rows stop growing without bound", and spoke of cutting a row "when it is next edited". It listed no command for such an edit. Nobody noticed this in the proposal, and the coordinator named it as the root cause later. The account tells only that the command was missing. The lesson that carries over is that a hard limit needs a way to rewrite what has reached it.
3. **One owner of the format is not told.** The curator saw that the new tool and the existing query script would do the same work twice, and asked how they would live together (6fc9990d). The answer was that `facts-extract.sh` reads through the parser of `ledger.py`, so that a change of the form touches one place (afe3f943). The account cites the curator's message among its sources, but its text has neither the question nor the answer. A reader who builds a second tool over a record would want it.
4. **The curator's part in the check of the reports is missing.** Step 4 reads as the coordinator's plan. It was the curator who asked for it, as "one more insurance" before the rewrite, when they heard how many rows were marked as fixed (3d8e05a6). Somebody who was there would look for that.
5. **The curator was not told what had gone wrong.** The message on the landing gives the sizes, the sections and the kept numbers (08b5a277). It does not mention the run's cost, the 92 rows, the refused note or the unread remarks. The account says that nobody took the remarks up, but not that the curator had no way to know.

## What is not quite right

- "FACTS and POSITIONS had been consolidated before, the ledger never." The ledger had been merged, numbered and sorted into 16 topic sections after the first weeks of exploring, and repeats were folded then. The curator remembered this, and the coordinator confirmed it (754ade01, 004c014c). What it never had was a pass like that of FACTS, which shortens what is there. The difference matters, because the first sorting decayed when nothing put new rows under their topic, and that is why the new tool asks for a section.

Nothing in the account lies outside the matter of these days.

## Three answers

**Would somebody who was there find the days again?** Yes, for the work: the question on the skill, the study, the decisions, the restart after the curator's remark on duplicates, the landing. The curator's own course is thinner. Their wish for an insurance and their question about the two tools are missing, while their mistaken belief about line numbers is told well.

**What would somebody with the like work do differently because of it?** They would try the form on a few rows before they start many workers. They would let the script stop, or hand on a question, when a worker asks one, and they would read all the answers after the run. They would sort by the heads of the rows and let the rewriter confirm each duplicate. They would expect a worker to use about ten times the tokens of the rows that it is given. They would probably not learn from it how much harm a hard limit without a command to rewrite can do.

**Grade: 4.** The account is exact and teaches more than my page does about the run itself. It needs a sentence on what the full rows led to, a sentence on the intended refusal, a sentence on the one parser, and the correction of "never".

**What in its build brought the gaps about.** The account ends with the evening of its day, so `open` lists the largest consequence as an undecided detail. Its parts ask for the method, what was not taken, what worked and what failed. None of them asks who wanted a step, or what a later day showed about it. So a question of the curator that was answered at once and built in, like the one on the two tools, has no place and drops out.
