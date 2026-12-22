<!-- Design document 5 of the representation work: what declaration-site variance, the team's `covariant` keyword (P-62), asks at run time of the class loader's stamping, of the run-time type descriptors, of dispatch and of the table of representations; the ways to make the class of `C[\Dog\]` serve where that of `C[\Animal\]` is expected, with what each costs; the way that the evidence favours; and what each rung of `00-rungs.md` must decide now or leave open, so that variance can be built later without redoing it. Written on 2026-12-22 by an Opus worker for the coordinator, from the sources that `reviews/items-685-689-690-2026-12-20.md`, section 4, names, on the code of `e95e207f4e`, to which `main` has added nothing under `ProjectFortress` or `Library`, and on documents 00 to 02 as revised at `3fa93f7391`. The probes ran on the base build of that code; `perf-probes/variance/run.sh` runs them again. Nothing was timed, and nothing in the tree was changed. Paths are under `explorations/` unless they start with `Documentation/`, `Library/`, `Papers/`, `ProjectFortress/` or `Specification/`; Java and Scala paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# Variance at run time

Under `trait C[\covariant S\]`, a `C[\Dog\]` is a `C[\Animal\]`. The checker accepts this today, and neither path runs it (R-404). The keyword is future work (P-62). But the table of representations and its dispatch are built next, and P-198 asks that they be designed against everything that the team's sources specify.

## 0. The answer in short

- **The representation design holds under variance.** A type that has a layout has no other type below it, so every value of a trait at a flat covariant argument is of exactly that stamped instance. The unboxed entries of documents 1 and 2 stay sound there as they are. The table needs no row and no field for variance.
- **What makes it hold is a rule that the checker does not enforce:** only a trait's static parameter can vary, never an object's. All the team's sources say so. The checker accepts the modifier on an object (R-1620), so that is repaired before a value object is unboxed.
- **A read at a wider type gives a box.** `C[\Number\]` fixes no representation, so the value is boxed there anyway (P-191). What is missing is a method that every instance of `C` answers and that returns the box.
- **The way that the evidence favours:** one JVM interface for the trait `C` itself, above all its instances, whose methods take and answer boxes; and type tests that compare the static arguments through the run-time descriptors. The team's library writes this by hand, as `AnySingleton` above `Singleton[\T\]`. It costs a type without the modifier nothing.
- **Four things to decide now,** in rungs C1, C3, L2a and L3a (section 7). The other rungs need nothing, or one sentence.
- **No question for the curator.**

## 1. The words, and the rule in the team's words

- **stem**: a generic trait without its arguments, `C` of `C[\Dog\]`.
- **instance**: the class or interface that the loader stamps from a template at given arguments. `C⟦Dog⟧` is the interface of `C[\Dog\]`.
- **a type fixes its instance** where every value of the type implements the type's own stamped interface. Without variance, every type does. With it, `C[\Animal\]` does not: a value of it can be a `CImpl⟦Dog⟧`, which implements `C⟦Dog⟧` alone.
- **exact entry**: a method of an instance, at the instance's own types, as `item()LDog;`, with its unboxed twin where document 1 gives one.
- **general entry**: a method that every instance of a stem answers, whose varying positions hold boxes, as `item()LAny;`.
- The words of documents 1 and 2 hold here: slot, layout, flat, box, leaf type, stamping, the pass, boxed and unboxed entry.

**The rule.** The team's 2012 restart of the specification gives it (`Documentation/Specification/Prose/Language/types.tick:322-339`): "A static parameter of a trait declaration may be declared with the `covariant` modifier." One instantiation is a subtype of another "if the argument instantiating each covariant parameter in the first instantiation is a subtype of the corresponding argument in the second instantiation, and the argument instantiating each non-covariant parameter is the same in both". P-25 cites this chapter as the designers' later word.

What the sources say beside it:

