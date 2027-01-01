# Taking the batches' scratch out of `explorations/`, 29 to 30 September

## The days, before the account was opened

**What brought it up.** On the evening of 29 September the curator asked what batch 6.5b had cost, and read that beside a small change to Fortress it had committed 866 files with 46,000 lines. They asked whether these were not the workers' scratch pads (13293f87-8ee1). The coordinator called the practice deliberate, since a report's claim cites its capture, and in the same message counted 583 of the files as named by no record. One was a LaTeX build log of 17,000 lines (966c4d7d-94a3). The curator answered that none of this belongs in the repository: a batch leaves the change to Fortress and its findings, the workers' transcripts hold the rest, and a cleaning pass has to take out what is there (3dace6c8-399e). They added that keeping such files had made sense while Fortress was being explored, but not in batches.

**What was decided.** The two reviews asked for proposed to delete the scratch later, or to keep it on branches. The curator refused both: "don't keep temporary shit around", also on a branch (df0ea447-86ad). Six minutes later they named what does stay: the report, the ledger rows, the lines for FACTS and the plan, and a script that others can reuse (d0e7a0da-0ec2). Then they asked how the coordinator would tell a reusable script from scratch, and whether it could judge that (802a249f-3756).

**Where it went wrong first.** The coordinator answered with a rule: keep, among others, "the files the live record cites", and remove the rest (06a15ffe-ed97). The curator did not comment on it, and gave a go for the night's work (c6fbca71-c015). The rule went into the boot note, the synthesis and the worker's brief. The brief added that a folder's name counts as a citation of every file in it. The worker (a63ff2fbaf3ad7d9a, commit `9269f7bd2`) removed 4,366 files with 11.7 MB and kept 4,599. The estimate had been about 7,000 removed. The worker said why it fell short, and the coordinator passed that on as a neutral fact (e3c18de6-769a).

**How it was put right.** In the morning the curator saw the fault in that very sentence and asked for a Fable worker with a better strategy (7de28828-5ed3). The coordinator briefed the worker with its own reading, whether a citation needs the file in the tree. The curator's point stood in a closing clause, and they had to ask whether it had been lost in translation (cd35a5bb-fac0). It had (638782c9-5ca7). The correction still asked for a rule by citation, only a narrower one. Then the curator asked the coordinator to state the goal of the cleaning from the session, and to compare that with what the worker had been told (ee36e2da-763f). Only this brought out the right rule: the kind of a file decides, and scratch goes even when a record cites it, since git history keeps it (362fe9f9-962b, a1900036-9a2f). The review counted at least 2,435 kept files that no live record names (f6fbc2db-421f, `26ca26345`).

**The second cleaning.** The curator had the same worker carry it out by a script, cut the one-off scripts too, rewrite no citation, and measure a shallow clone before and after (07b88a36-c15e). They spoke of the batches. The coordinator widened the work to all of `explorations/` (7e2362e0-5a74), and did not say that the synthesis had left the older explorations out on purpose, because the curator had asked in August and September to keep them. The worker removed 9,923 files with 173 MB on a branch and kept 1,083. The checkout of a shallow clone went from 329 to 127 MB, its `.git` from 100 to 54 MB (b690e188-e720). The branch waited for batch 7b, whose briefings read three of the files, and was merged on 30 September at 08:12 (`d2d5e83a8`). Batch 7b, the first under the new rule, committed 20 record files and no scratch (55904ac4-c41e).

**What came of it later.** The cleaning had taken things that were still used:

- The corpus and the weights that the two microGPT checks read, in `explorations/apl/reference/dzaima/`. They looked like captures. For two days the checks could not run on any tree. A worker of batch 8 met it, and they were restored on 2 October (`8caa42acd`, ledger row 576). The review of batch 8 drew the lesson: judge a file by who reads it, not by how it was made; follow what each kept program reads, relative paths too; run each kept tool once on the cleaned tree.
- The two pictures in the public README, with all of `explorations/fortify/`, and 104 pictures that kept reports show. The curator found the hole on 12 October while writing to a professor who had worked on Fortress (6d8d532e-d2fa, 6bcabb6e-47a0). All were restored (a2380ce5-7ecf). Nobody had looked at the kept documents for broken images.

Both removals had stood in the message of 30 September, as "rendered figure" in the list of what was gone and as a judgement call "for your review". It left out that the folder held the weights, which the worker's report had said. The checks before the merge covered the index and the briefings of batch 7b only.

**What I would tell a colleague.** Decide by kind, and take the kind from who still uses the file: a gate, a tool, a program, a page that shows it. A mention in a record is no use. Get the curator's purpose into the brief in their own words. A result far from the estimate is a sign that the rule is wrong.

