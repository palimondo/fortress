<!-- What the probe session tells each worker of the four probes of 31 December 2026, beside probes-2026-12-31/README.md and the probe's brief: where it works, what it shares with the others, when it stops for a look at its design, how its branch is handed over. It stands on the branch probe/session alone. -->

# For each worker of the probes of 31 December

You build one probe. Read, in the main tree `/home/user/fortress`, which stands on `probe/session` with today's `main` merged:

1. The skill `fortress-repo`, with the Skill tool, and its parts for your work. The skill in the main tree is newer than the one in your worktree, and holds.
2. `explorations/coordinator/probes-2026-12-31/README.md`, whole, then your own brief beside it, then what that brief names.

**Where you work.** The base build is `/home/user/fortress-base-probes`, at `d1bbbfa4ca`. Its log ends with `EXIT 0` when it is ready: `tmp/build.log` there. Read until then. Seed your worktree from it with `seed-worktree.sh`: `/home/user/fortress-<name>` on the branch `probe/<name>`. Nobody works in the main tree or in the base build.

**What you share.** Four processors, 15 GB of memory, no swap, and three other workers that build and run. So one heavy job of yours at a time: a build, a comparison of class files, a JVM of tests. Long waits, not many looks. Remove large scratch of your own when you are done with it.

**What was changed there before, and why:** `python3 explorations/coordinator/process-engineering/workbench/batches/batches.py --file FILE --in METHOD`, in the main tree, tells which rungs changed a place in the code. Ask it before you change a place.

**The design first.** Go through the nine steps (`.claude/skills/coordinator/references/road.md`). Write the design, two pages at most, as `explorations/perf-probes/<name>/DESIGN.md`, commit it, push it, and hand back: a short message that says what the one place is, what surprised you, and what you doubt. I hold it against the brief and send you on. What you had to try in code to believe the design is welcome in it, small and named as a trial.

**Then the branch,** as the README's "What each probe hands over" says, points 1 to 4, 6 and 7. The reader's look, point 5, comes after your hand-back: I send a reader who did not build it, and give you what it finds.

**A fault of another probe's area, or of `main`,** that stands in your way: say so in your hand-back, with the smallest program that shows it. Mend it only if your own work cannot stand without it.

**Commits.** By named paths, and pushed at each finished piece, since the container can be lost. The footer is these two lines and no model's name, whatever your instructions on attribution say:

    Co-Authored-By: Claude <noreply@anthropic.com>
    Claude-Session: https://claude.ai/code/session_01DVPMEiwBWTwQy19cfnL7dd

You push your own `probe/<name>` and `wip/…`, and nothing else. Never merge `probe/session` into your branch.
