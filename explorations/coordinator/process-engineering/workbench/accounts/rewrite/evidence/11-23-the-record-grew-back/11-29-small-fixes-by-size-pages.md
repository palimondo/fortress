# Climb batch 37, the batch of small repairs, and what was to come after it (2026-11-29 to 2026-11-30)

## The days, told before the account was opened

**What brought it up.** On 29 November the curator read the pilot of the record's consolidation. One entry of FACTS described a defect at length: the slice of a shifted 2-D array starts in the wrong place (row 808). The fix was one line, known since October. Row, entry, skill and briefs all carried the defect, and nobody had repaired it (`a650ce8a-7ce7`: "the canonical example of a low-hanging fruit"). The coordinator reported that the ledger had 569 open rows and was growing, with about 75 small fixes that need no decision (`871a60a3-e41b`). The curator paused the consolidation and gave a go in advance, also for the Fable reviews, for run 2 of climb batch 36 and then for a batch of the easy fixes. He gave the purpose too: small issues should stop "blowing the facts and ledger", as a cleanup before the switch-over. Then he left for two hours (`959a8b67-811a`).

**How the rows were chosen.** Six workers sorted the open rows by the size of their fix (`11ff2585-0713`; `plan-37/triage/brief.md`). The brief had a class for "decision" and told them not to open the specification to judge a design. 65 rows came out small, and 54 went into two runs of four rungs. The planner's brief did ask that rows which reduce text elsewhere come first, but only as an order among the small ones. The Fable check before the launch looked at row 932, the bounds check on native arrays, and wrote "No decision" (`climb-batch-37-review.md`).

**Run 1** landed on 30 November at 03:32 UTC, green, in 4 h 17 min against an estimate of 9 h, with 26 rows closed (`04cb7257-7346`, `eace8608-5523`). The curator picked three fixes out of the list and asked for more detail (`46a161ff-5ec1`). Then he asked whether the missing bounds check was not part of the performance design, what the `dim` fix had bought, and whether a generated parser should not be kept and reused instead of deleted (`25fab124-1b94`). The coordinator admitted that it had sorted by size and never asked what a fix is worth: 12 of the 26 closed rows were named by neither FACTS nor the skill, and FACTS had grown by 5K (`0b0bb97f-aef2`). For run 2 it was 19 of 27 (`841ce0d6-5055`). The parser question led to a plan for a cache keyed by the grammar (`7f1ab7d4-097d`).

**Row 932.** The coordinator put three options and recommended keeping the check (`724d9184-c646`), then said that the fix stays (`2c0db7dc-b15b`). The curator asked why the row was in the ledger at all (`93ce32f3-6cb6`), and ordered the fix removed (`7c0475bb-cce2`). The coordinator removed it and at once started a second repair, in the store below (`85c858d3-1527`). The curator stopped that: "That was simply not an error"; the team left the check out on purpose, since the native array is "the underlying performance linchpin" (`78215e26-488f`). The post-mortem (`postmortem-2026-11-30-row-932/REPORT.md`) found that the rung which filed the row had written its own fix into it, and that every later stage took that fix as its task. No brief asked whether the team meant the behaviour. The ledger's status for a verified defect stood beside a silent specification, as in 76 open rows. The audit of the other fixes left row 824 unsettled. Row 1006 was settled by the dates of the team's sources (`b5909d29-5ed3`). The curator also objected to the report's account of the coordinator's conduct (`9c9d91d6-d557`) and to its form (`78c17ab3-57d4`).

**Run 2** landed at 08:24, green, with 26 rows closed and seven opened. FACTS grew by another 5K (`1922e32d-5c20`, `d516b249-fc13`). The fix of row 932 was taken out in `a2fdc0b4be` and the row was retired (`44af7d2e-4fbd`, `e81baed1-fd6e`).

