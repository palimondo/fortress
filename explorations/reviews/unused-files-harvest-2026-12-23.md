<!-- Seventeen source files of the Fortress team's that no code calls, read with their history at the curator's question of 2026-12-23: the compiled transactions from Christine Flood's sketch of January 2012 (FValueHandle, TransactionRecord) to Transaction.java and the revival's repairs, on one atomic block; what each of the fifteen others was for, whether it was ever called, what took its place; and the four that hold an idea that today's tree lacks, Angelina Lee's converter for object expressions (R-375) first. -->

# Seventeen unused files of the team's: the idea of each, and what became of it

## Where it stands, 2026-12-23

- **All of the files are in the tree again.** Climb batch 43 had deleted 19 that nothing calls; the curator had them brought back ("They hurt nothing. They show the original team's way", `54323c51ee`), and P-210 holds the rule: a piece of the team's goes only where its idea lives on, improved, in what replaced it.
- **Named by the curator as pieces that may go:** `TransactionRecord.java` and `FValueHandle.java`, if Flood's later code took their place. Section 1 finds that it did. Nobody has deleted them yet.
- **Four stay for an idea that the tree lacks:** `DottedMethodRewriteVisitor`, `KindEnvWalker`, `AssignmentDesugarer` and `Common`. Section 3 says where each idea belongs. No work on them is planned; the first bears on R-375.
- F-625 (walk lifts an object expression to a declaration of its own, the compiled path does not) came from here.

**The compiled transactions work the way Christine Flood made them.** The two classes of January 2012 were Flood's sketch. Flood's own `Transaction.java` replaced it in April. The revival repaired and extended that file. It did not invent another way.

**A transaction** is how `atomic` runs: the block works on private notes, and its writes appear all at once.

    atomic do
      x := x + 1
    end

1. The block looks at one shared clock, a counter.
2. It reads `x`, finds 0, and notes "I saw 0".
3. It writes 1 into its notes. No other thread sees it.
4. At the end it holds the clock, copies the 1 into `x`, and moves the clock on.
5. A clash: another block finished first, so the clock has moved. The block checks its notes. `x` is no longer 0, so it drops the notes and starts again.
6. A nested block has notes of its own. At its end they go to the outer block, not to memory.

**From sketch to working code**

- The sketch had the notes, the clock and the check. It had no read, write or commit yet.
- It named a local variable by its place in the running method. A parallel task runs in another method and cannot look there.
- On 20 March 2012 Flood put each mutable local into a small shared box. That made it work.
- So the sketch lives on. By your rule, both files may go.
- One hint did not live on: each block seems to have had a clock of its own (my inference). It could help with an open defect, R-984.

**What the revival did to it**

- It covered top-level variables, fields and array elements too.
- It made six repairs, most for nested blocks. One brought back what Flood's April version did.
- I found nothing of Flood's lost.

**The other fifteen.** Eight were in use until the team replaced or dropped them. Seven were never called. Four hold something that today's tree lacks:

- `DottedMethodRewriteVisitor`, the last shard of a vase. In 2008 Angelina Lee built a converter for objects written inside a function, like Java's anonymous classes. Sukyoung Ryu removed the rest in 2010, with the old type checker. The compiled path cannot compile such objects today (R-375). Git keeps the converter.
- `KindEnvWalker`, by Justin Hilburn: a walk over a program that remembers the type parameters in reach. The revival wrote the same lines again three times.
- `AssignmentDesugarer`, by Justin Hilburn: `(a, b) := e` with more of its work in parallel, as the specification describes. Guy Steele gave that up knowingly in 2011.
- `Common`, by David Chase: a plan, in comments, for the interpreter to call compiled functions.

`overloading/OverloadingChecker` is not the older checker but the younger: Hilburn's start on a replacement. Today's checker does all that it planned.

The other ten hold nothing that their successors lack.

---

Each claim below is marked: **[code]** read in the code or a text, **[history]** seen in the git history, **[inferred]** my conclusion. Nothing was built or run for this report. Paths without a root are under `ProjectFortress/src/com/sun/fortress/`. Line numbers are of the tree at `409821eb91`, unless a commit is named.

