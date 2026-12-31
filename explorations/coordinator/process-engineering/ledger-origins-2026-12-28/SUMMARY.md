<!-- Why the gaps of the ledger stayed, and why our own bugs got through: the ledger study's report in its second form, 30 December 2026, made by the curator's way of asking. Six triggers of the first report lead to two habits: what a rung's section doesn't name counted as somebody else's work, and a gap with a row counted as done. 364 of 617 open rows are debt from the climb. With what the debt costs the unboxing, and four proposals. -->

# Why did the gaps stay?

30 December 2026. This is the second form of the report on the gap ledger. "You" is the curator, "I" the coordinator. A trigger is a sentence of the first report that made one of us ask why. Six of them were followed, one question at a time, into the records and transcripts. No row was judged anew. The first report, with every row by number, is [`evidence/first-report.md`](evidence/first-report.md).

A **rung** is one change of a batch. Its **section** is the part of the batch's plan that its worker gets.

## The answer

**The first report asked if we are too loose. That question mixes two times with different aims.**

- **Until 12 December we climbed to a compiled microGPT.** Many gaps off that path went into the ledger and stayed there. That was meant as the price of the path.
- **On 12 December microGPT compiled, and the reason to leave them ended.** But the plan put them last. The clean-up that followed mended mostly what it had just found itself. Of the 511 rows that were open that day, 439 are open today.

**The six triggers lead to two habits of ours:**

- **What a rung's section doesn't name counted as somebody else's work.**
- **A gap that had its row counted as done.** Nothing brought the row back.

So we knew the old gaps, and left them there. Only under the fifth trigger had nobody seen the bug in time.

## What the ledger was for, and when that changed

- **September:** you ordered one inventory of what is broken, and a plan made from it.
- **Mid-November:** microGPT's path goes first.
- **23 and 24 November:** clean up as we go. "The point of the ledger is ... inventory for the planning. Why aren't we fixing things as we go?"
- **7 December:** back to the path.
- **12 December:** microGPT compiles.
- **18 December:** clean house before the optimization.
- **29 December:** fewer bugs become the aim of a phase of their own.

**Four words that this report keeps apart:**

- **Set aside:** a rung worked beside the gap and left it with a reason, or a plan names it.
- **Overlooked:** the gap was on file, and nobody in the change dealt with it.
- **Our own hole:** a bug that we wrote, known when the change landed or seen later.
- **Debt:** a gap from before microGPT compiled that waits for nothing: no decision, no design, and not the end of the old library.

## The six triggers

### 1. "It hardly grows any more"

- **What did each stretch add?** During the climb, batches 11 to 41, the open rows went from 301 to 511. After it they went to 618, just when cleaning up became the aim.
- **Did our new code bring them?** Hardly. Of 80 judged bugs of ours that were filed after the climb, 58 had been written during it or before.
- **What became of the old rows?** Batch 42's four runs mended 15 of the 511. The plan had given that batch a list of 65 old rows. It mended one of them.
- **Why only one?** The list stood last. The runs' own finds took its place, and it moved to run 5 and after. On 22 December you closed the batch after run 4, against an "ever-growing self-feeding loop".
- **Who told you?** Nobody. You asked if the open rows go down to zero. I said no, and that "zero is the wrong target". I didn't say that the old rows stood still.

**The cause:** first came the compiler's decisions, each brought to one place, as you had asked. Then came the runs' own finds, and the batch ended before the old rows had their turn. We watched only the total. It mixes old rows with this week's, and so it hid that. ([by-period](evidence/chains/by-period.md))

### 2. An inventory for the planning that the planning didn't use

- **What were the rungs chosen from?** Of batches 35 to 46 only one, batch 37, was planned from the ledger. The others came mostly from the last review's list, the walls before microGPT and finished probes. In 39 to 41 the planners added some old rows on the files in hand.
- **Why only once?** A row doesn't say how large its repair is, what it waits for, or if it matters for what comes next. For batch 37 six workers sorted 569 rows by hand. The result stayed in that batch's files.
- **Which text sends a planner to the ledger?** Until 28 December only my own briefs for batches 37 to 41. From batch 42 on I left it out, and I found no reason for that.

**The cause:** the ledger says if a gap is known, and not which one comes next. Nobody can plan from it without sorting it first. ([the-unused-inventory](evidence/chains/the-unused-inventory.md))

### 3. "Fixes no row beyond its section's", and the jump to 50 %

The first is a sentence of our plans. The second says how often a gap that a rung left beside it was overlooked: 37 % up to batch 36, then 11 % up to batch 42, and 50 % since.

