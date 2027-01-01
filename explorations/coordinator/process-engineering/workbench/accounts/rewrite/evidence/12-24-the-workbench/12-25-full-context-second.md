# 25 December 2026: does the coordinator work worse when its context is full?

## The days, told from the sources

**What was there before.** The curator had long called it the "dumb zone": deep in a full context the coordinator no longer follows instructions. On 19 December, at 501K, they spelled it out and asked that it be looked at "based on data" over some months (`2fc9b2cc-4752`). The coordinator answered that it cannot judge its own decline, but that the curator's rebukes could be counted by context size (`66d2936a-ffee`). Nobody did it then. On 24 December the worry went into the skill as the reason for clones, "because deep in a full one you follow instructions worse" (proposed in `46bce2ce-d641`), and the coordinator itself wrote of "a full context, where most of my mistakes happen" (`ded303f3-0d7f`), without a count.

**What brought it up.** Just after midnight a compaction was being prepared. The curator asked the coordinator to read the curator's talk with the probe session about versions and context sizes (`3c759f5e-8a32`). The coordinator reported that newer versions of Claude Code compact near 400K by themselves, while this session's version compacts at 784K. The boot alone takes about 230K, so a lower limit would leave little room. It advised `/autocompact 1M`, and said that it had not read the documentation itself (`fae7e2f1-4c9a`).

**The curator's question, 00:15** (`5b2593c6-0111`): check the documentation for why the default was lowered; "I guess my dumb zone accusations are vindicated?"

**The answer, 00:16** (`b0bcfd81-4b4f`): "Partly." The documentation names cost ("to lower the cost of long sessions"). It names performance only in passing, and says nowhere that the model gets worse above 400K. So it neither proves the curator right nor contradicts them. But it can be counted now: the study of the mistakes had left 400 judged cases of 15 to 24 December with their message IDs, and the workbench knows how full the context was at each. A fresh worker was already started (`a0942f23e1140db15`). It was told to take no side, to use the place of the mistake and not of the reaction, to find the right denominator, and to separate fullness from late hours and hard subjects. The coordinator wanted to wait for the count before it fixed 1M in the project's settings.

**Beside it, 00:21** (`dde175db-f87b`): the curator wanted the record consolidated, so that work starts from a smaller context; "Problem for later". It went on the held list (commit `1cc0fdb637`).

**The result, after 15 minutes, told at 00:32** (`87343478-9e5f`; report `explorations/coordinator/process-engineering/full-context-2026-12-25/REPORT.md`, commit `5502269118`):
- About one answer in three holds a mistake that somebody named, level from 250K to the compaction at 785K. 3,443 older turns make this fairly sure. The nine judged days alone would still allow a rise from 34 to 50 in 100, and the model of today has too few turns.
- The turns just after a compaction were no better than those just before it. The boot turn is the worst, with 44 to 49 in 100.
- It cannot show shallow thinking that nobody named, nor whether a boot far below 250K would be better. One sign points the curator's way: since 15 December their no outweighs their yes more as the context fills. The older talk does not have it.
- A proper test would put the same questions to copies of one session at three sizes. It was not planned.
- The coordinator concluded that quality gives no reason to compact near 400K.

**What came of it.** The curator did not answer the result. The morning brief gave it one line (`7a944587-ccee`). When the skills were rewritten that night, the reason for clones was changed: no longer "you follow instructions worse", but the room in the context and what a compaction loses (commit `91fccf8516`; the ground is in `.claude/skills/coordinator/references/sources.md`, line 14). At 16:17 the coordinator repeated the finding in its history of the boot: "a full context costs us room more than it costs quality" (`4b6ff496-db11`). I found no entry for the compaction limit in `.claude/`. At 16:17 the coordinator said that the 400K limit does not act on this session, for a reason that it does not know: with the newer version it had stood at 659K and nothing was cut. The curator kept their view, and spoke of the dumb zone again on 31 December (`1ffdcf07-a977`).

**For a colleague.** Don't give fullness as the cause of a mistake, and don't promise that a compaction will make the work better. Don't say either that the dumb zone is disproved: named mistakes do not rise between 250K and 785K, and that is all.