## 1. The compiled transactions

### 1.1 The dates

All by Christine Flood (`chmf`; `research/authorship.md:46`), but for the two lines that name another hand. [history]

- 2012-01-25, `cad0b08474`, "Mutable variables": a mutable local is a slot of the JVM method (`VarCodeGen.LocalMutableVar`).
- 2012-01-31, `b6d8718a29`, "mutable fields": a mutable field is a plain JVM field, and the two sketch files arrive. The code generator still refuses `atomic`: "Can't generate code for atomic block yet." Neither file was named by another file, then or later, so the sketch never ran.
- 2012-02-22, `879bac8d86`, "cleanup of VarCodeGen": `runtimeSystem/ShadowFrame.java`, an empty class, "Base class for shadow frame for mutable variables in tasks" (`NamingCzar`). A second attempt: one shared object for all the mutable variables of a method. [the last sentence inferred]
- 2012-03-20, `e45f4b9ea1`, "MutableLocalVariables Take Two": the box, `compiler/runtimeValues/MutableFValue.java`, with the comment "This is just a level of indirection to allow us to pass mutable FValues to tasks." `ShadowFrame` is gone.
- 2012-04-09, `9f63f98590`, "Top Level Transactions": `Transaction.java`, `TransactionAbortException.java`, and code for `atomic`. A nested block throws "Only single level transactions for now".
- 2012-05-21, `11beddd1d6`: "All Fortress code now runs inside of a base task. Some nested transactions now work."
- 2012-05-23, `7d49e371f2`: "removing test with intermittent bug", which is `nestedTransactions1`. 2012-05-29, `d3f49be2f4`, "fix for nested transactions": a read of an outer block's write now checks the clock too, and the test is back.
- 2012-05-30, `8415fc990c`, "Fix for deeply nested transactions": the rule under the comment "This is subtle" (1.3).
- 2012-05-31, `aad5d1d4b6`: a test nested ten deep, "not to junit tests because it takes too long". Flood's last commit in the tree.
- 2012-06-04, `bc72d5c23f`, Claire Alvis: a growing pause before a block starts again, off by default, "no evidence that it helps" (`runtimeSystem/FortressExecutable.java:33`).
- 2026-09-19, 2026-11-08 and 2026-11-10: the revival's three commits (1.5).

### 1.2 The sketch, piece by piece [code]

`TransactionRecord` holds a parent, a number `snapshot`, and two maps, `reads` and `writes`, from a variable to a value. It can begin, abort and check itself. To abort is "Placeholder for now". It has no read, no write and no commit.

`FValueHandle` is the name of a variable, the key of those maps. There are two kinds: a local, named by its slot in the JVM method, and a field, named by its object and the field's name. A handle checks a variable by writing bytecode that loads the variable and compares it.

Why it could not work as it stood:

- A slot of a JVM method can be read only by that method. A parallel task is another method, perhaps on another thread. [inferred; the comment in `MutableFValue` says as much]
- The handle holds the compiler's bytecode writer, but the check is needed when the program runs. The compiler and the run time are mixed in one class.
- The bytecode that it writes is not valid: a class name with dots, a signature without a return type, and a constant that is an arbitrary object (`FValueHandle.java:22-26`).

### 1.3 The design that runs, on the example [code]

In Flood's last version (`Transaction.java` at `a874948ac`) and today:

- **Begin.** `TXBegin` notes the clock, one number for the whole program (`global_lock`). Even means free; odd means that a block is copying its writes out.
- **Read.** `TXRead` looks in the block's own notes, then in each outer block's, then in the box. If the clock has moved since the block's noted time, it first checks every earlier read. Then it records the read with the value that it saw.
- **Write.** `TXWrite` records the value in the block's notes. The box does not change.
- **Commit.** `TXCommit` takes the clock in one step, but only if the clock still shows the block's noted time. If not, the block checks its reads, takes the new time and tries again. Holding the clock, it copies its writes to the boxes, then moves the clock on.
- **Check.** For each noted read, is the value there now the same object as the one seen? If one differs, `TXAbort` throws. The generated code catches it and starts the block again.
- **Clash.** The first to commit wins. A block waits for another only while that one copies its writes out, and none stops another.
- **Nested block.** It has its own notes. Its check compares a read with the nearest outer write, else with the box. Its commit takes the shared clock as well, and hands its reads and writes to the outer block.
- **"This is subtle."** Flood's comment, still there (`Transaction.java:346-348`): if a nested block read a value that a grandparent wrote, the parent must note that read too, or a cousin could change it unseen.

