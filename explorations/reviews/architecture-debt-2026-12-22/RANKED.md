<!-- The one ranked list of the compiled path's technical debt, made from four reviews (checker.md, codegen.md, runtime.md and phases.md in evidence/), from which the curator decides what the next batch holds: 22 items by worth, each with its cost, size and place in the order; one proposal of a fixed batch of 18 rungs in three runs; the three questions left for him; then each item's evidence as checked in the code, its design, what the reviews disagreed on and which held, the order beside the plan, and the dead code as one item. Its first section says what has landed, been decided or been probed since, and which items climb batch 44 takes. Written on 2026-12-22 by an Opus worker at the coordinator's brief, on the code of `e95e207f4e` (run 3 of climb batch 42); brought up to date on 2026-12-23. Read only: nothing was built, and the one program run is a count over an existing jar. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. -->

# The compiled path's technical debt, ranked

## Where the list stands, 2026-12-23

**Decided by the curator**

- **The order.** The next batch, climb batch 44, holds the finished pieces and about ten repairs with a known cause ("Yes.", 19:05 UTC on 12-23). This clean-up comes after it, as a batch of its own, and before the unboxing work (P-33). So question 1 of section 3 is answered: neither the 18 rungs nor the core of 13 comes next.
- **The team's code is not deleted for want of a caller** (P-210). Item 22, rung 3 and section 9 are read so: a piece goes only where its idea lives on in what replaced it, and the list then says where. What the revival wrote and nobody calls may go. The first try, 19 files that climb batch 43 deleted, was undone by the curator's order (`54323c51ee`); what each of 17 of them was for is in `../unused-files-harvest-2026-12-23.md`.
- **Clean builds stand in for nothing** (P-211), which holds for the cache repairs of items 5 and 21b.

**Landed since**

- Item 2, its first step, by climb batch 43 (`5e3fcaed6d`): the ten slow lines. The first array of a new length takes about 60 ms, not 112 (F-624). Its other two steps, the first error of a failed class and the array factories, are in climb batch 44.
- Item 3, one of its rows: a compiled call reaches a functional method and a generic declaration of another component, decided by one function (`75f4ac8e29`; R-1307, R-1635). The choice is still not written on the tree.
- The checker's slowdown: four patches of `../../perf-probes/checker-library-growth/REPORT.md` (`b82bca83f0`), which this list left open.

**In climb batch 44, by its plan**

- Item 1, the tool that reads the class files, in run 1.
- Item 5 with 21b, by the disk caches: a component publishes its facts, and each entry says what it was made from. The probe that rung 10 asked for is done (`../../perf-probes/component-summary/REPORT.md`): the facts are taken from the tree that the code generator is handed, after the check and the desugaring. This settles "When is the summary made?" in section 6.
- The first step of item 14: the choice of a declaration becomes a module of its own, with the checker's speed (`../../perf-probes/rational-compile/REPORT.md`); the seven patches stand and are tested.
- R-1602, R-1603 and R-1067, which the list gives to rungs 8, 17 and 5, as repairs of their own in run 2, and R-1495.

**Still open**

- Two probes before the clean-up is planned: rung 15 (the form that an expression leaves) and rung 18 (the compact names).
- Questions 2 and 3 of section 3, for the curator before the rungs that need them: may a native operation keep its own form in the tree, and is an array's length part of its class when only the running program knows it (P-85).
- Everything else below stands as it was found on 12-22. Climb batches 42d and 43 have moved the line numbers.

## 0. The words used

- **The compiled path** turns a Fortress program into JVM class files. It has three parts: the **checker**, which checks the types; the **code generator**, which writes the class files; and the **run time**, which runs them.
- **Stamping.** A generic declaration, such as `Box[\T\]`, is compiled once, as a template. When a program first uses `Box[\RR64\]`, the run time's **class loader** copies the template, puts `RR64` in for `T`, and defines the result as a class.
- **The unboxing work** is the optimization work that comes next. Today each number is an object on the heap, a **box**. The unboxing work makes it a plain JVM `double` or `int`. PLAN calls it the representation program. Its rungs are in `representation-design/00-rungs.md`.
- **A rung** is one piece of work that one worker makes and lands. **A run** is a set of rungs that are made at the same time. A rung that builds on another rung must be in a later run.
- **R-1067** and the like are rows of the gap ledger, each a known defect. **P-207** and the like are his decisions, in POSITIONS. **F-502** and the like are facts, in FACTS.
- **The byte oracle** compiles a fixed set of programs before and after a change, and compares every class file. It proves that a refactoring changed nothing.
- **Measured** means that a run showed it. **Read** means that the code shows it. **Judged** means that it is an opinion. All sizes are judged.

"Found by" names the review and its own heading, so that you can find the longer text: "checker 1", "code generator G1", "run time T1", "phases 1".

## 1. The ranked list

The four reviews say one thing from four sides. **A part of the compiler decides something, does not write it down, and later parts work it out again, each in its own way.** Items 3 to 8 are the six facts that this happens to and that the unboxing work asks for. After them, each fact has one home. That home is the lever for the optimization work.

**Items 1 to 12 are what the optimization work stands on: about 20 rungs.** Items 13 to 21 make the compiler more correct and easier to change, but the optimization work can start without them. Within each part, the order is by worth.

