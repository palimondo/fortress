<!-- The post-batch review of climb batch 45, run 1 of `coordinator/CLIMB-BATCH-45.md`, thirteen rungs, all landed: a section for the curator, two faults of the landed code with their rows and programs (a call that quietly runs the wrong function, and compiled programs that stop for good since the component store), the ten finished pieces of the probe session and whether to take all, the landing against the decisions, the places that decide one thing twice, the gate that ran whole again and its mend, microGPT's second step, the cost in three spans, the skills' false sentences, the routing check, and the list for the next planning. -->
<!-- Base `4b11603bae`, base build `/home/user/fortress-base45`; run `wf_07d73956-493`, 16:14 UTC on 2026-12-24 to 05:07 on 2026-12-25. Landed on `main` as `161dcd700a` to `7d41dbca5d`, pushed with no hold. Kinds: (o) observed, a command's output, a file's time or a transcript; (c) read in the code or a text of the tree; (h) read in the record; (i) inferred. The programs of this review stand at its end. I ran them on `main`'s build of the landed code, on the base build, on `7ab68ae34c` and its parent, on two commits of the batch, and on `58288664f0`, the last piece of `probe/together-45b`. No suite ran. Machine: 4 processors, Intel Xeon 2.10 GHz, family 6 model 207, started 09:20 UTC on 2026-12-25; JDK 25.0.5.1. -->

# Climb batch 45, run 1: thirteen of thirteen landed; one rung brought a quiet wrong answer, and an older fault can stop a compiled program for good

## For the curator

**All thirteen pieces are in, and every test passes.** I found two faults in what stands on `main` now. Both are repaired already, in work that waits on a branch.

**The two faults**

1. **A compiled program can stop for good.** You write a number at a type of your own that lies in another file, and your type's conversion does some real work. On two processors or more the program then never ends. On one it does. This is not from tonight: it came in the night to 24 December, with the store of compiled components.
2. **A compiled call can run the wrong function, without a word.** You have one function for a pair of large integers and one for anything. You call it with an `if` whose two results are pairs of a small integer and a written number. The first function runs, and the second should. This is from tonight, from the piece on numbers in pairs.

No test holds either. I would let both wait for the next batch, which repairs them.

**What changed for a program**

- Programs that died when compiled now run: a parameter that takes the empty value, an object that holds one pair, a `throw` inside a pair, a function whose result has a narrower type than it declares.
- `(a, b) = if c then (1, 2) else (3000000000, 4) end` works. `a` becomes a large integer, and `b` stays a small one.
- `fortress api` writes an interface that the compiler takes again.
- The interpreter no longer hangs at `import PlusOf.{Foo, opr +}`.
- An `atomic` block that has to run again draws the same random numbers again.
- microGPT is as fast as before, on both paths. Under the interpreter its three checks took 140 seconds, over your two minutes; the old code took 135 in the same quarter of an hour.

**Decided without you.** The plan told you seven. These came during the run, and one word turns any of them round.

1. `covariant` and `contravariant` are refused on an object's parameters too. The plan had named functions, methods and aliases.
2. A field, a getter or a method may not have the name of a size parameter of its own type. The interpreter died there, and compiled it ran.
3. `n CHOOSE k` of a negative `n` is 0, and no longer 1.
4. A block that draws a random number and starts itself again because of it never ends, since it draws the same number each time.
5. The interpreter refuses an object that defines a method of two parameters by one that takes a pair, or the other way round.
6. The compiler refuses a file that uses a part's type where its interface has a type of its own by that name.
7. The interpreter evaluates `make()` in `(make().n)(3)` once. It did so twice.

**The Sun team's lines that changed.** Eight lines of expected words, in their tests `XXX6x` and `XXX6z`: "Variable z is not defined." is now "Variable z is not defined here: a getter or a setter is named only through a receiver, as self.z." One test had another name than its file, `ImportLocalCollision`, and has the file's now. Their unit test of the class names asks two other methods for the same values, since the two that it had asked are gone. About twenty small methods of theirs that took names apart are gone, each with the place where its idea lives on. No source file of theirs went.

