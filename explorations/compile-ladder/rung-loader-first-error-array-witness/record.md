# Rung K of climb batch 44, run 2: lines for the record

The detail of each is in `explorations/compile-ladder/rung-loader-first-error-array-witness/REPORT.md`, in the section that the line names.

## FACTS

**A new entry,** section "Execution model", beside F-25:

- **On the compiled path, each request for a class whose load failed throws the error of the first request, the same object, and not a `NoClassDefFoundError` without a cause.** `InstantiatingClassloader.loadClass` keeps it in the map `failures`, by the class's name. So a program that asks twice, as in a `finally` clause after the `try` block's error, dies with the message that names the class and its cause. Limits: after a `VirtualMachineError`, a full stack or memory, nothing is kept and the next request tries again (`ClassLoadFailureJUTest`, with a loader's parent that throws the error); a class whose link fails after it is defined, a `VerifyError`, is no failed load, and the JVM answers for it; a class asked for in the midst of its own load, before it is defined, still gives null, and `MethodInstantiater` relies on that (`runtimeSystem/MethodInstantiater.java:285-294`, read). The choice that a later worker would get wrong: recording a name in `history` only after its class is defined, which would make such a class again without end. Tests: `compiler_tests/SizeLoaderConditionTwiceCompiled`, `runtimeSystem/ClassLoadFailureJUTest`. Detail: section 1.

**F-624,** its whole new line (what a new length costs):

- **On the compiled path, the first array of each new length costs about 40 ms, because a size is part of a class's name and each new length makes 39 classes.** Before `array1` and `array2` tested a witness without a length (F-229) it made 82. Measured on `e80b86d1eb` with the one library at one thread. The classes: `array[\RR64\](k)` for `k` from 1 to 100 loads 6,729 classes in all, and from 1 to 50 4,797. The time: `k` from 1 to 200, with one element written and the size read, takes 7.4 to 8.5 s the first time and 0.013 s the second, three runs; the code before, in turns with it, 10.0 to 15.2 s. The machine: 4 CPUs, Intel Xeon at 2.10 GHz (family 6, model 207), booted 2026-12-23 14:38:23, JDK 25, load 11 to 14. Limits: `RR64` elements and rank 1. The choice a later worker would get wrong: reading a slow start of a program with many array lengths as slow array code. Detail: section 3.

**F-229,** replacements:

- "by a `typecase` over a witness of their result type, at the twelve number types only": now "by a `typecase` over a witness of their element type, at the twelve number types only".
- "A witness is `__thrower[\X\]`, a function of type `() -> X` that is never called; a `typecase` on it chooses a branch by the type `X`.": now "The witness is `__same[\T\]`, a function of type `T -> T` that is never called; a `typecase` on it chooses a branch by the type `T`."
- "`Array1` and `Array2` are invariant, so a branch matches only its own number type exactly.": now "An arrow type is contravariant in its parameter and covariant in its result, so a branch, as `ZZ32 -> ZZ32`, matches only its own number type exactly; `() -> T` would match below `QQ` too. No branch names a length, so a new length makes no new instance of the branches' types (F-624)."
- "each builds the array at that type and returns it through `cast`, as `additiveIdentity` does (F-59, a reduction's identity by a witness)" stays true.
- Tests to add: `ArrayFactoryOtherTypes`, at `Any`, a program's own type, a pair and an arrow type.

**F-493,** F-588 and F-590 name R-1468 as open:

- F-493: delete from "where the api's entry is read back from the analyzed cache in a later JVM" to "(R-1468);", and delete the sentence on the choice a later worker would get wrong, which is the same fault. Its limit now: "where the api's entry is read back from the caches, a gap keeps its parentheses too (`nodes_util/TreeReadBackJUTest`)". In "Tests", delete "R-1468 by the commands in its row".
- F-588: delete "and R-1468 (a grammar's template)" and turn "the cases of R-1604" into "the case of R-1604".
- F-590: the title is now "A syntax tree read back from the caches is the tree that was written, field by field." In the limits, delete "whose loss is R-1468" and "walk's entries, which the same `ASTIO` writes, were not compared"; add "The same holds of walk's trees of `syntax_abstraction_tests/For.fsi` and of every api that it depends on, `FortressLibrary` among them, and, by runs of `RoundTrip.java` made to compare a map by its values: of 83 units after walk's phases, 449,463 nodes (the grammars' tests, their apis and the programs that use them, the APL program's grammar and quick check, and the components `FortressLibrary`, `List`, `Map`, `Set` and `Stream`), and of 52 units after the compile's phases under the one library, 161,217 nodes (the same tests, apis and programs, without the 17 that the compile refuses)." "No test" is now "Test: `nodes_util/TreeReadBackJUTest`". Detail: section 5.

## The skill's sentences made false

- `references/compiler.md`, "The checker's gaps", "Inference": delete the last three sentences, from "A later compile in a new process reads the grammar's api from `analyzed_cache/`, and refuses the form (ledger R-1468)." to "The first compile of such a program in a caches folder passes, and the next one fails."
- `references/sources.md`: the two lines of `compiler.md`, "Inference", that cite R-1468, "but where a later JVM reads the api back from the analyzed cache" and "the later compile in a new process", go with those sentences.
- `references/tests-running.md`, "When to run a whole suite", the list of what the suites do not check: "the round trip of the `.tfi` and `.tfs` caches" is now "the round trip of the `.tfi` and `.tfs` caches, but for the apis that `TreeReadBackJUTest` reads back".

## The gap ledger

Closed:

- 1468, commit 90f7f3e149, test `ProjectFortress/src/com/sun/fortress/nodes_util/TreeReadBackJUTest.java`. It has no spec change and no `XXX` test.

A new row, section "4. Operators and overloading under walk":

| NEW-K-1 | under walk, a call at `T` = `()` of a generic function without parameters beside one of the name with one parameter of type `T` is refused: `mk[\()\]()` for `mk[\T\]()` beside `mk[\T\](x: T)`, and so the library's `array1[\(), 2\]()`; the compiled path runs the first on both libraries | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Overloading Resolution" | `ProjectFortress/tests/XXXGenericNullaryBesideOneAtVoid.fss` | climb batch 44 run 2 rung K | siblings: 339. The declared domains, `()` and `Any`, are valid, one inside the other, and the program loads. At the instance both parameter lists are `()`, and walk stops: 'Overloading of mk[\T\](x:T) ... and mk[\T\]() ... fails because their parameter lists have the same types', from the parameter-by-parameter check (`interpreter/evaluator/values/OverloadedFunction.java:747` at 04d3f8648b, read). `array[\()\](2)` stops so too, since `__arr1` calls `array1[\E,n\]()`. |

A changed row, its whole new line (its last sentence was made false):

| 417 | the compiled run's first load of an instantiated closure class is not safe on two threads | FIXED | implementation gap (runtime) | `Specification/basic/overloading.tex`, "Overloading Resolution" | `ProjectFortress/compiler_tests/FirstLoadThreadsRungG.test` | climb batch 5 rung Z's skeptic (F3) | fixed fd5cb4864 (climb batch 6.5, rung G). A name whose load failed gave null at each later request; since c29e317c12 it gives its first error (`compiler_tests/SizeLoaderConditionTwiceCompiled.test`); full text: history, R-417 |

## For the gather

- `explorations/compile-ladder/gate/suite-compiled.tsv` gains two programs, `tests/ArrayFactoryOtherTypes.fss` and `tests/XXXGenericNullaryBesideOneAtVoid.fss`, both under the one library.
- `NEW-K-1` is named in this file and in REPORT.md alone; no test names it.

## Revival change

Revival change: none. No step departs from what a source of the team says or does. The factories answer what they answered, at every element type tried. The team's table of raised exceptions stays in both files as comments with its idea.
