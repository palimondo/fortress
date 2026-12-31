# PLAN's third consolidation, 3 November 2026

## The days, before the account was opened

**What brought it up.** PLAN is the file of the open work: the phases, the questions for the curator, the parked items, and under each landed batch a list "for his review". It had been consolidated on 15 October (whole) and on 30 October (phases 3 to 6). Late on 2 November the curator asked why they heard nothing of their held points, "like consolidation/review of the PLAN.md" (b7832878). The coordinator had read only the end of the held list, and had the point in the boot note as a fragment (a872cdea). On the morning of 3 November the curator set the goal: finish the consolidation of the record and go through the docket, and run no batch "until we get our house in order" (8ec76c41). The coordinator put PLAN second, after the docket: "about 200K characters", more than half of its items closed or held elsewhere (9ef23508). That was an estimate. The file had 251K.

**What stood in it.** After a light boot the coordinator launched an inventory without asking, since it changes nothing (a685194b, 5cd54925). It took 32 minutes (worker ab9a45b7, `0c28557967`) and judged each of 504 lines. Only 44 were closed. 299 were open with their text in another home, and 243 of these were already one-line pointers. 113 were open with no other home, 48 were section text or rules. So the bulk was not finished work. It was the lists under the landed batches, a second index of the review queue; and of eight of those lists, 93 entries, the queue had never taken in most. The section read at every boot, "Where we stand", had 6.5K characters, and the coordinator had just told the curator 24K (2f7fb63e). Most of it repeated FACTS. Its "Next" was out of date.

**The pass.** The inventory ended in 15 choices, each with a recommendation. The coordinator took all of them, and dropped the one question to the curator that they held, whether the method of choosing a phase-3 batch still applies (brief of ab1413eb). A second worker wrote a script, the briefs and a dry run in 18 minutes (`d6bcecd1b0`). A third ran it all in 25 minutes and landed it (a4e14864; `156ef75b5e`, `40826f3553`). The script moved lines word for word to PLAN-history. Two writer streams rewrote the marked lines into files of their own, which the script filled in, so that no two edited PLAN at once. A checker found 13 faults, 7 of them serious, and one round fixed them.

**What the curator knew of it.** On the morning's plan the coordinator had said the writing could start "as soon as you say so" (5cd54925). They never said so. At 18:30 one sentence in a long answer gave the size and the cost, 300K tokens, and that the preparation ran (947b6505). The curator was then complaining of the wall of text, and said that the review queue scared them most, and that PLAN "seems to have already a consolidation process with history and stuff" (16c88511). The run started at 18:47 while they asked about slow pushes. The result came in four sentences (76c2b140), and they never replied to it.

**What came of it.** PLAN went from 251K to 186K characters. 124 lines, 93.5K, went word for word to the history; 49 lines left PLAN altogether, 42 became one line, 15 were split. The first section went to about 3K. All checks passed. The cost was 509K tokens against about 330K estimated, without the inventory and the preparation: the writers with their fixes and the edges took 280K against 220K, the checker 150K against 80K, the reader 79K against 60K. The README got the measured numbers on 5 November (`7aefb06acc`).

**What stayed open.** The coordinator read the first section and the commits, not the whole diff that the README asks for before landing, and noted "nothing to do differently" (boot note, `dc355298bc`). Not told to the curator: the entries without a home in the queue, left for the queue's cleanup; seven lines whose facts no home holds; and the idea of one line for each review list after the cleanup, which would have brought PLAN to about 98K.

**Afterwards.** The pass emptied the file once and changed nothing in what fills it. PLAN had 240K a week later, 294K after two weeks, and 293K at the fourth consolidation on 7 December. That one found why: the batches added 189K, the landing's rule kept a line for every landed batch, and lines settled by a cleanup of the queue were never moved. It took PLAN to 151K, and made a finished line left in PLAN fail the landing's check (`plan-consolidation-2026-12-07/REPORT.md`, section 4).

## The account against the days

