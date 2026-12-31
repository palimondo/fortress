# What the coordinator reads at its start, above all FACTS: 19 September to 2 October 2026

## Part 1. The days, written before the account was opened

**What brought it up.** After each compaction the coordinator reads the record again, and FACTS (what is established about the language, the library and the container) is the largest file in it. On 19 September the curator first asked for more reading, not less: "Read FACTS whole, not just tail!" (39adc1a3-5802.1). Two and a half hours later they asked whether finished matters should not leave the file, so that they no longer confuse a new coordinator or a worker (df223602-b4d8). Both wishes held through all the days: the coordinator has the whole picture without the curator having to be its memory, and it does not start in what the curator calls the "dumb zone", a context so full that judgement suffers (be40d9ec-41a1).

**How it went.** FACTS was cut again and again, and it grew again each time.

| when | what was done | FACTS, bytes |
|---|---|---|
| 19 Sept | split: 19 entries go word for word into FACTS-history (6e3e8cd6-ed2f, `ea1b76992`) | 101,700 to 70,900 |
| 20 Sept | 74 entries that no longer govern the work go to the history (c0db3334-7eff, b7287502-928b) | 107,800 to 52,700 |
| 24 Sept | 19 entries condensed, sections by area (8c4b0a3b-e1a1). Half was promised, a fifth came, because the rest was current (79b26d01-3f3b) | 99,800 to 78,800 |
| 27 Sept | consolidated: "correct and current, but not shorter" (bcfa8e79-87a1) | about 170,000 after it |
| 29 Sept | the consolidation before batch 7b folds new text in and adds 28,000 | 333,000 |
| 29 Sept, night | consolidated by the written rules, with a check that every old entry survives word for word (3548537f-c263) | 333,000 to 326,000 |
| 30 Sept | rewritten without dates and provenance (71e1948e-7063, 6022233b-f92d), merged after batch 7b (ee9701c9-cfef) | 353,000 to 308,000 |
| 2 Oct | 65 entries written by batch workers cut to the fact, its source and its test (acd0f5d6-228a, `d4ddb06c4`) | 310,900 to 218,700 |

The start itself went from about 125K tokens to 245K on 27 September (be47e002-1d40), to 310K on 29 September, to 284K after the rewrite (0917d606-bad7), and to 250K on 2 October (887a3ea4-fbe8).

**What the curator held to.**
- They pay about 125K for a full picture gladly and refuse a target size: quality counts (3f5f3a3a-865d). On 29 September again: fidelity and relevance, not a token count, and by the process already written down, not an improvised one (71621760-4ce5). By then the coordinator had twice proposed targets that the record already ruled out (45abbf89-326d).
- But 245K was too much (be47e002-1d40), and 300K too (b2588646-72aa).
- INDEX, the list of all notes, is read whole at the start. On 24 September the coordinator had skipped it to save tokens and offered to make that the rule; the curator refused (bc8fa1ec-f822). On 30 September it proposed again to take INDEX out (0eda9ce1-8134), and the curator refused again (b88eb4b5-6647). A side agent that holds the record and answers questions was the curator's own idea; the coordinator argued against it, since such an agent answers only what somebody thinks to ask (f302b58e-8f82).
- The history file is the debug build with all provenance; FACTS and POSITIONS are the optimized build, timeless, what is true now (71e1948e-7063).

**What a cut lost.** On 27 September POSITIONS was cleaned of entries that were "only a go". Two of them also held how Fable reviews a batch record. The coordinator had approved the deletions from a list of titles. The method was gone at the next start, and the curator noticed (392028fd-8442, 58b220ad-9cd4, 45c1c35c-5598). 20 entries were put back into the history, and a check script came out of it (`cda7d86a6`).

**What ended it.** On 30 September the curator no longer trusted summaries and wanted the full data: when did the file grow, and through whom (b88eb4b5-6647)? The usage limit stopped the worker for two days. Its answer on 2 October (083ff15d-78fe): batches had added 244K, about 14K for each that landed, because each worker wrote its whole finding into FACTS although its report held it too; the coordinator's own edits were 9%. All cuts so far had treated the stock and left the inflow alone. The coordinator recommended shortening only new entries; the curator chose new and old, before batch 8 (f21f9ac0-a4b9). The rule went into the batch script's prompts, the README, the protocol and POSITIONS (`6a9661477`).

**What came of it.** The start fell by 35K, almost as predicted (9f6e3ca4-8b8d said 250K). The coordinator offered to shorten INDEX next (887a3ea4-fbe8); no answer in these days. Still open: the ten largest entries that do not come from batches, the titles that are no longer true, and the regrouping by topic that the curator had suggested, which the coordinator withdrew to save Fable's budget. The cure slowed the growth and did not stop it: FACTS stood at 245,500 bytes on 3 October and 301,000 on 10 October.

**For whoever takes this over:** measure who writes the file before cutting it; change the writer's instruction together with the stock; check what else an entry holds before deleting it, and prove word for word that nothing is lost; estimate with about 2.5 bytes per token for FACTS, not 3.7; don't bring the curator a target size or a start without INDEX.

## Part 2. The account held against the days

Part 1 stands as it was saved before I opened the account. The figures of the account that I checked are right: the sizes before and after each cut, the shares of batches, workers and coordinator, and the ten consolidations of which eight left the file larger.

