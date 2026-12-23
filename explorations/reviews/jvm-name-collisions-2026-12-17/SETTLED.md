<!-- Whether the team's own rules settle the two findings of the review of colliding JVM names that were filed as the curator's to decide, R-1491 and R-1113: the deciding texts at file:line, the splits by P-26, the peers where the texts are silent, and six control runs. -->
# What the team's rules say on R-1491 and R-1113 (2026-12-17)

Brief: the curator asked whether the team's own rules, the Meet Rule and the overloading model of the papers, already give the answers to the two findings of `evidence/checker-handoff-verified.md` beside this file that were filed as his to decide. Sources read in the brief's order. Probes ran in `/home/user/fortress-settled`, seeded from the base build `/home/user/fortress-base42` (`eb1d89df0c`), whose `ProjectFortress/src`, `ProjectFortress/LibraryBuiltin` and `Library` equal `main`'s at `702d48f4b2`. JDK 25, `FORTRESS_THREADS=1`, the compiler's prelude. Nothing in the original tree was changed.

## Short answer

**R-1491, an overloaded function value at a generic arrow, `app2(hh)`.** The team's texts give no instance, and they do not make the call an error either. Both `T = ZZ32` and `T = String` fit, and no text ranks them. The team's last formal word, the POPL 2019 paper, lets the checker take any instance, and lets dispatch choose among candidate bounds "nondeterministically". The team's checker says the same in a comment: "We solve an Or by solving one of its branches". The Meet Rule does not bear on it: it governs `hh`'s own declarations, which exclude each other and pass; it says nothing of `app2`'s instance. What decides is the curator's own P-181: the order may not decide a call, and no rule of the language decides this one, so the call is a static error. The program writes the static arguments, `app2[\String, ZZ32\](hh)`, which compiles and runs (probe `ChkOrInferWritten`). The specification already asks this of the mirror case, a generic function passed where nothing fixes its static arguments (`Specification/basic/inference.tex:252-256`). No decision is left, unless the curator wants a new rule that picks an instance. No team source holds one.

**R-1113, a getter read on a type variable of two bounds, `x.v` for `T extends { A, B }`.** Settled: a static error, 'Ambiguous call', in either order of the bounds. A field access is a call of a getter, and a getter is a dotted method. Both bounds' getters apply, and neither is more specific. The specification makes such a call a static error (`Specification/advanced/overloading.tex:67-69`). P-181 says so in the curator's words. Both later calculi type a call only through exactly one most specific declaration. The Meet Rule does not rescue the call: it binds a trait or object that provides both getters, and a type parameter's bounds are neither. The checker already refuses the same read written as a method call, in both orders: 'Ambiguous method invocation T.m' (probes `ChkMethodBoundsAB`, `ChkMethodBoundsBA`). Typing the read by the meet of the getters' types, `Dog` here, would be sound, but that is P-60's exception, which P-181 keeps for `comprises` alone. No decision is needed. A program reads through one bound, `a: A = x` then `a.v` (probe `ChkGetterBoundsOne`).

## R-1491: what each source says

The finding: `app2[\T extends Object, U extends Object\](f: T -> U): Tag[\T\]` called as `app2(hh)`, with `hh(x: ZZ32): ZZ32` and `hh(x: String): ZZ32`. The compiled path fixes `T` by declaration order, and from five declarations by the compile JVM's hashes (R-1491).

### The specification

