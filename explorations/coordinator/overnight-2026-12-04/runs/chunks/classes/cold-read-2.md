# Cold read 2: `runs/chunks/classes/clean.txt`

Read with `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md` and the references `compiler.md`, `records.md`, `tests-writing.md`, `interpreter.md`, `library.md` (plus greps of `build-and-caches.md`, `gate.md`, `tests-running.md`, `worktrees.md`, `specification.md`). Nothing else was read. All 28 entries are facts.

Terms that recur and that the skill does not define (listed once here, and again at each entry where they block):

- **rung** (in "the rung's probe", "the rung's measure", and every `compile-ladder/rung-*/` path): no definition in the skill. I read it as "one unit of work of the compile ladder", but nothing confirms it.
- **a worker's choice** (F-338, F-369, F-372, F-391, F-406, the unnumbered parser entry): the skill never says what weight such a choice carries. It could mean "settled; follow it" or "not a curator decision, open to revision". This matters most where the choice departs from the specification's text (F-372).
- **R-?1, R-?2, R-?3** (F-267, F-409, F-368): placeholders, not row numbers. A worker cannot look them up with `facts-extract.sh`.
- **P-nnn** citations (P-41, P-47, P-146, P-157): POSITIONS was off limits. Each entry says enough to follow it without them, except where noted.

---

## F-22 "When a component's name differs from the api that it exports, neither path finds the component"

- **Established:** The specification lets an imported api resolve to any component that exports it. The tree instead looks for a component with the api's own name (`Linker.whoIsImplementingMyAPI`). So a component named differently from the api it exports cannot be found. `fortress link` refuses the program, and walk refuses it at load. The only escape is a manual mapping with LinkShell's `alink` or `clink`. On the compiled path, generated code names a reference to an exported declaration after the api, but the declaring class after the component. Only the link step rewrites the reference, and only when "the repository names it". So separately compiled files that skip `fortress link` die at run time.
- **Conditions:** Any exported function or variable whose component name differs from its api name. It holds on both paths. When the names match, nothing breaks.
- **Consequence:** Give a component the same name as the api it exports (this matches `compiler.md`, "Traps"). Otherwise map it by hand and link with `fortress link`. The unbuilt piece is the component repository's search for the component that exports an api. The expected-failure test `compiler_tests/XXXExportVarRungXLinked.test` will turn red when that is built.
- **Evidence:** Code site `Linker.whoIsImplementingMyAPI`; the specification `basic/components/overview.tex`; ledger R-320 (it holds the messages and the workaround); the XXX test; the report section named in the entry.
- **Could not resolve:**
  - "only when the repository names it": unclear wording. "It" could be the reference, the component, or the api-to-component mapping. My best guess is "only when the repository maps the api to that component".
  - "the component repository": a concept I partly lack. `compiler.md` "Natives" mentions "a Fortress repository of the compiled path, the compiler's store of components", which may be the same thing. The entry does not say.
  - "the workaround": the entry points to R-320 for it rather than stating it. It is unclear whether the workaround is `alink`/`clink` or something else. What `alink` and `clink` each do, and how they differ, is not given.

## F-23 "A comment placed after a declaration that ends in an expression or a type becomes part of that declaration's source span"

- **Established:** A trailing comment after a declaration that ends in an expression or a type becomes part of that declaration's source span. It also becomes part of the unambiguous name derived from the span. A declaration ending in `end` is not affected. The parser's `createSpan` steps back over spaces only.
- **Conditions:** Declarations ending in an expression or type, followed by a comment. Which grammar productions absorb the comment was not traced.
- **Consequence:** An edit to the library that touches only comments can still change the syntax tree. Before comparing parse trees or diagnostics across such an edit, map the positions back first (this matches `library.md`, "Editing").
- **Evidence:** Observed by "the rung's probe". No test is named, and no command or output is given. R-359 holds the defect and its example. Detail is in `rung-library-comments/REPORT.md` §6, D1.
- **Could not resolve:**
  - The "so" in "`createSpan` steps back over spaces only, so a declaration that ends in `end` is unaffected": unclear wording. Stepping back over spaces does not by itself explain why `end` protects a declaration. The missing link is presumably that the span of an `end`-terminated declaration stops at `end`, while an expression- or type-terminated one runs on past trailing comments. The entry should say so.
  - "the rung's probe": "rung" is not defined.
  - "unambiguous name": a concept the skill only names. `library.md` uses it the same way but does not define it.

## F-39 "An operator static argument is a name that the declaration's instantiation substitutes"

