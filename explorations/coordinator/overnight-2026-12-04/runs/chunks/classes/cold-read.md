# Cold read: `runs/chunks/classes/clean.txt`

What I read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and these parts of its `references/`: `compiler.md`, `interpreter.md`, `library.md`, `records.md`, `tests-writing.md`, the start of `build-and-caches.md`, and the generated-sources part of `toolchain.md`, plus greps of the other permitted parts. I read nothing else.

All 28 entries are facts. Two have no number: line 26 (the parser regeneration) and line 28 (`dim`).

## Terms that recur, settled once here

- `F-n`, `P-n`, `R-n` mean a FACTS entry, a POSITIONS entry (a curator decision) and a gap-ledger row (`records.md`). Where an entry's meaning depends on what a cited P or R says, I flag it under that entry.
- **rung**: the skill does not define it. From the paths `explorations/compile-ladder/rung-*` I read it as one unit of work on the compile ladder. That reading is enough where the word only names where a measurement came from.
- **a worker's choice**: I read it as a choice an earlier worker made with no curator decision behind it (`exploring.md`, "The choices that are yours"). **Not settled:** may a later worker change it freely, or must it treat the choice as fixed? It comes up in F-338, F-369, F-372, F-391 and F-406.
- **`R-?1`, `R-?2`, `R-?3`**: placeholders for ledger rows that have no number yet. No reader can look them up.
- **walk, compiled path, the one library, prelude, switch-over, `XXX` test, distance stage, C4, model line**: the skill defines all of these.

---

## F-22: a component named differently from the api it exports is not found

- **Established:** The specification says an import of an api resolves to any component that exports it. The tree looks for the component only under the api's own name (`Linker.whoIsImplementingMyAPI`). The one exception is a user mapping the api to its component by hand with LinkShell's `alink` or `clink`. So `fortress link` and walk refuse such a program. Files compiled one by one, without `fortress link`, compile but fail at run time. The reason: generated code names a reference to the exported declaration after the api, but names the class that declares it after the component. This holds for an exported function and an exported variable alike.
- **Conditions:** Holds whenever the exporting component's name differs from the api's name, on both paths. The hand mapping is the only exception given.
- **Consequence:** Name each component after the api it exports. This matches the trap in `compiler.md`. The fix belongs in the component repository's lookup: it must find the component that exports an api. The fix turns `compiler_tests/XXXExportVarRungXLinked.test` red, and that test is then promoted.
- **Evidence:** `Specification/basic/components/overview.tex`; `Linker.whoIsImplementingMyAPI`; the expected failure `compiler_tests/XXXExportVarRungXLinked.test`; a report section.
- **Could not resolve:**
  - "(R-320, the messages and the workaround)": the entry gives neither the messages nor the workaround. I cannot tell whether "the workaround" means the `alink`/`clink` mapping or something else. A worker who meets the error has no message text here to recognise it by. *(The entry depends on the row for this.)*
  - "LinkShell's `alink` or `clink`": I do not know what LinkShell is (a class, an interactive shell, a `fortress` command) or how a user runs these. *(Missing concept: the skill does not cover it.)*
  - "the component repository's": I read it as the compiled path's store of components (`compiler.md`, "Natives"). The skill never uses this phrase, and the entry does not say whether walk uses the same lookup. *(Mild.)*
  - "walk refuse the program before any code is generated": walk generates no code, so I read this as "refuses at load". *(Mild wording.)*

## F-23: a comment after a declaration joins its source span

- **Established:** The parser's `createSpan` steps back over spaces only when it closes a declaration's span. So a comment after a declaration that ends in an expression or a type falls inside that declaration's span. It also falls inside the unambiguous name derived from the span. A declaration that ends in `end` is not affected.
- **Conditions:** Applies to declarations whose last element is an expression or a type, followed by a comment. The productions that take the comment in were not traced, so the exact set of affected declarations is not known.
- **Consequence:** An edit to the library that changes only comments can change the syntax tree. Before comparing parse trees or diagnostics across such an edit, map their positions back to the lines before the edit.
- **Evidence:** Observed by a rung's probe. The entry names no test, command or output.
- **Could not resolve:**
  - "the unambiguous name that the parser derives from it": the skill repeats this phrase (`library.md`, "Editing") but never says what an unambiguous name is or what reads it. So I cannot tell how far the change spreads, for example into a diagnostic, a generated class name or a cache entry. *(Missing concept.)*
  - "(R-359, the defect and its example)": the example is only in the row. *(Depends on the row.)*
  - The fact cannot be checked again from the entry alone: it names no test and no command. `records.md` asks for one or the other.

## F-39: an operator static argument is substituted

- **Established:** A static parameter can have the kind `opr`, as in `object Op[\opr ODOT\]() end`. The specification and walk substitute the actual operator into the methods of the trait or object that declares the parameter.
  - On the compiled path, the operator's name appears only in the name of the instantiation's class. No code reads it at run time. Unlike a type or a size, the operator has no run-time descriptor (P-41).
  - When no static argument is left after the `opr` ones, `MethodInstantiater.rttiReference` reads the singleton of the RTTI class. So compiled `Op[\+\]()` prints `Op[\+\]`, as walk does.
  - The compiled checker's abstract-method check does not substitute the operator (F-267).
  - The one library has no live `opr` static parameter: `FortressLibrary`'s two, in `embiggen` and `Monoid`, are inside comments. Only tests declare one.
  - Walk dies on an object whose `opr` parameter names the object's own operator method. The compiled path runs that program (R-1157).
