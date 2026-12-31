# One plan of a class's methods

Probe `class-plan`, branch `probe/class-plan`: probe 2 and piece 10 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md`. The switch itself is on the branch `probe/class-plan-switch`, cut from this one ("How far the switch is", below).

## What the branch brings, and how a rung takes it

- `ProjectFortress/src/com/sun/fortress/compiler/codegen/ClassPlan.java` (new): the plan. For one trait or object it lists each slot of the class, a name and a descriptor, and what stands there. It reads the checker's index and nothing that a pass wrote.
- `ClassPlanComparison.java` (new, beside it): reads the class file that the code generator just wrote and names each slot at which it differs from the plan.
- `CodeGen.java`: 24 lines. Three calls of the comparison, each behind `ClassPlan.COMPARE_INTO != null`, a property that no build and no script of the tree sets; `exportedTraits()`; three helpers made visible to the package. `ManglingClassWriter.classFile` is visible to the package. No pass is changed.
- `explorations/perf-probes/class-plan/compare.sh`: the comparison over the two libraries, the compiled suites, the rows' programs, or one program with its plan printed. `differences.py` groups what it finds by the rows of `known.tsv` and exits with 1 where a difference has none. `rows.list` names the rows' programs; `programs/` holds those that no other folder has.

A rung takes both branches together: the first as it is, the second as the change of the class files. `probe/entry` lands before them: "With `probe/entry`" says how the two merge, and that was built and tested. Taken alone, this branch is a check that a rung of the code generator can run before and after its change. The rung must not write the plan again, and must not repair one of the seven passes for a row of "The rows that the switch closes": the repair is in the plan already.

What is left open: R-1389, R-1486, R-1310, R-1212 and R-1264, each with its design below; the half of R-1086 where some arguments fit both declarations, which is a refusal with a message now; and the edit of `STypesUtil.reachedOverloadings`.

A normal compile is unchanged. The byte oracle against the base build of `edd573470`, `oracle.sh /home/user/fortress-base-main`, run at `c7b9cb1e8`, exit 0:

    TOTAL jars 339, entries 33994, classes 26367, jars differing 0
    FLIPS 52, caught 52

The class check over both libraries' caches: `new: none`. The one edit of Java after that run is in `ClassPlan.known`, which only the comparison calls.

## The answer

Yes. One plan gives the methods that the seven passes give today, and the right ones where they fail.

The comparison, `compare.sh`, ends with `NEW: 0` each time:

| run | at | programs | types compared | slots | of them the first supertrait's class answers |
|---|---|---|---|---|---|
| the compiler's prelude and the one library | `d89859dd1` | 19 components | 395 | 22,729 | 10,935 |
| the compiled suites, on the prelude | `7d53e8fd5` | 1,471, of which 759 compile | 1,636 | 15,807 | 10,848 |
| `one_library_tests/`, on the one library | `7d53e8fd5` | 430, of which 396 compile | 723 | 9,038 | 7,388 |
| the rows' programs and this probe's | this report's commit | 43, of which 36 compile | 133 | 1,369 | 899 |

The one change of the plan between the first two commits is in `ClassPlan.known`: a trait of the component itself, seen through the component's own api, counts as known. It can only take `HIDDEN` lines away.

Every difference left is a defect of today, and each has its row or a draft of one ("The differences"). None is a defect of the plan. Two of today's defects that it brought to light run the wrong body in silence, as R-1688 does: draft 2, on both paths, and the second shape of R-1264. Draft 2 is no difference from the plan, since the plan too goes by the name alone; decision 8 changes that.

## What the passes were meant to do

**The rule.** A trait or object has the methods that it declares and those that it inherits; a declaration of a type below overrides one above at the same parameter types, or where it says `override` and takes every argument of the other (`Specification/basic/traits.tex`, "Method Declarations"). A call runs the most specific of the declarations that apply to the arguments (`basic/overloading.tex`, "Overloading Resolution"). Static parameters must line up place by place where one generic declaration is more specific than another (P-45).

**The design of the paper.** `Papers/Dispatch/body.tex` compiles this in one step per class. "Copy Inherited Methods and Assign Unique Integers" (`:1762`) copies each inherited declaration into the type and gives each method of the type a name of its own, `m$k`. "Rewrite Overloaded Dotted Methods" (`:2006`) then gives each declaration's own name `m` one method that chooses among the numbered ones that are at least as specific. "Linking and Final Assembly" (`:2090`) copies every inherited method, also from another component. So the paper has a plan: the set of the type's declarations, one own-body method each, and one choosing method each. It has no bridge, since it chooses by name and not by a JVM descriptor.

**The team's code** built two halves of it. `dumpMethodChaining` is the copy: it forwards each inherited declaration with a body to the static method of its trait, and leaves out what the class of the first supertrait has, since the JVM inherits that. `dumpOverloadedMethodChaining` is the choice, for the names that a type declares itself. Two things of the paper are missing in both: they ask per declaration, not per slot, so a declaration whose descriptor differs from the one that answers it gets no method; and the choice is only among names that the type declares.

**The later passes** each filled one such gap where a program met it:

| pass | added by the rung | the gap |
|---|---|---|
| `laterSupertraitBridges` | `rung-compiled-generic-bridges` | a slot of the first supertrait, answered by a declaration that a later supertrait brings |
| `overrideBridges` | `rung-override-compiled` | the slot of a declaration that an `override` at a wider parameter type removed |
| `tupleElementsMethods` | `rung-tuple-parameter` | a method that takes a tuple as one value, called with its elements |
| `narrowingBridges`, `genericNarrowingFinder` | `rung-compiled-one-library-walls` | a declaration again at a narrower result, so at another descriptor |
| `laterSupertraitOverloadNames` | `rung-compiled-later-supertrait-dispatch` | the choice for a name that the type does not declare itself |
| `startBridges` in the class writer | `rung-one-library-run-walls` | two passes that write one slot |

Each compares declarations by its own test of "answers", and each leaves out the shapes that its program did not have: generic declarations, functional methods, a type's own static parameters, conditional supertraits. The rows are those shapes.

## The plan

- **Members.** Each declaration that `STypesUtil.allMethods` gives for the type, at its instance there, with its static parameters renamed by their places. `overriddenNotProvided` gives those that an `override` removed: they ask for a slot and answer none.
- **The answer** at a member's slot is the most specific provided member that takes every call of it (`Answer.top`), with those more specific than it that some argument can reach (`Answer.below`). Two members with as many static parameters are compared place by place, as a call hands its static arguments to whichever declaration it reaches (P-45). Where the two differ only in a bound, the narrower one stands in `below`, never alone.
- **Conditional supertraits.** Each member is seen from the types that reach it, under the conditions of the extends entries that lead there (`View`).
- **The entries** (`classEntries`, `interfaceEntries`), each one of five kinds. An entry of an interface with code stands, on the switch branch, in an interface beside the trait's (decision 8):

| kind | what stands there |
|---|---|
| `BODY` | the declaration's own code |
| `FORWARD` | a call of the static method that holds the code, in the class beside a trait's interface |
| `BRIDGE` | a call of another slot of the value |
| `DISPATCH` | the choice, by the arguments, among the answer and those below it |
| `ABSTRACT` | an interface's method without code |

- An entry that the class of the first supertrait answers in the same way is marked `inherited` and written by nobody.
- The names and descriptors of a member's methods come from one place, `ClassPlan.Member.methodName` to `slot`.

## The differences

`compare.sh` reports a slot that the class lacks (`MISSING`), one at which another declaration can run (`OTHER`), arms in an order that hides one (`ORDER`, none found), two declarations that ask for one slot with two answers (`CLASH`), a method without a slot (`UNPLANNED`) and an unexported method beside an exported one of its name (`HIDDEN`).

| row | what the class lacks or gives wrongly | in the libraries | in the suites and the rows' programs |
|---|---|---|---|
| R-1695 | a method that the trait's api does not declare has no body for an object of another component that lists the trait later | 178 slots of interfaces, two for each plain method; among them `Integral.isNaN`, `Indexed.region`, `StandardTotalOrder.MAX`, `Boolean.asString` | `MethodNotInApi`, `UnexportedChoice`, `TestComparisonLibrary` |
| R-1697 | the bridge to a narrower result, of a functional method | 12: `CAP` of ten range types, `CMP` of `Char` and `List` | `FunctionalNarrowed`, `Compiled10/m`, `OprPa1`, `OprPa3` |
| R-1623 | the bridge to a narrower result, where a type names a static parameter | 9: `__ElemsOne.v`, `Singleton.x`, `MIMapReduceReduction.empty` and `join`, five ranges of `ActualRange2D` and `3D` | `NarrowAtParameter` |
| R-1354 | the table of an inherited generic method, asked of the wrong type | 2: `distribute` of `SumReduction` and `ProdReduction` | `XXXInheritedGenericBesidePlainMethod`, `TableOwnerAtInstance` |
| R-1464 | a trait's class holds the choice among generic methods as a static method that no finder calls | none | `XXXGenericMethodNarrowedBySubtrait`, `GenMet5`, `GenMet6`, `GenMet7` |
| R-1675 | a method at the type's own static parameter is no arm | none | `XXXMethodNarrowedAtTraitParameter` |
| R-1687 | a finder at a narrower bound | none | `BoundsApart` |
| R-1688 | the same, answered by the wrong body | none | `BoundsNarrower` |
| R-1696 | the table of an imported trait's generic method | none | `GenericOverloadOfImported` |
| R-1729 | an override at `Any` hides the object's narrower method | none | `XXXOverrideAnyBesideOwnNarrower`, `OverrideAnyInherited` |
| R-1740 | a method of the first supertrait's conditional parent runs, though replaced | none | `XXXLaterSupertraitConditionalParent` |
| R-1741 | an overload at a `where` clause's type is no arm | none | `XXXComprisesWhereDottedOverload` |
| R-1389 | `CLASH`: one finder name for two declarations | none | `XXXWhereBoundMethodOverloadCompiled`, `GenericMethodAtTraitParameter` |
| R-1264 | `HIDDEN`: an unexported method overloads an exported one, which the text forbids | 85 | `TestComparisonLibrary`, `UnexportedOverrideLib` |
| draft 1 | a generic method whose static parameter has the object's name | none | `GenericNarrowedSameName`, `InheritedAbstractMethodBoundSameName`, `InheritedAbstractMethodStaticParamSameName` |

R-724, R-1106, R-1230 and R-1486 stop the compile, so there is no class to compare; the plan of each was read with `compare.sh WORK PROGRAM`.

Not each missing slot is a call that dies today. A caller that knows every declaration chooses among them itself and calls the narrowest: `a CAP b` for two values of `Range2D`, compiled on the one library in a program that imports `RangeInternals`, runs. The slot is reached from a component that knows only the wider declaration, as in the program of R-1697.

Differences without effect on what runs, counted and not listed: `AGAIN`, a method that the class of the first supertrait has with the same code; `WORDS`, another way to write the same call.

**Methods that no code calls** (`dead` in `known.tsv`): own-name finders `m♙` of generic methods, dispatch methods at the join of their members' parameters that no declaration asks for, and trait finders with an arm that has no body. `evidence/Callers.java` searches every class file of both libraries for a call of a given name and descriptor: it finds none for them.

## The rows that the switch closes

"Prints" is what the program must print once the row is closed. Each was run on the switch's code (see "How far the switch is"). The gated name is that of the test on `probe/class-plan-switch`, in `ProjectFortress/compiler_tests/`.

| row | what in the plan closes it | gated test | prints |
|---|---|---|---|
| R-1464 | a trait's own finder holds the choice, as a class's does | `GenericMethodNarrowedBySubtrait`, `MethodsOfTwoSupertraits` | `REACHED`, `PASS` |
| R-1623 | a result narrowed to a static parameter asks for the wider slot too | `ResultNarrowedToStaticParameter` | `PASS` |
| R-1675 | declarations are compared at the type's instance with its static parameters open, so `m(x: T)` is a possible arm | `MethodNarrowedAtTraitParameter` | `PASS` |
| R-1687 | a generic slot under another finder's name gets a bridge, whatever trait is listed first | `MethodBoundWidenedBySubtrait` | `PASS` |
| R-1688 | decision 6 | `MethodBoundNarrowedBySubtrait` | `PASS`: `wide` at `String`, `narrow` at `Sq` |
| R-1695 | decision 8, second case: default methods in an interface beside the trait's | `UnexportedTraitMethods`, `UnexportedMethodAtTuple`, `UnexportedMethodsOfSubtrait`, each with its library | `PASS` |
| R-1696 | decision 5 | `GenericMethodBesideImported` with its library | `PASS` |
| R-1697 | functional methods take part in the bridges | `FunctionalNarrowedOfImported` with its library | `PASS` |
| R-724 | decision 5: an arm of a generic functional method | `GenericFunctionalMethodBesidePlain` | `PASS` |
| R-1106 | decision 7: the refusal is gone | `OverrideOverStaticParameterCompiled`, `OverrideAtInstanceCompiled` | `PASS` |
| R-1230 | decision 4: the refusal is gone | `OverrideGenericMethodCompiled`, `OverridePlainByGenericCompiled` | `PASS` |
| R-1244 | decision 7; the row is contested, and `programs/MeetAtInstance.fss` reproduces it on today's code | `MethodsMeetAtInstance` | `PASS` |
| R-1354 | decision 5 | `InheritedGenericBesidePlainMethod`, `InheritedGenericTwoStaticParameters` | `PASS` |
| R-1729 | the answer at the overridden slot has the object's narrower methods below it | `OverrideAnyBesideOwnNarrower`, `OverrideAnyInheritedNarrower` | `PASS` |
| R-1740 | the answer is the provided one, not the first that the first supertrait's class brings | `LaterSupertraitConditionalParent` | `PASS` |
| R-1741 | the comparison is made with the `where` clause's bounds | `ComprisesWhereDottedOverload` | `PASS` |
| draft 1 | static parameters are renamed by their places before the two are compared | `GenericMethodNarrowedSameParameterName` | `PASS` |
| R-1086, the half where no arguments fit both | the plan has both as arms, and one of them fits each call | `OneLibraryVarargsMethodOverloaded`, in `one_library_tests/` | `PASS` |

**A varargs method beside another of its name.** On the passes' code each such type stops the compiler with an exception, or its class fails verification. The plan tells which are safe: where no arguments fit both declarations, the type compiles and runs. Where some do, a dispatch would have to choose between an argument and an array of arguments, which no arm can test yet; the compiler refuses it, "Can't compile a varargs method beside another of its name with as many parameters yet, where some arguments can fit both." (`ClassPlan.varargsBesideAnother`; `XXXOneLibraryVarargsMethodOverlap`). R-1724, whose class failed verification at its load, is such a type and stops with this message (`XXXOneLibraryOwnMethodBesideVarargs`). So R-1086 stays open for its other half, and R-1724 changes from a crash at run time to a refusal. Not covered by either: a varargs method beside a plain one with *more* parameters, draft 3.

The rows that it leaves open:

- **R-1389** belongs to the names (decision 9). `XXXWhereBoundMethodOverloadCompiled` stays an expected failure. Once closed it prints `PASS`, and so does `programs/GenericMethodAtTraitParameter.fss`, a second shape: one method at the trait's static parameter and one at its bound.
- **R-1486** is not in the plan of a class. The class of each object is right. The failing methods are the top-level functions that `emitOrphanedFunctionalMethods` writes for a functional method that a trait gives at one instance: it writes one for each object, and two objects give one descriptor. The repair is to key them by the declaration and its instance, not by the object. The writer is piece 3's. `XXXOprParamTwoObjectsOneInstance` and `XXXOprParamThroughSubtrait` stay as they are.
- **R-1212** is the same clash as R-1389 among top-level functions, so it is closed by the same names.
- **R-1310** asks a dispatch to test an arm with another number of parameters. The plan holds such arms already; the writer leaves them out as today, since the calls (piece 9) must choose in the same way, or a call would run one method through a trait and another through the object.
- **R-1264** is a refusal in the checker (decision 8, last case).

## The design of the switch

### Decisions

Each is decided here; none has a decision of the curator, except where one is cited. "Built" says what the branch `probe/class-plan-switch` has.

1. **What a slot is.** A name and a JVM descriptor at which some declaration of the type, its own or an inherited one, is called: the descriptor is that of the declaration at the type's instance of its trait. Beside it stand, for a plain declaration with a body, its own-body slot (`m♙`, the paper's `m$k`), by which a dispatch reaches exactly this body; for a parameter that is a tuple at the instance, the slot at the tuple's elements; for a generic declaration, its finder, and in a trait the finder's static half. The alternative, a slot for each declaration by its number as in the paper, needs no bridge, but every caller would have to name the declaration, also across components; the JVM name of today has the descriptor in it, and piece 11 is the place to change that. Built.
2. **The order.** The entries are written in the order of their keys, which hangs on no hash and no path. Among those that ask for one key, a provided declaration's comes before one that it answers. A dispatch tests its arms from the most specific to the least, by `OverloadSet.specificDispatchOrder`, ties by `ARM_ORDER`. Arms with another number of parameters than the asked declaration are left out as today (R-1310); the plan holds them, and the choice ends at the answer's own slot. Built.
3. **The one writer.** `CodeGen.writePlanned` writes each entry by its kind. `BODY` stays with the writers of piece 3, which write while the declarations are visited. `DISPATCH` is an `OverloadSet` that gets its members from the plan (`CodeGen.dispatched`). A method that a visited declaration writes at a planned slot stands before the planned one, as `CodeGenClassWriter`'s held bridges already have it. Built.
4. **A slot whose answer is of the other kind,** generic for plain or plain for generic (`Entry.apart`; R-1230). No call of one name reaches the other, so a `DISPATCH` stands there even with one arm: it finds the closure at the arguments' types and calls it. Built.
5. **A generic arm.** The arm calls the closure of the declaration as its own trait writes it: the table in the trait's class at the instance, the template by the trait's name and the trait's component, the trait's static parameters found from the receiver's descriptor. `OverloadSet.ForTraitOrObject` asked all of that of the type that dispatches, which is right for own declarations alone (R-1354, R-1696). It takes them from `ClassPlan.Member` now. A functional method's closure takes self first, wherever the declaration has it (R-724). Built.
6. **A narrower bound** (R-1688). An arm's own static parameter that no parameter's type names has no argument to be found from; the code took the empty type, which meets every bound. It takes the call's static argument at its place now, and the test of the bound that already stood there decides. A static parameter that an argument does tell is still found from the argument's run-time type, as before: P-45 has the choice made on the arguments. Built.
7. **Two slots that become one at an instance** (R-1106, R-1244, R-1623). Two descriptors that differ in the template can be equal at an instance, and a class file with one method twice does not load. The plan marks the methods that may give way (`ClassPlan.atInstance`), and the class loader leaves one out where another has its name and descriptor (`Instantiater`): first the code of the less specific declaration and dispatch methods, then a bridge to a slot of its own name, which could otherwise call itself. Of two declarations that meet, the more specific one of the template takes each argument of the other at that instance, so its code is the answer. Alternatives: a number in each own body's name, which is the paper's way but changes every name of the library; or a refusal at the instance, as walk refuses it, which the compiled path can only do at run time. Limit: where three declarations of one name stand in a chain in a type with two static parameters, and an instance of one of the two makes only the two wider ones meet, the one written first stays. No program of the tree has the shape. Built.
8. **A trait of another component.** A component writes the class of its object by what the apis say. So:
   - *A method that the api declares* (R-1697): the object's own plan has its slot at the declared descriptor, functional methods as well. Built.
   - *A method that the api does not declare* (R-1695): only the trait's component calls it, and only it can write it. It writes a JVM default method, which calls the static code in the trait's class, or chooses among several. An object of another component then has it, without knowing, but for two shapes, both found on 25 December before climb batch 46. Where the object's first supertrait is a trait of its own component below a wider one's trait, the JVM takes the wider method, which the object's class inherits, before the more specific default method (`XXXUnexportedMethodBesideSupertrait`). And where the api has another method of the same name, no default method is written (`XXXUnexportedMethodBesideExported`). The specification makes this enough: a trait may hold methods that its api lacks, if they overload none that the api has (`basic/components/source-code.tex`, "Export Statements"). The default methods stand in an interface of their own, `NamingCzar.unexportedMethods`, `T$UnexportedMethods`, which extends the supertraits of `T` and which `T`'s own interface extends. They cannot stand in `T`'s: the JVM initializes, with a class, each interface that declares a default method (JVMS 5.5), and `T`'s has a static initializer, for its run-time type, which can ask for the class that is being initialized. The first build of the switch had them there, and every program on the one library died at its start in `StandardTotalOrder$RTTIc.factory`, while the prelude showed nothing. `T`'s own interface leaves these methods out, since an abstract one there would override the default. A subtrait writes such a method again where its supertraits do not all give its answer. Alternatives: the run-time type in a class beside the interface, which `OverloadSet`'s one reader would then have to find for a trait and for an object apart, also behind a type variable; or default methods that the class loader adds, which hides them from the comparison and the class check. Built.
   - *One whose name a method of another component has* (draft 2): the two must not interact, as the designers' paper says (`Papers/Dispatch/body.tex`, "Conclusions and Future Work": "third parties extending T should not be prevented from using the name m as a method name, and the two methods ... should not interact"). So the JVM name of a method that an exported trait has and its api lacks bears its component. Two unrelated traits of one component can each have such a method, too, and an object of another component can extend both; so the name also bears a trait: the first, by name, of the traits whose methods of that name some type of the component joins, itself alone where none does. A type of the component that joins two has passed the checker's overloading rules, so one slot serves them; two that no type of the component joins stay apart, whatever another component does. In the plan that is one line, in `Member.methodName`: the hidden declaration asks for a slot of its own, and a declaration of the same component that overrides it answers there by a bridge, while another component's never does. Every caller in the component must use the same name, and the callers are piece 9's and piece 3's, so this comes with the merge of `probe/entry`. Not built. Walk needs the same rule in its lookup.
   - *One beside an exported method of its name* (R-1264): the specification forbids it. The checker should refuse it, the plan names each (`HIDDEN`), and the code follows what the api says. The libraries have such methods, so the refusal comes after they are repaired.
9. **Two declarations of one finder** (R-1389, and R-1212 for functions). The name of a finder and of a template has the parameters' bounds from the header and none from a `where` clause; two declarations that differ there alone get one name. The plan sees it (`CLASH`). The repair is in the names: the bounds of the `where` clause take the header's place in `FnNameInfo.boundsFor`, at the declaration and at the call alike. The second shape asks for one thing more: a static parameter of the trait stands in the name by its place, not by its bound. That is piece 3's and piece 11's file. Until then the clash should stop the compile with a message, in place of a class that does not load. Not built.
10. **`STypesUtil.reachedOverloadings`** asks whether the receiver's dispatch at a declaration `m` runs `d`, and says yes where self stands at the same place and `d` has no static parameters of its own. The second half was true of the passes, not of the language: a generic `d` runs there as well once R-1464 and R-724 are closed. The question becomes the plan's: same place of self, as many parameters, `d`'s declared domain below `m`'s. The edit is to drop `&& getStaticParams(d.arrow).forall(_.isLifted)` at `receiverRuns`. It changes no answer of a program: calls that have a choice in the caller today become direct. Not built, since it changes the checker's output for the whole library, and is a change of its own with its own oracle.
11. **`functionalForwardingMethod`, `forwardToMember`, `forwardToPrincipal`** stay. They write methods of the component's class, not of a trait's or an object's, and call a slot that the plan has. They belong with the calls (piece 9). `emitOrphanedFunctionalMethods`, where R-1486 arises, is one more of these: see the row.

### Where the plan asks `probe/entry`

The other probe brings one function, `Entry.of`, that says in which JVM method a declaration's code stands. The plan decides *which* declaration answers a slot; the entry says *where* its code stands. So the plan asks it in one place, `ClassPlan.Member`:

- `Member.entry(place)` makes the entry of the member as its own trait declares it: `METHOD` at the trait's instance gives the finder and its table, `BODY` without an instance gives the template over the trait's own static parameters. The arms of a dispatch ask it for an inherited generic method. It is written and tested in the merge ("With `probe/entry`").
- `Member.methodName`, `desc`, `codeClass` and `staticDesc` still compute their names from `NamingCzar`. Each can become one call of `entry(METHOD)`. The merge does not need that, since the forms of `NamingCzar` that they use stay on `probe/entry`; it is a step of its own, and the comparison proves it.
- `NamingCzar.ownName` with `true`, the third name of a plain declaration, is `Entry.own` there.

### The order in which a rung removes the passes

The switch branch holds steps 1 to 7 in two commits after the tests, `793460f3e` and `37f055b3a`, and two repairs, `9ed22d4ff` and `196cf56a8`, since they were built together and proved together ("How far the switch is"). A rung takes them whole. If it must take them apart, this is the order, and the proof of each step: `evidence/SameMethods.java` compares the jars of both libraries method by method, whatever their order, and `compare.sh` must find nothing new.

1. *The writer beside the passes.* `writePlanned` writes each entry of `classEntries()` as a held bridge, before the passes run. A held bridge yields to a method that the class writes itself, and the first held one stands, so where plan and pass agree the pass's method is the one dropped.
2. *Out go the passes that write one call each*: `laterSupertraitBridges`, `overrideBridges`, `tupleElementsMethods`, `narrowingBridges` with `genericNarrowingFinder`, and `dumpMethodChaining` with `generateForwardingFor`. Proof: the jars hold the methods that they held, less the `dead` ones, plus the missing ones of the rows.
3. *The dispatch from the plan.* `generateTopLevelOverloads` takes its sets from `plan.dispatched`; `dumpOverloadedMethodChaining` and `laterSupertraitOverloadNames` go. Proof as in 2; an arm order that changes is listed, and `compare.sh` finds no `ORDER`.
4. *Bridges that meet* (decision 7): the flags and `Instantiater`. It must come before the refusals of R-1106 and R-1230 go, or those programs compile and then do not load.
5. *The arms of `OverloadSet`* (decisions 5 and 6), which closes R-1688, R-1696, R-1354 and R-724.
6. *The default methods beside the interface* (decision 8), which closes R-1695 but for one shape. `dumpTraitMethodSigs` goes here: the interface's abstract methods are entries of the plan too.
7. *The refusals* of `checkOverrideCompilable`, all but the one for a varargs method, which keeps the types where some arguments fit both.
8. *Not on the branch:* `reachedOverloadings` (decision 10), with an oracle of its own, and the names (decision 9) with piece 3 or 11.

The brief asks for a first step that changes no class file. There is none to have: the passes' gaps are what the passes are, and a plan that left them would need code that tells each gap apart, written to be deleted by the next step. Steps 2 and 3 alone would already close the rows whose slot was only missing (R-1464, R-1623, R-1675, R-1687, R-1697, R-1729, R-1740, R-1741, draft 1). What stands in place of an empty comparison is a comparison in which each difference has its row or its reason.

## How far the switch is

The branch `probe/class-plan-switch`, at `196cf56a8`, is whole for steps 1 to 7: the plan is the only place that decides which methods a trait's or an object's class and interface hold, the seven passes are gone, and each class holds what its plan says and nothing beside it. `CodeGen.java` loses 1,100 lines net. Not built, and not needed for the rest to stand: decision 8's third and fourth case, decisions 9 and 10, and the arms with another number of parameters (R-1310).

**The tests first.** The branch's first commits hold them: nine expected failures promoted, fifteen new tests, and two new expected failures with their link halves. On the passes' code, through the harness (`ONE_JVM=1 junit.sh old ProjectFortress/compiler_tests ...`, 2026-12-24T15:56:20Z):

    Expected failure: each run test below is red on the passes' code: AbstractMethodError (GenericMethodNarrowedSameParameterName, ResultNarrowedToStaticParameter, MethodBoundWidenedBySubtrait, UnexportedTraitMethods, FunctionalNarrowedOfImported), a wrong body's assertion (GenericMethodNarrowedBySubtrait, MethodNarrowedAtTraitParameter, MethodNarrowedThroughSubtrait, MethodBoundNarrowedBySubtrait, OverrideAny*, LaterSupertraitConditionalParent, ComprisesWhereDottedOverload), NoClassDefFoundError (GenericMethodBesideImported), IndexOutOfBoundsException (InheritedGeneric*), ClassFormatError (MethodsMeetAtInstance); each link of GenericFunctionalMethodBesidePlain (ClassCastException) and Override*Compiled ('Can't compile an override') is red
    Tests run: 50,  Failures: 26,  Errors: 0

The line was wrong of one test, `MethodNarrowedThroughSubtrait`: it passed there, so it observes nothing of the switch and is not on the branch. Some of the run's lines, one for each kind of failure:

    AbstractMethodError: Receiver class UnexportedTraitMethods$Second does not define or inherit an implementation of the resolved method 'abstract fortress.CompilerBuiltin$String secret(fortress.CompilerBuiltin$Object)'
    FAIL:  Par.same =/= Seq.same; through the conditional parent
    NoClassDefFoundError: GenericMethodBesideImported$Base$DefaultTraitMethods
    IndexOutOfBoundsException: Index 1 out of bounds for length 1
    ClassFormatError: Duplicate method name "m♙" with signature "(Lfortress.CompilerBuiltin$Object;)Lfortress.CompilerBuiltin$String;" in class file MethodsMeetAtInstance$Q⟦fortress/CompilerBuiltin$Object⟧
    ClassCastException: class com.sun.fortress.compiler.index.FunctionalMethod cannot be cast to class com.sun.fortress.compiler.index.Method
    Can't compile an override of or by a method with static parameters of its own yet.

Three tests came later, in a run of their own on the passes' code (2026-12-24T19:09:31Z), each run test red:

    Expected failure: each run test is red on the passes' code: MethodsOfTwoSupertraits by a wrong body's assertion, UnexportedMethodAtTuple and UnexportedMethodsOfSubtrait by AbstractMethodError
    FAIL:  Wide.generic =/= Left.generic; left first, generic, inside the narrower bound at run time
    java.lang.AbstractMethodError: Receiver class UnexportedMethodAtTuple$Second⟦...FZZ32⟧ does not define or inherit an implementation of the resolved method 'abstract ...
    FAIL:  narrow, wide, narrow =/= narrow, narrow, narrow; listed first, a string
    Tests run: 6,  Failures: 3,  Errors: 0

The last of the three failed otherwise than the line says: before its object that lists the trait later is reached, the one that lists it first runs the wider generic method, which is R-1464.

The varargs tests, on the passes' code (2026-12-24T19:55:41Z): `Tests run: 5, Failures: 5`. `OneLibraryVarargsMethodOverloaded` does not compile, `OptionUnwrapException`; the two `XXX` tests "did not satisfy compile_exception_contains". The tests of the regression below: `InheritedOverloadedGenericMethods` on the passes, `Tests run: 2, Failures: 1`, `NoClassDefFoundError: InheritedOverloadedGenericMethods$G$DefaultTraitMethods`; `InheritedOverloadedGenericImported` (2026-12-24T22:04:53Z), `Tests run: 2, Failures: 1`, `NoClassDefFoundError: InheritedOverloadedGenericImported$T$DefaultTraitMethods`.

**On the switch** (`37f055b3a`; what the two later commits of code were tested with stands after the list):

- The tests of the branch and those that use the mechanism, by their files: 174 on the prelude, 51 on the one library. `OK (300 tests)` and `OK (126 tests)`. `OneLibraryComponents` compiles the fourteen components, `OK (14 tests)`.
- `ant testOnly` for the unit tests of the code generator's orders (`ClosureTableOrderJUTest`, `DispatchInferenceOrderJUTest`, `DispatchOrderJUTest`, `ForwarderOrderJUTest`, `GenericFinderOrderJUTest`, `NarrowingBridgeOrderJUTest`) and `MethodSizeJUTest`: 21 tests, no failure.
- `compare.sh libraries`: 395 types, 22,730 slots, `NEW: 0`; `compare.sh rows`: `NEW: 0`. The patterns of the closed rows are gone from `known.tsv`; what is left known is R-1264, R-1389 and the varargs methods that the compiler refuses. `AGAIN` and `WORDS` are empty: no class holds a method that its superclass has, or another way to write a call.
- `link-check.sh` over both libraries' caches: `new: none`, `known: R-1698 6 times`.
- `compare.sh suites`: `NEW: 0`. On the prelude 1,493 programs, of which 785 compile; on the one library 430, of which 398 compile; 2,445 types, 25,880 slots, of which the first supertrait's class answers 18,853. `WORDS 2`, `R-1264 5`, `R-1389 1`.
- Every program of these suites that compiles on the passes compiles on the switch. Six compile that did not: `OverrideConditionalExtensionChecker`, and those of R-724, R-1230, R-1106, `InheritedFunctionalMethodStaticParamSameName` and R-1086. One refusal names its two declarations in the other order (`XXXOprParamTwoObjectsOneInstance`; its test reads the part before them).
- The byte oracle against `/home/user/fortress-base-main`, at `37f055b3a`: both sides run CC64Mandelbrot and CC64MandelbrotStored to `PASS`, the three quick checks of microGPT to `ALL PASS`, and `atomic runs PASS without FAIL: 24 of 24`. `TOTAL jars 339, entries 33994, classes 26367, jars differing 107`, `FLIPS 52, caught 52`, exit 1: the class files are meant to differ, and the next table says how. In the jars of the code generator only classes of traits and objects differ, and the closures named there; the stamped classes are instances of those.
- `link-check.sh` over the caches of the three quick checks: on the base `known: R-1696` 4, 4 and 9 times, on the switch none, `new: none` on both.

**The two later commits.** `9ed22d4ff` is the varargs rule: every `XXX` test that runs or links, and every varargs test, passes with it, `OK (99 tests)` on the prelude and `OK (71 tests)` on the one library. `196cf56a8` repairs a regression that no test of the tree shows, and that the skeptic's programs found. A type that inherits two overloaded generic methods and declares a third died at a call of an inherited one, `Unable to read serialized data for ...T☝g♙...`: the arm asked for the template under the name that a plain declaration has beside a dispatch, which no method's template takes. The passes run that program at a trait without static parameters, and die at a generic one. And the arm named the receiver's trait as this component's where another component declares it, `NoClassDefFoundError: ...$T$RTTIi`. `InheritedOverloadedGenericMethods` and `InheritedOverloadedGenericImported` hold both. After it, every test of a generic or overloaded method, by its text: `OK (466 tests)` on the prelude, `OK (208 tests)` on the one library.

**The libraries, method by method.** `SameMethods` over the caches of the passes and of the switch, both libraries together, 4,132 classes on the switch:

| | methods | what they are |
|---|---|---|
| added | 21 | the slots that the plan found missing: 9 of R-1623, 12 of R-1697 |
| gone from the interfaces | 184 | the 178 slots of R-1695, and six more: four at a tuple's elements, and two where an exported declaration of the trait shares the slot of an unexported one above it: each stands, with code, in the interface beside it. 40 traits have one |
| gone from the classes | 765, four of them the table fields of the closures below | the 296 that no code calls, and those that the class of the first supertrait has too |
| changed | 76 | 2 closures of `distribute` ask the right table (R-1354). The rest are dispatch methods of `=`, `CAP`, `FORWARD_CMP`, `narrowToRange`, `lmul`, `rmul`, `_{_}` and `JavaString`'s operators: the last arm calls the slot in place of the own body behind it, or runs without a test that always holds. The comparison shows that this is the same choice: it found no `OTHER` at these slots on the passes, and finds none on the switch |
| other flags | 320 | the mark by which one of two methods gives way at an instance |
| template classes gone | 4 | the closures of two choices with an arm that has no body, `cross` and `nest` of `Condition` and `SequentialGenerator` |

In microGPT's own components the same groups, and one more: `Diag.mul` and `Select.mul`, an object's generic method that takes every call of its trait's, were a dispatch over the two, whose second arm asked for a class that no component has (R-1696). They are the object's finder alone now, and the class file of `FlatArrays.Diag` falls from 13,987 bytes to 6,578.

**What it removes, and where the idea lives on.** The team's code among it:

- `dumpMethodChaining` and `generateForwardingFor`: a class inherits the methods of its first supertrait's class and forwards the rest. `ClassPlan.classEntries` with `Entry.inherited`, and the kinds `FORWARD` and `BRIDGE`.
- `dumpOverloadedMethodChaining`, with its three findings about an inherited declaration, that an own one shadows it, narrows it or stands beside it: `ClassPlan.answer`, `Answer.top` and `Answer.below`.
- `partitionByMethodArgCount`: `CodeGen.dispatched` keys the sets by the number of parameters.
- `dumpTraitMethodSigs`: the interface's abstract methods are the entries of `interfaceEntries` of the kind `ABSTRACT`.
- The property `fortress.debug.overloaded.methods`, which printed how the choice among a type's methods was made, with `TTWtoString`, the printer of an extends entry that it alone used: `compare.sh WORK PROGRAM` prints each slot with its answer and the declarations below it.

The rest is the revival's: the six later passes, `narrowsReturnType`, `joinsTupleElements`, `parameterTypesAtInstance`, `laterSupertraitOverloadNames`, `mentionsTypeVariableOtherThan`, the sort of the written order, and `STypesUtil.allMethodsNotReplaced`.

One getter of the team's loses its last caller and stays: `FnNameInfo.getTrait_static_params`, which gives a field.

**What a rung has still to do with it:** the gate; the closing of the rows; and the entries of FACTS that name a pass that is gone. F-338, F-378, F-400, F-436, F-455, F-490, F-561, F-563 and F-584 do. What they say of the language and of the calls stands. Of the limits that they give, these fall: in F-400, the refusal at static parameters (R-1230, R-1106) and the call of one parameter alone (R-1729); in F-436, the pass that leaves out generic methods, functional methods and types that name a static parameter; in F-490, the declaration with static parameters of its own (R-1464) and the `where`-clause variable (R-1741).

## With `probe/entry`

`probe/entry` at `de8742fc4` was merged with the switch at `196cf56a8` in a scratch worktree, built and tested there. Neither branch holds the merge, so each can land alone.

**How a gather resolves the conflicts.** Git stops at `OverloadSet.java` (8 places) and `CodeGen.java` (5). The report of `probe/entry` names one conflict, since it was tried with this branch and not with the switch. The rule for all of them: the plan says *which* declaration answers, the entry says *where* its code stands. The resolution is in `with-entry.patch` beside this report:

    git merge --no-commit -X ours probe/entry        # on the switch; the other way round, -X theirs gives the same tree
    git apply explorations/perf-probes/class-plan/with-entry.patch

`-X` alone does not compile: it only picks a side at the 13 places. The patch changes five files. By hand:

| file | place | what stands |
|---|---|---|
| `OverloadSet.java` | the imports | `HasTraitStaticParameters`, without `HasSelfType` |
| | `declaringTrait` (a new method of the switch), `makeTypeStructure` | the switch's method, whose body is the line of `probe/entry`: the trait's name with `declaringApi` |
| | the names of templates (`ownGenericFunctionName`, `chooseName`, `instanceArrowSchema`, `functionName`) | deleted, as `probe/entry` has it; `calledWith`, `ownStaticParams` and `firstOwnStaticParam` of the switch stay |
| | `generateAnOverloadDefinition` | the loop of `probe/entry`; the switch's `generateDefinitionFor` calls its form without a name |
| | `ForTraitOrObject.generateAnOverloadDefinitionInner` | the generic branch of `probe/entry`; the plain one behind the switch's `cg.dispatchesAt` |
| | `ForTraitOrObject.entry`, `generateClosureTableName`, `generateClosureTableOwner` | one new helper, `entry(f, place)`: `ClassPlan.Member.entry` for an inherited member, else `Entry.of` |
| `CodeGen.java` | `generateGenericMethod` | the names of `probe/entry`; the switch's branch by which an object's dispatch asks the table itself |
| | `genericMethodClosureName` and the constant after it | deleted; the constant is visible to the package, for `ClassPlan` |
| | the classes' methods | the switch's side: the seven passes and `dumpTraitMethodSigs` stay deleted. The two factories take `Entry.Call.CLASS` and `INTERFACE` |
| `ClassPlan.java` | `Member.entry` | new |
| `FnNameInfo.java` | a constructor | new: a method of the index by the name of the trait that declares it |
| `DeclaredMethod.java` | the constructor from a functional method | sets `_declaringApi`, which `probe/entry` added |

The two commands were run again on the branches' last commits: they give the tree that was tested. `main` at `b8b48f830`, which no branch takes, brings one conflict more with the switch, in `explorations/coordinator/tools/link-check/known.tsv`: both sides delete lines of closed rows, and all the deletions stand.

**Which repair of R-1696 stays: the plan's.** `probe/entry` lets the dispatch keep the inherited declaration at the inheriting type's instance, and names its trait with the api. That is enough where the trait has no static parameters, or has the inheriting type's own in their order. The switch asks for the declaration as its own trait has it, at the trait's instance, so a generic trait works as well (R-1354). In the merge the plan chooses the declaration and the entry names its code. Six programs, on the merged code generator and on two copies of it, each without one of the two repairs:

| program | both | without the plan's | without the entry's |
|---|---|---|---|
| `OverloadedImportedMethod`, `ImportedGenericAtOwnType` (tests of `probe/entry`) | `PASS` | `PASS` | `PASS` |
| `InheritedOverloadedGenericMethods` | `PASS` | `NoClassDefFoundError: ...$G$DefaultTraitMethods` | `PASS` |
| `InheritedOverloadedGenericImported` | `PASS` | `NoClassDefFoundError: ...Lib$T$DefaultTraitMethods` | `PASS` |
| `InheritedGenericBesidePlainMethod` (R-1354), `TableOwnerAtInstance` | `PASS` | `IndexOutOfBoundsException` | `PASS` |

So after the merge the two lines of `probe/entry` (`FnNameInfo.declaringTrait` and `OverloadSet.declaringTrait`, which put the api before the trait's name) are reached for own declarations alone and change nothing. The patch leaves them, since the entry should answer right whoever asks. The test of `probe/entry` stays as well. Its step 3b, R-1354, is done by the switch: a rung for piece 9 must not build it again.

**What was run on the merge:**

- `ant compileAll` and both libraries, exit 0. The class files of both libraries are the switch's, byte for byte: 588 and 3,544 compared, 0 differ.
- `compare.sh libraries`: 395 types, 22,730 slots, `NEW: 0`. `rows`: 146 types, 1,540 slots, `NEW: 0`. `suites`: 1,504 and 431 programs, 2,479 types, 26,210 slots, `NEW: 0`; what is known is the switch's `WORDS 2`, `R-1264 5` and `R-1389 1`. Two programs compile that do not on the switch, `XXXAsIfGenericTraitParamCompiled` and `XXXOverloadedFnValueArities`; none the other way.
- The tests of the switch, those of `probe/entry`, and every test of a dispatch or a generic method: `OK (760 tests)` on the prelude, `OK (369 tests)` on the one library. The unit tests of the entry, the chosen declaration, the orders, the stack maps and the size of a method: 12 classes, no failure.
- `link-check.sh` over both libraries' caches: `new: none`.
- The byte oracle with the switch as its base side, `oracle.sh SWITCH MERGE WORK`, exit 0: `TOTAL jars 339, entries 34912, classes 27184, jars differing 0`, `FLIPS 52, caught 52`. On both sides CC64Mandelbrot and CC64MandelbrotStored print `PASS`, the three quick checks of microGPT `ALL PASS`, and `atomic runs PASS without FAIL: 24 of 24`. So in the libraries and the model program the merge holds exactly the switch's classes. The base side also stands as the proof of the switch's last code, `196cf56a8`.
- The skeptic's programs of inherited, overloaded, generic and functional methods, against walk: right on the merge. One of them, a generic functional method with self second, dies on the switch alone, and the entry closes it (R-594).

## Drafts of new rows

Without numbers: draft 1, 2 and 3, in this order. `ledger.py check --rows` finds no broken rule in them but the open number.

| ? | compiled, an object dies, `AbstractMethodError`, at a call of a generic dotted method through the supertrait, where the object's own narrows the result and the inherited method's static parameter has the name of the object's: `gen[\R\]` in `trait Gen`, `gen[\G\]` in `object P[\R\]` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/traits.tex`, "Method Declarations" | `explorations/perf-probes/class-plan/programs/GenericNarrowedSameName.fss` | the class-plan probe | siblings: R-1464, R-1623. `genericNarrowingFinder` compares the two after it puts the object's static arguments into the inherited declaration, whose own `R` then is the object's. Walk runs it. Workaround: another name for the method's static parameter. |
| ? | compiled and under walk, a trait's method that its api does not declare is replaced, without an error, by a method of its name in an object of another component: the trait's component calls `s.secret()` and runs `object Mine extends Shape`'s own `secret()` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/components/source-code.tex`, "Export Statements" | `explorations/perf-probes/class-plan/programs/UnexportedOwnName.fss` | the class-plan probe | siblings: R-1695, R-1264. A declaration that satisfies no exported one is not visible outside its component, and the designers' dispatch paper says that the two methods "should not interact" (`Papers/Dispatch/body.tex`, "Conclusions and Future Work"). Nor does an object that extends two traits, each with its own `secret()`, keep them apart, whether the traits are of two components (`programs/UnexportedSameName.fss`) or of one that has no type below both (`programs/UnexportedTwoTraits.fss`). The JVM name and walk's lookup hold the method's name and no component. |
| ? | compiled against the one library, a call runs a plain method beside a varargs one that has fewer parameters and is more specific at the run-time types: `T.tag("a", y, y)`, for `y: Object` that holds a string, runs `tag(x: Object, y: Object, z: Object)` beside `tag(x: Object, rest: String...)` | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | `explorations/perf-probes/class-plan/programs/VarargsBesideMoreParameters.fss` | the class-plan probe | siblings: R-1086, R-1726. The sets of a type's dispatch methods are keyed by the number of JVM parameters, a varargs one counted once, so neither stands in the other's. The expansion at three arguments, `(Object, String, String)`, is more specific than `(Object, Object, Object)`. Walk runs it. For functions, `CodeGen.partitionByArgCount` holds the expansions. Workaround: another name for the varargs method. |

