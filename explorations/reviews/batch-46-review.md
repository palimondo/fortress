<!-- The post-batch review of climb batch 46, `coordinator/CLIMB-BATCH-46.md`, the nine rungs made of the probe session's ten finished pieces, all landed: a section for the curator; what some 1,900 old programs, 1,778 generated calls and 137 generated hierarchies show on the code before and after (no new fault of the batch; three older gaps that no row holds as they are, with their rows' texts); the landing against the decisions; the eight things still decided in more than one place, in the order in which the unboxing meets them; microGPT, old build and new in turn (the machine, not the code); the run and its cost in three spans; what the question on facts did to the batch's drafts, entry by entry; the remedies to our own process whose test is due; the six questions on the rewritten worker skill for climb batches 45 and 46; the skills' false sentences; the routing check; the list for the next planning; and the programs, two generators and the oracle among them. -->
<!-- Base `ad3f58c981`, base build `/home/user/fortress-base46`; run `wf_8fd67083-521`, 15:43 UTC on 2026-12-25 to 00:19 on 2026-12-26. The rungs' commits `0336ea678e` to `c2b0374e03`, landed on `main` at `a390230655`. Kinds: (o) observed, a command's output, a file's time or a transcript; (c) read in the code or a text of the tree; (h) read in the record; (i) inferred. My programs ran on `main`'s build, on the base build, and each of the eight commits between was built in a worktree of my own. No suite ran. Machine: 4 processors, Intel Xeon 2.10 GHz, family 6 model 207, started 15:23 UTC on 2026-12-25; JDK 25.0.5.1. -->

# Climb batch 46: nine of nine landed, and I found no fault that they brought and had not written down

## For the curator

1. **All nine pieces are in, and every test passes.** They are the ten finished pieces of the probe session. Where the compiler used to answer one question in several places, it now mostly asks one place.
2. **Both faults of the last review are mended,** the program that could stop for good and the pair that chose the wrong function.
3. **I looked for a rare combination that got through, and found none that the batch had not written down itself.** I ran 1,874 of our own old programs on the code before and after, and about 1,900 generated calls. Sixty programs that died or were refused run now. One that ran is refused, and that is on purpose.
4. **One thing got worse, and the batch says so:** an object made at "either `T` or `String`" can now run the wrong function without a word, where the program died before (R-1831). It is rare. I would mend it in the next batch.
5. **Three old gaps came up on the way** (section 2). Each gives a wrong answer without a word when compiled. The worst: the compiled program does not know that a pair of whole numbers can be an index, though the checker and the interpreter do. So a program stops when it asks how many entries a matrix has, listed with their places. All three are older than this batch.
6. **microGPT became faster, not slower:** a training step takes 8 to 9 % less time than on the code before. The 323 seconds in the test at the end came from the machine being busy.
7. **The night took 8½ hours,** planned were 10 to 13. The test at the end had one red line, a line that our list of known cases lacked.
8. **Two things went wrong in how we worked.** The nine pieces stood on `main` for two hours before the test at the end had passed, by a push that was meant for something else. And of 26 facts that the batch wrote, 14 held a sentence that would have misled the next reader. The night's work has mended those.
9. **Nothing waits for you but one question that you have already:** when a written number turns into your own type (item 722).
10. **What I would do next:** first these quiet wrong answers. Then, before numbers are unboxed, bring together the four things that section 4 names first, since unboxing has to go through each.

**What changed for a program**

- `fortress run` checks first whether the parts of a program were made for each other. If not, it runs nothing and names the command that helps.
- A compile tells every error that it finds, and not only the first group. For our 52 old demonstration programs one now sees what holds them off the compiled path (section 1).
- The compiler checks its own work after each step. Where it made a mistake, it says "A defect of the compiler", with the place, and no longer dies later at a strange spot.
- A method inherited by two ways, or narrowed by one of two parents, runs the right body. Forms that quietly ran the wrong one do not any more.

**Decided without you.** The plan told you six. These came during the run, and one word turns any of them round.

1. A function's name used as a value now runs the more specific function of another file, as a call does.
2. `f = pair`, where `pair` exists for a pair and for two single values, is refused. It ran the wrong one.
3. The interpreter refuses a Java helper that takes the library's `ZZ8` where the program means a type of its own by that name. It mixed the two up.
4. The items of `<| slow(1), quick(2) |>` are computed at once, so what they print can come in another order. The interpreter does so already.
5. A call with a variable number of values, given `()`, counts no value.
6. `fortress run` refuses a program whose parts saw two texts of one interface, also where only a comment differs.
7. A written number whose conversion raises an error in an imported file ends the program before it starts, and a `try` around it catches nothing. It hangs on item 722.
8. An object from another file whose two parents each narrow a hidden method stops with an error (R-1820). It ran the first parent's.

**The Sun team's lines that changed**

- `compiler_tests/XXX0v.test`, the expected words. Before: one error, "File Compiled0.v.fss has 1 error". After: the same error and a second, "Component Compiled0.v exports API Executable but does not define all declarations in Executable. Missing declarations: {run():() …}", and "has 2 errors". The compiler now goes on after the first.
- `NamingCzarJUTest.testForeign` is gone. Its two assertions stand in `NativeTypesJUTest`, since the table that it tested moved.
- `ASTJUTest.testEnquote`, thirteen lines: `Unprinter.enQuote` is now `Useful.enQuote`. The values are the same.
- No source file of theirs is gone. `SignatureParser.java` moved to `runtimeSystem/`. Some thirty small methods are gone, each with the place where its idea lives on, in the rungs' reports. Six more and a field have no caller now and stay.

**Files that a repair touched outside its piece's section**

- J, the check of the checked tree: `CaseExprDesugarer.java`, `CodeGen.java`.
- P, native operations: the interpreter's `StaticNativeApp.java` and `NativeApp.java`, and new helper classes for tests.
- R, the run time alone: `STypesUtil.scala`, `DeclarationChoice.scala`, `TreeCheck.java`, `TypeNormalizer.java`, `RTTI.java`, `Union.java`.
- S, every error: `STypesUtil.scala`, `SExprUtil.scala`, `impls/Misc.scala`, `STypeChecker.scala`.
- F, parts that fit: `seed-worktree.sh`, comments of `build.xml`.
- The repair after the gate: the list of known cases, `tools/link-check/known.tsv`, and the record. No code.

## 1. What I ran against the landed code

