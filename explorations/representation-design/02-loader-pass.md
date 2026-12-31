<!-- Design document 2 of the representation work (P-192, P-191): the class loader's pass over the classes that it stamps, triggered by the representation of a stamped class's static arguments and never by a class's or a function's name, its rules in their general forms (slice H's a, c with i, and p, and the general read that replaces rule r), and the stamped layout of an array's store at its element type, with the multi-slot layout recommended here for the coordinator to confirm, the mechanics, the testing discipline and a rung decomposition placed after document 1's rungs. Written on 2026-12-13 by an Opus worker for the coordinator, from `main` at `5f0e12f1b2` (the code) and documents 3 and 4 as they landed at `817e7d62e5`; revised the same day after the consistency review (`reviews/representation-design-review-2026-12-13.md`), and on 2026-12-22 for every type with a specified machine representation (`reviews/representation-design-types-2026-12-22.md`); from slice H's pass (`perf-probes/unboxing-sliceH/`), slice 3's layout (`perf-probes/unboxing-slice3/`), the array review (`reviews/array-design-decisions-2026-12-12.md`) and the code; read only: nothing was built or run. Document 1, `01-table-and-codegen.md`, holds the table, the flatten function and the code generator's half; document 3 holds the store's classes and semantics, and document 4 the memory rules; this document writes the store's api. `00-rungs.md` holds the one rung table. Paths are under `explorations/` unless they start with `Library/`, `ProjectFortress/` or `Specification/`; Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. Line numbers are of `5f0e12f1b2` unless a sentence names another commit. A number is marked "measured" with its source, or "estimate". -->

# The loader's pass over stamped code, and the stamped layout

The library's arithmetic and arrays are generic. `Matrix.mul`'s leaf adds and multiplies values of type `T`, and `PrimitiveArray[\T, nat s0\]` holds every array's elements (F-333). The code generator compiles such code once, as a template. `RR64` appears only when the class loader stamps the template at `T := RR64` (F-18). So the representation of the library's generic code can be chosen only at stamping. P-192 puts it there: the one table, applied by the loader as it stamps a class, triggered by representation. This document designs that pass, and the layout that it gives an array's store.

The prototypes: slice H's pass U (`unboxing-sliceH/loader-unbox.patch`, `runtimeSystem/RR64Unboxer.java`, 665 lines, 556 of code, measured: slice H, section 3) and slice 3's layout L (`unboxing-slice3/loader-layout.patch`, `runtimeSystem/RR64Specialiser.java`, 266 lines, measured: slice 3, section 2). Both chose their classes by name. Each rule below is stated in its general form, with its prototype named as its measurement.

## 0. Words

Document 1's words hold here (section 0 there: slot, word, layout, flat type, box, open, boxed and unboxed entry, flatten, carrier, leaf type). Also:

- **template**: the class that the code generator writes for a generic declaration, with its static parameters as names.
- **stamping**: the loader's making of an instance's class from its template: it renames the static parameters to the instance's arguments (`runtimeSystem/Instantiater.java`), and defines the class (F-18).
- **stamped class**: a class made by stamping. Also, here, a class that the loader synthesises from its static arguments: an arrow interface, a tuple class, and the new carrier classes.
- **static argument**: one of a stamped class's arguments, as the loader holds it: a type, as a class name, or a size, as a descriptor from `RTTIsize.of` (F-129).
- **trigger**: the condition under which the pass runs on a stamped class (section 2).
- **pass**: the loader's rewriting of a stamped class's bytecode, before it defines the class.
- **store**: the object that holds an array's elements (today `FortressArrayStore`, an `Object[]`: `compiler/runtimeValues/FortressArrayStore.java`). A **flat store** is document 3's store of a type that has a layout (document 3, section 2).
- **view**: an object of a program's own vocabulary that extends `Matrix` over another array, such as C4's `PView` and C5's `Window` (review, section 0).

## 1. What is decided

- **The loader applies the one table at stamping, triggered by representation, never by the name of a class or a function (P-192).** The code generator applies the same table to code written at a representable type (P-191, P-192). Document 1 holds the table and its flatten function; this document uses them.
- **An array's unboxed layout follows its element type's representation (P-192, array decision A).** The Java store classes under the arrays are substrate, as the payload class `FRR64` is (P-192). A witness `typecase` in `PrimitiveArray`'s field cannot serve a program's own type, so it is not the design (P-192; review, section 2, option 1a).
- **Every number type's array is stored unboxed, `RR64`'s `double[]` first (P-84).** P-192 extends this to a program's value type: the acceptance criterion is `CC64`, two slots (F-511).
- **No fast path for a named library function or class (P-190).**
- **The coordinator's determinations** (review-queue item 661, closed; `coordinator/BOOT.md`): fork 5, the arithmetic first; fork 7, option 7a, a library protocol by which a matrix, a view included, answers its store, offset and strides; fork 3, options 3b, 3c and 3e (the transaction asked once for each method; a second write wins; an unwritten element reads zero); fork 4, option 4b (walk's own `double[]` store). Document 3 designs the store classes and these semantics, document 4 the memory rules; this document writes the store's api (section 4.4).
- **The rungs.** `00-rungs.md` of this folder holds the one rung table, with each rung's dependencies under the batch rules; it holds where section 7 here and it differ.
- **What waits on the curator** (`reviews/representation-design-review-2026-12-13.md`, section 1): A1, whether an element never written reads zero (3e); A3, the executable reading of the acceptance criterion, and a switch to the planar layout; A4, racing writes of a multi-slot element. This document marks the content that waits on each.

## 2. The trigger

### 2.1 The rule

**The pass runs on every class that the loader stamps, where a static argument completes a layout.** A type argument does so where it has a layout in the table. A size does so where the class names a type whose layout or whose name waits for it, as `value object At[\nat n\](i: ZZ32)` or the plain word `Word[\b\]` (document 1, section 2.1). The pass runs on stamped classes of any component, the library's and a program's alike: a generic object's class, a generic function's closure class, a trait's stamped interface and springboard, and the classes that the loader synthesises from their static arguments (arrows, tuples, carriers). It runs on no other class. It chooses by no class's and no function's name: only by the representations that the static arguments complete.

A size on which no layout waits triggers nothing: the length of `Vector[\String, 16\]` completes no type. To decide, the loader asks the table for each type name of the template that holds a static parameter, once the arguments are put in. The library has one value object with sizes alone today, `N[\nat n\]` of `NatReflect`, without a field; the typed index (section 9.2) and the words add more.

### 2.2 How the loader reads a static argument's representation

The loader holds each stamped class's static arguments as strings, in the map `xlation` that `readAndExpandGenericThing` builds (`runtimeSystem/InstantiatingClassloader.java:471-480`). At `RR64` the argument reads `com/sun/fortress/compiler/runtimeValues/FRR64` (slice 3, section 2, its log line). The run-time core of document 1's table answers each argument:

- **a payload class** (`FRR64`, `FZZ32`, …): its base row's layout;
- **a value object's class**: the layout record that the code generator wrote into the class (document 1, section 2.5), read from the class's bytes;
- **a generic value object's stamped class**: its template's record, with the static arguments put in, by the recursive rule;
- **a type whose row reads a size**, as `Word⟦6⟧`: the row, at the size that the name holds;
- **a tuple class** (`ConcreteTuple⟦…⟧`): its elements' layouts, by the recursive rule;
- **anything else**: boxed.

