# Cold read of `record-landing/clean.txt`

File read: `/home/user/fortress-landing-38c/explorations/compile-ladder/climb-batch-38c/record-landing/clean.txt` (26 entries: 21 facts, 5 positions).
Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and the skill's `references/compiler.md`, `interpreter.md`, `records.md`, `tests-writing.md`, `gate.md`, `library.md` (looked up only). Nothing else was read: no other record entry that an entry cites (F-, P-, R- numbers) was opened, so each cited number is opaque unless the entry says what it holds.

---

## F-235 (fact): the compiled checker's three memos

**Established:** The compiled checker caches three kinds of answer: the reduction of a "formula" (once per analyzer), the answer to an exclusion question that is asked again with fresh inference variables, and the lookup of a type by its name (once per trait table). Each cache's key holds every input that its answer reads. Each cache has a switch, on by default. With the caches, the count stage went from 437 s to 97 s, with equal tables and equal whole outputs, and an audit that recomputed every reused answer found 0 differences.

**Conditions:** The exclusion memo's key renames the inference variables apart and starts from an empty cycle history; its answers are shared through the trait table only where they read no context. An answer that read the context is "marked"; an answer that "opened a size" is not cached at all. Switches: `fortress.analyzer.reduce.cache`, `fortress.analyzer.exclusion.cache`, `fortress.analyzer.typecons.cache`. The timing was taken "in one session" (machine not named).

**Consequence:** A worker who adds a memo to the checker must key it on every input its answer reads, and (by "the same rule") presumably give it a default-on switch. A worker who suspects a memo can turn it off by its switch. The three JUnit tests must keep passing.

**Evidence:** The 437 s / 97 s timing; the audit with 0 differences; `ReductionMemoJUTest`, `ExclusionMemoJUTest`, `TraitTableMemoJUTest`; `compile-ladder/rung-solver-speed/REPORT.md` sections 1, 4, 6, 7.

**Could not resolve:**
- "reduces a formula": what a formula is here (a constraint of the inference solver?). Implementation concept not in the skill.
- "from an empty cycle history": either the memo stores only answers computed with no cycle history, or a stored answer is recomputed from an empty history. Unclear wording.
- "An answer that read the context is marked": what the mark does (kept per analyzer only? not shared?), and what "the context" is. Unclear wording.
- "one that opened a size is not kept": "opened a size" is not explained. Concept I lack, not in the skill.
- "A new memo of the checker follows the same rule": which rule, the key rule alone, or also the switch and the audit. Reads two ways.
- The switches: no word on how to set them (Java `-D` properties?) or to what value.
- "in one session": a session of what, on which machine.

## F-253 (fact): walk infers a generic method's static arguments

**Established:** Under walk, a call of a generic method that writes no static arguments infers the method's own static arguments from the run-time types of its arguments, for a dotted call as for a generic function, whether the method is alone under its name or overloaded. A generic method declared in a trait now reads its bounds, and the types its arguments convert to, in the trait's method environment, as an object's method does, so it takes the same instance: a `ZZ32` and a `ZZ64` argument give `Box[\ZZ64\]` with the `ZZ32` converted, and a bounded type parameter that nothing fixes takes its bound. An object chooses a generic functional method that it inherits from a trait, beside its own plain one, where only the inherited one applies. Where inference with conversion finds no instance, walk falls back to unification, and there an argument outside a bound is a type error.

**Conditions:** Walk only. Among overloads, the choice follows F-26 (not stated here). The fallback's refusal is F-447's.

**Consequence:** A program under walk may call a generic method without static arguments and get the converted instance; the team's generic `distribute` over `K` now runs nested reductions under walk (F-242).

**Evidence:** Gated by `tests/MethodStaticArgInference.fss`, `MethodStaticArgOverloadedReceiver.fss`, `MethodStaticArgDeclaredDomain.fss`, `NestedReductionFusion.fss`, `TraitGenericMethodInference.fss`, `InheritedGenericFunctionalMethodBesidePlain.fss`; the two rung reports and a `SKEPTIC.md` section.

**Could not resolve:**
- "the trait's method environment, where its instances bind and evaluate their types": whose instances, the method's or the trait's. Unclear wording.
- "method environment" here against F-447's "the trait's member environment, which has no parent ... so it does not read the bound": either two different environments (inference reads one, the unification fallback the other) or a contradiction. The entries do not say which.
- "a `ZZ32` and a `ZZ64` give `Box[\ZZ64\]`": the example omits the method's declaration (presumably two parameters of type `T`, result `Box[\T\]`). Unclear wording.
- "the team's generic `distribute` over `K`", "nested reductions": which library declaration and what `K` is. Library concept not in the skill.
- F-26: how walk chooses among overloads is not given here.

## F-255 (fact): conditional extension in the compiled checker

**Established:** The compiled checker reads an `extends` entry with a `where` clause that binds no variable and holds only trait constraints as a conditional parent: the type is a subtype of that parent exactly where the constraints hold. The entry itself, an object's value parameters and every member are checked with the constraints assumed; the static parameters, the own `where` clause, `excludes`, `comprises` and the other `extends` entries are checked without them; `throws` clauses and contracts are dropped before the check (R-781). A clause that binds a variable or holds a non-trait constraint is read as an unconditional parent. The override check (`STypesUtil.providedAndOverridden`) reads the condition. `TypeAnalyzer.ancestors` adds a conditional parent only where its constraints hold at the instance, so instantiation exclusion, the overloading checker's `above` and the solver see it there; inherited `excludes` clauses come through those ancestors. The acyclicity checks, the self-parameter check and the `comprises` extender checks read the entry as unconditional. The overloading check of each provider checks a name's declarations in several readings, one per set of conditional constraints under which a declarer is reached, closed under union.

**Conditions:** Limits: a member checked under the condition stays callable where the condition fails (R-773); walk and the compiled run time apply the extension at every instance (R-774); the code generator's analyzer reads the parent at every instance. Example in the library: `List` extends `LexicographicOrder[\List[\E\],E\]` only where `E extends StandardTotalOrder[\E\]`, while `ZeroIndexed[\E\]` and `List`'s element-wise `opr =` hold for every list.

**Consequence:** A worker can write a conditional `extends` and get it checked statically, but must not rely on the condition at run time (walk and compiled apply it always) nor on the checker refusing a call of a conditionally checked member where the condition fails.

**Evidence:** The compiler tests listed (`CondExtendChecker`, the `XXXCondExtend*` set, `ConditionalParent*`, `OverloadConditionalExtension*`, `CondExtendInheritedMember`) and `tests/XXXConditionalExtensionTypeTestWalk`; three rung reports and a `SKEPTIC.md`.

**Could not resolve:**
- "provider", "readings", "declarer": not defined; I read a provider as a type whose members (own or inherited) include the name, and a declarer as the type that declares one. Unclear wording.
- "a reading is skipped only where a reading whose constraints it holds provides the same declarations": which way "it holds" runs (the skipped reading's constraints include the other's, or the reverse). Reads two ways.
- "closed under union": union of the constraint sets, I assume. Unclear wording.
- "the self-parameter check": which check this is. Not in the skill.
- "instantiation exclusion": I read it as the rule that no type extends two instances of one generic trait (SKILL.md), but the entry does not say.
- The many `XXX` tests: which defect each records is not said (only the row numbers above).