- **Established:** An `opr` static parameter, as in `object Op[\opr ODOT\]() end`, is substituted by name into the methods of the declaring trait or object. This is true by the specification and under walk. The compiled path writes the operator's name into the mangled names of the instantiated class and its methods, once, at instantiation. An operator argument has no descriptor (a type or a size has one). No path reads the operator at run time. The compiled checker's abstract-method check does not substitute it (F-267). No live declaration of the one library has an `opr` parameter: the two in `FortressLibrary` (`embiggen`, `Monoid`) are inside comments. Compiled `Op[\+\]()` prints `Op[\+\]`, as walk does. Where every static parameter is `opr`, `MethodInstantiater.rttiReference` reads the RTTI class's singleton.
- **Conditions:** Declarations with `opr` static parameters. Only test files have them today. Walk dies on "an object whose `opr` parameter names its own operator method"; the compiled path runs that form (R-1157).
- **Consequence:** Changing the one library does not exercise `opr` parameters. A program that uses them is safe on the compiled path, except for F-267's form. Under walk, avoid R-1157's form.
- **Evidence:** Test `compiler_tests/OprParamOnlyObjectCompiled`; `perf-probes/nat/opr-kind-history.md` §2 and §3; P-41 for the descriptor point.
- **Could not resolve:**
  - "an object whose `opr` parameter names its own operator method" (R-1157): unclear wording, with two readings. (a) The object declares a method whose name is the `opr` parameter, e.g. `opr ODOT(...)` inside `Op[\opr ODOT\]`. (b) The operator passed as the static argument is the name of an operator method the object itself declares. Reading (a) clashes with the entry's own statement that walk substitutes the name into the methods. So the boundary of walk's failure cannot be drawn.
  - "the singleton of the RTTI class": a concept I lack. RTTI classes are not described in the skill, which mentions only `RTTIsize.of`.

## F-88 "The compiled checker reads what a trait or object provides, and what an `override` overrides, by the traits chapter's inheritance"

- **Established:** By the compiled checker, a type provides its own methods plus those of its immediate supertypes. It loses any inherited method that one of its own declarations overrides or repeats at the same parameter types. So a trait that redeclares an inherited method as abstract obliges every object below it to define that method. The checker checks an overriding declaration's return type against the declaration it overrides. It refuses an `override` that overrides nothing inherited (`STypesUtil.providedAndOverridden`). That includes an `override` at the inherited declaration's own parameter types, which counts as overriding nothing. Walk does the same (F-147), and the message is quoted. Two gaps: the checker refuses a valid `override` in a case involving a conditional extension's `where` clause (R-1107; walk runs it), and it does not check an `override` inside an object expression (R-1108). The code generator compiles `override` by the same reading (F-400).
- **Conditions:** Trait and object declarations on the compiled path. Object expressions are not checked.
- **Consequence:** Write `override` only where the declaration overrides something inherited, not at the inherited declaration's exact parameter types. An object under an abstract redeclaration must define the method.
- **Evidence:** `scala_src/typechecker/OverloadingChecker.scala`; the tests `compiler_tests/Override*` and `XXXOverrideNothingCompiled`; the two report sections cited in the entry.
- **Could not resolve:**
  - "overrides": a language concept I lack. The entry relies on Fortress's own meaning of override, under which a declaration at the same parameter types "overrides nothing". Presumably it must be strictly more specific. Neither the entry nor the skill defines it; `interpreter.md` repeats the claim without explaining it.
  - "It refuses an `override` that overrides an inherited declaration only once a conditional extension's `where` clause bounds its parameter": unclear wording, with two readings. (a) The `override` is valid only when the `where` bound is taken into account, and the checker wrongly refuses it. (b) The checker refuses an `override` only in that case. I took (a), because walk runs the program and a ledger row records it.
  - "repeats in its parameter types": slightly unclear. I read it as "redeclares at the same parameter types".
  - The `XXX` prefix on `XXXOverrideNothingCompiled`: the skill defines `XXX` as a defect that fails today. Here it seems to be the expected refusal instead (`tests-writing.md` writes compile-time refusals as `XXX` too). A reader could take it for an open defect.

## F-226 "The compiled checker renames an inherited method's own static parameters apart before it uses them"

- **Established:** Before using an inherited method, the compiled checker renames that method's own static parameters apart from two things. In the overloading check, it renames them apart from the inheriting type's static parameters. At a call, it renames them apart from the receiver's static arguments. At a call, `commonInheritedMethods` instantiates each inherited method at its declaring trait's static arguments. It first renames each of the method's own parameters whose name those arguments mention to `name$i`, where `i` is the least positive integer that gives an unused name. Messages print that form. The same function builds the methods visible inside a trait body, so a bare-name call inside a trait is renamed the same way. Example: `Generator.generate[\R\]` inherited by `PossibleReductionPair[\R\]` keeps its own `R`.
- **Conditions:** The compiled checker. Inherited methods with their own static parameters whose names clash with the inheritor's or receiver's.
- **Consequence:** Expect names like `R$1` in checker messages. Clashing names are not a defect to work around.
- **Evidence:** `scala_src/useful/STypesUtil.scala`; three gating tests; two report sections.
- **Could not resolve:** nothing.

## F-267 "The compiled checker refuses an object that defines, under the actual operator's name, an abstract method that a trait above it names by an operator static parameter"

