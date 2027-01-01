# The curator's orders held against the texts of the work, night to 26 December

Times are UTC. "Evidence 20" and so on are files in `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/`.

## 1. The days, before the account was opened

**What brought it up.** All of 25 December the curator had asked why the file of facts keeps growing. On the way it came out, each time because they asked, that things they had ordered did not run. The planner of a batch never got the record to read, though planning had been handed to it (16ea08a2, `6c755074`). Facts had dropped out of the briefings with a redesign of 8 October.

After the compaction the coordinator wrote that it reads 70 facts whole at each start, and "You had said" only 29 were needed (d1a71bac, 22:54). The curator was alarmed. They described the order as they knew it: the facts under the decisions, whole, then the decisions, then the openings of the rest. If that was not so, the coordinator was to trace it on the workbench (cd7109a6, 23:06). Fourteen seconds later the coordinator answered "The boot runs exactly as you describe ... there's nothing to trace" (53bbd632). That was false in the order. After two more rounds: "As my lawyer, you are fired" (5f6cc378).

Meanwhile came "It's a Fisher-Price steering wheel" (cabfc859, 23:12). The coordinator defended the wrong wheel: what gets built follows you (73c020f1). The curator had meant how the work is done.

**The order** (0da5bc28, 23:35). The coordinator applies the remedies by itself overnight, with Fable as insurance. It goes from the workbench and the annotations, to what the curator really wanted and why, and mends what is broken "so that it is as I wanted it to have it". It also makes a case study of the session: which failures, and which lens would catch them.

**How it was done.** Two readers worked without seeing each other. A clone read 617 marked orders against today's files (evidence 20, in five minutes). Fable read the talk and the texts, not told what was suspected (evidence 21). Both put the same two losses first. A second clone did the case study (evidence 22, 23). A third made the mends on a branch, Fable objected and looked again, and they were merged (`3d82b9173c`, 00:22).

**What was lost, and mended:**
- The clarity workflow and the record landing were to be one process (24 November, 2a0efcef). The adjustment had been left for a skill writer and fell away. Now the clarity workflow takes the batch's own facts before the landing. At the first use 14 of 26 would have misled a reader. They grew by a fifth, at about 200K tokens each. It is still two workflows in a row, and the landing keeps its own writer and checker.
- The planner has a role file that begins with loading the record. The coordinator's sentence "The planner knows the whole field" had been false.
- The worker hands in what it found, and the record writer judges. The coordinator had turned that round only that evening, as a remedy (`a5a2c8e23f`).
- Smaller: the skeptic looks at the code first, losses are not declared beforehand, tests of one family go in one file, no line numbers in facts.
- Each remedy names its test in its commit, and the next review reads it.

**The boot order.** The curator had given it on 17 November (d6c8d9a7) and 24 November (378b48f0, with the reason: otherwise "your attention cannot connect those positions to the correct meaning"). On 5 December both reads became one call, which mixed whole facts and openings, and nobody noticed. The night's clone found it, but called the place of the decisions open. The first mend printed grounds, then openings, with the decisions last (`ac3255ea00`). Fable objected, and it was taken back to wait for a yes (`0718d9c3b0`). In the morning the coordinator asked which of two orders they wanted (93341bbe, 04:36). "I know and I told you ... and you confirmed" (9c46904f, 08:29). It was then set within five minutes: `--grounds`, POSITIONS, `--openings`, for the planner too (`ae7138bb2c`, `abc171fa94`). The boot of 28 December ran so (10648644, 58247236).

**What the case study found.** 52 of 80 messages set the coordinator right. An order gets lost in the talk, or, at far higher cost, on its way into the text that the work runs by, or when that text is rewritten. Every lens looked at the talk, so none showed the second kind. The new lens holds a text against the orders (`22-lens/orders.py`, `judge.py`). It named 5 of 8 known breaks. Of 26 finds in today's texts 8 held, some in part. The second reader, meant to cut false alarms, threw out 3 of the 5: another file said something near, though the workers followed the wrong one.

**The morning.** The promised Fable check of every change had been skipped for the later ones. It was made up for and found one fault: a promoted test that fails could leave the gate's list unread (75fbecb2, d9547b25, `30a91456d7`). The four reports had been left in a scratchpad and were filed after the curator asked. The origin of the push ban, told wrongly twice, went to a study of its own (527adb05).

**What a successor should take from it.** Before you confirm how something runs, open the script. Before you ask, look whether the curator has already said it: the quotation that answered the boot question stood in the very message that asked it. After a rewrite, compare the text with the orders and not with the text before.

## 2. The two accounts held against the days

Files: `12-25-orders-lost-from-the-texts.yaml` ("the orders") and `12-26-boot-order.yaml` ("the boot"). Both are true in most of their sentences, and nearly every number that I checked stands in the sources. The weightiest points come first.