| | what is wrong | what it costs | rungs | found by |
|---|---|---|---|---|
| **1** | **Nothing checks that the class files fit together.** A call to a method that does not exist is found only when a program runs into it. | 59 of the code generator's 230 rows are such mistakes by their present text, 30 of them open. A trial check over 3,424 classes took 1.6 s and found a new defect, R-1603 (measured). | 1 | code generator G3, run time T3 |
| **2** | **Making a class at run time is far too slow.** Ten lines take two thirds of the time. | The first array of each new length costs 112 ms and 83 classes; 48 ms with the ten lines changed (measured). Every test and gate pays. | 0.75 | run time T1, T9 |
| **3** | **The checker chooses the declaration that a call runs, and does not write it down.** The code generator searches for it again, in about a dozen functions, often by comparing texts. | 35 rows, 24 open. 513 lines of searches (read). | 3 | checker 1, code generator G1, run time T2, phases (in passing) |
| **4** | **The code for an expression does not say what it leaves on the JVM's stack.** Every caller assumes one object. | 21 rows, 10 open. The prototype of unboxing needed a second emitter beside the first (read). | 2 | code generator G2 |
| **5** | **A compiled component publishes nothing but its interface.** So the code generator reads other components' syntax trees out of the cache folder, and does without them when they are not there. | One source gives two sets of class files (measured, R-1576). Two timings can differ for this reason alone. | 2 | phases 1, code generator G7 |
| **6** | **Seven passes decide which methods a class holds**, and eight functions of the checker decide which methods a type provides. | 27 rows, 5 open, and R-1603. Half of the library's methods only pass a call on (measured), and each of those that takes or gives a number would get an unboxed twin. | 2, then 2 more | code generator G4, checker 4 |
| **7** | **A native operation, such as adding two doubles, loses its form.** The parser rewrites it, and later parts take the rewritten text apart again. | Four open rows, and R-1299. It keeps the unsigned numbers and the characters boxed until late in the plan. | 2 | phases 2 |
| **8** | **The checked tree has no stated contract**, and nothing checks it. | Seven open rows, five of them crashes at run time that a check would report at the line. | 2 | phases 3, checker 1 (steps 1 and 2), checker 2 (step 4) |
| **9** | **The run time needs the compiler**, and stamping cannot be tested alone. | A hello program loads 1,024 classes of the syntax tree (measured). | 1.5, then 1.5 later | run time T4, T5 |
| **10** | **The class loader treats a type as a piece of text**, and tells its kind by a prefix. | Six closed rows and five open ones. | 2, both in the planned name encoding | run time T2 |
| **11** | **The compiler cannot be asked for all its errors, or for one stage.** So the gate keeps patched copies of its source. | Two copies, repaired by hand at least twice. They pin the text that every refactoring here must change. | 1.5 | code generator G6, checker 9, phases 5 (step 1) |
| **12** | **The planned table of representations misses three things.** | A twelfth list of number types in the checker; four new types; a leak between compiles. | 0.5, in the table's own rung | checker 8, phases 5 |
| | *The optimization work can start without the items below.* | | | |
| 13 | A computed constant, such as -1/2, has no form of its own, and each place that takes a number converts it by its own chain. | 29 rows, 8 open. | 3 | phases 4, checker 6 |
| 14 | The checker checks the same expression two or three times, and its choice of a declaration is one function of 409 lines. | Wrong answers, such as R-1480; the time is not counted yet. | 3 | checker 2, 3 |
| 15 | A declaration's signature is put together by twelve functions. | Name capture found and fixed five times. | 2 | checker 5 |
| 16 | Each dispatch method carries its own copy of type inference, and each generic method call looks its instance up. | 16 rows, 7 open. 34 of 115 dispatch methods are too long for the JVM to inline (measured). | 3, after the unboxed dispatch | code generator G5, run time T7 |
| 17 | The current task is a field that generated code sets. | Five defects, each fixed in its own way. | 1 | run time T6 |
| 18 | What an import brings into scope is decided in seven places. | R-813, R-814, and five rows of the interpreter. | 1.5 | phases 7 |
| 19 | A compile's settings and registries are global to the JVM. | Seven leaks between compiles, two open. | 1, half after the switch to one library | phases 5 (the rest) |
| 20 | An object expression has no name, so its checks are written twice, and it does not compile. | R-375, R-1303, R-1312. | 1.5 | checker 10 |
| 21 | Six small ones: section 4 lists them. | | 3.25 | all four |
| **22** | **Dead code: about 4,800 lines**, and work done for debugging with debugging off. It comes first in time, since it costs little and the other rungs move these files. | Workers read it, search it and have had to edit it. | 1 | all four |

The four reviews' own sizes add up to about 48 rungs. Joined, and with the second halves counted, they are about 44.

## 2. One proposal: a fixed batch of 18 rungs in three runs

This is a proposal. Nothing is planned or launched from it. It cleans up items 1 to 11 and the dead code, about 21 rungs by size. The rungs are fixed when it is planned, and no run adds one (P-207). It starts from the tree that run 4 leaves.

After it, the optimization work can start with its first rung, the table of representations.

**Run 1: what guards the rest, and what clears the ground (5.75)**

