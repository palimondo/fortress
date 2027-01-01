# The effort of the coordinator's session and its workers, 17 to 18 December 2026

## The days, before I opened the account

**What brought it up.** In the night of 17 December the week's quota was nearly spent. At 08:20 UTC the coordinator launched the type-alias probe "on Opus, at high effort rather than the highest, to save quota" (`3803b213-696f`). The curator had asked for the probe and named the six points left (`93fef1f7-5da6`), but had not asked for a lower effort. They did not react to it at that time. At 09:59 they asked: "When did this coordinator session go to high effort instead of xhigh?" (`55002e6d-ff02`).

**What was found.** The coordinator read the effort that the transcript records for each turn (`dce6a22b-b8b7`). Every turn from 6 December ran at `xhigh` until 23:44 UTC on 12 December. Then the curator typed `/model claude-fable-5`, right after a compaction, and from the next turn on the session ran at `high`, through every later change of model. Nobody had noticed for four and a half days. The coordinator inferred that the change of model had reset the effort, and said that this was an inference.

**The curator's word, and how it was misread.** At 10:01 they switched back: `xhigh` "is my default of Opus 5.5 as coordinator and workers" (`6d692ebd-a4c4`). The coordinator took that for a new rule. It put a line on the held list for the skill writer, and a step into climb batch 42's launch list: write `xhigh` into the scripts for every Opus agent (`cfe0f1e1-979c`, commit `e282d48a28`). The curator: "Not needed. This is not a change, it is the standing practice and shoudl already be the case. Isn't it?" (`3d21f59f-cc60`). The coordinator took the held line back, and made step 16 a check that the session runs at `xhigh` before the launch, since workers without an effort of their own inherit it (`ba2e6546-f1f3`, commit `1f136335f2`).

**The extent.** In the same message it counted the workers. Up to 12 December, 163 workflow agents and 101 Opus workers had run at `xhigh`. After the fall it counted 30 at `medium` (13 to 15 December) and 19 at `high` (16 and 17 December). It said that these had inherited a lower level because their launches named none, and that one of them, the alias probe, was its own choice. All had finished, nothing showed a wrong result, and nothing was run again.

I compared the launches of all 105 general Opus workers from the fall to the question with what they ran at, and the explanation holds only in part:
- All 51 workers whose launch named `xhigh` ran at `xhigh`, whatever the session stood at.
- 35 launches from the Fable 5 session named no effort. These workers ran at `medium`, although the session stood at `high`. So they did not inherit the session's level.
- 6 launches from the Opus session named none and ran at `high`, the session's level.
- 13 launches named `high`. So the coordinator had lowered the effort itself 13 times, not once: among them the checks of the collision findings and the skeptics who landed fixes. The curator was told of one.

**The cause.** At 10:05 the curator gave another cause: the server with the wrong Claude Code version, which the present machine no longer has (`6b47363e-08c5`). The coordinator called that likelier than its own guess, but said that the transcript cannot confirm it: the version field read 2.1.346 on both sides of the fall (`ddf6b659-a6b5`). Step 16 now gives the curator's reading and this fact beside it (commit `dd8b529769`). The cause stayed open.

**What came of it.**
- From then on Opus workers were launched at `xhigh`, and the coordinator said so (`5426b3c3-4491`). On 18 December at 02:21 the curator asked again whether the design was written at extra high effort, "I hope so" (`441ea8c1-a3b1`). It was, set at the launch (`c6ac842c-4170`).
- The week review of 18 December found that the practice stood in no skill: the skill named `xhigh` only for writers of long reports, and the promise to check after a change of model had no place (finding 8 in `explorations/coordinator/process-engineering/week-review-2026-12-18/w5.md`, commit `ab81d5f326`). It read "Not needed" as an answer to the word "new", not as a wish to leave it unwritten, and marked this as its own reading. The skill then got the rule: every Opus worker at `xhigh`, the session's effort is the curator's to set, check it before a launch and after a change of model, tell them if it is lower (commits `3c2718950e`, `4d309329e0`).
- Before run 1 of batch 42 the coordinator checked: the session ran at `xhigh` (`06ed548d-418e`, 14:14 on 18 December). The run started at 14:21, and its Opus agents for the rungs ran at `xhigh`.

**Before and after these days.** On 8 December the curator had already objected when a message said that a planner ran at "high": "Why did you lower the effort? That's wrong" (`79e01412-999f`). It was a slip of the word; the planner ran at `xhigh`. So their wish was known nine days before the alias probe. On 24 December they themselves thought of Opus at a lower effort "depending on the job" (`9b67a38f-1e86`) and asked for the proper model and effort for each job (`c8c7139d-b367`). The skill of today says so: choose the effort for the job and name it in the launch; the curator may have lowered the session, and hears before a go that this lowers a whole run. So "always `xhigh`" is the rule of these days and no longer the rule of today. What lasts is: name the effort in each launch, don't lower it on your own to save quota, and look at the recorded level before a big run.