In form this is the published design NOrec (Dalessandro, Spear and Scott, 2010). The code cites no paper. [`explorations/reviews/parallelism-foundations-2026-11-08.md`, 1.4]

### 1.4 What of the sketch lives on, and what Flood gave up

Lives on [code and history]:

- the two maps, the parent, the number `snapshot`, the names `TXBegin`, `TXAbort` and validate, the odd and even clock, and the check by "the same value as I saw";
- the handle, split in two. When the program runs, it is the box itself, the key of the maps. When the compiler runs, it is the methods `pushHandle` and `assignHandle` of `VarCodeGen`, which came with the box on 2012-03-20 and are used today (`VarCodeGen.java:105-109`, `:535-547`).

Given up by Flood:

- **The handle as an object,** for the box. Reason on record: "to allow us to pass mutable FValues to tasks". [history]
- **A field named by its object and its name.** Nothing took its place: in 2012 a read or write of a field went past the transaction (`VarCodeGen.MutableFieldVar` at `a874948ac`). No reason on record. The revival did this half on 2026-11-17 (`5a076e9bc1`, R-319), with the box. [history]
- **A clock in each record.** In the sketch no clock is shared by all. `TXBegin` waits until the *parent's* number is even, and `validate` until its *own* is (`TransactionRecord.java:39-42`, `:54-57`). Odd means a commit in progress, so each block was to be the clock of its nested blocks, and a permanent root record the clock of the outermost ones. [inferred] April has one clock for all. No reason on record.
- **`ConcurrentHashMap`,** for `Hashtable`. No reason on record. In 2026 parallel tasks of one block crashed on walking that `Hashtable` while another task wrote to it (R-949). A `ConcurrentHashMap` does not crash so. [the last sentence inferred]

### 1.5 What the revival changed, and why

In `Transaction.java`, three commits. [history; reasons from the commit messages and the reports named]

1. **2026-09-19, `42d51c474f`.** The boxes and the maps hold any Fortress value, so that a variable of a string or function type works. Debug text is built only when debugging is on; before, building it could overflow the stack. With it, a top-level variable got a box. Reason: the specification counts all reads and writes (`Specification/basic/expressions/atomic.tex:36-41`). Nothing of the method changed.
2. **2026-11-08, `a6c884cd80`.** An array element has no box, so a second kind of key, `Slot`, names it by its array and its index. Reason: an array write inside `atomic` must be undone too (P-169). This is the sketch's idea again, a place named by its container and its position. [the last sentence inferred]
3. **2026-11-10, `594da41299`.** Six repairs (`explorations/compile-ladder/rung-compiled-transaction/REPORT.md`):
   - A read of the block's own write is no longer noted. Noted, it made the block find itself stale, for ever (R-933). Flood's April version did not note it either (`9f63f98590`, line 108); the version of 21 May did.
   - The check covers the outer blocks too, and the abort names the block to start again (R-950).
   - Tasks of one block lock its notes while they walk them (R-949).
   - The handler of an inner block now comes before the outer one's (R-934, R-937).
   - An exception that leaves a block drops the block's writes (R-324).
   - The first read of an empty array element is noted.

   A nested block that only read now hands its reads over too. Before, they were dropped.

Beside that file: a task finds its transaction again after it waited for another task (`bf23583ad7`); an `exit` out of a block keeps its writes (`e8b20935d5`); a local that nothing shares skips the question "am I in a transaction?" (`1232ddc856`, P-183); that question and the access to a box each stand in one place (`de7e04b838`, `c3ba57df3a`).

