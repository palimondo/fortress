# The refusal chain, its cost, and the redesign before batch 11 (7 to 10 October 2026)

## My page, written before I opened the account

**What brought it up.** On 7 October the skills were being written to make the batches cheaper. The curator said the skeptics and judges wrote very many tokens for the small jobs they have, and asked for a scout (`3e7eca8c-b9f9`). While it ran, they asked the question that carries the topic: why does fixing one small thing cost as much as the original work, and the second review as much as the first (`aacba371-c3b9`)?

**What the coordinator could already say** (`33b9918c-bc46`). The fix is cheap, but each round is a new agent. It pays 70K to 100K tokens to start, its brief carries the earlier reports whole, it reads again what the worker had read, and the second skeptic redid the whole review. In batches 8 and 9 the edits were 1.7% of the writing. The curator asked why the worker is not simply restarted, and had the redesign recorded (`50049fc3-83be`). The answer (`a7c5df17-8f8f`): a Workflow script cannot send a finished agent another message, and even if it could, the subagent's five-minute cache would have expired, so its large context would be written again.

**The scout's numbers** (`d2e8a3a3-a668`, `checking-roles-cost.md`). Three of batch 10's four rungs were refused. Their judges, repairs and second skeptics wrote 1.75M of 6.26M, 28%. All three judges upheld the refusal and all three second skeptics approved. Rung G's chain cost 0.49M for one missing assertion. N was a wrong change whose flaw the worker had named in the alternative; C was a wrong premise in the record, guarded in one place only. The judge used about 30% of the reports pasted into its brief. The skill does not touch these costs; it can only make refusals rarer.

**The idea that decided it was the curator's** (`bdebe40e-5a6f`). The skeptic already holds the context and builds programs to disprove the worker, so let it fix what it finds. They asked whether this breaks a principle of separation. The coordinator (`b62e2670-4e50`): mostly right, but nobody would then check the fix independently; the merged-diff review and the gate run anyway; a wholly wrong change fits less well; a judge is needed mainly where worker and skeptic disagree. It was recorded, not built.

**The wait.** On 8 October the coordinator called the item "workflow redesign", which the curator did not recognise and did not want as a new front (`d8c77935-1274`). When it then proposed another order, the curator restated theirs with some anger: skills, then redesign, then batch 11 (`fbe62e2a-5af4`). That evening, falling asleep, they recalled the idea as "allowing Skeptic to fix the things that it discovers and then a judge just rules on that fix or something like that", and asked for a synthesis reviewed by Fable (`f033fa0a-e960`). They approved with "2-4 yes" (`552f1ab2-e723`).

**What was built overnight** (`batch-redesign.md`, `e02015985`; positions in `fc21b93c0`). The skeptic fixes what it finds, test first, in commits of its own. No second skeptic. A judge runs only on a contested fix, a refusal or a worker's stop, and a repair round only on a judge's word. The merged-diff review reads every fix in its maker's transcript. Briefs shrank to a third to a ninth. "Only on a contested fix" is narrower than the curator's words; Fable kept that reading and listed it for them. The forecast was 5.2M.

**What came of it.**
- Batch 11 wrote 5.03M with 14 agents against 6.26M with 21. The skeptics made 19 fixes, one judge ran, and the chain was 2.7% (`fdd1f796-2362`, `6cd763fc-bfa9`).
- Batches 12 and 13: 5.4% and 6.3%, no repair round. A skeptic grew from about 300K to about 400K.
- In three batches six rulings cost about 0.90M and reverted nothing. Most ran only because the fix touched a point listed for the curator or a file outside the rung. The curator met this as an unexplained line in a report, asked "?" (`849a8428-08b5`), got the choice laid out (`2dc32e1c-6a56`), and took "Option 1, narrow the rule" (`37b2e823-66ae`). A fix settled by a sentence on record now lands without a judge, and the point is listed (`a1902d0d4`).
- On 10 October an Opus judgement found that the redesign met its aim: 15% less a batch, 27% less a rung, no measured loss of quality, on few cases (`918f3931-408f`, `measures-judgement.md`).

**What I would hand on.** Ask what a further round starts from before asking who should do it: whoever already holds the context makes the fix. A check that has never changed an outcome is a candidate for removal, once its rulings are counted. Independence is kept where a check runs anyway. The design started as a question from the curator; the coordinator had the figures on file and had not drawn the conclusion.

## The account held against the days

I checked its figures and its less obvious claims against the talk, the two briefs, the synthesis, the three batch reviews and the judgement of 10 October. I found no wrong figure. What follows is weight, order and a few gaps.

**What falls short, weightiest first**