| point | the restart, 2012 | the POPL 2019 paper | the parser and the checker |
|---|---|---|---|
| which parameters vary | a trait's (`types.tick:322-323`) | a trait's; those of objects "are always invariant" (`Papers/Variance/lang.tex:113-115`) | any: the modifier on an object passes (section 2.2) |
| `contravariant` | not there; an arrow's parameter type is invariant, and a coercion "replaces what in some languages is handled by contravariance" (`:490`, `:531`) | there, with arrows contravariant in their domain | there |
| two instances above one type | exclude each other only where covariant arguments do (`:355-360`); a type below two needs one instance below both (the note, `:361-376`) | the same, as the Ancestor Meet Rule (`lang.tex:371-397`) | every pair of different arguments excludes (R-850) |
| run time | nothing | dispatch needs "the static types of method invocations" (`motiv.tex:320-321`) | nothing |

- An object type "has no strict subtype other than `Bottom`" (`types.tick:381`). A comment in the team's 2012 dispatch paper met the same limit: "objects cannot have covariant type parameters" (`Papers/Welterweight/dispatch.tick:419`).
- `contravariant` is part of what P-62 defers, and the paper, the later source, has it. So the design below serves both. The restart's reading, a coercion in place of contravariance, needs less, not more.

**The run-time half has traces of the team's.** The research of 2026-12-20 found no team design for it. There is none, but these four show where the team was going. The first two are from the notes of David Chase and Karl Naden on the JVM mapping, the third is the code's, and the last is Naden's; all of it was in the tree by the team's last commit, of 2012-08-31.

- `Papers/Implementation/TypeMapping.tex:171-173` lists variant generics among the types that no Java type represents directly, and stops at "We are scared of contravariant generic types."
- `Papers/Implementation/MethodMapping.tex:435`: covariant relationships "may be costly if mapped directly onto Java types", above all where the parameter is bounded by `Any`, since "Tuple and Arrow type relationions are far too large to encode into the Java type system". Either that case is forbidden, or "it can be implemented by wrapping values, and using a method to implement strict equality".
- The code has the places for it. The translation data beside each template was to hold each parameter's "variance relation with the generic type" (`MethodMapping.tex:142`): a number that is always written 0 (section 2.3). A dispatch arm's test carries a variance, with "if interesting variance, change it here" at a trait's arguments (`compiler/OverloadSet.java:1378`). A functional method's result has "This will need to generalize for covariant types, I expect" (`compiler/codegen/CodeGen.java:4785`).
- Naden worked the value through: an `O1[\String\]` read at `T1[\Object\]`, with the bound taken from the descriptor (`Papers/RuntimeInstantiation/2012-6-15 return type instantiation restrictions.txt:357-411`).

## 2. What each path does today

Observed on the base build of `e95e207f4e`, against the compiler's prelude, at one thread. `perf-probes/variance/run.sh` prints all of it. Class names are shortened here: `C⟦Dog⟧` stands for `CovRead$C⟦CovRead$Dog⟧`.

### 2.1 The upcast at run time

All the programs share `trait C[\covariant S\] getter item(): S end` and `object CImpl[\S\](item: S) extends C[\S\]`. A `CImpl[\Dog\]` is used as a `C[\Animal\]`.

| the use | program | compiled |
|---|---|---|
| bound, passed, returned, held in a field | `CovBind` | runs: "bound, passed and held" |
| a dotted call, `a.item` | `CovRead` | dies: `IncompatibleClassChangeError`, "Class CImpl⟦Dog⟧ does not implement the requested interface C⟦Animal⟧" |
| the same at two representations, a `C[\ZZ32\]` read as a `C[\Number\]` | `CovNumber` | dies alike |
| in a generic function stamped at `T := Animal` | `CovGeneric` | passes as a `T`; dies at the call on a `C[\T\]` |
| a `typecase` clause at `C[\Animal\]` | `CovTypecase` | **silent**: "no C of Animal" |
| dispatch from a call typed at `Object`, with an arm at `C[\Animal\]` | `CovDispatch` | **silent**: "the arm at Object" |
| a `C[\C[\Dog\]\]` read as a `C[\C[\Animal\]\]` | `CovNested` | dies at the first call |
| the contravariant twin, a `D[\Number\]` called as a `D[\ZZ32\]` | `ContraNumber` | dies alike |

Walk refuses the binding itself: "RHS expression type CImpl[\Dog\] is not assignable to LHS type C[\Animal\]". Its `typecase` answers as the compiled one does.