**Was anything of Flood's lost?** I compared `a874948ac` with today, line by line. [code] Gone are the two near-equal check methods, now one; a test for an odd clock that could never fire; and the note of the block's own write. Kept are the clock, the notes, the check by value, the hand-over to the outer block with its comment, and the restart. `topLevelTransaction` and `isTopLevelTransaction` are still there, but nothing reads them now.

**Still open, and Flood's design too:** a plain write outside `atomic` goes past the clock (R-948, R-984). The specification forbids that.

### 1.6 Walk's transactions, beside them

Walk's are Flood's as well, five years older, and another design. [code and history; `parallelism-foundations-2026-11-08.md`, 1.2 and 2]

- Flood's first commit on them is of 2007-01-16, "Transactional memory" (`cb99a5dc68`). In June 2007 DSTM2 came in, a library of Sun Labs (`9aed945d8e`), and grew into the team's own.
- Each variable remembers who reads it and who writes it, with the older values below (`ReferenceCell`, `ValueNode`).
- A clash shows at once, at the write and not at the end. The one who comes later wins and stops the others (`GreedyManager`).
- A commit is one switch of the block's status. No shared clock.
- A plain write outside `atomic` also stops the blocks that read the variable, as the specification asks.
- It costs more at each access. [the review's judgement]

### 1.7 What Flood says of it

No paper in `Papers/` is about transactions (a search for "transaction" finds only bibliographies and a style file). [code] What there is:

- "There is an interesting interaction between work stealing and transactions. Until we can figure out a way to boost the priority of the transaction keeping everyone else waiting at a join point, this will have to do." Walk's `GreedyManager`, 2008-09-05, `432d03fe32`.
- "Why is this? It seems inconsistent with the rest of our transaction story. chf", on `tryatomic` inside `atomic`: `Evaluator.java:209` at `a874948ac`. The revival has since made it a nested block, as Flood's question asks (R-952).
- The comments and commit messages quoted above.
- The specification's chapter says what a program may rely on, and leaves the method open: "The exact mechanism by which this occurs will vary" (`atomic.tex`). Flood is among its authors (`Specification/fortress/fortress.tex:152`).
- The team's farewell of July 2012 lists "nested atomic blocks on transactional memory" among what it was pleased with (`research/extracts/fortress-websites-wayback.md:119-121`, a summary).

## 2. The fifteen others

"Called" means called by committed code.

**1. `compiler/ReturnTypeChecker.java`.** Justin Hilburn, 2009-06-11. It reported every function without a written return type, since the new type checker in Scala could not work one out yet. Called by `StaticChecker` for four weeks. On 2009-07-09 Hilburn taught the checker to infer return types (`4e40369c98`, `Thunker.scala`) and commented the call out. Sukyoung Ryu removed the comment on 2009-07-18 (`084b460abd`). A stopgap that did its work. [history]

**2. `compiler/codegen/Common.java`.** David Chase, 2008-10-29, one of the first three files of the code generator: "it was Christine's idea to just start compiling, dadgummit" (`8b37a8ceb5`). Never called or extended. Flood's `Compile.java` (2009-01-27) and then `CodeGen.java` (2009-03-20) took its place. [history] Most of it is a comment, the plan: each function becomes a static method, and a small class "that can be called by the interpreter". [code] The static method was built. The interpreter calling compiled functions was not. Chase started it for Java functions alone (`interpreter/env/ClosureMaker.java`, 2009, still wired in). [history]

**3. `compiler/codegen/SParallelismAnalyzer.scala`.** Eric Allen, 2009-07-11: "Added a Scala version of ParallelismAnalyzer for comparison" (`3048bdcd29`), an hour after repairing the Java one. Never called. It picks the calls whose arguments are worth running in parallel. [history] The Java one went on under Flood, Jan-Willem Maessen, Claire Alvis and the revival, and does more. The copy does not look inside the arguments of a call. [code]

**4. `compiler/desugarer/AssignmentDesugarer.scala`.** Justin Hilburn, 2009-08-20, repaired by Scott Kilpatrick. It turned `(a[i], b.x) += e` into single assignments, after type checking. Called until 2011-10-04, when Guy Steele "Completely redid assignment and subscripting desugaring" (`fc1937ae0b`, `AssignmentAndSubscriptDesugarer.scala`, `05b0ceaa8b`), before type checking. [history] Two differences, both choices of Steele's:

- Hilburn's runs the right side in parallel with the parts of the left, and then the single assignments in parallel (`:88-103`, `:266-285`), as `Specification/basic/expressions/bindings.tex:48-57` describes. Steele's runs them in order, "which merely loses a bit of potential parallelism" (`:94`). [code]
- For `(x, y) += (a, b)` Hilburn's adds pair by pair. Steele's calls `+` once, on the two pairs, as walk does. Two tests then had to define `+` and `||` on pairs (`Compiled6.ap`, `Compiled6.aq`). [history]

It has a slip: it converts the parts of an assignment, and then goes on with the unconverted one (`:44-45`). [code; no run shows it]

**5. `compiler/desugarer/DottedMethodRewriteVisitor.java`.** Angelina Lee, 2008-08-04 (`542b0d34a8`). One part of six in a converter of *object expressions*, `object extends T … end` inside a function. The converter lifts such an object out and gives it as parameters what it uses from around it. This file rewrites a call `m(x)` of a method of the enclosing object into `enclosing.m(x)`. [code] Called by `ObjectExpressionVisitor` until 2010-07-26, when Sukyoung Ryu removed the Java type checker's environments "and object expression desugarer" (`9e6082f875`). [history] The converter read the old checker's output, so it fell with it. [inferred] It was off unless one ran `fortress desugar`, and its unit test was kept out of the suites. [code at `9e6082f875^`] More in section 3.

**6. `compiler/disambiguator/LocalGetterSetterEnv.java`.** Justin Hilburn, 2009-06-01. While names are bound to declarations, it let a type's own getters be called by the bare name, `left` for `self.left`. The code said why it was wrong: "getters and setters should not be referred to without explicit receivers … But the libraries break horribly if we leave them off." On 2009-09-05 Sukyoung Ryu repaired the libraries and dropped the calls (`c86b8a9c5b`). [history] The specification agrees with Ryu (`basic/traits.tex:438-442`). Given up on purpose.

**7. `compiler/nativeInterface/FortressForeignAdapter.java`.** David Chase, 2009-04-22. For a Java class that a Fortress program imports: a second pass over the wrapped class, which adds the method that chooses among overloads. On 2009-08-31 Chase put this into the first pass (`6896886fbc`; `FortressMethodAdapter.java:253`) and commented the second out in `FortressTransformer.java`. [history] It does nothing more.

**8 and 9. `nativeHelpers/simplePrintArgs.java`, `simplePrintResult.java`.** Christine Flood, 2009-07-01, with "First pass at parallel task generation" (`c8a5c7e0e3`). Compiled code could print a task's argument and its result, "For Debugging the bytecode generator". In every committed version the calls are commented out, or stand in two helper methods that nothing calls. Maessen removed those on 2009-09-04 (`8999e493ee`). [history] Tools of a day's work. The run time's `debug` flags do that job now. [code]

**10. `nodes_util/HasSomeExtraState.java`.** In the tree's first commit of 2007-01-04, so its author is not on record. A one-method hook: when a rewrite copies a tree node, the node may carry its extra data over. `Rewrite.java` asked for it, but no class implemented it in the versions that I read (2007 and 2008). David Chase deleted `Rewrite.java` on 2008-09-09, "Deleted dead reflective visitors" (`751a305296`). [history] Today a rewrite passes a node's data on as one `info` object. [code]

**11. `nodes_util/NodeSpanEquals.java`.** Michael Spiegel, 2008-07-22 (`7fce52fa99`). Two nodes of the syntax tree count as equal if they look alike, wherever they stand. This wrapper also compares the place, "necessary when distinguishing between two structurally identical Nodes that exist in different environments". Never called. Six days later Nels Beckman used a pair of node and place for the same need (`d2d6513446`). [history] As written it could not serve as a map's key, since it is never equal to another wrapper. [code] The need is real, and is met where it arises by maps that compare identity (`CoercionOracle.scala:642`, `typechecker/OverloadingChecker.scala:283`). [code]

**12. `parser_util/ArrowTypeTail.java`.** Sukyoung Ryu, 2007-07-28 (`e75a780636`). The parser's holder for the end of a function type, `-> T throws E`, while it reads an array type before it. Called until 2008-01-26, when Ryu rewrote the parsing of types with a table of precedences (`a9b47a6b6d`, `TypeResolver.java`). Dan Smith still kept it compiling in May 2008. [history] Nothing left over.

**13. `parser_util/precedence_resolver/SpanGetterVisitor.java`.** In the tree's first commit too, author not on record; Ryu kept it up. It gives the source position of any item in a row of operators and operands. Never called in the recorded history. [history] The code beside it asks each kind of item by a cast (`Resolver.java:136`, `:199`). [code] A convenience, not an idea.

**14. `scala_src/overloading/OverloadingChecker.scala`.** Justin Hilburn, 2010-05-07 to 2011-09-12. The brief calls it the older one. It is the younger: the live `typechecker/OverloadingChecker.scala` is Sukyoung Ryu's of 2009-03-07. [history] A start on a new checker, never called:

- It gathers all functions of one name, from the component and its imports, into one set.
- It then calls three rules, named as in the specification: No Duplicates, Meet, Return Type. All three are empty (`noDuplicatesRule`, `meetRule`, `returnTypeRule`).
- For types it lists what is to come: overloading, abstract methods, getters and setters, no new functional methods. [code]

It stops with Hilburn's last commits, of 2011-09-30. [history] The live checker does each of these today. The TODO in it, names that only an `import api.{...}` brings, was built in the live checker by the revival (`9dac09d54e`). [code and history] What it has of its own is its shape: one function for each rule of the specification. Its helper `compiler/index/DummyVariableFunction.java` belongs to it, and nothing else makes one.

**15. `scala_src/useful/KindEnvWalker.scala`.** Justin Hilburn, 2009-08-21, for the desugarer of coercions (`002cc6d9e4`). A walk over the tree that keeps the static parameters in reach, `[\T\]` and the like, and forgets them when it leaves a declaration. Called for three weeks. On 2009-09-10 Scott Kilpatrick moved the question that needed it into the type checker (`595f740e8c`). [history] More in section 3.

## 3. The ideas that today's tree lacks, and where each belongs

In order of worth. [inferred]

1. **Object expressions compiled, by lifting them out.** Belongs to R-375, in the desugaring after the type checker.
   - The converter is six files, five of them only in git: `git show 9e6082f875^:ProjectFortress/src/com/sun/fortress/compiler/desugarer/ObjectExpressionVisitor.java`, and beside it `FreeNameCollector`, `FreeNameCollection`, `MutableVarRefRewriteVisitor`, `VarRefContainer`; 2,775 lines.
   - It handles constants, mutable variables, type parameters, shadowed names, exits to a label outside, and calls of the enclosing object's methods. [code and history]
   - A mutable variable that the object shares with its surroundings goes into a box, an object of its own. That is Flood's box of 2012, four years earlier.
   - It was still the team's plan at the end: "the eventual plan is to lift all object expressions to become top-level objects with generated names" (Guy Steele, 2011-12-28; `AbstractMethodChecker.scala:219`).
   - Its test programs, `ProjectFortress/tests/objectCC*.fss`, are still in the tree.
   - It read the old type checker's output, so it would serve as a design and a list of cases, not as code to put back. [inferred]
2. **One walk that knows the static parameters in reach.** Belongs to `scala_src/useful/KindEnvWalker.scala` itself. The revival wrote its lines again in `TypeHierarchyChecker.scala:78-84` and `:142-148`, and in `typechecker/OverloadingChecker.scala:675-681`; `nodes_util/TypeInstances.java` keeps a scope by hand too. The three Scala walks could extend it, once it also lets them say what they keep.
3. **A clock for each block.** Belongs to `Transaction.java`, with the repair of R-984. There a nested block misses a write that the outer block's other tasks make, because that write moves no clock (the row's notes). A clock in the outer block, which its writes move and its nested blocks watch, would show it. It would also spare unrelated blocks: today each nested commit moves the one shared clock, and every running block checks again. [inferred; nothing was tried]
4. **Assignment in parallel.** Belongs to `AssignmentAndSubscriptDesugarer.desugarAssignment`. Steele left a TODO there for half of it, and doubted the worth of the other half (`:38`). The specification says "in parallel where possible", so today's order is allowed. Small.
5. **The interpreter calls compiled functions.** Belongs between walk and the code generator. A plan in a comment, with a first step in `ClosureMaker`. Nothing in the record plans it.

