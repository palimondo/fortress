<!-- Whether the team's own sources settle two questions of the language filed for the curator, the operator diamond (R-1486) and a local function named like a top-level one (the dispatch edge-suite's L1): each source at file:line with its provenance, the verdict, what each path must change, two draft ledger rows, and the runs. -->
# The operator diamond and the local function of a top-level name (2026-12-18)

Brief: the coordinator's brief of 2026-12-18, at the curator's rule that an ask reaches him only after the team's rules and papers are worked through (`explorations/coordinator/HELD.md:36`). Two questions: R-1486, an object that inherits one `opr`-parameterised functional method through two traits at one instantiation; and L1 of `explorations/reviews/dispatch-edge-suite-2026-12-17.md` (its section 4, "L. Nested scopes", and section 9), a local function named like a top-level function. The precedent for form is `explorations/reviews/jvm-name-collisions-2026-12-17/SETTLED.md`.

Runs: the base build `/home/user/fortress-base42` at `059a990bb5`, whose `ProjectFortress/src`, `ProjectFortress/LibraryBuiltin`, `Library`, `astgen` and `build.xml` equal `main`'s at `54b9224944` (`git diff --stat` empty), through `explorations/coordinator/tools/old-fortress.sh` with private caches folders; walk with an empty caches folder where its checks against the library matter (R-342); the compiled path on the compiler's prelude and on the one library. JDK 25, `FORTRESS_THREADS=1`. The four new probes are in `probes/` beside this file. Nothing in the original tree was changed.

## Short answer

**R-1486, the operator diamond.** Valid. `object Bar extends { L, R }`, with `L` and `R` each extending `Baz[\BOXTIMES\]`, inherits one declaration at one instance by two paths: the specification's inheritance is of declarations, Welterweight and POPL 2019 collect the visible methods as a set over the set of ancestors, and the exclusion rule bars only two different instantiations. The specification's own library is built on this shape: its `Boolean` inherits `BinaryOperator[\Boolean, AND\]`'s method through `Commutative[\Boolean, AND\]` and `Associative[\Boolean, AND\]` of several `BooleanAlgebra` instances (`Specification/basic-lib/booleans.tex:18-36`). `Baz`'s own method is judged by the rule for `opr`-parameter methods, which names "every operator declaration in the same component" (`Specification/basic/trait-parameters.tex:278-284`), not the library's. R-1486's program declares no other operator, so it is valid and must print `1` on both paths. Walk's refusal ("fails the Meet Rule" against the library's juxtaposition) reads the rule as reaching the library; that reading would make every infix `opr`-parameter method that answers other than a `Boolean` invalid beside the library's `=(a: Any, b: Any): Boolean`, the specification's own `BinaryOperator` among them, and walk does refuse such a method once a program calls `=` (probe `OdExclEq`). So: the code generator must write one forwarder for each inherited declaration at each instance (option B of `explorations/compile-ladder/fix-deterministic-compile/CRASHES.md`, "R-1486"); walk must stop judging the method against other components' operators (draft row B) and must run the call, which it cannot today even with one path (draft row A); the checker needs nothing for R-1486. Option A of `CRASHES.md`, refusing the program by the library's operators, is not what the sources prescribe. No decision is left for the curator on R-1486.

**L1, a local function named like a top-level one.** Settled: a static error, as both paths say today. Two declarations of one name whose reaches overlap must be overloaded or one must shadow the other (`Specification/basic/declarations.tex:426-431`). No listed kind of shadowing covers a local function, and "No other shadowing is permitted" (`:533`). Declarations "may be overloaded only if" they are all dotted methods, all top-level functions and functional methods, or a field with its getters and setters (`:582-596`); local functions overload only "in a single scope" (`Specification/basic/functions.tex:602-603`). The 1.0 specification of March 2008 says the same more plainly: two declarations with overlapping reaches are an error unless, among other cases that do not apply, "both declarations are functional declarations with the same reach" (§7.3). The team built the refusal to that text on 2008-10-06 (`fca14203bf`, Sukyoung Ryu, "Local functions should not shadow functionals declared in an enclosing scope. Fixed Ticket #275.") and in the same commit renamed the library's own local `getPlain`, which stood beside a top-level `getPlain` in `Library/Format.fss`. Their test `compiler_tests/XXX7h.test` (2009) asserts the message for a local `f()` beside a top-level `f()`. Neither path changes. The suite's L1 becomes a refusal case, and its dimension 16 sentence changes.

## R-1486: the operator diamond

### The programs and what the paths do today

