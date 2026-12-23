# Rung J: lines for the record

`REPORT.md` beside this file has the detail. `<J>` is the commit that lands the first patch.

## FACTS

**New entry,** in "The harness and the gate", beside F-354:

- **A compile gives the same exit code, messages and class files in a JVM that has compiled other programs as in a JVM of its own.** It holds for `fortress compile`, also after a refused program, a refused Java import, a `walk` and a compile that wrote no jar, and for `fortress parse` after a compile. Nothing is cleared between two compiles: what one kept and the next could see was repaired in the compiler, so a program that passes alone and fails after another shows a defect of the compiler. What must hold for a new piece of state: it belongs to one unit's check, one jar or one command, and what is written from a set goes in the order of the declarations (`STypesUtil.declaredBefore`), never in the set's own, which follows identity hashes. Limits: one JVM serves one library (F-381), and a `walk` before a compile against the prelude breaks it, 'Undefined API: FortressBuiltin'; the options of `-debug` stay on for the next command; the first program that needs a grammar prints the parser generator's progress lines; `Formula.stackLevel` (`scala_src/typechecker/Formula.scala:307-315`) stays raised after an exception inside `forall`, read in the code, and no run shows it. Tests: `compiler/codegen/NeighbourCompilesJUTest` and `SiblingFolderJUTest`, and for an interface of one name in two folders `repository/ComponentStoreJUTest`. Evidence: the 496 programs of the gate's step 7 compiled in one JVM in the list's order, in the reverse order, and in a JVM each, with every exit code, message and class file the same (4,663 files). Detail: `reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/BUILT.md`, "What one compile left for the next", "What stays from one compile to the next, and why it is right" and "The proof"; `compile-ladder/rung-one-compile-after-another/REPORT.md`, "The thirteenth leak" and "The sweep".

  The choice that a later worker would get wrong without it: to clear a cache between two compiles, or to compile a program again alone, in place of a repair.

**F-97,** step 7, one sentence more after "runs each program of `compile-ladder/gate/suite-compiled.tsv` under its library": "It compiles a library's programs one after another in one JVM (`coordinator/tools/suite-compiled/CompileSuite.java`), with 120 s for each, and then runs them two at a time, each in a JVM of its own; a program at whose compile the JVM ends has failed, and a new JVM goes on with the rest." The measured time: 988 s for the whole step at a load of 15 to 20, 256 s of it for 494 compiles (`coordinator/evidence/climb-batch-44-rehearsal.md`, "The whole list of step 7").

**F-354,** the places that no longer hold, with C's part in them:

- The title's "but for two kinds of generated name" goes, and so do its two exceptions. R-1668 is repaired here: `NodeFactory.terseSpan` asks for the separator after the tree's path. R-1667 is repaired by the store of components, not here. With both gone, so is "So compare two jars of such a component only where both were compiled in one order, and of such a folder only where the sources lie in one folder."
- "the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name keep identity order, read in the code, and no run shows bytes that depend on them" is false now. Both go in the order of the declarations. In its place: "the reference's own overloadings, which calls read, and `STypeEnv`'s binding of the name follow the same order (`NeighbourCompilesJUTest.testTheOrderOfAnOverloadedNamesTypes`)".

**F-298:** "`fortress parse` and `fortress api` rewrite only after a compile in the same JVM (R-882)" becomes "`fortress parse` and `fortress api` never rewrite, whatever ran before them in the JVM (`Shell.subMain` switches the rewrite off at each command; `NeighbourCompilesJUTest.testTheParseAfterACompile` runs `parse`, and `api` is read in the code)".

**F-106:** "a refused import also fails the later links in its JVM, R-1299" goes. A refused import is its own program's alone (`NeighbourCompilesJUTest.testARefusedJavaImport`).

**F-522** tells a measurement of R-1299's cascade. It stands as a measurement; the cascade itself is repaired.

## Ledger rows

New rows: none. The defect that the rung found, an array literal that changed the message of a later refusal, is repaired in it and has its test, `NeighbourCompilesJUTest.testTheParseAfterAnArrayLiteral`.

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

No rule of the language changes, and no program gets another verdict than it gets in a JVM of its own. What changed is what one compile left in the compiler for the next one, which no source of the team describes.
