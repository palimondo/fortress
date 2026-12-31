<!-- The work behind ../seven-questions.md, 31 December 2026: for each of the seven questions the way through the lenses with the number of calls, the messages that were read in their place and what each answers, what was left out and why; the table of the curator's last word before the next batch after fifteen rounds on our process, on which the seventh answer rests; and what the search could not see. -->

# The seven questions: the way and the sources

By a worker who had no part in the talk. Times are UTC. Each message was read with the one before it. A script held each quotation against its message. `W` is `workbench.py`, `map.py` and `pleased.py` lie in `../../workbench/phases/`. "Calls" are those that searched; reading the messages found is counted apart.

## 1. When did the cycle work?

**Way:** `pleased.py way` printed the 234 places where the curator is pleased with something in the way of working. One call, and the answer was in it. `map.py 48`, `map.py 49` and `map.py 27823c6f` gave the place. 4 calls, 9 messages read. The phases alone would not have shown it: phase 49 begins there, and calls it a request.

- `27823c6f-4a1b`, 13 October, 23:05, answers `70c32684-0eca`, 23:03: "I've started two workers", one for batch 14's plan and one for the references in the batch manual that pointed to removed entries. The session had been started again at 22:54. He had read the night's page and skimmed the new record and skill at 22:58 (`97c408c6-d85c`).
- `ffe45059-ec08`, 14 October, 04:50, while batch 14 ran: "seems like we have improved the token efficiency by out process engineering interventions."
- `f6432d59-ab0c`, 19 September, 06:54: "I feel like this is quite stable now." In the same message he says that he misses the high-level picture.
- `ffaef3fc-8564`, 10 October, 05:55: "we have not been reviewing those [...] because the process engineering was the focus."
- `3e7eca8c-b9f9`, 7 October, 04:13: "overall the process has been working quite well, even though I have not reviewed the quality of decisions".
- **Left out:** `d5e8fb89-e141`, 16 October ("the consolidation payed off"), since he takes it back in the same message. `ac255df2-8712`, 19 December ("a process that now works as designed"), since it is about the skill's update after a landing alone, inside a complaint. `dd18473b-f20b`, 25 December ("I declare that a success"), since it is about the clones.

## 2. What came before the index?

**Way:** `map.py --find index` led to 21 September and later, and not to the beginning. Git gave the file's first commit, `cc1dd66a49`, 15 September, 22:36. `map.py --moves 'comes back as new'` gave the three other places in one call. `map.py e69aa7fe --chain` would have led from 21 September to 15 September at once. 5 calls, and one search by words: until 17 September he never writes "index" of the notes. 9 messages read.

- `7ca6ac37-3ed6`, 15 September, 10:36, read at 10:42. Commit `8ab10d9de3`, 10:44: FACTS, POSITIONS and a README.
- `aa2a31f3-639b`, 22:34. The coordinator, `f1ad3950-9caf`, 22:36: "I told you the checker-in-the-interpreter idea and the boxing conclusion were not on record. Both are in `explorations/performance-roadmap.md` from 2026-09-08 [...] Fixed: `explorations/coordinator/INDEX.md` now lists every standalone note".
- `d03fa6ff-5750`, 20 September, 14:19: he had noticed the plan in the folder himself. The coordinator, `f037003a-dee9`: "It did not have it." Then `867914f5-fb2a` and `0a8e286f-8cdb`: "launch a worker to prepare like an inventory of these files [...] Refresh stuff in the map and reorganize the exploration."
- `fed1cf37-f8a8`, 21 September, 01:01: "There are some probes or reports design documents with `nat-` in name. Are you aware of these?" `e69aa7fe-ebf9`, 01:14: "Archeology in “if we knew what we know”." The coordinator, `9d813fe8-8b97`, counts the 48 missing notes.
- His memory of today: `a676d9ad-9fd6`, "When the number of documents became large enough so that no one knew what we knew before, I ordered creation of index."

## 3. Whose memory were the facts?

**Way:** his points under the wide topic "What belongs in FACTS", 373 of them in order of time (`marks.py --topic`), then those of all the record's topics with a word for leaving, 53. `map.py 79` for December. 3 calls, 9 messages read.