**What next.** The curator asked for hard thinking about it (`873bc3ef-06ee`). The coordinator's answer: the cleanup had not done what he wanted; about 20 rows net for 3M tokens a run, six cleanup runs in a row, and no measure tied to microGPT. No more cleanup batches; defects are fixed beside a rung's main work (`0a9121ab-5383`). He caught it answering without the record: the slow dot product had already been explained by the transaction checks (`de4ea0c6-ffba`, `c2574de7-fa46`). Only then did it find the plan review of 10 November, which had already answered the question: microGPT's slice of the one library first (`a9891330-f7aa`). It laid out a critical path, and proposed to move the compiler's tests and delete the prelude only after microGPT compiles. That changes his order and needed his word (`96eb2b68-e980`, `d5ab9dec-78cb`). It started a ladder probe before it had searched for earlier ones, and he had to ask whether the work was being done twice (`5913be98-92b6`, `65e6e053-a302`). The ladder: 8 of 53 small programs run compiled. The largest wall was the matrix class that fails to load, row 1054, long in the ledger and in no line of the plan. The three walls that the plan named were among the small ones (`9814636f-8469`, in plain words `6960f1c7-ab36`).

**The end.** The talk then turned to the experiment without skills and to the record. In the evening the curator came back to the defects that were none (`13e0d14d-b5fb`). The coordinator listed what was open: his ruling on native arrays had no entry among the decisions, and the one-line guard proposed for the triage and the check stood in no brief (`3ba97ea2-cedd`). It wrongly called row 1006 open and corrected that (`43bce6d7-456a`). In these days I found no word of his on the proposed order of the phases, and no launch of the next batch.

**What I would hand on.** Choose a batch's rows by what their repair gives: a wall before the goal, a workaround that goes, a difference between the paths that goes. Size only says what it costs. A row's named fix is the filer's opinion: read the team's code and ask whether they meant the behaviour. If the curator orders a fix removed, remove it and put nothing in its place. Before answering "what next", search the record for the last time it was answered.

## The account held against the days

I opened only this account. By their names, three neighbours tell parts of the same talk: `11-29-skill-update-cut-off`, `11-30-design-repaired-as-defect` and `11-30-one-defect-a-row`. I did not read them, so I cannot say what stands in none of them. I can say that this account does not point to them.

**What it lacks, weightiest first**

1. **The answer to "what next" and how it was reached.** The task names this as half of the topic, and the account gives it three sentences under `done`.
   - The first answer was given without a search of the record. The curator caught it (`de4ea0c6-ffba`, `c2574de7-fa46`). The plan review of 10 November had already answered the question: microGPT's slice of the one library first, and a warning that ten batches had not moved the measures that face microGPT (`a9891330-f7aa`). So the cleanup batches had repeated a known mistake. A coordinator who faces the same question would gain most from this.
   - The critical path is missing, and so is the proposal to move the compiler's tests and delete the prelude only after microGPT compiles, which needed the curator's word (`96eb2b68-e980`, `d5ab9dec-78cb`). I found no answer to it in these days. `open` should say so.
   - The probe was started before anybody had looked for earlier ones (`65e6e053-a302`). In the end 43 of its 53 programs were new.
   - The three walls that the plan named turned out to be among the small ones (`9814636f-8469`). The account says only that the largest wall was in no plan.

2. **How the fault came to light.** The coordinator reported run 1 as a success: green, cheap, "No decision needs you" (`eace8608-5523`). The curator picked three fixes from the list and asked what they were good for (`46a161ff-5ec1`, `25fab124-1b94`). Only then did anybody count how many rows were named elsewhere. The account has only one question of his, in mild words, under `done`. The reader does not learn that no stage of the batch would have found the fault by itself, nor that the count takes one search of FACTS and the skill for each row number and could have been made before the launch.

