# Cold read 2: `runs/chunks/sizes/clean.txt`

Read with `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and the references `records.md`, `compiler.md`, `gate.md`, `tests-writing.md` (parts), and a grep of the other allowed references. Nothing else was read. All 25 entries are facts.

## F-18 — the class loader makes an instantiation's class by rewriting the template's bytecode

- **Established:** On the compiled path, `InstantiatingClassloader` makes each generic instantiation's class the first time it is used, by copying the template's bytecode with ASM and renaming its type names. Renaming can only swap one class name for another, so a field of type `T` becomes a field of a boxed class (`LFRR64;`), never a primitive array (`[D`). So instantiation by itself leaves every number boxed. A size becomes part of the instance class's name (`pNatMeth$Box⟦3⟧`), and inside the class the size is the object `RTTIsize.of("3")`. Nothing makes an instance with a `double[]` field for `RR64`. The team left two unconnected traces of an unboxing plan: `Unbox.java` (what to unbox) and an `if (false)` stub in the class loader. Walk does not make classes; it instantiates generics in its evaluator.
- **Conditions:** Compiled path only. "Unmeasured" applies to the missing loader (way A4).
- **Consequence:** A worker cannot expect boxing to go away through instantiation; an unboxed `RR64` array store needs new code (way A4 or another way of P-85), and none exists to measure.
- **Evidence:** `javap` on probe 1's class files (`coordinator/array-design.md` section 9); the two traces read in the code.
- **Could not resolve:**
  - The example is a scalar field (`T` → `LFRR64;`), but the conclusion is about a `double[]` field (`[D`). One reading: an array field `[LT;` becomes `[LFRR64;`, never `[D`. Another: a `T` field could only become `D`, and `[D` is a slip. Unclear wording.
  - "way A4 of array decision A, which P-85 leaves open": "array decision A" is a record label I cannot open; and "which" can attach to A4 (A4 stays a candidate) or to decision A (the whole decision is open). Unclear wording; the practical meaning (A4 is undecided) survives both readings.
  - "expando" is quoted from the code; no meaning needed.

## F-20 — under walk, a size is a value at run time, read and computed exactly

- **Established:** Under walk, a `nat` or `int` static parameter is a run-time number. `Vector` and `Matrix` sizes are taken from the actual array (`f[\nat s\](v: Vector[\RR64,s\])` gets `s = 3` from `array[\RR64\](3)`), and overloads dispatch by rank. Read as a value, a size is a `ZZ32` up to 2^31-1 and a `ZZ64` above, never wrapped. Walk checks sizes at dispatch: a size mismatch, such as `DOT` of a 2×3 matrix by a 2×3 matrix, is a `ProgramError` that no `catch` can take (R-254).
- **Conditions:** Walk only. Above 2^31-1 the result departs from P-173 (sizes as values are `ZZ32`), and the right answer is contested (R-962). Open defects: `T[n]` with a `nat` parameter does not match a run-time array, though `T[3]` does (R-23); an array of a static size from 2^31 to 2^32-1 dies uncatchably in `makeJavaArrayStore` (R-527); a function declared to return `ZZ32` passes such a size on as a `ZZ64`, since walk checks no return type (R-387).
- **Consequence:** Do not rely on a size of 2^31 or more under walk; do not expect to catch a size mismatch; write a literal size, not `T[n]`, where the array is built at run time.
- **Evidence:** `tests/NatBigSizeWalk` (3000000000 and 4294967295); the return case observed once in a probe, ungated; R-214 observed; the specification's "Nat and Int Parameters".
- **Could not resolve:**
  - Whether "a `ProgramError` that no `catch` takes" is itself the defect of R-254 (the error should be catchable) or just the behaviour, with R-254 recording it. Unclear wording.
  - "does not unify with an array built at run time": I read it as "a parameter typed `T[n]` does not accept such an array", but what fails (refusal at load, dispatch failure) is not said. Unclear wording, minor.

## F-25 — the class loader holds the JDK's class-loading lock on a first load

- **Established:** `InstantiatingClassloader.loadClass` holds `getClassLoadingLock(name)` for the whole load, so several threads that first use an instantiation at once do not race. Without the lock, such a race killed the run with a `NullPointerException`.
- **Conditions:** Compiled path; tested only at four threads; the test uses eight instantiations from an 800-iteration parallel `for`.
- **Consequence:** A worker may rely on concurrent first loads being safe; a change to the loader's first load must keep the lock and pass the gate's atomic runs.
- **Evidence:** `compiler_tests/FirstLoadThreadsRungG`: 5 of 5 failures without the lock, 5 of 5 passes with it; it is one of the gate's atomic runs (`gate.md`).
- **Could not resolve:** none. Clear.

## F-35 — nine `FortressLibrary` api declarations have a dead size

- **Established:** A dead size is a size parameter that appears in none of the api declaration's parameter types or return type. The api has 9: the three 1-D `subarray` methods (`nat o`), the 2-D one (`o0`, `o1`), the 3-D one (`o0` to `o2`), and the traits `Rank`, `Indexed1`, `Indexed2`, `Indexed3`, whose `nat n` is in no member's type but still distinguishes `Rank[\1\]` from `Rank[\2\]`. The component's `subarray` bodies read the offsets as values. The api checks clean under P-40. The export checker compares static-parameter lists by length, name and kind (`equalListStaticParams`), so an implementing component that drops the dead size gets its declaration reported as missing.
- **Conditions:** The `FortressLibrary` api as it stands. The earlier count of 25 (which missed the 3-D `subarray`) included 17 vector and matrix operators that no longer have such sizes.
- **Consequence:** Keep the api's dead size, with the same name and kind, in any component declaration that implements one of these.
- **Evidence:** The 9 read in the api; the export checker's report observed in the probe `pNatExp`; no test named.
- **Could not resolve:**
  - "an error only where it reaches a type, a name or a value": what it means for an unknown size to "reach a name" is not explained, and it is unclear whether a *call* of `subarray`, which leaves `o` unknown unless written, is refused. Unclear wording (P-40's term, not in the skill).
  - The definition ("parameter types or return type") fits functions; for the four traits the entry switches to "no member's type" without saying so. Unclear wording, minor.
  - "have lost their sizes since": I read "their dead size parameters were removed", not "they became unsized types". Unclear wording, minor. The dated census sentence is history and slows the read (25, plus 1 missed, less 17, gives 9).

## F-36 — `FnNameInfo.boundsFor`: a size parameter stays itself; other kinds get a type argument

- **Established:** When the code generator names a generic template, it keeps a size parameter's own symbol in the mangled name; the class loader later replaces the symbol by the size, folds size arithmetic (`Naming.foldSize`), and takes the descriptor from `RTTIsize.of`. Every other kind of static parameter gets a type argument instead. For `bool` this is wrong and fails: a value whose type has a `bool` argument stops at run time (R-763), and the checker, through `normalizedSchema`, stops on a method's `bool` argument written at a call (R-764). For `dim`, `unit` and `opr`, the behaviour is known by reading only.
- **Conditions:** Compiled path. `dim`/`unit` are never inferred (F-67); an `opr` argument is a compile-time name only (F-39).
- **Consequence:** Avoid `bool` static arguments on the compiled path; treat `dim`, `unit` and `opr` as untested there.
- **Evidence:** R-763 and R-764 observed; the rest by reading; `perf-probes/nat/java.md` sections 1 to 3.
- **Could not resolve:**
  - "every other kind of static parameter a type argument": which type (the parameter's bound, `Any`, something else) is not said, nor what `boundsFor` is used for (the mangled name, the dispatcher, both). Unclear wording; I could only infer it from the last sentence.
  - "gives a size parameter itself as its static argument": two readings, the parameter's symbol (as the last sentence suggests) or its bound. Unclear wording.

## F-37 — a compiled `typecase` on a sized type tests the value's own class

- **Established:** A compiled `typecase` clause on a type with a size compiles to one `INSTANCEOF` against the instantiation's class (`Vec⟦FZZ32,3⟧`). Inside a generic function, the class loader fills in the size when it makes the function's instance. So `Vec[\ZZ32,3\]` and `Vec[\ZZ32,4\]` are told apart without reading the size's descriptor object.
- **Conditions:** Compiled path. Limit: a `typecase` that is a whole function body, whose clause values are coerced to the declared return type (integer literals to `ZZ32`), crashes code generation with 'Error trying to close method scope', with or without a size (R-340).
- **Consequence:** Sized `typecase` is safe to use; do not make a `typecase` with coerced numeral results the whole body; bind the result to a typed variable first (as `compiler.md` says for R-340).
- **Evidence:** `compiler_tests/NatRtCase`, `NatRtCaseGen`; bytecode read in `perf-probes/nat/size-probes.md` section 4.
- **Could not resolve:** none. Clear.

## F-38 — the compiled dispatcher chooses a size-generic arm by the value's size

- **Established:** When an overload arm is generic in a size, the compiled dispatcher picks it by the argument value's actual size, and the arm then has the size. With an argument of static type `Any`, the dispatcher takes the size from the value's run-time descriptor. It ignores a size parameter's `extends` clause, since no size descriptor could satisfy one. The checker's Return Type Rule treats such a size like a type parameter (F-68).
- **Conditions:** Compiled path.
- **Consequence:** Overloads that differ by size dispatch correctly compiled.
- **Evidence:** `compiler_tests/NatRtDisp`, `NatRtDispSize`, `NatRtDispTrait`; `perf-probes/nat/size-probes.md` section 2.
- **Could not resolve:**
  - "Called with an argument typed `Any`": a condition (only then does it read the descriptor; what happens otherwise is unsaid) or an example. Unclear wording.
  - "the value's descriptor": the value's run-time type descriptor, from which the size is read, or the size's own descriptor (F-37 defines "the size's descriptor"). Unclear wording.
  - "a size parameter's `extends` clause": I do not know what bound a `nat` parameter can carry, or whether this is an implicit bound the code generator adds. Language concept I lack; not in the skill.
  - "reads a size as it reads a type parameter": what that means for the rule's outcome is not said. Unclear wording, minor.

## F-129 — on the compiled path, a size travels as a descriptor from `RTTIsize.of`

- **Established:** Each size value has one descriptor object, from `RTTIsize.of`, as P-41 decides. In a run-time subtype test, a size descriptor matches only an equal size. Programs whose sizes are known at compile time load, dispatch and run compiled. A size read as a value is a `ZZ32` constant written in by the class loader (`FZZ32.make`); at 2^31 or more it writes `FZZ32.makeSize`, which raises an uncatchable `java.lang.Error` (contested, R-962). Closures and tasks capture sizes (F-135). A size made by `reflect` from a run-time number runs compiled; a generic declaration called on such a size through the checker's `NatParam` opening dies (F-270, R-1173). No optimization uses sizes; a dispatched call tests a size once per arm tried. Cost: the dispatcher's lookup of a literal size's descriptor is about 0.9 ns of a ~23 ns call, noisy. Under two alternative designs (A, B), a loop bounded by a size was not measurably faster than one bounded by the store's length.
- **Conditions:** Compiled path. Open: `ZZ32Vector` passed to a generic constructor fails at load (F-183, R-408); an object extending two instantiations of one trait, one at a static parameter, passes the checker and dies at load (F-48, R-414); walk refuses at load overloads on two sizes that the compiled run dispatches (F-155, R-416). Class counts, bytes and loop costs of this design are not measured.
- **Consequence:** Sizes are runtime objects, not free; there is no evidence that specialising on sizes speeds loops; avoid sizes of 2^31 or more as values, and the open forms above.
- **Evidence:** `compiler_tests/NatRt*`; `MethodInstantiater.visitMethodInsn` read; error observed in a probe; `tests/NatReflectTest.fss` observed under both libraries; the timing as stated.
- **Could not resolve:**
  - `reflect` and "the `NatReflect` jar": what `reflect` is (`library.md` mentions `Library/Reflect.fss` only), and what the jar is or whether the compiled `reflect` run is gated by a test or only observed. Language concept I lack, plus unclear wording.
  - "the checker's opening of `NatParam`": resolved through `compiler.md`'s `comprises ... where` item (the fresh size at a call; R-1173 a `VerifyError`).
  - "the size probes' two designs that were not built ... (A) ... (B)": how a loop was timed on designs not built, and how "descriptor classes stamped for each size" differs from "a class for each number". The letters also collide with F-18's "array decision A". Unclear wording.
  - "one measurement, the median of six runs from −2.2 to 7.0 ns": readable, but whether 0.9 ns is distinguishable from zero is left to the reader.

## F-67 — the compiled checker checks `nat` and `int` sizes

- **Established:** The compiled checker checks sizes: a parameter name, a literal or an operation on sizes. Two sizes are equal when their written forms match after numeral-only operations are computed (`2 3` equals `6`; `m n` is not equal to `n m`). A size parameter read as a value is a `ZZ32`. A call that leaves a size unknown is refused with "Could not infer static argument ... without context". Defects: no inference of `bool`, `dim` or `unit` static arguments, reported at the declaration (R-307); `bool` arguments are ignored in the exclusion of instantiations, so two instantiations that differ only in a `bool` pass and stop in code generation (R-406). This builds P-40.
- **Conditions:** Compiled checker. F-69 qualifies when an overload set is refused.
- **Consequence:** Write size arithmetic only in matching written forms; avoid `bool`, `dim`, `unit` static arguments that must be inferred.
- **Evidence:** `compiler_tests/NatInferredChecker`, `NatWrittenChecker`, `NatMethodChecker`, `NatExportChecker`, `XXXNatMismatchChecker`, `XXXNatBoolChecker`; `KindEnv.scala` `getType`; `NatValueZZ32Compiled`.
- **Could not resolve:**
  - "one of a numeral coercion's four numbers is not a size, and is a `ZZ` where nothing fixes a type": what the four numbers are. Language concept I lack; the skill points to `revival-changes.md`, "Numbers", which this read may not open.
  - "A call that leaves a size unknown is refused" reads as unconditional, while the same entry's P-40 gloss says an unknown size is "an error only where it is used". Two readings: every such call is refused, or only where the size is used. Unclear wording.
  - "`m n` does not equal `n m`": "is not known to be equal" or "is known to differ"; F-146 shows the first. Unclear wording, minor.

## F-69 — refusal of a call whose most specific arm failed only on an unfixable size

- **Established:** If, for a call, the most specific overload arm fails only because the call cannot fix one of its sizes, and that size is not in the arm's parameter types, the compiled checker refuses the call: "Could not infer static argument nat n without context". Defects: where the unknown size *is* in the arm's parameter types, the checker silently drops the arm instead of refusing (R-400); and it accepts a call whose argument's static type is above the arm's domain, after which the compiled run dies reading the size (R-446).
- **Conditions:** Compiled checker; builds P-40.
- **Consequence:** Make each call fix its sizes; do not rely on an arm being dropped or on a call with a too-general argument type.
- **Evidence:** `compiler_tests/NatKnownSizeArm` (positive), `XXXNatUnknownSize*` (pin the message); R-400 and R-446 untested.
- **Could not resolve:**
  - "failed only on a size": failed what (inference, applicability) is not said. Unclear wording, but the message makes it inference.
  - `XXXNatUnknownSize*` pins a refusal that P-40 wants; `tests-writing.md` defines `XXX` as a gated expected failure that fails today. A reader can take the refusal for a defect. F-140 says "each `XXX` test passes because its program is refused"; this entry does not. Unclear wording.

## F-71 — only the clause-binding form of `typecase` narrows on both paths

- **Established:** Three `typecase` forms try to give a variable the clause's type: shorthand `typecase x of T`, binding `typecase x = e of`, clause-binding `typecase e of y: T`. Only the clause-binding form works on both paths. In the shorthand form the compiled checker does not narrow `x` and refuses a clause that uses `x` as a `T` (walk runs it; R-460); a clause that does not use it so passes. No path accepts the binding form, which parses as `x = e` (R-1209, contested); only the specification's grammar has it, flagged as awaiting the pattern-matching proposal.
- **Conditions:** Both paths.
- **Consequence:** Write `typecase x of x': T => x' ... end`, as the library's `cast` does.
- **Evidence:** Library source; `typecase.tex`; no test gates either refusal.
- **Could not resolve:** none. Clear.

## F-268 — the code generator emits `Any` as a static argument in an `extends` clause

- **Established:** In an `extends` clause, `Any` as a static argument compiles, alone or inside a tuple or arrow argument (`Holder[\(Any, ZZ32)\]`, `Holder[\Any -> ZZ32\]`), as `GETSTATIC fortress/AnyType$Any$RTTIc.ONLY`. `Bottom`, `Self` or an abbreviated type (a short form such as `RR64[3]`, per `compiler.md`) there is refused, by reading. A tuple or arrow element that is itself a tuple or arrow crashes the code generator (R-1158).
- **Conditions:** Compiled path; one level of tuple or arrow only.
- **Consequence:** Use `Any`, or one flat tuple or arrow holding `Any`; avoid nesting and the refused forms.
- **Evidence:** `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test`, `XXXExtendsGenericAtNestedTuple.test`; `CodeGen` read.
- **Could not resolve:**
  - "R-?1": a placeholder, not a row number; the refusal's row cannot be looked up or cited. Unclear wording.
  - Conflict with the skill: `compiler.md` ("What the compiled path cannot compile yet") says "With a tuple that holds `Any` there, the code generator crashes (ledger R-889)", while this entry says `Holder[\(Any, ZZ32)\]` compiles and runs. A worker holding both cannot tell which is current.

## F-376 — a dispatcher whose principal declaration returns a static parameter casts each arm's result to it

- **Established:** When the principal declaration of a compiled overload set returns one of its static parameters, the dispatcher (`OverloadSet.generateCall`, `generateLeafCall`) casts each arm's result whose declared return type differs to that parameter, which the class loader instantiates. For an arm instantiated at run time this cast replaces the cast to the arm's own return type. This lets a generic declaration beside one on an object type pass verification at every instance; without it, 'VerifyError: Bad return type'. A dispatcher whose range is not a static parameter has no such cast, and its generic arm can fail verification the same way (R-699).
- **Conditions:** Compiled path; only when the return type is one of the dispatcher's static parameters.
- **Consequence:** Expect `VerifyError` in the R-699 case; the cast case is safe.
- **Evidence:** the `run` step of `compiler_tests/OverloadReturnObjectDomain`.
- **Could not resolve:**
  - "principal declaration" of a dispatcher: not defined here or in the skill. My guess is the declaration whose signature the dispatcher takes (F-136's "template dispatcher"). Implementation term I lack.
  - The test paragraph: the call at `Box[\Square\]` fits `keep[\T\]` and `keep(self)`, and the checker takes `keep(self)`. Why this matters is not said: does the run then exercise the generic arm's cast, or only load the class so that verification is tested? And "by F-408's rules, read and not observed in a run" leaves it open which arm actually runs. Unclear wording.
  - "a declaration on an object type" against the example, where `keep(self)` is a method of `Box`: which declaration is "on an object type" is not mapped. Unclear wording.

## F-134 — a compiled `typecase` or `catch` clause's bound name is a local variable

- **Established:** On the compiled path the name bound by a `typecase` or `catch` clause is a real local variable, so the library's `cast[\T\]` works compiled. Defects: a name bound at a trait above the selector's object type fails verification at a method call on it (R-1067); a name inside an object pattern such as `Leaf(i)` is unbound on both paths (R-498). In a `do … also` branch after the first, a local and a `try` with a named `catch` compile; a named `typecase` clause there is untested.
- **Conditions:** Compiled path, except R-498 (both).
- **Consequence:** Bind with typed names; call methods on the selector, not on a name typed above it; do not use `Leaf(i)` patterns.
- **Evidence:** `compiler_tests/TypecaseBindRungG`, `CastBindRungG`, `library_tests/ClauseBindingRungB`, `TaskArmLocalSlot`, `TryInArmRungG`.
- **Could not resolve:** none. Clear.

## F-136 — where the compiled dispatcher takes a generic arm's static arguments

- **Established:** A generic top-level function that is an arm of a generic (template) dispatcher gets the dispatcher's static parameters by position, if it has the same number of static parameters and all of the dispatcher's are types. Otherwise, by reading, the dispatcher takes them from the argument's run-time value. An arm whose type parameter is bounded by a generic type at fixed arguments (`f[\A extends Vctr[\ZZ32,3\]\](a: A)`) dispatches. Limits and defects: untested for a different count or a dispatcher with a `nat`, `int`, `bool` or `opr` parameter (not built for `opr` or `nat`, F-45); arm kinds are not checked, so a `nat` arm at a dispatcher's type parameter is not excluded (R-499); a more specific arm that does not line up by position can lose to a less specific one, and the checker accepts this where return types agree (R-499). Generic dotted methods (R-495) and a generic declaration beside a plain one reached through an `Any`-typed argument at a program's object (R-496) die with `ClassCastException`. With a `ZZ32` argument the second form runs (F-388).
- **Conditions:** Compiled path.
- **Consequence:** Keep generic arms aligned with the dispatcher's static parameters; avoid generic dotted methods and the R-496 form except at `ZZ32`.
- **Evidence:** `compiler_tests/Dispatch*ArmRungG`, `NatBoundDisp`, `TypeBoundDisp`, `GenericBesidePlainZZ32.test`; `OverloadSet` read.
- **Could not resolve:**
  - "this is not measured for a count that differs": what "this" covers (the by-position rule, the run-time reading, or the whole entry). Unclear wording.
  - A dispatcher "with a `nat` ... parameter" being "not built" (F-45) beside F-38, where size-generic arms dispatch: the distinction (the dispatcher's own static parameters against an arm's) is easy to miss. Unclear wording, minor.
  - R-499 is cited for two different defects; the skill says a row holds one gap. Unclear whether one row or two.

## F-140 — a size outside its kind's range is refused, by the compiled checker and walk

- **Established:** `nat` sizes must be in 0 to 4294967295 and `int` sizes in `ZZ32`'s range (P-40). The compiled checker refuses an out-of-range literal or a size folded from literals; walk refuses one when it binds it to a static parameter. The compiled class loader does not range-check a size it computes at instantiation (R-675). A size of 2^31 or more read as a value raises a `java.lang.Error` compiled and is a `ZZ64` under walk (contested, R-962); the checker types it `ZZ32`.
- **Conditions:** Literal or literal-folded sizes on the compiled path; walk at binding.
- **Consequence:** Out-of-range sizes are errors; do not rely on computed sizes being checked on the compiled path; do not read a size of 2^31 or more as a value.
- **Evidence:** `compiler_tests/XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `NatRtBigSize`; `tests/XXXNatBeyondNN32Walk`, `XXXIntBeyondZZ32Walk`, `XXXIntBelowZZ32Walk`, `XXXNatArithProductWalk`, `XXXNatArithSumWalk` (each passes because its program is refused).
- **Could not resolve:** none. Clear.

## F-146 — the compiled checker accepts arithmetic in a size

- **Established:** Under P-55 the compiled checker allows size arithmetic. Two sizes are the same if their written forms match after numeral-only operations are computed. They are known to differ only when they are two different numerals or two different size parameters; any other pair (a name against a numeral, two operations written differently) is not known to differ. Because two different size parameters count as different, the checker can call a `typecase` clause unreachable that walk reaches when the parameters are equal (R-683, contested). Neither path infers a parameter written inside an operation in a parameter type (R-767). The class loader does not range-check computed sizes (R-675).
- **Conditions:** Compiled checker; the R-683 departure applies to distinct parameters only.
- **Consequence:** Do not write `Vec[\n+1\]`-style parameter types that need inference; expect the R-683 difference between paths.
- **Evidence:** `compiler_tests/NatArith*`.
- **Could not resolve:** none. Clear (the three-valued equal / known to differ / neither takes a second read).

## F-222 — walk computes a power in a size exactly

- **Established:** Walk computes a power inside a size exactly, as the compiled path does; it refuses a negative exponent (only possible from a static parameter) and refuses a power outside its parameter's kind at binding (F-140). The compiled class loader checks no computed size, and a negative exponent stops it with a Java exception (R-675).
- **Conditions:** Sizes with powers.
- **Consequence:** Powers in sizes are usable on both paths; avoid negative exponents on the compiled path.
- **Evidence:** `tests/NatArithPowerWalk`, `NatPower*Walk`.
- **Could not resolve:** none. Clear.

## F-382 — a `typecase` arm naming no type in scope is a static error

- **Established:** On both paths the disambiguator resolves a `typecase` arm's type as any other type: a bare arm `Id =>`, or a name in an arrow type or static argument within the arm, that names no type in scope is 'X is undefined.'. So a catch-all is written `x: Any =>`, and an arm at a type parameter in scope tests against its static argument. Exception: a name that is an element of a tuple of names, as `(x, y) =>`, is rewritten into a binding pattern, so under walk an undefined name there matches every value (R-1064, contested).
- **Conditions:** Both paths; the tuple exception described under walk.
- **Consequence:** Write `x: Any =>` for a catch-all; do not rely on the tuple exception.
- **Evidence:** `tests/TypecaseUndefinedArmWalk.fss`, `TypecaseUndefinedNameInArmTypeWalk.fss`, `TypecaseTypeParamArmWalk.fss`; `compiler_tests/XXXTypecaseUndefinedArmCompiled`, `XXXTypecaseUndefinedNameInArmTypeCompiled`, `TypecaseTypeParamArmCompiled`.
- **Could not resolve:** none. Clear.

## F-384 — the code generator's kind environment holds the static parameters in scope

- **Established:** When the code generator reads a declaration's types, its kind environment holds the static parameters in scope: a type's own (with its `where` clause) for inherited methods, and a generic function's or method's own for its body. So a member of a generic trait under a `where`-clause `comprises`, and a call of it in a generic body, compile and run; so does a `typecase` in the form of the one library's `app`, when its arms call no method on an intersection-typed name.
- **Conditions:** Compiled path; the `typecase` case excludes arms that call a method on a name typed by an intersection.
- **Consequence:** These generic forms can be used compiled.
- **Evidence:** `compiler_tests/ComprisesWhereMemberCompiled.test`, `TypecaseGenericArmsCompiled.test`.
- **Could not resolve:**
  - "the one library's `app` form": what `app` is and what its form looks like. Not in the skill (`interpreter.md` has an unrelated example `app`). Language/library concept I lack.

## F-385 — the class loader chooses a call's opcode from the owner's class file

- **Established:** When an instantiated template calls a method by `invokeinterface` on a type that becomes a plain class, `MethodInstantiater.visitMethodInsn` reads `ACC_INTERFACE` from the class file the loader would define for that name and switches to `invokevirtual` for a class, without loading it. This makes it work for an object that lists a self-typed trait first (its JVM superclass is the trait's default-method class at the object) to run a default body that calls a method on a self-typed value.
- **Conditions:** Compiled path. Not cached, so each such call site of each expansion reads a class file (by reading, not measured). A generated class with no `⟦` in its name has no class file, and the loader falls back to `Class.forName`, which loads it. A generic object's call uses `xlationForGeneric`, without a load; untested for a generic object listing a self-typed trait first.
- **Consequence:** The self-typed-trait-first form runs compiled for non-generic objects; there may be a per-site class-file read cost.
- **Evidence:** `compiler_tests/SelfTypeParameterReceiverRun`; code read.
- **Could not resolve:** none. Clear (the superclass clause is awkward but parses).

## F-417 — a `typecase` tuple pattern binds names by position

- **Established:** A `typecase` clause whose pattern is a tuple binds its names to a tuple value's elements by position. Under walk this holds where the clause has no own name, the pattern is a tuple of two or more elements with no type name before it, and the value is a tuple: a plain name binds its element, a type pattern binds nothing, and a nested pattern binds inside (`(first, ZZ32) => first` gives `"s"` for `("s", 3)`). Otherwise the pattern's one name binds the whole value. Under walk two `_` names stop the run (R-1164). Compiled, `CodeGen.forTypecase` binds each name written with a type; a name without a type stops the code generator (R-964).
- **Conditions:** Both paths, with the compiled restriction to typed names.
- **Consequence:** For code on both paths, give every binder in a tuple pattern a type; avoid two `_`.
- **Evidence:** `interpreter/evaluator/Evaluator.java` (`forTypecase`, `bindByPosition`, `bindNested`); `tests/TypecaseTypeOnlyElementWalk.fss`, `TypecaseTupleArmMixedBinderWalk.fss`; `compiler_tests/TypecaseTupleNamesCompiled.test`.
- **Could not resolve:**
  - "Otherwise the pattern's one name binds to the whole value": what happens when such a pattern has more than one name. Unclear wording.
  - "the choice of the rung's brief": whether this is a settled behaviour a worker must keep or a provisional choice open to the curator ("rung" is not defined in the skill). Unclear wording.
  - Whether a type-only element, as in `(s: String, ZZ32)`, compiles: "binds each name written with its type" does not say. Unclear wording, minor.
  - "the one library's `app`'s arms 2 and 3": as in F-384. Concept I lack.

## F-176 — the specification allows arithmetic in a size and compares sizes by written form

- **Established:** The specification allows size arithmetic. Two sizes are identical when written alike after each numeral-only operation is replaced by its value (`2 3` and `6` identical; `s0 s1` and `s1 s0` not). The grammar allows a numeral, a name, a sum, a difference, a product, a power to a numeral or a name, or a bracketed size. Two types are identical with the same name and identical static arguments. Two sizes are known to differ only if they are two different numerals; a size with a static parameter is not known to differ from a numeral. P-55 adopts this rule.
- **Conditions:** The specification's rule; implementations in F-146 (checker) and F-222 (walk); neither infers a parameter inside an operation (R-767).
- **Consequence:** Use this as the reference against which F-146's departure (distinct parameters treated as different) is judged.
- **Evidence:** `Specification/basic/types-vals-vars.tex`, "Types"; `concrete-syntax.tex`, `IntExpr`.
- **Could not resolve:** none. Clear.

## F-315 — the code generator compiles a `try` with a `forbid` clause

- **Established:** A compiled `try` with `forbid` rethrows an exception of a listed type that no `catch` took as a `ForbiddenException` chained to it, built by the library's constructor. Defect: the `finally` clause does not run then (R-890).
- **Conditions:** Compiled path.
- **Consequence:** `forbid` is usable compiled; do not rely on `finally` running when the `ForbiddenException` leaves the `try`.
- **Evidence:** `compiler_tests/ForbidClauseCompiled.test`; `XXXFinallyOnEscape.test` for R-890.
- **Could not resolve:** none. Clear.

## F-?1 — the code generator compiles a function or method declared `test`

- **Established:** `CodeGen.fnDeclCompilableModifiers`, shared by functions and methods, admits `test` (and `override`), so a `test` function or method compiles. A top-level `test` function is gated; a `test` method compiled and ran once in a probe, ungated. The library's `test stringifyChars`, which takes varargs, is emitted when the code generator is run over the one library.
- **Conditions:** Compiled path; the `test` method case is not gated; varargs compile only under the one library (F-390).
- **Consequence:** A `test` modifier does not block compilation.
- **Evidence:** `compiler_tests/TestModifierCompiled.test`; code read; probe.
- **Could not resolve:**
  - "F-?1": a placeholder number; the entry cannot be cited.
  - "is emitted in F-34's measure, by which the code generator refuses no declaration of the one library": what "F-34's measure" is. Unclear wording.
  - "under the selection of the one library": I read it as "with `FORTRESS_LIBRARY=one`" (`compiler.md`), but the phrase is not the skill's. Unclear wording, minor.
  - Whether the compiled path does anything with `test` beyond compiling it (`compiler.md` says only walk's `fortress test` runs `test` declarations). Not said; unclear consequence.
