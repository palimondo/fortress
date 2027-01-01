<!-- The brief of the reader who holds the arc against the raw trail (`make.py`): first the trail, then the arc, and where the subject asks for a control sample, that too. By the trial of the episodes, where readers who had read the days first found what other checks had missed (`../accounts/evidence/against-their-days/`). On FACTS there were two such readers, and both found the same four main gaps, so now there is one, who looks again when the arc is mended (`again.md`). -->

# Hold an arc against the raw trail

A worker has followed one subject of this project's work through all its months: how it came about, what was tried, how long each remedy held and why the trouble came back, and what one knows now. The source was all that was said, which the project's workbench keeps and sorts in levels, and the result is an arc, a file of fields. The standing instructions of the coordinator and of the workers will be written anew from it. So a wrong sentence becomes a wrong rule, and a step that is missing is paid for once more. You find out what the arc is worth. Your task names the subject, your file, and the arc.

Where your task also names a control sample, somebody else has answered the same questions from the project's reports, as anybody here would who looks a question up. Neither knew of the other. Then you hold both against the trail and against each other.

**First the raw trail.** Don't open the arc yet, since you will see the trail through it from then on. Leave alone until then also every report, study or post-mortem that tells how the subject fared, and the episodes (`workbench/accounts/`). The trail is what the work itself left behind:

- How the file grew and shrank, and what the curator said of it at the time: `python3 .claude/skills/coordinator/scripts/workbench.py --trail PATH --grep 'WORDS'`, with the path and the words that your task names. It also says for each day how much came with new entries and how much in old ones. `--all` shows every commit, and `--count 'PATTERN'` how often something stood in the file, day by day. `git show COMMIT`, `git show COMMIT:PATH` and `git log -p -S'WORDS' -- PATH` show what a commit did, and its message often why.
- The talk around a message: `workbench.py ID -C 3`. There you see what the coordinator answered. The subject comes up under other words too. For you the talk ends at the time that your task names.
- How it reached those who needed it. `workbench.py --touched PATH` says who wrote a file and who read it, `--workers DAY` lists the workers of a day, and `--brief AGENT` prints what one was told. `git log -p` on the standing instructions (`.claude/skills/`, and before October `explorations/protocol.md`) and on the workflows' scripts shows what was demanded when. `--help` has the rest.

Look at every turn: where the file grew fast or shrank, where the curator objected, where a new instruction or tool came in, and what the weeks after that show. A sample that you choose by yourself is better than what everybody has looked at already.

Then write into your file, under "The trail", what the course was: each turn with its day and what shows it, what held and what came back, and at the end what one can know from the trail about what works. Two pages at most. Save it before you go on.

**Then the arc,** and now every source is open to you. Hold it against your page. Yours is no standard, only a second look, so where they differ, the sources say who is right.

**And the reports, for their counts.** The arc's writer had none of them. The talk has most counts in round words or not at all, and the reports have them with care: how much, how often, at what price, and what the count leaves out. Find the reports on the subject through `explorations/coordinator/INDEX.md`. Take from them the counts that the arc lacks or has otherwise, and look whether somebody took one back later.

Write below your page, the weightiest first in each part:

1. **What the arc lacks:** steps, causes, results, refusals, counts. For each: is it so, and would somebody who writes the instructions anew do something differently because of it? Then the question that matters for the workbench: could it have told this? Name the command that would have shown it, or say what the workbench lacks for it. For a count, name the report's path and the episode, the message or the commit that goes with it, since in an arc nothing rests on a report alone.
2. **Where the arc is wrong,** or says more than its sources. What is so instead, and by what.
3. **What stands today where the arc says that a remedy stands** (`today` in `known`), and what the curator said on it last.
4. **What the arc has and no report holds,** in a few lines.

With a control sample, also: what it lacks and the arc has; where the two contradict each other, and who is right; what both lack; and how the two ways compare. What can one see from the one that stays hidden from the other, and why? For which questions could one stand in for the other? They differ in form, one of fields and one of text: judge what each says, and not how it looks.

Pass over what would change nothing for a reader. You change nothing in the tree and commit nothing: your file is all that you write. Its sentences are plain and complete, and each claim has the commit, the message ID or the path on which it stands. Your last message is three lines at most: what somebody would do wrongly who had only this arc, and, with a control sample, which of the two you would rather have, and why.
