<!-- The technical debt of the compiled path's code generator (compiler/codegen/, NamingCzar, OverloadSet, OverloadRewriteVisitor, nativeInterface/, optimization/ and asmbytecodeoptimizer/): ten design faults that make its changes hard, slow or unsafe, apart from the duplicated decisions that the architecture review of 2026-12-14 named, ranked by worth, each with its cost and evidence, the design proposed, its steps, size and risk, and whether the unboxing work needs it first; then what is sound, what is dead, and the order. Written on 2026-12-22 by an Opus reviewer for the curator's review of code quality before the next batches, from `main` at `70ca26b27f`. No source was changed, and no build, suite or compile was run. The figures come from the gap ledger, git history, one jar that a gate had left, and one small Java model. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`; `CodeGen.java`, `VarCodeGen.java` and the other class writers are in its `compiler/codegen/`. -->

# The code generator's design faults, and what to change before unboxing

## 0. The answer in short

The code generator turns the checked syntax tree straight into JVM bytecode in one pass. Three facts that it needs all the time are written down nowhere, so each place works them out again:

- **which declaration a call calls** (G1);
- **what form a value has where it stands**: which JVM type, in how many slots (G2);
- **which method answers at which signature in a class** (G4).

I read the 230 rows of the gap ledger classed as code-generator gaps and assigned each to a root cause. 99 of them come from these three facts and from two causes beside them (type assumptions, under G1, and the dispatch methods' type inference, G5), and so do 46 of the 97 that are open. The unboxing work asks the same three questions again for every flat type, so it would add its cases at each place.

A fourth fact is about safety. Nothing checks that the classes written fit together, so a mistake shows only when some program runs into it (G3). At least 104 of the 230 rows are such mistakes.

| | finding | rungs | before the unboxing work? |
|---|---|---|---|
| G1 | the generator looks up again the declaration that the checker chose | 2.5 | **yes**, before C2a |
| G2 | an expression's code does not say what it leaves on the stack | 2 | **yes**, before C2a |
| G3 | no check that the written classes link | 1 | **yes**, first of all |
| G4 | seven passes decide which methods a class holds, and seven writers write its forwarders | 1.5 to 2 | **yes**, before C2a if it fits, before L3a at the latest |
| G5 | each dispatch method carries its own copy of type inference as bytecode | 1.5 | with C3 |
| G6 | the generator stops at its first refusal, and a tool patches its source to get past that | 0.5 | no, but it frees the refactorings |
| G7 | whether a numeral is a constant depends on which files a cache holds | 0.5 | before the next timing that compares two builds; inside or after C1 |
| G8 | declarations have no order of their own | 0.5 | no; it protects the byte oracle |
| G9 | one class of 10,798 lines, driven by mutable fields | 1 | gains from it |
| G10 | debugging work done with debugging off, and dead code | 0.25 | no |

The names C1, C2a, C3, L3a and so on are the rungs of `representation-design/00-rungs.md`. That table has none of G1, G2, G3 or G5 to G10. It leaves G4 in the clean-up pile, as N1.

## 1. What the figures rest on

- **The ledger.** 230 rows have the class `(codegen)`; 97 are open. I assigned rows to a root by their claims and notes. That is my judgement, and the rows are listed in each finding so that it can be checked. No row is in two of the five lists.
- **The history.** `git log 75cca6683..HEAD` (the seal to now) gives 60 commits that change `CodeGen.java`. It grew from 6,750 to 10,798 lines, 404 methods, 16 of them over 100 lines. `OverloadSet.java` went from 2,612 to 3,124 lines in 19 commits.
- **The jar.** I counted the methods of `FortressLibrary`'s jar as climb batch 42c's gate compiled it on 2026-12-20, with the program in the appendix: 1,585 classes, 10,670 methods with code, 94,336 instructions.
- **"Read"** means read in the code, with no run that shows it. **"Judgement"** is mine.

## 2. The findings

### G1. The generator looks up again the declaration that the checker chose

**What is wrong.** The checker picks one declaration for each call. The tree then carries a name and an arrow type, but not the declaration. A dotted call has `MethodInvocation(obj, method, staticArgs, arg, overloadingType, overloadingSchema)` (`ProjectFortress/astgen/Fortress.ast:981`), and the arrow is the method's type at the receiver's instance, not as declared. So the generator searches the tables again. It has a search of its own for each kind of call:

- `functionalRefToPackageClassAndMethod` (`CodeGen.java:5666`) and `receiverOfTemplate` (`:5526`);
- a block that its authors marked `BEGIN AMAZING HACK`, which finds an operator parameter's name by comparing texts (`:5575`);
- `coveredApiCallTarget` and `coveredApiGenericCallTarget` (`:2409`, `:2373`), and `declarationAt` (`:5360`);
- `genericMethodFinderName` (`:3939`), which renders each candidate's type as a string and compares the strings;
- `genericMethodTakesOneParameter` and `callTakesTupleBoxed` (`:8945`, `:8969`);
- `intersectionMethodOwner` and `typeVariableMethodOwner` (`:9049`, `:9088`), `emitBodyGivenBy` (`:8562`) and `varargsCallDispatches` (`:9297`).

These searches and their helpers are 513 lines. The JVM name, owner and signature of the result are then built from strings at each site: `CodeGen` and `OverloadSet` name `jvmSignatureFor` on 42 lines, `genericFunctionPkgClass` on 20 and `genericMethodName` on 19. The code that writes the method builds them separately.

**What it has cost.** 27 rows are calls that name a method that no class holds, or that run another declaration than the checker chose, 17 of them open: R-537, R-594, R-643, R-815, R-972, R-994, R-1013, R-1035, R-1084, R-1098, R-1141, R-1143, R-1257, R-1265, R-1306, R-1307, R-1308, R-1333, R-1402, R-1421, R-1422, R-1489, R-1492, R-1498, R-1507, R-1572, R-1574. In some of them the hand-over leaves declarations out of the call's set, which is the checker's half. 12 of the 60 commits change one of these searches. Type assumptions (`asif`) are the plainest case. An assumption means "call the declaration that these types choose", and without the declaration it took about 280 lines (`:8470-8750`) and eight rows of its own, seven of them forms still refused: R-818, R-940 (fixed), R-1088, R-1216, R-1217, R-1218, R-1219, R-1251.

**What it will cost.** A call on `RR64` must know whether the method was declared `f(x: RR64)`, which can take a bare `double`, or `f(x: T)` in a generic trait used at `RR64`, which takes a box. The arrow is `RR64 -> …` in both cases. Tuples ask this question today: `callTakesTupleBoxed` and `paramTypeAtInstance` (`:1004`) exist only to answer it, and tuples account for R-832, R-992, R-1054, R-1055, R-1056, R-1171 and R-1368. Unboxing makes the question general.

**The design.** One record, here called an entry, for a declaration at an instance: the owner class, the JVM name, the signature, the call instruction, and the form of each parameter and of the result. One function computes it from the declaration. The code that writes a method and the code that calls it both ask that function. The call gets the declaration from the tree, where the checker recorded it. An unboxed entry (`$u`) is then one more answer of the same function.

**Steps.**
1. The checker records the chosen declaration's unambiguous name and its declaring trait on `MethodInvocation`, as `Overloading` already does for functions. 0.5 rung, half of it in the checker's area.
2. The function, asked first by the code that writes methods and by `OverloadSet`'s arms. The byte oracle proves it. 1 rung.
3. The calls, one kind in each commit, each deleting its search. The oracle proves the kinds that change nothing. Where an answer changes, that is a row closing, with its test first. 1 rung.

**Size and risk.** 2.5 rungs. The risk is medium: many places, but each step is checkable. Run 4's C6 makes one piece of it (a template's identity read in one place), so G1 goes after C6.

**For unboxing: needed first**, by P-204: C2a and C3 both add to this decision.

### G2. An expression's code does not say what it leaves on the stack

**What is wrong.** `CodeGen` is a visitor that returns nothing (`NodeAbstractVisitor_void`). After it compiles an expression, the caller assumes one object reference of the expression's static type. The code says so: "For now we always have 1 pointer on stack" (`CodeGen.java:2564`), "Each argument is a reference, as every Fortress value is" (`:10498`), `sizeOnStack = 1` under a TODO (`VarCodeGen.java:57-58`), one slot for each local (`CodeGenMethodVisitor.java:205`). What is really there differs often: `self` at a type below its trait, a tuple as one value or as its elements, two arms that meet only at `Object`. Three things follow:

- **Seven casts**, each with its own rule for when to cast: `conditionallyCastParameter` (`:9504`), `castToTypeBelow` (`:9467`), `castReceiver` (`:9120`), `castArmResultToRange` (`OverloadSet.java:2198`), `castCellValue` (`VarCodeGen.java:405`), the cast of a type clause's name (`:3534`), and bare `generalizedCastTo` calls.
- **Four functions that evaluate arguments**: `genParallelExprs` (`:2697`), `forExprsSerial` (`:6990`), `evaluateSubExprsAppropriately` (`:7068`) and `evalArg` (`:9374`). They differ. Only three of them tell an overloaded function's name which arrow type receives it (`receiveAt`), so an operator's operand is not told unless it forks (read).
- **Code that needs an empty stack is used where it is not empty.** A `try`, a `label` or an `atomic` block branches from a handler, and the JVM clears the stack there. As a call's second argument, each gives a class that fails verification.

**What it has cost.** 21 rows, 10 open: R-322, R-340, R-365, R-526, R-695, R-819, R-991, R-1030, R-1031, R-1050, R-1051, R-1053, R-1067, R-1070, R-1080, R-1104, R-1137, R-1166, R-1169, R-1542, R-1562. The fixes came one place at a time: `forIf` casts each arm and `forTypecase` does not, which is R-1070 beside the fixed R-1051. The fork code works around the empty-stack rule instead of being free of it (`mayRunInLine`, `:2682`).

**What it will cost.** The design's first rule is "slots only where the producer gives them and the consumer takes them" (`representation-design/01-table-and-codegen.md`, section 3). The visitor has no way to say either. The prototype of unboxing had to build a second emitter beside the visitor, `ubEmit`, `ubDirect` and `ubExprKind`: 511 lines for two types, inside one method only (`perf-probes/unboxing-slice2/REPORT.md`, section 3).

**The design.** Compiling an expression takes a place, which says what form its consumer wants, and returns the form that it left. One function converts a form to what the place wants, and is the only caster and, later, the only boxer. One function evaluates an argument list, and puts earlier arguments in locals where a later one needs an empty stack. One small class reads a signature and says, for each parameter, its slot and its load instruction.

**Steps.** Each keeps every class byte for byte, until the row fixes:
1. One argument evaluator in place of four. 0.5 rung.
2. The parameter layout, used by the twelve or so places that write `ALOAD i` for the i-th parameter by hand (`:1612`, `:4778`, `:6258`, `:6809`, `:6840`, `:9364`, `:10125`, `:10468`, `:10508`, three in `OverloadSet.generateCall`, `FortressMethodAdapter.java:362`), and by the allocation of locals. 0.5 rung.
3. Place and form through the visitor, with the one conversion. 1 rung.
4. Then the open rows, tests first, inside step 3 or as filler.

**Size and risk.** 2 rungs, soft. Low to medium risk: every form is a reference until C2a adds others, so the oracle covers the change.

**For unboxing: needed first.** C2a adds forms to this structure, and has none to add them to today.

### G3. Nothing checks that the written classes link

**What is wrong.** A compile ends when the jar is written. Whether each call names a method that exists, whether each class answers every method of its interfaces, and whether each method passes the verifier, is learned when a program happens to load and call it. There is a switch, `fortress.bytecode.verify` (`CodeGenClassWriter.java:164`). `default_repository/configuration:54` sets it to false, and no test or tool of the gate sets it to true. It prints to standard output and stops nothing. As I know ASM, its checker also loads the classes that it compares, which do not exist yet (not run here).

**What it has cost.** At least 104 of the 230 rows name the JVM, or the library that writes class files, refusing what was written, 39 of them open: verification errors in 32, `NoClassDefFoundError` or an unreadable class in 26, `NoSuchMethodError` in 23, a method or an entry written twice in 15, `AbstractMethodError` in 13 (a search of the claims, so a lower bound; some name two). The record calls them walls that "stand one behind another" (P-33): the library compiled, and each next program ran into the next one. The missing bridges of G4 were each found so (R-1140, R-1149, R-1170, R-1234, R-1351, R-1357, R-1363).

**What it will cost.** Each unboxed entry has a boxed twin, written by one layer and called by another. The design names the risk itself: "A rung that forgets one gets an `AbstractMethodError` at the first call" (document 1, section 10, risk 11). The byte oracle cannot help, because those rungs change the bytes.

**The design.** A small Java tool that reads a folder of jars and checks:
1. every reference to a method, field or class resolves, by the JVM's rules;
2. every class that can be instantiated has a body for each method of its interfaces;
3. every method verifies, by the frame registry's class headers, which load nothing;
4. the same for each instance of a template that the jars name, expanded without being loaded, as `ManglingClassWriter.stampedHeader` already does for a header.

The gate runs it over the jars that its suites leave, which costs no compile. It starts report-only, with today's findings as its baseline, and turns red when a new one appears.

**Size and risk.** 1 rung: half for 1 to 3, half for 4. Low risk, since it changes no compiler code. It cannot see a call that runs the wrong body, and an instance made only from run-time types stays outside it.

**For unboxing: first of all.** It is the cheapest finding here, and it guards each of the others.

### G4. Seven passes decide which methods a class holds

**What is wrong.** Which method answers at which signature in a class is decided by `dumpMethodChaining`, `dumpOverloadedMethodChaining`, `overrideBridges`, `laterSupertraitBridges`, `tupleElementsMethods`, `narrowingBridges` and the dispatch methods (`CodeGen.java:859-2255`). Each asks the checker for all inherited methods and filters them by its own rule. They meet only in the class writer, which drops a bridge whose name and signature are taken (`CodeGenClassWriter`). The architecture review named this as N1 and put it in the clean-up pile, since the forwarders "go through one funnel". I report it again because two facts change its place:

- **There is no one funnel.** Seven writers emit forwarders today: `InstantiatingClassloader.forwardingMethod`, `tupleElementsBridge` (`:1046`), the body in `tupleElementsMethods` (`:1561`), `genericNarrowingFinder` (`:1659`), `functionalForwardingMethod` (`:4751`), `forwardToMember` (`:10457`) and `forwardToPrincipal` (`:10493`). An unboxed twin added where that review says, in `generateForwardingFor` and `tupleElementsBridge`, reaches the first two.
- **Forwarders are half of the code.** 4,331 of the 8,379 methods in the library's jar, initializers left out, load their parameters, make one call and return (measured). Each one with a flat type in its signature gets a twin.

**What it has cost.** 27 rows, 5 open: R-565, R-571, R-724, R-732, R-733, R-790, R-990, R-992, R-1091, R-1099, R-1106, R-1138, R-1140, R-1149, R-1170, R-1171, R-1230, R-1234, R-1244, R-1281, R-1351, R-1357, R-1363, R-1368, R-1435, R-1457, R-1464. Twelve of the 60 commits change these passes, as many as change G1's searches. The history shows the pattern: a program found a missing bridge, the fix added a pass for that shape, and the next program found the next shape. `laterSupertraitBridges` now needs a comment of 19 lines to say which cases the other passes leave to it (`:1454`).

**The design.** One plan for each class: a table from name and signature to what stands there, which is a body, a dispatch over a set, a forward to an entry (G1), or abstract. One function computes it from one list of inherited declarations at the type's instance. One writer writes it. A gap in the plan is an error when the class is written, not when it runs.

**Steps.** 1: compute the plan beside today's passes, and compare it with what they wrote, over both libraries and the tests. 2: write from the plan and delete the passes. The order of methods changes, so the oracle compares each class's methods as a set. 3: the open rows.

**Size and risk.** 1.5 to 2 rungs. This is the riskiest of the ten: the passes hold rules learned from 22 closed rows. Step 1 is what makes it safe, and it can stop there and still be worth having.

**For unboxing.** Before L3a at the latest, which adds bridges in stamped classes. Before C2a if the batch has room: otherwise C2a adds its twin at several writers and G4 removes them again.

### G5. Each dispatch method carries its own copy of type inference

**What is wrong.** `OverloadSet.generateCall` is one method of 502 lines (`OverloadSet.java:1534`). For a generic arm it writes, as bytecode in the dispatch method, the whole inference of the arm's static arguments: the lower bounds, the comparisons, the joins, the upper bounds, the array of descriptors (`:1670-2000`). It is a third inference beside the checker's and walk's, it can be tested only through whole programs, and one case throws "not implemented".

**What it has cost.** 16 rows, 7 open: R-411, R-413, R-493, R-495, R-496, R-538, R-699, R-1212, R-1278, R-1300, R-1353, R-1354, R-1364, R-1437, R-1568, R-1587. `generateCall` was changed by 11 commits, more than any other method of the two files (by the method that git names above each change). In size (measured): the 115 dispatch methods with a generic arm have a median of 218 bytes and a largest of 2,872, and 34 of them are over 325 bytes, where HotSpot's optimizing compiler stops inlining a hot method. Of the 135 without one, 8 are over. (The second group counts every method with two type tests, so a few `typecase`s are in it.) F-302 and F-501 show what that limit costs microGPT.

**The design.** The arms as data beside the dispatch method, which rung C3 plans anyway for the loader. The method keeps its type tests for plain arms. For a generic arm it calls one run-time function with the arm's data and the arguments, and that function infers, checks the bounds and returns the instance. It is ordinary Java with unit tests, and R-1587's size condition gets a place to be tested.

**Size and risk.** 1.5 rungs, in or right after C3. Medium risk: the generic arms are on hot paths until the loader chooses statically, so it must be timed before it lands. That the shorter methods help the inliner is my inference.

**For unboxing.** It gains from it, and does not wait for it.

### G6. The generator stops at its first refusal

**What is wrong.** `sayWhat` throws (`CodeGen.java:2530`; 67 uses), other walls throw plain Java exceptions, and nothing catches either for a declaration. So a user with three unsupported constructs learns of one. 29 rows, 11 of them open, are the generator crashing or stopping, many with a bare Java exception and no place.

**What it has cost.** To list all refusals of the library, the gate's distance stage makes its own copy of `CodeGen.java` by replacing exact pieces of its text (`explorations/coordinator/tools/distance/shadow-patch.py:173-260`). So that text cannot change freely. K2 had to respell two of the pieces (`reviews/batch-42c-review.md:34`), K1's brief tells its worker to leave the text alone, and K3's to run the stage again because its edits may reach it. Every refactoring in this report reaches it.

**The design.** The component's loops compile each declaration with a generator of its own, catch its failure, record it as a static error with its place, and go on; a compile with errors writes no jar. The distance stage reads that list, and the patch of `CodeGen.java` is deleted.

**Size and risk.** 0.5 rung, low risk. Tests that expect one compiler exception by its key must be read first.

**For unboxing.** Not needed, but worth doing before G1, G2 and G4.

### G7. Whether a numeral is a constant depends on which files a cache holds

**What is wrong.** At a built-in number type, a numeral becomes a JVM constant if `NumeralCoercionFold` can evaluate the library's coercion. It reads that body from the library component's entry in `analyzed_cache`, and "a stale or missing entry gives null" (`NumeralCoercionFold.java:91-125`). Then the numeral becomes a static field read with a null check, filled by a call.

**What it has cost.** R-1576: one source, one compiler, two sets of class files, 5 of a program's 8 classes differing. Its notes say that the cause was not looked for. This is the cause as I read it: the four ways of compiling that the row lists give a constant exactly where the library's analyzed entry is there. The byte oracle must compile both sides cold for this reason. It also means that two timings of one program can differ by whether its numerals were constants (read).

**The design.** At a type that has a base row in C1's table, the numeral's constant comes from the row, by the exact rounding that the generator already has (`roundToDouble`, `roundToFloat`). It reads no file. The evaluation of a coercion's body stays for a program's own types, whose component is in hand. Where another component's body is needed and missing, the compile analyzes it or fails, and never changes the code silently. The values do not change, so P-176 holds.

**Size and risk.** 0.5 rung, in or right after C1. Low risk. Until then, a timing should say that the caches held the library's analyzed entries.

### G8. Declarations have no order of their own

**What is wrong.** `compiler/index/Functional` has no order and no hash of its own, so a hash set of declarations iterates in the order of the JVM's identity hashes, which differs between runs. Each place that writes something from such a set must remember to sort.

**What it has cost.** R-996 and R-1484 (two compiles, two orders), seven orders written separately (five comparators in `CodeGen.java`, `ARM_ORDER` and `MEMBER_ORDER` in `OverloadSet.java`), and six JUnit classes that each hold one order still. F-232 is the same fault in the syntax tree's nodes, cured once at the root.

**The design.** Each declaration gets its place in the source as its identity when the index makes it: api, line, column, and a number for made-up ones. Its hash and its order come from that, and the index's sets keep insertion order. The seven orders become one. The index is in the area of the review of the phases, so the detail is theirs.

**Size and risk.** 0.5 rung. The order of the output changes once, so the oracle needs its comparison as sets for that landing. A new pass such as G4's is where the fault would come back.

### G9. One class of 10,798 lines, driven by mutable fields

**What is wrong.** `CodeGen` holds the emission of expressions, class layout, run-time type classes, numerals, tasks and type assumptions. Context passes between its methods through fields that a caller sets and a later visit clears: `paramCount` (`:2494`), `fnRefIsApply` (`:287`), `callArgsForAssumption` (`:8479`), `varargsDispatchDomain` (`:9219`), `receivedFnRef` (`:5287`), `emittingNumeralSite` (`:9614`). The method writer `mv` is set again at 29 places and the class writer `cw` at 22. The comments agree: "Is this a mistake?" (`:234`), "Yuck, ought to allocate a new codegen here" (`:6279`). A nested scope copies about thirty fields by hand in a constructor.

**What it has cost.** A batch's runs forbid two rungs to edit one declaration, and most code-generator rungs edit this file. K1 had to hold `CodeGen.java`, `NamingCzar.java` and `OverloadSet.java` alone for a whole run (`CLIMB-BATCH-42.md`, "Why runs"). Some defects came from the leaking state itself: a local that stayed bound after its block (`42c9f707d2`), a type analyzer without the scope's parameters (R-822).

**The design.** Not a reorganisation for its own sake. G1, G2 and G4 take their parts out as they land. Three more parts can move as they are, each into a class that receives its class writer, analyzer and api: the run-time type classes (`:7350-8153`, 800 lines), the numerals' places (`:9542-9971`, 430 lines), and the tasks and forks (`:2572-2831`, `:6775-6950`). The fields above go with G1 and G2, which make them arguments.

**Size and risk.** 1 rung for the three moves, proved by the oracle. Low risk. It should follow G6, or the distance stage's patch breaks on it.

### G10. Debugging work done with debugging off

**What is wrong.** For each instruction written, constant loads apart, `CodeGenMethodVisitor` builds a text of the Java call stack and passes it to a debug function that throws it away (`CodeGenMethodVisitor.java:113-190`, `getStackTrace()` as an argument, evaluated before the level is tested). It also keeps a printed copy of every method. `ParallelismAnalyzer` prints its whole table into strings at each question (`printComputeIntensive`). Both are the team's code.

**What it costs.** A small Java model of the same function took 41 µs at a stack of 40 frames, 118 µs at 80 and 361 µs at 160. At the jar's 94,336 instructions that is about 4 to 11 s of a compile of `FortressLibrary`, at 40 to 80 frames. Its code generation took between 35 and 65 s in the one run on record (`perf-probes/codegen-distance/REPORT.md`, section 5). This is an estimate: I profiled no compile. (One run each, 3,000 calls after 3,000; `nproc` 4, Intel Xeon 2.10 GHz, family 6, model 207, 2100 MHz; booted 2026-12-22 06:20:50; load 3.4; JDK 25, one thread.)

**The design.** Test the level before building the message, and keep the printed copy only where the level asks for it. With it, the dead code of section 5.

**Size and risk.** 0.25 rung, no risk to the output: the oracle proves it.

## 3. The consolidations that landed, where one left its job half done

- **K1, tuple spreading.** The spreading is one function, `Flatten`. The decision before it, whether *this declaration's* parameter takes the tuple whole, is not. `paramTypeAtInstance` answers it by wrapping the tuple in a second tuple of one element, which `jvmSignatureFor` then reads as "boxed" (`CodeGen.java:1004-1020`), and two calls answer it by a search (`:8945`, `:8969`). F-561 already lists the dispatch's element arm and `forOpExpr`, which keep their own tests. G1's record holds the answer once for each declaration.
- **K1, the splice.** `jvmSignatureFor` still takes a number, −1, 0 or 1, for where `self` goes, and its callers then remove the n-th parameter from the string again (11 lines call `removeNthSigParameter`). That is a flag in place of a role. G1 again.
- **K4, the cells.** The access is one emitter. Which *handle* a closure or task captures, the cell or the value, is still asked by three type tests at three places (`:6769`, `:6906`, `:6972`), which C7a and C7b would extend. One method on `VarCodeGen` answers it, a quarter of a rung at most, with K3's successor or G2.
- **K2, the overload tag.** Done. Its four sites that name a method by construction become part of G1's record.

## 4. What is sound, and should be left alone

- **The overload set's core**: one relation of specificity, taken from the checker's own oracle, one total order of arms, and the subsets with their principal members (`OverloadSet.java:406-643`). C3 can build on it.
- **What the consolidations made**: `Flatten` with its roles, `OverloadNames` with `ownName`, `VarCodeGen.emitCellAccess`.
- **The frame registry** (`ManglingClassWriter`): it answers from class headers and loads nothing. G3 reuses it.
- **`VarCodeGen`**: one class for each way of holding a variable, with push and assign. It is the right seam for locals in JVM slots, once a variable knows its width.
- **The fork group and the abrupt exits**: `genParallelExprs`' protocol, `joinForkedArms`, `forLabel`, `forTry`, `forAtomicBlock`. They are intricate, documented against the specification, and tested. G2 touches only how arguments reach them.
- **The class scheme**: an interface and a class of default methods for each trait, one template for each generic. The unboxing design rests on it, and nothing here asks to change it.
- **The native wrapper generator** (`nativeInterface/`, apart from its table, which C1 and K5 take).

## 5. Dead code, with the searches

The searches: a count of each name in the Java and Scala under `ProjectFortress/src` and `src-one` with comments removed, the generated syntax tree left out; then a word search of `bin/`, `Library/`, all of `ProjectFortress/` but its build output and test caches, and the tools, for the names below.

**Can go now** (with G10):
- `compiler/nativeInterface/FortressForeignAdapter.java`, 84 lines: outside its own file, its name occurs only in a comment (`FortressTransformer.java:70`).
- `compiler/codegen/SParallelismAnalyzer.scala`, 67 lines: no other file names it. The Java analyzer does its work.
- `compiler/codegen/Common.java`, 68 lines: no other file names the class (the checker's `Common` is a Scala trait of another package).
- In `CodeGen.java`, 147 lines of methods whose names occur once in all sources, at their definitions: `cgWithNestedScope`, `normalizeParamsToList`, `printExprAndClassInfo`, `generateWrapperMethodCode`, `isBoring`, `makeBoring`, `getTaskFreeVars`, `oprTaggedGenericStemNameKP`, `exprOptType`, `implMethodName`, `topSortDeclsByDependencies`, `setCw` and `putExtendeeField`; and the field `sampleLookupTable`. `VarCodeGen.BaseTaskVar` goes with `getTaskFreeVars`, its only user.
- Behind a constant that is false: `emitErasedClassFor` with `EMIT_ERASED_GENERICS`. After an unconditional throw: the body of `forSubscriptExpr` (`:7118`). Built and never read: `exportedToUnambiguous`, whose own comment says so.
- `OverloadSet.generateLeafCall`, `notGeneric` and `tweakedSubtypeTest`; `oMangle`, which returns its argument; 23 names of `NamingCzar` with one occurrence each, among them `optimizedcache`, `primordialTask` and `jvmSignatureForNObjects`.
- 724 lines of `CodeGen.java` start with `//`. Most of the long blocks are old code.

