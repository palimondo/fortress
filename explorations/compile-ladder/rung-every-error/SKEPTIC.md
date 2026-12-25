<!-- The attack on rung S of climb batch 46, every error of a compile: which errors were hidden and were no follow-ups, found by the checker's listener over 3,300 programs, by errors put into 609 refused programs and by refused declarations put into 644 accepted ones; the five repairs, each with its test; what the old compiler told and the new one does not. -->

# Every error of a compile: the skeptic

**Verdict: approved, with the repairs below.** The steps of the check, the code generator's notes and the two tools are right as they came. The rules for a follow-up hid errors that stand by themselves, the check lost one kind of error that the old compiler told, and one repair of the worker had turned a crash into silence. All of that is mended here.

Paths in Java and Scala are under `ProjectFortress/src/com/sun/fortress/`, tests under `ProjectFortress/compiler_tests/`. "The worker's code" is `c9dba1957a`.

## What I attacked, and with what

| way | what it shows |
|---|---|
| A listener to the check (`StaticChecker.Listener`) that prints each error found and not shown, over 1,583 programs of the four folders on the prelude and 1,739 on the one library (`demos/`, `not_passing_yet/`, `one_library_tests/`, `tests/`) | every hidden error by its text, without a second compile |
| Six independent errors of four steps put into each refused program of the four folders, 609 programs | whether an error hides one that has nothing to do with it, in either direction |
| Four refused declarations put before the others in each accepted program of `compiler_tests/`, 644 programs | whether a refusal of the code generator leaves something behind that refuses a good declaration |
| The base build's compiler on 955 of the one library's programs, against this rung's | errors that are told no more |
| Some thirty programs of my own, one rule each; a link of four components of which one imports a refused api; the commands of `Shell` on both codes | below |

## What was wrong, and the repairs

Each test was seen to fail first, on the worker's code, or on the base's for the one that runs (`AnyValueJuxtaposed`). Each passes on the code of `d18d8c9e70`.

**1. An error in one part of a declaration refused all of it** (`FollowUps.scala`). `fb96368ae2` and `d18d8c9e70`, `XXXErrorsBesideRefused`: the worker's code tells 9 of its 17 errors.

- An error in a contract hid every overloading error of the function. No other declaration reads a contract, so it refuses nothing now.
- An ill-formed type of an object's parameter hid the missing body of an inherited method, and each clash of functions that take the object. It refuses the parameter and the construction now, not the type.
- An ill-formed return type, or an error in a body that gives a function its type, hid that the function is declared twice, or has no meet with another. It refuses what the function returns alone now. Only an error about a return type rests on that, which `OverloadingChecker` says by a class of its own, `ReturnTypeError`.
- An ill-formed type in a trait's `extends` clause hid each clash between two members of that trait. They meet whatever the trait extends. An override of an inherited member still rests on it. `Library/Random.fsi` has such a clash, of two methods `reseed`, which is told now.

**2. A name was compared without what it names** (`Refused.usedBy`, `ApplicationError.applied` and `aboutCall`). `fb96368ae2` and `2e975e1844`, `XXXErrorsBesideRefusedApi` and `XXXErrorsBesideUnseenApi`: 5 of 10 and 5 of 6.

- An api with a refused trait named `T` hid every error of the component. Each generic trait of the library names a static parameter `T`, so all of them counted as refused, and with them `ZZ32` and `String`. `Compiled10.p`, `Compiled3.q` and `Compiled5.bq` showed it. A name counts with its api now, and a static parameter is no type. In `ReflectTest`, a refused `object E` of the component hid the clash of two imported functions `singleton[\E\]`.
- A refused function named anywhere in a block hid an error about the block's value. What can be the value counts now, by the checker's own `resultLeaves`, which moved to `SExprUtil` for that.
- A failed call lists every declaration that does not take it, so one refused type in the list hid each wrong call of the operator. What is applied and what is given count now.
- A refused method `size` of one type hid an error at another type's `size`. A member counts where a type that has it is named around.
- A refused function of an api that the component does not import hid an error at the component's own function of that name.

**3. A parameter without a type was told no more beside another error.** `5d8979dd1b`, `XXXMissingParameterTypeReported`: 3 errors of 5. The check throws this error, and `checkAlone` took it for its own death, which is told only where nothing else is. The old compiler told it. In `SkMissing2`, `first(a) = a` beside a wrong body, the worker's code said nothing at all about `first`. It showed "Type checking couldn't infer the type of [a, b]" in other places, a follow-up, and two functions with untyped parameters as "multiple declarations of PrintVector with the same parameter type: ()" (`demos/BiCGSTAB.fss`). It is an error of the program now (`STypeChecker.checkDecl`), and the other members of the same type are checked.

**4. The other branches of a `typecase` and of a `try` were not checked** once one had no type. `5372164a18`, `XXXBranchErrorsReported`: 2 errors of 5. The same fault as the worker's third, at two more places (`impls/Misc.scala`). The parts of an accepted program are checked in the order in which they were.

