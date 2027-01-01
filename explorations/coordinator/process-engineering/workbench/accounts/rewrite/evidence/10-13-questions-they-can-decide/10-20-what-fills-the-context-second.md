# What fills the coordinator's context, 2026-10-20

## The days, before the account was opened

**What brought it up.** The coordinator had compacted at 01:00 UTC and watched climb batch 19 through the night. At 06:02 the curator pasted the usage page: 687K of 1M tokens, 69 %. They wondered whether to compact (`ee5e71cd-565f`), and asked whether enough was delegated and why the context filled so fast (`21608b78-2a34`). The coordinator measured its own transcript since the compaction and answered (`5e9ef4d4-8bc4`) that ten workers had done the heavy work, and that the rest came from three sources:
- a reminder from the harness that pasted 217 old to-dos into the context 22 times, about a third of everything by stored size;
- the boot's reads, about 100K tokens, with INDEX put at 57K;
- its own work, about 100K tokens.

It proposed three fixes: clear the to-dos; read only the last 60 lines of INDEX at boot and search the rest; give PLAN's updates after a landing to a worker. The second was its proposal of 16 October (`75038fd4-2d69`, `319f6bdf-5446`), still unanswered, and mentioned again that night at 00:09 (`b593fc89-ebfa`).

**The task list.** After the compaction the curator said "Do now if not done yet" (`c2785166-4201`), and the coordinator moved the 217 files into a backup (`ed409f55-3a68`). At 06:34 the curator asked what the to-dos were, how they came about, and whether anything in them was still to do: they don't want problems swept under the carpet, but met at the root cause (`08e339b2-bde5`). The coordinator checked them: 209 done, 8 left "in progress" by agents that had in fact finished. The agents of climb batches 14 to 19 had written them into the one list that they share with the session. It wanted to forbid the agents the task list (`dd68f4ea-b926`). The curator refused (`979db37f-b282`): if it is the workers' natural instinct, let them, and sweep when a batch lands; and was the ban based on any analysis that the writing doesn't help them? They named the questions and a Sonnet archaeology for it. The coordinator admitted that it had proposed the ban without evidence (`e3f07a74-aa57`).

The report (`process-engineering/task-list-archaeology.md`, `247bced1be`; told in `6ce5ba62-0b06`) found:
- Nothing tells the agents to write there. The more tasks an agent sees at its start, the likelier it writes too.
- No agent ever reads the list back by a call, and users and non-users both finished every last step.
- 97 % of the listed lines are other agents' tasks. The reminders' share of the batch agents' input rose from 1 % in batch 14 to 15 % in batch 19.
- The coordinator had silently cleared a first list of 59 on 13 October without mending the cause, so it came back.

The agents kept the tools, and the coordinator wrote `tools/sweep-tasks.py`. At 11:52 the curator thought that a clean list needs no rule in the skill (`4f8c05e6-ae76`). The coordinator disagreed on one point: one line in the landing's steps, for itself and not for the agents, since a compaction would make it forget, as after 13 October (`c2835993-fe75`). The curator's "Sure. Go ahead." stood under a quotation of another question, about the demos. The coordinator said openly that it took it as the yes to this line (`205cf687-b552`, `a915ef3c-73d5`), and nobody objected. The line became step 1 of "The landing" in `batch.md` (`222c9d5fe9`) and stands there today. Batch 20 started with an empty list: one agent of eight wrote to it, and the reminders took 1.0 % of its input against 14.8 % (`2b0509c7-475a`).

**INDEX.** At 11:57 the coordinator listed the old proposal among the answers it was owed. At 12:07 the curator said why they never answer it: they have no data. Reading INDEX whole is the mechanism against their worry, a repository that is only written to. They suggested an archaeology, and asked beforehand what "I used it once" would mean, and whether old notes should be retired (`205cf687-b552`). The report (`index-use-archaeology.md`, `31723d98b3`; told in `c3e34b72-4b86`), over 27 boots in 13 days, found:
- INDEX costs 84K tokens a boot, not 57K, which is nearly half of the boot's reads.
- 55 uses of a note, about 10 %, in 19 of the 27 boots, came only through the whole read. They fed 21 briefs and 10 answers, and no decision that it could find. The median age was 5 days.
- The last 60 lines held half of them (28 of 55). With a search on the topic's words, 25 of 31 episodes would have been complete.
- The coordinator had never once run the INDEX search that the boot offered.
- It could not see a line of INDEX that silently stopped a duplicate.

The coordinator recommended the last 60 lines at boot, and a search before each brief and each ask. House cleaning was not needed, since an unread note costs nothing. It held the formal ask until the review list's rule was answered.

**What came of it.** The ask was never put that day. The curator took the review list first (`a9e2b8d7-c8d3`), and review item 1 went wrong. By 13:49 the context stood at 537K again, and the curator blamed the coordinator's "dumb zone" (`85818fdb-9d63`). They took a one-time light boot without INDEX, FACTS and POSITIONS for the post-mortem. So the day ended with the to-dos settled and INDEX open. It was still open on 22 and 23 October (`8b1203e0-c714`, `883c1fc6-aba2`), where the coordinator misquoted the study as "nearly all" in the last 60 lines. It was settled on 16 November and not as proposed: INDEX is searched and never read at boot, not even its tail (`8b16560989`, `4a6cf3fb-c184`).

**What I would hand on.** Measure the context from the transcript before you explain it. Ask for the cause and for evidence before you forbid a habit. A clean-up without a step in a procedure comes back. If a question stays unanswered for days, ask what the answer lacks; here it was data, and the data took 25 minutes.

## The account, held against the days

