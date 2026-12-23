<!-- Climb batch 38b: the coordinator stopped a run that was working, on a wrong reading that it hung. -->
- 2026-12-07 17:46:41 UTC, climb batch 38b, `explorations/reviews/batch-38b-review.md:1`: the first launch "stopped by TaskStop at 17:46:41 and resumed at 17:46:43"; `:238`: "the two launches the stop killed 0.59M".
- `:285`, process finding 1: "The /clear did not hang the run, and the skill now teaches a stop that kills working agents." The skill had taken the false reading as a rule the same day.
- Guard: that rule of the `coordinator` skill (`delegating.md`) rewritten after the finding.