R-1486's probe (`explorations/compile-ladder/fix-deterministic-compile/probes/OrphanDiamondB.fss`): `trait Baz[\opr OP\]` with `opr OP(self, y: ZZ32): ZZ32 = 1`, `trait L extends Baz[\BOXTIMES\]`, `trait R extends Baz[\BOXTIMES\]`, `object Bar extends { L, R }`, `println(Bar BOXTIMES 3)`. No library declares `BOXTIMES` (`grep -rl BOXTIMES Library ProjectFortress/LibraryBuiltin` finds only `Library/incomplete/basic/Fortress.Number.fsi`).

The new probes, in `probes/` beside this file:

- `OdExcl.fss`: the same diamond, with `trait Baz[\opr OP\] excludes { String, HasRank }`, so that `Baz`'s method excludes the library's juxtapositions that walk pairs it with.
- `OdExclSingle.fss`: the same `Baz`, one path: `object Bar extends Baz[\BOXTIMES\]`.
- `OdExclEq.fss`: `OdExcl`, and `x: ZZ32 = 3; println(x = x)`.
- `OdExclEqBool.fss`: `OdExclEq` with `opr OP(self, y: ZZ32): Boolean = true`.

| probe | walk, empty cache | compiled, prelude | compiled, one library |
|---|---|---|---|
| `OrphanDiamondB` | refused at load: `Baz`'s method against the library's juxtaposition, "fails the Meet Rule" | 'Two arms of a dispatch method that their order cannot tell apart' | the same |
| `OdExcl` | loads; stops at the call: '** bug! Expect all oprefs to be top level' | 'Two arms ...' | the same |
| `OdExclSingle` | loads; stops at the call, the same bug | compiles, prints `1` | compiles, prints `1` |
| `OdExclEq` | refused at load: `Baz`'s method against the library's `=(a: Any, b: Any): Boolean`, "fails the Return Type Rule" | not run | not run |
| `OdExclEqBool` | prints `true`, then stops at the call, the same bug | not run | not run |

The commands and outputs are in "The runs", below.

### The specification (the Working Draft's text, as revised)

