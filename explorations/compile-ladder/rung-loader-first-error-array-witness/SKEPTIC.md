<!-- Climb batch 44, run 2, rung K: the skeptic's review. The five steps are right; two repairs, both of tests: the class loader's retry after a full stack gets a unit test, and the test of the caches' trees makes them in an empty store. No contested point, no point to report reached. -->

# Rung K: the skeptic's review

Judged at `3e455d3717`, base `04d3f8648b`. Verdict: **approved**, with two repairs, each of a test.

## 1. A failed class's first error

**Programs,** each compiled against the prelude and run on the base's code and on the rung's. Each asks for one class twice, in a `try` block and in its `finally` clause:

| the class that fails | base, the run's error | rung |
|---|---|---|
| the closure of a function expression whose result type is an intersection (R-559), made in two functions | `NoClassDefFoundError: \=AbstractArrow…Intersection…`, no cause | the first error, 'Unable to read serialized data for Intersection…', with its cause |
| `Small[\5\]` under `b < 5`, asked for by 40 iterations of a parallel `for`, some of which make it and some of which test it, then once more | `NoClassDefFoundError: SkTwPar$Small?5?` | 'does not meet the where clause of its type: 5 < 5.', once at one thread and 4 of 4 at four |
| a function whose `where` clause introduces a variable (R-867) | `NoClassDefFoundError … (wrong name: …)` | the same: the error is the first's own |
| a generic method whose result type is `Small[\k + 1\]` | the JVM's 'Could not initialize class', with its cause | the same |

**What the loader keeps in a good run.** A copy of the loader that prints its table at the program's end: a program that makes arrays in 25 ways, `HISTORY 1411 FAILURES 0`, and one that makes 60 lengths, `HISTORY 2917 FAILURES 0`; no request got a null answer. So the table costs a good program nothing, and nothing is refused twice that a second try would have made.

**The same object from two threads.** Nothing in the compiler or the run time calls `addSuppressed`, which refuses an exception added to itself, and one lock serves the loader for every name (F-25), so the first error is one.

**Finding 1, repaired** in `d30215c724`. The report left the retry after a full stack without a test, 'since where the stack ends is the machine's'. A class loader's parent that throws the error at the first request needs no real stack: `ClassLoadFailureJUTest`'s third case. Over the base's loader:

    3) testAClassAfterAFullStack … the class that the second request made
    Tests run: 3,  Failures: 3,  Errors: 0

On the rung: `OK (3 tests)`, and `ant testOnly -DtestPattern=ClassLoadFailureJUTest`, 'Tests run: 3, Failures: 0', BUILD SUCCESSFUL.

