<!-- Finished patch for piece 5 of the clean-up batch: the run time of a compiled program names no class of the compiler, and stamping an instance's class is a function from bytes to bytes. With R-1421's repair, completed for templates, as a commit of its own. Branch probe/runtime-alone, cut from main's edd573470. -->

# The run time alone, and stamping as a function

## 1. What the branch brings, and how a rung takes it

The branch is `probe/runtime-alone`. It stands on `main`'s `edd573470` and merges no other branch. A rung merges it whole, or takes its commits in order:

| Commit | What it brings |
|---|---|
| `c4a972604f` | deletes `FValueHandle` and `TransactionRecord`; **undone by `039ed9644c`** |
| `d451a79906` | the piece: the run time names no class of the compiler; `Stamping.stamp`; two unit tests |
| `2d2d98e67b` | the test of the run time's classes reads the default package too |
| `123379fd90` | the JVM type of an intersection is `Object`, as a union's is, and a template keeps both until it is stamped: R-1421, R-365 and R-1562 close |
| `49f65617e6` | a test on the one library for the same repair |
| `5f22f9000a` | `link-check` reads a template's members as stamping writes them |
| `039ed9644c` | `FValueHandle` and `TransactionRecord` stand in the run time again, and name nothing of the compiler |

The first three and the last are the piece, and change no class file that the compiler writes. The three between belong together: without `5f22f9000a` the class check reports a false finding on two of the model programs.

**The run time names nothing of the compiler, the checker or the tree.** What both sides use moved to `runtimeSystem/`, by `git mv`:

| What | From | To |
|---|---|---|
| `ManglingClassWriter`, `ManglingMethodVisitor` | `compiler/codegen/` | `runtimeSystem/` |
| `SignatureParser` | `compiler/nativeInterface/` | `runtimeSystem/` |
| `SPRINGBOARD_NAME`, `SPRINGBOARD_DESC` | `compiler/NamingCzar` | `runtimeSystem/Naming` |
| the names of `String` and `Class` that the loader's descriptor factory writes | `NamingCzar`'s constants | `Naming.javaString`, `Naming.javaClass` |
| the choice of the library, read by `LibraryNames` (both copies) | `compiler/WellKnownNames` | `repository/ProjectProperties`, where it is made |
| `enQuote` and its three helpers | `nodes_util/Unprinter` | `useful/Useful` |

Nothing is left at the old places. Two unused files of the team's first design of transactions stay where they are, with one change each. `FValueHandle` holds the visitor that it writes to as ASM's `MethodVisitor` and no longer as the compiler's `CodeGenMethodVisitor`, which extends it; it calls nothing else of it. `TransactionRecord` loses an import of `VarCodeGen` that it never used.

**Stamping is a function.** `Stamping.stamp(template, xldata, instance, sargs, classFiles)` (`runtimeSystem/Stamping.java:45`) takes the template's bytes, its static parameters, the instance's name, the static arguments and a `Stamping.ClassFiles`. It answers the instance's bytes. `ClassFiles` has two methods: the translation data of another template, and the file of another class. The loader implements it. `InstantiatingClassloader.readAndExpandGenericThing` (`:490`) calls the function, and keeps the check of `fortress.bytecode.verify`.

Stamping loaded a class in one place, and no longer does. `MethodInstantiater` asked `Class.forName` whether a class without a file is an interface. I logged each such call over 93 test files of `compiler_tests`, 68 of `one_library_tests` and programs of my own. No test came to it. One program of mine did (`OprArmOfOwner.fss`, section 5), for the descriptor of a type at an operator, `Marked❮+❯$RTTIi`. The answer now comes from the template's file, `Marked❮❯$RTTIi` (`MethodInstantiater.interfaceByClassFile`).

The loader is made when it is first asked for: `InstantiatingClassloader.only()` in place of the field `ONLY`. So the compiler and the unit test, which use the class's static members, make no loader.

