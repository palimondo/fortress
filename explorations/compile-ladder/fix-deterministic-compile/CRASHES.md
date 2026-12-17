<!-- The two crashes of the compiled path that the determinism fix's skeptic found, R-1485 and R-1486: what the language says each program should do, R-1485 fixed in the compiled checker on a branch, and R-1486 left as a decision, with its options. -->

# Two crashes of the compiled path: R-1485 and R-1486

## Summary

- **Branch** `fix-varargs-diamond-crashes`, in the worktree `/home/user/fortress-crashes`, seeded from `/home/user/fortress-base42` and cut at `c2b948e8e2` (`main` when the work began). Not landed. Commits: `c39d3ee3f5` (the fix and its first two tests), `797e4a7763` (the Return Type Rule guard and two more tests), `c32dfb994d` (the probes), and `fb0b85e9a4` (R-1485 closed in the ledger); pushed as `origin/fix-varargs-diamond-crashes`.
- **R-1485** (`f(x: ZZ32...)` beside `f(a: ZZ32, b: ZZ32)`): the program is a static error. Walk refuses it; the compiled checker accepted it and the code generator then crashed. Fixed in the checker: it now reads a varargs declaration at the arity of each other declaration it meets, and refuses the pair: 'There are multiple declarations of f with the same parameter type: (ZZ32, ZZ32)'. Four compiled tests, each red on the old code and green on the fix.
- **R-1486** (one `opr`-parameterised method inherited through two traits): the program is a static error too, but not because of the diamond: `Baz`'s `opr` method breaks the Meet Rule against the library's operators, as walk says with an empty cache, also with no second trait. The compiled checker accepts it, since it holds an `opr`-parameter method to no overloading rule, and judges a program's operators against the library's by the No Duplicates Rule only (R-918); the code generator then crashes. Making both paths refuse it is R-918's compiled half, which the record holds back until the switch-over. Not built: the options are in "R-1486", for the curator.

## R-1485: a varargs function beside a plain one of the same expanded types

### What the language says

The specification reads a varargs declaration as one declaration for each number of arguments: "we expand these declarations so that there exists a declaration for each number of arguments that can be passed to it" (`Specification/basic/overloading.tex:253-255`, section "Applicability for Functionals with Varargs and Keyword Parameters"), and judges overloading on that expansion: "Valid overloadings for declarations that contain keyword or varargs parameters are determined by analyzing the expansion of these declarations as described in \secref{applicability-with-special-params}" (`Specification/advanced/overloading.tex:112-116`). The expansion of `f(x: ZZ32...)` at two arguments has the parameter types `(ZZ32, ZZ32)` of `f(a: ZZ32, b: ZZ32)`. None of the three rules accepts a pair with equal parameter types: the Subtype Rule asks for unequal ones, the Incompatibility Rule for excluding ones, and the Meet Rule for a third declaration more specific than both (`Specification/advanced/overloading.tex`, sections "Subtype Rule", "Incompatibility Rule", "Meet Rule"). So the program is a static error, and no record entry says otherwise: P-45 and P-181 keep the three rules, and F-86 states that the checker "applies a varargs declaration by the specification's expansion rule".

Walk refuses it at load (probe `probes/VarSig.fss`, from the probe folder, `bin/fortress VarSig.fss`):

    Overloading of f(a:FortressLibrary.ZZ32,b:FortressLibrary.ZZ32):FortressLibrary.ZZ32 (ZZ32,ZZ32)->ZZ32 .../VarSig.fss:5:1-30 and f(x:FortressLibrary.ZZ32...):FortressLibrary.ZZ32 ZZ32...->ZZ32 .../VarSig.fss:4:1-23 fails because of ambiguity in overlapping rest (...) parameters

The compiled path was the wrong one. At `c2b948e8e2`, `bin/fortress compile VarSig.fss`, on the compiler's prelude and with `FORTRESS_LIBRARY=one` alike:

    # VarSig..f(x$0:ZZ32, x$1:ZZ32):ZZ32
    # VarSig..f(a:ZZ32, b:ZZ32):ZZ32
    Likely bug in static analysis, apparently malformed overload set not rejected for
    File VarSig.fss has 1 error.

