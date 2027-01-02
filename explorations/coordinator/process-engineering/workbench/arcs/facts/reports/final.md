<!-- The synthesis of the two reports on FACTS, workbench.md (from the talk) and control.md (from the reports on file), by the curator's order of 1 January 2027 (c86b0554-8fc5, 2e8a25a0-6b2c): where facts go wrong in our process, what stands today, how the two ways compare, and three questions for the curator. Written anew on 2 January 2027 from the sources; it replaces the text of 1 January. Brought up to date the same morning, at his word: three of its proposals are in force, and the fourth, which he refused, is out (`git show 56b54c42b8` has the text before). -->
# FACTS: what went wrong in our process, and what has changed

This text brings two reports on FACTS together. One was written from the talk between you and the coordinator, the other from our reports on file. I checked both at their sources and read today's instructions. The state is that of 2 January 2027.

Most of the faults were mended in the last week of December. Three more changes came on 2 January, with your go. No batch has been planned since then, so only the next one can show whether all this helps.

## Workers hand in facts that nobody needs

Since 17 September the coordinator told each worker of a batch to hand in the fact that the change "earns". You later read this word as a condition. The workers had read it as a duty: in each of 288 pieces of work, they had handed something in. So the file grew with every batch, and after each clean-up it grew back. In October a large clean-up brought it down to 90,000 characters. Today it has 992,000. [97044892-6ca5; walkthrough 14, a file in question-walkthrough-2026-12-25/evidence; git]

Since 25 December a worker who found out nothing writes "none". Another worker enters the facts of the batch, and from that day asked of each one whether somebody would go wrong without it. Still only one of the 15 new facts of batch 46 was refused, as in the batch before. Most had been drafted under the old instruction, and nearly every draft already said what a worker would do wrong without it. So the question kept out little. The reviewer of the batch found four of them needless. One warns of a mistake that a test reports anyway. [batch-46-review.md, section 8]

Since 2 January another question stands in its place, the one that this reviewer suggested: what would a worker see if the fact were missing? The answer can be a failing test, a comment in the code, or nothing. The fact goes in only if the answer is "nothing". The same holds for facts from probes and reviews. Each fact that stays out also saves the check at its source, which costs some 200,000 tokens. [batch-roles/record.md, "The pass over FACTS"; records.md]

## Facts say more than anybody has seen

A worker describes a plan as if it had been built, or gives a list that looks complete and is not. The clarity workflow finds such sentences, because it holds each one against its source. On 25 December it read 16 facts on which your decisions rest, and 11 would have misled somebody. Then it read 26 facts from batch 46, and 14 would have. [walkthrough 18, 19]

For new facts this is mended. The clarity workflow now reads them after each batch, before our other files are brought in line with the batch. Older facts are not covered. The workflow last went over the whole file on 4 December. Of the 208 facts written since then, it has never read about 130. My second question is about them. [batch.md, "The landing", step 4; counted in FACTS-history.md]

## Facts become false when the code changes

After each batch a workflow looks for facts that the batch has made false. It did not look whether the methods and tests that a fact names still exist. Since 2 January the worker who enters the facts runs a small program that does. I tried it on the code that the probes have ready for the next batch. Thirty facts name something that is gone there, and for six of them the notes of the probes don't say so. [names-gone.py on probe/together-2, 6e3a9ba056]

Line numbers go out of date in the same way. They were taken out in October and in December, and came back each time. Since 25 December the instruction asks for the name of the method in place of the number. On that day 93 facts had a line number. On 2 January the last 45 that could go out of date were mended, and the program that writes FACTS now refuses a new one. So nobody has to search for moved lines by hand any more. [record-consolidations-2026-12-23/REPORT.md; a74b8bbc1f; 7abbcda476]

One order of yours was never carried out. On 24 November you said that the names of tests should leave a fact if its report names them. First you wanted to know how workers use them. That was counted the same day: of 450 tests that workers ran, 10 came from a fact. Then the matter was dropped. The reports of a batch name their tests, so nothing stands against your order. It is still to be carried out. [2eb68b05-8293; walkthrough 20, gap 7]

