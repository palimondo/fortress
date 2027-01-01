<!-- What the record takes over from the probe together-2, where takes, members and dispatch stand together with what joins them, 1 January 2027: the rows that end, the drafts of the three branches that are not to be opened, rows that change, new rows as drafts without numbers, and the facts and the skills' sentences whose text changes. REPORT.md beside it says in which order it lands. By an Opus worker. -->

# The three together: what the record takes over

Each of the three probes has a `record.md` of its own. This one holds what the last commit brings, and what the other three say otherwise where all stand together. A test without a folder is in `ProjectFortress/compiler_tests/`, and programs without one are in `explorations/perf-probes/together-2/programs/`. "Step" is a step of the landing order in `REPORT.md`.

## Rows that end

### With step 4, a varargs declaration at each of its expansions

| row | what holds now | test |
|---|---|---|
| R-1510, R-1581 | The checker reads a varargs function at the expansion to the call's number of values, as it does a method. | `one_library_tests/OneLibraryVarargsExpansionOrder` |
| R-1331 | `{ k \|-> v }`, one pair at `xs: (Key, Val)...`, is one value. Its first half ends with `takes`. | `one_library_tests/OneLibraryVarargsTakesTuple` |
| R-1048 | The Return Type Rule reads a tuple of object types as one value, and the dispatch chooses right beside it. | `GenericBesideTwoObjectsWithin`, `GenericBesidePairAtWiderPair`, `OverloadReturnTupleDomain`, all three were `XXX…` |
| R-1827 | The class loader converts a value where the template casts it to a type variable that is a tuple or an arrow type at the instance. | `VariableBelowVariableAtArrow`, was `XXX…` |

R-1634 ends with `takes` (step 1), R-1507 and R-1310 with the third rung of `dispatch`, R-1538 with step 5, and R-1216 and a part of R-818 with the type assumption (`../members/ASIF.md`).

## Rows that change

- **R-1723** keeps walk's half, `tests/XXXVarargsExpansionTakesPair`. Compiled, a call gives a varargs declaration all its values as one tuple where no expansion takes them one by one, and a dispatch tries both ways (`one_library_tests/OneLibraryVarargsTakesTuple`, `OneLibraryVarargsBetweenImported`, `OneLibraryVarargsVoid`). More programs for walk's half: `TwoWhole.fss`, 'Failed to find any matching overload' at `q(3, true)`; `AsifTuple.fss`, with two assumed arguments; `alone()` for `alone(x: Any, ys: ZZ32...)`, 'The number of parameters (2) does not match with the number of arguments (0)' (`READER-ORDER.md`, "Open", 6).
- **R-538**, a note: with a varargs parameter the instance also decides how many values the declaration takes. `k[\T\](x: T, ys: ZZ32...)` at two values of the static type `Any`, a string and a 3, takes them as one pair, and the same pair held at `Any` as two values. Walk takes two both times (`order/Ge.fss`).
- **R-1308** ends with the third rung of `dispatch` for a declaration that takes the values one by one. For one that lies between the two ways of a varargs declaration it needs `93cc09a6fc` (`one_library_tests/OneLibraryVarargsBetweenImported`).
- **R-818:** one assumed argument beside one that is not, where only a whole tuple of a varargs declaration takes the two, is refused as the row says (`AsifTuple2.fss`).

- **R-1203,** a note: the checker does not hold the functions of a block against the overloading rules, and accepts two that tie (`check/Lp.fss`; `basic/functions.tex`, "Local Function Declarations"). The code generator refuses each block with two functions of one name, so this shows when the row ends.

## Drafts of the three branches that are not to be opened

| draft of | why |
|---|---|
| `takes`, `XXXGenericDottedBesidePairCompiled` | passes since `dispatch`, promoted in `f0392f159f` |
| `takes`, a dotted method that only its `where` clause bounds | ends with the second rung of `dispatch`; its program is `WhereDottedRunTime` |
| `takes`, `f[\U\](x: U): U` beside `f(xs: ZZ32...): ZZ32` | refused since `db31aa5669`. Walk still loads it, so the row opens for walk alone |
| `takes`, the valid pair that the rule of R-1544 costs | accepted, `DottedReturnsItsOwnTuple` |
| `takes`, a generic functional method and the one that it overrides, whose owners have other numbers of static parameters | `f8247e02cd` of `members` mends it, and the `record.md` there has the row, as fixed |
| `members`, `XXXFunctionalMethodWhereStaticArgument` | passes, promoted in `0c975024fd` |
| `members`, `XXXWhereBoundMemberOrderCompiled` | passes since `da5ad14ad1` |
| `members`, the two on a clause that the scope leaves open | end with the type assumption (`../members/ASIF.md`) |
| `dispatch`, `XXXFunctionalMethodTypeConditionCompiled` | passes, promoted in `f0392f159f` |
| `dispatch`, a type parameter at two places | the reader's draft below takes its place, with the cause |
| `dispatch`, `InheritedGenericAtTwoTypeVariables.fss` and `ImportedGenericAtTwoValues.fss` | both run here. The second program of the first, an own generic varargs method beside the inherited one, belongs to the draft on `order/Go.fss` below |