- **Conditions:** The specification and walk substitute. The compiled path's support is only what is described above. There are two known gaps: the checker's abstract-method check, and walk's self-named method.
- **Consequence:** The entry states none; this is my inference. Programs may use `opr` static parameters. The compiled runtime needs no descriptor for them. The one library does not depend on them, so a change here reaches only tests.
- **Evidence:** `compiler_tests/OprParamOnlyObjectCompiled`; sections 2 and 3 of a report.
- **Could not resolve:**
  - The title says the instantiation substitutes the operator "on both paths". The body says so only for the specification and walk. For the compiled path it says the name is carried only in the class name and "no code reads it at run time". This can be read two ways:
    - (a) the compiled path does substitute the operator into method bodies, when it compiles or loads the class, taking it from the class name;
    - (b) it does not substitute into bodies at all, and only the printed name agrees.
    
    This is the entry's main claim, and the wording leaves it open.
  - "(P-41)": I cannot tell what the curator decided: whether having no descriptor is a decision, an accepted gap, or a change still to come. *(Depends on the cited position.)*
  - "the singleton of the RTTI class": the skill does not define RTTI; it only names `RTTIsize.of`. I read it as the run-time type object of the instantiation. *(Concept only partly available.)*
  - "an object whose `opr` parameter names its own operator method": I read it as an object that declares a method named by its `opr` parameter, such as `opr ODOT(...)`. The entry gives no example. *(Mild.)*

## F-88: what a type provides, and what an `override` overrides, in the compiled checker

- **Established:** The compiled checker computes what a type provides by the traits chapter's inheritance. A type provides its own methods and those of its immediate supertypes, minus any that its own declarations override or repeat at the same parameter types. So an object below a trait that redeclares an inherited method `abstract` must define that method. The checker also checks an overriding declaration's return type against the one it overrides.
  - It refuses an `override` that is in no overriding pair of `STypesUtil.providedAndOverridden`, as the specification and walk do. The message is 'Invalid override of f in object B: ... has the modifier override and does not override any inherited declaration.'
  - It wrongly refuses an `override` of a declaration inherited under a conditional extension; walk runs that program (R-1107).
  - It does not check an `override` inside an object expression (R-1108).
  - The code generator reads `override` the same way (F-400).
- **Conditions:** Compiled checker only. Object expressions are not checked. The conditional-extension case is a known false refusal.
- **Consequence:** Write `override` only where it overrides an inherited declaration. Define every method that a supertrait redeclares `abstract`. Keep an overriding return type compatible with the overridden one.
- **Evidence:** `scala_src/typechecker/OverloadingChecker.scala`; `compiler_tests/Override*` and `XXXOverrideNothingCompiled`; two report sections.
- **Could not resolve:**
  - "equal parameter types included" can be read two ways:
    - (a) a declaration at the inherited declaration's own parameter types counts as an overriding pair, so `override` there is accepted;
    - (b) the refusal also covers that case: an `override` at equal parameter types overrides nothing and is refused.
    
    The title's "overrides or repeats in its parameter types" treats overriding and repeating as different things. `interpreter.md` says that for walk "An `override` at an inherited declaration's own parameter types overrides nothing". Both point to (b), yet "included" reads more naturally as (a). This decides whether a worker may write `override` on a redeclaration with the same signature. *(Unclear wording.)*
  - "its immediate supertypes'": only the supertypes' own methods, or everything they provide, transitively? I read it as the latter. *(Mild.)*
  - "overrides a declaration inherited under a conditional extension only by the clause's bound": this can be read two ways. Either the `override` overrides the inherited declaration only once the `where` clause's bound is taken into account, or the declaration is inherited only because of the bound. The entry gives no example. *(Unclear wording.)*
  - "the traits chapter": I read it as `Specification/basic/traits.tex`, which F-409 names. *(Mild.)*

## F-226: renaming an inherited method's own static parameters apart

- **Established:** Before the compiled checker uses an inherited method's own static parameters, it renames any that clash. In the overloading check, it renames them away from the static parameters of the inheriting trait or object. At a call, it renames them away from the receiver's static arguments.
  - At a call, `commonInheritedMethods` instantiates each inherited method at the receiver's static arguments for the trait that declares the method. First, it renames each of the method's own parameters whose name those arguments mention to `name$i`, where `i` is the smallest positive integer that gives an unused name. The checker's messages print that form.
  - The same function builds the methods that a trait's body sees. So a bare-name call of an inherited method inside a trait is renamed the same way.
  - Example: `Generator.generate[\R\]`, inherited by `PossibleReductionPair[\R\]`, keeps its own `R`.
- **Conditions:** Compiled checker only. Applies when a name clashes.
- **Consequence:** A method and its inheriting type may reuse one static-parameter name. A checker message that shows `R$1` means the method's renamed parameter.
- **Evidence:** `scala_src/useful/STypesUtil.scala`; three gated tests; two report sections.
- **Could not resolve:** Nothing that blocks. "an unused name": unused within what? The arguments, the method or the whole type? *(Mild.)*

## F-267: the compiled checker refuses an object that defines an `opr`-named abstract method

- **Established:** The compiled checker refuses a valid program. A trait declares an abstract method named by an operator static parameter, such as `ODOT`. An object below it defines that method under the real operator's name, such as `opr +`. The checker refuses the object, even at a single instantiation. The specification and walk substitute the operator, so the object does define the method.
  - Cause: `AbstractMethodChecker.checkObjectDeclaration` matches an inherited abstract method to a concrete one by name, and `STypesUtil.gatherMethods` keys inherited methods by their declared name. So the operator argument never gets into the name.
  - The check runs on object declarations and object expressions only.