- Inheritance is of declarations. "A trait declaration *inherits* method declarations from the declarations of its immediate supertraits ... A trait declaration *provides* the method declarations that it declares or inherits" (`Specification/basic/traits.tex:584-592`). `Bar` inherits from `L` and from `R` one declaration, `Baz`'s, at one instance. For an operator parameter: "When a trait or object extends a trait parameterized by operator names, the subtrait inherits methods whose names are the actual operator names instead of the operator parameter names" (`Specification/basic/trait-parameters.tex:273-275`). So `Bar` provides one method `BOXTIMES(self: Baz[\BOXTIMES\], y: ZZ32): ZZ32`.
- The exclusion rule bars two instantiations that differ in a static argument other than an operator argument (`Specification/basic/types-vals-vars.tex:248-262`, the revival's text, P-43, P-97). `Bar` has one instantiation of `Baz`. Not triggered.
- The two restrictions on operator parameters (`trait-parameters.tex:245-269`): the first needs two operator parameters in one type, the second an actual operator method beside an operator-parameter method in one type. `Baz` has one parameter and declares no actual operator; `L`, `R` and `Bar` have none. Not triggered.
- The rule for the method itself: "An operator method declaration whose name is one of the operator parameters of its enclosing trait or object may be overloaded with other operator declarations in the same component; the operator parameter may be instantiated with any operator in the same component. Therefore, such an operator method declaration must satisfy the overloading rules ... with every operator declaration in the same component" (`trait-parameters.tex:278-284`), with an example of two "top-level operator declarations in the same component" (`:285-298`). The overloading chapter repeats it (`Specification/basic/overloading.tex:89-96`) and adds `\note{This restriction will be relaxed.}` (`:98`).
- Across components, "The set of all declarations that are declared or imported (either explicitly or on demand) by a component must satisfy the overloading rules" (`Specification/basic/components/source-code.tex:257-259`). That rule governs declarations of one name. An `opr`-parameter method overloads with other operator names only through the rule above, which names its own component.
- The specification's own library is built on the operator diamond. `BinaryOperator[\T, ODOT\]` declares `abstract opr ODOT(self, other: T): T` (`Specification/advanced-lib/algebraic-constraints.tex:616-619`). `ApproximatelyCommutative` and `ApproximatelyAssociative` extend it (`:656-657`, `:685-686`); `Commutative[\T, ODOT\]` and `Associative[\T, ODOT\]` extend those (`:672-673`, `:702-703`); `BooleanAlgebra` extends `Commutative` and `Associative` at each of its operators (`:1838-1846`). `Boolean` extends eight `BooleanAlgebra` instances and more (`Specification/basic-lib/booleans.tex:18-36`), so it inherits `BinaryOperator[\Boolean, AND\]`'s method through many paths at one instance, and declares `opr AND(self, other: Boolean): Boolean` itself (`:54`). The same holds for `EquivalenceRelation[\T, SIM\]`, which extends `Reflexive`, `Symmetric` and `Transitive`, each a `BinaryPredicate[\T, SIM\]` (`algebraic-constraints.tex:44-47`, `:61-62`, `:92-93`, `:107-108`, `:122-123`). `R-1486`'s `Bar` inherits a body rather than an abstract declaration; the inheritance is the same.

### The 1.0 specification (31 March 2008)

The PDF is in the history: `git show fca14203bf:Specification/fortress.1.0.pdf`. §12.4 "Operator Parameters" (p. 68) has the two restrictions, the inheritance sentence and the same-component rule word for word. §15.1 "Principles of Overloading" (p. 94) has the rule without the note. So the note "This restriction will be relaxed" is later than 1.0 and earlier than 6 November 2009, when the specification's sources entered the repository (`0f49d86983`, Sukyoung Ryu, "Added the entire spec files"); the history does not record its author.

### The restart (2012)

`Documentation/Specification/Prose/Language/overloading.tick:100-111`: the same-component rule and `\note{This restriction will be relaxed.}`, kept. Its traits chapter is a heading (`traits.tick`, 22 lines). It says nothing else of operator parameters or of inheritance by two paths. By P-26 the restart is the team's later word, and it keeps the rule's scope and the intent to relax it.

### The papers

- OOPSLA 2011 (`Papers/Types/`): no operator parameters (`grep -ril 'operator param\|\bopr\b' Papers/Types` finds none). It discusses "multiple instantiation inheritance" as two different instantiations (`Papers/Types/exclusion.tick:142`).
- Welterweight 2012 (`Papers/Welterweight/`): the methods of a constructed type are pairs of the instance and the instantiated method, `methods(T⟨α⟩)` (`fig-miscjudgments.tick:61-73`), and the visible methods are their union over the *set* of ancestors, `allvisible(C) = ⋃ methods(C')` for `C' ∈ ancestors(C)` (`:77-82`, `:111-116`). An instance reached by two paths is one ancestor, and its method one element. [D-Object] checks the No Duplicates, Meet and Return Type Rules over that set (`fig-wellformeddecls.tick:70-90`; prose `static.tick:91-99`). No operator parameters.
- Naden 2012 (`Papers/Types/journal/justificationOfRTR.tex`): exclusion concerns a value of two different instantiations, "which instantiation ... is used" (`:488-496`); one instance by two paths is the canonical instantiation that exclusion guarantees (`:481-483`). No operator parameters.
- POPL 2019 (`Papers/Variance/`; `research/extracts/ParkPOPL2019-extract.md`): "the *visible methods* of C, which are the methods either declared by C or inherited from the traits C extends, obey the overloading rules" (`Papers/Variance/lang.tex:288-290`); `visible(C, m)` is a set comprehension over them (`resolve.tex:84`). [Anc-Same-Trait] asks, for two instances of one trait, an instance below both (extract `:69-77`); one instance meets it trivially. No operator parameters.

### The team's code and tests

- The code generator's orphans (David Chase's work on `opr`-parameter functional methods, February 2012: `25233d5b46`, "Stopping point before some multimap experiments", and `a8215428de`, "More opr param functional method mods"; at `a874948ac` as now, but for the type analyzer that the revival passes it): for each type without `opr` parameters, each inherited functional method renamed by an `opr` argument and not defined by the type is noted "both for its declaration and for purposes of overloading" (`compiler/codegen/CodeGen.java:571-581`), and "Filter out functions already defined in the overload" (`:600-615`) skips one equal to a function already in the set. The intent is one function for one method. The orphans are made per inheriting type, each with its own declaring type, so the filter does not merge `L`'s and `R`'s (`CRASHES.md`, "What the compiled path does"); the arms in the crash are `L.?(...)` and `R.?(...)`, of one parameter type.
- The checker holds an `opr`-parameter method to no overloading rule (R-1502): `scala_src/overloading/OverloadingChecker.scala` has no case for operator parameters (`grep -n -i 'opr\|OpParam' ...` finds none).
- The team's tests `compiler_tests/OpParam3.fss` and `OpParam4.fss` (their `.test` files carry a 2009 copyright; the history adds them in a parentless snapshot, `c7437e4369`, so their author is not recorded) declare `trait Baz[\ opr ASTERISK \]` with `opr ASTERISK(self, y: Object): Object = y` and expect one error, at the call (`XXXOpParam3.test:13-17`): the method's declaration beside the library's operators is accepted.
- Walk's refusals of `OrphanDiamondB` and `OdExclEq` carry the revival's messages: "fails the Meet Rule" and "fails the Return Type Rule" are absent from `interpreter/evaluator/values/OverloadedFunction.java` at `a874948ac`, which has only the team's "are unrelated" and "fails because" messages (`:545`, `:555`, `:568` there).

### The curator's decisions

