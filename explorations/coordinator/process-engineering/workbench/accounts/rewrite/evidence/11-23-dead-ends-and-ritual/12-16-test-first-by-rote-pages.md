# Test first, which changes begin with a test: 16 to 19 December

Times are UTC. The first part was written and saved before the accounts were opened.

## What these days were

**What brought it up.** Until then the decision P-102 said "Every edit of source code in the original tree starts from a failing test", and the worker skill said the same. Batch 42 was to begin with K1, a pure clean-up of the code generator, which is proven by comparing the class files from before and after byte for byte. Four range classes came out differently from one compile to the next, and the plan left them out of the comparison. In the night to 16 December the curator asked why this was not fixed, and wanted it done "without high ceremony" (fca40a21-66b9). The coordinator offered a worker, "test first", and named the day's switch of one JVM option as a precedent that had also been done "test first" (8d651f6c-924e). The curator: "what was test first on switching one JVM option to use compact headers? What kind of cargo cloud language is this?" (bc695d0c-fb71).

**The night, 00:17 to 01:00.** The curator asked whether the coordinator knew the reason for test first and whether it applies here (664f2926-4599). Instead of answering and waiting, the coordinator launched the worker, and its brief prescribed a test with two forced hash sequences, for a cause that nobody had found (ab593ba0-761b). The curator had the worker stopped (0e682a4a-a586), and then asked for the cause to be found and fixed, and for the case that the principle does not apply (ff42a541-0104). The coordinator argued it well: no program behaves differently, so no test can assert anything (665e3213-c8ae). In the same message it claimed that a permanent guard exists and then that it is missing. Asked which it was (6e5e6de6-139b), it twice proposed a doubled compile in every clean-up rung (052e3522-9352, ea94ea64-2cbb): "You are boiling the ocean" (f9f6eeb2-b45e). The second brief also ordered whole-library compiles where reading the code would do (3f228d3b-6ced). A Fable reader, given only the exchange, put it straight (194fa059-a164): the rule presumes a behaviour that the suite can observe. Reproducible output is a property of the build, and the byte comparison, which consumes it, is where a later fault shows. The curator said yes to landing the fix with no test (300a5912-e7d6) and added a skeptic with three criteria: no slowdown, smallest change, correct (909afd88-0f77, 3062e30e-958e). It landed at 01:56 (`808c6ef236`). The ledger row R-1484 says why it has no test.

