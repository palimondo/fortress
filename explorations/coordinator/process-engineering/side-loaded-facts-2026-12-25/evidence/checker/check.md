<!-- The check of the chunk "checker" of the clarity workflow, 2026-12-25, at `9d7aa9b752`: each rewritten entry against its old line, its sources and the code, the cold reader's answers against the source meaning, and the re-sort's classes coverage and rule. Read only: nothing was run. -->

# The check of the chunk "checker"

Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`, reports under `explorations/`.

## In short

| entry | verdict | failures |
|---|---|---|
| F-587 | fails | wording (2) |
| F-588 | fails | fidelity (1), wording (1) |
| F-590 | fails | fidelity (1), wording (2) |
| F-591 | fails | fidelity (2) |
| F-596 | fails | fidelity (1) |
| F-619 | fails | fidelity (2), wording (3) |
| F-621 | fails | fidelity (1), wording (1) |
| F-626 | fails | fidelity (1) |

- **Coverage:** no failure. Each claim of `plan.md` stands where `proposals.md` says, or its removal passes the test.
- **Rule:** no failure. Both mechanical checks print nothing. No opening holds a number, no entry a line number, no entry outside the chunk is written, and `clean.txt` and `proposals.apply` hold the same eight lines.
- **The two that would mislead a worker most:** F-621 says that no run has measured the generic pairs, and F-586 and its report hold that measurement. F-619 tells a worker that a native operation's Java method needs a new kind of fact, and the report says that it needs none.
- **Settled:** every doubt below was settled by a read. No question for the curator.

---

## F-587

**Fidelity:** pass. Each number and form agrees with `perf-probes/checker-library-growth/REPORT.md`, section 4, and `programs/NestedChecks.fss`.

**Comprehension:** right on the meaning, the conditions and the consequence. Two readings failed.

- **Wording: "the operand at level k is checked k+1 times".** The entry does not say what a level is or where the count starts. The reader guessed that the outermost level is 0. In the source, a level is one enclosing juxtaposition: "3, 5 and 7 times at the bottom of 2, 4 and 6 levels", over `loose2(a: ZZ32): ZZ32 = a (a a)` and its like. So an operand of the outermost juxtaposition is at level 1 and is checked twice, as F-604 says.
  Proposed: "In nested loose juxtapositions of numbers, as `a (a (a a))`, an operand that stands inside k of them is checked k+1 times, and ..."
- **Wording: "Not tried: a tight juxtaposition of functions"** beside the tried `g(g(a))`, which is a tight juxtaposition of a function too. The report has the same words. What it tried is in the program: calls of one function on one argument, and no other tight juxtaposition. The checker treats the two apart (`scala_src/typechecker/impls/Operators.scala`, the cases of a tight `SJuxt`: one becomes a call, the other an `SMathPrimary`).
  Proposed: "Not tried: any other tight juxtaposition than such a call, subscripts, reductions and function expressions."
- **Concept:** loose and tight juxtaposition. For every worker: the `fortress-repo` core, at "Juxtaposition is an operator". The specification defines both (`Specification/basic/operators/precedence.tex:53`, `:67`). `concepts.md` has it.

## F-588

**Comprehension:** right, but for one sentence that the reader could not place.

- **Fidelity: "a program gets the same verdict and the same messages".** This turns an observation of 697 programs at `e95e207f4e` into a standing claim, and F-630 now holds an exception on the messages: "The notes that the checker prints of an object that lacks a method ('This domain: ...') come out in the reader's compile too." That happens where the store has no facts of a component and the compile checks it (`compile-ladder/rung-store-of-components/SKEPTIC.md`, "What stays"). The old line said that the verdict does not depend on the caches, and that the programs "got the same verdicts and messages".
  Proposed: "So its verdict is the same with or without the library components' trees and jars in the caches, and where the apis are analysed in the same run and not read from the caches. The programs that were compared so got the same messages too."
- **Wording: "Components that use each other, as the one library's `FortressBuiltin` and `FortressLibrary` do, therefore need no order to be checked in"** stands directly after "none against the one library". The reader could not tell whether it was observed or inferred. It is inferred: the code says "A check reads apis alone, so this ends whatever components use each other" (`repository/GraphRepository.java`, the comment of `factsOf`), and `perf-probes/component-summary/REPORT.md`, section 0, item 2, says it of these two.
  Proposed: put it before the limits, with its kind: "So components that use each other, as ... do, need no order to be checked in (read in the code, `GraphRepository.factsOf`)."
- **Concept, small:** class header: a class's superclass and interfaces. The reader took it to hold method signatures too. For every worker: `compiler.md`, with "fact of a component".

## F-590

**Comprehension:** right. The reader's guess at the opened type is right in substance.

- **Fidelity: "No gated test covers a tree after the compile's phases."** Too strong, and the entry misses a test that it could name.
  - `repository/ComponentStoreJUTest.testAnEditThatWasTypecheckedFirstIsCompiled` deletes the jar and compiles again. By reading, the code is then made from the tree read back from the disk, since each compile ends by dropping its component's tree from memory (`Shell.compilerPhases`, its `finally`; `CacheBasedRepository.forget`). The test looks only for a text in the new jar. What no gated test does is compare such a tree or its class files.
  - `compiler/codegen/ComponentFactsJUTest.testTheCheckOfAnAskedComponentServesItsCompileAndChangesNoOther` covers the opened type: "the same where the tree names an opened type". It is in the misc track of `testFast` (`build.xml`, `**/*JUTest.class`). Its kept tree is the one in memory, by reading (`repository/DerivedFiles.java`), so it is no test of the round trip. The entry gives the opened type as only "read in the code".

  Proposed: "No gated test compares a tree after the compile's phases with the one read back." And in the tests: "; that the code of a component whose tree names an opened type comes out as from its source, `compiler/codegen/ComponentFactsJUTest`."
- **Wording: "and also with the answers that the checker keeps for alike calls (F-633)".** The reader saw two readings and chose the right one. The point of that run is in `compile-ladder/climb-batch-44/RECORD.md`, "The review's runs": the "kept answers put one node into several places of a checked tree".
  Proposed: "..., also where the checker gave alike calls one kept answer, whose nodes then stand at several places of the tree (F-633)."
- **Wording: "names a type that the checker opened from a value".** A reader who knows F-270 takes this to cover an opened size. It does not: "It does not look for opened sizes. The comparison above holds three such programs, and no class differs" (`SKEPTIC.md`, "What stays"; in the code, `forVarTypeOnly` alone).
  Proposed: "names a type, not a size, that the checker opened from a value (F-251, a type opened for one call)", and "the store (F-589)" at its first use.
- **Concepts:** the opened type and size, and the store with its kept tree, for every worker, in `compiler.md` and `build-and-caches.md`. In `concepts.md`, the opened type's substance is F-251's; it names only F-270 and F-456, which are on sizes.

## F-591

**Comprehension:** right. Nothing blocks.

- **Fidelity: "which fails on today's classes (F-502)".** F-502 says less: the optimizer "failed on the one class of version 50 that it was run on", "observed once, ... before every compiled class rose to 69 (F-521)". The old line did not say it. The words come from `reviews/disk-caches-2026-12-22/REPORT.md`, section 1, which cites F-502 for them.
  Proposed: "which no `fortress` command runs and which failed on the one class that it was run on (F-502)".
- **Fidelity: "its reader, `loadCompiledEnvs` in `interpreter/env/CUWrapper.java`".** `loadCompiledEnvs` is the switch, a field that holds the property's value. The reader is `SimpleClassLoader.loadEnvironment` (`compiler/environments/SimpleClassLoader.java`), which `CUWrapper` calls only where the switch is on. The old line named no reader.
  Proposed: "and its reader, `compiler/environments/SimpleClassLoader.java`, is called only with the property `fortress.test.compiled.environments`, off by default (`interpreter/env/CUWrapper.java`)."

The rest agrees with the code: `PhaseOrder.java` has `ENVGEN` in no list, `ProjectProperties` alone names the two syntax-tree folders, `ByteCodeOptimizer.writeOutJarFile` makes the fourth folder, and three scripts have it on their class path.

## F-596

**Comprehension:** right, as far as the text is.

- **Fidelity: "an answer that read no static parameter in scope lies in the trait table, and one that did lies in the type analyzer of that scope (F-235, the rule for a memo)".** This is not so for every answer. The normal forms of types and the reductions of formulas lie in each analyzer, also where they read nothing of the scope (`types/TypeAnalyzer.scala`, `normalizeTraitTypeMemo` and its like, `reduceMemo`; F-235's opening, "reduces a formula once in each analyzer"). The report's section 5 lists "normal forms of types" under the scope. The old line said only that the memos live in both places. A worker who looks for repeated work would take normal forms to be shared between scopes.
  Proposed: "How it works: a subtype or exclusion answer, a judgement on two types (F-586) or a kept choice of a call (F-633) lies in the trait table where it read no static parameter in scope, and else in the type analyzer of that scope. A type's normal form and a formula's reduction lie in the analyzer in both cases (F-235, the rule for a new memo)."
- **Pass:** five classes make a trait table (`new TraitTable` in `StaticChecker`, `OverloadingChecker`, `AbstractMethodChecker`, `Desugarer`, `CodeGenerationPhase`), and the type check hands its own to none of the others. "So a new memo helps only within one of these stages" follows from that and F-235's rule.
- **Concepts:** trait table, type analyzer, store. `concepts.md` has them, with the right places.

## F-619

**Comprehension:** two readings failed, both by the text.

- **Fidelity: "The design names two more for later: which Java method a native operation calls, and which fields a value type has."** The Java method is no further kind of fact. The probe's design says of it "nothing new: a native operation is a body `(java ...)`", and only of the value type's fields "a new kind of key, `type NAME`" (`perf-probes/component-summary/REPORT.md`, "3. The later readers"). `FactsPublisher`'s header has the form, `(java CLASS METHOD DESCRIPTOR t...)`, among the terms of the one kind that it publishes today. The reader concluded, as anybody would, that "two more kinds are planned". A worker would build one for nothing. The reader also could not tell whose design it is. The old line named the three facts and no kinds.
  Proposed: "Later readers, by the probe's design (its section 3): the call of a native operation, whose Java method a published body already names, and the layout of a value type, whose fields need a new kind of fact." With "3. The later readers" added to the detail.
- **Fidelity: the opening's "each fact that another component's class files can need of a component".** The source and the old opening bound it to what they take: "what other components' code rests on" (the report, "For FACTS", 1). "Can need" reaches past the facts that were studied. A type's bound that the checker opened is in no tree (F-590), and the class headers are read from the class files (F-630).
  Proposed: keep the old verb, "states each fact that another component's class files take from a component". It is true with one kind taken today.
- **Wording: "a getter is no method yet and an inserted coercion is a node of its own, which hides about one body in seven of the prelude's `CompilerBuiltin`".** The reader took the coercion alone as the cause. The report gives both causes for the 63 bodies. The 450 are the bodies that can be published, not all; the old line said "that can be written down".
  Proposed: "... and an inserted coercion is a node of its own. For these two reasons, about one in seven of the bodies that the prelude's `CompilerBuiltin` can publish cannot be read before the phase DESUGAR."
- **Wording: "Today they take one kind of fact".** "They" can be the trees. Proposed: "Today these class files take one kind of fact".
- **Wording, to stay true after climb batch 46:** the writer's note holds. On `origin/wip/46-m-hand`, `NativeOperation` carries "the Java method that the type checker chose" as its `helper` (`ProjectFortress/astgen/Fortress.ast`). The two passages that `proposals.md` quotes are true at `main` and need a new look when that batch lands. Nothing to change now.
- **For the skill writer:** `.claude/skills/fortress-repo/references/compiler.md:29` lists the phases' names without PUBLISH, which `compiler/phases/PhaseOrder.java` has between OVERLOADREWRITE and CODEGEN. The reader stumbled on it, and `concepts.md` does not have it.

## F-621

**Comprehension:** right, but for the title against the body.

- **Fidelity: "Limit: no run has measured the cost of the generic pairs alone."** Runs have, in the overloading check. `perf-probes/checker-library-growth/REPORT.md`, section 7: of 120.5 million nodes, "27 for the 5,394 questions about two generic declarations"; section 6 gives the Return Type Rule's cost for each kind of pair. F-586, which the entry cites, has the 27 million too. What no run has measured is these pairs on the path of the calls. The cost is large, so the false limit weakens the entry's own warning.
  Proposed: "Limit: on the path of calls, no run has measured the generic pairs alone. In the overloading check of the library, the questions about two generic declarations were about a fifth of the checker's work (F-586)." And in the evidence: "the cost on the path of calls is inferred".
- **Wording: the title says "only where one of them has static parameters", the body "neither static parameters nor a `where` clause".** The reader saw a contradiction. By reading, there is none for `lteq`: it compares domains from `makeDomainWithSelfFromArrow`, which carries over a declaration's static parameters and not its `where` clause. The clause matters only to other callers of `subtypeEDInner`.
  Proposed: "`TypeSchemaAnalyzer.subtypeEDInner` answers two domains without static parameters by `ta.lteq`, in the comparison's own analyzer."
- **Pass:** no count of analyzers; the answers shared through the trait table (F-65, `pSub` and `groundAnswer`); the pair's own answer, kept in its scope (`subtypeED`, `answered`); fresh names at each comparison (`alphaRenameTypeSchema`); `reachedOverloadings` as described.
- **Concepts:** type analyzer, trait table, overloading oracle. `concepts.md` has them.

## F-626

**Comprehension:** right.

- **Fidelity: "whether a static parameter or argument comes from the declaring trait (`lifted`), which `TypeSchemaAnalyzer.syntacticEqGeneric` therefore compares by itself".** It compares only the parameters' mark: `s_sp.map(_.isLifted) == t_sp.map(_.isLifted)`, under "A static param's equality does not read whether it is lifted". A static argument's mark is read by no comparison there, since the bodies are compared by the nodes' equality.
  Proposed: "... and whether a static parameter or a static argument comes from the declaring trait (`lifted`). For the static parameters, `TypeSchemaAnalyzer.syntacticEqGeneric` therefore compares that by itself."
- **Pass:** the marked fields (`Fortress.ast`), the pointer to F-657, `numberConversions`, the evidence.

---

## Coverage: the removals

| entry | removed | my test |
|---|---|---|
| F-587 | the averages "with the 8- and 16-bit integer types ... and without them" | changes no decision; the size stays, for whether to check each expression once |
| F-588 | the count, how the programs were chosen, `global.map`, the scripts | "import nothing" stays as a limit; the report's sections 2.1 and 3.1 name the scripts |
| F-590 | counts of units, nodes, programs, classes; `REPORT.md`, section 5 | the kinds of tree stay; the `SKEPTIC.md` section checks the same finding over more units and mended its test |
| F-591 | a line number, two commits | the note that the entry names holds both commits |
| F-596 | C6 and C2's last clause: how often a gate checks the library | a matter of the gate, whose steps `coordinator/batch-roles/gate.md` holds; the number was wrong too |
| F-596 | C7: `fortress run` and walk check nothing | F-7 and F-589 hold it |
| F-596 | C8 and C9: the checker's shares of a compile's time | taken before two repairs of the checker; PLAN's item decides by `perf-probes/rational-compile/REPORT.md`, section 8 |
| F-596 | C4's two counts | the size of the effect stays in words, at its commit |
| F-619 | the count to the unit, the helper's example, the probe's commit and scripts | the report's section 1 holds them; one condition was lost with the count (above, "that can be written down") |
| F-621 | C6 and C7: the times of two prototypes | they measured plain pairs, which are cheap since; they say nothing of the choice that the entry now warns of |

I searched the skills, the batch roles, the coordinator's tools, PLAN, POSITIONS and the review queue for the removed numbers and scripts: none cites one. The live pointers keep their sense: F-604 to F-587, F-493 and the two lines of `sources.md` to F-590, F-444 to F-621.

**No split of F-596:** right. Neither of its other two subjects carries a decision, so no new entry is owed.

## What the text adds

| entry | characters, old and new | added sentences | the test, and the source |
|---|---|---|---|
| F-587 | 908, 1001 | "so there the repeated checks cost the checker a small constant factor" | stays: whether to check each expression once. Report, section 4 |
| F-588 | 1327, 1196 | none; two limits made explicit | stay |
| F-590 | 1727, 1988 | the opened type is checked again; "So something new that the check remembers outside the tree ..." | stay: giving the check something new to remember. `GraphRepository.namesOpenedType` and its comment |
| F-590 | | "No gated test covers ..." | stays once corrected: which runs an edit of the printer needs |
| F-591 | 1209, 1440 | the fourth folder is made only by the team's optimizer, which no command runs | stays: a reader who finds the folder filled. Corrected as above |
| F-596 | 1821, 1303 | an edit of an api checks each file that depends on it | stays: without it, "its whole file" reads as the whole cost of an api's edit. Report, section 6 |
| F-596 | | five trait tables; a new memo helps only within one stage | stay: where a gain is to be looked for. Code |
| F-596 | | which answer lies where | stays once corrected |
| F-619 | 1588, 1751 | the phase PUBLISH and `FactsPublisher`; which component's operator a call reaches | stay: where a new kind of fact is read. `PhaseOrder.java`; report, section 1 |
| F-619 | | one kind of fact today, two more for later | the first stays; the second is false for the native operation |
| F-621 | 1667, 1785 | what a new analyzer shares; how `reachedOverloadings` avoids comparisons | stay: whether to ask the oracle in a new place. F-65; the code's comment |
| F-621 | | "no run has measured ..." | false as written |
| F-626 | 734, 1093 | `lifted`; F-657's case | stay: comparing or keeping types by node equality. Corrected as above |

All eight: 10,981 characters before, 11,557 now.

## Outside the chunk

Both of the writer's points hold.

- **F-444:** its warning is on "comparing plain declarations by `OverloadingOracle.lteq`", and plain pairs are answered in the comparison's own analyzer since climb batch 43 (`subtypeEDInner`).
- **F-586:** "two generic declarations are still compared each time". The pair's own answer is kept by `answered`, and only the steps below it are worked out anew.