**Why passing works and calling does not.** The JVM's verifier takes any reference where a descriptor names an interface. Only four things look at the interface: a call through it, `instanceof`, `checkcast`, and the descriptors' subtype test, which asks `Class.isAssignableFrom` (`compiler/runtimeValues/RTTI.java:25-29`). `JvmShapes.java` shows each on hand-made classes. So the upcast itself needs no code, and the names of static types in descriptors can stay as they are.

**A class is checked everywhere.** `value object Tag[\covariant S\](x: RR64)` passes the checker, and the program that hands a `Tag[\Dog\]` to `read(t: Tag[\Animal\])` fails verification at load, `VerifyError`: the type `Tag⟦Dog⟧` "is not assignable to" `Tag⟦Animal⟧` (`CovObject`). So the JVM gives an object's class no variance at all.

### 2.2 What the checker takes

- **It refuses rightly** a method of a covariant trait that takes the parameter (`CovDirect`), and two overloads at `C[\Animal\]` and `C[\Dog\]` whose results do not nest (`CovExcludes`: the Return Type Rule reads the subtyping by variance).
- **It accepts the modifier on an object's parameter** and reads the object type as covariant (`CovObject`; R-1620).
- **It accepts a covariant parameter in an invariant place of an `extends` clause:** under `trait Q[\covariant X\] extends P[\X\]`, with `P` invariant, a `Q[\Dog\]` is taken as a `P[\Animal\]`, and `p.takes(Cat)` type-checks on a value made for dogs (`CovOverInvariant`; R-1621). Naden: "we cannot declare a type parameter to be covariant and then use it in a invariant position in the extends clause" (`2012-7-12 using constraints.txt:243-244`).
- **Its exclusion test reads every parameter as invariant** (R-850).

### 2.3 What the run time already holds

- **The descriptors answer the static arguments.** The descriptor class of `CImpl` answers `C`'s first argument, and the descriptors of the stems extend each other as the traits do. `RttiProbe` asks the real descriptors of `CovRead` a structural question: is the stem `C`, and is the value's argument below the wanted one? Its answers beside today's test:

      CImpl of Dog under C of Animal: the arguments nest true; today's test on C of them false; the structural test true
      CImpl of Animal under C of Dog: the arguments nest false; today's test on C of them false; the structural test false
      CImpl of ZZ32 under C of Number: the arguments nest true; today's test on C of them false; the structural test true

- **The translation data has the place for the mark, and holds 0:** `(trait,[(type,S, 0)])` for `C[\covariant S\]`. The loader already reads this data for the owner of a call that stamping renames, to choose `invokeinterface` or `invokevirtual` (`runtimeSystem/MethodInstantiater.java:244-256`).

### 2.4 The covariant types of today

Tuples and arrows vary without a keyword. They are the team's two worked cases, and each uses another way.

- **A tuple is made again** at the wider type, from its elements, and its type test runs element by element (`TypeMapping.tex:152-154`). `TupleUp` runs.
- **An arrow is wrapped** in an object of the wider arrow class (`TypeMapping.tex:169`). `TupleUp` runs both a `Dog -> Dog` and an `Animal -> Dog` as a `Dog -> Animal`.
- **Each fails where a place was missed.** An overloaded function returned at an arrow type dies, since only a call through a local variable converts it (R-1422). A type test at a static parameter `T`, stamped at `(Animal, Animal)`, answers "does not fit" for a pair of `Dog`s, where the same test written at the type answers "fits", and walk answers "fits" to both (`TupleAtT`; R-1622). Stamping writes a plain `instanceof Tuple⟦Animal,Animal⟧` (`runtimeSystem/MethodInstantiater.java:341-345`).

The second failure is variance's own lesson: a test that is right in code written at a type can be wrong in code stamped at it.

### 2.5 Dispatch needs the static type of the call

`CovInstance` is the paper's example (`motiv.tex:313-360`) in one component. `Cell` is invariant:

    wrap(x: C[\Animal\]): Cell[\Animal\]
    wrap[\P extends Animal\](x: Sub[\P\]): Cell[\P\]      (Sub[\P\] extends C[\P\], covariant too)

The checker accepts the pair, since `P := Animal` always fits. For a `Sub[\Dog\]` passed as a `C[\Animal\]`, the dispatcher reads `P := Dog` from the value and answers a `Cell[\Dog\]`: "ClassCastException: Cell⟦Dog⟧ cannot be cast to Cell⟦Animal⟧".

