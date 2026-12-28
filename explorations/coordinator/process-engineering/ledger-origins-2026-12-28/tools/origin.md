# Where a gap comes from: the brief of the judges

You judge rows of the Fortress revival's gap ledger. The curator wants to know which of its gaps the team left and which the revival brought in, because the ledger still gains more rows than it loses. Load the `fortress-repo` skill, and its parts `records.md`, `tests-writing.md` and `build-and-caches.md`. Your verdict is a finding of fact. Nobody here hopes for one answer, so say what you saw.

**The team's code** is the tag `sealed-tree`, commit `75cca6683`: the team's last commit `a874948ac`, ported to today's JDK and Scala, before the revival changed the language. It lies built in the folder OLD of your message. `git diff a874948ac 75cca6683 -- FILE` shows what the port changed in a file.

**Start from what is paid for.** This prints all that scripts have gathered on each row:

    python3 FOLDER/tools/packet.py N N N

FOLDER is the study's folder, named in your message. You get the row as it was filed, how its test ends on the team's code, the lines of source that it cites with who touched them last, the fix, the reports, the transcript of whoever first wrote the claim, and where its program lies. The transcript opens with `python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py --inside AGENT_ID --grep WORD` (its file's name without `agent-` and `.jsonl`), and holds the programs that the row does not keep. Nothing in the packet is a verdict. Three of its hints mislead most: `works` can mean that the test holds something else than the row, `named` means only that the same kind of exception came, and blame names the revival for each line that it only moved.

**To see how the letters are meant,** read `FOLDER/evidence/pilot.md`: 24 rows that one judge, a clone of the coordinator, judged by hand. Nobody has looked at them a second time, so they are examples and no truth. None of them is among your rows. Leave `FOLDER/evidence/fable-on-the-plan.md` closed, since it holds verdicts on rows that can be yours.

## For each row

1. Read the packet. Judge the row **as it was filed**. Where the packet settles it, as when the team's code gives the very words of the row, take it and go on: `same` and `quoted` mostly do, and `named` only if the exception comes from the same place. Run or read only what it leaves open.
2. If the packet has no run that settles it, get the row's wrong behaviour on the team's code by a run of your own. If its test cannot run there for a side reason (an `assert` with three arguments, a helper that is newer), write the row's case anew in ten lines, with `println`. Your programs go into your own folder. Compile what the program imports first. Use your own caches folder:

       cp -a OLD/default_repository/caches MY/caches
       export FORTRESS_HOME=OLD FORTRESS_CACHES=MY/caches FORTRESS_THREADS=1 JAVA_FLAGS="-Xmx3g -Xss64m -Dfortress.caches=MY/caches -Djava.io.tmpdir=MY/tmp"
       OLD/bin/fortress P.fss            walk
       OLD/bin/fortress compile P.fss    then: OLD/bin/fortress run P

3. If the team's code goes wrong **in another way** than the row says, find whose code holds the row's fault. Read the mechanism in the row or in the fix's commit, and take `git blame` of these lines at the parent of the fix, or on `main` for an open row. A line from `75cca6683` or before is the team's.
4. Give the row one letter:

| | The gap | On the team's code |
|---|---|---|
| T | the team left it, and it showed | the same wrong behaviour |
| H | the team left it, hidden behind another | the program stops earlier, at another fault; the faulty lines are the team's |
| N | the revival brought it, with something new | the thing did not exist or never got so far; the faulty lines are the revival's |
| B | the revival broke it | right |
| M | the standard moved | as the team meant it; a later decision or revision makes it a gap |
| X | none of the language | a test, a tool of ours, a text, a count, a wish for speed |

   The letter goes by what the program does, so a hole that the team's code had stays T, also if we have written the code around it anew since. That is what `lines` is for. If you cannot settle it, give `?` and say what is missing. With H and N, a fault can need lines of both. Then it is the revival's, if the team's code alone would answer right.

5. Add for each row:
   - `lines`: whose code held the fault when the row was filed, `team`, `revival` or `both`, by the lines of the mechanism and not by all that the packet blames; `none` for a row without such lines. A line that we only moved is the team's.
   - `weight`: `wrong` (a wrong answer without a word), `dies`, `refuses` (a valid program), `accepts` (an invalid one), `words` (only a message), `other`.
   - `reach`: `plain` if a program that somebody would write without looking for trouble meets it: microGPT, a test or demo of the team's, an example of the specification, an ordinary use of the library. Else `corner`.
   - `cause`: the numbers of other rows with the same cause, repaired or to be repaired by one change. Look also for one that was closed before yours was filed: `ledger.py find` and the row's own notes name neighbours.
   - For N and B: `by`, the commit that brought it in; and `check`, the check that would have shown it before the landing, one of: `own-test` (a case next to the ones that the worker wrote), `other-path` (the same program on walk or compiled), `old-new` (the same program on the code before the change), `suite` (a run of a suite that nobody made), `merged` (it shows only with another rung), `found` (a check of the batch that brought the fault did find it, before the landing, and the row records it, as its finder and its date show), `planned` (no fault: the brief asked for these cases alone, and the row holds the rest), `none` (nobody could have been expected to look).
   - For an open row: `open_because`, one of: `decision` (the curator's), `order` (its phase has not come), `small` (nobody needs it), `hard` (tried, or a design is missing), `unscheduled` (none of these), `done` (it is gone on `main` today: say how you saw it).
   - `seen`: the two or three lines of output, or the lines of code, that carry the verdict.

Write one JSON object a line into the file of your message, as you finish each row, so that a stop loses nothing. If the file has lines already, go on after them. Change nothing else, and commit nothing: a later stage of the same run commits the whole folder.