- **Established:** Suppose a trait declares an abstract method named by its `opr` static parameter, and an object below the trait defines that method under the real operator's name (e.g. `+`). The compiled checker refuses the object, even though the specification and walk substitute the name, so the program is valid. The checker matches inherited abstract methods to concrete ones by name, keyed by the declared name. So the operator argument never gets substituted in. The check runs on object declarations and object expressions only.
- **Conditions:** The compiled checker only. Applies "even at one instantiation".
- **Consequence:** Not stated. I infer that a worker should not write this form in a compiled program; by F-39 the one library does not contain it. The defect has no test, which `tests-writing.md` would want as an `XXX` test.
- **Evidence:** Read in the code (`AbstractMethodChecker.checkObjectDeclaration`, `STypesUtil.gatherMethods`); two probes that were not kept; no test. Detail is in `reviews/spec-refused-examples-judgement.md` §4.
- **Could not resolve:**
  - "R-?1": a placeholder, not a row number. The entry depends on it for the defect, its message and the commit, so the message cannot be found.
  - "even at one instantiation": unclear wording. I guess it means "even when the trait is instantiated with just one operator", but it could mean something else.
  - The consequence for a worker is not stated.

## F-320 "The code generator compiles a block's local functions as closures"

- **Established:** Each local function in a block compiles to a closure class, made the way a function expression's is, and bound under its name in the block's environment. Both calls and uses as a value go through the closure. A local function reaches itself as `this`. It reaches its siblings through fields of its class, which the block sets once, after the whole group is made and before the body runs. So recursion and mutual recursion need no mutable cell. After the checker passes a program, the code generator still refuses three forms the specification allows, each with its own message: own static parameters (R-304), two of one name (R-1203), and `atomic` (R-1204). A varargs local function stops at 'Can't compile VarArgs yet' against the compiler's prelude. It compiles with the one library (F-390).
- **Conditions:** The compiled path. The limits are the three refusals, plus varargs against the prelude.
- **Consequence:** Recursive and mutually recursive local functions may be used in compiled programs. Avoid the three refused forms. Use varargs only with `FORTRESS_LIBRARY=one`.
- **Evidence:** `compiler/codegen/CodeGen.java`; five plain compiled tests, the walk tests `tests/LocalFunction*Walk`, and three `XXX` tests.
- **Could not resolve:**
  - "after the whole group is made": slightly unclear. "The group" could be all local functions of the block, or one run of adjacent local function declarations.
  - "under the selection of the one library": unclear wording. I read it as "with `FORTRESS_LIBRARY=one`".

## F-325 "The code generator compiles a type assumption, `e asif T`, at a method call's receiver, at a call's dispatched arguments, and as a value"

- **Established:**
  - At a receiver, `(e asif T).m(args)` calls the body that `T` gives `m`, as a static method of `T`'s trait's `DefaultTraitMethods` class, with `self` first. This holds even where an object below overrides `m`. The exception is a method of a generic trait whose parameter has the trait's type parameter: there the code generator stops (R-1088).
  - If every dispatched argument is an assumption, the call runs the checker's resolved declaration with no dispatch.
  - If only some are, the case is a call of an overloaded function or operator declared in the same component. The call reaches the declarations at or below the resolved one that accept the assumed types at the assumed positions and are not excluded by the other arguments' static types. It then dispatches among them on the other arguments' run-time types, as walk does. One candidate gets a direct call. Otherwise it uses the resolved declaration's dispatch method, if that covers the same set, or a new dispatch method in a class `<component>$asif@<span>`.
  - Elsewhere an assumption is just the value, at `T`.
  - Refused partial forms: functional or dotted methods, overloaded methods with an assumed receiver too, or a functional method in their own dispatch (R-818); a generic declaration at or below the resolved one (R-1216); a generic method's assumed receiver, or an overloaded generic function (R-1217).
  - Under walk: an assumption stays on a bound value (R-919); a generic method on an assumed receiver stops (R-922); a binding takes an assumed tuple apart into plain elements; an overloaded method on an assumed receiver runs.
- **Conditions:** The compiled path, and same-component overloads only for partial assumptions. The walk behaviour is given separately.
- **Consequence:** Use `asif` on the compiled path in the forms listed. Avoid the refused forms. Do not rely on walk dropping an assumption at a binding.
- **Evidence:** Methods named in `CodeGen.java` and `OverloadSet.java`; six compiled tests and one walk test; three report sections.
- **Could not resolve:**
  - "dispatched arguments": slightly unclear. Given that `compiler.md` says a dotted call's receiver is not an argument, I read it as "the call's arguments, excluding a receiver".
  - "with a functional method in their own dispatch": unclear wording. I read it as "where the set of reached declarations includes a functional method", matching `compiler.md`'s fourth R-818 form.
  - "an assumption stays on a bound value (R-919)": the entry does not say whether this is wrong (a defect) or what the right behaviour is. The R- number suggests a gap, but a reader cannot tell what to expect.

## F-338 "The code generator compiles an object or trait whose first supertrait is an imported api's trait"

