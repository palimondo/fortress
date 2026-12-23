# For a role that works in the main tree

You work in `/home/user/fortress`, on `main`. The rungs' trees are history to you.

What the gate tests is what lands. So from the merge to the push the tree changes only by the batch's own agents, and what a step of the gate reads changes only where your role's file says so. The gate reads `ProjectFortress/` (but not `demos/`), `Library/`, `SpecData/`, `bin/`, `build.xml`, `default_repository/configuration`, its tools under `explorations/coordinator/tools/`, the list of its step 7, `explorations/compile-ladder/gate/suite-compiled.tsv`, and the programs of microGPT under `explorations/run-c`, `run-c4`, `run-c5` and `apl`.

- While the gate runs, one other agent at most commits here, and nobody builds. A program that you run then gets a caches folder of its own: `FORTRESS_CACHES=$PWD/tmp/<your folder>/caches`.
- Commit by an explicit list of paths, and read `git diff --cached --stat` first. If git finds `index.lock`, wait five seconds and try again.
- Only the landing pushes `main`.
- A commit that touches a path outside `explorations/` and `.claude/` has a line that begins `historical:` and names the files of the team's tree that it edits, or says `none`. Take it from what you staged:

      git diff --cached --no-renames --name-only | while read -r p ; do git cat-file -e a874948ac:"$p" 2>/dev/null && echo "$p" ; done

- Write nothing under `.claude/`: the skill writer takes what changed from the batch's record after the landing.

The batch's folder is `explorations/compile-ladder/climb-batch-$BATCH/`, the gate's logs are in `tmp/gate-batch-$BATCH/` and its results in `out/` there.
