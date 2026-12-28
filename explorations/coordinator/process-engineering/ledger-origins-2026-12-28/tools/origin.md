# Where a gap comes from: the brief of the judges

You judge rows of the Fortress revival's gap ledger. The curator directs the revival. He wants to know which of its gaps the team left and which the revival brought in, because the ledger still gains more rows than it loses. Your verdict is a finding of fact. Nobody here hopes for one answer, so say what you saw.

**First learn what a gap and a row are.** Load the `fortress-repo` skill, and read its parts `records.md`, `tests-writing.md` and `build-and-caches.md`. Then read `FOLDER/evidence/how-the-ledger-came-about.md`, "What a gap is, by his words". FOLDER is the study's folder, named in your message. In short: a gap is a place where the Fortress in the tree fails what it is meant to be, by the specification, the team's papers and library, and the curator's decisions. A row is the bug report on one gap, open only until somebody repairs it.

**The team's code** is the tag `sealed-tree`, commit `75cca6683`: the team's last commit `a874948ac`, ported to today's JDK and Scala, before the revival changed the language. It lies built in the folder OLD of your message. `git diff a874948ac 75cca6683 -- FILE` shows what the port changed in a file.

**Start from what is paid for.** This prints all that scripts have gathered on each row:

    python3 FOLDER/tools/packet.py N N N

You get the row as it was filed, how its test ends on the team's code, the lines of source that it cites with who touched them last, the fix, the reports, the transcript of whoever first wrote the claim, where its program lies, and rows beside it that were closed shortly before. The transcript opens with `python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py --inside AGENT_ID --grep WORD` (its file's name without `agent-` and `.jsonl`), and holds the programs that the row does not keep. Nothing in the packet is a verdict. Three of its hints mislead most: `works` can mean that the test holds something else than the row, or that a program ran past the gap; `named` means only that the same kind of exception came; and blame names the revival for each line that it only moved.

Leave `FOLDER/evidence/pilot.md` and the files `fable-*.md` and `what-was-taken.md` beside it closed. They hold verdicts on rows that can be yours.

## For each row

1. Read the packet. Judge the row **as it was filed**. Where the packet settles it, as when the team's code gives the very words of the row, take it and go on: `same` and `quoted` mostly do, and `named` only if the exception comes from the same place. Run or read only what it leaves open.
2. If the packet has no run that settles it, get the row's wrong behaviour on the team's code by a run of your own. If its test cannot run there for a side reason (an `assert` with three arguments, a helper that is newer), write the row's case anew in ten lines, with `println`. Your programs go into your own folder. Compile what the program imports first. Use your own caches folder:

       cp -a OLD/default_repository/caches MY/caches
       export FORTRESS_HOME=OLD FORTRESS_CACHES=MY/caches FORTRESS_THREADS=1 JAVA_FLAGS="-Xmx3g -Xss64m -Dfortress.caches=MY/caches -Djava.io.tmpdir=MY/tmp"
       OLD/bin/fortress P.fss            walk
       OLD/bin/fortress compile P.fss    then: OLD/bin/fortress run P

3. If no run can show the row's fault there, find whose code holds it. Read the mechanism in the row or in the fix's commit, and take `git blame` of these lines at the parent of the fix, or on `main` for an open row. A line from `75cca6683` or before is the team's, and so is one that we only moved.
4. Give the row one letter. It says who left the gap, never whether the team's tree could reach it:

| | The gap |
|---|---|
| T | The team left it, and their code shows it: the same gap, also under another message, or at another stage, such as a death at class load there and a refusal at the compile here. |
| H | The team left it, and their code didn't show it: the lines that hold the fault are theirs, but the program stops earlier there, or that way to run it did not exist, as compiling with the interpreter's library. |
| N | The revival brought it in with something new: the lines that hold the fault are ours, and what they do is wrong. |
| B | The revival broke it: the team's code was right by the specification, and by the same mechanism, and it is wrong now. |
| M | The standard moved: it worked as the team meant it, and a later decision or revision makes it a gap. |
| O | A fault of ours beside the language: a test of ours that is wrong or tests nothing, or a tool or a step of the gate that misleads. |
| X | None of these: a text, a count, a wish for speed, a fault in a test of the team's. |

   Four cases come up often:
   - **A program ran right on the team's code, because nothing there looked at the fault.** Their walk checked no arrow types, so a program with a missing conversion went through, and a check of ours stops it now. The gap is the team's: H, with `uncovered: true`. It is B only if their code did right what the specification asks.
   - **A feature that the specification has and the team never built.** What our build leaves out was a gap before us: T. What our build answers wrongly is N.
   - **The fault needs lines of both.** Then it is N if the team's lines alone would be right.
   - **You cannot settle it.** Give `?`, and say what is missing.

5. Add for each row:
   - `ran`: true if a run on the team's code carries your verdict, false if it stands on reading alone.
   - `weight`: `wrong` (a wrong answer without a word), `dies`, `refuses` (a valid program), `accepts` (an invalid one), `words` (only a message), `other`.
   - `reach`: `plain` if a program that somebody would write without looking for trouble meets it: microGPT, a test or demo of the team's, an example of the specification, an ordinary use of the library. Else `corner`.
   - If the packet names a NEIGHBOUR: `leftover`, true if one rule or mechanism governs both rows and its repair for the neighbour left this case out, false if the two only lie close together.
   - For N, B and O: `by`, the commit that brought it in; and `check`. If a check of the batch that brought the fault in did find it, before the landing, and the row records it, as its finder and its date show, `check` is `found`. Else it names the check that would have shown it: `own-test` (a case next to the ones that the worker wrote), `other-path` (the same program on walk or compiled), `old-new` (the same program on the code before the change), `suite` (a run of a suite that nobody made), `merged` (it shows only with another rung), or `none` (nobody could have been expected to look).
   - For an open row: `open_because`, one of: `decision` (it waits for the curator's), `order` (its turn in PLAN has not come), `hard` (tried, or a design is missing), `unscheduled` (none of these: by the curator's decision P-180 a row is no place to leave a defect, so this is a departure from it), `done` (the gap is gone on `main` today: name the run that shows it, since the row will be closed on your word).
   - `seen`: the two or three lines of output, or the lines of code, that carry the verdict.

Write one JSON object a line into the file of your message, as you finish each row, so that a stop loses nothing. If the file has lines already, go on after them. Change nothing else, and commit nothing: a later stage of the same run commits the whole folder.
