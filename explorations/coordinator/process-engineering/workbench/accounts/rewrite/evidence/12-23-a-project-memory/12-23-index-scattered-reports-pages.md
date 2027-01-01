# INDEX and the reports that lie scattered, 23 December 2026: the days, then the account

## The days, before the account was opened

**What brought it up.** In the night to 23 December seven workers gathered material for a study of the batch workflow. The coordinator had told each of them to add a line to INDEX, the list of notes that a worker searches first. At 04:18 the curator saw it (c8373f02-533a): probes gather evidence, evidence folders are exempt from the line, and it "should have been consolidated into one report". He ordered three things: give this study one entry in the end by `git mv`; let a worker look for more such cases in INDEX; "First analysis, then you judge and let it consolidate where needed". He asked for the goal to be reflected back, and for a wait.

**The goal.** The coordinator's wording (9a0bd5ba-80ce): "fewer lines, each one a real answer, so that nobody has to dig up again what we already worked out. A shorter index alone isn't the point." Nothing is deleted, and folders whose reports answer different questions keep their lines. At 04:33 the curator said "That's it" and widened the task (f565c7a1-a692): how did the scattering come about? Did workers not follow instructions, or did briefs of a "micro-managing coordinator" override what the skills teach, and if so, did the coordinator not know the procedure? That was to have its own folder and report. At 04:39 he added (7dd4b392-7836): show the growth over time, and trace a spike to its cause, with the model, the skills and the briefs as candidates that can hide each other.

**What the coordinator said at once** (a9b8a980-a84b): in this morning's case it was the brief, and it had the rule in front of it. The workers' skill did not hold the rule, and the check at its start asked for a line for every note.

**The clean-up, 04:40 to 05:29 UTC.** The workflow study got one report and one line (34959afd-de68). A worker grouped all 928 lines (`evidence/groups.md`), the coordinator judged the groups (`evidence/judgement.md`), and two workers carried it out. INDEX went from 928 lines to 735:
- 118 lines were reworded, so that they say what the note answers and what it found. Nine of them had sent a searcher to a wrong answer.
- Inputs of post-mortems, numerals, arrays, class names and old lists of open items went into evidence folders, about 190 files. 27 lines were struck without a move.
- One missing report was written: how FACTS and POSITIONS had been consolidated.
- 46 reviews of batch plans were left alone: about 126 texts name them, for the smallest gain.

**The find that helped most was no move** (f9e4150b-24d8). A search in INDEX printed the ten oldest matches. For "numeral" the newest answer was 48th of 50, so no search showed it. One line of the tool was changed (`cb054317f1`).

**The cause** (`index-consolidation-2026-12-23/REPORT.md`, finished 07:02, on main 09:53). There was no lasting spike: about nine lines on a working day, as the work grew. 242 lines stood for notes that only feed another report. 226 go back to the coordinator, 12 to workers. Workers did what the brief said, also where their skill said otherwise. The coordinator knew the rule: 59 of its 63 such lines since 16 November came after it had read it. The rule had no command, no moment and no doer, while the check at the start printed a list to work off, and "the list won". No model could be shown as the cause.

**What keeps the coordinator to a rule** (the same report, section 3, over all post-mortems): tools, hooks and scripts that do or refuse a step held in 5 cases of 5, but only for exactly what they name. A numbered step at the start gets a text read, not followed. A ban on exact words halved them. A reminder at each write did little. General sentences did nothing that could be counted. Taking out the text that teaches the fault worked each time. Steps without the curator's go had only sentences against them. That same morning brought one more: batch 43 was launched on an answer about the number of workers (15735804-0b65, 1b393451-54e0).

**What was changed.** Five small changes, all in place on the 23rd: `check-index.sh` names each study with three new notes or more and says that one line for the result will do (`d2bb4e010b`, 13:50), and four sentences in the skills (`71d04f3496`, `d3a0174acf`, 10:04). Among them: the brief of a feeding report names a file in `evidence/` and asks for no line; the worker that writes the joining report moves the files. At 13:57 scripts that the moves had broken were mended (`04955b9111`); one had found nothing in its old folder and said nothing. The test was set for 30 December.

**The second round.** At 19:07 the curator asked for a copy to close out the reports whose results lay spread (15e7bd2a-6509). By 19:13 19 files opened with where they stand, and three were corrected because the evidence showed them wrong, one of them for resting on a rule that the curator had declined (eda7431b-7868). Four waited for their workers and were closed by 21:46. At 22:39 he asked whether all was done and how many entries INDEX had (2362562c-f411). Answer: yes, 738, from 928 (9a1acef0-727b).

**What stayed thin.** The curator was told in the chat that the report "answers your question of cause, with counts" (b7acb9b7-f68c). I found no message that tells him the answer, and none in which he speaks of it.

## The accounts, held against the days

Two files tell these days. The first, `12-23-index-scattered-reports.yaml`, tells the clean-up and its cause. The second, `12-23-guards-against-repeated-faults.yaml`, tells which guards stop a fault. I call them the index account and the guards account. I checked their numbers against the closing report, the briefs, the commits and the messages. Nearly all hold.

### What falls short, the weightiest first

