# Orders and rules when their texts are written anew

Times are UTC. "All parts" below means a skill's Markdown files without `references/sources.md`, in bytes, counted by me with `git show`.

## The trail

**1. A protocol that grew by clauses, August and September.** `explorations/protocol.md` began on 22 August with 6.0K (`505d3ba480`) and stood at 15.9K on 26 September (`bf291a22d2`), after 25 commits, nearly each of which added a rule for one occasion.

**2. The first rewriting, 27 September, and its loss.** `9e7d12c753` (03:18) cut the protocol to 7.1K, "as principles". A fresh Fable instance had drafted it and gave its own list of where each dropped rule went. Three hours later the coordinator told the curator that the oldest rule was gone (a brief points at the earlier research), and the curator asked "Why how?!?" (1bdb649e-5e70). The coordinator had checked the list and not the text (af4dc5e5-ad44). The brief had pushed toward cutting and had asked for no account of each rule (3051cf56-2d6c). An audit of old against new, rule by rule, found nine more (57847b28-ddb9), which went back as clauses (`0635b5b07e`). One reported loss was none.

**3. The remedy for that was talked about and not written.** The coordinator proposed a rule on line-by-line checks. The curator called it lawyerly (6f04d211-13e1), and then called its withdrawal a platitude: the rule "must sit somewhere between" (3fcdddec-8bc3). The middle wording, "what it removed is read, not only what it says it moved", was offered at 07:42 (2b00fdfb-0b5d) and was still an open question at 07:49 (809c650d-25e5). I find it in no version of the protocol that I searched, nor in the skills (`git log -S`). The protocol then grew again, to 11.6K by 10 October (`9e04a3ae19`).

**4. October: a loss that nobody saw for eleven weeks.** On 8 October the batch manual was written anew to a redesigned workflow (`ff4068cd4d`, 75.7K characters less). The old passage on a rung's briefing named "the `FACTS.md` entries and map rows and sections of its area". The new one names decisions, rows, sections, notes and code, and no facts. The commit message does not say so. It came out on 25 December, when the curator asked why the planner no longer got them (f8040664-4f1f). The coordinator: only facts on process and test tools were meant to go, the curator had got a link with the heading "Leaner briefings", and Fable had let it pass (075240c7-4ad9). Facts went back with `4cf165b7bc`. Later rewritings had copied the short form.

**5. October: two skills written anew with more care.** `fortress-repo` was restructured on 7 and 8 October (`ca492993f7`, `24af7743b6`) by a writer with a clean context, because the coordinator's own was full of the old register (b7397a30-8c6e). Cold reads followed (`9a9c30d954`). The coordinator skill was written from scratch on 13 October, from a list of kept rules, without sight of the old text (31696bc0-729e; `860e3c666a`, `7b434aae52`). A check against that list found six losses and nine changed meanings within half an hour, and they were mended (`f6bc1aa753`). The protocol became a pointer the same evening (`fe4dcc1e4e`). I know of no later complaint about a rule lost in that one.

**6. October to November: wording that turned an order round.** On 26 October the coordinator gave the clarity workflow a brief of its own that set aside "Keep the meaning", and the texts grew to 1.9 times their size (aef48de2-035f). On the November drafts the curator found that a rewriting did "the exact opposite of what I wanted" (4cc2dbb6-189f), and that another was "a total misreading": the cold reader had read a coordinator's rule as a worker would (9ef32d5e-ad53). There the curator read the exact words before they landed, and so the faults were caught before they did harm. The boot rule "Rewrite the boot note whole at every change" was meant for the form and read as a frequency: 16 commits in under two hours (48714952-1e49).

**7. Growth again.** All parts of the coordinator skill went from 41K (13 October) to 116K (24 December) before that night's batch of changes, those of `fortress-repo` from 149K to 262K.