| What | How many | Result (o) |
|---|---|---|
| Programs under `explorations/`, linked and run on the one library, base build and landed build | 1,128 | 1,006 the same, 39 refused on both with more errors told, 28 other only in a time, a name, a race or a choice that the batch means to change. 53 that died, were refused or never ended run now. Two that died are refused with a message. None that ran on the base fails |
| The demos, `library_tests/`, `not_passing_yet/`, and the programs of `tests/` that step 7 does not list | 746 | 556 the same, 167 refused on both with more errors told, 12 other in words alone. 7 that died run now, 2 that did not link do so and then die, at R-1389's clash and at item 721's gap, and one that the base "compiled" to no jar, without a word, is refused. One that ran is refused, `tests/NativeHelperNonFlatStringWalk`, as P means it and as walk does |
| Hierarchies of rung M's skeptic, with bodies, arguments and receivers put into `label`, `try`, `atomic`, `typecase`, closures, loops and tuples | 137 | 120 compile, and all 120 give the right answer. 17 are refused as ambiguous, as R-1817 says |
| Random overload sets at random arguments with written numbers, held against the rule | 1,778 calls | outside generic functions, all right but for R-1705's one form. In 59 calls it differs from the base, each time to the right function |
| Programs by hand: getters through generic traits, unions, tasks, two files with hidden methods, function values, `nat` and `opr` parameters | 9 | right on the landed build. Two of them the base refuses or dies at |
| Each of the eight commits between base and landing, built from clean | 8 | all build. So a search by halves works, which the record says nobody had tried |
| A start from two empty caches folders | 1 | link in 33 s, run right, both libraries fill 42 and 71 MB |

**What holds the demos off the compiled path.** Rung S makes this visible, since each compile now lists all that stops it. 6 of 52 run: `Integrate2`, `IntegrationStats`, `LogFib`, `buffons`, `fact64`, `prebuffons`. The other 46 stop at:

| In the library | Demos that it stops | |
|---|---|---|
| `Set` | 24 | |
| `QuickSort` | 23 | one place, `QuickSort.fss:56` |
| `List`, with `Map` | 23 | one place, `List.fsi:132` |
| `Map` | 22 | |
| `FortressLibrary.fsi` | 9 | |
| `Pairs`, `PureList` | 6, 4 | `PureList` has 84 places |

Eleven stop at their own text. Two of these get no usable message: `mg` ends with `NoSuchElementException: None.get`, and `posFeedback` with the bare word `OptionUnwrapException`; both do so on the base as well.

**The programs of `tests/` that step 7 does not list:** 597, of which 33 run to their end. Of the 514 that are refused, 445 have an error of their own text. The code generator's part in it: 27 programs with an array literal, 20 with an object expression, 7 with a `try atomic`, 3 with a `spawn`.

**Two small finds.** An import of `IntMap` tells one error twice, once for `IntMap.IntMap` and once for `IntMap` (`IntMap.fsi:55`). And the caches of the main tree have grown to 197 and 146 MB, from 42 and 74, since the build no longer empties them and the sweep keeps four generations.

## 2. Three old gaps

All three stand on the base build in the same way (o). The programs are at the end.

### 2.1 Compiled, a pair of indices is no `Index`

By the library's rule `ZZ32` is an `Index`, and so is each tuple of indices (F-278). The checker knows it (`TypeAnalyzer.scala`), walk knows it (`FTypeTuple.java`), and no class of the compiled run time does (c). `PairIndex`:

| | compiled, base and landed | walk |
|---|---|---|
| `typecase (1, 2) of Index` | **does not match** | matches |
| `kind(x)` for `x: Any` that holds a `Held[\(ZZ32, ZZ32)\]`; `kind[\I extends Index\](x: Held[\I\])` beside `kind(x: Any)` | **the one over `Any`** | the one over `Held` |
| `array[\ZZ32\](2, 3).indexValuePairs.size` | **dies,** 'Overloading instanceof match failure: Should not happen!' | 6 |

The third is the library's own code: the size of a range of pairs, asked in a generic object. I came to it by `tests/ExportAlignedMembersWalk`, which on the base died at an earlier line. FACTS says "on both paths" and does not name this limit. The row:

    | ? | compiled, a tuple of indices is no `Index` at run time: `typecase (1, 2) of Index` does not match; for `kind[\I extends Index\](x: Held[\I\])` beside `kind(x: Any)` a `Held[\(ZZ32, ZZ32)\]` held at `Any` runs `kind(x: Any)`; and where no wider declaration stands the call dies, 'Overloading instanceof match failure: Should not happen!', as in `array[\ZZ32\](2, 3).indexValuePairs.size` | NEGATIVE-VERIFIED | implementation gap (runtime) | `appendices/changes.tex`, `revival-index` | `explorations/reviews/batch-46-review.md` | climb batch 46's post-batch review | siblings: R-805, R-806. The first two tell of no error. By F-278 a tuple type whose element types are all `Index` types is an `Index`. The checker (`TypeAnalyzer.scala`) and walk (`FTypeTuple.java`) know the rule by the library's name; no class of `runtimeSystem/` does: read in the code. A call typed at the instance runs the right one. Walk runs each. At ad3f58c981 too, against the one library, the only one with an `Index`. The program is `PairIndex`. |

F-278 gets the limit: the compiled run time knows the rule for `ZZ32` alone.

### 2.2 A written number in a pair, and generic functions

**Where the functions have static parameters, a written number inside a pair does not find the more specific one.** `GenPairChoice`, at the end (o). `w: ZZ64`; `gen[\T\](z: T, p: (ZZ64, ZZ64))` beside `gen[\T\](z: T, p: Any)`; `plain` is the same pair without `[\T\]`; `one` takes a `ZZ64` or anything.

| Call | compiled, base and landed | walk | the rule |
|---|---|---|---|
| `plain("s", (w, 2))` | the pair's | any (R-1840) | the pair's |
| `gen("s", (w, 2))`, `gen("s", (1, 2))`, `gen("s", do j = 1; (w, 2) end)` | **any** | any | the pair's |
| `gen("s", (w, w))` | the pair's | the pair's | the pair's |
| `one("s", 2)` | the `ZZ64` one | the `ZZ64` one | the `ZZ64` one |
| `one("s", do j = 1; 2 end)` | **any** | the `ZZ64` one | the `ZZ64` one |