Beside these:

- **R-1264 has a second shape that runs a wrong body in silence.** `programs/UnexportedOverride.fss`: a trait `T` of a library replaces an exported method `m` of `Base` by one that its api does not declare. `First extends { T, Other }` answers `T.m`, `Second extends { Other, T }` answers `Base.m`. The row speaks of an overload; a replacement is the same missing refusal. Draft of a note: "Second shape: a trait whose unexported `m(x: Object)` replaces its supertrait's exported one; an object of another component runs one or the other by the order of its extends clause (`explorations/perf-probes/class-plan/programs/UnexportedOverride.fss`)."
- **R-1244 is no longer unobserved.** `programs/MeetAtInstance.fss`: `Q[\Object\]().m(s)` for `m(x: T)` beside `m(x: Object)` dies compiled, `ClassFormatError: Duplicate method name "m♙"`; the checker accepts the program, and walk refuses it at that instance. Decision 7 settles which runs.
- **R-1464 and R-1697 run a wrong body in silence too**, not only die. `programs/TwoSupertraits.fss`: where `B` and `C` narrow methods of `A` and the object lists `C` first, a call through `A` runs `A`'s generic method and `A`'s operator, each replaced by `B`'s.
- **R-1257 has a second shape, two generic declarations.** A compiled call that writes a static argument beyond the narrower declaration's bound, `f[\Object\](x)` beside `f[\U extends Shape\]`, runs the narrower one where the value of `x` is a `Shape`, for a function and for a dotted method. The static arguments that a call writes stand for the static parameters before declarations are compared (`basic/overloading.tex`, "Applicability to Named Functional Calls"), and walk runs the wider one. The cause is the row's: nothing tells the dispatch that the arguments were written. The switch does not change it. Program: `ProjectFortress/compiler_tests/XXXStaticArgBeyondNarrowedBound` on the switch branch.
- **Draft 2 at an object that lists neither trait first** dies: `AbstractMethodError` on today's code, `IncompatibleClassChangeError` on the switch, where the object has two default methods of one name and neither interface is below the other (`programs/UnexportedTwoTraits.fss`, `Later`; walk answers `AA`). The switch neither makes nor closes this; decision 8's third case does.
- **R-1389 has a second shape**: `programs/GenericMethodAtTraitParameter.fss`, a trait `G[\E\]` with `h[\X\](x: X, y: Any)` beside `h[\X\](x: X, y: E)`. A finder's name has each static parameter's bound in its place, `E`'s as well, so the two get one name. The passes and the switch write a class that does not load, `ClassFormatError`; walk runs it.
- **R-1086 and R-1724 change** with the switch: "The rows that the switch closes".
- **R-1354 and R-1729 have a second shape each**: `programs/TableOwnerAtInstance.fss` and `programs/OverrideAnyInherited.fss`.