P-48 already gives the rule: the instance of a declaration that only dispatch reaches is bounded "at run time, by the static type that the checker gave the call". R-538 is the row for it. Without variance a wrong instance can be seen. With variance it breaks a well-typed program.

## 3. The ways

Each way makes a value of the class `CImpl⟦Dog⟧` serve where a `C[\Animal\]` is expected. The last column says what happens where the representations differ: a `C[\ZZ32\]`, whose item is a bare `int`, read as a `C[\Number\]` or a `C[\Any\]`.

| | way | who did it | the two representations |
|---|---|---|---|
| A | A function in the source makes a new object at the wider type. | the library today (`upward` in `Library/CovariantCollection.fss`; the specification's `widen`, `trait-parameters.tex`, "Where Clauses") | the new object holds boxes |
| B | The stamped interface extends the stamped interface of every supertype: `C⟦Dog⟧` extends `C⟦Animal⟧`, `C⟦Object⟧`, `C⟦Any⟧`. | considered for tuples and for generics (`TypeMapping.tex:152`; `MethodMapping.tex:435`) | a bridge for each wider type; each returns the box |
| C | The value is wrapped where it is upcast. | arrows; Chase and Naden's suggestion for generics (`MethodMapping.tex:435`) | the wrapper boxes at each call |
| D | The value is made again where it is upcast. | tuples | each item is boxed at the upcast |
| E | One interface for the stem, above every instance, with general entries. Tests compare arguments through the descriptors. | the team's library, by hand: `AnySingleton`, with `getter x(): Any`, above `Singleton[\T\](x: T)`; `AnyCovColl`, above every covariant collection (`Library/CovariantCollection.fss:118-126`; at `a874948ac` too) | one bridge in the class; it returns the box |
| F | Supertypes are added late: injected at run time, or recorded in one run and added at load in the next. | the team's list (`TypeMapping.tex:192-200`) | as B |
| G | The call site looks the method up in the value's own class, by `invokedynamic`. | no one here; possible since class files went to version 69 (P-199) | the site calls the exact boxed entry |
| H | All instances of a variant trait share one interface, and none is stamped. | Java's erasure | every read boxes, at an exact type too |

## 4. How they compare

**What every way pays.** A program that asks a `C[\ZZ32\]` for a `Number` gets a box at each read. No way avoids it, because `Number` fixes no representation. The team's note says the same of a trait type whose instance is unboxed: "Box the object or similar techniques" (`Specification/appendices/future.tex:40`). So the ways differ in where the box is made, not in whether.

**A, a source function.** It serves only where the programmer writes it, so it is no variance. It is the workaround that stays until then.

**B, supertypes at stamping.**
- It fits the JVM best: tests, casts and calls work as today.
- It must be complete when the class is made, since the JVM adds no interface to a loaded class (known, not probed).
- `ZZ32` has 17 types above it in the one library, itself among them, and `RR64` 13 (`supertypes.py`). So one covariant parameter at `ZZ32` gives 16 further interfaces and 16 bridges for each method that names it. Two parameters give 17 × 17 = 289 instances, and a pair of `ZZ32` as the one argument gives no fewer.
- It cannot be complete at all where an argument is an arrow, contravariant in its parameter by the specification (`Specification/basic/types-vals-vars.tex:456-457`): an `Animal -> Dog` lies below `S -> Dog` for every `S` below `Animal`, and more of them can load later. Nor can it be complete for a contravariant parameter, for the same reason.
- Making a class is slow today, and the plan is to make fewer (`reviews/architecture-debt-2026-12-22/RANKED.md`, item 2).

**C, a wrapper.**
- Nothing marks an upcast. The checker accepts it as subtyping and the code generator writes no instruction for it (`CovBind`). A build would have to find every place where a value enters a wider type. R-1422 is one place missed for arrows.
- The wrapper is another object. `SEQV`, `typecase`, dispatch and the descriptor must all look through it, or a program sees that its object changed: P-168 gives a reference object one identity, and P-193 rules out an observable representation. Without the looking through, this way is **ruled out by P-193**.
- An arrow escapes this, since a function has no identity that the specification promises.

**D, a copy.** **Ruled out by P-168 and P-193 for reference objects:** the copy has another identity, and its class is another instance, so a `typecase` at `C[\Dog\]` no longer matches. It is right for tuples alone.

**E, the stem's interface.**
- One interface for each stem, not for each instance, and one more method for each method that names a varying parameter.
- It needs nothing at an upcast, so no place can be missed.
- It serves a contravariant parameter alike: the general entry takes a box.
- An argument that is a tuple or an arrow is no special case. The item comes out as a box and is converted at the read, by the casts of today. `StemByHand` shows it: a pair of `Dog`s, read through the stem, passes a test at `(Animal, Animal)`. So a parameter bounded by `Any`, which Chase and Naden would forbid or wrap, needs neither.
- Its cost is the type test: today one `instanceof`; for a type that does not fix its instance, the value's descriptor, an interface test, a getter and a comparison for each varying argument. Not measured.
- **It runs already, written by hand.** `StemByHand` declares `trait AnyC  getter itemV(): Any end` above `C[\S\]`, and one call site reads a `CImpl` of `ZZ32`, of a two-field value object, of `Dog` and of a pair. Both paths print `42`, `3.5`, `dog` and `dogdog`. So the calls need no new mechanism of the loader. The code generator lacks one: the bridge of section 5.2.

**F, late supertypes.** No JVM offers injection: the team's "not yet supported in any JVMs" (`TypeMapping.tex:197`) still holds of JDK 25 (known, not probed). The recorded form makes a program's first run and its second run differ in speed, and needs a complete way under it for what no run has recorded. It can only be an optimisation. In the form that the team wrote first, "for well-known types", it is **ruled out by P-190**.

**G, a look-up at the call site.** It adds nothing to the classes, and its calls are as sound as E's. It needs a cache at each site for the classes it meets, method handles through the class loader, and a rewriting of `invokedynamic` at stamping, which the instantiater does not have: its method for it is commented out (`MethodInstantiater.java:351-356`). The type tests stay E's. It can replace E's calls later, behind the same question (section 5.2), if a measurement asks for it.

**H, one shared interface.** **Ruled out by P-191:** at `C[\ZZ32\]` a static type fixes the representation, and the read would still box. E keeps the stamped interface for exactly this case.

**The one that the evidence favours is E.** It is complete for every argument, needs no marking of upcasts, keeps today's unboxed calls where the type fixes the instance, and costs an invariant trait nothing. The team wrote it by hand where its library holds unlike instances in one collection. It is not the way that Chase and Naden's note names for generics, which is C; C falls on the two grounds above, the unmarked upcast and the second object.

## 5. The design

### 5.1 Why the table does not change

**A flat type fixes its instance.** A type has a layout only if it is a built-in number type, a value object whose fields are all flat, a tuple of flat types, or `()` (document 1, section 2.2). None of these has another type below it:

- An object type has no strict subtype, and its own static parameters are invariant (section 1).
- A tuple of types with no strict subtype has none.
- `Bottom` is never a static argument (P-48).

So under a covariant parameter, `C[\ZZ32\]` has one instance below it: itself. A call on it may use `C⟦ZZ32⟧`'s unboxed entry. This answers the point that `reviews/representation-design-types-2026-12-22.md`, section 6, leaves for this note:

- *Can a flat type vary in an argument that a field names?* No: the argument's type would be flat too.
- *Can it vary in an argument that no field names,* as `Tag[\S\](x: RR64)`? It could, and a bare `double` would then lose whether the value is a `Tag[\Dog\]`. The rule that an object's parameters do not vary is what forbids it, so the checker must enforce the rule (R-1620) before rung C2a unboxes the first value object of a program.

**Contravariance is the other way round.** Every type below `D[\ZZ32\]` includes `D[\Number\]` and `D[\Any\]`. So a flat contravariant argument does not fix the instance, and the call takes the general entry with a boxed argument.

**The rule, in one function.** A static type fixes its instance if each of its static arguments does so by its parameter: an invariant one always; a covariant one where the argument has no strict subtype; a contravariant one where the argument is `Any`. Call it `fixesInstance`. Today it answers true for every type.

**An array's store never varies.** `JavaArrayStore[\E\]` takes an `E` in `put` and `init` and answers one in `get`, so its parameter can carry no modifier. The same holds for the library's array traits, `ReadableArray` among them, which declares `init(i: I, v: E)` (`Library/FortressLibrary.fsi:1640`). An immutable container with a covariant trait above it still holds a store of its own element type. Its general entry reads one slot and makes one box. No array is ever converted.

### 5.2 Calls

- **Where the receiver's static type fixes the instance:** as documents 1 and 2 say, on the exact interface, unboxed where there is a slot.
- **Elsewhere:** the general entry on the stem's interface. The result is cast to the call's static type by `generalizedCastTo`, which already makes a tuple again and wraps an arrow.
- **The general entry's descriptor** is the method's own with each varying parameter read as `Any`, flattened as any other. A position that names no varying parameter keeps its slots, so `get(i: ZZ32): S` takes a bare `int`, and a method that names none has its ordinary entries on the stem's interface. That is the case of the sign-refined numbers (P-80): in the probe `Q3Phantom`, no method names a flag, so nothing there would box because of variance.
- **A trait with an invariant parameter beside,** as `M[\K, covariant V\]`, has one such interface for each `K`.
- **The body stands in each object's class,** as every inherited method does (F-372). It is a bridge from a wider declared result to a narrower one. The code generator writes such bridges today (F-455), but only between two trait types, never to the class's own static parameter: a generic object whose `item(): S` defines an inherited `item(): Any` dies at the call, `AbstractMethodError`, where a plain object at `ZZ32` runs (`NarrowAtParameter`; R-1623; `narrowsReturnType`, `CodeGen.java:1534-1545`). That gap is a defect without variance too, and the general entry is the same bridge. `StemByHand` goes round it by a getter of another name.
- **It is no default method of the interface.** Document 1 gives none (Q11), and variance adds a reason: an object below two instances would inherit two defaults, and the JVM refuses the call: "Conflicting default methods: CDog.itemV Stem.itemV CAnimal.itemV" (`JvmShapes`).
- **Functional methods and generic methods** reach the body through a forwarder and a finder of their own, which make the same choice (by reading).
- **In a template,** `c.item` for `c: C[\T\]` is exact at `T := ZZ32` and general at `T := Animal`. The loader chooses as it stamps, at the place where it already reads the owner's translation data (section 2.3).

### 5.3 Tests, casts and descriptors

- A test or a cast at a type that does not fix its instance asks the value's descriptor: the stem, then each argument, by its variance. `TupleRTTI` and `ArrowRTTI` do this for the two built-in cases.
- Three functions decide all of it today: `generalizedInstanceOf` and `generalizedCastTo` (`runtimeSystem/InstantiatingClassloader.java:2409`, `:2439`) and `RTTI.runtimeSupertypeOf`. The fourth place is stamping, which passes a type instruction on without asking them (R-1622).
- The team's restriction holds: a stem appears once above a type, or a unique lowest instance does. So the descriptor's one getter for each stem answers the lowest instance.

### 5.4 Dispatch

- **An arm's test** uses the parameter's mark where today's code writes 0 (`OverloadSet.java:1370-1395`).
- **An arm's instance** takes its upper bound from the static type of the call (P-48; R-538). **No new argument is needed** (by reading, not run): a dispatcher's own result type is that static type. A plain dispatcher's is written in it. A generic one's holds the call's static arguments, since the loader stamps the dispatcher at them (F-45, F-136). So the arm matches its declared result type against the dispatcher's. `generateCall` already builds the structures of the arms' result types for this and never reads them (`return_type_structures`, `OverloadSet.java:1548`, `:1569`).
- **Its limit:** where a call has several most specific declarations, its static type is the intersection of their results (P-60), and one dispatcher's result type is wider than that.

### 5.5 Walk

Walk's values carry no representation, so it needs only the subtype test by variance (`interpreter/evaluator/types/FTraitOrObject.java:210`, beside the tuple's in `FTypeTuple.java:93`) and the choice of an instance.

