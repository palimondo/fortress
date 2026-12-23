<!-- Climb batch 6.5b: one rung's kill by a program's name ended another rung's two measuring runs. -->
- 2026-09-29 10:52:17 UTC, climb batch 6.5b, two rungs at work. `explorations/reviews/batch-6.5b-review.md:236`: "rung V ran `ps -eo pid,args | grep -E 'count-run.sh|mg-run.sh|p-edit|mg-edit' | awk '{print $1}' | xargs -r kill`, to stop its own edit pass".
- `:237`: "E's two base passes, at 368 and 96 of 444 files, 'ended without an exit line ... the cause was not found'". Rung E renamed its runner and started again at 11:04.
- Noticed: the loss within 12 minutes, by rung E; the cause only by the review after the batch.
- The same run: load 8 to 36; V's edit pass 74.5 minutes against 25.3; a test cut at its 600 s limit (R-532); E's count stage cut at 900 s at its first try.
- Guard: commit 3428426bc2, `fortress-repo`'s `session.md`, "Stopping processes": by process id, and only under one's own tree. A rule, not a tool.
- Came back in another form on 2026-12-07 (2026-12-07-stop-on-a-false-hang.md).
