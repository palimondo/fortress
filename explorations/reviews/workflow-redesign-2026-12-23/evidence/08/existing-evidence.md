<!-- Where the record already spoke of the prompt cache before 2026-12-23: about 70 files and 38 of the curator's messages, by a Sonnet scout, as pointers. What of it is right is settled in ../08-tokens-and-waits.md, Part 2. -->

# The prompt cache: what the record already says (gathered 2026-12-23)

Scope. Left out: the compiler's caches; the Workflow journal's replay of finished agents (the texts call that a cache too), except where a resume's token cost is given. Nothing was run but reads, `git log/show`, and `evidence/01/transcript.py` (session A = `bdff267d`, B = `fe616d40`). The statistics worker's files beside this one were not used.

Paths: `skills/` = `.claude/skills/`; `coord/` = `explorations/coordinator/`; `pe/` = `coord/process-engineering/`; `rev/` = `explorations/reviews/`; `study/` = `rev/workflow-redesign-2026-12-23/`. "K/M" are tokens written unless said.

No current FACTS or POSITIONS entry holds anything on the subject. F-195, F-204, F-205 and P-105, P-126, P-127 were removed on 2026-10-13 ("left for the skills"): texts in `coord/FACTS-history.md:1883, 1913, 1919` and `coord/POSITIONS-history.md:1018, 1126, 1132`. The live homes are the skills, the batch script's briefs, and the reviews.

---

## 1. What is measured

### 1.1 The cache itself

