# The prompts of the batch script, 18 to 22 December 2026

## The days, before the account was opened

**What brought it up.** P-102 said that every edit starts from a failing test. On 18 December the curator turned down a rewording that listed exempt cases ("You start with the goal, observable test when needed … you apply common sense", b5a979b5-8df8), and at 15:12 UTC chose "Option 2" of three new ones (427c6612-896a). The worker skill `fortress-repo` followed within ten minutes (138ab709b4, 378aeead0d). The batch script did not. Its prompts for the worker and the skeptic held their own copy of the rule. Run 1 of climb batch 42 had started at 14:21 on those prompts while the question was still open. The coordinator promised the curator the exact new words before run 2, "as you asked on 17 December" (b3bc89b0-fced).

**The draft.** At 23:40 a worker was told to draft and not to edit, "as a principle a role applies with sense, not a list of exempt cases". It found 31 passages, 22 in the prompts and 9 in the manual, and six comments (481fe14d7a). The coordinator asked for a yes with two options that differed only in those comments, and held run 2 for it (9fc12937-7490). During the night a second worker applied the draft to a copy. It found that the skeptic would still count as a defect a guard test that passes before the change, and that a clause of 17 December had been lost; the draft was revised (e4b953251f; 46b7ec48-dfb8).

**The curator's answer.** At 06:24 on 19 December: "I skimmed the draft and it is not human readable. What are you trying to achieve there? What are the options? (Can't find them in the draft)" (b9f35364-ccc9). The coordinator then said it in plain words, by role: what the script says today and what changes. It admitted that it had overstated the risk, since the worker's prompt already spared a clean-up and only the skeptic's check was wrong, and it offered a third way, to launch first (fe2956d7-5ef0). Four minutes later: "Apply the whole change now and launch run 2" (c877f5a1-99e7; b052d72a28). Run 2 launched at 06:35.

**What the curator then asked.** How did this change travel through the system, and do the roles need a skill of their own (4a9d3b07-46e1)? Two reports answered. A test map found the skill's procedure copied into those 31 passages, with its reason in none. An explainer counted about 180 rules in the prompts beyond the skill, about 35 of them general (aa3447c9-e8a5, 18d9ffa1-20e5). The common head of every prompt says that the brief holds where it differs from the skill. So 28 agents of run 1 read the new skill under the old prompt.

**The ruling, 10:34 (ac255df2-8712).** Improving the script between batches is "fully delegated to the coordinator". Waiting for the curator's approval "should not have happened". "The workflow prompts should not be restating what is already in the Fortress repo" skill. No cold read and no page was "mostly fine": there is already too much process. The coordinator defended the wait with "your hold of 17 December". The curator asked for receipts (73c28f12-3678). There were none: on the 17th the curator had answered one ask, and the coordinator had written a standing rule from it on the held list and treated it as the curator's (512305b8-a7ae). A launch go covers the whole batch; only a serious issue stops it between runs.

**What came of it.**
- The coordinator skill, `references/batch.md`, says that the prompts keep only what is the batch's own, and that a rule is cut from a prompt only once `fortress-repo` holds it and that agent loads it (399a56f11f, 4e796e4987). The first wording also said that a prompt change that follows from a decision does not wait for the curator. The cold read found it ambiguous, and it was deleted, not reworded. So the skill does not say who decides on the prompts.
- The copies themselves stayed in the prompts. Step 3 of the worker still restated the order of test first on 22 December.
- A rule on how a linked draft opens was written in two wordings. The curator could not choose between them (9b6335e5-4d33), and the coordinator set the ask aside (18d9ffa1-20e5). On 22 December the curator met them on the page as drafts 180 and 181: "What is this this BS?!? options? For what purpose even?" (00ef2eda-e323). Both were deleted, and the other waiting drafts were cut to two short ones, given whole in chat (1e797d5f-f129, 4ed57740-8589): 201, one go covers every run of a batch, and 202, settle by evidence what evidence decides and bring the curator the rest. The yes came at 13:43 (a95290b3-7435; 62489b0792).
- The same afternoon showed the other side of delegation. The rule that no worker or skeptic runs a whole suite had been dropped from the script on 8 October; nobody had told the curator, and some 500 suites were run (08fbf0f3-0856). It went back into `fortress-repo` first, which says that it holds over the prompt, so the skeptics not yet started got it during the run. The script was corrected at 16:32 (0e0d126e3e).
- The curator asked whether the prompts must be baked in (f3407786-bef9). They need not be: the coordinator proposed a file for each role, which can change during a run without breaking a resume (a2b63c5f-f15d). That was built on 23 December, after these days.

**For whoever takes this over.** Change the rule in the skill. In the prompts, look for the copy that now contradicts it, and above all at what the skeptic counts as a defect. Apply the change between runs without asking, and tell the curator in two sentences by role what the agents will do differently. Before you write "the curator's rule", find the message.

## The accounts, held against the days

The first account is `12-18-prompts-repeat-the-skill.yaml`. The second is `12-19-unreadable-drafts.yaml`, of which I judge only the draft of 31 passages, the rule on linked files with its two wordings, and the page of 13 drafts. I checked the accounts' claims on these matters against the messages, the workers' briefs and reports, and the two batch reviews. The facts that I checked hold. The faults lie in what is left out, in the weight, and in the cut between the files.

### What falls short, the weightiest first

