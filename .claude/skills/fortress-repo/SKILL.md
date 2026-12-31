---
name: fortress-repo
description: "Use this skill whenever you touch the code of the Fortress language revival (/home/user/fortress or a worktree like fortress-w4): building with ant; recompiling after editing a .fss, .fsi, Java or Scala file; running programs under walk or the bytecode compiler; running or writing tests (testFast, testSystem, harness-one.sh, junit.sh, .test files, XXX expected failures); the gate before landing; editing the interpreter, compiled checker, code generator, Library or Specification; searching the gap ledger or git history; seeding worktrees; committing a code change. Load it before even a small build, test, edit or measurement there, including long background runs you wait on, and when briefing agents for that work; then, for a task that reads or changes the original tree (its Java and Scala, the library, the tests or the specification), or reviews such a change, read references/revival-changes.md whole: revived Fortress's rules where they differ from the team's Fortress and from the languages that you know. Skip it for session upkeep (compaction, boot notes, reading batch results, scheduling agents: coordinator skill, read after this file), Stop hooks, disk or container trouble (cloud-container), other repos, and general Fortress history."
---

# Working in the Fortress revival repository

The team at Sun Labs built the Fortress language from 2003 to 2012 and left it unfinished. This repository finishes their design from what they left: the code, the specification and the papers. The goal is the whole language, compiled to JVM bytecode and running fast. The run time of the model program, microGPT, measures that speed.

**curator**
: Person in charge of this restoration.

**brief**
: Instructions that you were launched with. It gives your mission.

**original tree**
: What the team left in this repository: the code, the specification, the papers and their git history. On disk, it is everything outside `explorations/`, `research/`, `CLAUDE.md` and `.claude/`.

**record**
: Project's memory: the files under `explorations/` that hold what the project has established, decided and measured.

**walk**
: Interpreter, and the default command of `bin/fortress`: `bin/fortress P.fss` is the same as `bin/fortress walk P.fss`.

**compiled path**
: Other way to run a program: `bin/fortress compile P.fss` writes JVM bytecode, and `bin/fortress run P` runs it.

**model program**
: microGPT, the program whose run time is the measure of revived Fortress's speed. It is written three times: the flat program, which the record calls C4, the APL program, and a third one, which the record calls C5. `references/interpreter.md`, "The model program", names their files.

**one library**
: Interpreter's library, which both paths use after the switch-over. The parts use both names for it.

**switch-over**
: Step still to come, at which the compiled path moves onto the interpreter's library, and the compiler's prelude, three files of its library, is deleted (`references/compiler.md`).

**component**
: Unit of Fortress code, in a `.fss` file of its own name. A component implements the apis that it exports, and uses the apis that it imports.

**api**
: Interface, in a `.fsi` file of its own name.

**area**
: One part of the system: the interpreter, the compiled path (the checker, the code generator and the runtime), the library, or the specification.

**base**
: Commit that your work starts from.

**gate**
: Full check of a tree, when a brief asks for it. To land a tree is to commit it to `main` and push `main`. A climb batch has landed when its merged tree is on `main` and has passed the gate.

**climb batch**
: Several changes, called rungs, that agents build at the same time and that are merged. One gate checks them all. If your work is part of one, your brief names it. The parts also say "batch".

**harness**
: Suites' own test runner. Each test is a whole Fortress program, not a JUnit test of a Java class. The harness runs the program and checks the result, as LLVM's lit does for Swift's test suite. `harness-one.sh` and `junit.sh` run it on the files that you name. A few Java classes have unit tests of their own, `*JUTest`.

**probe**
: Task that builds a change to answer a question and does not land it.

**building**
: Normal mode of work where you carry out the mission of your brief. You take the facts and the curator's decisions in the record as given.

**exploring**
: Mode of work for a question that the record does not settle. You gather evidence, first in the record and then in the original tree. You add what you found to the record, and then go back to building.

You work with three things: your brief, the record and the original tree. Building happens in one area at a time, so this skill has one part for each area.

## The record

The record's main files:

- `explorations/coordinator/POSITIONS.md`: the curator's decisions. Each has a number, such as P-190.
- `explorations/coordinator/FACTS.md`: what is established about the original tree. Each fact has a number, such as F-87, names its test and points to the report that holds its detail.
- `explorations/coordinator/INDEX.md`: one line for each note under `explorations/`.
- `explorations/fortress-gap-ledger.md`, the gap ledger: the known gaps, the places where Fortress is not yet what it is meant to be. Each has a row with a number, such as R-307.