**The team's traces of unboxing**, which I do not call dead on my own word:
- `compiler/optimization/Unbox.java` (250 lines) has no caller. Rung C1 puts the table in its role (P-191, P-192), so it is replaced there, not deleted before.
- `compiler/asmbytecodeoptimizer/` (42 files, 4,452 lines) is reached from `bin/BytecodeOptimize`, two more scripts that call it, three that run its output, and one test that `fortress.unittests.noopt=true` turns off. It fails on today's classes (F-502), and the loader's design says "The team's optimizer is no base" (`representation-design/02-loader-pass.md:280`). So by the record it has no future use. It has one live tie: every instruction that the generator writes looks up its name in the package's `Opcodes.opcNames` (`CodeGenMethodVisitor.java:123`), for G10's discarded message. Deleting it is a question for the curator (section 7), since P-191 names it as a trace of the team's direction.

## 6. The order that I propose

1. **G3 and G6**, together 1.5 rungs, after run 4 lands. One guards every later change and the other frees the text that every later change must edit. G10 rides with them.
2. **G2 and G1**, 4.5 rungs. Both edit `CodeGen.java` widely, so they need two runs. G2's steps 1 and 2 share little with G1's steps 1 and 2.
3. **G4**, 1.5 to 2 rungs, on G1's record. **G8** goes before it. **G9**'s moves fill the same runs.
4. **C1** as planned, with **G7**. C1 depends on none of these, so it can also go first.
5. Then **C2a** and the rest of the table, with **G5** at C3.