## F-265 (fact): no library static parameter is bounded by `Object`

**Established:** No static parameter in the interpreter's library (`Library/`, `ProjectFortress/LibraryBuiltin/`) is written `extends Object`. So no library call meets walk's refusal of a tuple, `()` or an arrow at an `Object` bound. Result-only type parameters are unbounded (P-48). Six functions of `FortressLibrary` write `extends Any` explicitly: `cast`, `instanceOf`, `identity`, `shared`, `localize`, `copy`; the api declares the first five so and has `copy` only inside a comment. The specification's examples and the compiler tests, by contrast, write `extends Object`.

**Conditions:** Holds for the bracketed static-parameter form that the grep matches; a bound written in a `where` clause would not be matched by the grep (my inference; the entry does not say).

**Consequence:** Implied, not stated: a library edit that adds an `Object` bound would expose library calls to walk's refusal of tuples, `()` and arrows. A worker copying a form from the specification's examples or compiler tests should not carry `extends Object` into the library.

**Evidence:** Read in the tree with the given `git grep`, which prints nothing; `compile-ladder/rung-result-bounds/REPORT.md` section 10.

**Could not resolve:**
- The point of the sentence on the specification's examples and compiler tests: a warning, a conflict, or context. Unclear wording: the entry states no rule for the worker.
- "holds `copy` in a comment": whether the api thus does not declare `copy` at all. Reads two ways.

## F-268 (fact): the code generator emits `Any`, tuple, arrow and array static arguments in an `extends` clause