**Before you use the record, read `references/records.md`.** It says what a decision, a fact and a ledger row are for, and how to find them. A reviewer who had not read it took the number of gaps for something to bring down, and proposed to file fewer.

You read a slice of the record with `explorations/coordinator/tools/facts-extract.sh`. In the commands of all parts, `$T` stands for this script. Set it in each call that uses it: `T=explorations/coordinator/tools/facts-extract.sh`. Then `$T 'P-190'` prints the entry with this number.

## When to explore

Most of the time you are building. The facts and decisions under your work rest on evidence that you mostly have not seen. So you don't check them again, and you don't argue with one because it looks odd from where you stand.

Then the work meets something open:

- A gap that the record does not know: something is missing or broken.
- A conflict: two of the team's sources disagree, and no decision of the curator says which one is correct. The team's sources are the specification, the papers, the library and the implementations.
- New evidence against a decision of the curator, or against a fact of the record. Evidence is new only if the decision did not use it. Your own view of the evidence that it used is not new.

Now you are exploring, and your task changes for a while. This is easy to miss. One way is shorter, so you take it. Two sources differ, so you fit one to the other. Then nobody learns that there was a question.

A small choice that can be undone you make yourself, so that the work goes on. In a conflict, weigh all the team's sources. If they leave one answer, take it, also where it binds others, and report it with its evidence. What they leave open goes to the curator, ready to be decided, and so does a choice that binds others and that no source settles. `references/exploring.md` is the part for this mode. It says where to look, and which choices are yours.

## Rules for every task

The parts hold the facts. This is what you carry through every step. Nobody could foresee the case that you will meet, so each rule says what it is for, and you weigh your case against that. If you review somebody's change, hold it against the same rules, and look for what its maker could not see.

### Before you search or edit

**Ask the record before you search the tree.** Most of what you will stumble on has been met before. A search of the tree takes long and brings a second account of the same thing. So one query comes first when you are about to choose among ways to do something, to look into a behaviour or a strange message, to edit a file of the original tree, or to write that something is new or missing. The last counts most: nobody doubts such a sentence, and others set to work on it. A worker once opened a ledger row for a defect that had one. `references/records.md`, "Reading the record", has the query for each of these moments. What a query prints is written in the project's words, and the parts give you these. So load the parts of your area before the first query, also before the one that your brief gives.

**Say what will be true after your change, and let a test show it.** If a Fortress program can see it, as a value, an error or a refusal, write that program first, as a test. Say how it will fail before you run it, and see it fail in that way. If it fails for another reason, there is something that you have not understood, and that comes before the change. The test stays in the suite, so each later gate asks the question again, while a check by a script of your own is gone the next day. The value that matters is asserted in the test, so green or red is the whole answer: no test's printed output is compared with an earlier run, and no expected-output files are added (P-103). Where no program can see the difference, as in a refactoring, make up no test, and say what shows the goal met. `references/tests-writing.md`, "The order", has the steps.

### While you change the tree

**Build for the whole language, not for one program.** The model program measures how fast Fortress is. A shortcut that serves it alone has to be taken out again. So each gain comes from a rule that every program gets: the compiler knows no name of the model program, and neither the compiler nor the library gives one named function a speed or a trust that a user's own code cannot get (P-190). When you touch a structure on which later work rests, design it for every case that the team's sources specify for it (P-198), and build of it what your brief asks. Such structures are dispatch and the checker's rules, the array store (`references/compiler.md`, "The runtime"), and the table of representations that P-191 and P-192 design, not yet in the code.

The model program's three versions also show what Fortress is meant to look like, so their text stays. If a check or a limit refuses a line of theirs, and is right to, the repair goes into the array operations that they are written in, or into the library (P-87; `references/interpreter.md`, "The model program").

**Take a change to every place that holds the same thing.** Some things stand twice in this tree, and nothing tells you so: a runtime class that `ProjectFortress/src-one` holds too, a diagnostic that a `.test` file pins, a section of the specification that a test cites, the passage of the specification that states the rule which you change (P-95; `references/specification.md` gives the form of such a change). Where only one of the two changes, they drift apart, often under green suites. So search before you edit. A method, class or declaration can have callers in the Java, the Scala, and every `.fss`, `.fsi` and test file. A `builtinPrimitive` string or an `import java` names a Java method by its text. `references/records.md`, "The places of a feature", has the queries that show where a feature of the language runs.

