<!-- How the project handles FACTS, where a fact gets lost, and what should plug each hole before the next batch: the final report out of the arc, the report from the reports, two readers and a check of the claims. 1 January 2027. Proposals; no instruction was changed. -->

# FACTS: how we handle them, and where we plug the holes

An order of the curator's gets lost most easily when somebody rewrites an instruction, and the next such rewriting comes before the next batch, so the first plug belongs there. What a script or a fixed step does has held, so three of the remedies below are small checks in scripts that already run. Nobody has shown yet that facts make the work better, so the next batch has to count what its facts do.

FACTS is the file of what we know about Fortress and its tree. A batch is a set of changes built side by side, and each change is a rung. All dates are of 2026. "K" is a thousand characters. The names in square brackets stand under "Sources".

## 1. How a fact travels today, and where it leaks

**From the work to the file.** A worker hands in what it found, and the writer of the batch's record judges it.

- *Lost: the question whether anybody needs the fact.* From September to 25 December each rung was asked for a fact. Of 288 pieces of work none handed in nothing [97044892-6ca5]. Since then a worker may write "none". No batch has run by this from its start [check 4].

**In the file.**

- *Lost: the truth of single sentences.* In December, 11 of 16 facts and then 14 of 26 held a misleading sentence, by one reader's judgement each time [check 6]. In September a false fact had a batch started anew [arc: clean-ups-by-what-is-old].
- *Lost: the place in the code.* Line numbers were cut out, and came back in three weeks, from 2 entries to 108. Today 54 have one [my count].
- *Missing: an end.* Until 25 December nobody asked, when a gap was closed, whether its fact was still needed [c60274bf-42c7].

**From the file to the worker.** A planner lists numbers of facts for each rung, and a script prints them as the worker's first reading.

- *Lost: the facts on the list.* Before 8 October a rung got 8.5 facts on average, and 1.5 after it. The curator learned it on 25 December [report, section 2].
- *Lost: what was read.* In three batches of September, 5 of 17 oversights concerned something on the worker's own list. The skeptic, who attacks each change, caught four of them [process-review-6b-7-7R].

**From the file to the coordinator.**

- *Lost: what nobody thinks of looking up.* The curator had to correct such things 19 times in 398 messages. With FACTS and the decisions read whole it was 2 times in 202 [check 7].

**Around all of this: the instructions.**

- *Lost: orders, when a text is rewritten.* On 27 September a rewriting dropped eleven rules, which came back within hours [phases.md, round 4]. On 8 October one commit dropped the facts from the planner's list and the length limit for a new fact [e020159857]. On 5 November the sentence went that said when to run the clarity workflow, which holds a fact against its sources [f898915bce].
- *One loss is smaller than the arc and reader 2 say.* On 2 November the order to consolidate FACTS before each batch went out. But on 28 October the curator had said what it was meant for: the facts that the last batch had added [c2511074-b44d].
- *Lost: the look at what a remedy did.* The missing facts stayed unseen for eleven weeks [arc: facts-by-name-in-the-briefing].

## 2. What plugs each hole

First comes what the next batch would lose the most without. All are proposals, and mine where nobody else is named.

### First: hold the rewritten instructions against the orders

- **Tried:** On 25 December two readers, apart from each other, held the texts against the curator's marked orders, and put the same two losses first. A program for this was right in 8 of 26 finds [arc: a-rewriting-held-against-the-orders].
- **Today:** `skill-rewrite.md`, "Writing a part or a skill anew", says what was learned, since 31 December [4652d9800e]. It is a rule in a text. The program has no moment to run [HELD, 26 December], and it writes into the scratch folder of an old session [22-lens/orders.py].
- **Proposal:** Before the new texts land, a fresh worker runs the program on them and checks each find. Beside it, `workflow-scenarios.js`, which every launch runs, gets a short list of passages that must stand, each with the message that ordered it. If a passage is gone, the launch stops. Whoever rewords one on purpose changes the list in the same commit. For facts there are five: the planner reads the record first; it lists facts; a worker may write "none"; the writer asks who needs the fact; the clarity workflow runs before the record landing.
- **The writer also gets what must not come back:** a length limit for facts, a consolidation of the whole file before each batch, and a cut because a skill says the same [20-what-he-ordered, last part; 41d5414f-5012].
- **Sign:** the breaks found before the commit, and those found only later. Look after the rewriting and at the next batch's review.