- P-43 and P-97, the exclusion rule: two different instantiations only. Not triggered.
- P-149: an object that inherits an abstract functional method from one trait and its body from a sibling. Two declarations; here there is one.
- P-160, as `revival-changes.md` states it: the Meet Rule reaches the library's operators for a program's own functional operator of a library operator's name, as `+` beside the array-and-number `+`. It says nothing of an `opr`-parameter method at its declaration. It does reach an instance whose actual operator the library declares: `Baz[\+\]` makes an inherited `+`, judged against the library's `+` under `source-code.tex:257-259`. `BOXTIMES` has no library declaration.
- P-181: the order of declarations never decides a call. The code generator's guard 'Two arms of a dispatch method that their order cannot tell apart' (`compiler/OverloadSet.java`, `ARM_ORDER`) is P-181's. Here the two arms are one declaration, so the answer is one arm, not an order.
- P-26: the team's later word wins. The restart (2012) keeps "the same component" and the note that the rule will be relaxed.

### The rule's reach: the library's operators

Two readings of `trait-parameters.tex:278-284`:

- **A.** The method must satisfy the rules with every operator declaration in scope, the library's included. Walk does this (with an empty cache, against each library operator that the program calls), and `CRASHES.md` read the rule so: "`Baz` excludes nothing, so a type can extend `Baz` and an array".
- **B.** The letter: the operator declarations of the method's own component. An actual operator that another component declares is judged at the instance that names it, by the cross-component rule.

The sources prescribe B:

1. The letter names "the same component" three times, from 1.0 (2008) through the Working Draft (`trait-parameters.tex:278-284`, `overloading.tex:89-96`) to the restart (2012, `overloading.tick:102-109`). The specification distinguishes declarations "declared or imported" by a component where it means both (`source-code.tex:257`).
2. The team's note says the restriction "will be relaxed" (`overloading.tex:98`, restart `overloading.tick:111`), after 1.0. Its direction is narrower, never wider.
3. Reading A makes the feature unusable. The library declares `opr =(a:Any, b:Any):Boolean` (`Library/FortressLibrary.fsi:69`; the team's library had it too, `a874948ac`, the same line). Under A, an infix `opr`-parameter method's domain lies inside `(Any, Any)`, so by the Return Type Rule its return type must be a `Boolean`. So `BinaryOperator[\T, ODOT\]`, whose `ODOT` returns `T` (`algebraic-constraints.tex:616-619`), and the team's tests `Monoidish` (`tests/XXXextendOprParam2.fss`) and `OprParamOnlyObjectCompiled` would be invalid in every program. Walk shows it: `OdExclEq`, whose `Baz` excludes the library's juxtaposition partners, is refused once it calls `=`; `OdExclEqBool`, the same with a `Boolean` result, passes the load (runs below).
4. The team's compiled checker never applied the rule, and the team's `OpParam3` and `OpParam4` expect the method accepted beside the library's operators (above).

So by B, `OrphanDiamondB`'s `Baz` meets no other operator declaration of its component, and the program is valid. By A it would be refused, and so would the specification's own algebraic library. Under either reading valid diamonds exist (under A, a `Boolean` method whose types exclude the library's other operators, as the specification's `BinaryPredicate`), so the code generator's crash is a defect on valid programs in any case.

### Verdict and what each path must do

An object that inherits one `opr`-parameterised functional method through two traits at one instantiation is valid: it provides one method. `OrphanDiamondB` and `OdExcl` are valid programs and print `1`.

- **Walk.** Two changes. (1) Judge an `opr`-parameter method against the operator declarations of its own component only, not against the operators of other components that the program calls (draft row B). Keep the refusal against its own component (the dispatch edge-suite's O1, `OprOwnOperator.fss`). (2) Run a call of an inherited method renamed by an `opr` argument: today `Bar BOXTIMES 3` stops with '** bug! Expect all oprefs to be top level' even with one path, from `Evaluator.getOp` (`interpreter/evaluator/Evaluator.java:1157-1159`), which wants a top-level operator reference (draft row A). Read in the code; the runs show the message.
- **The checker.** Nothing for R-1486: it accepts the program, as it should. R-1502 (the rule within the component) is its own row.
- **The code generator.** One orphan forwarder for each inherited declaration at each instance, not one for each inheriting type: `CRASHES.md`'s option B, its forwarder calling the method through the instance's interface rather than a cast to one inheriting type. The same change cures `CRASHES.md`'s `OrphanTwoTypes` (two types, one instance: 'Two arms') and `OrphanChain` (one type through an intermediate trait: 'ClassFormatError: Duplicate method name'). Read in the code by `CRASHES.md`; no run shows the fix. The one-path case already works on both libraries (`OdExclSingle` prints `1`).

`CRASHES.md`'s options: A, refusing the program by the library's operators, rests on reading A and would refuse valid programs; B is required on its own; C reduces to B, with the checker's half being R-1502 within the component and nothing against the library. The choice that the record holds for the curator (`CLIMB-BATCH-42.md:565`, PLAN's C8) has one answer by the sources: B, with the two walk fixes.

### An adjacent point the sources leave open (not needed for R-1486)

The rule within one component is itself at odds with the specification's own library. `PartialOrderBasedOnLE[\T, PREC, PRECEQ, SUCCEQ, SUCC, CMP\]` declares `opr CMP(self, other: T): Comparison` beside `opr =(self, other: T): Boolean` in one trait (`algebraic-constraints.tex:361-371`): an operator-parameter method beside an operator declaration of its component, at equal parameter types, which the No Duplicates Rule refuses by the letter, though restriction 2 already bars instantiating `CMP` at `=`. With the note that the rule "will be relaxed", the team's sources leave its final form open. Options: (a) the letter, a check at the declaration against the component's own operator declarations, which walk makes today and R-1502 asks of the checker; (b) a check at each instance, the instance's renamed method against its actual operator's declarations, which no text states, and which accepts the specification's library. Both refuse the suite's O1 (its instance at `BOXTIMES` beside a top-level `BOXTIMES(a: Any, b: ZZ32): String` fails the Return Type Rule either way), and both accept R-1486's programs. Default: (a), the only written rule; it keeps walk's behaviour within a component. Nothing in microGPT or the one library declares an `opr`-parameter method (the library's `Monoid` is commented out, `Library/FortressLibrary.fss:3553-3557`), so the question waits until a program needs it.

