<!-- Design document 2 of the representation work (P-192, P-191): the class loader's pass over the classes that it stamps, triggered by the representation of a stamped class's static arguments and never by a class's or a function's name, its rules in their general forms (slice H's a, c with i, and p, and the general read that replaces rule r), and the stamped layout of an array's store at its element type, with the multi-slot layout decided here for the coordinator to confirm, the mechanics, the testing discipline and a rung decomposition placed after document 1's rungs. Written on 2026-12-13 by an Opus worker for the coordinator, from `main` at `5f0e12f1b2` (the code) and documents 3 and 4 as they landed at `817e7d62e5`, from slice H's pass (`perf-probes/unboxing-sliceH/`), slice 3's layout (`perf-probes/unboxing-slice3/`), the array review (`reviews/array-design-decisions-2026-12-12.md`) and the code; read only: nothing was built or run. Document 1, `01-table-and-codegen.md`, holds the table, the flatten function and the code generator's half; documents 3 and 4 hold the store's api and semantics and the memory rules. Paths are under `explorations/` unless they start with `Library/`, `ProjectFortress/` or `Specification/`; Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. A number is marked "measured" with its source, or "estimate". -->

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
- **The coordinator's determinations** (review-queue item 661, closed; `coordinator/BOOT.md`): fork 5, the arithmetic first; fork 7, option 7a, a library protocol by which a matrix, a view included, answers its store, offset and strides; fork 3, options 3b, 3c and 3e (the transaction asked once for each method; a second write wins; an unwritten element reads zero); fork 4, option 4b (walk's own `double[]` store). Document 3 designs the store's api and these semantics; document 4 the memory rules.

## 2. The trigger

### 2.1 The rule

**The pass runs on every class that the loader stamps, where at least one of its static type arguments has a layout in the table.** It runs on stamped classes of any component, the library's and a program's alike: a generic object's class, a generic function's closure class, a trait's stamped interface and springboard, and the classes that the loader synthesises from their static arguments (arrows, tuples, carriers). It runs on no other class. It reads no class name and no function name: only the static arguments' representations.

A size static argument does not trigger it. A size is no type, and its descriptor carries no representation (F-129).

### 2.2 How the loader reads a static argument's representation

The loader holds each stamped class's static arguments as strings, in the map `xlation` that `readAndExpandGenericThing` builds (`runtimeSystem/InstantiatingClassloader.java:471-480`). At `RR64` the argument reads `com/sun/fortress/compiler/runtimeValues/FRR64` (slice 3, section 2, its log line). The run-time core of document 1's table answers each argument:

- **a payload class** (`FRR64`, `FZZ32`, …): its base row's layout;
- **a value object's class**: the layout record that the code generator wrote into the class (document 1, section 2.5), read from the class's bytes;
- **a generic value object's stamped class**: its template's record, with the static arguments put in, by the recursive rule;
- **a tuple class** (`ConcreteTuple⟦…⟧`): its elements' layouts, by the recursive rule;
- **anything else**: boxed.

**The reader defines no class.** It reads bytes, as `getClass` reads a class's bytes from its jar (`InstantiatingClassloader.java:163`), and parses the record with ASM's `ClassReader`. So the pass never loads a class while it runs. That matters: the pass runs inside `loadClassHoldingLock`, and a load from inside it could recurse or deadlock.

### 2.3 What it replaces

- **Slice H's table of names.** `RR64Unboxer.inTable` chose a class by the prefixes `fortress/FortressLibrary$__DefaultMatrix⟦`, `$__DefaultVector⟦`, `$Matrix⟦` and `⚙$Matrix☝mul⟦`, and chose `mul`'s closures by the names of their fields, `res` and `other` (`loader-unbox.patch`, `inTable`). Its "table all" took "every class of `FortressLibrary` expanded with `RR64` among its arguments" (slice H, section 3): still a component's name and a type's name. The general trigger is "table all" with neither name: every stamped class, of any component, at any flat static argument.
- **Slice 3's key.** `RR64Specialiser` rewrote the class whose name was `NativeArray$PrimitiveArray⟦…⟧` with `T` at `FRR64` (slice 3, section 2; F-497 calls it "a path keyed to a named library class"). The general form gives no class a layout by its name. The store's type names its element type, and any stamped class whose store has that type at a flat E gets document 3's flat store and direct accessors (section 4.1). `PrimitiveArray` is one such class, found by its field's type.
- **What the change costs.** Measured on the prototypes: "table all" against the table was −0.04 and −0.08 ms at one thread, within the spread, and −1.08 and −1.33 ms at four threads (C4 every round, C5 mixed) (slice H, section 1). So the general trigger lost nothing that the rounds show. The pass rewrote 27 of C5's classes and 34 of C4's under the table, and 47 and 53 under "table all" (measured: slice H, section 3). The time that the pass takes at load is not measured.