**The tests.**
- `runtimeSystem/RunTimeAloneJUTest` reads the class files of the run time in `build` and, for the one library, in `build-one`, and every class of this tree that they reach. It looks at each name in a class file, also those in strings, since the loader names classes so. Beside the run time's own folders and the default package it allows `useful`, `numerics` and `ProjectProperties`, and reads what is reached there too. Any other use is refused as "X uses Y". A third test shows that the same reading names a use of the tree by `VarCodeGen`. On the old classes the test lists 12 uses, by `LibraryNames`, `stringOps`, `ClassLoadChecker`, `FValueHandle`, `InstantiatingClassloader`, `MainWrapper` and `Naming`.
- `runtimeSystem/StampingJUTest` writes a template with a type, a size and an operator parameter, stamps it with a `ClassFiles` that answers from a map, and reads the result: names and types, calls that turn virtual on a class and stay on an interface, the size as a value, the descriptor, a union, and a size refused outside its kind. The last test checks that no loader was made.

**What a rung must not repeat:** the move of the three classes, the trial of `Class.forName`, and the byte comparisons of section 3, unless it changes the code.

**What the next pieces find.**
- C1's table of representations can stand in `runtimeSystem/` or in `compiler/runtimeValues/`. `RunTimeAloneJUTest` refuses it if it reaches the compiler.
- L1's pass goes into `Stamping.stamp`, between the reader and the writer. `StampingJUTest` shows how to test it alone.
- The compiler still calls the loader's static members, as the review says.

**What is left open:** R-559, the descriptor of an intersection, and R-1472, the union of more than two (section 5).

## 2. How many classes a program loads

Counted by the JVM's own list (`-Xlog:class+load`), one thread. A count, not a timing. `fortress run` of a program that prints one word:

| Library | Before | After | Of the tree (`nodes`) before | after |
|---|---|---|---|---|
| the one library | 2723 | 1659 | 1024 | 0 |
| the prelude | 1313 | 1315 | 0 | 0 |

- Of the 1659, 1195 are the JDK's, 31 ASM's, 108 the run time's own Java, and 325 are compiled Fortress classes.
- The review's "about a thousand classes of the syntax tree" holds for the one library alone. There the loader writes a factory for a generic type's descriptor, and took string constants for it from `NamingCzar`, whose initialization makes types of the tree. A hello program on the prelude makes no such factory.
- On the prelude the count grows by two. `Stamping`, `Stamping$ClassFiles` and the loader's holder are new, and the compiler's writers only changed their package.

**Every running program, not hello alone.** I listed the classes of 140 runs: the programs of the compiled tests of section 6 that run in a JVM of their own, and the three quick checks of microGPT, which load 4,478 to 4,973 classes. They load 161 different Java classes of this tree, and none from outside the run time.

## 3. The byte comparison

**The piece, at `d451a79906`:** 339 jars, 33,994 entries, 26,367 classes, **none differs**; the negative control caught 52 of 52. 10,202 of the classes are those that the loader stamped for the runs of 29 programs, among them the three quick checks and the two Mandelbrot programs.

No program of the oracle stamps a call on a descriptor at an operator, where the answer's source changed. So I compared the stamped classes of five more programs, old code against new, one of which takes that path: 177 classes, none differs.

**The erasure, at `123379fd90`:** 16 of the 339 jars differ, by design. The 29 jars of stamped classes are all the same. With `javap`, I read every class that differs in one copy of each jar:

| Jar | Classes | What changed |
|---|---|---|
| `RangeInternals` (in 6 folders) | 21 | a function expression whose result is a union: `apply` was declared at the union's own name, and is now declared as each caller calls it, `applyUnion⟦…⟧` with an `Object` |
| `fortress.FortressLibrary` (in 6 folders) | 2 | templates: a call keeps the union until stamping |
| `FlatArrays`, `FlatArrays2`, `ArrayAlgebra`, `MicroGptData` | 3, 3, 1, 1 | templates: a call of `assert` at a union likewise |

The 21 could not run before. `OneLibraryUnionResult` calls two of them (section 4).

## 4. R-1421's repair (`intersection-erasure.patch` of `probe/entry`)

**The rule is right.** The JVM type of an intersection is `Object`, as a union's is, and the type's text stays in the member's name. The code generator's class writer wrote a declaration at the union's own name, while each call was erased; the two now agree.

