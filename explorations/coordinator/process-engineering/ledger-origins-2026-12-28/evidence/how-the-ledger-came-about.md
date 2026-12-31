<!-- How the gap ledger came about: what stood before it, who named it and who ordered it, its first 83 rows on 8 September 2026, and the turns by which it became what it is, each with who decided it, the message and the commit. Then what a gap is by the curator's own words, and where the texts of 28 December 2026 say something else or carry nothing of it. From the messages themselves and the git history, by a worker who was not in the talk. -->

# How the gap ledger came about

## In short

**The curator wanted the gaps written down. The coordinator called the list a ledger. The curator ordered one ledger made of three lists, and a worker built it on 8 September 2026, in 25 minutes.** It had 83 rows.

- **The occasion.** Three independent runs had written the same small program, microGPT, in Fortress: the coordinator's own, a blinded one, and one by another vendor's model, called Astra. Each had found things that Fortress should do and didn't. The curator wanted that knowledge saved.
- **What it was for.** The curator said it the next morning: gaps "go to the ledger for future fixes" (`4eb3d498-e321`). For the coordinator it was also a sheet of checked facts, so it took in what works. Both purposes went in on the first day, and they still pull apart.
- **What it became.** From 17 September, workers who changed the tree filed rows and closed them. On 29 September he said that the entries are "like our bug reports". On 23 November he decided that a row is no place to leave a defect.
- **Where today's texts depart from him.** Two places matter most. `tests-writing.md` says that a defect with an expected-failure test needs no row. And the files that tell a batch's workers what to do no longer say that they also mend the open rows of the files they edit. "Where today's texts depart from this" has all eight.

In this report, **curator** and **coordinator** mark whose words a sentence rests on. **My conclusion** marks mine. He mostly dictates, so his "letter" and his "ledger gap" are the gap ledger. An ID in brackets is a message: `workbench.py ID` prints it. All times are UTC.

## What stood before it

- **23 August, a map.** Curator: "start mapping what we have and what is missing. I worry that Fortress standard library might have gaps?" (`cca19888-9c7a`). It became `explorations/microgpt-port.md` (`633a654d6e`).
- **24 August, the first list of gaps.** Curator: test the program on the compiled path too, for "characterizing compiler gaps to prioritize eventual implementation to cover them" (`b0e2a239-a6f7`). The coordinator's worker wrote a "gap catalog" of twelve, G1 to G12, each with a small program: `explorations/compiled-path-gaps.md` (`1457178ce1`). So the first list already served repair.
- **26 August, gaps against the specification.** Curator: "write write down every gap of expressive power of the language that you did not use", and note also where "there are gaps in the implementation" (`2a003c85-4278`). The coordinator asked if such a gap should only be recorded, or also shown, "becoming a worklist for the revival" (`500d3286-66c9`). Curator: "Also shown" (`c616f956-0aab`). It became `explorations/expressiveness-review.md` (`fdb32514af`).
- **27 August, the two classes.** The coordinator wrote a mission for the next version: where Fortress can't say what the literature says, "the failure is shown and classified — implementation gap (revival worklist) versus design limit" (`087fe6ac-8747`). Curator: "Missions statement approved" (`99dae8eb-b8c3`).
- **The word.** It is the coordinator's. On 24 August it wrote a "purity ledger", on what in the program is mathematics and what is accident (`a78295fb-8f36`, `5f1f92ca58`). On 27 August it called the web page's table of what Fortress could and couldn't say a ledger too (`28753c3c04`). The name "gap ledger" first stands in its message of 8 September, 17:09 (`5dd58e70-e866`).
- **30 August, the marks.** The curator asked if they were making systematic mistakes (`14129622-b88b`). The coordinator found that each of its errors on record was a forecast or a claim that something was impossible. So it proposed marks for how well a claim is known: `POSITIVE-VERIFIED` and `NEGATIVE-BOUNDED` (`8e9b5772-8efd`, `130fadf72e`).

## 8 September: the day it was made

- **18:12, curator:** "You have a ledger of of GIPS that we discovered somewhere. So maybe check that first." (`cd846a94-2b64`). He took over the word.
- **18:41, curator,** on the two other runs: "Can we bump through those and add new discoveries to our letter?" And: "I want to extract that knowledge from from them." (`fc0ac720-7f15`)
- **18:42, coordinator:** proposes that one worker "merges the three sources into a single gap ledger with epistemic marks", and that "Every new row gets its reproducer rerun before it enters" (`fed8f302-068a`).
- **19:14, curator:** "Go, merge the three gap ledgers into one." (`f6a01c8c-e251`)
- **19:16, coordinator** starts the worker (`4af1bfad-6b53`).
- **19:41:** `explorations/fortress-gap-ledger.md` is committed (`b9c8ee33e5`).

