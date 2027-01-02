<!-- Replaced on 2 January 2027 by step-4-again.md beside it, which says what of this is out and why. -->
<!-- Step 4 of PLAN's "The way to the next batch", as a proposal for the curator on the morning of 1 January 2027: what the skills, the role files and the batch's script need before the next batch, by the three arcs on FACTS, on what reaches a worker, and on orders when their texts are written anew. First the message that can go to the curator; under it, for each thing, what is tried now, on which step or point of an arc it rests and what speaks against it, whether it failed before, what can go for it, what will show that it worked, its cost and who does it. Nothing of it is begun but one piece: the reading list of each change stands in the batch record again, by his word of 2 January (`418429058f`), and left the message. -->

# Step 4: what the next batch needs from the arcs

Prepared at 04:30 UTC on 1 January 2027 by a clone of the coordinator. The proposals are ours. His are the words that are quoted, and the ground of it: "Where prompts alone are not sufficient we must build harnesses (workflows, hooks)" (00:39 UTC, `83f5b8f4-6e93`). Costs are tokens written, and estimates.

## The message

> **What do we build before the next batch?**
>
> **What the three arcs say together**
> - Fifteen of our remedies were a rule in a text. None of them has held for good. Eight came back, four held in part, and for three nobody has looked yet.
> - In half of the eight, nobody had ignored the rule: it had fallen out when the text was written anew or copied, and nobody noticed at the time. In only two, the rule stood there and wasn't followed.
> - Workers do act by what they meet in their first reading. What we don't do is notice what a new text has lost.
>
> So I'd build the harness there: where a text is rewritten, and where a batch is launched.
>
> **What gets built**
> 1. **No rewritten text lands unchecked.** The script that starts the writer of a skill also starts two fresh readers. One holds the new text against the whole old one. The other holds it against your own orders, since the old text can't show what it had lost already. Each loss needs an answer before the text lands. One part of the workers' skill has been compared with its old text at 29 landings, and something was wrong 25 times.
> 2. **Before each launch, a script shows what the workers are told now and weren't told last time, and what is gone.** You get the few lines that matter together with my question for your go. Nobody has done this before a launch yet. In October it would have shown that the facts had fallen out.
> 3. **Each change names the rule that it builds** and where in the language that rule has to hold. Worker and skeptic both get this, and the skeptic starts from the rule.
> 4. **The plan's reviewer checks what each change rests on.** Three times, a wrong sentence in our record sent a batch in a direction that you didn't want.
> 5. **After the batch,** a script names the facts whose method no longer exists, and the review gives every remedy whose test is due an answer.
>
> **What doesn't happen:** no skill is written anew before this batch. You spoke of a final rewrite. But each large one so far has lost something, so I'd mend only the passages that these five things touch, and leave the rewrite until the arcs on the rest of our texts are there.
>
> **What changes for you:** if something that you ordered stays out of a rewritten text, I tell you so by name in the chat, and it isn't only on the page.
>
> **The cost:** about 2M tokens, or half a percent of your week.
>
> Shall I start with these five?

## The count, looked at step by step

`arc.py --steps` prints for the three arcs: 36 steps, 16 of them with the form "rule in a text": 9 came back, 4 in part, 3 nobody looked, none held. **It holds as printed.** But each label is one writer's judgement, and a step with two forms is counted under both.

- **Two of the 16 are one event:** `leaner-briefings` and `redesign-reviewed-in-the-curators-place` both tell the night of 8 October. So 15 remedies, 8 that came back.
- **Why the eight came back:**
  - The rule or order fell out of its text, four: the limit for a new fact (8 October), the protocol as six principles (27 September), the facts on the lists together with the ban on whole suites (8 October), the order on open gaps in the plans (23 December). Two of them fell in the same night.
  - It stood there and was not followed, two: what a brief only names is not opened, and the lighter briefs typed by hand.
  - It could not see the fault, one: the cold reader who has only the new text.
  - The trouble came from elsewhere, one: the great cut of October, while each batch brought new facts.