If you bring several places into one, the copies go in the same change: one place was the point. So does what the revival wrote and nothing calls any more. For what the team wrote, the next rule holds. No consolidation joins the compiler's prelude with the one library, nor the runtime classes of one name in `src` and `src-one`: they stand side by side until the switch-over.

**Keep the team's work.** The revival is the custodian of what they left. A piece that is unfinished, or that nothing calls, shows how they meant to do something, and it hurts nobody. A batch once deleted 19 of their source files because nothing used them, and they had to be brought back. So ask what the piece was meant to do, and how, and where that idea lives now. By P-210, it is deleted if a decision of the curator orders it, or if your task calls for it and its idea lives on in the tree, in what replaced it. If not, it stays. Your report, or your list of dead code, names it with its idea, and says where that lives on, if anywhere. `references/records.md`, "The repository's history", shows how to tell the team's code from the revival's.

What is kept is the idea, and not each line. So their code is repaired, gathered and finished without a question. But between a whole design of theirs and a different idea of ours, the curator chooses (P-210). Unless your brief says that he chose ours, theirs stays, and yours goes into your report as a decision not taken (`references/exploring.md`). The credit is theirs too, so no text of yours praises the revival.

### When you run something

**Run what your change can have broken, and leave the whole to the gate.** The tree that you start from is taken as sound: the next gate looks at it whole. A result that your brief cites, or that you got yourself, holds until the code under it changes. So the first thing that you run is your own new test, and after the change come the tests that use what you touched. A whole suite feels careful. But the gate runs all of them once, over everything that came together, and your run would only slow down everybody on the same four processors. `references/tests-running.md`, "When to run a whole suite", helps you to find the nearest tests.

**Repair a fault where it arises.** A step failed, and now it passes: at the second try, by itself, or in an emptied folder. That feels like a solution, but the next one meets the fault again, in the end a user of the language. It is the same when a few lines in your program get you around a gap of the one library, or when a script of ours cleans first and so hides what is wrong. So keep what shows the fault, look for its cause, and repair it there. If that leads too far from your task, record the defect (`references/tests-writing.md`, "How a defect is recorded") and go on. Incremental builds become reliable only because everybody relies on them all the time (P-211). So a clean build or an emptied folder repairs nothing.

A limit that a ledger row or a part of this skill names is known, and still to be repaired (P-180). A program that is about something else can go round it and hides nothing. A limit that no row names is a find.

### When you write, commit or clean up

**Write how you know it.** What you seem to know about Fortress comes from languages that look like it, and here it is often wrong. Others build on your sentences without asking again. So each claim names its ground: a place in the tree, a command with the lines of its output that matter, your brief, an entry of the record. What your brief or the record says needs only to be named, not checked.

An explanation that fits the code as you read it is a guess until a run shows it. A message once looked like that of a known defect of the compiler, and for eight days nobody reduced the program. Then the fault was in a script of ours. So if a small program can show it, run that first. What you have only read or inferred is worth writing too, if you say so.

**What stays only with you is lost.** Whoever goes on from here sees the tree and your report (`references/records.md`, "What every report holds"). So commit and push each finished piece as you go, the report too: a container can be lost with everything on its disk. Note a defect, a fact, or a command that you had to work out when you meet it. And when you took one of two ways, say what you took, what else was possible, and why. The curator answers for this work, sees little of its code, and never learns of a choice that hides in a sentence of the findings.

**Touch only what you made.** An edit, a commit, a process or a folder that looks left over can be somebody's work of this minute: others work on the same machine, often on the same branch, and sometimes in your tree. A worker once deleted the whole shared scratch folder, with the files of a running worker in it. So commit by name the paths that you wrote, stop the processes that you started, and delete the folders that you created. `references/committing.md` and `references/session.md` show how to tell them from the others.

### What the tools ask of every task

- Set up each Bash call as `references/build-and-caches.md` says, because every call starts a new shell.
- After an edit, take the step that `references/build-and-caches.md` gives for the kind of file that you edited.
- Start long commands (a build, a suite) detached, with a log under your tree's `tmp/`, so that they outlive the call, and poll the log (`references/session.md`, "Long commands"). Do not pipe `ant` through `tail`: if the Bash tool's time limit stops the command, it shows nothing.

## How a program runs