- **Conditions:** Compiled checker; objects and object expressions.
- **Consequence:** Avoid this form on the compiled path. No test holds the defect, so a fix starts by writing one. The fix belongs in the name matching, which must substitute the `opr` argument.
- **Evidence:** Code read at "the base"; observed once by two probes that were not kept. There is no test.
- **Could not resolve:**
  - "R-?1": a placeholder row. "The defect and its message" are only there, so the refusal's message text is not available. *(Cannot be resolved.)*
  - "read in the code at the base": the skill defines the base as the commit that *your* work starts from. In a record entry, I cannot tell which commit is meant. *(Unclear wording.)*
  - "even at one instantiation": I read it as "even when the object extends the trait at a single instantiation, so no ambiguity could justify the refusal". *(Mild.)*

## F-320: local functions compiled as closures

- **Established:** The code generator compiles each local function of a block as a closure class, made as a function expression's would be. Each is bound under its name in the block's environment, and both calls and uses as a value go through the closure.
  - A group of local functions can be recursive and mutually recursive without a mutable cell. Each function reaches itself as its own `this`. It reaches each sibling through a field of its class, which the block sets once, after all the group's closures exist and before the block's body runs.
  - After the checker accepts the program, the code generator refuses three forms that the specification allows, each with its own message: a local function with its own static parameters (R-304), two of one name in a block (R-1203), and one with the `atomic` modifier (R-1204).
  - A varargs local function stops at 'Can't compile VarArgs yet' against the prelude, which declares no `ImmutableArray`. With the one library selected it compiles (F-390).
- **Conditions:** Compiled path. For varargs, the result depends on which library is in use.
- **Consequence:** Compiled programs may use local functions, recursive and mutually recursive ones included. Avoid the three refused forms, whose messages are in `compiler.md`. Use a varargs local function only under `FORTRESS_LIBRARY=one`.
- **Evidence:** `compiler/codegen/CodeGen.java`; five gated tests, their `tests/LocalFunction*Walk` counterparts and three `XXX` tests; a report.
- **Could not resolve:**
  - "their `tests/LocalFunction*Walk` guards": the skill does not define "guard". I read it as walk tests of the same programs, which keep walk's behaviour fixed. *(Mild wording.)*
  - "the group recursive and mutually recursive without a mutable cell": the title leaves out a verb. I read it as "the group [being] recursive ...". *(Mild.)*
  - "the selection of the one library": I read it as `FORTRESS_LIBRARY=one`. *(Mild.)*

## F-325: compiling a type assumption `e asif T`

- **Established:** The code generator compiles `e asif T` in three places.
  1. **At a dotted call's receiver.** `(e asif T).m(args)` calls the body that `T` gives `m`, as a static method of `T`'s trait's `DefaultTraitMethods` class, with `self` first. A call at an assumption of a trait runs the trait's body even where an object below overrides it (`CodeGen.hasBodyInItsTrait`). The exception is a method of a generic trait whose parameter has the trait's type parameter: there the code generator stops (R-1088).
  2. **At a call's dispatched arguments.**
     - If every dispatched argument is an assumption, the call runs the declaration that the checker resolved, with no dispatch.
     - If only some are, and the call is of an overloaded function or operator declared in the call's own component, the call considers each declaration at or below the resolved one that accepts the assumed type at each assumed argument and that the other arguments' static types do not exclude. It dispatches among these on the other arguments' run-time types, as walk does.
     - If one declaration is reached, it gets a direct call. Otherwise the call uses the resolved declaration's dispatch method where that method holds the same declarations, or else a dispatch method of their own in a class `<component>$asif@<span>`.
  3. **Everywhere else**, the assumption is the value at `T`.
  
  Partial-assumption calls that stay refused:
  - calls of a functional or dotted method, calls with an assumed receiver, and calls with a functional method in their own dispatch (R-818);
  - calls where a declaration at or below the resolved one is generic (R-1216);
  - a generic method's assumed receiver, and an overloaded generic function (R-1217).
  
  Under walk:
  - an assumption stays on a bound value (R-919);
  - a generic method on an assumed receiver stops (R-922);
  - a binding takes a tuple under an assumption apart into plain elements;
  - an overloaded method on an assumed receiver runs.
