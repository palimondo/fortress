<!-- The adversarial review of colliding JVM names, area 3: where the compiled checker's choices feed code generation (constraint solving order, bindings by name, getter choice, candidate order, the disambiguator's overloadings). Sites found, probes run, kinds, and reach. -->
# Colliding names and incidental order: the checker's hand-off to code generation (2026-12-17)

Brief: the reviewer brief of area 3 of the adversarial review of colliding JVM names (`README.md` beside this file). Base `8b74a844c4`, whose code is `main`'s at `abc2778730` (`git diff --stat 8b74a844c4 abc2778730 -- ProjectFortress Library build.xml bin` prints nothing). Worktree `/home/user/fortress-b3chk`, detached, seeded from the base build `/home/user/fortress-base42`. Nothing in the original tree was changed. JDK 25, `FORTRESS_THREADS=1`, the compiler's prelude (no `FORTRESS_LIBRARY=one`).

How each probe ran. Compiled: `bin/fortress compile P.fss`, then `bin/fortress run P`, from the probes folder. Walk: `bin/fortress P.fss`. Hash modes: `probes/chk-modes.sh <worktree> P run`, which compiles under the default identity hashes, `-XX:hashCode=0` and `-XX:hashCode=3`, each in a JVM of its own with a fresh copy of the caches, runs each, and compares the jars entry by entry.

## Site 1. A disjunction of constraints is solved by its first solvable branch

Where: `scala_src/typechecker/Formula.scala:567-572` (`slv`, `case Or(cs)`: the first branch that solves wins). The branches are a `Set[And]` (`Formula.scala:72`), built by `or` (`:219-226`). Each `And` maps inference variables, and an inference variable hashes by identity: its id is `new Object()` and its name is that object's `toString` (`nodes_util/NodeFactory.java:1166-1176`). Scala keeps a set of up to four elements in insertion order, and a larger one in hash order. The disjunction that matters comes from an intersection on the left of a subtype test: one branch per element (`scala_src/types/TypeAnalyzer.scala:145-156`). An overloaded function value has such a type, one arrow per declaration.

Kind: wrong result. The inferred static argument, which the run reifies, follows the declarations' order for up to four arrows, and the compile JVM's identity hashes from five arrows on. The paths also differ.

The probes: `app2[\T extends Object, U extends Object\](f: T -> U): Tag[\T\]` called as `app2(hh)`, where `hh`'s declarations take incomparable parameter types; the run prints the class of the `Tag` instance that `app2` made.

- `probes/ChkOrInferA.fss` (`hh(x: ZZ32)` declared before `hh(x: String)`): compiled `app2(hh) instantiates T at ZZ32`; walk `app2(hh) instantiates T at String`.
- `probes/ChkOrInferB.fss` (the same two declarations in the other order): compiled `app2(hh) instantiates T at String`; walk `app2(hh) instantiates T at ZZ32`.
- Both compile with no error. Each prints the same under all three hash modes, and its jars are equal (`0 differ`).
- `probes/ChkOrInferFour.fss` (four declarations, at `ZZ32`, `String`, `Boolean`, `RR64`): `ZZ32` under all three modes, `0 differ`. This is the control: four branches keep their order.
- `probes/ChkOrInferFive.fss` (a fifth declaration, at `ZZ64`): the default gives `app2(hh) instantiates T at ZZ64`; `hashCode=0` and `hashCode=3` give `app2(hh) instantiates T at String`. The jars differ in `ChkOrInferFive.class` (`1 differ`). In `javap -c -p`, the default compile reads the field `app2⟦FZZ64,FZZ32⟧` and casts `hh` to `Arrow⟦FZZ64,FZZ32⟧`, and `hashCode=0` reads `app2⟦CompilerBuiltin%String,FZZ32⟧` and casts to `Arrow⟦CompilerBuiltin%String,FZZ32⟧`. Walk prints `String` under all three modes.

The language gives no rule for this choice. `Specification/basic/inference.tex:73-77` says that a type parameter that a parameter type mentions inside an arrow "is fixed by the argument at that position"; here the argument fixes no single instance. Walk follows the declarations' order too, the other way round (walk's area, not reviewed). R-541 (fixed) and R-559 are near: R-541 was an intersection bound to a bare type parameter as one conjunct, and R-559's route 3 instantiates a bare `X` at the whole intersection. Neither covers an intersection against an arrow type with inference variables. No ledger row holds it.

Reach. microGPT's programs do not reach it today. They pass only single-declaration functions to higher-order calls: `rmsn`, `sm`, `rmsn_b` and `sm_b` to `rows` (`explorations/run-c4/src/MicroGptFlat.fss:24-30`, `explorations/apl/mg/MicroGptApl.fss:35-41`), and C5's `rmsn` and `sm'` likewise. C5's `each(signum, a)` passes an overloaded name, but `each` takes `f: RR64 → RR64` with no inference (`explorations/run-c5/fable/lib/ArrayAlgebra.fsi:17-18`). The representation work could reach it. One declaration per number or value type puts five or more arrows into one name, and then the branch order is an identity-hash order. Any generic higher-order function of the vocabulary or the one library, given such a name, then infers its static argument by hash.