**Established:** In an `extends` clause, the code generator now emits a static argument that is `Any` (as a `GETSTATIC` of the `ONLY` field of `Any`'s RTTI class), a tuple type, an arrow type, an array type, and tuples and arrows nested in each other. `Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run; a method call and a `typecase` at such an instance run.

**Conditions:** A generic dispatch that reads the instance's RTTI at a tuple or arrow static argument dies, as `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)` (R-1300). `Bottom`, `Self`, or a dimensioned or united type there is refused (read in the code, not run). An array type written as its trait (`Array1[\RR64,0,3\]`, `Vector[\RR64,3\]`) or abbreviated (`RR64[3]`) compiles and runs with `FORTRESS_LIBRARY=one`; against the compiler's prelude the checker crashes, 'Not in the trait table: CompilerLibrary.Array1' (R-1087). Arrays were run only for an object that extends such a trait, never a trait.

**Consequence:** A compiled program may extend a generic trait at `Any`, a tuple, an arrow or (with the one library) an array type, but must not rely on a generic dispatch over such an instance's tuple or arrow static argument.

**Evidence:** `compiler_tests/ExtendsGenericAtAnyCompiled.test`, `ExtendsGenericAtTupleOfAny.test`, `ExtendsGenericAtNestedTuple.test`, `XXXTupleStaticArgDispatchCompiled`, `one_library_tests/AbbreviatedArrayExtendsOneLibrary`; code read in `CodeGen` and `InstantiatingClassloader.java`; four rung reports.

**Could not resolve:**
- The abbreviated array type contradicts the skill: `references/compiler.md` says that with `RR64[3]` in an `extends` entry "the checker refuses the declaration on either library ... 'Type O excludes Holder but it extends Holder.' (ledger R-1260). Write the type in full". The entry says it compiles and runs under the one library. One of the two is stale; a worker cannot tell which.
- "dies": how (the skill names `IllegalMonitorStateException`; the entry names nothing). Minor.
- "the check of the entry reading it as the trait it stands for": I read it as the checker's check of the `extends` entry expanding `RR64[3]` to its array trait. Unclear wording.

## F-342 (fact): the compiled checker converts an unfixed numeral into its default

**Established:** The compiled checker gives a numeral its own numeral type (`NaturalNumeral`, `RadixPointNumeral`, declared under both libraries). Where nothing fixes a type (an untyped binding; `Any`, `Object`, `Number`; an unbounded type parameter; a receiver; a result with no declared return type), the numeral becomes a `ZZ32`, or a `ZZ64` or `ZZ` if its value needs it, or an `RR64` with a radix point. So `(2.5).asRR64` is `RR64`'s getter and `(1/256).asRR64` is `QQ`'s, since a folded integer quotient is a `QQ`. A type parameter fixed by numerals alone, and the branches of an `if` or `try` ending in numerals alone, take the narrowest default that holds them all; the conversion into a default ranks as no coercion. A numeral outside a bounded number type's range at a place that fixes that type, or rounding to infinity there, is a static error (also as a tuple element and in the result position of `if`, `case`, `do`, `try`). A program type with no coercion from the numeral's type refuses a numeral. The numeral types may be written only as a parameter's type, never as a type that is extended.

**Conditions:** Departures: walk binds the taken branch's numeral at its own default, not the narrowest common one (R-1296); a radix-point numeral that rounds to infinity at `RR64` where nothing fixes a type is infinity with no error (R-980); a `typecase` selector keeps its numeral type (R-963). Array literals are F-?1's; ties at a numeral are F-366's. A numeral coercion's "four numbers" are a `ZZ` where nothing fixes a type, and convert at a bounded number type (F-407).

**Consequence:** A worker can rely on default typing in compiled programs; it builds P-173's checker and parts of P-174, except P-174's four numbers at a call and across components.

**Evidence:** Source `KindEnv.scala` `getType`, `CoercionOracle.buildCoercion`; `tests/expTest.fss` passing compiled against the one library; compiler tests `LiteralDefaultCompiled`, `LiteralDefaultResultCompiled`, the `XXXLiteral*`/`XXXNumeral*` set, `NumeralStaticDesignCompiled`; `compile-ladder/rung-numeral-checker/REPORT.md`.

**Could not resolve:**
- R-980 "a defect: P-173's conversion into the default refuses it, as at a typed place": P-173 as written in this file (entry 25) refuses an out-of-range numeral only "at a typed place", and the skill says twice that "the rules do not say whether it is an error, so assert no value for it in a test" (`interpreter.md`; also `compiler.md`). So whether the infinity is a defect is stated one way here and the other way in the skill.
- "Each of a numeral coercion's four numbers": what the four numbers are. `library.md` shows `NaturalNumeral[\n, r, v\]` (three) and `RadixPointNumeral[\n, m, r, v\]` (four). Concept I lack; the skill sends it to `revival-changes.md`, which I may not read.
- "P-174's four numbers except at a call and across components (F-407)": what holds at a call and across components instead. Unclear wording.
- "the conversion into the default ranks as no coercion": ranks where, in F-408's order of coerced and uncoerced declarations? Reads two ways.
- "`either(true)` a `ZZ64`": `either`'s declaration is not given. Unclear wording.
- "F-?1": a placeholder number, not a citable entry.

## F-363 (fact): math items after a primary apply to the whole primary

**Established:** On both paths, math items that follow a primary apply in turn to the whole primary before them. `p.wq^T`, `B.n^2`, `B.f()^T` and `B.data[5]^2` apply the operator to the whole dotted primary. A subscript is one item with all its indices: `x[5]^2` is `(x[5])^2`, `m[3,7]^2` is `(m[3,7])^2`, `g[1][2]` is `(g[1])[2]`, and `x[5]k` is `(x[5]) k`. `(f(x))^T`, `(f(x))!` and `(a^b)!` run on both paths. A postfix after an exponentiation applies to the power: `n^2!`, and `a[1]^2!` under walk as compiled.

**Conditions:** `f(x)^T` and `f(x)^2` remain static errors on both paths, with the quoted messages. `B.data^T.v` (a selector after a superscript) is a syntax error on both paths (R-1114). After a dotted method call, a subscript, a parenthesised item or a tight identifier parses, but only a subscript (`Maker.f()[5]^2`) is compiled by a test.

**Consequence:** A model line may write `p.wq^T x` and `(onehot(ks, 5))^T dx`; a program for both paths may write `x[5]^2`, `g[1][2]`, `x[5]k` without parentheses. After a plain call, a superscript still needs parentheses.

**Evidence:** Code: `parser/Expression.rats`, `scala_src/typechecker/impls/Operators.scala`, `interpreter/evaluator/Evaluator.java`. Tests: the listed `tests/Superscript*`, `SubscriptThenSuperscriptWalk.fss`, `PostfixAfter*`, and their `compiler_tests/` twins; three rung reports.

**Could not resolve:**
- "math items", "primary": grammar terms not defined in the skill (`tests-writing.md` describes superscripts only). Language concept I lack, partly inferred from the examples.
- "a superscript after a dotted access or a call in parentheses": "a call in parentheses" means `(f(x))`, not a call with its argument list in parentheses; the title alone reads two ways, the examples settle it.
- "tightly juxtaposed", "tight identifier": tight juxtaposition (no whitespace) is not defined in the skill. Concept I lack.
- "`B.f()[5]^2` compiles and runs under walk": "compiles" (compiled path) and "runs under walk", or both under walk? Reads two ways.
- "For a single item the parser builds the node kind that the parenthesised spelling built": what a "single item" is. Unclear wording.
- "The checker checks the one application that the reassociation leaves": "reassociation" and "the one application" are not explained. Unclear wording.

## F-369 (fact): a top-level tuple binding

**Established:** A top-level tuple binding, as `(a, b) = e`, runs `e` once on both paths, and each name is a variable of its element's type. Compiled, `e` runs at the first read of any of the names (compiled top-level variables are lazy; walk initializes at load). The checker types the rebuilt tuple from its checked elements; where only some names declare a type and `e` is not a tuple expression of as many elements, it checks `e` again against the tuple of the names' types; it treats a local tuple binding the same way. The code generator keeps `e`'s value in a hidden class `<Component>$tuple$<first name>` and gives each name its own class. A wildcard binds nothing; a binding of wildcards alone emits nothing and its right side never runs. Under walk, a tuple binding at top level or as a field of an object or object expression runs `e` once: a tuple expression of matching length binds element by element, anything else goes through a temporary at the names' types. A numeral converts to its name's declared type. Under walk, an array literal inside a tuple bound at a tuple type is built at its element's array type.

**Conditions:** Open defect: compiled lazy initialization (R-1011). Worker's choices: wildcards alone emit nothing; walk's mismatch message names the temporary (`*tuple_<span>`), not the name. The `RR64[2]` array case was observed only in a skeptic's runs.

**Consequence:** A model line of this form compiles as written; a name bound so has a single binding's type; a program for both paths may bind a call's tuple to names directly. A worker should not rely on the right side running at load on the compiled path.

**Evidence:** Code: `Decls.scala`, `CodeGen.forTupleVarDeclPrePass`, `DesugarerVisitor.java` `forVarDecl`, `Coercions.java` `coerceTuple`. Tests: the listed `compiler_tests/TopLevelTupleBinding*`, `LocalTupleBinding*`, `TupleBindingIfBranchesCompiled.test`, and `tests/*TupleBinding*Walk.fss`, `TypedTupleArrayLiteralWalk.fss`; three reports.

**Could not resolve:**
- "the skeptic": a role the skill does not define (a reviewing agent, I assume). Unclear wording.
- "a worker's choice": whether a later worker may change it without the curator. Not stated.
- "A typed tuple binding over an `if` with tuple branches compiles": whether it also runs. Not stated.
- Whether the compiled path handles a tuple binding as an object's field (walk does). Not stated, so I cannot tell if it is a limit.

## F-390 (fact): the code generator passes varargs as one `ImmutableArray`

**Established:** The code generator passes the arguments of a varargs parameter as one `ImmutableArray[\T, ZZ32\]` of the library in use, as one JVM parameter after the plain ones. The array is made at the call, or in a dispatch method's branch, and filled in order with `init`, as walk does. A single argument of tuple type passes its elements. A call reaches the declaration by the specification's expansion rule. Against the compiler's prelude (no `ImmutableArray`) the declaration is refused, 'Can't compile VarArgs yet'.

**Conditions:** Under the one library (F-381), the code generator still stops on a varargs method, or a generic varargs function, beside another declaration of its name with as many parameters (R-1086, R-1228). A spread argument `f(1, ys...)` is dropped silently on both paths (R-1085). With the one library, `println` and `assert` compile; the element index made by `FZZ32.make` agrees with `init`; with the JVM verifier on, a program calling a varargs declaration runs and prints a number by `println(Any)`.

**Consequence:** Under the one library a compiled program may call the library's varargs declarations; a worker should give a varargs declaration its own name and pass elements, not a spread.

**Evidence:** `NamingCzar.varargsParamType`, `CodeGen.evalVarargsArgs`, `emitVarargsArray`, `OverloadSet.VarargsExpansion`; the six `one_library_tests/OneLibraryVarargs*.test`, `OneLibraryRunVarargs.test`; `compiler_tests/XXXVarargsCodeGeneration.test`, `XXXVarargsMethodCodeGeneration.test`; two reports and a review section.

**Could not resolve:**
- "prints a number by `println`, which names the api's `println(Any)`": contradicts the skill, `references/compiler.md`: "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError' ... (ledger R-1098). Write no such `println` in a one-library run test." One of the two is stale.
- "the selection of the one library (F-381)": I read "selection" as `FORTRESS_LIBRARY=one`; the skill never uses the word. Unclear wording.
- "or in a dispatch method's branch where another declaration of the name takes as many arguments": as many as what (the call's arguments?), and when the dispatch branch rather than the call makes the array. Unclear wording.
- "a single argument of tuple type passes its elements": whether a tuple passed alone to a varargs parameter is spread into the array. Reads two ways.
- "the specification's expansion rule": not given. Language concept I lack.
- "each class holding a method once (F-409)": what this means for a worker. Unclear wording.
- "with the JVM's verifier on": implies some runs have it off; the consequence is not stated.

## F-408 (fact): how the compiled checker decides a call

**Established:** The compiled checker decides a call by the declared signatures of its candidate declarations, coerced or not, and refuses with 'Ambiguous call' a call that no rule decides, for a unit's own declarations as for imported ones. A declaration met twice counts once. Order: (1) a candidate above all others decides; (2) else a tie of three kinds (P-60's tie under a closed trait; a tie among duplicates; a tie among arrows with no declaration) keeps its first candidate by source place as the call's head, or dispatches over components (F-444); (3) else a tie that an override decides; (4) else 'Ambiguous call'. P-60's tie is typed by the intersection of the return types when no tied or more specific declaration has static parameters and no two tied parameter types exclude; at excluding types it is 'Ambiguous call'. A coerced declaration ranks below an uncoerced one; a tie among coerced ones is 'Ambiguous coercion' except in three cases. Among a value's coercions into one type, the most specific is named, or the first by place of a covered tie, else 'Ambiguous coercion in coercion to K'. A tie among a unit's own declarations reports the overloading check's refusal in place of 'Ambiguous call' when that check refuses the set. Candidates are ordered by file, line, column, so choices are stable from run to run.

**Conditions:** Limits: the override rule does not check the specification's "strictly narrower" condition (no accepted program differs); a numeral at a generic trait's `self` (R-579); beside another type error, a tie among own declarations is reported as ambiguous instead of the set's refusal (R-1286); a tie typed by an empty intersection makes a later library call 'Ambiguous call', stopping the checker before the overloading check (R-1292). Across components, the place order decides the body only where dispatch keeps the checker's set.

**Consequence:** A worker can predict which declaration a compiled call names and expect a static error where none is most specific; P-45, P-60's tie and P-181 are built.

**Evidence:** `compiler/StaticChecker.java` holding the error; the listed compiler tests (`GenericTiesDeclaredCompiled` ... `CoercionTieCovered`), `CrossComponentCoveredTie`/`Swapped`; five reports and reviews.

**Could not resolve:**
- "the candidate that the declared signatures put above every other on its declared arrow": what "on its declared arrow" adds. Unclear wording.
- "a tie among arrows without a declaration": a call of function values whose arrow types tie? Unclear wording.
- "under a closed trait": I read "closed" as having a `comprises` clause; the skill does not use the word. Concept I lack.
- "the declaration that another of the tie overrides gives way (the modifier `override`, a declaring type below, `self` at one position)": whether the parenthesis lists three ways to recognize an override or three conditions together. Reads two ways.
- "outside three narrow cases": the cases are only in the report; the entry does not stand alone on this point.
- "Of a value's coercions into one type, ... the first by place of a tie that the type's other coercions cover": what "cover" means for coercions. Unclear wording.
- "a numeral at a generic trait's `self` (R-579)": the limit names no behaviour. Unclear wording.
- F-225, F-42: cited for content that the entry does not restate.

## F-433 (fact): a call that writes static arguments reaches only generic declarations that take them

**Established:** A call that writes static arguments, as `f[\ZZ32\](n)`, has as candidates only the declarations of its name whose static parameters accept those arguments in number and kind; a plain declaration is no candidate. The compiled checker types top-level and dotted calls so, and walk runs them so: beside `f(x: ZZ32): String` and `f[\T\](x: T)`, `f[\ZZ32\](n)` is the generic instance. The specification's overloading chapter assumes the written arguments are substituted into the declarations they instantiate, so a declaration without static parameters has nothing to receive them.

**Conditions:** Departures: the compiled run time runs the plain declaration at both a top-level and a dotted call, though the checker typed the generic instance (R-1257); walk runs the plain functional method at a call of a functional method that writes static arguments (R-1290). Run only with one plain and one generic declaration at a type argument; not with a `nat` argument, several generic declarations beside a plain one, or under `FORTRESS_LIBRARY=one`.

**Consequence:** A worker must not expect a compiled program to run the generic instance where a plain declaration of the name exists, nor walk to do so for functional methods; a program for both paths should avoid writing static arguments at a name that also has a plain declaration.

**Evidence:** `Functionals.scala` filter, `OverloadedFunction.java`, `DottedMethodApplication.genericOverloadsAt`, `tests/DottedStaticArgsPlainBesideGenericWalk.fss`; `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled`, `XXXDottedStaticArgsPlainBesideGenericCompiled`; runs at `0920e46a3b` (quoted outputs); `Specification/basic/overloading.tex:149-151`; a process-engineering note.

**Could not resolve:** Nothing blocking. The consequence for a program for both paths is my inference; the entry does not state it.

## F-443 (fact): one-library compiled programs that die or are refused where walk runs them

**Established:** Against the one library, a compiled program can die at run time, or be refused by the checker, where walk runs it. Dies: a `Vector`'s `+` and `-` (R-643, cause not traced); a failing `assert` with a message, 'AbstractMethodError' (R-1140); `CovariantCollection`'s `APPCOV`, 'ClassCastException' (R-1278); `tests/StrictEquivalenceRuleWalk.fss`, 'ClassCastException' (R-1279); `((0,0)#).every(-1,-1)`, 'AbstractMethodError' (R-1280). Refused: a numerals' array literal at a declared element type other than its default, as `RR64[3] = [0 1 3]` (R-1151); a `List`'s or `PureList`'s open-range subscript `l[#]` (R-1273, R-1159) and a `List`'s range subscript `l[1#2]` (R-1283); importing `QuickCheck` (R-1233); a numeral at a parameter of a trait type that its default extends, as `AnyIntegral`, beside a declaration a coercion reaches, 'Ambiguous coercion' (R-1277). A built-in type carried by a hand-written Java class (other than an object over a payload class) has two names at run time, so an inferred static argument can make a second instance (R-995, shown by no program).

**Conditions:** Each row was observed at its reproducer, except R-1283 (no reproducer) and R-995 (no program). A rehearsal before `FORTRESS_LIBRARY=one` existed found the switch-over's walls one at a time, each hidden behind the previous.

**Consequence:** A worker writing a one-library compiled test must avoid these constructs, or record them as `XXX` tests; a worker should expect more walls behind any wall that is fixed.

**Evidence:** Runs at each reproducer; the rung reports and `SKEPTIC.md` table; `compile-ladder/plan-31/probes/switch-rehearsal.md`.

**Could not resolve:**
- "which the skeptic filed at R-643 by the shape of its failure": "the skeptic" is a role the skill does not define. Unclear wording.
- "other than an object over a payload class": which built-in types this excludes; payload classes are in `compiler.md`, but "an object over" one is not. Unclear wording.
- "a rank-2 left range": a range with only a lower bound, in two dimensions, I infer from `(0,0)#`. Language concept not in the skill.
- "`CovariantCollection`'s `APPCOV`": what it is. Library item I do not know; the name suffices to avoid it.
- The rehearsal sentence is history ("Before `main` had ..."), and records.md says FACTS describe the present; the consequence it carries is not stated. Unclear wording.
- "F-?1": placeholder number.

## F-444 (fact): a compiled call dispatches over declarations below the chosen one across components

**Established:** On the compiled path, the checker hands the code generator, besides a call's applicable candidates, every other visible declaration of the name whose domain lies below the chosen one's, when that set holds declarations of more than one owner (the calling unit or an api). The caller's overload method dispatches over them: each arm names its member's method (for an imported member, the exporting component's dispatch method), and for a parameter count that one member alone has, a generated method at that member's signature forwards to it. A set with one owner keeps the direct call. A call or arm that names an api declaration dropped by the api's cover names the uncovered declaration above it instead (`ExportChecker.uncoveredAbove`) and casts the result back.

**Conditions:** Limits: not for a functional or dotted method; a generic declaration whose static parameters the call does not fix; a varargs or tuple-parameter declaration at the cover; a function reference as a value (R-448); a call that writes static arguments (R-1257). A call whose chosen declaration takes static arguments, or where a varargs declaration applies, or with a type assumption among its arguments, keeps the checker's set. Another component's more specific functional method, or declaration of another parameter count, or more specific declaration beside a chosen generic or varargs one, is not reached (R-1306, R-1307, R-1308, R-1310).

**Consequence:** A compiled call can now run a more specific declaration from another component; an api's covered declaration has no method of its own, so nothing should call it directly.

**Evidence:** `STypesUtil.reachedOverloadings`, `OverloadSet.AmongApis.invokeParticularMethod`, `CodeGen.forwardToMember`; the listed `compiler_tests/CrossComponent*`, `Cover*`, `CallerOverloadArm*` and `one_library_tests/` tests; the rung's report and `SKEPTIC.md`.

**Could not resolve:**
- "each arm naming its member's plain method, the exporting component's dispatch method": whether the second phrase is an apposition (the plain method is that dispatch method) or a second, alternative target. Reads two ways.
- "the api's cover drops", "uncovered declaration above it": understood only from F-282, which comes later in the file; within this entry alone, "cover" is not explained.
- "keeps the checker's set": I read it as "dispatches only over the checker's candidates, not other components' declarations". Unclear wording.

## F-282 (fact): the compiled export check's matching rules

**Established:** The compiled export check matches each api member with a component member of the same name and header, or with a wider function declaration that covers it. A field matches by name, modifiers other than `var`, and type; an object's value parameters by names in order, modifiers other than `var`, and types; a function's parameter names do not count. A non-`hidden` api field is also met by a getter of its name and type, and a `settable` or `var` one by that getter plus a setter; a `hidden` field only by a field. `bool` static arguments match by value (both literals) or by name (both parameters); `opr` ones by operator; `dim` and `unit` never match (R-26). A top-level variable matches by type, mutability and other modifiers. Top-level operators are read under their declared names (F-287). An api member written `abstract` must be declared in the component at its header, with or without a body; an abstract getter may be met by a visible field. A declaration covers another of its name where its parameter type is strictly wider and its return type lies below the covered one's (`ExportChecker.coveredBy`); the code generator reads the same cover. This builds P-182's cover.

**Conditions:** Where either declaration has static parameters, the return clause is not read, so a generic `f[\T\](x: T): Object` can cover `f(x: ZZ32): ZZ32` (read in `ExportChecker.returnBelow`, no run shows it). A component value parameter written `var` is accepted as a worker's choice (R-844).

**Consequence:** A worker writing a component for an api must match these headers; may meet an api field by a getter (and setter); may cover narrower api functions with one wider declaration.

**Evidence:** The listed `compiler_tests/Export*` and `XXXExport*` tests, and the distance stage's per-site list; seven rung reports.

**Could not resolve:**
- "Taking a value parameter written `var` in the component is a worker's choice (R-844, which holds it)": whether "taking" means the check accepts it as a match, and whether R-844 is a defect or an open question. Reads two ways.
- "it compares the component's abstract members against the api's": compares what, with what result. Unclear wording.
- "the distance stage's per-site list": the distance stage is in `compiler.md`; a "per-site list" is not. Unclear wording.
- "It reads every top-level operator under its declared name (F-287)": what the alternative name was. Unclear wording.

## F-445 (fact): the compiled checker refuses a non-value type below a value trait

**Established:** On the compiled path, under both libraries, `TypeHierarchyChecker.checkDeclComprises` refuses a declared trait or object without the modifier `value` whose `extends` entry names a trait declared `value`, with walk's message '<name>: non-value subtype of value type <entry>'. Walk refuses the same at load.

**Conditions:** Direct `extends` entries only, as walk reads them. An object expression is not checked here, though walk refuses one when it is evaluated (R-1312). A type parameter is not a declared type. The code generator still marks a value object by its own modifier only. No type of either library or of the compiled test folders is below a value trait without `value`.

**Consequence:** Every declared object below a value trait is declared `value`, in a compiled program too; a worker writing such an object must write `value`.

**Evidence:** `compiler_tests/XXXNonValueBelowValueTraitChecker.test` with `NonValueBelowValueTraitChecker.fss`; walk's `tests/NonValueBelowValueTypeWalk.fss`; the gate's step 7 runs it and `tests/NonValueOfValue.fss` compiled; `Specification/basic/traits.tex`, "Value Traits"; the rung report.

**Could not resolve:**
- "a type parameter is no declared type": whether this means a type parameter bounded by a value trait is not checked, or something else. Unclear wording.
- "So every object below a value trait is declared `value`": overstated beside the limit for object expressions (R-1312). Minor.
- The gating test is named `XXX...` though the entry reads as a working refusal; I assume it is a compile test whose expected failure is the refusal. Unclear wording.

## F-446 (fact): under walk, a generic function's own `where` clause bounds its instances

**Established:** Under walk, a generic function's own `where` clause `T extends S` is checked at every instance with non-symbolic static arguments, inferred or written (`FGenericFunction.Factory.make`, `checkWhere`); an instance that breaks it is refused, 'X must subtype S'. A declaration refused so is not applicable in its overload set, so two generic overloads differing only in their clauses, over excluding traits, load, and each runs where its clause holds. A generic functional method's own clause is checked too; its call is refused 'Failed to find any matching overload'.

**Conditions:** Not checked: a `where` clause that introduces variables; a dotted generic method's own clause (R-1313); a dotted method's condition on its object's parameter (R-777). The compiled checker refuses a call that breaks the clause, but also refuses two overloads that differ only in their clauses over excluding traits, 'There are multiple declarations of f' (R-871).

**Consequence:** A walk program may overload a generic function on its `where` clause; a program for both paths may not, until R-871 is fixed.

**Evidence:** `tests/WhereBoundFunctionCallWalk.fss`, `tests/GenericWhereOverloadsSameParamNameWalk.fss`; the rung report and its `SKEPTIC.md`.

**Could not resolve:**
- "and the clause keys the function's symbolic instance": what "keys" means (the clause is part of the key under which walk stores its stand-in instance?). Unclear wording; "symbolic instance" is in `interpreter.md` only as the stand-in for a trait or object, not a function.
- "a dotted method's condition on its object's parameter": what condition this is. Unclear wording.
- R-871 is described here as the checker wrongly refusing two overloads; F-27 describes R-871 as the checker wrongly accepting `f[\T\](x: T) where { T extends A }` beside `f(x: B)`. One row, two behaviours in opposite directions. Perhaps one cause (the checker ignores a generic's own `where` clause in the overloading check), but neither entry says so.

## F-27 (fact): walk's load check reads two kinds of overload pair again

**Established:** When walk's parameter-by-parameter load check refuses an overload pair, it re-examines two kinds and accepts those that pass: a generic declaration beside a plain one, judged on their declared domains; and two plain top-level functions (not methods) whose overlap other declarations cover through `comprises` clauses. For the cover, the overlap is cut position by position into parts by the `comprises` clauses, and each combination of parts must lie in the domain of one plain declaration below both; several declarations may share the cover; an unsettled search refuses. A generic beside a plain one passes where one declared domain lies strictly inside the other and the inner return type lies below the outer one; otherwise it needs the same cover or excluding whole domains (F-258). The generic's own `where` clause bounds its declared domain, so `f[\T\](x: T): ZZ32 where { T extends A }` beside `f(x: B): ZZ32`, for unrelated `A` and `B`, is refused, 'fails the Meet Rule'. Equal declared domains are refused (F-274).

**Conditions:** Walk only. The compiled checker accepts the `where` pair (R-871). Walk refuses the valid three-declaration example of the POPL 2019 paper (R-539). The `where` clause case was observed only in a skeptic's runs.

**Consequence:** Under walk, P-46 and P-60 are built: a conversion does not change which declaration runs when one fits, and several declarations below both may cover a meet. A worker should expect walk and the compiled checker to disagree on the `where` pair.

**Evidence:** `tests/ComprisesMeetWalk.fss`, `ComprisesMeetViaExclusion.fss`, `ComprisesCoverReturn.fss`, `GenericBesidePlainReturnParam.fss`, `XXXGenericBesidePlainReturnRule.fss`; `rung-walk-dispatch/REPORT.md` sections 5.3, 5.4; the `SKEPTIC.md`.

**Could not resolve:**
- "as P-151 and P-45 make right": I read "make right" as "make that refusal correct". Unclear wording.
- R-871: see F-446 above; the two entries give the row opposite behaviours.
- "the skeptic": undefined role.
- "Two generic declarations are read on their declared domains too (F-252 ...)": whether this sentence belongs to this subject or is a pointer only. Minor.

## F-274 (fact): walk's No Duplicates Rule on declared domains

**Established:** Under walk, two declarations whose declared domains (each over all its own instances) are equal are refused by the No Duplicates Rule, "fails because their parameter lists have the same types", where one has its own static parameters and the other has its own or none, whether or not the parameter-by-parameter check orders them. For example the parameter check orders `h[\T extends Number\](x: T, y: T)` before `h(x: Number, y: Number)` (a type parameter strictly below its bound), but walk refuses the pair. A parameter bounded by `Any` counts: `g[\T\](a: T)` beside `g(a: Any)` is refused, by walk and the compiled checker (F-296).

**Conditions:** A declaration with a `where` clause `T extends A` beside the same declaration without one (as `f[\U\](x: U)`) is also refused as a duplicate, though its domain lies strictly inside (R-1314).

**Consequence:** A worker must not overload a generic declaration beside a plain or generic one with the same declared domain; and, until R-1314 is fixed, not a `where`-bounded copy beside an unbounded one.

**Evidence:** `tests/GenericBesideGenericSameDomain`, `GenericBesidePlainSameDomain`, `NoDuplicatesRuleWalk`, `NoDuplicatesRuleSizeWalk`; two rung reports and a `SKEPTIC.md`.

**Could not resolve:**
- "(refused)" after the test list: whether it applies to the last two tests or to all four. Reads two ways.
- F-257: cited for the message; not needed.

## F-447 (fact): under walk, an argument outside a written bound is a type error

**Established:** Under walk, a call of a generic top-level function or an object's generic method whose argument type shares no subtype with a type parameter's upper bound is refused, 'Unification error: Cannot unify X with B, the bound of T' (`BoundingIntervals.joinPut`). This includes a tuple, `()` or an arrow at an `Object` bound. For a trait's generic method, the unification reads the trait's member environment, which has no parent, so it does not read the bound, and the message is different ('Cannot unify ZZ32 ... with Shape ... abm=K=(ZZ32,Any)'). A call of an overload set skips such a declaration.

**Conditions:** A bound that names another static parameter is checked only after unification. The trait method, `Index` bound, `()` and arrow cases were observed in probes only.

**Consequence:** A walk program must not pass a value whose type excludes the bound; in an overload set, the declaration is skipped rather than refusing the call.

**Evidence:** `tests/GenericMethodBoundObjectRefusedWalk.fss`, `tests/GenericBoundObjectTupleRefusedWalk.fss`; probes; two rung reports.

**Could not resolve:**
- The title says "an argument outside a generic's written bound", but the body refuses only a type that "shares no subtype with" the bound; F-141 says an argument not below the bound that shares a subtype with it gives the join. So "outside" reads two ways (not below, or excluding).
- "the trait's member environment, which has no parent ... so it does not read the bound": against F-253, where a trait's generic method "reads its bounds ... in the trait's method environment". Whether "member environment" and "method environment" are two things is not said; and if the bound is not read, why the message names `Shape` (the bound, I assume). Unclear wording.
- "abm=K=(ZZ32,Any)": what this part of the message shows. Minor.

## F-141 (fact): under walk, an unfixed type parameter takes its declared bound

**Established:** Under walk, a type parameter that nothing at the call fixes takes its declared bound (P-48). A lone type parameter with no narrowest candidate (F-137) takes its bound where every argument is below the bound, and the arguments' join where some argument is not below the bound but shares a subtype with it; where an argument's type shares no subtype with the bound, the call is refused (F-447). A parameter mentioned only in function domains an odd number of arrows deep, never inside a static argument (as `T` in `g: T -> ZZ32`), is bounded only from above; with nothing below, it takes the meet of its declared bound and the arguments' bounds. A parameter whose bound mentions itself stays open (F-143). Workers' defaults (D3, D5): a parameter that only another fixed parameter's bound mentions takes that parameter's instance (`ap[\T, A extends T\](a: A)` gives `T` the type of `a`); a lone parameter whose bound mentions another static parameter takes the arguments' narrowest common supertype, never its bound.

**Conditions:** A clause form without static arguments follows F-228. Open defects with expected failures: R-591, R-612, R-616, R-587 (cases that give `BottomType` or cannot meet), and R-589 (a generic passed over at dispatch with several minimal common supertypes), whose repair is the curator's to decide.

**Consequence:** A walk program may leave such parameters unfixed and get the bound; a worker must not repair R-589 without the curator.

**Evidence:** `tests/Infer*Walk.fss`; the walk-instance rung's report and `decision-record.md`; the walk-meet report; the refusal observed in a probe.

**Could not resolve:**
- "a lone type parameter": lone in what sense (the only static parameter, or one not tied to others). Unclear wording.
- "with no narrowest candidate (F-137)": what the candidates are. Concept not in the skill.
- "the arguments' join where some argument is not below the bound": the instance is then a type that may not lie below the declared bound, which contradicts the title ("takes its declared bound") and seems to break the bound. Reads two ways: is this a parameter that "nothing fixes", or one the arguments do fix?
- "rung", "the walk-instance rung's decision record": "rung" is not defined in the skill (a unit of the work, I assume). Unclear wording.
- "D3; deliberate, R-592": whether R-592 records a defect or the choice. Unclear wording.

## F-?1 (fact): one-library checker types a numerals' array literal at its narrowest default

**Established:** Against the one library, the compiled checker types an array literal whose elements are all numerals, with no static argument written, at the narrowest default that holds its numerals (`Misc.scala`, `numeralsAtDefault`).

**Conditions:** A literal with a typed value among its elements, as `[k 2 3]`, is refused where bound at a declared `ZZ32` array type, which walk binds (R-1295). `[-1 2 3]` compiles, since the fold makes `-1` one numeral; only `fortress typecheck`, which skips the fold, refuses it (R-1330). A declared element type other than the default, as `g: RR64[3] = [0 1 3]` or `q: QQ[2] = [0.5 1.5]`, is refused, where walk binds it and P-173 requires acceptance: the checker's departure (R-1151). The code generator has no case for an array literal, so these literals are typechecked only (R-1245).

**Consequence:** A worker may typecheck, but not compile and run, an array literal of numerals; must not expect `RR64[3] = [0 1 3]` to pass the checker; should not trust `fortress typecheck`'s verdict on a negated numeral.

**Evidence:** Read in the code; observed in tests (`one_library_tests/OneLibraryNumeralArrayLiteral`, `XXXNumeralArrayLiteralWiderElement`, `XXXNumeralArrayLiteralMixedElement`) and the numerals audit's runs; a rung report and an audit section.

**Could not resolve:**
- The number "F-?1" is a placeholder; the entry cannot be cited, and F-342 and F-443 cite it by that placeholder.
- "no static argument is written": how a static argument is written on an array literal. Language concept I lack.
- "`[k 2 3]`": `k`'s type is not given, so why a `ZZ32` element would be refused at a `ZZ32` array type is unclear. Unclear wording.

## P-48 (position): an unfixed type parameter takes its bound, never `Bottom`

**Decided:** When a call's arguments do not fix a type parameter, its instance is the intersection of its upper bounds (`Any` if none), never `Bottom`, never the union of the arguments' types, never the value's type alone. "Not fixed" covers three cases: the parameter occurs only in the result type; two arguments meet at it with no narrowest type both convert into (`ZZ32` and `ZZ64` have one, `ZZ64`, by P-74); or dispatch picks a generic declaration at run time and must choose an instance. When checking, the instance is narrowed by what the call's expected type (P-49) requires of the declared return type; at run time, by the static type the checker gave the call. The rule sets the instance, not which declaration runs (P-46). Ground: the instance rule of the POPL 2019 multiple-dispatch paper (F-271).

**Applies:** Every generic call, both paths. It changes nothing in microGPT. The library keeps the team's unbounded declarations of `fail`, `builtinPrimitive` and `List`'s empty comprehension. Under walk, which has no static types, dispatch takes the value's type.

**Requires:** A worker must not produce `Bottom`, a union, or the value's type alone for an unfixed parameter; must not add a bound to those three library declarations on this account.

**Unfinished:** R-538, a compiled dispatcher that carries the call's static type so that a generic reached only at run time gets this instance; R-587, R-591, R-612, where walk still gives `Bottom`.

**Could not resolve:**
- "Under walk, which has no static types, dispatch takes the value's type": against "never the value's type alone" a few words earlier. Whether walk's behaviour is an accepted exception or a departure still to fix is not said (it is not in the unfinished list). Reads two ways.
- "The library keeps the team's declarations": kept unchanged, or kept unbounded as this rule permits. I read the latter. Minor.

## P-91 (position): an object with no `asString` prints its bare type name

**Decided:** On both paths, an object with no `asString` of its own prints its Fortress type name as walk spells it: `Box`, or `Box[\ZZ32\]` for an instance of a generic object, with no marker and no hash code. A debug marker, such as the Java class name, belongs in `asDebugString` if one is still wanted.

**Applies:** Printing through the default conversion; walk's `asDebugString` prints `a Box: Box`.

**Requires:** A worker must not add a class name or hash to the printed form on either path.

**Unfinished:** R-363, an `asDebugString` that prints as walk's, where the compiled one prints `Box`; R-321, printing through the prelude's `Object` an object that declares or inherits a zero-argument `toString` overflows the stack.

**Could not resolve:**
- Whether the compiled `asDebugString` matching walk's (`a Box: Box`) is decided, or optional ("if one is still wanted"). R-363 suggests it is to be built; the decision text leaves it open. Reads two ways.

## P-166 (position): `ZZ` and `QQ` values are value objects

**Decided:** `ZZ` values and `QQ`'s `Ratio` objects are value objects, as the library declares them (`value object ZZ`, `value object Ratio`). So two `ZZ` values built apart are `SEQV` when their integers are equal (`SEQV` compares their bits), and two equal rationals built apart are `SEQV` the same way. The specification's sentence in `Specification/basic/objects.tex` that "Reference objects include arbitrary-precision numbers" is revised to list them among value objects, in the revision form (P-96), with one Appendix I entry. Ground: the library's `value` is the deliberate word, and the curator's rule brings the specification's example in line with the code.

**Applies:** `ZZ` and `QQ` on both paths; the specification's list.

**Requires:** A worker must keep `ZZ` and `Ratio` declared `value`, and expect `SEQV` by value for them.

**Unfinished:** Not stated.

**Could not resolve:**
- "is revised": whether the specification has been revised already, or the revision is still to write. Reads two ways; the unfinished part depends on it.
- "`SEQV` converting each into its bits": the bits of what (a two's-complement encoding? the `BigInteger`'s bytes?). Minor; unclear wording.

## P-173 (position): a numeral converts where it stands

**Decided:** Where a numeral's place fixes a type (its declared type has a coercion from the numeral type, as the eight number types and a program's own type may), it converts into that type at compile time from its exact value, exactly or rounding once, and a numeral outside the type's range is refused statically. Where nothing fixes a type (`Any`, `Object`, `Number`, an unbounded type parameter, no declared type), it becomes the machine default: `ZZ32`, or `ZZ64` or `ZZ` when its value needs it, `RR64` with a radix point. So `x = 3` is a `ZZ32`, `bigN = 3000000000` a `ZZ64`. An array literal at a declared array type converts each numeral into the element type. The default applies to a numeral or a folded literal, never to an expression of a numeral type. A type parameter fixed only by several numerals takes the narrowest default holding them all. Expressions of numerals alone fold exactly first: `7/2` is a `QQ`, `1/2 = 0.5` is `true`, `-2147483648` is a `ZZ32`. The parameter types of the declaration a call runs fix a type; a numeral argument goes to the most specific declaration that takes it, by its own conversion if need be, the default last (`gg(5, w)` runs the `ZZ32` declaration; `u = 0` is `true` for `u: NN32 = 0`). Walk converts at the same places. Ground: completes the Working Draft's typed numerals; bends P-26 at the numeral types' form and at the unfixed places; the curator declined exact defaults (`ZZ`/`QQ`) because microGPT's untyped hyperparameters would become rationals.

**Applies:** Both paths, every numeral; a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40), and converts where it is one of a numeral type's four numbers (P-174).

**Requires:** A worker must implement and test these conversions; must not make a numeral's default exact; must write the Draft's contradicted text into Appendix I.

**Unfinished:** The checker refuses the array literals `g: RR64[3] = [0 1 3]` and `q: QQ[2] = [0.5 1.5]` (R-1151); walk departs at R-1016, both paths at R-1017; R-946 (its role is unclear, see below). The Appendix I entries, if not yet written.

**Could not resolve:**
- "one of a numeral type's four numbers": not defined here; the skill shows three static parameters for `NaturalNumeral`, four for `RadixPointNumeral`. Language concept I lack.
- "walk converts from the exact value at the same places, place by place, before it runs the checker (P-12)": walk does not run the checker today (SKILL.md: after the switch-over). So whether walk already converts, or will once it runs the checker, reads two ways.
- "a float numeral whose conversions into `QQ` and `RR64` tie reads `RR64`": tie where (a call with both overloads? a type parameter?). Unclear wording.
- "`bigN = 3000000000` is a `ZZ64` at its binding (R-946)": whether R-946 is a departure or a note. Unclear wording.
- "It bends P-26": what P-26 says is not given. Not self-standing.
- "What it keeps and changes in form: the judgement's section 3, but for the numeral types' form, which P-174 holds": I cannot tell what is kept. Unclear wording.
- Whether a radix-point numeral that rounds to infinity at its default is refused: this entry speaks of range only "at a typed place"; F-342 says P-173 refuses it at the default too (R-980); the skill says the rules do not say. Reads two ways.

## P-182 (position): the one library's prints at `String` and `Any`; the 2012 cover

**Decided:** The one library's api declares `print`, `println` and `errorPrintln` only where its component does, at `String` and `Any`; the six declarations at `Number` and `Boolean`, a leftover nothing calls, are struck. A compiled print of a number, a boolean or a program's own number type then runs through `println(Any)`; walk is unchanged. The export check keeps the team's 2012 cover (Steele, 2012-02-22; agreeing with Luchangco's note beside the specification's export rule): a component's wider declaration satisfies an api's narrower ones. A compiled call naming an api declaration that the component meets only by a wider one names the api's wider declaration, whose header the component holds as its dispatch method over its own declarations (F-444); no forwarder method is built. The specification's text states the note's rule. The way was the coordinator's proposal, to which the curator answered "OK".

**Applies:** The one library's api; the compiled export check and compiled calls through an api.

**Requires:** A worker must not restore typed prints in the api, nor build a forwarder method, nor make the export check exact.

**Unfinished:** Not stated; possibly the specification's text, if "states" means "is to state".

**Could not resolve:**
- "Struck, a compiled print of a number ... runs through `println(Any)`": against the skill, `references/compiler.md`: "Against the one library, a compiled `println` of a number or a boolean fails with 'NoSuchMethodError' ... (ledger R-1098)". F-390 agrees with this entry. The skill or the entry is stale.
- "the specification's text states the note's rule": already written or decided to be written. Reads two ways.
- "an exact check would override it": I read "an exact check" as one that matches each api declaration with an equal component declaration, and "override" as "replace the cover". Unclear wording.

---

## Across entries

- R-871 is described in opposite directions: F-27 (the checker accepts a pair that the Meet Rule refuses) and F-446 (the checker refuses a valid pair, 'There are multiple declarations of f').
- F-253's "the trait's method environment" (reads the bounds) against F-447's "the trait's member environment, which has no parent ... does not read the bound".
- F-?1 is a placeholder number, cited by F-342 and F-443.
- Three entries contradict the skill's `references/compiler.md`: F-268 (abbreviated array type in `extends`, R-1260 there), F-390 and P-182 (`println` of a number under the one library, R-1098 there), and F-342 with P-173 (infinity at the default, R-980: the skill says the rules do not say).
- "the skeptic", "rung", "a worker's choice", "the selection of the one library", "a numeral type's four numbers", "math items", "tight" juxtaposition, "provider" and "readings" are used without definition in the skill's core or its allowed references.

## Verdict per entry

- F-235: blocked by "formula", "opened a size", the context mark and the empty cycle history; the rule for a new memo reads two ways.
- F-253: mostly clear; "method environment" conflicts with F-447's "member environment"; `distribute` over `K` unknown.
- F-255: mostly clear; the provider readings' skip rule reads two ways; "provider", "self-parameter check" undefined.
- F-265: clear; its consequence for a worker is not stated.
- F-268: clear, but contradicts the skill on `RR64[3]` in an `extends` entry (R-1260).
- F-342: blocked by "four numbers" and by R-980's claim about P-173, which the skill and P-173's text do not support.
- F-363: mostly clear by its examples; "math items", "tight", "reassociation", "single item" undefined.
- F-369: clear; "the skeptic" undefined; compiled field bindings not covered.
- F-390: mostly clear; contradicts the skill on `println` of a number (R-1098); the dispatch-branch and tuple-argument sentences read two ways.
- F-408: blocked in parts: "on its declared arrow", "arrows without a declaration", the override parenthesis and the three coercion cases are not resolvable from the entry.
- F-433: clear.
- F-443: clear as a list; "skeptic", "payload class" clause and the historical rehearsal sentence unclear.
- F-444: mostly clear; the arm's target reads two ways; "cover" needs F-282.
- F-282: mostly clear; the `var` value parameter (R-844) and "per-site list" unclear.
- F-445: clear; "a type parameter is no declared type" unclear.
- F-446: mostly clear; "keys the function's symbolic instance" unclear; R-871 conflicts with F-27.
- F-27: clear; R-871 conflicts with F-446.
- F-274: clear.
- F-447: blocked: title's "outside" against the body's "shares no subtype", and the trait case's environment against F-253.
- F-141: blocked: "lone", "narrowest candidate", and the join outside the bound against the title.
- F-?1: clear in content; placeholder number; `[k 2 3]`'s `k` untyped.
- P-48: clear; walk's "value's type" against "never the value's type alone".
- P-91: clear; whether compiled `asDebugString` must match walk's reads two ways.
- P-166: clear; whether the specification is already revised reads two ways.
- P-173: mostly clear; "four numbers", walk "before it runs the checker", the QQ/RR64 tie, R-946, P-26 and the closing "keeps and changes" sentence unclear.
- P-182: clear; contradicts the skill on `println` of a number (R-1098); whether the specification text is written reads two ways.
