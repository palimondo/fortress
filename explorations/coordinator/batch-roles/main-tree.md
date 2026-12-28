# For a role that works in the main tree

You work in `/home/user/fortress`, on `main`.

The gate's answer holds only for the files that it read. So what a step of the gate reads changes only where your role's file says so. The gate reads `ProjectFortress/` (but not `demos/`), `Library/`, `SpecData/`, `bin/`, `build.xml`, `default_repository/configuration`, its tools under `explorations/coordinator/tools/`, the list of its step 7, `explorations/compile-ladder/gate/suite-compiled.tsv`, and the programs of microGPT under `explorations/run-c`, `run-c4`, `run-c5` and `apl`.

- Once the gather has pushed, others work here too, and commits that are not the batch's come in between. Leave alone a commit or an uncommitted change that is not yours.
- While the gate runs, nobody builds in this tree. A program that you run then gets a caches folder of its own: `FORTRESS_CACHES=$PWD/tmp/<your folder>/caches`.
- Commit by an explicit list of paths, as the skill's `committing.md`, "How to commit", says. If git finds `index.lock`, wait five seconds and try again.
- Push each commit at once, as the skill's `committing.md`, "Pushing", says. The gather and the landing push once, at their end.
- A commit that touches a path outside `explorations/` and `.claude/` has a line that begins `historical:` and names the files of the team's tree that it edits, or says `none`. Take it from what you staged:

      git diff --cached --no-renames --name-only -- <paths> | while read -r p ; do git cat-file -e a874948ac:"$p" 2>/dev/null && echo "$p" ; done

- Write nothing under `.claude/`: the skill writer takes what changed from the batch's record after the landing.

The batch's folder is `explorations/compile-ladder/climb-batch-$BATCH/`, the gate's logs are in `tmp/gate-batch-$BATCH/` and its results in `out/` there.
