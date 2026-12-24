<!-- The state of the probe session's branches, kept by that session on the branch probe/session (PROBE-SESSION.md, section 5): one line for each branch. -->

# Probe session: state

Session `session_01DVPMEiwBWTwQy19cfnL7dd`. Base of every branch: `e9d133a8ee`. Run 2 landed on `main` at 15:17 UTC (`edd573470`); the first four merge that commit before they are done, and the others are cut from it. Base builds in the container: `/home/user/fortress-base-main` at that commit, and for the first four `/home/user/fortress-base44b`. No leftover edits were in the container, so there is no `wip/second-session-october`. The workers' common brief: `PROBE-WORKER.md` beside this file.

States: waiting, running, ready to merge.

The curator, 2026-12-24: send a push notification (the PushNotification tool) whenever something is needed from the curator.

| branch | pieces | state | brings | leaves open |
|---|---|---|---|---|
| `probe/entry` | probe 1; 2, 3, design of 9 | running since 13:50 UTC; pieces 2 and 3 committed and pushed (14:32, 15:44), the design of 9 is open | | |
| `probe/class-plan` | probe 2; design of 10 | running since 13:50 UTC; the comparing patch pushed, main merged; the design is open | | |
| `probe/native-node` | probe 5; 7, design of 16 | running since 13:50 UTC; piece 7 committed 15:23, main merged, its proof runs | | |
| `probe/tree-check` | probe 6; the check that counts, the causes for 13 | running since 13:50 UTC; piece 6 committed 15:42, main merged, the final count runs | | |
| `probe/place-and-form` | probe 4; design of 14 | waiting for `probe/entry` | | |
| `probe/one-evaluator` | 4 | waiting for a lane | | |
| `probe/runtime-alone` | 5 | waiting for a lane | | |
| `probe/all-errors` | 1 | waiting for a lane | | |
| `probe/class-check-gate` | the class check in the gate | waiting for a lane | | |
| `probe/facts-fields` | 18 | waiting for a lane | | |
| `probe/dead-code` | 8 | waiting for a lane | | |

**Safety copies.** At each check-in the session pushes the workers' uncommitted trees to `wip/second-session-snap-<name>` (its script: `tmp/snap.sh` in its container). They are for a lost container only. Never merge one; when a branch is ready, its copy is worth nothing.
