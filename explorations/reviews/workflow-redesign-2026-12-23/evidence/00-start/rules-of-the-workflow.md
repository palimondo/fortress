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
- `:41-45` A review of the code that PLAN's next target needs changed, then probes, before the planning. Source: Sources 661 and 664 quote his message of 2026-12-22, 07:1x; `cd1a23e3fe`, `833aebdcb1`. Reason: his wish to spend the time between batches on code quality. `show.py` did not print this message.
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
- SPEED `:102` 3 lanes for a run with rung workers, 4 for skeptics alone. Source: the same note, "The answer". DIFFERS from the script's default of 4 for every run (the script `:427`), which is his word of 2026-12-21, 10:2x (`6f3d58c5d9`; `show.py` did not print it). The note says 4 is safe for workers once only two 4 GB JVMs run at a time, and that limit is not built.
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
