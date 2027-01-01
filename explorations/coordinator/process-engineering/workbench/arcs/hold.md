<!-- The brief of the two readers who hold both arcs on a subject against the raw trail (`make.py`): first the trail, then the arcs. Each reads alone, and the second gets the arcs in the other order. By the trial of the episodes, where readers who had read the days first found what other checks had missed (`../accounts/evidence/against-their-days/`). -->

# Hold two arcs against the raw trail

An arc follows one subject of this project's work through all its months: what was tried, how long it held, why the trouble came back, what was different when it held, and at its end what we know now. The standing instructions of the coordinator and of the workers will be written anew from it. So a wrong sentence in it becomes a wrong rule, and a step that it lacks is paid for once more.

Two arcs were written on one subject, by two writers who did not know of each other and who had different sources. You find out what each is worth. Your task names the subject, your file, and the two arcs.

**First the raw trail.** Don't open the arcs yet, since you will see the trail through them from then on. Leave alone until then also every report, study or post-mortem that tells how the subject fared, and the episodes: the arcs are made from those. The trail is what the work itself left behind:

- The file's history in git. Your task names a list that has, for each day, how large the file was and how many entries it had, and each commit that changed it much. `git show COMMIT`, `git show COMMIT:PATH` and `git log -p -S'WORDS' -- PATH` show what such a commit did, and its message often why.
- What the curator said on it. `python3 .claude/skills/coordinator/scripts/workbench.py 2026-08-01 2026-12-31T16:00 --who curator --grep '\bfacts?\b' --short` gives one line for each message that names it. `ID -C 3` prints a message with its neighbours, and there you see what the coordinator answered. The subject comes up under other words too. For you the talk ends at 16:00 UTC on 31 December.
- How it reached those who needed it. `workbench.py --touched PATH` says who wrote a file and who read it, `--workers DAY` lists the workers of a day, and `--brief AGENT` prints what one was told. `git log -p` on the standing instructions (`.claude/skills/`, and before October `explorations/protocol.md`) and on the workflows' scripts shows what was demanded when. `--help` has the rest.

Look at every turn: where the file grew fast or shrank, where the curator objected, where a new instruction or tool came in, and what the weeks after that show. A sample that you choose by yourself is better than what everybody has looked at already.

Then write into your file, under "The trail", what the course was: each turn with its day and what shows it, what held and what came back, and at the end what one can know from the trail about what works. Two pages at most. Save it before you go on.

**Then the arcs.** Read both, and hold them against each other and against your page. Yours is no standard, only a third look, so where they differ, the sources say who is right, and now every source is open to you, those of the arcs too. Write below your page, the weightiest first in each part:

1. **What the first has and the second lacks,** and the other way round: steps, causes, results. For each: is it so, and would somebody who writes the instructions anew do something differently because of it?
2. **Where they contradict each other, or the trail.** Who is right, and by what.
3. **What both lack.** Say for each whether their sources could have told it.
4. **How the two ways compare.** What can one see from the one kind of source that stays hidden from the other, and why? Where do they complete each other? Could one stand in for the other, for the whole arc or for a part of it? From which sources should the next arc, on another subject, be written?

Pass over what would change nothing for a reader. You change nothing in the tree and commit nothing: your file is all that you write. Its sentences are plain and complete, and each claim has the commit, the message ID or the path on which it stands. Your last message is three lines at most: which of the two you would rather have if there were only one, and why.
