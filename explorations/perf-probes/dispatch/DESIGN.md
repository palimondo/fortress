<!-- The design of the probe dispatch: one compile-time answer to "may this declaration run with these values, and at which static arguments", read by the compiled dispatch method, the class plan, functions as values and the unboxing's rung C3; what becomes of each place that decided before, what a census of the two libraries shows, and how the open questions were settled. Written on d1bbbfa4ca before the build, 31 December 2026, and brought to what was built. "Today" is d1bbbfa4ca. REPORT.md says what the branch brings. -->

# One answer to "may this declaration run?"

## The one place

`compiler/codegen/Arm.java`, an immutable value made at compile time. It answers for one declaration, for the form in which a dispatch method takes its values, and for the static types of the values and of the call. It writes no bytecode. It holds:

1. **The test** of each value: a type, as stem and arguments (the team's `TypeStructure`, which stays).
2. **The instance:** for each static parameter, what it must be equal to, above or below (a value's type, an argument of it, a declared type, or a static parameter of the dispatch method).
3. **What is left of the condition**, over the same terms.
4. **The hand-over:** where each value goes.
5. **The result type** at that instance.
6. Whether the static types of the values say that it *never* runs. That it *always* does follows from the tests and the condition that are left: a reader asks whether the types meet them.

This is the "dispatch semipredicate" of the team's last paper (`Papers/Variance/resolve.tex`), unfolded at compile time.

**The instance** (`basic/overloading.tex`; P-46, P-48). An invariant place fixes a parameter, and two such places must agree. Each of an open number of values has a say. A parameter's own value is only a lower bound. It is tested against the upper bounds, and no join is asked for, so `both(n, s)` applies. The instance is the meet of the upper bounds: the declared ones, those from contravariant places, and those from the result type. The last need no new argument at run time: the dispatch method's own result type, at its own static parameters, is the call's static type. They set the instance, not whether the arm applies; the Return Type Rule guarantees that one exists, so a failure there is a loud error. Sizes, booleans and operators follow the same rules, but they have no bound: where nothing gives one, the call fails with a message that names the declaration and the parameter.

**The number of values.** A name has one set of declarations, whatever numbers of values they take. The dispatch method at a declaration's own signature takes n values; one value that may be a tuple or `()`; or, for a varargs declaration, an array of any length. Each arm is read at that number, through the reading of `takes` (`Arm.Listed`).

**A varargs declaration takes its values in two ways:** one by one, and all of them as one tuple, its expansion to one parameter (`basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters"). Another declaration can lie between the two: of `f(x: Any, ys: ZZ32...)` and `f(a: Any, b: Any)`, the first takes two values as `(Any, ZZ32)`, which is the more specific, and as the one value `Any`, which is the less specific. So the dispatch method asks it twice, each time at its own place in the order (`OverloadSet.Turn`, `OverloadingOracle.before` and `beforeTogether`). Who can stand for whom, in a class's plan, in the subsets of a set and among imported declarations, is asked for both ways (`OverloadingOracle.replaces`).

**The order** of two arms is the checker's (`OverloadingOracle`, for a class `MemberOracle`), asked at the shape's number. Of two methods it compares the types that declare them too, as one more parameter, in the overload set and in a class's plan alike. If two are equal there, the one that takes fewer numbers of values comes first: a plain one before a varargs one. The specification lets the choice between two equal ones be arbitrary (`basic/overloading.tex`, "Overloading Resolution"), and the checker refuses them, save where a third covers both. So it does for one tuple of several values. Where the checker lets a set without an order pass, the dispatch runs the first arm and does not say so. A cycle stops the compile.

## What becomes of today's places

| place | becomes |
|---|---|
| `OverloadSet.generateCall`, with `calledWith` and `atTemplateParams` | writes the bytecode of an `Arm` and decides nothing |
| the lists for whole tuples and for elements; `VarargsExpansion` | the shapes |
| `OverloadSet.fLessSpecThanG`; `ClassPlan`'s `takesMore` and `moreSpecific`; `CodeGen.emitBodyGivenBy`, `methodOwner` | ask the one order. Whether a method *overrides* (`sameParameters`, `replaces`) is another question and stays |
| `CodeGen.declarationReceivedAt`, for functions as values | stays: it names one declaration for the arrow type that receives the value, and the value is the dispatch method there. A value that no arrow type receives stays refused where a declaration has static parameters or varargs (R-1420), since one closure would have to answer at every instance |
| `STypesUtil.reachedOverloadings` | adds varargs declarations |
| rung C3, later | takes the first *always* arm if all before it are *never*, else none. `StaticChoiceJUTest` is a small reader that does this, and compares its choices with the run |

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

1. **Instance and kinds:** **R-538** (dispatch half), **R-851**, **R-1257**, **R-1437**, **R-1568**, R-446, R-699, R-1486, R-1749, R-1815, R-1824, R-1845; in the same file R-499, R-1212 and R-1822.
2. **Conditions:** **R-1587**, **R-1821**; R-406 and the first half of R-1389.
3. **Number of values, and the order:** **R-1308**, **R-1310**, **R-1726**, **R-1810**, R-1086, R-1228, R-1507, R-1724 (run-time half), R-1725, R-1792, R-1764, R-1848. It stands on the first rung of `takes`, `Signature`.

Last, four small pieces settle what was open: below.

R-509 is an accepted difference of walk. At edge case V5 walk is the wrong one.

## What was open, and how it is settled

1. **A parameter that only the bounds of others touch**, `T` in `opr APPCOV[\T, A extends T, B extends T\](a: CovariantCollection[\A\], b: CovariantCollection[\B\])`, runs at its bound, `Any`: `basic/overloading.tex`, "Overloading Resolution"; P-48; and the team's last paper gives up the join on purpose (`Papers/Variance/resolve.tex:1124-1145`). With that rule alone a list comprehension of five elements died, `CastError`, and one of a single element, which appends nothing, ran (`trial/ListComprehension.fss`; the trial's patch is in `5e397e0ee3`). The team's library wanted the join there. `CVReduction[\T\]` knows its `T`, so it now asks for its result at `T` (`Library/CovariantCollection.fss`), and the team's two `APPCOV` stand as they were. `trial/AppAny.fss` shows the `Any`.
2. **A generic arm with as many static parameters as the call**, one of which neither a value nor the result fixes, runs at that parameter's bound, not at the call's argument in its place: the same passage; `resolve.tex`, Solve-Step; P-48. P-45 lines two declarations up by position to say which may stand together, not at which type one runs, and `advanced/overloading.tex`, "Declarations with Static Parameters", calls the matching by position a restriction of the compiled implementation "that is not a rule of the language". Only written static arguments go by position (`basic/overloading.tex`, "Applicability to Named Functional Calls").
3. **The declaration that the static call chose** (the other half of R-538) still runs at the checker's instance: `wrapAny(3)` at `ZZ32`. By the same passage it is its bound under the call's static type, `Number`. This is an open defect, R-538, and not built here.
4. **A size that nothing fixes** (R-446) is open: item 35 of the review queue. Until it is settled the run fails with a message that names the declaration and the size. No declaration is passed over for it.

## What came of the doubts

- **Written static arguments (R-1257).** The syntax tree says that a call writes them (`staticArgsWritten`), and the code generator puts a mark on the name of what the call reaches (`Naming.WRITTEN_TAG`). Within a component the marked name is a set of its own. Across components and for dotted methods the class loader takes the marked template where there is one.
- **An instance at two unrelated bounds**, `T extends {A, B}`, is the intersection of the two, and the declaration runs there. An intersection has no descriptor, in a static call either: "Unable to read serialized data for Intersection" (R-559, `trial/MeetStatic.fss`). So a declaration that names `T` in its parameters or its body stops with that message (`XXXIntersectionInstanceInDispatch`), and one that names it nowhere runs. Where the values of `T` have one type below both bounds, that type stands for the intersection (`GenericInstanceBounds`), so that no program which runs today dies. Where the two bounds come from the values alone and can exclude each other, as from two functions, the run does not know whether the intersection is empty, and the declaration is passed over (`reader/RdArrowsAbove.fss`). R-559 itself stays.
- **A function held at a type above the one that is asked.** `box[\T\](f: Box[\T\] -> ZZ32)` takes a function on `Any`, and `T` is then open. An arrow's parameter type can lie at the asked type or above it, and the types above are few and known at compile time. So the arm has one way for each of them (`Arm.nextWays`, `Told`), from the nearest up, and the dispatch method tries them in turn (`ArrowDomainAboveCompiled`). A parameter of two values, `(T, T) -> ZZ32`, keeps the one way: no arrow class holds a function of one parameter as one of two (R-1708).
- **One value at a call that names a varargs declaration.** "A functional has a single parameter, which may be a tuple" (`basic/overloading.tex`, "Applicability to Named Functional Calls"), and what counts at the run is the type of the argument when it is evaluated. So a pair held at `Any` is its two elements there. Only an argument whose static type can hold a tuple is asked at the run (`CodeGen.evalOneOrItsElements`).
- **Operators** stand in a type's name, not among its descriptor's arguments. A reader of their own finds them there (`RTHelpers.argumentsOf`), and an error says so if a type is below two instances.