### 2.4 Where the pass runs

In `readAndExpandGenericThing`, after the `Instantiater` has renamed the template's static parameters and before the class is defined (`InstantiatingClassloader.java:471-500`). That is slice 3's hook, kept by slice H: every generic class and every generic function's closure is expanded in that one method (F-18; slice 3, decision 1). Also in the loader's synthesis of arrows, tuples and carriers (`InstantiatingClassloader.java:329-349`), which make their classes directly; there the synthesis applies the table as it writes, and needs no pass.

Not in the team's stub, `if (false) { // Here will go all the magic expando-stuff. }` in `getClass` (`InstantiatingClassloader.java:168-170`). The stub sees no static argument, and nothing ties it to unboxing (F-502; slice 3, decision 1).

### 2.5 Test first

A JUnit test stamps a program's generic object `Box[\T\](x: T)` and a stamped class of `FortressLibrary` at `RR64`, `CC64`, `ZZ32` and `String`. It asserts that the trigger fires for the first three at both classes, and not for `String`, and that no class is defined while the pass runs. It fails first: no trigger exists.

## 3. The rules on stamped code

The rules apply together, at every flat static argument, never one at a time by a switch. Two measurements show why: a variable unboxed apart from its operators keeps a box at each read and makes the step slower (slice H's rule i alone: 30 % and 24 % slower at one thread, measured; document 1, section 3.4).

### 3.1 Rule a, in its general form

**The rule.** In a stamped class, a call of a dispatching method or function whose arguments, at that call, have leaf types that the stamping fixes, is replaced with a call of the declaration that the dispatch would choose for those types: its unboxed entry where its types are flat (document 1, section 4.1), else its boxed entry.

**Why.** At `T := RR64` the library's generic `+` and juxtaposition are static calls of dispatching functions, `the_function` of `FortressLibrary⚙$=+⟦FRR64⟧✉…` (783 bytes) and of `…juxtaposition⟦FRR64⟧✉…` (374 bytes): an `instanceof` chain over the number types and the array traits that ends in `RR64`'s own operator. Both are above HotSpot's `FreqInlineSize` of 325 bytes, so C2 does not inline them, and each result is a box made inside a call (measured: slice H, section 7; F-302). Slice H's rule a replaced those calls by `simpleDoubleArith`'s helpers: 1.0 and 0.6 ms (7 % and 4 %) off the step at one thread, every round, and 3.1 and 2.9 MB of `RR64` boxes a step (measured: slice H, section 1 and "For FACTS"). It named the three operators and the helpers (review, section 3, option 2d). The general form names neither. It reaches the same calls, and every dispatch at leaf types: `CC64`'s `+` in a stamped `Matrix⟦CC64,…⟧`, and a program's own operators in its own generic code. The general form is not measured (review, section 3, option 2d: "it covers the calls that rule a covered (inferred)").

**Its three parts:**

1. **The dispatch's arms, as data.** The code generator writes, beside each dispatching method and each dispatching generic function, the list of its arms in order: each arm's parameter types, and its callee's owner, name and two descriptors (document 1, section 4.5). Recommendation (Q2): a `static final String` constant in the class, as the layout record is. The alternative: the pass reads the arms off the dispatch's bytecode, an `instanceof` chain (`compiler/OverloadSet.java:1168`). That ties the pass to the bytecode's shape, which any change of `OverloadSet` breaks.
2. **The arguments' types at the call.** A type-flow analysis of the stamped method gives each value its JVM type, from the descriptors of the parameters, the fields read, the calls' results and the casts. Slice H ran ASM's `Analyzer` on every method of every class it touched, with no frames and no wall (slice H, section 10). A value whose JVM type is a payload class or a value object's class has a leaf type: the table says so, and a value object's class is `final` (`compiler/codegen/CodeGen.java:6286`).
3. **The choice.** The first arm whose test holds for those leaf types, every earlier arm's test failing. A test is decided at load only from the leaf's record and the class bytes of its supertypes, read and not loaded. Where any part is missing, the rule does not fire, and the call stays.

**Test first.** Values (harness, `ProjectFortress/one_library_tests/`): a program's generic function `twice[\T extends AdditiveGroup[\T\]\](x: T): T = x + x`, called at `RR64`, at `ZZ32`, at a `CC64` that extends `AdditiveGroup[\CC64\]`, and at a program's reference type below `AdditiveGroup`; and the library's `Matrix.mul` at `RR64` and at `CC64`, which asks `Number` and `MultiplicativeRing[\CC64\]` of it (F-510; `cc64-stress/probes/VectorNumberRing.fss`), where it runs today: R-1356 stops `Matrix`'s element-wise operations at a program's own number type. Shape: in the stamped class at `RR64` and at `CC64`, the call of the dispatching function is gone, and in the stamped class at the reference type it stays. It fails first: no stamped class is rewritten.

### 3.2 Rules c and i, as one rule

**The rule.** In a stamped method, a cell that the method makes and that never leaves it becomes JVM locals of its value's layout, where its reads open its value to a flat type. A cell leaves the method when the method hands it to a closure, a task or a transaction.

**How the prototype found such a cell** (slice H, section 3): its store follows `new MutableFValue; dup; invokespecial <init>`, or `MutableFValue.make`; ASM's `SourceInterpreter` gives each `aload` of the local the stores that reach it; a cell is converted only if each `aload` that it reaches is reached by it alone and is followed at once by `getValue`, or by `swap; setValue` (the code generator's form of a write). The new locals are added after the method's last local, and set to zero at the method's entry: the verifier of class files of version 50 infers types and needs a value on every path. This keeps every other local's number.

