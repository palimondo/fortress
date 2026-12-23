# Rung J: lines for the record

`REPORT.md` beside this file has the detail. `<J>` is the commit that lands the first patch.

## FACTS

**New entry,** in "The harness and the gate", beside F-354:

- **A compile gives the same exit code, messages and class files in a JVM that has compiled other programs as in a JVM of its own.** It holds for `fortress compile`, also after a refused program, a refused Java import, a `walk` and a compile that wrote no jar, and for `fortress parse` after a compile. Nothing is cleared between two compiles: what one kept and the next could see was repaired in the compiler, so a program that passes alone and fails after another shows a defect of the compiler. What must hold for a new piece of state: it belongs to one unit's check, one jar or one command, what is written or chosen from a set goes in the order of the declarations (`STypesUtil.declaredBefore`, `providedBefore`), never in the set's own, which follows identity hashes; and an object whose hash orders a set the solver chooses from has a hash of its own, as an inference variable its number, which each phase counts from 1 (`NodeFactory.InferenceId`, `Phase.run`). Limits: one JVM serves one library (F-381), and a `walk` before a compile against the prelude breaks it, 'Undefined API: FortressBuiltin'; the options of `-debug` stay on for the next command; the first program that needs a grammar prints the parser generator's progress lines, and a program that imports one names a folder of its own in them; a crash of the compiler can lose its Java message once HotSpot has compiled the code that throws, unless the JVM runs with `-XX:-OmitStackTraceInFastThrow`, as step 7's does. Tests: `compiler/codegen/NeighbourCompilesJUTest` and `SiblingFolderJUTest`, and for an interface of one name in two folders `repository/ComponentStoreJUTest`. Evidence: the 496 programs of the gate's step 7 compiled in one JVM in the list's order, in the reverse order, and in a JVM each, with every exit code, message and class file the same (4,663 files); and 2,521 more programs, each compiled three to five times over in one JVM: the compiled test folders under their libraries, and the programs of `tests/` that step 7's list lacks, under the one library (`Repeat.java`). Detail: `reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md`, "What one compile left for the next", "What stays from one compile to the next, and why it is right" and "The proof"; `compile-ladder/rung-one-compile-after-another/REPORT.md`, "The thirteenth leak" and "The sweep"; `SKEPTIC.md` beside it, "The findings" and "Repeat".

  The choice that a later worker would get wrong without it: to clear a cache between two compiles, or to compile a program again alone, in place of a repair.

**F-97,** step 7, one sentence more after "runs each program of `compile-ladder/gate/suite-compiled.tsv` under its library": "It compiles a library's programs one after another in one JVM (`coordinator/tools/suite-compiled/CompileSuite.java`), with 120 s for each, and then runs them two at a time, each in a JVM of its own; a program at whose compile the JVM ends has failed, and a new JVM goes on with the rest." The measured time: 988 s for the whole step at a load of 15 to 20, 256 s of it for 494 compiles (`coordinator/evidence/climb-batch-44-rehearsal.md`, "The whole list of step 7").

**F-354,** the places that no longer hold, with C's part in them:

- The title's "but for two kinds of generated name" goes, and so do its two exceptions. R-1668 is repaired here: `NodeFactory.terseSpan` asks for the separator after the tree's path. R-1667 is repaired by the store of components, not here. With both gone, so is "So compare two jars of such a component only where both were compiled in one order, and of such a folder only where the sources lie in one folder."
- "the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them" is false now. Both go in the order of the declarations. In its place: "the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name follow the same order (`NeighbourCompilesJUTest.testTheOrderOfAnOverloadedNamesTypes`)".

**F-562:** one sentence more, after "an expected type that leaves one instance, compile": "But where another argument has the type of the function's result, as `give(hh, true)` for `give[\T, U\](f: T -> U, y: U): U`, the attempt by subtyping finds two instances and the attempt with coercion takes the solver's first, so the order of `hh`'s declarations decides whether the call compiles (`compiler_tests/OverloadedFnValueBesideResult.test` and `XXXOverloadedFnValueBesideResult.test`; the row of climb batch 44's rung J)."

