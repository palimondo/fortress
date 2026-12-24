<!-- Where each rule of the climb batch workflow, and of the coordinator that runs it, comes from: the rule in a line at file:line, its most direct source, the reason that the source gives, and "no source found" where the trail ends; made on 2026-12-23 for the study of the climb batch workflow. -->

# The rules of the workflow and of its coordinator, and their sources

How to read it. SPEED at the head of a line marks a rule that bears on the length of a run, or on what may run beside what. DIFFERS marks a source that says something else than the rule does. A file:line is that of `main` at `6c7786e3e9`, 2026-12-23.

- "batch.md" and "delegating.md" are `.claude/skills/coordinator/references/`. "Sources N" is line N of `sources.md` beside them.
- "The script" is `explorations/coordinator/climb-batch-workflow.js`, and "the manual" is `climb-batch-workflow.md` beside it. Other paths are under `explorations/`.
- A message is the curator's, by its UTC time. Up to 2026-09-17 the session is `bdff267d`, on the branch `transcripts`. After it, the session is `fe616d40`. To print one: `python3 -B -I explorations/coordinator/curator-profile/show.py 2026-10-02T19:50`. Each call reads all the transcripts, so it takes a minute or more.
- A P-number that `POSITIONS.md` no longer holds was moved into the skills on 2026-10-13. Print its last text with `explorations/coordinator/tools/facts-extract.sh history:P-104`.
- `git log -1 <hash>` prints a commit's message, often the longest account of a reason.

The steps inside the gate, the suites, the builds and the caches are in `rules-of-the-gate-and-builds.md`, beside this file. Here they appear only where the workflow's own text gives a rule on them.

## 0. What surprises, in one place

1. **The checker count runs alone for a rule that no longer exists.** The script (`:1358`) and the manual (`:274`) cite `fortress-repo`'s `records.md`, "Timings and citations", for "a timing that the record keeps runs with nothing beside it". That sentence was cut on 2026-12-18 (`a23e3dd7ef`) at the curator's words of 2026-12-14T15:42:19, which call it folklore. P-206 (2026-12-20) says the same of every timing. See 4.3.
2. **The review beside the gate was not the curator's idea.** A reviewer proposed it on 2026-09-19 (`coordinator/process-decisions-review-1.md:109`). His go was "I am not reading this, but go." (2026-09-19T14:54:15). The first plan had the review before the gate (`coordinator/batched-climb-plan.md`, section 3).
3. **The batch exists to pay for one gate instead of one gate a rung.** The reason is in `coordinator/batched-climb-plan.md`, sections 1 and 9, with his message of 2026-09-17T16:00:47. His latest statement of it is 2026-12-22T13:50:58: "we work in parallel and then amortize the cost of the whole should run only at the end".
4. **The brief of every role still says "two agents running at a time"** (the script `:547`). The script runs four. The commit that made it four says that this line "changes after run 4 lands" (`6f3d58c5d9`). It has not changed.
5. **The rung worker is told that the distance stage takes "about half an hour"** and the count "about 5 minutes" (the script `:596`, `87134b3a2a`, 2026-10-14). At the last landed gate they took 362 s and about 180 s (F-240).
6. **The two suites never run at once** for two reasons in `coordinator/iteration-cost.md`, D-T5 (2026-09-17). One was the CPU: both filled four cores. The other stands: each target deletes the shared folder `ProjectFortress/test-caches` when it starts (`build.xml:1287`, `:1544`).
7. **The gather's clean tree and the freeze of the main tree** were once much wider, from the launch to the push. The curator cut them back: "It was never a problem." (2026-11-07T10:36:53).

## 1. batch.md

### The go (batch.md:38-52)

- SPEED `:40` One batch after another, each on his go, once the one before it has landed. Source: P-121, his messages 2026-09-27T20:28:43 ("carry on running the sequence of batches") and 21:08:22; commit `f250c67ab7`. The standing go ended with phase 3, by his page thread of 2026-11-24 (Sources 457). Reason for the wait on the landing: the record is consolidated first, since workers read it. His words, thirteen times: `coordinator/postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`, 6.1.
- `:41-45` A review of the code that PLAN's next target needs changed, then probes, before the planning. Source: Sources 661 and 664 quote his message of 2026-12-22, 07:1x; `cd1a23e3fe`, `833aebdcb1`. Reason: his wish to spend the time between batches on code quality. `show.py` did not print this message. [Remark, 2026-12-24: it is `48d18d5b-455e-806d`, 07:18:24 UTC. `show.py`'s defect is repaired.]
- `:46` A batch is planned toward PLAN's next target. Source: draft 136, his approval of 2026-12-07, 22:16 (Sources 541-546); `793ed1d85f`. Reason: his decision to put microGPT's slice first had been lost from the work.
- SPEED `:47` A batch is packed with all the well-defined work. Source: 2026-11-07T05:29:27 ("why not include all work that moves us forward in a batch?"); `9cb72aca5b`, `8937a5af09`. Reason: his own words, and the one gate that all rungs share.
- SPEED `:48` The launch fixes the rungs. No run adds one. Source: P-207, 2026-12-22T07:19:21 ("that number of rungs is fixed and not self-extending into next run"). Reason: an endless run is a bad idea. That a find goes to the ledger or to PLAN is the coordinator's reading (Sources 660).
- SPEED `:49` Two rungs share a batch only if the gather can merge their edits. Source: the same message of 2026-11-07 ("if there would be a risk to merge, I'd delay it"). The meaning of "conflict", one file or one declaration, is the coordinator's (Sources 399-400).
- `:50` A question of his takes its default, and the batch launches. Source: P-121 for the overnight case; widened by his messages of 2026-12-20, 10:07 (Sources 667-668; `bb72a64a18`). Reason: evidence settles what it can, and he should not be asked what he lacks the context to answer.
- `:51` Each rung has a `phase`. Source: his message of 2026-12-15, 06:03 (Sources 648); `3c2718950e`.
- `:52` One Fable review of each batch record. Source: 2026-10-14T00:19:13 ("Let Fable review the batches"); first asked for climb batch 4, 2026-09-26T00:44:25.