## The account held against the days

I checked the account's numbers and claims against the transcripts, the commits and the scripts. The course of the talk is right and in the right order. Its count of 54 workers (35 at `medium`, 19 at `high`, 13 of these lowered by the coordinator itself) agrees with my own count.

**What falls short, the weightiest first**

1. **The rule in `outcome` no longer holds, and the account does not say so.** It says: "Since 18 December the coordinator's skill says: every Opus worker runs at `xhigh`." That sentence is in the present tense. On 24 December the curator thought of Opus at a lower effort "depending on the job" (`9b67a38f-1e86`) and asked for the proper model and effort for each job (`c8c7139d-b367`). Since the rewriting of 25 December (commit `91fccf8516`) the skill says: choose the effort for the job and name it in the launch. Somebody who reads the account months later would take `xhigh` for the standing order, and would send every worker at the highest level against the curator's later word. The account should put the rule in the past ("on 18 December the skill got the rule") and add one sentence on what replaced it.
2. **The gap with the headless sessions is wider than the account tells.** It names only the skill writer, and only on 18 December. The headless Opus sessions that write the record after a batch also ran at `medium`, for example in `landing-42` on 19 December. So did all 25 headless Opus sessions that I found from 10 to 12 December, before the fall, while the coordinator's session stood at `xhigh`. So these writers had been below the "standing practice" all along, and the fall of 12 December has nothing to do with it. The coordinator's answer that the workers ran at `xhigh` up to 12 December leaves them out, and the account does not correct that.
3. **The place for the remedy is not quite right.** The account says that `skill-writer.sh` names no effort. In effect this is so, but the script passes on `WRITER_EFFORT` from `explorations/coordinator/tools/tiers.sh`, and this was empty. The writer script of the record (`record-clarity/writer-stream.sh`) takes the same variable. Somebody who wants to mend it has to know the variable, not the one script.
4. **The lesson stands in the last words of a middle paragraph of `open`:** "Only an effort that is named in the launch is sure." It is the most useful sentence of the account for the next worker, and it is no open question. It belongs in `outcome`, or already in `episode`. The `episode` line now names only the fall of the session and the missing rule, and not that the coordinator itself had lowered 13 workers.
5. **The curator's second question is missing.** On 18 December at 02:21 they asked whether a design was being written at extra high effort: "I hope so" (`441ea8c1-a3b1`). It was, and the effort had been set at the launch (`c6ac842c-4170`). This shows that the practice mattered to them in the daily work, and that it was now kept by naming it. One sentence would do. The like objection of 8 December (`79e01412-999f`) lies outside the days, but it shows that the wish was known before the probe was lowered "to save quota".

**What could go.** The passage on 49 against 54 workers and the folders of three sessions is correct: I found 49 of the transcripts in one folder, and three and two in two others. It is about the way of counting, though, and changes nothing about effort. One sentence is enough.

**What it has better than my page**
- It explains what the effort is, so that a newcomer can follow.
- It tells of the wrong version number on 15 December, which makes the curator's reading of the cause understandable. I had left this out.
- It found that the skill writer ran at `medium` on the day on which it wrote the rule. I had the numbers before me and did not remark on it.
- It says that the inheritance stated in the skill is contradicted by the 35 workers at `medium`. This is still of use: the skill of today again says "A worker that gets none runs at your session's effort".
- It says plainly that nobody examined whether the work was worse.

## The three answers

**Would somebody who was there find the days again?** Yes. The question, the finding, the "not needed", the other cause and the check before the launch are all there, each with the right speaker. They would also learn what was not said then: that 13 workers had been lowered by the coordinator itself.

**What would somebody with the like work do differently?** They would name the effort in each launch and not trust the inheritance, look at the recorded level after a change of model, and not lower the effort unasked to save quota. They would also do one wrong thing: take `xhigh` for every Opus worker as the rule that holds now.

**Grade: 4.** The facts are sound, and deeper than what was said in the talk. Two repairs are needed: the rule of 18 December marked as replaced, and the headless writers told in full.

**What in its build brought the faults about.** The account ends with its days, and `outcome` is written as a state that lasts ("Since 18 December ... says"). Nothing in the form asks whether the outcome still holds when the account is written. And the lesson has no place of its own, so it came to stand under `open`, beside what was never settled.