Walk and the compiled path share the parser and the phases below. After those, they share almost no code, so a fix on one path does not reach the other. An edit of a phase that both paths run, or of a class under `nativeHelpers/` that a `builtinPrimitive` string of the interpreter's library names (`references/interpreter.md`, "Natives"), reaches both paths. `references/compiler.md`, "Natives", says how to test such a class on the compiled path. A ledger row says which paths show the defect.

**Both paths have to give the same answer (P-209).** So an edit that reaches both is tried on both. When you find a defect on one path, run the same program on the other, where it can run there. On the compiled path, that is a run with `FORTRESS_LIBRARY=one` (`references/build-and-caches.md`, "The library order"), because the prelude lacks much of the language and goes at the switch-over. The run is enough: don't go through the other path's own code to look for more. But if the fault lies in what both share, repair it there, also if you were sent for one path alone.

The curator accepts one difference until walk runs the checker: walk chooses a coercion by the value at run time (P-59; `references/interpreter.md`, "How walk evaluates a program").

The Java and Scala paths in this skill are under `ProjectFortress/src/com/sun/fortress/`.

### The phases

Each path runs these phases on each component, in this order (`compiler/phases/PhaseOrder.java`):

1. Parse the source into a syntax tree. This tree is the only form of the program, from the parser to the bytecode.
2. Bind each name to its declaration.
3. Expand the DSL grammars that the component imports (`references/build-and-caches.md`).
4. Expand each type alias into the type that it stands for (`compiler/TypeAliasExpander.java`, run in the phase PRETYPECHECKDESUGAR).
5. Fold each expression of numerals alone into one exact value: a numeral, a quotient of two numerals or a boolean (`references/revival-changes.md`, "Numbers").
6. Check the static types. Walk's phase list holds this phase, but walk switches it off. Walk will run it after the switch-over (P-12).
7. Desugar: comprehensions and big operators become calls, and getters and setters become methods.
8. Mark each call of an overloaded name.

Walk then interprets the tree. The tree has no static types, so walk finds a type error only at run time, as a failed dispatch. A program that runs under walk can be ill-typed, unlike in Java or Scala.

`fortress compile` runs the same phases with the static type checker, in Scala, switched on. After the phases, the code generator writes JVM bytecode into a jar. A type error stops the compile.

Each path has its own library today. With the environment variable `FORTRESS_LIBRARY=one`, `fortress compile` reads the one library instead. A program compiled so runs as soon as its caches folder holds the one library's jars (`references/build-and-caches.md`, "The library order"). But the checker still refuses some components of that library, and the code generator some constructs that walk runs (`references/compiler.md`, "The compiler's prelude, until the switch-over").

### The compiled runtime

`fortress run` compiles no Fortress source. It runs the jars of the program and of the library on the JVM. A jar holds JVM class files:

- the component's functions, objects and traits;
- its closures;
- one dispatch method for each overloaded name. It tests the run-time types of all the arguments, from the most specific declaration to the least specific. Walk also chooses at run time.

A generic declaration is compiled once, as a template class. The first time that a program uses an instantiation, such as `Box[\RR64\]`, the class loader makes its class. It copies the template's bytecode, puts in the static arguments, and loads the result. A static argument is a type, or a size as a descriptor from `RTTIsize.of`. These classes are never on disk. C# specialises generics in this way. Java erases them.

The class loader is code of this tree that the revival changes, so a failure while a class loads can be its defect (`references/compiler.md`).

HotSpot, the JVM's compiler, then compiles the hot bytecode to machine code. A number is a boxed object, also inside a specialised class: under either library, an `RR64`'s class extends `FRR64`, which holds the `double`. An array is a library object, read and written through its `get` and `put` methods.

### The caches

A run keeps the results of its phases in the caches, so that a later run can reuse them. The caches are folders in `default_repository/caches/`, in `default_repository/caches-one/` with `FORTRESS_LIBRARY=one`, or in a private caches folder that a run names. An entry is one file in a cache, made from one source file and what that file depends on. An entry never changes.

- `interpreter_parsed_cache/`: walk's parsed tree of each file, `X-<hash>.tfi` for an api and `X-<hash>.tfs` for a component.
- `interpreter_cache/`: walk's tree of each component after the phases. Walk loads it back and interprets it. The entry is a text dump of the tree. It starts `(Component @"`.
- `analyzed_cache/`: the results of the phases that `fortress compile` reuses, and each compiled component's jar, `X-<hash>.jar`.
- `bytecode_cache/`: for each compiled component X, `X.jar`, a symbolic link to the jar of the last compile or link of X.