### The workflow (batch.md:54-67)

- `:56` The script and manual improve between batches. Source: the step of 2026-10-13 (`7b434aae52`), from P-135 (Sources 46). No message found that asks for it in these words.
- `:57-62` A prompt keeps only what is the batch's own. Source: his message of 2026-12-19, 10:2x (Sources 654); `399a56f11f`, `4e796e4987`. Reason: each rule has one place.
- SPEED `:63` Each step uses the fewest workers that it needs. Source: the last sentence of P-122. It is the coordinator's wording. His words there: "showing me that you can be token efficient". The reason is tokens, not time.
- SPEED `:64` The base is built once, by the coordinator, where nobody else works. Every rung is seeded from it. Source: P-104, his messages 2026-10-02T19:27:59 ("mechanically take the latest uh, build and share it between each rung") and 19:50:37; built in `c5d3bd401a`. Reason: "I want to eliminate all waste of this type. Where we are re-executing stuff for no reason." He had asked for the copied cache before: 2026-09-30T11:38:57. The measurement: `coordinator/build-cache-exploration.md`, section 1 (194 s for a build, seconds for a copy).
- SPEED `:65` No stage repeats a build, a suite or a measurement on one code state. Source: P-104, the same two messages.
- `:66` A mission briefing in neutral words, with no questions to answer. Source: P-109; 2026-09-27T07:33:18 ("in-context learning"), 09:07:17 (no "side quests"), 09:12:51 (his name left out).
- `:67` The share of agents that read the briefing. Source: 2026-09-27T06:20:48 ("We need to get back to that level", 80 %). Its count changed on 2026-10-20 (Sources 139), since the first-turn share was 0 by the brief's own order.

### The roles (batch.md:69-74)

- SPEED `:71` The skeptic builds nothing to check, and reads the test's order in the transcript. Source: P-104; 2026-10-02T19:03:23 ("It should not be redoing that work") and 19:09:56; the judgement that he asked for, `coordinator/skeptic-scope-judgement.md`. Before that day the skeptic rebuilt twice.
- SPEED `:71` The one exception: on a change of the checker, the skeptic runs the count stage. Source: P-148, 2026-10-14T19:16:45 ("validated by the skeptic"); `dc06efbbc4`.
- `:72` It checks against the library's way, the ledger, sibling sites and the decisions. Source: P-109; `2bfe8f0555`, 2026-09-27.
- SPEED `:72-73` The skeptic fixes what it finds. A judge rules only on a contested fix, a refusal or a stop. Source: 2026-10-08T20:51:13 ("just allowing Skeptic to, to fix the things that it discovers and then a judge just rules"); `e020159857`. Reason: three refusal chains cost 28 % of climb batch 10 (`coordinator/process-engineering/batch-redesign.md`, section 1; `checking-roles-cost.md`, section 1).
- `:73` A first ruling on Opus, a second on Fable. Source: 2026-09-26T00:44:25 ("Second ruling is for Fable."); `e068a3eaa2`.
- SPEED `:73` A settled fix that reaches a reserved point or an unnamed file is not contested. Source: 2026-10-09T23:35:59 ("Option 1, narrow the rule"); `a1902d0d48`. Reason: six rulings in three batches, about 0.90M, and none reverted a fix.
- SPEED `:74` No comparison of printed output, and no baseline run. Source: P-103, 2026-09-29T18:52:49 and 2026-10-02T15:48:05. Reason: a value that matters belongs in the test. The cost before it: each rung ran the corpus three times.

### The checker count and the distance (batch.md:76-83)

- SPEED `:78` The gate of every batch reports both, and neither turns it red. Source: P-39, 2026-09-26T12:24:01 ("Agreed, option 1"); `d97e1f54a6`. "Every batch until the switch-over" is the coordinator's proposal (Sources 203).
- SPEED `:80` A rung takes the last landed tables as its starting values. Source: P-110, 2026-09-28T07:11:10 ("wasting resources on remeasuring") and 14:31:26 ("Oh, that's no good."). Reason: four rungs had repeated the gate's measurements, 87 minutes.
- SPEED `:81` A rung whose files the two stages do not read runs neither. Source: rule 5 of `3c36c7ba19`, 2026-09-29, from `reviews/batch-N-review.md`, question 4. Ground: F-111.
- `:82` The post-batch review ties each risen row to a rung. Source: `05212ab07f`, 2026-09-29, which moved this check out of the merged-diff review.
- `:83` The review lists the rewritten test lines. Source: his page thread of 2026-11-24 (Sources 459).