Slice H measured c (an `RR64` cell in a `double` local) and i (a `ZZ32` cell in an `int` local) apart: c took 0.7 and 0.6 ms (5 %) off the step, every round; i alone made it 30 % and 24 % slower; i with slice 2's Z was within the spread for C4 and 0.5 ms faster for C5 (measured: slice H, section 1). In the general form they are one rule by representation, applied with rule a and the entries, so a cell's readers take slots when the cell becomes slots.

**Test first.** Shape: the stamped leaf of `Matrix.mul` at `RR64` and at `CC64` holds no `MutableFValue` for its sum, and the sum is one and two `double` locals. Values: a generic function with a local `var` that a closure captures, at `RR64`, `CC64` and `String`; the cell stays, and the values hold.

### 3.3 Rule p: the boxes made and opened apart

**The rule.** A box of a flat type that the method makes and then opens, with the box untouched on the stack between, in straight code, loses its `make`, its casts and its opening; the slots stay on the stack. For a payload, the pair is `make` and `getValue`. For a value object, it is `make$u` and the reads of its fields. For a multi-slot type, every slot is read.

**The prototype.** Slice H's rule p (89 lines of `RR64Unboxer.apart`) took 1.0 and 1.4 ms (9 % and 12 %) more off the step under U at one thread, every round, and removed every `RR64` box of the product's own code (measured: slice H, section 11). It found them where C2 did not: at the leaf's `s := s + get(p,r) other.get(r,q)`, a read with branches and calls lies between a box and its opening (slice H, section 6). A finding for the build: a class that the loader expands keeps the code generator's line-number labels, so the rule must step over a label that no jump names (slice H, "Rules for the skills").

**Later.** p works in straight code only. A box carried across a loop's back edge keeps its `make`. A dataflow over the whole method, the design of the team's `DefUseChains` (F-502), would remove those too. It is a later rung, if the boxes left by site show them (slice H, decision 2).

**Test first.** Shape: in the stamped leaf at `RR64`, no `FRR64.make` is followed, in straight code, by its `getValue`.

### 3.4 Descriptors at stamping: unboxed entries in stamped classes

**The rule.** For each method of a stamped class whose stamped descriptor holds a flat type, the pass adds the unboxed entry that document 1's flatten function gives, with document 1's name. It moves the body into the unboxed entry, and makes the boxed entry a bridge: open the arguments, call the unboxed entry, box the result.