**Left as they are:** `RTHelpers.getRTTIclass` and `loadClosureClass`, which print the first error and throw one of their own (the report's reading is right, `runtimeSystem/RTHelpers.java:49-54`, `:161-177`).

## 2. Raised exceptions

Read: the field has no reader in either set, and both files say the same. The report's two pairs of heap sizes show the goal. No program can see it.

## 3. The array factories' witness

The branch holds the finished patch and two comments. **A program that neither the patch's probe nor the worker had:** 25 cases of `array1`, `array2` and `array`, old code and new, under walk and compiled: a type alias of `RR64`; the type taken from a declared type, at `RR64`, at `QQ`, and at `ZZ32` through the bound `T extends AdditiveGroup[\T\]`; inferred from a `QQ`, a `Number`, an `AnyIntegral`, a vector, a pair of a `ZZ32` and an `RR64`, an object; two arguments of two number types; the static parameter of an object; `array` of one, two and three indices at `NN8` and `ZZ16`; an array of vectors; `ZZ32 -> Any` and `Any -> ZZ32`, each of which one half of the witness alone would take for a number type's. Walk's output is the same on both codes, and so is the compiled run's. (Walk and the compiled path differ at a value declared `Number`, on both codes: walk infers the type from the value.)

At one thread and at four, 40 lengths of `RR64`, 10 of `Any` and 10 of a pair made in a parallel reduction: all of the right kind, 3 runs of 3 at each.

No array changed its kind, so the rung's point to report is not reached. No other factory of the library tests a type that holds a length: `grep -n "() -> .*Array\|() -> .*Vector\|() -> .*Matrix"` over `Library/` and `LibraryBuiltin/` prints nothing.

## 4. The debug text

Read: `getStackTrace` asks what `Debug.debug` asks (`useful/Debug.java:127`, `:149`), so no line of the debug output changes.

One text more is built at each instruction, the disassembly that `CodeGenMethodVisitor`'s `TraceMethodVisitor` writes. It has a reader: the message 'Error trying to close method scope.' prints it (`compiler/codegen/CodeGen.java:4340`). A copy without it compiled `CompilerBuiltin` to the same class files (`jarcmp.py` on the two caches folders, 'classes 827, jars differing 0') in 20.0 and 18.1 s, against 21.3 and 24.2 s in turns with it, under load 10 to 12. I left it: the section does not name it, and the message would lose its text.

## 5. A grammar's cached parentheses

**`RoundTrip`, made to compare a map by its values, over more than the worker's list:**

- after walk's phases, 83 units: the grammars' tests, their apis, the programs that use them, the APL program's grammar and its quick check, and the components `FortressLibrary`, `List`, `Map`, `Set` and `Stream`. 'nodes 449463, kinds of field that differ 0'. The five units refused are the `SXX` tests, which say so;
- after the compile's phases under the one library, 52 units, 'nodes 161217, kinds of field that differ 0'; 17 are refused by the compile.

Every gap's, ellipsis's and transformation's class extends `AbstractNode` (241 of each), so `_info` is there to print. `GrammarParenGapUse` and a copy of another name: under walk the first twice and then the copy, PASS each; both compile.

**Finding 2, repaired** in `ccf9903daa`. `TreeReadBackJUTest` took its trees from the caches folder of the run. Where that folder is filled, the tree that it writes was read back already, so what the printer loses is gone from both sides. Over a printer made to leave out `LValue._mutable`, two runs in one caches folder:

    a tree loses in the caches {LValue._mutable=1}, as {LValue._mutable=in String, true is read back as false}
    Tests run: 1,  Failures: 1,  Errors: 0
    …
    OK (1 test)

It now makes its trees in an empty store of its own: red both times over that printer, red over the base's ('a tree loses in the caches {ExprInfo._parenthesized=2}'), and OK on the rung; `ant testOnly -DtestPattern=TreeReadBackJUTest`: 'Tests run: 1, Failures: 0', 21.9 s, BUILD SUCCESSFUL. Its comment said 'the phases of a compile'; they are walk's.

## The other questions

- **The test first.** Seen in the worker's steps: `SizeLoaderConditionTwiceCompiled` under `Expected failure:` at 05:43:36 on tree `04d3f8648b`, 'Tests run: 3,  Failures: 1', before the first build, and passing at 05:59:42.
- **What the tests say.** `SizeLoaderConditionTwiceCompiled` and `ArrayFactoryOtherTypes` agree with the specification's rules of size conditions and of arrow types (`basic/types-vals-vars.tex`, on arrow types). `XXXGenericNullaryBesideOneAtVoid`: declarations with static parameters 'are compared on the parameter types they declare, each taken over all its instances' (`basic/overloading.tex`, "Overloading Resolution"), so `mk[\T\]()` is the more specific, and walk's refusal is a defect. The compiled path answers it under both libraries, run again.
- **A loud failure made quiet:** none. **A slowdown:** none, one lookup in a map at a request.
- **The record.** Both ledger lines pass `ledger.py` on a copy of the ledger (`rewrite 417`, `add`). I added to `record.md` the trees above (F-590), the new test (the entry beside F-25), and the two lines of the skill's `sources.md` that cite R-1468. The quoted message of `TreeReadBackJUTest` in the report was that of an earlier form of the test; it is now the test's.
- **The checker** is not changed, so I ran no count.

## Contested, points to report, for the curator

None.