| | rung | why it is in | size | item |
|---|---|---|---|---|
| 1 | A tool reads the class files that the gate leaves, and reports each call, field or method that does not fit. It covers the stamped classes too. | It guards each rung after it. It costs no compile. | 1 | 1 |
| 2 | The class loader's ten slow lines; the array factories stop trying a class for each number type at each new length; a class that failed to load keeps its first error. | Everything after it runs faster. | 0.75 | 2 |
| 3 | The dead code deleted, and the debugging text no longer built. | The next rungs move these files. | 1 | 22 |
| 4 | The code generator goes on after a declaration that it cannot compile, and reports them all. | The gate's patched copy of `CodeGen.java` goes, so that its text can change. | 0.5 | 11 |
| 5 | A check of the checked tree, which at first only counts what is wrong; and the two types that the checker leaves wrong today, written right. | The unboxing rules read a type at every expression. | 1 | 8 |
| 6 | The checker writes on each method call and field read which declaration it chose. | Rung 8 reads it. | 0.5 | 3 |
| 7 | One function says which class, method name and signature a declaration has. The code that writes methods asks it first. | It is where an unboxed method will be added, once. | 1 | 3 |

**Run 2: the facts written down (9)**

| | rung | why it is in | size | item |
|---|---|---|---|---|
| 8 | Each kind of call asks that function about the recorded declaration, and its search is deleted. With it, a method of a built-in number called in a generic body (R-1602). | A call can then ask whether its target takes a bare `double`. | 1.5 | 3 |
| 9 | One function evaluates arguments, in place of four. One small class says in which slot each parameter lies, in place of about twelve hand-written loads. | A `double` takes two slots, so each of these places would break. | 1 | 4 |
| 10 | A component publishes a summary: at first, how its number types take a numeral. The compile records which summaries it read. | It ends R-1576, and the layouts and the native operations need the same road. | 2 | 5 |
| 11 | A native operation has its own node in the tree, and the checker has one rule for it. | Four rows close. Rung 16 needs it. | 1 | 7 |
| 12 | The run time stands without the compiler. Stamping becomes a function that a unit test can call. | The table of representations must be readable by the run time. | 1.5 | 9 |
| 13 | The checker's stages as a list, and a command's settings from one function. The gate's two tools ask for them. | The patched copy of `StaticChecker` goes. | 1 | 11 |
| 14 | The tree check refuses, once what rung 5 counted is mended. The rewrite of `case` writes its own types. | From here a wrong type stops the compile, not the program. | 1 | 8 |

**Run 3: the four places where the unboxing rules will be written (6)**

| | rung | why it is in | size | item |
|---|---|---|---|---|
| 15 | Compiling an expression takes the form that its user wants and returns the form that it left. One function converts between forms. | It is the one place that will box and unbox. | 1 | 4 |
| 16 | The code generator writes a native operation's call itself. The generated wrappers and 14 helper methods go. | It is the native template of P-191, still with boxes. It holds the planned rung K5. | 1 | 7 |
| 17 | One plan for each class says which method stands at each name and signature. It is first computed beside today's seven passes and compared. Then it replaces them. | An unboxed twin is then added in one writer. It holds the planned piece N1, and should close R-1603. | 2, soft | 6 |
| 18 | One encoder and one decoder for the compiled names, then the compact names; a static argument read once into a value with a kind. | It is the planned rung NC (P-194). The table's rung shares its files and comes after it. | 2 | 10 |

**Rows that the batch should close, by reading:** R-1067 (rung 5), R-1602 (8), R-1576 (10), R-849, R-865, R-882 and R-884 (11), R-1480 (14), R-1603 (17). Others are likely in rungs 1, 8, 9 and 14.

**Three rungs need a short probe before the batch is planned**, since P-205 asks for a design with its data decided. The batch record guesses about 0.5M tokens for such a probe.
- **Rung 10**: from which tree the summary is made (section 5, item 5, says why that is open).
- **Rung 15**: the new form of the visitor, tried on `if`, `typecase` and a call.
- **Rung 18**: the code table and its back-references. PLAN already asks for this one.

**The cost, as an estimate.** Batch 42's third run took 13.8M tokens for eleven rungs, and each landing with its review about 6.5M (`coordinator/CLIMB-BATCH-42.md`, "Cost and time"). At those rates the three runs come to about 45M to 50M.

**If he wants less.** The core is rungs 1 to 10, 12, 15 and 17: 13 rungs, about 15 by size. Without rungs 11 and 16, the plan keeps its rung K5 and its late rung for unsigned numbers. Without rung 18, the table's rung either waits for the names or shares their files. Rungs 13 and 14 can go in any later run.

**What was left out, and why.**
- **Items 13 to 15, the checker's own debts.** They are the largest part left, 8 rungs. They make verdicts right and fixes shorter, but no unboxing rule waits for them. They are the natural next clean-up after this one, or can ride beside the unboxing batches.
- **The second half of item 6**, one table of a type's members for the checker's own readers. The class plan needs only the half that the code generator asks for.
- **Item 16**, since the unboxed dispatch (rung C3) changes the same methods first.
- **The defects on PLAN's list**, such as the dispatch of varargs or a method named as a value. They are language work. Several get simpler once a call knows its declaration.
- **R-1495**, a program's type named `Character` that crashes. It stays due before the table of representations, but it edits the same file as rung 18, so it goes in the first run after this batch.
- **The checker's slowdown.** Its probe is still running. If it proposes a rung, that rung should take the place of 13 or 14.

## 3. The questions that are left for him