1. **The part on the briefings takes about a sixth of the text and a third of the title, and it is not told as what it is.** That the redesign took the language facts out of the briefings was found on 25 December (`e983fee996`, the walkthrough's evidence 10). The account cites that file under `docs`, but no sentence gives the date. "Unnoticed" and "nobody had asked" therefore read as the state of things in October, or of today. Somebody who was there would not find this in their days, since the talk of those days says nothing of it, as the account itself admits. Somebody who was not there could think that briefings still lack facts. They do not: since 25 December the planner has a file of its own that makes it pick each rung's facts (`badc47b350`, `batch-roles/planner.md`), and the manual names them again. The matter does belong to this redesign, and its lesson is good: a cut went further than the study it rested on, and the reviewer did not see it. It needs a date, the repair in one sentence, and about half the length.

2. **The fault of ground (c) was seen before the launch, and the account says that batch 11's review found it.** Fable's report to the coordinator on 8 October says that "reaches a point to report" is wider than the curator's position allows, and lists it as "kept, listed" (report of `a42a1fee687547224`, decision 1 and the review list). The section that Fable committed (`batch-redesign.md`, section 11) does not carry that sentence, the coordinator did not pass it on, and I found it in neither PLAN nor the held list of that night. So the warning was lost three times: after Fable's report, after batch 11's review and after batch 12's. The account tells the last two well. The first makes the lesson stronger: a doubt that a reviewer lists has to reach the curator as a question, or it costs until somebody asks. Here it cost most of 0.90M.

3. **The rule is given in full as batch 11 ran it, and the reader is not told where today's rule stands.** The eight steps are the longest block after the course. Several no longer hold. In `batch-roles/skeptic.md`, a mend is contested only if the worker argued for the behaviour or no source settles it; ground (c) is gone altogether; the skeptic runs no whole suite; and it no longer writes a missing report, but sends the rung back. Somebody with the like work could follow the old steps. One sentence that names the file with the present rule would prevent that, and steps 1, 2, 7 and 8 could be shorter.

4. **The causes of the three refusals are missing but for one.** The account tells only of the missing assertion (0.49M). The other two chains, 1.25M of the 1.75M, came from real faults: a change whose flaw the worker had named in the alternative that it rejected, and a wrong premise in the record that was guarded in one place only. Without them it looks as if the refusals were mostly petty. With them the reader sees why the rule keeps a judge and a refusal at all, and that better workers and a cheaper second round are two separate levers. The coordinator said this in so many words (`d2e8a3a3-a668`).

5. **The outcome gives the total of batch 11 only.** Batches 12 and 13 wrote 5.43M and 7.22M, so batch 13 cost more than batch 10. The reasons are on file: a restart of the machine (0.61M), one rung's long measurement (0.39M), a third ruling. Somebody who was there remembers the 7.22M. "A rung cost 27 percent less" is right, but without these totals it cannot be weighed.

**Small things.** The account ends the exchange on independence with "it got no answer", which is right for the judge. But the evening after, the curator's own words came back to it ("a judge just rules on that fix"), and the account tells that two paragraphs later without joining the two. The curator's sharp words on the order of the work (`fbe62e2a-5af4`) have become "refused", which is correct and paler than the day was.

**What it has better than my page**

- It saw that the coordinator had recommended the old script for batch 11 (`ce069272-5105`), and why: the order stood only in its boot note, marked as unconfirmed, while it planned from PLAN's list. My page says only "another order".
- It shows how the curator's vague sentence became "a judge that rules only on a contested fix (the curator's idea)" in the brief for the redesign. The narrower reading was thus credited to the curator before anybody had asked them. I had missed that.
- It tells how the design was checked without a trial run, and that Fable still found six faults which the program could not see.
- It follows the unasked question through three reviews, with the price of the delay. My page has only the end of it.
- It says plainly what cannot be known: the briefs' share against the skill's, and whether quality held.
- It names the reason for the pasted reports, that the harness refuses an agent's report file. My page leaves it out.

## Verdict

**Would somebody who was there find the days again?** Yes, for the talk itself. The question, the answer from the counts, the curator's idea, the dispute over the order, the night, and the "?" that ended ground (c) are all there and in the right sequence. They would not recognise the part on the briefings, because it was learned eleven weeks later.

**What would somebody with the like work do differently?** They would let the agent that holds the context make the repair; keep a second opinion only where two sides disagree; count what a check has changed before keeping it; and put a rule that waits for the curator's word to them as a question in the first report. They would also hold a cut against the study that it rests on. They could go wrong in two places: by taking the eight steps for the present rule, and by believing that briefings still lack facts.

**Grade: 4.** It is accurate, plain and useful, and needs mending rather than a new draft: a date and the repair for the briefings, Fable's early warning, a pointer to the present rule, the two missing causes, and the totals of batches 12 and 13.

**What in its making brought the faults about.** The account has a block of its own for the briefings, so a later finding got the rank of a main strand instead of a sentence in the outcome. The block for the method asks for the rule in full, which draws in detail that ages, and nothing in the form asks whether the rule still holds. Fable's warning stands only in a worker's report and in no file, so whoever works from the talk and the files meets the fault first in batch 11's review.