I checked its figures against the inventory, the run's report, the file at each commit and the checker's own list of findings. All that I checked are right.

**What it lacks, the weightiest first.**

1. **The leftover that it names was lost, and the account does not say so.** It ends with the 49 points "for the clean-up of the review queue". That clean-up, on 5 November, never saw them. Its judge was told to mark the lines in PLAN whose queue item had moved, and that "nothing else of PLAN changes" (brief of a375b986). After it (`bd06be5b80`) all 49 stood in PLAN word for word, and 43 of them still opened with the same words on 7 December (`974731e12`). One can see where the thread broke. The boot note named the step after the inventory (`ec8c03ae76`). The note at the end of the run (`dc355298bc`) lists what is left for the clean-up, and the 49 are not in it. The reader who was not there takes from the account that the step was handed over. What they need is that a step put off to a later task has to stand in that task's brief. The fall to 98K characters hung on it.

2. **It does not say that the gain was gone in a week.** PLAN stood at 186K after the pass, at 240K on 10 November and at 294K on 17 November. The account says that nobody asked what had made PLAN grow. It leaves out what this led to, and that the fourth consolidation, on 7 December, found the cause in the landing's own rules and made the landing's check fail on a finished line (`plan-consolidation-2026-12-07/REPORT.md`, section 4). Somebody about to consolidate a file for the fifth time would otherwise copy the method and miss the main lesson: first stop what fills the file. The days of the episode end before this, so one sentence with the pointer is enough.

3. **It does not say that nobody read the result before it landed.** The README has the coordinator read the branch's diff before the landing (step 10). The coordinator's brief let the running worker land and push by itself. Afterwards the coordinator read the new first section and the list of commits, and noted "nothing to do differently". The account shows that one checker found seven serious faults which no script could see. So it matters that the fixes, and a "Next" that the worker itself called unreviewed, had no second look.

**What is less than exact.** The account says that the coordinator launched the run "without the word that it had said it would wait for". That is right, but the coordinator had a ground, which the account leaves out: the boot note says to start "under his goal of 07:1x, unless he has said stop" (`ec8c03ae76`). Also, the curator was told at 18:30 that the preparation ran, and was not told at 18:47 that the run had begun. "The curator did not object" therefore says less than it seems to.

**What is not of these days' matter.** Nothing.

**What it has wrong.** I found nothing.

**What it has better than my page.**

- The section on what the cuts lost. I had only "13 faults, 7 of them serious". The account says what kind they were, that six of the seven lay in the split lines, and gives examples. They agree with the checker's report line by line. This is the most useful part for somebody who has to shorten a file.
- The method, in five steps with the reason of each: the old text is saved before a writer sees it, a batch's record is no home, the opening words stay because the queue finds a line by them.
- The three sizes that the inventory reckoned, 189K, 154K and 98K, and what each depended on.
- The estimate for the writers, with fixes and references, was 190K, as it says. My page has 220K, which is wrong. It also counts the three workers outside the run, about 900K, which I had left out as a number.

## The three things

**Would somebody who was there find the days again?** Yes. The curator's question of the night before, the order of work, the inventory that changed the picture, the 15 choices taken without asking and the launch without a word are all there, in their order. They would miss only how the evening felt: the curator was in a wall of text and the consolidation passed by them.

**What would somebody with the like work do differently because of it?** They would have every line judged before planning the cut, and would not trust a guess at how much is finished. They would let a script save the old text, keep the writers out of the file, and have split lines checked against the old text by a reader. They would expect the checking to cost about twice the estimate. They would not learn to put the leftovers into the next task's brief, or to mend what fills the file.

**Grade: 4.**

**What in the way it is built brought the shortfall about.** The account stops at the episode's last day, and its last field, `open`, lists what was open that evening. Nobody then asked what became of it. For an episode whose worth lies in a file staying small, this hides the outcome. Two or three sentences at the end of `open`, on the 49 points and on the growth after the pass, would mend it. The account need not be written anew.