**The reader defines no class.** It reads bytes, as `getClass` reads a class's bytes from its jar (`InstantiatingClassloader.java:163`), and parses the record with ASM's `ClassReader`. So the pass never loads a class while it runs. That matters: the pass runs inside `loadClassHoldingLock`, and a load from inside it could recurse or deadlock.

### 2.3 What it replaces

- **Slice H's table of names.** `RR64Unboxer.inTable` chose a class by the prefixes `fortress/FortressLibrary$__DefaultMatrix⟦`, `$__DefaultVector⟦`, `$Matrix⟦` and `⚙$Matrix☝mul⟦`, and chose `mul`'s closures by the names of their fields, `res` and `other` (`loader-unbox.patch`, `inTable`). Its "table all" took "every class of `FortressLibrary` expanded with `RR64` among its arguments" (slice H, section 3): still a component's name and a type's name. The general trigger is "table all" with neither name: every stamped class, of any component, at any flat static argument.
- **Slice 3's key.** `RR64Specialiser` rewrote the class whose name was `NativeArray$PrimitiveArray⟦…⟧` with `T` at `FRR64` (slice 3, section 2; F-497 calls it "a path keyed to a named library class"). The general form gives no class a layout by its name. The store's type names its element type, and any stamped class whose store has that type at a flat E gets document 3's flat store and direct accessors (section 4.1). `PrimitiveArray` is one such class, found by its field's type.
- **What the change costs.** Measured on the prototypes: "table all" against the table was −0.04 and −0.08 ms at one thread, within the spread, and −1.08 and −1.33 ms at four threads (C4 every round, C5 mixed) (slice H, section 1). So the general trigger would lose nothing that the rounds show (inferred: "table all" took the library's classes at `RR64` only, fewer than the general trigger takes). The pass rewrote 27 of C5's classes and 34 of C4's under the table, and 47 and 53 under "table all" (measured: slice H, section 3). The time that the pass takes at load is not measured.

### 2.4 Where the pass runs

In `readAndExpandGenericThing`, after the `Instantiater` has renamed the template's static parameters and before the class is defined (`InstantiatingClassloader.java:471-500`). That is slice 3's hook, kept by slice H: every generic class and every generic function's closure is expanded in that one method (F-18; slice 3, decision 1). Also in the loader's synthesis of arrows, tuples and carriers (`InstantiatingClassloader.java:329-349`), which make their classes directly; there the synthesis applies the table as it writes, and needs no pass.

Not in the team's stub, `if (false) { // Here will go all the magic expando-stuff. }` in `getClass` (`InstantiatingClassloader.java:168-170`). The stub sees no static argument, and nothing ties it to unboxing (F-502; slice 3, decision 1).

### 2.5 Test first

A JUnit test stamps a program's generic object `Box[\T\](x: T)` and a stamped class of `FortressLibrary` at `RR64`, `CC64`, `ZZ32` and `String`. It asserts that the trigger fires for the first three at both classes, and not for `String`; that it fires for a function `f[\nat n\](x: At[\n\])` stamped at 16; and that no class is defined while the pass runs. It fails first: no trigger exists.

## 3. The rules on stamped code

The rules apply together, at every flat static argument, never one at a time by a switch. Two measurements show why: a variable unboxed apart from its operators keeps a box at each read and makes the step slower (slice H's rule i alone: 30 % and 24 % slower at one thread, measured; document 1, section 3.4).

### 3.1 Rule a, in its general form

**The rule.** In a stamped class, a call of a dispatching method or function whose arguments, at that call, have leaf types that the stamping fixes, is replaced with a call of the declaration that the dispatch would choose for those types: its unboxed entry where its types are flat (document 1, section 4.1), else its boxed entry.

**Why.** At `T := RR64` the library's generic `+` and juxtaposition are static calls of dispatching functions, `the_function` of `FortressLibrary⚙$=+⟦FRR64⟧✉…` (783 bytes) and of `…juxtaposition⟦FRR64⟧✉…` (374 bytes): an `instanceof` chain over the number types and the array traits that ends in `RR64`'s own operator. Both are above HotSpot's `FreqInlineSize` of 325 bytes, so C2 does not inline them, and each result is a box made inside a call (measured: slice H, section 7; F-302). Slice H's rule a replaced those calls by `simpleDoubleArith`'s helpers: 1.0 and 0.6 ms (7 % and 4 %) off the step at one thread, every round, and 3.1 and 2.9 MB of `RR64` boxes a step (measured: slice H, section 1 and "For FACTS"). It named the three operators and the helpers (review, section 3, option 2d). The general form names neither. It reaches the same calls, and every dispatch at leaf types: `CC64`'s `+` in a stamped `Matrix⟦CC64,…⟧`, and a program's own operators in its own generic code. The general form is not measured (review, section 3, option 2d: "it covers the calls that rule a covered (inferred)").

**Its three parts:**

1. **The dispatch's arms, as data.** The code generator writes them in rung C3, beside each dispatching method and each dispatching generic function: the list of its arms in order, each arm's parameter types and its callee's owner, name and two descriptors (document 1, section 4.5). Recommendation (Q2): a `static final String` constant in the class, as the layout record is. The alternative, the pass reading the arms off the dispatch's bytecode, an `instanceof` chain (`compiler/OverloadSet.java:1168`), ties the pass to the bytecode's shape, which any change of `OverloadSet` breaks. Rule a therefore lands after C3 (`00-rungs.md`).
2. **The arguments' types at the call.** A type-flow analysis of the stamped method gives each value its JVM type, from the descriptors of the parameters, the fields read, the calls' results and the casts. Slice H ran ASM's `Analyzer` on every method of every class it touched, with no frames and no wall (slice H, section 10). A value whose JVM type is a payload class or a value object's class has a leaf type: the table says so, and a value object's class is `final` (`compiler/codegen/CodeGen.java:6286`).
3. **The choice: document 1's one choice function** (its section 4.4), over the arms data and, for each argument, the set of JVM types that its leaf class is an instance of, read from the leaf's class bytes and those of its supertypes, read and not loaded. The code generator calls the same function at compile time, on the arms that it writes and the classes that it writes, so the two layers choose alike. The set of JVM types decides a test only at a type that fixes its instance (document 1, section 2.5). Where any part is missing, the rule does not fire, and the call stays.

**Test first.** Values (harness, `ProjectFortress/one_library_tests/`): a program's generic function `twice[\T extends AdditiveGroup[\T\]\](x: T): T = x + x`, called at `RR64`, at `ZZ32`, at a `CC64` that extends `AdditiveGroup[\CC64\]`, and at a program's reference type below `AdditiveGroup`; and the library's `Matrix.mul` at `RR64` and at `CC64`, which asks `Number` and `MultiplicativeRing[\CC64\]` of it (F-510; `cc64-stress/probes/VectorNumberRing.fss`), where it runs today: R-1356 stops `Matrix`'s element-wise operations at a program's own number type. Shape: in the stamped class at `RR64` and at `CC64`, the call of the dispatching function is gone, and in the stamped class at the reference type it stays. It fails first: no stamped class is rewritten.

### 3.2 Rules c and i, as one rule

**The rule.** In a stamped method, a cell that the method makes and that never leaves it becomes JVM locals of its value's layout, where its reads open its value to a flat type. A cell leaves the method when the method hands it to a closure, a task or a transaction.

**How the prototype found such a cell** (slice H, section 3): its store follows `new MutableFValue; dup; invokespecial <init>`, or `MutableFValue.make`; ASM's `SourceInterpreter` gives each `aload` of the local the stores that reach it; a cell is converted only if each `aload` that it reaches is reached by it alone and is followed at once by `getValue`, or by `swap; setValue` (the code generator's form of a write). The new locals are added after the method's last local, and set to zero at the method's entry, since the verifier needs a value on every path. This keeps every other local's number.

Slice H measured c (an `RR64` cell in a `double` local) and i (a `ZZ32` cell in an `int` local) apart: c took 0.7 and 0.6 ms (5 %) off the step, every round; i alone made it 30 % and 24 % slower; i with slice 2's Z was within the spread for C4 and 0.5 ms faster for C5 (measured: slice H, section 1). In the general form they are one rule by representation, applied with rule a and the entries, so a cell's readers take slots when the cell becomes slots.

**Test first.** Shape: the stamped leaf of `Matrix.mul` at `RR64` and at `CC64` holds no `MutableFValue` for its sum, and the sum is one and two `double` locals. Values: a generic function with a local `var` that a closure captures, at `RR64`, `CC64` and `String`; the cell stays, and the values hold.

### 3.3 Rule p: the boxes made and opened apart

**The rule.** A box of a flat type that the method makes and then opens, with the box untouched on the stack between, in straight code, loses its `make`, its casts and its opening; the slots stay on the stack. For a payload, the pair is `make` and `getValue`. For a value object, it is `make$u` and the reads of its fields. For a multi-slot type, every slot is read.

**The prototype.** Slice H's rule p (89 lines of `RR64Unboxer.apart`) took 1.0 and 1.4 ms (9 % and 12 %) more off the step under U at one thread, every round, and removed every `RR64` box of the product's own code (measured: slice H, section 11). It found them where C2 did not: at the leaf's `s := s + get(p,r) other.get(r,q)`, a read with branches and calls lies between a box and its opening (slice H, section 6). A finding for the build: a class that the loader expands keeps the code generator's line-number labels, so the rule must step over a label that no jump names (slice H, "Rules for the skills").

**Later.** p works in straight code only. A box carried across a loop's back edge keeps its `make`. A dataflow over the whole method, the design of the team's `DefUseChains` (F-502), would remove those too. It is a later rung, if the boxes left by site show them (slice H, decision 2).

**Test first.** Shape: in the stamped leaf at `RR64`, no `FRR64.make` is followed, in straight code, by its `getValue`.

### 3.4 Descriptors at stamping: unboxed entries in stamped classes

**The rule.** For each method of a stamped class whose stamped descriptor holds a flat type, the pass adds the unboxed entries that document 1's flatten function gives, in its two forms and with its names (document 1, section 4.1): the instance form, the receiver kept as the JVM receiver and the other parameters flattened, for every such method; and, in a stamped value object of a flat layout, as `Just⟦RR64⟧`, the static form over the receiver's slots as well. It moves the body into an unboxed entry, and makes the boxed entry a bridge: open the arguments, call the unboxed entry, box the result. A result of `()`, or of any type of zero slots, flattens to `V`. Where the code generator already wrote an entry in the template, for a flat type that the source fixes, the pass gives it the slots and the name of the stamped descriptor.

**What it does to the body.** A `double` or `long` parameter takes two words, so every local after a flat parameter moves. The pass renumbers every local of the moved body. It converts each load and store of a flat parameter, and each return of a flat result, to its slots; a multi-slot result is written into the carrier parameter.

**Interfaces and springboards.** A trait's stamped interface at a flat argument declares the abstract unboxed entries of its methods. A trait's stamped springboard (its default bodies) gets the entries too. Each class that implements the stamped interface carries both entries:

- a stamped class, by this pass;
- a class that the code generator compiled at that instance, such as C4's `PView` below `Matrix[\RR64,…\]`, by document 1's rules (its section 4.11).

Both layers compute the entries by the one flatten function, so they agree. The interfaces give no default bodies (document 1, section 4.9, Q11), so no implementer may lack an entry. The boxed entry stays on every stamped class and interface, also where no call needs it, and a call through a stamped interface takes the unboxed entry only where the receiver's static type fixes its instance (`05-variance.md`, section 7).

**Synthesised classes.** The loader writes arrows (`instantiateArrow`, `:1039`), abstract and wrapped arrows (`:1257`, `:1116`) and tuple classes (`instantiateConcreteTuple`, `:2142`) itself. At flat arguments it writes the unboxed `apply` and the bridges of document 1's section 4.9 (rung C5), and a tuple class's flat fields (document 1, section 4.8; rung C7b). It also writes one new kind: the carrier class of each layout, such as `Slots⟦D;D⟧` (document 1, section 4.3; rung C4). The store classes are hand-written (section 4.1).

**Stamped fields (rung L3b).** A stamped class's own field of a flat `T` is stored flat, by document 1's rule for fields (its section 4.6), as the code generator stores a field of a flat type: one JVM field for each slot, `final` for an immutable field; a `var` field by document 1's rule for cells (its section 4.7).

**Forked arms inside generic declarations** reach the stamped entries once their task classes are stamped too (section 3.7, rung LT).

**Test first.** Shape: the stamped `Matrix⟦FRR64,16,16⟧` declares `get` at both descriptors; the stamped `__DefaultMatrix⟦FRR64,16,16⟧` and a program's own view compiled at `RR64` both implement both. Values: a read of each through the interface at `RR64`, `CC64`, `ZZ32` and `String`; a forked arm inside a generic function at four threads.

### 3.5 Values of two words or more on the operand stack

In the template, a `T` value is one reference, on the stack and in a local. Stamped at `RR64` it is one `double` of two words; stamped at `CC64`, two `double`s, four words. Locals, fields and descriptors take the slots (sections 3.2 and 3.4).

**The operand stack.** The template's code moves a `T` value with one-word instructions: `dup`, `swap`, `dup_x1`, `pop`. The pass rewrites them by word count (the review's recommendation, its A2, taken here):

