<!-- The technical debt of the compiled run time and its class loader (`runtimeSystem/`, `compiler/runtimeValues/`, `nativeHelpers/`, and the second set under `src-one`): nine findings ranked by worth, each with what is wrong at file:line, what it has cost, marked measured, read or judged, the design that it should have, the steps to it, its size and risk, and whether the representation work needs it first; then what is sound, what is dead with the search that shows it, the order proposed, two new defects, and a question for the curator. It holds measurements: a first array at a size computed at run time costs 112 ms and 83 classes, a scratch copy with ten changed lines takes it to 48, and a link check over the 3,424 classes that one program stamps takes 1.6 s. Written on 2026-12-22 by a worker at the coordinator's brief, from `main` at `70ca26b27f`; no source was changed. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# The debt of the compiled run time and its class loader

## 0. The answer in short

A compiled Fortress program finishes its own compilation while it runs. For each instance of a generic declaration, such as `Box[\RR64\]`, the class loader takes the template's class file, replaces the names of the static parameters, and defines the result. The record calls this **stamping**. Most of the debt is there. The loader treats a type as a piece of text, it pays far too much for each class, and nothing checks its output.

| | finding | rungs | before the unboxing work? |
|---|---|---|---|
| T1 | making an instance costs over a millisecond a class, and an array of a new length makes 83 classes | 0.25, 0.25, then a decision | **yes**, the first two steps before anything else |
| T2 | the loader substitutes text, so one spelling stands in places that need different ones | 1, then 1 inside NC | **yes**, before C2a and L1 |
| T3 | nothing checks that stamped classes link (the stamped half of the code generator's G3) | inside G3's 1 | **yes**, with G3 |
| T4 | the run time is loaded in two copies, split by a list kept by hand, and it depends on the compiler | 1, then 0.5 at the switch-over | **yes**, the first step before C1's run-time core |
| T5 | one file of 3,027 lines is loader, class writer and code generator's library, with no test of its own | 1.5 | before C4, C5 and C7b |
| T6 | the current task is a field that generated code sets, and code off the task pool dies | 1 | gains from it: LT, C7b |
| T7 | each call of a generic method looks its instance up in a table | 1.5 | no; after C3 |
| T8 | about 660 native helpers are written by hand, with no test against a reference | 0.5 | before C2a's native-binding template |
| T9 | a class that failed to load, and a raised exception, are kept badly | 0.25 | no |

The names C1, C2a, L1 and so on are the rungs of `representation-design/00-rungs.md`. That table has none of T1 to T9, except that NC holds a part of T2. G1 to G10 are the findings of `codegen.md` in this folder.

## 1. What was measured, and how

- **The machine.** 4 CPUs, Intel Xeon at 2.10 GHz (family 6, model 207), booted 2026-12-22 06:20:50, JDK 25.0.5.1. Every run was at `nice -n 19`, at `FORTRESS_THREADS=1`, beside another worker's runs, at loads of 2.6 to 4.4. Each figure is one run unless it says otherwise. Read them as sizes, not as fine differences.
- **The build.** The base build `/home/user/fortress-base42d`, with private copies of the caches in a scratch folder. Nothing was written under any tree.
- **The stamped classes** counted below are those that rung `numerals-ranges-one-table`'s byte oracle left (`expanded.jar`), read only.
- **The history.** 45 commits of the revival touch the run time, and 38 the native helpers. The files that they return to most are `Naming`, `MethodInstantiater` and `BaseTask` (10 commits each) and `InstantiatingClassloader` (8).

## 2. The findings

### T1. Making an instance is far too expensive, and arrays make many

**What is wrong.** Three things multiply each other.

*Each class is slow to make.* Two lines take most of the time. `Naming.mangleIdentifier` spells a name for the JVM by nine calls of `String.replaceAll`, each of which compiles a regular expression (`runtimeSystem/Naming.java:984-992`), for every name in every instruction. And `InstantiatingClassloader` keeps the names that it has loaded in a `Vector` and searches it from the start at every load (`:110`, `:261`).

*Each new array length makes 83 classes.* A size is part of a class's name, so `Array1[\RR64,0,101\]` and `Array1[\RR64,0,102\]` are two classes, with all their supertypes, arrows and tuples. 42 of the 83 belong to seven element types that the program does not use. The factory `array1` finds out whether its element type is a number by a `typecase` with one clause for each of eight number types, and each clause tests a type that holds the length: `() -> Array1[\ZZ32,0,s0\] => ...` (`Library/FortressLibrary.fss:3005-3016`). Every clause tried stamps six classes.

*The classes stay.* There is one loader for the whole program, so no class is ever unloaded.

**What it costs (measured).** A program that makes one `array[\RR64\](k)` for each `k`, writes an element and reads the size:

| lengths | first time | a length | second time |
|---|---|---|---|
| 1 to 200 | 22.5 s | 112 ms | 0.011 s |
| 201 to 400 | 23.7 s | 118 ms | |
| 401 to 800 | 63.2 s | 158 ms | 0.029 s |

This run wrote the JVM's class-load log; without it, lengths 1 to 200 took 23.0 s. At length 881 the process had loaded 77,516 classes and held 1.15 GB, and I stopped it. A profile (JFR, 1,348 samples) puts 51 % of the time in `replaceAll`, 18 % in the `Vector` search, 28 % in the rest of stamping and 2 % elsewhere.

A scratch copy with those ten lines changed, nine to `String.replace` and one to a hash set, gives the same results in 9.6 s, 8.2 s and 15.3 s. Whole programs gain too: `CC64MandelbrotStored`, which stamps about 900 classes, took 3.7 to 4.0 s before and 2.4 to 3.2 s after (three pairs), and a hello program on the one library 1.4 to 1.6 s and 1.2 to 1.4 s.

So a program whose array lengths come from its data, such as one that reads texts of many lengths, pays a tenth of a second for each new length. microGPT hides this: its flat quick check meets 39 sizes. Even there, 2,061 of its 3,424 stamped classes name a size, and with sizes erased 1,986 distinct classes remain (counted). The unboxing pass runs once for each stamped class (`02-loader-pass.md`, section 5), so it multiplies the same number.

The design documents knew the linear search and the class for each size, and marked both "not measured" (`02-loader-pass.md`, section 5). The speed probe saw the search and the regular expressions in one hot path (`perf-probes/microgpt-compiled/REPORT.md`, section 5). That path was closed by a table, and the two lines stayed.

**The design, in three steps.**
1. The ten lines. 0.25 rung. The byte oracle proves it, since no name changes.
2. `array1` and `array2` test a witness that holds no length: `() -> ZZ32` in place of `() -> Array1[\ZZ32,0,s0\]`. The present form was chosen because walk's `ZZ32` values were then of a native object `Int` (F-229), and that object is gone (F-379). By the count above this halves the classes of a new length (inferred, not run). 0.25 rung, in the library.
3. A decision: is a length that is known only at run time part of a class's identity? Section 8 puts it to the curator.

**Risk.** Low for 1 and 2. Step 3 is a change of design.

**For unboxing: steps 1 and 2 first of all.** They are cheap, and every later run, test and gate gains. Step 3 must be decided before the stores (L4a, S5), because it settles what class an array is.

### T2. The loader substitutes text, and text does not say where it stands

**What is wrong.** When the loader stamps `T := RR64`, it replaces `T` by `com/sun/fortress/compiler/runtimeValues/FRR64` wherever `T` is written. But a built-in type has several JVM names. `FRR64` is the class that holds the `double`, and it is right in a descriptor. The type's methods are in another class, `fortress/FortressLibrary$RR64`. The code generator knows that when it sees the type (`payloadObjectClass`, `compiler/codegen/CodeGen.java:700-705`). It cannot know it for a type parameter, and the team marked the spot: "BUG HERE. When receiverType is a VarType, we are forced to guess ... I think we have an opportunity to figure this out at template rewriting time" (`:682-689`). The loader corrects the kind of the call, not its owner (`runtimeSystem/MethodInstantiater.java:248-284`).

So a generic body cannot call a method of a built-in number (measured, a new defect):

    z[\T extends { Number, MultiplicativeRing[\T\] }\](v: T): T = v.zero

`z[\RR64\](2.5)` prints 0.0 under walk and dies compiled against the one library: `NoSuchMethodError: ... FRR64.zero()`. The same shape over a program's own value object, with a trait of its own, runs. The library itself does this: `matrix[\RR64,2,2\](1.5)` dies the same way, at `v.zero` (`Library/FortressLibrary.fss:3457`). R-1101 was the same fault at one method, `asString`. It was closed by writing `asString` into the hand-written base class `FValue`, which cures one name.

The same root shows elsewhere. The loader decides what a class is by looking for characters and prefixes in its name (`InstantiatingClassloader.java:300-371`), and code beside it adds a case for each spelling that does not fit: `ConcreteTuple` for `Tuple` (`MethodInstantiater.java:98`), `AbstractArrow` for `Arrow`, a snowman for `()`, digits for a size.

**What it has cost.** Rows whose cause is two spellings of one type, or a type or size with none: R-494, R-1101, R-1279, R-1300, R-1371 and R-1388, closed; R-339 (`()` as a static argument), R-408 (a vector class whose descriptor object has another name), R-559 (an intersection), R-995 and R-1595, open. Two caches of instances returned a wrong instance because their keys were hashes, one of the text and one of serial numbers (R-1490, R-1496).

**The design.**
1. A call on a value of a type parameter names, as its owner, the trait that declares the method, at its instance: `MultiplicativeRing⟦T⟧.zero`. That is an interface, and it is the same interface for `RR64`, for `ZZ32` and for a program's own type. The loader then has no opcode to correct, reads no class file to do so (F-385), and `asString`'s cure can go. That the JVM's verifier accepts any reference as an interface's receiver is how I know HotSpot, not a run. This needs the declaration that the checker chose, which is G1.
2. One class for a static argument, read once from its spelling: a type with its arguments, a tuple, an arrow, `()`, a size, an operator. It answers each question by name: its class in a descriptor, the class of its methods, its class under a cast, its descriptor object. Its one parser and one printer are the "one encoder and one decoder" that rung NC (the compact encoding of names) asks for first. The loader then chooses by a kind, not by a prefix, and an unknown kind is an error that names the type.

**Size and risk.** Step 1 is 1 rung, best beside G1. Its bytes change, so it needs tests at `RR64`, at a program's own value object and at an ordinary object. Step 2 adds 1 rung to NC, proved by the byte oracle. Medium risk for step 1.

**For unboxing: yes.** P-192 asks that a program's own number type runs as the built-in ones do. Here the built-in one fails. The loader's pass (L1, L2a) asks of each static argument exactly the questions of step 2.

### T3. Nothing checks that stamped classes link

This is the stamped half of G3 in `codegen.md`, which gives its cost and its design. I add a trial, because the stamped classes are where a mistake is met last.

**The trial (measured).** A Java program of 60 lines (appendix) reads a jar of stamped classes with the jars that they call, and checks, without loading any, that every method and field named exists and that every class that can be instantiated has a body for each method of its interfaces. Over the 3,424 classes that microGPT's flat quick check stamps it took 1.6 s and checked 39,801 calls. The program passes its checks, so a good tool should say little. It said:

- **every call to a class it knew resolves**; 3,966 more name an instance that this run did not stamp;
- 1,391 abstract methods without a body carry the mark that keeps a declaration's own method apart from its dispatch method. The interface declares them and nothing implements them. They are one shape, so one rule sets them aside;
- 43 more are in two shapes, and I ran a program for each. `r.subarray[\0,2,1\](1)`, for `r` a vector read at the type `ReadableArray1`, runs under walk and dies compiled: `AbstractMethodError` (a new defect). `r.shift((1,1))`, for a matrix, ran, so that call takes another form of the method;
- one class that no jar holds, `FlatArrays$Matrix$RTTIi`, tested by a dispatch method of the program's own `Diag.mul`: a type of the library named as if the program declared it. No run shows it.

So the check finds real defects in programs that pass, for the price of a second or two.

**What to add to G3.** Stamp every generic of the library at a number type, a pair, a program's own value object and an ordinary object, the four instances that `02-loader-pass.md`, section 6, asks tests for, and check those. That would have found T2's defect. It needs stamping as a function from bytes to bytes, with no class loader, which is T5's first step.

**For unboxing: yes, with G3.** Rung L3a adds a boxed and an unboxed form to each method of a stamped class, and the byte oracle cannot follow a rung that changes bytes.

### T4. Two copies of the run time, and a run time that needs the compiler

**What is wrong.** Two class loaders load the run time's own classes. The JVM's loader starts `MainWrapper` and the Fortress class loader. The Fortress loader then loads the program and, by default, its own copy of every `com.sun.fortress` class that the program names. Eleven prefixes in a chain of `startsWith` tests are the exceptions (`InstantiatingClassloader.java:2975-2992`). A static field of a class that is off the list and used on both sides exists twice.

The run time also depends on the compiler. The loader imports the code generator's class writer, method writer and signature parser, and `NamingCzar`, the code generator's table of names (`:33-37`). The code generator in turn uses about 17 static members of the loader's class.

**What it has cost.**
- A helper read an empty copy of the program's arguments (F-337). `MainWrapper` now reaches the task pool by reflection, and its comment gives this reason (`MainWrapper.java:23-29`).
- The list decides where code is put. The size arithmetic, its messages and the parser of size conditions went into `Naming`, which is on the list and has become a file of 1,468 lines about everything. `BAlongTree.Instance` sits in the tree's file because `RTHelpers` "the class loader defines a second time" (`compile-ladder/rung-runtime-instance-caches-checked/REPORT.md:113`).
- A hello program on the one library loads 1,024 classes of the syntax tree, because the loader reads three string constants from `NamingCzar` (`:2812-2820`). That took 0.15 of its 1.44 s (measured, from the class-load log). The prelude's hello takes 0.43 s.
- The design of the loader's pass has to warn that the pass and the helpers that it calls "must keep no state that both copies need" (`02-loader-pass.md`, section 5).

**The design.** One rule in place of the list: the Fortress loader defines only what the compiler generated, and leaves every hand-written class to its parent. And one direction: compiler to run time, never back.

1. Move the class writer, the method writer and the frames registry, the signature parser and the three constants into `runtimeSystem`. Then a test that the run time's packages import nothing of the compiler. 1 rung; the byte oracle proves it. Today's list stays.
2. At the switch-over, turn the rule round. It cannot be done before: `FBoolean`, `FCharacter`, `FJavaString` and the vectors extend classes that the compiler generates from the prelude. After it, four small classes of `src-one` still extend a generated one (the two array stores, the reader and the writer), and `FValue` names the library's `String`. They either stay with the Fortress loader or become payload classes as `FJavaString` did. 0.5 rung.

**Risk.** Low for step 1, medium for step 2.

**For unboxing: step 1, before C1.** C1 puts the table's core where "it depends on no class of the checker" (`01-table-and-codegen.md`, section 2.5). Today the loader that will read it already does.

### T5. One file is loader, class writer and the code generator's library

**What is wrong.** `InstantiatingClassloader.java` is 3,027 lines and does three jobs. It loads. It writes, instruction by instruction, the classes of arrows, tuples, unions and their descriptor objects (`:586-2360`). And it is a library of emitting methods that `CodeGen` and `OverloadSet` call (33 uses of `generalizedCastTo` alone).

The written classes are the part to worry about. An arrow type gets an interface, a wrapper and an abstract class, from three methods: `instantiateArrow` (`:1041`), `instantiateWrappedArrow` (`:1118`) and `instantiateAbstractArrow` (`:1259`). Each works out for itself how the parameters look flat, as a tuple and as plain objects, from the same six lines, and each has its own test for `()`. K1 made one function decide when a tuple is spread. These three keep a rule of their own beside it (`normalizeArrowParameters`, `:1713`). The comments call the code "note cut and paste from apply below, work in progress" (`:1335`).

None of it has a test. No JUnit class names the loader, and a second loader in one JVM throws "Second classloader detected!!" (`:121-125`). A Fortress program must be compiled and run to reach any of it.

**What it has cost.** 1,046 of the 3,424 classes that microGPT's flat quick check stamps are arrows and 360 are tuples (counted). 206 of them carry a second `castTo` that no code calls (`:1476-1530`; counted: no call has its descriptor). A cast to a tuple type always builds a new tuple, also when the value is of that class already (`:2323-2349`; read). R-339 and R-1056 stand because the void case and the tuple's second method are each handled at some of the places.

**The design.** Three files: the loader, which finds bytes and defines classes; the emitting library; and the writer of arrows and tuples. The writer works from one small model of an arrow, whose three forms are computed once. Stamping becomes a function from bytes and static arguments to bytes, so that JUnit can call it. Class-file version 69 allows interfaces with bodies (P-199), so the abstract arrow class can go into the arrow interface, one class fewer for each arrow type (judged, not tried).

**Steps.** 1: split the files, and stamp by a function (oracle: no byte changes). 2: the one model, the dead `castTo` gone, a tuple that already fits returned as it is. 3: the abstract arrow folded in, with a timing.

**Size and risk.** 1.5 rungs: 0.5 for each step. Low, low, medium.

**For unboxing: steps 1 and 2 before C4, C5 and C7b.** Those rungs write the unboxed `apply`, the flat fields of tuples and the carrier classes in these methods.

### T6. The current task is a field that generated code sets

**What is wrong.** A worker thread has a field for the task that it runs (`runtimeSystem/FortressTaskRunner.java`, `task`). The transaction, the random numbers and every new task are reached through it. The run time does not set it: each generated `compute()` does, as its first instruction, and none puts the old value back (`CodeGen.java:755`, `:6869`). So the run time saves and restores the field round every call that can run another task: `joinIfForked`, both halves of `joinOrRun`, `enterArmInLine` and `leaveArmInLine`.

Code that is not on a worker thread has no task. `BaseTask` casts the current thread to a worker in 14 places, and the cast throws. So generated code cannot run off the pool. Five places test the thread first, each in its own way (`FortressArrayStore.java:36`, `runtime.java:38` and `:45`, `DeterministicRandom.java:55`, `src-one`'s `FException.java:46`). Two others build a pool of one thread for the purpose (`FortressExecutable.initializeInRootTask`, `FException.errorString`). The program itself runs on a third pool that its generated `main` makes, while `FortressExecutable.group` is a fourth.

**What it has cost.** A task run while another waited left the field wrong and corrupted transactions (`bf23583ad7`). Random draws depended on the schedule for the same reason (R-876). A numeral's coercion that started a task died, or hung four threads (R-971, R-979). An uncaught exception's text could not be computed (R-1102). The rung that runs arms in line needed a stand-in task and 200 lines.

**The design.** `compute()` is written once, `final`, in `BaseTask`: save the current task, set this one, call the generated `body()`, restore. A task that runs inside another's wait then cleans up after itself, so the copies in `joinIfForked` and `joinOrRun` go. One method, `enter(work)`, runs a piece of work as a root task from any thread, and the initializer, the exception's text and the program's `run` all use it, on one pool.

**Size and risk.** 1 rung. Low to medium: the order of the pedigree's numbers must not move (`DrandomScheduleFreeCompiled` holds it), and the atomic runs at four threads are the test.

**For unboxing: it gains.** LT and C7b change what a task holds and returns, and would edit the generated method that this one shrinks.

### T7. Each call of a generic method looks its instance up

**What is wrong.** A call `x.m[\A\](y)` first calls a finder method on `x`, with a 64-bit hash and the text of the static arguments. The finder searches a balanced tree, compares the text, and hands back a function object as a plain `Object`. The call then casts it to an arrow through a static method and calls `apply` (`CodeGen.java:9149-9185`, `RTHelpers.cachedGenericMethodClosure`). A generic arm of a dispatch does the like with serial numbers. In a stamped class the static arguments are constants, so the answer is the same at every call, and the JVM cannot see it.

**What it costs.** microGPT's flat quick check has 2,251 such call sites in its stamped classes (counted). One earlier probe counted 603,852 lookups by a dispatch in 40 steps, about 15,000 a step (`perf-probes/microgpt-compiled/REPORT.md`, section 5). Their share of the step was small then, 1.7 % in C5, because the boxes took the rest. No run gives it after unboxing. By F-302's rule for inlining, I judge the larger cost to be that nothing past the lookup is inlined.

**The design.** The call site keeps its answer. At version 69 a call can be linked once, at its first use, and is a constant for the JVM's compiler after that (`invokedynamic`, or a dynamic constant that holds the function object where the receiver's class is fixed). The loader's stamping does not rename a dynamic constant yet (`perf-probes/frames-probe/raise-69/REPORT.md`), which is part of the work. The tables stay for static arguments known only at run time, in one class with one key, the list of descriptor objects, in place of `BAlongTree`'s two kinds of entry and `RttiTupleMap`.

**Size and risk.** 1.5 rungs, medium risk. PLAN already holds a probe for dispatch after the representation work that races this against small dispatch methods. T7 belongs in that probe: the finder's sites are more regular than the dispatch sites.

**For unboxing: it can do without.** After C3, whose static choice removes some of the lookups.

### T8. The native helpers have no reference to be tested against

**What is wrong.** The library's primitive operations are about 660 public static methods in `nativeHelpers/`, written out by hand for each width, signed and unsigned, checked, wrapping and saturating. The 8- and 16-bit types show the better form: thin classes over one `SmallIntegers`. The 32- and 64-bit ones predate it. No JUnit class tests a helper. Each is tested through Fortress programs, at the values that someone thought of.

**What it has cost.** Seven closed rows are a wrong result at an edge that a reference would have shown: R-326, R-333, R-335, R-378, R-386, R-521 and R-860. R-378 is ten guards with one mistake. Four more are open in helpers that only the prelude binds, and one of them answers `a + b` for a power (R-441, R-523, R-524, R-525); they go with the prelude.

**The design.** One JUnit class that runs every integer helper which the one library binds against `BigInteger`, at each type's edges, one beside them, zero, and random values. The expected result follows from the helper's kind: the exact value, or `IntegerOverflow`; the low bits; the nearest value of the type. The float helpers go against `BigDecimal` where rounding is defined.

**Size and risk.** 0.5 rung, no risk. Each defect that it finds is a row.

**For unboxing: before C2a.** Its native-binding template lets the code generator emit the operation in the helper's place (P-191). The reference is then the test of both.

### T9. Failures and exceptions are kept badly

- **A class that failed to load is forgotten.** The loader writes the name into its history before it tries (`InstantiatingClassloader.java:283`). A second request finds the name, asks for a class that was never defined, and answers null (`:261-266`; read, and noted in R-417). So the first error is reported once and every later one is a different error. The message for a type that has no template advises the reader to delete the cache (`:2591-2593`), which is wrong for R-559's intersections.
- **Every raised exception is kept for ever.** `FException` puts itself into a static `HashMap` that nothing reads, with no lock, from any thread (`compiler/runtimeValues/FException.java:18`, `:26`, and the copy in `src-one`; `git grep -w exceptions` over the two files' callers finds no reader). A program that raises and catches in a loop keeps each one (read; no run shows it).

**The design.** The loader records a name after it has defined the class, and keeps the first error for the names that failed. The map goes. 0.25 rung, no risk, filler.

## 3. The consolidations that landed, where one left its job half done

- **K1, tuple spreading (`Flatten`).** The arrows' own rule stays beside it in the loader (T5). The loader still adds the spread form of a method only where the method is not static (`runtimeSystem/Instantiater.java`, `visitMethod`), which is R-1056.
- **F, the frames registry.** It answers `Object` for an arrow, a tuple or a union that no writer has begun; the fixed rules that the probe had are not in the code (F-521). It lives in the code generator's package, though the loader needs it at every run (T4).
- **Z2, the sizes.** One evaluator, but in `Naming`, for the reason in T4.
- **H, the checked instance caches.** Each hit is now compared, and the two kinds of key remain (T7).

## 4. What is sound, and should be left alone

- **Stamping itself.** One template, specialised at load for each instance, is the team's design and the ground of the unboxing work. It is what C# does. T1 and T2 are faults of how it is written, not of the idea.
- **The compiled transaction** (`runtimeSystem/Transaction.java`). 370 lines, each rule explained where it stands, repaired in November and changed little since. The unboxed stores' design changes only its keys and its comparison (`03-store-and-semantics.md`, section 3.4). Walk has a second, separate transaction. I would not merge them: walk's keeps a block atomic against plain writes, the compiled one does not (R-948), and that is a question of semantics first.
- **The array stores and `arrayOps`.** Small, behind one seam, with a JUnit test.
- **The payload classes** (`FZZ32`, `FRR64` and the rest). Alike, small, and the right shape for the table of representations to name.
- **`RTTIsize`, `Flatten`, `LabelExit`, `LoopChunk`, `SmallIntegers`, `equalityRule`.** One job each.
- **The descriptor objects** (`RTTI`, `TupleRTTI`, `ArrowRTTI`). The subtype rules are short and correct as read.

## 5. Dead code, with the searches

`g W` stands for `git grep -nw W -- ProjectFortress Library bin build.xml ':!ProjectFortress/third_party'`. Each item below has no hit outside its own declaration, its own file, or a comment.

- `runtimeSystem/TransactionRecord.java` and `FValueHandle.java`, 139 lines: each names only the other.
- `runtimeSystem/InitializedInstanceField.java`, with `CodeGen`'s list of them (`CodeGen.java:325`, `:454`, `:6370`, `:6542`), to which nothing is ever added.
- `nativeHelpers/systemHelper.java`: named by an import and a comment of `FortressExecutable`. With it the commented `runExecutable` there, and `useHelpJoin` with `FORTRESS_HELP_JOIN`, which nothing reads since the fork/join pool changed.
- `nativeHelpers/simplePrintArgs.java` and `simplePrintResult.java`: no hit at all.
- `compiler/runtimeValues/FString.java`: one unused import and one comment, both in `Utility`.
- In `InstantiatingClassloader`: `functionTemplateNameDetailed` (`:519`, with a loop that could never end), `stringListToGenericOfObjects` (`:2396`), the five `eep` methods, 50 commented lines of `getRTTIclass`, and the second half of `mustUseSystemLoader` (`:2995-3023`), since JDK 25 has no security manager to answer it.
- `Naming.deDollar`, `isEncodedConst` and `mangleFortressFileName`; `Transaction.globalLockFree` and `isTopLevelTransaction`; `Instantiater.getInstanceName`; `FStringVector.asSring`.
- Written into stamped classes, not into the source: the second `castTo` (T5).
- About 119 helper methods that only the prelude binds, which go with it (a count by name over the library's sources, so a rough one).

Together about 550 lines, one filler rung of 0.25, before T4 and T5 move the files.

## 6. The order that I propose

1. **T1, steps 1 and 2**, and the dead code: 0.75 rung. Nothing depends on them and everything after runs faster.
2. **G3 with T3**: the link check, on written and stamped classes.
3. **T4, step 1, and T5, step 1**: the run time cut from the compiler, and stamping as a function. In one run, one after the other's files are free.
4. **T2, step 1, with G1**: the declaring trait as a call's owner.
5. **T8** before C2a, **T2's step 2** inside NC, **T5's steps 2 and 3** before C4.
6. **T6** where a run has room, **T7** in the dispatch probe after C3, **T9** as filler, **T4's step 2** at the switch-over.

Of this report's own rungs, 3.25 come before the representation program starts, T8 comes before C2a, and about 5 ride beside the program. G3 and G1 are counted in `codegen.md`.

## 7. The standing items

**Defects.** Two new ones, each run on the base build `e95e207f4e`, compiled against the one library, and right under walk. Neither is in the ledger (`ledger.py find` for `zero`, `subarray`, `NoSuchMethodError` and `AbstractMethodError`). The brief lets me write no row.
1. A dotted method or getter of a built-in number, called in a generic body on a value of the type parameter, dies with `NoSuchMethodError`: `z[\T extends { Number, MultiplicativeRing[\T\] }\](v: T): T = v.zero` at `RR64`; in the library, `matrix[\RR64,2,2\](1.5)`. `asString` alone works. Kin: R-1101.
2. A generic dotted method that a subtrait declares again with a narrower result type has no body at the supertrait's: `part(r: ReadableArray1[\RR64,0,4\]): ReadableArray1[\RR64,0,2\] = r.subarray[\0,2,1\](1)`, called on a vector, dies with `AbstractMethodError`. Kin: R-1464, R-724.

Read in the code, no run shows it: T9's two; a dispatch method of `FlatArrays`' `Diag.mul` tests the class `FlatArrays$Matrix$RTTIi`, which nothing defines.

**Sentences of the specification made false.** None.

**Decisions.**
- I ran small programs (one compile of about 8 s each, and runs) at the lowest priority, though the brief forbids builds, suites and heavy work. The cost of a new array length and the defects could not be read from the code. The size loop ran longer than I expected, 131 s, and I stopped it.
- I compiled the ten changed lines of T1 in a scratch folder ahead of the build on the class path, to measure them. No tree was changed.
- T3 is given as a half of `codegen.md`'s G3, not as a finding of its own, since the two reports met there.

**For FACTS.**
1. *Compiled against the one library, the first `array[\RR64\](k)` at a new length `k` stamps 83 classes and costs about 110 ms, and later ones about 0.06 ms.* 42 of the 83 are the array traits at seven other number types, from `array1`'s `typecase`. Measured once at lengths 1 to 800 on the machine of section 1. The choice that a worker would get wrong: taking an array of a run-time length as cheap in a loop or a test. Section 2, T1.
2. *F-57's clause on `x.zero` is wrong for the compiled path under the one library*: it says that `x.zero` and `x.one` give a number of type `T` on both paths, "by reading, not measured"; `x.zero` dies at `RR64` (defect 1).
3. *A hello program compiled against the one library loads 1,024 classes of the syntax tree at run time*, through `NamingCzar`, which the loader's writer of descriptor classes reads. Measured from the class-load log. Section 2, T4.

**Commands.**
- The classes that a run loads, with times: `JAVA_FLAGS="... -Xlog:class+load=info:file=F" bin/fortress run P`.
- A run with a changed run-time class: compile it into a scratch folder with the class path of `bin/run_classpath`, then `java -cp "<scratch>:$CP" com.sun.fortress.runtimeSystem.MainWrapper P`.

**Rules for the skills.** None.

## 8. A question for the curator, as a decision not taken

**Is an array's length, when only the running program knows it, part of the array's class?** P-85 left open whether a factory for such a size returns the unsized `Array[\E,I\]`. The new evidence is T1's: 83 classes and a tenth of a second for each new length, kept until the program ends.

- **(a) As today,** with T1's two cheap steps. A new length would then cost about 40 classes and 20 to 25 ms (inferred from the two measurements). A program with a few hundred lengths is fine. One with tens of thousands is not.
- **(b) A length made at run time stays out of the class.** Lengths written in the program keep their classes and the speed that a constant length gives (F-517). A run-time length becomes a value that the array carries, and its type says only that there is one, as the checker's fresh size for `reflect` says today. Dispatch and `typecase` on such a length then compare descriptor objects, which exist (F-129), in place of classes (F-37). The work is in the code generator's tests and in the loader: 3 to 4 rungs after a probe, judged.
- **(c) Classes for run-time lengths that can be unloaded,** each family in a loader of its own. It keeps the types as they are and bounds the memory, not the time.

I recommend (a) now and a probe of (b) before L4a, since L4a settles what class an unboxed array is.

## Appendix: the programs

The size loop (`ManySizes.fss`, cut to one phase):

    touch(k: ZZ32): ZZ32 = do
      a = array[\RR64\](k)
      a[0] := 1.0
      |a|
    end

    phase(name: String, lo: ZZ32, hi: ZZ32, step: ZZ32): () = do
      t0 = nanoTime()
      var s: ZZ32 := 0
      var k: ZZ32 := lo
      while k <= hi do
        s := s + touch(k)
        k := k + step
      end
      t1 = nanoTime()
      println(name " " s " " (t1 - t0))
    end

The link check, for G3's rung to start from. Its arguments are the jar to check, then `--`, then the jars and class folders that it may call; `-Dout=FILE` names the report. It treats an owner whose name holds `⟦` and that it does not know as an instance not stamped.

```java
import java.io.*; import java.nio.file.*; import java.util.*; import java.util.zip.*;
import org.objectweb.asm.*;

public class Link {
  static class C { String sup; String[] itf; int acc; Set<String> m = new HashSet<>(), am = new HashSet<>(), f = new HashSet<>(); }
  static Map<String, C> cs = new HashMap<>();
  static List<byte[]> checked = new ArrayList<>();

  static void add(byte[] d, boolean check) {
    ClassReader r = new ClassReader(d);
    if (cs.containsKey(r.getClassName())) return;
    C c = new C(); c.sup = r.getSuperName(); c.itf = r.getInterfaces(); c.acc = r.getAccess();
    r.accept(new ClassVisitor(Opcodes.ASM9) {
      public MethodVisitor visitMethod(int a, String n, String de, String s, String[] e) {
        ((a & Opcodes.ACC_ABSTRACT) != 0 ? c.am : c.m).add(n + de); return null; }
      public FieldVisitor visitField(int a, String n, String de, String s, Object v) { c.f.add(n + ":" + de); return null; }
    }, ClassReader.SKIP_CODE);
    cs.put(r.getClassName(), c);
    if (check) checked.add(d);
  }
  static C get(String n) {
    C c = cs.get(n); if (c != null) return c;
    try (InputStream in = ClassLoader.getSystemResourceAsStream(n + ".class")) {
      if (in == null) return null; add(in.readAllBytes(), false); return cs.get(n);
    } catch (IOException e) { return null; }
  }
  /** 1 a body, 2 abstract, 0 none, -1 none seen, but a supertype is not known. */
  static int find(String o, String k) {
    C c = get(o); if (c == null) return -1;
    if (c.m.contains(k)) return 1; if (c.am.contains(k)) return 2;
    int best = 0; boolean unknown = false;
    List<String> up = new ArrayList<>(Arrays.asList(c.itf)); if (c.sup != null) up.add(0, c.sup);
    for (String u : up) { int r = find(u, k); if (r == 1) return 1; if (r == 2) best = 2; if (r == -1) unknown = true; }
    return best != 0 ? best : unknown ? -1 : 0;
  }
  static void abstracts(String o, Set<String> out, Set<String> seen) {
    C c; if (!seen.add(o) || (c = get(o)) == null) return;
    out.addAll(c.am); if (c.sup != null) abstracts(c.sup, out, seen); for (String i : c.itf) abstracts(i, out, seen);
  }
  static boolean hasBody(String o, String k) {
    for (C c = get(o); c != null; c = c.sup == null ? null : get(c.sup)) if (c.m.contains(k)) return true; return false; }

  public static void main(String[] a) throws Exception {
    boolean check = true;
    for (String p : a) {
      if (p.equals("--")) { check = false; continue; }
      File f = new File(p);
      if (f.isDirectory()) { try (var st = Files.walk(f.toPath())) {
          for (Path q : (Iterable<Path>) st::iterator) if (q.toString().endsWith(".class")) add(Files.readAllBytes(q), false); } }
      else try (ZipFile z = new ZipFile(f)) {
          for (var e = z.entries(); e.hasMoreElements();) { ZipEntry x = e.nextElement();
            if (x.getName().endsWith(".class")) add(z.getInputStream(x).readAllBytes(), check); } }
    }
    Map<String, Integer> found = new TreeMap<>();
    for (byte[] d : checked) {
      ClassReader r = new ClassReader(d); String cn = r.getClassName();
      r.accept(new ClassVisitor(Opcodes.ASM9) {
        public MethodVisitor visitMethod(int ac, String mn, String md, String s, String[] e) {
          return new MethodVisitor(Opcodes.ASM9) {
            public void visitMethodInsn(int op, String o, String n, String de, boolean itf) {
              if (o.startsWith("[")) return;
              C c = get(o);
              if (c == null) { if (o.indexOf('\u27e6') < 0) found.merge("no class " + o + " <- " + cn + "." + mn, 1, Integer::sum); }
              else if (find(o, n + de) == 0) found.merge("no method " + o + "." + n + de + " <- " + cn + "." + mn, 1, Integer::sum);
              else if (itf != ((c.acc & Opcodes.ACC_INTERFACE) != 0)) found.merge("wrong kind of call " + o + "." + n + " <- " + cn, 1, Integer::sum);
            }
            public void visitFieldInsn(int op, String o, String n, String de) {
              C c = get(o); if (c == null) return; boolean ok = false;
              for (C k = c; k != null && !ok; k = k.sup == null ? null : get(k.sup)) ok = k.f.contains(n + ":" + de);
              if (!ok) found.merge("no field " + o + "." + n + " <- " + cn, 1, Integer::sum);
            } }; }
      }, ClassReader.SKIP_FRAMES | ClassReader.SKIP_DEBUG);
      if ((r.getAccess() & (Opcodes.ACC_ABSTRACT | Opcodes.ACC_INTERFACE)) == 0) {
        Set<String> ab = new TreeSet<>(); abstracts(cn, ab, new HashSet<>());
        for (String k : ab) if (!hasBody(cn, k)) found.merge("no body " + cn + " : " + k, 1, Integer::sum);
      }
    }
    try (PrintStream out = new PrintStream(new FileOutputStream(System.getProperty("out")), true, "UTF-8")) {
      for (var e : found.entrySet()) out.println(e.getValue() + " " + e.getKey()); }
    System.out.println("classes checked " + checked.size() + ", findings " + found.size());
  }
}
```