**8. 22 and 23 December.** On 22 December sentences were cut from the coordinator skill to keep its length, and fifteen of the cuts were back four minutes later (`ba5d9ad23c`, `f834861ce8`). On 23 December the roles' texts left the batch script, first word for word with 1,011 briefs compared (`b85d964e26`), then written anew at about a quarter of the length (`e26f6a9bd4`). The worker kept a table of 790 old sentences. It still had six conditions wrong under "stays" or "changed"; 2,900 characters went back and 1,200 of them stayed (`bdae203f2c` and its NOTES.md, section 3). One loss passed all that. The duty to repair the open rows of an edited file had stood in the rungs' sections of each batch and in no role's text, so a comparison of the roles could not show it (`af119126ac`; I checked the script before and after). By a script, and judged by nobody, known gaps were named in 73 % of such changes while the batch records asked for it, and in 11 % since (0d5d0ad4-d472). It was found on 28 December, when the ledger's origins were traced in the curator's words (2a5d8ef7-bffb).

**9. 25 December: both skills as principles.** One night's workflow: purposes and facts taken out of the old text, a writer who did not see it, readers who held the draft against the old text, cold readers, mending (`rewrite-workflow.js`; `91fccf8516`). About 45 lost facts were caught before the landing (f74e6609-ef74). The curator had allowed the landing unread (5c26b273-57d3). `fortress-repo` grew. What got through:

- Eight rules. A writer put them back at 11:39 as extra clauses (`e3ddbf0aab`). The curator, who saw it "in passing", called that spaghetti code (f9ab9616-7180). They were sharpened or struck (`b4a64dc1b4`), set back (`88f6025187`), and set forward again once the curator had read the sharpened words (`78f22cf704`). Four of the eight stayed out, and the curator was told only that "the rest" was struck. That came to light on 31 December (9c3fad30-9822, 8a0d8f99-2430).
- "Every task needs `records.md`". Of the agents that used the ledger, 75 % opened that part before and 52 % after (47c64684-033d). The curator's question about a reviewer without the rules led to it (739a885a-bce2). It had been listed for return on 25 December and had not returned. `29551f0ec3` put it back with its reason.

**10. 29 to 31 December.** The curator: the rewriting was to remove spaghetti code and "not to strike essential parts of the way we work"; restore them as "motivation and process" (2c9c421a-c3f5). The coordinator reflected it back and waited two days for a confirmation. On 31 December a worker had found seven places where the texts said something else than the curator had; they were corrected (`c364843f11`). Of changes shown for review, 333 stood unread (9c3fad30-9822). The curator: "Settle it from my words", by sharpening the principle (2492abf6-17f6). It was done section by section and held against the curator's own orders (`4652d9800e`, `effca517b8`), with three cuts coming back (`2db9fdf896`). The skill's part on rewriting now says that a list of what was ordered comes before the writing.

**What held:** the kept list of 13 October; facts compared by script or word for word; the return of a lost rule once somebody had named it with its reason. **What came back:** growth by clauses after each rewriting; a loss at each large rewriting; approval from a summary (27 September, 8 October, 25 December).

**What one can know from this.**

1. Each large rewriting lost something in force, also those with a check. The checks got better at facts and sentences. What they missed stood outside the text compared, had been lost earlier, or was sorted as "covered".
2. The old text is therefore not enough to hold a new one against. The curator's orders found what it could not show (28 and 31 December).
3. Losses were seldom noticed by reading. They were noticed when the work went wrong or the curator asked for a cause: after hours, three days, or eleven weeks.
4. A lost rule put back as a clause starts the growth again. Put back as a sharper principle it was accepted.
5. Whether the last mends work is not known. Several name a test at the next batch (`Remedy-test:` lines), and I find no batch between 26 December and the end of the talk.

# The arc held against the trail

Written after the page above was saved. Where my page was wrong: the duty to name open rows did not go with the role files of 23 December. It had lived in the plans alone and fell out when batch 43's plan was trimmed (f54e276b-81d9). The arc has this right. And my sizes of both skills for 24 December in point 7 are those of that day's first hours; just before the rewriting they were 139K and 268K characters.

## 1. What the arc lacks

