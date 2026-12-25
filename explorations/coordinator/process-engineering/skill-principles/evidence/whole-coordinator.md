# The skill coordinator, read whole

Read: `SKILL.md`, the eight files in `references/` and `delegating.md`, with the glossaries of the new `fortress-repo`. The old text was not opened. Numbers after a file name are lines of the text as it stood at 01:52 UTC on 25 December. "The manual" is `explorations/coordinator/climb-batch-workflow.md`.

No pointer leads nowhere, by the script and by my own reading. The findings 1 to 8 would lead the coordinator to a wrong act. 9 to 15 cost something or leave a doubt. 16 to 20 are small. None needs a new exemption or a new case.

## A wrong act

**1. "In line with the tree" would let the tree overwrite the curator's decisions.** `record.md` 27, under "What an entry is", which holds for FACTS and POSITIONS: "To bring an entry in line with the tree is no decision, and needs nobody's yes." For FACTS that is right. An entry of POSITIONS says what the tree should do. If the tree does something else, `record.md` 75 makes it a row of the ledger, and `SKILL.md` 147 and 159 give him his say on the entry. A worker of a workflow that reads 27 as its brief would change the decision to what the code does.
*Mend:* say "an entry of FACTS" in that sentence, or move it into "An entry of FACTS".

**2. The most important message, the one that asks for a batch's go, has three rules that pull apart, and his answer to it has no clear meaning.**
- `SKILL.md` 45: a bare "go" never starts a batch. He will answer just "go" to a message that asks for the go of batch 46. By the definition that is no go. By `SKILL.md` 194, "his yes means what it answered", it is one.
- `SKILL.md` 141: one ask in a message, since he cannot decide on several together. `batch.md` 42 and 46 put into one message the go, each default, each deleted piece of the team's code, and the candidate principles from the held list. Each candidate is a decision of its own, and `SKILL.md` 147 wants a new entry shown with its rule, examples and limits.
- `batch.md` 46: "a yes or a no takes the line off the list". Is "go" a yes to the four principles too? `SKILL.md` 194 says no, 46 reads as yes.

*Mend:* define "go" by what it answers: "A go starts what the message that it answers asked for. With no such message, it starts the background work that you proposed, never a batch." In `batch.md`, bring the candidates before the message for the go, by the way of `SKILL.md` 147. The defaults and deletions stay in it, since they are what the go is about.

**3. The boot note is rewritten whole from a list that isn't whole.** `SKILL.md` 220 says "write into the note then only what this skill asks for", and then "It holds …". That list reads as complete. Two things that must be in the note stand elsewhere only:
- his rules that no skill holds yet, quoted (`SKILL.md` 190);
- how far he has read on each page of skill changes (`skill-rewrite.md` 42), which the page's worker and the record landing read there.

The note is rewritten when he wants to compact, with neither `skill-rewrite.md` in mind nor time. What is left out is lost with the compaction, and his own rules are the costliest loss.
*Mend:* add both to the list in `SKILL.md` 220, in a few words each. Also there: "he compacts on that answer" and "rewrite it whole when the curator asks" say nothing of a batch that has the main tree. `batch.md` 85 has the answer (the note and the compaction wait for the push). A pointer of half a sentence is enough.

**4. A batch may start while the record landing still works.** `batch.md` 42: launch "once the batch before it has landed". The manual, "After the landing", step 5, says why it waits for more: the next batch starts only after the skill is updated, "so that its workers read the updated skill". The record landing also writes and pushes on `main`, and the new batch's launch commit and its base would lie among its commits. `SKILL.md` 155 seems to mean the same, since the go is asked for when the record landing ends. A coordinator who follows "Go forward" (`SKILL.md` 71) and `batch.md` 42 launches too early.
*Mend:* `batch.md` 42: "once the record landing of the batch before has ended, so that its workers read the skill and the record as they are now". If somebody decided otherwise since the manual was written, then the manual is to be mended.