(While searching I came upon one message of 31 December about the accounts, `c550a8f0-46dd`, which the brief asks to leave alone. Nothing above rests on it.)

---

# The account held against the days

I read `12-25-full-context.yaml` after the page above was saved. Afterwards I only replaced some pronouns in that page.

## What it lacks

1. **The same question had been answered some hours earlier, and the coordinator forgot the answer.** This is the weightiest gap. At 21:22 on 24 December the coordinator told the curator, as a result of the study of its mistakes: "A full context doesn't explain the faults" (`71287615-325a`). The study itself says: "A full context as such is not the cause", fairly sure, from plain counts for each band of fullness (`explorations/coordinator/process-engineering/skill-principles/evidence/mistakes-2026-12-24.md`, point 5). At 22:27 came a compaction. At 23:05 the coordinator wrote of "a full context, where most of my mistakes happen" (`ded303f3-0d7f`). At 00:16 it answered the curator's question without a word of the earlier result.
   - The account has the sentence of 23:05 and not the one of 21:22, so the reader takes the sentence for an old belief that nobody had tested yet.
   - It mentions the earlier study twice, as the source of the 400 cases and for the kind "acting without a clear yes". It never says that the study had answered the main question.
   - For somebody with the like work this is the most useful lesson of the episode: look first whether the last study has the answer, and don't state a cause from feeling when a count of the same evening says otherwise. My own page lacks it too. I found it only when I checked the account.

2. **The advice to send `/autocompact 1M` is missing.** The coordinator gave it at 00:10 (`fae7e2f1-4c9a`), as a setting saved for the account that should outlast a new container. I found no answer to it. The account says under `open` only that the 1M was not fixed in the project's settings. Whoever meets the 400K limit one day would look here for both ways. A half sentence is enough.

## What it has wrong

I found no wrong statement of weight. I checked the numbers against the report, the compactions at 784K and 785K, the version 2.1.357 in the transcript, the change of the rule on clones and the quotations. They hold. I could not confirm one detail: that the changelog calls the new default "rolling out". I did not find these words in the raw records that I searched, but I did not search all of them.

## What is not of these days' matter, or too much

- `method` and `result` retell much of the report: the number of cases placed by the marks and by reading, the number of turns under 200K, the twelve kinds. The report stands in the repository and is named. The reader needs the finding, how sure it is, what it cannot show, and the two traps of such a count (the place of the mistake and not of the complaint; the boot turn apart). This does no harm, but it takes the room in which point 1 should stand.

## What it has better than my page

- **The version.** The coordinator had explained the missing limit by an old Claude Code, 2.1.263. The account found that the session's own transcript names 2.1.357, so this explanation was wrong. My page repeats the coordinator's statement at the start without doubting it. This spares a later reader a false cause.
- **The coordinator told the curator that the reason in the skill had changed** (`f74e6609-ef74`, 02:24). My page has the change without the message.
- **The afternoon:** the curator's own words on the 400K limit and on fresher contexts (`97663946-e9f2`) are what led to the trace. My page has only the trace.
- **The size of a proper test,** and the sentence that the count is no argument against the wish for a smaller boot. The second keeps the result from being used for more than it shows.

## The three closing points

**Would somebody who was there find the days again?** Yes. The occasion, the question, the answer "partly", the worker sent at once, the result with its limits, the silence after it and the change in the skill all stand there in the right order. They would miss that the coordinator had already told them the result on the evening before.

**What would somebody with the like work do differently because of it?** They would not blame a mistake on a full context, and not expect better work from a compaction. They would not call the belief disproved, and would not use the count against a smaller boot. If they count something themselves, they would place each mistake where it was made and set the boot turn apart. They would not learn to look first for the answer in the study of the day before.

**Grade: 4.** It is right, fair to the curator's view, and usable. One addition of two or three sentences in `matter` would bring it close to 5, and cuts in `method` and `result` would make room for it.

**What in its build brought the gap about.** The account takes the single day as its span and the report as its backbone. What came before is told as the history of a belief, by the messages that state the belief. The message of 21:22 lies in a list of results on another topic, the mistakes, so a search by this topic's words passes it over easily. The study's finding is known to the account only through the report, whose last section mentions it in one sentence.