- **A one-slot `D` or `J`, two words:** each instruction by its two-word form: `dup2` for `dup`, `pop2` for `pop`, `dup2_x1` and `dup2_x2` for the forms that reach under the value; a `swap` with a two-word value by the usual pairs, `dup_x2; pop`, `dup2_x1; pop2` or `dup2_x2; pop2`. All are instructions of every class-file version (inferred: no probe tried the rewrite).
- **A multi-slot value:** no instruction moves its words as one. The pass stores it into fresh locals where it is made, and loads it where it is used, so that no stack instruction moves it.
- **Where neither serves**, as a value under an instruction whose operands the analysis cannot follow, the value is boxed between its producer and its consumer, and rule p removes the pair in straight code. That box is staging, not the design: a static type fixes the representation there, and P-191 leaves no box where one does. Rung L6 (p across loops) or a later rewrite removes it. Rungs L2a and L2b measure the boxes left by site.

Recommendation (Q6): this rule, for every flat type.

### 3.6 What replaces rule r: the general read

**Rule r, as built.** At `invokeinterface Matrix⟦RR64,r,c⟧.get`, it tested the receiver. A `__DefaultMatrix` over a specialised array was read in its `double[]` at `i c + j`; a `TransposedMatrix` of one at `j r + i`; any other receiver kept the call and its box (slice H, section 3). It reached 61 % (C4) and 72 % (C5) of the reads in the product's closures directly; the rest went through the programs' views (39 % and 28 %; measured: slice H, section 6). It named two library classes, which a program's view cannot get by the same rule (review, section 3, option 2d; P-190).

