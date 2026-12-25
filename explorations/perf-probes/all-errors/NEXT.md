<!-- Where the work on probe/all-errors stopped, and its next step. Delete this file with the last commit. -->

**Finished and shown** (code at `4e9e77081`): the code, the tests (seen to fail on the old code, 15 pass on the new), the two tools equal to the patched ones on a clean tree and on one with errors, 1,675 programs compiled by both compilers and each difference judged, the merge's conflicts resolved as text. `REPORT.md` holds all of it.

**Unfinished:** the byte oracle (stopped in its base half, nothing found yet), the class check, the unit tests and some of walk's refusals, the merge with `probe/together` as a build with this branch's tests. `REPORT.md` says NOT RUN YET at each place.

**Next step:** `. tmp/env.sh`, then, detached, `explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base-main /home/user/fortress-all-errors /home/user/fortress-all-errors/tmp/oracle` (empty `tmp/oracle` first). No rebuild is needed: the tree's build and both libraries are of `4e9e77081`. Then `ant testOnly` for `DeclarationChoiceJUTest`, `KeptChoiceJUTest`, `ComponentFactsJUTest`; then `ant compileAll` and `library-build.sh` in `tmp/merge`; then fill the report, delete this file, commit, push, hand back.

**Needed in the container:** the worktree `/home/user/fortress-all-errors` with its build and caches; in its `tmp/`: `env.sh`, `commit.sh`, `domerge.sh` and `resolve.py` (the merge), `merge/` (a worktree, detached: `probe/together` `0dddd369e` with this branch merged, seeded, not built), `sk/`, `corpus/*.log`, `eq/`; the base build `/home/user/fortress-base-main`.