- **Of the 20 steps without a rule in a text** 4 held, 8 held in part, 6 came back, and for 2 nobody looked. So a harness is no guarantee. The four: permanent numbers with one tool that writes; the skill that every worker loads, which is a text too; the check against his orders, done once; and the question for a fact after each change, which held so well that it made FACTS grow.
- **The points at the arcs' ends say it more mildly.** Of 16 points on a rule in a text 7 work, 6 don't, and for 3 nobody looked. Of 7 on a step that runs by itself 5 work, and for 2 nobody looked. The rules that work stand where somebody meets them while acting: an entry given by its number, the skill that holds over the brief.

So it can be told him as above, and not as "sentences don't work".

## 1. A rewritten text is held against its old text and against his orders

- **Now:** a sentence in `skill-rewrite.md`, "Writing a part or a skill anew". It asks whether the draft's reader would do what he ordered, "and not whether each line is still there". The comparison with the old text is asked for only where he had approved the old part. As a fixed step it runs for one part alone, in the orientation workflow (`tools/orientation/preserve.md`).
- **Rests on** `another-reader-with-the-full-old-text` and `check-against-the-orders` (arc rewritten-texts) and the first proposal of `arcs/facts/reports/final.md`. The comparison found faults in 29 of 33 cases that could be named (`arcs/rewritten-texts/evidence/ends.md`, claim 1).
- **Here two arcs' points and today's text pull apart.** Our method of 31 December put the one question in place of the comparison. The comparison finds, and the question decides what comes back, so both are needed.
- **Tried before, and how it failed:** on 25 December with checkers who had been told that a case which a principle covers is not lost, and without the trial part in its final form: eight rules went. On 8 October only three of sixteen files were compared. A reminder fails: one came 116 times in six days, and the coordinator looked six times.
- **His words on it:** on 27 September he refused it as a clause, "the lawyerly approach" (`6f04d211-13e1`). On 29 December he ordered the thing: "Please check which processual parts were dropped during the principled rewrite. And restore them" (`2c9c421a-c3f5`). So it becomes a step of a script, and no clause. He also warned of "adding too much process to the process" (19 December); this step replaces two that we have.
- **What is built:** when its writer has ended, `skill-writer.sh` starts two fresh Opus readers on the files that the writer's commits changed: a skill, a role's file, the manual, a workflow's prompt.
  - The first has both full texts, and lists each condition, order, exception and path that is gone, or that says more than before.
  - The second has his marked orders on the subject (`marks.py --topic ... --who curator`), opens the scripts that the text speaks of, and asks of each rule who made it.
  - `skill-writer.sh land` merges the branch once each finding has its answer: back as it was, for a condition of a fact; covered by this sentence, which is quoted; or meant to go, and why. What he ordered and stays out is told him by name.
  - It holds back no commit and no push. Who rewrites a text by another road, as on 8 October, is caught by point 2.
- **What can go:** the last three sentences of "Writing a part or a skill anew", from "Before the cold read, a worker asks", for one that names the command.
- **What shows that it worked:** before its first use, a trial on `delegating.md` of 25 December (`8ba00e9c91` against `91fccf8516`), where six lost rules are known. The reader is not told how many, and has to name them. Then this step's own texts go through it. After the batch, the review finds no order that fell out.
- **Cost and who:** 0.5M with the trial and its use here. An Opus worker builds it; the skill writer changes the sentence. First of all, since the rest of this step writes texts.

## 2. What the workers are told is compared before the launch

- **Now:** nothing. The message for item 703 (`two-asks.md`) promises him the sentences that newly forbid something, and no script finds them.
- **Rests on** `compare-orders-before-a-launch` and `a-comparison-before-the-launch`, both "nobody has tried", in two arcs. Against it: the filter with general words shows one of four known losses, and the full difference holds some 75 sentences.
- **Tried before:** on 58 past runs, after the fact (`prompt-layers-2026-12-30/evidence/told-diff.py`).
- **What is built:** one command that takes what each role will really get (`workflow-scenarios.js --dump` writes it out, with the role files and what the reading list prints) and what the last batch's agents got (their first messages lie in the transcripts).
  - It counts for each change the facts, decisions, gaps and sections on its list, beside the last batch's.
  - A fresh Opus reader gets the whole difference, and not the filter's list. It names what an agent would now do in another way, and whose word is behind it.
  - Ten lines at most go into the message that asks for his go.
