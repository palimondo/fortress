# 2026-09-28: the brief that said "verify, do not trust"

Written from the talk, the worker's transcript, its note and the commits, before the account was opened.

## What the day was

**What brought it up.** Batch 7 landed at about 04:00 UTC. The coordinator reported one error "that needs a decision from you", the `comprises` clause of `AnyIntegral` (cc8143fe-da55). The curator answered "Nine steps?" (0d32fe8f-b05c). The coordinator admitted that it had passed the fork on unprepared, and listed what was already on record: the checker fix parked on 09-21, and the library-only shapes that rung H had measured only hours before (6030afb2-5bcf). The curator agreed to a judgement by Fable (44613fe5-69b7). At 04:40 a clean Opus worker, a58f58406d1ea6d72, was launched to list and measure every way.

**What the brief said.** It listed the record's findings under the words "What the record already holds (verify, do not trust)". It then asked for each path "measured, on today's tree", for each of rung H's shapes and the parked fix to be measured again, and for the count, the distance, the interpreter tests and both microGPT checks for each way. It gave no bound.

**What the curator saw.** At 07:03 the worker had made some 295 calls. The curator asked what in the prompt had set off "this deep side quest", since a type-theoretical question should be answered from the theory and a few declarations. They asked for a direct answer without self-reproach, for a cheap worker to sort the calls, and for the worker to be left alone (038e8b28-60da). The coordinator named four instructions in its brief, and the cause: it had reused the template of earlier clean workers, for whom nothing had been measured yet (2503c678-183f).

**The turn.** At 07:11 the curator no longer wanted to let it run. Steer it to the one new measurement, limit the damage, and put a better procedure into the protocol: "It is not necessary to self-flagellate" (de918828-5c79). The coordinator sent the narrowing at once, without waiting for the summary (cb0a4555-5d9f, a35f6b8e-ef89), and changed principle 5 of the protocol (`75b87fee3`): a brief hands over measured findings to cite, names the one new thing to measure, and a finding is measured again only when the tree has changed under it. The clean worker is clean of our options, not of our measurements. The curator then asked whether the repeated runs could still yield something (6fb36d1f-263d). The worker was asked for a last section that compares its numbers with the recorded ones, with no new runs (d671c904-cf64).

**What the worker had really done.** Sonnet's summary (ab4c1675be740f8e5, passed on in cb6d5a20-42e8) counted 66 waiting calls, about 90 of 142 minutes. The coordinator told the curator that distance runs, interpreter-test passes and microGPT checks lay under that waiting. The transcript and the note (section 5) do not bear this out. No distance run of a way and no interpreter-test pass ever started: they stood in a queue. The time went into count-stage runs of about a dozen library variants, the 39 compiler tests on `comprises`, load tests of C4's check cut at 600 s each, and probes of a program's own integer type, on a machine with a load of 10 to 17. One pair of microGPT checks ran from 06:56.

- The new thing was nearly all measured by 06:19: both forms of the checker fix at 05:27, the compiler tests at 06:07, the false-list probe at 06:19. Only the two guarding tests were still to run.
- The narrowing was sent at 07:11 and reached the worker at 07:16, because the worker sat in a ten-minute wait. It then stopped the queue, ran the two tests, and handed in at 07:26. So the steering saved the queue, not the two and a half hours.

**What came of it.** The note `explorations/reviews/anyintegral-comprises-ways.md` (`7e412c7c8`) has twelve ways. Its coda found that every repeated number agreed with the record or differed by a named change of the tree: 87 errors against rung H's 190, since rungs A and B had landed in between (56a34427-4b38). Not all of the breadth was waste. A shape that nobody had tried, `Integral` taken out from under `AnyIntegral` with its exclusions restated, passed both microGPT checks and became option 3. The Fable judge was told to cite and measure nothing, and was done in 20 minutes (`4359d24f5`, 9afabbe3-8ff3). The curator weighed options 1 and 2, read the judge's section, and chose option 1, the narrow checker fix (e6d0402b-3225). It landed as batch 7C at 16:48 (d9783f0b-5eca).

**Afterwards.** The paused probes of batch 7b resumed under the new rule the same morning (a75ee5af-2ff8). In October the rule was reworded for the skill as "look for its result on record", which sent an agent on a search without bounds. On 10-06 it was put back: finding what is on record is the work of whoever writes the brief (13c532c6-0180, ed318f36-c5bb).

## What I would tell a colleague

- Write into the brief what is measured, with its source, and the one thing that is not. "Verify" and "for each way, measure" multiply each other.
- A template carries its assumptions along. Ask whether its measurements are already on file here.
- Look at what a side worker is doing after an hour, not only whether it runs. Two check-ins (058c8fcc-6605, adc9a904-a4db) called this one fine.
- Before you say what a worker's time went into, look at what was running, not at what the brief asked for.

# The account, held against the day

I checked the account's figures and its less obvious claims against the transcripts, the briefs and the commits. Almost all of them hold. What follows is ordered by weight.

