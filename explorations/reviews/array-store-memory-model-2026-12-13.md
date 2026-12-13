<!-- Whether an unboxed array store may be read and written with plain JVM access outside a transaction, as fork 3's option 3b of `reviews/array-design-decisions-2026-12-12.md` (section 4) proposes, judged against `Specification/basic/memory-model.tex` and the sentences that it cites, with a trace of whether a compiled task's transaction can change inside a method that opens no `atomic` block. Written on 2026-12-13 by a delegated worker for the coordinator, from the tree and the record on `main` at `d29f0179f0`; read only, except one plain-Java probe of `double[]` tearing run outside the tree (section 4). What the report infers and no source or run states is marked "(inferred)". Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. Line numbers are of `main` at `d29f0179f0`. -->

# Plain access to an unboxed array store, against the memory model (fork 3, option 3b)

The question: may an unboxed store, a Java `double[]`, be read and written with plain `daload` and `dastore`, where today's boxed store uses volatile access and asks at each access whether a transaction is open? Option 3b: a compiled method that opens no `atomic` block asks once, at its start, whether its task runs inside a transaction; if not, every element access in it is plain; if so, every access goes through the transaction's slots. Accesses inside `atomic` blocks always go through the transaction.

## 1. The answer: meets, with conditions

3b meets the memory model for the three cases asked: two tasks that write different elements of one array in parallel (section 2.2), a task that writes an element that another task reads, neither inside `atomic` (section 2.3), and the visibility of an arm's writes at its join (section 2.5). It does so on four conditions:

1. **A plain access of one element must be indivisible and coherent.** The chapter asks every access to be indivisible and two accesses of certainly one location to keep their program order. The JLS promises neither for a plain `double` (§17.7, §17.4.5); its opaque access mode promises both. 64-bit HotSpot gives the first in practice: the probe of section 4 read 2,246,516,736 plain values with no split one. The condition bears only on a program that breaks the discipline (section 2.3).
2. **The settled strong atomicity must not put a step at a non-transactional write of an element, or 3b's write outside a transaction takes that step too.** The triage settled that an `atomic` block is atomic with respect to every access outside it (review-queue items 504 and 510; R-948, R-984). Today's store does not give it: its write outside a transaction is a volatile store that moves no clock (`compiler/runtimeValues/FortressArrayStore.java:55`), the mechanism of R-948. So 3b loses nothing that the store has. But a per-method question cannot carry strong atomicity, because it is about another task's transaction, which can begin at any point of the method (section 2.4).
3. **The method's question must be asked once the task is current.** In a task's `compute()`, that is after `BaseTask.setTask(this)`, or of the task object itself; off the pool's threads it must answer "no transaction", as the store's own question does (section 3.6).
4. **Inside a transaction, the slot read of a `double[]` element must stay at least an acquire read,** as `Slot.getValue`'s volatile read is today (`runtimeSystem/Transaction.java:43-46`). Plain access is for the path outside a transaction only (section 2.6).

**The code finding.** By reading, a task's transaction, read after the task is current, is the same at every point of one call of a method that opens no `atomic` block. The review's assumption ("inferred by reading; not traced in `runtimeSystem/BaseTask.java`", `reviews/array-design-decisions-2026-12-12.md:225`) holds, with two exceptions: the first instructions of a task's `compute()`, before it makes itself current, and a JVM error thrown inside `endTransaction` after it has restored the parent (section 3). The same reading shows that the answer at a method's start also holds at every access outside the `atomic` blocks of a method that opens some. No run shows these; they are read in the code.

The team's sources do not disagree on 3b. The chapter has one tension of its own, between the discipline's promise of sequential consistency and its detailed rules, but it bears on 3a and 3b alike (section 2.4, last paragraph).

## 2. The sentences that decide it

`Specification/basic/memory-model.tex`, `basic/expressions/atomic.tex` and `advanced/parallelism-locality/shared-local.tex` are the Working Draft's text unrevised (`diff` against `Specification-1.0-frozen/` prints nothing for each). The later restart's atomic section, `Documentation/Specification/Prose/Language/Expressions/atomic.tick`, holds only its heading. The chapter's own notes mark its ordering rules unfinished (`memory-model.tex:334`, `:376-379`, `:439-441`).

