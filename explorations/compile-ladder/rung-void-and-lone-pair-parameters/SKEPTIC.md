# The skeptic on rung V

**Verdict: approved,** with one repair of a defect, `c641cbe32a`, and three corrections. The five steps are right, the two faults that the worker found beside them are mended rightly, and step 5's cause is the one that the worker names, not the row's.

Judged head: `61a5e21df0`. Programs of my own lay in this tree's `tmp/`. Each ran compiled on the worker's build, on the base's code (`tools/old-fortress.sh`) where its answer matters, and under walk.

## 1. The finding: a declaration over () took every value

**What was wrong.** Compiled, a call that chooses among overloads by the value ran a declaration over `()` at every value:

    f(x: Any): String = "any"          h(x: Any), h(x: ()), h(x: ZZ32) alike
    f(x: ()): String = "void"          object O  m(x: Any), m(x: ())  end

    println(f(()) || " " || f(3) || " " || f("s"))
    walk          void any any
    the base      void void void
    the worker's  void void void

So in a dotted method, and in one that an object declares over `()` beside an inherited one over `Any`. In a set that holds a pair too, the pair's value ran the declaration over `()`.

**Why it is this rung's.** The base gave the wrong answer only where the body does not read its parameter. Where it reads it, the base died, `NoClassDefFoundError`. Step 1 gives the parameter the void value, so the loud failure became a quiet wrong value: `isVoid(same(3))` was `true` for `same(x: Any): Any = x` beside `same(x: ()): Any = x`. The ledger held no row.

**The cause.** `OverloadSet.generateCall` writes one arm for each member of the dispatch method. The arm of a member over a pair tests the value as the pair where the dispatch method takes one value. The arm of a member over `()` went with the arms that test each element, and `()` has none, so it tested nothing.

**What settles it.** `Specification/basic/overloading.tex`, "Applicability to Named Functional Calls": a declaration is applicable to a call where the arguments' type is a subtype of the parameter's. "Special Types": `()` excludes every type but `Any`.

**The repair,** `c641cbe32a`: where the dispatch method takes one value, a member over `()` goes with the pair's arms. The arm tests the value as `()` and passes nothing (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1630`, `:2060`). The file is not among the section's. Batch 45's record gives its other lines to rungs N and O, four lines about names and the ends of two comparisons; none is here.

**The test,** `compiler_tests/VoidParameterDispatchCompiled`, on the worker's code:

    Expected failure: VoidParameterDispatchCompiled's run fails its second assertion, 'the void value' for 'a value' ...
    FAIL:  the void value =/= a value; a function at a string
    Tests run: 2,  Failures: 1,  Errors: 0

and on the repaired code `OK (2 tests)`. It passes under walk. The programs above, a dispatch over two components, a generic declaration beside one over `()`, an operator and a function value over such a set then answer as walk does.

**No class of a library changes by it.** Both libraries, built again by `library-build.sh`, against the base's, by `tools/byte-oracle/jarcmp.py`: the three entries of `fortress.FortressLibrary.jar` that step 5 changes, and nothing else.

## 2. The corrections

- `a781e789bc`: three cases that the rung mends and no test held, each dead on the base. A generic method whose own type parameter is `()` (`ClassCastException`), a coercion `coerce(v: ())` that reads `v` (`NoClassDefFoundError`), and a throw in a tuple whose elements run as tasks (the compile stopped).
- `3cd38b08b3`: a defect that stood before the rung and was on no row. Compiled against the one library, a dotted method with a static parameter of its own and a varargs parameter dies at its call, `ClassCastException`. `one_library_tests/XXXOneLibraryVarargsGenericMethod` records it, NEW-V-3 in `record.md`. The harness reports the expected failure, and red where the method loses its static parameter for one run (`Failed to satisfy run_err_contains`). Its repair lies in the evaluators of arguments, which this batch leaves alone.
- `6a8e18b5f9`, and the commit of this file: two line numbers in the report, the changed sentence of F-561, the row, and a note to R-1647.

## 3. What I attacked and could not break

| construct | programs |
|---|---|
| step 1, a parameter `()` that is read | `_: ()`, a mutable local set from it, captured by a closure and by two tasks, in a method, a coercion |
| step 2, a lone `()` or pair | the constructor from another component, as a function value, called without an argument, in a value object with `===`, through a generic trait's getter; a pair of `()` and a number; a generic object with a pair over its parameter; fields initialised by calls, closures, loops, a `typecase` and a local function |
| step 3, a generic method over `()` | through a trait, a type variable and `self`; beside overloads over `ZZ32` and `String`; without parameters; over `Any`; with a size parameter; the argument a call, a block or an `if`, each evaluated once |
| step 4, a throw in a tuple | as a task, nested, in a typed and an untyped binding, both elements, an `exit`; as the argument at `()`, at a pair, at a constructor and at a generic method |
| step 5, static parameters of closures and tasks | closures that only assign the captured variable, or a tuple of them, or a field of it; a `typecase` binder; nested closures; a local function that calls itself; tasks and closures over `self` in generic methods of a trait over two sizes |
| the names `x1`, `x2` | beside a top-level variable, a mutable one, a local, a captured pair of a pair, an object's field |
| `self` in a field's initialiser | refused by the checker in all four forms, as the report says, so the constructor needs none |

The programs with tasks ran at `FORTRESS_THREADS=1` and `=4`, with one answer.

**Step 5's map by identity** could answer nothing for a node that the code generator makes itself. By reading, each node that it asks for is one of the tree's (`CodeGen.java:2808`, `:5087`, `:5233`). As a check, 63 programs of `compiler_tests/` and 47 of `one_library_tests/` that hold a closure, a loop or a task beside static parameters, or an object with a lone tuple, were compiled on the base's code and on the worker's: the same 16 are refused on both, and of the rest only this rung's own tests differ in a class file. `ParallelismAnalyzer` keeps nodes by equality too, and rightly: it decides by names alone.

## 4. The questions of the role

- **Did the test come first?** Yes. The worker's transcript shows the `Expected failure:` line and the failing run on the base's classes for the five promoted tests, `EqualTextClosuresCompiled` and `FieldInitializerLocalCompiled`, before the first build of each edit, and `OK (126 tests)`, `OK (100 tests)` after the last edit.
- **Do the tests say what the specification says?** Yes. Walk and the checker accept each.
- **Smallest, and no slower?** Yes. The void value costs two instructions in a body that does not read it, as the tuple's variable does.
- **A loud failure become a quiet value?** One, section 1. Mended.
- **Is the record true?** Two line numbers were off by a few lines. The decision not to collect an `opr` parameter in a captured type stands: the template writes each parameter's kind as a type (`CodeGen.java:5073`), and NEW-V-2 has its expected failure.
- **The checker's count:** the rung does not edit the checker.

## 5. Runs after my last edit of code

`junit.sh` over the rung's tests and those of the dispatch, `OK (93 tests)`; under the one library, `OK (20 tests)`; `tools/suite-compiled/run.sh` over the four programs of the gate's list that declare a lone parameter `()` or are named for the dispatch: `LISTED 4 PASS 4 FAIL 0`.

## 6. For the gather

- `Holder(if b then (1, 2) else (3, 4) end)` for `object Holder(pr: (ZZ32, ZZ32))` still stops the compile here, 'Error trying to close method scope', and so on the base: the `if` of two pairs is rung U's and T's. On the merged tree it must give the pair, 1 and 2, then 3 and 4, as walk does.
- On the same tree, `VoidParameterDispatchCompiled` shows that the edits of rungs N and O in `OverloadSet.java` left the arm.