## L1: a local function named like a top-level one

### The programs and the runs

`explorations/reviews/dispatch-edge-suite-2026-12-17/probes/RvLocalBesideTopLevel.fss`: top-level `f(x: Any): String`; in `run`, a local `f(x: ZZ32): String`; `f(a)`, `f("s")`. `RvLocalDuplicatesTopLevel.fss`: a local `f(x: ZZ32)` beside a top-level `f(x: ZZ32)`. Both refused on both paths, before any check of types, by the disambiguator that both run (phase 2), at `059a990bb5` as at the review's `4b9728f3df`:

    RvLocalBesideTopLevel.fss:5:5:
        Local function f is already declared.

### The specification (the Working Draft's text)

- "It is also a static error for multiple declarations with overlapping reaches to declare the same name in the same namespace unless the declarations are *overloaded* or one declaration *shadows* the other" (`Specification/basic/declarations.tex:426-431`). The reach of a top-level declaration is its component; of a local declaration, the smallest block that contains it (`:450-464`). They overlap in the block.
- Shadowing: four kinds are listed, a field or dotted method in a trait, object or object expression; a keyword parameter; `self`; `result` (`:476-529`). "No other shadowing is permitted in a Fortress program" (`:533`). A local function is none of them.
- Overloading: declarations whose scopes overlap are "overloaded" (`:576-580`), and "Declarations may be overloaded only if one of the following conditions hold: They are all dotted method declarations. They are all top-level function declarations and functional method declarations. One is a field declaration, and the rest are getter and setter declarations" (`:582-596`). A local function with a top-level function is none of them.
- Local functions: "As with top-level function declarations, locally declared functions in a single scope are allowed to be overloaded and mutually recursive" (`Specification/basic/functions.tex:602-603`), where consecutive local function declarations make one block (`Specification/basic/programs.tex:72-77`). So overloading of local functions is among those of one block, which share their reach, as top-level functions and functional methods share theirs.
- Hence a local `f` beside a top-level `f`, of any parameter types, is a static error. The review's alternative (b), that "the scope rules" make the two overloaded (`dispatch-edge-suite-2026-12-17.md`, section 9), does not hold: the scope rules allow overloading only within the three groups, and local functions only in one scope.

### The 1.0 specification (31 March 2008)

§7.3, "Reach and Scope of a Declaration" (pp. 50-51; `git show fca14203bf:Specification/fortress.1.0.pdf`): "It is an error for two (explicit) declarations with overlapping reaches to declare the same name, even if the name is declared in different namespaces, unless one of the following (disjoint) conditions holds: both declarations are functional declarations with the same reach; ..." The other four conditions concern dotted methods, fields and object expressions. "Shadowing is permitted only in the following cases" lists none for a local function. §9.4, "Local Function Declarations" (pp. 57-58): "locally declared functions in a single scope are allowed to be overloaded". Same reach is the condition; a local function and a top-level one never share it.

### The restart (2012)

Its declarations and functions chapters are headings (`Documentation/Specification/Prose/Language/declarations.tick`, 15 lines; `functions.tick`, 12 lines). Its overloading chapter speaks of declarations "visible in a single scope" and "declared in a single scope" (`overloading.tick:20`, `:71-72`). Silent on local functions; nothing against the earlier text.

### The papers

