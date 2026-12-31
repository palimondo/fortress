<!-- The state of the probe session's branches, kept by that session on the branch probe/session: the four probes of 31 December 2026, one line for each branch with its state, what it brings and what it leaves open. The state of the ten pieces of December stands in this file's history, up to 20e12f0815. -->

# Probe session: state

Session `session_01DVPMEiwBWTwQy19cfnL7dd`. The brief: `probes-2026-12-31/README.md`. Every branch starts from `d1bbbfa4ca`; the base build is `/home/user/fortress-base-probes`.

Begun on 31 December 2026, 10:00 UTC, at the curator's word of 09:21 UTC: "we can let it probe multiple things as we did before. So I'd like this probing work to continue in parallel with our process consolidation here."

**Done to begin:** nothing lay uncommitted in the container. Two local scratch branches of December are pushed as `wip/second-session-scratch-together-batch45` and `wip/second-session-scratch-together-with-run1`; never merge one. `main` at `1afb4f6bcc` is merged into `probe/session`. The December worktrees are removed, each clean and pushed.

States: design, design stands, building, with the reader, ready.

| branch | state | brings | leaves open |
|---|---|---|---|
| `probe/takes` | design stands, building, since 11:00 UTC on 31 December | one value that says what a declaration takes: how many values, of which types, under which condition; four rungs, the first of them with no change of a verdict | R-1544, a decision not taken: the team's own tests declare a pair that the rule refuses; 11 of the 32 rows stay, with reasons; a last commit for four rows needs `dispatch` too |
| `probe/dispatch` | design stands, building, since 10:36 UTC on 31 December | one answer, made at compile time, to when a declaration may run and at which static arguments | four decisions not taken, one on P-48: what `T` becomes in the library's `APPCOV`; its conditions and numbers of values wait for the code of `takes` |
| `probe/members` | design stands, building the methods, since 10:52 UTC on 31 December | one table of the methods that a type has, read by the checks, the calls and the code generator; then object expressions, a rung of its own | R-773: which members a conditional `extends` scopes, a decision not taken |
| `probe/test-tracks` | building, since 10:06 UTC on 31 December |  |  |

**Safety copies.** Uncommitted trees go to `wip/second-session-snap-<name>`, for a lost container only. Never merge one.