| When | Figure | Where; how |
|---|---|---|
| 09-18 | 4 parallel agents, identical opening block: agent 0 wrote 44,032, read 0; agents 1-3 read 33,022 (system prompt and tools), wrote 11,010. Run `wf_23daeb57-b9f` | `coord/batched-climb-plan.md:192`; FACTS-history:1883 |
| batch 3 | 18 of 30 agents read 33.9-34.2K on first call, then each wrote its own 20.8-34.7K; 12 read nothing (6 first of role, 6 started >5 min after the role's last request). All writes five-minute. 98.0 % of processed tokens were cache reads, 1.5 % writes | `coord/climb-batch-3-cost.md:50, 63-66`; usage records ("[U]") |
| 10-02 (P1) | main session's writes labelled `ephemeral_1h`, every subagent's `ephemeral_5m` | FACTS-history:1913 (F-204); usage records, dedup by message id |
| batches 8-9 | system prompt + tools ~36K, identical in all 43; 19 of 43 read it, 24 wrote it (0.87M). Fixed start 19.5 % | `pe/labor.md:14, 19`; scripts recovered in `coord/tools/transcript-study/` |
| 10-03 | project agent type (run `wf_e2382567-828`): its ~40 KB system prompt written by the first agent, then 17,250 read and 3,820 written by each of the next two | `pe/README.md:24`; FACTS-history:1883 |
| 10-08 | a headless session resumed ~6.5 min later read its whole context from cache | FACTS-history:1919 (F-205) |
| 12-19 | a fork: 15K written, 5.86M read, started at 481K context; Sonnet fresh: 204K written; Haiku: 328K | `rev/self-check-readers-2026-12-19.md:120-126` |

### 1.2 Lapses (a whole context written again)

| Batch / date | Figure | Where; script |
|---|---|---|
| runs of 09-17 to 09-29, 19 runs | 196 requests after a gap ≥5 min wrote 65.5M of 146.0M cache writes (44.9 %); rung workers 70.3 % of their 75.6M; by batch 7 % to 75 % | `coord/postmortem-2026-09-29/characterization.md:1791-1793`; its parser |
| same | by cause: corpus comparison ≥27.2M, microGPT checks under walk 5.0M, review's count-table polling 4.4M; rung V 5.48M of 6.47M | `.../evidence/review-opus.md:11, 45-48`, `synthesis.md:122-125`; `gaps_all.py`, `gaps.py` |
| batch 1 (09-19) | one 305 s foreground wait re-wrote 122K; all other builds kept the cache ("the waste was machine and wall time, not tokens": 0.87M) | `pe/cache-sharing.md:149, 174, 205` |
| batch 7b (09-29/30) | longest call 292 s; no request after a ≥5 min gap; no lapse | `rev/batch-7b-review.md:56-57, 128` |
| batch 8 (10-02) | rung M: `wait_for` bound 280 s, next request 289 s after, 464K (6 % of the batch). "Gaps of 292 s and 297 s ... did not miss" | `rev/batch-8-review.md:122-126, 258` |
| P1 probe (10-02/03) | stated 0.5M, wrote 7.0M: 11 rewrites after 5.9-10 min waits = 3,447,343 of 3,748,063 (92 %); resumed: 8 = 3,156,355 of 3,242,910 (97 %). Relaunched with "about 240 s": 67 calls, 0 rewrites, longest 231 s | `pe/p1-cost.md:31-37`; Sonnet archaeology of transcripts |
| batch 10 | none; longest gap 362 s | `rev/batch-10-review.md:82`; `pe/design-pricing.md:54` |
| batches 8-13 | refill column: 466, 13, 4, 4, 4, 312 K | `pe/skill-effect.md:70, 122`; `tools/transcript-study` |
| batch 13 | rung V, 600 s foreground stage, gap 606 s: 309K | `rev/batch-13-review.md:56, 98`; `batch-measures.py` |
| batches 14-23 | 0 | the reviews' "Cache refills" lines; `batch-measures.py` |
| batch 25 | 3 refills, 1.07M = 17.7 %: gather 354K + 354K after two 600 s waits; rung U 361K after a 270 s wait | `rev/batch-25-review.md:89-90, 329, 356-358`; `gaps.py`, `calls.py` |
| batch 26 | gate 94K (two waits in one message: 481 s); gather's six 238-255 s waits kept it | `rev/batch-26-review.md:119, 435`; `gaps.py` |
| batch 28 | skeptic H, four `timeout 120` runs in one call, 490 s: 204K | `rev/batch-28-review.md:129, 440` |
| batch 31 | L's skeptic: 159K | `rev/batch-31-review.md:191` |
| batch 35b | rung M, foreground `javap` to the 600 s limit, 648 s: 398K | `rev/batch-35b-review.md:152, 255` |
| batch 36b | skeptic Y, hung program at a 600 s limit, 605 s: 144.5K | `rev/batch-36b-review.md:184, 289` |
| batches 24, 27, 29-30, 31b-35, 36, 37-42c | 0 in the runs | reviews' "Cache refills" lines |
| batch 42d (12-20/22) | **42 refills = 20.09M of 35.26M**; 41 the skeptics', 40 in the five launched before `e126371c8c` (13:46 UTC 12-22). Without them 15.2M against 13.0M estimated | `rev/batch-42d-review.md:14, 111-113, 151`; `batch-measures.py`, `spend.py` |
| 42d, one skeptic | 12:34-13:42 UTC, requests 8-12 min apart, ~470K written and 56K read each | `skills/fortress-repo/references/sources.md:2315`; usage records of `agent-a34076b2b9ade4ca8.jsonl` |
| chat, 12-22 | 13:45: five skeptics 14M, ~11.5M waste. 13:55: "All 248 skeptics between October and yesterday lost about 0.5M tokens that way. Today five of them lost 12.5M." 16:05: before the fix 22M of which 19M expired; after it six skeptics 2.6M, 0.5M rewritten (A3's, three waits in one message) | B, coordinator's answers; scripts not named |

Elsewhere: a Fable fidelity-review agent wrote 631K at once after 10 min 42 s of silence (`rev/batch-29b-review.md:222`); record-landing replay, a driver's 9 and 8 min waits wrote its 65K twice, 130K of 197K (`pe/record-landing-replay-24.md:244`). `coord/skeptic-scope-judgement.md:66` (~10-03): "no skeptic re-wrote its context after a long wait". List of the batch lapses in one place: `study/evidence/04/waits-past-the-prompt-cache.md`.

### 1.3 Starts, resumes, compactions

- First calls per batch are reported as N "cold" of them (`batch-measures.py`, "First calls"): between 6 and 13 a batch in batches 8-42c. A warm start wrote 21.5-28.4K, a cold one 61.7-72.1K (`rev/batch-25-review.md:89`).
- After a VM restart, batch 25's two agents started cold, ~85K more (`batch-25-review.md`, finding 2). Re-run work (not cache): batch 9 0.68M, batch 13 0.61M (`pe/skill-effect.md:122`); batch 34's restart 0.43M.
- Batch 26 preparation: four resumes after long gaps rewrote 1.42M of 3.88M (planner 749,464 after 1,267 s) (`rev/batch-26-review.md:434`; `gaps.py`).
- A finishing worker's first request after 2 h 19 min re-wrote 679,749 (`coord/climb-batch-3-redesign.md:41`). A resumed worker: 327K (`coord/usage-metering-2026-09-30.md:68`, inferred).
- Clarity pilot: a fix round in the resumed writer wrote 61K, "where a fresh writer would read everything again" (`coord/tools/record-clarity/README.md:17`).
- A compacted subagent was told to boot as coordinator; 42d's gather wrote ~250K (`.claude/hooks/after-compaction.sh`, header). Context jump at a resume, not a cache effect: `rev/coordinator-context-2026-09-27.md:22`.

### 1.4 The main session (one-hour cache)

- Batch 29: two whole-context writes on Fable, 140K (model switch) and 404K (3 h 29 pause) (`rev/batch-29-review.md:107`). Batch 29b: 157K at a switch of model (`rev/batch-29b-review.md:235`).
- Batch 34 preparation: five cold turns = 2.24M of the coordinator's 2.80M (`rev/batch-34-review.md:161`).
- Batch 41: twice, 1.36M (`rev/batch-41-review.md:260, 368`; the coordinator's transcript). Batch 42: fourteen, 5.96M (ten after idle 61-1,158 min = 4.20M; four at a change of model = 1.75M) (`rev/batch-42-review.md:244, 298`; `coord42.py`). Batch 42c: none (`batch-42c-review.md:259`; `coord42c.py`).
- Chat (B): 10-22 08:00 "At 489K that's about 0.5M tokens per return" (0.1-0.15M after compaction); 11-10 15:50 a turn read 682K, wrote 0.1K, check-ins held the cache over 35 min; 11-15 19:40 61 min gap, 763K written, "about 2 points of the weekly limit, by my count".

---

## 2. What is decided or ruled

### Live rule texts

| Words | Source; date |
|---|---|
| "**prompt cache** ... It lives five minutes for an agent and one hour for the main session. Each request to the API within that time reads the cache and renews it. The first request after a longer wait writes the whole context again" | `skills/fortress-repo/references/session.md:3-4`; 10-08 |
| "In an agent, keep every wait under 240 s, and make it the only tool call of its message ... The calls of one message run one after another, and only the request after the last one renews the cache." | `session.md:19`; 240 s 11-03 (`59cc138815`), one call 12-22 (`e126371c8c`) |
| "In the main session, keep every wait under an hour." `wait_for` returns by 240 s; "each time as the only call of a new message" | `session.md:20, 32-38` |
| "For an Agent-tool worker: every wait under 240 s, and the only tool call of its message. A long run is polled in steps, or handed to a script while the agent ends its turn." | `skills/coordinator/references/delegating.md:73`; `4d4a4e3975`, 12-22 |
| "Send a follow-up question to the worker that already read the material, also when it has finished ... Resume a headless session within the hour ... If a worker waits on the curator between tasks, run it as a headless session." | `delegating.md:83`; 12-08 |
| "Across agents, the cache serves the first message only when the whole prompt is identical. A project agent type's system prompt is cached for every agent of the type, so put text that every agent needs there." | `delegating.md:104`; 10-13 |
| "The script resumes a stream while its context is small and its prompt cache is warm." | `delegating.md:118-119`; 10-22 |
| "The prompt cache lives an hour for the main session and a headless session, and five minutes for a subagent." | `skills/coordinator/SKILL.md:148` |
| "Check-ins, reminders armed with `send_later` 45 minutes apart, wake the session within the cache's life" | `SKILL.md:149`; `delegating.md:81`; `skills/cloud-container/references/stops.md:59-61` |
| "Cached reads are almost free on the curator's plan, so a cost counts tokens written only." | `SKILL.md:152` (term at :61-62); from his words of 09-30 |
| "Send each wait_for call alone in its message ... [batch 26's gate] went 481 s ... past the five minutes your prompt cache lives" and every program "under timeout at 120 s or less ... so that no call in the foreground waits past 240 s" | head of **every** brief, `coord/climb-batch-workflow.js:543`; one wait `7e774ce223` 11-05, timeout `20b6332e9b` 11-29 |
| worker: "keep every wait under 240 s"; gather: "a call held past five minutes lets your prompt cache lapse"; review: "each call alone in its message" | script `:658, :1119, :1221` |
| the head shares nothing, so "each role is given only what it needs" | script `:526-532`; `coord/climb-batch-workflow.md:87-103, 105` |
| "Every wait is under 240 s, and the call that waits is the only call of its message." | `coord/CLIMB-BATCH-43.md:56, 73`; `CLIMB-BATCH-44-notes.md:251` (adds why) |
| drivers wait 240 s (Write) or 230 s (Skills); writers write "in parts ... so no reply runs for minutes, and your prompt cache stays warm" | `coord/tools/record-landing/record-landing.js:76-85, 120, 201-246`; `README.md:8, 73`; `tools/ledger-pass/ledger-pass.js:56, 66` |
| headless writer "writes its prompt cache with the one-hour life"; stream starts fresh past 400K written or 50 min idle | `coord/tools/skill-writer.sh:3-5`; `tools/record-clarity/writer-stream.sh:2-12, 32` |
| how a lapse is counted: a call writing over 30K, 300 s or more after the previous one | `coord/tools/batch-measures.py:16-18, 93-96`; `spend.py` counts writes = input + cache creation |

### Rulings and older rules

- 09-28, P-127 "Check-ins and stops": 45 minutes, "so that the session stays in the prompt cache" (`POSITIONS-history.md:1132`).
- 09-29: `wait_for` 480 → 270 s in the script after the post-mortem (`3a4aabdd3b`; `postmortem-2026-09-29/evidence/synthesis.md:136`: "The tool's 10-minute ceiling is not the constraint any more; the cache is."). 10-02: bound capped at 270 (`fe8d8e5404`).
- 09-30, P-126: "Cached reads are de-facto free vis-a-vis writes." (`POSITIONS-history.md:1126`).
- Until 10-13 the protocol's "What keeps going wrong" listed "long runs awaited by agents with large contexts" (quoted in `pe/p1-cost.md:47`; protocol retired to a pointer, `fe4dcc1e4e`). `coord/remote-container.md:130-135` keeps the 45-minute check-ins' reason: "so that ... the session stays cached, ready to launch the next batch".
- 10-03, P-105: a long run's brief carries "a wait polled under the prompt cache's life" (`POSITIONS-history.md:1018`; only for long or large runs outside a batch, "Ordinary workers carry no such procedure").
- 11-05 17:30, **the curator**: cap stays at 240 s; "no self-measuring wait, no hour-long cache for the agents (an hour's cache write costs more than a five-minute one, for every session that takes it)". Only in `git show f32336cb54:explorations/coordinator/HELD.md` ("Held in chat (2026-11-05)"; line cut 11-16) and `rev/batch-26-review.md:434`. No skill, FACTS or POSITIONS text holds it.
- 12-14 21:57: idle compaction off (`965e1d6564`, `.claude/settings.json`), at "WTF? Turn it off" (B 21:55:55). No text ties it to the cache.
- Provenance of the skill texts: `skills/coordinator/references/sources.md:241` (240 s), `:536`, `:669`; `skills/fortress-repo/references/sources.md:98, 339, 492, 510, 1014, 2315`; `skills/cloud-container/references/sources.md:96-97`.
- The study's own constraint: `study/REPORT.md:354` (no. 47) "An agent waits less than 240 seconds at a time ... The rule is a sentence and was broken in eight later batches, each time in a form that it did not name."; `study/evidence/04-what-went-wrong.md:186-192` "Soft, and the dearest of all."; `evidence/00-start/rules-of-the-workflow.md:104-109`; `rules-of-the-gate-and-builds.md:165`; `03-around-the-gate.md:287`.

---

## 3. What was tried, and what came of it

| Idea | What came of it | Where |
|---|---|---|
| Shared prefix in each brief, to be cached | Claimed, then disproved by probe 09-18; 47K prefix "bought no cache"; replaced 10-08 by a ~4K head | `batched-climb-plan.md:192`; `pe/batch-redesign.md:33`; `climb-batch-workflow.md:87-103` |
| Shared block at a cache break / in an agent type / with 1 h or keep-warm | Estimated 0.15-0.24M, or 0.74-0.91M a batch; never built | `pe/labor.md:228-230` |
| Agent type per role | Probe worked (17,250 read). Deferred: needs a restart to register (item 14). Priced 0.35-0.5M a batch; later "would be small, and nobody has measured it" (roles start an hour apart). Not done | `pe/README.md:24, 52`; `batch-redesign.md:298`; `pe/measures-judgement.md:154-160, 190`; `rev/batch-workflow-explained-2026-12-19.md:230-238` |
| Keep-warm agent | "Untried" | `pe/README.md:24` |
| Keep a subagent warm by pinging it | His idea 10-03; answer: not needed, poll in steps under 4 min; "I don't rely on a worker being able to get a background ping" | B 10-03 05:07-05:08 |
| Keep the main session warm: check-ins 45 min | In use; measured to hold (11-10) | 1.4 above |
| Waits in steps (270 s, then 240 s) | Held where obeyed; broke in forms in 1.2 (batches 8, 13, 25, 26, 28, 31, 35b, 36b, 42d) | `study/evidence/04/waits-past-the-prompt-cache.md` |
| Gather told to use `wait_for` | Held (batch 26: six waits, cache kept) | `888712bb61`; `rev/batch-26-review.md:420` |
| One wait to a message | In the brief head since 11-05; in `session.md` since 12-22. In 42d skeptics broke it **with the sentence in their brief** (see D1); after `e126371c8c` one breach (A3, 0.5M) | script `:543`; `rev/batch-42d-review.md:111` |
| Probe programs under `timeout 120` | In the brief head (11-29). Batch 36b asked for it in `session.md`: not there | `rev/batch-36b-review.md:289` |
| Remove the long waits themselves | 09-29: corpus comparison and microGPT checks out of rungs; whole suite in the gate only, "whose context is small". 12-22: no whole suite in a batch but the gate's | `postmortem-2026-09-29/evidence/synthesis.md:135-137`; `fortress-repo/references/sources.md`, "No whole suite" |
| Small context for the one who waits | Gate agent; Sonnet drivers in record-landing, clarity, ledger-pass. Proposed generally: "A worker with a large context does not wait on a long run." Not a skill rule | `review-opus.md:181`; `record-landing/README.md:8, 73`; `ledger-pass/README.md:11` |
| Self-measuring wait | Proposed 11-05, ruled out | HELD (`f32336cb54`); `batch-25-review.md:358` |
| Hour-long cache for subagents (`subagentPromptCacheTtl: "1h"`) | Found 11-05 (write 60 % dearer; would add ~3.6M to batch 25 to save 1.07M, if the meter counts price); ruled out. Not set in any settings file | B 11-05 17:30:06; `rev/coordinator-fork-join-2026-12-19.md:34` |
| Headless session in place of a subagent (1 h) | In use: skill writer, clarity writers; resume verified | `skill-writer.sh`; F-205; B 10-08 04:26-04:33 |
| Fresh agent instead of resuming a large one after a gap | Proposed (past ~300K); not in `delegating.md` | `rev/batch-26-review.md:434` |
| Coordinator compacts or shortens before a long wait; says what a refill costs | Proposed three times; no skill rule | `rev/batch-34-review.md:277`, `batch-41-review.md:368`, `batch-42-review.md:298` |
| Refill line in the check-in's look at a running batch | Proposed; not in `skills/coordinator/references/batch.md` | `rev/batch-35b-review.md:255` |
| A librarian/query worker | Argued against: after about an hour between questions "the next question rewrites its whole context, about 190K" | `pe/coordinator-shape.md:308, 345` |
| Fork (copy of the coordinator) | First request reads the parent's cache, later steps re-read all of it; own cache five minutes; "A fork is never dearer than doing the same work in the coordinator". In use for context, not cache | `rev/coordinator-fork-join-2026-12-19.md:8-13, 33-39, 145` |
| Identical prompts to read "free" | Design found each run reads only ~2K; the rest is written | `pe/model-regression-test/DESIGN.md:142` |
| Instructions in files outside the script | Proposed 12-22; **not built**; goes into the redesign. Design: agents that start later take a correction; a running agent does not | `coord/PLAN.md:284`; `study/evidence/README.md` ("What comes next", 3); `01-words-and-choices.md:197`. PLAN gives flexibility as the ground and does not mention the cache |

---

## 4. What the curator said of it (typed messages; UTC; session; verbatim, dictation slips kept)

- 09-17 15:38 A: "what we want to get is use context caching ... that they all start from the same prefix, hot prefix, and just get the, like, a branching of their explorations."
- 09-18 19:17 B: "Can we just have a prefix of the prompt same and then the suffix will be different per worker? So that we can share the cache? I'm now talking about the KV cache on the server."
- 09-20 23:56 B: "Good awareness of the hourly KV cache keep-alive monitor to keep the main Fable session cheap."
- 09-23 05:19 B: "Th those were probably your high costs because you woke up uh, twice with this long context window without it being cached."
- 09-26 01:35 B: "The monitor’s spacing is too wide, the point of them is to keep KV cache hot, so last runs 45 minutes was better design"
- 09-26 23:36 B: "Monitor run every 45 minutes to keep the main session cached an ready to launch next batch."
- 09-28 09:32 B: "hourly intervals because then we are risking that this session KV cache uh, is evicted and then the wake-up call pays the full uh, right."
- 09-30 07:11 B: "Token counts, always report only writes. Cached reads are de-facto free vis-a-vis writes."
- 10-03 05:07 B: "Can it know ... can it run monitoring on the background so that it keeps the KV cache fresh and waits on the task to finish in the background, but it itself gets like repinged so that it doesn't pay expensive cache right ... the workers are running on a KV cache of 5 minutes and this main thread is running with KV cache of 1 hour. Is that correct? Do you know that for a fact?"
- 10-03 06:26 B: "Like the caching failure with the long wait, he knew how to solve it. So an instruction to that worker would have corrected it." ... "is it doing some rebuilds that take so long that it cache expired? Like, is that really necessary?"
- 10-03 07:42 B (recalling an earlier exploration): "the workers cannot share the same prefix and therefore there is no KB cache benefit that we can derive from that ... you cannot just have same prefix of the briefing, but the, the whole message must be identical."
- 10-08 04:23 B: "do we have the ability to set the sub agent to also live in, on your one hour TTL cache? Like I know that it's cost double to write the into KV cache in dead mode, but I think it would be worth it."
- 10-08 04:32 B: "did you check in the transcript that the resumed sessions are really starting from the cache and that it doesn't pay the price when we go over five minutes?"
- 10-08 08:19 B: "We’re outside of 1h KV Cache TTL on you and the writer. So we should probably start with fresh writer once we start with new rounds of edits."
- 10-08 21:50 B: "you need to monitor them with 45 minutes check on your end so that you keep this session in KV cache and do not have to repay a heavy write when the batch ends. It's our standard standing procedure."
- 10-10 07:33 B (context size at a restart): "after a cold like a restart we are already at 300,000 tokens"
- 10-14 07:10 B: "let's pay this price for waking you up now with a cold cache"
- 10-22 08:00 B: "I haven't replied for a moment, and now we pay the full cost of reawakening the session ... should we lower the costs when I have longer delays?"
- 10-22 08:34 B: "we wanted to like use the KV cache of the writer and keep it on the job in the same register ... so like resetting and paying its reinitialization cost. Like, we won't amortize the cost of the writer."
- 11-05 17:29 B: "No, then let's stay with the 240 seconds. The background worker has a different cost for writes. Each session that takes the 1 hour time to live costs more to write than the 5 minute session. Let's not overcomplicate things. Let's stay with the 240 seconds. C'est la vie."
- 11-07 05:53 B: "Long chat with Long pauses in cold context cost us a significant part of the budget."
- 11-09 19:04 B: "Do you still have armed wake-up calls while the batch runs so that you do not experience a costly write when the KV cache expires?"
- 11-10 15:49 B: "Was my last message a cold KV cache write for whole session?"
- 11-15 19:39 B: "Is this a cold session now?"
- 11-30 16:49 B: "While the KV cache is fresh, you ran 2 checks. ..."
- 11-30 17:20 B: "have you verified that the worker was read from the cache? Because with a different initial prompt it wouldn't be. So you wasted some 250,000 K of tokens on Fable."
- 12-01 09:07 B: "ping, just to keep KV cache warm."
- 12-07 17:35 B: "I didn't know whether it was safe to /clear or /compact which now cost this cold wake up with Context ... 527,9K"
- 12-07 18:13 B: "Waiting here 10 minutes wastes the KV cache of the worker, which seems wasteful. Why can't you just list processes and see whether anything is running, and if not, then restart the workflow?"
- 12-11 21:24 B: "I need to post something now before the KV cache for an hour expires. So maybe just hold here."
- 12-13 00:34 B: "each worker sharing the exact same initial prompt so that we run multiple instance read \"for free\" form KV cache?"
- 12-18 05:21 B: "the cost of the new start would be cold run from 587K long context"
- 12-19 10:45 B: "You spawn a copy. This is a free operation. KV cache is hot for an hour."
- 12-22 13:50 B: "I'm really concerned by the high token spend on cold cache waiting. Like those turns were supposed to end within 5 minutes."
- 12-22 13:59 B: "are these written externally in files that are loaded? Like, why are you always saying you cannot modify the workflow? ... can't we get this flexibility back to alter the prompts used for workers while the longer run is in progress, like now?"
- 12-22 16:04 B: "Are we still losing context by expired KV caches with large worker contexts?"
- 12-23 04:59 B: "Aspect of this job is also token economy: worker's KV cache lasts 5 minutes. Longer runs pay full write of agents context when the long tool call returns. That's what triggered last modification request to do off board worker instructions into external file outside of workflow script, that we saw spike in writes. Investigate that statistics for all batch runs and add it to evidence."
- 12-23 07:43 B: "If you don't have evidence of this KV cache topic in relation to workflow already in the workflow analysis artifacts, send a scout to gather it. It is a repeated area we do consider in our design. It's worth consolidating it in one place."

Page comments (not typed messages): 11-01 22:51, on reusing a finished worker: "so that it can continue from cache ... We pay the KV cache right, but we already have the correct context loaded and we do not need to search again." 11-05 12:52: "Like did the thinking after the turn take more than the 30 seconds for the next call? Was that the root cause of the missed KV cache read?" 11-05 16:23: "The point is to keep the KV cache hot ... What if the thinking is longer? ... whether we should do something else here than lower the number."

---

## 5. Where texts disagree, or one is overtaken

- **D1. Whether the wait fix could reach 42d's skeptics.** Coordinator, 12-23 04:59:31 (B), quoted back at 07:43: "We had a fix for the waits while that run was still going. But the workers' instructions sit inside the script, so it couldn't reach them there." Against it: the script as launched (`git show e95e207f4e:explorations/coordinator/climb-batch-workflow.js`, line 1127) already had "Send each wait_for call alone in its message, with no other call beside it" in every brief's head; W4's skeptic had it in its first message (`subagents/workflows/wf_89ba8236-a2d/agent-a34076b2b9ade4ca8.jsonl`, line 4, 11:03 UTC 12-22) and then stacked waits. The skill's fix did reach the skeptics that started later (B 13:59:33: "That's why the two corrections of today can reach the skeptics that haven't started, without touching the script"). What the script could not take mid-run was the whole-suite correction. `skills/fortress-repo/references/sources.md:2315` lays the breach on the skill's words "each time in a new Bash call" and does not mention the brief's sentence; `rev/batch-42d-review.md:111` dates the rule by `e126371c8c` alone. Role files (PLAN:284) would not have reached running agents either.
  Also against `study/REPORT.md:354` and `evidence/04-what-went-wrong.md:271` ("each time in a form that [the sentence] did not name"): 42d's form was named, by the brief, since batch 26.
- **D2. "Five minutes".** Skills: a longer wait writes everything. `batch-8-review.md:126`: 292 and 297 s did not miss, "not a hard five minutes"; `batch-25-review.md` (finding 7): five waits of 282-319 s kept it; `batch-10-review.md:82`: a 362 s gap, no refill. Against: 284 s lost it. The correction of 11-05 (`batch-25-review.md:358`) explains that one (the clock runs from the request's start; 45 s of thinking; 329 s in all) and overtakes "284 s". No text explains the 362 s. `session.md` speaks of the wait, not of the thinking before it; by the correction, 240 s would have left "a margin of about one second".
- **D3. Counting a lapse.** `batch-measures.py:95` needs ≥300 s since the previous call, so it missed rung U's 361K (it reports 708K for batch 25, the review 1.07M). `pe/labor.md:77` counts a refill as writes above the new content, with no time test. `pe/skill-effect.md:70` gives 4K each for batches 10-12, whose reviews say no refill. The series are not one measure.
- **D4. One refill, three figures.** Batch 8, rung M: 461K (`labor.md:120`, `study/evidence/03:287` "A wait of 280 seconds"), 464K (`batch-8-review.md:124`, 289 s), 466K (`skill-effect.md:122`).
- **D5. An hour for a subagent.** B 10-08 04:26: "A subagent ... always gets five minutes, and I found no setting that changes that." Overtaken 11-05 17:30: `subagentPromptCacheTtl`. `writer-stream.sh:7`, `skill-writer.sh:3` and `session.md:4` state five minutes flatly (true while unset); none names the setting or the ruling against it.
- **D6. A fork's cache.** His 12-19 10:45: "KV cache is hot for an hour." `coordinator-fork-join:12`: "A fork's requests get the five-minute cache, not the coordinator's hour." (The first request does read the parent's.) `:34` also: the main session's hour holds "on a subscription within plan usage", a condition `session.md` does not give.
- **D7. Agent types.** `delegating.md:104` says put shared text there; no script does. Worth: 0.74-0.91M with a longer life (`labor.md:228`), 0.35-0.5M (`measures-judgement.md:157`), "small, and nobody has measured it" (`batch-workflow-explained:237`).
- **D8. Are reads free?** `SKILL.md:152` "almost free"; `rev/worker-context-cost.md:7, 22-23` and `pe/measures-judgement.md:12` price reads (0.05-0.1 of input); `pe/skill-effect.md:125`: writes fell 15 %, the read-weighted measure 5 %. A read against a write is given as a tenth (`synthesis.md:136`), a twelfth (`review-opus.md:181`), ~1/25 (`fork-join:35`, Opus 5.5 list prices).
- **D9. Reuse or fresh.** `delegating.md:83` and his 11-01 comment: reuse a finished worker. `batch-26-review.md:434`: past ~300K after five minutes, brief a fresh one. The tool streams switch at 400K or 50 min.
- **D10. Stale citations.** `climb-batch-workflow.js:527-528` cites FACTS "The Workflow harness runs two agents at once on this box" (removed 10-13; and eight ran on 12-20); `batch-measures.py:17` cites POSITIONS "Check-ins and stops." (removed 10-13).
- Overtaken, settled: 270 → 240 s (11-03); "a shared prefix is cached" (09-18); his 10-03 07:42 "no KB cache benefit" (same day, the agent-type probe read 17,250); hourly keep-alive (09-20) → 45 minutes (09-26).
- Not found anywhere: a measure of what a compaction of a subagent costs in itself; any figure for lapses of Agent-tool workers outside batches and P1 as a series; a check that a lane count or load lengthens commands into lapses (asked in B 12-23 04:59:31, not yet measured in the record).
