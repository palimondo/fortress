<!-- Cold read of runs/chunks/sizes/clean.txt (25 FACTS entries on sizes, typecase and the compiled dispatcher), read with only CLAUDE.md and the fortress-repo skill (core and allowed references). -->

# Cold read: sizes chunk

Read with `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` and its references `compiler.md`, `interpreter.md`, `library.md`, `records.md`, `tests-writing.md` and `gate.md`. I did not read POSITIONS, FACTS, the ledger, reports or git. So I know a cited P-, F- or R- number only from what the entry or the skill says about it.

## Problems that recur across entries

- **"contested"** (R-962 in F-20, F-129 and F-140; R-683 in F-146; R-1064 in F-382; R-1209 in F-71). `records.md` lists `CONTESTED` as a ledger status, but only the row template defines it, and I may not read that. No entry says what is contested or what a worker should do while it stays open. For R-962 only, the skill answers the practical question: `interpreter.md` and `compiler.md` say "Assert no value for it in a test."
- **R-962 against P-173.** F-20 says "P-173 makes it a `ZZ32`; which reading holds is contested". If the curator has decided, I cannot tell what is still contested. It may be the decision itself, or only what happens at 2^31 and above, where a `ZZ32` cannot hold the value. This is unclear wording.
- **P-40 is never explained.** F-35, F-67, F-69 and F-140 cite it ("It builds P-40"), but no entry says what it decided. F-35 suggests it covers dead sizes and the removal of sizes from 17 vector and matrix operators. That is a guess.
- **`XXX` tests that gate correct refusals** (F-67, F-69, F-140). `tests-writing.md` defines an `XXX` test as one that "asserts the answer that the specification gives, and fails today". These entries present the refusals as the intended behaviour, and F-140 says "each `XXX` test passes because its program is refused". So I cannot tell whether a refusal is correct or a defect waiting for a fix. `tests-writing.md` also says a correct refusal under walk is a plain test with `load_exception_contains`.
- **"arm" has three meanings.** It means a declaration in an overload set (F-38, F-69, F-136, F-376), a `typecase` clause (F-382, F-384, F-417) and a branch of `do … also` (F-134). Context settles each use, but the skill defines none of them.
- **"descriptor" has two meanings.** It means a JVM type descriptor (`LT;`, `[D` in F-18) and a run-time type object from `RTTIsize.of` (F-18, F-36, F-37, F-38, F-129). F-36 uses both in one sentence and seems to contradict itself (see F-36).
- **The entries disagree with the skill.** F-268 and F-417 contradict `compiler.md` (R-889 and R-964), and F-37 describes R-340 differently from `compiler.md`. Details are under each entry.
- **Placeholder numbers**: `F-?1` and `R-?1` (in F-268). I cannot look them up or cite them.

---

## F-18 — The class loader makes an instantiation's class by rewriting the template with ASM

- **Established:** On the compiled path, the JVM class of a generic instantiation is made the first time it is used. The loader copies the template class's bytecode with ASM and swaps names. Because it only swaps names, a field typed `T` in the template becomes a field of the payload class (`LT;` becomes `LFRR64;` in `Box⟦FRR64⟧`), never a primitive array (`[D`). So instantiation alone leaves every number boxed (F-11). A size becomes part of the made class's name, as `pNatMeth$Box⟦3⟧`. Inside that class, the size's run-time descriptor comes from `RTTIsize.of("3")` (F-129). No loader exists that gives an `RR64` instance a `double[]` field ("way A4 of array decision A", P-85), and no one has measured one. The team left two unconnected starts on unboxing. One is a plan in `compiler/optimization/Unbox.java`, which lists candidates: primitives, singleton objects, unboxed fields, and `comprises` clauses over unboxable types. It says nothing of the loader or of instantiations. The other is an empty "expando" stub in `InstantiatingClassloader`. Walk does not make classes for generics: its evaluator instantiates them.
- **Conditions:** Compiled path only. The sentence on A4 records something missing, not a measurement.
- **Consequence:** Do not expect specialisation to unbox anything. Storing `RR64` arrays unboxed needs new code, in the loader (A4) or elsewhere. `Unbox.java` and the stub are traces, not working code.
- **Evidence:** The skill's section "The compiled runtime"; `perf-probes/nat/java.md` section 1; `coordinator/array-design.md` sections 2 and 9; `reviews/array-design-ways.md` section 3. The entry names no test and no command.
- **Could not resolve:**
  - "stamps an `RR64` instance with a `double[]` field": unclear wording. It could mean an object of type `RR64`, or an instantiation at `RR64`, such as an array class. I read it as the second.
  - "way A4 of array decision A (P-85)": I cannot tell whether P-85 chose A4, rejected it or left it open. "Array decision A" is not defined in the skill. `compiler.md` says only that `RR64` arrays "are to be stored as an unboxed `double[]`".
  - "expando": a name with no explanation. I cannot tell what the stub was meant to do.
  - The `⟦…⟧` class-name notation is not defined in the skill. I inferred it from the examples, and inferred that `Box⟦FRR64⟧` is `Box[\RR64\]`.
  - No test or command is named, although `records.md` asks a fact for one.

