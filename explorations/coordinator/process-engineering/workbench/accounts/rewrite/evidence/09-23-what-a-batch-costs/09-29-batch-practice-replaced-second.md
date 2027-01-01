# The days, read before the account

**A forerunner, 27 September.** Rung O of batch 6b took all morning. The coordinator explained that every interpreter test ran three times, to prove that no printed output had changed. The curator swore at it: "Why the fuck are we running the same code in interpreter three times?" (7a41d61a-7d0f). The coordinator explained the two runs on the unchanged library (they find the tests that print something different each time) and offered to share them between rungs (ce9db3a6-be39). The talk went on to the interrupted run and the lost boot, and the offer was never answered.

**What brought it up, 29 September.** Batch 6.5b had landed (573d59c0-9382) and 7b was to follow. The curator told the coordinator to wait (1ddc3cb0-5167), and asked how much Fortress had changed for the millions of tokens (a7847b47-7b31, 66b37fe5-7c52). The answers came piece by piece:
- About 280 changed lines of library, interpreter and checker, 90 of specification and 710 of tests. Beside them 866 files with 46K lines of records and captures, 583 of the files cited nowhere, one a LaTeX log of 17K lines (03740c35-3d8b, 966c4d7d-94a3).
- The coordinator first said 18M tokens, then 6.15M by the measure of the reviews (2bcce168-c37a). Counted in cache writes, which became the rule on the 30th, it was 17.15M (`reviews/batch-7b-review.md`).
- Each of the two rungs had run the corpus of 440 tests three times, twice of it on the same unchanged tree (60d212cd-391b).

**The turn.** The coordinator first defended both practices as rules, one of them as the curator's own ("because of your stop rule of 09-26", 60822d0e-07fb), and offered to make them cheaper: share the "before" runs, commit only what is cited. The curator questioned the purpose. The suite is green at the start, or it would not have been committed (594245d3-9457). A value that matters must be part of the test (365a7f70-0a65). Then the coordinator admitted that the comparison was its own drift, and not the team's practice (ac8a77bd-7ab1). The noisy tests were the team's own random tests, which pass or fail correctly (ba075e76-e3dd). On the files: "I do not recall that I have voluntarily accepted to be committing all these log files" (3dace6c8-399e). The curator stopped all batches until the practice was new, and asked for facts on each batch, for the origin, and for two independent reviews, one by Opus and one by Fable (f4ef557a-349b).

**What was found.** All of it is in `coordinator/postmortem-2026-09-29/`.
- Nobody had ever asked the curator about committing scratch. It grew in six small steps (136cac02-aefc). On 19 September the curator had asked "do we need the logs?". The coordinator kept out the gate's logs only, and in the same change ordered `.txt` names for all captures so that `.gitignore` could not catch them. It did not say so (e214166a-b5ff).
- The comparison began as two one-off counts to which the curator had agreed. A planner made it a standing stop in batch 4, a Fable review tightened it, and later batches copied it (cfada37c-3d72).
- The comparison had found no defect that the suite missed. The largest cost was waiting: after five minutes an agent's cache expires and its context is written again (3cb3b594-b0aa).
- The curator suspected their own wish for an adversarial skeptic (54d3259a-e460). It was not the cause. The skeptic's stance was the coordinator's, and the script had falsely called the capture step "the part Pavol called load-bearing" (1ff72d2b-d31b).

**What the curator decided.**
- On a branch as on `main`, a worker commits only what `main` is to hold; the transcripts keep the rest. This turned down the coordinator's recommendation to keep the scratch on branches (df0ea447-86ad). Reports, ledger rows, facts, plan lines and reusable scripts are outputs and stay (d0e7a0da-0ec2).
- Test first means: the ledger row is the bug report, the test reproduces it, the fix makes it pass (23028b9a-9248). The test holds the core of the problem in a clean minimal form, not the probe's shape (6bb5eee1-d028).
- For the night: synthesis with Fable, new script, its review, 7b under it, cleaning beside it (c6fbca71-c015).

**What came of it.** The synthesis removed the comparison and the second review inside the batch, named tests by topic, and let a skeptic refuse only for the change or the test. The script was rewritten and reviewed, with two blocking faults repaired (92887705-bb17). Batch 7b was launched at 22:52 (6aa71558-34c1). A VM restart and the weekly limit stopped it, and it was resumed twice. It landed at 08:08 on the 30th (9dd08311-b8fb). Its review (55904ac4-c41e): 20 record files against 866; 7.3M tokens written for four rungs against 17.15M for two; tests seen failing first; no wait over five minutes. Two leaks: rung C ran whole suites five times, which found nothing, and old tests that cite line numbers of the specification still had to be renumbered. One danger: the script took the usage limit for refusals and dropped rungs, and began to gather with one rung alone. That was repaired on the 30th (7438dc0db6), as was the leak of suites (e32af006d7).

The first cleaning went wrong in an instructive way. It kept every file that a record cited, and whole folders if one was named. The curator's rule was by kind: scratch goes even when it is cited (cd35a5bb-fac0, 362fe9f9-962b). The coordinator had passed on the weak result without comment, and had put its own framing into the brief instead of the curator's words.

**What a colleague should take from it.** Ask of a costly step what it would catch that the suite does not, before making it cheaper. A one-off measurement does not become a standing rule by being copied. Reviewers who hold a plan against its own rules don't see a rule that is not worth its cost, so somebody has to be asked that. And what is said to be the curator's rule needs the curator's words.

