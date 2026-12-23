<!-- Climb batch 27: a run started with no look at the disk, and the hours in which every write failed. -->
- 2026-11-07, climb batch 27, eight rungs. `explorations/reviews/batch-27-review.md:172`: "No `df` was taken at the launch". The first reading in the run was 416M at 08:08 UTC. At 08:32 rung A's distance stage died, "No space left on device" (`:98`). At 08:38 rungs S and T never started: "Disk full ... 0 MB free". Skeptic N's transcript, made at 08:40:03, stayed empty. "From then to 10:45 the disk stayed between 31M and 443M free."
- Lost: about 0.42M tokens of launches; rung N landed with no skeptic's check; the run's journal had two results run together in one line; rung C ran no stage; the first gate stopped at its own disk check.
- Not red anywhere: rung A's distance stage died and no verdict changed for it.
- Noticed: by the agents at once; by the coordinator, who freed the disk, from 10:45, over two hours later.
- Cause: a rung's tree grew to 296M to 1.1G, where 206 MB had been planned.
- Guard: commit 3ef9a5fc94, the script's first stage measures the disk and stops the run under 1.5 GB a rung and 4 GB for the main tree (`climb-batch-workflow.js:453`, `:2200-2235`).
- Its gap: a resumed run takes the disk's reading from its journal. Climb batch 42d's resume of 2026-12-22 carried 26.5 GB; the disk had 9.8 GB.
