<!-- The post-batch review of climb batch 44b, run 2 of `coordinator/CLIMB-BATCH-44.md`, ten repairs, all landed: a section for the curator, what to do before climb batch 45 starts, the two red lines and what would have caught them before the gate, the gather's third round, the landing against the decisions, the places that decide one thing twice, the run's twelve hours, the cost, the skills' false sentences, the routing check, and the list for the next planning. -->
<!-- Base `04d3f8648b`, base build `/home/user/fortress-base44b`; run `wf_3cc86150-4f0`, 03:08:51 to 15:14:10 UTC on 2026-12-24, stopped by a judge at 13:17:44 and resumed at 13:25:39. Landed on `main` as `211f87a304` to `8e093244db`, pushed with no hold. Kinds: (o) observed, a command's output, a file's time or a transcript; (c) read in the code or a text of the tree; (h) read in the record; (i) inferred. This review built nothing and ran no test. It ran the class check over three folders that the gate kept, which loads and runs nothing of them. Tokens are writes only (input plus cache creation, one count for each message id). -->

# Climb batch 44b: ten of ten repairs landed, sound; one rung broke two kinds of valid program, and a search for one word would have shown both

## For the curator

**All ten repairs are in, and every test passes.** I found no fault in the landed code that has to be mended before the next batch. One tool now writes a file that the compiler refuses; that comes below.

**What changed for a program**

- A pair prints as a pair, also when it is compiled. Before, a compiled program could print only half of it.
- Six kinds of valid programs that died when compiled now run. One is a matrix filled with one number.
- Two numbers are equal when their values are equal, exactly, whatever their types. Three equals three point zero.
- Your own type may be called Character, Boolean or FlatString.
- Fourteen kinds of wrong programs are refused, where they ran on or died later. A crate of strings no longer passes for a crate of integers. An object that forgets a field that it inherits is refused.
- microGPT is as fast as before when it is compiled. Under the interpreter its three checks took two and a half minutes, over your two. The old code took nearly as long in the same quarter of an hour, so most of it is the machine. Whether a small part is ours, nobody has measured.

**What the two ways to run a program still do differently**

- Compiled, five kinds of program give a wrong answer without an error. In all five the compiler runs the wrong one of several methods. An example: an object runs a method that its parent had replaced. The probe session is building the one plan that should mend them together. Tonight's batch does not.
- Under the interpreter, setting an object's field to the empty value from outside does nothing, without a word.
- About twenty more kinds of valid program run under the interpreter and are refused or die when compiled. Tonight's batch takes fifteen of them.

The batch wrote down 43 new gaps and closed 41. Most of the new ones are older than this batch, and somebody saw them for the first time.

**Decided without you.** One word turns any of them round.

1. A number written beside a value takes the value's type, also in a function that takes anything. In `print` each number stands by itself.
2. Equality between two number types goes by the exact value.
3. One function may not serve two interfaces at once.
4. A method of a type hides a variable of the same name around the type.
5. A field of an object that can change can be set from outside, without the word `settable`. The Sun team had built it so in 2008, and the specification now says it.
6. A setter that names no result gives the empty value.
7. The interpreter refuses an `override` whose result does not fit the method that it overrides.
8. In a `typecase`, the name in a branch has the narrower of the two types.
9. Two names cannot be set from an `if` whose two pairs have unlike types. What they should be is a question on file for you.
10. The compiler refuses two rare calls of a method. One ran the wrong method before, and the other died.
11. Two test programs of the Sun team have one changed line each, since they left out a field. They still test what they tested.

**What went wrong on the way.** The run took twelve hours, not seven. The big test at its end was red twice. One of the ten repairs had broken two kinds of valid program. Three and a half hours went into that. Both were in our own tests, and a search for one word, `where`, would have found them in two minutes. The judge had already written the repair of the second one, but a rule of ours allowed only one repair, so the run stopped. After your word that everything broken gets repaired, that rule went, and the run went on and landed.

**One thing for tonight.** The command `fortress api` writes the interface of a program for you. For a program that you can also run, the compiler now refuses what it writes. The repair is known and small. It stands in reserve for tonight's batch, and I would take it in.

## 1. Before climb batch 45 starts