What a fix must decide: which instance a call takes when an intersection fits several, or that such a call is a static error. Ordering the branches only makes the choice stable.

## Site 2. A getter read on a receiver of several trait types takes the first of incomparable getters

Where: `scala_src/typechecker/impls/Common.scala:59-70` (`getGetterType`: `getters.min` under the subtype order of the getters' self types; among incomparable ones the first in the list wins). For a type variable, the receiver's trait types come from its bounds in their written order (`Common.scala:102`, `Set(ts:_*)`, which keeps up to four in order).

Kind: wrong result on the compiled path, and a refusal of a valid program, both by the written order of a type variable's bounds.

The probes: traits `A` with `getter v(): Dog` and `B` with `getter v(): Animal` (`Dog extends Animal`), `object C extends { A, B }` with `getter v(): Dog = Dog`, and a generic `rd[\T extends { A, B }\](x: T)` that reads `x.v`.

- `probes/ChkGetterBoundsAB.fss` (bounds `{ A, B }`, `z: Dog = x.v`): compiles, prints `rd(C) ran`.
- `probes/ChkGetterBoundsBA.fss` (bounds `{ B, A }`): refused, `ChkGetterBoundsBA.fss:19:12-14: Right-hand side has type Animal, but declared type is Dog.`
- `probes/ChkGetterBoundsRunAB.fss` (`which(tag(x.v))`, `tag[\S extends Object\](s: S): Tag[\S\]`): compiled `tag(x.v) instantiates S at Dog`; walk the same.
- `probes/ChkGetterBoundsRunBA.fss` (bounds swapped): compiled `tag(x.v) instantiates S at Animal`; walk `tag(x.v) instantiates S at Dog`. The same under all three hash modes, `0 differ`.

`x.v` has both getters' types, so its type is their meet, `Dog`. The written order of a type's bounds is no rule of the language. No ledger row holds it.

Reach. None in microGPT's programs: their generics with two bounds are `T extends { Number, MultiplicativeRing[\T\] }` (`explorations/run-c4/src/FlatArrays.fss:14`), and `Number` declares nothing (P-165). Not linked to the representation work.

## Site 3. The trait body's bindings by name, the last one kept

Where: `scala_src/typechecker/staticenv/STypeEnv.scala:72-77` binds each method of a trait body separately, and `:138-139` keeps the last binding of a name. The list is the inherited methods and then the dotted methods, the latter from a set of index entries, which hash by identity (`impls/Decls.scala:111`, `:157`). So an overloaded method name's binding is one declaration, chosen by identity order.

Kind: suspicion, no run shows it. Its two readers are the binding's type and its modifiers. A bare method name used as a value inside the body is typed by the disambiguator's reference with all its overloadings, not by this binding. The modifiers are read for a functional reference's getter test (`impls/Functionals.scala:2264-2270`). A getter and a method of one name are refused before that ("Getter/setter declarations should not be overloaded with method declarations.", `probes/ChkTraitBodyMods.fss`, on both paths). What would show it: a reader of `getType` or `getMods` for an overloaded method name inside a trait body, compiled under two hash modes.

A crash met beside it, not of the class: `probes/ChkTraitBodyName.fss`, a trait with `m(x: ZZ32): ZZ32 = 1` and `m(x: String): ZZ32 = 2` and `k(): ZZ32 = do f = m; f(3) end`. It compiles (exit 0) and the run dies under all three hash modes: `java.lang.NoSuchMethodError: 'FZZ32 ChkTraitBodyName.\=m{…ChkTraitBodyName,fss!6!3-22,…ChkTraitBodyName,fss!7!3-24}(fortress.AnyType$Any)'` (the folder shortened here). The code generator calls the two dotted methods as one top-level function of the component, at their joined domain. Walk prints `O.k() = 1`. R-1013 is a sibling: a functional method of a generic trait named as a value inside the trait.

## Site 4. Candidates ordered by their file's full path

Where: `scala_src/typechecker/impls/Functionals.scala:1022-1027`. `place` sorts candidates by the span's file name, its folder included, then line and column. A tie keeps the first in that order: P-60's tie, a tie among arrows that no declaration gives, and one among duplicates (`:1349-1354`). `distinctOf` keeps the first of two candidates of one declaration (`:1093-1094`). That order is the stable sort's input order, which for a dotted call comes from a set of methods. R-1487's fix (`declaredBefore`, `:2108`) reads the file's name without its folder, so the two orders disagree across folders.

Kind: suspicion, bytes only, read in the code; no run shows it. The head is written as the call's first candidate. For a call through an overloaded name, the phase that marks overloaded calls sorts the reached overloadings again (`compiler/OverloadRewriteVisitor.java:109`, CHECKER-SKEPTIC.md section 4.3), so I found no reader that changes which body runs. What would show it: a P-60 tie between dotted methods inherited from traits of two apis in different folders, compiled from two tree paths, with the class files compared.

## Site 5. A typecase's type is a union in hash order

Where: `scala_src/typechecker/impls/Misc.scala:734-739`. The clause types go into a Scala set, then a `java.util.HashSet` (`toJavaSet`), and the union lists them in that set's order. The order is the types' structural hashes, the same in every run of one JDK, but no order of the program.

Kind: suspicion, bytes only (the union in a local variable's or a closure's descriptor); no run made. What would show it: a typecase with two or more clause types whose structural hashes fall in one bucket, compiled under another JDK or with renamed types, with the descriptors compared.

## Site 6. An inferred intersection as a static argument

Where: `Formula.scala:629-643`. A variable that no lower bound fixes takes the meet of its upper bounds, whose elements are listed in the order of a set. So two calls that meet `A` and `B` in two orders infer one Fortress type in two spellings, which would be two JVM classes.

Kind: crash first; the order question waits behind it. `probes/ChkMeetOrder.fss` (`tag2(fa, fb)` for `fa(x: A)`, `fb(x: B)`, `tag2[\S extends Object\](f: S -> ZZ32, g: S -> ZZ32)`) compiles and dies at its run: `java.lang.Error: Unable to read serialized data for Intersection??`. That is R-559, by a route that its four do not name: a parameter that two arrow arguments bound from above. Walk refuses the call: `Unification error: … Cannot unify B->ZZ32 … with S->FortressLibrary.ZZ32`. Once R-559 is fixed, the order of an intersection static argument decides its class's name, and the same probe would show it.

## Read and left: the disambiguator's overloadings

`scala_src/disambiguator/ExprDisambiguator.scala:440` and `:491` list a reference's overloadings in identity order, for up to four declarations. Since R-1487's fix the reference's type, its overloading type and its schema are sorted by place. Calls read the overloadings, but they sort their candidates by place first (site 4). No run of mine shows bytes that depend on that list (`CHECKER.md`, "Defects", says the same).

## Findings, most serious first

1. Site 1, wrong result: a static argument inferred from an overloaded function value follows the compile JVM's identity hashes from five declarations on (`ChkOrInferFive`: `ZZ64` under the default, `String` under `hashCode=0` and `=3`), and their order below that (`ChkOrInferA`, `ChkOrInferB`). The two paths answer differently. The representation work makes five or more declarations of one name likely.
2. Site 2, wrong result and a wrong refusal on the compiled path: the type of `x.v` for `x: T`, `T extends { A, B }`, follows the bounds' written order (`ChkGetterBoundsRunBA`: `Animal`, where walk gives `Dog`; `ChkGetterBoundsBA` refused).
3. A crash beside the class: an overloaded dotted method named as a value inside its trait dies with `NoSuchMethodError` (`ChkTraitBodyName`).
4. Site 6, a crash: an inferred meet of two upper bounds is R-559's fifth route (`ChkMeetOrder`). The order of its elements waits behind the crash.
5. Sites 3, 4 and 5, and the disambiguator's overloadings: suspicions, read in the code; each section above says what would show it.

## Defects

- Site 1, site 2, the bare method name's crash and R-559's new route are measured by the probes above. No ledger row holds the first three. This review adds no row; the README's step 3 gives them rows.
- Sites 3, 4 and 5 are read in the code, and no run shows them.

## Decisions

- **Inference is in the class.** The brief names "an inferred static argument" in this area. Sites 1 and 2 depend on order but write no colliding name: they change which instance runs. I took them as the class's "choice … with no rule of the language behind it", not as a separate kind.
- **Declaration order and bound order count as incidental**, like hash order. Dispatch runs the most specific declaration whatever the order of the declarations (`revival-changes.md`, "Dispatch and overloading"), and a type's bounds are a set. No decision of the curator covers it.

## For FACTS

1. **The compiled checker solves a disjunction of constraints by its first solvable branch, in the order of a set of branches.** Limits: the compiled checker. It is reached through an overloaded function value passed where a generic arrow type is expected. Up to four branches keep the declarations' order, and from five on the order follows the compile JVM's identity hashes. Evidence: `probes/ChkOrInferA.fss`, `ChkOrInferB.fss`, `ChkOrInferFour.fss`, `ChkOrInferFive.fss`; `Formula.scala:567-572`; `NodeFactory.java:1166-1176`. Detail: this report, site 1.
2. **The compiled checker types a getter read on a type variable of several bounds by the first of the bounds' getters whose self types are incomparable.** Evidence: `probes/ChkGetterBoundsRunAB.fss`, `ChkGetterBoundsRunBA.fss`; `Common.scala:59-70`, `:102`. Detail: this report, site 2.

## Commands

- `probes/chk-modes.sh <worktree> <probe> [run]`: three compiles of one probe under three identity-hash modes, each with a fresh copy of the caches, the runs, and a jar comparison by entry.

## Rules for the skills

- To show that an order of the checker follows identity hashes, use a set of more than four elements. Scala keeps up to four in insertion order: `ChkOrInferFour` is stable, and `ChkOrInferFive` varies.

## Questions for the curator

1. **Site 1's rule.** When an overloaded function value fits a generic arrow type at several instances, should the call be a static error, take one instance by a stated rule (as the meet or the union of the candidate domains), or keep the first branch in a fixed order? Evidence: site 1. Walk answers differently from the compiled path today.