- The type of `hh`: "The static type of an expression that evaluates to a function value is an arrow type (or possibly an intersection of arrow types)" (`Specification/basic/types-vals-vars.tex:413-416`). "A function type is a subtype of each of its constituent arrow types" (`:534-535`). An intersection "is a subtype of every type T ∈ S" (`:627-628`).
- Arrows are "contravariant in their parameter type" (`:456-465`). So `hh` is a `T -> U` when `T` is below `ZZ32` or below `String`, and `ZZ32` is below `U`. Inference never gives `BottomType` (`Specification/basic/inference.tex:108-109`). So `T` is `ZZ32` or `String`.
- The rule that applies: a type parameter that a parameter's type mentions inside another type "is fixed by the argument at that position, whose type must be a subtype of the parameter type of the instance" (`inference.tex:73-77`). Both instances meet that condition. The sentence assumes one, and does not say which.
- The bound rule does not apply. It gives the intersection of the upper bounds to a parameter that nothing fixes (`:103-107`), or to a whole-type parameter with no narrowest candidate (`:93-98`), and then only "provided the types of those arguments are subtypes of it". Here that would be the bound `Object`, and `hh` is not an `Object -> U`. P-48 lists the same three cases, and this is none of them.
- The value passed is the whole overloaded function. "Single variables may be bound to functions including overloaded functions" (`Specification/basic/functions.tex:38-40`). "When an overloaded function of type T is called with an argument of type A, the call is 'dispatched' to the declaration associated with the most specific type of T applicable to A" (`:227-234`). So by the text, each application of `f` inside `app2` dispatches by its argument. The instance decides the call's static type and its reified static argument, which the probes print. That the instance also picks the declaration passed is the compiled path's closure (R-1420, `CodeGen.declarationReceivedAt`), not the text. No run here checks whether that closure dispatches.
- The mirror case is settled: for a generic function passed as a value, "A static parameter that the domain of the expected arrow type does not fix so is a static error ... nothing static fixes its static arguments, and the reference writes them" (`inference.tex:252-256`). This is the revival's text of 15 November 2026. It does not cover R-1491, but it is the specification's answer to the same shape: a function value at an arrow-typed parameter whose types leave static arguments open.
- The Working Draft of February 2011: the inference chapter is a heading and draft notes (`Specification-1.0-frozen/basic/inference.tex:12-27`). Silent.

### The team's later Types chapter (the restart, 2012)

- Arrow types are invariant in their parameter type: "they have equivalent parameter types" (`Documentation/Specification/Prose/Language/types.tick:486-497`). Coercion "replaces what in some languages is handled by contravariance" (`:521-531`). A function type is "a subtype of each of its constituent types, and all of their supertypes" (`:612-614`). So `T` is exactly `ZZ32` or exactly `String`. Still two.
- Its inference chapter is a heading only (`Documentation/Specification/Prose/Language/type-inference.tick`, 12 lines). The revised specification says so: the later Types chapter "says nothing of inference" (`Specification/basic/inference.tex:42-43`). Silent.

### The papers

- OOPSLA 2011 (`Papers/Types/`). It treats calls of declared functions, not function values. Its subtyping turns an intersection on the left into a disjunction (`Papers/Types/fig-subtype.tick:38-41`); the checker's one branch per arrow comes from this rule. A unifier of a disjunction is "a unifier of any disjunct" (`exc-constraints.tick:202`), and `unify` gives a most general one "if one exists" (`:204`); the paper uses these in its overloading checks. It leaves the inference of a call's instances out: "Showing how to do so is beyond the scope of this paper" (`rules.tick:118-129`). Silent on the instance.
- Welterweight 2012 (`Papers/Welterweight/`). A declared function is only called, `f(e)`. The only function values are closures of one arrow (`fig-grammar.tick:19-29`; [T-Closure] and [T-Apply], `fig-expressiontypes.tick:25-36`). No overloaded function value exists. Silent.
- Naden 2012 (`Papers/Types/journal/justificationOfRTR.tex`). On a value of two instances of one generic trait: "Context does not give us any clue ... we need to choose an instantiation without any means to do so" (`:492-493`). The team's answer was "blanket multiple instantiation exclusion" (`:496`). Arrow types are exempt from exclusion "because of overloading" (`Specification/basic/types-vals-vars.tex:480-481`; restart `types.tick:518-519`). So an overloaded function value is the one value that keeps the problem Naden names. He gives no rule for it. Context only.
- POPL 2019 and its report (`Papers/Variance/`; `research/extracts/ParkPOPL2019-extract.md`). Function values are closures of one arrow, and only methods are overloaded (`Papers/Variance/lang.tex:227-229`; the ilk of a function is one arrow, `resolve.tex:161`). So the case does not arise there. But the paper says how it treats several instances. Statically, [MSAV] "selects one instance D out of instantiations" (`resolve.tex:138-139`), and soundness holds "no matter which applicable method instance we choose for a method invocation expression at compile time" (`:920-922`). At run time, where unions or intersections give several candidate bounds, [Solve-Step] "nondeterministically selects" one (`:495`, `:509`). It gives no static inference algorithm (`:1152-1154`). So the team's last word leaves the choice free. It neither picks nor refuses.

