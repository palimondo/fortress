<!-- How the project handles FACTS, where a fact gets lost, and what should plug each hole before the next batch: out of the arc and the control sample. Proposals of 1 January 2027. -->

# FACTS: how we handle them, and where we plug the holes

Orders of the curator's get lost when an instruction is rewritten, and the next rewriting comes before the next batch, so the first plug belongs there. What a fixed step or a script does has held, and what a text only asks for mostly has not. Nobody has shown yet that facts make the work better, so the next batch has to count what its facts do.

FACTS is the file of what we know about Fortress and its tree. A batch is a set of changes built side by side, and each change is a rung. All dates are of 2026. What stands in square brackets is explained under "Sources".

## 1. How a fact travels today, and where it leaks

**From the work to the file.** Until 25 December each rung was asked for a fact, and nobody asked whether it was needed. Of 288 pieces of work none handed in nothing [97044892-6ca5]. Now a worker may write "none", and the writer of the batch's record judges each fact. No batch has worked by this from its start [check 4].

**In the file.**

- Sentences mislead. In December 11 of 16 facts and then 14 of 26 held such a sentence, by one reader's judgement each time [check 6]. In September a false fact had a batch started anew [arc: clean-ups-by-what-is-old].
- Line numbers go out of date. They were cut out, and three weeks later 108 entries had them again. Today 54 do [my count].
- Facts hardly left. Until 25 December nobody asked, when a gap was closed, whether its fact was still needed [c60274bf-42c7].

**From the file to the worker.** A planner lists facts by number for each rung, and a script prints them as the worker's first reading.

- On 8 October the planner's instruction was rewritten without the facts. A rung had got 8.5 on average, and then got 1.5. The curator learned it on 25 December [report, section 2].
- What is on the list is read, and not always used. In September 5 of 17 oversights concerned something on the worker's own list. The skeptic, who attacks each change, caught four of them [process-review-6b-7-7R].

**From the file to the coordinator.** A search finds only what somebody thinks of. In 398 messages the curator had to correct 19 times what a look would have shown. With FACTS and the decisions read whole it was 2 times in 202 [check 7].

**Around all of this, orders get lost when an instruction is rewritten.** Two counts find 13 and 20 such losses since August, of all kinds [lost-orders.md]. Beside the planner's list, three concern facts:

- On 8 October the limit of length for a new fact went too [e020159857].
- On 2 November the record landing took the place of the order to consolidate what the last batch had added. It was not built for that, and until 25 December no step did it [c2511074-b44d, 3f9b2a73-f8b6, 2c91720c6b].
- On 5 November the sentence went that said when to run the clarity workflow, which holds a fact against its sources. The curator had approved that page whole [f898915bce].

## 2. What plugs each hole

First comes what the next batch would lose the most without. If not all can be done, take the first two: what they guard against comes with this batch. Where nobody is named, the proposal is mine.

### First: hold a rewritten instruction against the orders

- **Tried:** On 25 December a reader with the curator's marked orders in hand found eleven gaps in five minutes [12-25-orders-lost-from-the-texts]. A program found only two of eight known losses in the end [22-where-his-word-gets-lost]. A reminder hardly helps: one came 116 times in six days, and the coordinator looked six times [lost-orders.md, first answer, point 8].
- **Today:** `skill-rewrite.md`, "Writing a part or a skill anew", says what was learned [4652d9800e], but somebody has to remember it.
- **Proposal:** `skill-writer.sh`, the script that starts a skill's writer, then starts a fresh reader too. The reader holds the new text against the marked orders and the old text. Would somebody who works by it do what was ordered? Only then does it land. The roles' files and the manual go the same way. A page for the curator's approval names what it leaves out.
- **What has to survive for facts:** The planner reads the record first, and lists facts for each rung. A worker may write "none". The record's writer asks who needs the fact. The clarity workflow runs before the record landing.
- **What must not come back:** a limit of length, and a cut because a skill says the same [41d5414f-5012]. The skill is written from the facts, and never the other way. Only a rule of work leaves FACTS for a skill [997a929c-7d80, 0466d550-9bcc].
- **Sign:** the next batch's review finds no lost order.

