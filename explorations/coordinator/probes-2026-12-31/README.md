<!-- For the probe session: the four probes of 31 December 2026, each the ground for a rung that pulls one decision of the compiler into one place. What has changed since 25 December, how to begin and from which commit, where the probes meet, what each branch hands over, how it reports. Its briefs: takes.md, dispatch.md, members.md, test-tracks.md; the programs that go wrong: programs/. By an Opus worker for the coordinating session. -->

# The probes of 31 December

For the probe session, "Fortress Revival 🔙🆙". The curator wants the probing to go on beside the process work of the coordinating session: "we can let it probe multiple things as we did before".

You work as on 24 December: you build probes, and you do not coordinate the project. Of your old brief `PROBE-SESSION.md`, on your branch `probe/session`, section 4 still holds, what you leave alone, and from section 5 the check-ins every 45 minutes. This file takes the place of the rest, and of `PROBE-WORKER.md`.

| brief | branch | what it settles |
|---|---|---|
| `takes.md` | `probe/takes` | what a function takes: how many values, for which static arguments, under which condition. In the checker, 32 rows |
| `dispatch.md` | `probe/dispatch` | when the running program may run a function. 24 rows, 11 of them wrong without an error |
| `members.md` | `probe/members` | which methods a value has, an object expression too. 20 rows |
| `test-tracks.md` | `probe/test-tracks` | the compiled tests read the new library: a tried change becomes a finished patch |

They can run side by side. None waits for the curator, and none for another.

## What has changed since 25 December

- **Your ten pieces are on `main`,** landed on 26 December as climb batch 46. Read `../../reviews/batch-46-review.md`: its part for the curator, and section 4, what the compiler still decides in more than one place.
- **Before that landing, two readers who had not built the pieces found eight faults that these had brought,** six of them wrong answers without an error (`../CLIMB-BATCH-46.md`, section 1). So a reader now belongs to each probe, below.
- **No line of Java, Scala or the library has changed since,** only tests, tools and the record.
- **How the next work is chosen:** P-213, with P-205 as it reads now. A rung starts where one place in the code is the root of several gaps, pulls it together, and a probe proves it first.
- **Where these roots come from:** `../../reviews/roots-2026-12-31/REPORT.md`, all of it, with `evidence/places.md` and `evidence/groups.md`. That the gaps come from spread decisions is the curator's assumption, and it holds for about half of them. Its sizes are read, not tried.
- **The skills were written anew.** Load `fortress-repo` and `coordinator` from the merged tree, not from memory. New in them for you: `records.md` comes before any use of the record; the test of a repaired gap stays in the suite, in the file of its family; the program of a new row is run before the row is drafted. Since 31 December the coordinator skill says what a second session is for, in "The standing goal": one session decides, and the others hand it their finished branches. You need its `references/delegating.md`, and `references/road.md` for the nine steps.

## To begin

1. `git fetch origin`. What lies uncommitted in your container: look at it, commit it on a branch `wip/…`, push it.
2. On `probe/session`: `git merge origin/main`. One conflict is known, `.claude/hooks/after-compaction.sh`: keep your own text for the main session and let it name this README, and take `main`'s text for the agents.
3. Your backup, as `PROBE-SESSION.md`, section 1, steps 3 and 5 say: it writes to `transcripts-probes` and to nothing else.
4. The disk: remove your own worktrees and base builds of December, after a look that each branch is pushed. If the container is a new one, the `cloud-container` skill says how to set it up.
5. **Every branch starts from `d1bbbfa4ca`.** Its code is climb batch 46's (`3602d96624`), with some tests and tools more. Make one base build of it, `/home/user/fortress-base-probes`, by `fortress-repo`'s `references/worktrees.md`, and seed the worktrees from it.
6. Start the four, on Opus at `xhigh`. Each worker reads this file and its brief in your main tree, since the start commit is older than both.