1. **Take rung F's first step into the run** (R-1227). `fortress api P.fss` writes `run(): ()` into the api of a component that exports `Executable` too, and since rung E the check refuses that component, 'Multiple declarations: {(ApiRun.run,Executable.run)}' (h, `RECORD.md`, "The record's own runs"); before, it compiled (h, rung E's `REPORT.md`, "Defects"). The command is the one that the specification teaches (`Specification/preliminaries/overview.tex`, "Automatic Generation of APIs"). `ApiMaker.java` is in no other rung (c).
2. **One sentence more in "What every agent reads first".** "When a step changes what the compiler writes or refuses at a construct, compile and run each gated program that holds the construct: find them by a search of `compiler_tests/`, `one_library_tests/` and the list of the gate's step 7, also for a finished patch." Section 2 has the ground. Rungs V, U, T and Q, and E if it comes, change such places.

## 2. The two red lines

**What they were** (o). `one_library_tests/CondExtendInheritedMember` stopped the code generator. `tests/XXXWhereVariableObjectWalk`, on step 7's list, compiled and died. Both ran on the base. Both come from rung G's first step alone, by which a dotted call on a value of a type variable goes to the class of the variable's bound (c): once the code generator did not know the bound, once no class has the bound's name.

**Could they have been caught before the gate? Yes, both, at three places.** 32 gated programs hold a `where` clause with a brace or a bracket after it, 8 of `one_library_tests/` and 24 on step 7's list, and the two are among them (o, `grep`). At the pace of the gather's runs, 96 programs of step 7 in 5 min 22 s, that is about two minutes (i).

1. **The probe.** Its patch dropped the old way out, since "the checker finds a method on a type variable only through its bounds ... the same bounds that the code generator reads". That was read, not run. Its report says "Not run: a whole suite, step 7" (h, `perf-probes/dying-programs/REPORT.md:23`, `:105`).
2. **The rung.** The batch's record said "Checks left ... Nothing else of 1 to 3", and `rung-patch.md` tells the worker to run nothing that the probe ran. So the 107 neighbouring tests were chosen for `typecase` names, tuples, operators, assumptions and narrowed methods, and none for a call on a type variable. The skeptic chose by `typecase`, `comprises`, `self` and `try` (o). No agent of the rung ever named either program (o, a search of both transcripts). Yet the report says "none refuses a program of the library, a test, a demo or microGPT".
3. **The gather met the same fault at 09:55.** A third program, `WhereBoundCoercionWalk`, stopped in the method where the first red line stops, `CodeGen.typeVariableMethodOwner`, for want of the same kind of bound: "Can't find the owner of area among the conjuncts of AND(Object)". The gather mended that one member and added to its lists the programs that hold `coerce` and `where` both, 15 tests. With `where` alone it would have had the two (o).

**The small thing** is therefore no new stage. It is the word by which the programs are chosen: the construct, not the case in hand.

A second way, by machine: the class check could refuse a class name in a template that holds a name which is none of the template's own parameters, as `X⟦n⟧` in the code of `W⟦U⟧`. That is the second red line, R-1743 and R-867, seen without a run (i, from the bytecode in `JUDGE-gate.md`). The class check as it is finds nothing here: it says itself that it does not see a cast that fails.

**What they cost** (o)

| From | Time | Written | What |
|---|---|---|---|
| 11:05 | beside the gate | 0.33M | the review's judge |
| 11:35 | 33 min | 0.49M | the first repair |
| 12:08 | 60 min | 0.16M | the second gate, red by the line that nobody had ruled on |
| 13:08 | 10 min | 0.20M | the gate's judge, "stop" |
| 13:18 | 8 min | | the run stands; the workflow is changed at the curator's word |
| 13:26 | 5 min | 0.18M | the judge again, "repair" |
| 13:30 | 22 min | 0.34M | the second repair |
| 13:53 | 72 min | 0.17M | the third gate, green |

- **In all 3 h 29 min and 1.87M.** A green first gate would have landed at about 11:45.
- **The line without a ruling: 1 h 56 min and 0.89M of it.** The review's judge ruled on the review's findings, and the gate reached that line at 11:14:41, a minute before the judge ended. The repair got both lines. Its role's file forbade it the second, and it said so honestly. `2117e98153` has ended that: such a repair takes on the gate's lines too.
- **The "stop": 13 minutes and 0.18M.** The judge had written the repair and ruled `stop` by the letter of `judge-tree.md`. The second launch found its six instructions good.
- **The repairs were worth their time.** The review found a second place of the fault that no test held, a generic method in a type with a `where` clause. The first repair also ended an old endless recursion, at an overload of a conditional parent's method. The second found, by a run on the base, that the ruling would have refused programs that are valid (`REPAIR-gate.md`).