1. **Which batch comes next.** Default: the 18 rungs above, planned as a fixed list once run 4 has landed and the three probes are back. The other choice is the core of 13.
2. **May a native operation keep its own form in the tree?** P-58 says that the parser rewrites each binding into an import of Java and a call. Rung 11 moves that step from the parser to just before the checker, and gives the binding a node in place of the import. What P-58 decided stays: the library's text, the named helper, and the check against the helper's Java types. Default: yes. Evidence: R-849, R-865, R-882 and R-884, four places that the parser's rewrite does not reach.
3. **Is an array's length part of its class when only the running program knows it?** P-85 left this open. Today each new length makes 83 classes, kept until the program ends. Default: keep it, with rung 2's repair, which should bring a new length to about 20 to 25 ms (judged from two measurements). Then a probe, before the unboxed arrays, of the other way, where such a length is a value that the array carries. **This batch does not wait for the answer.**

Section 7 settles the reviews' other questions from the record.

## 4. The small ones of item 21

| | what | size | found by |
|---|---|---|---|
| a | The 660 hand-written helpers of the number operations have no test against a reference. One JUnit class checks each integer helper against `BigInteger` at the edges. | 0.5 | run time T8 |
| b | A cache entry does not say which phase wrote it, so `typecheck` and then `compile` writes no jar and reports success (R-757, R-1468). An entry gets a header. | 0.5 | phases 6 |
| c | Declarations have no order of their own, so each place that writes from a set of them must sort. Seven orders are written today. | 0.5 | code generator G8 |
| d | A rule of the subtype memos is kept by hand at 15 places. The environment counts its own reads. | 0.25 | checker 7 (step 1) |
| e | A declaration's header is rebuilt with all its fields by hand, at more than a hundred places. One of them drops every contract of a trait or an object (R-781). The tree's generator writes a method for each field. | 0.5 | phases 8 |
| f | `CodeGen.java` has 10,798 lines. Three parts can move out as they are. | 1 | code generator G9 |

Not counted: a type class of the checker's own, 3 rungs at high risk (checker 7, steps 2 and 3). It should wait for the probe of the checker's slowdown.

## 5. The detail of items 1 to 12

"Checked" says what I opened myself. Line numbers are those of `e95e207f4e`. Run 4 changes `CodeGen.java`, `OverloadSet.java` and the checker, so they will shift.

### 1. Nothing checks that the class files fit together

**Checked.**
- The one check that exists is off (`default_repository/configuration:54`). It only prints, and it looks at one class at a time (`CodeGenClassWriter.java:164`, `InstantiatingClassloader.java:489`). No tool of the gate turns it on.
- The review counts 104 rows of such mistakes, "by the claims". By their present claims I count 59, with 30 open. With the earlier texts of closed rows I count 108, with 37 open. So the finding holds, and the count depends on which text is searched.
- The trial's new defect is now R-1603, with its cause: one of the seven passes of item 6 skips it.

**The design.** A small Java program reads the jars that the suites leave. It checks that each call and field resolves, that each class that can be made has a body for each method of its interfaces, and that each method passes the JVM's verifier. It does the same for stamped classes, from the 60 lines that the run-time review tried. It starts by reporting only.

**What gets easier.** Each unboxed method has a boxed twin, written by one part and called by another. The unboxing design names a forgotten twin as a risk that shows "at the first call" (`representation-design/01-table-and-codegen.md`, section 10, risk 11). The byte oracle cannot help there, since those rungs change the classes.

**After rung 12** the tool can also stamp the library's generics at a number, a pair and a program's own type, and check those.

### 2. Making a class at run time is far too slow

**Checked.** `Naming.java:984-992` holds nine `replaceAll` calls, each of which compiles a regular expression, for every name in every instruction. `InstantiatingClassloader.java:110` and `:261` search a list from its start at each load. `array1` tests eight types, each of which holds the array's length (`Library/FortressLibrary.fss:3005-3016`). The timings are the review's: one session on a loaded machine, each a single run.

**The design.** Plain text replacement and a set. `array1` asks for the number type alone, with no length in the question. A name enters the loader's history after its class is defined, not before (`:283`). The map that keeps every raised exception for ever goes: nothing reads it (`FException.java:18`, `:26`).

**What gets easier.** The unboxing pass runs once for each stamped class, so fewer and cheaper classes make it cheaper.

### 3. The checker's choice of a declaration is not written down

**Checked.**
- The checker drops it at both kinds of call. A plain call's candidate is made with no declaration, under the team's comment "None is wrong" (`Functionals.scala:2251`, `:2256`). A method call takes the declaration, makes a type from it, and drops it (`:2371-2395`).
- A plain call already carries the unique names of the declarations that it may reach (`Overloading`, `Fortress.ast:1751`), but not which one was chosen. A method call and a field read carry no name at all (`:981`, `:802`). So the recording is small, half a rung.
- The code generator's searches are as the review lists them. I opened nine. One is marked `BEGIN AMAZING HACK` by its authors (`CodeGen.java:5575`), and one compares the printed names of all methods (`:3939`).
- The 35 rows are in the ledger with the status that the review gives.

**The design.** One function answers, for a declaration at given static arguments: its class, its JVM name, its signature, how it is called, and the form of each parameter. The code that writes the method and the code that calls it both ask that function. The call gets the declaration from the tree.

**What gets easier.** Take a call on an `RR64`. If the method was declared `f(x: RR64)`, it can take a bare `double`. If it was declared `f(x: T)` in a generic trait, it takes a box. The call's type is the same in both cases, so only the declaration tells. An unboxed method is then one more answer of the same function. Tuples ask this question already, and have a search of their own for it (`:8969`).