R-1843 holds only an `if` of numbers beside one generic function. In my generated calls about a third of some 180 to generic functions went this way. No error tells of it. The row's new text:

    | 1843 | compiled, where the declarations of a name have static parameters, a numeral inside a written pair, or one that an `if`, a `do` or another block gives, runs the declaration over `Any` beside a more specific one that the numeral reaches: `gen("s", (w, 2))` for `w: ZZ64` and `gen[\T extends Any\](z: T, p: (ZZ64, ZZ64))` beside `gen[\T extends Any\](z: T, p: Any)`; a numeral alone, `one("s", 2)`, runs the right one | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/conversions-coercions.tex`, "Coercion Resolution" | `ProjectFortress/compiler_tests/XXXNumeralJoinBesideGenericCompiled.test` | climb batch 46 rung C, skeptic; its post-batch review | siblings: R-1705, R-1769, R-1840. No error tells of it. The test holds the `if`; the pair and the `do` are in `GenPairChoice` (`explorations/reviews/batch-46-review.md`). The same declarations without static parameters run the right one. So also where another argument fixes the static parameter, `held[\T\](h: Holder[\T\], x: T)`. By the text a declaration with static parameters is applicable when some instance of it is. At ad3f58c981 too. Read in the code: `DeclarationChoice.numeralAttempt`, which seeks what a numeral's own coercion reaches, asks for an argument that is a numeral, not for one that holds or gives one. Walk runs the right one for the block's numeral, and the one over `Any` for each pair (R-1840). Workaround: bind the argument first, `p: (ZZ64, ZZ64) = (w, 2)`. |

The pair's form needs an expected failure of its own.

### 2.3 A type's methods, checked under a condition that does not hold

R-773 says that such a call dies. The five calls that I tried go on without a word (o, `CondArg`). `Holder[\E\]` extends `Extra` only `where { E extends Shows }`, so the checker reads all its methods as if `E` were a `Shows`. Compiled, `Holder[\ZZ32\](3)` hands its `3` to `needs(x: Shows)` and gets an answer. So with a method, an overloaded name, a generic function, and a result declared `Shows`. Walk stops at the call, or runs the function over `Any`. No cast stands there, and the JVM does not ask whether an argument has an interface.

- R-773's text gets the sentence: "Where the callee asks nothing of the value the call answers, in silence: `needs(v)` for `needs(x: Shows): String` answers at `Holder[\ZZ32\](3)` (`CondArg`, `explorations/reviews/batch-46-review.md`)."
- One sentence of it is false since this batch, and so is the comment in `one_library_tests/XXXOneLibraryRunListOfPairsEquality.test`: `p = q` for two lists of pairs dies with 'Overloading instanceof match failure: Should not happen!' now, and no longer with a `ClassCastException`.

## 3. The landing against the decisions

- **P-204, one place for each decision:** the aim of the batch, and mostly reached. Seven passes over a class's methods became one plan, five ways to evaluate arguments one, eight places that cast one, four tables of native types one (c). What is left is section 4.
- **P-209, both paths give one answer:** nearer. Four differences are left or new, each with a row or an item: two methods that become one at an instance (R-1811, walk's half of item 720), when a number converts (item 722), numbers in pairs (R-1558, R-1840), and walk's own refusals of native bindings (R-1807).
- **P-210, the team's work:** kept. I read the tables of methods that went, and found no idea without a place (c).
- **P-190, no name of one program or function:** nothing new in the source names the model program, and its three versions are untouched (o, `git diff`).
- **P-211, no emptied folders:** the build empties none any more. The other side of it is that the folders grow (section 1).
- **The checker count is 0 and the distance is 0** (o). No row is new or higher, so there is no cause to give.
- **R-1831 is the one change for the worse:** a wrong answer without a word is worse than a stop. The rung told of it as a point to report, and so did the record. Nobody asked whether to land it so.

## 4. What is still decided in more than one place

Read in the code (c). The first four matter now: unboxed numbers have to pass each of them.

1. **In which JVM method a declaration stands.** `Entry.of` answers it for code and calls, and `ClassPlan.Member` answers it again for the slots of a class (`methodName`, `desc`, `staticDesc`, `codeClass`, `table`). They already differ: the plan puts an operator parameter's operator into the name and `Entry.dotted` does not (beside R-1822). The rungs landed one after the other, and each says "one place". A new form of a value has to go into both.
2. **Which of two declarations is more specific.** `ClassPlan.View` decides what a slot holds. `OverloadSet`'s oracles decide the order of a dispatch. `CodeGen.declarationReceivedAt`, `emitBodyGivenBy` and `methodOwner`, and two flags of the class loader, decide in single cases. Rung M met a dispatch that called itself without end since the first two disagreed. It made them agree, and declined to hand the plan's order over, as a change of the design (h).
3. **When a parameter that becomes a tuple is one value.** `ClassPlan.Member.parameterType`, `Entry.parameters`, `Taken.whole`, `CodeGen.paramTypeAtInstance` with `takesTupleBoxed`, and `FnNameInfo`.
4. **In which JVM local a parameter lies.** `Slots`, and by hand in `OverloadSet` (three methods) and in the class loader's arrows and tuples. A `double` takes two, so each hand count goes wrong with the first unboxed number.
5. **When two unions are one type.** The checker's `TypeAnalyzer.normalize`, `STypesUtil.reduced` and `TreeCheck`; the spelling in `NamingCzar`; at run time `Union` and `RTTI.runtimeSupertypeOf`. R-1831 lies between them.
6. **Which build made a piece of code.** `ProgramParts.builds`, `NativeWrappers.fits`, `library-build.sh` and `seed-worktree.sh` each read the line of the `.fingerprint` file.
7. **Whether a type is an interface or a class for the JVM.** `Conversion.isInterface`, `NamingCzar.typeIsFortressSpecialType`, `TypeClasses`, and once in `CodeGen`.
8. **The native types under walk.** The table is one now, but `StaticNativeApp` has its own `carried`, `unbox` and `box`. The eleven places of F-519 stay.

Casts beside `Conversion.convert` stay in bridges, dispatch arguments and receivers, as F-640 says.

## 5. microGPT: it is the machine

Old build and new in turn, one thread, one library, 300 training steps for each run, five pairs (o). The least step of each run, in milliseconds:

| | old | new | least of all |
|---|---|---|---|
| C5, compiled | 9.78, 9.72, 9.71, 9.68, 9.94 | 9.01, 8.86, 8.96, 8.92, 9.65 | 9.68 to 8.86, ×0.91 |
| C4, compiled | 11.04, 11.18, 11.31, 11.02, 10.98 | 10.12, 10.06, 10.78, 10.07, 10.12 | 10.98 to 10.06, ×0.92 |

- **The compiler is cheaper as well.** Compile and link of C5's programs took 163 and 165 s of processor time before, 128 and 138 now; of C4's 102 and 109, now 85 and 93.
- **In the gate** (o), C5's program itself took 8 s, 10 s the time before. The 182 s went into compiles, which run at the lowest share beside the suites: `MicroGptData` took 54 s of the clock for 7 to 8 s of work. So the line "323 s for 255 s" measures the neighbours. It says nothing of the code, and it will again be red at some gate.
- **Under walk** (h, the gate): APL 53 s and the base 52, C4 44 and 41, C5 32 and 35, 7 of 7 checks each. 129 s to 128. Over the two minutes of P-30 on this machine, as the base is.
- **The start is a little dearer** (o, four pairs in turn, one step alone). C5's run with one step took 2.83 s before and 3.10 s now, 8.5 and 9.3 s of processor time. Its first step grew from 1.17 to 1.32 s. A program that prints one word takes 0.60 and 0.63 s. The new code loads 163 small interfaces for hidden methods that the old did not have, and 1,037 classes of the syntax tree fewer. Whether the 163 are the cost I did not measure.

## 6. The run

| Stage | Time | |
|---|---|---|
| the rungs | 6 h 33 | four lanes, 91 % full; a worker 54 minutes in the mean, a skeptic 106; the longest M, 89 and 157 |
| the gather | 38 min | |
| the gate | 64 min | record 29 and review 18 beside it |
| judge, repair, landing | 7, 5 and 10 min | |

| `batch-measures.py` | 45 | 46 |
|---|---|---|
| Landed rungs | 13 | 9 |
| Written | 16.03M | 12.01M |
| For each landed rung | 1.23M | 1.33M |
| Rows closed, opened | 45, 47 | 60, 50 |

- **By role:** rungs 3.86M, skeptics 5.45M, record 0.76M, review 0.66M, judge and repair 0.41M, gather 0.37M, landing 0.24M, gate 0.20M, disk 0.07M. Two conversations were written again, 0.87M (skeptics S and F).
- **The skeptics cost more than the workers, and earned it:** they mended 29 faults in finished pieces.
- **The red line.** The class check called `NO CLASS: CONST` new in `OpenTypeCallsCompiled`. J's skeptic wrote that test with a call that nobody makes, and the defect is an old row, R-1689. One line in `known.tsv` settled it. It cost a judge, a repair, 0.41M and 12 minutes.
- **What the last review asked for worked:** the gate did not run whole again (`runsAgain`), and the gather ran every expected failure and found four that had turned, before the gate did.
- **The briefing:** all 18 agents that had one opened it, at their 10th to 15th call.
- **The push at 22:22 UTC.** The coordinator pushed a text of its own, `b4129dfb62`, while the gather had the nine commits on the local `main`. They went along, with four expected failures that had turned, and stood on GitHub for two hours before the gate ended. Nothing came of it. A rung that has to come out would have made it a rewrite of the public history.

**The faults that the review of the merged tree found and the repair left:** one, R-1849, a varargs call at an `if` of pairs. It is old, and has a row and a program. Six gated expected failures that it asked for are on PLAN's line of the checker and not yet written: R-1690, R-1810, R-1846, R-1847, R-1848, R-1849. Its third find, the front matter's words on `override`, is mended.

## 7. What the agents missed

Numbered on from `batch-45-review.md`'s 1770.

- 1771. **A rule tried with plain functions and not with generic ones** (2.2). C's worker and skeptic had long tables of argument forms, and one generic call in them. The skeptic opened a row for that one form and did not ask for its neighbours.
- 1772. **Two rungs made one place each for the same question** (section 4, 1). No skeptic had both diffs before it, and the review of the merged tree looked for wrong answers. Two entries of FACTS then contradicted each other on it.
- 1773. **A test that holds a call which no run makes,** without a look by the class check (section 6).
- 1774. **A design's sentence taken for the code's.** Three facts, F-664, F-666 and F-667, say of the code what the design wanted. The code does it at most places.
- 1775. **A worse kind of failure went through as a point to report** (section 3, R-1831).
- 1776. **A push that took more along than it meant** (section 6).

- 1777. **The programs of `tests/` that the compiled path does not run yet are looked at by nobody.** Step 7 runs its list. The rungs that change how a call is chosen compared the listed ones. 2.1 stood in one of the others.

**Measured twice:** nothing that counts. M's worker compared the class files of all suites and ran 612 programs of `tests/`, though its section asked for neither. That found the dispatch that calls itself, and twelve programs for step 7.

## 8. The question on facts

**What the batch did.** Fifteen drafts of new entries. Twelve became F-664 to F-675, one took F-455's place, one joined another, one was refused: 1 of 15, and 1 of 16 at climb batch 45. Six entries left. Four of these are merges into F-455 that M's own drafts proposed; only F-399 and F-321 left by the question. FACTS went from 523 to 529 entries and grew by 14 KB, 1.6 KB for each landed rung (45: 518 to 530, 29 KB, 2.2 KB).

**So the question kept out no more than before.** Most drafts were written before it stood: the workers had ended by 18:27, and the question came at 21:40. The writer kept nearly all of them, each with a sentence that begins "The choice that a later worker would get wrong". That formula answers the question in form.

**On the entries,** by what I needed for this review:

- **Seven are what the question is for.** F-664, a call holds the declaration that was chosen. F-666, where a native type gets its row. F-667 and F-669, the places for a method's JVM name and for a call's arguments. F-668, why a hidden method stands in an interface of its own. F-672, when a union's name is erased. F-674, which code must save what lies on the stack. Without them a worker writes a second place or a class that the JVM refuses, and the message does not tell them why.
- **One half.** F-665: the check of the tree tells a worker by itself, with the place, that their node lacks something. Worth keeping is the list of what it lets pass.
- **Four are not.** F-670: a test fails at the misuse and names it. F-671: the comment at the head of the class says it. F-673: one half is for the user of the command and belongs in the skill, the other is the class's own comment. F-675: worth keeping are the places that still count by hand, and these are work, so a row or a line of PLAN.
- **Of the fourteen written anew,** F-295 and F-322 said only what works now. F-295 has left since.
- **Five of the new ones and F-455 and F-640 have one form:** "for X there is one place, and it is here". One entry with a line for each place would do for them, and it is what a planner reads first. What each place gets wrong stays with the place, in the code's comment or a row.

**What the question does not ask is whether the entry is right.** The clarity workflow read the batch's 26 whole entries at their sources after the push: 14 held a sentence that would have misled, and for nine of these another entry or row said the opposite (h, `coordinator/process-engineering/question-walkthrough-2026-12-25/evidence/19-the-batchs-own-facts.md`). It took three entries out, by the same question, and opened three rows. The texts became 21 % longer. So the size of FACTS is not helped by either.

**My own reading of five,** F-455, F-666, F-667, F-671 and F-675 as they stand since the workflow, against the code (c). I knew the story, so this is no blind reader. The names, places and limits that I looked up hold, but for two sentences. F-675 says that `instantiateUnion` is right only while each parameter is one reference; it counts a `long` and a `double` as two already, in the team's own lines. And F-671 speaks of classes that come from templates; the loader also sends the run-time descriptor of each plain type through `Stamping.stamp`, with no static arguments, so a new pass meets those too.

**What I would do:** the writer answers for each draft, in one line of the record and not in the entry, what a worker would see if the entry were missing: a test's message, a comment at the place, or nothing. Only "nothing" goes into FACTS.

## 9. The remedies to our own process

Since `0bbfb4d5ef` a commit that mends our process names its test.

**Due now, with what the test shows**

- **`0bbfb4d5ef`, each such commit has the line "Remedy-test:".** Mostly. Eleven commits of that night have it. Of the later ones without it, seven follow up one that has it, and three mend no process. Two bring something of their own and have no line: `9a040e62ba`, which entries the clarity workflow takes and when, and `410cf09a01`, a skeptic's trim is not contested.
- **`1833f2d8dc`, RECORD names the facts that the clarity workflow left out.** Yes, since `75d4c2d7d8`. Its second half waits for the end of phase 6.
- **`ac3255ea00`, the boot prints first the facts under the decisions, whole, then the others.** It will fail. `0718d9c3b0` put the old order back 27 minutes later, "since the order waits for the curator's word". I ran the script: whole entries and openings stand mixed, section by section (o). The commit's title says so, its test line speaks only of the facts of a batch, and I found no item of the queue that asks the curator.
- **The skeptics' trims, for `e7db51e6c0`:** three commits in climb batch 45 and three in 46, before the remedy. That is the number to beat.
- **From the last review's list:** `runsAgain`, worked. Every expected failure in one JVM before the gate, worked, four found. Each commit builds, yes (section 1). No ratio of the second step in the gate's line, done. The rule for a rung that widens a question (item 3) stands in no role file that I found, and section 2 is a case of it.

**Open, for the next review**

- `3d82b9173c` and `badc47b350`: the next planner's transcript shows the record read before the plan, and each rung's list its facts. At 47's landing: drafts refused, and line numbers in FACTS.
- `a74b8bbc1f`: how many drafts the writer keeps out, 1 of 15 today, and how many facts hold a line number, 93 of 529 then.
- `e7db51e6c0`: more than three trims.
- `2c91720c6b` and `0718d9c3b0`: how many of the entries that the workflow had in hand the record landing of 46 still changes; and a blind reader on five.
- `f195625d36`: a test taken away on purpose is cleared without a new run. `0bb2a38eca`: a program at its time limit stays on step 7's list.
- `ac3255ea00`, once the order is decided.

## 10. The six questions on the rewritten worker skill

`process-engineering/skill-principles/MEASURES.md`. Climb batch 45 read the old text, 46 the new one; I counted both in the same way, from the transcripts (o). 46 applied finished patches, and 45 built its own.

1. **Does an agent ask the record first?** All workers and skeptics of both asked it, some six times each. Before their first search of the source: in 45, 4 of 13 workers and 5 of 13 skeptics; in 46, 4 of 9 and 1 of 9. Drafted as new though the ledger had it: none that is recorded in 45, two of some 49 in 46 (R-1310, R-1480), both caught in the run. Not better.
2. **Does it run more than it needs?** Dropped by the file's own rule: the roles ask for it too. For the record: no suite outside the gate in 46, and M's extra comparison found a fault.
3. **Choices that only this review found:** none in either. The roles ask for the choices too, and 46's were mostly the probe's.
4. **What does a skeptic find that no list names?** Mended: 23 in thirteen rungs of 45, 29 in nine of 46. Of a kind that no list names: about three in 45 (a message that advised a program that dies; names with a folder in them; a unit test that let five wrong helpers pass) and two to four in 46 (a refusal that blamed the wrong parameter; a compile that said nothing and ended with 0; a run that judged other code than it ran; a base taken for built that another build had made; the section named the place of the last two). No sign of a gain.
5. **What got past all of them?** Two in 45, one of them older than the batch. In 46 none that it brought, after far more programs than last time, and three older ones that no row held as they are.
6. **Where did the text mislead?** I found no place. The red line came from a case that no text names.

**So: nothing is worse, and nothing shows that it is better.** This count cannot tell more. The direct comparison, one case for three agents, has still not run for `fortress-repo`.

## 11. The cost, in three spans

`spend.py`'s count of the agents, each transcript where it last changed (o).

| Span, UTC, 25 December | Written | |
|---|---|---|
| the landing work of climb batch 45, 05:07 to 11:55 | 39.4M | its own part some 5M: the record landing 2.76M and 1.30M, the review 0.46M. The rest was studies and hooks |
| the preparation, 11:55 to 15:43 | 9.8M | the plan 2.67M, two readers of M and C 2.16M, a whole gate 0.53M |
| the run, 15:43 to 00:19 | 36.5M | the run itself 12.0M |

Two thirds of what was written while the run went had nothing to do with it; the time before it was three quarters. The clarity workflow over the batch's facts came after: 5.9M for 29 entries, half as much as the whole run (h).

## 12. The skills' false sentences

In `fortress-repo` (o, a search of the present text; what is so now: c, h):

1. `SKILL.md:198` and `references/build-and-caches.md`, "Building", the list of the caches folder's files, and lines 76 and 97: the build empties the caches, by a stamp. It empties none.
2. `build-and-caches.md:24`: "`fortress run` is different. It compares nothing." It compares the parts and refuses what does not fit. "Symptoms of a skipped step" with it: old code without a warning, and `NoSuchMethodError`.
3. `references/worktrees.md`: "and empties the caches twice"; "your first `ant compileAll` keeps the seeded caches"; the check of a base build by the presence of the two library jars.
4. `references/compiler.md:72`, "What each path has of its own": the inherited body that is less specific.
5. `compiler.md:119`, a varargs parameter stops with `OptionUnwrapException`; `:122`, both refusals of `override`; `:154`, a call at an assumption of a generic trait; `:159`, `NoSuchMethodError` at a pair (R-1056); `:162`, `VerifyError` around `try`, `label` and `atomic` (R-322, R-526).
6. `compiler.md:240`: an imported component is initialized at its first use. All are, before `run`.
7. `compiler.md:242`: `ManglingClassWriter` stands in `runtimeSystem/` now.
8. `compiler.md`, "Natives", 257 to 285: `BuiltinPrimitiveRewriter` and `fortressTypeForForeignJavaType` are gone; varargs parameters, local functions and object expressions (R-849, R-865); which commands rewrite; arrays skipped; F-321.
9. `compiler.md:325`, "The count stage": it goes on after an api with errors, and after the first stage with errors.
10. `references/tests-writing.md:160` and `sources.md`: the example `XXXOverloadedFnValueCaptured` is gone, and `XXXTryOperandRungE` too.
11. `references/interpreter.md`, "Natives": by P's report, section 9.

New rules that the rungs offer stand in `RECORD.md`, "Rules from the rungs". In `coordinator`, nothing that I found.

## 13. The routing check

- **Rows.** `ledger.py landing-check ad3f58c981`: no finding. Each open row from R-1800 to R-1849 is named in PLAN (o). New: 2.1's row, with F-278's limit. R-1843 and R-773 get section 2's texts. `RECORD.md`'s table lacks R-1849, which stands in its section on the review.
- **PLAN.** Out of date: 18, "Next."; 104, "first R-1797", with R-1056, R-1088, R-1106, R-1230, R-594, R-1420, R-1421 and R-1354; 105, where only R-1695 is left; 116, 120, 124, 143, 206, 210, 213, 214, 218 and 225 to 229, each for a closed row or a piece that is in; 152 goes to PLAN-history. New, without a home: section 4 here, 1 to 4, before the unboxing; the demos (section 1).
- **Review queue.** 720 is decided, and its sentence for the specification comes with walk's half (R-1811). 721 took its default. 722 waits; its text names R-1797, which is closed.
- **`rungs.csv`** ends with climb batch 45: nine rows owed, all at phase 6.
- **The last review's list:** 1, 2, 4 to 7 and 12 are done, 12 as R-1798. 7's `SlowPlace` itself is in no suite; `NumeralPlaceFilledBeforeRun` holds what it showed. 3 is owed. 8 with 9, 10, 11 and 14 stay on PLAN:228, and 13 waits for item 722.
- **Texts.** `Specification/fortress.pdf` and the web pages lack the corrected sentences. `tmp/to-the-agents.txt` can go. INDEX needs this review's line.

## 14. What I did not do

- I read the source of `ClassPlan`, `Entry`, `Conversion`, `Taken`, `TypeClasses`, `ProgramParts` and `Stamping`, and parts of `CodeGen`, `OverloadSet`, `TreeCheck` and `Instantiater`. Of rung S's Scala and P's code for the interpreter I read only the outline.
- The prelude I tried with a few programs. The big comparisons ran on the one library.
- I did not judge walk in those comparisons, and I did not run the programs with more than two threads there.
- I measured no share of the curator's week.

## The list for the next planning

**Ready, no rung needed**

1. **The role files of rungs and skeptics:** a new test that holds a call which no run makes goes through `link-check.sh`, and brings its line of `known.tsv`.
2. **A guard on `main`:** from the first commit of the gather to the landing nothing is pushed from the main tree. A line in `batch.md`, or better, a hook that refuses. (The coordinator: not built. The curator declined it at 22:25 UTC on 25 December: "Why should push be a problem? We are pushing all the time.")
3. **The rule of item 3 of the last list,** in the same files: a rung that changes how a call is chosen tries a plain function, a generic one, a method and an operator.
4. **The boot's order:** ask the curator, or put `ac3255ea00`'s order back.
5. **The record's writer** answers for each draft what a worker would see without it (section 8).

**Before numbers are unboxed, as one rung or two**

6. **One place for a method's JVM name** (section 4, 1): the plan asks `Entry`. With R-1822.
7. **One order of two declarations** (4, 2): the plan hands its order to `OverloadSet`. With R-1310 and R-1821.
8. **One answer for a parameter that becomes a tuple** (4, 3), and **no local counted by hand** (4, 4).

**Silent wrong answers**

9. **R-1831 with R-559 and R-1472:** one spelling for each union (4, 5). It is the one thing that this batch made worse.
10. **A tuple of indices is an `Index` at run time** (2.1). Small, and it stands in the way of each generic use of a matrix.
11. **The choice at written numbers, as one rung on both paths:** R-1705, R-1558, R-1769, R-1840 and R-1843. The generator and the oracle at the end test it. It takes the last list's 8 and 9.
12. **R-773:** a method checked under a condition may be called only where it holds (2.3).
13. **Item 721's rung,** two traits with a hidden method of one name (R-1809), with R-1820.

**Small**

14. Walk's half of item 720 (R-1811), with the specification's sentence.
15. The six expected failures that the merged review asked for (section 6), and one each for 2.1, 2.2 and 2.3.
16. The store's sweep keeps fewer generations.

**A look first**

17. **What holds the demos off the compiled path:** `QuickSort.fss:56` and `List.fsi:132` alone stop some 23 each. This measures the switch-over by the team's own programs.
18. **The compiler's messages that say nothing:** `None.get` at `mg`, the bare `OptionUnwrapException` at `posFeedback`, one error told twice at `IntMap`.
19. **The programs of `tests/` off step 7's list,** run once compiled, old and new, by a skeptic of each batch that changes dispatch. With the demos it took 23 minutes here, both builds side by side.

## The programs

`PairIndex`, against the one library:

    component PairIndex
    export Executable
    object Held[\I extends Any\](i: I) end
    kind[\I extends Index\](x: Held[\I\]): String = "held index"
    kind(x: Any): String = "any"
    isIndex(x: Any): String = typecase x of Index => "an Index"; else => "no Index" end
    run(): () = do
        p: (ZZ32, ZZ32) = (1, 2)
        a: Any = Held[\ZZ32\](1)
        b: Any = Held[\(ZZ32, ZZ32)\](p)
        println("one, typed " kind(Held[\ZZ32\](1)) ", held at Any " kind(a) ", " isIndex(1))
        println("pair, typed " kind(Held[\(ZZ32, ZZ32)\](p)) ", held at Any " kind(b) ", " isIndex(p))
        println("a rank-2 array's pairs of index and value: " (array[\ZZ32\](2, 3).fill(7)).indexValuePairs.size)
    end
    end

`CondArg`:

    component CondArg
    export Executable
    trait Shows end
    trait Tagged[\T\] end
    trait Extra[\T\] end
    needs(x: Shows): String = "a Shows"
    two(x: Shows): String = "a Shows"
    two(x: Any): String = "any"
    gen[\T extends Any\](x: Tagged[\T\]): String = "a Tagged"
    over[\T extends Any\](x: Tagged[\T\]): String = "a Tagged"
    over(x: Any): String = "any"
    say(n: ZZ32, f: () -> String): () = do
        s: String = try f() catch e Exception => "raised" end
        println(n " " s)
      end
    object Taker
      takes(x: Shows): String = "a Shows"
    end
    object Holder[\E extends Any\](v: E) extends { Extra[\Holder[\E\]\] where { E extends Shows } }
      h1(): String = needs(v)
      h2(): String = two(v)
      h3(): String = Taker.takes(v)
      h6(): Shows = v
    end
    object Held[\E extends Any\](v: E) extends { Extra[\Held[\E\]\] where { E extends Tagged[\E\] } }
      h4(): String = gen(v)
      h5(): String = over(v)
    end
    kept(x: Any): String = typecase x of Shows => "a Shows"; else => "no Shows" end
    run(): () = do
        println("1 " Holder[\ZZ32\](3).h1())
        println("2 " Holder[\ZZ32\](3).h2())
        println("3 " Holder[\ZZ32\](3).h3())
        println("6 " kept(Holder[\ZZ32\](3).h6()))
        println("5 " Held[\ZZ32\](3).h5())
        println("4 " Held[\ZZ32\](3).h4())
    end
    end

`GenPairChoice`:

    component GenPairChoice
    export Executable
    gen[\T extends Any\](z: T, p: (ZZ64, ZZ64)): String = "pair of ZZ64"
    gen[\T extends Any\](z: T, p: Any): String = "any"
    plain(z: String, p: (ZZ64, ZZ64)): String = "pair of ZZ64"
    plain(z: String, p: Any): String = "any"
    one[\T extends Any\](z: T, n: ZZ64): String = "ZZ64"
    one[\T extends Any\](z: T, n: Any): String = "any"
    run(): () = do
      w: ZZ64 = 7
      println("plain, written " plain("s", (w, 2)))
      println("generic, written " gen("s", (w, 2)))
      println("generic, block " gen("s", do j = 1; (w, 2) end))
      println("generic, typed " gen("s", (w, w)))
      println("generic, numerals " gen("s", (1, 2)))
      println("generic, a numeral " one("s", 2))
      println("generic, a block's numeral " one("s", do j = 1; 2 end))
    end
    end

**The generator and the oracle of the choice at written numbers.** `python3 -I gen2.py SEED NAME > NAME.fss` writes ten overload sets, plain, generic, with an argument before, and as methods, with six calls each. Each call prints its number and the declaration that ran. `oracle.py`, `expected(ARGUMENT, DECLARATIONS)`, gives what the rule asks: `mixed`, where two typed values meet in one place and the join is a union, and `amb`, where no declaration is the most specific. What prints otherwise is a find or one of R-1705, R-1769, R-1843.

`gen2.py`:

    import random,sys
    seed,name=int(sys.argv[1]),sys.argv[2]; R=random.Random(seed)
    S1=[['ZZ64','Any'],['ZZ32','ZZ64','Any'],['RR64','Any'],['ZZ64','RR64','Any'],['NN32','Any'],['ZZ','Any'],['QQ','Any'],['ZZ64','Number','Any'],['ZZ32','RR64','Any'],['ZZ64','String','Any']]
    S2=[['(ZZ64, ZZ64)','Any'],['(ZZ32, ZZ64)','(ZZ64, ZZ32)','Any'],['(ZZ64, Any)','Any'],['(ZZ64, RR64)','Any'],['(RR64, RR64)','(ZZ64, ZZ64)','Any'],['(ZZ64, (ZZ64, ZZ64))','Any'],['((ZZ64, ZZ32), RR64)','Any'],['(ZZ64, ZZ64)','(Number, Number)','Any'],['(Any, ZZ64)','Any'],['(ZZ32, ZZ32)','(ZZ64, ZZ64)','Any'],['(ZZ64, ZZ64, ZZ64)','Any']]
    ATOM={'k':'ZZ32','w':'ZZ64','n':'NN32','x':'RR64','s':'String'}
    def atom():
        return R.choice(['k','w','k','n','x','1','2','7','2.5','s']) if R.random()<.95 else 'c'
    def shape(d,el):
        if d==0: return el()
        m=R.choice([2,2,2,3])
        return '('+', '.join(shape(d-1 if R.random()<.35 else 0,el) for _ in range(m))+')'
    def fill(t):   # an argument in the shape of the type t
        t=t.strip()
        if t.startswith('('):
            parts=[];d=0;cur=''
            for ch in t[1:-1]:
                if ch==',' and d==0: parts.append(cur);cur='';continue
                d+=ch=='(';d-=ch==')';cur+=ch
            parts.append(cur); return '('+', '.join(fill(p) for p in parts)+')'
        if t=='Any': return atom()
        if t=='Number': return R.choice(['k','w','x','3','2.5'])
        if t=='String': return 's'
        return {'ZZ64':['w','k','1','2'],'ZZ32':['k','k','3'],'RR64':['x','k','2.5','4'],'NN32':['n','1'],'ZZ':['w','k','5','n'],'QQ':['k','w','3']}[t][R.randrange({'ZZ64':4,'ZZ32':3,'RR64':4,'NN32':2,'ZZ':4,'QQ':3}[t])]
    def form(e):
        f=R.random()
        if f<.25: return e()
        if f<.65: return 'if b then '+e()+' else '+e()+' end' if R.random()<.7 else 'if c then '+e()+' else '+e()+' end'
        if f<.0: return 'try '+e()+' catch q Boom => '+e()+' end'
        if f<.80: return 'typecase o of String => '+e()+'; else => '+e()+' end'
        if f<=1: return 'do j = 1; '+e()+' end'
        if f<.95: return 'atomic '+'do '+e()+' end'
        return 'label l if c then exit l with '+e()+' end; '+e()+' end l'
    decl=[];calls=[]
    sets=R.sample(S1,4)+R.sample(S2,6)
    for i,ts in enumerate(sets):
        f='f%d'%i; kind=R.choice(['fn','gen','gen','meth','second'])
        if kind=='meth':
            decl.append('object H%d\n'%i+''.join('  %s(x: %s): String = "%s"\n'%(f,t,t) for t in ts)+'end'); call=lambda a,i=i,f=f:'H%d.%s(%s)'%(i,f,a)
        elif kind=='fm':
            decl.append('object H%d\n'%i+''.join('  %s(self, x: %s): String = "%s"\n'%(f,t,t) for t in ts)+'end'); call=lambda a,i=i,f=f:'%s(H%d, %s)'%(f,i,a)
        elif kind=='second':
            decl+=['%s(z: ZZ32, x: %s): String = "%s"'%(f,t,t) for t in ts]; call=lambda a,i=i,f=f:'%s(k, %s)'%(f,a)
        elif kind=='gen':
            decl+=['%s[\\T extends Any\\](z: T, x: %s): String = "%s"'%(f,t,t) for t in ts]; call=lambda a,i=i,f=f:'%s(s, %s)'%(f,a)
        else:
            decl+=['%s(x: %s): String = "%s"'%(f,t,t) for t in ts]; call=lambda a,i=i,f=f:'%s(%s)'%(f,a)
        for _ in range(6):
            t=R.choice([u for u in ts if u!='Any']) 
            calls.append(call(form(lambda:fill(t))))
    print('component',name);print('export Executable');print('object Boom extends UncheckedException end')
    print('\n'.join(decl))
    print('go(k: ZZ32, w: ZZ64, n: NN32, x: RR64, s: String, b: Boolean, c: Boolean, o: Any): () = do')
    for i,cx in enumerate(calls): print('  println("%d " (%s))'%(i,cx))
    print('end\nrun(): () = go(1, 2, 3, 4.5, "s", true, false, "o")\nend')

`oracle.py`:

    import re
    ATOM={'k':'ZZ32','w':'ZZ64','n':'NN32','x':'RR64','s':'String'}
    NUMT={'ZZ32','ZZ64','NN32','RR64','ZZ','QQ'}
    def split(s):
        out=[];d=0;cur=''
        for ch in s:
            if ch==',' and d==0: out.append(cur.strip());cur='';continue
            d+=ch=='(';d-=ch==')';cur+=ch
        out.append(cur.strip()); return out
    def parse(s):
        s=s.strip()
        if s.startswith('(') : return tuple(parse(p) for p in split(s[1:-1]))
        return s
    def results(e):
        e=e.strip()
        for pat in (r'if [bc] then (.*) else (.*) end$',r'try (.*) catch q Boom => (.*) end$',r'typecase o of String => (.*); else => (.*) end$',r'label l if c then exit l with (.*?) end; (.*) end l$'):
            m=re.match(pat,e)
            if m: return [parse(m[1]),parse(m[2])]
        m=re.match(r'(?:do j = 1;|atomic do) (.*) end$',e)
        if m: return [parse(m[1])]
        return [parse(e)]
    def sub(a,b): return a==b or b=='Any' or (b=='Number' and a in NUMT)
    def leafok(l,t):
        if isinstance(t,tuple): return isinstance(l,tuple) and len(l)==len(t) and all(leafok(a,b) for a,b in zip(l,t))
        if t=='Any': return True
        if isinstance(l,tuple): return False
        if l in ATOM: return sub(ATOM[l],t)
        if '.' in l: return t in ('RR64','QQ','Number')
        return t in NUMT or t=='Number'
    def below(a,b):
        if b=='Any': return True
        if isinstance(a,tuple) and isinstance(b,tuple): return len(a)==len(b) and all(below(x,y) for x,y in zip(a,b))
        if isinstance(a,tuple) or isinstance(b,tuple): return False
        return sub(a,b)
    def leaves(r): return [x for p in r for x in leaves(p)] if isinstance(r,tuple) else [r]
    def mixed(rs):
        # some place holds typed values of two number types
        if len(rs)<2: return False
        a,b=rs
        if isinstance(a,tuple)!=isinstance(b,tuple) or isinstance(a,tuple) and len(a)!=len(b): return True
        if isinstance(a,tuple): return any(mixed([x,y]) for x,y in zip(a,b))
        return a in ATOM and b in ATOM and ATOM[a]!=ATOM[b] or (a in ATOM)!=(b in ATOM) and not leafok(a if b in ATOM else b, ATOM[a if a in ATOM else b])
    def expected(e,ds):
        rs=results(e); 
        if mixed(rs): return 'mixed'
        ts=[parse(d) for d in ds]
        ap=[d for d,t in zip(ds,ts) if all(leafok(r,t) for r in rs)]
        mn=[d for d in ap if all(below(parse(d),parse(o)) for o in ap)]
        if not mn: return 'amb'
        return mn[0]
    def numerals_only(e): return all(l not in ATOM for r in results(e) for l in leaves(r))

**The hierarchies in other forms.** `python3 -I cross.py SEED FILE...` changes a program of `compile-ladder/rung-one-plan-of-a-class`'s generators in place, so that each body, argument and receiver stands in another form with the same value. The program's own expected values stay right.

    # cross.py SEED FILE...: put the bodies, the arguments and the receivers of a program of hierarchies.py or gen2.py into other forms with the same value
    import random,re,sys
    R=random.Random(int(sys.argv[1]))
    HELP='''object Bang extends UncheckedException end
    yesQ(): Boolean = true
    idQ[\\Tq extends Any\\](x: Tq): Tq = x
    workQ(n: ZZ32): ZZ32 = do
        var t: ZZ32 = 0
        for i <- seq(0#n) do t := t + 1 end
        t
      end
    fstQ(a: String, b: ZZ32): String = a
    sndQ(b: ZZ32, a: String): String = a
    wideQ(x: Any): Any = x
    '''
    def body(t,res):
        q='"%s"'%t
        B=['label lQ if yesQ() then exit lQ with %s end; "no" end lQ'%q,
           'try idQ(%s) catch e Bang => "no" end'%q,
           'atomic do %s end'%q,
           'typecase wideQ("s") of q: String => %s; else => "no" end'%q,
           'do fQ = fn (z: ZZ32): String => idQ(%s); fQ(3) end'%q,
           'do var rQ: String = "no"; for i <- seq(0#2) do rQ := %s end; rQ end'%q,
           'if yesQ() then %s else throw Bang end'%q,
           'do (pQ, qQ) = (%s, workQ(2)); pQ end'%q,
           'fstQ(idQ(%s), workQ(3))'%q, 'sndQ(workQ(3), try %s catch e Bang => "no" end)'%q,
           'do (pQ, qQ) = if yesQ() then (%s, workQ(2)) else ("no", 1) end; pQ end'%q, q]
        if res in('Object','Any'):
            B+=['if yesQ() then %s else workQ(1) end'%q,'do uQ = if yesQ() then %s else workQ(1) end; uQ end'%q,
                'do uQ = if yesQ() then %s else workQ(1) end; gQ = fn (z: ZZ32) => uQ; gQ(1) end'%q,'try if yesQ() then %s else 3 end catch e Bang => 4 end'%q]
        return R.choice(B)
    TY={'o':'Object','f':'Fruit','c':'Citrus','a':'Any'}
    def arg(a,first=True):
        a=a.strip()
        if not re.fullmatch(r'[ofca][A-Za-z]\w*',a) or R.random()<.35: return a
        if a in FREE: return a
        F=['if yesQ() then %s else %s end','try %s catch e Bang => %s end','label lA if yesQ() then exit lA with %s end; %s end lA','(if yesQ() then %s else throw Bang end)','idQ(%s)','do %s end','atomic do %s end']
        f=R.choice(F); return f%((a,)*f.count('%s'))
    def split(s):
        o=[];d=0;c=''
        for ch in s:
            if ch==',' and d==0: o.append(c);c='';continue
            d+=ch in'([{';d-=ch in')]}';c+=ch
        return o+[c]
    FREE=set()
    for fn in sys.argv[2:]:
        t=open(fn).read()
        if fn.endswith('.fsi'): continue
        t=re.sub(r'(: (String|Object|Any)) = "([^"]*)"',lambda m:m[1]+' = '+body(m[3],m[2]),t)
        def call(m):
            pre,rcv,nm,args,post=m[1],m[2],m[3],m[4],m[5]
            a=', '.join(arg(x) for x in split(args)); q=R.random()
            r=rcv if q<.6 else 'idQ(%s)'%rcv if q<.8 else '(try %s catch e Bang => %s end)'%(rcv,rcv)
            return pre+r+'.'+nm+'('+a+')'+post
        t=re.sub(r'(say\(\d+, "[^"]*", )(r)\.(\w+)\(([^()]*)\)(\)\n)',call,t)
        def fcall(m):
            a=', '.join(arg(x) for x in split(m[3])); q=R.random()
            r='r' if q<.6 else 'idQ(r)' if q<.8 else 'try r catch e Bang => r end'
            return m[1]+m[2]+'('+r+', '+a+')'+m[4]
        t=re.sub(r'(say\(\d+, "[^"]*", )(\w+)\(r, ([^()]*)\)(\)\n)',fcall,t)
        t=re.sub(r'(export \w+\n)',lambda m:m[1]+HELP,t,1) if fn.endswith('.fss') else t
        open(fn,'w').write(t)