### The team's code and the library

- The checker at `a874948ac`: "We solve an Or by solving one of its branches" (`scala_src/typechecker/Formula.scala:428` there, `:566` now), over one branch per arrow (`scala_src/types/TypeAnalyzer.scala:145-156`). This is "any instance", built. It is the code R-1491 records.
- The library has the shape: `opr COMPOSE[\A,B,C\](f: B->C, g: A->B): A->C` (`Library/FortressLibrary.fsi:35`). Its uses in the library pass fields and parameters of one arrow type (`Library/FortressLibrary.fss:4090`, `:4094`; `Library/Generator2.fss:492`; `Library/Sparse.fss:195`). None passes an overloaded name with the domain open. Not a rule either way.

### The curator's decisions

- P-48 sets the instance where the arguments leave a parameter unfixed; this case is not among its three (above). P-45, P-46, P-49 and P-51 choose declarations or retry inner calls; none picks this instance. P-60 and P-146 do not touch it. P-152 is about exclusion between declarations.
- P-181: "The order of declarations never decides a call: a rule of the language decides it, or the call is a static error." Its body names the declaration that a call names or runs. Here the order decides the call's instance, so its value (`Tag[\ZZ32\]` or `Tag[\String\]`), and on the compiled path the declaration passed. The verifier read P-181 as covering this (`checker-handoff-verified.md`, finding 1). So do I. Its ground is the curator's words: "it must be stable. It cannot differ between runs, or it must be a static failure if it's impossible to decide" (`explorations/coordinator/POSITIONS-history.md:4302`).
- The team said the same in 2016: "Order should not matter: declarations in a file, imports, declared parents, overload resolution, argument evaluation" (Steele, JuliaCon 2016, slide 17; `research/extracts/SteeleJuliaCon2016-extract.md:118-121`).

### Splits

- Arrow variance. The Working Draft and `Specification/` say contravariant. The restart says invariant. POPL 2019 keeps contravariance ([Sub-Arrow]; the extract records that the team weighed invariant domains in 2012 and kept contravariance, `ParkPOPL2019-extract.md:126-130`). By P-26 the 2019 paper, the later word, wins. Either way two instances remain, so the split does not change the answer.
- Freedom against stability. POPL 2019 allows any instance. P-181 asks for a stable rule or an error. This is not a split between team texts: the paper proves soundness for any choice, and P-181 adds stability. P-181 is the curator's decision, and it stands.

### Verdict

- No rule picks between `ZZ32` and `String`. Within one arrow, the intersection of the upper bounds gives that arrow's domain. Between arrows whose domains do not nest, nothing ranks them. So by P-181 the call is a static error, in the specification's words for the mirror case: nothing static fixes the static arguments, and the call writes them.
- An edge that no text covers: nested domains, as `hh(x: Shape)` beside `hh(x: Circle)`. There `Shape` is the greatest instance. Reading P-48's bound rule over the disjunction would take it; no text says so, and POPL 2019's [Solve-Step] would still choose either. By reading, not run. The reading that needs no new rule is the static error wherever more than one instance fits.

### The peers, context only

- Java 25, run: compile error. It fixes `T` at its bound `Object` before it chooses an overload, then finds no `hh` for an `Object`: 'incompatible types: cannot infer type-variable(s) T,U ... invalid method reference ... no suitable method found for hh(Object)'. With one declaration of `hh`, the call compiles.
- Scala 2.13.18, run (the compiler bundled at `ProjectFortress/third_party/scala/`): 'ambiguous reference to overloaded definition, both method hh in object P1 of type (x: String): Int and method hh in object P1 of type (x: Int): Int match expected type ? => ?'. With one declaration, the call compiles.
- C#, by reading, not run: type inference cannot fix a type parameter that only a method group's delegate parameter types mention, CS0411, even for one method.
- Julia, by reading, not run: the function value is the whole generic function, and each call dispatches at run time, as in Fortress's text (`functions.tex:227-234`). There is no static instance to pick.
- None lets the order of declarations pick an instance.