**The general read: through descriptors.** At `Matrix⟦RR64,r,c⟧`, the stamped interface declares the unboxed `get$u(II)D` (section 3.4). Every matrix at `RR64` implements it: the stamped `__DefaultMatrix` and `TransposedMatrix`, and a program's view, which the code generator compiles at `RR64`. The leaf's `invokeinterface … get` becomes the unboxed entry, with `int` indices. There is no box, for every matrix, a view included, with no test of the receiver's class. At `CC64` the same read answers two `double`s through a carrier. C2 inlines the read where a call site sees one or two receiver classes. At a site that sees more (C4's leaf sees `PView`, `UnheadsView`, `PlaneView` and the two library classes), the read stays an interface call that answers a `double`. That cost is not measured (estimate: a few nanoseconds a read).

**Fork 7's 7a keeps a rung of its own.** The descriptor read serves every read of an element through an array trait in stamped code, a view's included. What still reads a store directly is code that loops over the elements themselves: a product's leaf over strided operands, a block copy (C4's subarray assignments), and later vector instructions. Through the descriptor read, each element of such a loop is a call through an interface, which C2 inlines only where the call site sees one or two receiver classes. Through 7a's protocol a matrix, a view included, answers its store, offset and strides, and the loop reads a primitive array whose strides the stamping fixes, which C2 can vectorise and whose range checks it can remove (8h, section 9.3). So the descriptor read does not replace 7a's role. It comes first, in rung L3a; 7a comes after the flat store, in rung V7 (after L4a), where the product's leaf reads through 7a where both operands answer and through the descriptor read otherwise. This placement is this document's recommendation; the determination 7a stands as the coordinator made it. Under P-190, 7a is also the general form of rule r's direct reads (review, section 8).

**Test first.** Shape: the stamped leaf at `RR64` calls `get$u` and makes no box at a read, for a `__DefaultMatrix`, a `TransposedMatrix` and a view. Values: a product of a program's own view by a library matrix, at `RR64` and at `CC64`.

**To measure** in rung L3a: the descriptor read against slice H's rule r on microGPT's step, in paired rounds. Estimate: no faster than rule r, whose direct reads made no call, and faster than U without r, whose reads made a box. Rule r took 1.1 ms (C4, every round) and 0.6 ms (C5, mixed) off the step at one thread (measured: slice H, section 1).

### 3.7 Task classes stamped with their declaration (rung LT)

**The fault.** A forked arm compiles to a task class, made by `CodeGen.delegate` (`compiler/codegen/CodeGen.java:6904-6915`). Where the types of the arm's free variables name type variables, `delegate` already makes the task class a template: its name carries those variables in Oxford brackets, with translation data. The set leaves out the static parameters that the arm's code names in other ways. In slice 2's case the arm named the closure class `…fn@3324…⟦T,b0,b1,s0,s1,s2⟧`, sizes among its parameters; the task class `fortress.FortressLibrary$task8` was no template, so stamping left that name as the template's, and the cast in the arm failed at four threads with a `ClassCastException` (slice 2, section 2, item 4, and its fact 5). Today's code meets nothing, since an arm reaches a closure only through its arrow interface (the same fact); but every stamped entry whose descriptor names a static parameter is out of an arm's reach.

**The design.**

- `delegate`'s set becomes every static parameter of the enclosing generic declarations that the task's code names, in a type, a class name or a size, each with its kind in the translation data.
- The code that makes the task names its class with those parameters. Stamping renames them, as it renames every class name in the template (`runtimeSystem/Instantiater.java`), so the stamped closure makes the stamped task class.
- The loader stamps the task class at its first use by the path that every template takes (`InstantiatingClassloader.java:350-356`), and the pass runs on it as on any stamped class (section 2.1).
- A task class made outside every generic declaration is unchanged.

**Test first.** Values (harness, at four threads, several runs): a generic function whose forked arm calls a local function with a parameter of type `T`, and a stamped method whose descriptor names `T`, at `RR64`, `CC64`, `ZZ32` and `String`. Shape: the arm's class in the run's expanded classes is stamped. It fails first: the arm's class is today's `…$task@N`, unstamped.

**Size:** 1 rung, soft: no probe built it.

## 4. The stamped store layout

### 4.1 How an array stamped at element type E gets E's layout

