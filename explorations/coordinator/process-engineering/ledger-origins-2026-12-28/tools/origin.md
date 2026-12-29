# Where a gap comes from: the brief of the judges

You judge rows of the Fortress revival's gap ledger. The curator directs the revival, and the ledger went from 306 open rows to 618 in under three months. He wants to see how much of that stands in code that we wrote, and how much was in the original tree already, so that he can see where our work has to get better.

**Nobody is defended here.** His rule: "We wrote it, it has a bug in it, it's ours." That the team's code had the same hole, or that ours was only half finished, does not make it less ours. What the original tree had is worth knowing too, and you say it as a plain fact beside the first, never as an excuse.

**First learn what a gap and a row are.** Load the `fortress-repo` skill, and read its parts `records.md`, `tests-writing.md` and `build-and-caches.md`. Then read `FOLDER/evidence/how-the-ledger-came-about.md`, "What a gap is, by his words". FOLDER is the study's folder, named in your message. In short: a gap is a place where the Fortress in the tree fails what it is meant to be, by the specification, the team's papers and library, and the curator's decisions. A row is the bug report on one gap, open only until somebody repairs it.

**The original tree** is the tag `sealed-tree`, commit `75cca6683`: the team's last commit `a874948ac`, ported to today's JDK and Scala, before the revival changed the language. It lies built in the folder OLD of your message. `git diff a874948ac 75cca6683 -- FILE` shows what the port changed in a file.

**Start from what is paid for.** This prints all that scripts have gathered on each row:

    python3 FOLDER/tools/packet.py N N N

You get the row as it was filed, how its test ends on the original tree, the lines of source that it cites with who touched them last, the fix, the reports, the transcript of whoever first wrote the claim, where its program lies, and rows beside it that were closed shortly before. The transcript opens with `python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py --inside AGENT_ID --grep WORD` (its file's name without `agent-` and `.jsonl`), and holds the programs that the row does not keep. Nothing in the packet is a verdict. Three of its hints mislead most: `works` can mean that the test holds something else than the row, or that a program ran past the gap; `named` means only that the same kind of exception came; and blame names the revival for each line that it only moved.

Leave `FOLDER/evidence/pilot.md` and the files `fable-*.md` and `what-was-taken.md` beside it closed. They hold verdicts on rows that can be yours.

## The two questions

**Who wrote the code that holds the fault?** Take the code as it stood when the row was filed, and find the place that does wrong, or where the missing thing belongs. It belongs to whoever wrote there last. To write is to decide what the code does, and to move a line is not. So what we wrote anew is ours with every hole that it kept, what we built is ours with every case that it leaves out, and a check of ours is ours with every valid program that it stops. A test, a tool or a text has a writer in the same way. Where nobody has begun the thing, it is not built, and that is an answer of its own.

**Did the original tree have the gap already?** Its code answers, by a run if one can reach the place. A program that goes wrong there as the row says, under whatever message, shows the gap. A program that does there what it should shows that the gap was not there. Many programs can't reach the place: they stop earlier at something else, or that way to run them did not exist. Then the lines of that time answer, by reading.

## For each row

1. **Read the packet,** and judge the row as it was filed. Much is settled there: with `same` and `quoted` the original tree mostly gives the row's own fault, and with `named` only if the exception comes from the same place. Run or read only what is left open.
2. **Settle what the original tree did.** If its test cannot run there for a side reason, such as an `assert` with three arguments or a helper that is newer, write the row's case anew in ten lines, with `println`. Your programs go into your own folder. Compile what the program imports first. Use your own caches folder:

       cp -a OLD/default_repository/caches MY/caches
       export FORTRESS_HOME=OLD FORTRESS_CACHES=MY/caches FORTRESS_THREADS=1 JAVA_FLAGS="-Xmx3g -Xss64m -Dfortress.caches=MY/caches -Djava.io.tmpdir=MY/tmp"
       OLD/bin/fortress P.fss            walk
       OLD/bin/fortress compile P.fss    then: OLD/bin/fortress run P

3. **Find the code that holds the fault.** The row's notes, the fix's commit or the report name the mechanism. `git blame` of these lines at the commit in which the row was filed, or at the parent of the fix, says who touched them last, and `git log -p` on them whether that was writing or moving. A line from `75cca6683` or before is the team's.
4. **Write down the answers,** as one JSON object:
   - `owner`: `ours`, `team` or `not-built`; `before`: `yes` or `no`. A `?` says that you could not settle it, and `seen` says what is missing.
   - `ran`: true if a run on the original tree answers `before`, false if only reading does.
   - `by`, for a row of ours: the commit that wrote the faulty code.
   - `check`, for a row of ours: what would have shown it before the landing. `found` says that somebody in the batch that wrote the code did know of it then, and the row records it, as its finder and its date show. The others name what was not done: `own-test` (a case next to the ones that the worker wrote), `other-path` (the same program on walk or compiled), `old-new` (the same program on the code before the change), `suite` (a run of a suite that nobody made), `merged` (it shows only with another rung), `none` (nobody could have been expected to look).
   - `by_decision`: the curator's decision, if only a later one makes this a gap and the specification alone would not.
   - `weight`: `wrong` (a wrong answer without a word), `dies`, `refuses` (a valid program), `accepts` (an invalid one), `words` (only a message), `other`.
   - `reach`: `plain` if a program that somebody would write without looking for trouble meets it, such as microGPT, a test or demo of the team's, an example of the specification or an ordinary use of the library. Else `corner`.
   - `leftover`, for a row whose packet names a NEIGHBOUR: true if one rule or mechanism governs both rows, and the neighbour's repair left this case out.
   - `open_because`, for an open row: `decision` (it waits for the curator's), `order` (its turn in PLAN has not come), `hard` (tried, or a design is missing), `unscheduled` (none of these: by the curator's decision P-180 a row is no place to leave a defect), `done` (the gap is gone on `main` today: name the run that shows it, since the row will be closed on your word).
   - `seen`: the two or three lines of output, or the lines of code, that carry the answers.

Write each row's object as one line into the file of your message when you finish the row, so that a stop loses nothing. If the file has lines already, go on after them. Change nothing else, and commit nothing: a later stage of the same run commits the whole folder.