- **Against the final report on FACTS:** it wants the script to refuse a change without a fact unless the planner gives a reason. I would only count and show. The same arc tells why: when each change was asked for a fact, 288 of 288 pieces of work handed one in. A list that must hold a fact will hold one.
- **What can go:** nothing today. The manual's list of the kinds that a briefing holds and the one in `planner.md` become one, in `planner.md`, since a list that stood in two places lost the facts on 8 October.
- **What shows that it worked:** before its first use, it finds the two known cases, the facts on 8 October and the order on open gaps at batch 43, without knowing them. After the batch, the review asks whether a worker lacked something that the batch before had been given.
- **Cost and who:** 0.4M, an Opus worker; then some 0.1M for each launch.

## 3. What reaches the planner, the worker and the skeptic

**The planner.**
- **Now:** `planner.md` begins with the reading of the record. No batch has been planned by it (`the-planners-reading`, nobody looked). The brief beside it is typed by hand, and nobody but the worker sees it.
- **Proposal:** the typed part shrinks to four entries that `planner.md` names: the target, the review of the code, the probes' reports, the last review. Nothing else is typed.
- **Shown by:** the facts for each change, from the count of point 2, beside the 1.7 of batch 46.

**The reading list. Done** on 2 January 2027 at his word, "Bring back all six rules" (`30a17ecb-775d`; `418429058f`): the batch record has under each rung the list with its reasons, by `batch-roles/planner.md`. Before, in batches 27 to 42, it had stood there (`the-open-gaps-of-a-file`), and since batch 43 only in `plan-N/manifest/listsN.py`.
- **Left of it:** the program that writes the script's block takes the list from the record and from nowhere else, so it cannot fall out of the record without the batch losing it. That program and its check are written anew for each batch today (`gen46.py`, `check46.js`) and become one for all. `listsN.py` goes.

**The worker.**
- **Known gaps in the files it edits:** item 727, which waits for him and has its own message (`two-asks.md`, 1). If he takes its first option, the script asks for an answer to each gap. The rule was lost twice as a sentence (`a-rule-that-lives-in-plans`).
- **Copies of the skill in the prompts:** of the 30 paragraphs that repeat it, those go that speak of a rule which this step changes, such as "No whole suite, and not the 52 demos" in `rung-new.md` and its like in `skeptic.md`. A copy keeps the old rule alive (`one-home-and-the-skill-first`, shown for six skeptics). The others stay until later; the batch loses only tokens by them.

**The skeptic.**
- **Now:** it gets the same section as the worker, so a case that the planner did not think of is named to neither (`what-only-the-skeptic-is-to-know`, nobody has tried). The manual says that where to look for faults is told "to the skeptic alone", and the script has no place for it.
- **Proposal:** a required field of each change: the rule that it builds, the passage of the specification, and where in the language the rule has to hold. Both read it, as he pictures it: "These three share the same brief for the rung, right?" (`8d8d4521-1c49`). `skeptic.md` begins its attack at the rule, before it looks at the worker's cases. The manual's sentence goes.
- **Against it:** two of eleven changes had such a list, and seven faults still got through. So the field names the rule, and not only the places.
- **Shown by:** in the review, the skeptics' finds at a place that the section did not name.

**Cost and who:** 0.4M, an Opus worker for the script and its check, the skill writer for the sentences. Item 727 comes on top if he takes its first option, some 0.2M to build.

## 4. What a change rests on is checked when the plan is reviewed