**Beside the plan.** It replaces the clean-up piece N4, a call's opcode chosen once. It comes after run 4's rung C6, which makes one part of it.

### 4. The code for an expression does not say what it leaves on the stack

**Checked.** The code says so itself: "For now we always have 1 pointer on stack" (`CodeGen.java:2564`), and `sizeOnStack = 1` under a TODO (`VarCodeGen.java:57`). Each local takes one slot (`CodeGenMethodVisitor.java:205`). The four functions that evaluate arguments differ: `evalArg` tells an overloaded function's name which type receives it, and `evaluateSubExprsAppropriately` does not (`:7068-7091`).

**The design.** Compiling an expression takes a place, which says what form is wanted, and returns the form that it left. One function converts between the two. First, one function evaluates argument lists, and one class says where each parameter lies.

**What gets easier.** The unboxing design's first rule is "slots only where the producer gives them and the consumer takes them". Today neither can say so. Until the unboxing work adds a second form, there is only one, so the byte oracle proves each step.

**Beside the plan.** No rung of the plan holds this. The first unboxing rung, C2a, would have had to build it inside itself.

### 5. A component publishes nothing but its interface

**Checked.** To make the numeral `5` a constant, the code generator evaluates the body of the number type's conversion. It takes that body from a cache file by its path, and answers `null` without a word when the file is missing or older than its source (`NumeralCoercionFold.java:109-125`). The review's two compiles of one source, with and without two files, gave different classes (measured). That is the cause that R-1576 says was not looked for.

**The design.** Beside its interface, each component publishes a small summary, and only the repository hands it out. The summary holds what other components' code may rest on: how its types take a numeral, which helper each native operation calls, and the fields of each value type. The compile records which summaries it read, so a change compiles the user again. A missing summary is made, or is an error.

**What the review did not see, for the probe to settle.**
- It wants the summary made before the check, since the two library components need each other's. Today's evaluation reads types that the checker wrote (`:233-243`, `:297-303`), so it cannot run on that tree as it is.
- The specification has components refer only to interfaces, so that an implementation can be swapped at will (`Specification/basic/components/overview.tex:26-33`). So a summary belongs to the component that was used, and a swap must compile the user again. Where no component is at hand, the call uses the boxed method, which every declaration keeps by the unboxing design.

**What gets easier.** The unboxing design has a caller read native operations "as the numeral fold does", from the same cache files (section 5 there). It would then come and go with the order of compiles. It also needs a value type's fields, and an interface may leave fields out. **The design documents do not name this second problem.**

### 6. Seven passes decide which methods a class holds

**Checked.** The passes are there, `CodeGen.java:1148`, `:1426`, `:1474`, `:1561`, `:1689`, `:1875`, with the dispatch methods. The review's count of forwarders I ran again on a newer jar: 4,331 of 8,379 methods only pass a call on. R-1603 is a new case of the old pattern: one pass skips a method with a size parameter (`:1493`).

**The design.** One table for each class, from name and signature to what stands there: a body, a dispatch, a forward, or nothing yet. One function fills it from one list of inherited declarations, and one writer writes it. A gap is an error when the class is written.

On the checker's side, the list comes from one table of a type's members, with each member's standing: its own, inherited, or overridden by which. The code generator's three questions move to it in this batch (inside the 2 rungs). The checker's own readers follow later, 2 rungs more.

**What gets easier.** An unboxed twin is added in one writer. The architecture review of 14 December thought that there was one writer already, and the plan's row for C2a names two functions to change. There are seven writers. One of them forwards a call that never holds a number (`:1659`), so six would need the twin.

**Beside the plan.** It is N1, moved up from the clean-up pile, whose note says that no unboxing rung needs it. The step that computes the plan beside the old passes makes it safe, and has worth alone.

### 7. A native operation loses its form

**Checked.** The one library has 591 such bindings. The parser rewrites each (`Parser.java:329`, `BuiltinPrimitiveRewriter.java:98-146`), and later parts cut the mangled name up again (`NamingCzar.java:1928-1943`, `NumeralCoercionFold.java:424`). Fourteen helpers exist only to carry a type in their name. **Thirteen return their argument; the fourteenth checks that a character's code is in range** (`simpleChar.java:71`), so its check must move before it is deleted.

**The design.** The binding stays a node that holds the helper's class, method and Java types. The checker has one rule for it, and the code generator has one, which is the native template of P-191.

**What gets easier.** The template serves every type at once. In the plan, the unsigned numbers and the characters wait for the last arithmetic rung, C8, because of these helpers.

**Beside the plan.** It contains K5. C8 shrinks to tests. The rung of the array store, SA, planned two readings in the tables that this deletes; they become two lines of the checker's rule.

### 8. The checked tree has no stated contract

**Checked.** One assertion exists. It looks for leftover node kinds, once, right after the check (`StaticChecker.java:277`, `STypesUtil.scala:2674`). The phases that build new code after it are not checked. The rewrite of `case` calls the component's checker again, outside the function's scope, and its comment says "This may be a bad assumption" (`CaseExprDesugarer.java:80-101`); that is R-1480. A `typecase` gets a raw union as its type (`Misc.scala:729`), and the node of its clause has no place for the name's type (`Fortress.ast:1668`); that is R-1067.

**The design.** One class states what holds after the check: every expression has a type in normal form, every name and type variable is in scope, every reference names one declaration, and only certain kinds of node are left. It runs after the check, after the rewriting, and after the overload marking, in the suites and the gate. First it counts, then it refuses.