## 6. When it is built, and in what pieces

P-62 stands: future work. No rung of `00-rungs.md` waits for it. All sizes are estimates.

| piece | content | after | size |
|---|---|---|---|
| V1, the checker | exclusion by variance (R-850); the modifier refused on anything but a trait's type parameter (R-1620); the `extends` clause's places (R-1621); the error list that leaks into the next component (R-1607) | nothing. R-1620 alone goes before C2a | 1; R-1620 alone 0.25 |
| V2, the run time | the mark in the translation data; the stem's interface and the general entries, with R-1623's bridge; the tests, casts and calls, R-1622 among them | NC; L3a, whose entries it stands beside | 1.5 |
| V3, dispatch | the marks in the arms; the instance under the call's static type, which closes R-538 | C3 | 1 |
| V4, walk | the subtype test and the instance | V1 | 1 |

R-538, R-1622 and R-1623 are owed without variance too. R-538 is V3's larger half and can go right after C3.

## 7. What each coming rung must do, or leave open

**To decide now.** Four rungs would otherwise build an assumption that variance breaks, and in C3 and L2a it would break without an error:

| rung | what it must do |
|---|---|
| **C1, the table** | State the rule "a flat type fixes its instance" beside the recursive rule, with its ground: an object's static parameters do not vary. Hold `fixesInstance` (section 5.1) in the run-time core, answering true today, for the three rungs below. Give an answer that reads a trait type's arguments only where they cannot vary. The store's row is the one such answer, and its `E` never varies (section 5.1); every other trait type stays boxed, whatever its arguments. No row and no field for variance. |
| **C3, static choice and dispatch** | Write each arm's test in the arms data as the parameter's **type**, its stem and arguments, not as one JVM class name; `TypeStructure`, from which the data is derived, holds both, and a variance. Add each arm's **declared result type**, which section 5.4 needs. The choice function answers "none" at a test whose type does not fix its instance, so the call keeps its dispatch. Without this, the function looks for `C⟦Animal⟧` among the classes above `CImpl⟦Dog⟧`, does not find it, and chooses a less specific arm with no error (by reading). |
| **L2a, rule a in stamped code** | The same function on the same data, so the same answer. It adds no test of its own on a stamped trait's class name. |
| **L3a, entries in stamped classes** | Keep the boxed entry on **every** stamped class and interface, also where no call of its day needs it: the general entry returns what it returns. Take an unboxed entry through a stamped interface only where `fixesInstance` holds for the receiver's static type. |