**How the first rows got in.** The brief said "No row enters on hearsay". The worker held each claim against the specification and ran a program for it. Claims that turned out false stayed as `RETIRED`, so that nobody works them out again. One row had no program left and entered as `CONTESTED` (row 83). Most rows came from the coordinator's own work: 64 of the 83 name it as a finder.

**What was in it.** 56 rows said that something fails, 20 that something works, and 3 said both. 15 were limits of the design. At the end stood a "Revival worklist, ordered by rows closed".

**Whose design it was.** The eight columns, the five status words and the classes come from the coordinator's brief (`4af1bfad-6b53`). The curator had asked for one ledger, and not for a form. He said so later: the ledger and its sister files "where your own impulses" (`c2153d52-dd70`).

## The turns

**1. Later runs add to it (9 September).** Curator: "there must be a step that integrates that, uh, as as a final product to extend the ledger" (`4eb3d498-e321`). So each run wrote a list of its own, and another worker ran each program again before a row entered. That check was the coordinator's rule (`4c3fa1ed-2a40`). Commit `6f97fe3af0`, 139 rows.

**2. What does not belong (15 September).** A study of APL had brought in 87 rows, many on how to embed a language in Fortress.
- Curator: "I am worried that we are mixing different things together in the ledger." He asked for gaps "in the fortress Standard library, interpreter, compiler, specification", and not "a manual for a DSL writer" (`a42361ed-7281`). Then: "it should be split" (`cdcfdd4c-39fd`).
- Coordinator: only the defects are "a gap in the sense the ledger was founded for" (`7fad755d-0de0`).
- Asked how to split it, he gave the choice back: "Can't you decide this?" (`a2fdce15-b722`). The coordinator decided not to split, since thirty reports cited rows by number (`34d492a7-4099`). So the limits and the things that work stayed in.

**3. From a list to work (16 and 17 September).** Until then the tree had only been explored and ported to today's Java. Curator: "we've been gathering the ledger of gaps", and now "order the fixes of the gaps in some reasonable order" (`0a58d73a-9627`). The coordinator's plan is `94cbbb9f33`. The first two rows were closed on 17 September (`53362cb88c`). The first one filed by a worker who was changing the tree is R-311 (`1bd8d3ad14`). From here on the same workers fix and file.

**4. A defect may wait (19 September).**
- The coordinator proposed: a defect that is repaired gets a test, and "a defect deferred to a ledger row gets a probe file only" (`653cbf40-4b34`). Curator: "One, yes." (`73c26132-d5a8`)
- The same evening it wrote this into the batch script as three "homes" (`a0fcf0a966`). A deferred defect that the specification settles now got an expected-failure test. The text still took a row for granted: the test tells when somebody "repairs the defect without closing the ledger row". But the list named a row only for the third home, where the specification is silent.

**5. What it is for, said aloud (27 to 29 September).**
- Curator: "whenever we found some issue we put that under the ledger as a gap, right?" (`e390bf2d-35dd`). The coordinator wanted to sort the rows by the plan's phases. He did not agree (`f2167f3e-b6b3`).
- Curator, two days later: "Those are like our bug reports. And you write a test with the reproduction and then make it pass." (`23028b9a-9248`). This became the skill's sentence "The rows are the bug reports that the work fixes" (`073d3f6070`, 5 October).

**6. The form (8 October).** The ledger had 638 rows and 1.25 million characters.
- Curator: "how do workers learn how to write a ledger what goes in? What shouldn't be there", and "the structure of how to write a proper report wasn't defined anywhere" (`37d1d6d3-9a15`).
- An archaeology showed that agents had learned the form by counting words in old rows (`bf5163ef-c52d`).
- He took the coordinator's defaults for the status words, the classes and the length (`3d8e05a6-be59`, `d571c7be-bcc5`). His own were the pointer for a duplicate (`37d1d6d3-9a15`), the order by topic, and a tool that checks each row as it is written (`754ade01-b1df`).
- Commits `a8896972bd` (the tool, `ledger.py`) and `ae4f8e38af` (the rewrite, with the head and template of today).

