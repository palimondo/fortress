# The build and the caches that each worker's worktree needs, 2 and 3 October 2026

## My page, written before I opened the account

**What brought it up.** On the evening of 2 October batch 8 was running, and the curator asked why its skeptics (the workers who check a rung with fresh eyes) took so many tokens and so long (3a4d69a9). A Fable judgement answered that 18% of a skeptic went into two rebuilds, to see the test fail on the old code and pass on the new (68ab8387). The curator had never asked for that: the skeptic was to read in the worker's transcript that the test came first (076eb294). The coordinator found that the curator's recorded position said so already, and that the synthesis of the post-mortem of 29 September had written the opposite (8ce7c488). One use of the old code was real: batch 8's skeptic of rung Q had found a defect by running its own programs on old and new code. So the old code was to be built once per batch, before the launch, and shared by all skeptics, who build nothing (8ce7c488, "Fuck yes" d4aef4b6, c23c86c4, 9bb0d5a7).

**How it widened.** The curator was sure of having asked for this long ago (4369c355). The coordinator first found only two hints and admitted that on 30 September it had said a cache cannot be shared between worktrees (244a72e8). At 19:27 the curator named the mechanism: a script that copies the cache and adjusts whatever has the path built in, so that every rung starts from one build. "I want to eliminate all waste of this type" (fbc4de1e). A search of the talk confirmed them: they had asked since 27 August, and on 17 September had answered "Duh!" to seeding a worktree by copying a built tree (f9a8e576). The curator then said: try the clone; if it fails, pay the 145 seconds, in parallel at the start; find out what must be cleared after an edit or a failed build; do this first after batch 8 (0e7a05a9, 76533aca). The curator approved the night's order and went to bed (4226846c, bcce7cd3).

**What was built that night.** `build-cache-exploration.md` and `tools/seed-worktree.sh` (fc81949e8, 21:04): a worktree is seeded in 2 to 3 seconds. The cache files are renamed to the hash of the new path, the path inside them is rewritten, and the dates are set after the checkout. Nothing is rebuilt, results are equal, and the copy never reads the base. The exploration also gave the rules after an edit: compiling one's own program never rebuilds a library component, so compile the edited component; after Java or Scala, `ant compileAll`, which deletes the caches, then the library in its order; never wipe. Batch 8 had repeated 107 minutes of work. The batch script took it all in at 21:30 (c5d3bd401), with a rule that the gate runs again after a repair only if code changed. Batch 9 ran on it: builds fell from 35 to 16, and no skeptic built (88075c41, 2bf44c2c).

**3 October: why so late?** The curator asked where the experiment "that broke the caching" could be read (73deb7df); there was none, only finding 2 of a review of 17 September (a01019cd). The curator wanted to know why the models gave up, whether today's would, and a rule from it (0bb1bb35). Three studies followed, now in `process-engineering/cache-sharing.md`. The archaeology: an Opus 5 worker measured that a plain copy is cold and wrote "cannot"; its coordinator said "at all"; everyone after repeated it, and the probe that the curator had asked for died and was never run again (42ba5abc). The blinded test: Opus and Fable, given the tree of 17 September, the hash fact and the goal, both found the translation in about 15 minutes, so the failure was one of process; the brief gave the goal, so it does not show that they would raise it unasked (95b6948e, a36cfad8, 42ba5abc). The price: 245 of 425 builds in 18 runs were avoidable, 7.3 hours but only 0.87M tokens (ce46f356). The saving is time, not tokens; the coordinator had to say so when the curator expected batch 10 to be cheaper (9b3164a3, ab431e79).

**The two turns at the end.** The coordinator presented "one shared base build with a private cache folder" as something not done yet. The curator was angry: "We built exactly just this design before the compaction" (219e4357). The coordinator had misdescribed it; only the way an old-code run gets its private cache was new. The position was rewritten to state the whole design (5d123d66, fe6bf4f66). An hour later the curator asked for the better variant as the standard, though it saves only seconds: "machine empathy" (a4feba64). It was built at 06:48 (5b0a82d97, 946c5dcf): `tools/old-fortress.sh` runs the old code from the base build with a private copy of its caches (0.04 s and 36 MB, against 3 s and 206 MB). Seeded worktrees take the base's file dates, so the first Java rebuild takes 77 s instead of 143. This also mended a defect of the first seed: a branch whose Java already differed from the base silently ran the base's classes. Keeping the caches through a rebuild was turned down, as unsafe for most rungs.

**What was left open.** The change to the batch script waited for batch 10's landing, so that batch 11 would be the first to use it. Batch 10 ran on the first seed, with 11 builds and none for the base, since a probe had already made it. The rule on engineering taste (try to engineer around an obstacle and price its recurring cost before calling it impossible) was promised as a draft (42ba5abc), and I saw no draft in these two days. On 4 October the topic went on with `global.map` (61b6d214 to dd5230ed), outside the days named. Since December the caches are named by content, so the renaming is history; the single base build, the seed and `old-fortress.sh` still stand.

## The account held against it

I checked the account's figures and claims against the talk, the four reports it names, the reviews of batches 8 and 9, the engineer's brief and the commits. I found no false statement about the two days. Its commits and workers are what it says they are. What follows is about what it leaves out, what has gone stale, and what belongs elsewhere.

