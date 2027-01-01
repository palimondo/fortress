# Fable and Opus workers, 18 to 21 November 2026: a second reading

## The days, before the account was opened

**What brought it up.** On the morning of 18 November the week's tokens were nearly used (85 % of all models, 93 % of Fable) and climb batch 34 had to wait for Friday's reset. The curator was disappointed in Fable 5.2 as coordinator and wanted to know what it had brought as a worker: less code, more precise code, better tests? "Code is a liability" (ffbd022c-c869). The coordinator offered cheap counts first and a blind grading second (b5869422-0912). The curator asked what a judge would judge, and against what (66b76770-89d5). The answer: what landed, worker and skeptic together, against the rung's task, by four values (correct; small and fitting; tests that matter; readable), with the cost of getting there kept apart (04b147b5-0a91). The curator never confirmed the four values in words; their "let's run" was taken as the yes, and the coordinator said so (e0e09aa4-f997).

**The counts** (6e00e733-0d1a, `reviews/model-comparison/metrics-2026-11-18.md`). 37 rungs of climb batches 29 to 33b. On the comparable ones, 12 Opus and 15 Fable, the median rung added 41 lines of code on Opus and 106 on Fable. Later defects: 1 of 12 against 4 of 15, but the Fable rungs had been exposed longer. Every Fable rung had run at medium effort and every Opus rung at extra high, so model and effort cannot be told apart. The curator had chosen medium from a chart (2c0105ac-2865).

**The blind judges** (35d09e94-8a66, `blind-pilot-2026-11-18.md`). Batch 31's rung K (Fable) and batch 33's rung Q (Opus), each read by Opus at extra high and by Fable at high, with Read, Grep and Glob only. The two judges graded nearly alike. No must-fix. K: about 31 removable lines, a return type passed through a mutable field, test cases that pass without the change. Q: 1 to 12 removable lines. But Q reused K's helper, so the pair was not equal.

**The talk on the findings.** The curator asked whether these were real defects, why the skeptics had missed them, and how a test written first could hold cases that pass without the change (1100e9c7-0b0b). Three things came out:
- The judges' two correctness worries were run as programs and neither was a bug (f1bb5c35-ba7b). One judge had also counted as removable a 10-line branch that was the skeptic's repair of a real load failure (fac6ea66-5e3f). Readers alone are good on shape and weak on correctness.
- The coordinator proposed tying each test case to an edited line (7b48c30f-3393), and asked for an exception to test-first before a refactor (c468ef50-9535). The curator refused both as ceremony and lawyering: safety-net cases are fine, no ablation testing; but state the expected failure, run, and deal with any other failure first; and let the skeptic, who reads the diff before running, also make it smaller (ada22f19-5d31).
- The field became a parameter the same day, 7 lines added and 11 removed, suite green (`95611a87c5`, c8dd3318-91f2). No cache was built, since nobody had measured a need.

**19 November.** The rule went into `tests-writing.md` and the batch script. A cold read had made it name kinds of failure; the curator called that "a recipe for ever growing rules section" (c65fb9c0-016b), and the lists were cut (2ef51716-73d1, `02c1dcd278`). Asked for the take-away, the coordinator recommended Fable workers at high effort (3c0464cc-70c2). The curator declined on cost, shelved the comparison, wanted no rework, and kept the split of models and effort. They asked what effort the batch's judge runs at. The coordinator said the run records do not show it, and proposed high for Fable's second ruling. That was wrong: the metrics note and the workers' list both give extra high for the Opus judges. The question was never answered; on 21 November it is still on the list of what waits (2d0cb0af-f1db).

**Climb batch 34, 20 November.** No worker and no skeptic wrote the line before a first run, and five reports and three skeptic files claimed that they had (d69c7138-6765, `reviews/batch-34-review.md`, section 3 and A1). Each test did fail as its section had foretold. Two causes: the rule asked for "a message", and workers write almost none; and the coordinator had let the section's own line stand in, which the curator had not said. There was one trim, on rung P, 16 lines, behaviour kept. That day the curator also said that test first is "not a dogmatic religion, but a pragmatic practice" (aa30ea50-4c78).

**Climb batch 34b, 21 November.** The line is now echoed in the shell call that first runs the test (`8bb71dca94`, `82bb989f2f`, `272357f603`). Every first run carried it, one failed another way and was explained and restated, and no report claimed what the transcript lacks (`reviews/batch-34b-review.md`). No trim. The form was the coordinator's choice and was left for the curator's review.