**The machine:** four processors, 15 GB of memory, no swap. So at most four workers that build or run programs, a reader who runs programs among them, and each of them with one heavy job at a time: a build, a comparison of class files, a JVM of tests. `test-tracks` will be done first. Its place is then free for the readers.

## Where two probes meet

- **`takes` and `dispatch`** both have to know how a declaration reads at three values, as a tuple, with its condition. This is to be said in one place for both, and `takes` makes that place. Before either builds, the two write down what they need of it, and you see to it that it is one thing. Until it is there, `dispatch` works on what the tree has.
- **`takes` and `members`** both change `useful/STypesUtil.scala`, `AbstractMethodChecker` and `OverloadingChecker`. `members` builds on today's code. Whoever is ready second fits the change onto the first.
- **`test-tracks`** changes which library `compiler_tests/` is compiled against. So the others see their new tests pass against both.
- When two branches that meet are ready, put one on the other on `probe/together-2`, build it, and run the tests of both, as you did with `probe/together-45b`.

## What each probe hands over

**First the design, then the code.** A worker goes through the nine steps and writes the design on two pages at most: the one place, what it answers, who asks it, what becomes of each place that decides today, and what of the team's idea it carries. You hold it against the brief before it is built whole. A choice that the record leaves open and that binds others goes into the report as a decision not taken, with its ways, and the work goes on with the rest.

**Then the branch, so that a rung only has to apply it.** Your patches in climb batch 46 were finished, and still the skeptics mended 29 faults in them, and cost more than the workers (the batch's review, section 6). So the looking belongs before the hand-over. What shortens a rung (`../batch-roles/rung-patch.md`; `../../reviews/prebuilt-rungs-2026-12-23/REPORT.md`, section 6):

1. Whole pieces only. Half a patch saves nothing. If a probe is more than one rung, each has its own commits and can land without the next.
2. For each rung two commits: the tests alone, then the code with the deletion of what it replaces. The report quotes how each test fails on the start commit.
3. The search for the gated programs that hold a changed construct, done, with the list of what ran and what did not.
4. The comparison of the class files of both libraries, each difference named and explained. Every expected failure of `compiler_tests/` and `one_library_tests/` run once on the final code, and those promoted that pass now.
5. **A reader's look.** An agent that did not build it reads the diff and the source around it, and writes programs that the report does not have. The batch's review, section 7, says what was overlooked last time: a rule tried with plain functions and never with generic ones, and two pieces that each made "the one place" for the same question. What the reader finds is mended before you call the branch ready.
6. `record.md` beside the report: the rows that end, with their tests; new rows as drafts without numbers; the facts, decisions and sentences of the skills that are no longer true. A fact says what the code does, not what the design wanted. For each piece of the team's that goes, where its idea lives on (P-210).
7. The report, `../../perf-probes/<name>/REPORT.md`: first what the branch brings and how a rung takes it, then what is left open.

Both paths have to answer alike (P-209), so each program runs under the interpreter too. No gate, no timing for speed, and no whole suite, but for the tracks of `test-tracks`. No clean build and no emptied cache (P-211): what only works after one is a defect to report.

## How you report

- `PROBE-STATUS.md` on `probe/session`, begun anew: a line for each branch with its state, what it brings and what it leaves open. Bring it up to date when a worker or a reader starts and ends, and push it. The coordinating session reads it there: `git show origin/probe/session:explorations/coordinator/PROBE-STATUS.md`.
- If you can send the coordinating session (`session_01AmiXNpJxQ6TBwec4vJZHDB`) a message, one line when a design stands and when a branch is ready. It may not be able to write to you. What it wants to change stands then in this folder on `main`, so fetch `main` at each check-in and look here.
- To the curator: short, plain sentences without codes, and a push notification when something is needed.
- You land nothing on `main`, and write nothing in the record: no fact, decision, row, plan, INDEX or skill. You push `probe/…`, `wip/…` and `transcripts-probes`.
- The footer of a commit: `Co-Authored-By: Claude <noreply@anthropic.com>` and `Claude-Session:` with your own session's link.