- Coordinator: `7ca6ac37-3ed6`: "so that you always know these base facts that we have established".
- Workers: `df223602-b4d8`, 19 September: old footnotes "need no longer confuse the new coordinator and workers". `0e0f1ebc-3265`, 27 September: "they should use facts and index instead of searching blindly".
- How it passes from one to the other: `566e1f6e-2cfd`, 30 November; `afa7760d-e676`, 23 October ("when you are preparing batch, you are citing the positions and facts for the briefs"); `f927f320-f96b`, 25 December ("so that you can pass the knowledge earned in previous work simply by reference").
- That something leaves: `df223602-b4d8`; `71e1948e-7063`, 30 September (to the history); `3fffa212-25c9`, 24 November ("garbage collection on FACT"); `04bc8f90-0936`, 3 December; `66575f8d-8a66`, 25 December.
- **Against "not his own":** he read them now and then to learn, and couldn't follow them (`a650ce8a-7ce7`, 29 November).

## 4. Where did he see himself?

**Way:** the narrow topics on working together, then his points under sixteen of them, 189, and those on goes and defaults, 149. 3 calls, 13 messages read. The phases hold it badly, since he says it in passing in nearly all of them.

- Beside those cited: `f0d03e7d-a6eb`, 22 September, 05:00: "Is, is human in the loop paying?" `1fa6efc5-be7c`, 29 September, 10:10: the reviews by the strongest model need no yes any more. `e36721f5-7a1a`, 8 November, 00:13: "If I don't respond within 30m of the ask, standing go to accept Fable recommended defaults". `c029e74d-1739`, 28 October, 07:26: "I am observing the project from the curator perspective, high above the code". `81c18265-73ad`, 5 December, 15:38: "want to supervise you more closely". `3259407e-b79d`, 8 December, 07:49: evident errors are mended "on my standing go".
- After 24 December: `cabfc859-0949`, 25 December, 23:12: "the steering wheel is connected like to nothing". `50d3a4ba-215b`, 29 December: he may have to "constrain your work during coding session much more". `7c689500-94b3`, 30 December, 03:54: the prompts become files "that I can review".

## 5. When did he first say it?

**Way:** `map.py --moves` with the situation "A fault is admitted or patched while its cause stays", and with words for a promise or a lesson in what he saw. The lens `mistakes` in order of time. 4 calls, two of them too long for one screen. 12 messages read.

- `9095cda2-bad8`, 14 September, 05:41: "identify the high level causes for this and do a correction of those in the in the next operation". `e92bfa80-fec0`, 05:43: four causes, the fourth "One pass, no second design". `0a666337-a03f`, 05:52: the brief is written. `eaf4e08f-1457`, 05:56: is it in the brief to explore several designs? `7f2ddc1c-f7a3`: "No. [...] although I named that missing forcing function as one of the four causes." `29cc8748-aa21`, 05:57. The coordinator then answers that all four are in, "with one caveat" (`e54f9aa6-dbc2`).
- `33acc0a1-9a2d`, 23 September, 05:33, on careless remarks about time. `f65b090b-0b58`: "Understood. Recorded." `c532219f-9a36`. `53a73a5d-0ab3`: "That remark was indexed as a quote and never turned into a rule."
- **Earlier, and something else:** agreements forgotten after a compaction (`79c0ba90-9a08`, 22 August; `15184110-dba4`, 23 August), and an agreed way that was missing in the handover (`de6a6acb-d0b7`, 8 September; `49f4f88d-7d72`, 9 September).
- He never says in so many words that learning is only reported. `c532219f-9a36` and `4346de23-0698` come nearest.

## 6. What was to pull the work?

**Way:** `map.py 87`, `89`, `99` and `109` gave the whole course with its turns. Then his points since 10 November that name microGPT, a benchmark or a lens. 3 calls, 13 messages read, and all 27 of 12 December looked through. This is the question that the phases carried furthest.