**7. A row says how things stand now (22 October).** Rows had filled with notes while their claims grew false, because the tool could only add. Curator: "do we know the source of the problem? Root cause?" (`a6c50aec-c235`), and yes to the repair (`80050611-8afc`). Commit `1ac7028b43`.

**8. A row may no longer wait (23 and 24 November).** Until then a worker noted what lay outside its task and went on (coordinator, `47c69dfd-a20a`). The curator kept meeting such defects in the skills, taught as something to live with (`024ac48b-e28f`, `9a236b21-1677`, `5100b548-f69c`).
- Curator: "Don't just document and swipe issues under carpet in the gap ledger." (`10c1b14a-8cc2`). This is P-180 (`e42459528e`).
- Curator, the next day: "Why aren't we fixing things as we go?" (`c7bf1876-9895`), and "we have created the ledger so that we know what is broken, and then we created a plan to fix what is broken" (`efa3eed2-da27`). So each change also mends the open rows of the files that it edits (`f0a9679df2`).
- Curator, 8 December: obvious errors that a review finds "go in the next batch" (`3259407e-b79d`, `5fd44d1779`).

**9. What the team meant is no gap (30 November).** A worker had filed the missing bounds check of the native arrays as a defect, R-932. It was fixed. The curator asked "why was that in the gap ledger to begin with?" (`93ce32f3-6cb6`), and ruled: "That was simply not an error. What the team wrote", the code without the check, "is correct" (`78215e26-488f`). The row was retired (`50783cea9b`).

**10. One row, one defect (30 November to 2 December).** The coordinator recommended it for one row. Curator: "Each bug should have its own row." (`c3372759-b594`). He also asked why things that work stand in the ledger, and ruled that a row may point to the specification and never the other way (`db1993b9-c261`). Commits `9b01c52ca1` (the rule), `7fb5e256db` (rows are cited as R-307), `0d38731f18` (the specification without the ledger, 24 December).

**11. Only what a run shows (4 December).** Some rows rested on reading alone. Of three ways the curator took the second, a run for each, now and from then on (`63022caa-eeec`, `f2eb1485-bce2`, `f69dbb49e2`). He added the reason: it is there "to encourage writing a reproducer test case", and not to keep a defect out of the record (`a640137c-43c5`).

**12. Two texts are written anew (22 to 25 December).**
- He ended batches that extend themselves (`48d18d5b-455e`, P-207, `beee37e7a4`). That a find then goes to the ledger is the coordinator's reading.
- The coordinator rewrote the files of a batch's roles (`e26f6a9bd4`) and both skills (`91fccf8516`). Several departures below come from these two.

**13. 28 December.** The coordinator told him that the rule to file every find keeps the ledger growing, and that he could change it. Curator: "What kind of argument is this?" (`f0e4af63-787d`).

## What a gap is, by his words

He never gave a definition in one piece. **My conclusion** from the messages: *a gap is a place where the Fortress in the tree fails what it is meant to be; each one that is found gets a row, with a way to see it, and the row stays open only until somebody repairs it.* The parts are his:

- **Measured by the specification, on both paths.** "When there's a difference in behavior between interpreter and compiler, we must return to the specification and derive the desired behavior." The interpreter "is not a golden value provider" (`b5da01fe-dae9`). Later: both paths "must give the same answer" (`062f0345-fdfe`). What the team built on purpose is right (`78215e26-488f`).
- **Every one that is found.** "if we discover new issues along it, they go to the onto the ledger" (`d0e7a0da-0ec2`). "Why didn't you note it in the gap ledger" (`d05e06a5-d488`). "Filed in gap ledger I hope?!?" (`9c46904f-df00`). An open conflict between text and code belongs too: it "gets a ledger row and test of current behavior" (`bdebe40e-5a6f`). Found means met in the work: a worker sent to mend one part should go on no "fishing expedition in other parts" (`caf57d79-d642`).
- **One issue each** (`c3372759-b594`), **with a way to reproduce it** (`23028b9a-9248`).
- **For planning repairs.** "inventory for the planning" (`c7bf1876-9895`).
- **No resting place.** Issues listed "without having a clear pathway to a fix" worry him (`5a8c63f0-f956`). A find belongs in "a reliable system that ensures it will get taken care of soon" (`9c46904f-df00`).

## Where today's texts depart from this

Read on 28 December 2026. I changed none of them.

