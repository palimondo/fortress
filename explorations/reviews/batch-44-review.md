<!-- The post-batch review of climb batch 44, run 1 of `coordinator/CLIMB-BATCH-44.md`, three rungs of finished patches (C, the disk caches as the team's store of components; J, a compile leaves nothing for the next one, and the gate's last step in one JVM; D, the checker's choice of a call's declaration as a module whose answers are kept), all landed: a page for the chat, the landing against the decisions, the places that decide one thing twice, microGPT's two numbers explained, the class check, the run's five and a half hours stage by stage, the cost in two spans, the skill's false sentences, the routing check, and the list for the next planning. -->
<!-- Base `5f8704a944`, base build `/home/user/fortress-base44`; run `wf_74279671-fdb`, launched at 21:30:39 UTC on 2026-12-23. Landed on `main` as C `7ab68ae34c`, J `29a40812a8`, D `a753eff0a0`, the gather's `bcaa53be28`, the record `7fb220b09a` to `3db9439863`, the review's corrections `c1630e4740`, the gate judge's ruling `b5e10b0b26`, the gate's tables `b4db3ba6be` and a note `71839ed1d2` (03:00:32 UTC on 2026-12-24), pushed with no hold. Kinds: (o) observed, a command's output, a file's time or a transcript; (c) read in the code or a text of the tree; (h) read in the record; (i) inferred. This review ran no build, no suite and no stage. It ran the class check, which starts each of microGPT's three quick programs once, and timed nothing. Tokens are writes only (input plus cache creation, one count for each message id). -->

# Climb batch 44, run 1: three of three rungs landed, sound; one limit of the gate to raise before the next gate

## The page for the chat

**What landed**

- **The caches (C).** `fortress run` runs the program that was compiled last. A kept result is found by what it was made from, never by a date. A linked program keeps the library of its link.
- **One compile after another (J).** A program compiles the same after a thousand others as alone. So the gate's last step compiles its programs in one process: 10 minutes, where it took 48.
- **The checker (D)** answers once which declaration a call runs. `RationalTest` compiles in 4.3 s in that step, where it took 34.

18 known gaps are closed and 2 opened. The gate ran 4,649 tests and has one red line, a demo at its time limit, which the gate's judge cleared.

**No fault that run 2's rungs would build on.** I found none in the code, and the class check finds nothing new.

**What is wrong or owed**

1. **The checker's count can turn run 2's gate red by its time alone.** It took 756 s of the 900 that it is allowed, at the lowest share beside `testSystem`. A stop there reads as "no total", which is red. It is the fault of the demo's limit once more. The place: `tools/checker-count/run.sh:107`.
2. **Twelve gaps found on 23 December have no place in the plan.** Most of them stop valid programs, and one runs the wrong method in silence (R-1688).
3. **The one question filed for the curator holds half of its case** (section 3, finding 3).

**microGPT is as fast as before.** The 780 ms are the first second of the gate's step 7, which began 1.03 s before that program ended. Section 5 has both numbers.

**The run** took 5 h 30 min where 3 were planned, and 5.6M tokens where 4M were. One hour went to the demo's limit, 50 minutes to one skeptic working alone.

## 1. What landed against the decisions

- **P-211, an incremental build that is right by design: as decided** (c, h). An entry's name holds the hash of its sources, of every interface below them, of the Java classes, the compiler and the library. Both libraries made from nothing equal the incremental ones, 4,061 class files (o, the gate). Code made from kept trees equals code from fresh checks, 717 and 443 jars (h).
- **P-181, the order of declarations never decides: nearer.** J puts seven lists in the order of the declarations or of their names, and gives an inference variable a number for its hash. One call that the order decides is left, R-1700.
- **P-204, one place for each decision: as decided,** for the choice of a declaration and for another component's inside. Section 2 has what was added.
- **P-210, the team's code: as decided.** One file is renamed. The code that judged by dates went, and its idea stands in the store. Four pieces without a caller stay, named in C's report.
- **P-190, P-193, P-198, P-209:** no library function is named, no layout shows, nothing is keyed to microGPT, and no program answers differently on the two paths than before (c).

**What a program or a command now does otherwise,** all reported by the rungs:

| What | Before | Now |
|---|---|---|
| a linked program, after its library is compiled again | the new library | the library of its link |
| `touch`, then `compile` | compiles | does nothing |
| `typecheck`, then `compile` | wrote no jar | compiles |
| an overloaded function of five versions or more, passed to a generic one | accepted or refused by chance | always the same verdict |
| an ill-formed type inside another expression | sometimes a second, equal error around it | that second error can be missing, 62 of 3,289 |

