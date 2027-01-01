# Worker effort, 24 and 25 December 2026: the days, then the account

## The days, written before the account was opened

**What brought it up.** The week's budget had to be used before Friday's reset, and Fable was too dear for it. At 06:50 on 24 December the curator thought aloud of "running workflows of Opus on lower reasoning effort depending on the job", with much more in parallel (`9b67a38f-1e86`). Until then the rule was `xhigh` for the session and every Opus worker, by the curator's words of 8 and 17 December (`79e01412-999f`, `6d692ebd-a4c4`). The coordinator answered that it would first try a lower effort on a text job whose result can be checked (`c8e2e7ec-e4fc`).

**The documentation.** At 08:51 the curator asked that the designs of two studies of the talk get a proper model and effort for each job, thought many could be Sonnet, and sent the coordinator to Anthropic's documentation, because the recommendations had changed (`c8c7139d-b367`). The effort page says: start with `medium`, the default, for Opus 5.6 and for Sonnet 5.6; go lower where quality holds, higher only where the gain is worth the cost; the levels were recalibrated for 5.6, so test them again. The coordinator said that `xhigh` is two levels above that and had never been tested here (`249325f1-48c0`).

**The system card.** The curator had skimmed it and felt that little had changed for programming; a worker should read it, if that was worth it (`d278cf41-75ac`). The worker read nearly all of its 276 pages (report `a9a6ecf7c3b938103`; `explorations/reviews/opus-5-6-system-card-2026-12-24.md`, commit `9d87019e7f`; told at 09:02 in `baa045fa-7c45`). On effort:

- On real pull requests (FrontierCode) Opus 5.6 went from 55.7 to 57.6 over all five levels, while a task's cost went from $1.28 to $12.68.
- Finding known bugs gained: about 84 at Low, 91.2 at Max, for some twenty times the output.
- Sonnet gains much more from effort, 42.1 to 52.1, and at its best stays below Opus at Low on that test.
- The card has nothing on Java, Scala, compilers or refactoring, and most of its honesty tests ran above the default effort. So it does not settle our case.

From this the coordinator announced a trial: in the next batch, the same kind of rung at `medium` and at `xhigh`. The curator did not answer that point.

**The coordinator's own effort.** At 10:41 the curator asked whether the effort can change between turns, and whether the session might run at medium and its copies at extra high (`4033a1e2-e68d`). The answer (`6471cdc8-cced`): the session yes, by `/effort medium`, or `ultrathink` for one turn; the copies no, since a copy always runs at the session's level. Only a fresh worker gets a level of its own, and it needs a real brief. The coordinator advised a day at medium after the compaction. The curator asked only whether it was ready to compact. The transcripts show the session at `xhigh` at every moment that I looked up on both days, so I find no sign that the day at medium took place.

**What the answer had left out.** A check by a fresh Sonnet over the morning's talk led to it at 10:59: a batch would drop to medium with the session, because the batch script sets no effort of its own. "That has to be fixed before the next launch" (`b2ada917-9212`).

**What was measured.** It was the reading of our own talk, not code.

- Pilot of the two studies, 48 known mistakes: Sonnet at medium 45, Sonnet at high 45, Opus at low 46 (`062e0e01-c3ce`, `d12010adb7`). When the curator asked at 14:11 whether testing effort had been agreed at all, the coordinator pointed to the order of the morning and admitted that it had started the pilot without a clear yes, out of the curator's sight (`85ef4e17-5e70`, `dc7657a4-c4f8`).
- Marking in large pieces, 109 known points: Opus at low 101, Sonnet at medium 91 (`9b01ecdf-59be`). One turn at a time, Sonnet at low did as well as at medium, and Haiku gained clearly from low to medium (`c91883ad-209f`, `4c28389c-03b2`).
- In the later pilot Opus at low found 97 of 100 of the curator's points and Sonnet at medium 99, at about half the cost. So the talk was read by Sonnet at medium, with Haiku at medium for small passes and Opus at low for topics (`cdd9da24-578d`).

**What came of it in the rules.** In the evening the clause that the curator keeps the session at `xhigh` was cut (`8fb3ca31a9`). In the night's rewriting, "run every Opus worker at `xhigh`" became "choose the effort for the job, as you choose the model, and name it in the launch"; work that is all thinking, such as a plan, stays at `xhigh` (`91fccf8516`). On the 25th the consequence for a run that inherits the session's effort was worded several times: look first and tell the curator (`e3ddbf0aab`), ask with the go (`928babf178`), then only "He hears that before he gives his go" (`de7cd60b99`). That last form was shown, taken out at the curator's word and put back at the curator's word within minutes (`8064954e-afc7`, `d26918b6-5100`, `5f2009f3-785a`, `78f22cf704`). It stands today.

