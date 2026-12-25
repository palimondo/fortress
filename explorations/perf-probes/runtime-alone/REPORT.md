<!-- Finished patch for piece 5 of the clean-up batch: the run time of a compiled program names no class of the compiler, and stamping an instance's class is a function from bytes to bytes. With R-1421's repair, completed for templates, as a commit of its own. Branch probe/runtime-alone, cut from main's edd573470. -->

# The run time alone, and stamping as a function

## 1. What the branch brings, and how a rung takes it

The branch is `probe/runtime-alone`. It stands on `main`'s `edd573470` and merges no other branch. A rung merges it whole, or takes its commits in order:

| Commit | What it brings |
|---|---|
| `c4a972604f` | `FValueHandle` and `TransactionRecord` leave the run time |
| `d451a79906` | the piece: the run time names no class of the compiler; `Stamping.stamp`; two unit tests |
| `@RTA@` | the test of the run time's classes reads the default package too |
| `@UI@` | the JVM type of an intersection is `Object`, as a union's is, and a template keeps both until it is stamped: R-1421 and R-365 close |

The last commit needs the second. Each of the others stands without it.

**The run time names nothing of the compiler, the checker or the tree.** What both sides use moved to `runtimeSystem/`, by `git mv`:

| What | From | To |
|---|---|---|
| `ManglingClassWriter`, `ManglingMethodVisitor` | `compiler/codegen/` | `runtimeSystem/` |
| `SignatureParser` | `compiler/nativeInterface/` | `runtimeSystem/` |
| `SPRINGBOARD_NAME`, `SPRINGBOARD_DESC` | `compiler/NamingCzar` | `runtimeSystem/Naming` |
| the names of `String` and `Class` that the loader's descriptor factory writes | `NamingCzar`'s constants | `Naming.javaString`, `Naming.javaClass` |
| the choice of the library, read by `LibraryNames` (both copies) | `compiler/WellKnownNames` | `repository/ProjectProperties`, where it is made |
| `enQuote` and its three helpers | `nodes_util/Unprinter` | `useful/Useful` |

Nothing is left at the old places. `FValueHandle` and `TransactionRecord` named the compiler's method visitor and had no caller (section 5, decision 1).

**Stamping is a function.** `Stamping.stamp(template, xldata, instance, sargs, classFiles)` (`runtimeSystem/Stamping.java:45`) takes the template's bytes, its static parameters, the instance's name, the static arguments and a `Stamping.ClassFiles`, and answers the instance's bytes. `ClassFiles` has two methods: the translation data of another template, and the file of another class. The loader implements it. `InstantiatingClassloader.readAndExpandGenericThing` calls the function, and keeps the check of `fortress.bytecode.verify`.

Stamping loaded a class in one place, and no longer does. `MethodInstantiater` asked `Class.forName` whether a class without a file is an interface. A trial that logged each such call, over 93 test files of `compiler_tests`, 68 of `one_library_tests` and programs of my own, met only one kind of name: the descriptor of a type at an operator, as `Marked❮+❯$RTTIi`. Its answer now comes from the template's file, `Marked❮❯$RTTIi` (`MethodInstantiater.interfaceByClassFile`).

The loader itself is made when it is first asked for: `InstantiatingClassloader.only()` in place of the field `ONLY`. So the compiler, and the unit test, which use the class's static members, make no loader.

**The tests.**
- `runtimeSystem/RunTimeAloneJUTest` reads the class files of the run time in `build` and, for the one library, in `build-one`, and every class of this tree that they reach. It looks at every name in a class file, also those in strings, since the loader names classes so. Beside the run time's own folders and the default package it allows `useful`, `numerics` and `ProjectProperties`, and it reads what is reached there too. Any other use is refused as "X uses Y". A third test shows that the same reading names a use of the tree by `VarCodeGen`.
- `runtimeSystem/StampingJUTest` writes a template with a type, a size and an operator parameter, stamps it with a `ClassFiles` that answers from a map, and reads the result: names and types, calls that turn virtual on a class and stay on an interface, the size as a value, the descriptor, a union, and a size refused outside its kind. The last test checks that no loader was made.

**What a rung must not repeat:** the move of the three classes; the trial of `Class.forName`; the byte comparison of section 3, unless it changes the code.

