<!-- The design of the probe dispatch: one compile-time answer to "may this declaration run with these values, and at which static arguments", read by the compiled dispatch method, the class plan, functions as values and the unboxing's rung C3; what becomes of each place that decides today, what a census of the two libraries shows, and the choices left to the curator. Written on d1bbbfa4ca, before the build, 31 December 2026. -->

# One answer to "may this declaration run?"

## The one place

`compiler/codegen/Arm.java`, an immutable value made at compile time. `Arm.of(declaration, shape, result)` answers for one declaration, for the form in which a dispatch method takes its values, and for the static type of the call. It writes no bytecode. It holds:

1. **The test** of each value: a type, as stem and arguments (the team's `TypeStructure`, which stays).
2. **The instance:** for each static parameter, what it must be equal to, above or below (a value's type, an argument of it, a declared type, or a static parameter of the dispatch method).
3. **What is left of the condition**, over the same terms.
4. **The hand-over:** where each value goes.
5. **The result type** at that instance.
6. At given static types of the values: *always*, *never* or *perhaps*.

This is the "dispatch semipredicate" of the team's last paper (`Papers/Variance/resolve.tex`), unfolded at compile time.

**The instance** (`basic/overloading.tex`; P-46, P-48). An invariant place fixes a parameter, and two such places must agree. A parameter's own value is only a lower bound. It is tested against the upper bounds, and no join is asked for, so `both(n, s)` applies. The instance is the meet of the upper bounds: the declared ones, those from contravariant places, and those from the result type. The last need no new argument at run time: the dispatch method's own result type, at its own static parameters, is the call's static type. They set the instance, not whether the arm applies; the Return Type Rule guarantees that one exists, so a failure there is a loud error. Sizes, booleans and operators follow the same rules.

**The number of values.** A dispatch method has one of three shapes: n values; one value that may be a tuple or `()`; or, for a varargs declaration, an array of any length. Each arm is read at the shape's number, through the reading of `takes`.

**The order** of two arms is the checker's (`OverloadingOracle`, for a class `MemberOracle`), asked at the shape's number. If two are equal there, the one that takes fewer numbers of values comes first: a plain one before a varargs one. A cycle stops the compile.

## What becomes of today's places

| place | becomes |
|---|---|
| `OverloadSet.generateCall`, with `calledWith` and `atTemplateParams` | writes the bytecode of an `Arm` and decides nothing |
| the lists for whole tuples and for elements; `VarargsExpansion` | the shapes |
| `OverloadSet.fLessSpecThanG`; `ClassPlan`'s `takesMore` and `moreSpecific`; `CodeGen.emitBodyGivenBy`, `methodOwner` | ask the one order. Whether a method *overrides* (`sameParameters`, `replaces`) is another question and stays |
| `CodeGen.declarationReceivedAt`, for functions as values | takes the first arm that is *always* at the arrow's domain; it refuses no set for its static parameters or varargs |
| `STypesUtil.reachedOverloadings` | adds varargs declarations and dotted methods |
| rung C3, later | takes the first *always* arm if all before it are *never*, else none. A small reader does this, and is compared with the run |

The class loader's own evaluator (`Naming.readPostfix`) asks a condition on sizes, on the descriptors. A condition that `takes` gives as unread refuses to compile.

## What a census shows

`trial/census.patch` writes a line for each arm of the libraries' 466 dispatch methods. Of 1576 arms, 1253 are plain, 24 run at the method's own static arguments, and 299 take theirs from the values.

- **The values fix the instance in all but 4 arms** (the hidden self parameter apart): `=` on pairs and on triples, `APPCOV`, `__elemsJoin`.
- **No arm takes a whole tuple or has varargs**, so the shapes cost the libraries nothing.
- **The plan's order and the dispatch's agree** on all 620 pairs of a class's methods with equally many parameters.

So plain arms keep their bytecode, which I check class by class. A generic arm whose instance is known at compile time calls it directly, without today's lookup, so the generic methods, many of them above HotSpot's inlining limit (F-585), should shrink.

## What it carries of the team's

- `generateCall` builds `return_type_structures` and never reads it: the start of the step for the result type. Karl Naden's notes of 2012 (`Papers/RuntimeInstantiation/`) plan that step case by case. David Chase's "Preliminary disabling of contravariance" (`c35aac139`) is taken back.
- "No constraint is overlooked" (`MethodMapping.tex`). Today one is: `one[\T extends Eq2[\T\]\](a: T)` runs for a `Sub`, on both paths, though only `Base` above it is an `Eq2` of itself (`trial/FBound.fss`). `T` becomes `Base`.

## The build

First, today's decisions move into `Arm`, with equal class files as the proof. Then three groups, the silent rows in bold:

1. **Instance and kinds:** **R-538** (dispatch half), **R-851**, **R-1257**, **R-1437**, **R-1568**, R-446, R-699, R-1486, R-1749, R-1815, R-1824, R-1845; in the same file R-499 and R-1212.
2. **Conditions:** **R-1587**, **R-1821**.
3. **Number of values, and the order:** **R-1308**, **R-1310**, **R-1726**, **R-1810**, R-1086, R-1228, R-1507, R-1724 (run-time half), R-1725, R-1792. It needs the code of `takes`, so it comes last.

R-509 is an accepted difference of walk. At edge case V5 walk is the wrong one.

## Decisions not taken

1. **A parameter that only the bounds of others touch**, `T` in `opr APPCOV[\T, A extends T, B extends T\](a: CovariantCollection[\A\], b: CovariantCollection[\B\])`. P-48, and the specification since 10 December, say its bound, `Any`. The team's library wants the join of `A` and `B`: its second `APPCOV` fails with "have no common supertype!". At `Any`, a list comprehension of five elements dies, where one of one element, which appends nothing, works: with `trial/bound-of-T.patch`, the second comprehension of `trial/ListComprehension.fss` stops with `CastError`, from `upward` in `CovariantCollection.fss`, which casts the whole to a collection at the element type. Without the patch both paths print the five squares. `trial/AppAny.fss` shows the `Any`. (a) The join where there is one, else the bound. (b) The bound, and the library's `CVReduction` changes. **I build (a), as today.**
2. **A generic arm with as many static parameters as the call**, one of which neither a value nor the result fixes. P-45 lines them up by position; P-48 says the bound. (a) The call's argument at that position. (b) The bound. No library arm is concerned. **I build (a), as today**, but a value that fixes the parameter wins, which ends R-499.
3. **The declaration that the static call chose** (the other half of R-538) runs at the checker's instance: `wrapAny(3)` at `ZZ32`. The specification, since 10 December, says at the bound, `Number`. (a) Stay, and amend the specification. (b) Follow it, and lose such functions' specialised instances. **I leave it as today.**
4. **A size that nothing fixes** (R-446). (a) Refuse at compile time. (b) The arm does not apply. Today it dies at run time. **I build (b)**: the gated `NatKnownSizeArm` compiles and runs today, and (a) would refuse it.

## Doubts

- **Written static arguments (R-1257).** The call has to name a dispatch without the declarations that it leaves out. Within a component that is a set of its own. Across components and for dotted methods, the loader has to be told; I have not tried it.
- **An instance at two unrelated bounds**, `T extends {A, B}`, has no class, in a static call either: "Unable to read serialized data for Intersection" (R-559, `trial/MeetStatic.fss`). The dispatch would die there too, loudly.
- **Operators** stand in a type's name, not among its descriptor's arguments. They need a reader of their own, and one value can fit at two operators.
