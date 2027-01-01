# The end of a climb batch, 22 to 23 December 2026: my own page, written before the account was opened

**What brought it up.** Climb batch 42's last run dragged on 22 December. The skeptics ran whole suites and lapsed their caches (a95290b3, 08fbf0f3): the rule that suites run once, in the gate, had been lost on 8 October without the curator hearing of it. In the evening the curator asked why "the gather" takes 54 minutes when it only merges (7595e95e). The merges had taken seconds. The time was the record (about 22 min), the 52 demos one at a time (13 min of mere waiting), and the rungs' tests, which the gate repeats right after (6b18bbdc). Two repairs landed the same evening: demos two at a time, no repeated tests (93eba078).

**The night, 03:21 to 05:13 UTC.** With climb batch 43 ready, the coordinator said that everything after the rungs runs one after another. The curator said "W8" (1b6f54e9) and asked whether the independent parts could run beside each other, naming the record beside the tests (8ab0b1c3, f6a647ee). Measured on run 4: 168 minutes from the merge to the push, 53 + 105 + 10, with step 7 of the gate (the interpreter's tests on the compiled path, 489 programs one by one) at 59 (277a6b65). The coordinator had a worker building speed-ups at once, and passed on an imagined case, that writing the record might turn up a code fix. The curator: "This should never happen?!?" (85e178cf). A look at four runs showed that it never had (0accc5e4).

Then the curator turned it into a study: first archaeology of the workflow and of their own words (f1dcfd43), then ground for "each evolution of the workflow at crucial points", so that nobody breaks a working system out of ignorance (c787ed5c). The coordinator stopped the speed-ups and took back the one that had landed (03a3d6dd). The measure: amortize the slow serial parts, "But not compromise integrity" (8687bc2f). Evidence folders and one report at the end (de81c7a4). It had started without the skill's part on analysis, the earlier study of 3 October and `sources.md`; the curator had to point to them (be945a75, 58d7b920, 2342bbc1).

**What the study found** (092bce6f, 28ca543c, 34959afd; `explorations/reviews/workflow-redesign-2026-12-23/REPORT.md`). The row was written by the coordinator on 18 and 19 September. Only one place has a written reason: the two big suites delete the same folder. Step 7 took 8 minutes in November, with two queues, one for each library. On 19 December 107 programs moved to one queue, which undid the split unnoticed. What must hold: the tested code is the code that lands; one writer in the main copy; about 13 GB of memory; every long step survives a cut. Free to move: the record, the count, the microGPT checks. Two holes toward a false green: an old library after a repair, and batch programs that never ran. The worker's list of "asked for and didn't get" was passed on unjudged, and the curator corrected it: "One full gate at the tail is OK!" (9e048745, c8c13516). Cost in tokens belongs to the design too: who waits, and with how large a context (fb4dcde9).

**The morning.** Batch 43 ran in the old order. "Review and gate stages are dragging still now. WTH?" (89d64c57): step 7 again. The gate then went red because testSystem counted one test fewer, a planned move. The judge knew that nothing was wrong, but could only order repair, drop or stop; the repair cost a second gate of about 55 minutes (2e499346, 74138e1e, 8cad7ffe). Landed 09:46. The estimates for step 7 fell one after another: "a patch is written" was a stub; three at a time gives 36 minutes against 52, not 20 to 25, since one program keeps 2.7 processors busy (53ec0f67, c0488cd2, 0ec2bc7b). The curator's own idea did it, the resident compiler of October: all compiles in one Java, about 15 minutes, same results (cd193339, f1dcef13).

**The talk, 16:40 to 18:05, before any new launch** (feb8cc62). Decided:
- one Java for step 7's compiles; leaks between programs are compiler bugs and get repaired, not cleared away or compiled again (fbee70bd, a07ed4a6);
- the record is written beside the gate (3ef51275);
- after a repair only what it can change runs again, a changed test alone and not its suite (fa9a99ed);
- the judge may rule "no fault"; no declared losses (95bddde2);
- incremental builds must be right by design; one clean build beside the gate, compared byte for byte, is the check, and not a crutch (6c56cab5, 79db7e22);
- waiting is one script that refuses a second wait (4a416c94); roles' texts in files; no load log;
- finished patches keep worker and skeptic in the run; a rehearsal only where pieces interact (fb5b4c77).

**What came of it.** The rebuilt workflow landed that evening (`4d3242c945`), after small real trials had found a fault in the resume that the simulator missed (74518302). In the rehearsal of climb batch 44 step 7 took 16 minutes (8e463bed). In its real gate, the night after, it took 10; but the run took 5.5 hours where 3 were planned, one of them for a demo's time limit under the new side-by-side load (`explorations/reviews/batch-44-review.md`).

**What I would tell a successor.** Find out why a step stands where it stands before moving it. Measure before promising minutes: nearly every estimate here was wrong. A step that grew without a decision is the first suspect. When steps move beside each other, look at their time limits in the same change.

---

# The account held against the days

I read the account only after the page above was saved. I checked its figures against the workers' reports, the study's report, the commits and the reviews of batches 43 and 44. Nearly all hold. What follows is ordered by weight.

## What it lacks

A caution first. By its file name alone, a neighbouring episode of the same days exists, `12-22-the-batch-rebuilt`. I did not open it, as my brief asks. If it tells the judge, the curator's two refusals and the waiting script (points 1, 2 and 4), then those are rightly placed there, and this account lacks only half a sentence that points to it. As it stands, nothing in this account tells a reader that the afternoon's talk is told elsewhere.

1. **The judge who may say "no fault".** The account says that one red line, a planned drop in the number of tests, "cost a repair and a second gate of 56". It does not say that the gate's judge had proved that nothing was wrong. The workflow gave him only repair, drop or stop, so he had an owed test written to bring the count back (8cad7ffe; `climb-batch-43/JUDGE-gate.md`). The curator's anger at this ("How to fool a judge", fa9a99ed) was the sharpest moment of the afternoon. Its result, a judge who may clear a red line and land with nothing run again, is one of the main changes of the rebuilt workflow. It is missing from `outcome`. Somebody who was there would miss it at once. Somebody who was not reads that the workflow repeats less after a repair, and does not learn that a false red line needs no repair at all. If a neighbouring account tells it, this one should say so in half a sentence.

2. **The reasons behind the afternoon's decisions.** The talk from 16:40 to 18:05 is one clause, "went through the points one by one". Two refusals of the curator's shaped the design, and both are missing:
   - The coordinator wanted to clear the compiler's memory between programs and to compile a failed program again in a fresh Java. The curator said that it smells. Leaks between two compiles are bugs of the compiler and get repaired (fbee70bd, a07ed4a6).
   - The coordinator wanted to empty step 7's folder at every gate. The curator called a clean build a crutch: incremental builds must be right by design (6c56cab5, 7f14e1c9; P-211).

   The account reports the build from nothing beside the gate, but not that it is a check on the incremental build and no replacement for it. A later worker could take it for the safe build and put the crutch back.

3. **The result that already existed on 23 December.** `open` says that the gain was an estimate. At 21:26 UTC that day the rehearsal of climb batch 44 had run step 7 whole in one Java: 496 programs in 16 minutes instead of 52, and the curator was told at 21:30 (8e463bed; commit `26af9ec08d`). That no whole gate had run in the new order is right. The first one came the night after, outside these days, but a pointer to it would serve a reader months later: `explorations/reviews/batch-44-review.md`, section 6. Step 7 took 10 minutes there. The end of the batch took about 90 minutes without its red line and about 150 with it. The red line was a demo's time limit, which nobody had looked at when the demos moved beside the suites.

4. **That a sentence in a brief does not hold, and a refusal in the tool does.** The account gives the token count (91 of 478 million) but not what it taught. The rule "one wait in a message" stood in the briefs, and agents broke it. The waiting function then refused the second wait, and that worked on the one agent that met it (b38d6784). It became the script `wait.sh` (4a416c94). The study found the same of the workflow's safeguards in general (092bce6f). This may belong to a neighbouring account on waits.

5. **The October decision that the one Java overturned.** The curator recognised their own idea of 16 October, a resident compiler (cd193339). It had been set aside because a count showed a gain of 1.8 %, and that count had left out the suites and the gate (f5a746f8). For the like work this is a good lesson: a decision against something rests on what was counted.

## What it has wrong

1. **"The coordinator had promised 20 to 25 minutes. The step took 52 minutes with one, 38 with two and 36 with three."** A reader takes the 20 to 25 for the length of the step. In the source it is the saving: 20 to 25 minutes off 59 (the report of `a12f09b3f71b3d741`; `evidence/06-first-changes-held.md`, table; `evidence/09-queues/RESULT.md`: "two queues save about 14 minutes and three about 16. The design of `A` expected 20 to 25"). So the estimate was too high by some 4 to 9 minutes and not wrong by half. The coordinator made this slip itself at 08:40 (53ec0f67, "20 to 25 minutes in place of 59"), and the account took it over. My own page above has the same mistake.

2. **"A question of the curator's led to the better way."** This is half of it. The coordinator had named "compile many programs in one Java process" at 11:01, untried (0ec2bc7b). The curator's question at 13:35 (5fec3b43) set off the trial. My page gives the curator even more of the credit than the account does.

A small one: "The largest was to run ... step 7 ... The first was on `main` within minutes" leaves open which change landed. It was `testFast`'s longest track first (`80d2a9b806`), and neither the text nor the list of commits names it.

I found nothing in it that is not of these days' matter. The launch without a go and the study of INDEX are rightly left out.

## What it has better than my page

- **The gather.** It says that all but the boot stood in the brief, so the stage was slow by order and not by a worker's fault, and that the twelve runs before took 38 to 68 minutes. I had only the split.
- **`found`** is the best part. It gives the constraints with their reasons, and the three dangers that nobody would have seen: a cut agent takes foreign changes for its own, two programs can delete each other's error message, the list of step 7 must stand still. Whoever moves a stage needs exactly these.
- **`method`** tells how the study was cut and briefed, and that checking the claims at their source felled five of them. My page does not have it.
- **The size of the prize:** 67 to 112 minutes for the order alone, about a tenth of the working time, while three quarters go to the changes. This keeps a reader from spending effort at the wrong end.
- The false start of the study, without the skill's part and the study of 3 October, is told fairly and more fully than in mine.

## The three things at the end

**Would somebody who was there find the days again?** Yes, for the evening, the night and the study: the course, the turns and the curator's corrections are there in their order. The afternoon of the 23rd they would find only as a list of results, without the judge and without the two refusals.

**What would somebody with the like work do differently because of it?** They would time a stage by what its agent waits for before changing it, and hold each job against the brief. They would ask why a step stands where it does, look first for earlier studies, and check the constraints in `found` before they put two stages beside each other. They would not learn from it to let a judge clear a false red line, to repair a leak in place of clearing it away, or to look at the time limits of what they move.

**Grade: 4.** It is sound, clear and useful as it stands. It needs three small repairs: the judge in `course` and `outcome`, the 20 to 25 minutes as a saving, and the rehearsal's 16 minutes in `open`. A sentence with the curator's two refusals would be the next.

**What in its build brought the faults about.** `course` spends its room on the night and ends with the measurement of step 7. `outcome` then lists what was built, and a list has no place for why a thing was decided or what was refused. `open` describes the state at the landing of the workflow in the early evening, and not at the end of the days that `when` names. The wrong reading of the 20 to 25 minutes came from taking a figure out of the coordinator's message and not out of the worker's report behind it.