- **Where did your order to fix gaps as we go stand?** Among your decisions. It came into the workers' skill only on 25 December, and into the batch's role files on 28 December. On 29 November I had told you that no manual held it.
- **Who turned it around?** The planner of batch 37, with a ground: that batch took the small rows on purpose. Batch 38 dropped the ground and kept the sentence.
- **Did anybody notice?** Fable held that plan against your decisions, and found your order "carried out, not bent". For the order, as I had proposed it and written it down, has a second half: "or says in its report why a row stays".
- **Were you told?** I found no message. The planner had told me. The same evening Fable wrote a question for you, if another run may leave such rows. I found no message with that either.
- **What was the jump?** Batches 37 to 42 had a line that asked each rung to list the rows it leaves, and why. It was copied from plan to plan. Batch 43's plan was trimmed, and the line went with it. I found no check of that plan by Fable. The rungs left about as many gaps as before, just under four each. Mostly they stopped writing down why. The first report, as you read it, wrongly blamed the role files.

**The cause:** I wrote your order down with a way out, and the plans made it the rule. The rest of the order lived in one copied line. ([after-batch-42](evidence/after-batch-42.md), [the-unused-inventory](evidence/chains/the-unused-inventory.md))

### 4. "79 of our 182 open bugs were known when the change that wrote them landed"

- **Did we knowingly make things worse?** Seldom, 8 times among the 62 that could be followed. In 35 the case had failed in the same way before, so the repair only stopped short.
- **Who chose it?** The worker or the skeptic who found the hole. Nobody had to approve it. A judge ruled on about 4.
- **On what ground?** For 56 of them: outside the section 15, the repair is too large or something else comes first 13, the specification leaves it open 7, no reason 21.
- **Were you asked?** About a few single holes, and not about the rule. On 19 September you said yes to a question about tests, and "deferred" stood in half a sentence of it. So I went too far on 30 December, when I said that you had agreed to let defects wait.

**The cause:** our rule says how a deferred defect is written down. It never says who may defer one, on what ground, or until when. On 23 November you said "Don't just document", and for a month the rule stayed as it was. ([known-at-the-landing](evidence/chains/known-at-the-landing.md))

### 5. Some 200 bugs of ours that nobody saw in time

Eleven rungs were followed, the source of half of those that were judged.

- **Who decided what was tried?** The planner, the worker and the skeptic, each by what came to mind. Only two of the eleven had a list of the places in the language where the new rule has to hold.
- **An example:** compiled, a call with the number 2 runs the right function. If an `if` gives the 2, it runs the wrong one.
- **Did we know the places?** For numerals, in part. Our own chapter on type inference lists them, and three of the late bugs stand in that list. The planner, the three workers and their skeptics never opened it.
- **Is a list enough?** No. Those two rungs still let seven bugs through, in forms that it lacked.
- **Did the gate fail?** No. By your words it keeps what is proven, and shows how merged changes work together. It can't find a form for which nobody has written a program. So the 18 of 218 that the last checks found don't speak against it.

**The cause:** a rung is planned from the cases that are known. Where in the language its rule has to hold is hardly ever asked. So the known cases become the tests, and the code becomes a list of their forms. ([seen-too-late](evidence/chains/seen-too-late.md))

### 6. "One more sentence that tells people to look for the same fault elsewhere"

- **Did the sentence fail?** The first report thought that it helps little. But people looked, and found. Of 105 gaps that a repair left beside it, 92 were filed at that same landing.
- **Why weren't they mended?** Outside the section 31, "it was there before" 13, it needs a decision or a check 9, no reason 38. One was mended at once.
- **Did a review see it?** Batch 35's objected to one such case. I found no trace that anybody took it up.

**The cause:** a gap with a row counted as done. The reviews listed such rows, and hardly ever asked why the gap wasn't mended. ([remedies-unchecked](evidence/chains/remedies-unchecked.md))

## Where they meet

- **The section is the limit.** It is the ground given most often. Since October each worker reads that its section is the whole of what is asked. Your words behind that sentence asked for less reading, and not for less work. ([the-two-sentences](../prompt-layers-2026-12-30/evidence/the-two-sentences.md))
- **The row is the end.** More often still there is no ground, only the row. Nothing in it says when it is due, and nobody goes over the rows when the aim changes.
- **My wording stands between your words and the plan.** Fable holds a plan against your decisions as I wrote them down. Every later check holds the work against the plan.

## Where the gaps lie, and whose they are

Of the 617 open rows:

- **The interpreter has 161:** 64 bugs of ours, 89 of the team's, 8 things that were never built.
- **The compiled path has 250:** 94 bugs of ours, 121 of the team's, 35 things never built. More than half of them, 142, lie in its type checker, with 69 of our bugs.
- **The steps that both share have 68:** the parser, the binding of names, and the rewriting of a program into simpler forms. 11 are bugs of ours, 47 the team's.
- **The library has 61:** 8 bugs of ours, 34 of the team's, 17 things never built.
- **The rest:** 34 in the compiler's old library, which will be deleted, 36 in tests and tools, 7 mistakes in the text of the specification.

