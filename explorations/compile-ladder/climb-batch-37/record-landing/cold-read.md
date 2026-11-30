# Cold read: record-landing/clean.txt (batch 37)

Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and a lookup of "distance stage" and "Meet Rule" in `references/compiler.md` and `references/interpreter.md`. All 21 entries are facts. Cross-references to entries I may not read (F-nn, P-nn) are noted only where the entry depends on them to make sense.

## F-44

- **Established:** No type may extend two different instantiations of one generic trait. The compiled checker enforces this, and two pieces of the compiled path depend on it: the checker's Return Type Rule (if you relax the exclusion rule and change nothing else, an ill-formed program passes the checker and then fails at run time with `IncompatibleClassChangeError`), and the JVM type mapping, where each instantiation's class can take on its Fortress supertypes as Java supertypes only because no type's full set of supertypes names one generic at two arguments. Walk does not enforce the rule. The one library obeys it: besides the flat number types, `TotalComparison`, `AnyMaybe` and `andCondCombine` were changed so that none of them extends one generic twice.
- **Conditions:** Holds for the compiled checker. Walk accepts types that break the rule, and its overloading check does not treat two instantiations as excluding each other (row 416).
- **Consequence:** A worker must not write a library type that extends two instantiations of one generic, and must not relax the rule in the checker. Under walk, `p1 ANDCOND p2` of two relational predicates no longer gives a relational predicate itself (row 458). The distance stage reports no exclusion error.
- **Evidence:** `OverloadingOracle.scala:81-105`; the probe `ProbeMIEPick`; `Papers/Implementation/TypeMapping.tex:125`; `reviews/multiple-instantiation-exclusion.md` sections 1-3; the library declarations named.
- **Could not resolve:**
  - "conditions built from a relation over a generator, which `filter` fuses": I cannot tell whether this phrase defines "relational predicates" or adds a separate claim. I also cannot tell what `filter` fuses, or what is lost when the result is no longer relational (speed? a fused filter?). Unclear wording, and a library concept the skill does not give.
  - "the review's section 3": I take it to mean `reviews/multiple-instantiation-exclusion.md`, but the entry names that file only later. Unclear wording.
  - "(..., read)" after the paper citation: I take it to mean "read by the author, not tested". Unclear wording.
  - Where `ProbeMIEPick` lives is not given.

## F-82

- **Established:** In the one library, the range types satisfy the compiled checker's Meet Rule. For each pair of overloads that needs one, they declare a method on the meet (the intersection of the two overloads' domains). Examples are `CAP` at every rank (rank = number of dimensions) and an abstract `IN` on `FullRange`, so a numeral `IN` a `#` or `:` range type-checks. `Indexed`'s three subscripts need no meet any more. The declared return types match what the bodies return. For example, a full sequential range's `map` returns a `SimpleMappedSeqIndexed`, and its `reverse` is a `SimpleMappedIndexed`: `seq(0:6:2).map(fn x => x + 1).reverse.asString` prints `mapped(7,5,3,1)`.
- **Conditions:** The one library's ranges, as the compiled checker checks them.
- **Consequence:** A new range overload pair that the Meet Rule covers needs its meet declared. `tests/RangeDeclarations.fss` gates this.
- **Evidence:** `tests/RangeDeclarations.fss`; `compile-ladder/rung-range-meets/REPORT.md` section 1.
- **Could not resolve:**
  - "need none since the index bound (F-278)": I do not know what "the index bound" is. It depends on F-278. Unclear wording.
  - The `map`/`reverse` example seems to illustrate "declared types match what their bodies answer", but the entry does not say so. Unclear wording.

## F-83

- **Established:** `String.fss` and `FlatString.fss` have no errors in the distance stage. The declarations repaired for the checker follow forms the library already uses. The trait `String` lives in `FortressLibrary`. `String.fss` holds the string objects and traits (`CatString`, `SubString`). `FlatString`'s api states its component's `extends` header and has no `opr ||(a:FlatString, self)`. `FlatString.rangeContains` finds a character at any index of the range, and `CatString`'s `rangeContains` and `SubString`'s `IN` use it. There is also a known library bug (row 609): an implicit strided subscript `[:b:c]` is filled in from the right end, so `"abcdef"[:3:2]` gives `bd`. The specification's answer is `ac`.
- **Conditions:** The interpreter's library, under the distance stage. The strided-subscript bug is open.
- **Consequence:** Do not assert `bd` as correct. The expected-failure test `tests/XXXSubscriptImplicitStridedRange.fss` holds the specification's answer. `tests/StringPieces.fss` gates the `rangeContains` fix.
- **Evidence:** `tests/StringPieces.fss`; `compile-ladder/rung-string-slips/REPORT.md` sections 4 and 8; F-286, F-259.
- **Could not resolve:**
  - "in forms that the library already uses": it does not say which forms. Vague wording.
  - "asserts `true` for a character past its first occurrence": I read this as "`rangeContains` is true when the range covers a later occurrence of the character, not only the first". That is my guess, not something the entry states. Unclear wording.

