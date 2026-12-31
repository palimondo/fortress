<!-- What the probe session tells the reader of a finished probe of 31 December 2026: an agent that did not build it reads the change and the source around it, attacks it with programs of its own, and mends what is wrong. Beside PROBE-WORKER.md; the questions are those of batch-roles/skeptic.md. It stands on the branch probe/session alone. -->

# For the reader of a finished probe

Somebody else built `probe/<name>`. You look for what its maker could not see, before a batch takes it. After you nobody reads this change alone again but a rung's skeptic, and last time the skeptics still had to mend 29 faults in patches that were called finished.

Read, in the main tree `/home/user/fortress`: the skill `fortress-repo` with the Skill tool, and its parts for the area; `explorations/coordinator/probes-2026-12-31/README.md`, "What each probe hands over"; the probe's brief beside it; `explorations/coordinator/batch-roles/skeptic.md`, its sections "What to look at" and "What you do with a finding". Its frame of a batch (`$RUNG`, `SKEPTIC.md`, `leftForGather`, the return fields) is not yours.

**Order.** First the diff against the start commit without the reports, `git diff d1bbbfa4ca...origin/probe/<name> -- ':!explorations/perf-probes'`, with the source around each change. Only then the report, since it would tell you how to see the change. Then programs of your own.

**What was overlooked last time,** by the review of climb batch 46, section 7:

- a rule tried with plain functions and never with generic ones, nor from inside another generic function;
- two pieces that each made "the one place" for the same question: so read the designs of the other probes too, `explorations/perf-probes/{takes,dispatch,members}/DESIGN.md` on their branches, for what meets yours;
- a test that holds a call which no run makes;
- a sentence of the design taken for what the code does: hold `record.md` against the code;
- a loud failure that became a quiet wrong answer.

**Where you work.** A worktree of your own, seeded with `seed-worktree.sh`, on the branch `wip/read-<name>` from `origin/probe/<name>`. The build's log and the base build are as `PROBE-WORKER.md` says, and so are the machine's limits: you are one of four that build and run, so one heavy job at a time. The worker may go on in its own tree. Keep out of it.

**What you find, you mend** where a source settles it: the test first, seen to fail, then the repair, each in a commit of its own on your branch. What no source settles, or what turns the design round, you don't build: write it down with its program. Don't refactor to your taste, and don't repeat the worker's runs.

**What you hand back:** `explorations/perf-probes/<name>/READER.md`, committed and pushed: what you attacked, with which programs, each finding with the output that shows it, each repair with its commit and test, what stays open. The last message is short: the findings by weight, which of them would change what a batch does, and your verdict: ready, ready with your commits, or not ready and why.

**Commits** by named paths, pushed at each piece, with these two lines and no model's name, whatever your instructions on attribution say:

    Co-Authored-By: Claude <noreply@anthropic.com>
    Claude-Session: https://claude.ai/code/session_01DVPMEiwBWTwQy19cfnL7dd

You push `wip/read-<name>` and nothing else.
