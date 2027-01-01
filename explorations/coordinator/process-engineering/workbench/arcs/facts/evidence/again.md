# The mended arc and the final report, held against the trail once more (reader 1)

"The arc" is `workbench/arcs/facts/arc.yaml`, "the report" is `workbench/arcs/facts/reports/final.md`, both under `explorations/coordinator/process-engineering/`. C/ stands for `explorations/coordinator/`. One thing stands in both, and it weighs most: what the curator ordered of the landing on 24 November (1.1 and 2.1).

## 1. The arc

I followed seven parts down: `a-rewriting-held-against-the-orders`, `the-record-landing`, `searching-in-place-of-reading`, `an-end-tied-to-the-gap`, `the-question-of-need`, `a-cut-without-a-yes`, `a-few-hundred-bytes-each`. The last two say what their sources say.

### Wrong, and what is so instead

1. **The landing was meant to consolidate, and the arc no longer says so.** The step `the-record-landing` says that the landing took the place of an order, "and the curator was not told". Two things are missing.
   - The new sentence in the skill was accepted by the curator. 5114bfeceb is rule 17, "redrafted from his page comments", accepted on 2 November. What they were not told is that the workflow's own design does not do that job (3f9b2a73).
   - On 24 November the curator said what the landing was for: to encode "the practice that has successfully consolidated the record the first time" was "my original order" (e93ef5c7). The first arc had this ("The curator had wanted it to consolidate too"). The mended one lost it.
2. **"To compare the new text with the old one misses this" is wrong for the losses that it lists.** The limit, the facts in the briefing and the sentence on the clarity workflow all stood in the text just before they went (the removed lines of e020159857, ff4068cd4d, f898915bce). The old text beside the new one shows each at once. Comparing with the old text fails only at the second rewriting, when the loss already stands in the old text. So both comparisons are needed. My first page had the same mistake in its point 4, and the arc may have it from there.
3. **"What nobody had decided to drop" does not fit the order to consolidate.** See 1. Also, the curator said on 28 October that it was meant for what the last batch had added (c2511074). The report has this, the arc does not.
4. **"The curator ordered such a start once, and then it became usual"** (`searching-in-place-of-reading`). The curator ordered it again and again: 21, 22, 28, 29 and 31 October, 2, 3, 5 and 7 November (6639daaf, c46c827b, f70b9501, 5506e501, 48771d95, 88b825df, a0baffdf, 6e0422bc, 6ef070cb, 6bb89214). On 22 October they had it put into the skill as a mode (76055bf8). As it stands, a choice of the curator's reads like a habit of the coordinator's, and somebody would forbid it.
5. **"An earlier question of need, in the landing, took out four facts in three weeks."** These are whole entries. The question was put to sentences too, and single sentences were cut. The evidence file carries this correction at its head (`01-never-worked.md`, line 3). The point names no source of its own.

### Missing, or lost since the first round

6. **The rule of 11 December is gone.** When the curator corrects a claim, it is corrected in every text that work still reads. Only the script that came with it is left, as a clause in the landing. The rule is in force (df2927ec45), and it guards against a fault that the curator had to correct twice.
7. **The short start of 29 December** stands only under what the sources do not say. The step still ends with "Since 17 November each start reads the decisions whole again", which that start contradicts (a9765526, c9041940).
8. **A warning leaves only at the end of the next landing.** `an-end-tied-to-the-gap` says "works". Its source adds that both runs of batch 44 still worked with a warning that batch 43 had made false, and that warnings which name no gap were not counted (e79f2594).

### Sentences that one has to hear twice

- "Held: came back", under a habit that was given up. What came back, the habit or the reading? The field does not fit this step.
- "It was built on a study of what had failed. But in the skill it took the place of the order to consolidate before each batch." Two subjects, "it" and "the order", and the reader does not know yet which order.
- "No cut has yet been made with the way in closed." Say: nobody has yet cut the file after stopping new facts from coming in.

## 2. The final report

I opened each passage that it names as the place of a remedy. Most say what is claimed: `planner.md`, `rung.md`, `record.md`, the check of the manifest, RECORD_SCHEMA, step 4 of "The landing", F-415 in the manual. The counts that I took again are right: 15 facts on nine rungs and none for M, 508 of 529 long entries, 54 with a line number, 30 entries with a name that is gone and six of them in no hand-over. What follows is the rest.

### Wrong, and what is so instead

