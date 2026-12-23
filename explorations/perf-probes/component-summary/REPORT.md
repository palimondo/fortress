<!-- From which tree a compiled component's file of facts is made, at which point of the compile, and in what form: a design probe with a prototype, for the disk caches' repair S2 (`reviews/disk-caches-2026-12-22/REPORT.md`, section 4.3), rung 10 of `reviews/architecture-debt-2026-12-22/RANKED.md` (P-205). Written on 2026-12-22 by an Opus worker, on `main` at `386ad87512`. Nothing here is landed: the prototype is in `patches/`, its scripts in `tools/`. Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`. -->

# The facts that a compiled component publishes

**Where it stands, 2026-12-23.** The answer below holds: the facts come from the tree that the code generator is handed. The team's store of components, which the curator chose over the revival's own repair, publishes them so in its fifth patch (`../../reviews/component-store-design-2026-12-23/patches/0005-a-component-publishes-its-facts.patch`), and landed with climb batch 44, rung C. The prototype in `patches/` here was made for the repair that was not taken, and is not applied.

## 0. In short

**The question.** The code generator needs facts about other components that no api states: how a number type takes a numeral, later which Java method a native operation calls and which fields a value type has. Today it takes them out of the cache folder and says nothing (R-1576, R-1611). A component is to publish them in a small file. From which tree, when, and in what form?

**The answer.**

1. **The tree: the one that the code generator is handed**, after the check, the desugaring and the rewriting of overloaded names. An earlier tree does not hold the facts: before the check, 42 of the 450 bodies of the prelude's `CompilerBuiltin` can be read, and none of the numeral coercions' types; after the check, 387; after the desugaring all 450, but 356 facts still name a helper by an import's alias, not by its class and method.
2. **The point: between those phases and code generation**, as a phase of its own, `PUBLISH`. The phases up to it are a list of their own, so the repository can run them for a component whose facts are asked for and stop before any code is made. A check reads apis alone (F-588), so this ends in one step, also for `FortressBuiltin` and `FortressLibrary`, which need each other's facts.
3. **The form: text, a list of keys, each with its facts as terms of a small closed language.** Two rules keep the caches' state out of it:
   - **By form.** A body is published where it lies in the language, whatever the declaration's name. The component cannot know who will read it, so it does not guess, and the publisher names no library type and no function (P-190).
   - **By reference.** What a body calls in another component stays a name. No component's file holds a fact of another, so no file depends on another file or on an order.
4. **The use: only the repository answers**, `facts(reader, api, key)`. It gives the facts of the component's sources as they stand now, makes them if it must, and writes down the question and a digest of the answer. The answer "nothing" is written down too. A program is compiled again when one of its questions has another answer.

**What the prototype shows**, in about 930 lines added, comments among them, and 290 deleted, its tests apart:

| | today | prototype |
|---|---|---|
| 405 programs of `compiler_tests/`, the library's trees not in the folder: jars that differ from those of the filled folder | 290 of 404 (R-1576) | **0 of 405** (first patch) |
| `x: RR64 = 7`, compiled again after an edit of `RR64`'s coercion (R-1611) | 7.0 | **0.7** |
| numerals of `FortressBuiltin` that are no constant, the library compiled from an empty folder (R-1540) | 92 | **2**, at `ZZ`, which no JVM constant holds |
| bytes read for one numeral against the one library | 31,680,117 | **156,618** |

**The cost.** The fourteen files of the one library hold 370,853 bytes, beside 71.7 MB of trees. The publisher visits 3,611 expressions of `FortressLibrary`, whose tree has 351,424 nodes. The one real cost: where nobody has compiled the library, the first program with a numeral has the library's component checked before it. In the library's own compile from an empty folder, that is one check of `FortressLibrary` too many, unless its checked tree is kept, which S1's record allows.

**One new defect that the repair must take with it.** `List.jar` holds the names of two type variables, numbered by a counter over everything that its JVM has checked: `E#22` compiled alone, `E#160` in a group. A check on demand moves that counter. The second patch, 7 lines, numbers them within a component.

**For the curator: nothing.** The rung is 1.5 after S1.

## 1. The tree