### Second: no rung without facts, unless the planner says why

- **Tried:** The list itself works: 230 of 235 facts given were printed [check 3]. The instruction to the planner failed.
- **Today:** `planner.md` says what was learned, and no planner has worked by it. The script refuses an empty list, and accepts one without a fact [climb-batch-workflow.js, "The manifest, checked at load"]. In batch 46 nine rungs had 15 facts, and one of them had none [my count].
- **Proposal:** There the script also refuses a rung without a fact, unless a field gives the reason in one line. In the manual, "Preparing a batch record", the sentence on the skeptic's list names decisions and rows. It should name facts too, since the skeptic catches what the worker passes over.
- **Sign:** facts for each rung, and how many are named later. Look at the launch and at the review. Don't expect much for the workers: of 40 faults a missing fact would have prevented one, at most two [check 8].

### Third: notice when the code moves away from a fact

- **Tried:** A text asks for the method's name in place of the line number [`batch-roles/record.md`, step 7]. But nobody notices a renamed method [check 18].
- **Why now:** The finished probes, from which the next batch is planned, rename much. By a small script I compared `main` with the branch that joins three of them. 30 facts name something that is gone there. The probes hand over a correction for 24, and none for six: F-147, F-406, F-563, F-584, F-646 and F-667 [evidence/names-gone.py].
- **Proposal:** The script becomes a tool, and step 7 runs it. `record.py check` fails if a new or changed entry holds a line number. A report of 23 December proposed this second part [report, section 5].
- **Sign:** both counts are zero after the landing.

### Fourth: count what comes in, what grows and what leaves

- **Tried:** In batch 46 the writer refused one of 15 drafts, as in the batch before. Most drafts were older than the question [batch-46-review, section 8].
- **Today:** `rung.md` and `record.md` say what was learned. But the writer returns fields for rows and none for facts [climb-batch-workflow.js, RECORD_SCHEMA].
- **Why refusals alone will mislead:** The probes hand over three new facts and touch 75 standing ones [my count]. In December standing facts also grew, by 127K beside 417K of new ones [reader 2].
- **Proposal:** A required field says of each hand-over whether it entered, joined another entry or was refused, and which entries left. It also says what a worker would see without the fact: a test's message, a comment, or nothing. The review of batch 46 proposed that question, and would let in only "nothing". That is undecided, so the field only records it.
- **Sign:** new, longer and removed text, each as a sum. Look at the landing.

### Fifth: name the price of the clarity workflow before the go

- **Tried:** It finds misleading sentences, and makes the texts a fifth longer [check 6]. Keep it.
- **Today:** `batch.md`, "The landing", step 4, tells the curator the estimate only when the workflow starts.
- **Proposal:** The estimate stands in the message that asks for the go. At 203K tokens an entry, all 78 would cost some 16M, and the script that picks them will take fewer. Batch 46's whole run wrote 12M [PLAN, "The way to the next batch"].
- **Sign:** the estimate beside the real cost.

### Sixth: give each look its moment

- **Today:** Since the night of 25 December a commit that changes our way of working names its test [0bbfb4d5ef]. Some 20 such lines now wait for the next batch, its planning or its landing [my count], and `batch.md` gives them all to one reviewer.
- **Proposal:** A script sorts them by moment. Whoever reviews the plan takes those on planning.
- **Sign:** each line has an answer in the review.

### For the curator to settle

- Which start is the coordinator's rule? `SKILL.md`, "The boot", orders the long one, and lets the curator name another. On 29 December they asked for first sentences only [a9765526-469f]. Nobody has checked what that misses [check 13].
- Who decides that a fact has ended? Until they answer, the record's writer does [97044892-6ca5].

### What can go

