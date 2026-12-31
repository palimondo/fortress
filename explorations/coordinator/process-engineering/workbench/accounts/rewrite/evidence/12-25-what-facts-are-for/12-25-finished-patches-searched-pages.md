# The workers of climb batch 46, and the rounds of checks on finished patches: 25 December 2026

## The days, from the sources, written before the account was opened

**Where it came from.** On 23 December the curator had asked why rungs with finished patches were not short. The answer (`e75a6dcd-3ab8`): of the 12 rungs whose patch held the whole change the worker took 27 minutes at the median, against 77 without a patch; the long ones had repeated whole suites because our instructions said so. The coordinator proposed to move the skeptic's attack into a rehearsal. The curator refused and said what is left for the worker: it "creates the test, sees it fail, applies the patch, sees it pass, and then if the skeptic finds issues with it and fixes it, that's its role" (`fb5b4c77-42bb`). The coordinator answered "Decided", and named only the repeats as what stops (`892e6ddd-6449`). `batch-roles/rung-patch.md`, written that evening, forbade repeats and did not say that the search for faults is the skeptic's.

**The batch.** The probe session had built ten pieces of the compiler's clean-up and merged them one on another. On the curator's word of 10:06 UTC on 25 December (`fc962b65-7e95`) they became climb batch 46, alone. Before the launch came a whole gate on all ten and two extra readers, of M (which methods a class holds) and C (casts). At 10:58 the curator asked what this wasted tokens on, since the probe had tried the merge (`2dd11b54-e880`); the answer was that the trial had run about 1,700 near tests and no whole suite (`57a874b8-5378`). The gate had six red lines of three causes. Nine rungs were launched at 15:43 (`f26c97da-6637`).

**The question.** At 20:54 the curator read that all nine were built and asked why a worker with a ready patch takes almost an hour, whether they ran the whole suite again against the curator's orders, whether the coordinator had briefed them so, and where the process broke (`4e2a4a5d-c089`). A clone went through every command (`a6f2f00f635280fd0`). The answer (`0fc9149c-ee37`, 20:58):

- No agent ran a whole suite, and none was told to. Three ran wide checks, M's worker 612 programs in 31 minutes.
- A worker took 54 minutes in the mean. The patch was on and its tests green after 11 to 19. Three quarters of the time came after that: the workers searched for faults with programs of their own. Six of nine found and mended some, and each mend cost a build and a round of tests.
- The breaks: the curator's word reached the role file by half; the plan's text for every agent had a paragraph "Where to look", and each section one, which worker and skeptic both read; Fable's review had said of five workers "Their job is apply, fail, pass, report", and the coordinator read that and took the plan as it was.

The mend was on `main` before the answer was sent (`4cf165b7bc`, 20:58): `rung-patch.md` says that the job ends with the green tests and the search is the skeptic's; the manual, `climb-batch-workflow.md`, keeps "where to look" for the skeptic alone. It came too late for this batch, since the workers were done.

**The second question.** At 23:02 the curator quoted that answer and said: three rounds of QA then; study whether the skeptics still find something, and what the workers found that the probe session missed (`2536cfad-1009`). The clone's count (`a21815e773503926b`; `d8316158-c962`, 23:05):

| Round | Faults found |
|---|---|
| each probe worker on its own piece | not counted |
| the probe session's trial merge | 4 |
| the whole gate and two readers before the launch | 11 (8 from the pieces) |
| the batch's workers | 14 (7 from the pieces), all missed by the probe session |
| the skeptics | 29, in all nine rungs (21 from the pieces) |

- Where a worker had searched and mended, the skeptic still found about four more, others than the worker's; three stood right beside a worker's mend. An extra reader did not empty the field either: M's skeptic still found 4, C's 2.
- The price was alike: 26 minutes a fault for a worker, 33 for a skeptic.
- What got through were rare combinations that no test holds. Many came from random generators, or from comparing old code, new code and walk.
- Not shown: whether the skeptics would have found the workers' 14.

**So the coordinator took back its reason, not its mend:** "So I doubt my repair". The search had not been double work. The next batch with finished patches would show whether the skeptics find the workers' share too. It named as its next question why the pieces left the probe session with so many faults, when only the maker of a piece had looked at it.

**What came of it.** The curator did not answer on this. At 23:12 the talk broke at another point, the curator's "Fisher-Price steering wheel" (`cabfc859-0949`), and the night went into other mends. I found no later message on the count. The batch landed whole at 00:17 to 00:19 UTC. Its review found no unrecorded fault that the batch had brought, and says that the skeptics cost more than the workers "and earned it" (`reviews/batch-46-review.md`, sections 6 and 10). It also found one place where the skeptic stopped at a single form and did not ask for its neighbours (1771).

**Where it stands on 31 December.** The rule of `4cf165b7bc` still stands in both files. No batch with finished patches has run since, so it is untried. Since `af119126ac` and `effca517b8` the role also has the worker compare the open ledger rows of the patch's files and mend one that was left out. That is a second task beside apply and test, though no search.

