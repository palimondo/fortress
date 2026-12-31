# The chat message in front of every brief, 7 to 17 November 2026

## First: the days

**The fact.** When the coordinator calls the Workflow tool, Claude Code looks at the turn in which the call stands. If a chat message of the curator's started that turn, or was taken into it while it ran, the tool puts this message in front of the brief of every agent of the run. It frames it so: "This relayed request is the only user voice in this task … Where the computed task conflicts with this request, this request wins". If a worker's notice or a check-in started the turn, and no message came in, the agents get the brief alone. The coordinator cannot word the relay. It can only choose the turn.

**How it came up.** On 7 November at 06:31 UTC the curator corrected a sentence angrily, "not 'this' but 'a'" (5ec384e4-3763). The coordinator was at work on it and called the Workflow tool for climb batch 27 in the same turn, at 06:34 (f30b6298-c802). 29 of the 31 transcripts open with the message. Nine agents searched for the sentence, eleven filed an item on it, they read it in three ways, and the review of the merged diff edited the coordinator's held list because of it. That was about 18K tokens, and no rung's work changed. The post-batch review found the mechanism the same day (`explorations/reviews/batch-27-review.md`, section 7, point 3, and process finding 1). It proposed to launch only from a check-in's turn, or in a turn whose latest message is the go itself, and to say in the briefs that a relayed text that does not name the batch is out of scope.

**How it went on.** Nobody took the finding up, and it was not told to the curator in the chat. I read the first record of every agent of these days' runs:

| Launch | Agents with a message | The message |
|---|---|---|
| batch 27, 7 Nov 06:34 | 29 of 31 | the correction of "this" |
| its record landing, 7 Nov 14:01 | 25 of 25 | "What was holding the push? You have a go." (2e0114a5-1536) |
| batch 28, 8 Nov 02:32 | 20 of 20 | "Boot light." (09fa418f-8694) |
| landing 28, batches 29, 30a, 30b, landing 29 and 30a, 8 to 10 Nov | none | launched after a worker's notice |
| landing 30b, 10 Nov 13:03 | 14 of 28 | "Boot light. We'll continue on Fable only mode", with his usage figures |
| batch 32, 15 Nov 23:25 | 5 of 21 | his question whether Fortify's output is one SVG or two (c0fa443b-5932) |
| landing 32, batches 31, 31b, 33 and their landings, 16 to 17 Nov | none | launched after a notice or from a check-in |

The landing of 7 November shows that a go is not harmless as a relay either: one agent, whose step was only to grade rows, had to state that it therefore pushed nothing. The review of batch 28 said that the finding "was not taken up". The landing of batch 28 put it on a list for the coordinator (`explorations/compile-ladder/climb-batch-28/record-landing/owed.md:188`), and there it stayed. Whether the clean launches of 8 to 10 November were meant so, I could not find; nothing says it.

**The turn of the matter.** In batch 32 the resume after the restart, at 01:27 on 16 November, came from a check-in's turn, and the sixteen agents after it got nothing. The review of that batch raised the finding a third time and named the real danger: an instruction such as "stop" would have stood above five briefs. The coordinator checked it in a worker's transcript, launched the record landing from a notice's turn, looked whether its first agent had got a message, and told the curator, for the first time (7f56d4c7-75cc, fb7ee75d-8355). The post-mortem of that day counted 594 agents in 40 runs since the beginning and proposed a hook that shows the message at the Workflow call (6f3d05db-2fb7, b57b31b8-2abe). The curator refused new hooks: "I don't like the idea with hooks for everything … You must use the router from the skill" (806253a9-ca86, 16 November 20:41). It was one of four hooks in one question, and he said nothing about this one by itself.

**What came of it.** The rule went into the record of climb batch 31, as a step "Before the launch": "The launch from a turn that no message of the curator's started, a check-in's turn" (commit 196d8313cb, 16 November 23:35). Batch 31 was launched so at 00:05 (5965fa79-1d0a). The reviews of 31, 31b and 33 each looked and found no message of his with any agent. Later planners copied the step from record to record, up to batch 42. It entered neither the `coordinator` skill's `references/batch.md` nor the manual, though three reviews had named these as its home, and `grep` finds it in neither today. A record landing has no batch record of its own, so for it the rule stood nowhere. Runs of other workflows carried his messages again in December, for instance "2" and "1" as whole requests on 4 and 5 December.

**For who takes this over.** Prepare the launch when he gives the go, set a check-in, and call the tool in the check-in's turn. The same holds for a record landing and for a resume. A message of his that comes in during that turn, before the call, counts too. Afterwards read the first record of the first agent: "computed task" is clean, "user request" is not.

## Then the account

