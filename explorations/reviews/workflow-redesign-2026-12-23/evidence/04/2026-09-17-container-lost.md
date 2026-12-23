<!-- The lost container that took four agents' uncommitted work, and the rules of commit and resume that came of it. -->
- 2026-09-17 to 18, the ladder climb and the first parallel run: the container was lost with the uncommitted work of four agents, about 798K tokens. The script and its last stages could not be resumed. `explorations/coordinator/batched-climb-plan.md`, section 3, the revision of 2026-09-18.
- Guard: commit aebca84cf8: every worker commits to a `wip/` branch and pushes as it goes; all stages in one script, since a run can be resumed only in its own session.
- 2026-09-19 07:46:42 UTC, climb batch 1: a message that interrupted the coordinator's turn killed both rungs (`explorations/coordinator/repair-batch-review.md`, part 2).
- The stops since are listed one by one, with their times, in `../03/stops.txt`; their cost is in each batch's review.
