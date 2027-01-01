# 28 September: the brief that said "verify, do not trust"

## The days, before the account was opened

**What brought it up.** Batch 7 landed at about 04:00 UTC. It left one early error in the compiled checker's reading of the library: `AnyIntegral`'s `comprises` clause. The coordinator put it to the curator as a decision to take. He answered with two words, "Nine steps?" (`0d32fe8f-b05c`). The coordinator said no, it had not had them, and listed what the record already held: the checker change parked on 09-21, measured then in a form of 5 and one of 14 lines, and the library-only fixes that rung H had measured that same day (`6030afb2-5bcf`). It proposed an Opus worker that had not seen the project's notes, to list every way and measure each on both execution paths, and then a judgement by Fable. The curator said yes to Fable (`44613fe5-69b7`).

**The brief** (worker `a58f58406d1ea6d72`, started 04:40). It named the records well, under the heading "What the record already holds (verify, do not trust)". Then it asked for what each path does today, "measured", with the count and distance stages, the interpreter tests and both microGPT checks; for the parked checker change and "each library shape rung H measured", again on today's tree; and for the effect of every way on all of these. It also told the worker to read FACTS whole.

**What the curator saw.** At 07:03, after some 240 calls by his count, he asked how the prompt had led to this "deep side quest" (`038e8b28-60da`). He took it for a question of type theory, to be answered from the theory and a few declarations and their effect on the checker. For him the nine steps are a way to brief him on unfamiliar ground. He wanted the worker left running, a direct answer about the prompt without self-reproach, and a cheap worker to summarise the calls.

**The coordinator's answer** (`2503c678-183f`). Four instructions had added up: "verify, do not trust"; the measuring of today's state with named heavy tools; "measured again on today's tree"; and the full round for every way, which multiplied the rest. The brief came from the template of earlier clean workers. There nobody had measured the ways, so measuring them was the evidence. Here most had been measured hours before, and the template did not scale down. The one thing it called new was the parked checker change on today's tree.

**The turn.** At 07:11 the curator went further (`de918828-5c79`): steer the worker to the necessary measurements only, and put a better procedure into the protocol; "It's not necessary to self-flagellate." The coordinator did not wait for the summary. It narrowed the worker at 07:11:39 (`cb0a4555-5d9f`): cite rung H, stop the long runs unless they end within about five minutes, measure only the checker change, write the note. The protocol was changed a minute later (`75b87fee3`, told in `a35f6b8e-ef89`): a brief hands over measured findings to cite, never as claims to verify by running them again; it names the one new thing to measure; a finding is measured again only when the tree has changed under it, and the brief says what changed; a clean worker is clean of our options, not of our measurements.

**Something from the waste.** The curator asked whether the repeated runs could still be of use, without much new work (`6fb36d1f-263d`). The worker was asked for a last section that compares each repeated number with the record, with no new runs (`d671c904-cf64`).

**Where the time went** (Sonnet's summary, with the coordinator's judgement of need, `cb6d5a20-42e8`). Of the first 295 calls, 66 were waiting on background runs: about 90 minutes, two thirds of the time. About 120 were quick reading. Git history (38 calls) and the peers (11) were cheap.

**What came of it.**
- The worker ended at 07:26, after 2 hours 46 minutes and 321 calls. Every repeated number agreed with the record or differed by a known change of the tree: 87 errors against rung H's 190, because rungs A and B had landed since (`56a34427-4b38`; section 6 of `explorations/reviews/anyintegral-comprises-ways.md`).
- Not all of the wide search was waste. Before the narrowing it had run the checker change over the 39 compiler tests with a `comprises` clause. The broad form turns one red and the narrow form none, and this was not on file. It had also found a library spelling that keeps both microGPT checks at 40 of 40, which became option 3.
- The narrowing stopped the distance stage and the interpreter tests, neither of which had given a result (section 5 of the note).
- The Fable judgement was briefed the new way, to cite and to measure nothing, and to name gaps instead. It took 19 minutes (`9afabbe3-8ff3`). The curator chose option 1, the narrow checker change (`e6d0402b-3225`), which became batch 7C and landed at 16:48.
- The next nine-steps briefs, the same evening on items 26 and 30, have a paragraph "On record, to cite and not re-measure", say "Measure only what no record answers", and forbid suites, count and distance runs. Each took 26 minutes.
- The rule did not reach the batch at once. The process review of that afternoon found four rungs that had measured the distance again on an unchanged library, 87 minutes of machine time (`62c5f173-fb8e`). The curator then had rungs take the landed gate's numbers as their "before" (`cd24532d-1ede`, `1da5e3f1-346e`).
- On 6 October the rule, as rewritten in the skill, had turned into a search for results without bounds. The coordinator's answer was that finding what is on record is the work of whoever writes the brief (`13c532c6-0180`).

## The account held against the days

The account tells the right episode, and nearly every sentence stands in the sources. I checked the four causes in the brief, the narrowing message, the rule in the protocol, the last section of the note, the three later briefs with their tokens and minutes, and the 87 minutes in the batches. The faults below are in what it concludes. The weightiest comes first.