1. **The guards account's title says more than the evidence.** It reads: "the five with a tool, hook or script against them stopped, and the nine with sentences came back". But the first of the nine, the coordinator's own words taken for the curator's, had a hook against it since 10 November, and a tool on demand. It came back all the same: on 22 December P-208 was written so, and the curator found it. What held was a tool or hook that does the step or refuses it. A hook that only reminds did not. The body says this, but a reader who sees only the title will build a reminding hook and expect it to hold. The title should carry that difference.

2. **The fault of that very morning is told in neither account.** At 04:54 the coordinator launched climb batch 43 on the curator's answer about the number of workers. The curator: "How can it be misconstrued as that?!" (15735804-0b65). The coordinator: "The rule was in front of me" (1b393451-54e0). The closing report lists it under "steps without his go", a fault that had only sentences against it. It happened while the index study ran, and it shows the result better than any count. The guards account names the kind of fault only, in a list of nine without a case or a date. I did not look whether another account tells the launch. If one does, a pointer and one sentence are enough here.

3. **The nine faults that came back stand as a bare list.** For a reader who was not there, "a test or measurement that could catch nothing" says little. The five that stopped have a case or a number each. The nine have none, and they are the ones that the reader will meet. One case each for the two or three costliest would do. Nor does the account say what to do with the result: no sentence tells a reader which guard to choose first. The order follows from the report: take out the text that teaches the fault, or build a tool that does or refuses the step; else put an exact sentence into the text that is open at that moment.

4. **The index account loses the lesson of the moved files.** It says that three scripts "named old paths and were repaired". By the commit `04955b9111`, one of them, `pointers.py`, had searched a folder that was gone "and found nothing there without a word". Whoever moves 190 files again needs just this: a script with an old path may not fail, it may report nothing. The account should say so, and that the check for it came eight hours after the moves, as a task of its own.

5. **The index account does not say that one change had been held back.** The closing report wanted the new wording of the boot's step to wait for the curator's yes, since the curator had refused an unasked change of the start on 18 December. It landed at 19:27 with the workflow's skill changes (`9858cd1788`). I found no message that asks for the yes or gives it. The account tells the step as an ordinary part of the repair. Somebody with a like change before them should know that this condition existed.

6. **The result of the test is missing, and a reader months later will want it.** The index account ends with a test set for 30 December. That lies after its days, so it is no mistake. But on 1 January `check-index.sh` names seven studies with three new notes or more, and INDEX has 816 entries. Several of the seven are folders of the process work itself. I did not judge whether their notes answer different questions, and I found no message up to 30 December that reports the test. One sentence with that state would keep a reader from taking the cause for cured.

7. **Small points.** The guards account says "four further studies of faults". The report and the brief name five: the held list's loop, the boot gap, the audit of the held list, the register regression and the process's dead ends. It says of the reviewer's waits that the refusal worked; the coordinator added "but so far only once, on one worker" (b38d6784-bb75), and that limit belongs there. The index account says that a sudden rise did not exist, but not that the curator had asked for a spike to be traced to its cause, with model, skills and briefs as candidates (7dd4b392-7836). Somebody who was there looks for that question. Its sentence "That the number 59 stands here twice is chance" stops the reader; it could go if one of the two numbers were told in other words.

### What stands between the two and is told in none

Besides the launch (point 2), nothing of weight. The cut is sensible: one account for INDEX, one for the guards. The guards account can stand alone, since it says which study it comes from. The index account does not point to it, though its own "not taken" rests on the same finding. A reader who comes for "rule known and not followed" finds both by their kind.

### What the accounts have better than my page

- The index account explains why the rule lost: the check had a command, a moment and a list, and the rule had none. It adds the case of 17 December, 47 seconds from reading the rule to breaking it.
- It gives the method in an order that can be used again: analysis apart from the change, group by question, search first, lines second, moves last. My page only tells what was done.
- It shows with numbers why the search came first: one line of the tool brought the answer for "numeral" from 48th to 3rd, all moves together only to 33rd.
- It says what the changed check cannot reach: 70 of 128 lines.
- It says, as I do, that the curator was never told the answer to the question of cause.
- The guards account found what I had missed: on the next morning the coordinator proposed a study of its failures and said that no post-mortem had tested whether a rule helped (07c87ff2-7538). The report of the day before had done that.

Nothing in either account is foreign to these days' matter.

## The three things

**Would somebody who was there find the days again?** In the index account, yes: the seven lines, the curator's question, the search that hid the answers, the clean-up, the evening's closing out. They would miss that the spike was the curator's own question. In the guards account they would find the study but not the morning, since the launch without a go is absent.

**What would somebody with the like work do differently?** With the index account they would repair the search and the lines before they move a file, judge groups by the question they serve, and place a rule where the fault is made. With the guards account they would stop adding sentences to a skill. But if they read only its title, they might add a hook that merely reminds.

**Grade.** The index account: 4. The guards account: 3.5. Together: 4.

**What in the build brought the faults about.** The guards account is built on one report and follows its section 3 from top to bottom, so it took over the sorting and little of the day around it. Its "from" line names no message of the launch. Its title had to press fourteen faults into two halves, and the hook that reminds fell out. The index account has a field for the method, which made it strong. It has no place for what a repair broke, so the silent script shrank to half a sentence under "worked".
