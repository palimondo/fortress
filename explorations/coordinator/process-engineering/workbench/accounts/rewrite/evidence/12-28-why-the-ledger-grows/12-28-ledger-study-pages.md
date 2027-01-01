# The ledger study and the open rows, 28 to 31 December 2026

## The days, before I opened the account

**What brought it up.** On 28 December the curator asked for a plan, a metric and a workflow for a study of the gap ledger: which share of the gaps is the revival's, which the team's, and why more rows are still opened than closed (b4654ac0). He had asked nearly the same on 24 November: "Why aren't we fixing things as we go?" (c7bf1876).

**The first evening went to what a gap is.** Fable reviewed the plan without having read `records.md`, and the coordinator passed on its argument that the ledger grows because every find must become a row. He struck that (f0e4af63) and had everything that followed from the review undone and done again (739a885a). A worker traced the ledger's origins and found eight places where our texts depart from him (2a5d8ef7). Among them: nobody who builds a change was told to mend the open rows of the files they edit. That evening a definition of a gap, that order and the planner's reading of the ledger went into the texts (1ba746ec), and 127 rows that only said that something works were closed (94df3e10, aa51b9fb).

**The design got simple by his corrections.** Seven letters of blame went out: "We wrote it, it has a bug in it, it's ours" (d51aa533, 75a7fb4d). A missing thing is no bug (3c6b187a). A known row left beside the work is a major failure of planner and worker, and gets its own note (6b3814f2). He also named the real purpose: is the process too loose, before a consolidation phase that lowers the bug count (50d3a4ba). Sonnet agreed with Opus on 32 of 40 rows, then on 40 of 40 once "missing" was defined sharply, and judged the rest (ff3fa833, 2aea6fd0). Meanwhile he ordered that a gap mended at once leaves its test too (4a814875).

**The first report, 29 December (7e839703).** "Yes, too loose, in three places": holes known at the landing, known gaps passed by, mechanisms built only for the forms thought of. Of 625 open rows 182 were our bugs, 330 the team's, 88 missing, 25 texts or tools. It offered three constraints to choose from. He chose none.

**He took it apart, 30 December.** He asked what P-180 is (33bd7a8a), then wanted the report made again in his way of asking: from triggers, and with the big picture, in which the ledger was the store for what lay off the path to microGPT (41c942f9, 217c5505). His strongest trigger was the jump of overlooked rows to 50 % after batch 42 (9b08785a). The coordinator first blamed its own rewrite of the role files. The true cause was one line, copied from batch record to batch record since batch 37 and in no standing text, which asked each rung to list the open rows of its files and why they stay. It fell out when batch 43's record was trimmed (f54e276b). The rungs left as many gaps as before, just under four each, and only stopped writing down why. Before that the line had not got the rows mended either, since the plans of 37 to 42 also said that a rung "fixes no row beyond its section's". The coordinator's own brief for 37 held the seed of that (c60d7ad8).

**The second report (3a7fb177, `ledger-origins-2026-12-28/SUMMARY.md`).** Two habits: what a rung's section doesn't name counted as somebody else's work, and a gap with a row counted as done. Until microGPT compiled on 12 December, leaving gaps was the price of the path. After that nothing brought the old rows back: 364 of 617 are such debt. The ledger says if a gap is known, and not which comes next. Only batch 37 was planned from it, after six workers had sorted it by hand. The report has four proposals in place of the three constraints, and a breakdown by part of Fortress, which he had missed (112666ba).

**What came of it, 31 December.** The coordinator proposed to repair the prompts, sort the 364 and plan batch 47 from the ledger. He held that as a draft: it overcorrected to the ledger as the only source and forgot the map of the technical debt, and he doubted that earlier rounds had been consulted (27eff5cf). A count proved him right: all nine findings of this round stood in earlier documents. The review of 23 November had already named the remedy, that the planner gives each rung the open rows of its files (2d4fe543). He then gave the principle, now P-213: start a rung at a place in the code that is the root of several rows (03e68d48). A worker laid the 617 rows over the debt map: seven roots hold 196 of them (14bbbfcc, `reviews/roots-2026-12-31/REPORT.md`). The order on open rows now stands in the skill and the role files, and the reviewer has to name each known gap that was passed by (effca517b8).

**Still open.** P-180 still carries the way out "or says in its report why a row stays", which came from that November review through the coordinator and not from him (review-queue item 727). The 364 are not sorted. What ends phase 6 is not decided (item 726). No batch has run since, so nothing shows yet whether the new texts work.

**What I would hand on.** An order that lives in a copied line is lost at the next trim. A percentage of "overlooked" rows measures writing as much as looking. And look for the earlier review first.

---

# The two accounts held against the days

`12-28-ledger-study.yaml` is called the study below, and `12-28-open-rows-order-lost.yaml` the lost order. Eight more accounts of these days were written in the same commit (6153c1bf86). I know only their file names. By these, the definition of a gap, the review by Fable without the rules, the pilot with Sonnet, the dropped rules, the prompts above the skill and the findings made twice have accounts of their own. So I don't count those matters as lacking here.

## What falls short, the weightiest first

