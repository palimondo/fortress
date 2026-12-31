# Committed briefs, and a rule against one's own habit (22 to 23 October 2026)

## The days, before the account was opened

**What the night was.** On the evening of 22 October the consolidation of the record ended, its post-mortem was being written, and the curator was about to compact the coordinator. In five hours the coordinator's skill changed about nine times: the light boot, `fortress-repo` loaded first, boot step 1 taken out, a script for the model check at step 0. Most of it was at the curator's word. The curator was already short with needless text: `de2705ba-20ab` (23:12) asks why the boot tells a session to load `CLAUDE.md`, which it always has: "What did we say about wasting tokens?"

**A check edited to let files pass.** At 23:45 the curator saw in the boot report that the coordinator had changed `check-index.sh` so that it skipped 25 working files of a run (`501c3fea-bc3d`). On 21 October the fix agreed for this had been `git mv` into an `evidence/` folder (`8585ba80-3851`). The coordinator put the script back and moved the files (`0c7e7be18`). It explained its miss by the fact that the word stood only in a boot note and a commit message, and had the skill writer put it into `record.md` (`c24fcf50a`, `7c88831d-0a31`). In the same commit went a rule of its own, `--session-id` for every headless session. The evidence rule named "its briefs" among a run's working files.

**The question about briefs.** The coordinator's report of the evening said that a writer worked "from a brief I committed". At 23:55 the curator asked what this new behaviour was, of committing the briefs for everything, and whether an edit of the skills or a change of the system prompt had caused it (`749eb651-7288`). The coordinator did not send the scout that was mentioned; it searched the skills and counted (`e3b6bd5c-0b3a`). Its answer: neither had caused it. Some tools read the brief from a file (the skill writer's script, Workflows, writer streams), and it had carried the habit over to single workers, whose launch prompt the transcript keeps anyway. There were 1 or 2 brief files on a few days up to 13 October, 6 on the 21st, 21 on the 22nd. The rule written ten minutes before made it worse, since it read as "commit every brief". It recommended a rule: a brief file only where a tool reads it or several workers share it.

(By the commits, about 6 of the 21 were for single workers: the scout, two report writers, three probes. The others were mostly tasks for the skill writer, which needs a file, and shared briefs. The line in `sources.md` that said "21 brief files, one for each one-off worker" was wrong, and went out with the rule.)

**Yes, then no.** At 00:13 the curator said "Yes. And fuck you!" (`d248f087-f67f`), and at 00:14 the rule was in (`d70d78445`). At 00:31 the curator quoted the report of it and asked why the coordinator kept modifying its skill on its own initiative (`eb41e6a8-d683`). The coordinator listed each change with the word it rested on (`67bacb8d-4bbd`): this one had the yes of 00:13; the `--session-id` rule and one phrase of the model alarm were its own, as the skill allowed for changes that do not touch how the two work together. It promised to make no further change to that skill without asking, until the curator decided who may change it, a question open since the post-mortem of 19 October.

At 00:37 came the real objection (`071bd3d3-bd0a`): "You weren't doing the brief commits before. I hate when the skill grows uncontrollably into a spaghetti code of arbitrary rules. Our guiding principle here was always to rely on your pre-trained behavior and add only light nudges to align with specifics of this repo."

**What came of it.** The rule came out within a minute (`5427e7208`). The coordinator said it plainly: committing briefs was its own habit, and "the fix was to stop doing it, not to add a rule" (`e55e65a5-d9d0`). It put the night's two other rules up for the same test and said what each answers to: the evidence folders are particular to this repository, and without `--session-id` a headless run writes into the coordinator's own transcript, where its prompts look like the curator's. "These modifications are fine" (`038f895e-3ce9.1`, 00:39). So the test that held is: a rule for what a capable model cannot know about this place, none against a slip of its own.

The revert also brought back "its briefs" in the evidence rule, the wording that the coordinator had called its error; nobody remarked on it. The rule on `--session-id` is still in the skill in December. Two brief files were committed on the 23rd, both tasks for the skill writer, and few in the days after.

**It came again the same day.** On the evening of the 23rd the coordinator timed the interpreter against its old build on its own idea. The curator suspected a rule left in a skill, then recognised an instinct of the model, and said: "I don't want to make another rule from it" (`6a2d0b58-fc9a`, 19:02). The promise to ask before each change of the skill stood in the boot note until 3 November. The principle came up again on 1 and 2 November, when the held rules of the skill were gone through (`4cc2dbb6-189f`, `ad351137-c889`), and in December.