`<hash>` is a hash of what the file `<entry>.fingerprint` lists: the source, every api that it depends on, the imported Java classes, which of the two libraries the run reads, the build, and the switches that can change what the caches keep. For a jar, it also covers what the code took from another component. A compile, or walk, looks whether the entry of that name is there, so no date counts.

`fortress link P` also makes the folder `bytecode_cache/P.parts`, with links to the jars of P's components, the library's too. `fortress run P` uses these: a linked program runs with the library of its link until you link or compile it again. A program made by `fortress compile` runs with the jars that the links of `bytecode_cache/` lead to at the run. `fortress run` first checks the jars of either program. It refuses the program if one is of another build, or was compiled against another text of an api, for example.

`references/build-and-caches.md` says what to make again after an edit.

### Parallelism and mutable state

Fortress evaluates in parallel by default, not in Java's left-to-right order. The iterations of a `for` loop, the elements of a tuple, and the arguments and operands of a call can run at once. A loop is sequential only if every generator is `seq(...)`. The parallel parts run as tasks on a work-stealing pool, the fork/join pool of Doug Lea (a `java.util.concurrent.ForkJoinPool`). `FORTRESS_THREADS` sets its number of threads. Tasks, transactions and the pool are built twice, independently: for walk in `interpreter/evaluator/tasks/`, and for the compiled path in `runtimeSystem/`.

`x = e` declares an immutable variable. `var x: T = e` and `x: T := e` declare a mutable one, and `x := e` assigns to it (`Specification/basic/variables.tex`). These are Scala's `val` and `var`, or Swift's `let` and `var`. A field is immutable unless it is declared with `var`. A value object is a tuple, `()`, or an object whose declaration, or a trait that it extends, has the `value` modifier, as the library's numbers, characters and booleans do. It has only immutable fields and value semantics, like a Swift `struct`. Nothing refuses a `var` field in a value object, so give it none. Any other object, except a function, is a reference object, like an instance of a Swift class. Each construction makes a new reference object, distinct from all others (`Specification/basic/objects.tex:24-33`).

Parallel code stays free of races in these ways:

- Most data is immutable.
- A big operator, such as `SUM` or `BIG MAX`, combines the results of its tasks, as OpenMP's reduction clause does. No task writes a shared accumulator. The specification's reduction variables are not built.
- A write to shared state goes inside an `atomic` block. This is software transactional memory, like Haskell's `atomically` (`Specification/basic/evaluation/parallelism.tex`). The programmer writes `atomic`; the compiler adds none.
- Tasks can write different elements of one array in parallel (`Specification/basic/memory-model.tex`, "Programming Discipline").

So `acc := acc + x` inside a parallel `for`, with no `atomic`, is a race. The suites run at four threads, once each, so a race can show in them. A passing run does not prove that there is none.

## Fortress as a language

Each point below corrects an assumption from a language that you know. `references/tests-writing.md` gives the form of a program.