The cause, read in the code: the overloading check's signature of a declaration types a varargs parameter as its element type (`STypesUtil.paramToType`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2336-2347`, through `OverloadingChecker.paramsToType`), so it reads `f(x: ZZ32...)` as `f(ZZ32)`, its expansion at one varargs argument only. Beside `(ZZ32, ZZ32)` that is a tuple of another length, so the pair excludes and passes. The code generator expands the declaration at every number of arguments up to the most that another declaration of the name takes (`CodeGen.partitionByArgCount`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:10695`), meets two arms of one type at two arguments, and stops in `OverloadSet.split`.

### The fix

`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala`, in `checkOverloading`, after its loop over pairs (`:787-810` on the branch): for each varargs declaration `v`, whose signature has `d` elements (a dotted method's receiver counted), and each declaration `p` without varargs whose signature has `n` elements, `n >= d - 1` and `n != d` (at `n = d` the loop above already compares them), the pair is read with `v` at `n` arguments (`expandedAt`, `:849`): its plain parameter types, then its varargs type `n - d + 1` times. The pair is then judged as the loop above judges one: equivalent parameter types give the duplicate message, an invalid pair the 'Invalid overloading' message, and otherwise the Return Type Rule is checked both ways, except where the signatures' own pair is ordered, as where the varargs type is `Any`, which holds a tuple: there the loop above has checked the return types, and the program keeps its one error (`:803-807`). The two messages moved, unchanged, into `duplicateError` (`:813`) and `invalidOverloadingError` (`:825`). A self-typed functional method's exclusion arrow is read at `n` too.

What it does not change, on purpose (see "Decisions"): two varargs declarations of one name are still compared at one varargs argument each, and an expansion is not offered as the third declaration of the Meet Rule. Both are recorded as draft rows below.

After the fix (`797e4a7763`), from a copy of the probes, `bin/fortress compile VarSig.fss`:

    .../VarSig.fss:4:1-23:
    .../VarSig.fss:5:1-30:
        There are multiple declarations of f with the same parameter type: (ZZ32, ZZ32)
    File VarSig.fss has 1 error.

### The tests

Four compiled tests in `ProjectFortress/compiler_tests/`, each a `compile` with `compile_err_contains`. They carry the `XXX` prefix because in the compiled folders the prefix is how a `.test` file asks that its compile fail, as the folder's 205 other refusal tests do; a plain name with an expected error is red ('Must satisfy FAIL or fail should not appear in output', seen in the first run below).

- `XXXVarargsExpansionDuplicate`: the row's pair, 'There are multiple declarations of f with the same parameter type: (ZZ32, ZZ32)'.
- `XXXVarargsExpansionDuplicateEmpty`: `f(x: ZZ32...)` beside `f()`, the expansion at no arguments: '... the same parameter type: ()'.
- `XXXVarargsExpansionReturnType`: `f(a: ZZ32, x: Any...): ZZ32` beside the more specific `f(a: ZZ32, b: String, c: String): String`, refused by the Return Type Rule at three arguments.
- `XXXVarargsExpansionMeet`: `f(a: ZZ32, x: Any...)` beside `f(a: Any, b: ZZ32, c: ZZ32)`, which overlap at three arguments with neither more specific: 'Invalid overloading of f'.

Before the fix the code generator stopped on the first two, and the checker accepted the last two, whose compile then stopped at the prelude's varargs wall. Walk refuses all four at load (the fourth with an `IndexOutOfBoundsException`, draft row d).

The failing runs. The first two, with plain names, through the tree's own `junit.sh` before the first build of the fix:

    Expected failure: both tests red on the base code, the compile stopping in the code generator ('Likely bug in static analysis, apparently malformed overload set not rejected') instead of the expected 'There are multiple declarations of f' error
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests VarargsExpansionDuplicate.test VarargsExpansionDuplicateEmpty.test
    Likely bug in static analysis, apparently malformed overload set not rejected for
    1) ProjectFortress/compiler_tests/VarargsExpansionDuplicate(...)junit.framework.AssertionFailedError: Must satisfy compile_err_contains; expected
    Tests run: 2,  Failures: 2,  Errors: 0