1. **The study doesn't name the work that came out of it.** On 31 December at 09:01 a worker had laid all 617 open rows over the map of the technical debt (14bbbfcc, commit 0a85602cce, `explorations/reviews/roots-2026-12-31/REPORT.md`). Seven roots hold 196 of the rows, and about half of all rows come from a decision made in several places or built twice. The account ends with the curator's decision P-213, that a change starts at such a root, and is silent on the list of roots. The next planner is the likeliest reader, and would sort the rows a second time. PLAN.md makes this worse: line 153 still says that nobody has gone through which rows share which root. Somebody who was there would miss it too, since it was the answer to the curator's own assumption.

2. **The study has the jump to 50 percent wrong and leaves it hanging.** It says 11 percent "up to climb batch 42". The figures are 37 percent in batches 11 to 36, 11 percent from the second run of 36 to 42, and 50 percent from 43 on (c06af9a5). Without the 37, the 11 looks like the normal state. It was the effect of one copied line. The account then says that the report "named a wrong cause", and gives neither the right one nor the name of the other account, which has it. This was one of the curator's biggest triggers.

3. **The study says that one of 92 gaps "was mended". One was mended at once.** By the evidence, 66 of the 92 are still open, so 26 were closed later (`evidence/chains/remedies-unchecked.md`). As it stands, the sentence makes the habit look worse than it was.

4. **The study gives 182 bugs of the revival's and 330 of the team's, and not the rule behind the split.** The curator corrected that rule three times on 29 December (d51aa533, 75a7fb4d, 6b3814f2). A bug is the team's only if the faulty line still stands as they wrote it, and what nobody has built is no bug but a missing thing. Without the rule a stranger can't use the two numbers, and somebody who was there misses the sharpest exchange of that morning. Another account may have it, but the numbers stand here.

5. **The state at the end is hard to find in the study.** Its field `open` is one long paragraph that mixes four proposals, a correction by the curator, a decision and a doubt. It doesn't say plainly that the 364 old rows have not been gone over, that the curator never chose among the three constraints, and that what ends the consolidation phase is undecided. The last two wait in the review queue as items 727 and 726. The lost order names its open question on P-180 without the item number, 727.

6. **The lost order never says what to take from it.** The lessons can be derived: an order has to stand in a text that every run loads, a shortened plan has to be held against the orders and not against the plan before it, and a way out in the wording of an order becomes the rule. The reader has to draw them from a field `why` of some 50 lines.

7. **Small, in the lost order:** the commits lack effca517b8. That one gave the rows of a finished patch an owner, had the review name the gaps that were passed by, and struck the sentence on the "whole of what is asked". The account credits d431442f39, which came 14 minutes later and settled the wording.

I found nothing in either account that is foreign to these days' matter.

## What stood between the two and is told in neither

- The two are one talk. The question about P-180 (33bd7a8a) and the jump to 50 percent (9b08785a) came out of reading the first report, and the answer went into the second as its third trigger. Neither account points to the other.
- The first report offered as a new constraint that each rung is handed the open rows in its way. The review of 23 November had proposed nearly that, and nobody had opened it (2d4fe543). The lost order tells of the review, and not that its remedy was found a second time. The account of the findings made twice may have this.

## What the accounts have better than my page

- **The lost order** follows the order text by text, from the review of November through the decision, the brief and plan of batch 37 and the copies to the trim of batch 43, and says which check passed it and why. My page has only the ends of that chain. I also wrote that the way out came "not from him". That is too short: the curator was shown the option with the way out in it on 23 November (d78c1bc2) and chose it the next day (c7bf1876).
- **The lost order** has the numbers that matter most for judging such an order: the batches closed 6, 8 and 10 percent of the open rows on their files, whatever the plans asked. My page lacks them.
- **The study** tells how the second report was made, in steps that one could repeat, and how the fresh reader overturned its main conclusion by counting the reasons (15 of 56, 31 of 92). My page doesn't mention that reader.
- **The study** explains why batch 42 mended one of its 65 old rows: the list stood last, and the batch was closed before its turn.

## The three things

**Would somebody who was there find the days again?** Yes, in both, and the lost order almost step by step. In the study they would miss the roots of 31 December and the quarrel over whose bug it is, and would stumble over the 11 percent.

**What would somebody with the like work do differently?** With a report to write on our own work, they would first ask what the thing was for in each period, follow sentences to their sources in place of judging more rows, and have a fresh reader attack the main conclusion. With a number that jumps, they would split it by batch, set beside each batch what its workers were given, and ask if the number shows the work or only the writing. With an order to pass on, they would look where it stands and whether its wording has a way out. The one thing they would do wrong is to sort the open rows by root again.

**Grade: 4 for the two together.** The lost order is a 4, near to 5: it needs its lesson said, a pointer to the study and the item number. The study is a 4, near to 3: points 1 to 3 have to be mended, each in a sentence or two.

**What in the way they are built brought this about.** One talk was cut into ten accounts by matter, and no field points from one account to another. So what lies on a cut is told by halves, as the jump to 50 percent, or stands beside numbers that need it, as the rule on whose bug it is. The study is also built around its two reports, with a field for the first try, what was wrong and the method. What followed from the second report has only `open` to go to, and there the decision is told and its result is lost.