**By P-210's rule** [my reading; the curator judges]:

- Stay, since the idea lives nowhere else in the tree: `DottedMethodRewriteVisitor`, `KindEnvWalker`, `AssignmentDesugarer`, `Common`.
- An unfinished start whose content is built elsewhere: `overloading/OverloadingChecker`. It may go; its shape is told above.
- May go, since the team's own later code took the place: `FValueHandle` and `TransactionRecord` (the one hint is item 3), `ReturnTypeChecker`, `LocalGetterSetterEnv`, `FortressForeignAdapter`, `HasSomeExtraState`, `ArrowTypeTail`.
- May go, never called, and no idea in them that is missing: `SParallelismAnalyzer`, `simplePrintArgs`, `simplePrintResult`, `NodeSpanEquals`, `SpanGetterVisitor`.

## 4. For the record

**Defects.**

- R-375's notes are wrong in one clause: "the desugaring that would lift an object expression into a declaration runs only under `fortress desugar` (`Shell.getObjExprDesugaring()`)". That desugaring left the tree on 2010-07-26 (`9e6082f875`). The switch stands in `Shell.java:262`, `:311` and `:1287`, and `fortress desugar` still sets it, but nothing reads it. The note should point to the converter in git and to `tests/objectCC*.fss`.
- `AssignmentDesugarer.scala:44-45`, the slip of item 4. No run shows it.