**What it does to the body.** A `double` or `long` parameter takes two words, so every local after a flat parameter moves. The pass renumbers every local of the moved body. It converts each load and store of a flat parameter, and each return of a flat result, to its slots; a multi-slot result is written into the carrier parameter.

**Interfaces and springboards.** A trait's stamped interface at a flat argument declares the abstract unboxed entries of its methods. A trait's stamped springboard (its default bodies) gets the entries too. Each class that implements the stamped interface carries both entries:

- a stamped class, by this pass;
- a class that the code generator compiled at that instance, such as C4's `PView` below `Matrix[\RR64,…\]`, by document 1's rules (its section 4.11).

Both layers compute the entries by the one flatten function, so they agree. Class files stay at version 50 (`InstantiatingClassloader.java:78`, `V1_6`), so an interface has no default bodies, and no implementer may lack an entry.

**Synthesised classes.** The loader writes arrows (`instantiateArrow`, `:1039`), abstract and wrapped arrows (`:1257`, `:1116`) and tuple classes (`instantiateConcreteTuple`, `:2142`) itself. At flat arguments, it writes the unboxed `apply` and the bridges of document 1's section 4.9, and a tuple class's flat fields (document 1, section 4.8). It also writes one new kind: the carrier class of each layout, such as `Slots⟦D;D⟧` (document 1, section 4.3; built in its rung C4, before this rung). The store classes are hand-written (section 4.1).

**Forked arms inside generic declarations (Q5).** A forked arm inside a generic method is a task class that the loader does not stamp, so its code keeps the template's names (slice 2, section 2, item 4, and its fact 5). Recommendation: the loader stamps a generic declaration's task classes with the declaration, so that an arm reaches the stamped entries. Until then, a value of a type parameter crosses such an arm boxed.

**Test first.** Shape: the stamped `Matrix⟦FRR64,16,16⟧` declares `get` at both descriptors; the stamped `__DefaultMatrix⟦FRR64,16,16⟧` and a program's own view compiled at `RR64` both implement both. Values: a read of each through the interface at `RR64`, `CC64`, `ZZ32` and `String`; a forked arm inside a generic function at four threads.

### 3.5 Multi-slot values in stamped code

In the template, a `T` value is one reference, on the stack and in a local. Stamped at `CC64`, it is two `double`s, four words. Locals, fields and descriptors take the slots (sections 3.2 and 3.4).

**The operand stack.** The template's code moves a `T` value with one-word instructions: `dup`, `swap`, `dup_x1`, `pop`. No single JVM instruction moves four words in those ways. So the pass keeps a multi-slot value boxed on the stack between a producer and a consumer that such an instruction separates, opens it where a consumer takes slots, and lets rule p remove the pairs that it can. Recommendation (Q6): the same rule for every flat type, a one-slot `D` or `J` of two words included, rather than a rewrite of each stack instruction by word counts. Measure the boxes left by site in the first rung that stamps at `CC64`.

### 3.6 What replaces rule r: the general read

**Rule r, as built.** At `invokeinterface Matrix⟦RR64,r,c⟧.get`, it tested the receiver. A `__DefaultMatrix` over a specialised array was read in its `double[]` at `i c + j`; a `TransposedMatrix` of one at `j r + i`; any other receiver kept the call and its box (slice H, section 3). It reached 61 % (C4) and 72 % (C5) of the reads in the product's closures directly; the rest went through the programs' views (39 % and 28 %; measured: slice H, section 6). It named two library classes, which a program's view cannot get by the same rule (review, section 3, option 2d; P-190).

**The general read: through descriptors.** At `Matrix⟦RR64,r,c⟧`, the stamped interface declares the unboxed `get$u(II)D` (section 3.4). Every matrix at `RR64` implements it: the stamped `__DefaultMatrix` and `TransposedMatrix`, and a program's view, which the code generator compiles at `RR64`. The leaf's `invokeinterface … get` becomes the unboxed entry, with `int` indices. There is no box, for every matrix, a view included, with no test of the receiver's class. At `CC64` the same read answers two `double`s through a carrier. C2 inlines the read where a call site sees one or two receiver classes. At a site that sees more (C4's leaf sees `PView`, `UnheadsView`, `PlaneView` and the two library classes), the read stays an interface call that answers a `double`. That cost is not measured (estimate: a few nanoseconds a read).