The same two after the rename, and the other two, on the old code (`old-fortress.sh /home/user/fortress-base42 <tree>/tmp/old-caches junit <the .test files>`):

    Expected failure: on the old code both XXX tests red, 'Saw wrong failure': the compile stops in the code generator ('Likely bug in static analysis, apparently malformed overload set not rejected') and compile_err_contains is unmet
    Likely bug in static analysis, apparently malformed overload set not rejected for
     Saw failure, but did not satisfy compile_err_contains; expected
    Tests run: 2,  Failures: 2,  Errors: 0

    Expected failure: on the old code red, 'Saw wrong failure': the checker accepts the pair and the compile stops at the prelude's varargs wall
        Can't compile VarArgs yet: the library in use, CompilerLibrary, declares no ImmutableArray, the type of a varargs parameter
    Tests run: 1,  Failures: 1,  Errors: 0

(and the same for `XXXVarargsExpansionMeet`, run with the first version of the Return Type test: 'Tests run: 2, Failures: 2'). The base build `/home/user/fortress-base42` was moved by another agent during this work, from `8b74a844c4` to `eb1d89df0c` (R-1488's landing), rebuilt in place; those commits change no file under `scala_src/`, `Library/` or `LibraryBuiltin/` (`git diff --stat c2b948e8e2 eb1d89df0c -- ProjectFortress/src/com/sun/fortress/scala_src Library ProjectFortress/LibraryBuiltin` prints nothing), so its checker is the base's.

The passing run, on the last code (`797e4a7763`):

    Expected: all four XXX tests green on the fix, 'Saw expected failure' with the refusal
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fix2 ProjectFortress/compiler_tests XXXVarargsExpansionDuplicate.test XXXVarargsExpansionDuplicateEmpty.test XXXVarargsExpansionReturnType.test XXXVarargsExpansionMeet.test
        There are multiple declarations of f with the same parameter type: (ZZ32, ZZ32)
     Saw expected failure
    OK (4 tests)

`XXXVarargsExpansionReturnType` changed after that run (its parameter types from `ZZ32` to `String`, so that walk's R-697 does not hide its refusal); it was run again on the old code (red, above) and on the fix: 'Saw expected failure', 'OK (1 test)'.

### The checker's results and time

The count stage, `explorations/coordinator/tools/checker-count/run.sh`, once on the base build (`base`, before it was moved) and on each code state of the fix (`change` at `c39d3ee3f5`, `pass` at `797e4a7763`). The three tables are equal (`diff` prints nothing): `#total 0`, `#locations 0`, `#crash none`. The three `run.txt` files are equal after each tree's path is replaced by `TREE` (`cmp` prints nothing).

| run | real | user |
|---|---|---|
| base | 2m42.6s | 2m49.7s |
| change | 2m42.5s | 2m50.7s |
| pass | 5m02.7s | 2m52.8s |

Machine: 4 CPUs, Intel Xeon Processor @ 2.10GHz, cpu family 6, model 207, 2100 MHz, booted 2026-12-16 23:04:01, JDK 25, `FORTRESS_THREADS=1`; load 5.7 at the first start and 12 to 13 during `pass`, other agents running throughout. A smoke test only: the user times are within the noise, and `pass`'s wall time is the load.

`ant testQuick`, once, after the last edit of code (`797e4a7763`), in the worktree: `BUILD SUCCESSFUL`, `Total time: 27 minutes 48 seconds`; the three tracks' JUnit lines:

    compiler:       Tests run: 2118, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,656.982 sec
    othercompiler:  Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 574.408 sec
    library:        Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 414.186 sec

The code generator, the runtime and walk are unchanged, so no other suite is due (`tests-running.md`, "When to run a whole suite"); the gate runs the rest when the branch lands.

## R-1486: one `opr`-parameterised method inherited through two traits

### What the language says

`OrphanDiamondB.fss`: `trait Baz[\ opr OP \]` with `opr OP(self, y: ZZ32): ZZ32 = 1`, `trait L extends Baz[\BOXTIMES\]`, `trait R extends Baz[\BOXTIMES\]`, `object Bar extends { L, R }`, and a call `Bar BOXTIMES 3`.

The diamond itself is valid: `Bar` inherits one declaration, `Baz[\BOXTIMES\]`'s, by two paths, at one instance, so no exclusion rule or duplicate is at stake (`Specification/basic/trait-parameters.tex`, section "Operator Parameters": "the subtrait inherits methods whose names are the actual operator names").

`Baz`'s method is not. "An operator method declaration whose name is one of the operator parameters of its enclosing trait or object may be overloaded with other operator declarations in the same component; the operator parameter may be instantiated with any operator in the same component. Therefore, such an operator method declaration must satisfy the overloading rules (described in \chapref{multiple-dispatch}) with every operator declaration in the same component" (`Specification/basic/trait-parameters.tex:278-284`). The record holds that the Meet Rule reaches the library's operators (the revival's rule stated with P-160; R-918 calls the checker's leniency there a defect). `Baz` excludes nothing, so a type can extend `Baz` and an array, and `OP(self: Baz[\OP\], y: ZZ32)` overlaps the library's array-and-number `+` and juxtaposition with no declaration at the meet. So the program is a static error, whatever the inheritance. Walk says so, with an empty cache, also for one object and no second trait (probe `OrphanSingle.fss`, `object Bar extends Baz[\BOXTIMES\]`; `FORTRESS_CACHES=<empty folder> bin/fortress OrphanSingle.fss`, under the name `OdV1` with the same text):

    Overloading of Baz[\opr OP\](uninstantiated)[\opr OP\].OP(self:Baz[\OP\],y:FortressLibrary.ZZ32):FortressLibrary.ZZ32/.../OdV1.fss:5:3-37 and +[\T extends FortressLibrary.Number AdditiveGroup[\T\],I extends FortressLibrary.Index\](x:Array[\T,I\],y:T):Array[\T,I\]/.../Library/FortressLibrary.fss:5316:1-139 fails the Meet Rule: neither is found to be more specific than the other or to exclude it, and no declaration is found that is more specific than both and applies to every call to which both apply

For `OrphanDiamondB.fss` itself, cold, the partner is juxtaposition (`Library/FortressLibrary.fss:2893`), as the row says. With the seeded, filled cache walk skips that check (R-342), loads the program and dies at the call: 'InterpreterBug: ... ** bug! Expect all oprefs to be top level ?'.

### What the compiled path does

The checker accepts it, for two reasons:

- It holds an `opr`-parameter method to no overloading rule, also inside one component. Probe `OprOwnOperator.fss` puts `opr BOXTIMES(a: Any, b: ZZ32): String` beside `Baz` and `object Bar extends Baz[\BOXTIMES\]`: `bin/fortress compile` exits 0 and `bin/fortress run OprOwnOperator` prints `4`; walk refuses it at load: '... fails the Return Type Rule: the second is more specific, and its return type is not found to be a subtype of the return type of every instance of the first that applies to its arguments'. No ledger row held this (`ledger-find:opr parameter*` lists none); draft row c.
- Against the library's operators it applies the No Duplicates Rule only (R-918, whose notes say "Its compiled half waits for the switch-over").

The code generator then crashes, for a reason of its own: for each type without `opr` parameters it adds an "orphan" for each inherited functional method whose name an `opr` argument renames (`CodeGen.java:556-615`), one for each such type, and writes each orphan as a static forwarder in the component class that casts `self` to that type and calls its dotted method (`emitOrphanedFunctionalMethods`, `CodeGen.java:6102-6148`). For `OrphanSingle` the forwarder reads (`javap -c` on the component class):

    public static com.sun.fortress.compiler.runtimeValues.FZZ32 ?(OdV1$Baz???, com.sun.fortress.compiler.runtimeValues.FZZ32);
         1: checkcast     #40                 // class OdV1$Bar
         5: invokevirtual #44                 // Method OdV1$Bar."??0":(...)

Two types that inherit the method give two orphans of one parameter type, which nothing orders. Three shapes, at `797e4a7763` (the same at `c2b948e8e2`), from a copy of the probes:

- `OrphanDiamondB.fss`, the diamond: 'CompilerError: Two arms of a dispatch method that their order cannot tell apart: OrphanDiamondB..R.?(self:Baz[\?\], y:ZZ32):ZZ32 and OrphanDiamondB..L.?(...)' (`OverloadSet.java:415`).
- `OrphanTwoTypes.fss`, `object P extends L` beside `object Q extends Baz[\BOXTIMES\]`: the same message, for `P` and `Q`.
- `OrphanChain.fss`, `object Bar extends L` alone: the compile exits 0 with two forwarders of one name and descriptor, and the run dies: 'java.lang.ClassFormatError: Duplicate method name "??" with signature "(LOrphanChain$Baz???;Lcom.sun.fortress.compiler.runtimeValues.FZZ32;)..." in class file OrphanChain'.

Walk refuses all three with an empty cache, for `Baz`'s method, as above.

### The options (a decision not taken)

**The question.** The language refuses `OrphanDiamondB`. Which half of the compiled path changes now: the checker, so that both paths refuse it, or the code generator, so that it stops crashing?

**The sources.** The specification's `opr`-parameter rule (`basic/trait-parameters.tex:278-284`, the Working Draft's text, unrevised); the revival's rule that the Meet Rule reaches the library's operators (stated with P-160); R-918's note that the checker's half against the library waits for the switch-over (a ledger note, not a POSITIONS entry); the team's own `opr`-parameter tests, `other_compiler_tests/OprPa1.fss` to `OprPa3.fss` (2011), which declare such methods in a trait `Compareish[\T, opr <=, opr >\] comprises T`.

**A. The checker.** Hold an `opr`-parameter method to the overloading rules against every operator declaration of its fixity in scope: the component's own and the library's, by all three rules. Effect: `OrphanDiamondB`, `OrphanSingle`, `OrphanChain`, `OrphanTwoTypes` and `OprOwnOperator` are refused on both paths, and the code generator's orphans are reached only by programs the rules accept. Cost: a new rule in `OverloadingChecker`, and R-918's compiled half, which the record holds back to the switch-over; against the compiler's prelude it judges every program against the prelude's operators, which can refuse compiled tests that pass today (not measured). Not the smallest change.

**B. The code generator.** One orphan for each inherited declaration at each instance, not for each inheriting type, its forwarder calling the method on the instance's interface, the type of its own `self` parameter, instead of casting to one inheriting type. Read in the code; no run shows it. Effect: the three shapes compile and run (`OrphanDiamondB` would print `1`); walk still refuses them with an empty cache, so the paths still disagree on a program the language refuses, and the crash becomes a silent acceptance, which is A's gap. Cost: a few lines in `CodeGen`'s constructor and `emitOrphanedFunctionalMethods`; no slowdown expected (one comparison per orphan).

**C. Both,** B now and A with R-918 at the switch-over.

**What keeps the current behaviour:** none of them; leaving R-1486 open keeps the crash.

My reading, for the curator to weigh: A gives the language's answer, and is the fix that the brief's rule asks for, but it is R-918's work and larger than this brief; B alone trades a crash for a wrong acceptance. A program that the rules accept and that reaches the orphans would argue for B on its own merits; I found none. The team's `comprises T` form, which might be one, stops walk with a `StackOverflowError` with an empty cache (the probes `OdC1` and `OdC2` of this work, not kept: `trait Baz[\T, opr OP\] comprises T` with `opr OP(self, other: T): Boolean`, extended at `Baz[\Bar, BOXTIMES\]`), so walk gives no verdict on it.

## Defects

Each with how it is recorded (`tests-writing.md`, "How a defect is recorded"):

1. **R-1485**, fixed on the branch (way 1): the four tests above. Closed on the branch by `fb0b85e9a4`.
2. **R-1486**, not fixed: its row, rewritten below to the whole gap (way 3: a row; no test can pass while the code generator crashes).
3. **The checker holds no `opr`-parameter method to the overloading rules** (draft row c): way 2 would be an `XXX` compile test asserting the refusal, but the program compiles today, and an `XXX` compile test whose program compiles is red ('Saw wrong failure'); so way 3, a row only.
4. **Two varargs declarations whose expansions meet** (`probes/VarargsTwoEmpty.fss`, `f(x: ZZ32...)` beside `f(y: String...)`): the checker accepts them and the code generator stops, 'Likely bug in static analysis', at `797e4a7763` too (draft row a); walk loads them and `f(z, z)` prints `1` (draft row b). The rule settles both; no gated test written (decision 2).
5. **Walk's Meet Rule message crashes on a varargs pair** (draft row d): walk refuses `XXXVarargsExpansionMeet`'s program at load, as it should, but with 'java.lang.IndexOutOfBoundsException: Index 2 out of bounds for length 2' from `OverloadedFunction.parameterName` (`interpreter/evaluator/values/OverloadedFunction.java:771`). An `XXX` walk test with `load_exception_contains` is red on such a crash ('Refused at load, but did not satisfy load_exception_contains', run through `harness-one.sh`), so way 3, a row only.
6. **A set whose Meet Rule third is only a varargs expansion** (`probes/VarargsMeetOnly.fss`: `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)`, `f(x: ZZ32...)`): both paths refuse it, 'Invalid overloading of f' and walk's 'fails because', where the expansion at two arguments is the meet (draft row e). Unchanged by the fix (decision 1).
7. Walk's `StackOverflowError` on `trait Baz[\T, opr OP\] comprises T` extended at `Baz[\Bar, BOXTIMES\]`, with an empty cache: seen once, not reduced, no row drafted; the run above shows it.

The draft rows, each checked with `ledger.py check --rows` (only the `?` number fails), for whoever writes the ledger:

- Row a, the compiled half of defect 4, section 5:

  ```
  | ? | the compiled checker accepts two varargs functions of one name whose expansions meet, `f(x: ZZ32...)` beside `f(y: String...)`, both `f()` at no arguments, and the code generator then stops: 'Likely bug in static analysis, apparently malformed overload set not rejected' | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | explorations/compile-ladder/fix-deterministic-compile/probes/VarargsTwoEmpty.fss | the varargs expansion fix | siblings: 1485. The overloading check reads a varargs declaration at one varargs argument (`STypesUtil.paramToType`); R-1485's fix (c39d3ee3f5) reads it at other numbers only beside a declaration without varargs (`OverloadingChecker.checkOverloading`). `CodeGen.partitionByArgCount` expands both at no arguments. Walk loads the pair and runs `f(z, z)`, its own row. Workaround: give one of the two another name. |
  ```

- Row b, walk's half of defect 4, section 4:

  ```
  | ? | under walk, two varargs functions of one name whose expansions meet load and run: `f(x: ZZ32...)` beside `f(y: String...)`, both `f()` at no arguments, and `f(z, z)` prints 1, where the expansion makes the pair duplicates | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | explorations/compile-ladder/fix-deterministic-compile/probes/VarargsTwoEmpty.fss | the varargs expansion fix | siblings: 1485. The compiled checker accepts the pair too, and the code generator stops, its own row. Walk keeps the team's check for a pair with a rest parameter (`interpreter/evaluator/values/OverloadedFunction.java`, its message 'fails because of ambiguity in overlapping rest (...) parameters'), which refuses `f(x: ZZ32...)` beside `f()` but passes two rest parameters of excluding types. Workaround: give one of the two another name. |
  ```

- Row c, defect 3, section 5:

  ```
  | ? | the compiled checker does not hold an `opr`-parameter method to the overloading rules beside its component's operators: `opr OP(self, y: ZZ32): ZZ32` in `trait Baz[\opr OP\]` beside a top-level `opr BOXTIMES(a: Any, b: ZZ32): String` compiles, and `Bar BOXTIMES 3` prints 4 | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/trait-parameters.tex`, "Operator Parameters" | explorations/compile-ladder/fix-deterministic-compile/probes/OprOwnOperator.fss | the varargs expansion fix | siblings: 918, 1486. The specification asks such a method to satisfy the rules with every operator declaration of its component. Walk refuses the probe at load: 'fails the Return Type Rule: the second is more specific'. Against the library's operators walk refuses, with an empty cache, any such method of a trait that excludes nothing (probe OrphanSingle.fss, against the array-and-number `+`); the checker judges against the library by the No Duplicates Rule only (R-918). |
  ```

- Row d, defect 5, section 4:

  ```
  | ? | under walk, a Meet Rule failure between a varargs function's expansion and a function of more parameters stops the load with `IndexOutOfBoundsException`, not the rule's message: `f(a: ZZ32, x: Any...)` beside `f(a: Any, b: ZZ32, c: ZZ32)` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | ProjectFortress/compiler_tests/XXXVarargsExpansionMeet.fss | the varargs expansion fix | `OverloadedFunction.parameterName` (`interpreter/evaluator/values/OverloadedFunction.java:771` at c2b948e8e2), from `formatParameterComparison` (`:758`) in `describeOverloadingFailure`, reads the varargs declaration's parameter at the other's index: 'Index 2 out of bounds for length 2'. Walk refuses the pair, as it should, but with no message. The compiled checker refuses it, 'Invalid overloading of f' (the reproducer). Run: `bin/fortress -debug stacktrace` on the reproducer's program. |
  ```

- Row e, defect 6, section 5:

  ```
  | ? | the compiled checker refuses a valid overload set whose meet only a varargs declaration's expansion declares: `f(a: ZZ32, b: Any)`, `f(a: Any, b: ZZ32)` and `f(x: ZZ32...)`, whose expansion at two arguments is the meet, 'Invalid overloading of f' | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters" | explorations/compile-ladder/fix-deterministic-compile/probes/VarargsMeetOnly.fss | the varargs expansion fix | siblings: 1485. The Meet Rule's third declarations are the signatures, which read a varargs declaration at one varargs argument (`OverloadingChecker.meetRule`); R-1485's fix reads it at other numbers only in the pair that it forms with a declaration without varargs. Walk refuses the set too, its check reading no expansion: 'fails because'. Workaround: declare the meet, `f(a: ZZ32, b: ZZ32)`. |
  ```

- Row R-1486 rewritten (`ledger.py rewrite 1486`), defect 2:

  ```
  | 1486 | the code generator writes an orphan method for each type inheriting one `opr`-instantiated functional method: `trait L extends Baz[\BOXTIMES\]`, `trait R extends Baz[\BOXTIMES\]`, `object Bar extends { L, R }` gives 'Two arms of a dispatch method that their order cannot tell apart' | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/traits.tex`, "Method Declarations" | explorations/compile-ladder/fix-deterministic-compile/probes/OrphanDiamondB.fss | the determinism fix, its skeptic | The orphan search keeps one per inheriting type (`CodeGen.java:580-615` at c2b948e8e2), each forwarder casting `self` to its type (`emitOrphanedFunctionalMethods`). `object Bar extends L` alone compiles and dies at run, 'ClassFormatError: Duplicate method name' (OrphanChain.fss); `object P extends L` beside `object Q extends Baz[\BOXTIMES\]` stops on 'Two arms' (OrphanTwoTypes.fss). Walk refuses each probe at load with an empty cache: `Baz`'s method fails the Meet Rule against a library operator, also with no second type (OrphanSingle.fss, against `+`). |
  ```

## Decisions

1. **The fix reads a varargs declaration at the arity of each declaration without varargs that it meets, and nothing more.** The alternatives: the whole expansion, with two varargs declarations compared at every arity where both reach and each expansion offered as a Meet Rule third. Evidence: the whole expansion turns `VarargsTwoEmpty` from a crash into a refusal where walk runs it, and `VarargsMeetOnly` from a refusal on both paths into an acceptance where walk refuses it, two new disagreements of the paths beside R-1485's one closed; the narrow reading adds only refusals that walk also makes (the four tests' programs). The curator's criterion of the smallest change decided it; no POSITIONS entry covers the choice.
2. **No gated tests for the siblings (defects 3 to 7), only draft rows.** The brief scopes the work to the two rows; the tests for 4 would assert a refusal on the compiled path (way 2) that the code cannot give without the wider fix of decision 1.
3. **The Return Type Rule guard** (`797e4a7763`): without it, a program refused before by the loop over pairs got the same refusal twice (`f(x: Any...): ZZ32` beside `f(a: ZZ32, b: ZZ32): String` printed 'File ... has 2 errors.'); with it, the one error that the base prints.
4. **No second, profile-led pass on the checker's speed** (`compiler.md`, "The checker's time", step 3): the added loop runs only in a set with a varargs declaration, and costs one test of the last parameter per signature otherwise; the count stage's user times are within a few seconds of the base's. Skipped for the weekly quota; no profile was taken.
5. **R-1486 not built**, as above.
6. **The ledger:** R-1485's close is on the branch, after the fix; the new rows are drafts here, not added, since this file alone goes to `main`.
7. **R-1485's base build:** `fortress-base42` was moved under this work (above); its checker equals the base's, so the old-code runs stand.