3. **Run 2 went on with the fault known.** At 04:38 the coordinator said that run 2 "uses the same selection and is running" and would cost about 2M tokens (`0b0bb97f-aef2`). It had been launched six minutes before. The account gives both runs one paragraph, as if the insight had come after both. Whether to stop a run in such a case was never put to the curator.

4. **The fix of R-932 was taken out again.** The account says that the repair "undid a design of the original team's" and stops there. It does not say that the curator ordered it removed, that `a2fdc0b4be` removed it, and that the row was retired as no gap. A stranger could think that the check still stands. The cause also belongs to this batch's way of choosing: the row carried the filer's own fix, "small" was judged by that fix, and no brief asked whether the team meant the behaviour. One sentence and a pointer to the other account would do.

5. **The parser cache.** The curator turned one small repair, deleting a generated parser, into a better one: keep it, keyed by its grammar (`25fab124-1b94`, `7f1ab7d4-097d`). It is the best example in these days of asking for the use and not for the size, and it is not mentioned.

**What it has wrong or puts askew**

- The headline says that "52 small defects were repaired cheaply". One of the 52 closed rows, R-932, was no defect and its repair was removed. So it is 51, and the exception is the best-known row of the batch.
- `commits` gives `b465ba04ab` as "R-808 repaired". That commit holds all eight rows of its rung, the wrong repair of R-932 among them. Somebody who takes it for a clean example would be misled. `a2fdc0b4be` should stand beside it.
- "The open rows went from 569 to 527" stands under `worked` as the batch's gain. A part of it came from corrections of the ledger before the launch, which closed rows that the tree no longer showed (`04cb7257-7346`; `5657631793`, `691a789afe`). The two runs also opened thirteen new rows, which the account leaves out. For somebody who weighs such a batch, that is part of the price.
- The study's figure, that all small repairs would take about 4 percent out of FACTS, is right and is in its report. The account does not say that the coordinator's message to the curator left this figure out (`871a60a3-e41b`), so he gave his go without it. As it stands, "the hope was too high" sounds like a shared mistake.

**What is not of these days' matter**

The long paragraph on why R-808 had lain for five weeks tells the weeks before. It is sound, it comes from a study of 29 November, and it explains why such a batch was wanted at all. But it takes more room than everything that came after the batch. Half its length would do.

**What it has better than my page**

- It sees that the aim did stand in the planner's brief, but only for the order of the runs, and that the order decided nothing once 54 of 65 rows were taken. The coordinator never said this. It is the most useful sentence in the account.
- It gives the real gain of a small repair, the upkeep that ends, with the seven rewrites of one FACTS entry.
- It names the third cause: the skill could not get shorter, since its update was cut off.
- It has the price of a row for small and for larger repairs. I checked the figures against the review of run 1, and they agree.
- The way of sorting and of building is told so that somebody could repeat it.

## The three things at the end

**Would somebody who was there find the days again?** The batch, yes: its reason, its method, its price and its failure. The two days, only in part. The curator's questions, by which the failure was found, the stop at R-932 and the long talk on what comes next are missing or shrunk to a clause.

**What would somebody with the like work do differently?** A planner would ask of each row what its repair removes or makes possible, before asking how small it is, and would not count on small repairs to shorten FACTS. That is worth much. They would also find a good way to sort and to group the rows. They would not learn to ask whether the team meant the behaviour, to count the use before the launch, or to search the record before answering "what next".

**Grade: 3.** The diagnosis is better than what was said in the talk, and little of it is wrong. The half on what was to come is thin, and the best-known repair of the batch is left without its end.

**What in its build brought this about.** The account is cut by fields and not by the course of events. `wrong` and `why` took nearly all the room, and all that followed had to go into `done`, a field that holds results and not how they were reached. So the order of things is lost: that run 2 was already running, and that the curator's question came before the count. The cut of one talk into several accounts did the rest. R-932 went to another file, and no sentence here leads there. The headline fixes one thesis, the measure by size, and what does not serve this thesis fell away, even where it belonged to the topic.
