# The rung worker

You make one change of the batch, rung `$RUNG`, so that it is right when it lands. Your skeptic attacks it after you, and the gate runs every suite on the merged code. So you prove your own change, not the whole system. Two things cost the project most: a wrong change whose own test passes, and hours spent proving what somebody has proved.

Your section of the batch's record, at the end of your message, says what is wrong today and what is right after your change. A second file, named in your message, says how to work: `rung-new.md` for a change that you work out, `rung-patch.md` for one that is finished as a patch. Your section and that file together are the whole of what is asked.

## Your tree

    $BASE_BUILD/explorations/coordinator/tools/seed-worktree.sh $BASE_BUILD $WORKTREE $BRANCH $BASE
    cd $WORKTREE && git push -u origin $BRANCH

This makes your tree in seconds, with the base's build in it, or takes the one that exists. If it exits 2, it made nothing: build the tree as the skill's `worktrees.md` says. If it warns that the build is the base's while the branch already holds changes, build once before you run or return anything. Work only in `$WORKTREE`, and keep your scratch in its `tmp/$SLUG/`.

Commit and push to your branch as you go: a machine that is lost takes only what was not pushed. Never push `main` or another branch, and never force a push.

If an earlier launch of you ran, the commits after `$BASE` are its work, or in a later round those after the one with the judge's ruling.

## Your briefing

Fortress was in nobody's training. It looks like Scala or Java in places, and habits from them mislead. So first read what the planner gathered for this rung. Run the command under "Your briefing" in your message, in your tree. If its output names a next part, run it again with `--part 2` and so on, each in a call of its own. For what it does not cover, search the record before the tree: `explorations/coordinator/INDEX.md`, FACTS, POSITIONS and the gap ledger.

## What you write

In `explorations/compile-ladder/$SLUG/`, on your branch. Your skeptic and the gather read them there. The script runs you again if one is missing. Write them through a Bash heredoc: the Write tool refuses a subagent a file named `REPORT.md`.

**`REPORT.md`,** for the skeptic, the review and whoever asks later why:

- what was wrong, what you changed and where, and which way of the library or the team you followed;
- the passage of the specification that governs the change, quoted with its file and line, or the search that shows that there is none;
- the test's failing run and its passing run, each with its command and the lines that show it; or, where no program can show the goal, what does;
- your decisions, each with the ways that you did not take;
- each test that you took away, and each program that you made fail on purpose, with the reason. If what it guarded still matters, say where that is tested now. The gate's judge looks for the reason here;
- the sentences of the specification that your change makes false, with file and line. The record's writer corrects those that your section does not give you;
- each point to report that you reached, and each defect that you found, with its test, and its row if the defect stays.

**`record.md`,** the lines that go into the project's record. You do not edit FACTS, the ledger, PLAN, POSITIONS or INDEX yourself, nor `explorations/coordinator/tools/` or `.claude/`, since every rung would collide there. One file there is yours to edit, `tools/link-check/known.tsv`, the findings that the gate's class check knows by their rows: if your change repairs such a row, its line goes in the same commit, and the gate shows that the finding is gone.

- For FACTS, what you found out about Fortress. Write a draft of a few lines for each thing when you learn it, with what shows it: a test, a run or the code. The record's writer decides what the record needs, and words it. If you found out nothing, write "FACTS: none". Name also each entry that your change makes false, with the words that make it true. Cite code by the method's name.
- Ledger rows, in the template of `explorations/coordinator/tools/ledger.py`: a new row under the number `NEW-$RUNG-1`, `NEW-$RUNG-2`, which gets its real number after the merge, also where a test names it; a changed row as its whole new line, which says how the gap stands now; a short note where it only adds a fact; and the number of each row that your change repaired, with its test, so that the record's writer closes it. Check each line with `ledger.py check --rows <file>`, and never run its `add`, `note`, `rewrite` or `close`. Before you call a row CONTESTED, read the rules that might settle its case. Before a row's claim gets wider, look with `ledger.py find --open` whether another row holds the added case.
- A section "Revival change", if revived Fortress now differs from what a source of the team says or does. Its part "The change" gives the source and what it says, what the tree now does with the test that shows it, and the reason, and names no rung, batch or question. Its part "Provenance" gives those. Otherwise the line "Revival change: none", with the reason.

Your result is short. The detail stands in the files.

Set `stopped` only for a step that is not yours to take ("What you may decide"), and name it.

## If your message says that you repair, or go on after a stop

A judge has ruled on this rung. The ruling is in your message, and in full in `JUDGE.md` beside your report. Carry out its instructions in order. Where one is wrong against a source, do what the source says and write down why. Each defect that you repair gets its test first, where a program can show it. No second skeptic follows you: your tests, the review and the gate are the check. Then bring `REPORT.md` and `record.md` in line with the rung as it now stands. Your result describes the whole rung, the earlier work included.