**Today.** `PrimitiveArray[\T, nat s0\]` holds `mem: JavaArrayStore = makeJavaArrayStore(s0)` and reads `cast[\T\](mem.get(i))` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-25`). The store's trait answers `Any` (`Library/FortressLibrary.fss:2536-2549`), over `FortressArrayStore`, an `Object[]`. The store's type does not name the element type. So stamping `PrimitiveArray` at `RR64` cannot change its store by the element type's representation, and slice 3 found the class by its name instead (F-497).

**The store classes are document 3's.** Document 3 designs them as hand-written Java classes of the substrate, one for each kind with the width as data: `FlatStore`, `DoubleStore`, `FloatStore`, `IntStore`, `LongStore`, `BooleanStore`, `ByteStore`, `NaturalByteStore`, `ShortStore`, `CharStore` and `MixedStore`, with the boxed `FortressArrayStore` kept for every type without a layout (document 3, section 2.3). This document designs how the loader puts them under a stamped array.

**The design.**

1. **The store's type names its element type.** The library makes the store at `E`: `JavaArrayStore[\E\]`, made by `makeJavaArrayStore[\E\](n)`, its reads and writes at `E`. This is the mark in the library's text that document 3 asks for, which walk can read too (document 3, Q7 and section 9). Section 4.4 writes the api, as rung SA.
2. **At stamping, the store's type at a flat E is represented by the flat store class for E's layout.** The table answers the store's type as it answers `RR64` with `FRR64`: by a substrate class, here chosen by E's layout (P-192: "The Java store classes under the arrays are substrate, as the payload class `FRR64` is; the dimension that stays open is the element type"). The pass gives the stamped class's store field that class's descriptor. The factory `makeJavaArrayStore[\E\](n)` takes the same arguments at every `E`, so Java's overloading cannot choose its helper; the table's row gives, beside the store class, its constructor over the length and the layout's widths, as the base rows give each payload's `make` (document 1, section 2.5), and at a stamping at a flat `E` the template makes the store by that constructor.
3. **The store's operations, through the native-binding template.** The store's `get`, `put` and `init` are native bindings (`Library/FortressLibrary.fss:2536-2549`), and stay so at `E` (section 4.4). So no rule of the pass names them: P-191's template (document 1, section 5) emits each call. At a stamping where the receiver's and the element's representations are fixed, the template calls the helper overload whose Java parameter types are the flattened ones: the store class that the table answers for the receiver, the `int` index, and `E`'s one slot as it travels, an `int` for an `NN8`. The helper class offers an overload for each store class of one kind; like `FRR64`'s `getValue`, these overloads are substrate. C2 inlines them. **Where `E` has several slots, no hand-written overload can exist:** the layout can be a program's, and its carrier's class is made at run time. There the loader writes the layout's accessor class beside its carrier: the same reads and writes, with the widths and offsets as constants. That class is part of the store's helpers, and no other generated code indexes the Java arrays. Rung L4b builds it.
4. **The semantics' code is in those helpers, as document 3 asks** (its section 9): the access at `i·w + o` with the width and the offsets of the store class's layout; the question, with document 3's count of live transactions (its section 4.1); the access mode in this one place, so that a rung can switch plain access to opaque (document 3, section 4.2, condition 2); inside a transaction, the element's slots (`TXReadElement`, `TXWriteElement`; document 3, section 3); and, for a multi-slot element read whole, the check of document 3's section 4.3 (its M1'). The accessor class of a layout of several slots, as `CC64`'s, holds the width and the offsets as constants (inferred: a helper for any width reads them from the store, and C2 may not fold them).

**Why this is P-192's form.** The trigger is E's representation. The pass names no library function, no method and no class of the library's arrays (`PrimitiveArray`, `__DefaultMatrix`): any class whose field has the store's type at a flat E gets the flat store, and every array at every element type, a program's own type included, gets its layout by E's representation. The table holds one row for a type of the library's text, the store's type, bound to the substrate as the number types are bound to their payload classes. The review judged that row to meet P-192 on its conditions (its section 3): the store's type stays exported and generic in `E` (section 4.4), the row and its rewrite name no array class, element type or method (item 3), and the substrate classes hold memory and its access only (document 3, section 2.3).

**Where the question is asked.** In the store's helpers, at each call (item 4). The pass copies no code from one method into another (Q4): C2 inlines the helpers into their callers. The question reads document 3's count of live transactions first (its section 4.1): an acquire read of one word, which no access of the step writes once no transaction lives. C2 does not lift that read out of a loop (document 3, section 4.1, inferred there), so each helper call pays one cheap load; only where the count is above zero does the question read the current task, a volatile read. C5 opens `atomic` blocks while it reads its data (`Library/FileSupport.fss:152`, `:221`, reached from `explorations/run-c5/fable/src/MicroGptData.fss:13`), and C4 opens none; once C5's data is read and its blocks have ended, its question is the count's one load. Rung L4a measures the question's cost on C4's and C5's steps (the review, B8). The transaction checks, the captured locals' and the store's question at each access together took 1.5 to 1.9 % of the step's samples (measured: F-489, as document 3, section 4.1, cites it). Document 3 asks that a pass that copies an accessor ask the question once at the caller's entry; with no copy, its Q2 does not arise.

**Measured basis.** Slice 3's L gave the stamped `PrimitiveArray⟦RR64,n⟧` a `double[]`: it verified, passed every type test of the template's class, and kept every value of the quick checks (measured: slice 3, sections 1 and 4). The layout alone has no speed of its own: against W1's store behind the trait, −0.06, −0.32, −0.45 and −1.16 ms, the first three mixed over five rounds (measured: slice 3, section 1; F-497). A store gains only with unboxed reads (F-500). So rung L4a lands after L3a's reads.

**The store object between the array and its elements** costs one field load for each access, which C2 hoists out of loops where it can. With boxed reads, the store in the array object's own field (slice 3's L) and the store behind a trait (W1) differed by less than the rounds' spread in six of eight timings, and the field was faster in the other two (F-497). With unboxed reads, it is not measured. Document 3 keeps the store as an object, so that the transaction, the tests and walk's twin name hand-written classes (document 3, section 2.3). Measure the object against arrays held in the stamped class itself in rung L4a (Q7).

**Seven stamped arrays in C5's quick check.** Slice 3 specialised seven instances of `PrimitiveArray` at `RR64`, n = 5, 16, 27, 256, 432, 1024 and 4192 (measured: slice 3, section 2): one class for each size (F-129). Under this design each is still a class, its rules applied once at its stamping; the store's class is one for each kind.

### 4.2 A multi-slot element: interleaved, or one array per slot

For a one-slot element (`RR64`, `ZZ32`: every array of microGPT), every layout is the same: one primitive array. The choice touches multi-slot elements only, as `CC64`'s `DD`.

- **Interleaved in one array**: one primitive array of k times n slots, element i at `a[k i]` to `a[k i + k − 1]`. It holds only a layout of one kind.
- **Interleaved in one array for each kind** (document 3's design, its section 2.2): for each kind that the layout uses, one array, with an element's slots of that kind side by side; `CC64`'s element i at `d[2i]` and `d[2i+1]`; `value object P(x: RR64, n: ZZ32)`'s at `d[i]` and `ints[i]`.
- **One array per slot** (planar): k primitive arrays of n slots each; element i at `s0[i]`, …, `s(k−1)[i]`.

| criterion | interleaved, one array | interleaved, one array for each kind | one array per slot |
|---|---|---|---|
| a layout of mixed kinds, as `ID` | not without converting bits at each access (`Double.doubleToRawLongBits` into a `long[]`, as the team's bit concatenation would: `compiler/optimization/Unbox.java:46-64`) | one array for each kind; no conversion | one array for each slot; no conversion |
| the transaction's logical element | element i, all its slots, keyed by the store and i, validated by every slot's bits | the same (document 3, sections 2.4 and 3.2) | the same |
| a whole element read outside a transaction | not indivisible: document 3's check (its section 4.3) | the same | the same |
| `get` and `put` | one array; one range check per slot, which C2 may merge (inferred) | one array for each kind | one array for each slot; one range check each, which C2 hoists in a loop by predication (review, section 0) |
| one element read at random | one cache line, or two where the element straddles a line's end (document 3, section 2.2, inferred) | the same, for each kind | one cache line for each slot |
| a whole-element copy, as C4's subarray assignments | one block copy | one block copy for each kind | one block copy for each slot |
| one field over many elements, as `SUM[z <- zs1] z.re` | reads every k-th slot | reads every w-th slot of its kind | reads one dense array |
| what C2 can vectorise later | a sum of elements packs; a complex product does not: its two lanes do different operations (`re re' − im im'` beside `im re' + re im'`), which needs a shuffle (inferred from how C2's SuperWord packs isomorphic operations on adjacent memory; not measured) | the same | each slot a dense stride-1 array; a complex product does the same operation in every lane (inferred; not measured) |
| a view's offset and strides (7a) | the element stride is k times the slot stride | the element stride is w times the slot stride, for each kind | one offset and strides for every slot array |
| what a program can write without the value type | no program text gives it | no program text gives it | two arrays of `RR64` give it |

**Recommendation: interleaved, one array for each kind** (this document's, for the coordinator to confirm). It agrees with document 3's open question Q1.

The reasons:

- It holds every layout with one mechanism, mixed kinds included, with no conversion of bits.
- A whole element is one place in each kind's array: one read touches one cache line for a single-kind element, and one block copy moves many elements. The stored stress program reads and writes whole elements (document 3, section 2.2).
- It is the layout that a program cannot write by itself. A program that wants the planar layout writes two arrays of `RR64`, and gets it at once under this design. A program that wants its value objects laid end to end has only the value type's array.
- It is P-192's representation laid end to end: "its representation the flat layout of its fields' representations" (document 3, section 2.2).
- Outside the record, and not checked here: the runtimes that store value types unboxed in arrays lay each element out whole by default (Valhalla's flattened arrays for the JVM, .NET's arrays of structs, Julia's arrays of plain-data types); a planar layout is a library's opt-in there.

What it gives up: a reduction over one field reads a strided array, and an element-wise complex product does not vectorise without shuffles (inferred; not measured). This document first recommended one array per slot, for its handling of mixed kinds and of single-field streams. Document 3's one array for each kind removes the first reason. The second stays a cost, to measure: time `CC64MandelbrotStored.fss` and an element-wise complex product over `CC64` arrays with both layouts in rung L4b (with document 3's S3), and take the planar layout only where its gain is beyond the rounds' spread, as document 3, Q1, says. No probe stored a multi-slot element, so nothing in this section is measured.

**A later switch to the planar layout goes to the curator.** This document and document 3 both ground the interleaved layout in P-192's words; a switch on a measurement chooses between readings of "an array's unboxed layout follows its element type's representation", so it is his (the review, A3). For the same reason the stored stress program's twin holds its complex numbers at this layout (document 1, section 7.4).

**Indivisibility.** Neither layout gives an element access that is indivisible outside a transaction: the JVM has no 128-bit access. The memory model asks subscripting for "the appearance of atomicity" (`Specification/basic/memory-model.tex:133-136`); a program that keeps the discipline gets it, since only elements that more than one thread updates must be updated in `atomic` (`memory-model.tex:69-75`; `reviews/array-store-memory-model-2026-12-13.md`, sections 1 and 2.2). A whole element read against a commit is document 3's check (its section 4.3). Racing writes of one multi-slot element outside `atomic` wait on the curator (the review, A4); the layout does not depend on his answer.

### 4.3 The store's entries

The store's helpers (section 4.1, item 3) give `PrimitiveArray⟦E,n⟧` and `PrimImmutableArray⟦E,n⟧` unboxed entries by flatten (document 1, section 4.1; the examples here omit the digest that each name carries):

- at `RR64`: `get$u(I)D`, `put$u(ID)V` and `init00$u(ID)Z`;
- at `NN8`: `get$u(I)I`, `put$u(II)V` and `init00$u(II)Z`, over a `byte[]`;
- at `CC64`: `get$u(I, carrier)V`, `put$u(IDD)V` and `init00$u(IDD)Z`.

A read through any array trait at `E`, as `Matrix⟦E,r,c⟧.get`, reaches these through the unboxed entries of the stamped interfaces and of the stamped `__DefaultMatrix` and `TransposedMatrix` (section 3.6). The layout asks of the helpers one thing: a multi-slot element is one transactional element (document 3, invariant I5).

**A field read of an element, `a[i].re`,** reads the whole element in this design, and pays document 3's whole-element check, a load and a fence, though document 3 shows that such a read needs none (its sections 2.4 and 4.3). Recommendation: no entry of its own in this work, since the read goes through the array traits' `get`, and an entry for one field would be one more entry on each of them; revisit it if L4b's measurement of the stored stress program shows the check's cost.

**An element never written reads zero (3e)**: every slot's bits zero, `CC64(0.0, 0.0)` for `CC64`. This waits on the curator's answer (the review, A1). The layout does not depend on it; the helpers' read does.

### 4.4 The store's api (rung SA)

The review found that no document wrote the store type's api (its B2). This section writes it, as a rung of its own that depends on nothing.

**The api**, in `Library/FortressLibrary.fsi`, in place of today's `JavaArrayStore` (`:1665-1669`) and `makeJavaArrayStore` (`:1677`); `JavaRR64ArrayStore` stays until rung L4a removes it:

```
trait JavaArrayStore[\E\] excludes { String, Number, Boolean, Char, JavaBufferedReader, JavaBufferedWriter }
    get(i: ZZ32): E
    put(i: ZZ32, v: E): ()
    init(i: ZZ32, v: E): Boolean