None has local functions. Welterweight's functions are the program's top-level functions, all visible together (`Papers/Welterweight/fig-msa.tick:76-77`); POPL 2019 overloads methods only, its function values being closures of one arrow (`Papers/Variance/lang.tex:227-229`); OOPSLA 2011 and Naden 2012 treat top-level functions and methods. Silent.

### The team's code and its history

- `fca14203bf`, 2008-10-06, Sukyoung Ryu (spec co-author; `research/authorship.md`): "[shadow detector] Local functions should not shadow functionals declared in an enclosing scope. Fixed Ticket #275." It added `checkForShadowingLocalFunction` to the Java `ExprDisambiguator`, refusing a local function whose name is an explicit variable or function in scope, and in the same commit renamed the library's colliding local functions: `getPlain` inside `compileF`, `compileB`, `compileM` and `compileE` of `Library/Format.fss`, beside the top-level `getPlain(arg) = arg ""` (`git show fca14203bf^:Library/Format.fss`, line 268), became `getPlain'`; the local `loop` inside methods of `RangeInternals` objects that have a method `loop` became `loop'`. This is L1's shape, in the team's own library, refused and rewritten by the team. The ticket's text is not in the repository.
- `2ac41751e8`, 2009-09-02, Ryu: "[disambiguator] Implemented static checks for the new namespace story", with the test `compiler_tests/Compiled7.h.fss` and `XXX7h.test`. Its `run` declares a local `f()` beside the top-level `f() = ()` (`Compiled7.h.fss:19`, `:23-25`) and expects 'Local function f is already declared.' at `24:3` and at `25:5`, the second a local `f` inside the local `f` (`XXX7h.test:22-25`).
- `30dfed70bf`, 2009-09-11, Ryu: the disambiguator ported to Scala, the check kept (then also over type names, which the namespace story later dropped).
- At the team's last commit `a874948ac` the check reads as it does now (`scala_src/disambiguator/ExprDisambiguator.scala:659-677` there, `:676-693` now): a local function is refused if `env.explicitVariableNames(name)` or `env.explicitFunctionNames(name)` is not empty. The revival has not changed it.

The provenance: the specification's co-author implemented the 1.0 rule in 2008, applied it to the library, and re-asserted it with a test under the 2009 namespace rules, whose text (`declarations.tex:582-596`) gives the same answer. The type group's later work did not touch it.

### The curator's decisions

None bears on it: `grep -n -i 'local function\|shadow' explorations/coordinator/POSITIONS.md` finds only P-183, on the transaction check of mutable locals. P-181 governs which declaration a call runs, and there is no overloaded call here.

### Splits

None. 1.0 and the Working Draft word the rule differently (same reach; the three overloading groups and "a single scope") and agree on the answer.

### Verdict and what each path must do

A local function whose name is a top-level function's of its component, of any parameter types, is a static error. Both paths refuse it with the team's message; neither changes. The specification needs no change; a sentence in "Local Function Declarations" saying that a local function must not share the name of a declaration that reaches its block would only restate `declarations.tex:426-431` and `:582-596`, the curator's choice. The suite's L1 is a refusal case (form R, key 'Local function f is already declared.', one message on both paths) beside the compiled-only `XXX7h`. Its dimension 16 sentence, "Whether the two are then overloaded, or the local one refused, is not settled", becomes: the local one is refused.

A limit, read in the code and not run: the check reads explicit names only, so a local function named like a library function imported on demand is not refused. The specification imports a name on demand only where "C does not provide an explicit declaration" of it (`source-code.tex:246-256`); whether a local function is such a declaration is not examined here.

## The runs

Each probe was copied to a scratch folder and run from there, after the setup lines of the `fortress-repo` skill, with `OLD=explorations/coordinator/tools/old-fortress.sh` (absolute path) and `B=/home/user/fortress-base42`:

    mkdir cold-P; $OLD $B $PWD/cold-P P.fss                               # walk, empty cache
    $OLD $B $PWD/warm-pre compile P.fss; $OLD $B $PWD/warm-pre run P      # the prelude
    cp -a $B/default_repository/caches-one warm-one
    FORTRESS_LIBRARY=one $OLD $B $PWD/warm-one compile P.fss; FORTRESS_LIBRARY=one $OLD $B $PWD/warm-one run P

`OrphanDiamondB`, walk, empty cache:

    Overloading of juxtaposition[\T extends FortressLibrary.Number MultiplicativeRing[\T\],nat n\](me:Vector[\T,n\],other:T):Vector[\T,n\]/.../Library/FortressLibrary.fss:2893:1-2894:71
      and Baz[\opr OP\](uninstantiated)[\opr OP\].OP(self:Baz[\OP\],y:FortressLibrary.ZZ32):FortressLibrary.ZZ32/.../OrphanDiamondB.fss:5:3-33
      fails the Meet Rule: neither is found to be more specific than the other or to exclude it, ...
    Context: .../OrphanDiamondB.fss:14:3-24:                     (the line println(Bar BOXTIMES 3))