## What it lacks or has wrong

1. **It sends the later reader to a rule that is no longer there.** "The rule stands in principle 5 of the protocol" was true on the day. The protocol was retired on 2026-10-13 (`fe4dcc1e4e`) and is now a pointer. The rule stands today in the `coordinator` skill, `references/delegating.md` ("What was measured holds until the code under it changes, so give it as known"), and in `explorations/coordinator/batch-roles/every-role.md` ("Do not run again what stands"). The rule also has a later story that the next writer of a brief needs. Reworded for the skill as "look for its result on record", it sent an agent on a search without bounds. On 10-06 the search was given back to whoever writes the brief (13c532c6-0180, ed318f36-c5bb). The account's heading says "since then", so a reader expects this.

2. **It names the largest cost and draws no practice from it.** The section on cost shows that long waits made 5.5M of the 6.1M tokens. The section on method, which is what a reader copies, speaks of citing and of leaving out heavy runs. It never says what to do when a new run has to be long: a worker's cache lives five minutes, so either the waits stay shorter than that or the worker carries less context. The outcome admits that the two effects were not told apart, but the reader still leaves with only half of the lesson.

3. **It lets the reader believe that the heavy runs ran.** Point 3 says that every way was to go through all the long runs, point 4 that the worker was to stop each long run, and point 6 passes on the coordinator's conclusion that "the long runs had mostly repeated the record". Point 7 corrects how much was new, but not what had run. The coordinator had told the curator that distance runs, interpreter-test passes and microGPT checks lay under the waiting (cb6d5a20-42e8). By the worker's transcript and section 5 of its note, no distance run of a way and no interpreter-test pass ever started. The waiting was for count-stage runs, compiler tests and load tests cut at ten minutes. Somebody who was there would want to know that the picture they were given that morning was partly wrong.

4. **It does not say how little the steering could still save.** The one thing that the narrowed worker was told to measure was nearly done by then: both forms of the checker fix were counted at 05:27, the compiler tests were in at 06:07 and the false-list probe at 06:19. Point 7 gives the compiler tests only. So the message mostly emptied a queue. For the reader the lesson is to look into a side worker within the first hour. The coordinator's check-ins at 05:31 and 06:32 had only noted that this one was running, and it was the curator who noticed. The account mentions neither.

5. **It smooths over the curator's turn.** At 07:03 the curator said three times to leave the worker alone and let it run its course. Eight minutes later, after the coordinator's answer, they wanted it steered and called the brief a major mistake. The account has "then asked for more". Somebody who was there remembers the change of mind, and it shows what an honest answer about the brief set off.

6. **Two small slips.** Before the message the worker had loaded ten changed forms of the library under walk, not eight: two placeholder forms came after its commit of 06:33. And on the other passages of the specification the curator had answered by the evening, with a condition: they would decide in the morning, and if the queue needed it, Fable's recommendation was to be taken (40684802-dd11, 20:10). "Had not yet answered" leaves that out.

## What it has that is not of this matter

Little. The last paragraph of the outcome, on four rungs that ran a long count again, belongs to the study of the batches. It is short, and it guards against the belief that the new wording of briefs ended all repeated measuring, so it can stay. The second open point, on other passages of the specification, helps neither reader.

## What it has better than my page

- **The cost.** I counted minutes, as the sorting of the calls had. The account found that ten waits of 7 to 10 minutes each made the worker write its whole context anew. I recounted this from the transcript: ten writes, 5.51M of 6.14M tokens. It is the most useful finding of the episode, and nobody had it on the day.
- **The later briefs.** It read the three next briefs for clean workers and says what they had in common, with their time and tokens, and it warns that the comparison is not exact. My page only says that the rule was used.
- **The matter.** It explains the clause and the nine steps in a few plain sentences, so that somebody who was not there can follow.
- **The breadth was not all waste.** It says that two of the four options rested on runs that were new. I had one of them.

## The three answers

**Would somebody who was there find the day again?** Yes. The question, the four instructions, the narrowing, the coda, the judgement and the choice stand in the right order and with the right weight. They would miss the curator's change of mind and would not learn that some of the runs they were told about never started.

**What would somebody with the like work do differently?** They would hand over what is measured as findings with their sources, name the one new measurement, leave out the heavy runs, and keep the judge from measuring. They might look for the rule in a retired file, and they would have to work out for themselves what to do about long waits.

**Grade: 4.** It is sound and worth its place. Points 1 and 2 should be mended, and points 3 and 4 need a sentence each.

**What in its build brought this about.** The account is closed at the end of its day, while its heading and its outcome speak in the present tense, so the rule's later home and its later failure fall outside and nothing says so. Cost and method are separate sections, and the method was drawn from the later briefs alone, so a finding that the account made itself, in the section on cost, never became a practice. The course follows the messages one by one. Where the coordinator told the curator something that the transcript does not bear out, the account repeats the message as what was concluded and corrects it only in part.