### Second: notice when the code moves away from a fact

- **Tried:** Step 7 of `batch-roles/record.md` puts the method's name in place of a line number. But nobody notices a renamed method [check 18].
- **Why now:** The next batch is planned from probes, and these rename much. On the branch that joins three of them, 30 facts name something that is gone. The probes correct 24, and not F-147, F-406, F-563, F-584, F-646 and F-667 [names-gone.py].
- **Proposal:** Step 7 runs the small script that showed this. `record.py check` fails if a new or changed entry holds a line number, as a report of 23 December proposed [report, section 5].
- **Sign:** both counts are zero after the landing. But the script doesn't see a method that keeps its name and does something else.

### Third: no rung without facts, unless the planner says why

- **Why:** The curator wants the facts at hand when a batch is planned [566e1f6e-2cfd]. The gain for workers looks small: of 40 faults, a missing fact would have prevented one or two [check 8].
- **Today:** `planner.md` says what was learned, and no planner has worked by it. The batch script accepts a list without a fact [climb-batch-workflow.js, "The manifest, checked at load"]. In batch 46 nine rungs had 15 facts, and one had none [my count].
- **Proposal:** The batch script refuses a rung without a fact, unless a field gives the reason. In the manual, "Preparing a batch record", the sentence on the skeptic's list names facts too.
- **Sign:** at the launch, the facts for each rung; at the review, how many of them the work named.

### Fourth: count what comes in, what grows and what leaves

- **Tried:** In batch 46 the record's writer refused one of 15 drafts, but most were older than the question [batch-46-review, section 8].
- **Today:** The roles' files put the question, but the writer returns no field on facts [climb-batch-workflow.js, RECORD_SCHEMA].
- **Proposal:** A required field says what entered, what was refused, what left, and by how much old facts grew. Refusals alone would mislead, since the probes bring three new facts and change 75 old ones [my count]. The review of batch 46 would let in only what no test and no comment tells a worker. That is undecided, so the field only notes it.
- **Sign:** these numbers, at the landing.

### Two smaller ones

- **Name the price of the clarity workflow before the go.** It finds misleading sentences, so keep it [check 6]. But `batch.md`, "The landing", step 4, names the estimate only when it starts. At 203K tokens a fact, all 78 would cost some 16M, and the whole run of batch 46 wrote 12M [PLAN]. The script that picks them will take fewer. Afterwards, compare the estimate with the cost.
- **Give each look its moment.** A commit that changes how we work names what will show whether it helped [0bbfb4d5ef]. Some 20 such lines wait for one reviewer after the next batch [my count]. Whoever reviews the plan should take those on planning. In the end each has an answer.

### For the curator to settle

- Which start is the coordinator's rule? The long one takes some 350K tokens, and the short one of 29 December 242K [HELD, 31 December]. Nobody has checked what the short one misses [check 13].
- When does a full pass over all facts run? On 24 November the curator wanted the clarity workflow and the landing as one process, and asked whether it needs a second mode for everything [2a0efcef-38d4, f70c9cb7-9325]. Today these are two workflows, and no text gives a full pass its moment.
- Who decides that a fact has ended? For now it is the record's writer [97044892-6ca5].

### What can go

- The printed list of long entries. 508 of 529 are on it, and nobody acts on it [check 12].
- The manual's pointer to F-415, a fact that is gone [check 10].
- The fixed order of eight parts in a fact, since no result of it is known [check, "What is in force"].
- Not yet the landing's own writer and checker of facts. One process would make them needless, but on 25 December the curator let nothing be taken out of the landing yet [7e81fced-b705].

## 3. How the two ways compare

One way made the arc, a file of steps and lessons that can be asked, out of the talk. The other, the control sample, wrote a report out of the reports on file.