**The weightiest first.**

1. **Wrong: "nothing limited a new entry until the day of the last cut" (first sentence, and again under `why`).** The head of FACTS had said "Established facts, one line each" since the file was made on 15 September, and it still said so on 29 September (`8ab10d9de3`, `d1c53a36dc`). The coordinator told the curator so in the very message that the account cites for its `why`: "Its header says 'one line each', but most entries have grown into multi-kilobyte histories" (91f936b9-bb16). The rule that the account blames, "at the length it takes", came into the README only on 27 September (`9e7d12c75`). By then FACTS had already gone from 95,800 to 155,000 bytes in one day, 26 September. So the true lesson is a different one: a short form stood on file and was not kept, on 27 September it was even loosened, and what changed on 2 October is that the length went into the prompts of those who write, the rung's worker and the stage that merges. Until then the merging stage was only told "as one bullet with its source". Somebody who was not there learns from the account that a rule was missing, and will write a rule. They should learn that a rule at the head of a file does not reach the writer.

2. **Lacking: the one harm that a cut is known to have done.** On 27 September entries of POSITIONS that were "only a go" were deleted. Two of them also held how Fable reviews a batch record. The coordinator had approved the deletions from a list of titles, started again without them, and described the review wrongly; the curator noticed (392028fd-8442, 58b220ad-9cd4, 45c1c35c-5598). The texts of 20 entries were restored from git (`cda7d86a6`), and the check that every old entry survives word for word comes from that day. The account says only "No cut was tested for whether decisions stay as good". That is true of FACTS, but it reads as if nothing were known of any loss. It also leaves out that Fable reviewed the pass of 29 September and found six small gaps (2ce384e0-0165). This is what a person who is about to cut most needs: open each entry and see what else it holds. The person who was there would miss it too, since the curator was angry about it. If another account tells it, this one needs a sentence that points there.

3. **Lacking: why INDEX stays, and that it was refused twice.** The account gives one proposal and a refusal almost without a reason. On 24 September the coordinator had already skipped INDEX at a start to save tokens and offered to make that the rule. The curator's answer holds the reason: the maps were built so that nothing is found out a second time, and that nobody asked about a thing does not show that it was not needed (bc8fa1ec-f822). On reading INDEX the coordinator at once found a note that bore on what it had just proposed (434d9474-c017). On 29 September it proposed to compress INDEX to a quarter and withdrew that as well (0999afdc-f9e6, e9160067-3474). The account leaves "INDEX, with 45K tokens now the second largest part of the boot" as open, without this history, and so invites the same proposal once more.

4. **Told askew: who found the cause.** Under `done` "the coordinator showed the curator who had written how much of FACTS". In the days the coordinator had proposed to take INDEX out and said it would not raise FACTS (0eda9ce1-8134). The curator refused, did not trust the summary, and asked for the full data and for the cause of the growth: during batches, or during the reviews (b88eb4b5-6647)? That question led to the remedy. The curator would not find their own part in the account, and a later coordinator does not learn that the measurement should have come before the first cut, not after the fifth.

5. **Lacking: the first motive.** The curator raised the pruning on 19 September so that finished matters "need no longer confuse the new coordinator and workers" (df223602-b4d8). The account speaks only of cost and of a full context. With this motive a cut can be right even where it saves little, as on 27 and 29 September, when stale statements were corrected.

6. **Wrong, small: "A size for the whole of FACTS, 25K tokens".** The 25K were for the whole start (d21ed831-6b26, e66770d6-4baf); for FACTS Fable's proposal said 30 KB. The curator's reply ran the two together, and the account follows the reply. The refusal itself is told correctly.

**Not of these days' matter:** nothing that disturbs.

**Better than mine.** The account says for each cut what the worker was told to keep and to take out, and why a cut of that kind gave much or little. That is its best part, and my table does not have it: outdated entries run out; "when unsure, keep it" changes 17 of 160 entries; a size for the entry and a list of what goes gave 92 KB. It counts the consolidations that made the file larger. It has the 98 KB from probes and judgements, which the remedy of 2 October did not address. And it says openly that nobody tested whether decisions stay as good.

## Verdict

**Would somebody who was there find the days again?** The cuts, yes, one after the other and with the right sizes. The course of the talk, only in part: the skipped INDEX, the lost review method, the refusal to improvise a process on 29 September and the demand for the full data are missing, and those are the moments at which the curator turned the matter.

**What would somebody with the like work do differently because of it?** They would not cut again without changing what flows in; they would write into a brief what stays, what goes and how long an entry may be; they would not propose a target size for the file or a side agent. All of that is right and useful. But they might believe that a written rule is enough, might delete by a list of titles, and might bring up INDEX again.

**Grade: 3.** It is sound in its figures and useful for its method, but its headline names a cause that the sources contradict, and the only known harm is missing.

**What in the way it is built brought this about.** Three things, as far as I can see.
- The account is built around one file and its six cuts. What happened to POSITIONS and INDEX in the same days falls outside that frame, although the first line of the account counts both as part of the start.
- The field `why` asks for one cause and got the neatest one. The rule was quoted from the coordinator's message of 2 October, which calls it "today's rule", and nobody looked up since when it stood.
- The fields ask what was done, not what turned the matter. So the curator's interventions appear as outcomes ("the curator wanted", "the curator chose") without the reason or the occasion.