- The printed list of long entries. 508 of 529 are on it, and nobody acts on it [check 12].
- The pointer to F-415 in the manual. That fact is gone [check 10].
- The record landing's own writer and checker of facts, but only at the curator's yes. The question is open [HELD, 25 December, 23:42].
- The fixed order of eight parts in a fact. No result of it is known [check, "What is in force"].

## 3. How the two ways compare

**What only the workbench's way saw.** It has the words behind a fault: the curator read "earns" as a condition, and the workers as a duty. It has what the curator was not told, and the figure that was taken back. The reports still say that eleven workers had never opened the facts, though the coordinator had at once corrected that to four [c11448d5-e9a6]. A report does not hear of its correction.

**What only the reports showed.** They have careful counts, with the limits of each. They also warned against the length limit, which the first arc listed as a remedy that works [check 2].

**What neither saw.** The curator's word of 28 October, and what the probes will bring, since both look back.

**Which one for which question.**

- How much, how often, at what price: the reports, with a look at the source.
- Why a remedy came, how it was lost, what the curator wants: the workbench, with a look at the message.
- May we do this again: both. Here the readers differ. Reader 1 finds the arc enough for why something was refused. Reader 2 wants neither alone, since the first arc lacked the refused cut of November and the report told it in the wrong order. I follow reader 2.
- On a subject that nobody has studied, the reports give far less. More than half of the sources of the one on FACTS were written on 25 December or later [reader 2].

**What it cost, in tokens written.** The arc took 0.61M with its mending, the report 0.68M, the readers 0.64M and the check 0.26M. The arc also rests on the episodes, 91M once for all subjects.

**What the workbench lacked.** It held most of what the first arc left out, and the writer had passed it over [reader 1]. Worth building, in this order, all proposed by the arc's writer [what-the-workbench-lacked]:

1. A command that lists the episodes found for a subject and not cited in its arc.
2. A field that says which file holds a remedy today.
3. A count of a pattern in a file over time, with new, longer and removed entries apart.

**What the next arc should do in another way.**

- Search the curator's later word also for each order that seems lost, and not only for each remedy that works.
- Take figures from the reports, and name their limits.
- Keep the check claim by claim. It cost little, and found four claims that would have misled somebody.
- Use one reader in place of two. Both found the same four main gaps.
- Leave out the full second report. This is my judgement from one subject.
- End with what lies ahead: what the next batch will do to this text.

## What I am least sure of

- Whether more facts on the lists change the work at all.
- Whether a list of passages catches a loss that nobody foresaw, since it guards only what is on it.
- My counts of the probes' hand-overs, taken on 1 January 2027 from branches that still change.

## Sources

- **arc: NAME** is a step or a point of `explorations/coordinator/process-engineering/workbench/arcs/facts/arc.yaml`.
- **report**, **reader 1**, **reader 2**, **check N** and **what-the-workbench-lacked** lie beside it, in `reports/control.md` and in `evidence/`. N is the number of the claim in `ends.md`.
- **A code such as c60274bf-42c7** is a message: `python3 .claude/skills/coordinator/scripts/workbench.py CODE`. One such as e020159857 is a commit.
- **20-what-he-ordered** and **22-lens** lie in `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/`, and **phases.md** in `kaizen-timeline-2026-12-31/evidence/` beside that walkthrough's folder.
- **HELD**, **PLAN** and **climb-batch-workflow.js** lie in `explorations/coordinator/`. The manual is `climb-batch-workflow.md` there, and the roles' files are in `batch-roles/`. **batch-46-review** and **process-review-6b-7-7R** are in `explorations/reviews/`.
- **my count** is of 1 January 2027. Line numbers: entries of FACTS that cite a file with a line, at the commits of 5, 25 and 31 December. Batch 46: the keys that begin with `F-` in the script's lists. The probes: the numbers in the sections on facts of four `record.md` files, those of `takes`, `members` and `dispatch` on `origin/probe/together-2` (`097a478fa5`) and that of `origin/probe/test-tracks` (`b359e15ccb`). The open tests: `git log --grep '^Remedy-test:'` since 26 December, 00:20 UTC.
- **evidence/names-gone.py** lies beside this report. Its docstring has the call.