**The dependency on fork 7.** Fork 7's 7a, a library protocol by which a matrix answers its store, offset and strides (the coordinator's determination), is not needed for the general read. 7a is library code: library code that reads through it, such as a leaf that reads the operands' stores at their strides, gets unboxed reads by the same descriptor rule, from the store's entries (section 4.3), and gives C2 loops of array reads that it can vectorise. So the order: the descriptor read first (rung L3), then 7a's reads after the store (rung L4, with document 3). Under P-190, 7a is also the general form of rule r's direct reads (review, section 8).

**Test first.** Shape: the stamped leaf at `RR64` calls `get$u` and makes no box at a read, for a `__DefaultMatrix`, a `TransposedMatrix` and a view. Values: a product of a program's own view by a library matrix, at `RR64` and at `CC64`.

**To measure** in rung L3: the descriptor read against slice H's rule r on microGPT's step, in paired rounds. Estimate: no faster than rule r, whose direct reads made no call, and faster than U without r, whose reads made a box. Rule r took 1.1 ms (C4, every round) and 0.6 ms (C5, mixed) off the step at one thread (measured: slice H, section 1).

## 4. The stamped store layout

### 4.1 How an array stamped at element type E gets E's layout

**Today.** `PrimitiveArray[\T, nat s0\]` holds `mem: JavaArrayStore = makeJavaArrayStore(s0)` and reads `cast[\T\](mem.get(i))` (`ProjectFortress/LibraryBuiltin/NativeArray.fss:15-25`). The store's trait answers `Any` (`Library/FortressLibrary.fss:2536-2549`), over `FortressArrayStore`, an `Object[]`. The store's type does not name the element type. So stamping `PrimitiveArray` at `RR64` cannot change its store by the element type's representation, and slice 3 found the class by its name instead (F-497).

**The store classes are document 3's.** Document 3 designs them as hand-written Java classes of the substrate, one for each kind with the width as data: `FlatStore`, `DoubleStore`, `FloatStore`, `IntStore`, `LongStore`, `BooleanStore` and `MixedStore`, with the boxed `FortressArrayStore` kept for every type without a layout (document 3, section 2.3). This document designs how the loader puts them under a stamped array.

**The design.**

1. **The store's type names its element type.** The library makes the store at `E`: a store factory generic in its element type, its reads and writes at `E`. This is the mark in the library's text that document 3 asks for, which walk can read too (document 3, Q7 and section 9). It is a change of the library's api, made in the library's own way (P-27); document 3 owns its exact form.
2. **At stamping, the store's type at a flat E is represented by the flat store class for E's layout.** The table answers the store's type as it answers `RR64` with `FRR64`: by a substrate class, here chosen by E's layout (P-192: "The Java store classes under the arrays are substrate, as the payload class `FRR64` is; the dimension that stays open is the element type"). The pass gives the stamped class's store field that class's descriptor, and the stamped factory makes that store with E's widths.
3. **The stamped accessors read the store's Java arrays directly.** In any stamped method that calls the store's `get`, `put` or `init` on a store at a flat E, the pass writes each access as `daload` or `dastore` at `i·w + o` (document 3, section 2.5), with the width `w` and each offset `o` as constants of E's layout. Today only the accessors of `PrimitiveArray` and `PrimImmutableArray` call the store (document 3, section 4.1); the rule finds them by the store's type, not by their names. Their unboxed entries (section 3.4) answer E's slots with no box.
4. **The semantics' code, as document 3 asks** (its section 9): the question once at each stamped accessor's entry, after `setTask` in a task's `compute()` (document 3, section 4.1, invariant I3); the access mode emitted by one helper, so that a rung can switch plain access to opaque (document 3, section 4.2, condition 2); inside a transaction, the element's slots (`TXReadElement`, `TXWriteElement`; document 3, section 3); and for a multi-slot element read whole outside a transaction, the check of document 3's section 4.3 (its M1').

**Why this is P-192's form.** The trigger is E's representation. The pass names no library function, and no class of the library's arrays (`PrimitiveArray`, `__DefaultMatrix`): any class whose field has the store's type at a flat E gets the flat store, and every array at every element type, a program's own type included, gets its layout by E's representation. A point for the review pass's P-190 check: the table holds one row for a type of the library's text, the store's type, bound to the substrate as the number types are bound to their payload classes.

