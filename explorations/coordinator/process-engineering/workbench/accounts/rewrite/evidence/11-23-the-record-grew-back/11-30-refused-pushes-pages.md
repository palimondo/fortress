# 30 November 2026: the workers' refused pushes and the platform's permission check

## The days, from the sources

(Written before the account was opened. Times are UTC.)

**What brought it up.** The session ran in auto mode, where a classifier of the platform judges each tool call that no allow rule settles. It had refused the push of a worker's report on 29 November at 16:58 and again on 30 November at 04:01. Both times the worker stopped, as its skill says, and the coordinator pushed. At 04:23 the curator asked about something else and added: "Workers should commit. You push. What do skills teach workers and coordinator?" (46a161ff-5ec1). The coordinator answered that the skills teach the opposite, and at once noted the sentence as a rule, for the held list and all briefs (7b04c16a-077a, 7924793d-e1e5).

**The curator took the rule back.** They first asked on what grounds the check refuses (6cb8f0af-ea60). The coordinator did not know and guessed (073c5e98-fe37). Then they wrote: "Not necessarily. I'm trying to debug the refusals. ... that was my recollection failure. Don't make that onto rule yet." Either the refusals are sporadic, and the coordinator makes up for them without raising each one, or the skill's text on committing has to change: "Figure out which is it" (0aad5785-2b40). The coordinator struck the rule and sent a scout to count (7f1ab7d4-097d).

**The allow rule.** The coordinator had mentioned an allow rule as "not needed". The curator picked it up: it seemed the proper fix, and "Didn't we talk about that before?" (0f54a6e4-39af). They had. Six exact rules stood in `.claude/settings.json` since 19 October, for three separate pushes. On 5 November the skill had changed to one atomic push of three refs, and nobody changed the rules (9ddb4881-0844). At "Yes, add that rule" (9b102abc-baf0) the seventh went in, `c455506e49` (e09a13dd-ea39). The curator doubted that a reminder to keep rule and command together was worth its tokens (9d8d983a-57e4), and the coordinator dropped it.

**The count corrected the cause.** The scout (`explorations/coordinator/process-engineering/push-refusals-2026-11-30.md`) found 2 refusals in 138 worker pushes on 29 and 30 November, and none in the 530 of 15 to 28 November, when no rule matched either. So the stale rules explain why a push reached the check, not why it was refused. The coordinator said so, called it the sporadic case, and kept the rule (724d9184-c646).

**The rule did not help.** Two more workers were refused with the rule in place, at 09:09 and 10:36 (raw transcripts of a35a9b685d26583df and a34d209dd669d9f8c). The coordinator reported the second and wrote "I owe you the reason" (9814636f-8469). The curator answered: "Do you need a triple stamped permission to find out?" (392709ee-5301). It then compared the calls. No worker had typed the bare command: they added `; echo rc=$?`, a pipe into `tail`, `cd` or `timeout`. Its own pushes were bare, and passed (a7830001-915e). Both refused workers had had another action refused before; the coordinator gave that as an observation, not a cause.

**The skill's text.** The coordinator wanted to put a sentence into every brief. The curator refused that: check whether the skill gives the command in the permitted form, "and if they need the exit code, then let's add it into the permissions and make them execute that form" (c80191bc-5fcd). The coordinator found that the skill gave the bare command and then said that a refusal shows "as a non-zero exit", which it took for the reason of the echo. It judged that workers need no exit code, since the tool reports it, and added a list of prohibitions (`9abf185712`, d26a8553-1a3e). The curator was angry: the instruction gets longer and longer, and striking the sentence that triggers the habit was all that was needed (845934da-9392). So it was done: `d4a0405705`, one sentence struck, nothing added (ff574666-f8a9).

**What stayed open.** By the platform's documentation a compound call is split, and `echo` needs no rule, so the refused forms should have passed. The coordinator said that it could not explain this: perhaps the rule does not reach workers at all, and the next bare push would show it (d26a8553-1a3e). The boot note kept that as a thing to watch. At 16:02 the check also refused a worker's `git commit`. The coordinator of that afternoon, which had no skills loaded, would not commit in its place without the curator's word (aa16387c-cf32), and did so after the curator's answer (91df43e5-0b94).

**What came after, for whoever takes this over.** The watch and the reminder were both lost. On 8 December a worker was again refused with `; echo rc=$?`, and the curator had to rebuild the matter from memory (74ce0a7e-9e65, f3a78cad-e80b). So striking the sentence had not ended the habit. Then the form with the echo was allowed and taught, which is what the curator had offered on 30 November (72b82f17-f465). By the coordinator's count of 23 December, 8 of 1,372 pushes were refused before that and none of 1,072 after; it could not tell how much came from the permission and how much from the explanation (184fa910-d313).

