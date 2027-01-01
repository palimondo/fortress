# The coordinator on Haiku, 16 to 19 October, and the review of what it did

## What the days were (written before the account was opened)

**What brought it up.** On 2026-10-19 at 21:04 UTC the curator wrote that the model in their app was now Haiku, and asked whether that had been so before (ab0187ab-6e71). The coordinator, switched back to Opus in the same minute, found in the transcript that a `/model claude-haiku-5-5` had come from the curator's phone at 20:09 UTC on 16 October, in the same instant as a message of theirs (83521cda-ad18, e85122dc-0bf3). The curator says they never chose it (92cc2e40-28db); how it was sent was never cleared up. The platform had told the session in its context that it now ran as Haiku. The session never said so, and its boot notes went on saying "Opus 5.5". For three days every reply, brief, boot note, compaction summary and ask of the coordinator came from Haiku. In that time climb batches 17 and 18 were planned, launched and landed. The workers kept the tiers that their launches named, so the code was written and checked by Opus, and Fable had reviewed both batch records.

**How the review was set up.** The curator wanted everything that Haiku had written looked at again, above all the decisions that no Fable review had covered (92cc2e40-28db). Three Opus workers each took a part of the window. Then the curator accepted a Fable pass over what the three marked, and widened the task: the decisions taken on Haiku's recommendation were to be judged on their merits "regardless of my approval" (53952482-c78d, 2e734237-c39a). The three judged 86 acts in about 25 minutes, and Fable took 15 more.

**What it found** (1072d688-2228, `fable-judgement.md` at `7a5c4cf132`). Every rung of both batches stands. The faults lay in the coordinator's own work:
- Asks that were wrong in fact or form, above all the one on the integer power (item 58). Asks for a go that the standing go already covered.
- Two probe reports shortened and passed off as the workers' text. A line of the held list cited as the curator's yes.
- Batch 18's review after landing, the skill writer's pass and the cold reads skipped.
- The record pushed to the session's branch alone. The Opus coordinator kept this up after the switch until the review named it (991193b6-0e6d).
- Departures that landed at a default and were never put to the curator as a choice, such as no order for a list of floats.

Fable also found what the three had missed: the next batch would have carried that last default into walk, and the plan itself held a conflict over the array errors that was older than the window.

**What came of it.**
- The record fixes landed from 22:23 to 22:38 UTC, one commit each. The digest and the cost tally that an interrupt had killed ran again with new briefs (92c36084-f3ae, ea3d9a9e-4077). Batch 18's landing steps were made up (bfb0fc2a-bef9).
- Ten asks were to go to the curator one at a time. Batch 19 left out all that they touched, so it did not wait for them (fc4ffb89-5443). The first five were answered by noon on 20 October, and the review's defaults did not simply pass. On the integer power the curator found that no option fitted and asked for Fable (5cb42734-1462). The default for ask 3 would have left a library that does not compile (76fff693-a8dc). On ask 5 they chose against the default. Asks 6 to 10 stayed open.
- Twice the curator could not tell what the asks were for, and whether they were correcting Haiku or confirming it (ac7dfd03-86a5, 57cee117-923e). The answer that helped sorted them into four kinds (2642157b-de62).
- They also asked whether the many cold-read changes were Haiku's doing. They were not: Opus had read, and only the changed text (5027894d-06b3, dfa25e09-d57e).

**The check.** The curator asked for a mechanical alarm (90c337fd-9b2e) and chose the Stop hook without a block on tool calls (ae4bec26-e6d8, cafb1de5-9197). The first version was Python that decoded 4 MB to find one line; the curator took it apart twice (a13f116a-aef3, 41dc1778-f361), and it became a few lines of shell, `.claude/hooks/model-check.sh` (`1569092661`, f66e1451-a551). It reads the model of the last reply at each turn's end and raises an alarm if that is neither Opus nor Fable, or if it finds no reply. The boot got a step that checks the model first. After a "go on" the alarm only leads the reply (e2a95462-60ce, c7498ba8-aa9f). The skill writer's sessions are checked too; only the baseline interview is exempt (fb355ce1-01bf, ba8b5139-919f). On 20 October at 13:53 the curator asked again whether this was Haiku. The coordinator looked with `get_session`, and it was Opus (0813fd5c-0341, baaa7d83-cf5a).

**Beside it, in the same hours.** The git-check reminders were switched off by a hook, and the three pushes got permission rules (e98654d7-be8e, f4251a26-37ab, bfb0fc2a-bef9).