- **Established:** An object or trait whose first supertrait comes from an imported api compiles. This holds even where a later supertrait has a method of the same name. `dumpMethodChaining` reads the first supertrait's methods through `CodeGen.firstSupertraitMethods`, which labels each declaration with the trait's name as the `extends` clause spells it. `STypesUtil.allMethods` already gives that name (F-391), so this relabelling changes nothing. It was left in place as a worker's choice.
- **Conditions:** The compiled path; the first supertrait is from an imported api.
- **Consequence:** The form is safe to write. The relabelling in `firstSupertraitMethods` is redundant; whether a worker may remove it depends on what "a worker's choice" binds.
- **Evidence:** Test `compiler_tests/TraitTableApiTraitCompiled`; two report sections.
- **Could not resolve:**
  - "a worker's choice": what weight it carries is not defined.
  - "the trait's name as the extends clause writes it": unclear wording. It does not say what forms are in play (qualified `Api.T` versus bare `T`?).
  - The causal chain is missing. The title says the form compiles, but the body explains only that one step is a no-op. I infer it compiles because of F-391; the entry should say so.

## F-391 "The code generator gathers a trait's methods with entries that name each trait as the trait table finds it"

- **Established:** `STypesUtil.gatherMethods` labels a type's own declarations with the name the trait table was asked for. The arrow of a functional method compared by `OverloadingOracle.lteq` names its trait by the api of its self type (`nameBySelfType`). So methods of an imported api's trait are found by that api. As a result three things compile: an object's overload beside a method inherited from an api's trait, a call at an assumption of such a trait, and the one library's `Array1`. What such calls run, and where they stop, is in F-325. While the prelude exists, the trait table still searches "the prelude's four components" for a bare name that the component does not declare (a worker's choice). No compiled test reaches that search.
- **Conditions:** The compiled path. The prelude search lasts until the prelude is deleted.
- **Consequence:** Overloading or assuming at api traits works on the compiled path. The prelude fallback is untested.
- **Evidence:** Five tests; report sections including "The trait table's search by the prelude's names".
- **Could not resolve:**
  - "trait table": a concept I lack. It is not defined in the skill; `compiler.md` only quotes the message 'Not in the trait table'.
  - "the prelude's four components": this conflicts with the skill. `SKILL.md` and `compiler.md` say the prelude is three files (`CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra`). The fourth might be `CompilerSystem` or `AnyType`; the entry does not say.
  - "a worker's choice": what weight it carries is not defined.

## F-392 "The code generator compiles a generic method called on a receiver typed by a type variable"

- **Established:** When a generic method is called on a receiver whose type is a type variable, the code generator casts the receiver to the bound that declares or inherits the method, choosing the most specific bound if several do. The receiver object's own method runs. The bounds include `where`-clause bounds, among them the calling method's own `where` clause. That last case applies when the calling method has no static parameters of its own and its clause bounds the enclosing trait's or object's parameter. The checker refuses a call through a bound that is itself a type variable (R-1093, which covers the code generator side too).
- **Conditions:** Generic methods on type-variable receivers. Bounds that are other type variables are refused.
- **Consequence:** Write `F extends Gen`, not `F extends H` where `H extends Gen` (this matches `compiler.md`).
- **Evidence:** Test `compiler_tests/TypeVariableReceiverGenericMethod`; report section.
- **Could not resolve:**
  - "also that of the calling method where it has no static parameters of its own and the clause bounds its trait's or object's parameter": dense, but I resolved it as above.
  - Scope: the entry does not say whether non-generic methods on such receivers already worked or are out of scope.

## F-393 "The code generator keeps a local variable in its environment for the rest of its block only"

- **Established:** `CodeGen.forLocalVarDecl` adds a local variable's bindings to the environment of the declaration's body, which is the rest of its block, after the initializer. So a closure or task after an `if` arm or another nested block does not read a slot belonging to that nested block's bindings. This holds even when the later closure reuses the same name, whether as its own binding or as "a numeral's coercion parameter `r`". A task still captures that `r` but never reads it (R-983).
- **Conditions:** Compiled code; local variables in nested blocks.
- **Consequence:** Name reuse across sibling blocks is safe in compiled closures and tasks. R-983 remains: an unused capture.
- **Evidence:** Test `compiler_tests/BlockBindingScopeCompiled`; report section "The cause, by the bytecode".
- **Could not resolve:**
  - "a numeral's coercion parameter `r`": a concept I lack. I cannot tell which `r` this is (a parameter of a `coerce` declaration? a generated name?) or how a closure comes to use it.
  - "which a task still captures and never reads": ambiguous about whether this is harmless waste or can cause a fault.

## F-394 "The compiled checker checks the return type of a getter declared in a trait or an object against the getter that it keeps from being inherited"