- **Conditions:** As listed above, per path.
- **Consequence:** These are the `asif` forms that a compiled program may use. A worker avoids the refused forms, which are also listed with their messages in `compiler.md`.
- **Evidence:** In `CodeGen.java`: `forAsIfExpr`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall`. In `OverloadSet.java`: `membersUnderAssumptions`, `generateDispatchAmong`. Six tests; three report sections.
- **Could not resolve:**
  - The receiver paragraph says such a call runs `T`'s body, yet the refused list includes partial calls "with an assumed receiver". The entry does not say when an assumed-receiver call compiles and when it is refused. `compiler.md` gives the condition: it compiles when every argument is an assumption or `T` has one method `m`. The entry does not. *(Unclear wording.)*
  - The refused list reads as exhaustive. `compiler.md` also refuses a partial assumption at a call of an overloaded function of *another* component ('Can't compile a type assumption at a call of an overloaded function of another component yet'). The entry's "declared in the call's own component" implies that refusal, but the list does not name it. I cannot tell whether the refusal still holds. *(Unclear wording.)*
  - "Elsewhere the assumption is the value at `T`": `compiler.md` says "as the value of `e`". This could mean the value of `e`, statically typed `T`, or a value converted to `T`. I read it as the former. *(Mild.)*
  - "Under walk an assumption stays on a bound value (R-919)": I read it as a walk defect, where `x = e asif T` keeps the assumption on `x`. Only the row number implies it is a defect. *(Mild.)*
  - "`DefaultTraitMethods` class": the skill does not cover it. I read it as the JVM class that holds a trait's bodies as static methods. *(Mild concept.)*

## F-338: first supertrait from an imported api

- **Established:** The code generator compiles an object or trait whose first supertrait is a trait of an imported api, also where a later supertrait gives a method of the same name. `dumpMethodChaining` reads the first supertrait's methods through `CodeGen.firstSupertraitMethods`. That function labels each of the supertrait's own declarations with the trait's name as the `extends` clause writes it. `STypesUtil.allMethods` already gives them that name (F-391), so this relabelling changes no entry. It was left in place as a worker's choice.
- **Conditions:** Compiled path.
- **Consequence:** Such programs compile. The relabelling in `firstSupertraitMethods` is redundant code.
- **Evidence:** The test `TraitTableApiTraitCompiled` (no folder given; probably `compiler_tests/`); report sections 1, 2 and 6.
- **Could not resolve:**
  - "a worker's choice" to keep the redundant renaming: may a later worker remove it? The entry does not say.
  - Why the *first* supertrait is special, and what `dumpMethodChaining` chains, are not explained. The skill never describes "method chaining". *(Missing concept; the fact itself does not depend on it.)*

## F-391: a trait's methods named by the trait table's lookup name

- **Established:** When the code generator gathers a trait's methods, each entry names its trait by the name that the trait table was asked for. So a method of a trait from an imported api is found under the api's name.
  - `STypesUtil.gatherMethods` does this for a type's own declarations. For a functional method, the "special arrow" names its trait with the api of its self type (`STypesUtil.nameBySelfType`).
  - As a result, three things compile: an object's overload beside a method inherited from an api's trait; a call at an assumption of such a trait (what it runs, and where it stops, is in F-325); and the one library's `Array1`.
  - The trait table's search by the prelude's names stays until the prelude goes, as a worker's choice. No compiled test reaches it.
- **Conditions:** Compiled path.
- **Consequence:** Api traits' methods resolve under their api names. The search by prelude names is left alone until the switch-over.
- **Evidence:** Five tests; two report sections.
- **Could not resolve:**
  - "the trait table": the skill does not define it; it appears only in the message 'Not in the trait table: CompilerLibrary.Array2'. I read it as a lookup from names to traits. *(Missing concept.)*
  - "the special arrow of a functional method": the skill never mentions it, and I cannot tell what it is. *(Missing concept.)*
  - "The trait table's search by the prelude's names stays until the prelude goes": I cannot tell what this search is (a fallback lookup under prelude names?) or why it must stay, given that no compiled test reaches it. *(Unclear wording.)*
  - "a worker's choice": see the note on recurring terms at the top.

## F-392: a generic method called on a receiver typed by a type variable

- **Established:** The code generator casts the receiver to the bound of the type variable that declares or inherits the method, choosing the most specific bound where several do. The receiver object's own method runs. The bounds considered include a `where` clause's. They also include the calling method's own `where` clause, where that method has no static parameters of its own and the clause bounds its trait's or object's parameter. The checker refuses a call through a bound that is itself another type variable (R-1093, which also records the code generator's side).
- **Conditions:** Compiled path.
- **Consequence:** Bound the type variable directly by a trait, as `F extends Gen` (`compiler.md`), not by another type variable.
- **Evidence:** `compiler_tests/TypeVariableReceiverGenericMethod`; a report.
- **Could not resolve:**
  - The calling method's `where` clause counts "where it has no static parameters of its own". That implies the clause does not count when the method has its own static parameters, but the entry does not say so. *(Mild wording.)*
  - "the most specific where several do": the entry does not say what happens when no single bound is most specific. *(Mild.)*

## F-393: a local variable is in scope for the rest of its block only

- **Established:** `CodeGen.forLocalVarDecl` adds a declaration's bindings to the environment of its body, which is the rest of the block, after the initializer. So a closure or task made after an `if` arm or another nested block reads no JVM local slot of that nested block's bindings. This holds also where the later closure uses the same name, either as its own binding or as a numeral's coercion parameter `r`.
- **Conditions:** Compiled path.
- **Consequence:** A closure that reuses a name declared in an earlier nested block compiles correctly.
- **Evidence:** `compiler_tests/BlockBindingScopeCompiled`; a report.
- **Could not resolve:**
  - "a numeral's coercion parameter `r`": I cannot tell where a parameter named `r` comes from, for example a library `coerce` declaration or a generated closure. The skill parts I may read do not cover it. *(Missing concept.)*
  - "(R-983)": the entry does not say whether this row is the defect that is now fixed or one still open. "This holds also" reads as fixed. *(Unclear wording.)*

## F-394: getter return types checked against the inherited getter

- **Established:** The compiled checker checks a getter declared in a trait or object against the inherited getter that it hides. It uses the Return Type Rule, as for a pair of methods (message: 'should be a subtype of the'), and reads each getter's receiver as the plain type that declares it (P-146, P-157). So a narrowing getter below a self-typed trait compiles. A widening one is refused, also when its return type is inferred.
  - A dotted method redeclared below a self-typed trait is refused where it narrows. This departs from P-146 and P-157 (R-1094).
  - An object expression's getter or dotted method is not checked this way (R-1097). The code generator then stops at 'Can't compile ObjectExpr' (R-375), so no compiled program reaches it.
  - No getter widens in the one library's fourteen components. `NN32`'s `zero` and `one`, and thirteen more getter declarations, now answer their inherited types, so they add nothing to the distance (F-53). Other components of the one library still hold some (R-1095).
- **Conditions:** Compiled checker. Object expressions are not checked.
- **Consequence:** A getter's return type must equal the inherited one or be narrower. A dotted method below a self-typed trait must keep the same type, because of the defect. Check object-expression getters by hand.
- **Evidence:** Three tests; a report section and a skeptic review's section.
- **Could not resolve:**
  - "(P-146, P-157)": cited for reading the receiver as the plain declaring type. `compiler.md` cites P-157 for something else: the meet of a static parameter's bounds in the exclusion test. I cannot tell what either position decides here, or exactly how the dotted-method refusal departs from them. *(Depends on the cited positions.)*
  - "At the same parameter types": a getter has no parameter except its receiver, so I cannot tell what this condition excludes. *(Mild.)*
  - "the distance (F-53)": I read it as the distance stage's error count. *(Mild.)*

## F-409: each method written once per class

- **Established:** A class that the code generator writes holds each method once by name and JVM descriptor. A bridge, a forwarder to an inherited body, or a dispatch method among inherited declarations is written only where the class's own methods leave that name and descriptor free. A bridge that two parents both give is written once. The class writer keeps the record and holds those methods back until the class's end (`compiler/codegen/CodeGenClassWriter.java`). This follows the traits chapter, "Method Declarations": a type's own declaration replaces an inherited one at the same parameter types. The measurement found no duplicate method in the one library's 2,208 classes. The writer does not catch two methods whose descriptors become equal only at an instance of a generic class (R-?2).
- **Conditions:** Compiled path; the generic-instance collision is not covered.
- **Consequence:** No class is written with a duplicate method, except possibly at a generic instance.
- **Evidence:** Five tests; a report and its skeptic review.
- **Could not resolve:**
  - "R-?2": a placeholder row. *(Cannot be resolved.)*
  - Otherwise clear. Note that "descriptor" here means the JVM method descriptor, while F-39 in the same chunk uses it for a static argument's run-time representation.

## F-363: math items apply in turn to the whole primary before them

- **Established:** On both paths, a superscript after a dotted access, or after a call in parentheses, applies to the whole primary on its left. So does a superscript or subscript after a subscript.
  - `p.wq^T`, `B.n^2`, `B.f()^T` and `B.data[5]^2` apply the operator to the whole dotted primary.
  - `(f(x))^T`, `(f(x))!` and `(a^b)!` run under walk as they do compiled.
  - A subscript that is a math item of its own applies with all its indices: `x[5]^2` is `(x[5])^2`, `m[3,7]^2` is `(m[3,7])^2`, `g[1][2]` is `(g[1])[2]`, and `x[5]k` is `(x[5]) k`. So `B.f()[5]^2` runs.
  
  Forms that stay refused or depart:
  - `f(x)^T` and `f(x)^2` stay static errors, with both messages quoted.
  - `B.data^T.v` is a syntax error on both paths (R-1114).
  - Unparenthesised, a postfix operator after an exponentiation applies to the power, so `n^2!` runs. Walk refuses `a[1]^2!`, though it compiles (R-1163).
  
  The entry also gives the implementation:
  - The parser (`parser/Expression.rats`) reads a dotted primary as the front of the math items that follow it.
  - The checker checks the one application left after the reassociation, and writes each subscript as a call of the subscript operator's method (`Operators.scala`).
  - Walk's `Evaluator` evaluates the forms consistently.
- **Conditions:** Both paths, except the two refused forms and the walk-only refusal of `a[1]^2!`.
- **Consequence:** A model line may write `p.wq^T x` and `(onehot(ks, 5))^T dx`. Parenthesise a call before a superscript.
- **Evidence:** Eight tests; three report sections.
- **Could not resolve:**
  - "math items": the skill does not define the term. I read it as the elements of the superscript, subscript and juxtaposition sequence that follows a primary. *(Missing concept.)*
  - "a parenthesised call" in the title can mean `(f(x))`, a call in parentheses, or `B.f()`, a call with parenthesised arguments. The examples settle it as the former, but the title reads either way. *(Unclear wording.)*
  - "a program for both paths writes these forms unparenthesised": a rule (must) or a permission (may)? The sentence before it says "may". *(Unclear wording.)*
  - "the one application that the reassociation leaves": I cannot tell what is reassociated, and by which phase. *(Mild.)*

## F-369: a top-level tuple binding runs its right side once

- **Established:** On both paths, a top-level tuple binding runs its right side once, and each name is a variable of its element's type.
  - **Compiled path, timing:** the right side runs at the first read of any of the names, because the compiled path initialises a top-level variable at its first read. Walk initialises at load; the open defect is R-1011.
  - **Compiled checker:** it types the tuple rebuilt from the checked elements, and each name's thunk reads its own element. Where only some names declare a type and the right side is not a tuple expression of matching size, it checks the right side again against each name's type. It treats local tuple bindings that mix typed and untyped names the same way.
  - **Code generator:** it keeps the right side's value in a hidden class `<Component>$tuple$<first name>`. Each name gets its own class, whose initialiser takes its element out through the tuple's typed getter.
  - **Wildcards (a worker's choice):** a wildcard binds nothing. A binding of wildcards alone emits nothing, so its right side never runs.
  - **`if` branches:** a typed tuple binding over an `if` with tuple branches compiles.
  - **Walk:** a top-level or field tuple binding runs its right side once. A tuple expression of matching size binds each element directly. Any other right side binds a temporary declared at the names' types, read through the desugarer's `Local` or `Member` reference (`DesugarerVisitor.forVarDecl`). A numeral converts to its name's declared type.
  - **Walk's mismatch message (a worker's choice):** it names the temporary, as in '... to *tuple_<span> (type (NN32,String))'.
  - **Walk defect:** an array literal inside a non-tuple right side, bound at an array type, is not built (R-1105).
- **Conditions:** As above, per path.
- **Consequence:** A model line with a top-level tuple binding compiles as written. A program for both paths binds a call's tuple result to names directly.
- **Evidence:** Ten tests; four report sections.
- **Could not resolve:**
  - "The checker gives the tuple that it rebuilds from the checked elements their tuple type": "their" has no clear antecedent. I read it as "gives the rebuilt tuple the tuple type of its checked elements". *(Unclear wording.)*
  - "it checks the right side again against each name's type": checking a tuple-valued right side against one name's type makes no literal sense. I cannot tell whether it is checked against the tuple of the names' types, or element by element. *(Unclear wording.)*
  - "a worker's choice", twice: see the note on recurring terms at the top.

## F-372: each inherited method written once, from the lowest declaring type

- **Established:** For a trait's or object's class, the code generator leaves out each declaration that a type strictly below its declaring type declares again at the same parameter types, `self` aside. So each inherited method is written once, from the lowest type that declares it.
  - When gathering methods for a dispatch method, it still compares declarations as schemas over each trait's own bounds, not at the instance. So the choice is a relation between two declarations, not an order of the gathered list.
  - As a result, the library's shape of P-47 loads: `MAX` declared in `StandardMinMax`, in `StandardTotalOrder`, and in a type below.
  - A method that an imported api's trait declares without `abstract` counts as a body in that trait's class. So a trait that is not first in an `extends` clause gives its body through a forwarder, for plain, generic and functional methods alike.
  - Both of these readings are a worker's choice.
  - By the traits chapter's text, an object that reaches a method along two paths, one of them through a trait that declares it again, inherits both declarations. The checker refuses that form where the traits have static parameters (R-1037).
  - A functional method with `self` not first is written once, not again beside the dispatch method of the same name. So such a class loads (F-399).
- **Conditions:** Compiled path.
- **Consequence:** Diamond and redeclaration shapes like `MAX`'s load. Bodies from non-first api supertraits are reached through forwarders.
- **Evidence:** Four tests; a report.
- **Could not resolve:**
  - "the library's shape of P-47": I read it as the `MAX` pattern, but I cannot tell what P-47 decided. *(Depends on the cited position.)*
  - "Both readings are a worker's choice": which two readings? I took them as (1) choosing by relation and (2) counting a non-abstract api member as a body. *(Unclear wording.)*
  - The entry says the traits chapter's text makes such an object inherit *both* declarations, while the code generator writes only the lowest one. `compiler.md` says that section "does not settle which is right" (R-1037). So I cannot tell whether the code generator's choice departs from the specification, agrees with it, or is an open question. *(Conflicts with the skill.)*
  - "compares declarations as schemas": I read it as comparing generic declarations without instantiating them. *(Mild concept.)*

## F-378: a tuple-typed parameter passed as its elements

- **Established:** A compiled method passes a parameter whose declared type is a tuple as the tuple's elements, one JVM parameter each. A parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, including an instance where it is a tuple.
  - Bridges join the two conventions. The code generator writes a method of the boxed signature that calls the tuple-typed body with the elements.
  - In an instantiated class, the class loader writes an element-wise method beside each method whose template parameter that instance makes a tuple.
  - A dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter.
  - As a result, the shape of the one library's rank-2 and rank-3 arrays compiles and runs against the prelude: a generic trait's methods over its index parameter, given bodies at a pair or triple.
  
  Still failing:
  - an object's method overloaded at a pair (R-1054); the one library's matrices stop here first, with the verifier on;
  - an object whose one value parameter is a pair (R-1055);
  - a generic operator applied to a pair (R-1056);
  - against the one library, `w[i,j]` on an object below `Matrix` (R-1171).
- **Conditions:** Compiled path; the four failing forms above.
- **Consequence:** Avoid the four failing forms; `compiler.md` gives workarounds for the first three.
- **Evidence:** `compiler_tests/TupleIndexMethodCompiled.test`; a report.
- **Could not resolve:**
  - "the class loader writes, in an instantiated class, a method of the elements beside a method whose template's parameter the instance makes a tuple": a hard sentence. I settled on the reading above. *(Wording.)*
  - "with the verifier on": this implies runs with JVM verification off. The entry does not say which setting the tests use. *(Mild.)*

## F-399: a functional method's dispatch method reads each argument from its own local

- **Established:** A trait's or object's functional method gets a dispatch method. It is an instance method of the receiver's class, with `self` in local 0 and the other arguments after it in order. `OverloadSet.argumentLocal`, overridden in `ForTraitOrObject`, maps an argument that comes before `self`'s position to the local after its own position, for type tests and casts alike.
  - A call reaches the dispatch method where the declaration chosen by top-level dispatch has a more specific declaration below it in the type. A declaration with none below it is called directly, at its exact signature.
  - Two forms never get that far: a generic functional method overloaded beside a plain one, where the code generator stops first (R-724); and a generic functional method with `self` not first, which dies elsewhere (R-594).
- **Conditions:** Compiled path; the two failing forms above.
- **Consequence:** An object or trait may overload an inherited functional method with `self` in any position.
- **Evidence:** Four tests; a report.
- **Could not resolve:** Nothing that blocks. "as an inherited one does": I read it as "as an inherited declaration usually does, being overridden below". *(Mild.)*

## F-400: compiling `override`

- **Established:** The code generator compiles `override` from the checker's table of what an override keeps from being inherited (`STypesUtil.overriddenNotProvided`). The class holds the override, plus a bridge at each hidden declaration's JVM signature that runs the override. No method runs a hidden declaration. A dispatch over the override and the same-named declarations that it does not override is still written.
  - The code generator refuses an override of, or by, a method with its own static parameters (R-1230).
  - It refuses an override in a generic type whose parameter types name a static parameter (R-1106).
  - Under walk, an object's override hides every inherited declaration of its name (R-1109).
- **Conditions:** Compiled path, without static parameters involved.
- **Consequence:** A valid `override` may be written on the compiled path wherever no static parameter is involved. The checker's refusals are in F-88.
- **Evidence:** Two tests; a report.
- **Could not resolve:** Nothing.

## F-406: setter calls, and calls left with several declarations

- **Established:** The code generator compiles two kinds of call on a class's members.
  - **A setter call.** The desugarer makes `c.t := v` a call "with no arrow". The code generator passes the value at the setter's parameter type, at the receiver's instance (`CodeGen.setterParamType`). This works also on a receiver typed by a type variable whose bounds hold the setter, with the receiver cast below `self`'s trait where it has `self`'s type (F-377).
  - **A call that the checker leaves with several declarations.** The code generator writes the overload method that the call names, with its set split by its principal member (`for_RewriteFnOverloadDecl`). Where the call's arrow is not the principal member's, it also writes a forwarding method at the call's signature (`forwardToPrincipal`). Writing the overload method is "a default of the plan"; the forwarder is a worker's choice. The way not taken was making each call through the trait.
  
  So the listed forms compile, and `FortressLibrary` holds overload methods `numerator{...}` and `denominator{...}`. Separately, the checker accepts a comprised object's functional method at a return type narrower than its trait's (F-408).
- **Conditions:** Compiled path.
- **Consequence:** Field assignment through a setter and these overloaded calls compile.
- **Evidence:** Five tests; two reports.
- **Could not resolve:**
  - "a call with no arrow, the checker's type for a call": I read it as "the desugared call carries no arrow type, which is what the checker records as a call's type". I am not sure. *(Unclear wording.)*
  - "cast below self's trait where it has self's type (F-377)": I cannot tell what is cast to what. *(Unclear wording; depends on F-377.)*
  - "its set split with its principal member": the skill does not define a principal member. *(Missing concept.)*
  - "The written method is a default of the plan": "the plan" is not defined in the skill. I cannot tell whether it means a curator-endorsed plan or something else. *(Unclear wording.)*
  - The entry holds three subjects: setter calls, overload methods, and a checker rule about comprised objects.

## F-414: a repeated trait in `extends`; a tuple-typed local `var`

- **Established:** `object Twice extends { Tr, Tr }` loads on the compiled path as a `Tr`: the code generator drops a repeated name and keeps the first in its place. The entry also says the compiled path runs a local `var` of a tuple type: `var m: (Wide, ZZ32)` holds an assigned tuple and reads it back.
- **Conditions:** Compiled path.
- **Consequence:** Both forms may be used in compiled programs.
- **Evidence:** Two tests; a report.
- **Could not resolve:** The second claim, the tuple-typed local `var`, has nothing to do with the title. A search of titles for tuple variables would miss it. *(Wording; two subjects in one entry.)*

## F-368: walk builds a typed top-level array literal

- **Established:** Under walk, a top-level array literal with a declared type is built into the library array of that type, in the variable's cell.
  - For an immutable variable, `LazilyEvaluatedCell.getValueNull` builds the literal when the cell is first forced. So a reader above the declaration, an importer, and `forVarDecl4`'s type check all see the array.
  - For a `var`, `BuildEnvironments.forVarDecl4` builds it. Both call `LHSEvaluator.topLevelArray`, which runs `libraryArray`.
  - A model table can therefore be a typed top-level literal under walk. It does not compile: the code generator has no case for array literals (R-?3).
  - The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message. An object's field declaration takes the same code.
  
  Remaining limits:
  - an untyped top-level literal "stays a paste" (R-49);
  - a block `var` bound to a literal is mutable (`tests/ArrayLiteralLocalVar.fss`);
  - a literal assigned to a variable is not built (R-1025).
- **Conditions:** Walk only.
- **Consequence:** Under walk, declare the type on top-level array literals. Do not use them on the compiled path.
- **Evidence:** Six walk tests; a report.
- **Could not resolve:**
  - **Conflict with the skill:** the entry says a `var` bound in a block to a literal is mutable. `interpreter.md` says such a `var` "is immutable: 'Cannot assign to immutable t' (ledger R-1024)" and gives a workaround. One of the two is stale, and I cannot tell which. A worker deciding whether to apply the workaround is blocked.
  - "R-?3": a placeholder row. *(Cannot be resolved.)*
  - "An untyped top-level literal stays a paste": the skill does not define "paste". *(Missing concept.)*
  - "which runs the block's code, `libraryArray`": I cannot tell which block is meant. I read it as "the same code that a block-level binding uses". *(Unclear wording.)*

## F-181: a `where` clause in a declaration's own header

- **Established:** The code generator compiles a function, method, object or trait whose own header carries a `where` clause, and emits nothing for the clause; only the checker enforces its constraints.
  - **Contracts:** the code generator refuses every function or method with a contract (R-701). A trait's or object's contract never reaches that refusal, because the disambiguator drops it (R-781).
  - **Clause on an `extends` entry:** F-255 says how each path reads it (R-774).
  - **Array comprehension:** the code generator has no case for it either (`compiler.md` lists the others).
  - **`comprises` at a `where`-clause size:** a trait of `NatParam`'s shape compiles, but a call that "opens its value to the size" dies at load (R-1173). Where a listed generic type gives a member's body, the member compiles through the kind environment (F-384).
  - **A function's own clause introducing a `where`-clause variable:** it compiles, but the compiled call dies (R-867).
- **Conditions:** Compiled path.
- **Consequence:** `where` clauses are fine for the code generator. Contracts, array comprehensions, and calls that open such a size are not.
- **Evidence:** Five tests, an `XXX` test and two `XXX` pairs; a report.
- **Could not resolve:**
  - "a call that opens its value to the size dies at load": I cannot pin down "opens its value to the size". From `compiler.md`, it is a call that passes a value of such a trait where a listed type is expected, which fails JVM verification. *(Unclear wording.)*
  - "through the kind environment (F-384)": the skill does not cover it. *(Missing concept.)*
  - "An array comprehension has no case either": this is off the entry's subject. *(Wording.)*

## F-362: `∑`/`∏` as `SUM`/`PROD`, and a postfix exponent operator in an api

- **Established:** U+2211 `∑` and U+220F `∏` parse as `SUM` and `PROD`, in a reduction and in an operator declaration, and are never an ordinary `Op`. So a program's own `opr ∑` declares `BIG +`.
  - An infix or postfix use of either sign is a syntax error.
  - `opr ∑` in an import list is a syntax error too (R-42).
  - An api may declare `opr (x: T)^T` and the other postfix exponent operators, as a component may.
  - C4 uses `∑` and declares `^T` in `FlatArrays.fsi`.
  - No test applies `∑` to an array. Two of the model's sums do, and the model's quick check passes under walk.
- **Conditions:** Both paths. Apart from the model's quick check under walk, no test checks the sign applied to an array.
- **Consequence:** Model lines may write `∑` for `SUM`, and the helper file's api can declare `^T`.
- **Evidence:** Four tests; a report.
- **Could not resolve:** Nothing that blocks. "are no `Op` anywhere": I read `Op` as the parser's ordinary operator node. *(Mild concept.)*

## Unnumbered (line 26): a grammar edit regenerates the two tracked parsers

- **Established:** After an edit of a parser grammar, the build regenerates `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`. Both are tracked in git, and the edit's commit holds them.
- **Conditions:** Any edit of a parser grammar.
- **Consequence:** Commit the two regenerated parsers with the grammar edit. `toolchain.md` agrees that generated sources are committed.
- **Evidence:** Observed at one grammar edit; a report item names an earlier commit that also holds them.
- **Could not resolve:**
  - "and the edit's commit holds them": a description of what was observed, or a rule that the commit must include them? I take it as a rule because of `toolchain.md`, but the wording reads either way. *(Unclear wording.)*
  - The entry has no number and no test.

## F-416: the front end checks each member in its declaring scope

- **Established:** The front end checks each member in the scope that declares it.
  - An object expression's getter at the end of a `do` block is checked as the object's getter, not as a local function.
  - An object expression's fields are its own names. So two object expressions may each declare `data` beside a top-level `data`.
  - The members that an object holds after a method whose body is an object expression are checked as the object's.
  - An object expression inside a trait's method may declare a `var` field.
  - A local function after a nested block is checked as a local function, so `private f()` there is refused.
  
  Two unrelated claims follow:
  - Under walk, `x APPROX y` with no `APPROX` declared is refused at load: 'Operator APPROX is not defined.'
  - `RatsUtil.getTempDir` deletes its `fortress<random>rats` folder through a shutdown hook. So only a JVM killed without its hooks, as by `timeout -k`, leaves one behind.
- **Conditions:** The shared phases, as both paths run them.
- **Consequence:** These member forms load. An undeclared chain operator fails at load. Leftover parser folders appear only after hard kills.
- **Evidence:** Seven tests across both paths and a JUnit test; a report and a skeptic review.
- **Could not resolve:**
  - **Conflict with the skill:** `build-and-caches.md` says a run creates the parser directory "and never deletes it", and tells workers to remove `<tree>/tmp/fortress*rats` themselves. The entry says a shutdown hook deletes it. One of the two is stale.
  - "the front end": the skill does not define it. I read it as the shared phases before the checker and before walk. *(Mild.)*
  - The entry holds three subjects: member scoping, an undeclared chain operator, and parser temp-folder cleanup. A title search would find only the first.

## Unnumbered (line 28): `dim` without `default`

- **Established:** The front end accepts a `dim` declaration with no `default` clause, so walk loads `dim Length`, which has no default unit. The compiled checker refuses any `dim` (R-26: dimensions and units are not built).
- **Conditions:** Walk loads it; the compiled path refuses it.
- **Consequence:** `dim` is usable only under walk, and without units.
- **Evidence:** `tests/DimWithoutDefaultWalk.fss`; a report.
- **Could not resolve:** Nothing beyond "the front end" (see F-416). The entry has no number.