**What gets easier.** The unboxing rules choose a representation from an expression's type. A wrong type costs nothing while every value is one object. After that, it is a crash or a wrong value.

### 9. The run time needs the compiler

**Checked.** The class loader imports the code generator's naming table, two of its class writers and its signature parser (`InstantiatingClassloader.java:40-43`), and `MainWrapper` and `Naming` import two of them too. Which classes load twice is a list of names in a chain of tests (`:2975-2992`). A second loader in one JVM throws (`:121-125`), so no unit test reaches stamping.

**The design.** The class writers and the parser move to the run time, and a test holds that the run time imports nothing of the compiler. Stamping becomes a function from bytes and static arguments to bytes. The methods that write instructions keep their names in this rung, since rungs 8 and 9 edit their callers.

**Later:** one model of a function type in place of three writers that repeat it, before the unboxed function values (1). After the switch to one library, one rule in place of the list (0.5).

**What gets easier.** The table of representations needs a core that the run time can load alone (`01-table-and-codegen.md`, section 2.5). The link check can stamp what no program has stamped.

### 10. The loader treats a type as text

**Checked.** The loader decides what a class is by characters in its name (`InstantiatingClassloader.java:300-371`), and special spellings stand beside it (`MethodInstantiater.java:95`). The rows are as listed: six closed, five open.

**The design.** The planned rung NC first makes one encoder and one decoder of names. The decoder should give back a value, not a text: a type with its arguments, a tuple, a function type, `()`, a size or an operator. It answers each question by name: the class in a signature, the class that holds the methods, the object that describes the type. An unknown kind is an error that names the type.

**What gets easier.** The unboxing pass asks of each static argument whether it has a flat form. It would ask this value.

**Beside the plan.** It is NC, widened by one rung. The clean-up piece N3, one function for a method's name, belongs in it. The review's first step, R-1602, is apart from this and goes with item 3 (section 6).

### 11. The compiler cannot be asked for all its errors

**Checked.** The gate's count stage compiles its own copy of `StaticChecker.java`, 358 lines, which I compared: it adds prints and one `catch`. The distance stage replaces exact pieces of `CodeGen.java` (`tools/distance/shadow-patch.py:173-260`), and finds one setting by matching a pattern on the text of `Shell.java` (`DistanceMulti.java:80-95`). Commit `2d3e3c6d0d` repaired the copies in a gate, and `53ad3c3598` moved two anchors.

**The design.** The code generator catches a refusal for each declaration, records it with its place, and goes on; a compile with errors writes no jar. The checker's stages become a list with what each one needs. One function makes the settings of each command. The two tools ask for all three.

**What gets easier.** Rungs 7 to 9, 15 and 17 rewrite the text that the patch looks for. A programmer sees all refusals at once.

### 12. What the table of representations must also hold

This is no rung of its own. It widens the first rung of the unboxing work, C1.

- **The checker's list.** `NumeralConversion` names the number types as texts, with what each can do (`CoercionOracle.scala:550-690`). F-519 counts eleven places that hold such knowledge, and this is not among them. Run 4 moves only the ranges.
- **The four small integer types** came after the design. Its section 2.1 lists eight base types; `NamingCzar.java:654-676` now holds twelve that have a flat form.
- **A program's rows belong to one compile.** If the table is global, one program's `CC64` meets the next one's in the same JVM (phases 5). So the table has fixed rows for the library, and the compile holds the rest.

### Items 13 to 20, in one line each

| | the design | rests on |
|---|---|---|
| 13 | One tree node for an exact number, with its kind and its origin; then one function that puts an expression at a type. Six functions that recognise a folded constant go, and two marks kept in a numeral's text. | The node before the function: two links of its chain, the folded quotient and the folded negative, vanish with the node. Cheapest before C1, which rewrites the numeral emitters. |
| 14 | The choice becomes a module that takes types and gives back a value: the declaration, or a tie, or nothing. An expression is then checked once. | The module first. Run 4's rung C6 patches the one case that was measured. The probe of the slowdown can count the rest. |
| 15 | A `Signature` value with one operation, its form at given static arguments, which always renames apart. | The members' table of item 6 is easier after it. |
| 16 | A dispatch method hands a generic arm to one run-time function, written in Java and tested alone. A call site keeps the instance that it found. | C3, which plans the arms as data; PLAN's probe of dispatch for the second half. |
| 17 | One `final` method sets the current task, runs the generated body, and puts the old task back. | Nothing. Easier before the task rungs LT and C7b. |
| 18 | Name binding computes a unit's scope once, and the others read it. | Nothing. PLAN already lists R-813 and R-814 as a rung. |
| 19 | One object for each compile holds its registries. | Items 7 and 13 remove two of the registries. The library's names wait for the switch to one library. |
| 20 | The team's own plan: lift each object expression to a named object before the check. | Nothing. It is also how the compiled path would learn to compile one (R-375). |

## 6. Where the reviews disagree, and which holds