**The skeptics earned their time.** The patches were built, tested and rehearsed on one tree, and a Fable reviewer had read their plan. The rungs still found thirteen faults in them or left by them: C's worker 2 and skeptic 4, J's 1 and 3, D's 2 and 1 (h). Some were silent, as a wrong declaration chosen (D), a verdict drawn by the JVM's hashes (J) and a program that ran with another library after a refused link (C). Programs written to break the patch found them, not the suites. No repair was contested.

## 2. One decision in several places

**Made one:** which declaration a call runs (`DeclarationChoice`); whether a kept result holds (`Fingerprint`); the road to another component's inside (`FortressRepository.facts`); how the checker keeps an answer (`TypeAnalyzer.kept`); the caches folder, whose rule stood in two scripts and stands in one, beside the Java.

**Added.** None chooses a representation, a dispatch arm or a rewrite of the class loader. Each is read (c):

1. **The order of declarations, a fourth time.** `STypesUtil.declaredBefore` (`:66`, new, J) says for a function what `Functionals.declaredBefore` (`:1981`) says for an overloading. `CodeGen.PLACE_ORDER` (`:1411`) and `DeclarationChoice`'s `place` say it too, by the file's whole path where the first two go by its name alone. So two of them can disagree for files in two folders.
2. **What an opened type is.** `GraphRepository.namesOpenedType` (`:689`, new, C) looks for a `#` in the name, as `KindEnv.lookupOpened` (`:247`) and `Formula.isOpenedSize` do.
3. **Tuples, element by element.** `CoercionOracle.byElement` (new, D) says when one tuple is below, beside or convertible to another. `TypeAnalyzer` and `checkCoercionTuple` say it already. They agree today. Rung A of run 2 edits that file.
4. **What the choice of a declaration reads.** `CallRules` asks, and `QuestionShape` lists it again as the key of the kept answer. Two reads were missing at first. The skill warns of it now.
5. **What decides a compile's result.** `Shell.settings()` lists the switches by hand. Two kinds are left out: `fortress.analyzer.*`, which FACTS names, and `fortress.disable.contravariance`, which changes the code (`OverloadSet.java:1344`) and which nobody names.

**On the fifth:** should the checker's switches go into the name? Yes. They change no answer by design, so no wrong result follows. But a check with a switch turned off finds the old entry, checks nothing and exits 0 (o, `RECORD.md`, "The review's runs"). A check that checks nothing should not look like one that passed.

## 3. Findings, by what each needs

**Before run 2's gate**