**One sentence each:**

| rung | what it must leave open |
|---|---|
| **NC, the name encoding** | Its decoder answers which class holds the methods of a type (`RANKED.md`, section 5, item 10). Variance adds an answer there: the stem's interface. So the stem and each argument come out of a name as values, and a stem without arguments has a name of its own. |
| **SA, the store's api** | `E` stays in `put` and `init`, so the store's parameter is invariant. Nothing to add. |
| **L1, the hook and the trigger** | Nothing. The choice of entry is made where stamping renames a call, on every stamped class, and not in the pass, which runs only where an argument completes a layout. |
| **C2a, one-slot arithmetic** | After R-1620's repair, for the value objects of a program. Its rules at the built-in types need nothing. |
| **C5, closures** | An arrow keeps its wrapper, so an arrow's type fixes its instance by conversion. The wrapper answers the unboxed `apply`, as section 4.9 of document 1 has it. R-1422 is a place where the conversion is missing today. |
| **C7b, the tuple classes** | A tuple at a wider type is made again from its elements, through the elements' untyped getters. Flat fields keep those getters, which box. |
| **L4a and L4b, the stores** | Nothing: a store follows the argument of the object that holds it. |
| **V7, the views protocol** | A method that answers a store of `E` cannot stand in a trait covariant in `E`. It belongs in `Matrix`, which is invariant, as planned. |
| **F8i-a, the typed index's type** | Its checked conversion is a type test: it goes through `generalizedInstanceOf`, as every rung's tests and casts do. |

