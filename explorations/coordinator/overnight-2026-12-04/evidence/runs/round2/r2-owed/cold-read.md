# Cold read: r2-owed, seven facts

Read with `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` and these parts of its `references/`, for terms only: `compiler.md` (sections "Natives", the count and distance stages, the `typecase` traps), `interpreter.md` ("Natives", walk's departures), `library.md`, `exploring.md`, `tests-writing.md` (`XXX` tests). Nothing else.

All seven entries are facts.

---

## F-92: the one library's order on pairs, triples and comparison values

**Established:** The one library declares `<` and `CMP` on pairs and triples, requiring each element type to be a `StandardPartialOrder`. Tuples compare lexicographically: the first pair of elements that is not equal decides. `CMP` gives the same answer as `<`. If the deciding pair is unordered, `<` gives `false` and `CMP` gives `Unordered`. Separately, `LEXICO` on comparison values follows the specification's table when `Unordered` is the right operand: `LessThan LEXICO Unordered` is `LessThan`, `GreaterThan LEXICO Unordered` is `GreaterThan`, and `EqualTo LEXICO Unordered` is `Unordered`. Walk refuses a comparison when any element's type is not a partial order, as `()`, even when an earlier element already decides, as in `(1,()) < (2,())`. It also refuses a comparison where the two operands hold numbers of different run-time types at the same position. The cause is that walk instantiates the element type at their join (R-1211). Operands whose declared types fix their element types convert their numerals and compare, as `p: (ZZ32,RR64) = (1,2)`.

**Conditions:** Pairs and triples only. The refusals are stated for walk. The bound on each element is a worker's choice: it is the default (way 1b) of a judgement the curator has not decided, so it can change.

**Consequence:** Under walk, do not compare tuples that hold `()` or any other element type that is not a partial order. Do not compare tuples whose elements mix run-time number types at one position. Give such operands a declared tuple type. Expect `false` or `Unordered` when the deciding elements are unordered.

**Evidence:** Tests `tests/TupleOrder*`, `tests/TupleOrderMixedRefused.fss` and `tests/LexicoUnorderedWalk.fss`. Specification `advanced-lib/comparison.tex`, "Top-level Total Comparison Values". Source `Library/FortressLibrary.fss`: the comparison values' `LEXICO` and `CMP`. Reports: rung-tuple-orders sections 1 and 6, and rung-library-numbers-comparisons.

**Could not resolve:**
- Title, "declares the order on pairs and triples, and on the comparison values, by `<`, `CMP` and `LEXICO`": it does not say which operators go with which values. The body has `<` and `CMP` on tuples and `LEXICO` on comparison values. The source line also names a `CMP` on the comparison values, which the body never describes. `LEXICO` combines two comparisons; it is not an order. Unclear wording.
- "The order operators on pairs and triples": I cannot tell whether this means only `<` and `CMP`, or also `<=`, `>`, `>=`, `MIN`, `MAX`. The behaviour of those others on unordered elements is not given. Unclear wording.
- `StandardPartialOrder`: which library types extend it (numbers? `String`? `Boolean`?) is not in the skill. The entry implies only that numbers do and `()` does not. This is a library concept I lack.
- "Walk refuses at the call": I cannot tell what form the refusal takes: a failed dispatch that ends the run, a catchable exception, or something else, and with what message. Unclear wording.
- "It refuses numbers of two run-time types at one position (R-1211, walk takes their join ...)": I cannot tell whether this refusal is intended or a recorded defect waiting for repair. A ledger row suggests a defect, but the entry does not say. Unclear wording.
- "`p: (ZZ32,RR64) = (1,2)`, convert and compare": the example shows one operand and does not say what it is compared with. Does a declared `(ZZ32,RR64)` compared with a declared `(ZZ32,ZZ32)` convert, or is it refused as two run-time types at one position? Unclear wording.
- `LEXICO` with `Unordered` on the left, or on both sides, is not given. Unclear wording, a limit the entry leaves out.
- Compiled path: the title says "the one library", but every test and every refusal is walk's. The entry does not say whether the compiled checker refuses these comparisons statically. Unclear scope.
- "a worker's choice at the default of the tuple-comparisons judgement, way 1b": this is record vocabulary, not defined in the skill. I read "judgement" as a document that sets out ways for the curator, with a default in force until the curator decides. Process wording; understood by inference only.

---

## F-93: the one library's `Generator` size, `increasing`, and `Indexed`'s pairs

**Established:** In the one library, the `Generator` trait has a default `|self|` that gives the size by counting the elements. A type that declares its own `|self|` keeps it. `increasing` works through `RelationalPredicateCondition`, which reads neither a size nor an index. `Indexed`'s default index-value pairs use the value's own indices. This makes two answers differ from the team's library:
- `increasing((0#4).reverse)` is now `false`; it was `true`.
- A value indexed from 5 has default pairs indexed from 5; they were indexed from 0.

**Conditions:** Generators that do not declare their own `|self|`. The design is a worker's choice at the default of the generator-size judgement, ways 1, 3 and 6, which the curator has not decided, so it can change. Tests are walk's (`tests/`). The compiled path is not mentioned.

**Consequence:** Code that relied on the team's answers above now gets different ones. A type that wants a cheap size should declare its own `|self|`. Index-value pairs carry real indices, not positions from 0.

**Evidence:** Tests `tests/GeneratorSize.fss`, `tests/RelationalPredicateTargets.fss` and `tests/IndexValuePairsDefault.fss`. Judgement `reviews/generator-size-judgement.md`. Report `compile-ladder/rung-generator-size/REPORT.md`, sections 1 and 6.

**Could not resolve:**
- "a counted default": I read it as "a default `|self|` that counts the elements". It could also mean a fixed default count. The second sentence supports the first reading. Unclear wording, resolved by inference.
- `|self|` as a generator's size: the skill does not define it. Language concept I lack, inferred.
- "Indexed's default index-value pairs": the entry does not name the method, so a worker cannot find it from the entry. Unclear wording.
- "the three shapes", "ways 1, 3 and 6, one for each": "shape" is not defined, and the entry does not say which way goes with which shape. I guess the three shapes are the size, the relational predicate and the pairs, in that order. Unclear wording.
- "reads neither a size nor an index": the entry does not say how `increasing` then decides order over a generator, given that loops run in parallel by default (sequentially? by the generator's own order?). A language concept I lack; also unclear wording.
- Costs and limits of counting are not given: whether counting traverses the whole generator (O(n), repeated on each `|g|`), and whether it is safe on a generator with effects. Unclear wording.
- `0#4`: I read it as the range from 0 with 4 elements, from the skill's `SUM[\ZZ32\][j <- 0#n]`. Language concept, inferred.
- "the rung's report section 1" appears before the entry names the rung, which it does only in its last sentence. Minor wording.
- Compiled path: not stated. Unclear scope.

---

## F-237: where the compiled checker reports an ill-formed type from a callee's result type

**Established:** The compiled checker's `TypeWellFormedChecker` may meet an ill-formed type whose source span lies outside the expression it is checking. It then reports the error at that expression. Example: a callee's declared result type is a generic whose static parameter has a bound, and a call's static argument breaks that bound. The error goes at the call. A call's type keeps the spans of the callee's declared type, so without this rule the error would point into the declaration. The error goes at the innermost expression where the check met the type, and only once for each call that made the type. Expressions that the call's value flows into share the call's type node and add no error. A second call with the same printed static argument gets its own error. Known gap (R-776): with two nested calls of one callee whose static arguments print alike, only the inner call is reported. The program is still refused. A type that is ill-formed where it is written is reported at its declaration. A local variable's right-hand side is checked before the lines that use the variable, so the error lands at the call, not at a later use of the variable.

**Conditions:** Compiled checker only. Walk does not check types. The specification does not say where such an error goes. This place is the coordinator's choice, at a default the curator has not decided, so it can change.

**Consequence:** Expect such an error at the call site, once for each call. For nested alike calls, expect one error. A test that pins the error position pins a default.

**Evidence:** Source `scala_src/typechecker/TypeWellFormedChecker.scala`: `check`, `error`, `outside`, `within` and the `SLocalVarDecl` case. Tests `compiler_tests/XXXStaticArgBoundAtCall`, `...AtCallOnce`, `...AtEachCall`, `...AtCallNotAtUse`, `XXXIllFormedTypeAtDeclarationOnce`, and `XXXStaticArgBoundNestedCall`, which asserts today's single error. These are `XXX` compile tests, so they expect the compile to fail. Detail: rung-checker-abstract-callsite, REPORT sections 1 and 6, SKEPTIC 5.1 and 5.2, JUDGE. Decision source `coordinator/CLIMB-BATCH-16.md`, call 4.

**Could not resolve:**
- Title syntax, "reports an ill-formed type whose span lies outside the expression that it is checking at that expression": the final "at that expression" sits far from "reports". I parsed it only on the second pass. Unclear wording.
- "breaks the bound of a static parameter of the callee's result type": I read it as a bound on the parameter of the generic type that the result type instantiates. Another reading is a bound on the callee's own static parameter, which would be an ordinary call-site check. The body supports the first reading. Unclear wording, resolved.
- The entry does not say whether types other than a call's result can carry spans outside the expression, such as a field's or a method's declared type, and so fall under the same rule. Limit unclear.
- "coordinator's choice": the coordinator is not defined in the skill. `CLAUDE.md` mentions a coordinating session. Process wording, minor.
- How the nested gap R-776 fits with "a second call ... gets its own error": the entry states both, but not why nesting is the exception. This is not needed to act on.

---

## F-298: `builtinPrimitive` bodies naming a `nativeHelpers/` helper compile as helper calls

**Established:** This builds P-58: every native is bound by a `builtinPrimitive` call that names a static helper. At the parse, the rewrite turns such a body into a call of the helper through a generated `import java`, with `self` first. The body may belong to a component's declaration or to a trait's or object's member. The checker then checks the declaration against the helper's Java signature. The rewrite runs in every run except walk's, including the count and distance stages. A string under `nativeHelpers` that names no public static method is a static error. Every other body stays a call of `builtinPrimitive`. Over the interpreter's library, the checker types that call at the declared return type, with no Java signature. A compile refuses it. Such bodies are:
- a string outside the package, glue classes included;
- a local function or an object expression's method, which the rewrite does not reach (R-865);
- a body in a component that imports a grammar, which is parsed without the rewrite (R-884).

A compile also refuses a declaration with a varargs parameter; whether to rewrite it instead is the curator's to decide (R-849). `fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882). A component that names a helper is parsed whole four times for one compile (R-883).

**Conditions:** All runs except walk's, and except `parse` and `api` without an earlier compile in the same JVM. Only declarations the rewrite reaches. Refusing only the misspelt in-package string is a reading of P-58 at a default the curator has not decided.

**Consequence:** To give a native a binding the compiled path runs, name a public static method under `nativeHelpers/`, in a top-level declaration or a trait or object member. Do not put it in a local function, an object expression, a varargs declaration or a grammar-importing component. Test it with `compile`, not `parse` or `api`. Glue-class bindings pass the stages but cannot compile.

**Evidence:** Tests `compiler_tests/NativeHelperBindingCompiled`, `XXXNativeHelperMisfitCompiled`, `XXXNativeHelperMisspeltCompiled`, `XXXNativeHelperOutsidePackageCompiled` and `XXXNativeHelperLocalFunctionCompiled` (R-865). For walk's world, `NamingCzarJUTest.testForeignOneLibrary`. Report `compile-ladder/rung-natives-compiled/REPORT.md`: "Decisions", 3, and "What changed and why". F-308 covers the `NN32`/`NN64`/`Char` transfers; F-301 covers "the bytes"; F-180 and R-845 cover the type reading.

**Could not resolve:**
- "walk's world": the entry and the skill never define it. It cannot mean a run under walk, because the entry says the rewrite runs "in every run but walk's". From `compiler.md` ("Natives") I guess it means a checker run over the interpreter's (one) library: the count and distance stages, and perhaps a compile with `FORTRESS_LIBRARY=one`. Under the first reading, the clause "which a compile refuses" contrasts with walk's world. Under the second, a compile can be in walk's world. I cannot tell which. Unclear wording, and it matters for knowing which runs refuse a glue-class body.
- "In walk's world it reads the Java types as the one library's, `int` as `ZZ32`": `compiler.md` says a compile also reads `int` as `ZZ32`. The difference, `String` as `String` rather than `JavaString`, is in `compiler.md`, not in the entry. So the example does not show what is special. Unclear wording.
- "as walk reads a written `import java`": `interpreter.md` says a written `import java` under walk is wired but unfinished, and no test uses it. I cannot tell what reading this refers to without F-180. Unclear wording.
- "P-58, every native binding a `builtinPrimitive` call naming a static helper": the phrase has no verb. I read it as "every native is bound by a `builtinPrimitive` call that names a static helper". Unclear wording, resolved by inference.
- "Only such a string is refused" sits beside "which a compile refuses", applied to several other bodies. I cannot tell what is refused, by whom, or in which runs. I read it as "the only body refused in every run, stages included, is a misspelt in-package string; the others are refused only by a compile". Unclear wording.
- "A declaration with a varargs parameter is refused too": I cannot tell whether "too" includes the stages. `compiler.md` says the stages do not stop on it. Unclear wording.
- "F-301 gives the bytes, those of a written `import java` alias call": I cannot tell what "the bytes" are; perhaps the bytecode the rewritten call compiles to, the same as a written alias call. Unclear wording.
- "in every run but walk's" overstates the scope, since R-882 then excludes `parse` and `api` without an earlier compile. Minor wording.
- "Misfit" in `XXXNativeHelperMisfitCompiled`: the entry never says that a helper whose Java signature does not fit the declaration is refused. That is only implied by "checks the declaration against the helper's Java signature". Unclear wording.

---

## F-417: tuple patterns in `typecase` bind by position

**Established:** Under walk, a `typecase` clause binds names by position when three things hold: the clause has no name of its own, its pattern is a tuple of two or more elements with no type name in front (unlike `Leaf(i)`), and the value is a tuple. Then a name binds to its element, a bare type binds nothing, and a nested pattern binds inside its element. So `(s: String, ZZ32) => s` gives the string, and `(first, ZZ32) => first` gives `"s"` for `("s", 3)`. Otherwise, the pattern's one name binds to the whole value. That is a default from the rung brief, which the curator has not decided. Under walk, two `_` names in one pattern stop the run (R-1164). On the compiled path, `CodeGen.forTypecase` binds only names written with a type, as `(s: String, n: ZZ32)`. A name without a type stops the code generator (R-964). No test calls a method on such a binder whose type is an intersection. That is the form of the one library's `app`, arms 2 and 3; F-386 gives the cast that compiles such a call.

**Conditions:** Positional binding under walk needs all three conditions above. On the compiled path, every binder must carry a type. The whole-value binding is an undecided default.

**Consequence:** In code for both paths, give every name in a tuple pattern a type. Do not use two `_` in one pattern under walk. A method call on an intersection-typed binder is untested, so a change that reaches `app` needs a test of it.

**Evidence:** Source `interpreter/evaluator/Evaluator.java`: `forTypecase`, `bindByPosition`, `bindNested`. Tests `tests/TypecaseTypeOnlyElementWalk.fss`, `tests/TypecaseTupleArmMixedBinderWalk.fss` and `compiler_tests/TypecaseTupleNamesCompiled.test`. Reports: rung-walk-evaluator-small-defects ("Decisions", 2; "What changed and why") and rung-kind-env-generic. Decision source `coordinator/CLIMB-BATCH-37.md`, section 3, fork W1.

**Could not resolve:**
- "the clause has no name of its own": the skill does not give `typecase` clause syntax. From `compiler.md`'s examples (`x: Shape => ...`, `x': Marked =>`) I guess it is the binder written before the pattern. The entry does not say what happens to positional binding when a clause has such a name. Language concept I lack.
- "each plain name binds to its element": the example `(s: String, ZZ32) => s` shows a typed name binding too. I cannot tell whether "plain name" includes typed names, or means untyped ones only. Unclear wording.
- "a type pattern binds no name": the entry does not say whether a bare type also selects (the clause matches only if that element has that type). Language concept, inferred yes.
- "the pattern's one name binds to the whole value": a tuple pattern can have several names. The entry does not say what happens when a tuple pattern with two names meets a value that is not a tuple: does the clause match, and which name binds? Unclear wording.
- Title says "on both paths", but the compiled path binds only typed names, and nested patterns and bare types are not stated for it. Unclear scope.
- Conflict with the skill: `compiler.md` ("What the compiled path cannot compile yet", R-964) says that for an untyped binder, as `(x, y: ZZ32)`, "Walk stops on the same clause when it evaluates the `typecase`". This entry says walk binds `(first, ZZ32) => first`. A worker who reads both cannot tell which holds under walk now. This is a contradiction with the skill.
- "such a name typed by an intersection", "the one library's `app`'s arms 2 and 3": the skill does not name `app`, so I cannot tell which function it is or why its arms matter. Library concept I lack.

---

## F-146: the compiled checker and arithmetic in a size

**Established:** The compiled checker accepts arithmetic in a size, which builds P-55. Two sizes are the same when their written forms match once each operation on numerals alone is computed. The checker treats two sizes as different only when they are two different numerals or two different size parameters. Any other pair is not known to differ: a size name against a numeral, or two operations written differently. Treating two different size parameters as different goes beyond the rule F-176 gives. So the checker can call a `typecase` clause unreachable that walk reaches when the two parameters are equal at run time. This is R-683, contested; the curator chooses its reading. Neither path infers a static parameter that a parameter type writes inside an operation (R-767, deferred). The compiled class loader does not check a size it computes against its kind's range (F-140, R-675).

**Conditions:** Compiled checker for identity. Both paths for the missing inference. Compiled class loader for the missing range check.

**Consequence:** Do not rely on a `typecase` clause that depends on two different size parameters being equal: the checker calls it unreachable. Where a parameter type writes a static parameter inside an operation, as `n+1`, the parameter must presumably be given explicitly (not stated). A computed size can fall outside its kind (for example, a negative `nat`) with no check at class load.

**Evidence:** Tests `compiler_tests/NatArith*`. Report `compile-ladder/rung-size-expressions/REPORT.md`: section 1, "Item 15, 15a with its part (b)", and section 12.

**Could not resolve:**
- "R-683, contested, its reading the curator's to choose": I cannot tell what "its reading" refers to: the reading of the specification's rule, or the two possible answers about two different parameters. F-176 gives no rule for two different parameters. Unclear wording.
- "deferred by default": record vocabulary not in the skill. I read it as "not to be repaired until decided". Process wording.
- What a worker must write instead of an inferred parameter (R-767): not stated. Unclear wording.
- "its kind's range": I read `nat` as non-negative and `int` as a 32-bit range, from the skill's note that a `nat` used as a value is a `ZZ32`. Inferred; the entry does not give the ranges.

---

## F-176: the specification's arithmetic in a size, and size identity

**Established:** The specification allows arithmetic in a size. A size is a numeral, a name, a sum, a difference, a product, a power whose exponent is a numeral or a name, or a bracketed size. Two size arguments are identical when they are written alike once each operation whose operands are all numerals is replaced by its value. So `2 3` (juxtaposition, a product) and `6` are identical, but `s0 s1` and `s1 s0` are not: order matters and there is no algebra. Two types are identical when they have the same name and identical static arguments. Two sizes are known to differ only when they are two different numerals. A static parameter, or a size containing one, is not known to differ from a numeral, because an instance can make them equal. P-55 takes this rule.

**Conditions:** This is the specification's rule. F-146 gives the compiled checker's behaviour and F-222 walk's. Neither path infers a size parameter written inside an operation (R-767).

**Consequence:** Compare sizes syntactically after folding numerals. Do not apply commutativity or other algebra. Do not treat a parameter as differing from a numeral.

**Evidence:** `Specification/basic/types-vals-vars.tex`, "Types". `Specification/appendices/grammars/concrete-syntax.tex`, `IntExpr`.

**Could not resolve:**
- Two different size parameters: the entry does not say whether the specification counts them as known to differ. F-146 says the checker does, and that this point is contested (R-683). A reader of F-176 alone cannot tell whether the specification settles it. Unclear wording, a gap between the two entries.
- "two different numerals": I cannot tell whether this is before or after folding, for example whether `2+1` against `4` counts as known to differ. The folding rule above suggests after. Minor.
- "known to differ": the entry does not say what the judgement is used for (typecase reachability, overload exclusion, assignment). Language concept, not in the skill.
