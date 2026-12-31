# The specification names rows of the gap ledger, 1 to 24 December 2026

## The days, before I opened the account

**What brought it up.** On 1 December the curator read figures on splitting ledger rows. The coordinator had listed how often rows are cited: 488 times in tests, 657 in the skills, 223 in the specification. The curator had not known of the last figure: "We are putting into the text of the specification list of bugs? That seems extremely wrong." (db1993b9-c261). They ruled that the specification never points to the ledger. A row may point to the specification, because the passage is the evidence that the row's defect is one. "Like no bug mentions in specs." They asked for three things: an analysis of how the practice arose, a guard against it, and a pass that cleans the text. In the same message they thought row citations in tests were probably fine.

**The analysis, the same night.** It had a recap first (4b3d6fd6-ede7: the cleaning "has no place in this order yet"), then the curator went to bed and asked for work that needs no more words from them (9a1da8fd-0ec6). The coordinator kept the cleaning back as waiting for the curator (b3ad513e-b64a). A Sonnet scout and an Opus worker wrote `process-engineering/row-mentions-2026-12-02/spec.md`:
- On 26 September a brief of climb batch 5 asked for one such pointer. The rung also stated an effect "by the ledger row" so that the sentence stayed true whichever of two rungs landed first.
- In October the writer of the worker skill found the form in the text and made it a rule: the effect names each departure "with its ledger row". The curator's decision on Appendix I (P-96) leaves the rest of an entry's content to the skill, so the rule never came before them.
- When repairs made such sentences false (climb batch 9's blocking finding), the answer was one more duty, "Sentences of the specification made false", and not a stop. 62 of the 223 mentions named closed rows.

**Then 22 days of nothing.** The morning report of 2 December announced one question: what should the cleaning remove (b8f191d0-d3f4)? Only the pointers, or each sentence that reports a departure? The recommendation, written in `overnight-2026-12-02/evidence/QUESTIONS.md`, was the second. I find no message that puts the question. It stands as a remaining ask on 4, 5 and 6 December (777b9bdd-7fa6, b0ca7545-b22e, c5c80e0f-f04a) and as an open line on 7 December (abddb888-cfbd), then nowhere in the talk until 24 December. The drafted words for the skill waited with it. So the skill went on asking for rows, and batches 38 to 44 went on writing them. The 223 mentions had become 300 lines by 24 December (my count with the later guard on `758d644e2b`; mentions and lines are not quite the same unit).

**The cleaning, 24 December.** With budget left over, the coordinator offered it in a menu (9a5c3296-982c, 9cc2bc03-a8bb) and the curator said "Please do that, or now" (9b67a38f-1e86). The question of 2 December was not asked. The brief settled it from the words of 1 December: no line reports a bug of this implementation, nothing is lost, and what a decision of the curator put there stays without its row. Climb batch 44's run 2 was changing the same files, so the worker cleaned on a branch, held the ledger's edits as a script, and merged after the run.
- By 07:18 the branch was clean (6e763309-75a5). Each cut fact was compared with its row. Two gaps stood only in the specification and became R-1744 and R-1745. Two smaller facts have no home but the report. R-387 was found to hold two gaps.
- A second worker changed the rule in the skill and in four batch roles, and made `ledger.py landing-check` report each line of the specification that names a row (f8d98fcd-5a9b).
- The guard and the skill words reached `main` at 15:15 (`09d9dfa079`), the text at 15:45 (`0d38731f18`), after nine entries that run 2 had added or changed were cleaned too. PDF and web edition were remade. The check went from 305 findings to 0.

**How it ended.** The coordinator asked whether about 70 lines saying that our implementation follows the text should go too (6e763309-75a5). I find no answer, and no message that tells the curator of the landing. The text is still clean today, after batches 45 and 46 changed it.

**What I would tell a successor.**
- Stop the source first. The words that made workers write rows were known on 2 December and could have changed that day, apart from the question of the cleaning's extent. They cost about three weeks of new mentions.
- A rule in a skill can come from what the text happened to look like. Ask who decided it.
- A grep finds rows, not a bug told without a number. The guard covers only the first; a reader has to look for the second.
- Before cutting, check that each fact has its home: two had none.
- The "118 lines" of the talk and the report counts only lines with the word "ledger". By the report's own grep it was 301. The coordinator's explanation, that the guard covers more files (f8d98fcd-5a9b), is wrong.

## The account against the days

The account is `episodes/12-01-specification-names-ledger-rows.yaml`. It tells the same story as my page, and its causes agree with the study of 2 December. The points below are in the order of their weight.

**What it lacks or has wrong**

1. **It does not say that the source could have been stopped on 2 December.** The study had drafted the new words for the skill's two passages that asked for the rows (`row-mentions-2026-12-02/spec.md`, "The draft guard rule", item 3). They lay unused because they waited with the question of how much the clean-up cuts. The account says "Meanwhile the skill went on asking for the rows", but not that the remedy existed, nor that the question did not need to hold it up, since both answers to it take the row's number out. This is the most useful thing in the episode for somebody with the like work: change the instruction that makes the fault at once, and let the clean-up wait. The reader who was not there does not get it. The one who was there finds the delay but not its avoidable part.
2. **It says more than is true about where the cut facts went.** By the account a sentence was cut "if the row holds the fact", and the report lists each unnumbered sentence "with the entry or row that holds it". Two facts were cut and had no home: that the checker does not hold the libraries' own files to the rule on numeral types, and which cases the check of exported declarations does not reach. The report says so under "Facts whose home needed work", the coordinator told the curator (6e763309-75a5), and the worker's last report leaves them on the coordinator's list. A reader of the account would believe that nothing was lost, and would not look for these two. They belong under `open`.
3. **It does not say what the check cannot see.** `ledger.py landing-check` finds a row's number, a placeholder or the word "ledger". A sentence that reports a defect without a number passes. The clean-up had to find those by reading, as the account itself tells. A reader who trusts "Worked: yes" would leave the second half of the rule unwatched.
4. **"No rule said which file may point to which" is too wide.** The curator's own message of 1 December recalls such a rule (db1993b9-c261), and the night's sorting of questions cites two: no backlinks between facts and decisions (22 October), and "Facts can never cite skill" (24 November). What was missing was a rule for the specification. Somebody who was there would stumble here.
5. **The end is thinner than the days.** I found no message that tells the curator that the clean-up had landed, and no answer on the 70 lines. The coordinator told the worker to leave them (b9775196-5a96). The account says only that the curator "was offered to have them cut", so a reader cannot tell whether the matter is still theirs to decide.
6. **Two small errors.** The rule and the check did not come "in the same landing" as the clean-up: they reached `main` at 15:15 and the text at 15:45, as the account's own two commits show. And the report lists six kinds of passage kept for a decision of the curator, not three; three is the number in the chat message.

**What is not of these days' matter:** nothing. The table of pointers under `open` is wider than the topic, but the curator asked for it in the same message, so it belongs.

**What it has better than my page**
- It compares like with like: 173 different rows named on 2 December, 205 on 24 December. My 223 mentions and 300 lines are two units.
- It avoids the wrong figure of "118 lines", which the talk and the report both carry.
- It says why the mentions seemed useful, and that the ledger already served that purpose from its own side. That makes the rule convincing and not only an order.
- It tells how the sentences without a number were found, and what became of the part on a change's effect.
- It says that the section on sentences made false stayed in the reports, and why.

**Would somebody who was there find the days again?** Yes. The curator's discovery, the study, the question that was announced and never put, the quick yes and the clean-up are all there and in order. The sharpness of the curator's reaction is missing ("That is horrifying"), but the ban is clear without it.

**What would somebody with the like work do differently because of it?** They would let a row point to the lasting text and never the reverse, look for the instruction behind a repeated fault, ask who decided a rule that a skill states, and check each fact's home before cutting. They would not learn to mend the instruction before the clean-up, or to read for defects that the check cannot find.

**Grade: 4.** The cause and the course are right and well told. Points 1 to 3 need a sentence each; points 4 to 6 are corrections of a few words.

**What in its build brought the faults about.** `why` explains only how the fault began, and `done` tells what happened next. So the 22 days in which it went on have no place where their cause is asked for, and they shrink to "Meanwhile". `worked` invites a yes with a count, and the count is the check's own, so what the check cannot count drops out. `open` was filled from the coordinator's message to the curator (6e763309-75a5.9,10), though the same message names the two facts without a home a few lines earlier; the report's own list of loose ends was not carried over.