## F-20 — Under walk, a size is a run-time value

- **Established:** Under walk, a `nat` or `int` static parameter is an ordinary run-time value and is computed exactly. A function generic in a size takes the size from the run-time array that it is passed: `s` = 3 from `array[\RR64\](3)`. Overloads on `Vector` against `Matrix` choose by the array's rank (R-214). A size used as a value is a `ZZ32` up to 2^31-1 and a `ZZ64` above that, and never wraps. P-173 says it is a `ZZ32`, and R-962 is contested. Walk checks sizes at dispatch. A mismatch, such as `DOT` of a 2×3 matrix by a 2×3 matrix, is a `ProgramError` that no `catch` takes (R-254). Still open:
  - The array type `T[n]` with a `nat n` does not unify with an array built at run time, though `T[3]` does (R-23).
  - An array of static size from 2^31 to 2^32-1 stops, uncatchably, at its store's factory (R-527).
  - A function declared to return `ZZ32` passes on a size of 2^31 or more as a `ZZ64`, because walk checks no declared return type (R-387).
- **Conditions:** Walk only. The `ZZ64` reading applies only at 2^31 and above.
- **Consequence:** Under walk, write functions that take arrays with a size parameter as `Vector[\T,s\]`, not `T[n]`. Do not expect a `catch` to take a size mismatch. Do not assert the type or value of a size of 2^31 or more (`interpreter.md`). Avoid static array sizes of 2^31 or more.
- **Evidence:** `tests/NatBigSizeWalk` gates "the reading of a size". R-214 was observed. The return case was observed once in a probe, and no test gates it. The source is `Specification/basic/trait-parameters.tex`, "Nat and Int Parameters".
- **Could not resolve:**
  - "P-173 makes it a `ZZ32`; which reading holds is contested (R-962)": unclear wording (see the recurring problems above). I cannot tell whether walk's `ZZ64` is a defect to fix toward P-173 or an accepted reading.
  - "gates the reading of a size": which reading? It could be `ZZ32` below 2^31, `ZZ64` above, or exactness. The skill says to assert no value at 2^31 or more, so probably not the `ZZ64`. I cannot tell.
  - "its store's factory": not in the skill. I read it as the factory that allocates the array's backing storage.
  - R-254, R-23 and R-527 have no evidence given: no test, and not marked as observed.

## F-25 — The class loader holds the JDK's class-loading lock

- **Established:** `InstantiatingClassloader.loadClass` holds `getClassLoadingLock(name)` for the whole load, as the JDK's own loader does. So two threads that first use instantiation classes at the same time cannot race. Without the lock they did, and the run died with a `NullPointerException`.
- **Conditions:** Compiled path. Measured at four threads.
- **Consequence:** Parallel code may use generic instantiations for the first time concurrently. Keep the lock in any change to the loader. Such a change needs the four-thread atomic runs (`compiler.md`).
- **Evidence:** The test `compiler_tests/FirstLoadThreadsRungG` makes eight instantiations from a parallel `for` of 800 iterations. At four threads it failed 5 runs of 5 without the lock and passed 5 of 5 with it. The test is one of the gate's atomic runs (`gate.md` lists it).
- **Could not resolve:** Minor: "safe on four threads at once" could limit the claim to four threads, or just say where it was tested. I read it as where it was tested. Otherwise clear.

## F-35 — Nine api declarations have a dead size

- **Established:** In the `FortressLibrary` api, nine declarations have a size parameter that occurs in none of their parameter types or return type:
  - the three 1-D `subarray` methods (`nat o`);
  - the 2-D `subarray` (`o0`, `o1`);
  - the 3-D `subarray` (`o0` to `o2`);
  - the traits `Rank`, `Indexed1`, `Indexed2` and `Indexed3`. Their `nat n` occurs in no member's type, but it still tells `Rank[\1\]` from `Rank[\2\]`.

  The component's `subarray` bodies read the offsets as values. The api declarations check clean: an unused size is no error (P-40). An earlier census counted 25 and missed the 3-D `subarray`. Since then, 17 vector and matrix operators among the 25 have lost their sizes. A component that implements such a declaration must keep the dead size, because the export checker compares static-parameter lists by length, name and kind (`equalListStaticParams`). Otherwise it reports the api's declaration as missing.