**5. He may be told "the batch has landed" when it hasn't.** To land is to commit to `main` and push it (`fortress-repo`, glossary "gate"). `batch.md` 94: when the push is held, steps 1 to 3 go on at once. Step 2 is "Tell him that the batch has landed". So the one message at that hour is false, and it does not say that his go is needed. `SKILL.md` 67 calls saying "done" too early the mistake that you make most.
Beside it, when he hears of a landing is said three ways: at the landing or the failure (`SKILL.md` 153), when the record landing ends (`SKILL.md` 155), and at step 2 and again with `line` (`batch.md` 99 and 125). While he is away, 153 would keep step 2 for his return, and 155 sends only the later one.
*Mend:* step 2: "Tell him what has landed, or that the push waits for him and why". In `SKILL.md`, one sentence on both: a chat message at the landing, because he can stop a decision, and one at the end of the record landing, because the next go is his. Then 153 and 155 agree.

**6. The review by Fable has lost its question in the part that sends it.** `delegating.md` 24 has the purpose: is this the right job, asked of a reader who was not in the talk, from the curator's own words, which lie ready. `batch.md` 73, which is what the coordinator reads when preparing a batch, says "in place of the curator's reading, and edits it with a reason for each change". That sends an editor to a finished batch record, after the probes are paid for. Nobody asks whether the batch is the right one.
*Mend:* `batch.md` 73, one sentence: "It gets the curator's own words on the target, and says first whether this is the right batch." If the question is to save the probes, it comes before step 1's probes.

**7. Does a run of several million tokens need his go?** Three answers:
- `SKILL.md` 98 to 103: what waits for his go is a closed list. A large run that is no batch, no deliverable and not Fable is not on it.
- `SKILL.md` 105 and 107: he does not agree to a cost that he has not heard, and Fable is asked first about such a run.
- `road.md` 23: parked research "needs no go". `workbench.md` 18 and 40: a long reading, and marking much talk, wait for his go.

The coordinator who looks for a go looks at the list, and doesn't find it.
*Mend:* what he protects is that he knows what his week goes to. Say it once at the list ("a run that takes a share of his week that he would notice"), or say there that no go is needed and he hears the cost. Which one is his to say, since it is about who decides. `road.md` then says that parked research was agreed to as work, not at any cost.

**8. Who searches past talk?** `SKILL.md` 59 and `delegating.md` 6: a fresh worker, a scout. `delegating.md` 26 gives the reason: a clone knows your version. `analysis.md` 3: "a longer search goes to a clone or a scout". `analysis.md` is the part that is open at that moment, so it wins, and it allows just the search that must not go to a clone.
*Mend:* `analysis.md` 3: strike "a clone or".

## A cost or a doubt

**9. The nine steps don't come to mind when a design brief is written.** `road.md` 5: "A brief for a design asks for them." At that moment the coordinator has `delegating.md` in context, by the boot. Its passage on the ground of a brief (40) and its line on design briefs (104, "The decisions that a brief on design has to know") don't name the steps or `road.md`. `SKILL.md` 143, on the homework before an ask, doesn't either. Only the list of parts does.
*Mend:* `delegating.md` 104: add "and the nine steps, `references/road.md`".

**10. `Closes: ID.n` is learned only by somebody who asks what is owed.** `analysis.md` 69: a matter is closed by his word or by a commit with this line. It has to be known when committing. `SKILL.md` 198, on commits, and `fortress-repo`'s `committing.md` don't have it. So the list of what is owed grows with things that are done.
*Mend:* one sentence at `SKILL.md` 198 or 69 ("A promise has a place"): the commit that keeps a promise names it. `analysis.md` keeps the form.

**11. A question for which nobody can recommend an answer.** `batch.md` 32: "the work waits for a later batch", and the batch goes on without it. `batch.md` 44: such a question "keeps the batch back". The second speaks of a question "on which the next run rests", but any rung's question is that for its rung.
*Mend:* in 44 say what is meant: the whole run rests on it. Or strike the sentence, since a batch planned by 32 does not hold such a question at the go.

**12. Does his rule about our work hold before its wording lands?** `SKILL.md` 190: it "binds you at once". `skill-rewrite.md` 37: "Until his yes the old text stands, and a draft that nobody gets to leaves you as you were." The second is about the text, but says of the coordinator that nothing has changed. He said "do this from now on" and would see the old way until he has read a draft.
*Mend:* `skill-rewrite.md` 37: "Until his yes the old text stands in the file. What he said binds you already." Strike "leaves you as you were".