- Before: `b093c6c6-0377`, 29 September ("our guiding star"); `11c9bacc-8d41`, 26 September (the order of six phases, of which the last makes microGPT fast); `92b1264e-8388`; `b431910a-98c6`, 11 December, 07:30: "I am pushing you towards going for some optimization work from the phase MicroGPT running fast."
- After: `044ba88c-f3a1`, 13 December, 21:25: "we should be using the program microGPT to drive improvements in the language compiler and each part of the Fortress so that everything benefits". Four days later `b4f6690e-eb06`: "There is no longer a point in cherry picking special cases for MicroGPT." `37f357f7-7408`, 14 December, 16:40: "We'll design a benchmark suite later-ish." `651e9868-5226`, 18 December, 05:21: first the consolidation, then the optimization, "which starts with the representation".
- What ends the consolidation is open: item 726 of the review queue.

## 7. What made him say "go on"?

**Way:** `map.py --ends content`, made for this question, and `pleased.py way`. Then his messages before each launch. 3 calls and 7 spans of talk. The rounds are those of `../../kaizen-timeline-2026-12-31/TIMELINE.md`. The curator graded that account 3 of 5 today (`87435225-5e1d`); I took from it only where the rounds lie. The first had no batch behind it. The sorting is mine, and nobody has sorted a second time.

| round | his last word before the next batch | what lay before him |
|---|---|---|
| 2 | 18 September, 19:13, `b1263b52-7e1f`: "It looks like a solid plan, so let's do this" | a plan |
| 3 | 26 September, 00:32, `69aed84b-7ba3`: "Agreed with recommendation. Let's run batch 4 overnight." | a recommendation |
| 4 | 27 September, 19:34, `ef70c511-2b65`: "Yes. Agree with recommendation. [...] Let's do it." | a recommendation |
| 5 | 29 September, 21:09, `c6fbca71-c015`: "make the next run, 7B, run with it. And I will check how that worked out in, in the morning." | nothing yet; the rules were to be written |
| 6 | 8 October, 21:22, `f35b2233-8649`: "LGTM. Good work." 21:44, `61840b1d-7513`: "Continue to overnight autonomous runs." | the skill's parts, read by him |
| 7 | 13 October, 22:58, `97c408c6-d85c`: "Skimmed the consolidated record and skill. All LGTM." 14 October, 00:15, `4418bf34-ed69`: "Go on batch 14" | the texts, skimmed, and a number: a start costs 97,000 tokens less |
| 8 | 19 October, 23:32, `c7498ba8-aa9f`: "Yes to both rules." | the words of two rules |
| 9 | 23 October, 10:05, `f9ca595b-212b`: "has a go when the plan is written and reviewed by Fable" | the promise of a reviewed plan |
| 10 | 29 October, 13:00, `8c822302-73d7`: "this is the good product." 22:36, `69782cb6-6a83`: "I want to go to sleep. And you need to run both batches." | sixteen entries, read by him |
| 11 | 10 November, 07:06, `5388925e-5368`: "Agreed, this is good plan. Approved." | a replay of the night in question, in which the reminder made the session correct itself |
| 12 | 16 November, 23:04, `45d630b4-b66a`: "Approved plan [...] I'll review afterwards. Go for batch." | a plan, not read |
| 13 | 29 November, 17:11, `959a8b67-811a`: "we'll pause the consolidation of the record for now" | the subject put off |
| 14 | 18 December, 15:12, `427c6612-896a`: "Option 2. Go for planning and launching batch 42" | the words of a rule |
| 15 | 24 December, 15:22, `68bdedcf-9fee`: "you have a standing go for the batch run after proper planning" | the promise of a reviewed plan |
| 16 | 25 December, 14:50, `9864938f-2592`: "Then you'll launch batch. It still has a go." | a go from before; the round went on |

- **His own rule for it:** `b4bc5d41-b37a`, 1 December, 07:25: "Our shape that was successful was tuning it on a pilot, and when it worked, I asked you to apply it." Round 11 went so, and the cut of the facts in December.
- **The night** comes in the same message or soon after in rounds 3, 5, 7, 8, 10 and 12. Whether it was a reason, he doesn't say.

## What the search could not see

- The lens `pleased` leaves out praise inside an objection, and its reader saw a line of context alone.
- "I found no such moment" means: not among the 384 places of `pleased`, and not in the phases' turns.
- The oldest talk, before 18 August, isn't in the conversation. What was said by voice elsewhere isn't either.
- The talk since 31 December, 06:30, was still going on. I read of it only what is cited.