What must come before C2a is G3, G1 and G2: 5.5 rungs. With G4 it is about 7.5. My reason to pay for G4 there is that C2a, C2b, C4, C5 and L3a each add entries to classes, and each would otherwise add them in every pass.

## 7. The standing items

**Defects read in the code; no run shows them.**
- R-1576's cause, as G7 gives it (`NumeralCoercionFold.java:91-125`).
- An overloaded function's name as an operator's operand is not told its receiving arrow type (`CodeGen.java:7068-7091` has no `receiveAt`, where `evalArg` has one).
- `CodeGen`'s copy constructor does not share `coverAnswers`, so each nested scope starts that memo again. It costs time only.

**Sentences of the specification made false.** None: no source changed.

**Decisions.**
1. N1 is reported again, as G4, though the brief leaves out what the earlier review named, because its evidence and its place changed.
2. Each row is counted under one root. R-1170 and R-1171 fit G1 and G4 and are under G4, and the tuple rows that G1 cites are not in its count. The alternative, counting a row twice, would raise G1.
3. I ran small Java programs, two to four seconds each at the lowest priority: counts over one existing jar, and one model of `getStackTrace`. I ran no compile, so G10's share of a compile is an estimate.

**For FACTS** (hand-overs; none is in the record).
1. **Of the methods with code in the one library's `FortressLibrary` jar, initializers left out, 4,331 of 8,379 only load their parameters, make one call and return.** Compiled path. Limits: one jar, climb batch 42c's gate, 2026-12-20; casts allowed. The wrong choice without it: an unboxed twin of a forwarder thought rare. Evidence: the appendix's program, one run. Detail: G4.
2. **The dispatch methods of that jar with a generic arm have a median of 218 bytes and a largest of 2,872, 34 of 115 over HotSpot's 325-byte limit for inlining a hot method; 8 of 135 without one are over.** Limits: as 1; the second group counts any method with two type tests. The wrong choice: a new test in a dispatch method taken as free. Detail: G5.
3. **The code generator builds a Java stack trace as text for each instruction that it writes, constant loads apart, with debugging off.** `CodeGenMethodVisitor`'s `visit…Insn` methods. Read in the code and its bytecode; its cost in a compile is not measured. The wrong choice: a slow compile sought elsewhere. Detail: G10.
4. **A numeral at a built-in type is folded only where `analyzed_cache` holds an entry of the library's component no older than its source.** Read; it explains R-1576's four observations; no run checks it. The wrong choice: two timings or two jars compared from caches in different states. Detail: G7.

