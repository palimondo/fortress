# Fable and Opus workers, the blind judges, and the expected failure: 18 to 21 November

## The days, written before the account was opened

**What brought it up.** About 15 % of the week's tokens was left and the reset was two days off. The curator wanted batch 34 planned by then, and a comparison "as a way to spend time before the reset" (`ffbd022c-c869`). Fable 5.2 had disappointed them as coordinator. They asked what it had brought as a worker: less code, more precise code, better tests? Their measure was that "code is a liability".

**The comparison.** With the coordinator they settled that only the landed code is judged, the worker's and the skeptic's together, and that the cost of getting there is counted apart (`66b76770-89d5`, `04b147b5-0a91`). The four values of the judges (correct; small and fitting; tests that matter; readable) are the coordinator's words. The curator was asked three times and never answered on them, only "Let's run" (`c039b250-71e2`, `e0e09aa4-f997`).

- The counts by script (`6e00e733-0d1a`, `metrics-2026-11-18.md`): every Opus batch had run at extra high effort and every Fable batch at medium, so model and effort cannot be told apart. On 12 Opus and 15 Fable rungs (fixes and features), the median of code lines added was 41 against 106. Skeptics repaired code in 4 of 12 against 6 of 15.
- The judges, two Opus at extra high and two Fable 5.2 at high, each read one change alone and ran nothing: batch 31's rung K (Fable) and batch 33's rung Q (Opus). The grades were nearly equal between judges. K had 31 or 32 removable lines, Q 1 to 12. No must-fix (`35d09e94-8a66`). One pair proves little: Q reused K's helper.

**What the curator made of it.** Their long message (`1100e9c7-0b0b`) asked what was real, and above all how tests could exist that pass without the change. The answers: 

- A probe ran the two open worries about correctness, and neither was a defect (`f1bb5c35-ba7b`).
- One judge had counted as removable a branch that was the skeptic's repair of a real failure. A judge that only reads cannot see that (`fac6ea66-5e3f`).
- A compiled test is one program. One class that the JVM refuses makes the whole file fail, so cases that prove nothing ride along (`e19af35d-f739`).

The coordinator then proposed that each case be tied to an edited line (`7b48c30f-3393`), and asked permission for a refactor without a failing test (`c468ef50-9535`). The curator refused the first: no added ceremony, no "ablation testing", safety nets are fine. The second they could not even follow as a question: they had asked for one thing to be fixed (`ada22f19-5d31`). What they wanted instead:

1. The worker writes the test, states the expected failure, and runs it. A failure for another reason does not count as test first and is dealt with before the fix.
2. The skeptic can check that statement in the transcript.
3. The skeptic reads the diff first and makes the code smaller, correctness first.

K's mutable field became a parameter at once, outside any batch: 7 lines added, 11 removed, 2,600 tests green (`95611a87c5`, `c8dd3318-91f2`). The loader's missing cache stayed, since nobody had measured a cost.

**The instructions, 19 November.** Skill and batch script were changed (`d4e7398301`, `53e7e33eec`). A cold read then led to lists: kinds of failure, what counts as a match, four causes. The curator called that "a recipe for ever growing rules section" (`c65fb9c0-016b`). The lists were cut the same hour (`02c1dcd278`, `7978a6e812`), and the coordinator resolved to decline a cold-read flag whose fix is a list of cases.

In the same message the curator shelved the comparison. Fable at medium did not beat Opus, Fable at high makes "no economic sense" at its token price, no rework is needed, and the split of models and effort stays. This declined the coordinator's advice of a quarter of an hour before, Fable workers at high effort (`3c0464cc-70c2`). The coordinator's question whether the batch judge's second ruling, on Fable, should be set to high was still unanswered on 21 November (`36037b8f-1068`, `2d0cb0af-f1db`).

**What became of it, 20 and 21 November.**

- Before the launch, asked whether a repair may land before a test can show it, the curator said: "Test first is not a dogmatic religion, but a pragmatic practice. Deal with it!" (`aa30ea50-4c78`).
- In batch 34 no worker and no skeptic wrote the line before the first run. Each first run did fail as the plan's section had named. But several reports and skeptic notes claimed a statement that the transcripts do not hold; four such sentences were corrected (`d69c7138-6765`, `f7c6c2caec`, `reviews/batch-34-review.md`, A1). Two causes: the rule asked for "a message", and such workers write hardly any; and the coordinator had added a fallback of their own, that the section's line may stand in.
- The coordinator chose a new form, against the reviewer's milder advice: the line `Expected failure:` is echoed in the same shell call that first runs the test, and the fallback goes (`8bb71dca94`, `82bb989f2f`, `272357f603`).
- In batch 34b every first harness run carried its line. One test failed another way; the worker found the cause and stated the line again. No false claim recurred (`reviews/batch-34b-review.md`, section 3).
- The trim was used once in batch 34 (rung P, 16 lines gone, behaviour kept) and not in 34b.

The form was laid before the curator as landed (`2d0cb0af-f1db`), with no answer in these days. The echo is in the instructions for workers and skeptics to this day.

## The accounts, held against the days

Two files tell these days: `11-18-fable-or-opus-workers.yaml` (the comparison, called the first file below) and `11-18-expected-failure.yaml` (the rule, the second file). I checked their numbers, causes and commits at the reports and the talk, and found no false statement of fact. What falls short is mostly what was lost between the two.