(The page above was saved before the account was opened. One time in it was corrected afterwards, 13:42 to 13:49, and one ID was added there.)

The account is right in nearly all that I could check, and it is fuller than my page on both studies. What follows is ordered by weight.

**What it lacks or has wrong**

1. **It doesn't say what a full context did to the work on that same day.** The curator compacted after the morning's talk, and the boot ended at about 308K (`ed409f55-3a68`). At 13:49 the context stood at 537K again, although the list of to-dos was now empty. The curator had by then turned down two attempts at review item 1 and been confused by a third text. They laid this to the coordinator being "deep in your dumb zone" (`85818fdb-9d63`), and had fresh workers put the same question, one of them blind, to test whether the length of the context was the cause (`1b3f4f92-88d7`). At 17:14 they ordered the light boot, to have the "context window free and your reasoning abilities at the peak" (`1920fbf4-8b46`). The account says only that "the first item of that queue took up the talk" and that the curator "ordered one boot without INDEX, FACTS and POSITIONS, for a single talk". The reason is missing, and it is the reason why the whole topic matters. Somebody who was there would miss it first. Somebody who was not reads the episode as a matter of saving tokens. Two sentences in `open` would mend it. The dispute over the review item itself belongs elsewhere.

2. **It passes over what its own source shows about the last 60 lines.** The report also tested the search alone. It found all the notes in 24 of 31 cases, some in 4 and none in 3. With the last 60 lines added it was 25, 5 and 1. So nearly all of the gain lies in the search, and reading the tail adds little. The coordinator did not see this either, and the account gives only the combined figure, beside "about half stood in the last 60 lines". A reader with the same decision before them would take the tail to be half of the remedy. The later settlement agrees with the report: since 16 November INDEX is searched and not read at the boot, not even its tail (`8b16560989`).

3. **It leaves out the limit on that figure.** The report says that the worker chose the search words itself, on 20 October, from the description of each step or the curator's message ("Word choice is mine"). The account's `method` says "a search with the words at hand at that moment", which sounds as if the coordinator's own words had been tried. The recommendation rests on this number, and the coordinator had never run such a search, so the reader should know that it is an estimate.

4. **The sentence on the corrected first count misleads.** The account says that the study "corrected the first count, which had put the reminders at a third of all that had come in", and that the stored form is three times as long as what the model sees. A reader concludes that the true share was about a tenth. But the study gave no new share. The other parts of the first count were also taken in stored characters. With the study's own figure, 22 copies at 5.5K to 7.5K tokens make 120K to 165K. The context grew by about 580K, from about 110K after the compaction to 695K. So the share was between a fifth and a little over a quarter (my calculation), and the list was still one of the largest single items. The size per copy is worth keeping; the word "corrected" needs this beside it.

5. **`open` ends on a state that no longer holds.** "So the rule to read INDEX whole at the boot still stood" is true for that evening. The account is read months later, and the question was settled on 16 November. If the accounts may point forward, one clause would do. If they may not, the reader needs another way to learn that the matter is closed, or they will take up the proposal of the 60 lines again.

6. **The first question gets no answer.** `matter` says that the curator asked whether to compact. The coordinator said that it was safe (`31a68e7a-f14f`), and then that it would be a good idea after the clean-up (`5e9ef4d4-8bc4`). The curator compacted first, and the to-dos were cleared at the next boot. One clause is enough.

7. **"Only now did the coordinator look" is a little too hard.** Before it moved the files, at 06:18, it had counted their states, 209 completed and 8 in progress (`dc2f5fa5-48d8`), and it made a backup. What it had not looked at was what the items were, where they came from, and whether the 8 were really done. The account should say that, since the lesson lies in the difference.

Smaller: the title says "context full", but it was 69 percent full.

**What it has that is not of these days' matter.** Nothing that disturbs. The sentence on workers launched singly is of use, because it tells where the problem cannot arise.

**What it has better than my page**
- The numbers on how the agents take to the list (2 of 6 against 24 of 25), with the warning that this is no proof.
- The restart, after which new agents ticked off old items and did the steps again all the same. This is the only use of the list that anybody found.
- What the coordinator said beforehand about how the count on INDEX would be read. This is good practice and I had left it out.
- A `method` that somebody could repeat, with what the count cannot see.
- The correct statement that FACTS, POSITIONS and the plan cite 40 percent of the notes only together with the skills. The coordinator's message had left out the skills.
- The sweep with `--running`, as it is used.

**Would somebody who was there find the days again?** Yes, the morning and noon almost completely: the question, the count, the refused ban, the two studies, the "Sure. Go ahead." under the wrong quotation, and the reason why the INDEX question had stayed unanswered. They would miss the afternoon, when the context was blamed for the bad explanations.

**What would somebody with the like work do differently?** They would measure a context from the transcript before explaining it. They would look for evidence before forbidding agents a habit, and put a clean-up into a procedure instead of doing it once. They would know how to count whether a file read at each boot is worth its cost. On INDEX itself they could go wrong: they might bring back the tail of 60 lines, which the numbers hardly support, and they would not learn that the question is settled. They would also not learn that a long context was held to harm the quality of the talk, and not only its cost.

**Grade: 4.** It is sound and useful, and five or six sentences would mend it.

**What in the way it is built brought the faults about.** The account follows the two studies, and its `course` retells each report at length. So it is strong where a report exists, and weak where the matter shows only in the talk, as with the curator's judgement in the afternoon. That judgement was made in the talk about the review item, so it seems to have been left to another episode, and only the bare order for a light boot remained here. The figures on INDEX follow the coordinator's message more than the report's section 4, which is why the search alone and the worker's choice of words are missing. And an account that ends with its day has no place for how an open question was later settled.