**What the next pieces find.**
- C1's table of representations can stand in `runtimeSystem/` or in `compiler/runtimeValues/`. `RunTimeAloneJUTest` refuses it if it reaches the compiler.
- L1's pass goes into `Stamping.stamp`, between the reader and the writer. `StampingJUTest` shows how to test it alone.
- The compiler still calls the loader's static members, as the review says.

## 2. How many classes a hello program loads

Counted by the JVM's own list (`-Xlog:class+load`), `fortress run` of a program that prints one word, one thread. A count, not a timing.

| Library | Before | After | Of the tree (`nodes`) before | after |
|---|---|---|---|---|
| the one library | 2723 | 1659 | 1024 | 0 |
| the prelude | 1313 | 1315 | 0 | 0 |

- About 1100 of the classes left are the JDK's, and 31 are ASM's.
- The review's "about a thousand classes of the syntax tree" holds for the one library alone. There the loader writes a factory for a generic type's descriptor, and took three string constants for it from `NamingCzar`. That class's initialisation makes types of the tree. A hello program on the prelude makes no such factory.
- On the prelude the count grows by two: `Stamping` and `Stamping$ClassFiles` are new, the loader's holder too, and `WellKnownNames` is gone; the rest are lambda forms of the JDK.

@CL@

## 3. The byte comparison

`oracle.sh` against the base build, at `d451a79906`: **339 jars, 33,994 entries, 26,367 classes, none differs**; the negative control caught 52 of 52. Of the classes, 10,202 are those that the loader stamped for the runs of 26 programs: the three quick checks (3070, 2822 and 2547), the two Mandelbrot programs, and the gate's atomic programs.

No program of the oracle stamps a call on a descriptor at an operator, where the answer's source changed. So I compared the stamped classes of five more programs, old code against new, among them one that takes that path: 177 classes, none differs.

At `@UI@`: @ORACLE2@

## 4. R-1421's repair (`intersection-erasure.patch` of `probe/entry`)

**The rule is right.** The JVM type of an intersection is `Object`, as a union's is, and the type's text stays in the member's name. The class writer of the code generator wrote a declaration at the union's own name, while each call was erased; the two now agree.

**The patch as it stood was incomplete.** In a template, a union can name a static parameter: `pickOr[\T\](x: T, b: Boolean) = if b then x else "none" end`. The code generator erased it at once, so the member's name kept `T`, while a caller at `ZZ32` names `Union⟦String,ZZ32⟧`. With the patch, that program died with `StackOverflowError` in place of the base's `NoSuchMethodError`.

**What is built.** The code generator's writer leaves a union or an intersection as it is in a template, in a declaration as in a call or a field, and stamping erases it once the static arguments stand in it. One method decides it, `ManglingClassWriter.erases`, which `CodeGenClassWriter` answers with false for a template. A class is a template if its name holds static brackets: of the 1,284 such classes of the two libraries, each has its `.xlation` file, and no other class has one.

Closed by it, each seen failing on the old code through the harness:

| Test | On the old code |
|---|---|
| `compiler_tests/OverloadedFnValueCaptured` (promoted, R-1421), with a local function, a call at `String`, and an overloaded function in a top-level variable | 'Unable to read serialized data for Intersection⟦⟧' |
| `compiler_tests/UnionReturn` (promoted from `XXXUnionReturnRungS`, R-365) | `VerifyError: Bad return type`, in `UnionReturn.pick` |
| `compiler_tests/UnionTypeValue` (new): a union captured by a function expression and by a local function; the result of a function expression, a method, a narrowing method, an operator, an overloaded and a generic function, a generic object's method; a tuple's element | `VerifyError: Bad return type`, in `UnionTypeValue.over` |

On the old code, the first case to fail hides the rest of a test. Alone, `captured by a function expression` dies with `NoSuchMethodError` at the closure's constructor, and the generic function and the generic object's method die with `NoSuchMethodError` at the call.

Two expected failures of R-559 changed their place. `XXXCoverageReturnInferred` and `XXXTypecaseNameTupleIntersection` died before their first line, and now print REACHED and die where the instance is made, still for want of an intersection's descriptor. Their `.test` files say so. Their two siblings already did.

Not covered: an overloaded function whose declarations take different numbers of arguments, as a value (`gg` in the entry probe's `TopOv.fss`), is refused by the code generator without that branch. With both branches it should run; a gather adds it to `OverloadedFnValueCaptured`.

@REST@