- **Now:** planner, reviewer, worker and skeptic compare with the record, and the record was wrong three times in six weeks (`a-premise-checked-downstream`, does not work). `records.md` covers one of the three cases since 28 December.
- **Proposal:** Fable's review of the plan is his standing order, and its brief is typed each time. It gets a file, `batch-roles/plan-review.md`. For each change, the file has it hold two things against their source: the decision on which the change rests, against his own message, and a gap that it closes, against what the team meant.
- **Against it:** Fable let the loss of 8 October pass. So this file asks for these two things and gives it the messages, and the comparison of point 2 does not rest on it.
- **Shown by:** the review after the batch finds no change that had to be taken back because its ground was wrong.
- **Cost and who:** 0.1M, the skill writer.

## 5. After the batch

- **Facts whose method is gone.** `record.md`, step 7, asks for the method's name in place of a line number, and nobody notices a renamed method. On the probes' joined branch 30 facts named something that is gone, and the probes' own notes missed six of them (`arcs/facts/reports/final.md`). Step 7 runs `tools/names-gone.py`, which exists and which no step runs.
- **Line numbers.** 54 facts hold one today (counted again). The rule in a text failed: 2 on 4 December, 108 three weeks later (`a-tool-that-refuses-line-numbers`, nobody has tried). `record.py check` refuses one in an entry that is new or changed.
- **What came in.** The record's writer is asked for each fact whether anybody needs it, and returns nothing on it. One field of its result says what came in, what was refused and what left. It only counts.
- **Our own remedies.** 22 of the 54 subjects that the blind reader found end with a remedy that nobody has seen at work, and some 20 commits since 26 December name a test that is due at or after the next batch. The review after the batch gets a file, `batch-roles/after-the-batch.md`, whose first step prints these tests, each to be answered.
- **What can go:** in `batch.md`, the whole list under "What the post-batch review is asked", which says of itself that it stands there as long as no file holds it; the manual's pointer to F-415, a fact that is gone.
- **Shown by:** after the landing, `names-gone.py` and the count of line numbers give zero, and each due test has its answer.
- **Cost and who:** 0.3M, an Opus worker and the skill writer.

## In which order, and what it costs

Point 1 first, with its trial. Then 2 to 5 side by side on a branch, which goes through point 1 before it lands. All before the planner starts, and nothing of it while a batch runs. With the cold reads and the mending some 2M, or 0.6 points of his week; the like job of 31 December wrote 1.7M.

Before it lands he hears how a changed role file is handled (`two-asks.md`, 2). Item 727 comes before the planning.

## Left out, since the batch loses nothing by it

- **Any count of what facts do for the work.** The final report on FACTS asked for it in its opening and, under its third proposal, as the facts that the work named, until both were taken out of it. The coordinator took it out after the curator's objection of 1 January, 08:15 UTC (`30769b94-8a8e`), and it comes into no brief, no role's file and no review. What points 2 and 5 count is something else: what stands on a list, so that a loss shows, and what comes into the file.
- **A new writing of either skill.** He called it "the final skill rewrite before next climb batch" (22:11 UTC on 31 December, `fa828525-8142`), and in the afternoon "mended in principled way" (`587f9612-8335`). Each large rewriting in the arc lost rules, some found before it landed and some long after: 27 September, 8 and 13 October, 23 and 25 December. No agent of a batch reads the coordinator's skill, and the arcs on most of its texts are not made yet.
- **The three questions that the report on FACTS leaves to him** (`HELD.md`): which start is the rule, when a full pass over FACTS runs, who decides that a fact has ended. The batch runs on what holds today.
- **A hook against his last chat message in front of a brief.** It came back in four batches of December, and none of the 62 agents did anything because of it that one can see.
- **The trial of a short brief beside a long one.** Four changes show only a large difference, and most of this batch comes as finished patches.
- **The prompts of the other workflows in files.** His order, and no part of a batch.

## What I am least sure of

- Whether the second reader of point 1 finds lost orders again. It was done once, by strong readers, and a tool with small readers named five of eight.
- Whether the difference before this launch can be read at all, since this step changes so many sentences itself. Then the count for each change is what is left of it.
- The costs of points 2 and 3. Nothing like them has been built.