**F-298:** "`fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882)" becomes "`fortress parse` and `fortress api` never rewrite, whatever ran before them in the JVM (`Shell.subMain` switches the rewrite off at each command; `NeighbourCompilesJUTest.testTheParseAfterACompile` runs `parse`, and `api` is read in the code)".

**F-106:** "a refused import also fails the later links in its JVM, R-1299" goes. A refused import is its own program's alone (`NeighbourCompilesJUTest.testARefusedJavaImport`).

**F-522** tells a measurement of R-1299's cascade. It stands as a measurement; the cascade itself is repaired.

## Ledger rows

One new row, for section "2. Types: generics, static parameters, inference and coercion". `ledger.py add` took it on a trial, which I took back:

| ? | the compiled checker takes or refuses a call by the order of an overloaded function's declarations: `give(hh, true)`, for `give[\T, U\](f: T -> U, y: U): U`, compiles where `hh(x: ZZ64): Boolean` stands before `hh(x: ZZ32): ZZ32`, and is refused where it stands after it | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/inference.tex`, "The Static Arguments of a Call" | `ProjectFortress/compiler_tests/XXXOverloadedFnValueBesideResult.test` | climb batch 44 rung J | siblings: R-1491. The refusal: 'fits the call's arguments at more than one instance, [\ZZ32, OR(ZZ32,Boolean)\] and [\ZZ64, Boolean\]'. The attempt by subtyping finds both. The attempt with coercion (`Functionals.checkApplicableWithCoercion`, `select`) takes the solver's first branch for the whole value, and holds only where that branch's result is `Boolean`. From five declarations on, the branch goes by hashes, the numbers of the inference variables: what the component declares before the call decides. The order must not decide; which verdict is right is open: one instance has no union, and the arrows give two. `OverloadedFnValueBesideResult.test` holds the other order. |

The defects that the rung repaired have their tests and no row: an array literal that changed the message of a later refusal (`NeighbourCompilesJUTest.testTheParseAfterAnArrayLiteral`), and the skeptic's three (`testThePairsOfARefusedOverloading`, `testTheVerdictOnACallOfManyInstances`, `FormulaJUTest.testImpliesAfterOneThatAnExceptionEnds`).

Closed, each by `ledger.py close <row> --commit <J> --test <test>`; for 1668 the commit is the second patch's:

| row | test |
|---|---|
| R-1607 | `NeighbourCompilesJUTest.testARefusedVarianceAnnotation` |
| R-1299 | `NeighbourCompilesJUTest.testARefusedJavaImport` |
| R-882 | `NeighbourCompilesJUTest.testTheParseAfterACompile` |
| R-1668 | `SiblingFolderJUTest.testAFolderBesideTheTreeWithItsNameAtTheStart` |

`explorations/coordinator/PLAN.md` names R-882 among the limits of the natives' rewrite that stand, and R-1299 in "The names work and the prelude's deletion": both names go there.

## Rules for the skills

- `fortress-repo`, `tests-writing.md`, "How a defect is recorded": the paragraph on an `import java` that the compile refuses falls. Such a refusal can have a gated test now. Evidence: R-1299's test.
- `compiler.md`, "Natives": the paragraph "The rewrite runs only in a JVM that has made a Fortress repository" becomes: `parse` and `api` never rewrite a body, so they pass a misspelt helper; test a binding with `compile`. "In a suite, the result of `parse` or `api` depends on whether a compile ran earlier in the same JVM" falls.
- `tests-running.md`, "The two suites": the onelibrary track starts first. The misc track is the one that starts when another ends.
- `gate.md`, "The suite on the compiled path": the step takes about 15 minutes, not 30 to 65. NOT-STARTED and COMPILER-JVM-FAILED are red too; COMPILES, SLOW and JVM-ENDED are not red by themselves (`tools/suite-compiled/README.md`, "The compiles in one JVM").

## Revival change: none

No rule of the language changes. One kind of call can get another verdict than before in a JVM of its own: one that passes an overloaded function of five or more declarations to a generic function, where the solver has several solutions. The JVM's hashes chose among them; now the numbers of the inference variables do, always alike. What changed is what one compile left in the compiler for the next one, which no source of the team describes.
