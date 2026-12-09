# Cold read of the record landing's clean entries

Cold reader's report on `clean.txt` beside this file, 37 entries (28 facts, 9 positions). Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and the skill's `references/records.md`, `compiler.md`, `interpreter.md` and `library.md`, by search for terms. Nothing else was read. Where an entry disagrees with the skill's text, the point is listed under "Could not resolve", since a worker holds both.

## F-380, a numeral converts where it stands (compiled path)

- **Established:** On the compiled path the checker converts a numeral to the type that its place expects: a return type, a typed binding, a parameter, or the type of an `if`'s other branch, when that type declares a coercion from the numeral's type. The coercion runs on the numeral itself, so the code generator emits a constant; a numeral outside the type's range is a static error. This works in every result position (end of a block, after a local declaration, `case`, `typecase`, `label` and its exits, `try`, `atomic`, `tryatomic`), and for each numeral element of a tuple or an array literal. Where no type reaches the place, the results of the join are typed by one rule: all numerals, the narrowest default that holds them; otherwise the join of the typed results, with each numeral converted into it; otherwise the numerals' default, if it holds each typed result.
- **Conditions:** Compiled checker only. `tryatomic` is checked only, since the code generator stops at it (R-353). A mixed join that fits neither the typed results' join nor the numerals' default keeps a union with a numeral type; as a `typecase` selector, a clause at the numeral's default is then refused as unreachable (R-1373). A `typecase` selector fixes no type (F-342). Type parameters follow the same join rule (F-73).
- **Consequence:** A worker can write numerals at typed places and in result positions on the compiled path and expect conversion and constant folding; an out-of-range numeral is refused at compile time. At untyped places, predict the type by the three-step rule. Do not expect a compiled `tryatomic` to run.
- **Evidence:** Read in the code (`Misc.scala` `numeralAt`; `Functionals.scala` `numeralMeeting`, `resultLeaves`); the listed `compiler_tests` and `one_library_tests`, among them `TypecaseBodyCoerceRungG` for a whole-body `typecase`.
- **Could not resolve:**
  - "an `if`'s other branch" listed as a declared type: wording. It can mean the other branch's static type acts as the expected type, or that the branches meet by the join rule given later; the entry gives both mechanisms and does not say which applies to an `if`.
  - "converts the numeral by that coercion of the numeral itself": wording. Read as "the coercion declared from the numeral's own type, applied to the numeral, not to its default value", but the phrase is opaque.
  - "the end of a block, also after a local declaration" is listed among converting places, and later "a numeral that ends a block after a local declaration ... takes its default". Reconcilable only by reading the first as "with a declared type" and the second as "where no type reaches": wording.
  - "where it holds each typed result": wording. "Holds" can mean "is a supertype of" or "each typed result converts into it"; numbers are siblings, so the two readings differ.
  - "A `typecase`'s selector is a place that fixes no type": the skill's `compiler.md` says a numeral as a `typecase` selector keeps its own type, `NaturalNumeral[\1,10,7\]`, so `typecase 7 of ZZ32` is refused (R-963). Entry and skill disagree; a worker cannot tell which holds now.

## F-368, walk builds an array literal at its place's element type

- **Established:** Under walk an array literal becomes a library array whose element type is the one its place declares (typed binding, top-level variable, object field, parameter, assignment to a variable, declared return type, a tuple element whose declared tuple type names an array type), or else the narrowest type that holds its elements, else their join. At the top level the literal is built lazily in the variable's cell, so readers above the declaration and importers see the array. The declared size is checked, with one message at top level and in a block. A call's argument is built at the parameter's element type; an overloaded call first builds it at its elements' default. Written static arguments on a literal are ignored, with no error (R-12). A `var` bound to a literal in a block is mutable.
- **Conditions:** Walk only. Such a line does not compile, since the code generator has no case for an array literal (R-1245). Typing an untyped literal at the narrowest type departs from the specification ("Array Expressions": the union of the element types); that is a worker's choice the curator has not decided.
- **Consequence:** Under walk a model table can be a typed top-level literal, as `shp: ZZ32[9] = [...]`, but not in a compiled program. A worker meeting the untyped-literal typing should treat it as undecided, not as a curator's decision. Do not rely on `[\T\]` written on a literal.
- **Evidence:** Read in the code (`Coercions.coerce`, `coerceTuple`, `LazilyEvaluatedCell.getValueNull`, `BuildEnvironments.forVarDecl4`, `LHSEvaluator.topLevelArray`, `forLValue`, `Numerals.pasteDefault`) and the listed `tests/` files.
- **Could not resolve:**
  - "which runs the block's code, `libraryArray`": wording. Read as "reuses the builder that a literal in a block uses, `libraryArray`", but "the block's code" could also mean code of some particular block.
  - "an overloaded call builds it at its elements' default first": wording. It does not say what follows: whether the default-typed array then converts, dispatches as is, or fails at an `RR64[3]` parameter.
  - "an assignment to a variable" as a place that declares the element type (`ArrayLiteralAssigned.fss`): the skill's `interpreter.md` says an array literal assigned to an array variable, `t := [7 8]` for `var t: ZZ32[2]`, is not built, 'Type mismatch assigning' (R-1025). Entry and skill disagree.

## F-448, the compiled checker types a numerals' array literal (one library)