| question | what each says | what holds, checked in the code |
|---|---|---|
| **When must the chosen declaration be on the tree?** | Checker: before C3, the rung that chooses statically. Code generator: before C2a, the first unboxing rung. | **Before C2a.** C2a gives each declaration with a number an unboxed method, and a call may use it where its choice is one declaration. For a method call, only the declaration tells `RR64` from a type parameter at `RR64`. |
| **How large is it?** | Checker: 1 rung for the record and all searches. Code generator: 2.5. | **2.5**, with half a rung for the record. The searches are 513 lines, and the one function that answers them has to be built. |
| **Does a method call on a value of type `T` wait for that record?** | Run time: yes, and 1 rung. | **No, and about 0.5.** The code generator already finds the trait that has the method, in `typeVariableMethodOwner` (`CodeGen.java:9088`), but only for a method with static arguments of its own (`:8792`). Widening that test is the repair. This is read, not run. |
| **Where does a numeral's constant come from?** | Code generator: from the table of representations, by the type. Phases: from the component's published conversion, and it asks whether the table could serve. | **From the published conversion.** P-174 has every number type take a numeral through its conversion, "the library's too", and P-176 has the compiler fold it. A table row would state the library's rule a second time. |
| **When is the summary made?** | Phases: from the tree before the check. | **After the check, the desugaring and the rewriting of overloaded names**, from the tree that the code generator is handed: before the check, 42 of 450 bodies can be read (`../../perf-probes/component-summary/REPORT.md`). |
| **How is `case` rewritten?** | Checker: with typed nodes, after the check. Phases: before the check, or with its own types. | **After the check, with its own types.** The checker picks `=` or `IN` for each clause from the types (`Functionals.scala:2657-2715`), so an earlier rewrite would lose the choice. |
| **How urgent is the plan of a class's methods?** | The review of 14 December: a clean-up that no unboxing rung needs. Code generator: before C2a. Checker: its half before the rung for stamped classes, L3a. | **Before C2a, if the batch has room.** The earlier review rested on one writer of forwarders, and there are seven. |
| **Is the helpers' test needed before the native template?** | Run time: yes, since the code generator will then write the operation in the helper's place. | **No.** The unboxing design writes a call of the same helper, and says "no table of opcodes" (`01-table-and-codegen.md`, section 5). The test is worth having at any time. |

Two counts differ from mine. The code generator's review finds 104 rows of classes that do not fit; item 1 gives the two ways to count them. The checker's review counts 32 commits that changed the choice of a declaration; `git log -L` over the same lines, since the tag `sealed-tree`, gives me 16.

## 7. The reviews' other questions, settled

- **Must an interface state every field of a value type?** (phases, question 1) **No.** The specification lets a component "contain method and field declarations not exported by the API" (`Specification/basic/components/source-code.tex:459-460`), and P-193 keeps a layout out of a program's sight. So the summary carries the fields, and the language does not change.
- **Must the library's own number types have their conversion read?** (phases, question 3) **Yes**, by P-174 and P-176, as in section 6.
- **Do the code generator's four large findings go before the first unboxing rung?** (code generator, question 1) P-204 answers the principle: a rung that adds to a decision made in several places first makes them one, or builds on a rung that did. C2a adds to three of them, and the link check guards the fourth step. Which batch does it is question 1 of section 3.
- **Is the team's bytecode optimizer deleted?** (code generator, question 2; 4,452 lines, six scripts and a test) **Not in this batch.** P-191 names it as a trace of the team's direction, and nothing needs it gone. It cannot run on today's classes (F-502). It goes when the unboxing rungs do its work, by the rule that a consolidation deletes what it replaces. Rung 3 cuts its one live tie, a table of names used for a debugging text.
- **Does the link check turn the gate red?** (code generator, question 3) In the run that builds it, it only reports. After that, a finding that was not there before turns the gate red, as a failing suite does. This is the coordinator's to set, with the gate.

## 8. The order beside what is planned

The rungs named here are those of `representation-design/00-rungs.md` and of PLAN's list for the next planning.

| planned | what this list does with it |
|---|---|
| **K5**, the bindings' tables read from the table of representations (0.5) | Contained in item 7, done by deletion. |
| **NC**, the compact names (1) | Contained in item 10, widened to 2. **C1 comes after it**, as PLAN says, since they share `Instantiater` and `InstantiationMap`. |
| **N1**, one method plan for each class (1.5) | Contained in item 6, and moved ahead of C2a. |
| **N3**, one function for a method's name (0.5) | Belongs in item 10. |
| **N4**, a call's opcode chosen once (0.25) | Contained in item 3. |
| **N2** and **N5**, the class writers' policy and the union tests (0.5) | They stay on the list. They touch the files that item 9 moves, so they fit right after it. |
| **C1**, the table (1.5) | Follows this batch. It gains item 12, and finds its run-time core already apart from the compiler. |
| **SA**, the array store's interface (1) | After item 7, whose rule takes its two readings. |
| **C2a**, the first unboxed arithmetic (1, soft) | Needs items 3, 4, 5 and 8, which the plan does not have, so its size was read without them. It gains from 7. Its forwarders go to one writer, not two. |
| **C3**, the static choice | Can check its choice against the checker's record. |
| **C8**, the remaining types (0.5) | Shrinks to tests. |
| **C4**, **C5**, **C7b** | Gain the second half of item 9 before them. |

**Before the optimization work:** items 1 to 11. **Better before it than after:** item 13, since C1 rewrites the numeral emitters, and item 17. **Can wait:** 14, 15, 18 and 20. **Must wait:** 16 for C3, and the last half-rungs of 9 and 19 for the switch to one library.

P-33 puts the unboxing work after the clean-up. So my reading is that this batch comes first, then the table's rung C1 with what rides beside it. The benchmark system is designed with him before any speed work.

## 9. The dead code, as one item