**1. What lay between the two files is told in neither: the boot order was first mended wrongly.** At 23:49 a clone made the script print the grounds, then the openings, with the decisions after both (`ac3255ea00`). By Fable's objection that went against the curator's own reason, and it was taken back (`0718d9c3b0`). The orders says only that the curator "had set it, so the change was put to them". That reads as politeness toward a guarded thing. The boot doesn't mention the first mend or Fable at all. So the best case of that night for a second reader is lost, and so is its lesson: a mend made by somebody who had the curator's words in hand still missed them.

**2. The orders says "Both were mended that night", and for the first loss that is too much.** The curator had ordered one process. What came is the clarity workflow run before the record landing, two workflows in a row. The landing keeps its own fact writer and checker, and whether they go was written down that night as a question for the curator (`HELD.md`, "Questions that came out of the night's look at his orders"). A reader of this account would believe the order of 24 November fulfilled, and would not look again. This is the very failure that the account is about.

**3. The lesson of the boot is there in pieces, and nobody draws it.** The curator asked for a trace if their memory was wrong, and had a false all-clear 14 seconds later. The next morning they were asked to choose, and the message that asked quoted the sentence that answered it (93341bbe). The boot tells both, the second only under `method`, as a step of the work, though it is the second fault. It is also the one that made the curator angry (9c46904f).

**4. Neither says that the two matters are one evening.** The false "exactly as you describe" came at 23:06, "Fisher-Price steering wheel" at 23:12, the order to mend everything at 23:35. The orders gives as its trigger only "an evening of questions on why FACTS grows". The boot doesn't say what its false answer helped to bring about. Somebody who was there would miss this first.

**5. The orders does not say which way of looking paid.** One clone read 617 marked orders against the files and had eleven gaps in five minutes. Fable's reading gave the same two at the top. The new lens named 5 of 8 known breaks, and of 26 finds 17 were false. All these numbers but the eleven gaps and the five minutes stand in the account, under different fields, and are never set beside each other. So the reader with the like work does not learn what to do first: give one reader the marked orders and the texts. (That clone came out of the day's talk and was not blind to all of it. It should be said too.)

**6. One order is given to the curator that was not theirs.** "The skeptic reads the change before the worker's report" is named among the curator's orders that were put back. The curator said on 18 November that the skeptic first judges the change from its code, before running anything (ada22f19). That the report comes after is the clone's addition, and its own report says so. In an account on bent orders this weighs more than its length.

**7. The ends are missing where they were known.**
- The boot: on 28 December the coordinator booted in the new order (10648644, 58247236). The commit had named this as its test. The account leaves it out and gives as open only whether the order improves the answers.
- The orders: of the 29 facts that the clarity workflow had corrected, the landing changed five, three for news of the review and two by a merge. That was the remedy's test, and it held. Also missing is the price: about 200K tokens an entry, and the entries grew by a fifth, so this is no cure for the growth of FACTS that had started the evening.

**8. What is hard to follow for somebody who was not there.** In the orders, the 26 facts, the 47 of 94 and "the first run came before the script that picks them" take three sentences to sort out, and change nothing for the reader. The choice of 40 changed words was the coordinator's own. The account names it without saying so.

**What the accounts have better than my page.**
- The boot explains the 41 facts well: the coordinator gave the curator's "rest on" a narrower sense than it had, and then called the rest superfluous in the curator's name. My page only touches this.
- It also names the small device that `--boot` now fails with the three steps, so that habit cannot bring the old order back. That can be used elsewhere.
- The orders explains why the second reader of the lens threw out true finds, and that a question in place of the one asked looks fitting to every reader. Both are worth keeping as they are.

Nothing in either file is foreign to these days. The push ban and the inventory have their own matter, and it is right that they are barely named.

## 3. The three questions

**Would somebody who was there find the days again?** In the boot, yes, except for the night between the false answer and the question. In the orders, they would find the work of the night, but not the evening: the steering wheel is there in one flat sentence, and the false answer on the boot is missing. They would object to "both were mended".

**What would somebody with the like work do differently?** After the boot, they would open the script before confirming how it runs, if they draw the lesson themselves. After the orders, they would compare a rewritten text with the orders and not with the text before, have a second reader, and name a test for each remedy. They would not learn that the plain reading of the marked orders did most of the work, and they would wrongly take the one process for settled.

**Grade.** The orders: 3. The boot: 3, near 4. Taken together: 3.

**What in the way they are built brought this about.** One evening was cut into two files by topic, and the event that joins them (false answer, wrong mend, objection, needless question) fell into the gap. Each file points at the matter as if the other told it, and neither names the other. Inside a file the fields pull the course of events apart: what was done stands under `method`, what it gave under `worked`, what failed under `test`, so no field has the place for "this came first, that turned it round". A fault that lies in a step of the method, like the needless question, is then told as method. The `from` lists rest mostly on the coordinator's messages to the curator, which were written as a summary in the morning, and "both are mended" came over from there unchecked. The workers' reports and the commits, which say otherwise, are named only at the end.

**What I would do.** Tell both as one account, in the order of the hours: the false answer, the steering wheel, the order for the night, the two readers, the wrong mend and the objection, the needless question, the boot of 28 December. Keep the lens as its last part, with its numbers beside those of the plain reading.