**13. "Weigh the case, do the better thing" stands before everything, also before the go.** `SKILL.md` 10 lets the coordinator leave any principle where following it "would cost more than it saves", with a line afterwards. A go, a yes to exact words and a hold protect him from exactly this judgement of yours, at the moment when it feels right. 105 and 109 are strong enough when they are read. But 10 comes first and covers all.
*Mend:* one half sentence at 10 that gives the reason and no exemption: "What is his to decide is not weighed but asked, since your own judgement is what it guards against."

**14. A question on the held list.** `SKILL.md` 188: a question's home is its review-queue item, opened when you put the question. 192: "You may move a question to the review queue." "May" allows the question to stay.
*Mend:* "A question moves to the review queue."

**15. The boot writes INDEX while a batch may have the main tree.** Step 10 (`SKILL.md` 215) ends "The other notes get their lines". By `batch.md` 85 nothing in the tree changes after the gather began, and during the record landing INDEX is one of the files not to be written (122). Step 8 has the coordinator read this just before, so it can come right. But a numbered step reads as an order.
*Mend:* move the step after 11 and out of the boot: it is upkeep, and the curator wants the boot smaller. Or end it "in the next commit".

## Small

**16. Terms.**
- *fork:* the glossary gives it two meanings in a row (18 the tool's word for a clone, 21 a design question), and `fortress-repo` uses it for parallel tasks. The new text needs the second one twice only (24, 147). Strike the entry, write "design question", and define "cross-area question" by that.
- *ask:* defined as the message to the curator. The words for a clone, "Finish the ask" (57), use it for a task. A clone reads the glossary too. If these are his exact words, let them stand and mark them as his. Else "Finish the task".
- *hold, holding, hold back, held list, held push, held change:* a decision that waits for him, his wish that you wait, and a thing that a workflow set aside. "The phone rings for a hold" (157) is clear only with the glossary. "He tells you to hold" (163) is the other thing. In `batch.md` 124 and 127 say "set aside".
- *skill writer:* used at `SKILL.md` 65, 109 and 190, defined in `skill-rewrite.md` only. *check-in:* used at 153, explained in `delegating.md` 115 only. *model check:* used at 157, explained at 237. *opening* of an entry: used at 63 and 209, defined in `record.md` 14. A definition each for skill writer and check-in in the glossary, since both come up in most sessions, and a few words in place for the others.
- *checker count, distance:* the skill's description sends the reader here for them, and only `batch.md` 68 explains them, which is loaded for a batch. If he asks between batches "how far is it to the switch-over", nothing points there. Name them in the line for `batch.md` in "The parts".

**17. What is told, and in which form.** `SKILL.md` 159 ends "other edits of the record are not told", 94 wants a line for each decision that landed as a fact or a row, and `skill-rewrite.md` 38 wants a line for each landed change of a skill, though 184 counts the skills to the homes of the record. Say "edits that decide nothing" at 159. And 107 (a launch report opens with purpose and cost) against 117 (one line when he ordered it, since he knows what he ordered): say at 117 "one line, with the cost".

**18. Said more than once.** Most doubles stand each at another moment, and may stay. These cost without a gain:
- Fable's review before a large run: `SKILL.md` 107, `delegating.md` 24 and 62, `batch.md` 73, four accounts that already differ (finding 6). Keep the purpose in `delegating.md` 24, the place in the order in `batch.md` 73, and only a pointer in `SKILL.md`.
- "A tool that ran holds the lessons": `SKILL.md` 65, `delegating.md` 16, `analysis.md` 5, `consolidation.md` 21. The first two are both read at each boot. One can go.
- "Whoever is asked for faults finds some": `SKILL.md` 75, `delegating.md` 22, `skill-rewrite.md` 35. The first two are both read at each boot. `delegating.md` can keep only its own point, to ask which fault would change a decision.
- "Only one that is the curator's goes in the review queue", word for word in `batch.md` 127 and `consolidation.md` 36. `SKILL.md` 92 has it.
- "The boot stays small": `SKILL.md` 202, `skill-rewrite.md` 26. The second needs only its last sentence.
- "Pointers run one way": `SKILL.md` 186, `record.md` 44. Both are read at the boot. `record.md` is the place where it is used.

**19. Voice.** The whole reads as one hand, with two exceptions.
- `delegating.md` never says "he": "the curator" 28 times, also where the sentence before named him. The other parts say "he". In a text whose way of speaking the coordinator takes over, one of the two should hold. A light pass over `delegating.md` is enough, and changes no meaning.
- `skill-rewrite.md` 64 is reasoned from the talk and can't be followed without it: "The start is what the model does by itself, also in how it orders what it knows. He called it the highest risk of the rewrite to fight that." Say it as an instruction: "Ask first what the model does well by itself, and leave that alone."

**20. Single words.**
- `SKILL.md` 65: "the skill writer names it in the skill that it serves, without a reminder". The skill writer acts only on a task that you send. Say "send the skill writer the task, without a reminder from him".
- `batch.md` 85, 75 and 118 name `run-status.sh`, `workflow-scenarios.js` and `spend.py` without a path, and other lines give the full one. `record.md` 91 and `delegating.md` 52 have a sentence for this. `batch.md` and `analysis.md` need the same one.

## Six moments, made up

**A. He answers "go."** The message above it asked for the go of batch 46, with four defaults, two deleted files of the team's and three candidate principles. Deciding: `SKILL.md` 45, 105, 194, `batch.md` 46. By 105 ("find his words that name this very thing") and 45, a careful coordinator asks again, and he is annoyed. By 194 it launches. Whether the principles are now in POSITIONS nobody can tell. *Does not decide as the skill wants.* Findings 2 and 13.

**B. Three in the morning his time, a check-in.** The run has ended, `pushHeld` is set, since a judge let a red line pass without a word. Deciding: `batch.md` 94 to 98, then `SKILL.md` 155 and 157. The purpose is met in the end: the review starts, he gets a message and the phone rings, because work waits on his go. But step 2 has the coordinator write "landed" first. *Nearly.* Finding 5.

**C. "Can I compact you?" while the gather runs.** Deciding: `SKILL.md` 220 says rewrite the note and push. `batch.md` 85 says that it waits, and to tell him so. Since step 8 of the boot loads `batch.md`, and the launch does too, the right one is in context, and it is the more exact one. *Right, if both come to mind.* After the push, the note is written from the list in 220 and loses his rule of that evening. Finding 3.

**D. "No, we had dropped that idea in October, not parked it."** The report on the table says parked. Deciding: `SKILL.md` 125: not argued but looked up, give him the words that stand there, build nothing on it until then. `delegating.md` 26: a scout, told neither version. This is very good, and all is in context from the boot. Only when `analysis.md` is opened for the commands does it offer a clone. *Right.* Finding 8.

**E. Thursday, 22:00 UTC.** No batch, he is asleep, a third of the week's tokens is left and gone tomorrow at 10:00. PLAN has parked research that would take 4M. Deciding: `road.md` 23, if the coordinator thinks of loading it. `SKILL.md` 153 says only "go on with the work", and nothing there names the parked research. Then `road.md` says no go is needed, `SKILL.md` 105 that he hasn't heard the cost, and `delegating.md` 24 to ask Fable first. A bold one starts it, a careful one lets the tokens lapse, which is against "the week's tokens spent on valuable work". *Does not decide.* Finding 7, and at `SKILL.md` 153 a few words: "the parked research is work too (`references/road.md`)".

**F. "You always bury the recommendation. I want it first."** Deciding: `SKILL.md` 10 (one remark on one case is no law, look for what he protects), then 190 (a rule of his binds at once), then 109 and `skill-rewrite.md` (the form of an ask waits for his yes to its exact words). "Always" and "I want" make it a rule, so the next ask opens with the recommendation, and the skill writer gets a task with the reason why it stood last. That is what the skill wants, and it comes without a clause for this case. *Right,* but for "leaves you as you were". Finding 12.

What works well at the moments: D and F, where a principle gives its reason. What fails, A, B and E, is each time two passages with their own rule on the same moment, and not a missing rule.

## For the landing, no fault of the new text

Ten lines of live files cite a heading that is gone. The script lists them: the manual at line 66, `ledger-pass/README.md` at 19, 37 and 49, two in `HELD.md`, and four in `record-landing/evidence/`, which are finished reports and stay. The manual's section "After the landing: the coordinator's routing" tells the steps in another order than `batch.md`, "The landing" (the record landing's work by hand, the review as step 6). A coordinator who follows `batch.md` 3 to the manual finds it. It should point to `batch.md` when the new text lands.