**One sentence of the record is not so.** `JUDGE-gate.md`, "What each side had right", says that the run on rung G's own tree showed every listed program kept, and that "the program fell on the merged tree". The rung ran 4 programs of the list and its skeptic 99, all with a `typecase` or a `try` (o). The red line's program has neither, and it needs no other rung's change to fall (c).

## 3. The gather's third round

**Built three times, tested three times** (o).

| Round | Build | Tests | Found |
|---|---|---|---|
| 09:38 | 4 min | 9 min | two pairs of rungs that contradict each other, A with G and Z with G |
| 09:56 | 4 min | 8 min | a fault in its own first repair |
| 10:09 | 3 min 30 s | 10 min | nothing: 284, 127 and 96 cases and 31 programs, all right |

- **The first two rounds paid for themselves.** Each contradiction would have been a red line of the gate.
- **Of the third round, the build and the skeptics' programs were needed,** about 6 minutes: the gate runs no program of a skeptic. The other 8 minutes were the gate's own tests, on the code that the gate then ran whole.
- **It is the right effort on the wrong list.** The same minutes on the programs with a `where` clause would have saved the two repairs. `gather.md` asks for neither: it says nothing of what to run after a mend. The list has the sentence.

## 4. What landed against the decisions

**As decided** (c, h): P-165 and P-173 in the words of the curator's answers to items 714 and 713; P-190, the run-time classes' types are known by the api that declares them and no longer by their bare name; P-204, section 5; P-79, no line of microGPT touched; P-148, 15 pairs of timings of the checker; the largest rise is B's, 134 to 163 s of processor time, whose library is larger, and no pair shows a multiple. The specification's changes are the rules that the rungs built, each with its entry.

**The team's code** (P-210). `DesugaringVisitor.forFnRefOnly` went; its idea stands in the comment on `forVarRefOnly`. The note "BUG HERE" on the guess at a type variable went with the guess. The gate's repair brought back what the guess did, for the one bound that no class has, and says why. The two lines that keep every raised exception stay as a comment.

**The team's tests, before and after:** `compiler_tests/VarianceTest7.fss:19`, `object Impl[\T\](x: T)` is `(my: T)`; `VarianceTest8.fss:20`, the new line `setter my(x: T): () = ()`. Both objects had left out the field that their trait declares.

**The checker count is 0 and the distance is 0,** as before; no row is new or risen.

**One loud failure has become a quiet wrong answer.** `g(1, 2)` beside `g(p: Any)` and `g(p: (NN32, NN32))` stopped the compile; since rung P it runs the first, where the rule on numerals asks for the second. Walk does so too (R-1705). It has a row and no rung.

**What stays unlike on the two paths, of the batch's 43 new rows:** climb batch 45 takes 23. Without an error, compiled: R-1726, R-1729, R-1740, R-1741, and from run 1 R-1688; under walk R-1704 and R-1736, and R-1728, which climb batch 45 takes.

**The class check** (o) over the one library, the prelude and one microGPT folder with programs of step 7: nothing new. Known: R-1698 six times, R-1696 four. I did not run the three programs whose run-time classes it can read too.

## 5. One decision in several places

**Made one:** the bounds inside a type (`STypesUtil.analyzerInside`, for four places); the nearest supertype that a class has (`nearestSupertypesNot`, for two reasons); the bridge that makes a tuple; the cast after a cell's read; the export check's six tables of names.

**Added, each read** (c):

1. **At which type a `typecase` name is held.** The checker's `Misc.heldBelow` (`:280`) repeats what the code generator's `clauseNameType` (`CodeGen.java:3619`) decides, and its comment says so. If one changes alone, a program compiles and fails its verification. Climb batch 45's rung T edits `met`, which stands on it, and J the type of a `typecase`.
2. **Whether a type is an interface for the JVM.** `CodeGen.isInterface` (`:9661`, new) asks by the descriptor's text, `methodCall` (`:696`) by the type and its api, and the class loader once more by the class file.
3. **How a dotted call on a type variable is written.** It has a second exit now, `invokeinterface` on the variable's own class (`:9030`), beside `methodCall`.
4. **A type's static parameters at the bounds that hold inside it:** `STypesUtil.atBoundsInScope` (`:549`, new, by name and place) and `OverloadingChecker.checkProvider` (`:679`, by name).