**The patch as it stood was incomplete.** In a template, a union can name a static parameter: `pickOr[\T extends Any\](x: T, b: Boolean) = if b then x else "none" end`. The code generator erased it at once, so the member's name kept `T`, while a caller at `ZZ32` names `ZZ32`. With the patch, that program died with a `StackOverflowError` in place of the base's `NoSuchMethodError`.

**What is built.** The code generator's writer leaves a union or an intersection as it is in a template, in a declaration, a call or a field. Stamping erases it once the static arguments stand in it. One method decides it, `ManglingClassWriter.erases` (`:317`), which `CodeGenClassWriter` answers with false for a template. A class is a template if its name holds static brackets: each of the 1,284 such classes of the two libraries has its `.xlation` file.

**The patch must not be applied again.** `probe/entry` carries it as a file only.

Each test was seen failing on the old code through the harness:

| Test | On the old code |
|---|---|
| `compiler_tests/OverloadedFnValueCaptured` (promoted, R-1421), with a local function, a call at `String`, and a top-level variable | 'Unable to read serialized data for Intersection⟦⟧' |
| `compiler_tests/UnionReturn` (promoted from `XXXUnionReturnRungS`, R-365) | `VerifyError: Bad return type` |
| `compiler_tests/UnionTypeValue` (new): a union captured by a function expression and by a local function; the result of a function expression, a method, a narrowing method, an operator, an overloaded and a generic function, a generic object's method; a tuple's element | `VerifyError: Bad return type` |
| `one_library_tests/OneLibraryUnionResult` (new): `indexOf` in a grid of two and of three dimensions, and `(#3) CMP (#4)` (R-1562) | 'Was not expecting to see character l'; the comparison alone, `VerifyError: Bad return type` at `RangeInternals$\=fn@534\!9-538\!10.apply` |

Two expected failures of R-559, `XXXCoverageReturnInferred` and `XXXTypecaseNameTupleIntersection`, died before their first line. They now print REACHED and die where the instance is made. Their `.test` files say so.