**1. The facts that left the workers' briefings on 8 October, for eleven weeks.** It is so, and it is the longest-lived loss of an order on this trail. The manual's list of what a briefing holds was written anew without the word facts (`ff4068cd4d`; the script in `e020159857`). The arc tells the same night only for the rule on whole suites.
   - *Counts:* 7 to 13 facts for each rung in batches 7 to 10, 1.8 in batch 11, mostly under 2 from then on. `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/10-where-the-briefings-lost-the-facts.md`; episode `12-25-question-walkthrough`; message 075240c7-4ad9.
   - *Why it matters here:* the cause is another one than in the arc's steps. Only facts on process and tools were to go, and the new list said less than its own reason. The curator had refused the same argument on 27 September (431f5a05-a92d). They were sent a link, under a heading that did not name the loss. Later rewritings copied the short list. The same commit also dropped the size limit for a new fact.
   - *What a writer would do differently:* tell the curator in the message itself what a new text no longer asks for, and hold a list against the reason given for shortening it.
   - *Could the workbench have told it?* Yes: `workbench.py d7e0f92c -C 2`, or the episode. The arc on `facts` has it too, so one line here with a pointer would do.

**2. The curator also refused to have the check dropped.** The arc says that they refused the line-by-line clause "as a single case made into a rule", and that a milder offer was never answered. Between the two stands 3fcdddec-8bc3: the coordinator's withdrawal was "a platitude", the rule "must sit somewhere between", and the coordinator should have pushed back. So the curator wanted a rule of middle width. Without this, a writer takes the September answer for a no to any such rule. Command: `workbench.py 2b00fdfb -B 2`. The episode `09-27-keeping-the-record` has it as well.

**3. The full old text was at hand on 25 December, and losses still got through.** The arc says only "Checkers brought back some 45 facts". They held the new text against the old one, share by share (`skill-principles/rewrite-workflow.js:143`). Yet three of the eight lost rules were outside the trial part, and so had passed these readers, as had the sentence "Every task needs `records.md`" (`skill-principles/evidence/router-2026-12-28/COUNT.md`). The readers were told that "a case that a principle covers is not lost" (line 145). The episode `12-24-skills-as-principles` adds that they worked with the same lists as the writer. A writer of instructions would then not rest on this check alone, and would give the checker no list of the writer's. Command: `workbench.py --brief` on a checker of that run, or the script.

**4. A writer's list of struck sentences worked on 31 December.** In the settling, the writer listed each struck sentence with what covers it now, and by that list three cuts came back (`2db9fdf896`; episode `12-29-skills-and-the-curators-words`, `method`). The arc has neither the list nor the three cuts. It matters because the arc files the list under "does not work". A list of what was struck, with what covers each sentence, did lead to losses being found. Who read it there, the episode does not say.

**5. What the check against the orders misses.** The arc says that a tool exists and "has no moment at which it runs". A reader would simply give it one. Its trial: a first reader found 5 of 8 known breaks, and a second, who was to cut false alarms, threw out 3 of the 5 (`question-walkthrough-2026-12-25/evidence/22-where-his-word-gets-lost.md`). Most alarms on today's texts were false (`kaizen-timeline-2026-12-31/evidence/lost-orders.md`, first answer). Of the run over past batches the arc does give the weakness. I found no message with the 5 of 8. What I searched was the night of 26 December.

**6. How often, and whether it gets rarer.** The arc has no count over the whole time. Two independent answers of 31 December give 13 rounds and about 20 times since 22 August. A study of 26 December counted the curator's messages that ask again for something said before: 4.5 in 100 in August, 7.4 in September, 9 to 10 since October (all in `lost-orders.md`). Both groupings are the answerers' own. It tells a writer that no remedy so far has made it rarer.

**7. That a rewriting does not keep a text short.** The protocol went from 15.9K to 7.1K and back to 11.6K in two weeks. The coordinator skill went from 139K to 128K characters on 25 December and stood at 145K on the 31st; `fortress-repo` grew in the rewriting itself, and from 292K to 299K since (my counts, `SKILL.md` and `references/` without `sources.md`). The arc shows growth only for the time before. Command: `workbench.py --trail PATH`, which counts one file at a time; for a whole skill the workbench has no command.

