<!-- The state of the probe session's branches, kept by that session on the branch probe/session: the four probes of 31 December 2026, one line for each branch with its state, what it brings and what it leaves open. The state of the ten pieces of December stands in this file's history, up to 20e12f0815. -->

# Probe session: state

Session `session_01DVPMEiwBWTwQy19cfnL7dd`. The brief: `probes-2026-12-31/README.md`. Every branch starts from `d1bbbfa4ca`; the base build is `/home/user/fortress-base-probes`.

Begun on 31 December 2026, 10:00 UTC, at the curator's word of 09:21 UTC: "we can let it probe multiple things as we did before. So I'd like this probing work to continue in parallel with our process consolidation here."

**Done to begin:** nothing lay uncommitted in the container. Two local scratch branches of December are pushed as `wip/second-session-scratch-together-batch45` and `wip/second-session-scratch-together-with-run1`; never merge one. `main` at `af50d1038c` is merged into `probe/session`. The December worktrees are removed, each clean and pushed.

States: design, design stands, building, with the reader, ready.

| branch | state | brings | leaves open |
|---|---|---|---|
| `probe/takes` | building: rung 1 pushed (`b914c5fbdd`, `c99bc08940`, no class file differs), rung 2 being built, 31 December, 12:25 UTC | one value that says what a declaration takes: how many values, of which types, under which condition; four rungs, the first of them with no change of a verdict | R-1544, a decision not taken: the team's own tests declare a pair that the rule refuses; 11 of the 32 rows stay, with reasons; a last commit for four rows needs `dispatch` too |
| `probe/dispatch` | design stands, building, since 10:36 UTC on 31 December | one answer, made at compile time, to when a declaration may run and at which static arguments | four decisions not taken, one on P-48: what `T` becomes in the library's `APPCOV`; its conditions and numbers of values wait for the code of `takes` |
| `probe/members` | the methods rung is built (`d944027a41`) and waits for its reader; the object expressions being built, 31 December, 13:07 UTC | one table of the methods that a type has, read by the checks, the calls and the code generator: 15 rows end, 4 of 4,132 class files differ, each explained; then object expressions, a rung of its own | R-773: which members a conditional `extends` scopes, tried one way as a patch in the report, with what it refuses; R-77 and R-78 stay by P-60 |
| `probe/test-tracks` | with the reader, since 12:30 UTC on 31 December; built at `bdbf32c9ff` | three rungs: 26 failures that are gone become plain tests; the compiled tracks read the one library, all five green (3,367 cases); a key of a test file that nothing reads fails the test (R-1153, R-1560). `turn.py` takes them on a later `main` | `testFast` lasts about 21 to 25 minutes in place of 18, an estimate; R-462 is settled by the sources, a small library rung that nobody has built; items 663, 667 and 692 wait for the curator |

## What the reports have to carry

Found by the designs of 31 December, each to stand in the probe's report or `record.md` before its branch is called ready. I look for each of them there. Until then this is its home.

For the curator, through the coordinating session, as decisions not taken:

- `dispatch`: P-48 at the library's `APPCOV`, with a list comprehension that was run (on the held list of `main`). A generic arm with as many static parameters as the call, of which nothing fixes one: by position as P-45 lines them up, or the bound by P-48; built by position, as today. The declaration that the static call chose, at the checker's instance or at the bound (R-538). A size that nothing fixes (R-446).
- `members`: which members a conditional `extends` scopes (R-773; on the held list of `main`).
- `takes`: the pair of methods that the Return Type Rule refuses (R-1544; on the held list of `main`). That a varargs declaration takes a pair as two values before it takes it as one is settled by the specification ("most specific"), and is no decision.

Draft rows, the program run first:

- `dispatch`: a generic function runs at a type that does not satisfy its own bound, on both paths, without an error (`trial/FBound.fss`). Walk's half stays open after the probe.
- `dispatch`: walk is the wrong one at edge case V5, `DeVarargsBesideGenericOne`: that is R-1505, no new row.
- `takes`: walk dies at `cnt(xs: (String, ZZ32)...)` with one pair (`programs/RPairToVarargs.fss`), unless it is R-1723's half.
- `takes`: R-1510's sentence on walk is stale.

**Safety copies.** Uncommitted trees go to `wip/second-session-snap-<name>`, for a lost container only. Never merge one.
