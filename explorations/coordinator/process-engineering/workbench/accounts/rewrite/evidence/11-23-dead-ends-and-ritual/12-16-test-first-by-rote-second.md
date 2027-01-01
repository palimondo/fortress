# Test first, 16 to 19 December: my own page, written before the account

**What brought it up.** Four range classes of the library compiled to different bytes from one compile to the next. Batch 42 was to prove a pure clean-up by comparing class files byte for byte, and the plan merely left those four classes out. The curator asked why the defect was not fixed (bdc80a0b-964a). The coordinator proposed a lone fix, "test first", and praised an earlier one-flag change (compact headers) as "test first" too (8d651f6c-924e). The curator: what was test first about switching one JVM option? (bc695d0c-fb71).

**The night of 16 December.**
- He asked whether the coordinator understood the reason for test first and whether it applied here (664f2926-4599). The coordinator answered by launching a worker, with a prescribed test that forces two hash sequences in its brief (ab593ba0-761b). He had the worker stopped: it had been briefed "instead of explaining it to me" (0e682a4a-a586).
- He let the probe and fix run, and asked the coordinator to argue that the principle does not apply (ff42a541-0104). It argued so, then added a guard: first a gate step (665e3213-c8ae), then a self-check in the byte comparison (052e3522-9352), then a doubled compile in every clean-up rung (ea94ea64-2cbb). He called that boiling the ocean (f9f6eeb2-b45e). He also stopped the whole-library compiles: read the code, fix it, find the pattern (3f228d3b-6ced).
- A Fable reader, given only the two sides' messages, settled it (194fa059-a164). Test first presumes a behaviour that the harness can observe. Here no program does anything wrong. The byte comparison guards the property where it is used: once the old compiler is clean, a difference points at the change that caused it. He said yes to landing with no test (300a5912-e7d6), after a skeptic's review (909afd88-0f77). It landed at 01:56 (808c6ef236). R-1484 was closed with the reason.
- He then quoted batch 42's piece K1: "A test of the new function comes first and is seen failing" (1c66bf11-f685). That fails only because the function does not exist yet. The coordinator had itself decided that form on 14 December, unapproved, and the rung table had copied it to K1 to K5 (d13e8a8d-9583). He agreed to drop it (943382c8-f654). The coordinator kept the step for five other pieces with the blanket reason "they change behaviour". He caught it again (92157944-f7f7), and S (a rename) and M1 and M2 (test moves) lost it too. F and B kept theirs (4d969819-b836, e969d925-775c).
- The Fable reader's three questions (which wrong outcome, does something already catch it, what is the smallest thing that would: 7d8e1fac-d856) went into the coordinator skill (961ace7cb9).

**17 December.** He asked whether the new rules were in the batch script's prompts (0c7bd19d-73da). They were not: every rung had to start with a failing test, and the skeptic counted a missing one as a defect (9841ae7a-86a7). He hesitated at a broad permission (b4d97a9c-7f02), got the exact words, and said LGTM (84aba154-8541, e9ac60bf-e66b). They landed (84f3077666).

**18 December.** P-102 still said "Every edit of source code … starts from a failing test". The coordinator's restatement spoke of defects and listed exempt kinds of change (e1296dcc-8fca). He rejected it: "The purpose was TDD. You start with the goal, observable test when needed … you apply common sense" (b5a979b5-8df8). A worker collected his words since September and wrote three wordings. The coordinator recommended option 1, which names refactoring (a3c0166d-bfef). He chose option 2, the shortest, nearest to his words (427c6612-896a). P-102 and the worker skill followed the same hour (7c67a775f1, 378aeead0d). Run 1 had been launched at 14:21 on the old prompts.