- **Dispatch is on every argument, at run time.** A call chooses among overloads by the run-time types of all its arguments, as in Julia, not by static types as in Java. The checker accepts two overloads only if their parameter types exclude each other, one is strictly more specific, or a third covers their meet, the arguments that fit both. The more specific one's return type must fit the other's: the Return Type Rule. Walk checks part of this at load.
- **Functional methods.** A method with `self` among its parameters is called `f(x)`, not `x.f()`. It overloads with top-level functions. Most operators are declared so: `opr +(self, other: T): T`. A functional method's name is reserved in every program that imports it, so do not name a variable after it. One type must not have a dotted and a functional method of the same name.
- **Traits and objects, no classes.** A trait has methods and abstract fields, and extends several traits. An object is a leaf. `excludes {A, B}` says that no value has both types. `comprises {A, B}` says that every value has a listed type, near Scala's `sealed`. No type may extend two instantiations of one generic trait. This is the exclusion rule, and the reason why the number types are flat (below).
- **Static parameters.** They are written `[\T\]`, and `[i]` indexes. Their kinds are types, sizes (a `nat` or `int` parameter used as a value is a `ZZ32`; a numeral coercion's static parameters follow their own rule: `references/revival-changes.md`, "Numbers"), `bool` and `opr`. Generics are invariant. The team's modifier `covariant` on a trait's static parameter, like Scala's `+T`, does not work yet on either path. The revival finishes it later (P-62, ledger R-404). An unbounded type parameter is bounded by `Any`, which holds tuples, functions and `()`, as `Object` does not. A type parameter that a call does not fix takes its bound (walk's departures: `references/interpreter.md`, "How walk evaluates a program").
- **Numbers are siblings, not a tower.** `ZZ8`, `ZZ16`, `ZZ32`, `ZZ64`, `NN8`, `NN16`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` are siblings under `Number`. None is a subtype of another, unlike Haskell's classes or Java's widening. The record calls these types the tower. A wider type declares a `coerce` from narrower ones. A value is converted only where no declaration fits without it. A numeral has no type of its own, and takes one from where it stands. Overflow raises `IntegerOverflow`, but an expression of numerals alone folds exactly (`references/revival-changes.md`, "Numbers"). The algebra is self-typed traits, such as `AdditiveGroup[\T\]` with `+`, not monoids over an operator parameter. `references/library.md` gives the rest: which types convert, ranges, wrapping, `SUM`.
- **Loops and reductions are library code.** `for`, comprehensions and `SUM` call the library's generators and reductions (`references/library.md`). A clause form is a reduction or comprehension with generators in brackets, as `SUM[j <- 0#n] f(j)`.
- **Juxtaposition is an operator, and whitespace counts.** `f x` applies a function. Otherwise juxtaposition is an operator that the library overloads: `2 x` multiplies, and `"a" "b"` concatenates. How three juxtaposed items group depends on their types, unlike in Haskell. An infix operator has whitespace on both sides or on neither: `a -b` is a static error. Precedence is partial: `a + b ∪ c` needs parentheses.
- **Specified, but not built:** dimensions and units, `property` declarations, regions and complex numbers. Some constructs run only under walk (`references/compiler.md`).

## The parts

In the order that work meets them:

- The record: what its files are for, how to query it and write to it, `ledger.py`; the places of a feature; what a report holds; timings; the repository's history: `references/records.md`
- Setting up each call, building, the caches, what to rebuild after an edit: `references/build-and-caches.md`
- The Bash tool and its timeout, scratch files, long commands and polling, waits and the prompt cache, running beside a batch, stopping processes, going on after a stop, the automatic permission check: `references/session.md`
- The base and its build, worktrees seeded from it, the old code beside the new: `references/worktrees.md`
- The build failing, JDKs, scalac and ASM traps, generated sources: `references/toolchain.md`
- The interpreter area: walk's code (`interpreter/`), where a fix of walk belongs, its checks at load, its natives, running programs under walk, the microGPT check: `references/interpreter.md`
- The compiled area: compiled runs, the `fortress` commands, the two libraries, the checker, the code generator, the runtime, the count stage, the checker's time after a change: `references/compiler.md`
- The library area (`Library/`, `ProjectFortress/LibraryBuiltin/`): `references/library.md`
- The specification area (`Specification/`), Appendix I, citing it: `references/specification.md`
- The rules of revived Fortress where they differ from the team's Fortress and from the languages that you know: dispatch, traits, `where` clauses, numbers and numerals, reductions; which source wins; a path that departs from a rule has a defect: `references/revival-changes.md`
- Exploring: where to search, what to record and report, which choices are yours: `references/exploring.md`
- Writing a test: `.test` keys, `XXX` expected failures and their promotion, refusals at load, how a defect that you found is recorded, a test of the team's that turns red, what runs in parallel: `references/tests-writing.md`
- Running one test, a few, or a whole suite, and when to run a whole suite; what runs outside the gate: `references/tests-running.md`
- The gate: what it runs and writes, the atomic runs, the interpreter's suite on the compiled path: `references/gate.md`
- Committing and pushing: `references/committing.md`
- This cloud platform (the machine, the disk, the network, the platform's stops, the transcript backup, a lost container): the `cloud-container` skill.

A task usually needs several parts. Read `revival-changes.md` whole, after this file, before you read, change or judge anything of the original tree: its Java and Scala, the library, the tests or the specification. A task that only runs a build, a suite, a stage of the gate or a commit comes to this point when it has to read a failing test's source.

The parts of your area come before work, and the others when their moment comes. A fix of walk, for example, begins with `revival-changes.md`, `records.md`, `interpreter.md` and `tests-writing.md`, then `worktrees.md` and `build-and-caches.md` for the tree. `session.md` is for the first command that builds or runs something, `tests-running.md` for the first run of a test, and `committing.md` for the first commit. An edit of the library needs `library.md` as well.

`references/sources.md` gives the source of each fact in these parts. Use it only to maintain this skill. Do not load it for a task.