The chapter sets two levels (`memory-model.tex:22-29`): a discipline, under which a program "can expect sequentially consistent behavior", and detailed rules for programs outside it: "This constrains the optimizations that can be performed on Fortress programs. The remaining sections of this chapter specify the detailed memory model that Fortress programs must obey."

### 2.1 An array element is a location

`basic/evaluation/memory-ops.tex:47-49` lists mutable locations as "mutable variables and mutable fields of reference objects", without array elements. The memory model chapter treats an element as one location all the same:

- `memory-model.tex:72-75`: "statically partitioning an array among many threads need not make the array elements shared; only elements actually accessed by more than one thread are considered to be shared."
- `memory-model.tex:270-271`: "many memory operations, even reads and writes to a single field or array element, can be reordered."
- `memory-model.tex:133-136`: "any subscripting operation must be indistinguishable from accessing a single field. Thus, accessor methods and subscripting methods should provide the appearance of atomicity, as described in \secref{read-atomicity}."
- Its examples write array elements: `SpecData/examples/basic/MemModel.Aliases.f.fss` and its siblings write `x[0]` and `y[0]` of a `ZZ64[2]`.

So each element is one location, and a subscript is one indivisible access of it.

### 2.2 Two tasks write different elements of one array in parallel

The deciding sentences are the discipline and its promise:

- `memory-model.tex:69-75`: "Updates to shared mutable locations must always be performed using an \KWD{atomic} expression. A location is considered to be shared if and only if that location can be accessed by more than one thread at a time. For example, statically partitioning an array among many threads need not make the array elements shared; only elements actually accessed by more than one thread are considered to be shared."
- `memory-model.tex:65-66`: "If Fortress programmers obey the following discipline, they can expect sequentially consistent behavior from their Fortress programs".

Such a program obeys the discipline without `atomic`, and must behave sequentially consistently. On the JVM, plain stores into distinct elements of one array do not interfere. JLS §17.6, "Word Tearing": "every field and array element is considered distinct; updates to one field or element must not interact with reads or updates of any other field or element. In particular, two threads that update adjacent elements of a byte array separately must not interfere or interact and do not need synchronization to ensure sequential consistency." The writes become visible to the code after the group at the join (section 2.5). **Meets, with no condition.**

A note for option 3d: JLS §17.6 makes elements distinct, not the bits inside one element. A written bit per element kept in a packed word, set by a plain store, would lose a bit where two tasks initialise two elements of one word in parallel. A byte per element, or a compare-and-set on the word, keeps 3d within this case (inferred).

### 2.3 A task writes an element that another task reads, neither inside `atomic`

The element is shared, and it is updated outside `atomic`, so the program breaks the discipline (`memory-model.tex:69-71`), and only the detailed rules bind. These are the sentences that apply:

- `memory-model.tex:38-43`: "violations of the Fortress memory model must still respect the underlying data abstractions of the Fortress programming language. All data structures must be properly initialized before they can be read by another thread, and a program must not read values that were never written. When a program fails, it must fail gracefully by throwing an exception."
- `memory-model.tex:252-255`: "Any read or write to a location is \emph{indivisible}. In practical terms, this means that each read operation will see exactly the data written by a single write operation."
- `memory-model.tex:278-280`: "There is a single memory order which is respected in all threads." "Every read obtains the value of the immediately preceding write to the identical location in memory order."
- `memory-model.tex:282-283`: "Memory order respects dynamic program order for operations that certainly access the same location", and `:370-372`: "The simplest constraint is that accesses certainly to the same location must respect dynamic program order. Apparently disjoint accesses need not respect dynamic program order".
- `memory-model.tex:284-285` and `:372-374`: an initializing write is ordered before every other access to its location.
- `memory-model.tex:153-155`: "Accesses to fields reached via apparently disjoint object references may be reordered", and `:208-211`: "the reads may still be reordered, and if \EXP{a_{0}} is written in parallel by another thread this reordering can be observed."
- `memory-model.tex:443-454`: reads and writes that are semantically related, through a data or control dependency, respect dynamic program order.
- `basic/evaluation/parallelism.tex:95-98`: "Implicit threads need not be scheduled fairly; indeed, a Fortress implementation may choose to serialize portions of any group of implicit threads, interleaving their operations in any way it likes. For example, the following code fragment may loop forever:". The fragment, commented out of the text, is `(r := 1, while r = 0 do end)` (`SpecData/examples/basic/Eval.Thread.fss.NW`).