## Facts did not reach the workers

The planner, who prepares a batch, writes a list for each worker: the facts, decisions and known gaps to read first. The workers do read what stands there. But on 8 October the instructions for a batch were written anew to save tokens, and the new text no longer named facts as a part of the list. The reason was a study of four workers with 34 facts on their lists. Before their first repair they had mentioned none of these facts, and by the end eight. The coordinator told you only that they had mentioned none. Before 8 October a list had held eight or nine facts on average, and afterwards one or two. Nobody noticed until 25 December, when you sent the coordinator to find out what a fact is for. [walkthrough 10, 16]

Today the planner first reads all your decisions and the first sentence of every fact, and then picks the facts for each worker. The plan shows you each list with its reasons before your go. What belongs on a list stands in the planner's file alone. [batch-roles/planner.md]

The review after a batch used to ask only how many workers had opened their list, so it could not notice such a loss. Since 2 January it asks which fact on file a worker lacked, and who should have found it, the planner or the worker. [batch-roles/after-the-batch.md]

## Your orders fall out when an instruction is written anew

On 8 October the facts fell off the lists in this way. On 5 November another rewriting dropped the sentence that says when the clarity workflow runs. It ran once more, for the clean-up of 4 December. Nobody ran it on new facts until you sent the coordinator to search on 25 December. Nobody had held the new texts against your orders. Since 31 December the coordinator's skill asks for that. [walkthrough 13; skill-rewrite.md]

## What the next batch has to show

Only the next batch can show three things: whether fewer needless facts come in, whether the planner gives each worker the right ones, and whether the review afterwards finds which fact a worker lacked. The review after the batch has to answer this, and the coordinator has to tell you. Once it did not do so. On 5 December it told you that the next batch would test a new rule against the growth of FACTS. Two days later the file had grown, and you were not told. [walkthrough 01]

## How the two ways compare

Both reports found the main causes: the duty to hand in a fact, the rewriting of 8 October, and clean-ups that do not last because new facts keep coming.

Only the talk shows what you wanted. The report from our files says that you set a limit of a few hundred bytes for a fact, and that a rewriting lost it. Whoever reads only this would bring the limit back. But in November you said that a long fact is no problem in itself, and that a limit has to be soft. [41d5414f-5012; 5713c0ea-260e]

Only our files show why some things happened, such as the half of the study that you were not told. They also have the careful counts.

So neither can take the place of the other. But two reports are not needed each time. One writer can begin with the talk and then look up causes and counts in our reports.

## Three questions for you

1. **Shall the short start be the rule for the coordinator?** Since 29 December you have ordered it after each compaction of yours. The coordinator then reads only the titles of your decisions and the first sentences of the facts. Its skill still asks for your decisions whole, with the facts under them, some 105,000 tokens more. There is a risk. In autumn the coordinator began without both files and promised to look things up. You had to correct it 19 times in 398 messages on things that a look would have shown, and only twice in 202 when it had read them. But now it at least knows that a decision exists, and the planner reads all of them whole. I would make it the rule. [5c378e72-43fd; postmortem-2026-11-16-light-boot/ANALYSIS.md]
2. **When does the clarity workflow go over the whole file again?** You want one process with two forms, a small one after each batch and a full one. No text says when the full one runs. By my estimate it takes some 100 million tokens, about 30 percent of your week. Before the launch I would have it read only those facts that the planner puts on a list and that it has never read. By my guess that is 20 to 40 facts, for one or two percent. The full one I would run once a batch has shown that fewer needless facts come in. Otherwise the file fills up again. [b4bc5d41-b37a; walkthrough 19]
3. **Does the new question also decide which facts leave?** Today the worker who enters the facts of a batch judges that, when a gap is closed. The coordinator chose this on 25 December and told you. In batch 46 two facts left in this way. And what about facts on Java alone, such as how a coming version stores arrays? They say nothing about Fortress, but some of them help to make microGPT fast. I would use the one question for both. [97044892-6ca5; da25b3bb-219c]