## 6. The run

**12 h 05 min, planned at 7** (o).

| Stage | Time | |
|---|---|---|
| the rungs | 6 h 25 min | four lanes, 97 % full; 149 minutes of a lane for each rung, planned 120 |
| the gather | 51 min | |
| the first gate | 70 min | record, review and judge beside it, done in 51 |
| repairs, judges and two gates | 3 h 29 min | section 2 |
| the landing | 10 min | |

Three quarters of an agent's time in the rungs went by in its own builds and tests, at a load of up to 22 on four processors. More lanes would not have helped.

| `batch-measures.py` | 42d | 43 | 44 | 44b |
|---|---|---|---|---|
| Landed rungs | 11 | 6 | 3 | 10 |
| Written (without refills) | 35.26M (15.2M) | 7.13M (5.76M) | 5.63M | 14.35M (12.64M) |
| For each landed rung | 3.21M (1.38M) | 1.19M (0.96M) | 1.88M | 1.44M (1.26M) |
| Rows closed, opened | 24, 32 | 15, 9 | 18, 2 | 41, 43 |

- **By role:** rungs 5.42M, skeptics 4.76M, the merged tree's repairs 0.83M and judges 0.71M, record 0.75M, review 0.63M, three gates 0.51M, gather 0.44M, landing 0.24M, disk 0.07M. No rung was sent back.
- **1.71M went into four conversations written again,** rungs W and K, skeptics B and W. One was a command of ten minutes in the foreground. Three were a wait in one message with a command of 65 to 151 seconds: 240 seconds more, and the five minutes were over. The guard in `wait.sh` knows only a wait after a wait.
- **The skeptics mended 19 faults in the code,** and none was contested (h). Two gave a wrong answer without an error: a comparison that rung B had made `false`, and a Java null in the place of the void value (P).
- **The briefing:** all 20 agents that had one read it, at their 11th to 18th call.
- **Measured again:** the count stage's time on the same base, 15 times, by eight workers and seven skeptics. Seven of the pairs repeat one that the worker had just taken.
- **The gate's times:** `testFast` 22, 16 and 18 min; `testSystem` 9, 8 and 8; step 7 about 11 min 30 s; the count stage 8 min 22 s, of the 15 minutes that were its limit before run 1's review. No line `SLOW`.
- **microGPT.** Compiled, 73 s for the APL program, 56 for C4 and 120 for C5. In the first gate the APL program took 264 s, and 77 and 73 in the next two, so that is the machine. Under walk 151 s against 142 for the base; the second steps read 1.15, 1.05 and 1.26 times the base's, one pair each. A place that could cost is `NonPrimitive.atValuesBeside`, new, asked at each call of a Fortress function under walk (c).

**Misses, by kind,** numbered on from `batch-44-review.md`'s 1758. 1759, a finished patch's claim that was read and not run, and a brief that let nobody run it. 1760, a fault mended at one member where the message fits a family (the gather). 1761, a red line without a ruling. 1762, a stop by the letter of a role's file, with the repair in hand. 1763, a judge's sentence on a run that was not made. 1764, a refusal that lands before the tool that writes the refused text is mended. 1761 and 1762 have their cure on `main`.

## 7. The cost, in three spans

`spend.py`'s count, each transcript where it last changed; the coordinator's own is apart (o).

- **The landing work of the batch before: none.** One record landing is owed for three runs, climb batch 43's, 44 and 44b.
- **The preparation, 03:00:32 to 03:08:51: 0.19M,** run 1's landing agent. Run 2's own preparation stands in `batch-44-review.md`, section 7.
- **The run, 03:08:51 to 15:14:10: 38.3M.** The run itself 14.1M, 14.35M with its last agent. The workbench and the studies of the conversation 11.8M; the designs of a memory, with the harvest of the curator's words, 7.1M; the probe of the names and the clean-up's list, for climb batch 45, 2.8M; the skills 0.9M; run 1's review 0.7M; the rest 0.9M. The coordinator 1.4M.

## 8. The skills' false sentences

**None of the 15 lines of `RECORD.md`, "The skill's sentences that the rungs make false", has been taken over yet** (o). They hold as the record gives them. Beside them, in `fortress-repo`:

