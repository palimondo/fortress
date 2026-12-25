<!-- What the launch of climb batch 46 needs, for a coordinating session that remembers nothing. Written by the planner on 25 December 2026, 13:55 UTC, when everything but the launch was done and the launch was on hold by the curator's word ("Don't launch yet.", 13:50 UTC). -->

# The launch of climb batch 46

**Everything is prepared, and no run has been started. It waits for the curator's word.** The record of the batch is `explorations/coordinator/CLIMB-BATCH-46.md`, the manual `explorations/coordinator/climb-batch-workflow.md`.

| | |
|---|---|
| the base | `ad3f58c981ff0788c7bb004e361166e5c62dc1c6` |
| the launch commit | `6eebadc6baf28eb1c992636e6371734e7a913f1b` |
| the base build | `/home/user/fortress-base46`, at the base, both libraries, clean; a trial seed at the base and one at the start of rung C, and a run of the old code, worked |
| the starts of the rungs | `origin/wip/climb-batch-46-stack`, last commit `3442966af2`; the script holds their hashes |
| estimate | 10 to 13 hours from the launch to the landing, 12 to 13M tokens written, not quite 5 % of a week |

## The call

    Workflow({scriptPath: '/home/user/fortress/explorations/coordinator/climb-batch-workflow.js',
              args: {"base": "ad3f58c981ff0788c7bb004e361166e5c62dc1c6", "baseBuild": "/home/user/fortress-base46"}})

`args` is an object, not a string. A dry run of the committed script with these very args, with stand-ins for the agents, passed the script's own checks: nine rungs, four at a time, in the order M C F E P J A S R.

## Before the call

1. **The curator's word.** His go of 13:45 UTC is held by his "Don't launch yet." of 13:50.
2. **The effort.** The run inherits the session's. If it is lower than `xhigh`, ask him with the go (the `coordinator` skill, `references/batch.md`).
3. **No code has reached `main` since the base.** This prints nothing:

        git fetch -q origin && git diff --stat ad3f58c981 origin/main -- . ':!explorations' ':!docs' ':!.claude'

   If it prints something, the base is out of date: see "If the base has to be made anew".
4. **The script is the launch's.** `git diff --stat 6eebadc6ba -- explorations/coordinator/climb-batch-workflow.js explorations/coordinator/batch-roles` shows what has changed since, best nothing. After a change, `node explorations/coordinator/tools/workflow-scenarios.js` ends with `problems: 0`.
5. **The disk.** `df -P /home/user`: the script stops under 17.5 G. At 13:53 UTC 23.9 G were free. Climb batch 45 started thirteen rungs with 23.8 G, but the caches of the rungs F and C grow, so more is better.
6. **The machine is quiet.** Nobody builds or runs a suite, and `git status --porcelain` is empty in `/home/user/fortress`.
7. **The base build is there:** `git -C /home/user/fortress-base46 status --porcelain` prints nothing, and its `HEAD` is the base.
8. **The page tells that a run is in progress.** This step was left out of the launch commit, since it would not have been true during the hold. Run it, commit the two files that it names, and push:

        python3 explorations/coordinator/tools/revival-page/update.py --running 46 --rungs 9

9. If he wants a `/clear`, it comes before the call: only the session that starts a run can resume it.

## Right after the call

- The run's ID and its task's ID go into `BOOT.md` and into the check-in file `<scratchpad>/batch46/checkins.txt`, and the check-ins are armed, 45 minutes apart. Each runs `explorations/coordinator/tools/run-status.sh <run ID>`.
- From the launch to the landing nobody edits the `fortress-repo` skill, and no code goes on `main`. From the gather on, nobody writes in the main tree at all.

## A resume

The same session, the same script, the same `args`, and `resumeFromRunId`. The steps are in the manual, "A resume". The script of the launch, if the working copy has changed:

    git show 6eebadc6ba:explorations/coordinator/climb-batch-workflow.js

- `node explorations/coordinator/tools/workflow-replay.js <run ID>` says before it which finished agents would work again.
- **If a piece near the bottom is refused, the run stops before the gather,** when more than half of the rungs would be withheld. Read its `JUDGE.md`, have it mended on its branch, and resume with `"mended": ["<rung>"]` beside the two args. Or resume with `"gatherAnyway": true`, and the approved ones land alone. No other rung depends on F or on C, so each of these two can drop out alone.

## If the base has to be made anew

When code has reached `main`, or the container was lost:

- **A lost container, and `main` without new code:** `git fetch origin wip/climb-batch-46-stack`, then the base build again at the same base, by the manual, "Before the launch", step 2, about 5 minutes. The script stays as it is.
- **New code on `main`:** the base is then `main`'s head. Build it, change `args.base`, and make the block again. The commands start in the main tree:

        M=explorations/compile-ladder/plan-46/manifest
        python3 -B $M/stack46.py --push       # problems 0; a difference that it finds is the new code's
        python3 -B $M/lists46.py              # problems 0
        python3 -B $M/gen46.py                # open places: 0
        node $M/check46.js --write            # problems 0
        node explorations/coordinator/tools/workflow-scenarios.js

  Then a new launch commit. `check46.js` also asks that the folder `explorations/compile-ladder/climb-batch-46/` does not exist yet, so nobody makes it before the run does.

## Open, and known at the launch

- No whole gate has seen the last tree of the stack. The batch's own is the first. What ran on it is in `before-the-launch.md`.
- Four rare defects that the reader of rung M found stay as expected failures. They stand in section 5 of the record, item 14, for the next planning. Their four rows are entered when the batch records.
- After the record had been merged, one sentence came into the text that every agent reads: P-212 is the target for the checker's speed, and a skeptic reports by it. No agent times anything for it.
- What the gate should show, and what is not red: the record, "The gate, and what it should show".