1. **The curator's reason for the ruling is missing.** The first account gives the rule (a prompt holds only what is the role's own) and explains it by the maps: copies drift and lose the purpose. The curator gave another reason in ac255df2-8712. A brief that spells everything out makes the worker take it for all that it needs. It then stops opening the parts of the skill, so a mistake in the brief is no longer made good by the skill. The curator called this a hypothesis, and tied it to the way the coordinator briefs every worker. Whoever was there would look for this first. Whoever was not learns to keep copies in step, but not that a long brief itself does harm. My own page left it out too.

2. **The first account points towards more review, and the curator had said the opposite.** Its "why" says that review ran one way and authority the other, and that "no method of review was written down" for a prompt. A reader concludes that such a change needs a cold read and a page. The curator said that their absence was "mostly fine" and that "we are adding too much process to the process" (ac255df2-8712). The process map itself then wrote that the coordinator changes the script between runs with no cold read and no page. The account has neither sentence.

3. **Who decides on a prompt is not answered where the reader looks for it.** The first account says it in the last sentence of "wrong", and the second in the last sentence of step 1 of its method. Under "done" stands only that no rule of the curator's holds the script. Neither account tells that the first wording in the skill did say that a prompt change after a decision does not wait for the curator, and that this sentence was deleted after a cold read found it ambiguous (399a56f11f, 4e796e4987). So the skill was left silent on the very question that had cost the night, and the account does not list this as open.

4. **The end of the story is in neither account.** On 22 December it came out that the script had lost the curator's rule against whole suites on 8 October, in a redesign that nobody told the curator of (08fbf0f3-0856). This is the other half of "the coordinator decides on the prompts": it decides, and it tells. The repair also showed the way that works during a run. The rule went into `fortress-repo`, with the words that it holds over the prompt, and the skeptics not yet started read it there. The same hour brought the curator's question whether the prompts must be baked in, and the proposal of one file for each role (f3407786-bef9, a2b63c5f-f15d). The first account ends on 19 December and leaves four places for the roles' rules under "open", without a word that the matter went on. Its reader would weigh the four again. Another account may hold the suites; I did not look, and neither of these two points to one.

5. **One event is cut in two, and neither half says so.** The first account says that the run waited for the curator's yes. It does not say that the curator could not read what was to be approved, or that plain words got the yes in four minutes. The second has that, but not that the wait rested on a rule which the curator never gave. Each half teaches a smaller lesson. Together they say: the question was not needed, and it was also put so that it could not be answered.

6. **The first account gives much room to the three maps.** Its "method" describes how each was made and what it counted. That helps somebody who is asked for such a map. For somebody who has to change a prompt, it stands before the rule that they need. The figures on unread changes and on the growth of the skills belong to another topic, the work on the processes.

7. **The days began earlier than the first account says.** It reports that P-102 was "restated". It leaves out that the curator had turned down a wording made of exempt cases (b5a979b5-8df8). That is why the brief for the prompts asked for "a principle a role applies with sense, not a list of exempt cases", and why the new prompts read as they do.

8. **A small matter of time.** Under "done", the first account puts that a go counts for all runs. The curator said it on 19 December, but it entered the skill only on 22 December, as draft 201 (62489b0792). The second account tells the landing of the two drafts, but does not link it to this.

### What the accounts have better than my page

- The first account traces the false hold exactly: the one ask, the line on the held list, and then PLAN, the batch record and three reports that took it over. This is the best part of it, and somebody who was there would know it at once.
- It gives the outcome. In run 2 no skeptic counted a guard test as a defect, and the review of run 1 had found no effect of the old words. My page has neither. So the real cost was the night of waiting, and no damage to the rungs.
- It gives the reason why a test is to be seen failing first, with the worker who did it by rote.
- The second account shows why the draft was unreadable: its writer's brief asked for places, old words and new words, and for nothing else. It also shows why the cold read did not help: it asks whether a rule can be followed, and never whether it is needed.
- Its steps 1 to 3 can be used as they stand. The brief for the pruning is given in full, and it is right.

### What is not of these days' matter

Step 4 of the second account's method, and the numerals and the landing report under "worked", belong to another talk. They follow the drafts without a break, so the lesson of the pruned page is over before the reader notices.

### The three answers

**Would somebody who was there find the days again?** In the main, yes: the 31 passages, the night's wait, the hold that never was, the page that the curator stopped reading. They would miss the curator's reason against detailed briefs, the word on too much process, and the turn of 22 December.

**What would somebody with the like work do differently?** They would look for copies of a changed rule in the prompts, try the draft on a copy of the script, look for the source before they cite a hold of the curator's, and put a change in plain words. They might still set up a review that the curator did not want, and they would not find in the skill, nor be warned by the account, that the right to decide was never written down.

**Grade: 3** for the two together. Taken alone, the first account is a 3, and the part of the second that belongs here is a 4.

**What in the way it is built brought this about.** The files are cut by kind of fault (a thing in several places, a text that its reader cannot use) and not by what happened, so one night's event lies in two of them and its sequel in neither. The first account also ends with the day on which its reports were written, and takes its "why" from those reports more than from the curator's message. So it holds the reports' explanation and drops the curator's. And the fixed headings put the answer to "who decides" under "wrong", where nobody looks for a rule.

*A note on my sources: `HELD.md` was to be left alone. One search of mine ran over today's file and showed me part of a line of 30 December on this topic. Nothing above rests on it. I also read the line that commit a3c689f05f added to that file on 17 December, as a text of those days.*