**1. The 6.1M tokens are given the wrong cause, and this is its first line.** "A worker measured again for 6.1M tokens what the record held" makes the whole worker's figure the price of repeated measuring. The worker's transcript (`agent-a58f58406d1ea6d72.jsonl`, the usage of each answer) shows something else.
- 5.5M of the 6.1M were written in ten single answers. Each came after a wait of 7 to 10 minutes for a background run, and each wrote the whole context into the cache again, 466K to 640K tokens. All its cache writes were of the five-minute kind, so every such wait outlived the cache.
- The context was that large because of the reading. It stood at 370K after the first 13 minutes, when the worker had read FACTS whole and the other records, as the brief told it.
- So the cost was a large context multiplied by the number of long waits. A new and necessary measurement with the same waits would have cost the same. A reader of the account learns only to avoid repeats, and will let a worker with a full context wait ten times on runs that are new.
- For the same reason "the reading ... had been cheap" is true of minutes only. The summary said "each quick" (`cb6d5a20-42e8`), and it did not speak of tokens.
- The comparison with the three later workers (0.33M to 0.46M) has the same gap. It is offered as the effect of the rule on citing. Those briefs also forbade or bounded the heavy runs, and that alone takes away the long waits.

**2. It says that only one thing was new, and that most long runs repeated the record. The worker's note says otherwise.** Both statements are the coordinator's, the first made at 07:04 before the results were in, the second at 07:16 before the note was written. The account gives the first as fact, and the second without saying whose judgement it is. My own page repeated the first too easily as well.
- By the note, the walk runs that repeated rung H's were those on three library shapes (`open`, `sketch`, `self`). At least five others were new: the 2008 clause, the clause open in the api only, the placeholder marker, `Number`'s clause carrying the closure, and the sketch with its exclusions restated. So was the walk edit that stops the overflow.
- Two of the four options that the curator then got rest on these: option 2 on that walk edit, and option 3 on the restated sketch, which passes both microGPT checks (`6e7c8f12-7422`).
- The run over the 39 compiler tests, which separated the broad checker change from the narrow one, was also done before the narrowing. The coordinator called it "the evidence the decision needs, and it wasn't on file" (`cb6d5a20-42e8`). The account does not mention it.
- No distance run finished at all (sections 2 and 5 of the note), though the account names its 14 to 24 minutes as part of the cost.
- Somebody who was there would miss this. Somebody who was not would take "ask only for the one new thing" as free of cost, though a brief so narrow would have left out the later option 3.

**3. It does not say what became of the decision.** It opens with "one decision to make" and never returns to it. The Fable judgement was the first piece of work briefed under the new rule. It measured nothing, named gaps instead of probing them, and took 19 minutes. The curator chose the narrow checker change (`e6d0402b-3225`), and it landed the same day as batch 7C. This is the best evidence in these days that a brief which only cites can carry a decision, and "worked" leaves it out.

**4. The open point was answered the next day.** The review of batch N, filed on 29 September (`explorations/reviews/batch-N-review.md`, "Re-measuring what the record held"), found that no rung ran a stage again on its unchanged base. One rung did run a count that its edit could not move, because the batch's record asked for it. The account leaves the reader with "not seen yet". The rule's later turn is missing too: by 6 October its wording in the skill had made agents search without bounds for earlier results, and the coordinator traced it back to the duty of whoever writes the brief (`13c532c6-0180`). For somebody about to write such a rule this matters more than the gate's list of error sites.

**5. The start is thin.** The question had first been put to the curator without the nine steps, and his "Nine steps?" sent it back (`0d32fe8f-b05c`, `6030afb2-5bcf`). The account says only that he "had asked for the usual briefing". What he takes the nine steps to be, a way to brief him on unfamiliar ground, is also missing (`038e8b28-60da`), and that is his actual reason for finding the experiments excessive.

**What it has better than my page.** It explains its terms, so a stranger can follow it. It gives the reason for the re-runs in the batches, a rule that a rung records its failure before its edit, which is a different cause from the brief's. It has the token figures of all the workers, without which I would not have looked at where they came from. It names the steps of the narrowing message in full.

## The three things at the end

**Would somebody who was there find the days again?** Mostly. The question, the four causes, the steering, the comparison at the end and the rule are there, in order. They would miss the decision itself, and the finding that part of the wide search paid.

**What would somebody with the like work do differently because of it?** They would hand over measurements as findings to cite, name what is new to measure, and say what changed in the tree if something is to be measured again. They would steer a running worker at once. All of this is right. They would not learn to keep the context of a waiting worker small, or to bound its long waits, and that is where nine tenths of the tokens went.

**Grade: 3.** The rule it teaches is the one that was made, and it is told clearly. The first line misstates the cost, and the balance of waste and gain leans on an early judgement.

**What in its building brought this about.** The account rests on the talk, and the talk of 07:04 to 07:16 was a verdict on a worker that had not finished. The worker's note was cited for its existence and not read against that verdict. The token figure was taken as a sum from the usage record and joined to the cause that the talk already offered, without a look at which answers made up the sum. And the account ends with its day, so it gives an open point that the next day's review closes.

**What would mend it.** Take the figure out of the first line, or give it its cause: ten waits, each longer than the cache lives, with a context of about 0.5M. Mark "only one thing was new" as the coordinator's view, and add what the wide search found. Add one sentence on the judgement and the decision. Close the open point from the review of batch N.
