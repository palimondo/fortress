<!-- The lens over the building work, "batches": what each batch was about, what is different in Fortress since each rung, and in which part, file and method it lies, from the first changes of August 2026 to climb batch 46; how to ask it, with ten real questions and how well it answered them; how a later batch gets in by one command after its landing; how it was made, tried and checked; why it lies in the repository; what is weak. -->

# What was changed in Fortress, from a batch down to the sources

**What it is for.** The curator, on 31 December 2026: "What was the theme of the batch in a compressed form, so that you do not need to go to its report, because the report is a mix of things." And: "if you want to efficiently answer a question like what changes were done to the interpreter, or what changed in the compiler, you need to be able to quickly pull the relevant things into context". So this holds the work since August in levels, each with a way down to the next.

**The levels**
1. **A part of Fortress in a month:** at most eight lines, each with the rungs that it rests on. The parts: front end, interpreter, checker, code generator, run time, library, prelude, specification, tests, tools, model program.
2. **The batch:** its theme in one line, what it was for, what came of it, what it left open.
3. **The change:** a rung brings one to ten. Each has a line for a list, one to four sentences on what is different and what was so before, its effect, on which path it shows, the files and methods that carry it, topics, the ledger rows that it closes, and the earlier work of ours that it mends, replaces or finishes.
4. **The sources:** the commits, all files and methods, tests, rows opened and closed, facts, decisions, the sections of the plan, the record and the report.

## Asking

    B=explorations/coordinator/process-engineering/workbench/batches/batches.py
    python3 $B                                      the batches, a line each
    python3 $B 31                                   one batch
    python3 $B 31/K                                 one rung, down to its sources, and what later came back to it
    python3 $B --parts interpreter --from 2026-10   a part of Fortress, month by month
    python3 $B --part checker numeral               the changes in a part that fit a word; --long gives their sentences
    python3 $B --file CodeGen.java --in 'evalArg'   who changed a method, and why each time
    python3 $B --ties mends                         what repaired an earlier change of ours

`--help` has the filters: words, part, topic, effect, path, dates, batches. They can be joined. Begin with `--parts` for a wide question and with `--file` for a place in the code. To find by a word, leave `--part` out if the first answer looks thin: a change lies in the parts of its files, and a matter of the checker can be settled in the front end.

**Ten questions,** each held against an answer looked up by hand in git and in the records: `evidence/ten-questions.md`.

## After a landing

    python3 explorations/coordinator/process-engineering/workbench/batches/read.py --add

It takes in every commit of `main` that changes the original tree and that the lens lacks, asks the readers for these alone, and writes `lens/`. It takes some minutes and costs 3 to 6 dollars for a batch of ten rungs, about a tenth of a point of the week. Then look at `batches.py <N>`, and commit `lens/` by path. The command commits nothing.

**Its place in the landing** (coordinator skill, `references/batch.md`, "The landing"): after step 5, the record landing, and before step 6. By then the batch's `RECORD.md`, its closed rows and the review stand on `main`, and the batch's lines are taken from them. Nothing waits for it. If it is forgotten once, the next call takes both batches in.

A rung is found by the table in its `RECORD.md`, or by the message of its commit ("Climb batch 47, rung M"). `join.py --check` says whether every commit has its place.

## How it is made

- **`join.py`, a script:** the commits of each rung, its files, the methods that hold the changed lines, whose earlier lines it rewrote (git blame), and where the record speaks of it. `early.json` names by hand the commits of the first rungs, whose records have no table.
- **`read.py`, the readers,** by sessions without tools. The first (Sonnet, medium) gets the plan's section, the worker's report, the record and the diff, by `reader-rung.md`. The second (Opus, high) holds each entry against the diff and mends it, by `mender.md`. A third (Opus, low) writes the lines of the batch and of the parts from the entries, by `reader-batch.md` and `reader-part.md`. A script checks every answer: the files are of the diff, the rows and the copied words stand in the sources, no tie leads to later work.
- **`batches.py`** stores nothing. The state of a ledger row it reads from the ledger, when asked.
- **`test_batches.py`** tests the script half, the checks and the stored lens.
- **`lens/faults.json`,** once, by `join.py --faults`: which of our commits wrote the faulty lines of the ledger's rows. It rests on the study of the gaps (`../../ledger-origins-2026-12-28/`) and ends on 29 December.

## Why it lies in the repository, and not with the other lenses

The lenses beside the conversation are tied to it by the IDs of its records (REQUIREMENTS 14), and `workbench.py --put` refuses what isn't. This one says nothing about the talk. It is tied to commits, rungs, files and rows, and all of these lie on `main`. Here every worker and planner has it in their own tree, a commit carries it with the landing that it describes, and git shows what changed in it. The way to the talk is short all the same: `workbench.py --commit HASH` leads from a rung's commit to the messages that name it, and the lens `runs` from a batch to its launch.

## Is it sound?

`evidence/trial.md` has the trial, the instruction as it was mended, the samples and the cost.

- **40 changes drawn at random,** 156 entries, held against their diffs by a session that hadn't written them: 148 are right, 8 say too much in one clause, none is wrong.
- **Every commit** since 18 August that changes the original tree is in the lens once, and every rung that landed has its commit. A test says so.
- **The methods** agree with `git log -L` for the three that were tried: 25 of 25 commits.

## Weak spots

- **It says what changed, and not how things stand.** An entry speaks of its day, and "still fails" may have been mended since. What holds today, FACTS and the ledger say. A rung's page lists what later came back to it, as far as a source or git shows it.
- **The effect is one word.** A change that repairs a program and gives another answer stands under one of the two. So don't count by it.
- **The part comes from the files.** A matter of the checker that was settled in the front end lies there.
- **Whose fault a rung mended,** the sources say in a third of the cases. The answer by git ends with the rows on file on 29 December.
- **The commits of August** and those beside the batches have no report, so their entries rest on the message and the diff. The import of 18 August, 406 files, was read in part.
- **The lines by part and month** are written anew for the month of a landing. So the text of the running month changes with each.
- **The kind of a rung** ("wall", "one library") is known until climb batch 46, from the study of 31 December. Later batches have none.