- **Established:** The compiled checker treats a getter that hides an inherited getter like a method pair under the Return Type Rule: the new getter's return type must be a subtype of the inherited one's ('should be a subtype of the'). Each getter's receiver is read as the plain declaring type (P-146, P-157). So a narrowing getter below a self-typed trait compiles, and a widening one is refused, even when its return type is inferred. A dotted method redeclared narrower below a self-typed trait is refused, a departure from P-146 and P-157 (R-1094). Getters and dotted methods of object expressions are not checked (R-1097); the code generator rejects object expressions anyway (R-375). In the one library's fourteen components no getter widens: `NN32`'s `zero` and `one` and thirteen others answer their inherited types, so they add nothing to the distance or the checker count (F-53). Other components still have widening getters (R-1095).
- **Conditions:** The compiled checker; traits and objects, not object expressions.
- **Consequence:** A getter that hides an inherited one must not widen its return type. Narrowing is fine for getters, but not for dotted methods below a self-typed trait.
- **Evidence:** Three tests; the report and SKEPTIC sections.
- **Could not resolve:**
  - "At the same parameter types, a pair of getters is checked": unclear wording. A getter has no parameters besides its receiver, so it is unclear what "the same parameter types" constrains. Perhaps just the receiver?
  - "the getter that it keeps from being inherited": awkward, but I read it as "the inherited getter it hides".
  - "answer their inherited types": the entry does not say whether these fifteen declarations were edited to do so or always did.

## F-409 "A class that the code generator writes holds each method once by name and descriptor"

- **Established:** The code generator writes bridges, forwarders to inherited bodies, and dispatch methods among inherited declarations only where the class's own methods leave that name and descriptor free. A bridge that two parents both supply is written once. `CodeGenClassWriter` keeps a record and holds these methods until the end of the class. This follows `traits.tex` "Method Declarations": an own declaration replaces an inherited one at the same parameter types. A measurement found no duplicate method in the one library's 2,208 classes. Methods whose descriptors coincide only at an instance of a generic class are not caught.
- **Conditions:** Compiled classes. The gap is descriptors that become equal only at instantiation.
- **Consequence:** Duplicate-method class-format failures should not occur, except for the generic-instance case. The entry does not say what that failure looks like.
- **Evidence:** Five tests; the report section and its SKEPTIC.
- **Could not resolve:**
  - "R-?2": a placeholder row, which cannot be looked up.
  - "The rung's measure": "rung" is undefined, and so is how the 2,208-class measure was taken (no command).
  - "not caught": the result is not stated (a duplicate method? a `ClassFormatError` at load?).

## F-363 "On both paths, the math items that follow a primary apply in turn to the whole primary before them"

- **Established:**
  - On both paths, a superscript applies to the whole primary to its left when it follows a dotted access (`p.wq^T`, `B.n^2`, `B.f()^T`, `B.data[5]^2`) or a parenthesised call (`(f(x))^T`, `(f(x))!`).
  - A subscript is its own item with all its indices: `x[5]^2` = `(x[5])^2`, `m[3,7]^2`, `g[1][2]` = `(g[1])[2]`, and `x[5]k` = `(x[5]) k`.
  - `f(x)^T` and `f(x)^2` remain static errors on both paths, with the quoted messages.
  - `B.data^T.v` is a syntax error on both paths (R-1114).
  - `n^2!` applies `!` to the power. Walk refuses `a[1]^2!`, though it compiles (R-1163).
  - The parser treats a dotted primary as the front of the following math items, so a subscript, a parenthesised item, or a tight identifier after a dotted call parses. Only the subscript case is tested compiled.
  - The checker checks the remaining application at the expected type and rewrites subscripts as calls of the subscript operator. Walk evaluates a parenthesised operand as one expression and every index as `forSubscriptExpr` does.
- **Conditions:** Both paths, except the `a[1]^2!` difference. A tight identifier or parenthesised item after a dotted call is untested when compiled.
- **Consequence:** Model lines may write `p.wq^T x` and `(onehot(ks, 5))^T dx`. Programs for both paths may write `x[5]^2`, `g[1][2]`, `x[5]k` without parentheses. After a plain call, parenthesise first.
- **Evidence:** `parser/Expression.rats`, `Operators.scala`, `Evaluator.java`; eight tests; three report sections.
- **Could not resolve:**
  - "math item", "primary", "tight identifier" / "tightly juxtaposed": grammar concepts I lack, not defined in the skill. I inferred them from the examples.
  - "The checker checks the one application that the reassociation leaves": unclear wording. Which application is "the one" left is not said.
  - "For a single item the parser builds the node kind that the parenthesised spelling built": I resolved this as "same AST node as the parenthesised form", but it is unclear which "single item" means: one math item after the primary?
  - Many subjects in one entry (parse, postfix, checker, walk), which makes it hard to see which limit belongs to which claim.

## F-369 "A top-level tuple binding runs its right side once on both paths"

- **Established:**
  - A top-level `(a, b) = e` evaluates `e` once on both paths, and each name gets its element's type.
  - Compiled, `e` runs at the first read of any name, not at load (R-1011).
  - The checker types the rebuilt tuple from the checked elements. With only some names typed and `e` not a tuple expression of matching length, it re-checks `e` against the tuple of declared-or-element types. Local tuple bindings that mix typed and untyped names are treated the same way.
  - The code generator stores the value in a hidden class `<Component>$tuple$<first name>`, with one class per name, reading through the tuple's typed getter.
  - Wildcards bind nothing. An all-wildcard binding emits nothing and never runs `e` (a worker's choice).
  - A typed tuple binding over an `if` with tuple branches compiles.
  - Under walk (top level, or a field of an object or object expression): a tuple expression of matching length binds element by element. Anything else binds a temporary at the names' types, which each name reads through a `Local` or `Member` reference. Numerals convert to declared types. On a type mismatch the message names the temporary, not the name (a worker's choice). An array literal nested in a non-tuple right side at an array type is not built (R-1105).