**Where the question is asked.** The pass does not copy one method's code into another: C2 inlines the stamped accessors into their callers. So the question stays at each accessor's entry. In a program that never opens an `atomic` block, document 3's begun flag lets C2 hoist the question's load out of a loop (document 3, section 4.1, inferred there). In a program that has opened one, as C5 has, each accessor call asks it. Document 3 asks that a pass that copies an accessor into its caller ask the question once at the caller's entry; the recommendation here (Q4) is to copy no code, and to measure first whether the question's cost at each call matters. The transaction checks, the captured locals' and the store's question at each access together took 1.5 to 1.9 % of the step's samples (measured: F-489, as document 3, section 4.1, cites it).

**Measured basis.** Slice 3's L gave the stamped `PrimitiveArray⟦RR64,n⟧` a `double[]`: it verified, passed every type test of the template's class, and kept every value of the quick checks (measured: slice 3, sections 1 and 4). The layout alone has no speed of its own: against W1's store behind the trait, −0.06, −0.32, −0.45 and −1.16 ms, the first three mixed over five rounds (measured: slice 3, section 1; F-497). A store gains only with unboxed reads (F-500). So rung L4 lands with L3's reads.

**The store object between the array and its elements** costs one field load for each access, which C2 hoists out of loops where it can. With boxed reads, the store in the array object's own field (slice 3's L) and the store behind a trait (W1) differed by less than the rounds' spread in six of eight timings, and the field was faster in the other two (F-497). With unboxed reads, it is not measured. Document 3 keeps the store as an object, so that the transaction, the tests and walk's twin name hand-written classes (document 3, section 2.3). Measure the object against arrays held in the stamped class itself in rung L4 (Q7).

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

What it gives up: a reduction over one field reads a strided array, and an element-wise complex product does not vectorise without shuffles (inferred; not measured). This document first recommended one array per slot, for its handling of mixed kinds and of single-field streams. Document 3's one array for each kind removes the first reason. The second stays a cost, to measure: time `CC64MandelbrotStored.fss` and an element-wise complex product over `CC64` arrays with both layouts in rung L4 (document 3's S3), and take the planar layout only where its gain is beyond the rounds' spread, as document 3, Q1, says. No probe stored a multi-slot element, so nothing in this section is measured.

### 4.3 The store's entries

The stamped accessors (section 4.1, item 3) give `PrimitiveArray⟦E,n⟧` and `PrimImmutableArray⟦E,n⟧` both entries:

- the boxed entries, at the template's descriptors: `get`, `put`, `init00` over boxes;
- the unboxed entries, by flatten: at `RR64`, `get$u(I)D`, `put$u(ID)V` and `init00$u(ID)Z`; at `CC64`, `get$u(I, carrier)V`, `put$u(IDD)V` and `init00$u(IDD)Z`.

A read through any array trait at `E`, as `Matrix⟦E,r,c⟧.get`, reaches these through the unboxed entries of the stamped interfaces and of the stamped `__DefaultMatrix` and `TransposedMatrix` (section 3.6). The access mode, the question and the transaction's path inside each entry are document 3's (section 4.1, item 4). The layout asks of them one thing: a multi-slot element is one transactional element (document 3, invariant I5).

## 5. Mechanics and risks

- **ASM.** The pass uses ASM's tree and analysis jars, already on the class path (`ProjectFortress/third_party/asm/asm-tree-9.10.1.jar`, `asm-analysis-9.10.1.jar`; `PLAN.md`, section 6). ASM's `Analyzer` with its `SourceInterpreter` analysed every method of every class that slice H touched, with no frames and no wall (slice H, section 10).
- **The team's optimizer is no base.** `compiler/asmbytecodeoptimizer/` does not run on today's class files: its inlining stops with a `NullPointerException`, its abstract interpretation overflows its stack model, and its removal of boxes is commented out (F-502; slice H, section 3).
- **Stack-map frames and class-file version 50** (slice 3's finding). The loader writes its class files at version 50 (`InstantiatingClassloader.java:78`, `V1_6`). The pass writes with `COMPUTE_MAXS` and no frames, as slices 3 and H did (slice 3, section 2; slice H's `ClassWriter(COMPUTE_MAXS)`). The JVM verifies a version-50 class by type inference where it carries no frames, and every rewritten class of slices 3 and H verified that way (slice H, section 10). So:
  - the pass uses no construct of version 51 or later: no `invokedynamic`, no interface default or static methods;
  - it sets each new local on every path, at the method's entry (section 3.2);
  - it never computes frames: ASM's frame computation asks for common superclasses (`ManglingClassWriter.FortressClassWriter.getCommonSuperClass`, `compiler/codegen/ManglingClassWriter.java:39-55`), which would load classes during a load.