**The script, again.** A draft of 22 passages of the script and 9 of its manual went to him at 23:51 (9fc12937-7490), and run 2 waited for his yes. In the morning he found it unreadable, with no aim and no options (b9f35364-ccc9). The coordinator explained it in plain words and corrected itself: the worker's prompt already spared clean-ups; the real gap was the skeptic, who counted a guard test that passes on both sides as a defect (fe2956d7-5ef0). He said: apply it all and launch (c877f5a1-99e7; b052d72a28).

**19 December, looking back.** He asked how the change had travelled through skills and roles (4a9d3b07-46e1). The reports found the procedure copied into 31 passages of script and manual, none with the reason, and every text he called a ritual written for one task or batch, none a skill (aa3447c9-e8a5, 18d9ffa1-20e5). He said that run 2 should never have waited and that prompts should not restate the skill (ac255df2-8712). The "hold" the coordinator cited was its own note, made from his answer to one ask (73c28f12-3678, 512305b8-a7ae). One scout had also redone a report that lay on record (f80c49ff-48af); the two were merged (32970388-71bf).

**What came of it.** P-102 in its present words, a script that follows it, a deterministic compiler. In run 2 no skeptic counted K1's or Z2's guards as defects, and the rungs that wrote a test first kept the order (batch-42b-review.md, lines 187 and 188). Left open: moving the roles' general rules out of the script.

**What I would tell a successor.** Ask what the change makes true and whether a Fortress program can see it. If so, the test comes first. A refactoring, a rename or a move has other proof: name it and add nothing. Explain this to the curator before briefing anyone. Judge each piece by itself. When a decision changes, look at once for the prompts that copy it.

---

# The account held against the days

I checked the account's statements against the talk, two workers' briefs, the commits, the review of run 2 and the survey of 19 December. I found nothing wrong that would mislead a reader. What follows is what it lacks, then what is unclear, then what it does better than my page.

## What it lacks, the weightiest first

1. **That a batch run was held for the script's wording, and what the curator said to that.**
   - The outcome says only that the prompts "got the new ones before the batch's second run on 19 December". In fact the coordinator asked at 23:51 on 18 December (9fc12937-7490). Run 2 was ready at 03:51 and waited for the answer, which came at 06:29 (46b7ec48-dfb8, c877f5a1-99e7).
   - The curator said later that day that this should not have happened (ac255df2-8712). The coordinator defended the wait with a "hold of 17 December", that he must see the exact words first. He did not recall saying it. The transcript showed that the coordinator had made it out of his answer to one single ask, and it conceded that the wait "had no ground" (73c28f12-3678, 512305b8-a7ae).
   - For the reader who was not there this matters, because the account tells the opposite half only: "The curator gave no general leave to change the prompts, but approved exact words." Read alone, that teaches that every change of these prompts needs the curator's yes. That is the very misreading which he corrected two days later, inside the days of this account.

2. **Why the prompts had to be changed twice: they copied the rule.**
   - The account gives as the reason that the words of 17 December "were again a list of kinds". That is true, but it is half. The survey of 19 December found the procedure of test first written out in 22 passages of the script and 9 of its manual, beside the skill. The curator's ruling was that the prompts should not restate what the worker skill holds (ac255df2-8712). Had they pointed to the skill, the new P-102 would have reached the workers through it, and nothing would have waited (83a6d10a-b80b).
   - The account uses this survey in `open`, for one finding only. Somebody who changes a decision needs the other one more: look for the copies, and prefer a pointer.

3. **The look back on 19 December, as a part of the course.** The course ends with the choice of the wording on 18 December. On the next morning the curator asked how the change had travelled through skills and roles, and why he always has to call out testing by rote (4a9d3b07-46e1). One answer is worth keeping: every text that he had called a ritual was written for one task or one batch (a brief, the plan, a prompt, a draft), and none was a skill (aa3447c9-e8a5, 18d9ffa1-20e5). It tells a coordinator where to look in its own work. Somebody who was there would miss this morning.