### Reserved points and repairs (batch.md:85-91)

- SPEED `:87` A reversible reserved point holds nothing. Source: P-111, 2026-09-27T05:47:44 ("Don't block start of next batches on these.").
- `:88` An output that already varies is a ledger row. Source: 2026-09-26T16:13:08 ("we had a rule too stringent").
- SPEED `:89` A review that still blocks after its repair does not hold a green batch. Source: P-113, 2026-09-29T08:42:05 ("so that we do not stop for petty reasons"); `12d5525d50`. "Once in each run": the coordinator (Sources 677).
- SPEED `:90` A repair runs the gate again only if it changes what the gate reads. Source: P-114, 2026-09-29T08:47:13, 08:52:30 and 08:57:31; `9caac07dac`. Reason: "we have to be weighing costs and benefits". The list of paths that the gate reads came with `c5d3bd401a`, 2026-10-02.
- SPEED `:91` A red gate is not bisected. Source: P-106, 2026-09-17T17:06:41 ("Not that we are doing bisection of commits"). That one repair is the limit is the plan's, not his: `coordinator/batched-climb-plan.md`, section 7, last paragraph.

### While it runs (batch.md:93-99)

- `:95` What a boot reads of a run. Source: the skill's first text (`7b434aae52`). No message found.
- SPEED `:96` Until the gather starts, commit in the main tree as usual. From the gather's start to the push, change nothing there. Source: 2026-11-07T07:17:40 and 10:36:53 ("Just let it write."); `bd7efb95b0`. Reason for the freeze: on 2026-10-20 the coordinator's `e487cec2d` took a rung's change out of the gather's index and pushed it before the gate (Sources 140-141). The clean tree is the gather's own check (the script `:1116`).
- `:96` `origin/main` stays at or behind the main tree's head, and no other tree pushes `main`. Source: the coordinator's proposal and a cold read (Sources 203, 234). Reason: git refuses the commit stage's push otherwise.
- `:97` The check-in file. Source: the cold read of 2026-10-20 (Sources 142).
- `:98` Workers push to their own branches as they go, and commit only what `main` is to hold. Source: P-116, 2026-09-26T01:52:30 ("Protects against container failures"); P-115, 2026-09-29T20:42:23.
- SPEED `:99` A run that a stop or the usage limit ended is resumed. The limit drops no rung. Source: `reviews/batch-7b-review.md`, finding 1; `7438dc0db6`, 2026-09-30. DIFFERS: Sources 50 names P-136, which is his statement on the limit, not this rule.

### The landing (batch.md:101-135)

- `:103` The landing check allows no finding. Source: `coordinator/ledger-health-2026-10-22/REPORT.md`; `c9b5beb36b`. Reason: climb batch 12 landed a row open whose test was promoted.
- SPEED `:105` A held push holds only the push. Steps 1 to 3 go on. Source: the coordinator's rule of 2026-10-20 (Sources 144). Reason: climb batch 20's review and writer waited 2 h 40 min for answers that did not touch them.
- SPEED `:105` Step 4 waits for the push. Source: Sources 307. Reason: the record-landing workflow pushes `main` itself.
- SPEED `:110` The standing go for a held push once the review finds nothing. Source: 2026-11-07T14:14:41 ("Lift it once the review finds nothing against the push."); `c612214922`.
- `:112` The sweep of the agents' to-dos. Source: `coordinator/process-engineering/task-list-archaeology.md` (up to 15 % of the agents' input); 2026-10-20T11:52:00 ("keeping it clean is the simplest thing").
- `:113` Each decision named in one line. Source: his page thread of 2026-11-24 (Sources 461).
- `:114-120` The post-batch review, with its cost in three spans. Source: a review after each batch, 2026-09-28T14:31:26 ("run the conformance review after every batch"); the cost of preparation, 2026-10-14T09:21:27; the spans, Sources 263 and 275.
- `:122-128` The review reports a second decision site. Source: his message of 2026-12-14, 07:56 (Sources 609). Reason: he fears "large spaghetti code".
- SPEED `:129` The record-landing workflow starts after the review is committed, and runs the skill update with no step of the coordinator's between. Source: his messages of 2026-11-03, 06:2x (Sources 247); `9d3ac8badb`. Why after the review: the workflow reads the review as its evidence (`coordinator/tools/record-landing/README.md:1`, `:7`, `:33`).
- `:129` The coordinator judges each new rule that the writer lists. Source: his comment of 2026-11-06, 09:52 (Sources 362).
- `:131` The coordinator reads the commits and names each change of POSITIONS. Source: 2026-10-31, 08:19 (Sources 261).
- `:132-135` The landed rungs go into `rungs.csv`. Source: 2026-12-15, 06:03 (Sources 648).

## 2. delegating.md, as far as it concerns runs, lanes, waits and stops