**What I would tell the one who takes over.** Say to the worker of a finished patch where its job ends, and keep hints for the search out of any text that it shares with the skeptic. Keep the skeptic, however many rounds went before. Don't take the worker's search for proven waste. At the next such batch count the skeptics' faults for each rung against 3.2 here, and what the review finds after them. And have somebody other than the maker look at a piece before it leaves the probe.

---

# The account held against the days

The account: `episodes/12-25-finished-patches-searched.yaml`. I checked its figures against the two clones' reports, and they are right. I found one paraphrase that shifts the sense (point 4) and nothing else that is wrong. What it lacks, the weightiest first:

1. **Its first line tells only half, and the half that the second half corrects.** The line says that rungs took 54 minutes "since workers searched them for faults as the skeptic does after them", and that the role file now leaves the search to the skeptic. Whoever sees that line alone takes the search for waste that has been cut. The account's own body says otherwise: the workers mended 14 faults that the probe session had missed, the skeptics then found 29 others, and the price of a fault was much alike. The one who was there remembers the evening for that turn. The line should hold it: the search went to the skeptic alone, by the curator's order; a count the same night showed that it had not been double work; what the skeptic misses without it is not known.

2. **It gives no measure for "almost an hour".** Two days before, 12 rungs with a whole finished patch had been measured at 27 minutes at the median, against 77 without a patch, and a patch for only a part of the change had saved nothing (`e75a6dcd-3ab8`). This is why the curator was surprised, and it is what a planner needs to say what such a rung should take. The account mentions only that repeats had been the fault "in an earlier batch".

3. **The outcome of the batch is missing.** All nine rungs landed. The post-batch review ran some 1,900 old programs and as many generated calls, and found no fault that the batch had brought and not written down (`reviews/batch-46-review.md`, sections 1 and 10). It says that the skeptics cost more than the workers "and earned it". The skeptics mended 3.2 faults a rung, against 1.9 and 1.8 in the two runs before, on larger patches and after more rounds of checks. An extra reader before the launch did not spare the skeptic either: 4 more in M and 2 more in C. Without this a reader can't answer the question that they will have at the next such batch: may I drop a round? The sources say of the skeptic: no.

4. **One of the curator's two sentences is bent.** The account says that a piece "can be checked and double checked by the probe" before it goes into the batch. The words are "we can check it here, we can double check it, and then it can go into the run" (`037815e4-fb1a`). "Here" is the session in which the curator and the coordinator plan, and "we" is not the maker of the piece. As the account has it, the maker checks twice, which is close to what happened and failed. As it was said, somebody else looks.

5. **"Now" is no longer quite now.** The account quotes the role file as of the evening of 25 December. The bar on searching still stands on 31 December. But since `af119126ac` and `effca517b8` the worker also compares the open ledger rows of the patch's files and mends one that was left out, and the clause on faults "that none of its own tests shows" is gone. No batch with finished patches has run since, so the test that the account names in `open` is still owed. An account can't follow every later edit; the words "as of that evening" would be enough.

6. **A small blur in `why`.** "One worker named it as the reason. Two gave the rule" reads as three workers. They are two, P and S, and S gave both reasons. For the other workers the clone calls the cause an inference; the account says flatly that the plan "sent the workers looking".

**What it has that is not of this matter:** nothing that disturbs.

**What it has better than my page**

- It settles why the change stayed although the coordinator doubted it: it is what the curator had ordered. I had written that I found no later message. Two reports of that night say it (`20-what-he-ordered.md`, section 9; `21-fables-reading.md`, on `rung-patch.md`), and the account names both under `docs`.
- It has the two sentences of 23 December that pull apart, and that this was noted as a question for the curator. I had only the second. I found no answer to it in the talk up to 30 December.
- It has P-180, the rule that a defect which one meets is mended, as a second cause. That matters, because the rule still stands beside the role file.
- It has the comparison of the six rungs whose worker had mended something with the other three, and the tokens for each fault. It says too that what the probe workers found was not counted.

## The three answers

**Would somebody who was there find the days again?** Mostly. The question of 20:54, the clone's answer, the order that got through by half, Fable's warning, the second question and the count all stand there, in the right order and with the right numbers. The first line would mislead them on how the evening ended. And that two hours lay between the mend and the doubt, with the mend already on `main`, can be guessed but is not said.

**What would somebody with the like work do differently?** They would say in the worker's text where the job ends, keep "where to look" out of any text that worker and skeptic share, and act on a reviewer's warning before the launch. That is worth having. They would not learn how long such a rung should take or how many faults to expect from its skeptic, and they would have to work out for themselves that no earlier round replaces the skeptic.

**Grade: 4.** It is accurate, readable and well sourced. It needs a new first line, the measure of 27 minutes, two sentences on the outcome, and the curator's sentence in its own sense.

**What in its build brought this about.** The first line follows the fields `wrong` and `done`, which hold the first question and its mend. The second question, which changed the judgement, had no field of its own and went under `worked`, though it is no report on whether the mend worked. So it never reached the first line. And the account was drawn from the messages of one phase of the talk (`phases: 106`), so what lay outside it, the measurement of 23 December and the review of 26 December, was not brought in.