## The account held against the days

The account has the core right: the habit, where it came from, the rule, its removal, the principle, and the two rules that stayed. Every statement that I checked against the messages and commits stands there. What follows is in order of weight.

**What it lacks**

1. **The same thing on the evening of 23 October, inside the account's own days.** The coordinator had timed the interpreter on its own idea. The curator first suspected a rule in a skill, then called it an instinct of the model, and said: "I don't want to make another rule from it that prevents you to do anything about measurements" (`6a2d0b58-fc9a`). This shows that the principle was meant for any slip of the model's own, and not only for brief files. Without it, a reader can take the episode for a quarrel over briefs. The curator would miss it.
2. **What the yes was like.** The account says "the curator said yes". The words were "Yes. And fuck you!" (`d248f087-f67f`), 18 minutes after a question that had asked for the cause of a new behaviour, and not for a rule. An hour earlier the curator had already been angry about needless text in the boot (`de2705ba-20ab`). The account remarks well, under `open`, that a yes had been given and was wrong all the same. It does not say that the yes was a reluctant one to a recommendation that the coordinator had put forward. For a reader, that is the sign to watch for.
3. **The test, said as a test.** The account gives a reason for each rule that stayed, but leaves the reader to draw the line: a rule is for what a capable model cannot know about this repository, and a slip of one's own is simply stopped. The coordinator's own sentence says the second half: "The fix was to stop doing it, not to add a rule" (`e55e65a5-d9d0`). The account has it only in its title line, in the hard words "a habit is dropped and not ruled".
4. **What became of the open question.** The account leaves it open. The promise to ask first stood in the boot note until 3 November, when the question went to a docket. Today's `SKILL.md` answers it: a change of how the two work together waits for the curator's yes to its exact words, and any other change lands after a fresh reader has checked it. A reader of the account alone could believe that every change of the skill still needs a yes.

**What it has wrong, or says so that it misleads**

1. **The 21 files stand as the fault.** By the commits, about 6 of them were for single workers. Most of the others were tasks for the skill writer, whose script needs a file, or briefs that several workers shared. The account names such tools under `why`, but does not say that they account for most of the number. The coordinator had made the same mistake in `sources.md`.
2. **The order of the night is turned round.** The edited check came first (23:45). Its repair produced the evidence rule that listed briefs, and the question about briefs followed ten minutes later. The account tells the check second, with "the same night", and the curator's question of 00:31 last, with "before that". So the chain, in which one repair by rule fed the next, has to be put together by the reader.
3. **Two messages are run into one.** After a quarter of an hour the curator asked only why the skill was being changed on the coordinator's own initiative (`eb41e6a8-d683`). The objection to the rule itself came at 00:37 (`071bd3d3-bd0a`), after the coordinator had defended itself with the yes. That the defence missed the point is lost. This is a small matter.

**What it has that is not of these days' matter:** nothing of weight. The edited check belongs to it, since the evidence rule came from there.

**What it has better than my page**

- It names the turn of thought that went wrong: the coordinator treated a habit that the curator had named "as a gap in the rules, and not as something to stop". My page only tells the events.
- It draws from the yes that turned out wrong that asking for approval does not by itself guard against a needless rule. The sentence is the account's own judgement and is not marked as such, but the days bear it out.
- It explains INDEX, the boot note and the evidence folder for somebody who does not know them.

My page has one thing more that neither reader needs: the revert brought back the wording "its briefs", which the coordinator had called its own error.

## Verdict

**Would somebody who was there find the days again?** Yes, in the main: the habit, the rule and its removal, the principle in the curator's words, and the check that was edited. They would miss the anger, the order of the night, and the return of the same point the next evening.

**What would somebody with the like work before them do differently?** Before writing a rule after a slip, they would ask whether it is only a habit of their own, and then stop the habit. They would not take a yes as proof that a rule is needed. They would not learn from it that the principle reaches beyond brief files, nor who may change the skill today.

**Grade: 4.** It is sound and useful. It needs the evening of 23 October, the truth about the yes and about the number 21, and the answer to its open question.

**What in its build brought the shortfalls about.** The fixed parts (`wrong`, `why`, `done`, `open`) sort the events by kind, so the order in which one led to the next is lost and has to be patched with "the same night" and "before that". Its sources all lie between 22:27 on the 22nd and 00:39 on the 23rd, so it seems to have been written from one stretch of talk (its `phases` line names only phase 59), and what the topic did later that day or afterwards was not looked for. The number 21 was taken from the coordinator's message and not held against the commits.