**One question for you, with no hurry.** When is a number turned into your own type: before the program starts, or when the program first comes to that place? The compiler was built for the first, the interpreter does the second. You see it only where the conversion prints or counts something. Your rule since then is that both must do the same. I would take the first for both: the conversion happens once, so it belongs to the start. The interpreter would follow when it checks types.

**The night.** Thirteen hours, not ten. The pieces took two hours longer than planned. The big test at the end ran whole a second time, where two of its parts would have done. That cost about half an hour. The mend is half a line.

**What comes next.** The probe session has ten finished pieces on tonight's code, tried together. I would take all ten in one run, not five.

## 1. The two faults

### 1.1 A branch of pairs chooses the wrong declaration

`JoinChoice`, at the end, compiled on the prelude and on the one library (o). The columns: the base, the landed code, walk, the ten pieces, and what the rule asks (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution"). `k: ZZ32`; `g(p: (ZZ64, ZZ64))` beside `g(x: Any)`; `m` has `(NN32, NN32)`.

| Call | base | landed | walk | ten pieces | the rule |
|---|---|---|---|---|---|
| `g(if ... then (k, 2) else (3, k) end)` | any | **the pair's** | any | any | any: `k` needs a coercion |
| `g(if ... then (1, 2) else (3, 4) end)` | any | the pair's | any | any | the pair's: numerals alone |
| `g(do (1, 2) end)`; `m(if ... then (1, 2) else (3, 4) end)` | any | the pair's | any | any | the pair's |
| `g((1, 2))`, `g(1, 2)`, `m((1, 2))` | any | any | any | any | the pair's: R-1705, R-1558 |
| `g((k, 2))`, `g((k, k))` | any | any | any | any | any |

- **Since when.** `20da3df3f7`, rung T. `8730a86389` just before it answers as the base (o).
- **Why** (c). `Functionals.numeralJoinInto` converts a join with a numeral among its results into the parameter's type, and that ranks as the numeral's own conversion, which may choose a more specific declaration. T widened its question, `numeralResult`, to numerals inside tuples. `joinInto` then converts each other element too, `k` by a declared coercion, and that may not choose.
- **The probe session's word on it is half right.** `together/REPORT.md`, section 8.10, says that the pair's function is wrong for `(1, 2)` beside `(3, 4)`. By the curator's rule (P-173), read element by element as R-1705 reads it, it is right there, and walk is wrong (i). The wrong answer is the mixed one, `(k, 2)` beside `(3, k)`, which is also what `BranchesCoercedAtArgument` asserts. The piece's own report says so: "By the curator's rule for numerals both would run the second" (`place-and-form/REPORT.md`, section 6).
- **No row had it.** R-1705 and R-1558 hold numerals written straight into the call. R-1769 holds two declarations of which neither lies below the other, which stops loudly. F-380's "an overloaded function refuses a join of numerals as its argument" is too wide.

Draft row, section 5:

    | ? | compiled, a call whose argument is a branch of pairs with a numeral beside a typed value runs a declaration that only a coercion of the value reaches: `g(if k = 1 then (k, 2) else (3, k) end)` for `k: ZZ32` runs `g(p: (ZZ64, ZZ64))` beside `g(x: Any)` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/conversions-coercions.tex`, "Coercion Resolution" | `explorations/reviews/batch-45-review.md` | probe place-and-form | siblings: R-1705, R-1769. Since 20da3df3f7, silently, on both libraries; the program is `JoinChoice`. `Functionals.numeralJoinInto` takes a join of tuples now, and `joinInto` converts `k` too, where only a numeral's own conversion may choose a declaration. Walk, and the written pair `g((k, 2))`, run `g(x: Any)`. Where every element is a numeral, the join runs the pair's declaration, as the rule for numerals asks, but `g((1, 2))` does not (R-1705). Workaround: bind the argument first. |

R-1705 and R-1558 get a note: a join of such pairs too, once the ten pieces are in.

### 1.2 An imported component is not initialized before `run`

**It is so, since `7ab68ae34c`** (o), climb batch 44's rung C. It is the fault of the closed row R-979 again, whose repair no longer takes hold. The programs are at the end; each at four threads.

| Program | `d0b2d3534e`, the commit before | `7ab68ae34c` and `main` | walk | ten pieces |
|---|---|---|---|---|
| `NumeralPlaceFilledBeforeRun`, the probe's | filled, started, three | started, filled, three | started, filled, three | filled, started, three |
| `SlowPlace` | started, 514229 | **started, and it never ends**, 3 of 3; also on the one library | started, 514229 | started, 514229 |
| `FillFirst`, the count after a block that throws | 1 | **0** | 0 | 1 |

- **Why** (c, and the stacks of the stopped program, o). `InstantiatingClassloader.componentJar` (`:246`) asks for a place that ends in `/X.jar!/`. Since the store, `bytecode_cache/X.jar` is a link, and the class path gives `X-<hash>.jar`. So the imported class is initialized at its first use. One worker stands in `SlowApi.<clinit>` and joins a task that it forked. The others hold tasks that call `SlowApi.fib` and are "waiting on the Class initialization monitor for SlowApi". It ends at one thread and stops at two.
- **So a program shows more than another order.** It can stop for good, and it can lose what the conversion wrote: 0 for 1. Walk loses that too, where the place is first reached inside the block; no row says so.
- **The test that should hold it holds nothing now.** `compiler_tests/NumeralCoercionSpawnImported` came with the first repair, R-979, and stayed green through three landings. Its work is a few characters, too little for the fault to show: 60 of 60 runs at four threads pass on the landed code (o). `NumeralPlaceFilledBeforeRun` holds the order, which is enough and is not a matter of luck.

Draft row, section 12:

    | ? | compiled, a program can stop for good at two or more threads: the class of an imported component is initialized at its first use inside `run`, and where a numeral's coercion there forks a task, the task waits for the class and the class for the task | NEGATIVE-VERIFIED | implementation gap (runtime) | `basic/expressions/literals.tex`, "Literals" | `explorations/reviews/batch-45-review.md` | probe facts-fields | siblings: R-979, whose repair this undoes, and R-1751. Since 7ab68ae34c, on both libraries: `InstantiatingClassloader.componentJar` asks for a jar `X.jar`, and the class path gives the store's `X-<hash>.jar`, so no imported component is initialized before `run`. The program is `SlowPlace`: it ends at one thread, and at two and four it never does; d0b2d3534e prints 514229. An imported coercion's output also comes after the program's first line, and what it writes inside an `atomic` block that throws is lost, though its value stays. Workaround: `FORTRESS_THREADS=1`. |

F-348, as it holds on `main` now, whole:

    - F-348 **A compiled program initializes the class of its own component before `run`, in a root task on a pool of one thread, and the class of an imported component at its first use.** The root task is one task, on a pool of one thread made for it and shut down after. The program's arguments are set before it. So in the program's own component a numeral's place whose type names no type parameter is filled inside a task with no transaction, and the coercion's side effects come before the program's first output; a coercion whose body puts two calls of the program's own functions in one operator or one argument list, as `small(n) - small(m)` does, forks a task, and in the root task such tasks run in place, one after another. In an imported component the place is filled at the component's first use inside `run`, in the task and the transaction that use it: the output comes then, what the coercion writes is lost where an `atomic` block around it throws, and at two or more threads a coercion that forks can stop the program for good (R-?). The root task was made for the imported components too: the class loader finds them by the class names in each component's jar, but asks for a jar `X.jar`, where the class path gives the store's `X-<hash>.jar`. A place whose type names a type parameter is filled at its first evaluation (F-347, the place's one value). A top-level variable's initializer is not in the class's initializer: it runs at the variable's first use. Source: `runtimeSystem/`, `MainWrapper.main`, `FortressExecutable.initializeInRootTask`, `InstantiatingClassloader.componentClasses` and `componentJar`. Tests: `compiler_tests/NumeralCoercionSpawnCompiled`; `NumeralCoercionSpawnImported` passes with the fault. Detail: `reviews/batch-45-review.md`, "1.2 An imported component is not initialized before `run`"; `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why" and "10. Points to report".

When the ten pieces are in, its old text holds again, with "The class loader finds them by the class names in each component's jar" as "by the names that lie beside each component's code since its compile (`ProgramParts.classes`)" and the test `NumeralPlaceFilledBeforeRun`. The cost of a start, about 40 ms, comes back with it. F-347's last sentence but one, "The component's class is initialized in a root task before `run`", holds for the program's own component alone until then.

### 1.3 Five commits of `main` do not build

`5207d47c83` to `fada6b320c`: rung F's `ApiMaker` calls `ExportChecker.equalTypes` without the environment that rung X gave it; `1f9e755d7e` mends it. `ant compileAll` at `c37b63a420` says so (o); the other four hold the same two files (c). A search by halves for a later fault stops there. The gather can put such a mend into the commit of the later rung.

## 2. The ten pieces of the probe session

`origin/probe/together-45b`, cut from `8832543ed7`, one commit for each piece. Its report, section 8, is right wherever I could hold it against a run or the code, but for the sentence of 1.1.

**Where it meets run 1** (h, section 8; the first three also c)

| Run 1 | What becomes of it |
|---|---|
| U's casts, `castResult` and `needsCastTo`, and the arm's cast in `OverloadSet` | go: piece 10 decides each cast in `Conversion.convert` |
| the review's repair, `heldAt` (`54de154455`) | goes with piece 10; its test stays |
| T's tuples in a join | stay. Piece 10 makes them rank as a coercion, which repairs 1.1 |
| V's parameters of type `()` and of a lone pair | stay |
| N's reader of names | stays; five places of the pieces ask it now |
| C's gate, one folder for step 7 | the class check reads that folder now |
| `XXXOneLibraryVarargsMethodBesideGeneric` (R-1792), `XXXNumeralJoinAtOverloadedFunction` (R-1769) | another message; both stay open |
| `RECORD.md`'s warning for rung J, that `forTypecase` has to cast | met, in piece 2 |

**All ten, not five.**

- **Both faults of section 1 are mended in pieces 9 and 10** (o, on `58288664f0`). After five, both stand.
- Five leave two rules for one cast, `castFor` and `castResult`. Ten leave one.
- What was tried is the whole. The trees after pieces 6 and 7 were never built, so 5, 8, 9 and 10 are the only places to stop.
- A run's gate, record and review cost the same for five and for ten.

**What speaks against it, and what the run needs for it**

- It is three times run 1: about 25,700 lines added and 9,200 taken away, 14,000 and 7,200 of them under `ProjectFortress/src`. No whole suite, no gate and no timing has seen it. So: a skeptic for each piece who reads the source, two for piece 4 (which methods a class holds) and for piece 10 (`CodeGen`, 541 lines in, 763 out). The commits stay one for each piece, so that a red line can be searched by halves.
- Timings, each a pair, old and new: the count stage, `library-build.sh`, the start of a program on the one library (the report says 130 to 180 ms of processor time more), and microGPT's steady step.
- **Review-queue item 720** was promised to the curator before piece 4 lands, and everything above piece 4 rests on it. He gets it with the plan. 721 and P-200's exception (`facts-fields`, section 4) take their defaults.
- After piece 10, `g(if k = 1 then (1, 2) else (3, 4) end)` runs `g(x: Any)`, as walk does and as `g((1, 2))` does. By the rule all three should run the pair's. That is R-1705 and no reason to wait.
- It is no longer run 2 of climb batch 45 as its record lists it, E, J, P and K. A batch is closed when it starts (P-207), so it gets a record of its own.

## 3. What landed against the decisions

**As decided** (c, h): P-173 and P-174, but for 1.1; P-194, no name changes its spelling but the operators with a slash; P-204, section 4; P-190, no function of the library is named anywhere new; P-79, no line of microGPT touched (o, `git diff` over its three folders is empty); P-148, no count stage takes a multiple.

**P-209, one difference more to look at.** The specification itself says that the interpreter "applies the coercion at the place's first evaluation" (`basic/expressions/literals.tex`, a revision box of November). The compiled path does it before `run`: `NumeralCoercionOnceCompiled` prints coerce, coerce, start compiled and start, coerce, coerce under walk (o). P-209 is later and names one exception, which is another. Hence the question to the curator.

**P-210.** Rung N took away some twenty methods of the team's that read names; its `REPORT.md`, section 6, has each with the place of its idea. I read the table and found no idea without a place. `IsAnArrowName.forParam` and `forLValue`, `Naming.TUPLE_OX` and `ARROW_OX` have no caller now and stay.

**Beyond a rung's section,** all in "Points to report": N, a component named as a static parameter; C, the users of a deleted class; Q, a member named as its type's size; L, the front of a juxtaposition; V, a declaration over `()` among overloads; F, the printer. Files that a repair of the merged tree touched outside a rung's section: `Functionals.scala` (`54de154455`), T's own file; `ApiMaker.java` (`1f9e755d7e`), F's; and the distance tool. Nothing of the team's else.

**The checker count is 0 and the distance is 0.** No row is new or risen.

**The merged-diff review left nothing over:** both of its findings are repaired, and it routed none.

**The class check** ran in the gather over both libraries, 'new: none' (h).

## 4. One decision in several places

**Made one:** the text of a compiled name (N); a task's begin and end (B); the order of declarations, `Span.comparePlaces` (O); five questions of the checker (D); what an entry's name holds of the switches (C).

**Added or left, each read** (c):

1. **When a value needs a cast.** `CodeGen.needsCastTo` by the class, `castToTypeBelow` by the type, `Functionals.heldAt` in the checker, `OverloadSet` for an arm. The review's finding was two of them that disagreed. Piece 10 makes it one.
2. **Taking an argument apart at a tuple parameter.** `Functionals.flatten` (`:527`) and `flat` in `preDefault` (`:1796`) walk the same shapes, tuples and joins of tuples, and T changed both. 1.1 is a third way, `joinInto`.
3. **Whose api is the library's.** `CoercionOracle.libraryApis`, `NumeralCoercionFold.LIBRARY_APIS` and `TypeWellFormedChecker` name both libraries' apis by hand. The record has it.
4. **The type of a `typecase` name.** T widened the checker's side, `Misc.lower` and `saysAll`; `CodeGen.clauseNameType` stays the second. It was item 10 of the last list.
5. **The switches.** `ProjectProperties` has two lists, and a switch in neither stops the command. That is one place, and a good one.

## 5. The run

**12 h 53 min, planned at 10** (o).

| Stage | Time | |
|---|---|---|
| the rungs | 9 h 38 min | planned 7 h 30; four lanes, 98 % full; 174 minutes of a lane for each rung, planned 148 |
| the gather | 36 min | |
| the first gate | 74 min | record, review and judge beside it, done in 59 |
| the repair | 15 min | |
| the second gate | 59 min | a stop of the process in it |
| the landing | 11 min | |

Rung T took 300 minutes of a lane, twice the mean, and has the one fault that nobody saw.

| `batch-measures.py` | 44b | 45 |
|---|---|---|
| Landed rungs | 10 | 13 |
| Written | 14.35M | 16.03M |
| For each landed rung | 1.44M | 1.23M |
| Rows closed, opened | 41, 43 | 45, 47 |

- **By role:** rungs 6.27M, skeptics 6.24M, the merged tree's judge and repair 0.64M, record 0.77M, review 0.73M, gates 0.46M, gather 0.37M, landing 0.30M, one ruling 0.19M, disk 0.07M.
- **1.38M went into five conversations written again:** rungs L and B, skeptics F, V and U.
- **The briefing:** all 27 agents that had one read it, at their 6th to 16th call.

**The whole gate again** (o). `runsAgain` takes every line of `tests-reached.py` but `FILE` for a run that is owed. `NOT-A-TEST` names a path, and no step belongs to it, so the list of steps holds `undefined`, and that means the whole. The path stands in `pathsChanged` already.

**The smallest mend is one condition**, in `climb-batch-workflow.js`, the line `const owed = reached.filter(...)`: `l[0] !== 'FILE' && l[0] !== 'NOT-A-TEST' && ...`. I ran the function by itself on a repair with a Scala file and a test: before, `"whole":true`; after, `"whole":false,"steps":["testFast","count-run"]`. With it goes a scenario, a repair of code and a test with the line `NOT-A-TEST` in `reached`, since `workflow-scenarios.js` makes no such line today. And the last clause of the header of `tests-reached.py`, "then the whole gate has to run", is false since `4f72c3fb33`. The two steps would have taken about 25 minutes of the 59 (i).

**microGPT compiled: it is the machine** (o).

- The two gates of this batch ran the same class files. I compared all that lie beside each of the three programs: 3,816, 3,847 and 3,999, none differs. (The second gate's folders hold 173 more, of a test that has nothing to do with them.) Yet C4's second step took 933 and 203 ms, and C5's 137 and 809.
- The kept C5 of the slow run again, alone, at a load of 6 to 9: 390, 159, 354, 138 and 165 ms. Beside three busy loops, at the lowest share of the processors, as the gate runs it: 2,119 ms, and 34.6 seconds for the first step.
- So the number says nothing at its place in the gate. One step of 0.15 s, at the lowest share, falls into another program's turn or does not. Under walk, alone on the machine: x0.74, x1.09 and x1.37 of the base, one pair each, which is noise of the same kind.
- **To know whether a landing slows microGPT,** take the least of some ten steps, old and new in turn, after the gate has ended. The line's `x3.80 step2` should go, since each gate now reports a false alarm.

## 6. What the agents missed

Numbered on from `batch-44b-review.md`'s 1764.

- 1765. **A question asked at many places was widened for one of them.** `numeralResult` and `numeralJoinInto` were asked at some fifteen places. T's skeptic compared random programs of walk and compiled, `tuple_fuzz.py`, a good tool; none of its shapes calls an overloaded function. It found R-1769, the loud neighbour, and not the quiet one.
- 1766. **A test that stays green when its repair is undone** (1.2). The rung that changed how a jar is named searched for who writes the name, and not for who reads it.
- 1767. **Two rungs at one join, tried with written pairs alone.** The gather's programs for U and T had no pair's value beside a written pair. The review's had, and so came the repair of the night.
- 1768. **An expected failure that a rung repaired unseen,** R-1084, by V. The gather can run every expected failure in one JVM, as the probe session does with 657 of them.
- 1769. **Commits that do not build** (1.3).
- 1770. **A line that one tool writes and another misreads** (section 5), found by the repair's agent, who said so.

**Measured twice:** the count stage's time on the same base, again by most workers and skeptics of D, Q, X, T and O. The last list asked for one pair for each rung; it came too late for this run.

## 7. The cost, in three spans

`spend.py`'s count of the agents, each transcript where it last changed. Beside it `week.py`'s share of the curator's week, which also holds the coordinator, the probe session and the readers that a shell starts (o).

| Span, UTC | Written | Of the week | |
|---|---|---|---|
| the landing work of climb batch 44b, 24 December 15:10 to 18:58 | 22.9M | 10.6 % | the review 0.2 %, the record landing 1.3 %. The rest is other work of these hours, and 1.5 % is this run's own beginning |
| the preparation, 15:10 to the launch commit at 16:13 | 7.2M | 3.5 % | it lies inside the first span, since the run was launched 2 h 45 min before the record landing ended. The plan 0.2 %, Fable's review of it 0.3 % |
| the run, 16:13 to 05:05 | 65.1M | 38.7 % | the run itself 16.0M and 5.9 % |

**The batch cost less than a sixth of what was spent while it ran.** In the same thirteen hours: the probe session 7.7 %, the readers and studies of the conversation about 14 %, the two skills written anew about 6 %, the coordinator 1.2 %.

## 8. The skills' false sentences

Both skills were written anew at 05:08, after the landing (`0a60cdf5d1`). These sentences of `fortress-repo` were taken over and are false (o, a search of the present text):

1. `SKILL.md`, "Rules for every task": "as `ant clean` after a source was deleted". `ant compileAll` does it since rung C.
2. `references/build-and-caches.md`, "After an edit": the row on a deleted or renamed source, and the bullet "The build keeps the class files of a source that is gone (ledger R-1680)".
3. `references/compiler.md:240`: "The runtime initializes the class of each component that the program's classes name before `run()`", and what follows from it. Only the program's own, until piece 9 (1.2).
4. `references/compiler.md:157`: an object whose one value parameter is a pair dies (R-1055). It runs.
5. `references/compiler.md:170`: a function of no parameters at a parameter that its type coerces to dies (R-1084). It runs.
6. `references/compiler.md:173`: "`fortress.disable.contravariance` ... look here first" is too wide; R-851 says where it holds.
7. `references/compiler.md:299`: "nor of every `-D` switch". Every switch that `ProjectProperties` lists is in the name.
8. `references/interpreter.md:27`: "It reads a declaration whose only parameter is a tuple as if the tuple's elements were its parameters". Not a functional method's one parameter beside `self`.
9. `references/library.md:82`: a field in an api. The new rule is in `RECORD.md`, "Rules from the rungs", X.

New there: Q's four refusals and the member named as a size (`revival-changes.md`); a new switch goes into one of two lists.

In `coordinator`, nothing that I found.

## 9. The routing check

- **Rows.** `landing-check 4b11603bae`: no finding (o). R-1794 and R-1795 have no line in PLAN; both end with the prelude, so step 4 of the switch-over is their place. `RECORD.md`'s table ends at R-1793. The two draft rows of section 1 are new; F-380, F-348 and F-347 change with them.
- **PLAN.** Line 13, "Next", and lines 137 and 138: run 1 to PLAN-history, run 2 as section 2 says. Lines that name a closed row: the fifteen in `RECORD.md`. The lines on R-1680 (211) and R-1227 (219) are done whole.
- **Review queue.** 369 and 584 can close: R-852 and R-1055 are repaired. 718 (R-1713), 720 and 721 wait.
- **`rungs.csv`:** thirteen rows owed, N, B, D, O, C and H at phase 6, V, U, T, X, Q, L and F at 4.
- **The last review's list:** 1, 2 and 3 of its role files are in part in the run's own text; `skeptic.md`'s sentence on the second timing is still owed. 4 to 8, 11 and 12 stay open. 10 stands in section 4 here, and 9 in section 5.
- **Climb batch 45's rung K,** four answers of the checker, is in no piece of the probe session and has no place if run 2 becomes the ten pieces. It fits a later run as filler.
- **The web pages** of the specification hold neither rung F's sentence nor the record's. The PDF does.
- `seed-worktree.sh` is mended (`8832543ed7`). The folder `/h2.cache` is gone.

## 10. What I did not do

- I read the source of the landed change where this review names it, and of rungs N, B, D, C, X and H only the diffs' outlines, their reports and the merged review's list of checks.
- I read the ten pieces' reports and not their code. I built only the last, on the prelude, and ran four programs on it.
- The time of microGPT at the lowest share is one run; I stopped the others.
- Whether a component of the one library can stop a program in the way of 1.2 I did not look at. The programs of the suites and microGPT end.

## The list for the next planning

The curator puts improvements of our process first, so 1 to 5 can go at once. The rest is for a planner who starts in some days.

**Ready, no rung needed**

1. **`runsAgain`:** the condition of section 5, with its scenario, and the header of `tests-reached.py`.
2. **`gather.md`:** every expected failure in one JVM before the gate; and a mend between two rungs goes into the commit of the later one, so that each commit builds.
3. **`rung.md` and `skeptic.md`:** a rung that widens a question finds all who ask it, and tries one program for each kind of asker. For the checker's numerals: a binding, a type parameter, one declaration, an overloaded name.
4. **The gate's line on microGPT compiled:** no ratio of the second step. A measurement in its place, by section 5.
5. **`skeptic.md`:** no second pair of timings of the count stage where the worker's stands.

**The next batch**

6. **The ten pieces of `probe/together-45b`,** by section 2, with item 720 before the curator. It repairs both faults of section 1. If the batch is more than a week away, land the repair of 1.2 alone before it: `componentJar` accepts the store's name, with `NumeralPlaceFilledBeforeRun`.
7. **The two programs of section 1 as gated tests** in that batch: `(k, 2)` beside `(3, k)` is in `BranchesCoercedAtArgument` already. `SlowPlace` goes in with a limit of time, if the harness has one.

**Small, ready after it**

8. **R-1705, R-1558 and R-1769 as one rung:** numerals in a pair choose the declaration as numerals alone do, written or out of a branch, on both paths. After piece 10, whose rule on such joins it changes.
9. **One walk over an argument's tuples** (section 4, 2), with 8, since it edits the same lines.
10. **One answer to "is this api the library's"** (section 4, 3).
11. Rung K, as filler.
12. Under walk, a write that a numeral's conversion makes is lost where an `atomic` block that throws first reaches the place (`FillFirst`). With R-1751. A row first.

**A look first**

13. **When a numeral's conversion runs,** after the curator's answer: walk follows with P-12, or the compiled path keeps the order out of sight.
14. **The eight rows on `fortress api`** (R-1783 to R-1790): the tool has 235 new lines and eight open rows. One rung takes them together or the tool says what it does not write.

## The programs

`JoinChoice`, shortened to the calls of the table:

    component JoinChoice
    export Executable
    g(p: (ZZ64, ZZ64)): String = "pair of ZZ64"
    g(x: Any): String = "any"
    m(p: (NN32, NN32)): String = "pair of NN32"
    m(x: Any): String = "any"
    run(): () = do
      k: ZZ32 = 1
      println(g(if k = 1 then (k, 2) else (3, k) end))
      println(g(if k = 1 then (1, 2) else (3, 4) end))
      println(g(do (1, 2) end))
      println(m(if k = 1 then (1, 2) else (3, 4) end))
      println(g((1, 2)))
      println(g(1, 2))
      println(m((1, 2)))
      println(g((k, 2)))
      println(g((k, k)))
    end
    end

`SlowPlace`, three files:

    api SlowApi
    object Cell(s: ZZ32)
      coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])
    end
    made(): Cell
    end

    component SlowApi
    export SlowApi
    object Cell(s: ZZ32)
      coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = Cell(fib(27) + fib(28))
    end
    fib(n: ZZ32): ZZ32 = if n < 2 then n else fib(n - 1) + fib(n - 2) end
    made(): Cell = 3
    end

    component SlowPlace
    import SlowApi.{...}
    export Executable
    run(): () = do
      println("started")
      println("" || made().s)
    end
    end

`bin/fortress link SlowPlace.fss`, then `FORTRESS_THREADS=4 timeout 30 bin/fortress run SlowPlace`: 'started' and exit code 124.

`FillFirst`, with its api `FillApi`, which declares `Cell` with its coercion, `Boom`, `made` and `fills`:

    component FillApi
    export FillApi
    object Cell(s: String)
      coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = cell()
    end
    object Boom extends UncheckedException end
    var count: ZZ32 = 0
    cell(): Cell = do count := count + 1; Cell("three") end
    made(): Cell = 3
    fills(): ZZ32 = count
    end

    component FillFirst
    import FillApi.{...}
    export Executable
    run(): () = do
      try
        atomic do
          println(made().s)
          throw Boom
        end
      catch e
        Boom => println("caught")
      end
      println("fills after " || fills())
      println(made().s)
      println("fills at the end " || fills())
    end
    end