## Sentences of the specification made false

None on this branch. The switch changes what the compiled path does and no rule; no `\revision` box names one of these gaps.

## Points to report

The brief names none.

## For FACTS

1. *Fact.* The code generator's class of a trait or object has a method at each slot (name and descriptor) that a declaration of the type or of a type above it asks for; `ClassPlan` computes them from the index alone. *Limits.* Methods of a class only, not the component's top-level functions, nor the run time's instances. *Wrong choice without it.* A new method per declaration, as the unboxed twin, written in one place and forgotten at the bridges. *Evidence.* `compare.sh`, `NEW: 0` over both libraries and the suites. *Section.* "The plan".
2. *Fact.* On the compiled path a trait's method that its api does not declare is known to that trait's component alone, so an object of another component gets it only by the JVM: from the class of its first supertrait, or from a default method that the trait's component writes. *Defect.* R-1695, which stays open for a method beside one of its name that the api has (`XXXUnexportedMethodBesideExported`), and a sibling of it, `XXXUnexportedMethodBesideSupertrait`: a class's inherited method comes before an interface's more specific default one. *Evidence.* `programs/UnexportedChoice.fss`. *Section.* "The design of the switch", decision 8.
3. *Fact.* A trait's JVM interface has a static field for its run-time type and a static initializer that fills it, and that initializer can initialize the objects that have the trait. *Limits.* Harmless while the interface declares abstract methods alone: the JVM initializes a class's superinterface only where that interface itself declares a method with code. *Wrong choice without it.* A default method in a trait's own interface: under the one library every program dies at its start, `ExceptionInInitializerError` from `RTHelpers.getRTTIclass`, and no program on the prelude shows it. *Evidence.* The switch's first build; any run test of `one_library_tests/` shows it. *Section.* "The design of the switch", decision 8.
4. *Fact.* 296 of the methods in the two libraries' classes are called by no class of them: own-name finders of generic methods, dispatch methods at a join that no declaration has, and static finders with an arm without a body. *Limits.* Counted in the class files, by name and descriptor without static arguments. *Evidence.* `evidence/Callers.java` with the output of `differences.py -v`. *Section.* "The differences".