**Studied and decided since.** What goes and what stays: `coordinator/PLAN.md`, "The team's unused code", by the study of 25 December (`perf-probes/dead-code/REPORT.md`; what it corrects here, its section 7). So the list below is no list of what may be deleted. Both pieces of work done for nothing that it names are repaired (`c36891282d`, `572d18036b`); others are in PLAN, "Work that the compiler does for nothing". `argsMatchParams` stands in a comment and is no code. Walk's 202 glue classes that nothing binds are missing from the list.

**About 4,800 lines**: 30 whole files, 3,610 lines, and parts of others. The reviews' four lists add up to more, because two files are on two of them. Not counted: 724 lines of `CodeGen.java` that start with `//`, and about 150 lines of the checker that seem never to run.

I searched about 70 of the names again, every whole file's among them, with `git grep -nw` over `ProjectFortress`, `Library`, `bin` and `build.xml`. **Each held**: it has no use but in its own file, in a comment, in another file of the list, or at the places named under the table.

| part | what | lines |
|---|---|---|
| checker | `scala_src/overloading/OverloadingChecker.scala` (the live one has the same name in `typechecker/`), `KindEnvWalker.scala`, `ConstraintFormula.scala` with its test and `argsMatchParams`; `OverloadingOracle.compare` and its helpers, with its commented rules; about 15 small functions | about 1,000 |
| code generator | `FortressForeignAdapter.java`, `SParallelismAnalyzer.scala`, `codegen/Common.java`; 13 methods of `CodeGen.java`; the code behind `EMIT_ERASED_GENERICS` and after the `throw` in `forSubscriptExpr`; three functions of `OverloadSet.java`; 23 names of `NamingCzar.java` | about 450 |
| run time | `TransactionRecord.java`, `FValueHandle.java`, `InitializedInstanceField.java`, `systemHelper.java`, `simplePrintArgs.java`, `simplePrintResult.java`, `FString.java`; parts of the loader, of `Naming` and of `Transaction` | about 550 |
| phases | `AssignmentDesugarer.scala`, `DottedMethodRewriteVisitor.java`, `ReturnTypeChecker.java`, `LocalGetterSetterEnv.java`, `HygienicRenamer.scala`, `JavaDBRepository.java`, four small helper files, `compiler/environments/` but `SimpleClassLoader`; two unused copies of an old assignment rewriting | about 2,800 |

- **This list was written before P-210**, by which a piece of the team's goes only where its idea lives on in what replaced it. `HygienicRenamer` and `JavaDBRepository` stay: each holds an idea that lives nowhere else in the tree (`reviews/repository-harvest-2026-12-23/REPORT.md`, 3.1 and 3.2). For the seventeen small files, `reviews/unused-files-harvest-2026-12-23.md`, section 3, says of each whether its idea lives on; `DottedMethodRewriteVisitor`, `KindEnvWalker`, `AssignmentDesugarer` and `Common` stay by it. The rest of the team's pieces here are not yet studied.
- **Edit these with their users:** `MethodSizeJUTest` lists `HygienicRenamer`; `NamingCzar` reads two name endings from `TopLevelEnvGen`, for functions marked deprecated; `build.xml` leaves out that file's broken test at four places; the distance stage reads the line of `Shell.java` that sets the first of the dead switches.
- **A test first:** the 150 lines of the checker need an assertion over one run of the suites that shows that nothing reaches them.
- **Work done for nothing, in the same rung:** the code generator builds the text of the Java call stack for each instruction that it writes, and throws it away (`CodeGenMethodVisitor.java:113-190`). The review estimates 4 to 11 s of a compile of the library, from a model. The checker repeats a check twice at each error, "for debugging" (`STypeChecker.scala:559-560`).
- **Not dead yet:** `compiler/optimization/Unbox.java`, whose place C1 takes; the bytecode optimizer (section 7); about 119 helpers that only the old library binds, which go with it.

## 10. Small defects that the reviews found on the way

Not in the batch as a rung of their own. Each needs its test first; those marked "opened" I read in the code.

- **Checker** (its section 4): a type compared through another type of the same name (`TypeAnalyzer.scala:268`, opened); two exported interfaces that declare one function pass the check that should refuse them (`ExportChecker.scala:127-207`, opened); a variance error that is reported again for later components (`VarianceChecker.scala:48`, opened); a test of constraints written backwards (`Formula.scala:259`, opened); a guard that disarms itself after an error (`Formula.scala:307-313`, opened). **Together about half a rung**, the first candidate if he wants one more when the batch is planned.
- **Code generator:** an overloaded function's name as an operator's operand is not told its type (opened; rung 9 removes the cause).
- **Phases:** `forCaseClauses` changes the tree that it reads. Rung 14 rewrites it.
- **Run time:** R-1602 and R-1603, now in the ledger.

## 11. What this list rests on

- **Opened and read:** the code cited under "Checked" for items 1 to 12, and the code behind each line of section 6.
- **Counted again:** the open and closed rows of every list that a figure above uses, from the ledger of today; the methods of the library's jar, with the review's own program, with the same result; the dead names of section 9.
- **Taken from the reviews:** the timings of item 2, the two compiles of item 5, the 1,024 classes of item 9, and the trial of item 1. I ran no build, no compile and no suite.
- **Not in yet:** run 4 of batch 42, and the probe of the checker's slowdown. Both can change the checker's items.
- **In doubt:** the sizes. The four reviewers and I judged them by reading. The softest are rungs 10, 15, 17 and 18.