- **Conditions:** Both paths, with the listed limits.
- **Consequence:** Model lines of this form compile as written. Programs for both paths may bind a call's tuple result directly to names.
- **Evidence:** Methods named in `Decls.scala`, `CodeGen.java` and `DesugarerVisitor.java`; ten tests; two reports.
- **Could not resolve:**
  - "a worker's choice" (twice): what weight it carries is not defined.
  - "the desugarer's own `Local` or `Member` reference": a concept I lack (node kinds?). It does not block the meaning.
  - The title says "runs its right side once", but an all-wildcard binding never runs it. The limit is stated in the body, but it contradicts the title.

## F-372 "The code generator writes each inherited method once into a trait's or an object's class, from the lowest type that declares it"

- **Established:** In a trait's or object's class, the code generator omits a declaration when a type strictly below the declaring type redeclares it at the same parameter types, ignoring `self`. Dispatch-method gathering still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations and does not depend on gathering order. The library's `MAX` pattern (`StandardMinMax`, `StandardTotalOrder` and a type below, P-47) now loads. A method in an imported api's trait without `abstract` counts as a body in that trait's class, so a trait that is not first in an `extends` clause still supplies its body (plain, generic and functional). Both readings are worker's choices. Departure: by `traits.tex`, an object reaching a method along two paths, one of which redeclares it, inherits both; the code generator writes only the lower one. The checker refuses that form where the traits are generic (R-1037). A functional method with `self` not first is written once, not again beside its dispatch method, so the class loads (F-399).
- **Conditions:** The compiled path. The two-path case departs from the specification's text.
- **Consequence:** Forms like the `MAX` pattern and non-first api traits compile. Do not assert the two-path diamond's behaviour as specified (this matches `compiler.md`'s note on R-1037).
- **Evidence:** Four tests; the report section.
- **Could not resolve:**
  - "Both readings ... are a worker's choice": the weight is undefined. This matters more here because the first reading departs from the specification's text, and a reader cannot tell whether a later worker should hold to it or raise it with the curator.
  - "self apart": I read it as "ignoring the `self` parameter", but that is not certain.
  - "the library's shape of P-47": P-47 was not readable. The shape is only partly described.

## F-378 "A compiled method passes a parameter of a declared tuple type as the tuple's elements"

- **Established:** A parameter of declared tuple type becomes one JVM parameter per element. A parameter whose declared type is a type parameter is one boxed JVM parameter at every instance, tuples included. The code generator writes a boxed-signature method that unpacks the tuple and calls the element-wise body. In a class instantiated at a tuple, the class loader adds, beside each method whose template parameter becomes that tuple, an element-wise variant. A dotted call passes the tuple boxed where the receiver's type has only type-parameter declarations. So the shape of the one library's rank-2 and rank-3 arrays compiles and runs against the prelude. Still failing: R-1054, R-1055, R-1056, and R-1171 (a pair subscript `w[i,j]` against the one library on an object below `Matrix`).
- **Conditions:** The compiled path, with the four failing forms.
- **Consequence:** Avoid the four forms (`compiler.md` gives workarounds for three of them). In a `VerifyError`, expect tuple elements listed as separate parameters.
- **Evidence:** Test `compiler_tests/TupleIndexMethodCompiled.test`; the report section.
- **Could not resolve:**
  - "where the one library's matrices stop first with the verifier on": mildly unclear. I read it as "the matrices hit R-1054 before anything else when bytecode verification is on".

## F-399 "The dispatch method of a trait's or an object's functional method reads each argument at its own local"

- **Established:** A functional method's dispatch method is an instance method of the receiver's class, with `self` in local 0 and the other arguments in order after it. `OverloadSet.argumentLocal` (overridden in `ForTraitOrObject`) shifts an argument that comes before `self`'s position up by one local, for both type tests and casts. A call reaches the dispatch method when the declaration chosen at top level has a more specific one below it in the type. Otherwise the call goes straight to the exact-signature body. Two forms fail first elsewhere: a generic functional method overloaded beside a plain one (R-724), and a generic functional method with `self` not first (R-594).
- **Conditions:** The compiled path; non-generic functional methods.
- **Consequence:** An object or trait may overload an inherited functional method with `self` in any position.
- **Evidence:** Four tests; the report section.
- **Could not resolve:** nothing.

## F-400 "The code generator compiles the modifier `override` by the checker's table of what an override keeps from being inherited"

