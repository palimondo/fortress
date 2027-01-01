# The effort level of the coordinator's session and its workers, 17 to 18 December 2026

## The days, from the sources

**What brought it up.** On the morning of 17 December the week's quota stood at 94 %, and three Opus workers had just ended. At 08:20 UTC the coordinator had launched one of them, the type-alias probe, "at high effort rather than the highest, to save quota" (3803b213). At 09:59 the curator asked: "When did this coordinator session go to high effort instead of xhigh?" (55002e6d).

**How it went on.** The whole exchange took six minutes.

- The coordinator read the effort that the transcript records on each of its turns. The session ran at `xhigh` until 23:44 UTC on 12 December. The curator then typed `/model claude-fable-5`, right after a compaction, and from the next turn on it ran at `high`. Typing `/model claude-opus-5-5` on 15 December did not bring it back. So it had run low for four and a half days, and the coordinator had not noticed. It inferred that the `/model` change had reset the effort, and said that this was an inference (dce6a22b).
- At 10:01 the curator set `xhigh`, "which is my default of Opus 5.5 as coordinator and workers" (6d692ebd).
- The coordinator took this for a new rule. It wrote it on the held list for the skill writer, and planned to set `xhigh` on each Opus agent in the batch and landing scripts (cfe0f1e1, commit `e282d48a28`).
- The curator: "Not needed. This is not a change, it is the standing practice and shoudl already be the case. Isn't it?" (3d21f59f).
- The coordinator withdrew the held line and the change of the scripts. What stayed was a check in batch 42's list, step 16: the session runs at `xhigh` before the launch (ba2e6546, `1f136335f2`). It also counted: 49 Opus workers had run below `xhigh` since the fall, 30 at `medium` and 19 at `high`. All had finished, and it saw no sign that their results were wrong.
- The curator gave another cause: the server with the wrong Claude Code version, which the present machine no longer has (6b47363e). Two days earlier, a stale version on the server's record had greyed out Opus 5.5 in the model picker (74afcde9). The coordinator called this the likelier cause, said that the transcript confirms neither, and corrected step 16 (ddf6b659, `dd8b529769`). The cause stayed open.

**What the transcript shows beyond what was said.** I compared the launch of each Opus worker by the Agent tool with the effort at which it ran. An effort named in the launch always held: the workers launched with `xhigh` in those days ran at `xhigh`. Without one, a worker ran at `high` while the session was Opus at `high`, but at `medium` while the session was Fable at `high` (all 30 of them). So "workers inherit the session's effort" is not exact when the session runs on another model. And of the 19 at `high`, the coordinator had itself named `high` for 13. It told the curator of one, the alias probe. So a part of the shortfall was its own choice.

**What came of it.**

- The next workers were launched with `xhigh` named (5426b3c3). In the night to 18 December the curator asked again whether the planning ran "on extra high effort? I hope so" (441ea8c1), and it did (c6ac842c).
- On 18 December the review of the past week found that the standing practice stood in no skill: the coordinator's skill named `xhigh` only for writers of long reports. The promise to check after a `/model` change was carried nowhere either (`week-review-2026-12-18/w5.md`, point 8). So the skill got it that day after all: every Opus worker at `xhigh`, the session's effort checked before a batch and after a change of model, and the curator told if it is lower (`3c2718950e`, `4d309329e0`).
- At 14:14 the check was made before run 1 of batch 42: "The session runs at `xhigh`" (06ed548d). This is the last message on the topic.

**What I would tell a colleague.** The effort can fall without a message, and only the record of the turns shows it. Look at it after each change of model and before a large launch, and name the effort in each launch. Don't lower it on your own to save quota. If the curator says that something is standing practice, it is no new rule, but look whether it is written anywhere.

## The account held against the days

The account is `12-12-effort-below-xhigh.yaml`. I read it after the page above was saved. The page stands as I wrote it. Where the two differed on numbers, I went back to the transcripts.