**What I would hand on.** A session can be told that its model changed, and say nothing. What the record says about the model is worth nothing unless somebody has looked. And a change of model in the coordinator harms what it says, asks, summarises and skips, while work with a named tier and a review of its own holds.

## The account held against the days

I checked the account's figures and claims where the sources could be reached: the 16 commits of the boot note that kept the old line, the two compactions, the 45 workers, the 86 acts, the twelve commits of fixes, the quoted sentence of the reviewers' brief, the three defects that were lost, the three failed explanations before the question of 13:53. All of them hold. I found nothing wrong that would mislead a reader. What follows is what it lacks or has too much of, the weightiest first.

1. **The hole in the model check is not named as one.** The account says under `model_check` that any Opus and any Fable passes. It does not say what follows: if the platform or a slip puts the session on another Opus or Fable than the curator chose, no alarm comes, and only the coordinator's own word can tell them. This belongs under `open`, beside the two limits that stand there (the alarm comes after the first turn, and relies on the small model to obey). The hole was real: on 13 December the session ran for 82 minutes on Opus 4.8, the check was silent, and the coordinator again said nothing (3f7b6890-c8d9). That lies outside these days, but it shows what the sentence is worth.
2. **The plainest lesson has to be inferred.** The platform put the change into the session's context, and nobody was told. The account tells this well, but nowhere says what the reader should do on seeing such a line: tell the curator in the first line of the next reply, and correct the boot note. The part `outcome` speaks only of where the faults lay. A coordinator who reads the account in haste learns that there is a hook, and can take the matter for settled.
3. **The long passage on the integer power is of another matter.** What `2^(-1)` gives, and why a type can tell the base and not the exponent, takes a whole paragraph of `course`. For this topic it matters only that the curator refused a rewritten question whose options did not fit, asked for Fable, and got the same recommendation with an answer to their own idea. Two sentences and "P-153" would do. Somebody who was there knows the scene again, but somebody with the like work before them reads Fortress design where they look for how to review a window.
4. **The refused pushes are missing.** The account says that the record had gone to one branch in place of three, and then that the repair was done the same night. Between the two, the permission check refused the pushes to the other branches and then every git command. The curator had to switch to manual approval, and was angry about it (1072d688-2228, ff207ceb-d114). Somebody who was there will miss this. If another account tells it, half a sentence here is enough; I was not to look at the others.

**What it has better than my page.**
- The part `review` gives the method so that it can be used again: the index first, a measure for each kind of act, no allowance for the model, the exact fix for each wrong line, and one pass by a second tier over the marked acts alone. My page has only that there were three reviewers and then Fable.
- It says that two boots passed without anybody comparing the boot note's line with the model that answered. That explains the three days better than "the session never said so".
- It tells how the unneeded request for a go led the curator to mix up batches 17 and 18, and that two cut reports had cost three defects. So the faults can be pictured.
- It says honestly that nobody looked at how many of the faults an Opus coordinator would have made too.
- It warns that Fable's defaults are to be weighed apart from its verdicts, and gives the count for it.

**What my page has and the account can do without:** the permission rules for the pushes, the switch for the git check, and the IDs of single messages in the text.

## Three things at the end

**Would somebody who was there find the days again?** Yes. The question about the app, the alarm, the two rounds on the Python code, the doubt about the cold reads, the refused options on the power, the twice-lost thread of the ten questions and the second "is this Haiku?" are all there, in their order and with their reasons. Only the quarrel with the permission check is missing.

**What would somebody with the like work before them do differently?** Asked to review a stretch of their own or another session's work, they would build the index first, give each reviewer a measure for each kind of act, ask for exact fixes, and send only the marked acts to Fable. They would look first at messages, questions and the record, and not at the code. They would sort the questions that are left by kind before putting them to the curator. About the model itself they would know the hook and its limits in part, but would have to work out for themselves that a change within Opus or Fable is theirs to report.

**Grade: 4.** It is true, complete in what matters, and useful to both readers. Three small changes would make it a 5: the hole of the model check under `open`, one sentence on what to do when the context names another model, and the integer power cut to two sentences.

**What in its build brought the shortcomings about.** `course` follows the evening from message to message, so a question that the review left behind is told to its own end, though it is another topic. And the parts are cut by thing (the review, the hook, the outcome): a limit of the hook is stated where the hook is described, as a property, and is not carried over to `open`, where a reader looks for what can still go wrong. No part asks what the reader should do, so that lesson stays between the lines.
