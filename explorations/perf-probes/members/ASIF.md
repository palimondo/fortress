<!-- What probe/together-2-asif builds over probe/together-2: a call at a type assumption chooses its declaration where the code runs, as far as the static parameters around decide it. How it works, what was run, what stays refused, the rows and facts as drafts, and how to merge it. 1 January 2027. -->

# A type assumption, decided where the code runs

The code of a generic function or type is written once, and every instance shares it. So a call at a type assumption in it cannot always know its declaration. Two things leave it open:

- **A condition of the assumed type's member.** `(self asif Bag[\T\]).size()`, where `Bag` declares `size` only where `T extends Shown`. The third rung of `probe/members` refused this (`70c4db8e7d`).
- **An assumed type that names a static parameter.** `(P asif Picker).pick(a asif T)` with `pick(a: Any)` beside `pick(a: Word)`. The call ran the declaration that the checker chose, for every `T`, without a word: the base `d1bbbfa4ca` prints `any, any, any` for `any, shown, word`. No clause is needed for it. Nobody had this one in the record.

Now the call tests at the run what the code leaves open, and answers as walk does, but in the forms that are refused by name ("What stays"). `70c4db8e7d`'s refusal is gone.

## What was built

- **`Members.runningUnder`** in the place of `undecided`: what a type has of a name under no condition, and then under each set of conditions that name static parameters in scope, each as the conditions themselves. `overloaded` reads the same list.
- **`OverloadSet.emitCondition`** tests one condition, for an arm of a dispatch as before, and now for code outside one.
- **A method at an assumed receiver** (`CodeGen.methodsGivenBy`, `emitOneOf`, in the place of `refuseUndecided` and `emitBodyGivenBy`). The calling code tests the conditions, the most of them first, and below them the assumed types and the values of the other arguments against the parameter types. Where nothing is open, one body is called directly, as before.
- **A function** (`OverloadSet.membersUnderAssumptions`, `generateDispatchAmong`). The small dispatch that a call with some assumed arguments had already gets a descriptor for each assumed argument, and tests that in the place of the value. So a declaration with static parameters is one among the others.
- **The descriptor that a dispatch holds a type against** (`TypeStructure.emitDescriptor`, `Arm.makeTypeStructure`). A dispatch on `Pair[\Any, B\]`, `Pair[\(), B\]`, or a pair at a tuple or an arrow type, died at the run, 'NoSuchFieldError: Class fortress.AnyType$Any does not have member field', on the base too. It read a field that only the classes of traits and objects have. My tests of an assumed type by its descriptor met it at once. `DispatchInvariantArguments` has the cases now.

**Two ways, and why this one.** The choice for a method could also go into a dispatch of its own, as a function's does. But the members of a type are not in a table of the caller's, and there are seldom more than two or three. So the tests stand in the calling code, and a call that nothing leaves open stays one direct call. For a function the dispatch was there.

## What it ends

| row | state |
|---|---|
| R-1216, a declaration with static parameters under a partial assumption | ends; `AsIfPartialGenericCompiled` |
| R-818, a call at some assumptions but not all | ends for an assumed receiver and an assumed self (`AsIfPartialReceiverCompiled`, `AsIfPartialMethodCompiled`). It stays for an assumed argument where the receiver is none, and for a functional method in a function's dispatch: `XXXAsIfPartialDottedArgCompiled`, `XXXAsIfArgumentConditionalOverloadCompiled`, `XXXAsIfPartialWithFunctionalMethodCompiled`. The row's reproducer was `XXXAsIfPartialMethodCompiled`; it can be `XXXAsIfPartialDottedArgCompiled` |
| the two draft rows of `record.md` on a clause that the scope leaves open, at a member and at a function | not to be opened; `AsIfConditionalMemberCompiled`, `AsIfConditionalOperatorCompiled`, `AsIfSizeConditionMemberCompiled`, `AsIfFunctionClauseCompiled` |

An assumed argument at a receiver that is none is another question: the receiver's run-time type can have more declarations than its static type shows. R-1217 and R-1251 (the chosen declaration has static parameters itself), R-1218 (a function of another component) and R-1219 (`self` is not the first parameter) stay too: none of them is about what an instance decides.

## What stays, and is refused

The three compiled ones ran the checker's choice without a word where the assumed type names a static parameter. Each has a test that asserts the right answer. The two of walk are finds beside the work.

Draft rows, in the ledger's form:

- compiled, a call at a receiver, or a functional method's self, that is assumed to have the type of a static parameter is refused: `(x asif T).greet()`, "Can't compile a call at a receiver that is assumed to have the type of a static parameter yet" | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/expressions/type-annotation.tex`, "Type Assumption" | `ProjectFortress/compiler_tests/XXXAsIfTypeVariableReceiverCompiled.fss` | siblings: R-818. Before, the value's own method ran: at `T = Named`, `Leaf greets` for `Named greets`. Walk is right. The body stands in the class of the instance's argument, which only the class loader knows.
- compiled, a method call at an assumed receiver is refused where the instance, or the value of an argument, can choose a declaration with static parameters, an abstract one, or one that takes the arguments as a tuple: "Can't compile a call of pick at the type assumption Picker yet, which can run a declaration that is abstract, has static parameters, or takes the arguments together" | NEGATIVE-VERIFIED | implementation gap (codegen) | the same | `ProjectFortress/compiler_tests/XXXAsIfGenericOverloadCompiled.fss` | siblings: R-1217.
- compiled, a call of an overloaded function is refused where an assumed argument can choose a declaration that takes it as a tuple's elements or in a varargs parameter: "Can't compile a type assumption at an argument of a call that a declaration can take with others as one tuple or in a varargs parameter yet" | NEGATIVE-VERIFIED | implementation gap (codegen) | the same | `ProjectFortress/compiler_tests/XXXAsIfTupleOverloadCompiled.fss` | siblings: R-1216.
- under walk, a parameter type of a method with static parameters of its own that also names the object's static parameter takes no argument: `Firsts[\ZZ32\]().first(Pair[\ZZ32, String\](1, "b"))` for `first[\B\](p: Pair[\T, B\]): T` in `object Firsts[\T\]`, 'Cannot unify Pair[\ZZ32,String\] … with Pair[\T,B\]' | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/inference.tex`, "The Static Arguments of a Call" | `ProjectFortress/tests/XXXGenericMethodAtObjectParameterWalk.fss` | met beside the work; the compiled path runs it
- under walk, a method with static parameters is passed over at a call on an assumed receiver, where the trait declares one without beside it: `(P asif Picker).pick(Word)` gives `any` for `shown`, and `P.pick(Word)` gives `shown` | NEGATIVE-VERIFIED | implementation gap (walk) | the same | `ProjectFortress/tests/XXXAsIfGenericOverloadWalk.fss` | siblings: R-922.

**Wording for F-325:** the compiled call at an assumption chooses by the assumed types at the instance that runs, by the conditions of the members there, and by the values of the arguments that are not assumed.

## Runs

On this branch, both libraries built with the last code. The class files of both libraries are those of `fcc32bcaa5`, byte for byte: 4,172 of them. So no call at an assumption in a library changed.

| what | result |
|---|---|
| the tests before the code, `7432011232` on the build of `fcc32bcaa5` | red, as foreseen: the three refusals of a condition, the two of R-818 and R-1216, and `AsIfCallsCompiled` with `Named picks Named` for `Named picks Leaf` |
| the prelude's tests with `asif`, a `where` clause, or a dispatch or overloading in their name | 259 green, the expected failures among them |
| the one library's tests of the same kind | 54 green |
| `programs/asif/`, `DispatchInvariantArguments` and the promoted tests on the one library, at four threads and at one | as walk, but for R-774's first line of `AmMem`, where walk is wrong |
| `StaticChoiceJUTest`, `ArmInLineJUTest`, `EntryJUTest`, `OverloadingJUTest`, `SignatureJUTest`, `DeclarationChoiceJUTest`, `KeptChoiceJUTest`, `TypeAnalyzerJUTest`, `TypeSchemaAnalyzerJUTest` | green |

Not run: a whole suite, the gate, a timing.

## For who merges it

- It starts at `fcc32bcaa5`. It changes `CodeGen` from `traitBody` to `partiallyAssumedCall`, `Members` at `beside`, `undecided` and `overloaded`, `OverloadSet` at the conditions, the descriptors and the dispatch among some members, and a few lines of `Arm` and `Signature`. `ClassPlan` is untouched.
- `CodeGen.emitBodyGivenBy`, `refuseUndecided` and `Members.undecided` are gone.
- `record.md` of `probe/members` has the two draft rows that now need not open.
- `git merge-tree` with `probe/together-2` at `097a478fa5` shows no conflict. That merge was not built.