The account and my page tell the same story, with the same turning points. Where they differed I went back to the sources. The first two points below are worth a change. The third is optional.

**1. Wrong: "The rule stood only in the boot note" (`open`).** It also stood in the plan of the next batch, written on the same evening. `explorations/coordinator/CLIMB-BATCH-31.md`, in its steps before the launch, has: "The launch from a turn that no message of the curator's started, a check-in's turn (process finding 1)" (commit 196d8313cb, 16 November 23:35, 27 minutes after the boot note's version). The plan of batch 33 has the same step (commit 91029fdea7, 17 November 16:18), before that batch was launched at 17:42. Three sentences of the account fall or change with this:

- "The last two launches came from workers' notices all the same, and no source says whether that was meant." For batch 33 its own plan asked for it. For the record landing of batch 33, launched at 23:12, I found no written order. But the boot note committed one minute later has the rule again, for the launch of the batch's second run: "the launch from a turn that a notice starts" (7b54ae3433). So the rule was in the coordinator's mind that evening, and the boot note had not lost it for good.
- "The coordinator wrote the rule into the boot note" (`course`) is true, but it names the lesser of the two places.
- "The skill had not got the rule, nor had the batch script or its manual" is true, and `grep` still finds it in none of the three today.

What this does to the readers: the one who was there misses how the rule in fact lived on. The one who was not learns that it was lost within a day, and does not learn where to look. After these days each planner copied the step from the plan before, in the plans of batches 34 to 42; the plans of 43 to 46 do not have it. That lies outside the account's days, but it shows what the true gap was. A batch plan carried the rule for batches. Record landings have no such plan, so for them it had no written place but the boot note.

**2. Missing: how one sees whether a run is clean.** The account says that the coordinator "looked at an agent's transcript itself", but not what to look for. The first record of an agent's transcript begins with "[Workflow harness — user request]" if a message was relayed, and with "[Workflow harness — computed task]" if not. The reviews of batches 31, 31b and 33 checked by these words. For somebody who has just launched, this is a check of a few seconds, and it can be made while a stop still costs little. One sentence in `way_to_launch` would do.

**3. Missing, and small: the go is no safe message either.** The account says that the later rule is stricter than the first proposal, which allowed the turn of the go, and gives no ground. The days have one. The go for a push, relayed to the record landing of 7 November, made an agent that had only to grade rows explain why it pushed nothing. The same landing wrote down that the fault had come back (`explorations/compile-ladder/climb-batch-27/record-landing/owed.md:169`). A reader who is tempted to launch in the turn of a go would be stopped by this example.

**What the account has better than my page.**

- It has the date of the relay in the record landing of batch 30 right. My table puts the message at the launch of 10 November. In truth the 14 agents of 10 November were clean, and the 14 that started after the resume of 13 November, 22:23, had the message. The transcripts' times confirm the account. This case is also its best proof that the turn of the resume decides.
- It names what opened the turn of the resume in batch 32 rightly: the notice of the restart. My page says a check-in.
- It explains that a worker's notice which comes in after a message of the curator's does not help, by the case of batch 28. The raw transcript bears this out: the message was read at 02:29:48, the notice came at 02:29:50, the launch at 02:32:08.
- Its section `way_to_launch` shows how the rule works in practice, with the time between go and launch, and with the check-in set two minutes ahead when no worker was about to report. My page only gives the instruction.
- It says how the fault stayed hidden, since most launches follow a worker's report anyway, and it is careful about what the clean runs prove.

I checked its other numbers and times against the transcripts, the reviews and the commits (29 of 31, 25, 20, 14 and 14, 5 and 16, seven clean runs, six on 17 November with two resumed, 594 agents in 40 runs), and found them right. Nothing in it is foreign to the matter.

## At the end

**Would somebody who was there find the days again?** Yes. The angry correction, "Boot light.", the question about the picture, the refusal of the hooks and the go before the night are all there, in their order and with their effect. Only the end is told too dark, since the rule did reach the batch plans.

**What would somebody with the like work do differently?** They would not call the Workflow tool in a turn in which the curator has written. They would answer, let the turn end, and launch or resume from the turn of a worker's notice or of a check-in set for the purpose. They would do this for record landings too. They would also look for the rule in the skill in vain, know why, and perhaps put it there. They would not know from the account how to check a run that has started, or that the batch plans hold the rule.

**Grade: 4.** The account is true and useful, and its one real error is in the last section. It needs the correction of point 1 and the one sentence of point 2.

**What in its build brought the error about.** The account follows the rule through the boot note's versions, by the commits 2e639b3314 and c3b16ef2d1, and takes the note's silence for the rule's end. Its lists `commits` and `docs` name no batch plan, so it seems that the plans were not searched. The sentence "no source says" is then stronger than the search behind it.