The peer programs, in the scratchpad, not committed:

    // Java: P1.java
    static <T, U> Tag<T> app2(Function<T, U> f) { return new Tag<T>(); }
    static int hh(Integer x) { return 1; }
    static int hh(String x) { return 2; }
    ... app2(P1::hh) ...

    // Scala: P1.scala
    def app2[T, U](f: T => U): Tag[T] = new Tag[T]
    def hh(x: Int): Int = 1
    def hh(x: String): Int = 2
    ... app2(hh) ...

## R-1113: what each source says

The finding: `rd[\T extends { A, B }\](x: T)` reads `x.v`, with `getter v(): Dog` in `A` and `getter v(): Animal` in `B`. The compiled checker takes the first getter of incomparable self type in its list, so the bounds' order decides `x.v`'s type (R-1113).

### The specification

- "the field access is evaluated to a call to a getter mapped from that identifier by the receiver. The type of the field access is the return type of its getter" (`Specification/basic/expressions/field-access.tex:24-27`). A getter is a method declaration with the `getter` modifier, invoked by the field access syntax (`Specification/basic/traits.tex:547-561`). Declarations of one name may overload when "They are all dotted method declarations" (`Specification/basic/declarations.tex:582-601`).
- Applicability: "A dotted method declaration P0.f(P) is applicable to a dotted method call C0.f(C) if C0 ≼ P0 and C ≼ P" (`Specification/basic/overloading.tex:232-234`). `T` is below `A` and below `B`, so both getters apply.
- Specificity: one dotted method declaration is more specific than another if its self type and its parameter type are strictly below the other's (`:364-367`). `A` and `B` are unrelated, so neither is.
- "For each functional application expression, it should be a static error if there does not exist a statically most applicable declaration for that expression" (`Specification/advanced/overloading.tex:67-69`). The one exception is an argument whose static type stands between a trait with a `comprises` clause and its listed types (`:79-87`). Not this case. Only there is a call typed by "the intersection of their return types" (`:701-705`, under `:690-693`).
- The Meet Rule for dotted methods binds declarations "provided by a trait or object C" (`:411-429`). A trait provides what it declares or inherits (`Specification/basic/traits.tex:584-592`). So a trait `AB extends { A, B }` without its own `v` would be refused, and every object that instantiates `T` must declare `v` at the meet. At run time each value of `T` therefore has one most specific getter: walk prints `Dog`. The bound `{ A, B }` is such a trait without a `v`. Nothing refuses the bound. The read on it has no most specific declaration, so the read is the static error.
- The setter half follows from the same text: a setter is a method too (`traits.tex:565-570`). By reading, not run.

### The restart, the papers and the code

- The restart: "the type of a procedure call is the return type of the statically most specific applicable visible declaration" (`Documentation/Specification/Prose/Language/overloading.tick:29-33`). Its rules ensure "the existence and uniqueness of a most specific applicable declaration (at compile time)", so that calls "are never ambiguous" (`:43-47`). Nothing on type variables.
- OOPSLA 2011: the rules make "the most specific declaration ... well-defined (i.e., unique) for any call" (`Papers/Types/rules.tick:15-17`). Functions only.
- Welterweight 2012: [T-Method] types `e.m(e')` only where the most specific applicable visible set is one declaration (`Papers/Welterweight/fig-expressiontypes.tick:63-66`; `fig-msa.tick:26-32`). Its receivers have a constructed type, so a receiver typed by a type parameter has no rule.
- POPL 2019: [MSAV] needs exactly one most specific declaration, `#(d, {σ}) = 1` (`Papers/Variance/resolve.tex:41-45`). Its receivers have a class type too.
- The team's checker at `a874948ac`: `getters.min(Ordering.fromLessThan(smaller))` over self-type subtyping (`scala_src/typechecker/impls/Common.scala:69`, unchanged). It takes the getter of least self type, the most specific, and has no branch for a tie.
- The checker's dotted-method path already applies the rule. The same read written as a method, `m(): Dog` in `A`, `m(): Animal` in `B`, `x.m()`: refused in both orders (below).
- The library: its type parameters of two bounds are `T extends { Number, MultiplicativeRing[\T\] }` (`Library/FortressLibrary.fsi:1784` and the lines after it). `Number` declares nothing (P-165), so no read there meets two getters. No practice either way.