- **Conditions:** `FortressLibrary` api. The compiled export check.
- **Consequence:** Never drop or rename a dead size in only one of the api and the component. My own inference, not stated: since no argument type fixes such a size, a call must write it (F-67).
- **Evidence:** `perf-probes/nat/REPORT.md` section 2 (the 25, by line) and section 7 (the export checker). No test or command is named for the count of 9.
- **Could not resolve:**
  - "a size that reaches no type, name or value is no error": I do not know what "reaches a name" means.
  - "tells `Rank[\1\]` from `Rank[\2\]`, as `Rank1 extends Rank[\1\]` does": awkward wording. I read it as "the size makes the instantiations distinct types, as `Rank1 extends Rank[\1\]` relies on". So for the four traits the size is not fully dead.
  - "the 17 vector and matrix operators among them have lost their sizes since (P-40)": I cannot tell whether P-40 ordered the removal or only allows it. The dated census sentence is history inside a fact, and leaves me to reconcile 25 with 9.
  - P-40's content is unknown.

## F-36 — `FnNameInfo.boundsFor` gives every non-size kind a type argument

- **Established:** In the code generator, `FnNameInfo.boundsFor` gives size parameters a size argument and treats every other kind (`bool`, `dim`, `unit`, `opr`) as a type parameter.
  - For `bool` this was observed to fail. A value whose type has a `bool` argument stops at run time (R-763). The checker stops on a method's `bool` argument written at the call (R-764).
  - For `dim`, `unit` and `opr`, the effect is known only by reading the code.
  - A size parameter's symbol stays in the template's mangled name. The loader replaces it with the size, folds size arithmetic (`Naming.foldSize`), and takes the descriptor from `RTTIsize.of` (F-129).
- **Conditions:** Compiled path. The `bool` case was observed. The other kinds are by reading only.
- **Consequence:** Do not use `bool` static parameters in compiled programs. A fix that supports the other kinds starts in `boundsFor`.
- **Evidence:** Observed for `bool` (R-763, R-764). `perf-probes/nat/java.md` sections 1 to 3. No gating test is named.
- **Could not resolve:**
  - "gives a size parameter a size argument": I do not know what an "argument" is in `boundsFor`, whether a bound or a placeholder in the mangled name.
  - The link to R-764: the checker runs before the code generator, so I cannot see how a code-generator method makes the checker stop. Unclear wording.
  - "For `dim`, `unit` and `opr` the effect is by reading only: the checker refuses to infer … (F-67), and an `opr` argument stays a name known only at compile time (F-39)": the entry never says what the effect is. These kinds may fail at run time, or the checker's refusals may keep them from reaching the code generator.
  - "needs no descriptor" and then "takes the size's descriptor from `RTTIsize.of`": the two read as a contradiction. "Descriptor" seems to mean a JVM descriptor in the first and the run-time size object in the second.

## F-37 — A `typecase` on a sized type tests the value's own class

- **Established:** A compiled `typecase` clause on a sized type, such as `Vec[\ZZ32,3\]`, is a single `INSTANCEOF` on the instantiation's class, `Vec⟦FZZ32,3⟧`. This works also when the size is a static parameter of the enclosing generic function, because the loader writes the size in when it makes the function's instance. So it tells size 3 from size 4 without reading the size's descriptor (P-41). Limit: a `typecase` that is a whole function body, with clauses that need a coercion, crashes code generation, with a size or without (R-340).
- **Conditions:** Compiled path.
- **Consequence:** A `typecase` that tells sizes apart can be relied on. Do not make a `typecase` with coercing clauses a whole function body.
- **Evidence:** Gated by `compiler_tests/NatRtCase` and `NatRtCaseGen`. The bytecode was read in `perf-probes/nat/size-probes.md` section 4.
- **Could not resolve:**
  - "does not read the size's descriptor (P-41, sizes carried as descriptors)": I cannot tell whether this departs from P-41 or is consistent with it.
  - R-340: `compiler.md` gives R-340 as "a `label` block that ends in a numeral … 'Error trying to close method scope'". The two descriptions differ. I cannot tell whether the row covers both or one text is stale.
  - "clauses that need a coercion": I read it as a clause whose value must be coerced to the function's return type. Unsure.

## F-38 — The compiled dispatcher chooses a size-generic arm by the value's size

- **Established:** When an overload declaration is generic in a size, the compiled dispatcher chooses it by the size of the argument at run time, and the chosen declaration gets the right size. With an argument typed `Any`, the size is read from the value's run-time descriptor. The dispatcher skips a size parameter's `extends` clause (`compiler/OverloadSet.java`). The checker's Return Type Rule treats such sizes as it treats type parameters (F-68).
- **Conditions:** Compiled path.
- **Consequence:** Overloading by size works compiled. A bound on a size parameter is not enforced at dispatch.
- **Evidence:** Gated by `compiler_tests/NatRtDisp`, `NatRtDispSize` and `NatRtDispTrait`. Detail in `size-probes.md` section 2.
- **Could not resolve:**
  - "a size parameter's `extends` clause": a language concept I lack. I do not know what bound a `nat` or `int` parameter can have. I also cannot tell whether skipping it is a defect (no row is cited) or harmless.

