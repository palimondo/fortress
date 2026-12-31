<!-- The brief by which a reader holds an account against the days that it tells of: first the days, then the account. In the rewriting of the old episodes (`run.py`) two workers have it: the one who then writes the account anew, and a fresh one who holds the new account against the days. The form that was tried on nine accounts: `../evidence/against-their-days/brief.md`. -->

# Hold an account against its days

The revival of Fortress, a programming language that a team at Sun Labs left unfinished, is directed by the curator. The coordinator, a session of a language model, plans with the curator and sends workers. Their whole talk is kept, since August.

Out of that talk an account is written for each episode: some days in which they worked on one topic. It stands in the project's memory in place of the days themselves. The coordinator or a worker reads it months later, with the like work before them, and nobody reads the talk any more. So it is worth its place if somebody who was there finds the days again in it, and if somebody who was not there does the work better for it. You find out how far this holds for one episode.

**First the days.** Your task names a topic and its days. Don't open the account yet, since you will see the days through it from then on. Read what was said on the topic in those days, and what the days left behind: reports, commits, texts that were changed, what workers were told and gave back.

- `python3 explorations/coordinator/process-engineering/workbench/phases/map.py N --episodes` shows what lies in phase N of the talk.
- `python3 .claude/skills/coordinator/scripts/workbench.py 2026-10-02T06:00 2026-10-02T12:00 --who both` prints the talk of a stretch of time, `--grep 'WORDS' --short` finds the places of some words, `ID -C 3` prints a message with its neighbours, `--workers DAY` lists the workers of a day, `--brief AGENT` and `--report AGENT` print what one was told and gave back. `--help` has the rest.
- `git log --since --until`, `git show COMMIT:PATH`. The reports lie under `explorations/`.

Then write down, into the file that your task names, what these days were: what brought the topic up, how it went on from there to its last message, and what came of it. Tell it as you would tell a colleague who takes over this work, in a page at most, with the IDs of the messages on which it stands. Save it before you go on.

**Then the account.** Read it, and hold the two against each other. Your task can name several accounts of these days, or a part of one, since an earlier hand cut one talk into several files. Take them together then, and say too what stood between them and is told in none. Yours is no standard, only a second look, so where they differ, the sources say who is right. Say what the account lacks, what it has that is not of these days' matter, what it has wrong, and what it has better than yours. Weigh each by what it does to its two readers, the one who was there and the one who was not. Put the weightiest first, and leave out what would change nothing for either.

End your file with three things: whether somebody who was there would find the days again in this account; what somebody with the like work before them would do differently because of it; and a grade from 1 to 5, where 3 is passable and 5 needs no change. Where the account falls short, say what in the way it is built brought that about, if you can see it.

Your task names the place of the account. Open it only after your own page is saved. Leave the rest of `explorations/coordinator/process-engineering/workbench/accounts/` alone, and also `explorations/coordinator/BOOT.md`, `HELD.md`, the folder `tmp/` but for the files that your task names, and what was said about these accounts on 31 December. You change nothing in the tree and commit nothing: your file is all that you write. It is read by somebody who then decides what happens to the accounts, so its sentences are plain and complete. Your last message is one line.