`ASIF.md` drafts three rows for what stays refused at an assumption. Its second, a call at an assumed receiver that a declaration can take with its arguments together, has one more test: `one_library_tests/XXXOneLibraryAsIfVarargsMethod`.

## New rows, drafts

From the reader of the order (`READER-ORDER.md`):

- on both paths an operator applied to two operands does not find a declaration with a varargs parameter: `s BUZ 3` for `opr BUZ(x: Any, ys: ZZ32...)` is 'Operator BUZ is not defined'. Beside an `opr BUZ(a: Any, b: Any)`, compiled, that one runs, without a word, though it is the less specific; walk runs the right one there | implementation gap (checker, walk) | `advanced/operator-definitions.tex`, "Infix Operator Declarations" | `order/Mh.fss`, `order/Mi.fss` | siblings: R-29. The chapter's note says that multifix operators are not yet supported.
- compiled, a function or a functional method with a varargs parameter dies as a value of a function type without one, `ClassCastException` at its call: `f(x: Any, ys: ZZ32...)` handed to `k: (String, ZZ32) -> String`, and to `k: Any -> String`. Walk runs the first and a plain functional method, and refuses the second and a generic function | implementation gap (codegen) | `basic/functions.tex`, "Function Applications" | `order/Mj.fss`, `order/Mk.fss`, `reader-last/FvVar.fss`, `reader-last/FnVar.fss` | siblings: R-1723 for walk at the second. Both readers found it.
- compiled, a call at a pair of two inherited generic methods, `k[\T\](x: T)` beside `k[\T extends Red\](x: T, y: ZZ32)`, dies, `ClassCastException` | implementation gap (codegen) | `basic/overloading.tex`, "Overloading Resolution" | `order/Go.fss` | siblings: R-1310.

From the last reader (`READER-LAST.md`). The first three are wrong values without a message, on `main` too, but for the part of the second that is refused now:

- compiled, at an instance where an overload whose `where` clause fails has the parameter types of another one, the class has one method for both and runs the failing one: `kind(a: W): String where { W extends Shape }` beside `kind(a: Any)` in `Bag[\Any\]` gives `W` for `any`. Walk is right | implementation gap (codegen) | `basic/trait-parameters.tex`, "Where Clauses" | `XXXWhereBoundOverloadSameAtInstanceCompiled` | siblings: the draft of `members` on `XXXWhereBoundOverloadDuplicateCompiled`. One cause: the bodies need names of their own.
- compiled, an argument assumed at a type that is no object's, beside a self assumed to have its object's type, is refused where the functional method is overloaded: "Can't compile a type assumption at an argument of an overloaded functional method whose self is assumed to have an object's type yet". On `main` the overload of the argument's value runs: `tag(Leaf asif Leaf, Word asif Any)` gives `word` for `any`. Walk is right | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Assumption" | `XXXAsIfObjectSelfCompiled` | siblings: R-818.
- compiled, a dotted call with an assumed argument at a receiver that is no assumption dispatches on the argument's value, where the receiver's object has an overload that its static type does not show: `n.pick(Word asif Any)` gives `word` for `any`. Walk is right | implementation gap (codegen) | the same | `XXXAsIfArgumentBelowReceiverCompiled` | siblings: R-818. To refuse it means to refuse nearly every such call.
- under walk, a call at an assumed receiver sees only the overloads of the first trait that has the name: `(Leaf asif Mid).m(1)` stops, 'Unification error', for `m(a: Word)` in `Mid` and `m(a: Any)` above it | implementation gap (walk) | the same | `tests/XXXAsIfInheritedOverloadWalk` | siblings: R-922. The team's comment in `DottedMethodApplication.make` asks whether its way is sufficient.
- compiled, a reference handed to a function that is overloaded at `Any` and at an arrow type runs the one at `Any`: `p(kindOf)`. Walk runs the one at the arrow type | implementation gap (checker) | `basic/inference.tex`, "The Static Arguments of a Call" | `reader-last/FvOver.fss`, line 1, `reader-last/FnOver.fss` | siblings: none found.
- the compiled checker refuses references to generic functions inside a tuple argument: `one((ident, 3))` for `one(p: (ZZ32 -> ZZ32, ZZ32))`. Walk runs it | implementation gap (checker) | the same | `reader-last/FvPair.fss` | siblings: none found.

From the reader of the overloading check (`READER-CHECK.md`). Each is so on `main` too, but for one program of the first, `check/B5.fss`, which dies there with a `VerifyError`:

- the checker accepts two declarations that share calls and have no order, where a type parameter stands at two places, or at the values of `T...`, and the other declaration has types there that exclude each other: `p[\T\](x: Object, y: T, z: T)` beside `p(a: Any, b: String, c: ZZ32)`, both applicable to `("s", "t", 3)`, the first at `T = Any`. Compiled, one of the two runs without a word; walk refuses most of these sets at load. `Formula.reduceOnce` keeps the meet of the types that a variable does not exclude, and the meet of two that exclude each other is Bottom, which nothing meets | implementation gap (checker) | `advanced/overloading.tex`, "Meet Rule", "Declarations with Static Parameters" | `check/TypeParameterTwoPlacesThree.fss`, `check/B1.fss`, `check/B3.fss`, `check/B5.fss`; to be accepted after a repair too: `check/TypeParameterAtTwoPlacesMeet.fss` | siblings: none found. This takes the place of `dispatch`'s draft, whose program is `TypeParameterAtTwoPlaces.fss`.
- the checker refuses a valid set in which a varargs declaration's expansion one by one ties with another declaration and its whole tuple decides the calls: an own `m(x: (Any, (Any, String)), ys: Any...)` beside an inherited `m(x: Any, y: (Any, String))` | implementation gap (checker) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | `check/Ti.fss` | siblings: none found.
- the checker refuses a function beside two functional methods of which one is the meet: `f(x: Object, y: String)` beside `f(self, y: Object)` and `f(self, y: String)`. Walk runs it | implementation gap (checker) | `advanced/overloading.tex`, "Meet Rule" | `check/B2.fss` | siblings: R-545, R-1446. `OverloadingChecker.meetRule` looks for a third declaration only where both have `self` at the same place.
- the checker refuses `override` on an own varargs method in the place of a generic inherited one of one parameter, and on `p(x: Any, ys: Any...)` in the place of `p(x: Any)`, 'has the modifier override and does not override any inherited declaration' | implementation gap (checker) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | `check/Ov.fss` | siblings: R-1725, `dispatch`'s draft on `OverrideOfSameHeader.fss`.

Found in putting the branches together:

- on both paths a map display whose one entry has a pair as its key and a pair as its value is read as two entries: `{ a \|-> b }` for `a` and `b` of the type `(String, ZZ32)`, at `opr {\|->[\K, V\] xs: (K, V)... }` | implementation gap (checker, walk) | `basic/expressions/aggregate.tex`, "Map Expressions" | `MapTwoPairs.fss` | siblings: R-1331, R-1723.
- compiled, two objects that inherit one operator method at static parameters with other bounds stop the code generator, 'Two arms of a dispatch method that their order cannot tell apart': `Five[\T extends Object\]` and `Six[\T extends Any\]` below `Holds[\T, OTIMES\]` | implementation gap (codegen) | `basic/trait-parameters.tex`, "Operator Parameters" | `TwoBounds.fss` | siblings: R-1486, the same at one instance, which ended; R-1519, walk at the same program.

## Facts whose text changes

- **F-75:** the sentence "At a tuple of object types the rule still compares the instances that cannot meet" goes, with its example, and so does what pins R-1048's. **F-174:** the checker's refusal of R-1048 goes from the sets that each path fails.
- **F-483:** "Beside a type parameter's type the rule reads the pair as written" goes: it reads it as it is grouped.
- **F-564:** "The compiled checker does not let them reach it (R-1510)" goes.
- **F-640:** the limit R-1827 goes (`MethodInstantiater.visitTypeInsn`).
- **F-641:** the limit R-1723 stands for walk. The compiled checker reads a varargs declaration's expansion to one parameter as taking a tuple.
- **New:** "**A call that gives a varargs declaration all its values as one tuple says so in the tree.** Its argument is a tuple expression with one element, the tuple (`STypesUtil.asOneArgument`). `DeclarationChoice` chooses it. The code generator hands over the elements of a tuple expression. It asks at the run whether the values fit one by one, where their types leave that open (`CodeGen.evalVarargs`), since that expansion is the more specific one."
- **F-572:** what `dispatch`'s `record.md` says of it holds, with the names of this branch: `Declared.at`, `Declared.ofOneTuple`, `declarationsAt`. Tests to add beside its own: `one_library_tests/XXXOneLibraryVarargsPairBesideOwnAny`, `XXXOneLibraryVarargsOwnReturnType`.
- **New:** "**A dispatch method asks a varargs declaration twice,** once for the values one by one and once for all of them as one tuple, each at its own place in the order (`OverloadSet.ArmCalls`, `OverloadingOracle.beforeTogether`). Whether one declaration can stand for another is a different question and asks both ways (`OverloadingOracle.replaces`)."
- **New:** "**A varargs declaration stands for one of each number of parameters, also where a type replaces an inherited method.** An own `m(x: Any)` takes all that an inherited `m(x: Any, ys: Any...)` takes, but has the parameters of its first expansion alone. So without `override` the two are refused by the overloading rules, on both paths."

## Sentences of the skills that change

- `references/compiler.md`, "The checker's gaps": the point on the Return Type Rule at a tuple of objects (R-1048) goes.
- `references/compiler.md`, "Type assumptions": its list of refusals changes by `ASIF.md`.
