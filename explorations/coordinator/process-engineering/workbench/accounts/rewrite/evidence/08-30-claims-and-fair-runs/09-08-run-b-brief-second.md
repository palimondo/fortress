# The brief for Run B, 8 to 9 September 2026

## Part 1. The days, written before the account was opened

**What brought it up.** On 8 September the curator asked what the best approach would be if the coordinator wrote microGPT in Fortress once more with all that it had learned, and sent along the brief of an independent run by another model, Astra (30cc8dbf-6879). The coordinator proposed to start from the mathematics, not from the Python, with five method elements, and split the goal in two: A, a blinded run comparable with Astra's, and B, the best possible artifact, with every known fact (bc830393-55f2). The curator took A first and kept the five methods for B (8ebd03e4-fee4).

**In between.** The blinded run worked alone in one context, though it was allowed to delegate (fed8f302-068a), and was judged better than Astra's, 7 pairs to 2 (abc04f91-d8b9). The gap ledgers were merged (b206501a-5b21). A long talk about performance led to value types and to differentiation at the level of matrices. When the curator came back to Run B, it stood nowhere but in the conversation (476eb4f7-223e, 45f7b9a4-da7d). A handover was written, and the curator at once missed the five steps in it. In the same message they decided the design: matrix-level autodiff, because it is the canonical mathematics and because the mutable `grad` is "root of all evil" (de6a6acb-d0b7, 704894cd-a27a). The coordinator had recommended building both designs and comparing them.

**Where it ran.** The curator chose a separate session over the coordinator with workers (6da5ac42-a729). The coordinator advised against the old container and planned two new branches. The curator corrected this: reuse the blinded session's branch and container, clear the session, and have it pull (9fac65a3-f0da, 704aacc9-d521).

**The brief.** The first draft had 2,306 words. The curator called it "brutally detailed" and asked whether the steering was overdone, since the best run so far had worked by its own choice (46fd8cc1-dac1). The coordinator found that it had put its own habit of delegation into the brief, and had turned the adopt lists of the reviews into some twenty requirements that settled design questions beforehand. It kept standards for judging the result and dropped prescriptions of the design (668f10ff-8ef5). The curator then struck the recording duties, since the transcript keeps the process (b2631f51-e6e8), and the staged setup report with its stop after success (78d20d96-7dbc). Then they asked for an adversarial review (2c86527e-54ed). A fresh worker found 17 faults, 4 of them blocking: the project's own standing orders in the checkout contradicted the brief (push to `main`, wait for approval); nothing guarded against copying the earlier runs' notation; "three ways known to work" was false, since one was probed; a path was wrong. The coordinator fixed them, and named two decisions of its own, one of them that the matrix-level design is not open to the eye test (0a2279cf-dd6c). The brief as sent has 1,967 words (`848dfd9f2:experiment/RUN_B_BRIEF.md`), against a target of 1,200.

**The run.** It started at 00:55 on 9 September with one pasted line (7294fe7c-48e9) and ended at 02:26 without a further word from the curator (01a57f71-d8b4). All checks passed. Asked whether it wanted its own attempt, the coordinator made Run B2 under the same brief, with workers for the probes (98514e2d-c6fd, b31cd441-4891, d3244721-83d6).

**What came of it.** The reviews judged Run B the stronger artifact overall, although B2 won 6 pairs to 5 with 4 ties. The two beat the best earlier render on 12 of 15 pairs (25ddc493-8825, `explorations/reviews/run-b-vs-run-b2.md`). They also show where the brief held and where it did not:

- The required second skeleton decided the design. The functional form, which the coordinator had recommended, took 6,950 ms against the tape's 198 ms at depth 10 (`process-records/07-run-b.md`).
- The independent check of new claims brought two corrections to Run B (`pi`, and `===` on value objects). B2 published before its check had come back.
- B2 left no record of working through the adopt lists, and let in a negative claim that gate 1 forbids.
- The brief told the run to keep probe outputs beside the probes, but the root `.gitignore` drops `*.out`. All 115 outputs were missing from the branch and were recovered from the transcript, 74 only in part.
- The brief pointed at a built table of contents that is also ignored by git, so the cleared session did not have it.
- Dropping the record had a price: the curator wanted the process records afterwards, and workers extracted eight from transcripts (0e2a14da-3aef, 87407cf2-4c95). That was the plan the curator had named in b2631f51-e6e8, but the coordinator had to be told it again, since it first proposed a strict re-verification.

