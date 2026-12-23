<!-- The five trials for run 2 of climb batch 44, W5, M1, E1, F1 and A3: each repair tried, each works, with its patch and tests; where the place in the record is not the best one (the checker's join of tuples), where a named way would refuse a valid component (an operator parameter exported by two interfaces), what a test needs from rung P, what each changes in the class files, and how they fit together with G's patches and with run 1's. -->

# Five trials for run 2 of climb batch 44

Brief: the coordinator's of 2026-12-23, on the table "What is tried, and what is only read" of `coordinator/CLIMB-BATCH-44.md`. Base: main's code, the same from `26837a83fe` to `e2f37189e0`. Each trial is one change alone on that code, but for section 7. Line numbers are the base's. The probe changes no file of the original tree.

Files here: `patches/`, a pair for each trial, tests first and code second, each pair applying to main alone; `programs/`, the programs that this report names.

## 1. The outcome

**All five repairs work, and no step needs a design or a judgement.** None hits a program of the library or a test of the team's.

| Trial | Works as named? | Where the section must change |
|---|---|---|
| W5, the override's bridge | yes | Its test cannot call at the object's own type before P is in. The case without parameters belongs to it. |
| M1, the special types | yes, by the one line and one question | Nothing had lost its interface. Five callers get the component's name. |
| E1, one definition for two interfaces | yes, by the definition | An operator parameter must not go by its name. Two interfaces that share a part are one more accepted case. |
| F1, the inherited field | yes, the one line | It also refuses a missing setter. A field of an imported interface's trait stays accepted (R-1693). |
| A3, tuples of numerals | a smaller way than named | `tupleJoin` gets no new cases. It uses the two functions that have them all, and shrinks by 36 lines. |

## 2. W5: the override's bridge that makes a tuple

`override m(x: Any)` over an inherited `m(a: ZZ32, b: ZZ32)`, a call through the trait, compiled (R-1652).

**The repair.** `generateForwardingFor` gets a branch for an override with one parameter whose type is no tuple type, over a method with several. It writes `tupleMakingBridge`, which loads the parameters, makes the tuple and calls the override. `tupleElementsMethods` had the same body written out; it now calls that function too, so the code stands once.

**What the section must say otherwise.**

- **An override of a method without parameters dies too,** with another error: `override m(x: Any)` over `m()` compiles, and its class fails verification, 'Operand stack underflow'. The bridge passes the void value there (`OverrideAnyOverNone`).
- **The promoted test must call through the trait.** Today's `XXXOverrideAnyBesideTwoParamsCompiled` calls `O.m(n, n)` at the object's own type. That call hands a written pair to a parameter of type `Any`, which stops the code generator by R-1080, rung P's defect (`OverrideAnyOwnType`). The record already gives the gather that case, P with W. So W's own branch cannot show it.

**What else changes.** Nothing: the one library's 14 jars are the same. 36 tests of overrides, bridges and tuple parameters pass, and 5 of `one_library_tests/`.

The interpreter still refuses each of these programs when it loads them. That is the other half of the step (R-1650), and it was not tried.

## 3. M1: the special types by their interface's name

A program's own `object Character`, compiled against the one library (R-1495).

**The repair.** The line that enters each row under its bare name goes. A type without an interface in its name is then looked up under the name of the component that is compiled (`NamingCzar.byDeclaringApi`), as the section expects. `payloadObjectRow` does the same. So `fortressTypeIsSpecial` and `payloadObjectClass` take that name, `thisApi()` in the code generator's five calls.

**The question of the trial: no type of the library had lost its interface.** The prelude's 5 jars and the one library's 14 are the same, byte for byte. A copy that printed each lookup that only the bare name would have met printed none for either library.

**What the section must say otherwise.**

- The checker reads the table too. `impls/Misc.scala:682` refused a program's own `object FlatString` as a value: 'FlatString is a type of many values, not a value.' With the component's name it does not (`OwnFlatString`).
- The vector's subscript at `CodeGen.java:7187` needs no edit. `forSubscriptExpr` throws at its first line, so what follows never runs.

**What else changes.** Nothing. 104 compiled tests that name these types pass, the pair `XXXVecCtorLoad` in a second call with its link, and 14 of `one_library_tests/`.

## 4. E1: one definition for two interfaces

`twice` in two exported interfaces (R-1605).

**The repair.** Each function of the component is kept with the first declaration that it matched. A second match in another interface is the error. `existsMatching`, which answered whether, becomes `matching`, which answers which. The six blocks become one function for the kinds with one definition for a name: variables, traits and objects, dimensions, units. The file loses 47 lines.

**What the section must say otherwise.**

- **An operator parameter must not go by its name.** The section says that it has one definition for its name. It has not: `trait Fst[\opr OP\]` in one interface and `trait Snd[\opr OP\]` in the other are two traits with two methods, and both parameters are called `OP`. Recorded by name, that valid component is refused; I built it so once and saw it (`ExportOprParameter`). The block goes, and the check of the traits covers the methods.
- **Two interfaces that both contain a third are one more accepted case.** The third's declaration is one, seen twice. Today such a component's trait is refused, wrongly by the team's sentence, and the functions would have joined it. The check compares the two declarations' places (`ExportTwoWholes`).
- A function can also satisfy a variable of an arrow type, `half: String -> ZZ32`. It counts there too (`ExportArrowVariable`).

**Whom the refusal hits: nobody.** 22 components of the library, the test folders and microGPT export more than one interface. All but two export their own and `Executable`, and none of those declares `run`. The team's `Compiled1.i` is refused today as well, and `parser_tests/AbsFieldTest` is only parsed. The 13 of `compiler_tests/` and `one_library_tests/` were compiled again, with every export test there: 43 and 21 tests pass, and `Compiled1.i` with the new ones. The other nine, microGPT's four among them, I judged by their interfaces.

Dimensions and units could not be shown: an interface that declares a unit is refused before this check, 'Unbound type' (`ExportDimension`).

E2's defect shows in E1's messages when three interfaces are exported, since the lists are not emptied. It is the next step of the rung.

## 5. F1: the inherited field that nobody defines

`object I extends R end` under `trait R` with `y: ZZ32` (R-1641).

**The repair** is the one line in `isAbstractMethod`: the implicit getter of a trait's field is abstract where the trait is the component's own.

**What the section must say otherwise.**

- **A missing setter is refused with it.** `object I(z: ZZ32)` under `settable z: ZZ32` has a getter and no setter. It compiled, and died at the assignment (`FieldSetterUndefined`). The interpreter refuses it already.
- **A trait of an imported interface stays accepted, and dies as before** (`FieldOfApiUser`; the interpreter refuses it). The checker cannot tell there: the component behind the interface may give the field a getter with a body, and then the object needs none (`FieldOfApiConcreteUser`, which runs on both paths). That is R-1693. R-1641 closes for the component's own traits.

**Whom the refusal hits: nobody.** In the library only `QuickCheck.fss:130` declares a field in a trait, and its objects define it. The one library's 14 components compile without an error, `FortressLibrary` and its interfaces among them, which is what the count stage checks, and their jars are the same. The interpreter refuses such an object when it loads it, so no test of its suite holds one. 80 of 81 compiled tests with fields, getters, setters and abstract methods pass, and 29 of `one_library_tests/`. The one is `AbstractFieldUndefinedLink`, which asserts that the defect links; the patch deletes it.

`FieldDefinedWays` shows nine ways to define the field, all accepted. It passes on the base too. It is in the patch because a check that is too strict would fail there and nowhere else.

## 6. A3: tuples of numerals from a typecase and a label

`(c, d) = q` for a `q` from a `typecase` (R-1608).

**A better place.** `tupleJoin` rebuilds the expression case by case, in some fifty lines, and lacks two forms. Beside it stand two functions that have every form, the exits of a label among them: `resultLeaves` lists the results of a join, and `joinInto` converts each to a given type. So the patch adds no case. `tupleJoin` asks the first for the results, sees that each is a tuple and that their numerals' defaults give one type, and calls the second. The step no longer has to walk the body for exits.

**What the section must say otherwise.** Two more programs are cured:

- `if n = 5 then (1, 2) else throw Odd end` compiled and died, ClassCastException (`TupleJoinThrow`). A result that never comes back is now passed over, as it is for single numerals.
- `if c then (n, 2) else (3, n) end`, a numeral beside a value in each tuple, was refused (`TupleJoinTyped`).

**What else changes.** Nothing: 206 tests with numerals, tuples, labels and typecases in `compiler_tests/`, of which the two of the new test failed by a slip of mine in it, a clause that could not be reached; mended, they pass. 106 in `one_library_tests/` pass.

## 7. Together

On one tree, G's six patches, then these five:

- **One conflict,** between G and M in `methodCall`. After G, M's two lines there read `!NamingCzar.fortressTypeIsSpecial(receiverType, thisApi())` and `NamingCzar.payloadObjectClass(receiverType, thisApi())`. All else applies.
- **The one library's 14 components compile, and the jars are those of G alone.** So none of the five changes a class of the library.
- The tests of all six pass there. So does the gather's case of M and G, `OwnNameAndZero`.
- On run 1's patches, in the order C, J, D, all apply but two. M's meets G as above. A3's lies in `Functionals.scala`, which is in conflict there by the place that the gather already knows; on D's patches alone it applies.

Not run: a whole suite, step 7, the distance stage, and the count stage's own script. The distance stage's text edits still apply to the merged tree. No checker timing was taken: A, E, F and M time the count stage once, as the record asks.

## 8. The tests' failures on the base

    W5: link: IndexOutOfBoundsException: Index 1 out of bounds for length 1       Tests run: 2,  Failures: 2
    M1: OneLibraryRunOwnTypeNames, refused at FlatString as a value               Tests run: 2,  Failures: 2
    E1: ExportOneDefinitionTwice compiles; ExportTwoWholes is refused             Tests run: 3,  Failures: 2
    F1: AbstractFieldUndefined compiles: 'Saw wrong failure'                      Tests run: 1,  Failures: 1
    A3: 'Right-hand side has type OR((NaturalNumeral[\1,10,1\], ...'              Tests run: 2,  Failures: 2

Each passes on its change. No line `Expected failure:` was echoed before these runs.

## 9. Rows, facts, questions

**Rows.** W5 closes R-1652, M1 R-1495, E1 R-1605, F1 R-1641 and A3 R-1608. New: R-1693, the field of an imported interface's trait.

**Decisions** that no entry of POSITIONS covers: the check of E1 compares declarations by their place, beside the team's question whether one interface contains the other, which stays; A3's repair replaces the function's body in place of adding to it. `tupleJoin`'s cases are the revival's, not the team's.

**Sentences of the specification made false:** none found.

**For FACTS:** none beyond what the rows' closing says.

**Questions for the curator:** none.