1. **The count stage's limit.** Its JVM ran from 01:09:12.6 to 01:21:48.2, 756 s (o, the files' times), under `timeout -k 10 900` (c). It used 160 s of processor in twelve minutes (o, the gate's agent). At its limit `checker-count/run.sh` writes no table, and the gate's comparison calls that NO TOTAL. The other steps beside the suites have room: the distance 587 s of 5,400, microGPT's longest program 113 s with 900 for each command.

**The record**

2. **Rows with no line on PLAN and in no rung of run 2:** R-1683 and R-1685 (the linker), R-1692 (walk hangs at an import of an operator), R-1695, R-1696 and R-1697 (compiled, methods without a body or of the wrong component), R-1698 (the prelude's `Boolean`). **Five more stand only in the batch's text, as left out of a rung:** R-1687, R-1688 and R-1689 (G), R-1693 (F) and R-1694 (A). R-1688 is a silent wrong choice: compiled, a call at the supertrait's type runs a subtrait's generic method outside its bound. All twelve are of 23 December, from the probe of the dying programs, the study of the repository's code, the study of `=` and the class check (o, a count over PLAN and the batch's text).
3. **J.skeptic.1, the fork on `give(hh, true)`,** gives "refused" as its default and P-48 as the ground for the other way. The chapter's own rule is stronger, and it cuts both ways. A type parameter that a parameter mentions other than as its whole type "is fixed by the argument at that position" (`Specification/basic/inference.tex`, "The Static Arguments of a Call"). So `f` fixes `U`: `give(hh, true)` runs at the second `hh`, and `give(one, true)`, which compiles today at `U = OR(ZZ32, Boolean)`, is refused (c, i). The union is wrong by P-48 too, and no row holds it. The entry needs both halves.
4. **"An entry holds no path of its tree"** (C's lines for the skill, `RECORD.md:178`) is false of walk's entries. The name of a parameter written `_` holds its file's whole path: 10 of the 298 files in this tree's `interpreter_cache` (o; `compiler/WellKnownNames.java:169`). The compiled path's hold none, 0 of 186 and 0 of 112 files. No harm is known: nothing refers to such a name.
5. **F-589** needs `fortress.disable.contravariance` among its limits.
6. **F-240's title** gives 758 s and 587 s as the stages' times. They are those of the lowest share. The numbers to plan with are climb batch 43's, 106 and 160 s.

**For the coordinator's practice**

7. **The demo's limit was known.** `CLIMB-BATCH-43.md:49` says that `Generator2Demo` and `BirdCount1z` hit the 600 s and ended with 2,400. The gate then got its demos, for the first time at the lowest share. Nobody joined the two. A step that moves to a lower share needs its limits looked at in the same change. Finding 1 is what is left of it.
8. **The class check reads too little.** Over a gate's folders it sees the libraries and three programs. The programs of step 7 and of the compiled suites hold the odd constructs, and the gate deletes them. The tool's README says where to look: between `testFast` and `testSystem`. `SUITE_KEEP=1` keeps step 7's.
9. **"Finished patch" is no measure of time** where the patch changes what the compiler remembers. These three cost 24 to 82 minutes for the worker and 56 to 105 for the skeptic.

**Misses, by kind,** numbered on from `batch-43-review.md`'s 1752. 1753, a limit known to be too short, not passed on (the demo). 1754, a step slowed by design under an old limit (the count). 1755, new rows without a line of work. 1756, a fork filed with half its case. 1757, three rungs on four lanes, which the curator saw first and which the skill now covers. 1758, a tool that a change breaks and the rung's points do not name (the byte oracle, found by the skeptic).

## 4. The class check

`link-check` over what the gate kept (o). Nothing is new, so nothing goes beyond `known.tsv`.

| Read | Classes | New | Known |
|---|---|---|---|
| the one library | 2,340 | none | none |
| the compiler's prelude | 495 | none | R-1698 six times |
| C4, with the classes that its run made | 6,126 | none | R-339, R-1603, R-1695, R-1696, R-1697, 48 in all |
| the APL program, the same | 6,452 | none | the same five, 48 |
| C5, the same | 5,367 | none | the same five and R-1623, 55 |

- 13,000 to 16,000 uses in each of the last three are "not checked": instances that no run made.
- **The next run of it** should find the 36 cases of R-1603 gone, if rung G lands.
- What it did not read: the compiled suites and step 7's programs (finding 8).

## 5. microGPT's two numbers

### Compiled, C5's second step at 780 ms: the gate's step 7 began in it

- **The code is the same.** The class files of the three programs' own components, and of `FortressLibrary`, equal the last landing's byte for byte. In the other library jars 64 classes differ: 63 of `FortressBuiltin`, where 90 numerals are constants now and not a lookup in a field, and one of `List`, by the number in an opened type's name (o). They are in `NN32`, `RR32`, `Boolean`, `Char` and the functions on characters, not in `RR64`, `ZZ32` or the arrays. None of the Java classes that hold values or natives differs, and of the class loader's package only `ByteCodeWriter` (o).
- **The moment explains it.** The program's log ends at 01:26:12.03. Step 7 began at 01:26:11.00: it copies two caches folders and starts its first compilers (o, the files' times; c). The second step's 780 ms lie in that second. The first step, just before, took 1,486 ms, as at the last landing (1,459).
- **The judge's runs agree:** the two gates' binaries in turn on a free machine, 142, 184, 159 and 133 ms new against 172, 183, 174 and 123 old (h).

### Compiled, C4's 272 ms against 150

The same class files. It ran at a load of 6.9, at the lowest share, beside `testSpecData`. The judge's ten pairs have a median of 159 ms on both (h).

### Under walk, C4's second step at 1.30 times the base's: one pair, and the next one is the other way

- **Of the interpreter's 759 class files one differs,** `ComponentWrapper`, which reads and writes the kept trees at the start. Of the syntax tree's 1,075, the natives' 36 and the values' 93, none (o).
- **The trees that walk interprets are the same,** 20 for C4, 24 for the APL program and 20 for C5, but for the folder's name of finding 4 (o).
- **The whole run took no longer,** 39 s against 40, and the other two programs' second steps read 0.91 and 0.99. The judge's own pair for C4 gives 4.8 s new against 5.2 s old (o, its logs).

So no code is at fault in either, and I timed nothing. What would keep the question from coming back: the compiled check ends before step 7 begins, or its line says what started beside it.

## 6. The run: five and a half hours

### The stages (o)

| Stage | From | Time | What ran |
|---|---|---|---|
| the rungs | 21:30 | 2 h 59 min | three lanes of four until 23:19, two until 23:39, one until 00:29 |
| the gather | 00:29 | 20 min | the build, then one program for 8 min |
| the gate: suites to step 7 | 00:49 | 47 min | the machine full |
| the gate: the rest of the demos | 01:36 | 17 min | two programs, 40 % of the machine idle |
| the gate: the demo again, a probe | 01:53 | 19 min | one program |
| the gate's judge | 02:13 | 42 min | one program |
| the commit | 02:54 | 6 min | microGPT under walk, alone by rule |

| Rung | Worker | Skeptic | Written |
|---|---|---|---|
| C | 52 min | 56 min | 1.16M |
| J | 24 min | 105 min | 1.05M |
| D | 82 min | 97 min | 1.10M |

### Where the time went

- **The demo's limit: 61 minutes.** Ten for the second run, nine for the gate's probe, 42 for the judge. All three codes that the judge compared are equally slow at it.
- **D's skeptic alone: 50 minutes,** from 23:39. It found its defect at about 23:40, had it repaired at 23:53, and went on comparing old with new until 00:22. One program ran at a time on an empty machine. Before it, D's worker had spent 50 of its minutes on a check of its own, kept answers against fresh ones.
- **The demos after the suites: 17 minutes.** The jobs beside the suites go one after another and need 63 minutes, without the demo's second run. The suites, the atomic runs and step 7 need 46. So the jobs beside now set the gate's length.
- **The fourth lane stood empty** for the whole three hours. A fourth rung would not have shortened the run. It would have shortened run 2.
- About 2 h 20 min of the 5 h 30 had one or two programs of the run on the four processors. The load then was 1 to 3, other agents' work with it.
- Without the red line, and with the demos four at a time after step 7, the run is about 4 h 20 min (i). The plan's three hours left little room for the skeptics, who took longer than the workers.

### The gate's times (o)

| | batch 43 | batch 44 |
|---|---|---|
| step 7, whole | about 48 min | 10 min 22 s |
| the listed programs' compiles | 2,036 s for 409 | 155 s for 495 |
| compile of `RationalTest`, `NumberMixedEqualityWalk`, `SmallIntegerTypes` | 34, 13, 16 s | 4.3, 2.3, 3.8 s |
| the longest compile | 34 s | 7.6 s |
| `testFast` | 21 min 10 s | 18 min 26 s |
| `testSystem` | 6 min 40 s | 11 min 54 s |

**`testSystem` is not slower by the code** (i). Its tests took twice as long at the start of the run and 1.07 times at its end. A cost for each program would show to the end, and there it is under 0.1 s. The machine's own speed moved by 1.8 that night: a fixed loop of the judge's took 1.70 s and, minutes later, 0.92 (h).

### The measures

`batch-measures.py` on the run's folder (o). 13 agents, 5.63M written, no refill of an expired cache, no rung sent back.

| | 42c | 42d | 43 | 44 |
|---|---|---|---|---|
| Landed rungs | 11 | 11 | 6 | 3 |
| Written (without refills) | 13.80M | 35.26M (15.2M) | 7.13M (5.76M) | 5.63M |
| For each landed rung | 1.25M | 3.21M (1.38M) | 1.19M (0.96M) | 1.88M |
| Rows closed, opened | 25, 31 | 24, 32 | 15, 9 | 18, 2 |

- **By role:** rungs 1.44M, skeptics 1.87M, review 0.64M, record 0.60M, gather 0.33M, judge 0.27M, gate 0.22M, commit 0.19M, disk 0.07M.
- **What is dear is what a run has once:** 2.3M for the gather, the record, the review, the gate and the landing, whether three rungs land or eleven.
- **Test first:** each rung showed the failure before its patch, 14 tests of C's, 10 of J's, D's refusals and its two repairs.
- **Measured again:** little. Whole runs of the count stage: J's skeptic on both codes, D's on its own, C's for its change of the stage, and the gate's.

## 7. The cost, in two spans

`spend.py`'s count, each transcript where it last changed; the coordinator's own is apart (o). The landing work of climb batch 43 has not run, so there is no first span.

**The preparation, 09:46:20 to 21:30:39 on 12-23: 28.8M.**

- This run's patches 11.9M: why `RationalTest` compiles so slowly 4.9M, the two cache designs compared 4.8M, the caches from the team's design 2.2M. With the batch's reviews and the scouts of the curator's words, 1.1M more.
- Other questions of the day: the workflow rebuilt 4.7M; the skills with their pages 2.9M; the points of the chat in no plan 2.0M; the team's unfinished pieces studied 1.9M.
- Climb batch 43's planner 2.2M, of it 1.7M written before the span, and its review and records 1.1M. The rest, 1.0M, is small.
- The coordinator 1.6M.

**The run, 21:30:39 to 03:00:32 on 12-24: 19.3M.**

- The run itself 5.4M, 5.63M with the transcripts of its first and last stage, which fall outside.
- The planner of both runs 4.4M, 3.2M of it written before the launch. The trial of step 7's queues, out of which J's patches came, 3.2M, all before it. The class check 1.7M, the same.
- `=` between two numbers 2.6M. The trial of run 2's repairs 1.1M. The skills 0.9M.
- The coordinator 0.4M.

So run 1's patches cost about 15M before the launch and 5.6M to land.

## 8. The skill's sentences that the landing makes false

`c3e6575a8d` changed those that C and J had listed. I read its changes beside the code that this review reads, and saw nothing wrong in them. Left over, in `fortress-repo`:

1. `references/interpreter.md:203`, on `mg-compiled.sh`: "It never compiles those files again. After you change the library or the compiler, give it a new `<work-dir>`". The script's own part still goes by whether the file is there. But the `link` that follows makes each library component again that the present sources and build ask for (c). A new folder is for the time, not for a right answer.
2. `references/tests-running.md:132`: `junit.sh` removes a test's entries, "So a link test and the run test that uses its jar pass in one call". They pass without it now (i).
3. `references/compiler.md:260`: the count stage takes "80 to 240 seconds, more under load". At the gate it is 756. Say so there, for whoever sets a limit.

**Rules of `RECORD.md` that no skill holds yet,** for the skill writer: `ledger.py close` for a unit-test method; `fortress.analyzer.answers.cache` with its two folders; `fortress.astio.logfile`; `fortress.autohome` for classes of another tree; that `ant testOnly` on `ComponentStoreJUTest` writes into the tree's own caches; `-debug repository 1`, and a `diff` of two `.fingerprint` files, which say why a unit was made again; that a static field of `ProjectProperties` is a property of every `.test` file. Beside them, the class check: no skill names it.

## 9. The routing check

- **Step 1:** the page above. **Step 1a:** the base build of the landed tree stands, `/home/user/fortress-base44b`.
- **Step 2, PLAN.** Its line on climb batch 44 (`:129`) goes to `PLAN-history.md`. With it go the first half of "The disk caches" (`:197`) and of "The checker's speed" (`:200`); their open rests stay. Lines that name a row closed now: `:63`, `:85`, `:87`, `:97`, `:189`, `:196`, `:236`, `:320`. New lines: finding 2's twelve rows. The fork at `:251` takes finding 3.
- **Step 2, the review queue.** Item 180 closes (R-757). Items 713 and 714 close with run 2.
- **Step 3, FACTS:** findings 5 and 6, and F-589 as section 2 decides. F-53, F-240 and F-283 are written. It grew from 876,641 to 890,926 characters, 501 to 508 entries (o).
- **POSITIONS:** P-211 and P-150 are written. No entry rests on a closed row.
- **The ledger:** `landing-check 5f8704a944` prints 'no finding' (o). 718 open rows at the base, 707 now. Owed: a row for the union of finding 3, after a run that shows what the program does.
- **Step 4:** section 8. **`rungs.csv`:** three rows owed, C and J at phase 6, D at phase 4.
- **The map:** `map/spec-to-implementation.md` names `Functionals.scala` for calls (`:211`, `:262`), where the choice is in `DeclarationChoice.scala` now. `tools/old-fortress.sh:8-9` still says that the caches hold the base build's paths.

## 10. What I did not do

- I built nothing and ran no suite, no stage and no test. For the runs of the rungs I rest on their reports, the merged review and the gate.
- I read C's repository classes, `FactsPublisher` and the numeral fold, D's `DeclarationChoice` and `KeptChoice` with their callers, and J's changes to the shared lists. Of J's tests and driver I read the driver.
- I did not run finding 3's programs. The record's own run shows the first compile.
- The session's process was stopped once, at 03:08 UTC, in the middle of the class check. I ran that program again from its start.

## For the curator

**Nothing needs you now.** One question is on file, and nothing waits for it.

**What is better since tonight**

- When you edit a program, compile it and run it, the new text runs. Before, an old one could.
- The type checker works out the answer to a question once. The slowest test program compiles in 4 seconds inside the test run, where it took 34.
- The last step of the test run takes 10 minutes, where it took 48.
- A program that you link stays as it is, also when the library under it changes, until you link it again. The Sun team wrote it so.

**microGPT is as fast as before.** One of the numbers of this test run looked five times slower. The program's own compiled code is the same, byte for byte, and what changed in the library is not in its arithmetic. Another job of the test run started in that very second. Run again on a free machine, old and new are equally fast.

**Why it took five and a half hours, not three.** A demo program hit its time limit of ten minutes on a slow machine, and finding out that nothing was wrong with it took an hour. That limit was known to be short and is now longer. I found a second one like it, for tonight's next test run, and told the coordinator. The checking of the three pieces also took longer than planned. It was worth it: it found thirteen faults, some of which would have given wrong results without a word.

**The question on file.** You have two versions of a function, and pass it to another function together with a value:

    hh(x: ZZ32): ZZ32 = 1
    hh(x: ZZ64): Boolean = true

    give[\T, U\](f: T -> U, y: U): U = y

    give(hh, true)

Today this compiles or not by which `hh` you wrote first. That has to go, by your rule that the order never decides. What should the answer be?

- **It runs, with the second `hh`,** the only one whose result is a `Boolean`. This is what our chapter on inference says to the letter: the function decides what `U` is, and the value must fit. The same sentence then refuses a call that compiles today: `give(one, true)`, where `one` gives a `ZZ32`.
- **It is refused,** and you write `give[\ZZ64, Boolean\](hh, true)`. This is the default on file.

I would first have somebody look how many programs of ours pass a value beside a function in this way. If none does, I would follow the chapter.

## The list for the next planning

From this run alone. The older list is in `PLAN.md`.

**Now, before run 2's gate**

1. **The count stage's 900 s,** `tools/checker-count/run.sh:107`: a limit against a hang, as the demos have it since tonight. One number.

**Ready**

2. **The checker's switches in the store's names** (section 2, 5): `Shell.settings()` and one test in `ComponentStoreJUTest`.
3. **R-1699,** `q: QQ = 1.0/3.0` refused on both paths. Its two expected failures stand, the text settles it, and the place is `STypeChecker.foldedQuotientAt`.
4. **R-1250,** a refused Java import that names the method, and the gated test of R-368's refusal, which J made possible.
5. **Two small ones of the caches:** the name of a `_` parameter without its folder (finding 4), and one question for "was this type opened" (section 2, 2).
6. **The gate's tail:** the demos four at a time once step 7 has ended, which should halve the 17 minutes of this gate; and microGPT's compiled check not across the start of step 7.
7. **The class check over the compiled suites and step 7's programs** (finding 8).

**A look or a probe first**

8. **Methods of a subtrait, compiled:** R-1688 first, the silent one, with R-1687, R-1695, R-1696 and R-1697, valid programs that die. A program shows each, and the rows name the places in the code generator. After run 2's rung G, whose R-1603 is their neighbour. Then R-1689, R-1693, and after rung A R-1694, a numeral in one branch's pair.
9. **R-1692,** walk's endless loop at `import PlusOf.{Foo, opr +}`: the cause first.
10. **One order of declarations** (section 2, 1). Two copies go by the file's name and two by its path, so the class files can change: the byte oracle beside it.
11. **Step 7 without clearing the folder between two programs.** Its ground is R-1130, which is closed with no commit traced. By P-211 the clearing goes. One run of the step shows whether a verdict changes. With it the other places of `workflow-redesign-2026-12-23/evidence/10-build/NOTES.md`, section 6: C has taken away the reason that several of them give, that an entry does not say which compiler made it.
12. **`run` checks that a program's parts fit,** with R-1610: PLAN has it, half a rung. After it the build need not empty the caches.
13. **The second error that can be missing** (`D.point.1`): the checker remembers a type with the place where it first met it (`TypeAnalyzer.pNorm`). Low.

**Waits on an answer**

14. **R-1700,** after the fork. Before it goes to the curator: a count of the calls in the library, the tests and the demos that pass a function beside a value of its result's type.