## F-106

- **Established:** For each class that an `import java` names, the native-wrapper generator writes Fortress wrappers, for the compiled path, around every public, protected and package-private method, static or instance. It skips private methods, constructors, static initializers, and any method whose parameters or result use Java `byte`, `short` or an array type. If a method it does wrap has a type with no Fortress counterpart, the generator refuses the whole import.
- **Conditions:** Applies only to classes that some `import java` names. Classes that no import names, such as `systemHelper` with `setFinalStatic(Field, Object)`, are not bound by it.
- **Consequence:** A `nativeHelpers` method in an imported class must have a signature that maps to Fortress, unless it is private or skipped. Otherwise the whole import breaks (row 368).
- **Evidence:** The whole-import refusal was observed in a rebuild (`compile-ladder/rung-default-rendering/REPORT.md`, "The repair round"). The skips come from reading `FortressMethodAdapter.visitMethod` and `SignatureParser.unsayable`. `compiler_tests/NativeHelperPrivateUnmappedCompiled` gates the private-method skip.
- **Could not resolve:** Nothing blocking. A small point: the other skips (byte, short, arrays, constructors) come from reading the code and have no gating test. I take that from the evidence list, and it is clear.

## F-225

- **Established:** A self-typed trait is `C[\X\]` where `X extends C[\X\]`. In one with no `comprises` clause, or with only `comprises { ... }`, the compiled checker types `self` inside method bodies as `C[\X\] & X`, reading `X` from the F-bound. Method signatures keep `self` at plain `C[\X\]`, with two exceptions: the overloading exclusion test, and the Return Type check of a dotted method that an object redeclares at the same parameter types. In the second case the checker refuses a narrower return type, but a getter redeclared this way compiles. The checker refuses an extender whose argument is another type: `object Bad extends Integral[\ZZ32\]` is refused. In a trait whose `comprises` lists types, `self` in bodies is the trait met with the union of those types. The whole library's self-typed bodies pass, except `Integral`'s `numerator`, which each integer type declares instead. On the compiled path, default bodies that return `self`, or that call methods on a value of the self-type parameter, run. Walk has no such rule.
- **Conditions:** Implements P-146. Two parts are not the curator's decision: (a) the Return Type reading of redeclared dotted methods departs from P-146 and P-157 (row 1094); (b) the `comprises` reading is a batch plan's default. Accepting a parameter bounded by a self-typed trait, as in the `Containment` mixins, is "a default of the coordinator's". The prelude's `comprises T` spelling in `CompilerAlgebra.fsi` does not apply to the one library.
- **Consequence:** A worker must give a self-typed trait's extender the extender itself as the argument. A worker must not rely on returning a narrower type from a redeclared dotted method. The three defaults may change, because no decision backs them.
- **Evidence:** `compiler_tests/SelfType*` and `XXXSelfType*`; `Papers/Types/journal/justificationOfRTR.tex:626-630`; Steele's commit message on `655e65d53`; `rung-self-type/REPORT.md` sections 1, 2, 4 and 7; `rung-self-type-exclusion/REPORT.md` section 1.
- **Could not resolve:**
  - "The checker also takes a parameter bounded by a self-typed trait that the trait extends at that parameter": I cannot parse which trait extends what, or whether "takes" means "accepts". Unclear wording.
  - Why reading `self` as `C[\X\] & X` in the trait's signature leads to refusing a narrower return type is not explained. I cannot check that direction. Unclear wording, or a Return Type Rule detail I lack.
  - "coordinator": the skill does not define the role. Unclear wording.
  - "save in ... the Return Type check of a dotted method redeclared below the trait" in the bold claim and the later sentence "where an object's dotted method redeclares" seem to describe the same exception, but one says "below the trait" and the other says "an object's". I cannot tell whether a sub-trait's redeclaration counts. Unclear wording.
  - "the generic object for which it may not hold" depends on F-385.