## Sentences of the specification made false

None. The Appendix I entry on varargs (`Specification/appendices/changes.tex:4158-4185`) says the checker applies a varargs declaration by the expansion rule and says nothing of its overloading check.

## For FACTS

- The compiled checker's overloading check reads a varargs declaration at one varargs argument, and, beside each declaration of its name without varargs that takes as many arguments as its plain parameters or more, also at that number of arguments, by the three rules (branch `fix-varargs-diamond-crashes`, `797e4a7763`, `OverloadingChecker.checkOverloading`). Limits: two varargs declarations are compared at one varargs argument each (draft row a), and no expansion serves as the Meet Rule's third declaration (draft row e). A later worker would otherwise trust F-86's "applies a varargs declaration by the specification's expansion rule" for overloading as well as for applicability. Evidence: the four `compiler_tests/XXXVarargsExpansion*` tests. F-86 could carry it.
- The compiled checker holds an `opr`-parameter method to no overloading rule, not even against its own component's operators; walk holds it to them, and to the library's with an empty cache (draft row c; `probes/OprOwnOperator.fss`, `probes/OrphanSingle.fss`; commands and output in "R-1486"). Read in no code; shown by the runs.
- The code generator writes one orphan forwarder per type that inherits an `opr`-renamed functional method, each casting `self` to that type (`CodeGen.java:556-615`, `:6102-6148`, at `c2b948e8e2`), so two such types crash it and one chain makes a class that fails to load (R-1486 as rewritten; three probes).

## Commands

- Walk's load check against the library, for one program: `FORTRESS_CACHES=<an empty folder> bin/fortress P.fss`. With the seeded caches walk skips it (R-342); this is `harness-one.sh`'s `COLD_CACHE=1` for a program run directly.

## Rules for the skills

- An `XXX` walk test with `load_exception_contains` is red where walk crashes at load with another exception ('Refused at load, but did not satisfy load_exception_contains'), so `tests-writing.md`'s "If walk crashes on the program, still write the `XXX` test" holds only for a test without a `.test` file. Evidence: defect 5's run.
- A worktree that a skill calls the base build can be moved to a new commit and rebuilt by another agent while a task uses it (`fortress-base42`, 23:38, during this work). Before an old-code run, check `git -C <base-build> rev-parse HEAD`, and if it moved, check that the moved files do not touch the code under test.

## Questions for the curator

- R-1486: A, B or C (above).