**Not covered:** an overloaded function whose declarations take different numbers of arguments, as a value (`TopOv.fss` beside the entry's report). The code generator refuses it without that branch. A gather can add the case to `OverloadedFnValueCaptured`; I have not run it with both.

## 5. Defects

**A new row.**

| Summary | Status | Category | Spec | Test |
|---|---|---|---|---|
| compiled, an object whose one static parameter is an operator dies at the call of its overloaded generic dotted method, 'NoClassDefFoundError: OprArmOfOwner$Finder$RTTIi': `find[\T extends Shape\](x: Marked[\T, OP\])` beside `find(x: Shape)` in `object Finder[\opr OP\]()`; walk runs it | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/trait-parameters.tex`, "Operator Parameters" | `explorations/perf-probes/runtime-alone/OprArmOfOwner.fss` |

Its cause, as far as I followed it: the dispatch names the owner's descriptor without its operators, and the jar holds `Finder❮❯$RTTIi`. The base dies the same way.

**Rows closed.** R-1421, R-365 and R-1562, by the tests of section 4. No row holds two more forms: a captured variable of a union type (`probe/entry`, defect 1), and a function expression with a union result (`probe/names`, D-1). They close with the same tests.

**Rows that stay open, and what each needs.**
- **R-559**, a generic declaration, a tuple or an arrow at an intersection. `MethodInstantiater.rttiReference` has a case for a union and none for an intersection. The team's `src/Union.java` is the model for an `Intersection$RTTIc`: a value is of it if it is of every member. A `typecase` at such a type then also needs its case in `generalizedInstanceOf`. `IntersectionAsArgument.fss` beside this report is a program for it.
- **R-1472**, `CMP` of a bounded and a left range; `=` of two left ranges dies the same way. `Union$RTTIc.factory` takes two descriptors, and `rttiReference` calls it with as many as the union has members. A factory for each number of members, or for an array of them, closes it.
- Both are one small rung: two classes of the default package and one method.
- R-1422, R-1719 and R-367 are untouched.

**Sentences of the specification made false:** none.

## 6. The checks

| Check | Result |
|---|---|
| Unit tests of `runtimeSystem`, `compiler/codegen`, `compiler/runtimeValues`, `nodes_util`, `useful` and `NamingCzarJUTest`, 43 classes | OK |
| `ComponentStoreJUTest`, 26 tests | 24 pass on caches where the test had run before. The other 2 fail there, and pass on caches without entries of their names (below) |
| Compiled tests on the prelude, 4 threads | OK (257 tests) |
| Compiled tests on the one library, 4 threads | OK (137 tests) |
| Every expected failure of `compiler_tests` (666 test files, the link halves among them) and of `one_library_tests` (43), at `039ed9644c`, one JVM for each folder | OK (667 and 44 tests): each still fails, so none is to be promoted beyond the two of section 4. Each program that a test runs was linked in the same list |
| The atomic programs, three times each at 4 threads | 72 PASS of 72 |
| The class check on the one library, the prelude and the three quick checks with their stamped classes | `new: none` on each |
| `test_link_check.py` | OK |

No whole suite and no gate was run.

**Two tests of `ComponentStoreJUTest` pass only once on one caches folder**, a fault of the test and not of this branch. `testAnEntryIsNamedByWhatItWasMadeFromAndNeverChanges` and `testATypecheckIsKeptAndNeverTakenForACompile` count every entry of `CacheNamed` and `CacheChecked`, and nothing removes those that an earlier run left. I deleted the entries and ran the two alone, twice: the first run passes, the second fails. A gate whose build has emptied the caches does not meet it. The repair is to delete the entries of the name at the test's start.

**The class check needed a repair.** It compared a template's own spelling of a member with the classes that the JVM loads, and reported `the_function of assert` as missing in `heads` and `flat`. No JVM sees a template unstamped, so the tool now reads its members as stamping writes them. **`probe/class-check-gate` makes this check a step of the gate, so the gate needs `5f22f9000a` when this branch lands.** The two merge without a conflict.

## 7. The merge with the other branches

Tried at `5f22f9000a`, each alone and with `probe/together` (`d8d01d10b3`):

| Branch | Conflicts | Resolution |
|---|---|---|
| `probe/entry` | none | |
| `probe/tree-check` | none | |
| `probe/one-evaluator` | none | |
| `probe/class-check-gate`, `probe/all-errors` | none | |
| `probe/native-node` | the imports of `FortressMethodAdapter` | `runtimeSystem.SignatureParser` stays, `Flatten` goes |
| `probe/class-plan-switch` | the imports of `CodeGen` | `runtimeSystem.SignatureParser` stays, `MemberOracle` goes |
| | `CodeGenClassWriter`, 2 places | `erases` and the one body of the two visits from here, with the switch's `access = flags(access, name, desc)` first in that body |
| | git shows nothing | `ManglingClassWriter.classFile` becomes public, and `ClassPlanComparison` imports the class from `runtimeSystem` |
| `probe/together` | the three files above | the same |

`onto-together.py` beside this report makes all of it:

    git merge --no-commit --no-ff origin/probe/runtime-alone
    python3 -I explorations/perf-probes/runtime-alone/onto-together.py .     # then git add the files that it names

What I know of the result: with `probe/together`, the Java of `codegen`, `runtimeSystem`, `nativeInterface`, `runtimeValues`, `nativeHelpers`, `OverloadSet` and `src-one` compiles, against that branch's own build. `RunTimeAloneJUTest` and `StampingJUTest` pass on those classes. No full build of the merged tree was made, and no Fortress program has run on it.

After the merge: `ant clean` once, since Java sources moved (R-1680), then `ant compileAll` and both libraries.

## 8. For piece 11 (`probe/names`)

Its patches fit after the paths of the three moved classes are changed. These places need a hand:

- `CompiledName`'s reader and writer can stand in `runtimeSystem/` only if they name nothing of the compiler. `RunTimeAloneJUTest` checks it.
- `InstantiatingClassloader.generalizedCastTo`: its `case UNION:` becomes `case UNION: case INTERSECTION:`. The same second type is in `Naming.appendNonEmptyMangledSubstring` (`:922`) and in `ManglingMethodVisitor.visitTypeInsn`, at the cast.
- `xlationForGeneric` is public and a method of `Stamping.ClassFiles`. If the patch asks by a `CompiledName`, the interface changes with it, and `StampingJUTest`'s map.
- `MethodInstantiater`'s constructor takes a `Stamping.ClassFiles`; patch 3 adds `oprs` beside it.
- **Patch 3 becomes simpler to reason about.** In a template no member's name holds a type parameter through a union any more, so only an operator parameter names a method there.
- Patch 5 meets `CodeGenClassWriter.visitMethod`, which is now one line, and `HandMade.java` of `link-check`.
- `LinkCheck.stamped` spells a member with `Naming`'s functions. It must follow a new spelling.

## 9. Decisions

1. **`FValueHandle` and `TransactionRecord` stay** (P-210), since one of their ideas is in nothing that replaced them, a clock in each record (`explorations/reviews/unused-files-harvest-2026-12-23.md`, section 1, "A clock in each record"). `c4a972604f` had deleted them, and `039ed9644c` brings them back. `git log` on each path shows both commits and what was before.
2. **The three shared classes moved whole.** A second copy, or an interface between the two sides, would keep one thing in two places.
3. **`ProjectProperties` is allowed to the run time.** It reads settings, and names nothing of the compiler.
4. **A template keeps a union** (section 4), and the class check follows (section 6).
5. **R-559 and R-1472 are not taken in.** They are other defects than the patch's.

**Questions for the curator:** none.

## 10. For the record

**For FACTS, new:**
- The run time of a compiled program names no class of the compiler, the checker or the tree. `RunTimeAloneJUTest` refuses such a use. It cannot see a class name that is put together at run time from parts.
- Stamping is a function, `Stamping.stamp`; it loads no class. Its stack-map frames can depend on which classes the same JVM has written before, since `ManglingClassWriter` keeps a register of them for the whole process (F-521).
- The JVM type of a union or an intersection is `Object`, and the type's text ends the member's name, but for a constructor's. A template keeps the type until it is stamped.

**Corrections:**
- F-385: the fall-back to `Class.forName` is gone. A name at an operator is answered by its template's file.
- F-558: `SPRINGBOARD_NAME` and `SPRINGBOARD_DESC` are `Naming`'s.
- F-521, F-536: `ManglingClassWriter` is in `runtimeSystem/`.
- `map/compile-path-walkthrough.md:537` and `map/modules-and-phases.md:423`: `ONLY` is `only()`. `modules-and-phases.md:395`: the writer's place. `map/dormant-code.md:173`: the lines of `Unprinter` moved up by 57.
- `cleanup-batch-candidates-2026-12-24.md`, piece 5: the thousand classes of the tree are the one library's alone.
- R-1421: the cause is the JVM type of an intersection, as `probe/entry` found. R-559: the two tests above now reach their first line. R-1472: `(3:) = (5:)` on two `Range[\ZZ32\]` is one more program for it.
- `explorations/perf-probes/variance/RttiProbe.java` uses `ONLY`, and compiles only on an older tree.

**Rules for the skills:**
- `references/compiler.md:101`: `FortressClassWriter.getCommonSuperClass` is in `runtimeSystem/ManglingClassWriter.java`. New: what a running program needs goes to `runtimeSystem/`, `compiler/runtimeValues/`, `nativeHelpers/` or `useful/`, and may name nothing else of the compiler; `RunTimeAloneJUTest` says what breaks this.
- `references/tests-writing.md:122`: its example of an `XXX` test is promoted. `XXXIntersectionClosureResult` is one that stays.
- An edit of how a member is spelled in a class file also needs `link-check`, whose rules hold that spelling.

**Commands**, from the tree's root:

    explorations/coordinator/tools/byte-oracle/oracle.sh <base build> $PWD $PWD/tmp/oracle
    FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh <base build> $PWD/tmp/old-caches-one junit $PWD/ProjectFortress/one_library_tests/OneLibraryUnionResult.test
    java -cp "$(bin/fortress_classpath | tail -1)" junit.textui.TestRunner com.sun.fortress.runtimeSystem.RunTimeAloneJUTest
    JAVA_FLAGS="-Xlog:class+load:file=tmp/load.txt" bin/fortress run <program>
    explorations/coordinator/tools/atomic-runs.sh tmp/atomic.txt