**Nothing at all:** K3, K5, S1, LT, C2b, C4, C6, C7a, F8l, C8, L2b, S5, F8i-b, L3b, S4a, S4b, and the optional C9, C10 and L6. They work on slots, cells, tasks, stores and fields, and none of them asks which instance a trait type has. The rungs that have landed, K1, K2, K4 and F1477, need no change. F1477's registry answers `Object` for two instances of one stem, which the verifier takes at an interface (F-537).

**The batch of `RANKED.md`,** if it comes first: its rung 17, one plan for each class of what stands at each name and signature, is where the general entry would be written, once.

## 8. Sentences for documents 00 to 04

This note changes none of them. These are the sentences that it would add.

- **00, row C1:** "holds `fixesInstance`, which answers true today (`05-variance.md`, section 7)"; its "awaits" cell loses the design note on `covariant`.
- **00, row C2a, "depends on":** "R-1620 fixed, a variance modifier on an object's static parameter, for a program's value objects".
- **00, row C3:** "each arm's test is written as a type, with the arm's declared result type beside it (`05-variance.md`, section 7)".
- **00, row L3a:** "the boxed entry stays on every stamped class and interface; an unboxed entry is taken only where the receiver's type fixes its instance".
- **00, "Later, and optional":** the pieces V1 to V4 of section 6.
- **01, section 0, "leaf type",** in place of "The design note on `covariant`, owed before rung C1's brief, checks this against P-62: under it, `C[\Dog\]` lies below `C[\Animal\]`.": "Declaration-site variance leaves this true: only a trait's static parameter can vary, and a trait was never a leaf (`05-variance.md`, section 5.1)."
- **01, section 4.4,** to the first input: "each test is the parameter's type, not a JVM class alone". To the answer "none": "or where a test's type does not fix its instance".
- **01, section 4.5,** to "The arms data": "Each arm's declared result type is in the data too: under P-48 it bounds the instance of a generic arm by the dispatcher's own result type (R-538)."
- **01, section 4.9, Q11,** a second reason: "Two default bodies for one entry, inherited from two instances of one trait, conflict, and the JVM refuses the call (`perf-probes/variance/JvmShapes.java`)."
- **02, section 3.1, item 3:** "The set of JVM types decides a test only at a type that fixes its instance."
- **02, section 3.4:** "The boxed entry stays on every stamped class and interface, also where no call needs it."
- **02, section 4.4:** "`E` stands in `put` and `init`, so the store's parameter can never carry a variance modifier."
- **03, section 1 or 2.1:** "A store's element type is the argument of the object that holds the store. A read through a covariant trait at a wider type boxes the element and never converts the store."
- **04:** none.