1. `SKILL.md:137`: "`x = 0.1` must be `true` for `x: RR32 = 0.1`, but both paths answer `false` (R-1628)". Closed by climb batch 43; the record names the same sentence in `revival-changes.md` alone.
2. `references/tests-writing.md:32`: `assert(x, y, msg)` compares a type without an `=` of its own "by `SEQV`". Two numbers of the library compare by their exact values now.
3. `references/compiler.md:91`, on `where`-clause variables, says what dies for a function's own. A type's own is new: a generic method that only the variable's trait declares is refused (R-1742), and a call whose static argument is the variable dies at load (R-1743). Other calls on such a value run.

Still there from `batch-44-review.md`, section 8: `interpreter.md:203`, `tests-running.md:132`, and `compiler.md:261`, whose "80 to 240 seconds" was 502 in this gate.

In the coordinator's files I found no sentence that the run made false: `2117e98153` and `4f72c3fb33` changed those that it had.

## 9. The routing check

- **Step 1:** the section at the head. **Step 1a:** no base build of `8e093244db` stands; climb batch 45's will be of a later head and serves.
- **PLAN:** line 130, the batch's own, and line 13, "Next", go to `PLAN-history.md`; so do 183 (R-1495) and 214 (P). Lines that name a closed row: the record lists them with the text around each. R-1683, R-1685, R-1687 to R-1689, R-1693 to R-1698 have no line, as the last review said. Of these climb batch 45's record gives R-1687, R-1688 and R-1695 to R-1697 to the probe session's plan of a class's methods. R-1683, R-1685, R-1689, R-1693, R-1694 and R-1698 have no place at all.
- **Review queue:** 713 and 714 close; their answers stand in P-173 and P-165. The new question is filed, on R-1713. 180 (R-757) is still owed from run 1.
- **FACTS:** 508 to 518 entries, 891,047 to 916,728 characters. F-53 and F-240 hold this gate's values. **The ledger:** `landing-check fe14959283` prints 'no finding'; 45 rows more, two of them, R-1744 and R-1745, from the cleaning of the specification, not of this run.
- **`rungs.csv`:** ten rows owed, W, B, G, A, F, Z, M, E and P at phase 4, K at 6; and run 1's three, C and J at 6, D at 4.
- **`tools/link-check/known.tsv`:** the lines of R-1603 and R-1495 go.
- **`JUDGE-gate.md`:** the sentence of section 2.

## 10. What I did not do

- I ran no program. That `fortress api`'s output compiled before is rung E's word, and that rung G's own tree would have been red rests on reading.
- I read the changes of the source and of the library in their diffs, and of the 311 changed test files only those named here.
- I took the skeptics' repairs as the merged review checked them, one by one, each with its failing run.

## The list for the next planning

From this run alone, less what climb batch 45's record holds. The rows that it takes, or leaves out with a reason, are not repeated.

**Ready, no rung needed**

1. **`gather.md`, "Then", a step after the build:** "After a mend of yours, run on the merged code the tests that failed, those that you changed, the programs of the skeptics, and each gated program that holds the construct of your mend, found by a search. The gate runs the rest."
2. **`rung-patch.md` and the record's paragraph "Checks left":** a finished patch that changes what the compiler writes at a construct names the search and its programs, run or still to run.
3. **`skeptic.md`:** no second pair of timings of the count stage where the worker's stands and the checker has not changed since.
4. **`wait.sh` in one message with a long command.** Three of 20 agents lost their cache so, 1.39M. The tool cannot see it today. A look at whether the call's own start can be handed to it.

**Ready, small**

5. **The class check: a name in a template that is none of its parameters** (section 2), after climb batch 45's rung N, which gives the tool the names as values. Its first run says how many forms of R-867, R-869, R-1742 and R-1743 the gated programs hold.
6. **R-1705,** the quiet wrong choice of section 4, both paths, with R-1558.
7. **R-1717,** a written reference to one of several generic functions dies compiled. The branch without static arguments has the way.
8. **R-1736,** a numeral at a function value under walk.

**A look first**

9. **Walk's time on microGPT** (section 6): new against old, pairs in turn, one JVM each, by P-206. If the ratio stays above 1.05, look at `atValuesBeside`.
10. **One place for the type of a `typecase` name** (section 5, 1), after J: the checker writes it into the tree and the code generator reads it.
11. **One answer to "is this an interface for the JVM"** (section 5, 2 and 3), after the plan of a class's methods.
12. **The bounds inside a type, one reader** (section 5, 4). R-1741's repair would change it.
