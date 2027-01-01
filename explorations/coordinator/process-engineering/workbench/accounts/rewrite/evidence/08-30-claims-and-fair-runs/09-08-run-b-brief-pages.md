# The brief for Run B, 8 to 9 September: read from the days

## What these days were

**What brought it up.** On 8 September at 15:43 the curator asked how the coordinator would go about one more microGPT with all it had learned, "the most canonical Fortress version", and said not to start yet (30cc8dbf-6879). The coordinator proposed to begin from the notation: first write each formula with the ideal Fortress line, then make the language meet that sheet. Around it stood five method elements: an inventory of the language's mechanisms, the library first, a gate for negative claims, rendering inside the design loop, and clean contexts. It split the goal in two: run A, blinded, as a fair comparison with Astra's run, and run B, the best possible, afterwards as the synthesis (bc830393-55f2). The curator agreed and placed the five methods in run B (8ebd03e4-fee4). Run A then took the afternoon and worked almost alone in one context; it beat Astra's.

**The plan is made durable.** At 22:50 the coordinator asked which design should lead: autodiff on scalars, or on whole matrices. It recommended building both and letting the eye decide (a96a24f4-413a). The curator asked whether Run B stood in the handover. It did not; it "lived only in the conversation" (476eb4f7-223e, 45f7b9a4-da7d). The curator then missed the five-step list, asked for it, and decided the design: matrices, because that is the canonical mathematics, because of the layout for speed, and because the mutable gradient field is "root of all evil" (de6a6acb-d0b7). The coordinator wrote a five-step list into the handover (704894cd-a27a, commit 744188b178). It was another list than the one of the afternoon: it came from the retrospective. The library-first rule and the sheet of ideal lines were gone, and nobody remarked on it.

**Where it runs.** The coordinator advised a fresh session. The curator wanted the blinded run's container and branch used again: merge the full tree onto that branch, clear the session, let it pull (6da5ac42-a729, 31e885e6-4a9b, 9fac65a3-f0da, 704aacc9-d521).

**The brief is cut down.** The first draft had about 2,300 words. The curator called it "brutally detailed", feared too much prescription, and pointed out that the blinded run had chosen by itself to work in one thread, with the best result so far (46fd8cc1-dac1). The coordinator found that its own habit, "delegate by default", had leaked into the brief, and that it had turned the lists of things to adopt into twenty requirements. It kept standards, which say how the result is judged, and dropped designs (668f10ff-8ef5). The curator took out two more things: the duty to record decisions, since the transcript holds them (b2631f51-e6e8), and the reporting of each setup stage, with the stop after a successful setup (78d20d96-7dbc). The coordinator had aimed at 1,200 words; the brief that ran has 1,967.

**The review.** The curator asked for an adversarial review (2c86527e-54ed). A fresh Opus worker found 17 faults, 4 of them blocking. The project's own `CLAUDE.md` and protocol, which the session would load, told it to ask the curator and to push to `main`. Nothing guarded against copying the notation of the earlier programs. Three ways to build the graph were called probed, and one was. A path was wrong. The coordinator checked the facts, applied them, and fixed the matrix design as not open to change in this run, telling the curator so (0a2279cf-dd6c, commit 848dfd9f20). The review itself was never committed.

**The run.** The curator pasted one line at 00:55 on 9 September (7294fe7c-48e9). Run B finished 91 minutes later without another word from a human: a verified program, an article, 25 new gaps, and one worker used, for the independent check of claims (01a57f71-d8b4). At 00:58 the curator offered the coordinator an attempt of its own under the same brief; it accepted, on condition that it would not review itself (98514e2d-c6fd, b31cd441-4891). That became Run B2.

**What came of it.** The reviews of 9 September put Run B2 ahead by 6 pairs to 5 with 4 ties, and judged Run B the stronger artifact; together they beat the earlier renders on 12 of 15 pairs (25ddc493-8825). Three traits of the brief show in the results:

- The gate that asks for skeletons before the choice worked. Run B measured the functional form, which the coordinator favoured in the handover, as exponential (6,950 ms against 198 ms at depth 10), and took the tape.
- The brief named two things that a fresh clone did not give: the specification's built table of contents is ignored by git, so Run B had to derive its own; and the probe outputs that the brief asked to keep were ignored too (`*.out`), so all 115 had to be recovered from the transcript.
- The dropped recording had a price that was paid at once. On the morning of the 9th the curator wanted the record of the exploration, and workers extracted it from the transcripts (0e2a14da-3aef, 651ba2b5-dab7). That was possible, as the curator had foreseen.

**For whoever writes such a brief.** State the goal, the standards and the few gates; leave out method, recording and setup chatter. Let somebody cold read it against the files that the session will load by itself. Try every path and every required output in a fresh clone.

# The account, held against the days

I checked its particular claims in the raw transcripts, the brief at commit 848dfd9f20, the reviewer's own text and the reviews of both runs. Nearly all of them hold: the sixteen requirements of the first draft, the reading list in order, the 17 findings in 8 minutes, the 198 and 6,950 ms, the 13, 2, 2 and 1 of the 18 items. I found no statement that is plainly false.