## F-129 — A size travels at run time as a descriptor from `RTTIsize.of`

- **Established:**
  - On the compiled path, each size value is one descriptor object from `RTTIsize.of` (P-41). In a run-time subtype test, a size is a supertype only of an equal size. Programs whose sizes are known at compile time load, dispatch and run.
  - A size used as a value is written in by the loader as `FZZ32.make(int)`. Above 31 bits it is written as `FZZ32.makeSize(digits)`, which throws a `java.lang.Error` that no `catch` sees. This is by reading, and contested (R-962).
  - Closures and tasks capture a size (F-135).
  - A size made by `reflect` from a run-time number can be read back and dispatched on, compiled. But a generic declaration called on such a size through the checker's opening of `NatParam` dies (F-270, R-1173).
  - No optimization uses sizes: `Unbox.java` is never called. A dispatched call tests a size once per overload declaration that it tries.
  - Costs: the load size and the loop costs are not measured. The lookup of a literal size's descriptor measured 0.9 ns, once. In the probes of two designs that were not built, a loop bounded by a size was not measurably faster than one bounded by the storage's length.
  - Also open:
    - a `ZZ32Vector` passed to a generic constructor fails at load (F-183, R-408);
    - an object that extends two instantiations of one trait, one at a static parameter, passes the checker and dies at load (F-48, R-414);
    - walk refuses at load overloads on two sizes that the compiled run dispatches (F-155, R-416).
- **Conditions:** Compiled path. The case above 31 bits is by reading. The `reflect` case was observed.
- **Consequence:** Programs with static sizes are safe compiled. Do not use a size of 2^31 or more as a value. Expect no speed from sizes. Avoid the open forms. Measure before any claim about the cost of sizes.
- **Evidence:** Gated by `compiler_tests/NatRt*`. `tests/NatReflectTest.fss` was observed under both libraries. The 0.9 ns figure was measured once. Detail in `rung-size-runtime/REPORT.md` and `size-cost.md`.
- **Could not resolve:**
  - "(`MethodInstantiater.visitMethodInsn`, by reading)": F-140 states the same `Error` and lists `NatRtBigSize` among its gating tests, and `compiler.md` states it as fact. I cannot tell whether it was observed.
  - "`reflect`" and "the checker's opening of `NatParam`": `reflect` is not in the skill. I read it as a library operation that turns a run-time number into a `NatParam`. "Opening" is not defined. `compiler.md`'s fresh sizes for a `where`-clause `comprises` explain part of it. "Dies" is probably the `VerifyError` of R-1173.
  - "with the `NatReflect` jar": I do not know what this jar is. I also cannot tell whether `NatReflectTest` is gated on the compiled path or was only observed.
  - "The load size": unclear. It could be bytes of generated classes, the number of classes loaded, or the time to load.
  - "the size probes' two designs that were not built": the designs are not named, so I cannot tell what was compared.

## F-67 — The compiled checker checks sizes

- **Established:** The compiled checker checks `nat` and `int` static parameters. A size is a parameter's name, a literal or arithmetic on sizes. Two sizes are equal when their written forms match after each operation on numerals is folded, so `2 3` equals `6` but `m n` is not `n m` (F-146). A size read as a value is a `ZZ32`. A call that leaves a size uninferred is refused: "Could not infer static argument ... without context". F-69 refines this for overload sets. The checker refuses to infer a `bool`, `dim` or `unit` argument, "at the declaration's parameter rather than the call" (R-307). In testing whether instantiations exclude each other, it compares no `bool` arguments (F-48). This builds P-40.
- **Conditions:** Compiled checker.
- **Consequence:** Write sizes so that the call fixes them, or write them out. Do not rely on size equality being commutative. Write `bool`, `dim` and `unit` static arguments out. A size used as a value is a `ZZ32`.
- **Evidence:** `KindEnv.scala` `getType`. The tests `NatValueZZ32Compiled`, `NatInferredChecker`, `NatWrittenChecker`, `NatMethodChecker`, `NatExportChecker` and `XXXNatMismatchChecker`. Detail in `rung-nat-checker/REPORT.md` section 1.
- **Could not resolve:**
  - "at the declaration's parameter rather than the call": two readings. The error may be reported at the declaration's position instead of the call's, or the declaration itself may trigger the refusal. With the `XXX` test (`XXXNatBoolChecker`), I also cannot tell whether refusing to infer is the defect, or where it is reported.
  - "compares no `bool` arguments in the exclusion of instantiations": the consequence is not stated. It may wrongly refuse overloads on `Flag[\true\]` and `Flag[\false\]`, or something else. The `Flag` example is only in F-48.
  - `XXXNatMismatchChecker`: the entry does not say what it records.
  - P-40 is not explained.

## F-69 — A call whose most specific arm fails only on an unknown size is refused

