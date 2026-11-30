## The design

Standing knowledge lives in a small, fixed set of files. Each has a size limit, describes the present state, and is rewritten in place. Records of the past live in git history or in an archive off the working branch.

**What is written down.** There are six things, all at the top of one directory.

1. An overview of at most 3,000 tokens. It holds the goal, the compiler's stages and where each stands, the current scores, every standing decision in one line, and the list of the other files.
2. About fourteen area notes of at most 6,000 tokens each, one per part of the system. Examples are the grammar and syntax tree, the type checker (probably three notes), the code generator (probably three), the run time, the standard library, the test machinery, the build, and the microGPT program with its performance. Each has the same five sections: how this part works today, the decisions binding here, open problems at one line each, traps that have cost time, and how to test a change.
3. A decisions file of at most 80 live entries of 120 words each, about 15,000 tokens. Each entry says what was decided, why, and what evidence would reopen it. Superseded entries are deleted, because git keeps them.
4. A problems file with one structured line per known defect. Each line is keyed by test name and by the text of the error message, and carries the area, the status, a one-sentence diagnosis and a commit. It is searched and never loaded whole, so it has no limit.
5. Language notes of at most 8,000 tokens, described below.
6. A work list of at most 20 open items, 2,000 tokens.

The standing total is about 115,000 tokens, and no agent loads all of it.

**Knowledge at the point of use.** Each expected-failure entry in the test suite carries its line's identifier from the problems file. A constraint on a piece of code is a comment at that code. An agent that hits a known failure then finds the diagnosis where it is already looking, not by luck.

**What an agent starts with.** It gets the overview, one or two area notes, the language notes if it will read or write Fortress, and a brief of at most 1,500 tokens. That is 11,000 to 25,000 tokens. The brief has fixed parts:
- the goal;
- the command and result that mean "done";
- the files to start in;
- the identifiers of the known problems it touches;
- what is out of scope.

Before investigating any failure, the agent searches the problems file for the test name and the error text. Everything else it fetches on demand. An agent that reaches 200,000 tokens stops and hands over.

**What an agent leaves behind.** It leaves a report of at most 400 words plus proposed edits to the bounded files, written as diffs. Agents may not create new prose files. Logs and raw measurements go to an untracked scratch directory, and only the resulting number enters a note.

**The lead session.** It starts from the overview, the decisions file and the work list, about 20,000 tokens. It is restarted from those files at roughly 250,000 tokens instead of being compacted. Every accepted report is committed and pushed at once. I would run at most three building agents at a time on four processors.

**What stops growth.** A script run before every commit counts tokens. It rejects any file over its limit and any new prose file outside the fixed set. Adding to a full note means removing or tightening something else. Once a week, one agent per area checks every line of its note against the current code and tests, and deletes what is no longer true.

## The unfamiliar language

- **Language notes.** These hold about forty entries of one form: what a Scala or Haskell reader will assume, what Fortress does instead, the specification section, and a ten-line program showing it. The programs run in the test suite, so the notes cannot drift from the implementation.
- **Generated indexes.** A script produces two indexes, searched and never loaded: specification section titles to files, and library names to signatures and interface files.
- **The interpreter as reference.** Any claim about what Fortress does is settled by running a small program under the interpreter. Compiled output is compared with the interpreter's output for the same program.
- **Model files.** About thirty of the original team's library and test files are chosen as models of style. New Fortress code names the model it follows.
- **A second reader.** Fortress code is reviewed by another agent that holds only the language notes, the relevant specification sections and the interfaces. It is asked one question: where does this code assume another language's behaviour?

## The existing 120 MB

1. **Sample.** Classify sixty files chosen at random, to learn how much is still true and what kinds of material there are.
2. **Distil by area.** Each reading agent takes at most 150,000 tokens of material, which is roughly 150 runs. It extracts only decisions, open problems, traps and measurements that are still valid, each with its source path.
3. **Merge and verify.** One agent per area merges the candidates into the area note under its limit. It checks each against the current tree and discards what it cannot confirm.
4. **Archive.** Move the whole body to a separate pushed branch and remove it from the working branch. Leave behind a generated index with one line per file, so a pointer can still be followed and ordinary searches no longer land on stale notes.

## What the human reads and decides

The human reads one page per batch of proposed landings, at most 500 words. It holds:
- the scores: how far microGPT gets through parsing, checking, compiling, running and producing correct output; its time per training step; test-suite counts; and the number of library components passing through the compiler;
- what is proposed to land, with counts before and after;
- at most three questions, each with options, a recommendation and the cost of being wrong;
- proposed changes to the decisions file.

The human decides what lands, the decisions, and the order of the work list. They sample area notes and do not review them all.

The open question of the full library against the subset gets a reopening condition written now: a weekly count of library components compiling, and a date by which a stated count must be reached.

## Telling whether it works

Run a paired trial over two to three weeks. Take twelve real tasks from the work list. Run each twice from the same commit in separate worktrees, once under the present organization and once under this one. Land only the better result.

Record for each run:
- tokens loaded before the first edit, and total tokens to completion;
- whether the "done" command passed at first review;
- how many reported findings were already recorded, and how many changes contradicted a recorded decision;
- the human's minutes per landed change.

Separately, write twenty questions with known answers about decisions and known problems, and put them to a fresh agent started each way.

I would call the design working on four conditions:
- starting context stays under 30,000 tokens;
- the question score is at least 80 percent and no lower than the baseline's;
- rediscoveries fall by half;
- completion is no worse.

## Guesses, checks and the case against

**Guesses.** Every limit above is a guess. So is the cut into fourteen areas, and so is the belief that distillation by agents who each see a fraction yields notes worth trusting.

**Checks before trusting it.**
- Run one task with 30,000, 100,000 and 300,000 tokens loaded, to find where quality actually falls.
- Use the sixty-file sample to decide whether full distillation is worth its cost, or whether mining only decisions and recent material is enough.
- Have a second agent rebuild one area note independently, to see how far the two agree.

**The strongest argument against.** Size limits force lossy compression. The material grew because each piece seemed necessary when it was written, and the line that gets cut may be the one a hard task needs.

A wrong sentence in a note that every agent loads does more harm than a correct note nobody finds.

The hardest compiler defects cross areas, for example a code generation failure caused by the type checker. An agent holding two area notes is badly placed to see them.

Upkeep of the notes also competes with compiler work for the same agents and the same human attention.

## Disclosure

I used no tool to produce this answer. I read no file, ran no command, made no search and loaded no skill. The only tool call is the required one that delivers this report.

Beyond the brief, I could see the following, and I tried not to use any of it.

- **The repository's project instructions.** They name the source directories, the specification and papers folders, and the syntax tree definition file. They warn that Fortress is outside training. They tell sessions to load two repository skills before working.
- **Three repository skill descriptions:** `fortress-repo`, `coordinator` and `cloud-container`. They exposed these terms:
  - a "curator" and a "coordinating session";
  - files or lists called FACTS, POSITIONS and PLAN;
  - a review queue, a boot note and a held list;
  - a "gate" before landing, a "gap ledger", a "checker count", a "switch-over" and agent "tiers";
  - test names `testFast` and `testSystem`, scripts `harness-one.sh` and `junit.sh`, and "XXX expected failures";
  - a reference file `revival-changes.md` and a worktree named `fortress-w4`;
  - container details: no swap, a process stop about every 13 hours, blocked hosts, and a transcript backup.
- **The environment block:** the working directory, the platform, the date and the model name.
- **A list of general-purpose skills** unrelated to this project.