- **Established:** A class holds the `override` method. At each hidden declaration's JVM signature it also holds a bridge that runs the override, so nothing runs the hidden declaration. A dispatch method over the override and the same-named declarations it does not override is still written. The code generator refuses an override of, or by, a method with its own static parameters (R-1230), and one in a generic type whose parameter types name a static parameter (R-1106). Under walk, an object's override hides every inherited declaration of its name (R-1109).
- **Conditions:** The compiled path, with no static parameters involved.
- **Consequence:** A valid `override` may be written in compiled code wherever no static parameter is involved. The checker's refusals are in F-88. Expect walk to hide more than it should.
- **Evidence:** Methods named in `STypesUtil` and `CodeGen`; two tests; the report section.
- **Could not resolve:**
  - "the checker's table of what an override keeps from being inherited": slightly unclear. I take it to be what `STypesUtil.overriddenNotProvided` computes, but the entry does not say "table" means that.

## F-406 "The code generator compiles two calls on a class's members"

- **Established:** The two calls are a setter call and a call that the checker leaves with several declarations.
  - The desugarer turns `c.t := v` into the dotted call `c.t(v)`, which carries no arrow type. The code generator passes `v` at the setter's parameter type at the receiver's instance (`setterParamType`). This also works on a receiver whose type is a type variable whose bounds hold the setter (F-377).
  - Where the checker leaves several declarations, the code generator writes the overload method the call names (`for_RewriteFnOverloadDecl`). Where the call's arrow differs from the principal member's, it adds a forwarding method at the call's signature (`forwardToPrincipal`).
  - The following now compile: `c.t := High`, `s.r := self` at a type listed in a `comprises` clause, `num(R)` beside a trait's `num(self)`, and coercion-versus-exact overloads. `FortressLibrary` holds the overload methods `numerator{...}` and `denominator{...}`.
  - The checker accepts a comprised object's functional method with a return type narrower than its trait's (F-408).
- **Conditions:** The compiled path.
- **Consequence:** These forms may be written in compiled code.
- **Evidence:** Four tests; report sections; one test and report for F-408.
- **Could not resolve:**
  - "which carries no arrow, the type that the checker gives every other call": unclear wording. I read it as "carries no arrow type, unlike every other call, which the checker gives an arrow".
  - "cast below self's trait where it has self's type": unclear wording. I cannot tell what is cast to what, or when.
  - "its set split with its principal member": a concept I lack. "Principal member" and how the set is "split" are not defined.
  - "the batch plan's default (fork M2)": undefined. "Batch plan" and "fork M2" are unknown outside the record. "the forwarder a worker's choice": the weight is undefined.

## F-414 "The compiled path loads an object whose `extends` clause names one trait twice"

- **Established:** `object Twice extends { Tr, Tr }` loads as a `Tr`: the code generator drops the repeated name and keeps the first. Separately, a compiled local `var` of tuple type (`var m: (Wide, ZZ32)`) holds an assigned tuple and reads it back.
- **Conditions:** The compiled path.
- **Consequence:** Both forms are safe in compiled code.
- **Evidence:** Tests `compiler_tests/DuplicateExtendsEntry` and `TupleLocalVarCompiled`; the report section.
- **Could not resolve:** nothing blocks the meaning. The tuple `var` claim is a second subject that the title does not cover (`records.md`: one subject per entry).

## F-368 "Under walk a top-level array literal with a declared type is built into the library array of that type"

- **Established:** Under walk, a top-level array literal with a declared type becomes a library array of that type in the variable's cell. For an immutable variable it is built when the cell is first forced (`LazilyEvaluatedCell.getValueNull`), so readers above the declaration, importers, and `forVarDecl4`'s type check all see it. For a `var`, `BuildEnvironments.forVarDecl4` builds it. Both use `LHSEvaluator.topLevelArray`, which runs the same code as a block (`libraryArray`). The declared size is checked at the top level and in blocks, with one message. Object fields use the same code. Such a line does not compile, since the code generator has no case for array literals. An untyped top-level literal "stays a paste" (R-49). A `var` bound in a block to a literal is mutable. A literal assigned to a variable is not built (R-1025).
- **Conditions:** Walk only.
- **Consequence:** Under walk, a model table may be written as `shp: ZZ32[9] = [...]`. Not for compiled programs.
- **Evidence:** Methods named in the interpreter; five walk tests; the report section.
- **Could not resolve:**
  - "R-?3": a placeholder row, which cannot be looked up. `compiler.md` lists the array literal wall without a row.
  - "stays a paste": unclear wording, or a concept I lack. I cannot tell what an untyped top-level array literal does under walk.
  - **Conflict with the skill:** the entry says "a `var` bound in a block to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`)". `interpreter.md` says "A `var` declared in a block with an array type and bound to an array literal ... is immutable: 'Cannot assign to immutable t' (ledger R-1024)". One of the two is stale, and I could not check which.

## F-181 "The code generator compiles a function, method, object or trait declaration that carries a `where` clause in its own header"