**Commands.** The appendix's program. The history of a file by method: `git -c core.attributesFile=F log -p -U0`, with `*.java diff=java` in F, puts the enclosing method in each hunk's header.

**Rules for the skills.** None.

**Questions for the curator** (decisions not taken).
1. **Whether G1, G2 and G3 become rungs before C2a, and N1 leaves the clean-up pile for the representation's path as G4.** It puts about 7.5 rungs before C2a. The alternatives: only G3 (1 rung), with C2a extending today's code; or G1 to G3 without G4 (5.5). Recommended: all four, by P-204. Keeping the table as it is keeps the current behaviour.
2. **Whether the team's bytecode optimizer is deleted**, with its six scripts and its test. Git and F-502 keep it. The alternative is to leave it until C1 lands and delete it with `Unbox.java`. Recommended: with C1, so that the traces go when what they pointed to exists.
3. **Whether G3's stage turns the gate red.** Recommended: report-only for the run that builds it, then red on a new finding.

**What I did not do.** I read about nine tenths of `CodeGen.java`, the main parts of `OverloadSet.java`, `NamingCzar.java`, `VarCodeGen.java`, `NumeralCoercionFold.java` and `ManglingClassWriter.java`, and the two adapters of `nativeInterface/`. The optimizer I know only through the record. No finding rests on a compile that I ran.