- **Established:** Take a call whose most specific applicable declaration fails only because the call cannot fix one of its sizes, and whose parameter types do not mention that size. The checker refuses the call: "Could not infer static argument nat n without context". If the size does occur in that declaration's parameter types, the checker drops the declaration instead (R-400). If the argument's static type lies above the declaration's domain, the checker accepts the call, and the compiled run dies reading the size (R-446).
- **Conditions:** Compiled checker. Overloaded calls with declarations generic in a size.
- **Consequence:** Make a call fix every size, or write the static argument. Know that R-400 and R-446 have no test.
- **Evidence:** `NatKnownSizeArm` compiles and runs a call that fixes the size. `XXXNatUnknownSize*` pin the refusal's message. R-400 and R-446 have no test.
- **Could not resolve:**
  - "drops the arm instead (R-400)": I cannot tell what follows, whether another declaration is chosen or a refusal comes elsewhere. I also cannot tell how a size in the parameter types stays unknown. My guess: the argument's static type does not fix it.
  - The `XXX` tests pin a refusal that the entry presents as correct (see the recurring problems above).

## F-71 — Only the clause-binding form of `typecase` runs on both paths

- **Established:** There are three `typecase` forms that give a variable a clause's type:
  - the shorthand `typecase x of T`, which narrows `x` itself;
  - the binding form `typecase x = e of`;
  - the clause-binding form `typecase e of y: T`.

  For narrowing, only the clause-binding form works on both paths. With the shorthand, walk narrows `x`, but the compiled checker does not and refuses a clause that uses `x` as a `T` (R-460). A shorthand clause that does not need the narrowing, as in the library's `instanceOf`, passes. Neither path accepts the binding form: it parses as the equality `x = e` (R-1209, contested). Only the specification's grammar has it, under the team's note that the section awaits the pattern-matching proposal.
- **Conditions:** Both paths.
- **Consequence:** Write `typecase e of y: T => … y …`, as the library's `cast` does. Do not use shorthand narrowing in a compiled program, and do not use the binding form.
- **Evidence:** The library's `cast`. `typecase.tex`, "Typecase Expressions". No test gates either refusal. Detail in `rung-exclusion-remainder/REPORT.md` section 15.
- **Could not resolve:**
  - "(R-1209, contested)": the contested question is not stated. It may be whether the binding form belongs to the language. Either way, the guidance to avoid it is clear.

  Otherwise clear.

## F-268 — The code generator emits `Any` as a static argument in an `extends` clause