**Three of four open bugs of ours are in the type checker and the interpreter.** With the closed bugs, by an estimate from a sample, we made about 16 for each 1,000 lines that we wrote in the checker, 11 in the interpreter and 6 in the code generator. The first two numbers are too rough to tell them apart.

**Where do the two paths answer differently?** The question fits 540 of the rows.

- **In at least 230 they do.** In 141 of these the fault is on the compiled path, 62 times ours. In 80 it is in the interpreter, 41 times ours. In 9 it is in what both share.
- **In 148 both are wrong alike.** 84 of these are bugs of the team's, 28 are ours, and 34 are things never built.
- **In 162 the count found word of one path only.** A second reader found the other path's answer in about 40 of them, and mostly it differs. For some 120 neither the row nor the judge says it.

In six rows two of the team's own sources contradict each other, and nobody has settled yet which one holds.

**What it means for the clean-up:**

- **By the number of our bugs, the checker comes first,** if only just before the interpreter. And every compiled program goes through it.
- **By the harm, the code generator belongs beside it.** In 22 rows a compiled program runs the wrong function and says nothing. 15 of them lie in the code generator and the run time, 7 in the checker.
- **Some of the interpreter's rows may answer themselves, but not in this clean-up.** You decided that the interpreter will run the checker too. 64 of its rows are about what it checks before a run. By the second reader's sorting, some 30 of them are then answered, since the checker refuses what the interpreter lets through. In some 20 the interpreter refuses a valid program, so its own check has to go as well. The others stay. By today's plan that step comes only when the compiler's old library is gone, and so after the unboxing, which stores numbers without a box.

([by-part](evidence/by-part.md); what the second reader found is not in it yet.)

## What the debt costs from now on

- **364 of the 617 open rows are debt:** 197 bugs of the team's, 90 of ours, 57 missing things, 20 wrong tests, tools or texts. 169 of them stand, by their number, in no plan and in no question to you.
- **The unboxing changes how the compiler decides for every program,** and not only for microGPT. So a gap that was off the path can lie on it now. 114 open rows are in the code generator or the run time.
- **The dangerous ones are silent.** In 22 open rows a compiled program runs the wrong function and says nothing. The unboxing is to build that very choice of the function anew. 11 of the 22 were on file when its design was last gone over, and the design doesn't name them.
- **The speed measurements don't suffer from open rows,** as far as the rows show. But two runs of the same code lay 17 % apart, and nobody knows why. The tests are less safe, since an untested form can change unseen.
- **Nobody can say** if waiting costs more than mending at once. The sources have no such comparison. ([what-the-debt-costs](evidence/chains/what-the-debt-costs.md))

## What the first report got wrong

- It gave one verdict for the whole time, and named neither microGPT nor a phase.
- "The planner's failure" covers the time before 24 November too, when no order asked for these repairs.
- Its three constraints were read off the same rows that they claim to prevent.

Its counts stand: of 625 open rows 182 were bugs of ours, 330 of the team's, 88 missing things, 25 wrong tests, tools or texts. Eight of these rows are closed since.

## What can be changed

These are my proposals, not decisions. Each goes at a cause and not at a count.

1. **A row says when it is due:** how large its repair is, what it waits for, and which coming work it lies under. The 364 are gone over once for that. The next batch can then be planned from the ledger.
2. **A defect that waits has a named person who let it wait, a ground and an end.** "Outside my section" is no ground. When the aim changes, the grounds are looked at again.
3. **A rung's section names the rule and where in the language it has to hold,** and points to the text that says so. The worker finds the cases. The skeptic starts from the rule, not from the section.
4. **Each plan is compared with your own messages** before you get it for your go, and not only with your decisions as I wrote them down. The report on the prompts has a way to show you what changed in what the workers are told: [`prompt-layers-2026-12-30/REPORT.md`](../prompt-layers-2026-12-30/REPORT.md).

They take the place of the three constraints that I put to you on 29 December. The first also gives phase 6 a possible end: no gap from the climb is left without a reason that holds today.

## How sure this is

- **Exact:** the counts of rows opened, mended and still open, and what the plan and the prompts say.
- **One reader's sorting:** the grounds under 4 and 6, and the rows that run a wrong function.
- **By script from the judges' answers:** in which part a gap lies, and how the two paths compare. A second reader checked 20 rows drawn by lot. The part and the side with the fault held in all of them, one part with a doubt. What the row says of the other path was missed or misread in five.
- **One judge's word for each row:** that it waits for nothing. Nobody ran the 364 again, and some will be gone.
- **My reading:** that the two habits are the root. Where no ground was given, nobody knows what the finder thought.
- **Not known:** if the climb needed its price, or if a hole ever held it up, apart from single cases; why I dropped the ledger from the briefs from batch 42 on; and why our plans don't ask where a rule holds.
