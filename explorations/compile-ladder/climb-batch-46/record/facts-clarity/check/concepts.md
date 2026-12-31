<!-- Terms that a reader of the chunk "check" needs and that its entries do not define, with the entries that use them and where each belongs; and the sentences of the skills that these entries make false, for the skill writer. -->

# Concepts

I did not search the skill for each of these terms.

| term | entries | what it is | where to define it |
|---|---|---|---|
| step of the check, over | F-42, F-665 | one pass of the static checker over an api or a component, a row of `StaticChecker.STAGES`; it is over when it came to its end, with or without errors | `compiler.md`, with the checker |
| follow-up | F-42 | an error that an earlier error can have made, and that can go when that one is repaired | the same; F-42 has the substance |
| checker count, distance | F-111, F-665 | the two counts of the checker's errors on the interpreter's library | `compiler.md`, "The count stage"; F-53 has the substance |
| ascription | F-665 | `e typed T`, an expression with the type that it is to have | the orientation, or `compiler.md` |
| store, entry, stamp of the build | F-100, F-673 | the caches as entries that never change, and the hash of the built compiler in each entry's name | `build-and-caches.md`; F-589 has the substance |
| part of a program | F-100, F-673 | a component's code that a compiled program runs with | `build-and-caches.md`; F-673 has the substance |
| wrapper of a Java class | F-100, F-673 | the class that the compiler writes for a Java class that an api imports, in `nativewrapper_cache/` | the same |
| fact of a component | F-673 | what a component publishes of its bodies and its classes, for the code of other components | `compiler.md`; F-630 has the substance |
| root task | F-348 | a task that no other task started, run on a pool of the runtime | `compiler.md`, "The runtime" |
| normal form of a type | F-665 | the form that the checker's `normalize` gives a type, so that two nodes of one type say so alike (`TreeCheck.Rule.NORMAL`, its comment) | `compiler.md`, with the checker |
| root component of the library | F-673 | a component of one of the library's root apis, on which every unit depends whether it names them or not (F-589) | `build-and-caches.md` |
| class check of the gate | F-100 | the gate's stage that reads the compiled classes for calls and fields that the JVM would refuse (`tools/class-check.py`) | `gate.md` |
| to leave a value | F-665 | of compiled code: to put it on the JVM's stack for the code that takes it; F-640 has the substance | `compiler.md`, with the code generator |
| numeral's place | F-348 | the point in the source where a numeral stands, which takes one value there | `compiler.md`; F-347 has the substance |
| import's alias | F-663 | the second name in `import A.{ Bar => Car }`; the specification writes `as`, which the parser refuses (R-13) | the orientation |
| solved type | F-665 | a type that holds no inference variable, no unknown type and no abbreviation (`TreeCheck.Rule.SOLVED`, its comment) | `compiler.md`, with the checker |
| compound api | F-42 | an api that `comprises` other apis and that the checker links into one (`CompoundApiChecker`, `ApiLinker`) | the same |
| variance check | F-42 | the step of the check that asks whether a trait's static parameters stand only where their declared variance lets them (`VarianceChecker.scala`); it does not run under walk | the same |

## For the skill writer

Rules and facts that no skill has:

- `fortress-repo`, `references/compiler.md`, "The count stage": which edits can move the checker count and the distance, and which cannot (F-111).
- `fortress-repo`, `references/build-and-caches.md`: after a build with another implementation and `library-build.sh`, a program can answer 'Could not load NAME'; link it again (F-100). `ant testOnly` on `CompilerJUTest` or `LibraryJUTest` empties the tree's own `caches`, and on `OneLibraryJUTest`, with `FORTRESS_LIBRARY=one`, its `caches-one` (F-100).
- The same, or `references/compiler.md`: 'The parts of P do not fit together' asks for `fortress link P.fss`; a refusal after a link is a defect (F-673).
- `fortress-repo`, `references/compiler.md`: a phase that makes a node gives it a type; whoever repairs a cause takes its lines out of `TreeCheck.OPEN`, and `tools/tree-check/run.sh` names the lines that no node needs (F-665; `explorations/perf-probes/tree-check/REPORT.md`, "9. For the record").

Sentences that are false, one a line; the paths of `fortress-repo` are under `.claude/skills/fortress-repo/`:

- `references/compiler.md:240`: "The class of an imported component is initialized only at its first use inside `run()`, and its coercions run then (F-348; a defect, ledger R-1797)." And before it, "The runtime initializes the class of the program's own component before `run()`", which is half of it. F-348.
- `references/compiler.md:325`: "The checker checks every api first, and the component only if no api has an error. In each api or component, it stops at the first of its stages that finds errors, with one exception." With the exception, the list of stages after it, and "So the count misses the errors of the later stages, and a fix of an early error can raise it." F-42.
- `references/compiler.md`, "The count stage", the row `#crash`: "the first crash of the overloading check that the run survived". It is the first crash of a stage of the check (`tools/checker-count/run.sh`, its header; found by the chunk's checker). F-42.
- `references/sources.md:974`, `:1982`: cite F-42 for that text, and go with it.
- `references/sources.md:2699`: cites F-348 and R-1797 for when a coercion of an imported component runs. F-348 now says before `run`. The bullet of `library.md` that this line names is to be read against it too.
- `references/build-and-caches.md:24`: "`fortress run` is different. It compares nothing." F-673.
- `references/build-and-caches.md:76`: "`fortress run` could join jars of two builds. For this reason, a build with a changed implementation empties the caches". F-673, F-100.
- `references/build-and-caches.md:85`: "`implementation.stamp`: the stamp of the build that the caches belong to". No folder is given one now (`explorations/perf-probes/facts-fields/REPORT.md`, "8. For the record", on F-100).
- `references/build-and-caches.md:97`: "as after a build that printed `Caches <tree>/default_repository/caches started again, empty`". F-100.
- `references/build-and-caches.md:124`: "It decides by a stamp whether it deletes the caches", and the rest of that bullet. F-100.
- `references/build-and-caches.md:125`: "`ant cleanCache` deletes both folders, whatever their stamp." It deletes three. F-100.
- `references/tests-running.md:27`: "After an edit of Java or Scala, that build empties `default_repository/caches`". F-100.
- `references/tests-running.md:117`: "the build has emptied that folder: run the library order first". F-100. The step stays, since the library's entries are another build's.
- `references/worktrees.md:14`: "and empties the caches twice". F-100.
- `SKILL.md`, "The caches", its last sentence: "and when the build empties the caches". F-100.
- `.claude/skills/coordinator/references/batch.md:68`: the checker count "stops in each unit at the first stage that fails". F-42. And "an instrumented copy of the checker that no longer matches the source", the third case in which the stage turns the gate red. F-111, F-53.