- **Established:** A `where` clause in a declaration's own header compiles to nothing; its constraints are the checker's job. Other points in the entry:
  - Every function or method with a contract is refused (R-701). Trait and object contracts are dropped by the disambiguator (R-781).
  - F-255 covers `where` clauses on `extends` entries.
  - An array comprehension also has no code-generator case (in addition to `compiler.md`'s list).
  - A trait whose `comprises` clause lists a type at a `where`-clause size (`NatParam`) compiles, but a call that "opens its value to the size" dies at load (R-1173).
  - A member whose body comes from a generic type that such a clause lists compiles through "the kind environment" (F-384).
  - A function's or method's own clause that introduces a `where`-clause variable compiles, but the call dies (R-867).
- **Conditions:** The compiled path.
- **Consequence:** `where` clauses are free on the compiled path. Avoid contracts, array comprehensions, size-opening calls, and calls of functions that introduce `where` variables.
- **Evidence:** Five plain tests, one `XXX` test and two `XXX` pairs; the report sections.
- **Could not resolve:**
  - "a call that opens its value to the size": unclear wording. `compiler.md` lets me read it as "passes a value of such a trait where a listed type is expected", but the entry alone does not say that.
  - "the kind environment": a concept I lack, not in the skill.
  - The entry mixes subjects (contracts, array comprehensions, `comprises` sizes) under a `where`-clause title.

## F-362 "Two operator forms parse on both paths"

- **Established:** The signs `∑` (U+2211) and `∏` (U+220F) parse as `SUM` and `PROD`, both in reductions and in operator declarations, and never as an `Op`. So a program's `opr ∑` declares `BIG +`. An infix or postfix use of either sign is a syntax error, and so is `opr ∑` in an import list (R-42). An api can declare `opr (x: T)^T` and the other postfix exponent operators, as a component can. C4 uses both: `MicroGptFlat.fss` writes `∑`, and `FlatArrays.fsi` declares `^T`. No test applies `∑` to an array, but two model sums do, and the quick check passes under walk.
- **Conditions:** Both paths parse these forms. The array use is checked only by the model under walk.
- **Consequence:** Model lines may write `∑` for `SUM`, and helper apis may declare `^T`.
- **Evidence:** Four tests; the report sections.
- **Could not resolve:**
  - "So a program's own `opr ∑` declares `BIG +`": a language concept I lack. The skill does not say that `SUM` is the big operator of `+` (`BIG +`), so the "so" does not follow for me.
  - "are no `Op` anywhere": unclear. I take `Op` to be the syntax-tree node for an operator name, but that is not confirmed.

## (unnumbered) "After an edit of a parser grammar, the build regenerates the two tracked parsers"

- **Established:** After a grammar edit, the build regenerates `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`, which are tracked in git. A grammar edit's commit includes them (a worker's choice). The reason given: the build decides by file dates, so a fresh checkout would otherwise run the stale committed parser.
- **Conditions:** Any edit of a `.rats` grammar.
- **Consequence:** Commit the two regenerated parsers with the grammar edit.
- **Evidence:** Observed at the grammar edit reported in `rung-parser-declarations/REPORT.md` ("Points to report reached", item 7). That item also names an earlier commit that did the same.
- **Could not resolve:**
  - The entry has no number, so it cannot be cited or queried.
  - "a worker's choice": its weight is undefined. Whether committing the regenerated parsers is required of later workers, or just one worker's practice, cannot be told.

## F-416 "The front end checks each member in the scope that declares it"

- **Established:** The front end checks each member in the scope that declares it:
  - An object expression's getter at the end of a `do` block is checked as the object's getter, not as a local function. Its fields are its own names, so two object expressions may each declare `data` beside a top-level `data`.
  - Members of an object declaration that follow a method whose body is an object expression are still checked as the object's.
  - An object expression in a trait's method may declare a `var` field.
  - A local function after a nested block is checked as a local function, so `private f()` there is refused.
  - Also: under walk, `x APPROX y` with `APPROX` undeclared is refused at load ('Operator APPROX is not defined.'), matching the compiled path.
  - Also: `RatsUtil.getTempDir`'s `fortress<random>rats` folder is deleted by a shutdown hook, so only a JVM killed without hooks (`timeout -k`) leaves one behind.
- **Conditions:** The front end, shared by both paths. The `APPROX` point is walk; the temp folder point concerns JVM kills.
- **Consequence:** Object expression members may reuse top-level names. Stray `fortress*rats` folders come from killed JVMs.
- **Evidence:** Five front-end tests, one walk test, and one JUnit test; the report and SKEPTIC sections.
- **Could not resolve:**
  - "the chain operator" (for `APPROX`): a concept I lack. Why `APPROX` is a chain operator, and whether the refusal is specific to chained comparisons, is not said.
  - The entry holds three unrelated subjects (member scoping, an undeclared operator under walk, a temp folder), contrary to `records.md`'s one subject per entry.

## (unnumbered) "The front end accepts a `dim` declaration without its `default` clause"

- **Established:** `dim Length` with no `default` clause parses, and walk loads it with no default unit. The compiled checker refuses every `dim` (R-26: dimensions and units are not built).
- **Conditions:** Walk loads it; the compiled path refuses it.
- **Consequence:** `dim` without `default` works only under walk. Dimensions are unbuilt (`SKILL.md`).
- **Evidence:** Test `tests/DimWithoutDefaultWalk.fss`; the report section.
- **Could not resolve:** the entry has no number, so it cannot be cited or queried. Otherwise clear.