end
makeJavaArrayStore[\E\](n: ZZ32): JavaArrayStore[\E\]
```

- **Exported**, as today's trait and factory are, so that a program's own generic container can hold a store of its element type and get the same layout (the review, section 3, condition 1). The binary chapter's `HeapSequence[\T\]`, once it is built, is such a container in the library: a reference object over one store, whose constructors write every element (`Specification/advanced-lib/binary.tex:400-530`).
- **Generic in `E`**, so that the loader reads the element type from the store's type, never from the class that holds it (condition 4). `E` stands in `put` and `init`, so the store's parameter can never carry a variance modifier.
- **The bodies** in `Library/FortressLibrary.fss` stay native bindings, `builtinPrimitive("com.sun.fortress.nativeHelpers.arrayOps.get")` and the others (P-58), now at `E`. The compiled checker checks a binding against its helper's Java signature (P-58), through the one library's foreign table, which reads each Java type of the helper as a Fortress type (`compiler/NamingCzar.java:468-497`). Two of its readings meet the generic api (read in the code, not run):
  - Java `Object` reads as `Any` (`:489`), where a binding declares `E`;
  - the helpers' `FortressArrayStore` reads as the store's trait with no static argument (`:494`), where a binding's `self` is `JavaArrayStore[\E\]`.

  The rung changes both, test first: a parameter or result that a binding declares at `E` matches Java `Object`, the erasure under which a template carries a type parameter today; and the helpers' store class matches the store's trait at every `E`. The table is keyed by Java type and does not know a declaration's `E`. Where the reading must know it, it is made in `BuiltinPrimitiveRewriter.fn` (`compiler/BuiltinPrimitiveRewriter.java:97-159`), which reads each binding with its declaration. Both places are rung K5's, so K5 lands after this rung (`00-rungs.md`). This reading of P-58's check is this document's, for the coordinator (Q8).
- **The descriptors need no change.** The table of carried types compares trait types by their names alone (`NamingCzar.java:527-554`), so `JavaArrayStore[\E\]` keeps today's class `FJavaArrayStore` at every `E` (`:621`). Walk's store object, `JavaArrayStoreObject` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:55`), extends the generic trait. Its compiled interface is chosen in `NamingCzar.extendsClauseToInterfaces` (`:905-912`), by the same lookup, so the rung may have to change that method; rung K1 changes its descriptor call one batch earlier.
- **`NativeArray`.** `PrimitiveArray[\T, nat s0\]` and `PrimImmutableArray[\T, nat s0\]` hold `mem: JavaArrayStore[\T\] = makeJavaArrayStore[\T\](s0)`, and read `mem.get(i)` with no `cast[\T\]` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-35`).
- **Walk's glue.** Walk's loader answers the helpers' names with its own operations, as it answers the store's bindings today (P-58, P-169). Walk ignores the static argument until document 3's walk rungs give its operation the element type (document 3, section 6.4).
- **The compiled helpers.** `arrayOps.get`, `put` and `init` keep their boxed overloads over `FortressArrayStore`. The overloads for each flat store class come with rung L4a.

**What the rung changes in representation: nothing.** It is boxed on both paths: every store stays today's `Object[]` store, every value a box. So it lands with the quick checks' lines unchanged, and the later rungs build on it: L4a, which gives a flat `E` its store class, and S4a, walk's store (`00-rungs.md`).

**P-85's two open questions stay open.** The api adds no size field that Fortress code sees, and changes no factory's type for a size known only at run time. The store classes' Java length is substrate, as the length of today's `Object[]` is.

**Test first.** Values, on both paths: a program's own generic container that holds a `JavaArrayStore[\T\]` and reads and writes it at `RR64`, `CC64`, `ZZ32` and `String`; the library's arrays as today. A checker test that `get(i: ZZ32): E` bound to a helper that answers `Object`, with its `self` of type `JavaArrayStore[\E\]` passed to the helper's `FortressArrayStore`, is accepted. It fails first: the trait has no static parameter.

**Size:** 1 rung (estimate).


## 5. Mechanics and risks

- **ASM.** The pass uses ASM's tree and analysis jars, already on the class path (`ProjectFortress/third_party/asm/asm-tree-9.10.1.jar`, `asm-analysis-9.10.1.jar`; `PLAN.md`, section 6). ASM's `Analyzer` with its `SourceInterpreter` analysed every method of every class that slice H touched, with no frames and no wall (slice H, section 10).
- **The team's optimizer is no base.** `compiler/asmbytecodeoptimizer/` does not run on today's class files: its inlining stops with a `NullPointerException`, its abstract interpretation overflows its stack model, and its removal of boxes is commented out (F-502; slice H, section 3).
- **Stack-map frames at class-file version 69.** The loader writes every class at version 69 (P-199; `JVM_BYTECODE_VERSION`), and no class whose frames are wrong falls back to the old verifier: it fails to load. The pass's new locals and changed descriptors make the template's frames wrong. So:
  - the pass writes with `COMPUTE_MAXS|COMPUTE_FRAMES`, through the loader's `ManglingClassWriter`, whose `getCommonSuperClass` answers from the registry of class headers and loads no class (P-200; F-521). Slices 3 and H wrote with `COMPUTE_MAXS` alone and leaned on the fall-back, which is gone;
  - the registry holds each class that the loader makes, the carriers and the accessor classes among them, before a class that names it is written;
  - it sets each new local on every path, at the method's entry (section 3.2);
  - it writes a `static final` field, if any, in the class's initializer alone (F-521).
- **Verification in tests.** `-Dfortress.bytecode.verify=true` runs ASM's `CheckClassAdapter` on each expanded class (`InstantiatingClassloader.java:487-494`). Today it runs before the hook. Move it after the pass, and turn it on in every test of a rung.
- **The expanded classes, for reading.** `-Dfortress.bytecodes.expanded.directory=<dir>` writes every expanded class into `<dir>/expanded.jar` (`InstantiatingClassloader.java:83-100`; slice 3, "Commands"). Shape tests read the stamped classes there.
- **Two copies of the pass's classes.** The loader loads every `com.sun.fortress` class that its `ClassLoadChecker` does not send to the system loader (`InstantiatingClassloader.java:2961`). So generated code's calls of a run-time helper resolve to the loader's own copy, while the pass runs in the system loader's copy, with separate statics (slice 3, section 3, item 6). The pass and the helpers it calls must keep no state that both copies need.
- **One class for each size (F-129).** Each size of a stamped array is a class, and the pass runs once for each. C5's quick check stamps seven `PrimitiveArray` sizes at `RR64` (section 4.1), and C4's row views open sizes at run time (`PLAN.md`, section 4, "Risks"). The pass's time for each class is not measured, and no probe gave the class loader's own share of a run's samples (the probes' "loader" part is the loading of the weights: slice H, section 5). Measure the pass's time at load in rung L2a, on both stress programs and the quick checks.
- **The loader's history.** Each load searches a `Vector` of the names loaded so far (`InstantiatingClassloader.java:110`, `:261`). Carrier classes add to it. Not measured.
- **Threads.** The pass runs inside `loadClassHoldingLock`, on whichever task's thread first asks for the class. It holds no lock of its own and defines no class (section 2.2).
- **One template, stamped forms that differ beyond names.** A defect can show at one instantiation only (`PLAN.md`, section 6). Section 6's discipline answers it.
- **The two layers.** The pass and the code generator must give one declaration the same entries. Both use document 1's flatten function and naming. A JUnit test crosses the layers (document 1, section 10, risk 3).
- **Walk.** Walk runs none of this. Its stores are document 3's (4b). The two paths must give the same values (P-180).

## 6. The testing discipline

- **Every generic that a rung touches is tested at four instantiations:**
  - `RR64`, one slot of two words;
  - `CC64`, two slots: the test that the mechanism is general (P-192);
  - `ZZ32`, the index type, one word;
  - an object type, `String` or a program's reference object: boxed, where the pass must not fire.

  The store's rungs add `NN8` with a value above 127, where a forgotten mask shows; `NN16` above 32,767; and a mixed layout, `value object Cell(n: ZZ32, x: RR64)`.
- **Both kinds of test:**
  - shape: JUnit, over the stamped classes that `fortress.bytecodes.expanded.directory` writes: the trigger fired; the entries' descriptors; no `make` in a loop;
  - values: harness tests in `ProjectFortress/one_library_tests/`, with walk's twins in `ProjectFortress/tests/` where walk runs them.
- **Verification on** in each such test (section 5).
- **Threads.** Each rung that touches tasks or cells runs its tests at one and four threads.
- **The quick checks unchanged**, as document 1, section 8, says: 7 of 7 at one and four threads, the losses 3.365966947584851 and 3.4242727838717717 at steps 1 and 2, every check line the base's; the two stress programs' asserts (F-511); `perf-probes/unboxed-store/StoreCheck.fss` from rung L4a.
- **Each rung's measurement, as the probes took it:** paired rounds of the step at one and four threads, the boxes left by site (`unboxing-sliceH/sites.py`), and the time's parts (`PLAN.md`, section 2, items 2 to 5).

## 7. Rungs

The rung table, with each rung's dependencies, earliest batch and size, and the totals counted once, is `00-rungs.md`; it holds where this section and it differ. This document's rungs:

- **SA, the store's api** (section 4.4): boxed on both paths, depends on nothing.
- **LT, task classes stamped** (section 3.7).
- **L1, the hook and the trigger** (section 2): the hook, the trigger, the record reader, the verification check after the pass; no rewrite yet. Slice 3's hook, two calls, is its prototype (measured: slice 3, section 2).
- **L2a, one-slot rules in stamped code** (sections 3.1 to 3.3 and 3.5): rule a by the choice function, c with i, p, `D` and `J` on the stack by word count. Slice H's 556 lines of code for a, c, r, i and p at `RR64` are its prototype (measured), less r.
- **L3a, entries in stamped classes** (sections 3.4 and 3.6), with the code generator's entries of document 1, section 4.11, and the general read.
- **L4a, the one-slot store** (section 4), with document 3's S2: the store's type at a flat `E`, the helpers through the template, the immutable arrays, the removal of the hand-written `RR64` path, the question measured on C5.
- **L2b, multi-slot values in stamped code** (section 3.5).
- **L4b, the multi-slot store** (sections 4.1 and 4.2), with document 3's S3: the accessor class of a layout, `CC64` arrays, the whole-element check, the layouts measured at `CC64`.
- **L3b, stamped fields** (section 3.4).
- **V7, the views protocol** (section 3.6).
- **F8l, F8i-a and F8i-b**, fork 8's residue (section 9).
- **L6, later:** p across loops (section 3.3).

**What L2a is expected to give.** On the prototypes, slice H's U with Z took 4.3 ms (30 %) and 3.4 ms (23 %) off the layout's step, and with p 4.5 ms (33 %) and 4.0 ms (30 %) off F1's, at one thread, every round (measured: slice H, sections 1 and 11). The general forms are not measured.


## 8. Open questions, each with a recommendation

- **Q1. A multi-slot element's layout.** Recommendation: interleaved, one array for each kind (this document's, for the coordinator to confirm; it agrees with document 3's Q1); the planar layout only where a measurement at `CC64` shows a gain beyond the rounds' spread, and then as a question for the curator (the review, A3). Section 4.2.
- **Q2. How rule a learns a dispatch's arms.** Recommendation: the code generator writes them as a data constant beside each dispatch, in rung C3, and document 1's one choice function reads them in both layers. Section 3.1.
- **Q3. Whether the pass finds its places by analysis or by marks.** Recommendation: by analysis of the stamped bytecode, as slice H did, which needed no frames and met no wall (slice H, section 10). The alternative, marks that the code generator writes in each template for its `T`-typed places, changes the template's format and adds a second record to keep true. Sections 3.2 and 3.5.
- **Q4. Whether the pass copies a store's helper or accessor into its caller,** so that the question is asked once at the caller's entry (document 3, section 4.1, asks it of any pass that copies). Recommendation: copy no code. C2 inlines the helpers, and each call pays the question's first load, an acquire read of document 3's count of live transactions, which C2 does not lift out of a loop but which is one load of a word that the step does not write. L4a measures that cost on C4 and C5. Under this answer document 3's Q2 does not arise. Section 4.1.
- **Q5. Task classes inside generic declarations.** Recommendation: the task class's template takes every static parameter of the enclosing declarations that its code names (rung LT). Section 3.7.
- **Q6. Values of two words or more on the operand stack.** Recommendation: `D` and `J` by the two-word instructions, a multi-slot value through locals, and a box only where neither serves, as staging that rung L6 or a later rewrite removes. Section 3.5.
- **Q7. The store object, or the arrays in the array's own class.** Recommendation: the store object (section 4.1), measured in rung L4a against the arrays held in `PrimitiveArray`'s stamped class, as slice 3's L held its `double[]`. The alternative needs document 3's `FlatStore` as an interface, since a stamped class cannot extend its abstract base (the review, B10).
- **Q8. The checker's reading of a binding's type parameter.** Recommendation: a parameter or result of a native binding whose type is the declaration's type parameter matches Java `Object` in the helper's signature, the erasure under which a template carries it; and the helpers' store class matches the store's trait at every `E`. Both readings are made in the one library's foreign table, or in `BuiltinPrimitiveRewriter.fn` where they must know the declaration: rung K5's places, so K5 lands after SA. Section 4.4.
- **Q9. Fork 7's 7a beside the descriptor read.** Recommendation: both; the descriptor read first (L3a), 7a's rung V7 after the flat store. Section 3.6.

## 9. Fork 8's residue: the bounds checks

Review-queue item 661 places fork 8's residue, with 8c declined by P-190, inside these documents. The array review recommends 8i, 8l and 8h (its section 9, "The recommendation"), and item 661 takes them as implementation. This section gives them their rungs. Each subscript passes two checks: the library's bounds check in `offset`, at rank 1 and rank 2, and the JVM's range check where the store reads its Java array (the array review, section 9, "A primer").

### 9.1 8l: a bounds check that C2 can inline (rung F8l)

- **What it does.** The three `offset`s of `Library/FortressLibrary.fss` test each index with plain `<` comparisons, with no chained comparison, `<=`, `NOT`, `AND` or literal (F-514; `perf-probes/offset-cost/offset-plain.patch`). The check and its error stay at every subscript.
- **Why first.** It needs no store and no other answer, keeps every check and its error, and reaches every subscript of every program. The sized-bounds probe's variant O, which dropped the check's lines and kept the call and the tuple, took 0.98 ms (17 %) off C5's step with the product's kernel in, every round; on F1 it was within the spread for C5, and C4 was 0.31 ms slower in each of three rounds (measured: the array review, section 9, 8l). The offset-cost probe then measured the cause and the form. C2 already inlines `offset` at every compiled subscript of C5; the check costs by the size and the depth that its Boolean-valued calls bring into the compile, not by the call (F-513). The plain form took 0.88 ms (15.6 %) off C5's step on slice 3's Java product and 1.45 ms (20.3 %) on slice H's leaf, more than removing the test's lines, every round, with C4 within the spread (F-514). Its rank-2 `offset` has more bytes than today's: fewer and shallower Boolean-valued calls make it cheap, not fewer bytes or no tuple.
- **Depends on** L2a, so that the step can show the gain (the array review: after 2d's rules inside a method).
- **Test first.** The bounds check's error at a wrong index, at ranks 1 and 2, on both paths. Shape: no chained comparison, `<=`, `NOT` or `AND` in the three `offset`s (F-514).
- **Size:** 1 rung with its measurement (the array review's estimate).

### 9.2 8i: a typed index (rungs F8i-a and F8i-b)

- **What it does.** The library gains a value object for an index that lies in a static range `b#n`. Library code that knows the range makes its values: a range written with sizes, an array's `indices`, the tabulators. Any code can make one from a `ZZ32` by a checked conversion. Each array trait gains a subscript and a `put` at that type, which read by `get` with no check, chosen by ordinary overloading (the array review, section 9, 8i). Its name is not chosen here.
- **Its representation comes from the table.** It is a value object with one `ZZ32` field, so its layout is `I` by P-192's rule (document 1, section 2.2): the index is an `int`, by no rule of its own. That is why it follows the descriptors (the array review: "8i after 2d's descriptors, so that its index can be an `int`").
- **F8i-a:** the type, its checked conversion, the subscripts and `put` at ranks 1 and 2, tests on both paths. Depends on L3a, and on F8l, against whose floor it measures its own cost.
- **F8i-b:** the ranges and `indices` that yield the type, the tabulators' signatures, the vocabularies' loops (vocabulary lines, not model lines: the array review, 8i). Depends on F8i-a.
- **P-190:** not reached: the type states the range, and overloading chooses the subscript, for a program's own array type as for the library's.
- **Size:** 2 rungs (the array review: 2 to 3, its estimate).