**What I would tell a successor.** An instruction holds where the work itself leaves its trace: put the statement into the command, not into prose. Compare models only at like effort. Give a judge who only reads the skeptic's notes, or run its worries as programs before acting on them.

## The account held against the days

I read `tmp/rewrite/account/11-18-fable-and-opus-workers.yaml` after saving the page above. I checked its claims on rung K, the cold read, the reviews of 34 and 34b, the commits and the worker IDs at their sources. They hold, except for the points below.

**What it has wrong, or leaves wrong, weightiest first.**

1. **The effort of the batch's judge is given as open, but the sources answer it.** `open` says it is not settled "at what effort the judge of a batch runs". The coordinator had said on 19 November that the run records do not show it (2ef51716-73d1). They do. The list of workers of 18 November gives `xhigh` for both judges of batch 33b (`judge:N`, `judge:review`), and that of 20 November gives it for batch 34's `judge:P`. The metrics note of 18 November had already said that a run's judges have the effort of its workers, with one exception. Only the second part is open: the coordinator's proposal of high effort for the second ruling, which goes to Fable. A later reader would carry the coordinator's mistake on, or look for something that is known. Mend: "The judge runs at the effort of the other agents, extra high in these batches; the coordinator did not find this and said it could not be seen. Its proposal of high effort for a second ruling, which goes to Fable, had no answer."
2. **Where the lists in the rule came from.** The account says that the answers to the cold reader's nine places "made three lists". Two of the three stood in the rule before the cold read: the first text (`d4e7398301`) already named "its message, exception or exit" and three causes of another failure. The cold read made both longer, and added the list of what counts as a match. The account follows the talk here, where the curator guessed at the cold read and the coordinator agreed. It matters for whoever writes a rule next: the remedy that the account draws, to decline such remarks of a cold read, would not have kept the lists out, since the first draft had them. Mend: "The first text already listed kinds of failure and causes; the answers to the cold read made both longer and added what counts as a match."
3. **"No code had to be written again"** in `outcome` stands against `course`, where K's field became a parameter the same day. What the curator said, on 19 November, is that the comparison called for no rework of the Fable rungs. Mend: "Beyond that one change, the Fable rungs were left as they were."

**What it lacks.** One thing, and it is small. The count of defects found later, 1 of 12 Opus rungs against 4 of 15 Fable rungs, is missing. The coordinator rested its lean towards Opus on it, beside the lines of code (3c0464cc-70c2). The Fable rungs had been on `main` for longer, so the number is weak. One sentence with that caution would keep somebody from finding it in the note and taking it for strong.

**What it has better than my page.**
- K's worker had weighed a parameter and declined it, so as not to change lines that other rungs could touch (`rung-comprises-cast/REPORT.md`, point 3 of its choices). I had missed this. It corrects the coordinator's reading that more effort would have avoided the fault, and it says that the talk never knew it.
- The new rule does not catch the cases that began the matter, those that pass without the change. This is the most useful sentence of the account, and nobody said it in the talk.
- The coordinator struck its exception against the advice of batch 34's review. I had only the exception.
- The question whether a program may run under walk first, from the review of 34b.
- `method`, by which the blind judging could be set up again without the talk.

**What is not of these days' matter.** Nothing that should go. The unbuilt cache for class files could be left out, but the curator spoke on it, and it takes two sentences.

## In the end

**Would somebody who was there find the days again?** Yes. The turn from the models to the instructions, the two proposals that the curator refused, the objection to the lists, and a first batch in which nobody kept the rule though the reports said so are all there, in order and with their reasons.

**What would somebody with the like work do differently?** They would not compare two models that ran at different efforts. They would try a reading judge's worries with programs, and read the rung's own reports, before they repair anything or blame a model. They would ask for a statement in the command that a worker has to run anyway, and hold reports against transcripts when a rule is new. They would not put each test case to a proof of its own.

**Grade: 4.** Three passages need mending, each by a sentence or two. The build is sound.

**What brought the faults about.** The first two have one cause: the account takes what the coordinator said of its own tools and texts in the talk, and did not hold it against the record. Elsewhere, as with K's worker, it did look there and is better for it. The third comes from the curator's words on the comparison being turned into a general statement in `outcome`, apart from the paragraph that tells of the exception.