**8. A cold reader in the wrong role turned a rule round.** On 2 November a rule for the coordinator was read as a worker would read it, and the fix missed its point (9ef32d5e-ad53). Today's method names this case. The arc's judgement on cold reads does not, and a writer could drop the sentence as a detail.

## 2. Where the arc is wrong, or says more than its sources

1. **"The coordinator's skill still grew, by 45 percent in seven weeks."** The 45 percent are all three skills together, 266K to 386K characters from 2 November to 19 December (`explorations/reviews/process-map-2026-12-19.md`, "The skills' size and its growth"). The coordinator skill alone grew from 66K to 115K, which is 74 percent (my count).
2. **The head says that a reader with the full old text "finds such losses early", and `known` says "works".** See 1.3: on 25 December such readers let several through. "Finds most, and not all" is what the sources bear.
3. **The same point's `today`.** The quoted sentence on a Fable reader stands in `skill-rewrite.md`. But it holds only for a part that the curator had approved, and asks which text is better, not which conditions are lost. For all other texts the method says that the check is "not whether each line is still there". So the remedy that the arc calls working is, as a general step, in no instruction outside the orientation workflow. That is the most useful thing the arc could say here, and it says the opposite.
4. **"A list … does not work."** True of a list that only says where a rule went. It is too wide as it stands (1.4). The kept list of 13 October also did its job for the 40 rules on it.
5. **"A rule with its purpose leads a model better": "works".** The arc itself calls it a sign and no proof. Besides, the test was of one part, on sending workers, and not of "the coordinator's skill". On moments that a rule names, old and new were equal, 61 of 64 each, and no skill had 56. On the unnamed ones the old part was no better than no skill (`skill-principles/evidence/round-1.md`). The writer's sources held two of the unnamed moments. "Not shown" would be the honest state.

I found no other figure of the arc's contradicted in the sources that I opened. I did not recount the whole suites, the 49 workers or the 617 orders.

## 3. What stands today, and the curator's last word

| Remedy in the arc | Today | The curator's last word that I found |
|---|---|---|
| Another reader with the full old text | Only for approved parts, and as a comparison of quality (2.3); fixed in the orientation workflow | 27 September: not as a clause, and not dropped either (3fcdddec-8bc3) |
| Check against the orders; orders gathered first | Stands in `skill-rewrite.md`, "Writing a part or a skill anew". The tool has no fixed moment | 31 December: "Settle it from my words" (2492abf6-17f6) |
| Exact words with their occasion | Stands in "The method", step 1. It asks for the words and what went wrong, not for the message that they answered | 31 December: "there's my word already on file in many places" (0a925be4-9661) |
| A rule with its purpose, and no clauses | Stands in "What a skill holds" | 31 December: sharpen the principle, no if-else rules (2492abf6-17f6) |
| One home, the skill above the brief | Stands in `fortress-repo/SKILL.md`, "No brief stands above this skill" | 30 December: layered prompts, not "opaque overrides of my process" (7c689500-94b3) |
| Cold read for clearness | Stands, with "A flag is a question about the text" | none on skills after 25 December that I found |

All eight rules lost on 25 December have a place again since 31 December, four of them inside wider principles (`next-steps-2026-12-31/skills-settled.md`). The arc says so only for "five", and a reader of the step `lost-rules-put-back` alone would think that four are still missing. The curator has not reviewed these texts, and never confirmed the reading of their order of 29 December. They handed the matter over instead. I find no batch since 26 December.

## 4. What the arc has and no single report holds

- The line from the protocol of September to the role files of December as one story: the same fault with a list, four times.
- Words about one occasion that became standing rules, as a kind of loss of its own, which no comparison of two texts can show.
- That drafts from notes came back and drafts from the exact words were accepted sooner, over October, November and December together.
- That an order kept only in the plans dies with one trim, set beside an order that stood twice and drifted apart.
- That nothing follows a list of found losses to its end. I saw the same on the trail: the return of the `records.md` sentence was promised on 25 December and happened on the 28th.
