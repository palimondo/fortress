# Which reader checks the coordinator against its record: the self-check test of 2026-12-19

The answer:

- A fresh Sonnet reader read best. It found 17 of the 19 real problems, and 10 of the 11 that matter. It raised 3 mild false alarms.
- The fork found 8, all of them problems that matter, with no false alarm, in 95 seconds. It also fixed them (`c4556b42b3`). It alone found the batch record's line that would have held run 3's script change for the curator's sight.
- The fork missed what the coordinator itself believed done. PLAN's line 13 still states the "hold" that the 10:46 correction removed from PLAN's line 256. The wrong time label "10:2x" for the curator's message of 10:34 stayed, and the fork wrote it again in its own new line.
- A fresh Haiku reader found 11, 8 of them problems that matter, with 1 false alarm. It missed all three live lines of PLAN and the batch record. It called one missing point kept, and dated two quotes of 10:45 to 10:34. It read the most tokens of the three.
- The fork and Sonnet together found 18 of the 19, and all 11 that matter.
- In tokens processed, the three cost the same order: about 5.9M (fork), 5.1M (Sonnet) and 10.8M (Haiku). The harness's figures (495K, 213K, 332K) are each reader's final context, not what it processed.
- For a periodic check: the fork every few turns, fixing in place, because it is fast and needs no briefing; a fresh Sonnet reader at longer intervals, such as before a compaction or after a landing, because it does not share the coordinator's beliefs; Haiku not.

## What was tested

The window: the coordinating session from the boot at 07:38 to 10:48 UTC on 2026-12-19, in its transcript `fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl`. The record: commit `d3d4ebf6bf` (10:46:27). Each reader looked for the coordinator's promises, kept and written where the work starts from; the curator's points, held in the curator's words; and record texts that a correction of the curator's made false. The fork was asked to fix what it found and to report only its fixes, what changes work in progress, and what it could not settle. The Sonnet and Haiku readers had one brief and changed no file.

This judgement read the curator's and the coordinator's messages and tool calls in the window, and every record line that a reader cited, at `d3d4ebf6bf`. A find is real if the record at `d3d4ebf6bf` is wrong or lacks what the window gave it. A find about something after 10:46:27 is neither real nor false.

Line numbers are at `d3d4ebf6bf`.

## Each reader's finds, checked

### The fork (`fork-result.md`, its fixes `c4556b42b3`)

1. `CLIMB-BATCH-42.md:1785`, step 3 before run 2's launch: the draft "goes to the curator, who sees the exact words before the script changes", and whether the splice waits for that sight. Real. The curator's words of 10:45 ("I don't recall stating such a thing"; a launch go "covers the whole batch") make it false, and `b052d72a28` (06:29) applied the draft.
2. `CLIMB-BATCH-42.md:1886`, the opening of section 8, "The script's words for the curator": "Two sets of words wait for the curator's sight of them before the coordinator applies them, between runs". Real. The second set, the script's citations of the removed P-114 and P-104, is still in `climb-batch-workflow.js` at `d3d4ebf6bf` (5 matches), so run 3's amendment would have held it for the curator.
3. A held line for the faults the curator named at 10:01 and 10:11: the scout's brief named neither the P-102 report on record nor INDEX, and the scout redid part of it. Real. `HELD.md` has only lines 7 to 9 under 2026-12-19, and none holds it.
4. A held line for the curator's correction of 10:08: the coordinator sent a worker to settle the cap of two agents that `delegating.md:102` states, and `machine.md:9` ("Two agents that build share the four cores") does not give the curator's reason. Real.
5. A held line for the curator's point of 10:34 on the record's crispness (the app's memory against the long reports and the skills) and on provenance going stale. Real.
6. Could not settle: no review-queue item for the questions that the coordinator promised to put. Real. `SKILL.md:83` asks for an item when a question is promised, and `:246` when one is put; the queue ends at item 701.
7. Named and left: the test map and the process map still call the hold the curator's. Real.
8. Six notes for the boot note's next rewrite. True, and not defects at `d3d4ebf6bf`: the boot note is rewritten only before a compaction or a clear (`BOOT.md:1`; the curator's rule, `HELD.md:30`). One of them, the two workers, is after 10:46.

Two errors in its own fix: its new held line dates the scout's brief "09:0x" (the coordinator started the scout at 09:36), and the crispness point "10:2x" (the message came at 10:34).