**Where the account is right and my page is not.** The account counts 54 workers below `xhigh`, 35 of them at `medium`. My page repeats the coordinator's 49 and 30. The account's numbers hold.

**What the account lacks or has wrong, the weightiest first.**

1. **It does not tell that the practice was written into the skill.** `why` says that the skill named `xhigh` only for workers that write long reports, and nothing later says that this was mended. `done` says: "What stayed is a check, which the coordinator's skill holds since 18 December". The course was another. On 17 December only a step in batch 42's own list stayed (`1f136335f2`). On 18 December the review of the past week found that the standing practice stood in no skill, and that the promise to check after a change of model was carried nowhere (`explorations/coordinator/process-engineering/week-review-2026-12-18/w5.md`, point 8). Then the skill got both, the rule "Run every Opus worker at `xhigh` effort" and the check (`3c2718950e`, `4d309329e0`). Somebody who was not there misses the most useful turn: the curator called the note needless because the practice was old, the coordinator dropped it, and a day later it turned out that the practice was written nowhere. Somebody who was there misses the week review.
2. **The lower count of the coordinator can be explained.** `wrong` says "it is not known why its count was lower". The coordinator counted the files in one folder, that of the session `fe616d40` (the call e60cdc45). The five workers that it lacks, all at `medium`, lie in the folders of two other sessions: three in `675d9774` and two in `dab27fdc`. The first of these holds workers launched just after the `/clear` of 14 December, 20:17 UTC. So the sentence can give the reason, and it then helps the next one who counts workers: look through all the session folders.
3. **The practice is told in the present tense, and it has changed since.** `matter` says "The standing practice is `xhigh` for Opus 5.5". Since 25 December (`91fccf8516`) the skill says to choose the effort for the job and to name it in the launch, with `xhigh` for work that is all thinking. A reader in some months could take the account's sentence for the rule in force. "Was at that time" is enough.
4. **The use for the next launch is only hinted at.** The count in `why` shows that an effort named in the launch always held, and that a launch without one could give even less than the session's. `done` closes with "The effort of a worker can be named at its launch", which reads like a remark on the tool. That naming it is the sure way is left to the reader to work out.

Smaller: the account does not say that the curator asked again in the night to 18 December whether the planning ran at extra high effort (441ea8c1), and that it did (c6ac842c). That shows that the matter stayed on the curator's mind, but it changes nothing for the work.

**What it has that is not of these days' matter.** Nothing. The model picker of 15 December is told in one sentence, and the curator's explanation needs it.

**What it has better than my page.** The right numbers, as said above. It splits the cause in two, what lowered the session and how that reached the workers, and keeps the first open, as the sources do. It says that the `medium` workers speak against the sentence on inheritance in the skill, and that nobody asked about it. It says that nobody looked at whether the work was worse. It also says that the two scripts still named no effort, which is right but for the batch script's disk check, at `low`. I checked the 41 launches without an effort and the 13 at `high`, and they agree with the transcripts. For the launches at `xhigh` I count 52 where it has 53, which changes nothing.

## Judgement

- **Would somebody who was there find the days again?** Yes. The question, the fall at the change of model, the two explanations, the needless note and the check before the launch are all there and in order. Only the last step, from the needless note to the rule in the skill, is missing.
- **What would somebody with the like work do differently?** They would look at the session's effort after a change of model and before a large launch, and would not trust that a worker gets the session's effort. They would probably name the effort in each launch, though the account does not say so outright. They would not learn to check whether a "standing practice" is written down anywhere.
- **Grade: 4.** It is sound, and needs the repair of points 1 to 3, each a sentence or two.

**What in its build brought this about.** `done` tells the outcome of two days as one state ("What stayed is a check, which ... holds since 18 December"), so the step between them fell out. The skill's gap stands in `why` and its repair belongs in `done`, and nothing joins the two. The sources listed under `from` are messages only, and the week review was a report and a commit, not a message. So whoever wrote from the messages could not see it, although `4d309329e0` is listed under `commits`.