`OrphanDiamondB`, compiled, on the prelude and on the one library alike:

    Exception in thread "main" com.sun.fortress.exceptions.CompilerError: Two arms of a dispatch method that their order cannot tell apart: OrphanDiamondB..L.?(self:Baz[\?\], y:ZZ32):ZZ32 and OrphanDiamondB..R.?(self:Baz[\?\], y:ZZ32):ZZ32

`OdExcl`, walk, empty cache; then compiled, both libraries:

    com.sun.fortress.exceptions.InterpreterBug: .../OdExcl.fss:15:15-21:
    ** bug! Expect all oprefs to be top level ?
    Exception in thread "main" com.sun.fortress.exceptions.CompilerError: Two arms of a dispatch method that their order cannot tell apart: OdExcl..R.?(self:Baz[\?\], y:ZZ32):ZZ32 and OdExcl..L.?(self:Baz[\?\], y:ZZ32):ZZ32

`OdExclSingle`, walk, empty cache; then compiled and run, both libraries (exit 0; the compile prints 'Orphaned functional method, trait Bar, fmethod Bar.?(self:Baz[\?\], y:ZZ32):ZZ32'):

    com.sun.fortress.exceptions.InterpreterBug: .../OdExclSingle.fss:13:15-21:
    ** bug! Expect all oprefs to be top level ?
    1

`OdExclEq`, walk, empty cache:

    Overloading of Baz[\opr OP\](uninstantiated)[\opr OP\].OP(self:Baz[\OP\],y:FortressLibrary.ZZ32):FortressLibrary.ZZ32/.../OdExclEq.fss:6:3-33
      and =(a:Any,b:Any):FortressBuiltin.Boolean (Any,Any)->Boolean /.../Library/FortressLibrary.fss:96:1-39
      fails the Return Type Rule: the first is more specific, and its return type is not found to be a subtype of the return type of every instance of the second that applies to its arguments
    Context: .../OdExclEq.fss:16:13-16:                           (x = x)

`OdExclEqBool`, walk, empty cache:

    true
    com.sun.fortress.exceptions.InterpreterBug: .../OdExclEqBool.fss:17:15-21:
    ** bug! Expect all oprefs to be top level ?

`RvLocalBesideTopLevel` and `RvLocalDuplicatesTopLevel`, walk (filled private caches) and compiled on the prelude: each 'P.fss:5:5: Local function f is already declared.', the compile adding 'File P.fss has 1 error.'

## For the record

**Defects.** Two, each shown by a run; draft rows below, each passing `ledger.py check --rows` but for its `?` number. The brief does not let this work write the ledger.