What these ask of one access outside `atomic`: that it be indivisible; that two accesses of certainly one location keep their order; that no value come from nowhere. They ask no order between accesses of different elements, and no time by which a write becomes visible. That is the JVM's opaque mode, not its plain mode. The class documentation of `java.lang.invoke.VarHandle` states: "Plain read (get) and write (set) accesses are guaranteed to be bitwise atomic only for references and for primitive values of at most 32 bits, and impose no observable ordering constraints with respect to threads other than the executing thread. Opaque operations are bitwise atomic and coherently ordered with respect to accesses to the same variable." Today's volatile access gives far more than the chapter asks: one order of all volatile accesses, consistent with each thread's program order.

How plain access fares against each:

- **Indivisible.** JLS §17.7: "For the purposes of the Java programming language memory model, a single write to a non-volatile long or double value is treated as two separate writes: one to each 32-bit half. This can result in a situation where a thread sees the first 32 bits of a 64-bit value from one write, and the second 32 bits from another write." A split read would break `:252-255` and `:41-42`. The JLS leaves it to the JVM ("Implementations of the Java Virtual Machine are encouraged to avoid splitting 64-bit values where possible"). The JVM of this tree, OpenJDK 25.0.5.1 (64-Bit Server VM) on x86-64, split no value in the probe of section 4. This is condition 1.
- **Coherent for certainly one location.** The JMM gives plain accesses no coherence: by happens-before consistency (JLS §17.4.5), of two plain reads in one thread, the later may see an older write than the earlier. On x86-64 the processor does not reorder reads with other reads (Intel SDM vol. 3A, "Memory Ordering in P6 and More Recent Processor Families"), so only the JIT could do it; this is not measured. Two subscripts of one array whose index expressions differ but are equal at run time may or may not be "certainly the same": the chapter defines disjointness for references and fields only (`:173-191`). This is condition 1 too.
- **No order between different elements.** Plain access reorders freely, as `:270-271` and `:370-372` allow.
- **No value from nowhere.** JLS §17.4.8's causality rules forbid out-of-thin-air reads for plain accesses, as `:443-454` does.
- **No time bound.** C2 can lift a plain load out of a loop that makes no call, so that a task spinning on an element never sees another task's write; under today's volatile load it would (inferred, no run). No sentence of the chapter promises a write's visibility in finite time, and `parallelism.tex:95-98` lets such a loop run forever. No departure.
- **A read before the initializing write** (`:38-43`, `:284-285`): a racing reader of a `double[]` sees the JVM's `0.0`, a value never written, where the boxed store raises (`FortressArrayStore.java:48`). That is fork 3's choice between 3e and 3f, not 3b's (section 2.7).

**Meets, on condition 1.**

### 2.4 The same, with the write inside `atomic`: the settled strong atomicity

A program whose update is inside `atomic` and whose read is not obeys the discipline, since only updates must be atomic (`memory-model.tex:69-70`). These sentences reach it, and also a non-atomic write that races an `atomic` block:

- `basic/expressions/atomic.tex:38-42`: "All reads and all writes which occur as part of this evaluation will appear to occur simultaneously in a single atomic step with respect to \emph{any} action performed by any thread which is dynamically outside."
- `atomic.tex:104-106`: "Note in particular that the \KWD{atomic} expression will appear atomic with respect to reads and writes of \EXP{a_i} and \VAR{sum} that do not occur in \KWD{atomic} expressions."
- `memory-model.tex:391-399`: an `atomic` expression with a conflicting peer access is effective, and "For an effective \KWD{atomic} expression, every peer access must either be a \emph{predecessor} or a \emph{successor}. A predecessor must occur before every constituent and every descendant in memory order. A successor must occur after every constituent and every ancestor in memory order."