- **Verification in tests.** `-Dfortress.bytecode.verify=true` runs ASM's `CheckClassAdapter` on each expanded class (`InstantiatingClassloader.java:487-494`). Today it runs before the hook. Move it after the pass, and turn it on in every test of a rung.
- **The expanded classes, for reading.** `-Dfortress.bytecodes.expanded.directory=<dir>` writes every expanded class into `<dir>/expanded.jar` (`InstantiatingClassloader.java:83-100`; slice 3, "Commands"). Shape tests read the stamped classes there.
- **Two copies of the pass's classes.** The loader loads every `com.sun.fortress` class that its `ClassLoadChecker` does not send to the system loader (`InstantiatingClassloader.java:2961`). So generated code's calls of a run-time helper resolve to the loader's own copy, while the pass runs in the system loader's copy, with separate statics (slice 3, section 3, item 6). The pass and the helpers it calls must keep no state that both copies need.
- **One class for each size (F-129).** Each size of a stamped array is a class, and the pass runs once for each. C5's quick check stamps seven `PrimitiveArray` sizes at `RR64` (section 4.1), and C4's row views open sizes at run time (`PLAN.md`, section 4, "Risks"). The pass's time for each class is not measured, and no probe gave the class loader's own share of a run's samples (the probes' "loader" part is the loading of the weights: slice H, section 5). Measure the pass's time at load in rung L2, on both stress programs and the quick checks.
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

  The store's rung adds a mixed layout, `value object Cell(n: ZZ32, x: RR64)`.
- **Both kinds of test:**
  - shape: JUnit, over the stamped classes that `fortress.bytecodes.expanded.directory` writes: the trigger fired; the entries' descriptors; no `make` in a loop;
  - values: harness tests in `ProjectFortress/one_library_tests/`, with walk's twins in `ProjectFortress/tests/` where walk runs them.
- **Verification on** in each such test (section 5).
- **Threads.** Each rung that touches tasks or cells runs its tests at one and four threads.
- **The quick checks unchanged**, as document 1, section 8, says: 7 of 7 at one and four threads, the losses 3.365966947584851 and 3.4242727838717717 at steps 1 and 2, every check line the base's; the two stress programs' asserts (F-511); `perf-probes/unboxed-store/StoreCheck.fss` from rung L4.
- **Each rung's measurement, as the probes took it:** paired rounds of the step at one and four threads, the boxes left by site (`unboxing-sliceH/sites.py`), and the time's parts (`PLAN.md`, section 2, items 2 to 5).

## 7. Rungs

The rungs follow document 1's where they depend on the table and the entries. The joint order is document 1's section 9.

| rung | content | depends on | basis and size |
|---|---|---|---|
| **L1, the hook and the trigger** | the hook in `readAndExpandGenericThing`; the trigger by representation; the record reader; the verification check moved after the pass; no rewrite yet, a log of the classes that the trigger takes | document 1's C1 | slice 3's hook: two calls (measured: slice 3, section 2); 200 to 300 lines, half a rung (estimate) |
| **L2, the rules inside a stamped method** | rule a in its general form, with the code generator's arms data; c with i; p; at every flat static argument, multi-slot values boxed on the stack (section 3.5) | L1; document 1's C2 (the entries that rule a calls) | slice H: 556 lines of code for a, c, r, i and p at `RR64` (measured); r goes, a's general form and multi-slot values come; 900 to 1,400 lines, 1 to 2 rungs (estimate, soft) |
| **L3, entries in stamped classes** | unboxed entries and bridges in stamped classes, interfaces and springboards (section 3.4); synthesised arrows and tuples at flat arguments; task classes stamped with their declarations (Q5); the general read (section 3.6) | L2; document 1's C2 and C4 (C4 builds the carrier classes) | no prototype carried a descriptor; 1 to 2 rungs (estimate, soft) |
| **L4, the store** | the store's type at E (with document 3's api); document 3's flat stores under the stamped arrays by E's layout, interleaved by kind; the stamped accessors' direct access, question and access helper; their entries (section 4); the layouts measured against each other at `CC64` (section 4.2). It is the loader's half of document 3's rungs S2 and S3 | L3; document 3's S1 | slice 3's L: 266 lines (measured); W1's store class (`perf-probes/unboxed-store/store.patch`); 1 to 2 rungs (estimate) |
| **L5, the remaining stores** | the immutable arrays (`PrimImmutableArray`); `PrimImmutableRR64Array` and its `JavaRR64ArrayStore` (F-333), which the general store makes redundant; the other number types' tests | L4 | half to 1 rung (estimate) |