## Part 2. The account held against the days

I checked the account against the talk, the first draft, the reviewer's report, the brief as sent and the later reviews. I found no error that would mislead a reader.

**What it has better than my page**

1. It sees that the five rules changed between the afternoon and the evening, and I had missed it. The afternoon's five were: list the mechanisms, try the library first, test every "impossible", typeset within the loop, use fresh contexts (bc830393-55f2). The summary of the compaction at 16:59 names five others, from the retrospective (ef5f3616-9cde), and these went into the handover and the brief. My page says only that the curator missed the five steps. For both readers this is the most valuable passage: a label survived a compaction and its content did not.
2. It knows that the review itself brought in the two instructions that failed, the `.out` files (finding 6) and the built table of contents (finding 11), and that the reviewer had asked git about the PDF only. Both hold. My page names the failures without their origin.
3. It explains why the same gate led the two runs to opposite designs. `run-b2/design.md` confirms the "small constant factor".
4. It tells how the reviewer was briefed, which can be used again directly. Its count of sixteen requirements is right, where the coordinator said about twenty.

**What it lacks, the weightiest first**

1. It does not say how the two runs under this brief compared. The reviews judged Run B the stronger artifact, although the coordinator's own run won 6 formulas to 5 with 4 ties. That second run left no record of working through the adopt lists, let in a negative claim without an attempt behind it, and published its article before its claims had been reproduced (`reviews/run-b-vs-run-b2.md`, `run-b2-phase1.md`). So the account says "gates largely met" of one run, and the reader does not learn that the same gates were skipped in the other. Somebody who writes a brief would want to know which duties do not hold by being written down.
2. It does not tell what followed from dropping the recording duties. Hours later the curator asked for the record of how each run had searched, and workers drew eight records from the transcripts (0e2a14da-3aef, 87407cf2-4c95). The plan worked for the course of the run. The account gives only the other half, that evidence files were lost.
3. The lesson from the two ignored files stands under `open`, as a story. The step that follows, to check a brief's paths and outputs in a fresh clone of the branch or with `git ls-files`, is not said. A reader who takes only `method` repeats the fault.
4. It gives the final length, but not that the coordinator had aimed at 1,200 words (668f10ff-8ef5), nor that the review brought the brief from about 1,600 back to 1,967. Each fix added words, and a writer of briefs should expect that.

**What is inexact**

1. "Filled them with five older rules" sounds as if all of the afternoon's rules were lost. Two of the five are the same in both lists, the list of mechanisms and the test of every "impossible", and early typesetting stayed in the brief's mission. Lost were the ideal lines, the library rule and the rule about fresh contexts.
2. "Failed in the session's own clone" fits the table of contents, which was missing there. The `.out` files did exist in the clone and were missing from the commits. The next sentences make this clear.

Nothing in it is foreign to these days. I read no other account, so I cannot say what stands between this one and its neighbours.

## Part 3. Judgement

**Would somebody who was there find the days again?** Yes. The order, the curator's corrections and their reasons are all there. They would miss the coordinator's own run as an event: it appears in one passage on the design, without a name and without its result.

**What would somebody with the like work do differently?** They would state standards and a few gates, not requirements for the design. They would say in the brief that it goes before the standing orders in the checkout, have it reviewed cold by a worker who checks each path, and compare any "five rules" after a compaction with the message they came from. From `open` they might also think of files that git ignores, but they would have to draw that step themselves.

**Grade: 4.** It is right, and it goes deeper than my own reading. What keeps it from a 5 comes from its build. `method` describes the brief as it was sent, so what the run later taught about that brief went to `outcome` and `open` and never came back as an instruction. And `outcome` follows Run B alone, so the second run, which tested the same brief, is used for one point only.