**What I would tell a colleague.** Compare the exact refused call with the exact rule first; that took half a minute and came six hours late. When workers keep adding something to a command, allow the form that they write, or remove what prompts it, and don't add prohibitions. A question of the curator's is not a rule.

## The account held against the days

The account is `11-24-workers-commit-reports.yaml`. Only the second paragraph of its `done`, on 30 November, belongs here, with `c455506e49` under `commits`. The rest is about who commits a worker's report on 24 November, and I did not check it.

One correction to my own page first. The account's sources point to 44af7d2e-4fbd, which I had passed over. There, at 09:11, the coordinator reported the 09:09 refusal too, and promised to look at the exact command. The worker had then pushed `main` alone, which the skill forbids after a refusal, and the coordinator pushed the other two refs. So the promise stood for an hour and a half before the curator's question got it kept.

### What it lacks, the weightiest first

1. **The finding of the day.** The account ends the matter with "That did not end the refusals on that day" and gives no reason. The coordinator had one at 10:52: the allow rule holds one exact command, and the workers typed it with `; echo rc=$?`, a pipe, `cd` or `timeout` (a7830001-915e). Somebody with the like work before them learns from the account that an allow rule was tried and did not help. They don't learn to compare the refused call with the rule, which is the one thing that they could use.
2. **What was done about it.** The skill said that a refusal shows "as a non-zero exit", and the coordinator took this for the reason of the echo. It first added prohibitions (`9abf185712`), and at the curator's word struck only that sentence (`d4a0405705`). The curator's instruction before that is missing as well: give workers the permitted form, and if they need the exit code, permit that form (c80191bc-5fcd). Somebody who was there would look for this exchange before anything else, since it was the sharpest of the day on this topic.
3. **The count.** The scout found 2 refusals in 138 pushes on two days and none in the 530 before, though no rule matched those either (724d9184-c646). So the outdated list was not the cause of the refusals. The account names the outdated list as what the coordinator found when it looked for the cause, and does not say that the coordinator corrected this as soon as the scout's report was in. The reader is left with the explanation that was withdrawn. The scout's report, the best source on the check, is not named.
4. **What stayed open.** By the documentation the echo should have done no harm, so perhaps the rule did not reach workers at all (d26a8553-1a3e). This was to be watched, and was lost. On 8 December the same refusal came back (f3a78cad-e80b). A file in the same folder is named `12-08-push-with-an-echo.yaml`. I did not open it, as my brief says, but this account does not point to it, nor to any later day of the matter.
5. **Who remembered the allow rule.** The account says that the coordinator found the outdated list. The coordinator had called an allow rule "not needed", and looked only after the curator asked whether they had not talked about that before (0f54a6e4-39af). This is small, but the curator would notice it.

### What it has that is not of this matter

Nothing within the paragraph. But the paragraph itself is a guest in its episode. The episode is about cost, who spends a turn on a commit, and the refusals are about the platform's check.

### What it has wrong

No sentence is false. The two refusals before the rule, the remark taken for a rule, its use in briefs (two briefs of 04:38 have it), the outdated form in the settings and the further refusals all hold. Only the impression of point 3 misleads.

### What it has better than mine

- It tells the misread remark in four plain sentences, and says why it matters: the order of 24 November nearly came back by another door. My page does not see this link.
- It says outright what holds in the end, that a worker pushes for itself. In my page this has to be gathered from two places.
- It explains `.claude/settings.json` in half a sentence, so that a stranger can follow.

### The three things asked for

**Would somebody who was there find the days again?** They would find the first forty minutes, up to the allow rule. They would not find the six hours after it, in which the rule failed, the reason was found and the skill's text was fought over.

**What would somebody with the like work do differently?** They would not make a rule of a passing remark, and they would keep workers pushing for themselves. With a refused push in front of them they would check the list of allowed commands, which is right, and then stand where the coordinator stood at 09:11. Nothing tells them to look at the exact call.

**Grade: 2.** As an aside in the episode on who commits, the paragraph would pass. As the account of the refused pushes it does not, because the cause and the remedy are missing.

**What in the way it is built brought this about.** The episode was cut by the question "who commits and pushes", and the refusals were let in only as far as they touch that question. So the story stops where the question of who pushes was settled, at 05:02, and what followed at 10:37 to 11:03 had no place in it. The fields add to this: `wrong` and `why` were already taken by 24 November, so the wrong and the why of 30 November had no field, and all of it went into `done`. The refusals need an account of their own, from the first refusal on 29 November to the struck sentence, with a pointer to 8 December. This episode can then keep its sentences on the misread remark and point there.