1. **It calls "smaller" the loss by which nobody consolidated any more.** It is right that the order was meant only for the facts of the last batch (c2511074). But this smaller job was not done either: "From that day no step consolidated" (3f9b2a73). And the curator has since said how they want it: the clarity workflow and the landing become "one single process" (2a0efcef), and they asked for two modes of it, one for each landing and one full pass over everything (f70c9cb7). The report names neither message. So
   - it puts "a consolidation of the whole file before each batch" among what must not come back, and does not say that a full pass now and then is wanted, and that no step or text gives it a moment;
   - it asks whether the landing's own writer and checker of facts can go, as an open question, without the order of 24 November that speaks for one process, and without the curator's word of 25 December: "You're not taking anything out of the landing yet" (7e81fced).
2. **The first remedy rests on a program that misses most.** "Right in 8 of 26 finds" is only the one half. On breaks that were known, its first reader named 5 of 8, and its second reader threw out 3 of these 5 (episode `12-25-orders-lost-from-the-texts`; `22-…`, line 10). So two of eight known losses came through. A fresh worker who "runs the program and checks each find" never sees the other six. What did find the losses was a reader with the marked orders in hand, 617 of them, and that took five minutes. That should be the remedy, with the program beside it. And the old text has to be held beside the new one as well (1.2).
3. **"If a passage is gone, the launch stops" is not so today.** `workflow-scenarios.js` exits with 1, but nothing connects it with the launch. It is run because step 4 of the manual says so, and so it is a rule in a text. To stop a launch, the check has to sit in the batch script or in a hook.
4. **For the planner this check comes too late.** Two of the five passages steer the planning. The script runs at the launch, when the plan is made and reviewed. Such a check belongs at the commit that changes a role's text.
5. **A list of passages that must stand goes against the very place that the report calls sound.** `skill-rewrite.md` says that the worker asks "whether its reader would do what he ordered, and not whether each line is still there". A list of fixed words makes the writer keep the words, or patch the text around them. If the list stays, it should hold what the reader must do, with its message, and a reader should answer it.
6. **`names-gone.py` does not lie beside the report.** It is only in `tmp/arcs/facts/final/evidence/`, which is no part of the repository. The report gives its path twice. I ran it there, and it works.

### Stands there as known, and is not, or not fully

7. **"Both counts are zero after the landing"** would not show that the facts fit the code. The script sees only names of mixed case with more than six letters, and only when the name is gone altogether. A method that keeps its name and changes what it does is not seen. The report should say so, or a zero will be taken for more.
8. **"Lost: orders, when a text is rewritten"** lists the sentence of 5 November. It went in a version of the page that the curator had approved whole (f898915bce). That changes the remedy: the curator's yes to a page does not show that they saw what it leaves out. A page for approval should name what goes.
9. **The program "has no moment to run [HELD, 26 December]".** I found this only in an entry of 31 December (C/HELD.md, line 46). That entry also says what the report lacks: orders got lost on the way into the texts some twenty times since August (`lost-orders.md`).

### Missing, without which somebody would do the wrong thing

10. **What may flow from where.** The writer gets "a cut because a skill says the same" as a thing not to do. The positive rule is missing: the skill is written from the facts, and a rule of work goes to a skill and not into FACTS (997a929c, 0466d550). Without it the writer knows one forbidden cut and not where a sentence belongs.
11. **Which remedy comes first if only some are done.** The second remedy makes a script enforce what, by the report's own numbers, would have prevented one or two of 40 faults. It may be right all the same, because the curator wants the facts in the planning. Then that is the reason to give. The gain for workers is not.
12. **The start of the coordinator.** The report leaves it to the curator, which is right. But it does not give the sizes that they need for it: about 242K tokens with the short start and 350K with the long one (C/HELD.md, line 46).

### Sentences that one has to hear twice

- "*Lost: the question whether anybody needs the fact.*" The line says what is lost from the work to the file, but a question does not travel. Say: nobody asked whether the fact is needed.
- "One loss is smaller than the arc and reader 2 say." One has to know both to understand it, and neither was read by whoever reads this.
- "Why refusals alone will mislead: The probes hand over three new facts and touch 75 standing ones." The step between is missing: most of what comes next is longer old facts, which no count of refusals shows.
- "May we do this again: both." Say: whether a remedy may be tried again.
- "By this", "there", "it" at the start of the second and third remedies point back across a heading.

### Better than the first round

It has the later word of the curator on the order to consolidate, which neither reader had. It looks ahead to what the probes will make false. And it gives each remedy a sign and a moment at which somebody looks.