`tools/phases.sh` runs the publisher on the tree of `CompilerBuiltin` as four commands leave it:

    grammar:   groups  40, facts  49, with a body  42; facts   4576 bytes
    typecheck: groups 358, facts 414, with a body 387; facts  79030 bytes
    desugar:   groups 397, facts 461, with a body 450; facts  95407 bytes
    compile:   groups 397, facts 461, with a body 450; facts 132473 bytes

- **Before the check** (`grammar`), a body such as `= v` has no type, so nothing says that `v` becomes an `int` there. The team's own form makes this worse for the later readers. In `programs/Lay.fss`, `value object U(x: RR64) twice = x + x ... end`, the field `twice` has no type in the tree before the check, and `RR64` after it. So a layout cannot come from that tree. This rules out `phases.md`'s design, "from the component's tree before the check"; `RANKED.md`, section 5, item 5, doubted it for the numerals.
- **After the check** (`typecheck`), a coercion that the checker put in is a node of its own kind, and a getter is not yet a method. 63 bodies are lost.
- **After the desugaring** (`desugar`), a native operation is a call of an alias, `jMakeNN64FromZZ64`. The last phase writes the class, the method and the descriptor in its place:

      desugar:  (call com.sun.fortress.nativeHelpers jUnsignedIntToLong () ...)
      compile:  (java com.sun.fortress.nativeHelpers.simpleUnsignedIntArith toLong "(I)J" ...)

  The two other facts that differ name another component for `===`: only the last phase writes which component's operator the call reaches.
- **The last tree has one more reason**: the component's own classes are made from it. So its facts and its jar cannot tell two stories.