**Size.** 4 to 7.5 rungs (estimate). With document 1's 9 to 11, the work is 13 to 18 rungs (estimate). Document 1's section 9 sets this beside the plan's and the review's estimates.

**What L2 is expected to give.** On the prototypes, slice H's U with Z took 4.3 ms (30 %) and 3.4 ms (23 %) off the layout's step, and with p 4.5 ms (33 %) and 4.0 ms (30 %) off F1's, at one thread, every round (measured: slice H, sections 1 and 11). The general forms are not measured.

## 8. Open questions, each with a recommendation

- **Q1. A multi-slot element's layout.** Recommendation: interleaved, one array for each kind (this document's, for the coordinator to confirm; it agrees with document 3's Q1); the planar layout only where a measurement at `CC64` shows a gain beyond the rounds' spread. Section 4.2.
- **Q2. How rule a learns a dispatch's arms.** Recommendation: the code generator writes the arms as a data constant beside each dispatch; the pass does not read them off the bytecode. Section 3.1.
- **Q3. Whether the pass finds its places by analysis or by marks.** Recommendation: by analysis of the stamped bytecode, as slice H did, which needed no frames and met no wall (slice H, section 10). The alternative, marks that the code generator writes in each template for its `T`-typed places, changes the template's format and adds a second record to keep true. Sections 3.2 and 3.5.
- **Q4. Whether the pass copies a stamped accessor into its caller,** so that the question is asked once at the caller's entry (document 3, section 4.1, asks it of any pass that copies). Recommendation: copy no code; C2 inlines the accessor, document 3's begun flag lets C2 hoist the question where no block was ever opened, and the question's cost at each call is measured before a copy is built. Section 4.1.
- **Q5. Task classes inside generic declarations.** Recommendation: the loader stamps them with their declaration (rung L3). Section 3.4.
- **Q6. Multi-slot values on the operand stack.** Recommendation: boxed across stack instructions, with rule p removing the pairs, for every flat type alike. Section 3.5.
- **Q7. The store object, or the arrays in the array's own class.** Recommendation: the store object (section 4.1), measured in rung L4 against the arrays held in `PrimitiveArray`'s stamped class, as slice 3's L held its `double[]`.

## Sources

- POSITIONS: P-27, P-84, P-180, P-190, P-191, P-192.
- FACTS: F-18, F-129, F-302, F-333, F-497, F-500, F-502, F-510, F-511.
- `perf-probes/unboxing-sliceH/REPORT.md`, sections 1, 2, 3, 6, 7, 10 and 11, decisions 1 and 2, "Rules for the skills"; `perf-probes/unboxing-slice3/REPORT.md`, sections 1 to 4 and decision 1; `perf-probes/unboxing-slice2/REPORT.md`, section 2, item 4, and its fact 5; `perf-probes/unboxing-plan/PLAN.md`, sections 2, 4 and 6; `reviews/array-design-decisions-2026-12-12.md`, sections 0, 1.6, 2, 3, 6, 8 and 10; `reviews/array-store-memory-model-2026-12-13.md`, sections 1 and 2.2; review-queue item 661; `coordinator/BOOT.md`.
- The code, at `5f0e12f1b2`: `runtimeSystem/InstantiatingClassloader.java`; `runtimeSystem/Instantiater.java`; `runtimeSystem/Transaction.java`; `compiler/runtimeValues/FortressArrayStore.java`; `compiler/codegen/ManglingClassWriter.java`; `compiler/codegen/CodeGen.java`; `compiler/OverloadSet.java`; `compiler/optimization/Unbox.java`; `ProjectFortress/LibraryBuiltin/NativeArray.fss`; `Library/FortressLibrary.fss`.
- The specification: `Specification/basic/memory-model.tex:69-75`, `:133-136`.