**What only the talk showed.** It has the words behind a fault. Each rung was asked for the fact that it "earns": the curator read a condition, and the workers a duty. It also has what was taken back. Reports still say that eleven workers had never opened the facts, and the coordinator had corrected that to four at once [c11448d5-e9a6].

**What only the reports showed.** They have careful counts, with the limits of each. They also warned against the limit of length, which the first arc listed as a remedy that works [check 2].

**What neither showed.** Both missed what the curator said on 28 October about the order to consolidate, and what the probes will bring.

**Which way for which question.**

- How much, how often, at what price: the reports.
- Why a remedy came, how it was lost, what the curator wants: the talk.
- Whether a remedy may be tried again: both. Reader 1 finds the arc enough for why something was refused. Reader 2 wants neither alone, and I agree, since the first arc lacked the refused cut of November.
- On a subject that nobody has studied, the reports give far less [reader 2].

**What it cost, in tokens written.** The arc took 0.61M with its mending, the report 0.68M, the first two readers 0.64M and the check 0.26M. The arc also rests on the episodes, 91M once for all subjects.

**What the workbench lacked.** It held most of what the first arc left out, and the writer had passed it over [reader 1]. Worth building are three things that its writer proposed: a list of the episodes that an arc leaves out, a field for the file that holds a remedy today, and a count of a pattern in a file over time [what-the-workbench-lacked].

**What the next arc should do in another way.**

- Search the curator's later word on each order that seems lost.
- Take figures from the reports, and leave out the full second report. I judge this from one subject.
- Keep the check claim by claim. Four claims would have misled somebody.
- Use one reader, since both found the same four main gaps. Let that reader look again at the end. Here it found mistakes of mine.
- End with what the next batch will do to the text.

## What I am least sure of

- Whether more facts on the lists change the work at all.
- Whether a reader finds the lost orders again, since this was done once.
- My counts on the probes' branches, which still change.

## Sources

- **arc: NAME** is a step or a point of `explorations/coordinator/process-engineering/workbench/arcs/facts/arc.yaml`.
- **report**, **reader 1**, **reader 2**, **check N** and **what-the-workbench-lacked** lie beside it, in `reports/control.md` and in `evidence/`. N is the number of the claim in `ends.md`.
- **A code such as c60274bf-42c7** is a message: `python3 .claude/skills/coordinator/scripts/workbench.py CODE`. One such as e020159857 is a commit.
- **12-25-orders-lost-from-the-texts** is an episode, in `explorations/coordinator/process-engineering/workbench/accounts/episodes/`.
- **22-where-his-word-gets-lost** lies in `explorations/coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/`, and **lost-orders.md** in `explorations/coordinator/process-engineering/kaizen-timeline-2026-12-31/evidence/`.
- **HELD**, **PLAN** ("The way to the next batch") and **climb-batch-workflow.js** lie in `explorations/coordinator/`. The manual is `climb-batch-workflow.md` there, and the roles' files are in `batch-roles/`. `skill-writer.sh` and `record.py` are in `tools/` there. `skill-rewrite.md` and `batch.md` are parts of the coordinator skill. **batch-46-review** and **process-review-6b-7-7R** are in `explorations/reviews/`.
- **my count** is of 1 January 2027. Line numbers: entries of FACTS that cite a file with a line, at the commits of 5, 25 and 31 December. Batch 46: the keys that begin with `F-` in the script's lists. The probes: the numbers in the sections on facts of four `record.md` files, those of `takes`, `members` and `dispatch` on `origin/probe/together-2` (`097a478fa5`) and that of `origin/probe/test-tracks` (`b359e15ccb`). The open tests: `git log --grep '^Remedy-test:'` since 26 December, 00:20 UTC.
- **names-gone.py** is not in the repository yet. It lies in `/home/user/fortress/tmp/arcs/facts/final/evidence/`, on this machine alone, and has to be committed if the second proposal is taken up. Its docstring has the call.