**Does that tree vary with the caches' state?** The file of `CompilerBuiltin` is the same, byte for byte, from an empty folder, from a filled one, and from a check on demand; `FortressLibrary`'s from the cold compile of the fourteen and from a check on demand over filled caches (`tools/phases.sh`, and section 5's run). The file holds no place in a source, no path, no date and no generated number. The known cases in which the check itself varies, R-1604, R-1468, R-1614 and R-1615, are faults of the apis' entries. S1 and S3 end the last three.

## 2. The form

The first lines of `CompilerBuiltin`'s file, and two of its groups (shortened):

    facts 1 CompilerBuiltin
    apis AnyType CompilerAlgebra CompilerBuiltin
    fn coerce✎RR64
     (decl () (CompilerBuiltin.RR32) CompilerBuiltin.RR64 () -1 (java ...simpleDoubleArith floatToDouble "(F)D" $0))
     (decl (nat nat nat) ((CompilerBuiltin.NaturalNumeral #0 #1 #2)) CompilerBuiltin.RR64 () -1 (java ...simpleDoubleArith numeralToDouble "(Ljava/math/BigInteger;II)D" (size 2 CompilerBuiltin.ZZ) (size 1 CompilerBuiltin.ZZ32) ...))
    method NN32 <
     (decl () (CompilerBuiltin.NN32 CompilerBuiltin.NN32) CompilerBuiltin.Boolean () 0 (java ...simpleUnsignedIntArith unsignedIntLT "(II)Z" ...))

- **A key is a question**, "what does this component declare as the function `coerce✎RR64`". Its group is the whole answer: every overload of the name, one that the language does not cover too, with `?` for its body. A reader that must know that a name has one declaration can then know it.
- **A fact is `(decl STATIC-PARAMETERS PARAMETERS RESULT WHERE SELF BODY)`.** Parameters are written by position, so a rename changes nothing. Types carry their component's name. The `where` part holds a coercion's size conditions.
- **A body's language**: a parameter; a static parameter as a value, at the type that the checker gave it; a constant; a call of a static Java method, of a function, of a method. `compiler/FactsPublisher.java` states it whole.
- **Text**, since a fact is short, a difference can be read with `diff`, and the digest needs one fixed spelling. The two big files are 13.6 and 6.6 KB compressed.

**Why the digest is per key.** Most edits of a library change no fact, or one that few programs asked for. The 405 programs ask eight different questions, 279 of them for `coerce✎ZZ32`. With one digest for the file, each new native operation in `FortressLibrary` would compile every program again. `ComponentFactsJUTest` checks that an edit that changes no fact leaves the program's jar alone.

## 3. The later readers

Each comes by the same key, digest and question. "Built" says what the prototype holds.

| reader | its facts | what the form needs | built |
|---|---|---|---|
| **A numeral's constant** (F-347) | the coercion's body, and the bodies that it calls | `fn`, `method` | yes |
| **A native operation's name** (Q4 of `01-table-and-codegen.md`; C2a, C8) | the helper's class, method and descriptor | nothing new: a native operation is a body `(java ...)`. All 581 bindings to helpers of `FortressLibrary` and `FortressBuiltin` are in their files, and the 14 of `FlatString`. The transfer helpers stand around the call, so C8 can take them off | the facts, not the reader |
| **A value type's layout** (C2b, C6) | is it a value object; its fields in order, each with type and `var` | a new kind of key, `type NAME`, with one term `(object value STATIC-PARAMETERS EXTENDS FIELDS)`. It gives the fields' **types**, not the layout: a field's type can belong to a third component, and the table of representations asks for that one's facts in turn | no |
| **The frames** (R-1610, `ManglingClassWriter.componentJar`) | each class's superclass and interfaces | the same term: they follow from its `EXTENDS`, in order | no |
| **A number type's range**, as the checker reads it (`library-special-cases-2026-12-22.md`, place 23) | the `where` clause of the coercion | nothing. The clause is in the api, and the check may read only apis | — |
| **The refusal of a number that does not fit in a coercion of another component** (R-1131) | which of the four numbers the body turns into a bounded type | `(size k T)` in a published body gives it. For a `do` block, which the language leaves out, a key `numbers NAME` with the pairs. **The refusal belongs to the step after the check**, never into it | no |

**The rule that the last two rows show: a check never asks for facts.** If it did, a component's facts would depend on another's, and the two big library components would wait for each other. In the prototype the phases up to `PUBLISH` have no way to ask.

The reader of an unknown kind of key skips it, so a new kind changes no old reader; the number in the first line is for a change of an old kind.

## 4. The road

**Asking** (`repository/GraphRepository.java`, `facts`): the linker says which component implements the api for this reader. If its file is no older than the sources that its check reads, the file answers. If not, the repository runs the phases up to `PUBLISH` on it.

**What each case gives:**

| the other component | the answer |
|---|---|
| is there and passes its check | its facts |
| has a facts file older than a source | its facts, made again |
| does not pass its check | nothing; the file says `refused`, so that it is not checked again until a source changes. The program compiles, with the plain call, as separate compilation wants |
| is not there: only the api is | nothing |
| is another one than last time | its own facts, and the program is compiled again |

So the class files follow from the sources, in each case. The third case was met by accident, a copy of the library that the checker refused: the file says `refused`, the question has the answer `-`, and `FactsSeven` compiles and prints 7.0.

**Recording.** `X-<hash>.reads` lies beside the program's tree, one line for each question: the api, the component, the key, the digest. When S1 is there, these lines are part of its record, and the prototype's `apis` line and its test by dates go: S1's record holds them better.

**As the sources stand, not as the jar was made.** After an edit of the library and before its compile, a program could be given the old facts, which fit the old jar, or the new ones. The prototype gives the new ones: else the result would depend on what was compiled when. For a numeral, a new constant beside an old jar is harmless. **For a layout it is not**, so `fortress run` must then refuse a jar whose questions the jars beside it answer otherwise, as S2 already plans. It compares jars with jars, never with sources. For that, each jar carries its own facts file and its questions. Not built.

## 5. What was run

Machine: 4 CPUs, `Intel(R) Xeon(R) Processor @ 2.10GHz`, booted 2026-12-22 10:35:46, JDK 25.0.5.1. No speed was measured.

**The gated test**, `compiler/codegen/ComponentFactsJUTest`, a class of `testFast`'s misc track. It puts a copy of `CompilerBuiltin.fss` beside a program, so that the caches hold nothing of it, compiles the program three times and reads the constant out of its class:

    base, over filled caches:   ... the program's source as it was (R-1611) expected:<[0.7]> but was:<[7.0]>
    base, over an empty folder: ... nothing of its coercion's component in the caches (R-1576) expected:<[7.0]> but was:<[]>
    prototype:                  Tests run: 2, Failures: 0, Errors: 0      (ant testOnly -DtestPattern=ComponentFactsJUTest)

`NumeralCoercionFoldJUTest`, moved from trees to facts, asserts the same values as before: 10 tests, 0 failures.

**R-1611's own script**, `disk-caches-2026-12-22/scripts/e10-coercion-body.sh`, on the prototype's build: `Seven` prints 7.0, and after the edit 0.7, as `Later` does.

**The 405 programs** (`tools/states.sh`), the base over filled caches against the prototype over a folder without the library's trees and facts:

    first patch:  TOTAL jars 405, entries 6185, classes 5059, jars differing 0
    both patches: TOTAL jars 405, entries 6185, classes 5059, jars differing 2

The two, `OpenTypeChecker` and `OpenTypeWhereConstraintChecker`, differ in the opened variables' numbers alone (`E#172` against `E#3`), which is what the second patch changes. The refusals and messages of the other 293 programs are equal.

**The fourteen components of the one library**, `OneLibraryComponents.test` once, from an empty folder, with the first patch (`tools/one-library.sh`): `OK (14 tests)`. Beside the main tree's jars:

- 12 jars are the same, `FortressLibrary`'s 1,618 classes among them.
- `FortressBuiltin`: 64 of 122 classes differ, by the 90 numerals that are constants now (83 at `ZZ32`, 5 at `ZZ64`, 2 at `RR64`). `tools/class-diff.py` finds no other kind of line, once the lines that moved are paired.
- `List`: one class, by the opened variables' numbers. With both patches, `List` alone, `List` after `String` in one JVM, and `List` with a check of `FortressLibrary` in the midst give one jar.

**The cost, from the same run:**

| component | tree, bytes | facts, bytes | groups |
|---|---|---|---|
| `FortressLibrary` | 31,671,977 | 156,618 | 651 |
| `RangeInternals` | 21,377,592 | 55,696 | 134 |
| `FortressBuiltin` | 8,363,098 | 143,237 | 391 |
| `String` | 4,894,072 | 3,992 | 21 |
| `List` | 3,418,204 | 1,631 | 12 |
| the other nine | 1,970,859 | 9,679 | 42 |
| the prelude's `CompilerBuiltin` | 8,351,605 | 132,473 | 397 |

- Trees of components read by the fourteen compiles: none. Today, by reading the code, two: `FortressLibrary`'s and `FortressBuiltin`'s, 40 MB, once in each JVM.
- Checks: 15 in place of 14. `FortressBuiltin` is compiled first and asks `FortressLibrary` five questions, so that one is checked for its facts, and again for its own compile. A check of `FortressLibrary` with its apis walks 602.7 million nodes (`perf-probes/checker-library-growth/REPORT.md`), 130.4 with that probe's patches. If the checked tree is kept, the count is 14 again. That needs an entry that says "checked, no code yet", which is S1's record; without it, R-757's fault would leave the component without a jar.
- The prelude's library order asks for no check, since `CompilerBuiltin` asks only itself, and `CompilerLibrary` comes after it.

**Not run:** any whole suite; the byte oracle; walk's suite (walk runs none of the new phase and writes no new file; one program was run); a program with a component that has no source; `fortress link` from an empty folder.

## 6. The ways not taken

1. **The tree before the check** (`phases.md`). It holds neither the numbers' types nor a body field's type: section 1.
2. **The api states them.** A component may keep fields to itself (`basic/components/source-code.tex:459-460`), and a program is not to see a layout (P-193).
3. **The whole tree, asked for through the repository and recorded.** 31.7 MB read for a numeral, and a digest that changes with every edit, since the tree holds places and paths. Every program would compile again after each edit of the library.
4. **Pieces of the tree in the caches' own text form.** They hold spans, absolute paths and the checker's lists of overloads, so one body has as many forms as there are checkouts.
5. **The finished answer in place of the body**: "`ZZ32`: the number itself; `RR64`: this helper". It serves the 14 plain coercions of 20 and no program's own, and folding would pull another component's facts into the file.
6. **Only what the first reader needs**: the coercions and what they call. A coercion can call another component's operator, and that component cannot know it. By form costs 157 KB at most.
7. **From the jar**, as an attribute of its classes. A jar needs the other component's facts first, and the two library components need each other's.
8. **A constant that the JVM computes at the first run** (`ldc` of a dynamic constant that calls the coercion). It would end R-1576 and R-1611 for numerals with no file. It gives the native operations and the layouts nothing, and they need the road anyway.
9. **A record of dates or of whole files.** It compiles too much again, and "nothing there" has no date.

## 7. The rung

**S2, 1.5 rungs, after S1.** The disk caches' review said 2; the form and the road are now written.

| step | what | rungs | files |
|---|---|---|---|
| 1 | The two patches, with the questions in S1's record and the checked tree kept. It closes R-1576, R-1540, R-1611 and the new defect | 1 | `compiler/FactsPublisher.java`, `repository/ComponentFacts.java`, `compiler/phases/PublishPhase.java` (new); `repository/{GraphRepository,CacheBasedRepository,FortressRepository,StubRepository}.java`; `compiler/phases/{PhaseOrder,CodeGenerationPhase}.java`; `compiler/codegen/{CodeGen,NumeralCoercionFold}.java`; `Shell.java`; `compiler/StaticChecker.java`; `scala_src/typechecker/Formula.scala`; the two tests |
| 2 | The key `type`, the frames from it (R-1610), and `run`'s refusal | 0.5 | `compiler/codegen/ManglingClassWriter.java`, `CodeGen.java` (the jar's two entries), `bin/run` or the run's loader |

The readers of native operations and layouts stay inside C2a, C2b and C6.

**How step 1 shows that it is right:** the gated test; `tools/states.sh`, no difference but the opened variables' numbers; the byte oracle, whose differences are the 90 numerals of `FortressBuiltin` and the numbers.

**Traps that the prototype met:**

- **A check on demand must set the type checker on.** It is a switch of the JVM that only the commands set (`phases.md`, finding 5). Without it, a file of facts came out without types, and every numeral lost its constant in silence. The prototype sets it and puts it back. If the rung on the commands' settings lands first, it asks that one.
- **The checker takes a component for the library's by its path**: only a file under a folder `LibraryBuiltin` or `Library` may write the numeral types (`scala_src/typechecker/TypeWellFormedChecker.scala:49`). A test that copies the library needs such a folder.
- **The nested check changes the JVM's other registries** too. The runs of section 5 found one that reaches a class file, the counter of opened variables.
- `NumeralCoercionFold` keeps its two tables of the library's number types, which were there before. The table of representations (C1) takes them over.

**If S1 does not come first**, the patches land as they are, at the price of the 15th check, and of dates in place of hashes.

## 8. Hand-overs

**Defects.** Two, both new; `ledger.py check` finds no broken rule in the rows but the open number. Both go in the section "12. The compiled path: constructs, crashes and the switch-over". The first, shown by a run on the main tree's build (`tools/opened-names.sh`): `List.jar` made in the group holds `E#160` and `E#161`, and made alone `E#22` and `E#23`.

```
| ? | a component's jar depends on what else its JVM checked, where a class name holds a type or size that the checker opened from a `comprises` clause: against the one library, `List.jar` names `E#160` and `E#161` compiled after seven other components, and `E#22` and `E#23` compiled alone | NEGATIVE-VERIFIED | implementation gap (checker) | silent | `explorations/perf-probes/component-summary/tools/opened-names.sh` | probe component-summary | siblings: 1488, 1430. At 386ad87512: one class differs, `List$AnyList$DefaultTraitMethods`, by the numbers alone; so do `OpenTypeChecker` and `OpenTypeWhereConstraintChecker` of `compiler_tests/`. `Formula.openedSizes` (`scala_src/typechecker/Formula.scala:148-149`) counts over the JVM. No run shows a program that behaves otherwise. Repair, tried: `patches/0002-opened-sizes-numbered-in-a-component.patch` beside the script starts the count at each component's check. Workaround: compare jars that were compiled in one order. |
```

The second, met when a comparison of jars gave 54 false differences (`tools/sibling-folder.sh`): a program compiled from a folder whose path begins with the text of the tree's path, as each worktree `fortress-<name>` beside `fortress` does, gets a part of the folder's name in its class file. Not part of this rung; a fix of one line.

```
| ? | a compiled program's class file holds a part of its folder's name where the folder's path begins with the tree's own path text, as `/home/user/fortress-99mK` beside `/home/user/fortress`: the instance table of a generic function is named `_-99mKTupleStaticArgDispatchCompiled…table` | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | `explorations/perf-probes/component-summary/tools/sibling-folder.sh` | probe component-summary | siblings: 1488. At 386ad87512's code. `NodeFactory.terseSpan` (`nodes_util/NodeFactory.java:452-458`) writes `_` for the tree's path without asking for a `/` after it, so `Naming.withoutFolders` (`runtimeSystem/Naming.java:293-303`) does not know the rest for a folder. 54 of 405 programs of `compiler_tests/` got other jars from such a folder. No run shows a program that behaves otherwise. The project's worktrees have such names. Repair: ask for the separator. Workaround: compare jars whose sources lie in one folder. |
```

**Sentences of the specification made false.** None.

**Decisions**, each mine, none covered by a decision of the curator, and each can be undone: the last of the four trees (section 1; the other three are measured there); publishing by form (section 6, item 6); a digest for each key (section 2); the facts of the sources as they stand (section 4); a component that fails its check publishes nothing, and its users compile (section 4; the alternative, an error for the user, would end separate compilation).

**Points to report.** None was named beyond those of section 0.

**For FACTS.** Two facts; nothing was written there.

1. *The tree that the code generator is handed is the only one of a compile that holds what other components' code rests on: the types of a coercion's numbers are written by the check, 63 of 450 bodies of `CompilerBuiltin` take their final form in the desugaring, and a native operation's class, method and descriptor stand only after the phase OVERLOADREWRITE.* Path: the compiled path. Limits: counted for `CompilerBuiltin`, with the prototype's publisher. The choice that a worker would get wrong: reading a helper's name, or a value type's field types, from an earlier tree, or from `fortress typecheck`'s entry. Evidence: `tools/phases.sh`; `programs/Lay.fss` for the field's type. Detail: section 1.
2. *A component's class files depend on what else its JVM checked, where they name a type or size that the checker opened from a `comprises` clause: the names are numbered by one counter of the JVM (`scala_src/typechecker/Formula.scala:148-149`).* It bounds F-354, "whatever else their JVMs compiled", which does not hold for `List` against the one library, nor for `OpenTypeChecker` and `OpenTypeWhereConstraintChecker` of `compiler_tests/`. The choice: comparing such a jar made alone with one made in a group. Evidence: `tools/opened-names.sh`, a run on the unchanged code at `386ad87512`. Its row is the first draft above. F-354's "No generated name holds a folder" has the second draft's limit. Detail: section 5, and "Defects" here.

**Commands.**

- `tools/lib.sh`'s `batch TREE CACHES LIST` compiles a list of programs in one JVM over a private folder.
- `tools/class-diff.py A.jar B.jar` counts, by form, the lines in which two jars' classes differ.
- `java ... Facts TREE OUT` (`tools/Facts.java`) writes the facts of a tree of `analyzed_cache`.

**Rules for the skills.** None before the rung lands. After it, in `build-and-caches.md`: "unless you edited the body of a coercion from a numeral. A program then keeps its numerals' old values until you `touch` and compile it (ledger R-1611)" goes.

**Questions for the curator.** None. S2's place in the plan is question 1 of `RANKED.md`, as before.

**The INDEX line**, not added here, at the coordinator's word:

- `explorations/perf-probes/component-summary/REPORT.md`: From which tree a compiled component's file of facts is made, at which point of the compile, and in what form: a design probe with a prototype, for the disk caches' repair S2.

## 9. The files

- `patches/0001-a-component-publishes-its-facts.patch`, `patches/0002-opened-sizes-numbered-in-a-component.patch`: apply in this order on `386ad87512`.
- `programs/Lay.fss`. The numerals' program is `reviews/architecture-debt-2026-12-22/programs/NumeralPlaces.fss`.
- `tools/`: `phases.sh`, `states.sh`, `one-library.sh`, `opened-names.sh`, `sibling-folder.sh`, with `lib.sh`, `Facts.java` and `class-diff.py`. Each header says what it shows and what it needs.