## 9. What was not done

- **No speed was measured.** The cost of a structural type test, and of a general entry's interface call, is owed when V2 is built.
- **The general entry was not built,** only written by hand in Fortress. Its flattened form beside `L3a`'s entries is by reading.
- **Section 5.4's claim that no new argument is needed** is by reading. V3's first test is `CovInstance`.
- **Union types at run time.** The paper instantiates a parameter at a union of two arguments' types. Compiled dispatch lets the arm fail there (`OverloadSet.joinStackNoUnion`), and P-48 gives the bound in its place. So variance asks for no union classes.
- **The probes ran against the prelude,** the base build's compiled library. No library trait uses the modifier (P-62).
- **A question for the curator:** none. `contravariant` differs between the sources, but P-62 names it, the later source has it, and this design serves it either way.

## Sources

- **The team's:** `Documentation/Specification/Prose/Language/types.tick`; `Papers/Variance/` (`lang.tex`, `motiv.tex`, `resolve.tex`) and `research/extracts/ParkPOPL2019-extract.md`; `Papers/Implementation/TypeMapping.tex`, `MethodMapping.tex`; `Papers/RuntimeInstantiation/`, the notes of 2012-6-15 and 2012-7-12; `Papers/Welterweight/dispatch.tick`; `Papers/Types/journal/justificationOfRTR.tex:499-566`; `Specification/appendices/future.tex:28-44`.
- **POSITIONS:** P-25, P-26, P-48, P-60, P-62, P-80, P-168, P-190 to P-193, P-198, P-199. **FACTS:** F-18, F-45, F-136, F-372, F-376, F-455, F-521, F-537. **Rows:** R-404, R-538, R-850, R-851, R-1422, R-1607, R-1620, R-1621, R-1622, R-1623.
- **Reviews:** `reviews/items-685-689-690-2026-12-20.md`, section 4, and its Fable read, section 3; `reviews/representation-design-types-2026-12-22.md`, section 6; `reviews/architecture-debt-2026-12-22/RANKED.md`; `reviews/popl2019-rules-map.md`; the probe `Q3Phantom` (`reviews/flattening-questions-ways/`, in the history before `84aef6a4f`).