- **Established:** With the one library, the compiled checker types an array literal containing numerals at the expected array type's element type when one reaches it (`g: RR64[3] = [0 1 3]`, `q: QQ[2] = [0.5 1.5]` accepted), and otherwise by the join rule of F-380 among numerals and typed elements (`[k 2 3]` with `k: ZZ32` is `ZZ32`). A literal as an element of a tuple at a tuple type naming an array type is accepted. A literal with a negated numeral, `[-1 2 3]`, is accepted, also by `fortress typecheck`, because the fold runs before the checker.
- **Conditions:** One library only (the compiler's prelude is not mentioned). A call's argument is checked without the parameter's type, so `sumA([1 2 3])` for `sumA(a: RR64[3])` is refused, though walk runs it (R-1378). No array literal reaches bytecode (R-1245): these literals are typechecked only.
- **Consequence:** Checker work on array literals can rely on this typing; a compiled program still cannot contain an array literal, and must not pass a numerals' literal at a wider element type.
- **Evidence:** Read in the code (`Misc.scala` `numeralAt` and array cases; `Functionals.scala` `numeralMeeting`); observed in the listed tests; the negated numeral in the numerals audit's runs.
- **Could not resolve:**
  - "One with a negated numeral ... compiles": wording, read two ways. It may mean "passes the checker of `fortress compile`", or that it produces bytecode, which the same entry rules out ("typechecked only").
  - "a numerals' array literal": wording. The title suggests a literal of numerals alone, but the body types literals that mix numerals and typed elements.
  - "(`one_library_tests/OneLibraryNumeralArrayInTuple`, `typecheck`)": wording. Probably the test's `typecheck` step only, but the bare word is not explained.

## F-458, the compiled path desugars a tuple assignment before the checker

- **Established:** The compile command rewrites a tuple assignment before type checking, in `AssignmentAndSubscriptDesugarer`. When the right side is a tuple expression of the same arity, each element that is a literal, or an operator on literals that the numeral fold makes one constant, is assigned directly, so its numeral converts at its variable's type; the other elements are first evaluated into temporaries, so every element that can raise or read a variable is evaluated before any variable is assigned (the specification's two phases). So `(c, d) := (1, 0.5)` with `var d: QQ` compiles and gives `1/2`. Walk does not desugar tuple assignments; it evaluates them in `Evaluator.forAssignment` and refuses that example (R-1318). `PreDisambiguationDesugaringVisitor.forAssignment` is a no-op on both paths.
- **Conditions:** Compile command only, gated by `Shell.getAssignmentDesugaring()`. An element that is not a constant (a call, `1 DIV 0`, a program's own operator) keeps a temporary at its own type.
- **Consequence:** A fix of tuple assignment belongs in `AssignmentAndSubscriptDesugarer` (compiled) or `Evaluator.forAssignment` (walk), never in `PreDisambiguationDesugaringVisitor.forAssignment`, which runs on neither path.
- **Evidence:** The tests' runs (`TupleAssignNumeralsCompiled`, `TupleAssignRightSideFirstCompiled`, `XXXTupleAssignNumeralsWalk`, `XXX6at`); the switches read in the code.
- **Could not resolve:**
  - "`use_scala` and the switch": wording. "The switch" is not named; it could be a `Shell` flag or the switch-over to the one library.
  - "keeps its temporary at its own type": wording. It does not say what then happens when that type differs from the variable's, as a non-constant `ZZ32` element assigned to a `var d: QQ`: converted, or refused.
  - "`compiler_tests/XXX6at` (the checker's messages at the direct numerals)": wording. By the skill an `XXX` compile test asserts a refusal, but the entry does not say which program the checker refuses there, or why a directly assigned numeral draws a message at all.

## F-37, a compiled `typecase` on a sized type tests the class

- **Established:** On the compiled path a `typecase` clause at a sized type, as `Vec[\ZZ32,3\]`, compiles to one `INSTANCEOF` on the instantiation's class, `Vec⟦FZZ32,3⟧`. In a generic function whose size is a static parameter, the class loader puts the size into that instruction when it makes the function's instance. So the clause separates `Vec[\ZZ32,3\]` from `Vec[\ZZ32,4\]` without reading the size's run-time descriptor (P-41).
- **Conditions:** Compiled path. Not run: a `typecase` that is a whole function body at a size and whose clause values are numerals. Without a size such a body runs (F-380).
- **Consequence:** A worker can rely on a compiled sized `typecase` to tell sizes apart, also in generic code; a whole-body numeral `typecase` at a size is untested.
- **Evidence:** `compiler_tests/NatRtCase` and `NatRtCaseGen`; the bytecode read in `perf-probes/nat/size-probes.md` section 4.
- **Could not resolve:**
  - "a `typecase` that is a whole function body at a size": wording. "At a size" may mean a function generic over a size, or a clause whose type is sized.
  - "R-340 holds the shapes that crash code generation": read two ways. It may say that the unrun case is one of R-340's crashing shapes, or only point to R-340 for related crashes; the skill gives R-340 as a `label` block that ends in a numeral, so the link to a sized `typecase` is unclear.

## F-73, the compiled checker infers static arguments with coercion

- **Established:** For a generic call, the compiled checker picks a type parameter's argument as the narrowest type that every argument at that parameter converts into and that the bound allows. This holds when the parameter is the whole type of each value parameter it appears in, as `T` in `pick[\T\](x: T, y: T)`. Candidates are the arguments' static types, their coercion targets, and the bound when the bound is a trait other than `Object` or `Any`. When another argument fixes `T` through a type like `Box[\T\]`, an argument at a parameter typed `T` converts to it: `scale(b, 3)` with `b: Box[\RR64\]` gives `T = RR64` and converts the `3`. The call's expected type also takes part (F-78). With no expected type, numerals among the arguments meet by F-380's join rule, so `pickb(z, 1)` with `z: ZZ64` is `ZZ64`. Walk also infers with coercion, from run-time types (F-137).
- **Conditions:** Compiled checker. Refused: a call with a function argument whose parameter type is not written, as `fn x => x` (R-507), and a call with more than 64 combinations of candidate types (R-506).
- **Consequence:** A worker can write mixed-width generic calls and expect the narrowest common type, as P-74 asks, and subtyping tried before coercion, as P-49 asks. Write the parameter types of function arguments to generic calls; keep candidate combinations small.
- **Evidence:** `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC`, `InferCoercionShapes`; `one_library_tests/OneLibraryNumeralMeetingRule`; read in `Functionals.scala` (`preDefault`, `numeralMeeting`).
- **Could not resolve:**
  - "coerces its arguments only when that attempt is not kept": wording. "Not kept" may mean the subtyping attempt failed, or that it succeeded but was discarded for another reason.
  - `pickb`: not defined in the entry; read as a two-argument function like `pick`, but its signature is not given.

## F-92, the one library orders pairs, triples and comparison values

- **Established:** In the one library, `<` and the other order operators on pairs and triples require each element type to extend `StandardPartialOrder`, and compare elementwise by `CMP` and `LEXICO`, following the team's bodies; so a pair of floats is ordered (P-154). `CMP` agrees with `<`. If the deciding elements are unordered, `<` gives `false` and `CMP` gives `Unordered`. `LEXICO` with `Unordered` on the right: `LessThan` and `GreaterThan` give themselves, `EqualTo` gives `Unordered`, as the specification's table says. Under walk, a tuple with an element that is not a partial order, as `()`, is refused at the call, even when earlier elements decide; numerals of two defaults at one position meet at the narrowest default, typed numbers at the narrowest type that holds them, so `(1,2) < (1,2.5)` is `true`; a `ZZ64` against an `RR64` is refused.
- **Conditions:** The compiled checker refuses `(1,2) < (1,2.5)` under both libraries (R-1380). Operands with declared element types, as `p: (ZZ32,RR64) = (1,2)`, convert and compare on the compiled path.
- **Consequence:** To compare tuples with mixed numerals in a compiled program, declare their types first. Do not compare tuples with non-ordered elements.
- **Evidence:** The team's bodies (`a874948ac:Library/FortressLibrary.fss:4290-4294`); `tests/TupleOrder*`, `tests/LexicoUnorderedWalk.fss`; `tests/TupleOrderMixedWalk.fss` for walk's `true`; `Specification/advanced-lib/comparison.tex`.
- **Could not resolve:**
  - "declares the order ... on the comparison values": wording. Read as `LEXICO` and `CMP` on the values `LessThan`, `EqualTo`, `GreaterThan`, `Unordered`, but "order on" them is odd for an operator that combines them.
  - "`(1,2) < (1,2.5)` is `true`" under walk: the skill's `library.md` says walk refuses numbers of two run-time types at one position, citing this same example (R-1211). Entry and skill disagree.

## F-251, the compiled checker opens a `comprises ... where` type variable at a call

- **Established:** When a trait lists `comprises { Box[\E\] } where [\E\]`, the compiled checker, at a call, gives an argument of that trait a fresh type for `E`, private to the call, bounded by the clause's binding (`[\E extends B\]`) and its constraints (F-256), the same way it opens a listed type's `nat`/`int` sizes (F-146). The fresh type cannot flow into a place declared at another type, two values get two distinct fresh types, and Amin and Tate's 2016 unsoundness shape is refused. The library's `AnyList` now has this clause live (`comprises { List[\E\] } where [\E\]`, once a comment); its `||` checks through the opened type. `addLeft` and `addRight` are `List`'s only, at its element type (P-151). Under walk the variable is bound as a symbolic type at load, `AnyList`'s element types are unchanged, and a foreign element in `addLeft` is refused at load.
- **Conditions:** Not opened where the checker reaches the trait as a parent (R-752). Outside the trait, a functional method of such a trait is read as a method of the trait type (`TypeAnalyzer.selfComprised`).
- **Consequence:** A worker can use `AnyList` values with `||` on the compiled path; mixing two `AnyList` values' element types, or letting the opened type escape, is refused. Use `List` for `addLeft`/`addRight`.
- **Evidence:** `compiler_tests/OpenTypeChecker`, `XXXOpenTypeEscapeChecker`, `XXXOpenTypeTwoChecker`, `XXXOpenTypeBoundEvidenceChecker`, `ComprisesWhereFunctionalMethodChecker`; `tests/OpenTypeWalk`, `AnyListElementTypeWalk`, `ListAddLeftForeignElementRefusedWalk`; the probe `perf-probes/where-clauses/REPORT.md` B.1, B.6.
- **Could not resolve:**
  - A `where [\E\]` clause after `comprises`: language concept I lack (not in the skill's core or allowed references); the entry's "fresh type" explains its effect but not its meaning.
  - "where it reaches it as a parent": wording. It may mean a value whose static type extends the trait, or the trait met while the checker walks up a type's parents.
  - "a functional method of such a trait is read as a method of the trait type": wording. The alternative reading it replaces is not said, so the effect is unclear.
  - "symbolic type" (walk): language or implementation concept I lack.

## F-307, small number and character operations name `nativeHelpers/` helpers

- **Established:** `ZZ64`'s and `ZZ`'s `asString` and `asExprString`, `NN32`'s and `NN64`'s `signed`, `Char`'s `codePoint`, and the top-level `char` are bound to Java helpers under `nativeHelpers/` (in `Library/FortressLibrary.fss` and `LibraryBuiltin/FortressBuiltin.fss`), with walk's values unchanged. The four over `NN32`, `NN64` and `Char` name transfer helpers themselves (F-308), which the checker reads at those types. `signed` of a value above the signed half wraps (F-331). `char` raises `IntegerOverflow` for a code point outside 0 to 1114111 on both paths.
- **Conditions:** Read in the code, not run: the compiled path also routes each `int` result that a binding declares at `Char` through the `char` helper (`BuiltinPrimitiveRewriter.transfer`), and those values are always in range.
- **Consequence:** These operations have bindings the compiled path runs, which the switch-over requires; a worker can rely on the range check of `char` and the wrap of `signed` on both paths.
- **Evidence:** `tests/NativeHelperFamilySmallWalk.fss`, `tests/CharCodePointOutOfRangeWalk.fss`, `compiler_tests/NativeHelperFamilySmallCompiled`, `CharCodePointOutOfRangeCompiled`; `nativeHelpers/simpleChar.java`; the rewriter read in the code.
- **Could not resolve:**
  - The title has no clear verb: it reads at first as a list of names. Only "name" in "name helpers" makes it a sentence; wording.
  - "The four over `NN32`, `NN64` and `Char`": wording. Which four (two `signed`, `codePoint`, and `char`?) is left to count.
  - "the reader's `read`": wording. Which reader (a file reader's `read`?) is not said.

## F-342, the compiled checker converts a numeral into its default where nothing fixes a type

- **Established:** The compiled checker gives a numeral its own numeral type, `NaturalNumeral` or `RadixPointNumeral`, under both libraries. At a place that fixes no type (untyped binding, `Any`, `Object`, `Number`, an unbounded type parameter, a receiver, a result with no declared return type) it becomes a `ZZ32`, or a `ZZ64` or `ZZ` when its value needs it, or an `RR64` if it has a radix point. So a getter on a numeral is the default type's: `(2.5).asRR64` is `RR64`'s, and `(1/256).asRR64` is `QQ`'s, as a folded quotient of integers is a `QQ` (F-339). A type parameter fixed by numerals alone, and the branches of an `if` or `try` that end in numerals alone, take the narrowest default holding them. In choosing a call's declaration, conversion to the default counts as no coercion (F-408). A numeral outside a bounded number type's range, or rounding to infinity there, is a static error at a typed place, including tuple elements and result positions; with no type, a radix-point numeral rounding to infinity at `RR64` is refused too. A type with no coercion from the numeral type refuses a numeral. The numeral types may be written only as a parameter's type, never extended. A numeral as a `typecase` selector takes its default.
- **Conditions:** Compiled checker. Array literals are F-448's, ties among declarations F-366's. The numeral coercion's four numbers are `ZZ` where nothing fixes a type and convert at a bounded number type, except at a call and across components (F-407).
- **Consequence:** Predict a numeral's type on the compiled path by its place; write a typed binding for a non-default type; do not write `NaturalNumeral` or `RadixPointNumeral` except as a parameter type.
- **Evidence:** Read in `KindEnv.scala` `getType`, `CoercionOracle.buildCoercion`, `NumeralConversion.infiniteDefaults`; `compiler_tests/LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, `RadixNumeralInfinityRefused`, `NumeralTypecaseSelector`, the listed `XXX` tests and `NumeralStaticDesignCompiled`; `tests/expTest.fss` compiled against the one library.
- **Could not resolve:**
  - "a numeral coercion's four numbers": language concept I lack. The skill's `library.md` shows three static parameters for `NaturalNumeral` and four for `RadixPointNumeral`; the meaning of the four is in `revival-changes.md`, "Numbers", which a cold reader may not open.
  - "converts where a place fixes a bounded number type" and "except at a call and across components": wording. Which place (inside the coercion's body, or at the numeral's site) and what "except at a call" withholds are not said.
  - The radix numeral that rounds to infinity with no type is refused here; the skill's `interpreter.md` and `compiler.md` say it gives `Infinity` on both paths (R-980). The `typecase` selector taking its default disagrees with the skill's R-963 (it keeps `NaturalNumeral[\1,10,7\]`). Entry and skill disagree on both.
  - "`either(true)` a `ZZ64`": the example's function is not given; wording.

## F-376, a compiled dispatcher casts an arm's result to its range

- **Established:** The dispatch method that `OverloadSet` writes for an overloaded name casts an arm's result to the dispatcher's range (its return type) in two cases: where the range is one of the dispatcher's static parameters, which the class loader instantiates, and where the arm's declared return type names the arm's own static parameters or its trait's. In the second case it casts to the range, not to the arm's return type, because that return type is a class the dispatcher's class cannot name. So a generic declaration beside one on an object type passes the JVM's verification at every instance, and `CovariantCollection`'s `APPCOV` and the generic arms of F-136 run.
- **Conditions:** A dispatcher without a principal member casts no arm's result. R-699's arm, whose parameter no argument fixes, dies at the call. At R-538's call the instance stays the one the value's run-time type gives. Read in the code only: `namesStaticParameter` reads type and size references, so an arm's own `bool` or `opr` parameter in its return type is missed; no run reaches such an arm on either path (R-307, R-1366, R-1367).
- **Consequence:** Generic and plain overloads with object-typed returns can be mixed on the compiled path. A worker fixing such casts works in `OverloadSet` (`generateCall`, `castArmResultToRange`, `armResultIsCastToRange`, `namesStaticParameter`).
- **Evidence:** `compiler_tests/OverloadReturnObjectDomain` (its `run` step), `GenericBesidePlainStatic`, `DispatchMethodArmRungG`; `one_library_tests/OneLibraryRunCovariantAppend`, `OneLibraryRunSeqOverStrings`; the `bool`/`opr` gap read in the code. Which declaration `OverloadReturnObjectDomain`'s call takes (`keep(self)`) is read from F-408's rules, not observed.
- **Could not resolve:**
  - "range" of a dispatcher: wording. Read as its return type; not defined in the entry or the skill.
  - "principal member": concept I lack; not defined in the entry or the skill.
  - "each arm with another declared return type": wording. "Another" than what (the range, or the other arms'?) is not said.
  - "which is a class named at a parameter that no class of the dispatcher names": wording. Read as "a class instantiated at a static parameter that the dispatcher's class does not have", but the phrase is hard to parse.

## F-393, the code generator scopes a local variable to the rest of its block

- **Established:** `CodeGen.forLocalVarDecl` adds a local declaration's bindings to the environment of its body only, after the initializer. So a closure or task after an `if` arm or another nested block does not read a JVM slot of that block's bindings, also when it uses the same name, as its own binding or as a numeral coercion's static parameter `r`, which a task does not capture, since a name in a type names no variable (`FreeVariables`).
- **Conditions:** Code generator, compiled path.
- **Consequence:** A worker can reuse a name after a nested block on the compiled path without a closure picking up a stale slot.
- **Evidence:** `compiler_tests/BlockBindingScopeCompiled`; `one_library_tests/OneLibraryRunClosureSizedCapture`.
- **Could not resolve:**
  - "reads no slot of that block's bindings": wording. It implies an earlier fault (a closure reading a dead slot) that the entry does not state, so what failed before is left to guess.

## F-426, `MatchFailure` and `CastError` are unchecked (interpreter's library)

- **Established:** In the interpreter's library, `MatchFailure` (raised by a `typecase` with no matching clause) and `CastError` (raised by a failed `cast`) extend `UncheckedException`, as the specification asks; the team's library had declared `CastError` a `CheckedException`. So `catch e UncheckedException` catches either, and `catch e CheckedException` catches neither.
- **Conditions:** Interpreter's library, which is the one library. Gated under walk; the `CastError` test also passes compiled under the one library. Whether the `MatchFailure` test passes compiled is not said.
- **Consequence:** A program catches these as unchecked exceptions and needs no `throws` clause for them.
- **Evidence:** `Specification/basic/expressions/typecase.tex` and `casting.tex`; `Library/FortressLibrary.fsi`; `tests/TypecaseNoMatchUncheckedWalk.fss`, `tests/CastErrorUncheckedWalk.fss`.
- **Could not resolve:** nothing; clear.

## F-443, compiled runs against the one library can fail where walk runs

- **Established:** With the one library, a compiled program can die at run time, give a different value, or be refused by the checker where walk runs it. Dies: a `String` read through `Indexed[\Char,ZZ32\]` at `indices` (R-1357); a list comprehension after its elements are collected (R-1352); `tests/StrictEquivalenceRuleWalk.fss` (R-1279); `every` of a rank-2 left range (R-1280). Wrong value: `tupS((z, w))` for `tupS[\T\](p: (T, T))` with a `ZZ32` and a `ZZ64` keeps the `ZZ32` unconverted, where walk gives `ZZ64` for both (R-1379). Refused: `l[#]` on a `List` or `PureList` (R-1273, R-1159), `l[1#2]` on a `List` (R-1283), importing `QuickCheck` (R-1233), a numeral at a trait-typed parameter its default extends beside a coercion-reached declaration (R-1277), `sumA([1 2 3])` (R-1378), and `(1,2) < (1,2.5)` under both libraries (R-1380). A built-in type carried by a hand-written Java class has two names at run time (R-995), with no program showing it. Fixing one wall of the switch-over can expose another behind it, as a rehearsal found.
- **Conditions:** Compiled path, one library. Calls at an opened size have their own limits (F-456). R-1283 has no reproducer; R-995 no program.
- **Consequence:** A worker moving a program to the compiled path should expect these walls and avoid these constructs, and should expect more walls behind any wall fixed.
- **Evidence:** Observed in runs at each row's reproducer; R-1378, R-1379, R-1380 at step 7 of climb batch 39b's gate; the rehearsal in a scratch tree.
- **Could not resolve:**
  - "a rank-2 left range, as `((0,0)#).every(-1,-1)`": language concept I lack. "Left range" (a range with only its lower bound?) is not in the skill.
  - "A built-in type that a hand-written Java class carries, other than an object over a payload class, has two names at run time": wording and concept. "Payload class" and what "two names" breaks are not explained.
  - "a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches": wording. Read as "an overload set with one declaration at `AnyIntegral` and one reached by coercion", but which declaration the rules want is left to F-366.

## F-444, a compiled call dispatches over every visible declaration below the checker's choice

- **Established:** On the compiled path, the checker passes the code generator, besides the call's applicable candidates, each other visible declaration of the name whose domain lies below the chosen one, when the set then spans more than one owner (a component or an api). The caller's overload method dispatches over that set; an imported member's arm names the exporting component's dispatch method, and an arity that only one member has gets a forwarding method at that member's signature. A set with one owner keeps the direct call. A call or arm that names an api declaration which the api's cover drops instead names the cover's wider declaration (`ExportChecker.uncoveredAbove`) and casts the result back; a generic declaration at the cover is named at the instance the dropped declaration's parameter types give. This builds P-182.
- **Conditions:** Not covered: functional or dotted method calls; generic declarations whose static parameters the call does not fix; varargs or tuple-parameter declarations at the cover; dispatch arms or forwarders at a generic declaration at the cover (read in the code, no run); function references (R-448); calls writing static arguments, which run the plain declaration (R-1257). A call whose chosen declaration takes static arguments, or where a varargs declaration applies, or with a type assumption among its arguments, keeps only the applicable candidates. Not reached: another component's more specific functional method, declaration of another arity, or more specific declaration beside a chosen generic or varargs one (R-1306, R-1307, R-1308, R-1310).
- **Consequence:** A compiled call can run a declaration of another component, as dispatch on all arguments asks; an api's covered declaration has no method of its own, so do not call it directly in generated code.
- **Evidence:** The listed `compiler_tests` and `one_library_tests`; the generic-cover limits read in the code.
- **Could not resolve:**
  - "cover" and "the api's cover drops": concept I lack beyond the entry's gloss (F-282: a component's wider declaration satisfies an api's narrower one). Which declaration "drops" from what is not explained.
  - "whose domain lies below the chosen one's": wording. Read as "whose parameter types are more specific than the chosen declaration's", but "domain" is not defined.
  - "the set then holds declarations of more than one owner, the unit or an api": wording. "The unit" (the calling component?) is not defined.
  - The limits sentence lists two different kinds of exception (cases not handled, and cases that keep the checker's set) in one long run, with "which reads plain declarations only" attached mid-list; it is hard to tell which clause each qualifier belongs to.

## F-450, C4's step and Adam at static sizes (probe)

- **Established:** A probe copy of C4 declares `object Gpt[\nat nEmbd, nat blockSize, nat nHead, nat headDim, nat vocabSize\]`, made once as `Gpt[\16, 16, 4, 4, 27\]()`, with the training step and Adam as its methods, and every array sized from those parameters, arithmetic on them, a method's own inferred size, or a witness at those sizes. Under walk, loss, gradient and Adam state equal C4's exactly (difference 0.0), with weights read through per-call shaped views (`MicroGptStatic`) or nine named typed views (`MicroGptViews`). The compiled checker against the one library reports no error site in the copy's vocabulary, loaders and model, where C4 has 42 (F-58), and does report planted errors at the ends of `step`, `adam` and the training loop, so it checks each body to its end.
- **Conditions:** The copy is a probe's; the model's files are unchanged, and its model-line changes go to the curator as diffs first (P-87). Its vocabulary is "decision D's" sized one, plus four non-size edits needed to reach zero sites. Under walk, a generic method whose declared type has arithmetic on its own size stops where the object is made (R-1337). Size relations are checked at run time, with no size solver (R-767). A view's shape is written at each call. Compiled: vocabulary and model compile; a run stops first at R-1172 (the loaders' import of `File`); what stops it after that is not measured; a file-free copy reached the mask, and whether it now passes the mask is not measured.
- **Consequence:** Static sizes for C4's hyperparameters are feasible under walk and pass the checker; they are not yet a compiled run. Model-line changes must be shown as diffs before being built.
- **Evidence:** Runs at `690f0eaa69`, no test: `c4s/walk.sh` on `MicroGptStaticQuick` and `MicroGptViewsQuick`, 17 of 17 checks each against C4; F-58's count command with `sites.py`.
- **Could not resolve:**
  - "decision D": wording. Not a `P-` number; a decision of the probe's report, not identified in the entry.
  - "a witness made at those sizes, such as `N[\nb nHead\]`": concept I lack (an object whose type carries a size?); not in the skill.
  - "the corpus keys take their size as a static argument at the call": wording. "Corpus keys" is not defined.
  - "four edits ... that are not about sizes take it to no site": read two ways: the zero count needs four extra edits, or those edits are the only difference from the sized vocabulary.
  - "what stops a run behind it is not measured, a size read at run time running compiled (F-456 ...)": wording. The trailing phrase hangs; it may name a suspected cause or a capability that now exists.
  - "which P-87 shows to the curator": wording. A position does not show; read as "which, by P-87, go to the curator as diffs".

## F-452, the compiled checker sees a subscripted assignment as the desugared method call

- **Established:** Under the compile command, with either library, `AssignmentAndSubscriptDesugarer` rewrites `a[p,q] := v` (also compound and tuple forms) to the method call `a._[_]:=((v, p, q))` before the checker, so the checker's subscript-assignment case in `impls/Operators.scala` is never reached. In the method call's check, a call with two or more subscripts is tried as written; if it does not check, it is retried as `a._[_]:=((v, (p, q)))`, which a declaration taking one index at a tuple of `Index` types (P-156) accepts, as the read `a._[_]((p, q))` is accepted. A declaration that takes the subscripts separately keeps them.
- **Conditions:** Compiled path. Whether the compiled write to the unsized array runs is not measured. Walk stops with an internal error at a subscripted assignment to a one-tuple-index declaration (`tests/XXXSubscriptAssignTupleIndexWalk.fss`).
- **Consequence:** Fix a subscripted assignment in the method invocation's check (`subscriptAssignmentAtOneIndex`, `impls/Functionals.scala`), not in the `Operators` case.
- **Evidence:** `one_library_tests/UnsizedRankTwoSubscriptAssign`; read in the code.
- **Could not resolve:**
  - "where it does not check, as `a._[_]:=((v, (p, q)))`": wording. "As" reads either as an example of a failing call or as the retried form; the second reading fits the rest.
  - "the unsized array's write": wording. Which unsized array (the test's rank-2 array?) is not said.
  - "a size read at run time running compiled (F-456)": the same hanging phrase as in F-450; its role in the sentence is unclear.

## F-129, a compiled size travels as a descriptor

- **Established:** On the compiled path, a size travels at run time as a descriptor object from `RTTIsize.of`, one per size value (P-41). In a run-time subtype test, a size's descriptor is a supertype only of an equal size. Programs whose sizes are known at compile time load, dispatch and run, except for the open cases listed. A size read as a value is a `ZZ32` that the class loader writes in (`FZZ32.make`); beyond 31 bits it writes `FZZ32.makeSize`, which raises a `java.lang.Error` no `catch` sees, where the rule asks `IntegerOverflow` (F-140, R-962). Closures and tasks capture a size as a free static parameter (F-135). A size that `reflect` makes from a run-time number runs compiled, read back or dispatched on, and a generic declaration called on it through the checker's opening of `NatParam` runs, instantiated at the call (F-456). No optimization uses a size: `compiler/optimization/` holds only the uncalled `Unbox.java`, and a dispatched call tests a size once per arm tried.
- **Conditions:** Not measured: the classes loaded, their bytes, loop costs. Open: a `ZZ32Vector` passed to a generic constructor fails at load (R-408); an object extending two instantiations of one trait, one at a static parameter, passes the checker and dies at load (R-414); walk refuses at load overloads on two sizes that the compiled run dispatches (R-416).
- **Consequence:** A worker can rely on sizes in compiled dispatch and subtype tests, should not expect sizes to speed up code, and must not use a size of 2^31 or more as a value.
- **Evidence:** `compiler_tests/NatRt*`; `tests/NatReflectTest.fss` under both libraries; the 31-bit route read in `MethodInstantiater.visitMethodInsn`, the error seen in a probe; a lookup of 0.9 ns (median of six runs, −2.2 to 7.0 ns) on a dispatched call of about 23 ns; `perf-probes/nat/size-cost.md`.
- **Could not resolve:**
  - "On the size probes' two designs that were not built, ... a loop bounded by a size was not measurably faster": wording. A measurement on designs "not built" reads as a contradiction; probably hand-made prototypes, but the entry does not say.
  - `reflect` and `NatParam`: concepts I lack from the skill; `NatParam` is explained only in F-270.
  - The timing names no machine, commit or JDK; a worker cannot tell whether it still holds.

## F-137, walk infers static arguments with coercion

- **Established:** Under walk, a generic call's static arguments are inferred with coercion, also for the declaration an overloaded call chooses: the declaration is chosen first, then instantiated (P-46), so a conversion other than a numeral's never changes which declaration runs. A lone type parameter takes the narrowest candidate among the arguments' run-time types, their coercion targets and its bounds that admits every argument: `ZZ32` with `ZZ64` gives `ZZ64`; `ZZ64` with `RR64` gives the declared bound, as `ZZ64` goes into `RR64` only explicitly (P-74). With no narrowest candidate it takes the bound or the join (F-141). A parameter fixed by another argument through `Box[\T\]` lets a narrower argument convert, as in F-73. Values at one type parameter, including varargs and tuple elements, meet at the narrowest type holding them all, numerals converted from their exact values; varargs or tuple elements with no narrowest type keep their join. A typed binding, top-level variable, field, assignment or declared return type passes its type to the call at its tail: it fixes a type parameter that the return type mentions other than as its whole type, and bounds one that only the return type mentions; arguments fix the rest. So `b: ZZ64 = id(3)` runs `id` at `ZZ32` and converts the result; `q: QQ = idg(0.5)` for `idg[\T\](x: T): T` is refused.
- **Conditions:** Walk instantiates by run-time types, so where a static type is wider than the value the paths differ, a deliberate departure (P-59, R-509). The expected type does not pass through an `if`, a `case`, a tuple, an array literal, a supertype of the return type, or a setter called from outside the object; an overloaded generic call takes none (R-706). Inferred, not measured: a numeral fitting `ZZ32` passed alone where the bound neither contains nor takes a `ZZ32` is not reached, since walk reads it as `ZZ32` (P-76).
- **Consequence:** A worker can expect walk to pick the narrowest common type for mixed widths; for an expected type to steer a call, put the call directly at the typed place.
- **Evidence:** `tests/InferCoercionRungK.fss`, `NumeralMeetingRuleWalk`, `InferVarargs`, `InferTupleMixedWidthsWalk`, `NumeralVarargsConvertsWalk`, `NumeralListDisplayDeclaredWalk`, `InferExpectedTypeCall`, `ExpectedTypeFixMethodField`; `Numerals.meet`, `forInference`, `EvaluatorBase.inferAtExpected` read in the code; the five `XXXExpectedType*Walk.fss`.
- **Could not resolve:**
  - "A lone type parameter": wording. It may mean the call's only type parameter, or one that is the whole type of its parameters (F-73's case).
  - `id` and `idg`: wording. Only `idg`'s signature is given; if `id` has the same one, why `id(3)` converts and `idg(0.5)` is refused (an `RR64` that does not go into `QQ`?) is left to infer.
  - "The inference does not reach, by inference and not measured, a numeral ...": wording. The sentence mixes "inference" as the subject and as the kind of evidence; what happens to such a call (refused, or run at `ZZ32`) is not said.
  - Six contexts the expected type does not pass through are listed against "the five" `XXX` tests: wording, which test covers which is unclear.
  - "at their tail": wording. Read as "to the call that is the whole value of the expression".

## F-228, walk instantiates an unwritten clause form by a declared type or the join

- **Established:** Under walk, a reduction or comprehension with no written static argument instantiates its big operator at a declared type: a local variable's type, or a top-level or local function's declared return type, also where the clause form ends a block. Otherwise the clauses run once into the library's collector `__elemsOf`, which keeps the elements in order and types them at the join of their run-time types; the operator is instantiated at that join, and the reduction runs over the collected elements, so each body runs once. Where the declared type or join does not fit the bound, the instance falls back as with no hint: a plain-bounded parameter takes its bound, an F-bounded one stays open (F-143). So a `SUM` of `ZZ32` and `RR64` values, whose join `Number` is outside the bound, runs each `+` at its operands' types. A big operator whose declared result is a trait of the program's own is read through the `BigReduction`, `Comprehension` or `BigOperator` it extends. This builds P-48 with walk's own types, not the checker's (P-12); where they differ, R-1008.
- **Conditions:** Not directing: a method's return type, a top-level variable, a field, an assignment, a function expression, a branch, a call's argument, another clause form's body. Open: an empty undirected clause form takes its bound or stays open (R-716); an inner comprehension in a directed clause form is built at its own join, which the outer instance can refuse (R-717); a clause form as a call's argument gets no declared type (R-705).
- **Consequence:** To control the instance under walk, bind the clause form to a typed local variable or make it a function's declared result; otherwise expect the join.
- **Evidence:** `tests/UnwrittenListMapComprehensionWalk`, `UnwrittenComprehension*Walk`, `ComprehensionTypedBindingWalk`, `UnwrittenSetBigOperatorsWalk`, `UnwrittenEmptyFloatSumWalk`, `IntMapComprehensionTypedWalk`, `UserBigOperatorResultTraitWalk`; `Library/FortressLibrary.fss`.
- **Could not resolve:**
  - "The same holds with no element and no declared type": wording. "The same" may mean the fallback instance or the per-operand `+`, which cannot apply with no element.
  - "walk runs it only because the big operator is so instantiated, not at `BottomType`": wording. Read as "the local function `body` runs only because the operator has a real instance rather than `Bottom`", but the point for a worker is not stated.

## F-270, the compiled checker opens a `comprises` size at a call

- **Established:** For a trait whose `comprises` clause lists a type at a `where`-clause size, as `trait NatParam comprises { N[\n\] } where [\ nat n \]`, the compiled checker gives each listed type's `nat` and `int` sizes a fresh name at each call. A `NatParam` passed where `N[\$n\]` is expected binds the inference variable `$n` to the fresh size, and the result type carries it. This is the array design's way 4a for a size known only at run time: the checker treats the size as fixed for that call. The code generator compiles such a trait, and a compiled call that opens the value runs (F-456). F-251 does the same for a type variable; walk's reading is F-29's.
- **Conditions:** An opened size is not known to differ from any size. P-85 leaves open, with no default, whether a factory for a run-time size returns the unsized `Array[\E,I\]`; way 4a is the one way built. Defects: as a function type's result, one size is opened for all the function's results, so a function whose results have two sizes is accepted (R-751); refused as a juxtaposition operand (R-1370); a function at such a trait beside a generic one at its listed type is refused as two declarations of one parameter type, which walk runs (R-682).
- **Consequence:** A worker can pass a run-time size through `NatParam` to sized generic code on the compiled path, but must not rely on the checker to tell two results' sizes apart, or use such a call as a juxtaposition operand.
- **Evidence:** `compiler_tests/NatOpenChecker`.
- **Could not resolve:**
  - "An opened size is not known to differ from any size": wording, read two ways. It may mean the checker accepts the size where any particular size is expected, or that it neither proves equality nor inequality, so some checks refuse it.
  - "the array design's way 4a" and "the array design's third question": wording. The array design and its numbered ways and questions are not identified in the entry or the skill.

## F-339, both paths fold numerals-only expressions exactly before the checker

- **Established:** An expression of numerals alone is folded exactly into one numeral, a quotient or a boolean before type checking, in walk's phase order and in the orders of `fortress compile`, `fortress typecheck`, a test's `typecheck` key and `fortress desugar`. Folded exactly: `+`, `-`, `DOT`, `TIMES`, juxtaposition, `/` by a nonzero numeral, `^` by an integer numeral, prefix `-`, `|x|`, `MIN`, `MAX`, comparisons; and over integers `DIV`, `REM`, `MOD`, `GCD`, `LCM`, `CHOOSE`, `MINMAX`. Left alone: wrapping, saturating and bitwise operators, shifts, division by zero, a possible `-0.0`, an integer base at a negative exponent (F-262), and powers and `CHOOSE` past size limits. So under walk `2147483647 + 1` is 2147483648 and `0.1 + 0.2` is `0.3`. Against the one library, `/` on two integers gives a `QQ`, and the compiled checker converts a folded quotient `n / d` at a declared `RR64` or `RR32` by that type's own `/` on the exactly converted numerals, so it rounds once.
- **Conditions:** Power: exponent at most 4096 in magnitude and exponent times base bits at most 65536. `CHOOSE`: `min(k, n - k)` at most 4096 and `n` at most 64 bits. `p.0 / d`: both exact doubles. The quotient conversion does not apply at a parameter, nor when an operand is wider than the type's precision (53 or 24 bits) (R-1374).
- **Consequence:** A test that means fixed-width arithmetic must write typed operands; numeral-only arithmetic never overflows or rounds.
- **Evidence:** `PhaseOrder.java` (`typecheckPhaseOrder`, `desugarPhaseOrder`); `IntegerLiteralFoldingVisitor`; `STypeChecker.foldedQuotientAt`; `tests/NumeralFoldWalk.fss`, `compiler_tests/LiteralFoldCompiled.test`, `NumeralFoldJUTest`, `one_library_tests/TypecheckFoldsNumerals`, `OneLibraryFoldedQuotientAtRR64`.
- **Could not resolve:**
  - "`p.0 / d`": wording. The notation (a radix-point numeral with integer value `p`?) is not explained, nor what "both are exact doubles" covers.
  - "it does not convert one at a parameter": wording. What a folded quotient becomes at an `RR64` parameter instead (a `QQ` refused, or converted with a second rounding) is not said.

## F-341, walk's numeral is its default and converts at typed places

- **Established:** Under walk a numeral is a value of its default type (`ZZ32`, `ZZ64` or `ZZ` by value; the nearest `RR64` for a radix point), one value per site, that also carries the numeral's four numbers. At a typed binding, an assignment, a field, a parameter, a declared return type and a coercion, it converts through the place type's coercion from `NaturalNumeral` or `RadixPointNumeral`, one result per site and type. A folded constant at a library number type converts from its exact value. It is refused when the place runs if out of range, rounding to infinity at `RR32`/`RR64`, at a type with no coercion from it, or outside the coercion's `where` clause. A numeral stored untyped, as `y = 0.1`, keeps only its default value, so a later typed place sees a plain `RR64`. At an untyped binding, a parameter or a varargs element, a radix numeral rounding to infinity at `RR64` is refused. A folded integer quotient converts from its exact value at a typed binding, assignment and declared return type only. A join of numerals alone (`if`, `case`, `typecase`, `label`, `try` branches) gives the taken numeral at the narrowest default of all the branches. Dispatch fits a numeral at its default unless its own coercion reaches a strictly more specific declaration (F-366); with no fit it uses only coercions from its own type; type parameters follow F-344. So `q: QQ = 0.1` is 1/10 and `h = 0.5` is `true` for `h: QQ = 1/2`. At load, walk refuses a numeral type written anywhere but a parameter's type (extended, listed in `comprises`, a static argument or bound, a return, variable, field or value-parameter type, a `typecase` arm).
- **Conditions:** Walk. Defects: where a join's result is typed, the taken numeral keeps its own default (R-1317); a folded quotient at a parameter does not convert (`XXXFoldedQuotientAtParameterWalk.fss`); a folded quotient joined with an integer numeral (`XXXNumeralJoinQuotientWalk.fss`).
- **Consequence:** Under walk, put a numeral directly at the typed place, not through an untyped variable, to get the exact conversion.
- **Evidence:** `Numerals.java`, `Numerals.atDefault`, `atJoin`, `Evaluator.numeralJoin` read in the code; the listed `tests/` files, among them `RadixNumeralInfinityRefusedWalk`, `NumeralJoinNarrowestWalk.fss`, `NumeralEqualsNumberWalk`, `NumeralTypeBoundWalk.fss`.
- **Could not resolve:**
  - "the numeral's four numbers" and "run with the four numbers bound as numbers that convert where they stand": concept I lack (as in F-342); the skill points to `revival-changes.md` for it.
  - "a parameter" is listed both among places that convert and among places where walk takes the default: wording, read two ways (a typed and an untyped parameter?).
  - "and a coercion" in the list of places: wording. A coercion as a place where a numeral stands is not explained.
  - "a folded quotient joins with an integer numeral at the taken numeral's default (`tests/XXXNumeralJoinQuotientWalk.fss`)": wording. With an `XXX` test it is unclear whether the sentence states walk's present behaviour (the defect) or the rule's answer.
  - The refusal of a radix numeral rounding to infinity at an untyped binding: the skill's `interpreter.md` says it gives `Infinity` with no error on both paths (R-980). Entry and skill disagree.

## F-373, the compiled path runs `label` and `exit`

- **Established:** On the compiled path, `CodeGen.forLabel` makes a new target for each evaluation of a label block and catches the exits naming it; `CodeGen.forExit` throws `LabelExit.of(value, target)`. A closure or task that exits captures the target like an immutable variable, so an exit works from a loop body and another task. A forked group waits for all its arms before the exit passes: at four threads every forked iteration of a parallel `for` runs to its end or its own exit, and the label's value is the first arm's exit in arm order; at one thread later iterations do not run. An exit out of an `atomic` block commits its transaction (F-401). The one library's `Indexed.indexOf` compiles unchanged. A label block whose value joins a numeral with a number compiles and runs, the numeral at the label's expected type (P-50). By the specification, the compiled path is right that an exit leaves the evaluation it was made in (walk leaves the innermost running one, R-1042), and that no `catch` takes an exit (walk lets a `catch` of `Exception` take one, R-1040); an exit after its block has completed should throw the libraries' catchable `LabelException`, which discards an enclosing `atomic` block's writes, but compiled it is an uncaught `LabelExit` that ends the program (R-1041).
- **Conditions:** A `finally` on the exit's way does not run (R-890); a label block as a call's later argument fails verification (R-322).
- **Consequence:** A worker can use `label`/`exit` in compiled programs, including from loops and tasks, but not rely on `finally` or on catching a late exit; bind a label block's value before passing it as a later argument.
- **Evidence:** `compiler_tests/LabelExitCompiled` (fails with 'Can't compile Label' without the two methods), `LabelNumeralValueCompiled`; `Specification/basic/expressions/label.tex:39-78`; `Library/FortressLibrary.fss:2007`; `runtimeSystem/LabelExit.java`.
- **Could not resolve:**
  - "settles three cases where a path departs": the skill's `compiler.md` says of the late exit that "the rules do not settle which is right (ledger R-1041)"; the entry says the specification settles it. Entry and skill disagree.
  - "A label block whose value joins a numeral with a number compiles and runs": the skill's `compiler.md` says a `label` block ending in a numeral, with an `exit ... with` giving a `ZZ32`, stops the code generator (R-340). Entry and skill disagree, unless the two shapes differ in a way neither states.
  - "in its own form (the test's `Holder.indexOf`)": wording. Read as "unmodified, copied into the test as `Holder.indexOf`".

## F-451, compiled vectors sized by a generic object's `nat` parameters run

- **Established:** On the compiled path against the one library, vectors sized by a generic object's `nat` static parameters, or arithmetic on them, run, and each size has its run-time value: in `Gpt[\16, 16, 4, 4, 27\]`, `4 nEmbd` is 64 as the length, as a static argument read back, and in class names like `Gpt⟦16,16,4,4,27⟧`. The same works with the sizes as static parameters of a generic function, of a generic trait with bodies that an object extends at numerals, or of witnesses passed as values; with a size-generic loader called at a computed static argument that checks the count it reads; and with a program's own views below `Matrix` over one flat vector, at a value or static-parameter offset, read by `get((i, j))`. A matrix's `a[i, j]` read runs.
- **Conditions:** Not measured: an unsized array moved into a sized vector by copy, `cast` or `typecase`. The library's `scale`, as Adam's `beta1 m`, runs at `Vector[\RR64,4\]` (observed at `deddc90f83`) but not at a vector sized by a generic object's parameters.
- **Consequence:** Sizing C4's arrays by a generic object's parameters is viable on the compiled path for these shapes; `scale` at such sizes and unsized-to-sized moves still need a run.
- **Evidence:** Runs at `690f0eaa69` with the verifier on, no test: `ShpVec`, `ShpFn`, `ShpTrait`, `ShpWitness`, `ShpDataSized`, `ShpViews` print PASS under `shp.sh` with `FORTRESS_LIBRARY=one`; `one_library_tests/OneLibraryRunMatrixRead`; `L14VecArith`.
- **Could not resolve:**
  - "witnesses passed as values": concept I lack (as in F-450).
  - "a vector that a whole-vector update made": wording. Which operation is a whole-vector update is not said.

## F-453, a compiled dispatch arm for a one-tuple-parameter member

- **Established:** `OverloadSet.generateCall` reads how many JVM parameters the dispatch method has from its descriptor. If one, an arm for a member whose single parameter is a tuple tests the argument against the whole tuple type, casts it, and passes its elements one JVM parameter each, as a compiled method takes a tuple parameter (F-378). If the dispatch method takes the elements (because a member at a tuple type is the principal), the arm tests each element at the dispatch method's argument locals (`pushTupleElements`). The arm calls the member at the elements' descriptor, which the one library's matrices declare. So an object's method overloaded at a pair beside another type, and the library's matrices and rank-3 arrays, load with the verifier on; R-1054's two-name workaround is not needed.
- **Conditions:** Members of one parameter whose tuple has two or more elements. A generic member's arm dies at the call, in either form (R-1353).
- **Consequence:** A worker need not give tuple-taking overloads separate names on the compiled path; avoid a generic member at a tuple parameter in an overload set.
- **Evidence:** `compiler_tests/OverloadedMethodTupleParameterCompiled`, `one_library_tests/OneLibraryRunMatrixSizes`, `OneLibraryRunRankThreeArray`, `OneLibraryRunMatrixRead`, `other_compiler_tests/toops`.
- **Could not resolve:**
  - "the principal": concept I lack (as in F-376); not defined.
  - "which the one library's matrices answer": wording. Read as "which the matrices' methods provide".

## F-456, a compiled call at an opened size instantiates its callee at run time

- **Established:** On the compiled path, under both libraries, where the checker opens a value's size at a call (F-270), the code generator loads the callee's template at run time through `RTHelpers.loadClosureClass`, as a generic dispatch arm does, with the opened size's descriptor read off the argument and every other static argument's descriptor pushed, a static parameter of the enclosing generic through `CONST.RTTI`. No class name at the call holds the opened size; a type naming it is written at its nearest supertype that names none. So `array[\E\](n)` at a run-time size, ranks 1 to 3, runs, and so do a growing list and ten compile-ladder programs that stopped at load, as `V01Vec` and `V20Heads`.
- **Conditions:** Shown by runs: a returned value at a type naming the opened size dies at a later dotted or functional call (R-1369); a tuple element type, as `array[\(ZZ32,String)\](m)`, dies (R-1371); refused as a juxtaposition operand (R-1370). Read in the code: an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, or at a varargs parameter keeps the old naming and dies at load. No cache holds the instance between calls; the cost is not measured.
- **Consequence:** A static argument of the enclosing generic has no RTTI class of its own name (`E$RTTIc` does not exist): push it with `CONST.RTTI⟦E⟧`, which only a template's instantiation rewrites.
- **Evidence:** `compiler_tests/NatOpenRun`, `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`; the ten ladder programs observed once at `ac5c0f3140`; `CodeGen.openedSizeCall`, `MethodInstantiater.RTTI_METHOD` read in the code.
- **Could not resolve:**
  - "`array[\E\](n)` at a size computed at run time": wording. How a run-time `n` becomes an opened value of a `comprises` trait at that call is not said.
  - "rung S's code": wording. Rung S is not identified.
  - "keeps the old naming": wording. The old naming is not described, only that it dies at load.

## F-181, the code generator compiles a declaration with a `where` clause in its header

- **Established:** A function, method, object or trait declaration with a `where` clause in its own header compiles; the code generator emits nothing for the clause, whose constraints are the checker's business. A trait of `NatParam`'s shape (`comprises` listing a type at a `where`-clause size) compiles, and a call that opens its value runs (F-456). A member whose body a generic type listed in such a clause gives compiles too, through the kind environment (F-384).
- **Conditions:** The code generator refuses every function or method with a contract (R-701); a trait's or object's contract never reaches that refusal because the disambiguator drops it (R-781). A function's or method's own clause that introduces a `where`-clause variable compiles, but the call dies (R-867). A `where` clause on an `extends` entry is F-255's (R-774).
- **Consequence:** A worker can put `where` clauses in headers of compiled code, but not contracts on functions or methods, and not a function-level `where` variable that a compiled call needs.
- **Evidence:** `compiler_tests/WhereBoundFunctionCompiled`, `WhereBoundMethodCompiled`, `WhereBoundObjectCompiled`, `WhereBoundTraitMethodCompiled`, `ComprisesWhereFunctionalMethodCompiled`, `XXXFunctionContractCodeGeneration`, the `NatOpenRun` pair, the `XXXWhereVariableCallCompiled` pair.
- **Could not resolve:**
  - "contract": language concept not in the skill; read from general knowledge of Fortress as `requires`/`ensures`/`invariant` clauses.
  - "Where a generic type that such a clause lists gives a member's body": wording. Read as "where the member's body is inherited from the listed generic type", but "gives" is vague.
  - "a function's or a method's own clause that introduces a `where`-clause variable": concept I lack beyond P-151's gloss (`where [\E\]` introduces a static variable).

## P-10, the APL side quest is closed

- **Decided:** The APL sub-language in `explorations/apl/` (a DSL grammar that expands APL text into Fortress code over Fortress's arrays, not an APL interpreter) is finished at what the APL microGPT program needs. Tacit functions, characters and nested arrays are not built.
- **Applies:** To work on the APL sub-language. Its program, `explorations/apl/mg/MicroGptApl.fss`, stays in the microGPT check under walk, within P-30's two-minute limit.
- **Requires:** A worker must not extend the sub-language toward the unbuilt APL parts, and must keep the APL program passing in the check.
- **Unfinished:** Nothing; the unbuilt parts are dropped, not deferred.
- **Could not resolve:**
  - "covers only what the APL microGPT program needs": wording. It may only describe the current scope, or also forbid any addition the program does not need; whether a fix the program needs later is allowed is implied, not said.

## P-27, machinery a program builds goes into the library

- **Decided:** Domain-independent machinery that a program has to build because the library lacks it belongs in the standard library, written the library's way. The plainest case is a form the library has for one number type, rank or sibling trait and lacks for another.
- **Applies:** Where, on reasonable judgment, the machinery is not an extension of the program's own domain. It governs how the library is extended; it does not choose between two of the team's designs (P-26).
- **Requires:** Move such a form into the library; first study how the library does the same kind of thing and follow that pattern, such as its `excludes` clauses.
- **Unfinished:** Not stated; which forms of the microGPT programs are to move is not listed.
- **Could not resolve:**
  - "on reasonable judgment": wording. Whose judgment (the worker's, a reviewer's, the curator's) is not said.
  - How this meets the model's vocabulary (P-87; the skill's "vocabulary", e.g. C4's `FlatArrays.fss`): read two ways, either the vocabulary is the second part and should move to the library, or it stays with the program as P-87 repairs it.

## P-30, the walk check of microGPT must take under two minutes

- **Decided:** After each batch, the microGPT check under walk (the three quick programs run at once, each about two forward-and-backward passes compared with reference values) must finish in under two minutes. The limit exists to catch a major performance regression; a slower check wastes the curator's time.
- **Applies:** To each batch's commit stage, which runs the check with `explorations/coordinator/tools/mg-run.sh`, outside the gate.
- **Requires:** A batch must not land a change that pushes the check past two minutes.
- **Unfinished:** Nothing stated.
- **Could not resolve:**
  - "must take less than two minutes": wording. What happens when it does not (block the landing, report to the curator, revert) is not said.
  - The machine is not named; the cloud container's timings differ between sessions, so where and how the two minutes are measured is open.

## P-45, overloaded declarations may differ in their static parameters

- **Decided:** Overloads may differ in their static parameters. The specification drops the sentence forbidding it (kept as superseded text) and states the overloading model of the 2011 types paper, with its three rules: No Duplicates, Meet and Return Type. The Return Type Rule is checked over every instance of a generic declaration that the argument types allow. One old rule survives: if one generic declaration is more specific than another, their static parameters must line up position by position. Walk chooses among overloads by declared parameter types, not by order of writing; at load it judges pairs of generic declarations by the checker's rules, and does not refuse a pair just because no parameter types exclude each other. Walk and the checker must accept the same pairs. The library repairs the overload sets that the checker refused with declarations of its own, and no line of the three microGPT programs changes.
- **Applies:** Both paths. The compiled checker tests the line-up rule only where both declarations have the same number of their own static parameters (F-75).
- **Requires:** Do not refuse overloads only for differing static parameters; keep walk and the checker in agreement; fix refused overload sets in the library, not in the model.
- **Unfinished:** Walk compares two functional methods of a generic trait or object on the call's instance, except a generic trait's two generic functional methods (F-26); both paths refuse the paper's own valid example (R-539); walk refuses nested-domain generic functional methods of a non-generic trait (R-779); walk drops a second identical generic dotted method (R-1268), checks a generic trait's pair only where an object is made (R-1269), refuses three declarations where a third covers the overlap (R-1270); walk compares coercion-only candidates at their instances (the c5-max probe's report, "8. Defects"); walk and checker disagree on three kinds of pair (R-786, R-787, R-788).
- **Could not resolve:**
  - "their static parameters must line up position by position": wording. Whether this means the same number, the same kinds, or the same bounds is not said; "as Java's rule for overriding a generic method" helps only by analogy.
  - "save a generic trait's two generic functional methods (F-26)": wording. Whether this exception is one more departure or the case where walk is right is unclear.
  - "The library repairs ... the overload sets that the checker refused": read two ways, as work done or as the required way to do it.

## P-151, only the `where`-clause forms the team wrote down are built

- **Decided:** Three `where`-clause forms are built: conditional extension (a trait or object that extends a type under a `where` condition is that type only where the condition holds, and its members are checked with it holding), a condition on a function's or method's own static parameters (which bounds them), and `AnyList`'s `comprises List[\E\] where [\E\]`, made live, which clears the type error of `AnyList`'s `||`; `addLeft` and `addRight` move into `List`. `SUM`'s fusion with `MAX` and `MIN` stays: a method's `where` condition clears four of its six type errors, and the team's commented-out generic `distribute` was measured for the other two. Why: a feature with little support in the team's work bends the language beyond what the curator can review; one is built only where the team left enough design intent, or where it is on the critical path to running fast compiled.
- **Applies:** To `where` clauses on both paths. The code generator's half is F-181; `AnyList`'s opening is F-251.
- **Requires:** Do not build other `where`-clause forms unless the team's design intent supports them or fast compiled running needs them.
- **Unfinished:** R-773 (members scoped to the condition: a member checked under it stays callable where the condition fails); R-774 (walk's half of conditional extension); the two remaining type errors of the `SUM`/`MAX` fusion.
- **Could not resolve:**
  - "for the other two, the team's commented-out generic `distribute` is the fix measured (F-242 ...: as the team wrote it, it only moves them)": wording. Whether `distribute` is adopted, rejected, or awaits a change is not said, so what a worker does with those two errors is open.
  - "R-773: the members scoped to the condition ... R-774: walk's half ...": wording. The trailing fragments have no verb; read as unfinished work, but they could also be rows the decision closes.
  - "`SUM`'s fusion ... stays": wording. "Stays" may mean the fast path is kept in the library, or that its `where` form is among those built.

## P-170, `System`'s `args` is built in Fortress

- **Decided:** `System`'s `args` is made in Fortress by the library's immutable-array factory over two scalar helpers (the argument count and the i-th argument); `getProgramArgsPrim` and `getProgramArgs` are deleted. The helpers live in a class other than `systemOps`, since the compiled checker over the one library stops any component binding a `systemOps` helper (F-321), and they read one static that walk's driver and the compiled `MainWrapper` both fill (F-337). `System`'s api still declares only `args`, at the team's type `ImmutableArray[\String,ZZ32\]`. Why: `System` evaluates `args` as it loads and microGPT imports `System`, so a binding left on glue would make a compiled `System`, and microGPT, raise at load.
- **Applies:** Both paths; the api is unchanged.
- **Requires:** Do not bind `args` or its helpers through `systemOps` or glue; keep the api's type.
- **Unfinished:** On the compiled path `args` needs the arrays' compiled store (P-169).
- **Could not resolve:**
  - Whether the decision is already built or still to build: wording. "Is built" reads either as a present fact or as the rule.
  - "glue": concept partly in the skill (a glue class bound over `String` in `interpreter.md`), but what "a binding left on glue" means here is not explained.

## P-76, an integer numeral has the type `NaturalNumeral`

- **Decided:** An integer numeral has the Working Draft's type `NaturalNumeral` (P-174). Each of the eight number types converts from it: exactly into the five integer types and `QQ`, with one rounding into `RR64` and `RR32`. With no type fixed it is a `ZZ32`, or a `ZZ64` or `ZZ` when it does not fit (P-173). `NaturalNumeral` replaces `IntLiteral`, the name the compiler's prelude and the interpreter's library used, and `IntLiteral`'s own arithmetic goes, since numerals-only expressions fold before the checker. Walk converts an integer numeral from its exact value at each place that fixes a type, and elsewhere evaluates it at its default (F-341).
- **Applies:** Both paths; walk's behaviour holds until walk runs the checker (P-12).
- **Requires:** Use `NaturalNumeral`, not `IntLiteral`; give no arithmetic to the numeral type.
- **Unfinished:** Not stated.
- **Could not resolve:**
  - "Walk, before it runs the checker (P-12)": wording, read two ways: "until the project makes walk run the checker" or "in its phase order, before its checker phase".

## P-173, a numeral converts where it stands

- **Decided:** A numeral converts where it stands. At a place whose declared type has a coercion from the numeral type (the eight number types, and a program's own type that declares one, P-174), it converts into that type at compile time from its exact value, exactly or with one rounding, and is refused statically if out of range. Where nothing fixes a type (`Any`, `Object`, `Number`, an unbounded type parameter, no declared type) it takes the machine default: `ZZ32`, or `ZZ64`/`ZZ` if it does not fit, `RR64` with a radix point. So `x = 3` is a `ZZ32`; `bigN = 3000000000` is a `ZZ64`. An array literal at an array-typed place stands at its element type (`g: RR64[3] = [0 1 3]`). The default applies to a numeral (a literal after the fold), never to an expression of a numeral type. A `nat` parameter used as a value is a `ZZ32` where it is a size (P-40). Several numerals fixing a type parameter alone take the narrowest default holding all of them, `RR64` if any has a radix point. A numerals-only expression folds exactly into a constant that defaults as an integer, a `QQ` for a quotient, or an `RR64` with a radix point (`x = 7/2` is a `QQ`; `-2147483648` is a `ZZ32`). The parameter types of the declaration a call runs fix a type: a numeral argument goes to the most specific declaration that takes it, by its own conversion if needed, with its default last (`u = 0` is `true` for `u: NN32 = 0`). Walk converts at the same places from the exact value. Why: it completes the Working Draft's design, where numerals have their own types and the library decides by coercions how they meet other types. It bends P-26 in two places (the Draft's numeral type names and parameters; the places that fix no type, where the compiler's prelude kept the numeral's own type), by the curator's right to finish the specification. Exact defaults `ZZ` and `QQ` were declined, since microGPT's untyped hyperparameters would become rationals and untyped indices would need `asZZ32`.
- **Applies:** Both paths.
- **Requires:** Implement and test numerals by this rule on both paths; write the Appendix I entry for the Draft's text it contradicts (`literals.tex:132-141`, `trait-parameters.tex:84-86`).
- **Unfinished:** Walk's departure at a numeral beside an `Any` value (R-1016); a departure of both paths (R-1017); `bigN`'s binding (R-946), if that row is open; the Appendix I text, if not yet written.
- **Could not resolve:**
  - "where it is one of a numeral type's four numbers, converts where it stands, a `ZZ` where nothing fixes a type": concept I lack (the four numbers, P-174).
  - "a float numeral whose conversions into `QQ` and `RR64` tie reads `RR64`": wording. What a tie between two sibling types means here is not said.
  - "`gg(5, w)`, with `gg` declared at `(ZZ32, T)` and at `(Any, Any)`": wording. `w`'s type and `T`'s binding are not given, so the example cannot be checked.
  - "(R-946)" after `bigN`: wording, read two ways: the row records a defect still open, or the decision that closed it.
  - "the 2012 restart gives `NN` and `QQ`, `literals.tick:25`": wording. The 2012 restart and the `.tick` file are not identified.
  - "P-174 names the binary chapter's, which it leaves out" and "What it keeps and changes in form: the judgement's section 3, but for the numeral types' form, which P-174 holds": wording. Both sentences are elliptical; I cannot tell what is kept, what is changed, or which text "it" leaves out.
  - "Requires" above includes the Appendix I entry by inference from "for Appendix I"; the entry does not say whether that text is owed or written.

## P-87, the model's text is the notation; the vocabulary is repaired around it

- **Decided:** The model is microGPT's three programs, and its text is fixed notation. The vocabulary is the array operations they are written in (`FlatArrays.fss` for C4, `FlatArrays2.fss` for the APL-style program, `explorations/run-c5/fable/lib/` for C5). No operator in the model is replaced by a function call to pass an overload check, as `planeSum(mask, x)` once replaced `mask + x`; the vocabulary changes instead. Any repair that changes a model line goes to the curator as a diff before it is built. Decision D, which gives C4's arrays sized types in its vocabulary's signatures and in the model lines that these force, is such a diff; it returns after the switch-over with the other array decisions (P-85).
- **Applies:** To every change that touches the model or its vocabulary.
- **Requires:** Repair the vocabulary, not the model's notation; show any model-line change as a diff first; apply nothing of decision D before microGPT compiles, after the switch-over.
- **Unfinished:** Decision D (`explorations/reviews/decision-d-diff.md`; the patch in git, in the parent of `84aef6a4f`), deferred until microGPT compiles.
- **Could not resolve:**
  - "`FlatArrays2.fss` for the APL-style one": wording, read two ways. The skill names the APL program `explorations/apl/mg/MicroGptApl.fss`, which P-10 says is APL text expanded by a DSL grammar, and gives no vocabulary for it; whether "the APL-style one" is that program and `FlatArrays2.fss` its vocabulary is not said.