**What stayed open.** The trial on rungs did not take place: batch 46 was launched at `xhigh`, "the usual one for it" (`8064954e-afc7`, `67d2e9d7-4177`), and the workers' sums for 24 to 30 December show no group of Opus building workers at medium. The scripts of the batch and of the record landing still name no effort for their Opus agents; a sentence in the skill stands in place of that repair. So the question whether `xhigh` buys anything on Fortress code is as open as on the morning of the 24th.

## The account held against the days

I checked its numbers and its order of events against the messages, the commits, the workers' records and the pilot's report. I found nothing in it that is wrong in substance.

**What it has better than mine**

- **The gap in the advice had been a known rule.** The coordinator's skill had said since 18 December that the scripts inherit the session's effort, and ordered a look at it before a batch (commit `4d309329e0`). My page tells the gap as if it had been news. The account shows that a rule in hand was passed over, which is the more useful lesson.
- **The practice of the single workers.** It counts them: twelve at `xhigh` before the card's report, then 58, of which 35 at `xhigh`, 21 at high and two at medium. The workers' records give the same numbers for the 58, and for the twelve if the four that had started the evening before are counted. It also says that nobody compared their work. My page missed this change.
- **The right figure from the last pilot.** It gives Sonnet at medium 95 of 100, from the repeat that the key had not been fitted to. I took the 99 that the coordinator told the curator, and `reading-blocks/PILOT.md` says that this figure flatters. Its price for Opus, more than one and a half times, is also the report's (183 against 110 dollars).
- **How the rule was lost and came back.** The rewriting dropped it, the comparison of old and new text found it, and it returned first as a step and then as one sentence. My page lists the commits but not the loss.

**What it lacks, the weightiest first**

1. **What the card suggests for which job.** The account gives the two numbers, that ordinary repairs gain almost nothing and bug hunting gains. It does not draw the line that the report draws from them: no case for Opus above medium on ordinary repairs, while more effort paid in the search for bugs. In a batch that is the difference between a rung and a skeptic. Whoever plans the trial that is still open would want to test the two apart, and has to see that for themselves.
2. **The agents in workflows.** "For single Opus workers" is exact, but the larger move to high was elsewhere. On these two days 85 Opus agents in workflows ran at high, against 202 at `xhigh`. Among them were most agents of the run that wrote both skills anew. A reader of the account would think that the change touched 23 workers.
3. **The curator's objection at 14:11.** The curator asked whether it had been agreed at all that the pilot tests effort levels, and said that the coordinator had taken too much initiative. The coordinator admitted that it had started without a clear yes (`85ef4e17-5e70`, `dc7657a4-c4f8`). The account cites the answer among its sources and tells nothing of this. Somebody who was there would miss it. It may belong to an account of the two studies, which I did not open.
4. **The first loosening of the rule.** On the evening of the 24th the words that the curator keeps the session at `xhigh` were cut, on the ground of the question of 10:41 (`8fb3ca31a9`). The account goes from the practice straight to the night's rewriting. This is small.

**What could mislead a little.** The title says that "the sources advise medium" for Opus 5.6. Only the documentation advises it. The card gives measurements, and the step to medium is the inference of the worker who read it. The body of the account keeps the two apart.

**What is not of this matter.** Nothing that should go. The sentence on the curator's objection to exemptions in the skills belongs to another matter, but it is needed to explain why one sentence is left of the rule.

## The three things asked

**Would somebody who was there find the days again?** Yes. The occasion, the two sources, the announced trial, the question about medium for the session, the gap in the advice, the pilots and the rule's way through the rewriting are all there, in their order. Only the objection at 14:11 is missing.

**What would somebody with the like work do differently because of it?** They would choose an effort for each job and name it at the launch. They would not expect a clone to run at another effort than the session. They would look at the session's effort before a script that names none, and tell the curator if it is lowered. They would take Sonnet at medium for long reading without a new trial. They would not take the card as proof for work on the compiler, and would know that the trial with rungs is still to be made. They would not learn that the trial should keep repairs and the search for faults apart.

**Grade: 4.** It is right, complete in the main line and useful. It would be a 5 with one sentence on repairs against bug hunting, one on the agents in workflows, and one on the objection at 14:11.

**What in its build brought the shortfalls about.** The account keeps strictly to what was said and measured, and its parts have no place for what a finding means for the next job, so the two numbers from the card stand there without their use. The count of workers took the single ones, whose effort the coordinator sets by hand, and left out the workflows, whose scripts set it.

*On the sources: a search through the commits also showed me lines of earlier versions of `BOOT.md`, which the brief says to leave alone. Nothing here rests on them.*