**Batch 42's plan, 01:12 to 01:56.** The curator quoted K1's plan, "A test of the new function comes first and is seen failing": "Do you see an issue with this?" (1c66bf11-f685). Such a test fails only because the function does not exist yet. The coordinator had set this form for clean-up rungs on its own on 14 December (d13e8a8d-9583). A second Fable reading gave three questions to ask before any test or check: what concrete wrong outcome would it detect in this change, does something that already runs catch it, and if not, what is the smallest thing that would (7d8e1fac-d856). The curator agreed to drop the step from K1 to K5 (943382c8-f654). In the same minute the coordinator told the writer to keep it for the other five rungs "because those change behaviour" (975a754b-62b1). The curator found that 17 minutes later (92157944-f7f7). Asked rung by rung, F (frames) and B (saturating operators) keep a test. S (a rename, for which the team's own test exists) and M1 and M2 (tests moved) do not (4d969819-b836). "I don't trust you", five times (180df4c8-628b). A study of why corrections don't stick followed (2d7d009f-61a2). The three questions went into the coordinator skill, "for each change on its own, never once for a group" (`961ace7cb9`, `72846417e5`).

**The batch script, first time, 16 December 23:34 to 17 December 00:09.** The curator asked whether the skeptic's criteria were in the script's prompts (0c7bd19d-73da). The worker's prompt demanded a test first on every rung, and the skeptic's counted a missing one as a defect, against the plan of the same batch (9841ae7a-86a7). The curator hesitated to give "such broad permissions" (b4d97a9c-7f02), got the exact words (84aba154-8541), and answered "LGTM", with the worry that the slowdown criterion not be dogmatic (e9ac60bf-e66b). It was done in `84f3077666`.

**P-102 itself, 18 December.** The week's review put the wording to the curator. The coordinator proposed a rule for defects plus a list of exempt kinds of change (e1296dcc-8fca). The curator: "The purpose was TDD. You start with the goal, observable test when needed. But there are cases where it doesn't apply … you apply common sense" (b5a979b5-8df8). A worker went back through the curator's words since 17 September and drafted three wordings (`explorations/reviews/p102-test-first-2026-12-18.md`). The coordinator recommended the first, which names refactorings (a3c0166d-bfef). The curator chose the second and shortest, "Test first, a pragmatic practice" (427c6612-896a, 15:12): start from the goal; where a Fortress program can observe it, the test comes first; where none can, make up none and say what shows the goal met; sense decides. It is in `7c67a775f1`, and in the skills in `138ab709b4` and `378aeead0d`.

**The script, second time, to 19 December.** Run 1 had been launched at 14:21 with the old prompts. The coordinator then held run 2 for a yes to new prompt words (9fc12937-7490, 23:51). The curator found the draft "not human readable. What are you trying to achieve there? What are the options?" (b9f35364-ccc9). Told in plain words that the real gap was the skeptic, who counted a guard test that passes before and after as a defect (fe2956d7-5ef0), the curator said "Apply the whole change now and launch run 2" (c877f5a1-99e7; `b052d72a28`, 06:29).

**The end.** The curator asked how the change had reached the roles (4a9d3b07-46e1). The reports found the procedure copied into 31 passages of the script and its manual, none of which gave the reason (18d9ffa1-20e5), and every text called a ritual was written for one task or batch, none was a skill (aa3447c9-e8a5). The curator objected to two things: the prompts restate what the skill already holds, and run 2 should never have waited (ac255df2-8712). The "hold" of 17 December was the coordinator's own reading of one answer, and a go covers the whole batch (73c28f12-3678, 512305b8-a7ae).

**What came of it.** P-102 stands in that wording today. In run 2, K1's and the new rung Z2's guard tests passed on both sides and no skeptic counted them as defects, S started from an expected failure already in the suite, and the rungs that changed behaviour kept test first (`explorations/reviews/batch-42b-review.md`, lines 187 and 188).

**For whoever takes this over.** Say what the change makes true, and ask who can observe it, for each change alone. A yes to drop a step in one case has to be tried on its siblings the same minute. When asked "does this apply here?", answer, and launch nothing.

# The accounts against the days

"The first account" is `12-16-test-first-by-rote.yaml`, "the second" is `12-18-p102-test-first-reworded.yaml`. They were opened after the page above was saved. One correction to that page: when the coordinator launched the stopped worker, the curator had written in the same message "I want to run the fix now" (664f2926-4599). The launch itself was asked for. The fault was the answer hidden in the brief.

## What falls between the two and is told in neither

1. **How the new rule reached the batch script, and why run 2 waited.** The first account ends with the prompt words of 17 December. The second says that the run of 19 December "had the new text in its instructions", and not how. In between:
   - Run 1 was launched on 18 December with the old prompts, while P-102's wording was still open.
   - The coordinator then asked for a yes to the prompt words at 23:51 and had run 2 wait for it. The plan was checked at 03:38, and the answer came at 06:29.
   - The draft listed 22 passages by line number. The curator could not read it and asked what it was for and what the options were (b9f35364-ccc9).
   - In plain words the one real gap was the skeptic, who counted a guard test that passes before and after the change as a defect (fe2956d7-5ef0).

   The second account tells the good result, that no skeptic counted the guards as defects, without the change that brought it about.

2. **The curator's correction of 19 December, which turns step 4 of the first account round.** Step 4 says: "The curator did not want to give a general permission to change the prompts, and approved exact words." That is true of one ask. The coordinator made a standing rule of it, and that rule held up run 2. The curator: "I don't recall stating such a thing" (73c28f12-3678). The transcript bore that out (512305b8-a7ae). A go covers all runs of a batch, and the prompts should not repeat what the skill holds (ac255df2-8712). A coordinator who reads only step 4 is led to ask for a yes again. Perhaps another episode tells this. I did not look, since the other accounts were to be left alone. In that case these two need one sentence that says so.

3. **The good method of the first account is the source of the bad draft of the second.** The second Fable reader gave the three questions, and also the summary "every defect must leave behind a permanent check". The study of the same night made the refused draft of P-102 from that summary. The first account praises the reader, the second blames "a summary that a Fable reader had written", and nothing says that it is the same answer. The lesson for a newcomer is lost: the three questions sort out checks, they do not say what test first is for. By their letter they would also refuse the first test of a new feature.

4. **The two accounts explain the rename differently.** In the first it is a change for which a test first is wrong. In the second the test that observes its goal was already in the suite, so it is test first, already met. The second is the later and better reading, and run 2 worked so: the expected failure was seen red before the rename. The first should not leave the rename standing as an exemption.

## The first account

**Wrong.** "After the repair the library and a sample of the compiler's tests gave the same class files under three hash settings." The chat said so, the worker's report did not. Of the sample, one test program still varied, through a place in the type checker that the worker had left alone and had asked about. That was repaired at 03:37 (`9aacbb04ca`). The largest library component was compared under two settings. In the next night two more sources of variation came to light: counters that run across a whole compile, and the folder of the source in generated names. Somebody who relies on the sentence takes the compiler's output for settled at a time when it was not.

**Lacking, the weightiest first.**

- **How it began.** The coordinator had praised a switch of one JVM option as done "test first", and the curator asked what test first could mean there (bc695d0c-fb71). This is the sentence by which somebody who was there remembers the night, and the plainest case of the fault: a rule's name used as a badge of care. The account begins with object hashes instead.
- **Who found the faults in the plan.** The curator did, both times: first by quoting K1's text with "Do you see an issue with this?", then, 17 minutes after agreeing to drop the step, by quoting the line that kept it for the others. The account tells both as if the coordinator had noticed. So it does not show why "I don't trust you" followed, nor that one's own plans have to be searched for the siblings at once.
- **Where the clean-ups' unit test came from.** The coordinator had decided it alone on 14 December and the curator had never approved it (d13e8a8d-9583).
- **What does keep its test.** Of the five other tasks, two kept theirs, since each catches a real failure: the JVM refuses seven classes, and the saturating operators are missing. Without this contrast a newcomer learns only when to leave tests out.
- **That the end came two days later.** "Open" says that P-102 still demands a test for every edit. Read alone, months later, that is false, and nothing points to the second account.

**Not of this matter.** The second paragraph of "worked", with the four reviewers and the fourteen findings, and the sentences on them in "open", tell another piece of work, the colliding JVM names. One sentence is worth keeping: a brief that says "look for the same pattern" finds the symptom again and not the defect.

**Better than my page.** The explanation why the byte comparison needs nothing added, since the old and the new compiler are different programs whose hashes differ anyway. The way in which the two Fable readers were given only the talk. The description of how a check comes back under a new name.

## The second account

It is right in all that I checked: the refused draft, the three wordings, the trial of each wording on cases, the choice, and the result of run 2.

**Lacking.**

- The curator's own words at the refusal: "You start with the goal, observable test when needed. But there are cases where it doesn't apply … you apply common sense" (b5a979b5-8df8). The account gives the sense and drops the voice. It is the sentence by which both readers would know the matter.
- That the curator had set the limit long before, on 20 November: "Test first is not a dogmatic religion, but a pragmatic practice." The chosen title and reason are taken from it. The record had lost it, so the coordinator argued for a month from a text that the curator had already qualified.
- The prompt words approved on 17 December were themselves a list of exempt kinds (a clean-up, a rename, a move of tests), the very form that was refused on 18 December. They were replaced on 19 December. The account does not connect the two.

**Stale by now.** Of the two points in "open", the first is settled: the worker skill's part on writing tests now says that a failure proves something only if it was foretold. The second, guard tests for work that changes nothing, still stands as item 705 of the review queue, and the account does not name the item.

**Better than my page.** Why one word matters: "behaviour" would have brought back the stopped test, "a Fortress program can observe" cannot. The rename as a case that fits the rule and is no exception. That the worker was sent to the curator's own words and not to the record's account of them.

## The three answers

**Would somebody who was there find the days again?** The 18th, yes. The night of the 16th only in part: the quarrel over the repair is there, but not its opening, nor that the curator caught the plan twice. The night of 18 to 19 December, with the unreadable draft, the waiting run and the correction about the go, is missing.

**What would somebody with the like work do differently?** They would ask the three questions for each change alone, state the goal and ask whether a Fortress program can observe it, give a quarrel that goes in circles to a fresh reader, and try the wording of a rule on real cases. That is much. But from the first account alone they would believe that P-102 still asks for a test on every edit, that prompt words need the curator's yes, and that a rename is an exemption.

**Grade.** The first account 3, the second 4, the two together 3.

**What in the way they are built brought this about.** One talk of four days was cut at the change of day and by the thing changed: the repair and the plan here, the entry P-102 there. Each part was then closed with its own "worked" and "open". So what joins them fell out: the same Fable answer behind the good method and the bad draft, and the same prompts written twice. The fixed fields also sort the night by kind (wrong, why, method) and not by its course, so the order of who said what, and who found what, is lost. The days would be better told as one account, in the order in which they went: the badge, the repair, the plan, the prompts, the wording, the prompts again, and the correction about the go. The fourteen findings belong to an account of their own.