## F-268

- **Established:** The code generator can emit `Any` as a static argument in an `extends` clause (`GETSTATIC fortress/AnyType$Any$RTTIc.ONLY`), including `Any` as an element of a tuple or arrow argument: `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. It crashes on a tuple or arrow argument with an element that is itself a tuple or an arrow, whether or not `Any` appears: `Cannot invoke "...getApiName()" because "id_or_op" is null` (row 1158).
- **Conditions:** Static arguments of `extends` clauses on the compiled path. Arguments nested one level work. Deeper nesting crashes.
- **Consequence:** Do not write a nested tuple or arrow as a static argument in an `extends` clause on the compiled path until row 1158 is fixed.
- **Evidence:** `CodeGen.generateAnyTypeReference`, read; `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test`, `XXXExtendsGenericAtNestedTuple.test`; the two REPORT.md files named.
- **Could not resolve:** Nothing.

## F-279

- **Established:** Under walk, slicing an `Array2` or `Array3` whose lower bound is above zero gives the same elements as slicing a 0-based array, and so does slicing a shifted `Array2`. `subarray` subtracts the base from the offset, `Array3`'s `[:]` passes its base on, and `SubArray2.subarray` subtracts its own base.
- **Conditions:** Walk only. On the compiled path under the one library, a column or row subscript of a shifted `Array2` is refused, because `shift` returns the unsized `Array` (row 1161).
- **Consequence:** Under walk, nonzero-based and shifted 2-D/3-D slices can be trusted. Compiled code cannot take a row or column of a shifted `Array2` yet.
- **Evidence:** `Library/FortressLibrary.fss:2999`, `:3403`, `:3382`, `:2711`, `:3083`; tests `Array2SliceAtNonzeroBase`, `Array3SliceAtNonzeroBase`, `Array2ShiftedSlice`; the two REPORT.md files.
- **Could not resolve:**
  - "a slice of a shifted `Array2` and a shift of a slice, a column, a row or a shifted `Array2` read the right elements": I cannot tell what "a shift of" governs, or whether "a column, a row" are things shifted or things read. Unclear wording.

## F-282

- **Established:** The compiled export check pairs each api member with the component member that has the same name and header. Fields match by name, by modifiers other than `var`, and by type. An object's value parameters match by name in order, modifiers other than `var`, and type. A function's parameter names do not count. A non-`hidden` api field can also be met by a parameterless getter, and a `settable`/`var` field by a getter plus a setter. `bool` static arguments match by value or by parameter name, and `opr` arguments by their operator. `dim` and `unit` arguments never match (row 26). Top-level variables match by type, mutability and other modifiers. Each api member marked `abstract` must be declared in the component at that header, with or without a body; an abstract getter can also be met by a field (F-297). `FortressLibrary.fsi` now states its members at the component's headers (66 abstract, `String`'s nine among them), so the check finds no difference and the distance stage holds no export error.
- **Conditions:** The compiled export check, on `FortressLibrary` and its api. Subscripts the component never built are left out of the api. Walk checks no export (row 841, via F-297).
- **Consequence:** When writing an api, a worker must match the component's headers and mark bodyless members `abstract`. Where the api's type is "the contract", the component takes the api's type (for example `RR64`'s `truncate` at `ZZ64`).
- **Evidence:** About 20 `compiler_tests/Export*`/`XXXExport*` tests and `TopLevelVarByAssignExport`; the distance stage's per-site list; `tests/ExportAlignedMembersWalk.fss`; six REPORT.md files.
- **Could not resolve:**
  - "`String`'s nine among them" conflicts with F-286, which says the api writes 14 of `String`'s members `abstract`. Unclear wording, or a stale count.
  - "Where the api's type is the contract": I cannot tell how to decide when the api's type, rather than the component's, is the contract. Unclear wording.
  - "Walk's values of the moved members": the entry never says which members moved. Unclear wording.
  - "That zero holds with every api member counted": I take it to mean that no member was left out of the count to get zero. Readable, but implicit.
  - "reads `abstract`" in the bold claim is vague until the body explains it.

## F-285

- **Established:** In the components the distance stage checks, the one library writes explicit static arguments on every big-operator clause form whose operator's bound names its own parameter, such as `BIG MIN[\ZZ32\]` and `SUM[\T\]`, and on every list comprehension (`<|[\E\] ... |>`), as P-78 asks. Arguments left unwritten belong to plain-bounded big operators (`BIG ||`, `AND`, `OR`) or to `BIG LEXICO`, which has no static parameter. `__bigOperator2`'s fused arm casts its result to `O0` using the library's cast device (F-264). So the distance stage holds no site for an unwritten argument or for the fused arm. Under walk, `List`'s and `PureList`'s strided subscripts return `List[\E\]`.
- **Conditions:** On the compiled path a pure list's range subscript is refused, because `PureList`'s api declares none and the checker types it at `ZeroIndexed`'s (row 1159). The checker could infer the arguments itself (F-364), but the library keeps them written.
- **Consequence:** A worker adding a reduction or comprehension in these components writes the static argument, as P-78 says.
- **Evidence:** The cited lines of `FortressLibrary.fss` and `List.fss`/`PureList.fss`; the distance stage (`explorations/coordinator/tools/distance/run.sh`, typecheck kind 0); `tests/WrittenReductionArgumentsWalk`, `NestedReductionFusion`, `PureListStridedSubscriptWalk`, `PureListStridedSubscriptObjectsWalk`; `rung-body-arguments/REPORT.md`.
- **Could not resolve:**
  - "twelve components the distance checks" conflicts with the skill and with F-288, which say the distance stage checks fourteen. Unclear wording, or a stale number.
  - "clause form": I take it to mean a big operator written with generator clauses (`OP[i <- r] e`), but the skill does not define it. A language concept I lack.
  - "`__bigOperator2`'s fused arm" and "`O0`": I could not identify the arm or the parameter without the code. A library concept I lack. "cast device" depends on F-264.
  - "typecheck kind 0": unexplained. Unclear wording.
  - "a pure list's range subscript is refused" next to "`PureList`'s ... writes it too, and answers a `List[\E\]`": the range subscript (refused when compiled) and the strided subscript (fine under walk) look like two different subscripts, but this is easy to misread.

## F-286

- **Established:** The api's `String` marks 14 members `abstract` (listed). The component's trait declares all 14 with no body, and `FlatString`, `CatString`, `EmptyString` and `SubString` each define all 14 under walk. `String`'s `excludes` clause, `{ Number, Char, AnyMultiplicativeRing }`, is the same in the api and the component, and `AnyList` states its own exclusion of `String`. So `String` has no entry in `FortressLibrary`'s export error.
- **Conditions:** The current library.
- **Consequence:** A new string object must define the 14. A new bodyless member of `String` must be marked `abstract` in the api.
- **Evidence:** `Library/FortressLibrary.fsi:2585-2660`, `Library/FortressLibrary.fss:4599-4735`, `Library/List.fsi:55`; `tests/StringMembersPromisedWalk.fss`; the distance stage's per-site list; `rung-string-members/REPORT.md`.
- **Could not resolve:** The count of 14 conflicts with F-282's "`String`'s nine" (see F-282). Otherwise clear.

## F-288

- **Established:** The fourteen components that the distance stage checks are closed under import. `List` imports `CovariantCollection` and `OneShotFlag`, both are on the stage's list, and neither imports anything. The checker checks all fourteen to the end and finds no error ('#total 0', '#crash none'). `CovariantCollection`'s api states its component's members and headers, and its `upward` takes its target type from its first argument. `List` depends on both imports at run time: every `ArrayList` holds `OneShot` fields, and every list comprehension goes through `covariantCompr`.
- **Conditions:** "No error" covers the checker only. The distance stage does not measure the code generator.
- **Consequence:** After the switch-over, `List` compiles only if the code generator also compiles `CovariantCollection` and `OneShotFlag`.
- **Evidence:** `Library/List.fss:13`, `:15`, `:178-179`, `:253-254`; `tools/distance/run.sh:87-90`; the distance stage; `compiler_tests/ExportVarObjectParameter`; `tests/CovariantCollectionArmsWalk.fss`; `rung-list-imports/REPORT.md`, `reviews/batch-28-review.md`.
- **Could not resolve:**
  - "`upward` takes its target type from its first argument": I do not know what `upward` does or why this matters here. A library concept I lack.

## F-297

- **Established:** The compiled export check counts every api member (`equalListMembers`). It matches each `abstract` member at the api's header, with or without a body (`equalAbstractMember`, `equalFnHeaders(..., true)`, the team's 2009 comparison). It reports 'missing members of the trait/object in the component' for a member left out and 'different method' for one at another header. A non-`hidden`, non-`private` field of the same name and type also meets an abstract getter, because a trait's field declaration declares its abstract getter. The 12 members that `FortressLibrary`'s traits lacked (listed) are now declared without bodies.
- **Conditions:** The compiled path. Walk compares no component with its apis (row 841).
- **Consequence:** Each api member marked `abstract` needs a declaration at the same header in the component. A field is enough for a getter.
- **Evidence:** `ExportChecker.scala:846`, `:879-891`, `:883-889`; `Specification/basic/traits.tex:722-723`; five export tests; the distance stage's per-site list; `rung-abstract-declared/REPORT.md` and `JUDGE.md`.
- **Could not resolve:**
  - "the compiler's prelude declares its 85": 85 of what (abstract members? members its api writes `abstract`?) is not stated. Unclear wording.

## F-315

- **Established:** The code generator compiles three things: (a) a trait or object that extends a generic trait at `Any`; (b) `try` with a `forbid` clause, where an uncaught exception of a forbidden type is rethrown as a `ForbiddenException` chained to it, built by the library's constructor, and the `finally` clause does not run (row 890); (c) functions and methods declared `test`, because the shared modifier guard admits `test` and `override`. `Bottom`, `Self` or an abbreviated type as the `extends` static argument is refused. The library's `test stringifyChars`, once stopped by a varargs call, is now emitted.
- **Conditions:** The compiled path. A `test` method compiled and ran in one probe, but no test gates it.
- **Consequence:** The `finally`-skipped behaviour is a recorded gap, not intended (row 890, with an expected failure). Do not rely on `finally` after a forbidden exception.
- **Evidence:** `CodeGen.java:3462-3465` (`fnDeclCompilableModifiers`), read; `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ForbidClauseCompiled.test`, `TestModifierCompiled.test`, `XXXFinallyOnEscape.test`; `rung-codegen-walls/REPORT.md`; `reviews/batch-25-review.md`.
- **Could not resolve:**
  - "an abbreviated type": I do not know what counts as abbreviated (a type alias? shorthand like `ZZ32[n]`?). A language concept I lack.
  - That the `finally` not running is a defect, not the design, I infer only from the row number and the `XXX` test. The entry states it as plain behaviour. Unclear wording.
  - "F-34's measure": depends on F-34.

## F-330

- **Established:** Under walk, `JavaBufferedWriter` is backed by a Java `FortressBufferedWriter`. `stdOut`, `stdErr`, `Writer` and `BufferedWriter` are plain Fortress objects over it. The trait's `write`s, `flush`, `close` and its three factories (file name, standard output, standard error) are natives on `nativeHelpers/fileOps`. Walk's loader carries the trait through `FortressBuiltin`'s private native object `JavaBufferedWriterObject`. A missing file raises the library's `FileNotFoundException`, which `catch` can catch. `BufferedWriter` has no buffer of its own: every call passes straight through, though its api still takes a size. A worker chose this because a buffer in a `var` field would need `atomic` around I/O. `FileWriteStream` is also a plain `WriteStream` over `JavaBufferedWriter`.
- **Conditions:** Walk. The compiled side is covered by one test (`NativeHelperFamilyWriterCompiled`).
- **Consequence:** Do not expect buffering from `BufferedWriter`'s size argument. The no-buffer design is a worker's choice, not the curator's decision.
- **Evidence:** `Library/FortressLibrary.fss:2072-2081`, `:2094-2099`; `StaticNativeApp.java:70`; `NamingCzar.java:492-493`; `Library/Writer.fss:38-44`, `Writer.fsi:24`; `tests/NativeHelperWriterWalk`, `compiler_tests/NativeHelperFamilyWriterCompiled`; `rung-io-writer/REPORT.md`.
- **Could not resolve:**
  - "the checker's walk-world table reads `FortressBufferedWriter` and `FortressBufferedReader` as the one library's traits": I do not know what the "walk-world table" is or why the checker, which walk switches off, takes part in this. Unclear wording.

## F-374

- **Established:** On the compiled path, an object's `var` field (or `var` value parameter) is a `MutableFValue` cell, held in a `public final` JVM field and made by the constructor. Each read and write checks `BaseTask.inATransaction()` and goes through the transaction or the cell, using the same code as a top-level `var`. Loop bodies and function expressions in the object's methods capture the cell. So `atomic` tracks `var` fields, and every access pays the check, even outside `atomic` (row 641). A non-`var` field holds its value directly. `atomic e` is compiled as an atomic block whose body is `e`, with the block's limits (row 322). A `value` object with a `var` field, which nothing refuses (row 112), loses strict equivalence: `V(1) === V(1)` is `false`. The library has one such object, `Lazy`.
- **Conditions:** The cell design is a planner's default, not the curator's decision.
- **Consequence:** A change to transactional variable code reaches fields with no second edit. A new kind of nested context must capture a field's cell as it captures a top-level `var`'s. Do not give a value object a `var` field.
- **Evidence:** `compiler_tests/AtomicFieldCompiled`, `VarFieldCapturedCompiled`, `AtomicExprCompiled`; `rung-atomic-expr-field/REPORT.md`.
- **Could not resolve:**
  - "an atomic expression is its body in an atomic block": the bold wording is hard to parse. The body text (`CodeGen.forAtomicBlock` on the block that holds `e`) makes it clear. Unclear wording.

## F-380

- **Established:** On the compiled path, a numeral converts in place in these positions: at the end of a block, `try`, `case` or atomic expression, and as a tuple element.
  - **At a declared type** (return type, typed binding, parameter, an `if`'s other branch): the checker coerces a numeral that ends a block after a local declaration, and each numeral tuple element, so the code generator folds it to a constant. An out-of-range numeral is a static error. The numerals of an `atomic`/`tryatomic` value or body also convert, inside the transaction. `tryatomic` is checked only, because the code generator stops at it (row 353).
  - **Where no type is fixed:** such numerals take the numeral default type. This covers block ends after a local declaration or local function, tuple elements, the end of a `try` without `finally`, and numeral tuples of `case`/`try`/atomic at an untyped tuple binding.
  - A `try` with `finally` is typed with the finally block's `()` (row 1156).
- **Conditions:** The compiled checker and code generator.
- **Consequence:** A numeral in these positions needs no explicit conversion. A `try ... finally` that ends in a value does not give that value's type (row 1156, a gap).
- **Evidence:** About 13 `compiler_tests` (listed); `rung-numeral-block-end/REPORT.md` and `SKEPTIC.md`; `rung-checker-small-defects/REPORT.md` and its `SKEPTIC.md` for the four numeral joins of `impls/Functionals.scala`.
- **Could not resolve:**
  - "an `if`'s other branch" as a declared type: I read it as "the type of the other branch fixes this one's". Plausible, but not stated. Unclear wording.
  - Whether row 1156's `()` typing is a defect or intended is not stated. I infer a defect from the row number. Unclear wording.

## F-403

- **Established:** The one library declares `EQV` (`≡`) and `NEQV` (`≢`) on two booleans as top-level operators beside `<->`. `EQV` is `if a then b else NOT b end`, which calls no `=`. `NEQV` is `NOT (a EQV b)`, as the specification defines it. Walk and the compiled path both run them. Applied to a program's own objects, each is a type error: walk fails at the call with a unification error, and the compiled checker gives 'Could not check call to operator EQV'. A program importing `AplCore` gets one overload set holding its own `≡`/`≢` and the library's, as P-181 asks. Its own calls keep their values, and booleans give `t ≡ f` = `false` and `t ≢ f` = `true`.
- **Conditions:** The specification and the prelude write these as `Boolean` methods. The top-level form is a batch plan's default under P-37, not the curator's decision. No gated program and no line of microGPT imports `AplCore`.
- **Consequence:** Do not use `≡` as a general equivalence on user objects. The form (top-level versus method) may change. An undeclared operator like `APPROX` is refused at load (F-416).
- **Evidence:** `Specification/basic-lib/Fortress.NegatedOperators.tex`; `tests/BooleanEquivalenceWalk.fss`, `one_library_tests/OneLibraryBooleanEquivalence.test`; `rung-boolean-equivalence/REPORT.md`.
- **Could not resolve:**
  - "within P-37": I cannot tell what P-37 allows. Its use here depends on that entry.
  - "t ≡ f and t ≢ f ... print false and true" sits in the `AplCore` sentence. I read it as "the boolean results stay correct with the merged set", but it could be read as an `AplCore`-specific effect. Unclear wording.

## F-414

- **Established:** On the compiled path, `object Twice extends { Tr, Tr }` loads as a `Tr`, because the code generator drops the repeated name and keeps the first. A local `var m: (Wide, ZZ32)` holds an assigned tuple and reads it back.
- **Conditions:** Compiled path.
- **Consequence:** Both constructs are usable compiled.
- **Evidence:** `compiler_tests/DuplicateExtendsEntry`, `TupleLocalVarCompiled`; `rung-codegen-runtime-small-defects/REPORT.md`.
- **Could not resolve:** Nothing.

## F-415

- **Established:** Under walk, subscripts of `PrimitiveArray`, `PrimImmutableArray` and `PrimImmutableRR64Array` check bounds through `ReadableArray1`'s `offset`. Out of bounds, they raise the library's `FailCalled` ('Index of dimension 1 out of bounds; got 5 which is not in 0#2'), as a vector does, and `catch` can catch it.
- **Conditions:** Walk, native arrays.
- **Consequence:** To test it, assert the failure as F-383 describes (a stop at load with `load_exception_contains=FailCalled`).
- **Evidence:** `LibraryBuiltin/NativeArray.fss:17`, `:19`, `:29`, `:39`; `tests/NativeArraySubscriptBoundsWalk`; `rung-library-arrays-strings/REPORT.md` section 1.8.
- **Could not resolve:** Nothing.

## F-416

- **Established:** Several front-end facts:
  - `dim Length` without `default` is accepted and gets no default unit, but the compiled checker refuses any `dim` (row 26).
  - An object expression's getter at the end of a `do` block is the object's getter. Its fields are its own names, so two object expressions and a top-level name may all be `data`.
  - Members after a method whose body is an object expression are checked as the enclosing object's members.
  - An object expression in a trait's method may have a `var` field.
  - A local function after a nested block is checked as a local function, so `private f()` there is refused.
  - Under walk, an undeclared operator in a chain (`x APPROX y`) is refused at load: 'Operator APPROX is not defined.'
  - `RatsUtil.getTempDir` deletes its `fortress<random>rats` folder with a shutdown hook. Only a JVM killed without hooks (as by `timeout -k`) leaves one behind.
- **Conditions:** As listed. `dim` still fails on the compiled path.
- **Consequence:** Stray `fortress*rats` folders mean a hard-killed JVM. Use these forms freely under walk.
- **Evidence:** Eight tests (listed); `rung-front-end-build/REPORT.md` and `SKEPTIC.md`.
- **Could not resolve:**
  - "An object expression's getter at the end of a `do` block is the object's getter": I cannot tell what the alternative reading was (the block's value? a top-level getter?), so I cannot tell what changed. Unclear wording.
  - "The `inTrait` save and the `forBlock` test" in Detail are code names with no explanation. Minor, unclear wording.
  - "refuses under walk an undeclared operator in a chain" says "chain", but the example is one infix use. What a chain is, I take from the skill's partial precedence. Minor.

## F-383

- **Established:** Walk's harness (`InterpreterTest.thrownAtLoad`) counts a static error raised before the run by a phase after the parse (such as the disambiguator's) as a refusal at load. It does this when the cause chain holds a `StaticError` or a frame of `Driver.evalComponent`. A walk `.test` with `load_` keys expecting that refusal passes. The parser's syntax-check refusals (as 'Object method n lacks a body.') arrive as a parse `ProgramError` and are reported 'Failed after load' (row 1160). A failure raised with `fail` prints `FAIL:` before throwing, and the harness fails any plain test whose output holds `FAIL`.
- **Conditions:** Walk's harness.
- **Consequence:** A syntax-check refusal can be asserted only by a compiled test, and that test is `XXX`-named, because a plain compile test is red whenever the compile reports errors. A walk test asserts a `fail`-raised failure only as a stop at load, from a plain top-level initializer, with `load_exception_contains=FailCalled`.
- **Evidence:** `FileTests.java`; `Library/FortressLibrary.fss:54-57`; `tests/TypecaseUndefinedArmWalk.test`, `tests/NativeArraySubscriptBoundsWalk`; `compiler_tests/XXXObjectMethodAfterObjectExpr.test`; the two REPORT.md files.
- **Could not resolve:**
  - The `XXX` prefix means "expected failure" in the skill. Here it marks a passing test of a refusal, so the two senses seem to differ. I could not reconcile them from the skill core alone. It may be a convention of `references/tests-writing.md`, which I did not read. Unclear wording.
