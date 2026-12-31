<!-- Ten questions that the curator, a planner and a reviewer would ask of the building work, each put to the lens "batches" by one or two commands and held against an answer looked up by hand in git, the records and an earlier study, 31 December 2026: what the lens gave, what it missed, and how much text it printed. -->

# Ten questions, held against answers by hand

`B` is `python3 explorations/coordinator/process-engineering/workbench/batches/batches.py`. By hand means: from git, the records, the specification or an earlier study, without the lens.

**1. What changed in the interpreter since October?** (curator) `B --parts interpreter --from 2026-10`
- **The lens:** 24 lines, 7,300 characters, each with its rungs. December begins: "Walk refuses at load more overloads that the rules forbid: ...".
- **By hand:** 88 commits since 1 October change files under `interpreter/`. The page names 82 of them. The other six changed 1 to 13 lines there, to follow a change elsewhere.
- **Answered.** The list of the single changes (`B --part interpreter --from 2026-10`) has 250 lines, too many for a look.

**2. What changed in the checker's handling of numerals, and in which batches?** (planner) `B --part checker numeral`
- **The lens:** 81 changes in 32 rungs and commits of 24 batches, a line each.
- **By hand:** 39 commits touch the checker or the desugarer and have "numeral" or "literal" in their message. 28 of their rungs are in the answer. Of the other 11, nine only mention the word. Two are about numerals, 39b/B and 30/N, and lie in the front end and the prelude.
- **Answered but for two,** which come once `--part checker` is left out.

**3. Which batches touched `CodeGen.java`'s calls, and why each time?** (planner) `B --file CodeGen.java --in 'call|evalArg|FnRef|FunctionalRef|MethodInvocation|FnApp'`
- **The lens:** 34 rungs and commits, each with the methods, the number of lines, and what the change was for.
- **By hand:** `git log -L` over three of these methods until climb batch 46. `forMethodInvocation`: 12 commits, `forFnRef`: 5, `evalArg`: 8. For each method the lens names the same commits, and no other.
- **Answered.** Where a rung changed a method in passing, no entry names it, and the nearest ones stand there, marked so.

**4. What was climb batch 31 about?** (curator) `B 31`
- **The lens:** four walls between the compiled path and the one library, and walk and the checker made ready for merging the number types; why then; that all six rungs landed, which forms still fail, and that the merge itself was still to do; the six rungs with 13 changes.
- **By hand:** the plan, `RECORD.md` and the review say the same. The review also warns that a class which now loads can run another overload than walk does (R-1038). That stands one level down, in `B 31/M`.
- **Answered.**

**5. What has a rung repaired that an earlier rung had brought in?** (reviewer) `B --ties mends`
- **The lens:** 68 ties that the sources state, 52 of them with the rung or batch that had brought the fault. Then, by git, 337 closed rows of the gap ledger whose faulty lines another change of ours had written, with whose they were.
- **By hand:** the study of the ledger's gaps names 87 rungs that closed a row whose faulty line was ours alone. 81 of them are in the answer. Of nine rungs that the study of the batches put down to faults of our own, six are.
- **Answered since 17 September, with a gap ahead:** the part by git ends with the rows of 29 December. The missing three are an early repair (repair/R2), the fork-join change of August, and 44b/P.

**6. I am going to edit `OverloadingChecker.scala`. Who was there before me, and what for?** (planner) `B --file OverloadingChecker.scala`
- **The lens:** 37 rungs and commits with their methods and reasons, and the command for the open rows that cite the file.
- **By hand:** `git log` names 36 commits, which are 34 rungs and commits here. All are in the answer. The three more changed the file's place or brought it back.
- **Answered.**

**7. Since when is a type refused that has a dotted and a functional method of one name, and was that ever taken back?** (reviewer) `B --list 'dotted.*functional|functional.*dotted' --from 2026-12-18 --long`
- **The lens:** 42/W1, 18 December: walk refuses it. 42c/G2, 20 December: both paths refuse it where one of the two is inherited, and walk accepts the pair in one body again. 42d/G3, 22 December: both refuse it in one body too.
- **By hand:** the three commits, and the test `DottedAndFunctionalOneNameRefused`, say so.
- **Answered.** The first form of the page on the interpreter ended this story at its second step, since the third lies in the front end. The reader of a part gets those changes too since then.

**8. Where has the decision P-204 been built, one place for each decision of the compiler?** (planner) `B --entry P-204`
- **The lens:** 19 rungs of the batches 42d, 45 and 46, each with its first changes.
- **By hand:** a search for "P-204" in the plans' sections and the rungs' reports gives the same. A rung that follows a decision without naming it is in neither.
- **Answered.**

**9. What was done for speed?** (curator) `B --effect faster`
- **The lens:** 29 changes in 24 rungs.
- **By hand:** the study of the batches has 16 rungs of the kind "speed". 15 are in the answer. The 16th, 30/P, forks a call's arguments and stands under "other answer", since the order of evaluation changed. The lens has nine more, whose main matter was another.
- **Answered in part:** it says what was made faster and seldom by how much. The times stand in the reports.

**10. What can one write since December that did not exist before?** (curator) `B --effect new --from 2026-12`
- **The lens:** 17 changes: the 8- and 16-bit integers, saturating operators, the checked shift, averages and bounds, `drandom`, `ℤ32`, three members of String, and others.
- **By hand:** the names that `FortressLibrary.fsi` declares today and did not on 30 November, taken by a script: 16 bounds such as `ZZ8_MAX`, four getters into the small integers, the two averages, `<<<`, the four `BOX` operators, `MINNUMMAX` and `MINMAXNUM`, `drandom` and `drandomZZ32`, `backto`, `before`, `lastIndexOf`: all in the answer. Two stand under another effect: `CONVERSE`, the new name of `INVERSE`, as "gone" (41/P), and `asExprString` of a comparison as "other answer" (42d/V).
- **Answered.** What runs now for the first time is another question, `--effect runs`, with 545 changes since August.