### 9.3 8h: C2's removal of the range checks (no rung)

- **What it does.** Nothing of its own. Stamping writes each size of an instance in as a constant (F-129), an `int` under the table. With `int` counters (L2a) and plain access (L4a; document 3's 3b), C2 removes a stamped loop's range checks by loop predication or range-check elimination, in any generic code.
- **Measured.** On the Fortress leaf with plain access and `int` counters, C2 left no range check in the inner loops whose two operands have one layout: 3 of 13 inner loops in C5 and 5 of 15 in C4. Plain access took 1.2 to 1.9 ms off and the counters 0.5 to 0.7 ms, every round (the array review, section 9, 8h, citing the sized-bounds probe). Those strides came from slice H's rule r; through the general read and 7a they are not measured.
- **Where it is measured:** in L4a, and in V7 for a leaf that reads through 7a.


## Sources

- POSITIONS: P-27, P-84, P-180, P-190, P-191, P-192, P-196, P-199, P-200.
- FACTS: F-18, F-129, F-302, F-333, F-497, F-500, F-502, F-510, F-511, F-521, F-543, F-544.
- `reviews/representation-design-review-2026-12-13.md`, sections 1 to 5; `00-rungs.md`.
- `perf-probes/unboxing-sliceH/REPORT.md`, sections 1, 2, 3, 6, 7, 10 and 11, decisions 1 and 2, "Rules for the skills"; `perf-probes/unboxing-slice3/REPORT.md`, sections 1 to 4 and decision 1; `perf-probes/unboxing-slice2/REPORT.md`, section 2, item 4, and its fact 5; `perf-probes/unboxing-plan/PLAN.md`, sections 2, 4 and 6; `reviews/array-design-decisions-2026-12-12.md`, sections 0, 1.6, 2, 3, 6, 8, 9 and 10; `reviews/array-store-memory-model-2026-12-13.md`, sections 1 and 2.2; review-queue item 661; `coordinator/BOOT.md`.
- The code, at `5f0e12f1b2`: `runtimeSystem/InstantiatingClassloader.java`; `runtimeSystem/Instantiater.java`; `runtimeSystem/Transaction.java`; `compiler/runtimeValues/FortressArrayStore.java`; `compiler/codegen/ManglingClassWriter.java`; `compiler/codegen/CodeGen.java`; `compiler/OverloadSet.java`; `compiler/optimization/Unbox.java`; `ProjectFortress/LibraryBuiltin/NativeArray.fss`; `Library/FortressLibrary.fss`.
- The specification: `Specification/basic/memory-model.tex:69-75`, `:133-136`.