1. **A deferred defect without a row.** `tests-writing.md`, "How a defect is recorded", gives a deferred defect that a rule settles a test and no row. "Promoting an `XXX` test" adds that such a test "often has none". By him each found issue goes on the ledger. It came about by turn 4: the row was taken for granted and left out of the list. The rewrite of 25 December then stated its absence as normal. The same skill says elsewhere that the ledger holds "the known gaps, one row each" (`SKILL.md`). The coordinator repeated the narrow form to him tonight (`25febdcd-ca4e`). The workers mostly do what he says: of the revival's 143 expected-failure tests for the interpreter, the ledger names 127 (my count by script).
2. **The open rows of the files in hand.** P-180 and `records.md` say that a batch's change also mends them. From batch 37 to 42 the batch record asked each worker to name every such row that stays, and why. The records of batches 43 to 46 don't ask it, nor do the role files of 23 December. `rung.md` calls the worker's section "the whole of what is asked", and `every-role.md` says that the role files win over the skill.
3. **Rows that hold no gap.** The template still offers `POSITIVE-VERIFIED`, "it works", and the head still names "what works that a source doubted". There are 129 such rows, and 125 rows on limits of the design. He objected on 15 September and again on 1 December. A report of 2 December says that 114 can close (`process-engineering/positive-rows-2026-12-02.md`). It is still on the held list.
4. **What the team meant.** After R-932 the post-mortem proposed two mends (`246f3753-2833`), and I found neither in the texts. No sentence in `records.md`, `tests-writing.md` or the role files tells the finder to ask if the team wrote it so on purpose. By the template, `NEGATIVE-VERIFIED` means that the specification settles it. 80 rows carry that word beside a specification cell that says `silent` (my count), and `ledger.py` accepts it.
5. **"Inventory for the planning"** stands in no skill, no role file and no decision, only in P-180's history. The planner's file has it read the plan's list, and not the ledger. Since 23 December each new open row does get a clause in PLAN (`batch-roles/record.md`). Of 623 open rows that hold a defect, 216 are named neither in PLAN nor in the review queue (my count of R-numbers).
6. **The measure.** The coordinator's `record.md` defines a gap as one "between the team's design and the tree". The ledger's head names the specification and the team's papers. Neither definition names what the curator has decided since, or that both paths must agree. That stands apart, further down in `record.md` and in P-209.
7. **A dead pointer.** The template cites POSITIONS, "The gap ledger's form". That entry left POSITIONS on 13 October for the skills. No decision on record says what the ledger is for. P-180 says only what it's not.
8. **The way to the rules.** Until 25 December the main page of `fortress-repo` said that every task needs `records.md`, where a gap is defined. The rewrite dropped that. The coordinator found it tonight and is having it put back (`47c64684-033d`).

## Met on the way: what he expected of it

Only noted, and nothing is built on it.

- That it would shrink. 16 November: "Ledger is growing", and "we are unable to cut down those lists" (`806253a9-ca86`). 24 November: "super frustrating to see the ledger gap just grow and grow and grow" (`c7bf1876-9895`). 22 December: "had this even tendency to converge down to 0?" (`48d18d5b-455e`). The coordinator answered that "zero is the wrong target" (`fa0897a0-3253`). I found no answer of his to that.
- That a cleanup of the ledger would also shrink the facts and the skills (`f1f3470b-63c2`).
- He asked twice whose a fault is. 8 November, on `atomic`: "did we cause them during the revival?" (`951e7422-5ba0`). 8 December, on numerals: "Is this revival's miopia of agents working without human supervision?" (`6b165ccf-e07f`).

## What I searched

- **The talk:** all sessions from 18 August to 28 December 2026, 5,112 messages of the curator's, 500 of them comments on pages. I searched them for the ledger, gaps, rows, defects, bugs and the words around them, "letter" too, and read each hit with some 300 to 450 characters around it. The messages quoted here I read whole or in the passage. I did the same, with narrower words, for the coordinator's messages.
- **The marks:** they cover all of his messages but 18, of 26 and 28 December, which I looked at myself. The marks' topics on the ledger showed about ten messages that the word search had missed.
- **Git:** the history of the ledger, its tool, the skills, the batch script, the role files and POSITIONS.
- **Not searched:** what workers wrote among themselves, apart from the brief of 8 September. A message in which he speaks of the ledger without any of these words, and which no mark ties to it, would be missed.
- `explorations/coordinator/process-engineering/gap-ledger-archaeology.md` has more on the rows' form until October.