The record settles the reading. Review-queue items 504 and 510 (`explorations/coordinator/review-queue.md:546`, `:549`): "an `atomic` block, nested or not, is atomic with respect to every access outside it, inside `atomic` or not, by `Specification/basic/expressions/atomic.tex:38-41` and `:72-75` and `Specification/basic/memory-model.tex:391-399`; which way builds it is the repair's design, with its cost measured." The repair is not built. R-948 measured the gap on a variable: "a block that reads `x` twice while another task assigns `x` without `atomic` sees two values in 2,405 to 2,994 of 3,000 blocks"; R-984 is its nested twin. The way is held for the curator: "the specification's shared and local objects or the sequence lock at plain writes" (`explorations/coordinator/CLIMB-BATCH-39.md:776`).

The same mechanism holds for an element of today's store, read in the code: outside a transaction, `put` is a volatile store (`FortressArrayStore.java:55`) that neither takes nor moves the global lock (`runtimeSystem/Transaction.java:83`). A transaction validates only once that lock has moved (`:235-236`), and a transaction that wrote nothing returns from its commit unvalidated (`:304-305`). R-948's claim, which names no kind of location, covers it; no run shows it for an element.

What 3b changes:

- **Reads outside a transaction need nothing from the repair.** A commit writes each element once (`Transaction.java:332-338`). So an indivisible read sees the old or the new value, and is then a predecessor or a successor of the block. The detailed rules order no two reads of different elements. So a plain read meets `:391-399`, on condition 1.
- **Writes outside a transaction do need it.** A plain write that lands between a block's read of an element and its commit's write of that element is neither a predecessor nor a successor: the update is lost. Only a step taken at the write can prevent that; the commit cannot. The block that the write must respect is another task's, and it can begin at any point of the writer's method. So a question asked once at the method's start cannot carry the step (inferred; the STM literature's strong atomicity puts a barrier at non-transactional accesses and removes it where an analysis proves the data thread-local or never touched in a transaction: Shpeisman and others, "Enforcing Isolation and Ordering in STM", PLDI 2007). Whatever step the repair puts at a non-transactional write of an element, 3b's write outside a transaction must take as well. A bare `dastore` stays correct only where the repair adds no step. Under the specification's shared and local objects, that is a local array: "A local object may be accessed more cheaply than a shared object, particularly in the case of atomic reads and writes" (`advanced/parallelism-locality/shared-local.tex:21-23`). An array that more than one running thread reaches "must be shared" (`:41-42`), as is every array written by the arms of a parallel loop (inferred). This is condition 2. 3a meets it no better: its volatile write takes no step either.
- Neither microGPT's three programs, their vocabularies, nor `Library/FortressLibrary.fss` opens an `atomic` block (grep for the word `atomic`: no hit in `explorations/run-c4/src/`, `explorations/apl/mg/`, `explorations/run-c5/fable/src/` or `explorations/run-c5/fable/lib/`; in the library only a string and two comments, `:2136`, `:3179`, `:3311`). So for the model program, 3b's question always answers "no transaction".

**The chapter's own tension.** Take a program whose `atomic` block writes two elements, while another task reads both without `atomic`. It obeys the discipline, so `:65-66` and `:272-274` promise it sequential consistency. Yet the detailed rules let the reader see one new and one old value: each read is separately a predecessor or a successor, and nothing orders two reads of different elements. Today's runtime lets it happen under 3a: the commit stores the elements one by one, in the order of a `Hashtable` (`Transaction.java:332-338`), and a volatile read outside the transaction can fall between two of them. 3b adds the JVM's freedom to reorder the reader's two plain reads. The tension is between two sentences of one chapter, whose rules the team marked unfinished (`:376-379`, `:439-441`). It does not separate 3a from 3b.

### 2.5 The visibility of an arm's writes at its join

The deciding sentences:

- `basic/evaluation/parallelism.tex:89-91`: "Implicit threads run fork-join style: all threads in a group are created together, and they all must complete before the group as a whole completes."
- `memory-model.tex:298-299`: "there is an ordering dependency among threads when a thread starts or must be complete."
- `memory-model.tex:330-336`: no order in dynamic program order among the threads of a group; "These subexpressions are ordered with respect to expressions which precede or succeed the group." The team put the note "Ugh, this is bogus:" (`:334`) before that sentence.
- `memory-model.tex:338-341` (a call's body after its arguments, the call after its body), `:354-356` (an iteration after the generator expressions), with `:282-283` and `:370-372`, which carry dynamic program order into memory order for accesses of certainly one location.
- `memory-model.tex:420-424` gives the same for `spawn`, which the compiled path does not compile: `Thread`'s methods raise "spawn is not compiled yet" (`nativeHelpers/runtime.java:33`, `:53-69`).

So a read after the group, of an element that an arm wrote through certainly the same reference, must see that write or a later one. The compiled runtime gives this for plain writes:

- Every arm that a group forks is joined before the code after the group: `joinOrRun` for each arm (`compiler/codegen/CodeGen.java:2791`). Where the group completes abruptly, `joinIfForked` waits for each forked arm (`:2592`), after `unforkIfNotStarted` has taken back, in a JVM error, an arm not yet started (`:2583`).
- A joined arm's writes happen before the joiner's next action. `ForkJoinTask`'s completion state is a volatile field: `javap -p java.util.concurrent.ForkJoinTask` on JDK 25 prints `volatile int status;`. `join` and `quietlyJoin` wait on it, and java.util.concurrent's "Memory Consistency Properties" give a `Future`'s computation happens-before to the retrieval of its result. An arm run in place, in `joinOrRun`'s unforked branch (`runtimeSystem/BaseTask.java:267-285`) or as an arm in line (`CodeGen.java:2622-2649`), runs on the joiner's thread, in program order.
- Writes before the fork are visible to the arm: actions before a task's submission to an executor happen before its execution (the same "Memory Consistency Properties"). `forkIfProfitable` forks into the pool, or hands the task to it through `execute` off the pool (`BaseTask.java:155-163`, `:255-263`).

**Meets, with no condition.**

### 2.6 Inside a transaction

`atomic.tex:77-81`: "Implicit threads may be created dynamically within an \KWD{atomic} expression. These implicit threads will complete before the \KWD{atomic} expression itself does so. The implicit threads may run in parallel, and will see one another's writes". A task made inside a transaction takes its parent's transaction (`BaseTask.java:86`), and so does the stand-in of an arm in line (`:194`). Under 3b, such an arm's question answers "in a transaction" (condition 3), and its accesses go through the shared read and write sets, as today.

The slot read of a `double[]` element, which the review counts as one rung for 3a and 3b alike, must keep at least an acquire read. `TXReadLocation` reads the value, then checks that the global lock has not moved (`Transaction.java:239-242`). That is a sequence lock's validation, and under the JMM a plain read placed before a volatile read may be performed after it (the "roach motel"; H.-J. Boehm, "Can Seqlocks Get Along With Programming Language Memory Models?", MSPC 2012). So a plain slot read could pass validation with a value from a commit that began after the check (inferred). `Slot.getValue` reads with `getVolatile` today (`Transaction.java:43-46`). This is condition 4.

### 2.7 Sentences of the chapter that bear on fork 3's other options

The review weighs 3c to 3f as changing "only what a program that breaks the specification's own rule sees", the rule of `advanced/parallelism-locality/arrays-distributed.tex:71`. The chapter's first principle says what such a program must see: "a program must not read values that were never written. When a program fails, it must fail gracefully by throwing an exception" (`memory-model.tex:41-43`). A read of an unwritten element that answers `0.0` (3e) reads a value never written. A read that raises (3f, and today's boxed store, `FortressArrayStore.java:48`) fails by an exception. `memory-ops.tex:15` notes that the team's check for an initializing write was not built, and the footnote of `arrays-distributed.tex:71` says that the implementation of the day signalled a fatal error.

## 3. The code: can a task's transaction change inside a method that opens no `atomic` block?

### 3.1 Where the transaction lives

The transaction is a field of the task (`runtimeSystem/BaseTask.java:47`). The worker thread holds its current task in a volatile field (`runtimeSystem/FortressTaskRunner.java:19`). The store asks for the transaction through it: `BaseTask.getCurrentTransaction()` answers `ftr.getTask().transaction()` (`BaseTask.java:357-363`), and the store asks only on a `FortressTaskRunner` thread (`FortressArrayStore.java:35-37`). So the answer at an access depends on two things: which task is current, and what that task's field holds.

### 3.2 Every write of the field

In `runtimeSystem/`, `compiler/` and `nativeHelpers/` (grep of `setTransaction(` and `transaction =`), the field is written at six places:

- the primordial task's constructor sets null (`BaseTask.java:72`);
- a task's constructor copies its parent's (`:86`);
- the stand-in of an arm in line copies the current task's (`:194`);
- `startTransaction` sets a new transaction, with the current one as parent (`:321-323`);
- `endTransaction` sets the parent back after the commit (`:333-334`);
- `leaveTransaction` sets the parent back first, before it returns or throws (`:418`).

The three transaction calls are emitted only by the code of an `atomic` block (`compiler/codegen/CodeGen.java:2945`, `:2965`, `:2982`); the unit test `compiler/runtimeValues/ArrayStoreJUTest` calls them too. No library or Scala code names `BaseTask` or `setTransaction`. In a method that opens no `atomic` block, therefore, the field changes only while a callee, or a task that the method makes, runs a block.

### 3.3 A callee's block leaves the field as it found it, on every way out

The block's code (`CodeGen.java:2955-2990`) is laid out as follows. `startTransaction` runs, then the body and `endTransaction`, between the labels `start` and `end`. One exception-table entry, of every type (`:2976`, `visitTryCatchBlock(start, end, handler, null)`), sends whatever the body or the commit throws to `leaveTransaction`. On a normal end, `endTransaction` restores the parent (`BaseTask.java:334`). On a throw, `leaveTransaction` restores it first (`:418`). Then it either returns for a retry, which starts again at `startTransaction` (`CodeGen.java:2962`, `:2986`), or throws on. An `exit` out of the block is a `LabelExit` and takes the same handler (`BaseTask.java:419-425`). An abort that names an ancestor is thrown on after the restore (`:433-438`). That abort leaves the caller's method too, which then makes no further access. So when control comes back to the caller's code, by a return or by a throw it catches, the field holds what it held at the call.

### 3.4 The current task comes back after every join, in-line arm and help

A generated `compute()` makes its task current and never restores the previous one (`BaseTask.java:268-272`, `:291-297`). Every place where other tasks can run on the method's thread saves and restores the current task:

- `joinOrRun`, in both branches: running an unforked arm in place, and `join()` that helps by running queued tasks (`BaseTask.java:265-314`, `finally` at `:281` and `:308`);
- `joinIfForked` (`:117-131`, `finally` at `:126`);
- an arm in line, by `enterArmInLine` and `leaveArmInLine` on every way out of the arm (`CodeGen.java:2640`, `:2644`, handler entry `:2647`).

An arm that holds a `try`, a `label`, an `atomic` block or `tryatomic` never runs in line (`mayRunInLine`, `CodeGen.java:2657-2670`). So no `atomic` block is copied into a method as an in-line arm's code. A JVM frame does not move between threads, so the method's code always runs on the thread whose current task it set or found.

### 3.5 Tasks that the method makes

A task made by the method copies the current task's transaction when it is constructed (`BaseTask.java:86`), at the group's start (`CodeGen.java:2759-2763`). The stand-in of an arm in line copies it at the join (`BaseTask.java:194`, `:238-245`). Between the two, arm 0 runs in the method itself (`CodeGen.java:2772-2774`); if it opened an `atomic` block, the method would open one, and 3b would not apply. Such a task's own `atomic` block writes its own field (`startTransaction` takes the current task, `BaseTask.java:318-323`), never its parent's. A task made inside a transaction is joined before the block ends (section 2.5), so a task never outlives the transaction that it holds. `spawn` is not compiled (section 2.5), so no explicit thread can outlive one either.

### 3.6 What follows, and the two exceptions

So the task's transaction, read once the task is current, is the same at every point of one call of a method that opens no `atomic` block. More precisely, it holds at every point of a method outside its own `atomic` blocks, since each block restores the field on every way out (section 3.3). The two exceptions:

- **The entry of `compute()`.** A task class's `compute()` begins with `ALOAD this; INVOKESTATIC BaseTask.setTask` (`CodeGen.java:6855-6859`), then the arm's code (`:6863`). The program's root task does the same (`CodeGen.java:749-750`). Before that call, the current task is another one. When the pool runs a stolen task, that is the task the worker last ran, whose field may still name a transaction that has ended. During a help inside `join`, it is the joiner's task. So a question hoisted to the first instruction of `compute()` can answer for the wrong task. The question must come after `setTask(this)`, or read `this`'s own field, which the constructor set (`BaseTask.java:86`). Today's store is safe here, because it asks at each access, after `setTask`.
- **A JVM error inside `endTransaction`.** `endTransaction` restores the parent (`BaseTask.java:334`), then calls `ftr.recordEndTransaction()` (`:336`). This call still lies inside the block's handler range. A `VirtualMachineError` thrown there, such as a `StackOverflowError`, reaches `leaveTransaction` with the parent already restored, and it sets the grandparent (`:418`). This touches 3a and 3b alike, and matters only to a program that goes on after a JVM error. No run shows it.

What 3b's question must therefore be:

- asked after the task is current;
- "no transaction" on a thread that is not a `FortressTaskRunner`, as `FortressArrayStore.java:36` answers;
- asked in a method whose bytecode holds no `atomic` block of its own, and none inlined into it by a pass. A pass that copies a callee's code into a caller must not carry the callee's hoisted answer across a block of the caller (inferred).

The review's estimate that slice 3's kernel "asked once per product this way" is the review's; this report did not read that kernel.

## 4. The probe: does a plain `double` store split on this JVM?

A plain Java program, outside the tree. Two writer threads store one of two 64-bit patterns, `0x1111111111111111` and `0x2222222222222222`, into every element of a shared `double[1024]`, with plain stores in a loop that C2 may vectorise. Two reader threads load every element with plain loads and count each value whose bits are neither pattern. The run lasted 8 s, after a `javac` of the file below.

    java -cp <dir> Tear 8000
    reads=2246516736 torn=0

The machine: 4 CPUs, Intel Xeon Processor @ 2.30GHz, cpu family 6, model 173, cpu MHz 2300.000, AVX2 and AVX-512F, booted 2026-12-13 19:56:00, load 0.76 at the start; OpenJDK 25.0.5.1 (64-Bit Server VM), x86-64. It is a count, not a timing. It shows no split on this JVM and machine. It cannot prove that none occurs, and it says nothing of other JVMs, which the JLS lets split.

The program:

    public class Tear {
        static final long A = 0x1111111111111111L, B = 0x2222222222222222L;
        static final double DA = Double.longBitsToDouble(A), DB = Double.longBitsToDouble(B);
        static final double[] arr = new double[1024];
        static volatile boolean stop = false;
        public static void main(String[] args) throws Exception {
            long ms = Long.parseLong(args[0]);
            java.util.Arrays.fill(arr, DA);
            Thread[] ws = new Thread[2];
            for (int w = 0; w < 2; w++) {
                final int id = w;
                ws[w] = new Thread(() -> {
                    boolean flip = id == 0;
                    while (!stop) {
                        double v = flip ? DA : DB;
                        for (int j = 0; j < arr.length; j++) arr[j] = v;
                        flip = !flip;
                    }
                });
            }
            final long[] reads = new long[2], torn = new long[2];
            Thread[] rs = new Thread[2];
            for (int r = 0; r < 2; r++) {
                final int id = r;
                rs[r] = new Thread(() -> {
                    long n = 0, t = 0;
                    while (!stop) {
                        for (int j = 0; j < arr.length; j++) {
                            long bits = Double.doubleToRawLongBits(arr[j]);
                            if (bits != A && bits != B) t++;
                        }
                        n += arr.length;
                    }
                    reads[id] = n; torn[id] = t;
                });
            }
            for (Thread t : ws) t.start();
            for (Thread t : rs) t.start();
            Thread.sleep(ms);
            stop = true;
            for (Thread t : ws) t.join();
            for (Thread t : rs) t.join();
            System.out.println("reads=" + (reads[0] + reads[1]) + " torn=" + (torn[0] + torn[1]));
        }
    }

## 5. For the report

**Defects.**

- **Strong atomicity, for an array element.** Today's store writes an element outside a transaction with a volatile store that neither takes nor moves the global lock (`compiler/runtimeValues/FortressArrayStore.java:55`; `runtimeSystem/Transaction.java:83`, `:235-236`, `:304-305`). This is R-948's mechanism. R-948's claim covers it; no run shows it for an element. No new row.
- **A JVM error inside `endTransaction`.** `BaseTask.java:334-336` with `:418`: a JVM error thrown after the parent is restored makes `leaveTransaction` restore the grandparent. No run shows it.