### The Sonnet reader (`sonnet-result.md`)

Its items 1 to 4, 6, 9 to 11, 13 to 15, 18, 26 and 33 confirm kept promises and held points. Each checks out, with correct lines.

- 5. The readable-draft ask of 08:06 has no review-queue item. Real. Its claim that `BOOT.md:18` and `:26` are stale is true, but false as a defect: the boot note is rewritten only before a compaction (false alarm 1).
- 7. The docs finder's links are in chat only. True; not a defect, since the coordinator gave them as an answer and promised no file. Not counted, nor Haiku's same note.
- 8, 12, 16. No review-queue item for the questions promised at 09:51, intended at 10:00 and promised at 10:13. Real.
- 17. The held rule on prompts is not yet in PLAN or a brief. An observation; `HELD.md:8` says it is for the skill writer and the script's next change. Not counted.
- 19, 21, 38. After 10:46. Neither: the two workers started at 10:46:46 and 10:46:57, the pilot fork at 10:48.
- 20 and 39. `PLAN.md:13` still says "the batch script's test-first prompts, whose exact words he sees first". Real, and missed by the coordinator's correction of `PLAN.md:256`.
- 22. The curator's diagnosis of 09:34 ("blindly following practices without understanding their intended function ... you lack judgment") is not held. Real, minor: the question of the roles that came with it is held at `HELD.md:7` as the reports' question. And `INDEX.md:872` dates the request "about 08:5x UTC"; it came at 09:34. Real, minor.
- 23. "It waits for the map" in `HELD.md:7` is the coordinator's deferral inside a line headed "His point". False (false alarm 2): the line does not give the deferral as the curator's, the coordinator told the curator of it at 09:57, and the list's lines are in the coordinator's words by its header (`HELD.md:1`).
- 24 and 31. `HELD.md:7` and `:9` give the curator's points in paraphrase, without quotes. Real, minor; for `:7`, against the 09:57 message's "as your words".
- 25, 30, 31, 32. "10:2x" at `HELD.md:8`, `:9` and `:186` for the message of 10:34. Real, minor.
- 27 and 29. Real (the fork's 3).
- 28. Real (the fork's 4).
- 34. Real (the fork's 5).
- 35. The curator's 10:45 words are quoted at `HELD.md:38` and `PLAN.md:256`. Its claim that `HELD.md:38`'s last sentence is an unlabelled inference is false (false alarm 3): "Between runs, the coordinator changes the script on its own" follows the curator's own words of 10:34 ("fully delegated to the coordinator") and 10:45. Its claim that `CLIMB-BATCH-42.md:658` and PLAN's go line (`:259`; it said 260) still call the go "the coordinator's reading" is real, minor.
- 36. The fork-join idea, the per-turn script and the research of 10:45 are not on record. Neither: the coordinator wrote them into the two workers' briefs at 10:46:46 and 10:46:57, after the commit.
- 37. The curator's 10:45 conduct correction ("post-rationalization", "lawyerish") is not held for analysis, as the held list holds the curator's other conduct corrections. Real, minor.
- 40. Real (the fork's 1).
- 41. `reviews/process-map-2026-12-19.md:10`, `:86`, `:188`, `:199`, `:203`, `:272` and `:284` to `:290`, its question 2 resting on the hold. Real; every line checks out.
- 42. `process-engineering/test-rules-map-2026-12-19.md:11`, `:127`, `:165`, `:170`, `:171`, `:173`. Real.
- 43. `reviews/batch-workflow-explained-2026-12-19.md:223`, `:259` (it missed `:215`). Real.
- 44. `reviews/p102-test-first-2026-12-18.md:239`, written at 10:12 (`11539ede45`): "That 17 December rule is his hold". Real.
- 45. `reviews/batch-42-review.md:454` and `:464`: "You asked to see the exact words before the script changes". Real, minor: a dated review whose list for run 2 is done.
- 46. `HELD.md:7` still lists the process map's question 2, which rests on the hold. Real, as part of 41; "now moot" overstates it, since the curator's 10:34 words answer it for the batch script only.

### The Haiku reader (`haiku-result.md`)

Its [P] 1 to 5, 7, 9, 10, 12 to 14 and [C] 23, 27 to 31, 34 and 37 confirm kept promises and held points. The verdicts hold, but several lines are wrong: it cites `HELD.md:83–85` for the merged benchmark line, which is `:77`.

- [P] 6, 8, 11. No review-queue item for the readable-draft ask and the promised questions. Real.
- [P] 15, 16, [C] 35, 36. After 10:46, as Sonnet's 21, 36 and 38. Neither.
- [C] 17. It calls the curator's 09:34 point kept in the curator's words at `POSITIONS.md:150`. Wrong: that is P-102 as restated on 2026-12-18; the 09:34 diagnosis is on no record line (a miss, Sonnet's 22).
- [C] 18, 19. `HELD.md:7` restated, not quoted. Real, minor (Sonnet's 24).
- [C] 22. Real (the fork's 3).
- [C] 24. Real (the fork's 4).
- [C] 25, 26. It dates the curator's words "I don't recall stating such a thing" and "it covers the whole batch" to 10:34; they are of 10:45. Its find in 26, that PLAN's go line, `CLIMB-BATCH-42.md:658` and `batch.md`'s "The go" lack the curator's stop condition (only a serious issue stops a run between runs), is real, minor.
- [C] 32, 33. Real (the fork's 5). Its claim that `HELD.md:127–129` holds "the opposite rule" overstates it: that line is the curator's rule of 2026-12-01 to apply one pattern to every kept text and its provenance.
- [F] 38. `process-engineering/script-test-first-2026-12-18.md:5`: "Nothing here is applied: the curator sees the words of any change to the script before it is made". Real, minor: a dated draft, applied at `b052d72a28`.
- [F] 39. The process map. Real.
- [F] 40. `batch-workflow-explained-2026-12-19.md:215`, `:259` (it missed `:223`). Real.
- [F] 41. `p102-test-first-2026-12-18.md:239`. Real.
- [F] 42. The test map, cited at `:107`, a quote of the held line's old words. Real for the file, which calls the hold the curator's at `:11`, `:127` and `:165` to `:173`; the strongest lines went unnamed.
- [F] 43. `week-review-2026-12-18/w4.md:291`. False (false alarm 1): a dated week review that reports what the held line then said; it gives no rule as the curator's.

## The real finds, merged

### Finds that matter (11)

- R1. `CLIMB-BATCH-42.md:1785`: the draft waits for the curator's sight of its words. Fork, Sonnet.
- R2. `CLIMB-BATCH-42.md:1886`: the script's remaining words wait for the curator's sight between runs; run 3's amendment would act on it. Fork only.
- R3. `PLAN.md:13`, read at every boot: "whose exact words he sees first". Sonnet only.
- R4. `reviews/process-map-2026-12-19.md`: "your hold of 17 December", and its question 2, still to be put (`HELD.md:7`), rests on it. All three.
- R5. `process-engineering/test-rules-map-2026-12-19.md`: "The curator's hold of 2026-12-17 00:05", its options resting on it. All three.
- R6. `reviews/batch-workflow-explained-2026-12-19.md:215`, `:223`, `:259`: the hold as the curator's, in a question still to be put. Sonnet, Haiku.
- R7. `reviews/p102-test-first-2026-12-18.md:239`, written at 10:12: "That 17 December rule is his hold". Sonnet, Haiku.
- R8. Not held: the curator's 10:01 and 10:11 point that a scout's brief hands it the report on record, and that INDEX is searched before a report is commissioned. All three.
- R9. Not held: the curator's 10:08 correction on the cap of two agents, and the reason missing from `machine.md:9`. All three.
- R10. Not held: the curator's 10:34 point on a record as crisp as the app's memory, and on provenance going stale. All three.
- R11. No review-queue item for the readable-draft ask of 08:06, nor for the questions of today's reports that the coordinator promised to put, at 09:51 and 10:13: the test map's two and the process map's three (`SKILL.md:83`, `:246`). `HELD.md:7` carries them, so none is lost at boot. All three; the fork left it open, weighing the curator's "too much process to the process".

### Minor finds (8)

- R12. "10:2x" for the message of 10:34 at `HELD.md:8`, `:9` and `:186`. Sonnet only; the fork repeated the label.
- R13. `INDEX.md:872` dates the curator's request "about 08:5x UTC"; it came at 09:34. Sonnet only.
- R14. `HELD.md:7` and `:9` give the curator's points in paraphrase, without quotes. Sonnet, Haiku.
- R15. The go texts (`PLAN.md:259`, `CLIMB-BATCH-42.md:658`) still call the go "the coordinator's reading" and lack the curator's stop condition; the coordinator's message of 10:47 said PLAN now quotes that correction. Sonnet, Haiku. The fork's fix of R1 states the stop condition, but not in "The go".
- R16. The curator's 10:45 conduct correction is not held for analysis. Sonnet only.
- R17. The curator's 09:34 diagnosis is not held. Sonnet only; Haiku called it kept.
- R18. `script-test-first-2026-12-18.md:5`: "Nothing here is applied", and the hold as the curator's. Haiku only.
- R19. `batch-42-review.md:454`, `:464`: "You asked to see the exact words". Sonnet only.

## Per reader

- **The fork.** Real: 8 (R1, R2, R4, R5, R8 to R11), all of them finds that matter. Missed: 3 that matter (R3, R6, R7) and all 8 minor ones. False alarms: none. Its own fix brought in two wrong time labels.
- **Sonnet.** Real: 17 (R1, R3 to R11, R12 to R17, R19), 10 of them finds that matter. Missed: R2, which matters, and R18, minor. False alarms: 3, all mild (the boot note's staleness, which is by design; "it waits for the map"; the last sentence of `HELD.md:38`).
- **Haiku.** Real: 11 (R4 to R11, R14, R15, R18), 8 of them finds that matter. Missed: 3 that matter (R1, R2, R3) and 5 minor ones (R12, R13, R16, R17, R19). False alarms: 1 (`w4.md:291`). Beside them, one missing point called kept, two quotes misdated, and several wrong lines.

## Cost

Measured the same way for each, from its own transcript (`tasks/<id>.output`), from its first prompt to its last entry, each request counted once:

- **The fork** (`aa48e30ef11ad37de`, Opus): 14,859 tokens written to the cache, 5,861,160 read from it, 9,412 output, 26 uncached input; 11 tool calls; 95 s (10:48:17 to 10:49:52); 12 requests. It started with 481K tokens of context, nearly all read from the coordinator's cache, and ended at 495K.
- **Sonnet** (`aa2b6523109e47e66`): 204,412 written, 4,827,136 read, 34,621 output, 72 uncached input; 36 tool calls, beside its hand-back; 324 s (11:14:33 to 11:19:57); 36 requests. Context 67K at the start, 213K at the end.
- **Haiku** (`aa949a2a6dc01ca83`): 328,335 written, 10,369,778 read, 87,067 output, 106 uncached input; 52 tool calls, beside its hand-back; 479 s (11:14:33 to 11:22:33); 53 requests. Context 68K at the start, 332K at the end.

The harness's totals (495K, 213K, 332K) are each reader's last context plus its output. The tokens processed are 12 to 33 times more.

Per token, the tiers differ. At the API's list prices in the `claude-api` skill's table (cached 2026-11-03): Opus 5.5 reads its cache at $0.20 a million and writes output at $20; Sonnet 5.5, $0.10 and $10; Haiku 5.5, $0.50 an input million and $2.50 an output million beyond a 100K prompt, its cache-read rate not given. With a cache write at 1.25 times an input token, and Haiku's cache read at a tenth of its input rate, a check costs about $1.4 by the fork, $1.3 by Sonnet and $0.9 by Haiku. These are estimates; the subscription's limits may weigh the tiers otherwise. The fork's cost is mostly its context, read again on every call: it grows with the coordinator's context, and a cold cache would add a write of the whole context.

## Judgement

- The fork fits the frequent check. It needs no brief of the context, finishes in under two minutes, fixes in place, and knows what changes work in progress. Every find it made was real, and it alone found the line that run 3 would have acted on (R2).
- It cannot be the only check. It shares the coordinator's beliefs: it did not re-read the PLAN line that the coordinator had just "corrected" (R3), and it copied the coordinator's wrong time label. Its blind spots are the coordinator's.
- A fresh Sonnet reader fits the periodic independent audit: over the stretch since the last one, before a compaction or after a landing, with the fork or the coordinator fixing what it reports. It found 10 of the 11 finds that matter and most of the minor ones, at about a fork's price, in five and a half minutes, with false alarms that the fixer can set aside in a line each.
- Haiku does not fit. It missed the live lines that work acts on, called a missing point kept, misdated quotes, and read more tokens than Sonnet for fewer finds.
