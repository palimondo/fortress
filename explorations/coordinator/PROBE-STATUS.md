<!-- The state of the probe session's branches, kept by that session on the branch probe/session (PROBE-SESSION.md, section 5): one line for each branch. -->

# Probe session: state

Session `session_01DVPMEiwBWTwQy19cfnL7dd`. Base of every branch: `e9d133a8ee`. Run 2 landed on `main` at 15:17 UTC (`edd573470`); the first four merge that commit before they are done, and the others are cut from it. Base builds in the container: `/home/user/fortress-base-main` at that commit, and for the first four `/home/user/fortress-base44b`. No leftover edits were in the container, so there is no `wip/second-session-october`. The workers' common brief: `PROBE-WORKER.md` beside this file.

States: waiting, running, ready to merge.

The curator, 2026-12-24: send a push notification (the PushNotification tool) whenever something is needed from the curator.

| branch | pieces | state | brings | leaves open |
|---|---|---|---|---|
| `probe/entry` | probe 1; 2, 3, design of 9 | **ready to merge**, 19:51 UTC, at `de8742fc4`, holds main's `edd573470` | Pieces 2 and 3 whole: the checker keeps the chosen declaration on method calls, field reads and assignments; `Entry.java` says in which JVM method a declaration's code stands. Steps 1 to 3 of piece 9 too. Closes R-1489, R-1717, R-1696 (plain traits), R-1013, R-537, R-594, half of R-1420, and two defects without a row, one a silent wrong choice. Library class files unchanged; the oracle differs in 6 jars, all by R-1696. The rest of piece 9 is a design with steps, section 5.2 | Take its commits together, never without `aa35f09d9`. Meets `probe/class-plan` in one place of `CodeGen.java` and `probe/native-node` in three generated files (section 1 says how). R-1421 is a patch beside the report, for the rungs of pieces 5 and 10. Three draft rows, F-473 to correct |
| `probe/class-plan` | probe 2; design of 10 | running since 13:50 UTC; the comparing patch pushed. The switch itself, beyond the brief, is built on `probe/class-plan-switch` (18:34), its byte comparison runs; the report is open |  |  |
| `probe/native-node` | probe 5; 7, design of 16 | **ready to merge**, 17:42 UTC, at `29218222d`, holds main's `edd573470` | Piece 7 whole: a native operation is a tree node, one table and one rule for its types, `BuiltinPrimitiveRewriter` and the copies gone; class files unchanged. Closes R-865, R-884, R-885, R-886, R-849, R-883, half of R-877. Piece 16 as a design, its core tried in a scratch build. Its report: section 2 for the rung, 8 for the record | One sentence of P-58 is out of date (the inner step): tell the curator. One draft row (`import java` with a boxed Java class). For piece 16: a program's own binding at `Char` to a helper that gives any int is no longer range-checked; the curator should see that before the rung lands |
| `probe/tree-check` | probe 6; the check that counts, the causes for 13 | **ready to merge**, 20:09 UTC, at `fc94a6f82`, holds main's `edd573470` | Piece 6 whole: `TreeCheck.java` walks the tree after the check and after the desugaring, ten rules, refuses 375 of 390 pairs of rule and kind, lists 15 as open with their causes. A typecase has the join of its arms' types; closes R-1479. The count with its tool (`tools/tree-check/`). Piece 13 as a design with a prototype patch (R-1012, R-1480, R-1690, R-1691, R-1010) | With `probe/entry` merged, three lines of `TreeCheck.java` do not compile until section 8's replacement goes in. Causes 6 and 7 (a block at a wider type than its value) must be repaired before the unboxing; piece 13 does it. Two draft rows, corrections to R-1481, R-1489, R-1690, F-377 |
| `probe/place-and-form` | probe 4; design of 14 | running since 19:51 UTC, tries its code on `probe/entry` |  |  |
| `probe/one-evaluator` | 4 | running since 17:42 UTC, cut from `edd573470` |  |  |
| `probe/runtime-alone` | 5 | running since 20:09 UTC, cut from `edd573470` |  |  |
| `probe/all-errors` | 1 | waiting for a lane | | |
| `probe/class-check-gate` | the class check in the gate | waiting for a lane | | |
| `probe/facts-fields` | 18 | waiting for a lane | | |
| `probe/dead-code` | 8 | waiting for a lane | | |

**Safety copies.** At each check-in the session pushes the workers' uncommitted trees to `wip/second-session-snap-<name>` (its script: `tmp/snap.sh` in its container). They are for a lost container only. Never merge one; when a branch is ready, its copy is worth nothing.