### The curator's decisions

- P-181: "A call with no statically most applicable declaration is a static error, 'Ambiguous call', also at a type that holds no value, and among a unit's own declarations as through an api. The one exception is P-60's tie that a `comprises` clause covers."
- Its review asked him about a type parameter of two bounds, `g[\X extends { A, B }\](x: X)` calling a tied `f(x)`. He chose fork 1a, the static error, over 1b, typing the tie by the intersection of the tied return types (`git show b3b70055d0:explorations/compile-ladder/climb-batch-36/tie-rule-review.md`, section 2, step 9, fork 1; his answer "1a, of course", `POSITIONS-history.md:4302`). That fork's bounds excluded each other. P-181's words cover bounds that hold values as well.
- P-60 is the exception, and only for `comprises`. P-146 types `self` in a self-typed trait; not this case.
- Steele 2016: the order of "declared parents" should not matter (above). By our reading, the written order of a bound's traits is such an order.

### Splits

None. Every team text that speaks types a call only through one most specific declaration. None types a tie by the meet of the return types, except the revival's `comprises` case.

### Verdict

`x.v` on `T extends { A, B }` is a static error, 'Ambiguous call', in either order. The same holds for `XXXGetterBoundOrderChecker.test`'s `fld` pair. At run time nothing changes: each object's own getter runs. Typing the read by the meet of the getters' types would change P-181.

## The control runs

Each from `/home/user/fortress-settled/tmp/q/` (`ChkGetterBounds*` from `tmp/p/`), after the setup lines of the `fortress-repo` skill, by `bin/fortress compile P.fss`, then `bin/fortress run P` where it compiled. The first four are new, committed in `probes/` beside this file.

    ChkMethodBoundsAB:  ChkMethodBoundsAB.fss:19:12-15:
        Ambiguous method invocation T.m: of the declarations applicable to an argument of type (), none is more specific than every other: ()->Dog; ()->Animal.
    ChkMethodBoundsBA:  the same message, for { B, A }.
    ChkGetterBoundsOne: compiles; run prints "rd(C) ran".
    ChkOrInferWritten:  compiles; run prints "app2(hh) instantiates T at String".
    ChkGetterBoundsAB:  compiles, as the verifier found.
    ChkGetterBoundsBA:  ChkGetterBoundsBA.fss:19:12-14: Right-hand side has type Animal, but declared type is Dog.

## For the record

- **Defects.** None new. R-1491 and R-1113 stand as recorded. Their notes say the right behaviour is the curator's to decide. By this note it is settled: a static error for each, by P-181. The rows' notes can say so when a worker next writes them.
- **Sentences of the specification made false.** None: nothing was changed.
- **Decisions.** I read P-181 as covering the instance of R-1491, as the verifier did. Its letter names declarations. If the curator reads it as about declarations only, R-1491 stays his, with the options of `RANKED.md` item 3, and the team's texts still give no instance.
- **For FACTS.**
  - The compiled checker refuses a dotted method call on a receiver whose type is a type parameter of two bounds that each declare the method, none more specific: 'Ambiguous method invocation T.m: ... none is more specific than every other: ()->Dog; ()->Animal.', in either order of the bounds. Limits: compiled path, the compiler's prelude, a method with no parameters; walk not run. Without it, a worker would take R-1113's getter path as the checker's rule for reads on type variables. Evidence: `probes/ChkMethodBoundsAB.fss` and `probes/ChkMethodBoundsBA.fss`, at `eb1d89df0c`'s code, which equals `main`'s at `702d48f4b2`.
- **Commands.** Scala 2.13 from the bundled jars: `J=ProjectFortress/third_party/scala; java -cp $J/scala-compiler-2.13.18.jar:$J/scala-library-2.13.18.jar:$J/scala-reflect-2.13.18.jar scala.tools.nsc.Main -usejavacp -d . P.scala`.
- **Rules for the skills.** None.
- **Questions for the curator.** None needed. One is optional: does he want a new rule that picks an instance for an overloaded function value at a generic arrow, in place of the static error? No team source has one; Java and Scala refuse.