**Sentences of the specification made false.** None: nothing was changed.

**Decisions.**

- I read "a task that writes an element another task reads without `atomic`" as both accesses outside `atomic` (section 2.3). I also answered the case with the write inside `atomic`, which the settled strong atomicity reaches (section 2.4).
- For a program outside the discipline, I took the chapter's detailed rules (`memory-model.tex:26-29`) as what an implementation must meet. For a program inside it, I took the promise of `:65-66`.
- I judged plain access against what the JLS promises, and gave HotSpot's practice and the probe apart. No decision of the curator covers which of the two "meets" may rest on; this is question 1 below.
- I added no INDEX line, because the brief says to commit only this file. The line for INDEX, for whoever adds it: "- `explorations/reviews/array-store-memory-model-2026-12-13.md`: Whether an unboxed array store may be read and written with plain JVM access outside a transaction, as fork 3's option 3b of `reviews/array-design-decisions-2026-12-12.md` (section 4) proposes, judged against `Specification/basic/memory-model.tex` and the sentences that it cites, with a trace of whether a compiled task's transaction can change inside a method that opens no `atomic` block."

**For FACTS.**

- **A compiled task's transaction, read once the task is current, is the same at every point of a method outside that method's own `atomic` blocks.** The field is written only at the six places of section 3.2. Every `atomic` block restores it on every way out (section 3.3). Every join, in-line arm and help restores the current task (section 3.4).
  - Limits: the entry of a task's `compute()` before `setTask(this)`, and a JVM error inside `endTransaction` (section 3.6).
  - The choice a later worker would get wrong without it: a hoisted transaction question placed at the first instruction of `compute()` answers for another task.
  - Evidence: read in the code; no run shows it.
  - Detail: section 3.
- **On OpenJDK 25.0.5.1, 64-bit Server VM, x86-64, plain stores and loads of a shared `double[]` split no value: 0 of 2,246,516,736 reads.** It covers writes made by a plain loop.
  - Limits: one run of 8 s on one machine; it proves no absence; the JLS (§17.7) permits a split.
  - Evidence: measured; the machine and the program are in section 4.

**Commands.**

- `javap -p java.util.concurrent.ForkJoinTask | grep status`: shows that the JDK's task completion field is volatile.
- The probe of section 4: `javac Tear.java && java -cp <dir> Tear 8000`.

**Rules for the skills.** In this container, `/usr/lib/jvm/java-25-openjdk-amd64/lib/src.zip` is a link to `../../openjdk-25/src.zip`, which does not exist. So the JDK's sources cannot be read; read a JDK class's shape with `javap -p`.

**Questions for the curator (decisions not taken).**

1. **Outside a transaction, plain access or opaque access for a `double[]` element?**
   - Sources: `Specification/basic/memory-model.tex` (copyright 2009, the Working Draft's text unrevised), against JLS §17.7 and the `VarHandle` documentation.
   - (a) Plain `daload` and `dastore`. This rests condition 1 on 64-bit HotSpot's practice, which the JLS does not promise. It keeps what the probes measured: Lp's 11 to 14 % (F-498), and the range-check removal that the sized-bounds probe found only with plain access (`reviews/array-design-decisions-2026-12-12.md:336`).
   - (b) `VarHandle` opaque access. The JLS's own words then give what the chapter asks of an access outside `atomic`. Its cost in C2's loops is not measured: whether C2 vectorises opaque accesses or removes range checks around them is not known here.
   - Neither keeps today's behaviour, which is volatile access.
   - The team's sources do not disagree; the choice is of the JVM mapping. It touches one area and can be undone, so the rung that builds 3b could make it, unless the coordinator holds otherwise.
2. **3b's writes against the strong-atomicity repair.**
   - The way for items 504 and 510 waits for the curator's word (`explorations/coordinator/CLIMB-BATCH-39.md:776`).
   - (a) Build 3b's plain write now. The repair then adds its step at non-transactional writes of shared elements, as it must at today's volatile writes.
   - (b) Choose the repair's way first. Then 3b's write outside a transaction is built once, with that step or without it.
   - Today's behaviour (3a) takes no step at such a write either, so neither order keeps more of the specification than today. Only (b) avoids building the write path twice.