4. **The draft that the curator could not read.** The ask for the second change of the prompts linked a list of passages with line numbers. He answered that it was not readable, and that he found neither its aim nor its options (b9f35364-ccc9). The plain explanation that followed also took back a claim of the first ask, that the old words would hurt the clean-up K1: the worker's prompt already spared it, and the gap was the skeptic's (fe2956d7-5ef0). The account has the corrected reading, without the way to it. This is the smallest of the four, and it may belong to an account of asks.

5. **How the repair was to be found.** The curator also stopped the second worker's two compiles of the whole library: read the code, fix it, then look for the pattern (3f228d3b-6ced). The account says that the worker "was to find the cause", and nothing of this. One sentence would do, since it is the same fault in another form: a check prescribed before anybody had read the code.

Points 1 to 4 all fall on 18 and 19 December and concern the prompts of the batch script, which the topic names. I was given only this one account. If another account of these days tells them, a pointer to it is enough here, except for the correction in point 1. That one has to stand where the approval of 17 December is told.

## What is unclear

- **"S began by seeing the expected failure of the suite fail."** A reader who does not know the suites' expected failures cannot follow this. What happened: the suite held a test that was marked as expected to fail for want of the new name. S took the mark off, saw the test fail, made the rename, and saw it pass.
- **The coordinator's own reversal is told as growing checks only.** "The argument held" is right. But in the same message it said that a permanent guard exists and that none exists, and the curator asked which it was (6e5e6de6-139b). Somebody who was there remembers that question. It changes little for the other reader.

## What it has that is not of these days' matter

Nothing of weight. The wording of 20 November and the setting of the rule in September come from the worker's report of 18 December and are needed there.

## What it has better than my page

- It explains why the refused text was wrong, and where its wrong turn came from: a reader's summary on the night of 16 December, turned into a draft by a study. It also shows that the text would have forbidden a new feature's first test. My page only says that it listed exempt kinds.
- `trial` shows how the three wordings were tried on real cases, what the one word "behaviour" would have brought back, and that the rename S was no exception. This can be used for any rule that has to be worded.
- It gives the three questions in full, says what they are not for, and states that they are answered for each change by itself, with the event that proved it.
- It explains why nothing has to be added to the byte comparison. My page has this in half a sentence.
- `open` names two gaps that I had missed: whether a change that keeps behaviour gets a guard, and that no live text says why a test must be seen failing. It then gives that reason itself.
- The launch in answer to a question is told in one plain sentence: "A question whether a rule applies had been answered by a launch."

# The three things at the end

**Would somebody who was there find the days again?** Yes for the night of 16 December, the evening after it and 18 December. They are told in order, with the turns that mattered and the fair reason at each. Not for 19 December: the unreadable draft, the run that waited, the curator's questions about roles and skills, and the correction of the invented hold are missing, though the account's dates take that day in.

**What would somebody with the like work do differently because of it?**
- They would ask what a change makes true and whether a Fortress program can observe it, before they write "test first" into a plan.
- They would give a clean-up, a rename or a move its own proof, and judge each task of a batch by itself.
- They would answer the curator's question before they launch anything on it.
- They would word a rule by its purpose and try the wording on real cases.
- They would not learn to look for copies of a decision in the prompts. They could also wrongly conclude that the prompts may change only with the curator's yes to the exact words, and hold a run for it again.

**Grade: 4.** It is right, clear and useful in what it tells. It needs one addition in substance, the wait of run 2 with the curator's correction, together with the ruling that prompts do not restate the skill.

**What in its build brought the shortfall about.** The course follows the wording of P-102 and stops when the wording is chosen. What came after is put into `outcome` as a state ("They got the new ones before the batch's second run"), and a state has no room for a wait, a quarrel or a correction. `from` shows the same: apart from the go for the change and the coordinator's report that it was done, it cites for 19 December only the explanation of the draft and the survey's summary, and none of the curator's messages from 09:34 on. A last paragraph of the course for 19 December would mend it.
