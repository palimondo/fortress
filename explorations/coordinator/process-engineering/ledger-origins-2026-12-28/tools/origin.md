# Whose bug is it: the brief of the judges

You judge rows of the Fortress revival's gap ledger. Fortress is a language that a team at Sun Labs left unfinished in 2012, and agents have gone on with it since. The ledger holds the known gaps, and it went from 306 open rows to 618 in under three months. The curator, who directs the revival, wants fewer bugs before the work on speed begins. So he wants to see where our way of working is too loose: which bugs are our own, what would have caught them, and where we worked right beside a known gap and left it.

**First learn what a gap and a row are.** Load the `fortress-repo` skill, and read its part `records.md`, "The gap ledger". FOLDER is the study's folder, named in your message.

## What you say of each row

**Is it a bug, or is something missing?** The two ask for different work. A missing thing waits for somebody to begin it: nobody has built it, or the code itself refuses it with a message that it isn't built yet. It is counted by itself and is nobody's bug. A bug sits in work that somebody has done. Whoever wrote that code left a hole in it, and a program that falls into the hole isn't told. These holes are what the curator is after. So code that is there for a thing and passes over a case, dies at it or answers wrongly has a bug, and "the check was never built for this case" describes the bug. A row can also be about neither, but about a wrong test, tool or text.

**Whose bug is it?** The line with the bug decides. If it stands as the team wrote it, it's theirs, also where we have moved it. If we wrote or changed it, it's ours. That's the curator's rule: "We wrote it, it has a bug in it, it's ours", and "Theirs is only bug in the original code." An excuse would hide a place where we have to work better, so there is none. A wrong test, tool or text has a writer in the same way.

**Did we work beside it and leave it?** The ledger exists so that whoever works at a place knows what is broken there and mends it. The packet lists each commit of ours that changed the method around the gap while its row was open. Read what each of them did there, and answer for every one, so that none is lost without a word:
- `kept`: they worked there, knew of the row, and left the gap with a reason. Give the reason.
- `missed`: they worked there, and nobody in that change dealt with the row, though it was on file.
- `elsewhere`: their work didn't touch the place. Say in a few words why not, such as a rename, or a method that the script took for the place and that isn't.

The list comes from a script that sees only the places which the row cites. So add a commit that it doesn't have if you find one that worked at the place, or whose section or report took up the row and left it.

## The original code

It is the commit `75cca6683`: the team's last commit, ported to today's Java, before we changed the language. It lies built in the folder OLD of your message.

## For each row

1. **Read what is on file.** Scripts have gathered it, so that nobody pays for it twice:

       python3 FOLDER/tools/packet.py N N N

   Take some five rows at a time, or the output is cut. It prints the row as it was filed, how its test ends on the original code, the lines of source that it cites with who touched them last, its fix, the reports, who worked beside it, and the transcript in which the gap was found. `python3 /home/user/fortress/.claude/skills/coordinator/scripts/workbench.py --inside AGENT_ID --grep WORD` searches that transcript: the ID is its file's name without `agent-` and `.jsonl`. None of this is a verdict yet. The script names whoever touched a line last, and many lines of the team's we have only moved.
2. **Find the line with the bug,** as the code stood when the row was filed. The row, its fix or a report names the mechanism. Then see in `git blame` and `git log -p`, or in OLD, whose line that is.
3. **Run a program on the original code where reading leaves you in doubt.** Work in your own folder, MY:

       cp -a OLD/default_repository/caches MY/caches; mkdir -p MY/tmp
       unset JAVA_TOOL_OPTIONS; export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
       export FORTRESS_HOME=OLD FORTRESS_CACHES=MY/caches FORTRESS_THREADS=1 JAVA_FLAGS="-Xmx3g -Xss64m -Dfortress.caches=MY/caches -Djava.io.tmpdir=MY/tmp"
       OLD/bin/fortress P.fss            under the interpreter
       OLD/bin/fortress compile P.fss    then: OLD/bin/fortress run P

   Many tests of today don't run there for a side reason, such as an `assert` with three arguments. Then write the row's case anew in ten lines, with `println`.
4. **Write the row down** as one line of JSON in the file of your message, as soon as you are done with it, so that a stop loses nothing:
   - `n`: the row's number. `kind`: `bug`, `missing`, or `aside` for a wrong test, tool or text. `whose`: `theirs` or `ours`, for a bug and for an `aside`.
   - `seen`: what shows it, for a reader who will look: the file and the line, whose it is and by which commit, and the output of a run if you made one. In one to three sentences.
   - `beside`: a list with an object for each commit that the packet lists, and for those that you add; `[]` if there is none. `commit`, `how` (`kept`, `missed` or `elsewhere`), `briefed` (true if the change's briefing or section named the row), and `why`: the reason in one sentence, for `missed` what the change did there.
   - `check`, for a bug of ours: which check would have shown it before the landing. `found`: one did, and the row records it, as its finder and its date tell. `own-test`: a case next to those that the worker wrote. `other-path`: the same program on the other path, interpreter or compiler. `old-new`: the same program on the code before the change. `suite`: a suite that nobody ran. `merged`: it shows only together with another change of the batch. `none`: no check could have been expected to.
   - `open_because`, for a row that is still open: `decision` (it waits for one of the curator's), `order` (its turn in the plan has not come), `hard` (somebody tried, or a design is missing), `unplanned` (nobody has planned its repair), `done` (the gap is gone on `main` today: name the run that shows it, since the row will be closed on your word).
   - `leftover`, for a row whose packet names a NEIGHBOUR: true if the neighbour's repair should have covered this row too, because one rule governs both.

If the file has lines already, go on after them. Leave the rest of FOLDER's `evidence/` closed: some of it holds verdicts on rows that can be yours. Change nothing else, and commit nothing: a later stage of the same study commits the whole folder.