- **Established:** The code generator can emit `Any` as a static argument of an `extends` clause, alone or as an element of a tuple or arrow static argument. It emits it as `GETSTATIC fortress/AnyType$Any$RTTIc.ONLY`. `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. Limits:
  - `Bottom`, `Self` or an abbreviated type is refused there (by reading; R-?1);
  - a tuple or arrow nested inside a tuple or arrow crashes the code generator (R-1158).
- **Conditions:** Compiled path. One level of tuple or arrow only.
- **Consequence:** `Any`, and tuples or arrows over `Any`, may appear in an `extends` static argument. Avoid nested tuples or arrows there, and `Bottom`, `Self` and abbreviated types.
- **Evidence:** The tests `ExtendsGenericAtAnyCompiled`, `ExtendsGenericAtTupleOfAny` and `XXXExtendsGenericAtNestedTuple`. The code was read.
- **Could not resolve:**
  - "R-?1": a placeholder. I cannot look it up or cite it.
  - Conflict with the skill: `compiler.md` says "With a tuple that holds `Any` there, the code generator crashes (ledger R-889)", but the entry says `Holder[\(Any, ZZ32)\]` compiles and runs. I cannot tell which is current.
  - Minor: the title's "include `Any`" reads like a list. It seems to mean "can be `Any`".

## F-376 — A dispatcher that returns a static parameter casts each arm's result

- **Established:** When the principal declaration of a compiled dispatcher returns one of its static parameters, the generated dispatcher (`generateCall`, `generateLeafCall`) casts to that parameter the result of each declaration whose return type differs. The loader substitutes the parameter at instantiation. For a declaration instantiated at run time, this cast replaces the cast to its declared return type. So a generic declaration beside one on an object type passes verification at every instance. Without the cast, the result is "VerifyError: Bad return type". A dispatcher whose return type is not a static parameter has no such cast (R-699).
- **Conditions:** Compiled path. The principal declaration returns a static parameter.
- **Consequence:** Such overloads are safe. A dispatcher of the other kind may meet R-699.
- **Evidence:** The `run` step of `compiler_tests/OverloadReturnObjectDomain`. Which declaration the checker chooses was found by reading F-408's rules, not by a run.
- **Could not resolve:**
  - "principal declaration": not in the skill. I read it as the declaration whose signature the dispatcher takes, perhaps the most general one.
  - R-699: the entry does not say what goes wrong without the cast, or whether it is a defect.
  - The test sentence ("… and so the checker's choice by F-408's rules, read, not observed in a run"): convoluted. Its scope is unclear: which claim was read, and what the run then shows if the more specific `keep(self)` is chosen.

## F-134 — A `typecase` or `catch` clause's bound name is a local variable

- **Established:** On the compiled path, a name bound by a `typecase` or `catch` clause is a real local variable. So the compiled `cast[\T\]` matches a value of type `T`, but `cast[\ZZ32\](0)` still throws, because a numeral is not a `ZZ32`. Defects:
  - a binder typed at a trait above the selector's object type, alone or in a tuple pattern, fails verification at a method call on it (R-1067);
  - a name inside a constructor pattern, such as `Leaf(i)`, is unbound on both paths (R-498).

  In the arms of `do … also` after the first, a local and a `try` with a named `catch` compile. A named `typecase` clause there is not tested.
- **Conditions:** Compiled path, except R-498, which is on both paths.
- **Consequence:** Clause binders and `catch` names can be used. Call methods on the selector, not on a binder typed at a supertrait. Do not use constructor patterns.
- **Evidence:** `compiler_tests/TypecaseBindRungG`, `CastBindRungG` and `library_tests/ClauseBindingRungB`. Also `TaskArmLocalSlot` and `TryInArmRungG`.
- **Could not resolve:**
  - "is a local variable": the entry does not say what it was before, or why that makes `cast` match. I can infer it only loosely.
  - "`cast[\ZZ32\](0)` still throws": I cannot tell whether this is intended or a defect ("still" suggests a limitation, but no row is cited).
  - "`do … also` arm": a construct not in the skill. I read it as the parallel branches of a `do … also` block.
  - "constructor pattern": a concept not in the skill.

## F-136 — How the compiled dispatcher finds a generic arm's static arguments

- **Established:** The compiled dispatcher finds a generic declaration's static arguments in one of two ways:
  - Inside a template dispatcher, a generic top-level function is called at the dispatcher's static parameters, by position. This holds when the function has as many static parameters as the dispatcher and each of the dispatcher's is a type.
  - Otherwise, by reading `OverloadSet`, they come from the argument's run-time value.

  A declaration whose static parameter has a concrete generic bound, sized or a type instance, dispatches compiled. Limits:
  - Not measured for a different count of static parameters, or for a dispatcher with `nat`, `int`, `bool` or `opr` parameters (F-45).
  - The declaration's kinds are not checked, so a `nat` declaration at the dispatcher's type parameter is not excluded (R-499).
  - A more specific declaration that does not line up with the dispatcher by position can lose to a less specific one, and the checker accepts such declarations where their return types agree (R-499).
  - Generic dotted methods (R-495), and a generic declaration beside a plain one reached through an argument of static type `Any` at a program's object (R-496), die with `ClassCastException`: the static parameter is left unrewritten.
  - With a `ZZ32` argument, the second form runs (F-388).
- **Conditions:** Compiled path. Part of it is by reading only.
- **Consequence:** Keep generic declarations aligned with the dispatcher by position. Avoid generic dotted methods in overloads. Avoid the generic-beside-plain form reached through `Any` for a program's objects.
- **Evidence:** Gated by `compiler_tests/Dispatch*ArmRungG`. Also `NatBoundDisp`, `TypeBoundDisp` and `GenericBesidePlainZZ32.test`.
- **Could not resolve:**
  - "template dispatcher": not defined. I read it as a dispatcher compiled as a generic template and instantiated by the loader.
  - "a concrete generic bound, sized or a type instance": I read it as a bound that is an instantiation at concrete arguments, as `Vec[\3\]` or `Box[\ZZ32\]`. Unsure.
  - "since the run time and static code name the type alike, by its payload class": the mechanism is unclear.
  - R-499 is cited for two different problems, which makes the row's scope unclear.

## F-140 — Sizes outside their kind's range are refused

- **Established:** A `nat` ranges from 0 to 4294967295, and an `int` over `ZZ32`'s range. The compiled checker refuses a size outside its range when the size is a literal or folded from literals. Walk refuses one when it binds it to a static parameter. The compiled loader checks no size that it computes at instantiation (R-675). A size of 2^31 or more read as a value raises an `Error` on the compiled path and is a `ZZ64` under walk (contested, R-962). The checker types a size read as a value as a `ZZ32`.
- **Conditions:** The compiled check covers only literal or folded sizes. Sizes computed at instantiation are not checked on the compiled path.
- **Consequence:** Keep sizes in range. Do not count on the loader to catch a computed size out of range. Do not use a size of 2^31 or more as a value.
- **Evidence:** The `XXX` tests listed (`XXXNatRangeChecker`, `XXXNatArithRangeChecker`, and five under walk), and `NatRtBigSize`. The entry says "each `XXX` test passes because its program is refused".
- **Could not resolve:**
  - The `XXX` tests that pass by refusal (see the recurring problems above). I cannot tell whether the refusals are correct behaviour or defects.
  - `NatRtBigSize`: what it asserts. The skill says to assert no value at 2^31 or more.
  - "contested (R-962)": as in F-20.

## F-146 — The compiled checker accepts arithmetic in a size

- **Established:** The compiled checker accepts arithmetic in a size (P-55). Two sizes are the same when their written forms match after numeral-only operations are folded. The checker treats two sizes as different only when they are two different numerals or two different size parameters. So it calls unreachable a `typecase` clause that walk reaches when the two parameters are equal (R-683, contested). Every other pair is not known to differ. Neither path infers a static parameter written inside an operation (R-767). The loader does not range-check computed sizes (R-675).
- **Conditions:** Compiled checker.
- **Consequence:** Do not write a clause that relies on two different size parameters being equal at an instance. Write the static argument out when its parameter appears only inside an operation.
- **Evidence:** `compiler_tests/NatArith*`. `rung-size-expressions/REPORT.md` sections 1 and 12.
- **Could not resolve:**
  - "(R-683, contested)": F-176 says the specification treats only two different numerals as known to differ, so the checker seems to depart from it. "Contested" says the question is open, but not what to do meanwhile.

  Otherwise clear.

## F-222 — Walk computes a power in a size exactly

- **Established:** Walk computes `^` in a size exactly, as the compiled path does. It refuses a negative exponent, which can come only from a static parameter. It refuses at binding a power beyond its kind's range. The compiled loader checks no computed size, and a negative exponent stops it with a Java exception (R-675).
- **Conditions:** Size arithmetic with a power.
- **Consequence:** Avoid negative or out-of-range exponents. The compiled path will not report them cleanly.
- **Evidence:** `tests/NatArithPowerWalk` and `NatPower*Walk`.
- **Could not resolve:** Clear. Minor: "can come only from a static parameter" makes sense by F-176's grammar, since an exponent is a numeral or a name.

## F-382 — A `typecase` arm that names no type is a static error

- **Established:** A `typecase` clause given by a bare name (`Id =>`), or with a name inside its arrow type or static argument, has that name resolved as a type, by the disambiguator that both paths run. If the name names no type or type variable in scope, both paths give "X is undefined.". So a clause that takes every value is written `x: Any =>`, and a type parameter in scope as a clause tests against its static argument. The exception is a name in a tuple of names, `(x, y) =>`: it is spared and binds. Under walk, an undefined name there takes a value of any type (R-1064, contested).
- **Conditions:** Both paths. The tuple exception is described for walk.
- **Consequence:** Write `x: Any =>` for a clause that takes everything. A bare name is a type test, not a binder.
- **Evidence:** Three walk tests and three compiled tests, as listed.
- **Could not resolve:**
  - "as the team's binding form": F-71 uses "binding form" for `typecase x = e of`. Here it means the tuple-of-names binding. One term, two referents.
  - The compiled path's behaviour for an undefined name in a tuple is not stated. `compiler.md` (R-964) says a tuple pattern with an untyped binder stops the code generator and walk.
  - "(R-1064, contested)": what is contested.

## F-384 — The code generator's kind environment holds the static parameters in scope

- **Established:** The code generator's kind environment, the set of static parameters in scope, now holds two things. When the generator reads a type's inherited methods, it holds the type's own static parameters and `where` clause. When it compiles a generic function's or method's body, it holds that declaration's own parameters. So these compile and run:
  - a member of a generic trait under a `where`-clause `comprises`, and a call of it in a generic body;
  - a `typecase` shaped like the one library's `app`, where no clause calls a method on a name typed by an intersection.
- **Conditions:** Compiled path.
- **Consequence:** These forms are usable compiled. A method call on a name typed by an intersection is not covered.
- **Evidence:** `ComprisesWhereMemberCompiled.test` and `TypecaseGenericArmsCompiled.test`.
- **Could not resolve:**
  - "the one library's `app` form": not in the skill. I cannot tell what `app` is, or the shape of its `typecase`. F-417 hints that its clauses 2 and 3 call a method on a name typed by an intersection.
  - "a generic trait's member under a `where`-clause `comprises`": I read it as a trait whose `comprises` lists a type at a `where`-clause variable (`compiler.md`). Fairly sure.

## F-385 — The class loader chooses a call's opcode from the owner's class file

- **Established:** When an instantiated template calls a method by `invokeinterface` on a type that becomes a plain class, `MethodInstantiater.visitMethodInsn` reads `ACC_INTERFACE` from that class's class file, without loading the class, and switches to `invokevirtual`. So an object that lists a self-typed trait first can run that trait's default body, which calls a method on a value of the self-type parameter. The object's JVM superclass holds the trait's default methods. Limits, by reading only, with no test:
  - the read keeps no cache, so each call site of each instantiation reads a class file;
  - a class that the loader generates, such as a generic object's, has no class file. It is still loaded as before, so a generic object that lists a self-typed trait first may still fail as R-1052 did.
- **Conditions:** Compiled path.
- **Consequence:** The plain-object case works. The generic-object case may still fail, and this design has a cost per call site.
- **Evidence:** `compiler_tests/SelfTypeParameterReceiverRun`.
- **Could not resolve:**
  - "as R-1052 did": the entry does not say what R-1052's failure was.

  Otherwise clear for a reader who knows the JVM.

## F-417 — A tuple pattern binds each plain name to its element

- **Established:** In a `typecase` clause whose pattern is a tuple, each plain name binds to its element by position, on both paths. Under walk:
  - a type element binds nothing;
  - a nested pattern binds inside its element;
  - where the pattern or the value is not such a tuple, a single name takes the whole value.

  `(s: String, ZZ32) => s` gives the string, and `(first, ZZ32) => first` gives `"s"` for `("s", 3)`. Under walk, two `_` names in one pattern stop the run (R-1164). On the compiled path, `CodeGen.forTypecase` binds the names. No test calls a method on such a name typed by an intersection.
- **Conditions:** Both paths. Some of the details are walk only.
- **Consequence:** Tuple patterns with plain names are usable. Do not write two `_` in one pattern under walk.
- **Evidence:** `Evaluator.java` (`forTypecase`, `bindByPosition`, `bindNested`). The tests `TypecaseTypeOnlyElementWalk`, `TypecaseTupleArmMixedBinderWalk` and `TypecaseTupleNamesCompiled`.
- **Could not resolve:**
  - "The pattern has no type name and two or more bindings": I cannot tell whether this is a condition or a description. `(s: String, ZZ32)` has one name, so "bindings" may mean elements.
  - What makes a name "plain" rather than a type: this entry does not say. F-382 implies a name that names no type in scope.
  - "where the pattern or the value is no such tuple, a single name takes the whole value": unclear.
  - Conflict with the skill: `compiler.md` (R-964) says a tuple pattern with an untyped binder, as `(x, y: ZZ32)`, stops the code generator, and walk too. This entry says both paths bind such names.

## F-176 — The specification allows arithmetic in a size

- **Established:** The specification allows arithmetic in a size. Two sizes are identical when they are written alike after each operation on numerals is replaced by its value (`2 3` ≡ `6`, but `s0 s1` ≢ `s1 s0`). By the grammar, a size is a numeral, a name, `+`, `-`, a product, a power to a numeral or a name, or a bracketed size. Two types are identical when they have the same name and identical static arguments. Two sizes are known to differ only when they are two different numerals. A size involving a static parameter is not known to differ from a numeral. P-55 adopts this. Neither path infers a parameter written inside an operation (R-767).
- **Conditions:** The specification's rule.
- **Consequence:** This is the rule against which F-146 (the checker) and F-222 (walk) are judged.
- **Evidence:** `types-vals-vars.tex`, "Types"; `concrete-syntax.tex`, `IntExpr`.
- **Could not resolve:**
  - "It states P-55": I read it as "P-55 adopts this text".
  - Minor: the entry does not say outright that two different static parameters are not known to differ. It is implied by "only numerals".

  Otherwise clear.

## F-315 — The code generator compiles a `try` with a `forbid` clause

- **Established:** A compiled `try` with a `forbid` clause rethrows an uncaught exception of a listed type as a `ForbiddenException` chained to it, built by the library's own constructor. The `finally` clause does not run then (R-890).
- **Conditions:** Compiled path.
- **Consequence:** `forbid` is usable. Do not rely on `finally` after such an escape.
- **Evidence:** `ForbidClauseCompiled.test`, and `XXXFinallyOnEscape.test` for R-890.
- **Could not resolve:** Nothing. Clear.

## F-?1 — The code generator compiles a function or method declared `test`

- **Established:** The code generator compiles a function or method declared `test`. Its guard of modifiers, `CodeGen.fnDeclCompilableModifiers`, which functions and methods share, admits `test` and `override`. A `test` method compiled and ran once, in a probe, and no test gates that. The library's `test stringifyChars` is emitted in F-34's measure of the one library. It takes varargs, which compile under the one library (F-390).
- **Conditions:** Compiled path. A top-level function is tested; a method is observed only once.
- **Consequence:** `test` declarations no longer block a compile.
- **Evidence:** `compiler_tests/TestModifierCompiled.test`, with a top-level function.
- **Could not resolve:**
  - "F-?1": a placeholder number.
  - "F-34's measure of the one library, which refuses no declaration": ambiguous. It could mean that the measure found no declaration refused, or that the measure itself refuses nothing.
  - The entry does not say whether a compiled `test` declaration is ever run. `compiler.md` says `fortress test` runs `test` declarations under walk.
