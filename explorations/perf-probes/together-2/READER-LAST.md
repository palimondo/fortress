<!-- The last reading of probe/together-2, where the probes takes, members and dispatch stand together: what the makers and the earlier readers could not see, in four pieces (a functional method as a value, the class plan's patch for members with a clause, the earlier readers' repairs, the type assumption's test at the run), with the program and the output for each finding, the repairs on wip/read-together-2-last with their tests, what was attacked and held, what stays open, drafts of ledger rows, and a verdict on each piece. Read at 417dc979cb and joined with 73a4f065da, 1 January 2027. -->

# `probe/together-2`, the last reading

**Verdict: ready with my commits.** By piece:

| piece | verdict | my commits |
|---|---|---|
| a functional method as a value, `7c03e6639c` | ready with my commits; it let invalid programs through | `68a24dbc74`, on `probe/takes` already as `72b571763f` |
| the class plan's patch, `da5ad14ad1` | ready; my commits mend a wrong value beside it that the base has too | `78191dc19b` |
| the earlier readers' repairs, nine commits | ready; I found nothing that they leave out | none |
| the type assumption's test at the run, `fcc32bcaa5..912d36f057` | ready with my commit, which joins it to `dispatch`. Its three refusals stay | `10a70ec5ec` |

The last repairs of `dispatch`, the order of varargs declarations and the two merges were the second reader's. I have that reader's commits merged in, and no finding on them.

"Base" is `d1bbbfa4ca`. "Compiled" is linked and run on the one library. The programs are in `programs/reader-last/`, and the first line of each says what it asks: `Fv` and `Fn` for the values, `Cp` for the class plan, `Rp` for the repairs, `As` for the assumption. The `Dv` ones, for dispatch, were begun before that piece went to the second reader.

## By weight

| | what | seen | state |
|---|---|---|---|
| 1 | A functional method named as a value in code whose static parameter has the name of the type's: its condition and its type were not checked. The base refuses these programs. `11950b511c` opened it, by ending an accident that had hidden it. | `FvCapture`, `FvCapture2`, `FvCapture3`: an invalid program runs, and the method is called at a type that it does not have | mended, `68a24dbc74` |
| 2 | An overload under a `where` clause ran where its clause fails, silently. It needs an inherited method, an override of it with wider parameters, and between the two the overload under the clause. On the base too. | `CpTop` to `CpTop6`: `cond` for `any`, where walk gives `any` | mended, `78191dc19b` |
| 3 | The same at one more place, silently, on the base too: an instance at which the overload under the clause has the same parameter types as the one that is due. Both bodies want one name in the class. | `CpSame`, `CpBoth` line 6: `Bag[\Any\]` gives `W` for `any` | open: `XXXWhereBoundOverloadSameAtInstanceCompiled`, draft 1 |
| 4 | A call at a type assumption died where two generic declarations differ in their bounds alone. `dispatch` gives such declarations class names of their own, and the assumption's dispatch did not know them. | `AsGenB`, `AsTypes2`: 'Unable to read serialized data' | mended, `10a70ec5ec` |
| 5 | A functional method at a self assumed to have its object's type ran the overload of an argument's value, and not of the type assumed for the argument. Silent, on the base too. | `AsObject`: `tag(Leaf asif Leaf, Word asif Any)` gives `word` for `any` | refused by name now, `10a70ec5ec`; draft 2 |
| 6 | The same for an assumed argument at a receiver that is no assumption, where only the receiver's object has the other overload. Silent, on the base too. | `AsArgBelow`: `word` for `any` | open: `XXXAsIfArgumentBelowReceiverCompiled`, draft 3 |
| 7 | Walk: an assumed trait's inherited overloads are left out beside one that it declares. Loud. | `AsUpper`, 'Unification error' | open: `tests/XXXAsIfInheritedOverloadWalk`, draft 4 |

**3, 5 and 6 are wrong values that no message tells of,** older than these probes. None is a reason to hold the branch. 3 has the same cause as `XXXWhereBoundOverloadDuplicateCompiled`, and the repair of one is the repair of both.

## The commits

| test, seen to fail | repair | what |
|---|---|---|
| `e02a2e1a0e` `XXXFunctionalMethodAsValueInScope`, `ed07711915` `FunctionalMethodAsValueWrittenCompiled`, `XXXFunctionalMethodAsValueWrittenRefused` | `68a24dbc74` | A reference to a functional method gets its type's static parameters under names of their own, apart from those in scope, and they are inferred also where the call writes the method's own. So R-1634 ends. |
| `f16c0bd3ff` `WhereBoundMemberTopOneLibrary`, `7e3db34342` `WhereBoundMemberLeavesSlotOneLibrary` | `78191dc19b` | `ClassPlan.answer` lets an overload that leaves a member at some instances stand as an arm that tests its clause, and never as the answer of the member's slot. Of two overrides, the one that is there at every instance counts. |
| `5116803e72` `AsIfGenericBoundsCompiled`, `XXXAsIfObjectSelfCompiled` | `10a70ec5ec` | The assumption's overload set is told the templates, as the component's sets are. An assumed argument beside a self of its object's type is refused by name. |
| `7e3db34342`, `5116803e72`, `43e619acff`: the expected failures of 3, 6 and 7 | none | open, see the drafts |

`WhereBoundMemberLeavesSlotOneLibrary` was not run without its repair. I saw each of its shapes fail in the `Cp` programs while I built the repair.

**Where they belong in a batch.** `68a24dbc74` goes with `11950b511c`, and applies to `takes` alone. `78191dc19b` needs `da5ad14ad1` and the plan as it stands on `together-2`; it does not apply to `takes`. `10a70ec5ec` goes with the assumption's rung, or last.

## The type assumption: the three questions

**Is each part needed, and does a call without `asif` pay?** Each part has a program that needs it, and the two halves answer different calls: tests in the calling code for a method, a dispatch among some declarations for a function. I would take nothing out. A call without `asif` pays nothing at the run: the class files of both libraries are byte for byte those from before, 606 and 3566. In the compiler, such a call leaves `assumedArgumentsCall` at its second line.

**`(x asif T).greet()` stays refused.** "Type Assumption" makes the given type both the static and the dynamic type of the value. So at `T = Mid` the call has to run what `Mid` gives, whatever the value's own class does. I read the classes of a small family of traits for it (`AsVarRecv`). The instance does know the class of `T`, but not the body:

- A trait's body is a static method in the class of the trait that declares it, and its first parameter has that trait's type. `T`'s class has neither the method nor its descriptor where `T` inherits the body. Java's lookup by inheritance would find a wrong one: below `Own`, `Named`'s `greet` is found by its descriptor too.
- The instance methods of `T`'s class do know which body runs. But they cannot be called on the value: its class extends the class of its first trait alone.
- Where `T` has overloads, `T`'s dispatch calls its arms on the value, so an override of the value's own class would run.

A right way is a table, for each trait, of the static body behind each of its methods. Every trait of every program would hold it, for a rare construct. There is a small half: where `T` is the value's own run-time type, the value's own method is right, and that is the common case, since `T` is mostly inferred from the argument. But the other case could be refused only at the run. I did not build it. No source asks for it, and I found no such call in the library or the demos.

The other two refusals stay too, for the reasons in `ASIF.md`. One is wider than it looks. A single declaration over `()` or with a varargs parameter in the overload set refuses every call at `asif T` of the name (`AsTypes`). It is loud and named.

**`DispatchInvariantArguments`.** The descriptor of `Any`, of `()`, of a tuple and of an arrow type among a type's static arguments now comes from where the run time keeps it. I ran 13 pairs of types through functions, dotted and functional methods, `typecase` and varargs, with the types nested (`AsDispatch`): each picks the declaration that I worked out by hand. Walk refuses the program at load. No class of either library changed.

## What I attacked

**1. Functional methods as values.** Names that meet and do not meet; plain, generic, conditional and inherited methods; written and inferred static arguments; bool, size and operator parameters; 20 places inside the type itself (`FvPlaces`, which the base refuses and walk runs alike); calls through names, closures, object expressions and across components. After the repair, each of my programs that the base accepts is accepted, and none of the invalid ones.

**2. The class plan.** Overloads under a clause as generic, varargs, tuple and functional methods, with size, boolean and trait conditions, at equal parameter types, with two conditions, two overrides and an abstract inherited member, over three types, in object expressions, and from another component (`CpGeneric`, `CpVar`, `CpEqual`, `CpEqualB`, `CpSize`, `CpTop` to `CpTop6`, `across/CpUse`). 37 classes of these are as their plans (`fortress.class.plan`).

**3. The earlier repairs,** each at generic code, varargs, tuples and the other path.

- Return types where a varargs declaration meets another, at one, two and three values, as functions, methods and across an override: the six pairs that break the rule are refused, and the three that do not are accepted (`RpReturn`). The Meet Rule's third declaration among varargs ones (`RpMeetVar`).
- Tuples that the run time puts together, read again by patterns, parameters, `typecase`, containers and varargs (`RpTuple`). Pairs at overloaded references in generic code (`RpPairGen`).
- Boolean conditions on methods, functions and with a size (`RpBoolWritten`).
- Where the clause fails, walk chooses the other declaration, and where there is none, it refuses. 13 calls of a generic method, dotted, functional, operator, inherited, written and inferred: none runs the method. Getters, operators, varargs and generic methods under a clause, directly and at an assumed type (`RpWalkWhere`, `RpWhereAsif`).

**4. The assumption.** Two independent conditions, one of them inherited, from a function, a local one, a function expression, an object expression and a method with parameters of its own (`AsConds`). Assumed types of many kinds: `Any`, traits, objects, numbers, function types, and instances of generic types (`AsTypes2`). Two static parameters, a repeated one, nested ones, sizes, results as numbers, booleans and objects, in generic objects (`AsMore`). Getters, subscripts, operators, arguments with effects, each evaluated once, and calls within calls (`AsPlaces`). Comprised traits and inherited bodies (`AsAcross`). Four threads give the same as one.

## What was run

On `8a3a83dbac`, which is `73a4f065da` with my commits: the tests of `one_library_tests/` and `compiler_tests/` whose names speak of `where` clauses, conditions, varargs, `asif`, dispatch, overloading, overrides, inheritance, functional methods or values, 192 and 553 runs, all as expected. Sixteen of my programs again, with the same output as before the merge. The class files of both libraries are equal to those of the tree before my commits.

Before that merge, on `10a70ec5ec`: the same lists, 186 and 510 tests, all as expected, and on `78191dc19b` `EntryJUTest`, `DispatchOrderJUTest`, `DispatchInferenceOrderJUTest`, `NarrowingBridgeOrderJUTest`, `OverloadingJUTest`, `SignatureJUTest`, `TypeAnalyzerJUTest` and `TypeSchemaAnalyzerJUTest`.

Not run: a whole suite, the gate, a timing, and `tests/` under walk. My commits touch no code that walk runs.

## Open, and on the base too

**Known:** a generic function at `()` dies, R-339 (`FvVoid`, `FnVoid`, `AsVoid`). Inference of a bool static parameter is refused, R-307 (`RpBool`, `FvBool`). References to overloaded generic names, R-1009 (`FvDeclR`). Walk at generic methods of an assumed receiver, R-922 (`RpAsifGen`, `RpWalkWhere`). A generic function bound to a name without a type, R-1010 (`FvAnyIn`). Walk's load check reads no `where` clause, and refuses `CpBoth`, `CpVar`, `CpTop2` and `CpTop6` by the Meet Rule: draft 10 of `READER-WHERE.md`. It refuses `AsDispatch` and `AsMore` by the same rule, where no clause stands. I did not look for the cause there.

## Drafts of rows

I asked the ledger for each, and found no row that says it.

| | gap | kind | source | test |
|---|---|---|---|---|
| 1 | compiled, at an instance where an overload whose `where` clause fails has the parameter types of another one, the class has one method for both and runs the failing one: `kind(a: W): String where { W extends Shape }` beside `kind(a: Any)` in `Bag[\Any\]` gives `W` for `any`. Walk is right | implementation gap (codegen) | `basic/trait-parameters.tex`, "Where Clauses" | `compiler_tests/XXXWhereBoundOverloadSameAtInstanceCompiled`; sibling of the draft on `XXXWhereBoundOverloadDuplicateCompiled`, one cause: the bodies need names of their own |
| 2 | compiled, an argument assumed at a type that is no object's, beside a self assumed to have its object's type, is refused where the functional method is overloaded: "Can't compile a type assumption at an argument of an overloaded functional method whose self is assumed to have an object's type yet". Before, the overload of the argument's value ran. Walk is right | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Assumption" | `compiler_tests/XXXAsIfObjectSelfCompiled`; sibling R-818 |
| 3 | compiled, a dotted call with an assumed argument at a receiver that is no assumption dispatches on the argument's value, where the receiver's object has an overload that its static type does not show: `n.pick(Word asif Any)` gives `word` for `any`. Walk is right | implementation gap (codegen) | the same | `compiler_tests/XXXAsIfArgumentBelowReceiverCompiled`; sibling R-818. To refuse it means to refuse nearly every such call |
| 4 | under walk, a call at an assumed receiver sees only the overloads of the first trait that has the name: `(Leaf asif Mid).m(1)` stops, 'Unification error', for `m(a: Word)` in `Mid` and `m(a: Any)` above it | implementation gap (walk) | the same | `tests/XXXAsIfInheritedOverloadWalk`. The team's comment in `DottedMethodApplication.make` asks whether its way is sufficient |
| 5 | compiled, a function or functional method with a varargs parameter dies as a value of an arrow type with a fixed number of parameters: `f: (ZZ32, ZZ32) -> String = many`, 'ClassCastException' at the call. Walk runs the plain functional method, and refuses the generic function | implementation gap (codegen) | `basic/functions.tex`, "Function Applications" | none; `FvVar`, `FnVar` |
| 6 | compiled, a reference handed to a function overloaded at `Any` and at an arrow type runs the one at `Any`: `p(kindOf)`. Walk runs the one at the arrow type | implementation gap (checker) | `basic/inference.tex`, "The Static Arguments of a Call" | none; `FvOver` line 1, `FnOver` |
| 7 | the compiled checker refuses references to generic functions inside a tuple argument: `one((ident, 3))` for `one(p: (ZZ32 -> ZZ32, ZZ32))`. Walk runs it | implementation gap (checker) | the same | none; `FvPair` |

**Rows that end:** R-1634, by `68a24dbc74` on both branches.