## Rules for the skills

- `compiler.md`: before and after a change of what the code generator writes into a trait's or an object's class, run `explorations/perf-probes/class-plan/compare.sh WORK libraries` and `rows`: it names each method that a class lacks or that runs another declaration, whether a program calls it or not. The link check finds only the missing ones, and only where an object is made.
- `compiler.md`: to see what a class of a program should hold, `compare.sh WORK PROGRAM.fss` prints its plan.
- After the switch, a new kind of method of a class is a line in `ClassPlan.slots` and a case in `CodeGen.writePlanned`, not a pass.
- `compiler.md`: put no method with code into a trait's own interface (fact 3); its place is the interface beside it.
- `tests-running.md`: after a change of what classes hold, run each `XXX` test that runs, too, and compare which programs of the suites compile before and after: `compare.sh suites` lists the ones that do not.
- `build-and-caches.md`: a private caches folder that a rebuild of the tree outdated is not refused. The compiler checks the whole library again at each compile, more than 80 s, which looks like a hang. Copy the folder again after each build.
- `compiler.md`: a change of what a class holds is not shown by the prelude's tests alone. Run some run tests of `one_library_tests/` too: the 170 test files on the prelude passed where every program on the one library died.

## Commands

- `compare.sh WORK libraries`, then `suites`, `rows` or a program; its head says what each needs.
- `python3 differences.py -v PLAN...`: each difference in full.
- `javac -cp ProjectFortress/build:<the class path of bin/fortress_classpath> -d DIR evidence/*.java`, then `java -cp DIR:<the same> SameMethods OLD-CACHES NEW-CACHES`, and `... Callers JAR... < METHODS`.

## Questions for the curator

None that stops the work. Two decisions above rest on the team's sources and not on a decision of the curator, and a word against one would change the switch: decision 7, that the template's more specific declaration runs where two meet at an instance, which walk refuses; and decision 8, that a method which an api hides takes no part in the overriding of another component, which both paths do today.
