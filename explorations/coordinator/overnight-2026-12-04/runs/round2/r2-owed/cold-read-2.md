# Cold read 2: r2-owed/clean.txt

Context used: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and these parts of its `references/` for language and tool terms: `records.md`, `exploring.md`, `compiler.md` (lines 1-165), `interpreter.md` ("Natives"), `tests-writing.md` (definitions, "How `XXX` works"), `library.md` (lines 1-30). Nothing else read.

All seven entries are facts.

A phrase that recurs in five entries is treated once here, and only cited below:

- **"a default that the curator has not decided" / "a worker's choice at the default"** (F-92, F-93, F-237, F-298, F-417). The skill defines neither "default" in this sense nor what a worker may do with one. I read it as: the curator has made no decision; the behaviour described is what was adopted for now. What I could not resolve: (a) whether a later worker must treat the default as given, like a decision (the skill's "building" takes only facts and decisions as given), or may change it under `exploring.md`'s four conditions; (b) in "a worker's choice at the default", whether the worker's choice *is* the default, or is a detail the worker chose inside it. Unclear wording, plus a missing rule in the skill.
- **Citation jargon**: "judgement", "way 1b", "ways 1, 3 and 6", "rung", "the rung brief", "fork W1", "CLIMB-BATCH-16.md, call 4", "the coordinator". The skill never defines them. I read a judgement as a review that lists ways (options) for one question, a rung as a unit of work on the compile ladder, and the coordinator as the coordinating session that `CLAUDE.md` names. Where they appear only in citations they do not block. Where they say who chose (F-237, F-417), the reading is a guess.

---

## F-92 "The one library declares the order on pairs and triples, and on the comparison values, by `<`, `CMP` and `LEXICO`."

**Established:** The one library gives pairs and triples an order. The comparison is lexicographic: earlier elements decide first. Each element's type parameter must be a `StandardPartialOrder`. `CMP` on tuples agrees with `<`. Where the deciding pair of elements is unordered, `<` gives `false` and `CMP` gives `Unordered`. Separately, the comparison values (`LessThan`, `EqualTo`, `GreaterThan`, `Unordered`) have `LEXICO` and `CMP`. With `Unordered` on the right, `LEXICO` gives `LessThan` for `LessThan`, `GreaterThan` for `GreaterThan`, and `Unordered` for `EqualTo`, as the specification's table says.

**Conditions:** Pairs and triples only, so no larger tuples. Under walk:
- a tuple that has any element whose type is not a partial order, such as `()`, is refused at the call, even where an earlier element would decide (`(1,()) < (2,())`);
- two numbers of different run-time types at one position (say a `ZZ32` against an `RR64`) are refused, because walk instantiates at their join (R-1211);
- operands whose declared type fixes the element types convert and compare.

The bound itself is a worker's choice under an undecided default (way 1b of the tuple-comparisons judgement). The entry does not say what the compiled path, or the compiled checker against the one library, does with any of this.

**Consequence:** Under walk, do not compare tuples that mix number types at one position unless their declared types fix the element types. Do not compare tuples that hold a non-ordered element, even in a trailing position. Expect `false`, not an error, from `<` where the deciding elements are unordered (NaN, say). R-1211 is an open gap, so the refusal of mixed types may change.

**Evidence:** Tests `tests/TupleOrder*` (among them `tests/TupleOrderMixedRefused.fss`) and `tests/LexicoUnorderedWalk.fss`, all walk tests. Spec: `Specification/advanced-lib/comparison.tex`, "Top-level Total Comparison Values". Source: `Library/FortressLibrary.fss`, the comparison values' `LEXICO` and `CMP`. Detail is in two rung reports.

**Could not resolve:**
- The title's "by `<`, `CMP` and `LEXICO`" lists three operators over two domains. From the body, `<` and `CMP` belong to tuples, and `LEXICO` and `CMP` to the comparison values. The title can also be read as all three on both. *Unclear wording.*
- "The order operators on pairs and triples": does this mean only `<` and `CMP`, or also `<=`, `>`, `>=`? *Unclear wording.*
- "Operands whose declared type fixes their element types, as `p: (ZZ32,RR64) = (1,2)`, convert and compare": the example shows one declared operand with numerals, and it does not mix types at one position. I cannot tell whether a literal operand compared with `p`, as `p < (2, 3)`, converts to `p`'s element types or counts as "two run-time types at one position". I also cannot tell which path the sentence describes. *Unclear wording.*
- "refuses at the call" under walk: I read it as a run-time failure, since walk has no static types. The error is not named. *Unclear wording (minor).*
- `LEXICO` with `Unordered` on the left, or with `Unordered` on both sides, is not given. *A limit not stated.*
- `StandardPartialOrder` is not in the skill. I read it as the library's trait for a partial order. *A language concept I lack (inferable).*
- "which the curator has not decided": does it refer to the judgement, to way 1b, or to the bound? See the common note above.

---

## F-93 "The one library's `Generator` gives a generator's size by a counted default."

**Established:** In the one library, `Generator` has a default `|self|` that gets the size by counting the elements. A type that declares its own `|self|` keeps that one. The relational predicate behind `increasing` (`RelationalPredicateCondition`) no longer reads a size or an index. `Indexed`'s default index-value pairs keep the indexed value's own indices. This gives two answers that differ from the team's library: `increasing((0#4).reverse)` is now `false`, where it was `true`, and the default pairs of a value indexed from 5 start at 5, not 0.

**Conditions:** The design follows the generator-size judgement's recommendation (ways 1, 3 and 6, one for each of three "shapes"). That is a default the curator has not decided. The entry names no path. All three tests are under `tests/`, so they are walk tests, and nothing is said about the compiled path against the one library.

**Consequence:** Code that relied on the team's answers (a reversed range that counted as increasing, or pairs indexed from 0) now gets different results. A new generator type that knows its size should declare its own `|self|`. Otherwise its size is counted, though the entry does not say at what cost or whether counting runs the generator's body.

**Evidence:** Tests `tests/GeneratorSize.fss`, `tests/RelationalPredicateTargets.fss`, `tests/IndexValuePairsDefault.fss`. Reasoning in `reviews/generator-size-judgement.md` and `compile-ladder/rung-generator-size/REPORT.md` sections 1 and 6.

**Could not resolve:**
- "counted default": I read it as a default `|self|` that counts elements by running the generator. The entry does not say how it counts, nor whether counting has side effects or runs in parallel. *Unclear wording.*
- "one for each of the three shapes": the shapes are never named. They may be the entry's three sentences (size, relational predicate, index-value pairs), or three kinds of generator. *Unclear wording.*
- "reads neither a size nor an index": I take this as the fix behind the `increasing` answer. The entry does not say what the predicate reads instead (element order alone?). *Unclear wording (minor).*
- "the rung's report section 1" comes before any rung is named. It means the rung of the Detail citation. *Unclear wording (minor).*
- `Indexed`'s "default index-value pairs": the method's name is not given, and the skill does not describe `Indexed` (it only names the type, in `interpreter.md`). *A language concept I lack (inferable).*
- "a worker's choice at a default": see the common note.

---

## F-237 "The compiled checker's `TypeWellFormedChecker` reports an ill-formed type whose span lies outside the expression that it is checking at that expression, so a call whose static argument breaks the bound of a static parameter of the callee's result type is reported at the call."

**Established:** Take a type that `TypeWellFormedChecker` finds ill-formed, whose source span was written somewhere other than the expression being checked. The checker reports it at that expression. The main case: a callee's declared result type is generic, as `Box[\X\]`, and a call's static argument breaks the bound of `Box`'s parameter. The call's type keeps the declaration's spans, so the error is reported at the call, not at the declaration. Specifically:
- the error goes to the innermost expression where the check met the type, once for each call that made the type;
- expressions that the call's value flows into share the type node and add no error;
- a second call with the same printed static argument gets its own error;
- a type that is ill-formed where it is written is reported once, at its declaration;
- a local variable's right-hand side is checked before its uses, so the error lands on the call, not on a later use.

**Conditions:** Compiled checker only (walk does not check types). The specification is silent on where the error goes; the place was the coordinator's choice under an undecided default. Gap R-776: of two nested calls of one callee whose static arguments print alike, only the inner call is reported. The program is still refused.

**Consequence:** Look for this error at the call that instantiated the type, not at the declaration and not at later uses. Expect one error per call. Do not take a missing error on an outer nested call as proof that the call is well-formed (R-776). Do not write a test that pins two errors for nested alike calls. `XXXStaticArgBoundNestedCall` pins today's single error.

**Evidence:** Source `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala` (`check`, `error`, `outside`, `within`, the `SLocalVarDecl` case). Tests `compiler_tests/XXXStaticArgBoundAtCall`, `XXXStaticArgBoundAtCallOnce`, `XXXStaticArgBoundAtEachCall`, `XXXStaticArgBoundAtCallNotAtUse`, `XXXIllFormedTypeAtDeclarationOnce`, and `XXXStaticArgBoundNestedCall`, which asserts today's single error (R-776). Detail is in the rung report sections 1 and 6, its `SKEPTIC.md` 5.1 and 5.2, and its `JUDGE.md`.

**Could not resolve:**
- The title's word order, "an ill-formed type whose span lies outside the expression that it is checking at that expression", reads at first as "the expression that it is checking at that expression". "at that expression" belongs to "reports". *Unclear wording (resolvable).*
- All six gating tests carry the `XXX` prefix. The skill defines an `XXX` test as an expected failure that "fails today", which would mean the behaviour is *not* yet true. Only `tests-writing.md` ("How `XXX` works", line 77) suggests the other reading: in a compiled test folder, `XXX` in the component name lets an expected static error count as a pass. So five of these assert that the refusal happens as described, and one (`...NestedCall`) pins a defect. The entry does not say which reading applies. *Unclear wording; the skill's definition misleads here.*
- "printed static argument" / "print alike": I read it as arguments whose textual form is the same. The entry does not say why printing matters (presumably errors are deduplicated by message and place). *Unclear wording (minor).*
- "the coordinator's choice": see the common note.

---

## F-298 "A `builtinPrimitive` body whose string names a static helper of `nativeHelpers/` compiles on the compiled path as a call of that helper."

**Established:** This builds P-58, under which every native is bound by a `builtinPrimitive` call that names a static helper. At the parse, in every run except walk's (the count and distance stages included), a rewrite turns such a body into a call through a synthetic `import java` of the helper, with `self` first. The body may belong to a component-level declaration or to a member of a trait or object. The checker then checks the declaration against the helper's Java signature. In "walk's world" it reads the Java types as the one library's types, as walk reads a written `import java`. A string inside `nativeHelpers/` that names no public static method is a static error.

The following bodies stay calls of `builtinPrimitive`. In "walk's world" the checker types them at the declared return type with no Java signature, and a compile refuses them:
- a string outside that package (glue classes included);
- a local function, or an object expression's method (R-865);
- a body in a component that imports a grammar (R-884).

A declaration with a varargs parameter is refused too (R-849, its repair the curator's to decide). `fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882). A component that names a helper is parsed four times per compile (R-883).

**Conditions:** The "no static method" error is given only inside `nativeHelpers/`, not for every string that names no helper. That is a worker's reading of P-58 under an undecided default. Transfers for `NN32`, `NN64` and `Char` are in F-308; the generated bytes are in F-301.

**Consequence:** To bind a native that compiles, name a public static method under `com.sun.fortress.nativeHelpers` in a top-level declaration or a trait or object member. Do not use a local function, an object expression, a varargs parameter, or a component that imports a grammar. Test the binding with `compile`, never with `parse` or `api` alone.

**Evidence:** Tests `compiler_tests/NativeHelperBindingCompiled`, plus `XXXNativeHelperMisfitCompiled`, `XXXNativeHelperMisspeltCompiled`, `XXXNativeHelperOutsidePackageCompiled` and `XXXNativeHelperLocalFunctionCompiled` (R-865). For the reading in "walk's world", `NamingCzarJUTest.testForeignOneLibrary`. Detail: `compile-ladder/rung-natives-compiled/REPORT.md`, "What changed and why" and "Decisions" 3.

**Could not resolve:**
- **"walk's world"** (three times) is the main obstacle. The skill does not define it, and the same entry says the rewrite runs "in every run but walk's", so it cannot mean walk's own run. From `compiler.md` (the count and distance stages read helper types as the interpreter's library's types), it probably means the checker running over the interpreter's (one) library: the count and distance stages, and perhaps a compile with `FORTRESS_LIBRARY=one`. The test name `testForeignOneLibrary` supports the second. I cannot tell which. The example given, "`int` as `ZZ32`", does not separate the two readings: a compile also reads `int` as `ZZ32`, and the difference in `compiler.md` is `String` against `JavaString`. *An undefined term; two readings.*
- "It builds P-58, every native binding a `builtinPrimitive` call naming a static helper": "binding" can be read as a participle or as a noun ("every native binding [is] a ... call"). I take the second. *Unclear wording.*
- "A declaration with a varargs parameter is refused too": refused by a compile, or also in "walk's world"? `compiler.md` says the count and distance stages do not stop on it. *Unclear wording.*
- The test list, "with A, B and C, D (R-865)", is punctuated so that the role of D, and whether R-865 attaches to D alone, is unclear. The `XXX` prefixes raise the same question as in F-237: refusals asserted, or defects? Misfit, Misspelt and OutsidePackage look like asserted refusals, and LocalFunction like a defect. *Unclear wording.*
- "a worker's reading of P-58, at a default that the curator has not decided": see the common note.

---

## F-417 "A `typecase` clause whose pattern is a tuple binds its names to the elements of a tuple value, by position, on both paths."

**Established:** Under walk, a `typecase` clause binds names by position when three things hold: the clause has no binder of its own (it is not `x: T =>`), its pattern is a tuple of two or more elements with no type name before it (not `Leaf(i)`), and the value is a tuple. Then a plain name binds its element, a type alone binds nothing, and a nested pattern binds inside its element. For `("s", 3)`, both `(s: String, ZZ32) => s` and `(first, ZZ32) => first` give `"s"`. In every other case, the pattern's one name binds the whole value. On the compiled path, `CodeGen.forTypecase` binds each name written with a type, as `(s: String, n: ZZ32)`. An untyped name stops the code generator (R-964).

**Conditions:** "On both paths" holds only for typed names on the compiled path. Binding the whole value where the pattern or value is not such a tuple is the rung brief's default, which the curator has not decided. Under walk, two `_` names in one pattern stop the run (R-1164). No test covers calling a method on such a name when its type is an intersection, the form that the one library's `app` uses in its arms 2 and 3 (F-386 gives the cast that compiles such a call).

**Consequence:** In code for both paths, give every name in a tuple pattern a type. Do not use two `_` names in one pattern. Anyone who touches `app`, or relies on a method call on an intersection-typed tuple binder, is in untested ground and should add a test.

**Evidence:** Source `interpreter/evaluator/Evaluator.java` (`forTypecase`, `bindByPosition`, `bindNested`). Tests `tests/TypecaseTypeOnlyElementWalk.fss`, `tests/TypecaseTupleArmMixedBinderWalk.fss`, and compiled `compiler_tests/TypecaseTupleNamesCompiled.test`. Detail in two rung reports.

**Could not resolve:**
- "the pattern's one name binds to the whole value" assumes the pattern has exactly one name. I cannot tell what happens in the "not such a tuple" cases when the pattern has several names, or none. Nor can I tell what case "the value is not a tuple" covers while a tuple pattern still matches: can a tuple-shaped clause match a non-tuple value at all? For `Leaf(i)`, does `i` really bind the whole `Leaf` value? *Unclear wording.*
- "the clause has no name of its own": I read it as no clause binder (`x: (A, B) =>`), using `compiler.md`'s `typecase a of x: Shape =>`. The `typecase` grammar is not in the skill. *A language concept I partly lack.*
- **Conflict with the skill:** `compiler.md` (line 156) says that a tuple pattern with an untyped binder, as `(x, y: ZZ32)`, makes walk stop on that clause with 'typcase match failure!'. This entry says walk binds `first` in `(first, ZZ32)`. A worker holding both cannot tell which is current for walk. *Not a wording issue in the entry, but it blocks a confident reading.*
- "such a name typed by an intersection, the form of the one library's `app`'s arms 2 and 3": the skill does not describe `app`, and "arms" means `typecase` clauses. Readable, but I cannot check the claim. *A library term I lack (minor).*
- "the rung brief's default": see the common note.

---

## F-146 "The compiled checker accepts arithmetic in a size."

**Established:** This builds P-55. The compiled checker accepts sizes written with arithmetic. Two sizes are the same when their written forms match after each operation on numerals is computed. It treats two sizes as different only when they are two different numerals or two different size parameters. Every other pair, such as a size name against a numeral or two operations written differently, is not known to differ. Neither path infers a static parameter that a parameter type writes inside an operation (R-767). The compiled class loader does not check a size that it computes against the range of its kind (F-140, R-675).

**Conditions:** Compiled checker; walk's arithmetic is F-222. Treating two different size parameters as different goes beyond the rule in F-176, which names only numerals. The checker therefore calls a `typecase` clause unreachable that walk reaches when the arguments are equal (R-683). Whether such parameters count as different is the curator's to choose. R-767 is deferred by default, and a solver is the curator's to decide.

**Consequence:** Write the static argument explicitly where a parameter type has the size parameter inside an operation, as `Vec[\n+1\]`. Do not rely on a `typecase` clause that tells two size parameters apart. Do not rely on the class loader to catch a computed size out of its kind's range (a negative `nat`, say).

**Evidence:** Tests `compiler_tests/NatArith*`. Detail: `compile-ladder/rung-size-expressions/REPORT.md` section 1, "Item 15, 15a with its part (b)", and section 12.

**Could not resolve:**
- "not known to differ": what does the checker do with a pair that is neither the same nor known to differ? Does it refuse a subtype or assignment between `Vec[\n+1\]` and `Vec[\1+n\]`, or keep a `typecase` clause reachable? Only the "known to differ" consequence (unreachability) is spelled out. *A limit not stated.*
- "They differ only where": this means "are known to differ" (F-176's term), not "are unequal". *Unclear wording (minor).*
- "its kind's range": I read it as `nat` non-negative and the 32-bit range from the skill, but the range is not stated. *A language concept I partly lack.*

---

## F-176 "The specification allows arithmetic in a size and defines two sizes' identity by their written form."

**Established:** The specification lets a size be one of these:
- a numeral;
- a name;
- a sum, difference or product;
- a power whose exponent is a numeral or a name;
- a bracketed size.

Two size arguments are identical when they are written alike after each operation on numerals is replaced by its value: `2 3` (juxtaposition, so 6) is identical to `6`, but `s0 s1` is not identical to `s1 s0`. Two types are identical when they have the same name and identical static arguments, sizes compared this way. Two sizes are known to differ only when they are two different numerals. A static parameter, or any size containing one, is not known to differ from a numeral. P-55 adopts this rule.

**Conditions:** This is the specification's text. The compiled checker is F-146 and walk's arithmetic is F-222. Neither path infers a size parameter written inside an operation (R-767, deferred by default; a solver is the curator's to decide).

**Consequence:** Write sizes so that identical ones are written alike after folding numerals. Commuted or reassociated forms are different sizes. Do not expect a size with a parameter to be told apart from a numeral.

**Evidence:** `Specification/basic/types-vals-vars.tex`, "Types"; `Specification/appendices/grammars/concrete-syntax.tex`, `IntExpr`. No test, since it is a specification fact.

**Could not resolve:**
- What the specification says about two *different* static parameters: are they known to differ? The entry is silent. F-146 implies the specification does not say so, but this entry does not state it. *A limit not stated.*
- Whether "each operation whose operands are numerals" is applied repeatedly, so that `(2 3) + 1` folds to `7`. I assume it is. *Unclear wording (minor).*