**1. It lacks how often the curator had asked, and what became of each question.** This is the weightiest gap for both readers. The account says that sharing a build "had been the aim from the start" and that the aim "had been lost". The archaeology lists nine signals from the curator, from 27 August to 2 October, and most were answered more narrowly than they were meant (42ba5abc, `cache-sharing.md` section 1). The account names two of these moments, the probe that died and the talk of 30 September. It leaves out:
- 27 August: the curator asked not to rebuild from source each time.
- 17 September: the wish to reuse the cached library was heard as a question about when a cache goes stale.
- 17 September: the "Duh!" to seeding a worktree by copying a built tree got no answer.
- 2 October: the curator asked "haven't I said that already?" and "am I dreaming" (4369c355), and the coordinator first found only two hints (244a72e8).

Somebody who was there remembers this evening as the one on which they had to prove that they had asked. Somebody who was not there learns that a sentence in the record went unchecked. They do not learn the second lesson: a question that the curator keeps repeating has probably been answered too narrowly.

**2. It does not say that the method has changed since.** The first field says "now one base build, copied in 3 seconds by seed-worktree.sh, which renames the cache files". `method` says in the present tense that the script renames each file and rewrites the path inside. Since 24 December the script does neither, because a cache entry is named by the content it was made from (7ab68ae34c, and the script's header). Since 25 December `ant compileAll` empties no cache (13c2345128). `after_an_edit` is in the past tense, but nothing says that the rules differ today. A worker with a cache problem would look for a translation step that is gone, or compile the library where it is no longer needed. The base build, the seed, the copied file dates and `old-fortress.sh` still stand. One sentence would do: what still holds, what does not, and that the skill `fortress-repo` (`worktrees.md`, `build-and-caches.md`) has today's rules.

**3. It lacks the curator's reason for wanting the cheaper way.** The account says only that the curator "wanted the better way as the standard". The coordinator had just called the difference "a few seconds and some disk space, not a design change" (5d123d66). The curator answered that this was the point: "machine empathy", and "if it's better, then let's use it" (a4feba64). "I want to eliminate all waste of this type. Where we are re-executing stuff for no reason" (fbc4de1e) is missing too. The whole account has no sentence in the curator's words. Without the reason, a later coordinator weighs three seconds against the cost of a change and leaves it.

**4. It carries matter of another topic, the scope and cost of the skeptic.** This is:
- in `not_taken`, the fate of the four added checks;
- in `outcome`, the tokens of first and second skeptics, the two refusals of batch 9 with their 0.73M, and the new rule for when a skeptic may refuse;
- in `course`, the detail of the two commands for the transcript.

The beginning does belong, since the builds were found through the skeptics. The rest takes up most of `outcome` and hides its main result: 35 builds became 16, and the gain was time.

**5. It stops before batch 10, which landed within these days** (3 October, 11:00). That batch ran on the same design with 11 builds and none for its base, since a probe had already built it. Its one repeated build was the gate building the tree that the gather had just built, as in batch 9. The account counts that one build for batch 9 but does not say which it was. A reader who wants to save the next build needs exactly this.

**6. One rule is short by a case that costs time.** `after_an_edit` says that the remedy was "each time to compile the edited component". After an edit to the interface of one of the four root apis, the whole library had to be compiled, about 100 seconds (`build-cache-exploration.md` section 2). This weighs little, since the rules have changed anyway.

**What it has better than my page.**
- It shows how a true measurement became "at all", then a line in the script, then "can take neither", and why nobody doubted it: the reason stood beside the claim, and 18 workers read it without being asked. This is its best part.
- It explains why the dates matter as much as the names, down to the 0.85 seconds.
- It says why links, hard links and keeping the caches were rejected. That saves the next engineer the attempt.
- It says what made the engineer's brief work: the curator's words, the facts on file, what nobody had measured, and a fallback.
- It keeps the two ideas that nobody followed up. My page has neither.
- It states the limit of the blinded test as plainly as the source does.

## Verdict

**Would somebody who was there find the days again?** Yes, in their events and their order: the question about the skeptics, Fable's judgement, the curator's correction, the script by night, the inquiry next morning, and the objection to "not done yet". They would miss their own part in it: the repeated asking, the anger at having to prove it, and the reason why seconds count.

**What would somebody with the like work do differently?** They would build a state once and copy it. They would keep the old code at hand without a build. They would read in a transcript what somebody has already run. When the record says "cannot", they would look for what was measured, try to get around it, and reckon the cost over all repetitions. They would expect time from such a saving, not tokens. They would not learn to hear a repeated question as a sign of a wrong answer, and they might take the renaming of cache files for today's practice.

**Grade: 4.** It is correct, and its central lesson is well told. It needs the curator's repeated question and reason, a sentence on what holds today, and less about skeptics.

**What in its build brought the faults about, as far as I can see.**
- `course` follows the reports, which tell what workers found. What the curator said appears only as an ID under `from`, so their words and reasons drop out.
- `outcome` and `not_taken` seem to gather all that changed in the batch script and all that the review of batch 9 measured, where the topic was only the builds.
- The account ends with its days and has no place for what became of the matter later, yet its first field says "now".
- The account is long, some 2,200 words, and `course` is nearly half of it. The lesson about "cannot" is told in two places there, once for each search, and a reader has to join them.