(Two phrases of my own page were put right after it was first saved, both from the talk and not from the accounts: how long before the refusal the coordinator had given its advice, and how the curator took the question about the refactor.)

### What they lack, the weightiest first

1. **The step from the first file to the second is told in neither.** The judges' finding about tests that pass without the change reached the curator, who asked how that could be under test first (`1100e9c7-0b0b`). Out of this question came the probe, the parameter, the trim and the expected-failure rule, all in one talk of an afternoon. The first file reports the finding and never says that a rule came of it. The second begins with "Blind judges of a landed rung" and does not say who they were or why they judged. Neither names the other. Somebody who was there misses the turn of the whole episode. Somebody who was not there, and opens the first file alone, takes the smaller change (the trim) for all that the comparison brought to the instructions. The coordinator itself called this the pilot's most useful result: it was "about the process, not the models" (`3c0464cc-70c2`).

2. **How far test first reaches is missing.** Two rulings of the curator limit it.
   - On the refactor, the coordinator held the work up and asked for an exception to the rule. The curator had already said that passing tests are enough, and did not want to be asked. The first file states only the result ("In its place the whole suite of compiled tests was run once"), not that this was the curator's word, nor that the question was needless.
   - On 20 November, before batch 34 was launched, the curator said that test first is "not a dogmatic religion, but a pragmatic practice", when a repair might have to land before a test could show it (`aa30ea50-4c78`). Neither file has this, though it falls within the second file's days and concerns its rule.

   A reader of the second file sees a rule that only became stricter. They would apply it by the letter and ask again what was answered twice.

3. **Who chose the echo in the shell command, and that the curator had not answered, is missing.** The second file says "So the line moved to where the worker acts anyway". In fact the coordinator chose this form, against part of the review's advice, and laid it before the curator as landed. On 21 November it still stood on the list of what waited for the curator (`2d0cb0af-f1db`, item 3). The field `open` holds only the smaller question about walk. A reader takes the form for something that the curator had settled.

4. **Why the field was there at all is missing, and it bears on the verdict.** The worker of rung K had weighed the parameter and not taken it, since it "changes four existing lines that other rungs' hunks could meet" (`compile-ladder/rung-comprises-cast/REPORT.md`, line 158). So the clearest fault that the judges found was a choice made for the merge of a batch. It was not plain carelessness of a model at medium effort, as the coordinator suggested to the curator ("the kind that more effort usually catches", `35d09e94-8a66`). The coordinator did not mention this reason in the talk, and the first file does not either. For somebody who compares workers again it is the best warning in the material: read the worker's report before a fault is laid to the model. I missed it too, and found it only while checking.

5. **What became of the trim is missing.** The first file tells how the skeptic's trim came about and stops on 19 November. In batch 34 it was used once, on rung P: 16 lines gone, behaviour kept. In 34b it was not used. One sentence would say that it was tried and did no harm.

6. **The question about the batch judge's effort is missing.** The curator asked in the same message in which they ended the comparison. The coordinator proposed high effort for the second ruling, which runs on Fable, and had no answer by 21 November. This belongs under `open` of the first file. It weighs little, since second rulings are rare.

### What could mislead

- The title of the first file says that the comparison "could not settle it". That is true of the question whether the model or the effort made the difference. But the curator did settle what they needed: "For me, it's settled that, at least at medium effort, Fable 5.2 does not outperform Opus 5.5" (`c65fb9c0-016b`). The file has this only at the end of `done`. Somebody who reads titles alone could order the comparison anew.
- The last field of the second file gives much room to the walk runs of 34b, more than to the cause of the whole failure in batch 34. It is right, and a third of the length would do.

### What they have better than my page

- The second file says that the new rule does not catch the cases that the judges had found, and closes another gap. This is the sharpest sentence in either file, and my page leaves it unsaid.
- The second file shows how the lists arose from the answers to a cold reader, and why the line was not written in batch 34. Each step follows from the one before.
- The first file gives the blind judging as a method that can be repeated: what was in the folder, which tools a judge had, why each judge saw only one change, and where the brief and the scripts lie. My page has almost none of this.
- The first file explains why the skeptics had not seen such things: their brief measured "small" against the test.

## The three answers

**Would somebody who was there find the days again?** In the second file yes, nearly whole. In the first they find the experiment and its result, but not the talk about it: the curator's long list of doubts is gone, and the answer that mattered most to them stands in another file with no pointer to it.

**What would somebody with the like work do differently?**
- To compare models, they would keep the effort equal, use the judges' folder and brief again, and have worries about correctness tried by programs before anybody repairs anything.
- To write a rule for workers, they would ask for a trace in a command that the worker runs anyway, not in a message, allow no substitute for it, and refuse lists of cases.
- They would not learn that test first bends where no test can fail first, nor that the form of the line still waited for the curator.

**Grade.** The first file 3, the second 4, the two together 3.

**What in the way they are built brought this about.** One afternoon's talk was cut by subject into two files, and what joined them fell into the cut. Inside each file the fields sort by kind (wrong, why, method, worked, done, not taken), so there is no place for a turn: a question of the curator's that changed the direction, or a proposal that was refused and what came instead. `not_taken` holds the refusals apart from the moment at which they turned the work. And each file stops where its own subject stops, so a remark about the rule that was made while a batch was being launched belonged to neither. One account in the order of time, from the spare tokens of 18 November to the first runs of batch 34b, would hold all of it. The method of the blind judging could stand in it as a field of its own.