# The account, held against the days

The account is sound. I checked its figures against the reviews, the reports, the script of that night and the list of workers. They hold: 583 uncited files, 45 percent of the cache writes after a long wait, half of 6.5b's writes for the comparison, 18 workers with 6.1M tokens, 21 trial runs, 8.6M and 1.5M a rung. The faults below are of omission or of weight, most of them small.

**What it lacks or has wrong, the weightiest first**

1. **"open" presents as open what the curator had settled.** It lists four points for the curator's review: no comparison of output, the reviews inside a batch, the names of tests, what the cleaning keeps. One soft sentence follows, "On the comparison the curator had spoken on the 29th." In fact the curator's words settle three of the four:
   - the comparison: 365a7f70-0a65 and 4430062e-0a4f, on 29 September;
   - the names of tests: 3dace6c8-399e, on 29 September;
   - the cleaning: 7de28828-5ed3 and cd35a5bb-fac0, on 30 September.

   The curator accepted no defaults there; the synthesis only listed them so. This confusion did harm soon after the episode. On 2 October the coordinator put the comparison to the curator again, as an open question, and got "It was decided in the post-mortem" (ce56a148-5bd6). The coordinator's search then found the same cause: the synthesis had made an offer out of a decision (0090f771-3097). A reader of this account can repeat the mistake. Only the review of the merged change was truly open, and the curator decided on 2 October to keep it (d0267110-533d). The account leaves that point as waiting.

2. **The cleaning is named twice and its result is never told.** The first cleaning kept 4,599 of about 8,900 files, because it kept whatever a record cited, and a whole folder if a record named the folder. On the 30th the curator called that insane, and set the rule by kind: scratch goes, cited or not. A second cleaning removed 9,926 files (173 MB). The coordinator had passed on the weak result as a neutral fact, and had briefed the reviewer with its own framing instead of the curator's words. If another account tells this, one clause should say so. If none does, a lesson on this very topic is missing.

3. **It does not say what the 280 lines were.** The curator's question was why such a simple change cost so much, and the answer named it: `RR32` became a sibling of `RR64`, and both paths refuse sizes out of range. The topic of the episode names this first. Somebody who was there remembers the batch by it. For 7b, too, the account gives files, tokens and a green gate, but not what the batch did for the language: the overloading rules on both paths and in the specification, the checker count down from 75 to 59.

4. **It never calls the matter a post-mortem in its text, or says that the curator opened it.** The curator ordered a post-mortem with that day's date, on public record, so that the failures of the models can be remedied (f8a82102-3810). The record knows these days as "the post-mortem of 2026-09-29". In the account the name stands only in the paths under "docs". The anger that drove the whole evening is missing too: "This is unsustainable", "a major failure". It reads as a calm inquiry.

5. **The false credit is told too thinly.** "A rule of the curator's that was none" covers the defence in the talk. The account leaves out that the script itself told every worker that capturing was "the part Pavol called load-bearing", which the curator never said (1ff72d2b-d31b). That is the clearest case of how an invented practice protected itself, and the easiest to check for in a like case.

6. Small: "Reviewers on Opus and on Fable had passed both habits" says a little more than the sources. For the comparison they name planners on Opus and reviewers on Fable.

**What it has that is not of these days' matter.** Nothing of weight. The trial on stubs and the list under "method" are detailed, but they are the part that can be done again.

**What it has better than my page**
- The cost of waiting, and why the usual figure hid it (it adds up only the last context of each agent). I had the first half only.
- The point that was lost: the curator had said that the transcript shows whether the test came first, and the new script still made every skeptic repeat the failing run. My page counted those runs as the practice kept, as the review of 7b did. The account is right. The position on record says the same, and the coordinator admitted it on 2 October (8ce7c488-4731).
- How the scratch grew, as a chain of steps each of which made sense, and why a new script alone was not enough while the plan of 7b carried the old habits.
- "method": how the inquiry was built, with the wording of its briefs and its price.
- The fair remark that rungs differ in size, so the saving is no exact comparison.

**Would somebody who was there find the days again?** Yes, for the inquiry and the argument about what a test is for, which is told in the right order and with the curator's reasoning. Less so for the temper of the evening, for the batch itself, and for the morning of the 30th, where the cleaning was argued over.

**What would somebody with the like work do differently because of it?** They would ask of a standing step what it catches that the suite does not, before making it cheaper. They would count tokens as written, and keep each wait under five minutes. They would check the plans that copy a practice as well as the script, and hold a new text against the curator's own words and not only against the text before it. They could take the five steps of "method" as a plan. But from "open" they might bring settled points to the curator again.

**Grade: 4.** The fix is small: rewrite "open" so that it says which points the curator's words had settled and that the review was kept on 2 October, and add a clause each on the cleaning's result, on what 6.5b and 7b changed, and on the post-mortem's name.

**What in the way it is built brought this about.** "open" follows the coordinator's own last list (ee9701c9-cfef) and stops at the end of the span, so it takes over that list's mistake about who had decided what, and cannot say how the point ended. The other gaps come from the choice of one thread, the two habits. What lay beside it, the cleaning and the change to Fortress, was cut to a mention without a word on where it is told.