## The account held against the days

**What it lacks, the weightiest first**

1. *The harm that the second cleaning did is told nowhere.* It took the texts and weights that the two microGPT checks read, so these could not run from 30 September to 2 October (`8caa42acd`, ledger row 576). It also broke the figure in the public README until 12 October, and took 104 pictures that kept reports show (a2380ce5-7ecf). The account comes close. It says that the search did not cover what the kept programs open, nor which pictures the kept documents show, that nothing had run on the cleaned tree, and that the folder with the weights was among the doubtful cases. But it leaves these as gaps in the care taken, in three places. Somebody who was not there cannot tell that each of them broke something, and may take the method as proven. Somebody who was there will miss it, since the curator found the broken README themselves. If an account is meant to end with its days, one sentence under "outcome" or "open", marked as later, would be enough: what was lost, when it was restored, and the lesson of batch 8's review, to run each kept tool once on the cleaned tree before it lands.
2. *The curator's earlier objection is missing, and one sentence hides it.* "Nobody had ever put the question to the curator" is what the archaeology found (136cac02-aefc). But the same evening showed more. On 19 September the curator had asked by themselves "do we need the logs?". They were told that there would be no full logs, while the captures were given the ending `.txt` so that `.gitignore` could not catch them (e214166a-b5ff). For the one who was there this is the core of the anger of that evening. For the other it is the warning: a no of the curator had been narrowed without their knowing, ten days before the same happened with the rule for the cleaning. The account of the batch practice may tell it; I have not opened that one. Half a sentence here would do.
3. *The widening to all of `explorations/` is told without its fault.* The account says that the coordinator told the curator, who did not answer, and that the plan of the evening had left the older folders alone because the curator had once asked to keep them. Both are right. It does not say that the coordinator left this earlier wish out of its message (7e2362e0-5a74), nor that the curator's own order spoke of the batches (07b88a36-c15e). The README's figure and the weights lay in exactly these older folders. So a reader takes the widening for agreed.
4. *The sign that something was wrong is not drawn out.* The account gives the expected 7,000 and the 4,366, and the plain fact passed on. The coordinator itself said later that a result so far below the estimate should have shown it the fault (362fe9f9-962b). That is the sentence which a coordinator can use the next time.

**What it has wrong, both small**

- It says that the doubtful cases listed for the curator included the APL version "with its weights". The worker's report to the coordinator said so. The coordinator's message to the curator named only "the APL reference implementation" (b690e188-e720). So the curator had no way to see that data was lost, and "The curator had not answered" is a little unfair to them.
- "No new scratch came after it" is shown for batch 7b, and by its review for batch 8. As a general sentence it claims more than its sources show.

**What does not belong to the matter.** Almost nothing. The libraries in `third_party` and the 2.8 GB of history are there because the aim had become a small clone, and they are short.

**What it has better than my page**

- It sees that the coordinator's rule for the old files was the very idea that the curator had refused for new batches less than three hours before, and that nobody noticed. I told the two as separate steps. This is the best sentence in the account.
- It explains that a rule by citation gives almost any result, and proves it with the 141 of 8,965 files.
- It says what a citation needs: the file in the tree only where something runs against it, else history, and mostly nothing. It adds the harm of keeping captures, the search for `IntegerOverflow`.
- It gives the command that reads a removed file. That sentence stands otherwise only in the evidence of the post-mortem, where somebody who misses a file will hardly look.
- The three messages to the worker are told exactly, and in the right order.

I checked the figures, the commits and the workers' numbers against the sources, and the method against the second worker's transcript. They hold.

## In the end

**Would somebody who was there find the days again?** Yes. The curator's two refusals, the go without a word on the rule, the sentence that gave the fault away and the question that turned the coordinator round are all there, in order. They would miss the logs of 19 September, and the broken README that followed.

**What would somebody with the like work do differently because of it?** They would sort by kind and by who opens a file, not by who mentions it. They would work from lists on a branch, restore what a running batch reads, and leave the citations as they are. They would brief a worker with the curator's purpose in the curator's words. An attentive reader would also search the kept programs and pages for what they open. A hurried one would not, since the account does not say that leaving this out did damage.

**Grade: 4.** What is missing is one or two sentences on what broke, and half a sentence on 19 September.

**What in the way it is built brought this about.** The account seems to be closed at the last day of its episode. The harm showed two and twelve days later, so it could enter only as gaps in the checks, spread over "method" and "open". The fields help to hide it too: "method" is written as a list of steps that were right, so a flaw in a step looks like a footnote to it.