**Left over, not touched.** What the converter's removal left: `boxedRefMap`, always empty, in `compiler/Desugarer.java:118` and `DesugaringVisitor.java`, and four lines of the root `build.xml` (`:1316`, `:1359`, `:1395`, `:1439`) that exclude `ObjectExpressionVisitorJUTest`, a class that is gone (`explorations/coordinator/map/test-coverage.md:265` asks whether it ever existed: it did, to 2010-07-26).

**Decisions.** I read "the older `OverloadingChecker`" of the brief as the file under `scala_src/overloading/`, and report that it is the younger.

**For FACTS.**

- The tree holds no code that lifts an object expression into a declaration for the compiled path; the team's converter of 2008 is in git at `9e6082f875^`. Limits: walk has its own way (`interpreter/rewrite/DesugarerVisitor.java:930`). A later worker would else look for a pass behind `Shell.getObjExprDesugaring()`. Evidence: read in the code and the history, no run. Detail: section 3, item 1.
- Two nodes of the syntax tree are equal when they have the same shape, wherever they stand: `equals` and `hashCode` leave out the source position and the expression's type (`ProjectFortress/astgen/Fortress.ast:2015-2027`, `ignoreForEquals`). So a map keyed by a node confuses two like nodes, and needs an identity map. Limits: read in the code, no run. Detail: section 2, item 11.

**Commands.** `git log a874948ac --full-history --min-parents=1 --reverse -S'NAME' --name-only -- ProjectFortress` lists the commits that added or removed a use of NAME. Without `--full-history` it finds nothing for these names. Without `--min-parents=1` the conversion's 147 commits without a parent show up as if they had written every file, which `git log --follow` on a file does too.

**Rules for the skills.** `records.md` advises `git log --follow` for a file's history. For a file of 2011 or 2012 its output is mostly those 147 commits. The command above is the safe one.

**Specification.** No sentence is made false; nothing changed.

**Questions for the curator.** None beyond the reading in section 3. When R-375 is planned, its design should start from Lee's converter.