- Row A, section 4 (walk), walk cannot call an inherited method renamed by an `opr` argument:

  ```
  | ? | under walk, a call of a functional method that a type inherits from an `opr`-parameterised trait stops: for `opr OP(self, y: ZZ32): ZZ32 = 1` in `trait Baz[\opr OP\]` and `object Bar extends Baz[\BOXTIMES\]`, `Bar BOXTIMES 3` stops, '** bug! Expect all oprefs to be top level'; compiled, it prints 1 | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/trait-parameters.tex`, "Operator Parameters" | explorations/reviews/operator-diamond-local-function-2026-12-18/probes/OdExclSingle.fss | the operator diamond review | siblings: 1157, 1486. The bug is raised by `Evaluator.getOp` (`interpreter/evaluator/Evaluator.java:1157-1159` at 059a990bb5), which wants an operator reference at top level; no top-level declaration names the instance's operator. The diamond (`OdExcl.fss` beside the reproducer) stops the same way once walk's load checks pass, and so does R-1486's probe with a filled cache. Compiled on both libraries the reproducer prints 1. No workaround was tried. |
  ```

- Row B, section 4 (walk), walk judges an `opr`-parameter method against other components' operators:

  ```
  | ? | under walk with an empty cache, an `opr`-parameter method is judged against the library's operators, not only its own component's: `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\] excludes { String, HasRank }` is refused by the library's `=(a: Any, b: Any): Boolean` once the program calls `=` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/trait-parameters.tex`, "Operator Parameters" | explorations/reviews/operator-diamond-local-function-2026-12-18/probes/OdExclEq.fss | the operator diamond review | siblings: 342, 1486, 1502. Walk: 'fails the Return Type Rule: the first is more specific'. It pairs the uninstantiated method with each library operator that the program calls: juxtaposition in R-1486's probe, `+` in its OrphanSingle.fss. Judged so, no infix `opr`-parameter method that answers other than a Boolean is valid in a program that compares with `=`. The rule (also in the 2012 restart, with "This restriction will be relaxed") names "every operator declaration in the same component". |
  ```

- Draft note on R-1486 (fits: `ledger.py note 1486 ... --check`, 20 characters of notes left): `Valid by the specification: one declaration inherited at one instance by two paths, Baz's method meeting no operator of its own component; walk's refusal and stop are walk defects (reviews/operator-diamond-local-function-2026-12-18.md).`
- Draft note on R-1502 (fits, 36 left): `Walk's refusal against the library is a walk defect: the rule names the component's operators (reviews/operator-diamond-local-function-2026-12-18.md).`

**Sentences of the specification made false.** None: nothing was changed.

**Decisions.**

- *The rule's reach.* I read "every operator declaration in the same component" as the declarations of the method's own component, not the library's (reading B above), against `CRASHES.md`'s and walk's reading A. Evidence: the letter in 1.0, the Working Draft and the restart; the team's note that it will be relaxed; reading A's consequence, shown by `OdExclEq`, that no non-`Boolean` infix `opr`-parameter method survives the library's `=`; the team's `OpParam3` and `OpParam4`. No decision of the curator covers it. On it rests the verdict that `OrphanDiamondB` is valid; the verdict that the diamond shape is valid, and that the code generator must write one forwarder, does not rest on it.
- *The probes* are committed beside this report, since the draft rows name them as reproducers.

**Findings that bear on the record, and on the curator's pending choice.** No POSITIONS entry changes. These change readings in the record:

- `CRASHES.md`'s premise for R-1486's options, "The language refuses `OrphanDiamondB`", does not hold; the pending choice among A, B and C (`CLIMB-BATCH-42.md:565`, PLAN's C8) has one answer by the sources, B with the two walk fixes, and A as framed would refuse valid programs.
- R-1486's row ("Walk refuses it at load") and R-1502's note ("Against the library's operators walk refuses ...") describe as the rule what is a walk defect (row B).
- The dispatch edge-suite: L1 is a refusal case, and its dimension 16 sentence and section 9's question change; O5's expected answer, "one forwarder", stands.

**For FACTS.**

- Walk, with an empty cache, pairs an uninstantiated `opr`-parameter method with the overload set of each library operator that the program calls, at that call, and refuses the program by the Meet or Return Type Rule: juxtaposition for `println(...)` in `OrphanDiamondB`, `=` in `OdExclEq`, `+` in `OrphanSingle`. Limits: an empty cache only (R-342); the mechanism not read; methods of two parameters only. A worker would otherwise take walk's refusal for the rule, as `CRASHES.md` did. Defect: draft row B. Evidence: the runs above, at `059a990bb5`. Detail: "The rule's reach".
- Under walk, a call by its operator of a functional method that a type inherits from an `opr`-parameterised trait stops with '** bug! Expect all oprefs to be top level', by one path or two; compiled, the one-path case prints the method's result on both libraries. Limits: a trait without static parameters below one instance; an infix operator. Defect: draft row A. Evidence: `OdExclSingle`, `OdExcl`, `OdExclEqBool`, at `059a990bb5`. Detail: "The programs and what the paths do today".
- The disambiguator's refusal of a local function named like a variable or an explicitly declared or imported function in scope is the team's since 2008-10-06 (`fca14203bf`), implementing 1.0 §7.3, and reads at `a874948ac` as now. Limits: explicit names only (read in the code, not run). A worker would otherwise take it for an implementation choice open to change. Evidence: the history cited, and `compiler_tests/XXX7h.test`. Detail: "The team's code and its history".

**Commands.**

- Walk with an empty cache from the base build: `mkdir <empty>; old-fortress.sh <base-build> <empty> P.fss`. The script copies the base build's caches only when the folder does not exist, so an existing empty folder gives a cold run.
- The one library through `old-fortress.sh`: `cp -a <base-build>/default_repository/caches-one <folder>`, then `FORTRESS_LIBRARY=one old-fortress.sh <base-build> <folder> compile P.fss` and `... run P`.
- The 1.0 specification of March 2008, whose `.tex` sources are not in the history: `git show fca14203bf:Specification/fortress.1.0.pdf > f.pdf; pdftotext -layout f.pdf f.txt`.

**Rules for the skills.** `revival-changes.md`, "The Meet Rule reaches the library's operators (P-160)", is read by `CRASHES.md` as reaching an `opr`-parameter method at its declaration; by the sources it reaches a program's operator of a library operator's name, and an instance whose actual operator the library declares, not the uninstantiated method. A sentence there would keep the next worker from the same reading.

**Questions for the curator.** None needed. One optional, and not R-1486's: the form of the `opr`-parameter rule within one component, which the specification's own library breaks and the team marked to be relaxed ("An adjacent point the sources leave open"). Options (a) the letter, at the declaration against the component's own operators; (b) at each instance against its actual operator's declarations. Default (a), which keeps walk's behaviour; nothing in microGPT or the one library reaches it.