## Appendix: the program that counted the jar

Run as `java JarShape.java <jar>` on JDK 25. Its output:

```
classes 1585, instructions 94336, methods with code 10670, of them initializers 2291, forwarders 4331
with a generic arm: 115, median 218 bytes, largest 2872, over 325: 34
without a generic arm: 135, median 61 bytes, largest 786, over 325: 8
```

```java
import java.util.*; import java.util.jar.JarFile; import java.lang.classfile.*; import java.lang.classfile.instruction.*;
public class JarShape { public static void main(String[] a) throws Exception {
  int cls=0, code=0, inits=0, fwd=0; long insns=0; List<Integer> gen=new ArrayList<>(), plain=new ArrayList<>();
  try (JarFile j=new JarFile(a[0])) { for (var e : Collections.list(j.entries())) { if (!e.getName().endsWith(".class")) continue; cls++;
    for (MethodModel m : ClassFile.of().parse(j.getInputStream(e).readAllBytes()).methods()) {
      var co=m.findAttribute(Attributes.code()); if (co.isEmpty()) continue; code++;
      int inv=0, other=0, tests=0; boolean stamps=false;
      for (CodeElement x : co.get()) if (x instanceof Instruction i) { insns++;
        if (i instanceof InvokeInstruction v) { inv++; stamps |= v.name().equalsString("loadClosureClass"); }
        else if (!(i instanceof LoadInstruction || i instanceof ReturnInstruction || i.opcode()==Opcode.CHECKCAST)) other++;
        if (i.opcode()==Opcode.INSTANCEOF) tests++; }
      if (m.methodName().stringValue().startsWith("<")) { inits++; continue; }
      if (inv==1 && other==0) fwd++;
      if (stamps) gen.add(co.get().codeLength()); else if (tests>1) plain.add(co.get().codeLength()); } } }
  System.out.println("classes "+cls+", instructions "+insns+", methods with code "+code+", of them initializers "+inits+", forwarders "+fwd);
  for (var l : List.of(gen, plain)) { Collections.sort(l); System.out.println((l==gen?"with":"without")+" a generic arm: "+l.size()+", median "+l.get(l.size()/2)+" bytes, largest "+l.get(l.size()-1)+", over 325: "+l.stream().filter(x->x>325).count()); }
} }
```
