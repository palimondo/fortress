# Where this probe stands

Paused on 25 December at 01:20 UTC, on the word of the session that launched it.

**Finished and shown.** Piece 14 whole, and piece 15's class `Slots`, on `probe/place-and-form-build` at `02d0e62050`, pushed, both libraries built. `REPORT.md` holds the design, the rows and the checks. The programs beside it pass on both libraries, at one thread and at four.

**A question from the session that launched it, half answered.** Does this branch have the two faults that `probe/together` repairs?

- `0dddd369ea`, a pair of a numeral from a function without a declared result: no. Its test `NumeralPairWidened` passes here without that commit, compiled with either library. The test is not on this branch yet.
- `d6866dea77`, a `typecase` whose arms are functions or pairs of different types, called or taken apart where it stands: not known. The checker of this branch still refuses its test `TypecaseArmsLeftAtJoin`, since the type is the raw union. The join comes with `probe/tree-check`.

**Unfinished.**

1. The second fault above.
2. The byte oracle's side of `02d0e62050`, stopped in the atomic programs, and its comparison.
3. The class check on the oracle's two sides.
4. The `JUTest` classes on the last build.
5. The 102 tests of `one_library_tests` that `02d0e62050` can touch. All 367 passed before that commit, and it changes no class file of either library.

**The exact next step.** In a scratch worktree, merge `origin/probe/tree-check` into `probe/place-and-form-build`, build it, and run `TypecaseArmsLeftAtJoin` and `tmp/p/PTcHere.fss`. If they pass, add `NumeralPairWidened` to the build branch and say in the report that the rule makes both commits needless. If they fail, repair `forTypecase` on the build branch. `tmp/p/PUndecl.fss` holds more shapes of the first fault; it passes under walk, and has not compiled yet, since three of its lines take a raw union apart and one prints a value of type `Any`.

Then run what 2 to 5 name, fill section 10 of the report, delete this file, merge `probe/place-and-form` into `probe/place-and-form-build`, and push both.

**Still needed in the container.**

- `/home/user/fortress-place-and-form` and `/home/user/fortress-place-and-form-build`.
- In the second one's `tmp/`: `base` (the old code, built), `oracle` (the base side whole), `oracle-base.log`, `oracle-head-stopped.log`, `s/` (scripts; `oracle-head.sh` runs the oracle without its base side), `env.sh`, `f1.txt` (the 102 tests), `p/` (programs).