**5. A refused program was silent.** `5c4256d10a`, `XXXAnyValueApplied` and `one_library_tests/AnyValueJuxtaposed`. `not_passing_yet/overloadedLocalFunctions` died on the base ("Result of typechecking still contains intermediate nodes"). With the worker's check of local functions, `fortress compile` printed nothing, ended with 0 and made no code. The error that it now found has no text. `STypesUtil.isArrows` held for `Any`, which has no conjunct, so a value of type `Any` was applied as a function without a declaration. This is the team's code, and the cause of two open rows, R-1298 and R-1671. `Specification/basic/operators/juxtameaning.tex:37-44` settles it: what has no arrow type is a non-function element. The value is an operand now. Against the one library `v "x"` compiles and gives "3x", as under walk, and `v(3)` is refused with its reason.

## The questions

**Is it right?** After the repairs, on the code of `d18d8c9e70` unless another is named:

- *Hidden errors.* I read every hidden error of the 3,322 programs on the worker's code, and on `5c4256d10a` again those of the prelude and of 955 on the one library. What is left follows from a shown one, or can: ambiguous calls whose set is refused, declarations at a type that was not found, members of two types of which one's `extends` clause is refused, and missing exports beside a refused declaration of the name.
- *Errors put in.* In 377 of the 609 programs all six are told, and each error that the program had before. The other 232 end before the check (the parse, the binding of names) or have a cycle in the type hierarchy.
- *Refused declarations put in.* 631 of the 644 programs come to the code generator; 12 clash with a name of mine, and one dies at an import of Java. That was on `fb96368ae2`; no later repair touches the code generator. In 589 the four refusals are all that is told. In the other 42 each further one is the program's own: those that are no `XXX` test's give the same refusals alone.
- *Told no more.* 955 programs on the one library, base against `5c4256d10a`: 828 errors on the base, 1,435 now, 73 programs with more. Ten errors of the base are gone. Eight belong to rung P's native operations or to a file that a rung beneath adds. One differs in the path of the tree. The last is a death of the checker, "E is not in the kind env" in `demos/Satisfiability.fss`, hidden beside two errors by the probe's decision 4. One program is accepted that was refused, `overloadedLocalFunctions`: its check ends well now, and the code generator refuses its overloaded local functions by name.
- *A link.* Of four components, an api's error and the seven of the components are told, also that of a component that does not import the api. After the api's repair, the call that it had refused is told.
- *The commands.* Eighteen calls of `bin/fortress`, base against rung: the same text and exit code, but for more errors. Walk tells the unbound names of both components of a program now, where it stopped at the first.

**Did the test come first?** Yes. `agent-steps.sh rung:S mdeVVG` has "Expected failure: 11 tests, 10 failures" and `Tests run: 11,  Failures: 10`; the worker's own three failed on `48967ae8db` before their repair.

**Does each test say what the specification says?** It does not say how many errors a compile tells. The one test that runs, `AnyValueJuxtaposed`, asserts what `juxtameaning.tex` and the library's operator give, on both paths.

**Is it complete?** What is left, each by the design: a block's statements after a variable without a written type whose value is refused are not checked, since the variable has no type; of several parameters without a type the first is named; a type whose `extends` clause is refused hides the missing bodies of the types below it; two functions are not compared where both take a refused type; a cycle ends the check.

**Is it the smallest change, and is it fast?** `FollowUps` works only where an error is found. No repair makes work that grows with the declarations of one name. `resultLeaves` moved without a change, and the blank line that it leaves lets rung C's piece merge: `git merge-tree --merge-base=9960657417 HEAD 3442966af2` has no conflict.

**Has a loud failure become a quiet value?** Repair 5.

**Is the record true?** `record.md` is corrected: F-42 has the rules as they are now, R-1298 and R-1671 are closed, the line of `INDEX.md` on the count's tool is false after this rung and has its new text, and NEW-S-2 claimed too little. A place ends early at every name and call, not only at a string literal. NEW-S-3 is new: an operator application gives the place of one operand.

**Numbers of the count and the distance.** None were taken again: those of the probe and of the gate before the launch stand for the worker's commit. My repairs change what they count only where there is an error.

## Points to report

- *An error that is told no more, beside the report's follow-ups:* reached by the worker's code (repair 3), not by the rung as it stands.
- *A test of the team's whose expected text changes, beside `XXX0v`:* none. The text of the 1,583 programs on the prelude is the same before and after my repairs. On the one library 19 programs of 955 tell other errors than on the worker's code, 16 of them demos or programs of `not_passing_yet/`; each was refused before.
- *Beyond the section:* repair 5 is in `scala_src/useful/STypesUtil.scala` and makes one kind of refused program valid (R-1671).

## Runs

The first on `d18d8c9e70`, the other two on `5c4256d10a`:

```
junit.sh sk ProjectFortress/compiler_tests <the rung's 13, my 6, those on juxtaposition>    OK (25 tests)
junit.sh skone ProjectFortress/one_library_tests AnyValueJuxtaposed InferLooseJuxtContext    OK (5 tests)
bin/fortress ProjectFortress/one_library_tests/AnyValueJuxtaposed.fss                        PASS
```

On `2e975e1844`: `NeighbourCompilesJUTest`, `KeptChoiceJUTest`, `DeclarationChoiceJUTest` and `ComponentStoreJUTest`, `BUILD SUCCESSFUL` each. No whole suite was run.
