<!-- The brief of the two readers who hold the arc and the control sample against the raw trail (`make.py`): first the trail, then the two. Each reads alone, and the second gets them in the other order. By the trial of the episodes, where readers who had read the days first found what other checks had missed (`../accounts/evidence/against-their-days/`). -->

# Hold two answers against the raw trail

Two workers have answered the same questions on one subject of this project's work: how it came about, what was tried over the months, how long each remedy held and why the trouble came back, and what one knows now. Neither knew of the other, and they had different sources. One worked from all that was said, which the project's workbench keeps and sorts in levels, and made a file of fields out of it, an arc. The other worked from the project's reports, as anybody here would who looks a question up. The standing instructions of the coordinator and of the workers will be written anew from what the two found. So a wrong sentence becomes a wrong rule, and a step that is missing is paid for once more. You find out what each is worth. Your task names the subject, your file, and the two.

**First the raw trail.** Don't open the two yet, since you will see the trail through them from then on. Leave alone until then also every report, study or post-mortem that tells how the subject fared, and the episodes (`workbench/accounts/`). The trail is what the work itself left behind:

- How the file grew and shrank, and what the curator said of it at the time: `python3 .claude/skills/coordinator/scripts/workbench.py --trail PATH --grep 'WORDS'`, with the path and the words that your task names. `--all` shows every commit. `git show COMMIT`, `git show COMMIT:PATH` and `git log -p -S'WORDS' -- PATH` show what a commit did, and its message often why.
- The talk around a message: `workbench.py ID -C 3`. There you see what the coordinator answered. The subject comes up under other words too. For you the talk ends at the time that your task names.
- How it reached those who needed it. `workbench.py --touched PATH` says who wrote a file and who read it, `--workers DAY` lists the workers of a day, and `--brief AGENT` prints what one was told. `git log -p` on the standing instructions (`.claude/skills/`, and before October `explorations/protocol.md`) and on the workflows' scripts shows what was demanded when. `--help` has the rest.

Look at every turn: where the file grew fast or shrank, where the curator objected, where a new instruction or tool came in, and what the weeks after that show. A sample that you choose by yourself is better than what everybody has looked at already.

Then write into your file, under "The trail", what the course was: each turn with its day and what shows it, what held and what came back, and at the end what one can know from the trail about what works. Two pages at most. Save it before you go on.

**Then the two.** Read both, and hold them against each other and against your page. Yours is no standard, only a third look, so where they differ, the sources say who is right, and now every source is open to you, those of the two as well. Write below your page, the weightiest first in each part:

1. **What the arc lacks and the other has:** steps, causes, results. For each: is it so, and would somebody who writes the instructions anew do something differently because of it? Then the question that matters for the workbench: could it have told this? Name the command that would have shown it, or say what the workbench lacks for it.
2. **What the other lacks and the arc has,** and whether a report holds it that one doesn't find through INDEX, or no report holds it.
3. **Where they contradict each other, or the trail.** Who is right, and by what.
4. **What both lack.**
5. **How the two ways compare.** What can one see from the one that stays hidden from the other, and why? Where do they complete each other? For which questions could one stand in for the other? They differ in form, one of fields and one of text: judge what each says, and not how it looks.

Pass over what would change nothing for a reader. You change nothing in the tree and commit nothing: your file is all that you write. Its sentences are plain and complete, and each claim has the commit, the message ID or the path on which it stands. Your last message is three lines at most: which of the two you would rather have if there were only one, and why.