## What it lacks, the weightiest first

1. **The same brief led to the opposite design, and the account does not say so.** It tells that "the order to build two skeletons decided its design" for Run B, by the measurement at depth 10. The coordinator's own run, by the same brief, built three skeletons, chose the functional form that Run B had rejected, and shipped it with its cost stated: about 10 s for forward and backward against 1 s forward (`explorations/run-b2/design.md:15`, `explorations/reviews/run-b-vs-run-b2.md`, section C). By eye that engine won "decisively". So the gate makes a run compare; it does not settle the choice, because the brief did not say how look and cost weigh against each other. A reader who was not there now learns that the gate finds the right design. The account mentions the second run only for the tally against earlier renders.

2. **The brief's duties were not all kept, and the account shows only the run that kept them.** The second run left no record of what it adopted or rejected, and it published its article before the independent check of its claims had come back (`explorations/reviews/run-b2-phase1.md`, section 6). The curator had the missing table added on 10 September (fb713a6c-b462, d1ea5524-6a74). For a writer of briefs this matters: a duty to "say why not" needs a named place in the result, or it is skipped without a sign.

3. **The price of asking for no record is left out.** Step 4 of the method says that somebody can draw the course of the run from the transcript later. This happened within hours: the curator asked for the record on the morning of 9 September (0e2a14da-3aef), and workers wrote it. It worked for the course of the run. It worked only in part for the evidence: of the 115 lost probe outputs, 41 came back complete and 74 partial, because the transcript held them shortened (`explorations/reviews/run-b-phase1.md`, section 5). The account names the 115 lost files under "open" and does not say that they were recovered, or how badly. With that, the rule would be: no log and no notes, but the outputs of probes must be in the commits.

4. **The choice of the place is missing.** Five messages went to it. The coordinator advised against using the blinded run's container and branch again, and the curator overruled it: merge the full tree onto that branch, clear the session, paste one line (31e885e6-4a9b, 9fac65a3-f0da, 704aacc9-d521). It worked at once. Somebody who was there will look for this, and somebody who starts an informed run after a blinded one can use it. The account has only "its session was to be cleared first".

5. **The library-first rule never came back.** The account says rightly that two things were lost with the compaction, and that the reviewer brought back one without knowing. It leaves the other open. The brief that ran does not ask to try the library's own types before making any. Run B built its own carriers, and its worker found a legal route for the transpose on the library's own `Vector` and `Matrix` only after the engine stood (`explorations/process-records/07-run-b.md`, "Dead ends"). That the lost rule would have changed this is my inference, not a finding of the sources.

6. **Two lessons stand only as events.** The story of the swapped lists has no step under "method", such as: put a proposed way of working into a file on the day when it is agreed, and when the curator asks for "the list from before", look it up in the talk. The same holds for the paths: "nobody checked them in a fresh clone" stands under "open", and the seven steps do not ask for it, though step 7 tells the reviewer to check paths "against the repository", which is the very check that failed.

## What is not of these days' matter, and what is wrong

Nothing in it is foreign to the topic. Two small things could mislead. "Its whole transcript is kept" is too strong, for the reason in point 3. And the matrix design appears in step 6 only as an example of how to write down a decision; that the coordinator had recommended to build both designs, that the curator decided otherwise, and that the brief then closed the question for this run (0a2279cf-dd6c) is not told.

## What it has better than my page

- It explains how the five steps came to be exchanged: the summary of the compaction at 16:59 kept the words "five methods" and filled them with the older rules. I had seen only that the lists differ. The raw summary confirms it.
- It sees that the reviewer's second finding restored, in other words, the lost rule to write the ideal line first.
- It traces both failures of the brief on a fresh clone back to the review that had added them. I had put them down to the brief.
- It gives the reviewer's task in a form that can be used again: what to hand over, what to check, and what each finding has to contain.
- It explains the two designs in plain words, so that the measurement can be understood without the article.

## The three things

**Would somebody who was there find the days again?** Yes. The curator's objection, the leaked habit, the exchanged list, the review and the quiet run are all there, in the right order and with the right weight. They would miss the argument about the container, and the second run as a story of its own.

**What would somebody with the like work do differently?** They would ask for standards and a few gates in place of steps and requirements, leave out logs and setup reports, call for a worker only where a second mind is needed, and have the brief attacked cold against the files that the session loads by itself. They would probably also try the paths in a fresh clone, if they read to the end. They would not learn that the same gates can lead to opposite designs, that a duty without a place in the result is skipped, or that a transcript does not hold long outputs whole.

**Grade: 4 of 5.** It is accurate, useful, and deeper than my own page in its causes. Points 1 to 3 should go in; each takes one to three sentences.

**What in its build brought the gaps about.** The account follows one brief to one run, so that the second run, which tests the same brief, comes in only as a number. And "worked" and "open" are kept apart from "method", so what failed later does not correct the steps it belongs to: the steps read as proven, and their limits stand further down or nowhere.