- SPEED `:102` The tool can start eight agents of a run at once. That is more than the memory carries, so the script sets its lanes. Source: `coordinator/process-engineering/parallel-lanes-2026-12-22.md`, "What eight at once did" (at least 18 processes killed, commands 2 to 4 times slower). Until 2026-12-19 the tool held a run to two (F-195, removed; measured 2026-09-18, `coordinator/batched-climb-plan.md`, section 2).
- SPEED `:102` 3 lanes for a run with rung workers, 4 for skeptics alone. Source: the same note, "The answer". DIFFERS from the script's default of 4 for every run (the script `:427`), which is his word of 2026-12-21, 10:2x (`6f3d58c5d9`; `show.py` did not print it. [Remark, 2026-12-24: it is `a5263a64-468a-8ecd`, 10:27:36 UTC.]). The note says 4 is safe for workers once only two 4 GB JVMs run at a time, and that limit is not built.
- SPEED `:103` The agents of all runs that build are counted together. Source: the cold read of 2026-12-22 (Sources 664). Ground: the one memory limit of 13.35 GiB, in the same note.
- SPEED `:104` The cache serves a first message only when the whole prompt is identical. Source: F-195, measured 2026-09-18 (`coordinator/batched-climb-plan.md`, section 8).
- `:106` `agent()` can return null after an agent delivered its result. Source: F-208; `9ca37fcf48`, climb batch 6.
- `:107` The script is parsed as an async function body. Source: F-209; `2a55fa570d`, 2026-09-28: `node --check` passed a script that the tool refused.
- SPEED `:73` An Agent-tool worker's wait is under 240 s, and the only call of its message. Source: the 240 s, `3e3a5aef69`, after climb batch 25's rung U lost its cache at 270 s (Sources 241). One call in a message, `4d4a4e3975`, after a skeptic of climb batch 42d wrote about 470K again at each request (`fortress-repo`'s `sources.md:2315`). Ground: a subagent's cache lives five minutes (F-204).
- SPEED `:81` Check-ins 45 minutes apart. Source: P-127, 2026-09-28T09:32:30 and, first, 2026-09-26T01:35:11 ("the point of them is to keep KV cache hot"). The commit `9102042ae1` gives the first as 16:56, which the transcript does not bear out.
- `:82` Waits under an hour. Source: the main session's cache lives one hour (F-204).
- `:79-80` A long run outside a batch has an estimate, and is watched. Source: P-105, 2026-10-03T06:26:07 and 06:35:21; `coordinator/process-engineering/p1-cost.md`. Watch no other run: "I don't want the cargo cult of, of, of monitoring here."
- SPEED `:90-91` A run is resumed, never relaunched, with the same script and arguments. Source: F-201 (removed); `coordinator/resume-rule-archaeology.md`, which tells how the opposite rule came about; his challenge of it, 2026-09-27T12:37:13. Reason: a finished agent keeps its result.
- `:92` Resume from a copy as launched if the script has changed. Source: `coordinator/process-engineering/design-batch10-opus.md` (`resumeOrder`). This is why a prompt's text cannot change during a run.
- `:93` A commit stage killed before it committed. Source: the skill's first text (`7b434aae52`), from F-200 and F-201 (Sources 40). No incident is named.
- `:94` A killed gather is resumed on the tree as it left it. Source: `5114bfeceb`, and `79ce113917`, 2026-12-07.
- `:95` Another session cannot resume the run. Source: `172ddabf1`, 2026-09-18 (`resume-rule-archaeology.md`, section 1a).
- `:96` How to tell that an unlisted run still runs. Source: climb batch 38b, 2026-12-07 (Sources 532-539). Reason: a wrong stop cost 0.59M.
- `:97` A killed Agent-tool worker. Source: F-200, and Sources 40.
- `:29-30` Every Opus worker at `xhigh`. Source: his messages of 2026-12-17, 10:01 and 10:02 (Sources 649).
- SPEED `:111-124` A long writing pass runs side by side, nine agents at most. Source: the runs of 2026-10-21 and 22 (Sources 344-346, 664). Nine is the most tried, not a limit found.

## 3. The manual: its rules that batch.md and delegating.md do not hold

The manual names its own evidence for most rules. Each finding of a review that is cited below was opened, and it says what the manual gives it for.

### The manifest, the scatter and the disk

- SPEED `:27` The worker expected to take longest starts first. Source: `coordinator/process-decisions-review-1.md:97-111`; `a0fcf0a966`, 2026-09-19. Reason: it saves up to 12 minutes when the guess is right, and costs nothing when it is wrong. The commit's manual says that this was never measured.
- SPEED `:29` `landsOnlyWith` withholds a rung whose partner failed. Source: `93914bb4fe`, 2026-09-26, for climb batch 6's rungs T and F. The order inside the gather: `ac74e11c4b`, after climb batch 17 put a rung before the one it needs.
- SPEED `:33` Under 1.5 GB a rung and 4 GB, the run stops before the scatter. Source: `3ef9a5fc94`, 2026-11-07, after climb batch 27 ran out of disk. The figures are the coordinator's (the script `:445-453`).
- `:33` That stop needs a new launch, not a resume. Source: the same commit. Reason: a resume returns the old reading from the journal.

### What a batch commits, and the preparation

- `:37` The same on a branch as on `main`. Source: P-115 (above); the history in `coordinator/postmortem-2026-09-29/archaeology.md`. Scratch under `tmp/`: `reviews/batch-24-review.md`, finding 8.
- `:41` An Opus worker drafts the record, and a Fable worker edits it. Source: 2026-09-26T00:44:25. A fork with one defensible answer is no fork: his message of 2026-12-08, 07:3x (the held list), `1edad3218a`.
- `:43` The briefing as in-context learning. Source: P-109 (above). Leaner lists: `coordinator/process-engineering/context-study.md`, section 5.
- `:45`, `:47`, `:51`, `:53`, `:55`, `:61` What a section must hold. Sources: `reviews/batch-9-review.md`, finding 3; `batch-42d-review.md`, finding 11; `batch-26-review.md`, process finding 6; `batch-37-review.md`, process findings 4 and 5; `batch-40b-review.md`, Part 1, finding 2. In each case a rung had worked from a section that was wrong or incomplete.
- SPEED `:49` A record asks a rung for no comparison, no whole suite, no demos, no microGPT and no specification log. Source: P-103; `2063e815cf`, 2026-09-29; for the whole suite, 2026-12-22T13:50:58 and `0e0d126e3e`. Reason: the gate runs the suites once, on the merged tree. Before 2026-12-22 a checker or walk rung ran one suite for each code state (`e32af006d7`, `89b6f73e2f`).
- SPEED `:57` The record prices each rung by its rows. Source: `reviews/batch-38c-review.md`, process finding 3; `1edad3218a`.
- SPEED `:70-79` The base build before the launch. Source: P-104 (above). About 200 s.
- `:80` One trial seed. Source: `c5d3bd401a`. No failure is named that it guards against.
- `:81` The scenario checker on the spliced script. Source: `7438dc0db6`, 2026-09-30.
- SPEED `:85` The arguments are kept byte for byte. Source: the resume rule (delegating.md `:90`).

### The brief

- SPEED `:89` Each role gets only what it needs. The shared head of 47K characters is gone. Source: `e020159857`; `batch-redesign.md`, section 1. Reason: it bought no cache.
- SPEED `:101` Each part of the skill in a call of its own; each wait alone in its message; each probe program under 120 s. Sources: `reviews/batch-26-review.md`, process findings 4 and 2 (one wait of 481 s, 94K written again); `batch-36b-review.md`, process finding 2 (ten minutes, 144.5K).
- SPEED `:105` A long step runs detached and is polled. Sources: `reviews/batch-25-review.md`, finding 1 (708K); the literal form, `batch-11-review.md`, section 3, since the permission check refused `run_bg` nine times of nine.
- SPEED `:109` Each rung worker makes its own worktree. Source: `reviews/batch-7b-review.md`, finding 9; `f409c80ceb`. Reason: at climb batch 7b nobody had made them. He asked what this meant (2026-09-30T11:38:57).

### The rung worker and the skeptic

- SPEED `:113` No whole suite, only the tests of the changed mechanism. Source: 2026-12-22T13:50:58. The idea is older: 2026-09-17T16:00:47 ("we should be able to run just the tests for stuff that changed").
- `:115` Test first, where a program can observe the goal; the failure stated before the run. Sources: P-102; `b052d72a28`, 2026-12-19; `53e7e33eec`, 2026-11-19.
- `:116` A worker does not number ledger rows. Source: `coordinator/process-engineering/gap-ledger-archaeology.md`, D7. Reason: two branches would take one number.
- SPEED `:120` A worker does not edit FACTS, the ledger, PLAN or INDEX. Source: `coordinator/batched-climb-plan.md`, section 6. Reason: every rung would conflict there. Measured: 28 of 28 pairs of rungs conflicted on FACTS, 15 of 28 on the ledger (`batched-climb-review.md`, finding 3). So the gather does all the record work, one rung after another.
- SPEED `:122`, `:163` A resumed worker or skeptic takes over what its first launch left. Sources: `reviews/batch-23-review.md`, findings 2 and 4; `batch-25-review.md`, finding 2 (229K lost).
- `:123` Reports written through Bash. Source: 2026-12-08T20:55:10; `coordinator/process-engineering/report-file-refusal-2026-12-08.md`.
- SPEED `:125` A branch without its report counts as an attempt that returned nothing. Source: `346449d185`, 2026-12-08, at his word.
- SPEED `:128` The planner's measurement of the base is the rung's starting value. Source: `reviews/batch-25-review.md`, finding 6.
- SPEED `:130` A rung on the checker times it before and after. Source: P-148 (above).
- SPEED `:145` On a change to walk, the skeptic also runs the matching compiled tests. Source: `reviews/batch-38b-review.md`, process finding 2.
- SPEED `:157` After a fix, no whole suite and no stage. Source: `89b6f73e2f`, 2026-10-08, and `0e0d126e3e`. Reason: the gate's tables on the merged tree are the record.
- SPEED `:165` A worktree seeded for a take-over is built once. Source: `reviews/batch-38b-review.md`, Part 3; `ac76d97200`.
- SPEED `:169` No second skeptic. Source: `coordinator/process-engineering/checking-roles-cost.md`, section 1. Reason: three of them wrote 0.51M in climb batch 10, and found two citations.

### The judge and the repair

- `:173` A judge builds and tests nothing. Source: `batch-redesign.md`, section 2.
- SPEED `:178` A repair of the checker runs the count and the distance stage itself. Source: `reviews/batch-38-review.md`, process finding 2; `7c7c30399a`. Reason: a stale copy turned the next gate red, 0.53M and 71 minutes.
- `:179` A ruling lists every respelled test line. Source: the same review, process finding 1; `f288c21c97`.
- SPEED `:185` One repair round, never two. Source: `coordinator/batched-climb-plan.md`, section 3 ("One refusal into a repair"), and P-118. What a second round would cost: `coordinator/climb-batch-3-redesign.md`, section 4 (a), 36 to 48 minutes each. No message of his says it.

### The gather

- SPEED `:189` One commit a rung on `main`, and nothing merged. Source: `coordinator/batched-climb-plan.md`, section 3, "Gather and gate". Reason: the edit, the test and the record go in one commit (PLAN of 2026-09-17), and history is not rewritten.
- SPEED `:191` The order of the rungs. Sources: `coordinator/repair-batch-review.md`, section 10, item 5; `reviews/batch-17-review.md`, finding 2; `batch-36-review.md`, process finding 4. Reason: a later hunk must not move a line that the record cites. The record's citations make the order, not the code.
- SPEED `:193` The gather folds each rung's record before that rung's commit. Source: `batched-climb-plan.md`, section 6; `05212ab07f`. No source says that the gate needs the record.
- `:193` Each new row gets a home. Source: `reviews/batch-38c-review.md`, process finding 4.
- `:194` The sentences of the specification made false. Sources: `reviews/batch-8-review.md`, section 5; `batch-9-review.md`, section 6.
- `:196` Only a fork or an ask reaches him. Sources: `reviews/batch-37-review.md`, process finding 2; `batch-38c-review.md`, process finding 1.
- SPEED `:197` The moved FACTS citations are mapped again. Source: `reviews/batch-37-review.md`, process finding 3.
- `:198` Reserved points listed. Source: `reviews/batch-31b-review.md`, process finding 4.
- SPEED `:199` The gather runs none of the rungs' tests again. Source: `d63af182e9`, 2026-12-22. Reason: the gate runs them on the same code right after; the gather had waited 7 minutes.
- `:200-201` Two lists for the coordinator. Sources: `reviews/batch-37b-review.md` and `batch-38-review.md`, process findings 3 and 7; `batch-38b-review.md`, process finding 5.
- SPEED `:202` The 52 demos run once, at the gather, two at a time. Source: `0e0d126e3e`; for two at a time, `fortress-repo`'s `sources.md:2326` (32 minutes one by one, 13 of them idle). Why at all: P-79. Why the gather and not the gate: no source found that chooses. `reviews/batch-32-review.md`, section on repeats, says that the gather already ran them.
- SPEED `:203` The gather keeps its PDF. Source: `reviews/batch-24-review.md`, finding 4. Reason: the commit stage had built it again, about 1.7 minutes.
- `:207` The `historical:` line from what is staged. Source: `reviews/batch-31b-review.md`, process finding 5.

### The review beside the gate

- SPEED `:211` The review and the gate start together. Source: `coordinator/process-decisions-review-1.md:109`; `a0fcf0a966`. Reason: the review never builds, and the gate never reads the record. It saved 14.7 minutes in climb batch 1.
- SPEED `:211` The gate commits nothing. Source: the same line, its "named risk": two agents that commit in one tree at once. The outputs under `tmp/` until the commit stage: 2026-09-24T06:19:03 ("Yes to both."), `9ed2a2109e`.
- SPEED `:211` The review stays, once. Source: 2026-10-02T15:39:28 ("i agree with Fable. keep"); once, `coordinator/postmortem-2026-09-29/synthesis.md:48`.
- SPEED `:219` The review waits for step 7's log. Source: `reviews/batch-36-review.md`, process finding 1; `5521aca6db`. Reason: nobody had read the candidates that failed, and two were defects. So the review ends no earlier than step 7.
- `:220` Respelled test lines. Source: `reviews/batch-38-review.md`, process finding 1.
- SPEED `:224` The review writes a missing clause of the specification itself. Source: `reviews/batch-36-review.md`, process finding 3 (356K, 19 minutes).
- SPEED `:225-226` A finding of tests and records alone goes to the next batch. Source: `3c36c7ba19`, item 1, from `reviews/batch-N-review.md`, question 4. Reason: such a repair had held a green batch 54 minutes and about 1.0M.
- SPEED `:230` A repair keeps its PDF. Source: `reviews/batch-33b-review.md`, process finding 6.
- SPEED `:240-253` How much of the gate runs again. Sources: P-114 (above); `reviews/batch-31-review.md`, process finding 2, and `8109b61c63` (only the suites that read the changed tests); `batch-38-review.md`, process finding 3, and `7c7c30399a` (only the stage whose tools changed). The two wasted gates took 20 and 54 minutes.

### The gate, as the manual places it

- SPEED `:262`, `:282` The distance stage starts right after the build, beside the suites, and is read last. Source: `d97e1f54a6`, 2026-09-27, and the manual of that commit, "The distance stage", paragraph "Placement". Reason: it reads only the build's output, has its own caches and temporary folder, and after the suites it would add 13 to 24 minutes. The batch record had asked for it after the count (`coordinator/CLIMB-BATCH-7.md`, section 8, item 1).
- SPEED `:264` The suites one after the other. Source: surprise 6, in section 0; `coordinator/map/test-coverage.md:209`.
- SPEED `:264` The jars copied between the suites. Source: `7e315dfe7e`; `compile-ladder/plan-41/gate-step.md`, "Where it runs". Reason: `testSystem` deletes them when it starts.
- SPEED `:268`, `:274` The count starts once step 7 has ended, with nothing beside it. Source: `reviews/batch-36b-review.md`, process finding 1; `20b6332e9b`. Reason: only the seconds that F-240 keeps, never the verdict. DIFFERS: see 4.3.
- SPEED `:270` A red gate gets one judge, one repair and one more gate. Source: `batched-climb-plan.md`, section 7.
- `:278` See batch.md `:81`.

### No skill text

- SPEED `:286-290` A batch writes no skill text. Source: `reviews/skills-agenda-audit.md`, "Proposed fix to the mechanism"; `05c254085d`, 2026-10-10. Reason: the coordinator's agenda had reached the workers' skill through the gather.

### The commit stage

- SPEED `:296` The walk check of microGPT starts first, in the background, and the stage waits for it. Source: P-30, 2026-10-08T17:49:22 ("it needs to run under a minute"), raised to two minutes for three programs on 2026-12-09T15:07:33. That the stage waits: `batch-redesign.md`, section 9, decision 9, the coordinator's.
- SPEED `:296` Its three programs run one after another. Source: `f3d5bfd10f`; `perf-probes/walk-check-time/REPORT.md`, section 6. Reason: each program's own time spreads less. It costs 20 to 25 s more. The same report's section 3 says that a quiet machine is not needed for what the check looks for.
- SPEED `:296` Each program runs on the base build first. Source: `3cf70eb5ee`, review-queue item 662. Reason: a pair on one host in one session. It about doubles the check.
- SPEED `:297` The compiled check starts only after the walk check, never beside it. Source: `compile-ladder/plan-41/gate-step.md`, "Where it runs". Reason: P-30's comparison with the last run. DIFFERS: see 4.3.
- SPEED `:297` The compiled check runs in the commit stage, not at the gather. Source: the same section. Reason: the review's corrections and the gate's repairs can still change the merged tree.
- `:298` The landed figures and F-240's words on load. Sources: `reviews/batch-23-review.md`, finding 3; `batch-32-review.md`, process finding 6; `batch-36b-review.md`, process finding 1.
- `:300` The commit stage closes the rows that a repair owes. Source: `reviews/batch-38-review.md`, process finding 5.
- `:301` The checks read only the batch's own commits. Source: `reviews/batch-31b-review.md`, process finding 1.
- `:302` One atomic push of three refs. Source: `reviews/batch-33b-review.md`, process finding 3; `594909d625`.
- SPEED `:305` A point that a repair settled no longer holds the push. Source: 2026-11-07T14:05:11 ("When it was fixed, then it should land."); `3ef9a5fc94`.
- SPEED `:316` A repair's new tests run in one JVM. Source: `3c36c7ba19`, item 6. Reason: a test that passes alone can fail beside others.

### After the landing

- `:323` The base build of the landed tree. Source: `594909d625`, item 4. Its first purpose, the measure of F-34, is gone (`88f286dc30`, 2026-11-24). The manual names no purpose for it since. In use it is the base build of the next run, or of the ladder of compiled programs (`reviews/batch-37-review.md:442`, `batch-38c-review.md:391-392`).
- SPEED `:330` The next batch launches only after the skills are updated. Source: `reviews/skills-agenda-audit.md:262`, item 3; `24e220b592`. Reason: its workers read the updated skill. His words on the record, not on the skill: 2026-09-27T05:52:44 (HIS-WORDS, 6.1).
- SPEED `:331` The post-batch review starts at the landing. Source: `24e220b592`. Reason: the skill update takes the review's list of false sentences.

### Agents that return nothing, and stops

- SPEED `:337` Up to three attempts for each role. Source: `9ca37fcf48`, 2026-09-27, at his ask. Reason: the safety filter had blocked an agent after its verdict, and the rung was dropped. No source gives the number three.
- SPEED `:343` Each role in the main tree carries its take-over lines in its first brief. Source: `79ce113917`, 2026-12-07.
- SPEED `:349-357` A usage limit, or a worker, skeptic or judge that returns nothing, stops the run. Sources: `reviews/batch-7b-review.md`, finding 1; `7438dc0db6`; `273a40f3e4`.
- `:372` The scenario checker. Source: `7438dc0db6`. Any new order of the stages must go into it.

## 4. The script: what its prompts and comments state on their own

### 4.1 The order of the agents

- SPEED `:2260-2281` Four lanes. Each holds one rung's worker, or its skeptic with its judge and repair. Source: `6f3d58c5d9`, his word of 2026-12-21, 10:2x; first two lanes, `4287802c34`.
- SPEED `:2266-2269` Every worker runs before any skeptic, "as in 70 of the 74 earlier runs". Source: `4287802c34`. A resume needs the same order. DIFFERS from his memory of it: "usually the rung workers and skeptics ran lower land [interleaved?] and now it looks like all queens [rungs] ran first" (2026-12-21T01:16:28). That a freed slot goes to the next worker and not to the waiting skeptic was priced in 2026-09: no gain (`process-decisions-review-1.md:93-111`).
- SPEED `:2281` `args.holdSkeptics`. Source: 2026-12-21T01:16:28 ("Can this be resumed but stop in skeptics?"). The script gives 01:4x. For the weekly limit only.
- SPEED `:2354`, `:2450` The gather waits for every rung. Source: `batched-climb-plan.md`, section 3, its diagram. Reason: one gate for all.
- SPEED `:2479-2481` The gate and the review start together, after the gather has returned. Source: `a0fcf0a966` (above). That the gate waits for the whole gather, its record work too: no source gives a reason. `batched-climb-plan.md`, section 7, asks only that the gate runs "on exactly the tree that is committed".
- SPEED `:2500` The review's judge rules while the gate runs. Source: 2026-09-24T06:19:03 ("Yes to both."); `climb-batch-3-redesign.md`, section 4 (e): 4.5 to 8.2 minutes.
- SPEED `:2504` The review's repair waits for the gate. Source: `9ed2a2109e`: "because both work in the main tree".
- SPEED `:2623` The commit stage starts after everything else. Source: none that argues it. The compiled check needs the landed tree (above).

### 4.2 The prompts

- SPEED `:547` "two agents running at a time". Stale: surprise 4.
- SPEED `:592-593`, `:601` The two stages run once, on the final code, with no partial run before. Source: `reviews/batch-9-review.md`, finding 4.
- SPEED `:596` The stages' times. Stale: surprise 5.
- SPEED `:649` A rung on the compiled path runs step 7's tool on its own candidates. Source: `0308671be8`; `9de45034c5` for the listed programs (`reviews/batch-40b-review.md`, process finding 3).
- `:788` The skeptic answers three criteria. Source: his words of 2026-12-17, 00:1x; `84f3077666`.
- SPEED `:827`, `:1203`, `:1230` The judge and the review keep out of the gate's folders, and the review edits only `explorations/`. Source: `process-decisions-review-1.md:109`. Reason: then the gate's result stands.
- SPEED `:1119` The gather's waits. Source: `reviews/batch-25-review.md`, finding 1.
- SPEED `:1332` The distance stage "reads only ProjectFortress/build and the library sources, with its own caches and temporary folder". Source: `d97e1f54a6`. This is the test for anything that is to run beside the suites.
- SPEED `:1350` Step 7 starts after step 6. Source: no text gives a reason for this place. See `rules-of-the-gate-and-builds.md`, section 2.
- SPEED `:1393-1398`, `:1668-1684` What makes the gate stale. Source: P-114, and climb batches 31 and 38 (above).
- SPEED `:1484` A repair runs the distance stage, then the count, with nothing beside it. Source: `7c7c30399a`. DIFFERS: see 4.3.
- SPEED `:2205-2232` The disk is read by an agent, since a script cannot run a command. Source: `3ef9a5fc94`.
- SPEED `:423` (climb batch 43 only) "No more than one 4 GB JVM of yours runs at a time." Source: `parallel-lanes-2026-12-22.md`, "The limit on heavy commands".

### 4.3 The rule "with nothing beside it"

SPEED. Three places rest on it: the count after step 7 (the script `:1358`, the manual `:274`), a repair's two stages (`:1484`, `:1753`, `:1775-1777`), and the compiled check after the walk check (`:1941`, `:1945`).

- What the script cites: `fortress-repo`'s `records.md`, "Timings and citations". The sentence is no longer there. `a23e3dd7ef`, 2026-12-18, cut "If you take a timing that you will keep, run nothing else beside it."
- Why it was cut: 2026-12-14T15:42:19, and 16:40:23, "I don't want rules for benchmarking for workers" (`fortress-repo`'s `sources.md:2174`).
- What stands now: P-206, his yes of 2026-12-20, 09:50:23. It names the check of microGPT under walk (P-30) and the checker's timing (P-148). It says that no method asks for an idle machine.
- What this does not settle: P-30 still compares each program with its own last run. P-206 asks for a design that makes that comparison robust, and the pair on one host (item 662) is a step to it.
- F-240 itself holds the distance stage's time under the load of `testFast`, with words that say so. So the record already keeps one time that was not taken alone.

## 5. No source found

Looked in: `sources.md`, the manual, the commits of the script and of the two parts, `POSITIONS-history.md`, `batched-climb-plan.md`, `batch-redesign.md`, the post-mortem of 2026-09-29, and the post-batch reviews that the manual names.

- SPEED The gate waits for the gather's record work, not only for its code (4.1).
- SPEED The gather, and not another role, runs the demos (section 3, the gather).
- SPEED The commit stage starts after everything else (4.1).
- SPEED Three attempts, and not two or four (section 3, stops).
- SPEED Step 7 follows the atomic runs (4.2).
- The purpose of the base build of the landed tree, in the manual, since F-34's measure went (section 3, after the landing).
- batch.md `:56`, the script improved between batches, as a message of his.
- batch.md `:95`, what a boot reads of a run.
- Messages that a commit or `sources.md` dates and `show.py` did not print: the lanes (2026-12-21, 10:2x), the review of the code before a batch (2026-12-22, 07:1x), the prompts (2026-12-19, 10:2x). Their words stand only in `sources.md` and the commits. [Remark, 2026-12-24: the messages stand in the transcripts; `show.py`'s defect is repaired. The lanes: `a5263a64-468a-8ecd`, 10:27:36 UTC. The review of the code: `48d18d5b-455e-806d`, 07:18:24. The prompts: `ac255df2-8712-8062`, 10:34:17; none was sent from 10:20 to 10:30.]
