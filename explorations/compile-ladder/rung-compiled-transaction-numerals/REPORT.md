# Rung D of climb batch 39c: the code generator's transaction check, a numeral's one value, a size read as a value and a bridge's tie, with the ranges' own declarations

- problem: the ledger rows R-641 (`explorations/fortress-gap-ledger.md:1508`, measured by `explorations/perf-probes/transactions/run.sh`), R-957 (`:838`), R-962 (`:263`), R-1329 (`:1355`), R-1130 (`:1318`), R-1280 (`:970`) and R-996 (`:1273`, the draw that took `tests/Array2SliceAtNonzeroBase.fss` off the compiled list, `explorations/reviews/batch-39b-review.md`, section 6)
- spec: `Specification/basic/expressions/atomic.tex:63-67` (a block undoes what existed before it); `Specification/basic/expressions/literals.tex`, "Literals" with P-176; `Specification/basic/trait-parameters.tex`, "Nat and Int Parameters" with P-40 and P-161; `Specification/basic/traits.tex:640-645`; `Specification/advanced/overloading.tex:418-429` ("The Meet Rule for Dotted Methods")
- precedent: way 2 of `explorations/reviews/transaction-checks-ways-2026-11-17.md:161-175`; the component class's field of a numeral's place (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9045`, `numeralSite`); `FZZ`'s checked conversions (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FZZ.java:51`); `BoundedScalarRange`'s `every` and `atMost` (`Library/RangeInternals.fss:594-595`) and `RangeInternals.fsi:251-252`; the checker's place order of a tie (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala:353-359`)
- deviation: the check kept at an access, outside the blocks, of a local that an atomic block of its scope names, where way 2 has the plain access (`ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:505-512`); the depth of atomic blocks kept on the method visitor (`CodeGenMethodVisitor.java:51`), not on `CodeGen`; a generic place's field filled at its first evaluation by a synchronized method, not in a static initializer (`CodeGen.java:9132`); `FullRange2D` and `FullRange3D` answer `every` at their own type (`Library/RangeInternals.fss:1158`, `:1233`), as `FullScalarRange` does, and the api declares every new member (`Library/RangeInternals.fsi:271-284`); the place order's last key the providing type's name, and the order given to three passes beside `narrowingBridges` (`CodeGen.java:1288-1330`)
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `VarCodeGen.java`, `CodeGenMethodVisitor.java`, `CodeGenClassWriter.java`, `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/FZZ32.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java`, `Library/RangeInternals.fss`, `Library/RangeInternals.fsi` (each at `a874948ac`)

One launch worked this rung. The worktree was seeded from `/home/user/fortress-base39c` (`2f1b01c2d1`, whose code is the base `229ff3c188`'s: `git diff --name-only 2f1b01c2d1 229ff3c188 -- ProjectFortress Library build.xml` prints nothing). The machine: 4 CPUs, Intel Xeon @ 2.30 GHz, OpenJDK 25.0.5.1, other agents of the batch running beside it.

## 1. What changed and why, row by row

### R-641: no transaction check at a mutable local that nothing captures (`680dbcd2ae`)

Compiled code asked `BaseTask.inATransaction()` before every read and write of a mutable local (`VarCodeGen.LocalMutableVar`). Review-queue item 635's answer: drop the check at a local that no closure, local function or task captures, by way 2. The change:

- `CodeGenMethodVisitor.atomicDepth` (`:51`) counts the atomic blocks of the method that enclose the code being written; `CodeGen.forAtomicBlock` (`:2676`) raises it around the block's body. It sits on the method visitor because `CodeGen` copies itself for each nested scope that goes on writing the same method (a local's body, a label, a `typecase` clause: `CodeGen.java:750`, `:2514`, `:3144`, `:5466` at the base), and the access must read the depth of the method, not of the copy that declared the local.
- `CodeGen.mutableLocalUses` (`:5435`) reads the local's scope, the `LocalVarDecl`'s body, once at its declaration: a name of the local in a function expression's or a local function's body, in a `do` of several fronts, or in a node that `ParallelismAnalyzer` marks worth parallelizing (the tasks that `genParallelExprs` makes), is a capture; a name in an atomic block or expression of the scope is a use in a block. `FreeVariables`' answer is a superset (every identifier), so the reading errs toward the check.
- `LocalMutableVar.access` (`VarCodeGen.java:505-512`): a captured local keeps today's code (the check); an access inside a block that does not enclose the declaration goes to the transaction with no check; an access of a local that no block of its scope names goes to the cell with no check; and an access outside such blocks of a local that a block names keeps the check.

The last clause departs from way 2, whose text gives such an access the plain cell access. A nested block's commit hands its writes to the enclosing transaction, not to the cell (`runtimeSystem/Transaction.java:300-365`), so where the method runs inside an outer `atomic` block a plain read after its own block misses its own write. Built with that clause removed (`VarCodeGen.java` compiled into a scratch folder ahead of the build, the guard program compiled into a private caches copy), the guard program never ends, and alone:

    component LitBump ... bump(): ZZ32 = do var t: ZZ32 := 0; atomic do t := t + 1 end; t := t + 10; atomic do t := t + 100 end; t end
    run(): () = do println("outside " bump()); var b: ZZ32 := 0; atomic do b := bump() end; println("inside " b) end

printed `outside  111` and then spun: `jstack` of the run showed the worker at `Transaction.TXReadLocation(Transaction.java:236)` under `LitBump.bump(...LitBump.fss:7)` from `LitBump.run(...:13)`, 11.3 s of CPU at 12 s. With the clause, the guard passes at one thread and at four. The cost is the check at those accesses only; TxArray's loops name no local in a block.

The bytecode, `javap -c` of the probe's `TxArray` before (the base, `229ff3c188`) and after (this edit, built; committed unchanged as `680dbcd2ae`), from `explorations/perf-probes/transactions/run.sh 7 0`:

    before:  TxArray/TxArray$Vec.class  9 checks  in public com.sun.fortress.compiler.runtimeValues.FZZ32 sumN?();
             TxArray/TxArray.class  8 checks  in public static ... round(TxArray$Vec, ...FZZ32);
             12: invokestatic  #32   // Method com/sun/fortress/runtimeSystem/BaseTask.inATransaction:()Z
             15: ifeq          30
    after:   (no line for TxArray: no check in either class)
             12: aload_1
             13: swap
             14: invokevirtual #30   // Method com/sun/fortress/compiler/runtimeValues/MutableFValue.setValue:(Lfortress/AnyType$Any;)V

The probe's loops, ns an element (TxArray) or an iteration, median of 7 runs a variant, `base` the tree and `shadow` the tree with `inATransaction()` returning `false`, round 3:

    before (18:24 UTC, load 0.15):  plain TxArray round 3: base 20.75 (18.14-22.06)  shadow 7.01 (6.35-7.40)  share 66.2%
                                    plain TxScalar round 3: base 23.81 (21.92-28.94)  shadow 19.92 (19.81-21.91)  share 16.3%
    after  (18:40 UTC, load 4.44):  plain TxArray round 3: base 8.03 (7.55-8.94)  shadow 7.61 (6.08-9.15)  share 5.2%
                                    plain TxScalar round 3: base 23.62 (21.03-25.30)  shadow 19.93 (18.40-20.92)  share 15.6%

TxArray loses its checks (two while loops over uncaptured locals); TxScalar and TxCell keep theirs (the accumulator of a `for` loop, which the loop's closure captures). The two runs are one session, the second under the load of other agents; the timings are a smoke test.

The ladder's programs whose compiled mutable locals the change reaches, in one `ladder.sh` call on the final tree (`8352631979`):

    explorations/compile-ladder/plan-38/probes/ladder.sh . L03Dot W01ParFor W03Parse W03bParseNoRange
    L03Dot walk=0 compile=0 run=0 same=yes stage=passes
    W01ParFor walk=0 compile=0 run=0 same=yes stage=passes
    W03Parse walk=0 compile=0 run=0 same=yes stage=passes
    W03bParseNoRange walk=0 compile=0 run=0 same=yes stage=passes

(the script's `EXIT=1` is its last test's status, as the ladder notes say). The gate's atomic runs, with the guard added, at one thread and at four, three runs each, on the R-641 edit: 150 of 150 `PASS` (the 24 programs of the gate's atomic runs and `LocalRevertsInAtomicCompiled`, the gate's loop with `FORTRESS_THREADS=1` beside 4).

### R-957: a numeral's one value at a place whose type names a type parameter (`93a553b609`)

`for_RewriteFnApp` left such a place to `emitNumeralCoercionCall` at each evaluation. Now `genericNumeralPlace` (`CodeGen.java:9132`) gives the class that the place's code is in a static field `numeral$place$k` and a `public static synchronized` method `numeral$place$init$k` that fills it once with the coercion's call (or a program type's own minus on it, `negatedGenericNumeral`, `:9114`), and the place reads the field, calling the method where it is empty. The class loader makes that class for each instance, its template's names rewritten, so each instance has its field. `CodeGenClassWriter` keeps the name and access of the class that it writes (`className()`, `isInterface()`, `:73-79`); a place in an interface keeps the call at each evaluation (none met). The field is filled at the first evaluation, not in a static initializer, because the classes that hold such places (an object's, a generic function's closure class, a trait's default methods, a generic method's class) write their initializers elsewhere; the synchronized method makes it one value under four threads.

### R-962: `IntegerOverflow` for a size of 2^31 or more read as a value (`d0bb3f5e81`)

`FZZ32.makeSize` (`compiler/runtimeValues/FZZ32.java:34`), which the class loader stamps for such a size (`runtimeSystem/MethodInstantiater.java:236-246`), throws `Utility.makeFortressException("IntegerOverflow")`, as `FZZ`'s checked conversions do, in place of `new Error("Not in range for ZZ32: ...")`. The checker's refusal where it knows the size is rung C's (run 4); walk's `ZZ64` is R-387's.

### R-1329: closed by its test (`cad601e028`)

The test, run first on the base, passes there: run 2's meeting rule closed the row. No code changed.

### R-1130: closed by its condition

On the base build, through `old-fortress.sh`, eight compiles of `tests/OverloadSingleParamUnbounded.fss`, each into a fresh copy of the base build's caches (`ls .../analyzed_cache | grep -c '^Executable-'` printed 0 before each), each followed by its run:

    compile 1: analyzed Executable entries before: 0
    compile 1 rc=0
    PASS
    ...
    compile 8 rc=0
    PASS

8 of 8 passed. No commit is named as its cure (the curator's list asks none unless a run fails).

### R-996's probe of ties (no commit; the print taken out)

A temporary print in `narrowingBridges`, compiled into a scratch folder ahead of the build, over one compile of the one library's fourteen components (`fortress junit one_library_tests/OneLibraryComponents.test`, `FORTRESS_LIBRARY=one`, a private caches folder), before any edit of the ranges or of the bridge pass. A first print, at each meeting of two candidates neither strictly below the other, printed 398 lines, most of them equal return types (one descriptor, no effect) or ties that a later, narrower candidate resolves. A second print, at the end of each bridged declaration, of each candidate not above the one kept, printed 20 ties. Of them, 4 are at a type that the pass skips (`typevars=true`: no bridge is written): `LiftedCommutativeMonoidReduction`, `MaxReduction` and `MinReduction` at `ActualReduction`'s `empty()`, `SimpleMappedIndexed` at `Generator`'s `reverse()`. The 16 others are the ranges of rank 2 and 3, at `Range`'s `every` and `atMost`:

    type=LeftRange2D | bridged=Range[\I\].atMost(n:I):Range[\I\] @ Range[\(ZZ32, ZZ32)\] | desc=(LFZZ32;LFZZ32;)Lfortress/FortressLibrary$Range⟦Tuple⟦FZZ32,FZZ32⟧⟧; | typevars=false
        KEPT BoundedRange[\I\].atMost(n:I):FullRange[\I\] @ BoundedRange[\(ZZ32, ZZ32)\] Library/FortressLibrary.fsi:2407:5-67 range FullRange[\(ZZ32, ZZ32)\]
        OTHER RangeInternals.Range2D.atMost(n_i:ZZ32, n_j:ZZ32):RangeInternals.Range2D @ RangeInternals.Range2D Library/RangeInternals.fss:221:5-222:67 range RangeInternals.Range2D
    type=LeftRange2D | bridged=Range[\I\].every(s:I):Range[\I\] @ Range[\(ZZ32, ZZ32)\] | desc=(LFZZ32;LFZZ32;)Lfortress/FortressLibrary$Range⟦Tuple⟦FZZ32,FZZ32⟧⟧; | typevars=false
        KEPT (RangeInternals.ActualRange2D[\T,Scalar1,Scalar2\] & {T}).every(s_i:ZZ32, s_j:ZZ32):RangeInternals.Range2D @ ... Library/RangeInternals.fss:266:5-267:65 range RangeInternals.Range2D
        OTHER BoundedRange[\I\].every(s:I):BoundedRange[\I\] @ BoundedRange[\(ZZ32, ZZ32)\] Library/FortressLibrary.fsi:2406:5-43 range BoundedRange[\(ZZ32, ZZ32)\]

and the same pair, `every` and `atMost`, at `RightRange2D`, `CompactFullRange2D`, `StridedFullRange2D`, `LeftRange3D`, `RightRange3D`, `CompactFullRange3D` and `StridedFullRange3D`, each between `BoundedRange`'s abstract declaration (`Library/FortressLibrary.fsi:2406`, `:2407`) and `Range2D`'s or `Range3D`'s (`Library/RangeInternals.fss:221`, `:266`, `:286`, `:338`). In this compile `LeftRange2D`'s `atMost` kept the abstract declaration; in the first print's compile it kept `Range2D`'s. By place, file then line then column, the order of step 8 takes `BoundedRange`'s abstract declaration for each of the sixteen (`.../Library/FortressLibrary.fsi` sorts before `.../Library/RangeInternals.fss`), so each would die on every compile: all sixteen are ranges of the shape that step 7 repairs, and step 7 repairs them all, under R-1280. No other library type prints a tie, so no program of the compiled list reaches another class of R-1280's kind, and no `run.sh` before step 8 was due. (Skeptic's correction: of the four lines at skipped types, the three reductions' candidates are comparable, `Nothing[\T\]` and `Just[\R\]` below `Maybe`, a tie only through type variables; `SimpleMappedIndexed`'s two `reverse` getters, from `MappedGenerator` and `Indexed`, are a library case of R-1280's kind, filed as NEW-D-2 in `record.md`. The pass writes it no bridge, before or after the place order, so the conclusion on `run.sh` stands.)

### R-1280: the bounded ranges of rank 2 and 3 declare their own `every` and `atMost` (`157d9cc215`, `395c8f32fb`)

In the library's way for scalar ranges (`BoundedScalarRange` declares them, `Library/RangeInternals.fss:594-595`; its objects and `FullScalarRange` give the bodies, `:703`, `:711`, `:880`, `:888`, `:1063`, `:1081`): `BoundedRange2D` declares `every(s_i:ZZ32, s_j:ZZ32): BoundedRange2D` and `atMost(n_i:ZZ32, n_j:ZZ32): FullRange2D` (`:654-655`), and `BoundedRange3D` the same at rank 3 (`:669-670`); `LeftRange2D` (`:766-769`), `RightRange2D` (`:944-947`), `LeftRange3D` (`:816-819`) and `RightRange3D` (`:994-997`) give `combine2D(self.range1.every(s_i), self.range2.every(s_j))` and `combine2D(self.range1.atMost(n_i), self.range2.atMost(n_j))`, or `combine3D` of three; the traits `FullRange2D` (`:1158-1161`) and `FullRange3D` (`:1233-1236`) give both at their own type, as `FullScalarRange`'s `every` answers `FullScalarRange`. The api `Library/RangeInternals.fsi` declares each (`:271-284`, `:327-328`, `:347-348`, `:394-395`, `:416-417`, `:456-457`, `:480-481`), as it declares the scalar ranges'. Each new declaration lies below both inherited ones, so each class has one narrowest candidate. `javap -p -c` of the new `RangeInternals$LeftRange2D.class` (the fourteen components compiled with this rung's code):

    public RangeInternals$FullRange2D atMost(FZZ32, FZZ32);                 -> invokevirtual "atMost?" (the body)
    public fortress.FortressLibrary$\=FullRange?Tuple?...FZZ32?? atMost(\=Tuple?...?);   (BoundedRange's descriptor)
        20: invokevirtual #324   // Method atMost:(FZZ32;FZZ32;)LRangeInternals$FullRange2D;
    public fortress.FortressLibrary$\=Range?Tuple?...FZZ32?? atMost(\=Tuple?...?);       (Range's descriptor)
        20: invokevirtual #324   // Method atMost:(FZZ32;FZZ32;)LRangeInternals$FullRange2D;
    public RangeInternals$Range2D atMost(FZZ32, FZZ32);                      (Range2D's descriptor)
         3: invokevirtual #324   // Method atMost:(FZZ32;FZZ32;)LRangeInternals$FullRange2D;

and the same for `every` at `BoundedRange2D`, `Range2D`, `BoundedRange`'s and `Range`'s descriptors (`#318`). Walk's 40 programs of ranges (`tests/*Range*.fss` and those that call `atMost`, `every`, `Range2D`, `Range3D`, `truncL` or `truncR`) pass through `harness-one.sh` on the edited library: `OK (40 tests)`.

The compiled checker accepted `LeftRange2D` as it stood: the count stage's total was 0 on the base (the newest landed gate's `checker-count.txt`) and the distance stage's too. `traits.tex:640-645` asks of an object a body at each inherited abstract declaration's parameter type, and `Range2D`'s `atMost(n_i, n_j)`, whose parameter type is the pair, gives one; `:678-679` concerns a declaration with the modifier `override` over a strictly narrower parameter type, which no declaration here has. The rule that asks a refusal is the Meet Rule for dotted methods (`Specification/advanced/overloading.tex:418-429`): `BoundedRange2D` provided `BoundedRange[\(ZZ32,ZZ32)\]`'s `atMost` and `Range2D`'s at one parameter type, neither receiver below the other, with no declaration at their meet. The checker refuses that shape where both declarations list one parameter (a probe: `trait P` with `m(x: ZZ32): P`, `trait Q` with `m(x: ZZ32): Q = ...`, `object Both extends { P, Q }`, 'Invalid overloading of m in object Both: (P, ZZ32)->P ... and (Q, ZZ32)->Q'), and accepts it where one takes the pair as its type parameter's value and the other its elements (`compiler_tests/BridgeTieByPlaceCompiled` compiles). Filed as NEW-D-1 (`record.md`), with no reproducer: no gated test can be green while the checker accepts it (a compiled `XXX` refusal test with `compile_err_contains` is red while the compile passes). After this rung, `BoundedRange2D` and `BoundedRange3D` provide the meet declaration, so the library no longer breaks the rule.

### R-996: a bridge's candidates in their declarations' places (`d06e4710e5`)

`narrowingBridges` (`CodeGen.java:1590`) takes the candidates of each name in the order `byPlace` gives (`:1288`): file, then line, then column of the declaration, then the providing type's name, as the checker takes a tie's candidates (`CoercionOracle.scala:353-359`; F-408). Of two candidates neither below the other it keeps the first so met. The passes beside it that choose among the same candidates take the same order: `laterSupertraitBridges` (`:1375`, the first lowest declaration), `tupleElementsMethods` (`:1462`, the first method written at a descriptor) and `overrideBridges` (`:1318-1330`, the instance of each declaration and the first override of a declaration). `dumpOverloadedMethodChaining` chooses among the type's own declarations, which cannot tie at one parameter type, and keeps its order. `useful/MultiMap.java` is unchanged.

The test's program is a tie of its own: twelve objects `BothN() extends { Wide[\(ZZ32, ZZ32)\], Pairs }`, where `Wide[\I\]` declares `m(x: I): Wide[\I\]` with a body and `Pairs` declares `m(a: ZZ32, b: ZZ32): Pairs` with a body, both below `Top[\I\]`'s `m(x: I): Top[\I\]`; `viaTop(t: Top[\(ZZ32, ZZ32)\]) = t.m(1, 2).name()`. Each object's class is a separate draw on the base. A probe that prints the twelve, compiled on the base build under each identity-hash mode:

    default: pairs  wide  wide  pairs  pairs  pairs  wide  wide  pairs  wide  wide  wide  PASS
    hash0:   pairs  wide  pairs  pairs  wide  pairs  pairs  pairs  pairs  pairs  wide  pairs  PASS

and on this code (`d06e4710e5`'s build):

    hash0:   wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  PASS
    default: wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  wide  PASS

The program breaks the Meet Rule for dotted methods, as `LeftRange2D` did, and the checker accepts it (NEW-D-1): by the reading of section 2 of this report's R-1280, no program that the rules accept has a tie at a bridge, so the test can only be such a program. When NEW-D-1 is fixed, its program becomes a refusal, and the test a test of that refusal.

Two cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` by `d06e4710e5`'s build, into private copies of the caches without its entries, one under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`: 17 of 241 classes differ; after the constant pool's indices are blanked and each class's methods sorted, 1 differs in the order of its methods only and 16 in a dispatch method's order of tests between arms whose types exclude each other, as

    <          1: instanceof    #   // class fortress/CompilerBuiltin$GreaterThan
    >          1: instanceof    #   // class fortress/CompilerBuiltin$Unordered

in `CompilerBuiltin$GreaterThan.class`, and `FZZ32`, `FZZ64` and `FNN64` in `CompilerBuiltin$ZZ32.class`. No method that a call reaches changes; by fork X3 this is R-996's whole new line (`record.md`), not a wider fix.

The distance stage's patch tools apply to the edited `CodeGen.java`: `python3 explorations/coordinator/tools/distance/shadow-patch.py ProjectFortress/src/com/sun/fortress <scratch>/shadow-src` printed `shadow sources written to ...`, rc 0, and `add-patch.py` printed `probe.all edits written to .../StaticChecker.java`, rc 0. No anchor moved, so neither tool changed.

## 2. The tests: their failing and passing runs

Each failing run went through the harness on the base's code (`/home/user/fortress-base39c` through `explorations/coordinator/tools/old-fortress.sh`, a private caches folder of this worktree's), before the row's edit was built, except R-641's JUnit test (below).

- `compiler_tests/LocalRevertsInAtomicCompiled` (the way's guard; the guard's last case, a call of a function with a local written in its own blocks inside an outer block, is the case that the plain variant spins on). `Expected (guard, no failure): the harness passes LocalRevertsInAtomicCompiled on the base's code, link and run, OK (2 tests)`; `ONE_JVM=1 .../junit.sh guard ProjectFortress/compiler_tests LocalRevertsInAtomicCompiled.test`, before the edit: `. run ... LocalRevertsInAtomicCompiled (596ms) PASS` / `OK (2 tests)`.
- `compiler/codegen/LocalTransactionCheckJUTest`, written after the R-641 edit was first built (the brief's way, a JUnit test that reads the compiled class, came after the guard); its failing run is on the base's code, the three edited files stashed and the tree rebuilt: `Expected failure: on the base's code, LocalTransactionCheckJUTest's testUncapturedLocalsAskNothing fails, 'checks in a while loop over two locals expected:<0> but was:<N>' with N > 0, and its two other tests pass: FAILURES!!! Tests run: 3, Failures: 1`; `ant testOnly -DtestPattern=LocalTransactionCheckJUTest`:

        [junit]   testUncapturedLocalsAskNothing(...LocalTransactionCheckJUTest) FAIL
        [junit] Tests run: 3, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 4.788 sec
        [junit] checks in a while loop over two locals expected:<0> but was:<9>

  Passing on the final code (`8352631979`): `[junit] Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1.82 sec`.
- `compiler_tests/NumeralGenericPlaceCompiled`, promoted from `XXXNumeralGenericPlaceCompiled` (`git mv`, `component` and `tests=` respelled, the `println("REACHED")` line dropped), with four cases added (a negative constant, a generic function, a generic trait's method and a generic method; each gave two objects on the base in a probe). `Expected failure: on the base's code the link passes and the run of NumeralGenericPlaceCompiled fails its third assert, 'two evaluations at one instance's type are one object', with no PASS: FAILURES!!! Tests run: 3, Failures: 1`; `old-fortress.sh ... junit .../NumeralGenericPlaceCompiledLink.test .../NumeralGenericPlaceCompiled.test`: `FAIL:  two evaluations at one instance's type are one object` / `Tests run: 3,  Failures: 1,  Errors: 0`. Passing: `. run ProjectFortress/compiler_tests/NumeralGenericPlaceCompiled (962ms) PASS` (`junit.sh r996 ...`, final code).
- `compiler_tests/SizeAsValueOverflowCompiled`. `Expected failure: on the base's code the link passes and the run of SizeAsValueOverflowCompiled dies with the uncaught java.lang.Error 'Not in range for ZZ32: 2147483648', no PASS: FAILURES!!! Tests run: 2, Failures: 1`: `java.lang.Error: java.lang.Error: Not in range for ZZ32: 2147483648` / `Tests run: 2,  Failures: 1,  Errors: 0`. Passing: `. run ProjectFortress/compiler_tests/SizeAsValueOverflowCompiled (714ms) PASS`.
- `one_library_tests/OneLibraryVarargsNumeralsWide`, the audit's `NpVarargsWide` compiled. `Expected failure: on the base's code the compile of OneLibraryVarargsNumeralsWide passes and its run raises CastError, no PASS`; it passed on the base instead: `. run .../OneLibraryVarargsNumeralsWide (2384ms) PASS` / `OK (16 tests)`, so R-1329 closes with it.
- `one_library_tests/XXXOneLibraryRunRangeAtMost` with `OneLibraryRunRangeAtMostLink`, this rung's first `XXX` test: `Expected failure: on the base's code under the one library, OneLibraryRunRangeAtMostLink links (OK) and XXXOneLibraryRunRangeAtMost's run prints REACHED and dies with AbstractMethodError at BoundedRange's atMost, which the harness reports as the expected failure: OK (2 tests)`: `java.lang.AbstractMethodError: Receiver class RangeInternals$LeftRange2D does not define or inherit an implementation of the resolved method 'abstract ...FullRange... atMost(...)' of interface ...BoundedRange...` / `Saw expected failure (Exit code != 0)`. Red on a deliberate fix (the call replaced by `(0,0)#(2,1)` for one run, then restored): `REACHED` / `PASS` / `Did not see expected failure` / `FAILURES!!!`. Under walk: `REACHED` / `PASS`, exit 0.
- `one_library_tests/OneLibraryRunRangeAtMost` and `OneLibraryRunRangeEvery`, promoted from the two `XXX` pairs. The promoted `atMost` program asserts its pairs through typed variables: written as `r.left.get = (0,0)`, the compiled checker refuses it under the one library, 'NaturalNumeral cannot be written in a program except as a parameter's type.' (on the base too), recorded as `one_library_tests/XXXPairOfNumeralsEqualsPair` (R-1380's note). The refusal depends on the text around it: the committed `XXX` program, with `println("REACHED")` first in `run()`, linked with the same comparison, and so did a copy of it under a plain name (`old-fortress.sh ... junit` of a link test of each, `OK (2 tests)`), where the promoted program without that line and a three-line probe are refused; not traced. `Expected failure: on the base's code under the one library, both links pass and the runs of OneLibraryRunRangeAtMost and OneLibraryRunRangeEvery die with AbstractMethodError at BoundedRange's atMost and every; XXXPairOfNumeralsEqualsPair sees its expected refusal: FAILURES!!! Tests run: 7, Failures: 2`: two `java.lang.AbstractMethodError` and `Tests run: 7,  Failures: 2,  Errors: 0`. Passing on the final code: `. run ... OneLibraryRunRangeAtMost (2350ms) PASS`, `. run ... OneLibraryRunRangeEvery (2200ms) PASS` / `OK (31 tests)` (`FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test ...`).
- `compiler_tests/BridgeTieByPlaceCompiled`. `Expected failure: on the base's code the link passes and the run fails an assert 'pairs =/= wide' at the first object whose bridge the identity-hash order sent to Pairs' m, no PASS: FAILURES!!! Tests run: 2, Failures: 1`: `FAIL:  pairs =/= wide; Both1: the bridge at Top's m takes the first declaration by place` / `Tests run: 2,  Failures: 1,  Errors: 0`. Passing: `. run ProjectFortress/compiler_tests/BridgeTieByPlaceCompiled (578ms) PASS` / `OK (17 tests)` with the bridge tests `GenericNarrowThroughLaterSupertrait`, `TupleBridgeThroughLaterSupertrait`, `InheritedGenericMethodCalledByName` and `OverrideBridgeInheritedTarget`, and the one library's `OneLibraryRunArrayMapThroughArray`, `OneLibraryRunAssertMessage`, `OneLibraryRunVectorSum` and `OneLibraryRunWholeVectorAssign` (`OK (31 tests)` above).

`MethodSizeJUTest` on the final code: `Tests run: 2, Failures: 0`.

The whole tracks, once, on the final code (`8352631979`, whose code is `d06e4710e5`'s), one after another, each after an `ant compileAll` that changed nothing:

    ant testQuick        [junit] Tests run: 86, Failures: 0 ... ; Tests run: 263, Failures: 0 ... ; Tests run: 2043, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 610.452 sec
                         BUILD SUCCESSFUL / Total time: 10 minutes 13 seconds
    ant testOneLibrary   [junit] Tests run: 161, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 300.892 sec
                         BUILD SUCCESSFUL / Total time: 5 minutes 5 seconds
    ant testSystem       [junit] Tests run: 249, 238, 248 and 241, Failures: 0 in each shard
                         BUILD SUCCESSFUL / Total time: 5 minutes 25 seconds
    ant testOnly -DtestPattern=MethodSizeJUTest              Tests run: 2, Failures: 0
    ant testOnly -DtestPattern=LocalTransactionCheckJUTest   Tests run: 3, Failures: 0

## 3. The stages, on the final code (`d06e4710e5`; `8352631979` changes only the compiled list)

The count (`explorations/coordinator/tools/checker-count/run.sh`), against `explorations/compile-ladder/climb-batch-39b/gate/checker-count.txt`: `diff` prints nothing; `#total 0`, `#locations 0`, `#crash none`.

The distance (`explorations/coordinator/tools/distance/run.sh`), against `explorations/compile-ladder/climb-batch-39b/gate/distance.txt`: `explorations/coordinator/tools/distance/compare.sh` printed `DISTANCE SAME   0`; `#total 0`, `#crash none`, `#shadow every shadow edit matched the tracked sources`, `#seconds 125 FortressLibrary 80`. the run's `errors.tsv` holds no site, as `explorations/compile-ladder/gate/distance-sites.tsv` holds none: no site moved, and no site of the library changed with the ranges' declarations. No checker code changed, so the checker's time was not taken.

## 4. The interpreter's suite on the compiled path

A list of the 33 programs of `tests/` that the ranges' declarations and the bridge order can make pass and that the compiled list does not hold (`tests/Array2SliceAtNonzeroBase.fss`, the programs of ranges, `NatBigSizeWalk` and `XXXNumeralBesideTypeParameterWalk`), each under both libraries, through `explorations/coordinator/tools/suite-compiled/run.sh <list> - <work-dir> <out-dir>` on `d06e4710e5`:

    LISTED	66	PASS 2	FAIL 64	LEAVES 0	GONE 0
    tests/Array2SliceAtNonzeroBase.fss	one	listed	PASS
    tests/RangeBoundedEveryForward.fss	one	listed	PASS

Both join `explorations/compile-ladder/gate/suite-compiled.tsv` under `one` (`8352631979`). `Array2SliceAtNonzeroBase`'s pass is no draw: its classes have no tie left (section 1, the probe). `NatBigSizeWalk` now raises `IntegerOverflow` compiled at its size of 4294967295 read as a value, the rule's answer, where walk's `ZZ64` is R-387's.

## 5. Programs run on the old code and the new

- The guard and `TxArray`'s bytecode and loops: section 1.
- `GenPlaces` (the five shapes of a numeral's generic place) on the base: `m one false`, `n one false`, `mk one false two false`, `h one false`, `g one false two false`; the test asserts each as one object on the new code.
- `TieDraws` on the base and on the new code: section 1, R-996.
- `AtMostWalk` under walk (the library before the edit): `CompactFullRange2D(0,0, 1,0)`, `(0,0)`, `(1,0)`, `(2,1)`, `2`, the values that `OneLibraryRunRangeAtMost` asserts.

## 6. What the specification settles, and the sentences the change makes false

`atomic.tex:63-67` settles R-641's rule (a local that nothing captures needs no tracking where no block that does not enclose its declaration names it). P-176 settles R-957, P-40 and P-161 R-962. The Meet Rule for dotted methods (`advanced/overloading.tex:418-429`) settles NEW-D-1.

`grep -rn '~641\b\|~957\b\|~962\b\|~1329\b\|~1130\b\|~996\b\|~1280\b' Specification --include=*.tex`:

- `Specification/appendices/changes.tex:2314`, "the interpreter one whose size is below $2^{31}$ (row~962 of the revival's gap ledger)": stays true (walk's half; the row closes on its compiled claim, so the citation would read "row~387" for walk's `ZZ64`).
- `Specification/appendices/changes.tex:5709-5713`, "at a place whose type names a type parameter of its generic declaration, as ..., the compiled code applies the coercion at each evaluation of the place (row~957)": false. True: drop the clause, as the compiled code makes one value for each instance.
- `Specification/appendices/changes.tex:5713-5715`, "where a \KWD{nat} or \KWD{int} parameter of $2^{31}$ or more, other than one of a numeral type's four numbers, is used as a value, the compiled path stops with an error that no \KWD{catch} sees, and the interpreter makes it a \EXP{\mathbb{Z}64} (row~962)": false for the compiled path. True: "... is used as a value, the interpreter makes it a \EXP{\mathbb{Z}64} (row~387), where the compiled path raises \TYP{IntegerOverflow}".
- `Specification/basic/expressions/ranges.tex:59`, "the interpreter only where the size is below $2^{31}$, since it makes a larger one a \EXP{\mathbb{Z}64} (row~962 of the revival's gap ledger)": stays true; the citation would read "row~387".

No `\note` or Appendix I effect names the transaction check, the bridge order or the ranges' `every` and `atMost` (grep for `inATransaction`, `identity hash`, `bridge`, `atMost`).

## 7. Where each fix belongs, and the precedents

- R-641: the code generator (`explorations/coordinator/map/spec-to-implementation.md`, "atomic"), the sites the way names. Ways: (a) way 2 as written, which hangs the guard's last case; (b) way 2 with the check kept where a block of the scope names the local (taken); (c) a commit of a nested block that writes a local younger than its parent straight to the cell (a change of `Transaction.java`, which knows no local's age); (d) way 2b, no cell, which waits for decision B.
- R-957: the code generator's place of a numeral; the precedent is the component class's field (`numeralSite`, one site of its kind in `CodeGen.java`). Ways: a field filled in each instantiated class's static initializer (those classes' initializers are written elsewhere and by other passes); a map from the instance's class to the value in the component class (a lookup at each evaluation); a field and a synchronized fill in the class that holds the code (taken).
- R-962: the run time's stamp; the precedent `FZZ.numberAsZZ32`'s `Utility.makeFortressException("IntegerOverflow")`, one of four such sites in `FZZ.java` (`:51`, `:55`, `:59`, `:63`).
- R-1280: the library (`library.md`); the precedent the scalar ranges' `every` and `atMost`, abstract in `BoundedScalarRange` and given by `LeftScalarRange`, `RightScalarRange` and `FullScalarRange` (six bodies). Ways: the scalar way (taken); a bridge that prefers a body over an abstract declaration at a tie (hides the library's defect, D2's way not taken); `FullRange2D`'s `every` at `BoundedRange2D` as the brief writes it, or at `FullRange2D` as `FullScalarRange`'s is (taken).
- R-996: the code generator's bridge passes; the precedent the checker's place order (`CoercionOracle.scala:353-359`, and F-408's tie order).

## 8. Points to report

- Each row's fix: R-641 in `CodeGen.forAtomicBlock`, `CodeGen.mutableLocalUses`, `CodeGen.forLocalVarDecl`, `VarCodeGen.LocalMutableVar` (`access`, `assignValue`, `pushValue`) and `CodeGenMethodVisitor.atomicDepth`; R-957 in `CodeGen.for_RewriteFnApp`, `forOpExpr`, `genericNumeralPlace`, `negatedGenericNumeral` and `CodeGenClassWriter.visit`, `className`, `isInterface`; R-962 in `FZZ32.makeSize` (and `MethodInstantiater.visitMethodInsn`'s comment); R-1280 in `Library/RangeInternals.fss` and `.fsi` (`BoundedRange2D`, `BoundedRange3D`, `LeftRange2D`, `RightRange2D`, `LeftRange3D`, `RightRange3D`, `FullRange2D`, `FullRange3D`); R-996 in `CodeGen.byPlace`, `PLACE_ORDER`, `narrowingBridges`, `laterSupertraitBridges`, `tupleElementsMethods`, `overrideBridges`.
- Each test: section 2. Promoted: `XXXNumeralGenericPlaceCompiled` to `NumeralGenericPlaceCompiled`; `XXXOneLibraryRunRangeAtMost` and `XXXOneLibraryRunRangeEvery` to `OneLibraryRunRangeAtMost` and `OneLibraryRunRangeEvery`.
- A row not small: R-996's byte order (section 1), its whole new line in `record.md`. R-641's way 2 as written is not correct (section 1); the fix keeps the check at those accesses, within the members named.
- Changed test lines: `println("REACHED")` dropped from the promoted `NumeralGenericPlaceCompiled` and `OneLibraryRunRangeEvery` (the revival's lines, no assert); `OneLibraryRunRangeAtMost`'s three asserts compare with typed pairs, `r.left.get = start` for `r.left.get = (0,0)`, the values unchanged. No team line changed.
- The bytecode before and after, and the probe's loops: section 1.
- The probe of ties: section 1. No tied declaration of another type is abstract except `BoundedRange`'s `every` and `atMost`, which the place order would take at all sixteen range classes; step 7 removes the tie first.
- R-996's test on the base: one compile bridged `Both1` to `Pairs` (and the twelve draws above); `Array2SliceAtNonzeroBase`: `PASS` under `one`, its line `tests/Array2SliceAtNonzeroBase.fss	one` in the compiled list.
- The stages: section 3; no patch tool's anchor moved.
- The specification's sentences: section 6.
- Open rows that cite a file edited (`ledger.py find --open --all --cites FILE`): section 9.
- Files edited beyond those named: `CodeGenMethodVisitor.java` (the depth of atomic blocks on the method visitor), `CodeGenClassWriter.java` (the class name and access that R-957's field names) and `Library/RangeInternals.fsi` (the api's declarations of the new members, the library's way); and the test `one_library_tests/XXXPairOfNumeralsEqualsPair`.
- A program of the compiled tracks whose verdict changes, besides the rung's tests: `tests/RangeBoundedEveryForward.fss` joins the compiled list under `one`; no walk test of ranges changes its verdict.

## 9. Open rows that cite the files edited, and why each stays (P-180; fork X3)

- `CodeGen.java`: R-1255, R-406, R-320, R-375, R-448, R-565, R-594, R-1257, R-1310, R-352, R-353, R-526, R-876, R-304, R-377, R-701, R-890, R-891, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1082, R-1088, R-1106, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1300, R-1344, R-1345, R-1349, R-1357: each a wall or a defect of another construct of the code generator (or of the checker, R-406, R-352, or the run time, R-876), none in the members this rung edits; X3 gives the rung no row beyond its section's.
- R-1368, R-1369, R-1371, which the section names: R-1368 is a dotted call at a pair's elements on a generic trait instantiated at the pair (`tupleElementsMethods` writes the element method only where the class's own extends clause does not fix the trait's parameter; the generic trait's class is instantiated at the pair by the class loader, `Instantiater.visitMethod`, and the call names a method that neither writes), R-1369 a value that a call opens a size of, cast later (`openedSizeCall`'s cast to the nearest supertype), R-1371 a tuple array at an opened size (`RTHelpers.loadClosureClass`'s class name by the descriptor's Java class): each in other members than this rung's, their home climb batch 40's code-generator line.
- `VarCodeGen.java`: R-641 only, closed here. `CodeGenClassWriter.java`: R-1244 (a template's two methods equal only at an instance, CONTESTED, no program), not in the members touched. `FZZ32.java`: R-962, closed. `MethodInstantiater.java`: R-408 (a `ZZ32Vector`'s descriptor class name) and R-446 (a size the call cannot fix, rung O's step), other members. `RangeInternals.fss`: R-416 (walk), R-522, R-609, R-659, R-719 (other ranges' bodies, section 5's), R-1300 (code generator).

## 10. Decisions

1. R-641: the check kept at an access, outside the blocks, of a local that a block of its scope names, against way 2's plain access there; ways not taken: way 2 as written (hangs a valid program, section 1), a change of the transaction's commit, way 2b. Evidence: the probe of the plain variant; `Transaction.java:300-365`.
2. R-641: the depth on `CodeGenMethodVisitor`, not on `CodeGen`; way not taken: a `CodeGen` field, which a scope's copy (`new CodeGen(this)`, `CodeGen.java:5466` at the base) would not see raised inside its block, or would see raised for its own fresh method. Evidence: the copies listed in section 1.
3. R-641: a capture read from the scope before the declaration's code, conservatively (any identifier, any marked task, a `do` of several fronts); ways not taken: the capture known only when the closure is made (too late for accesses already written), a precise binding-aware analysis (more code, no gain the probe shows).
4. R-641's test in the gated JUnit form after the guard, its failing run on the base's code by a stash and rebuild after the edit had been built; way not taken: no failing test (P-102 asks one).
5. R-957: the field in the class that holds the place's code, filled once by a synchronized method; ways not taken: the instantiated class's static initializer, a map in the component class. Four shapes added to the promoted test.
6. R-1280: `FullRange2D` and `FullRange3D` answer `every` at their own type, as `FullScalarRange` does; way not taken: `BoundedRange2D` there, as the brief writes the bodies. The api declares each new member (`library.md`: an api declares each member at the component's header); way not taken: the component alone.
7. R-1280's test asserts typed pairs, the refusal of a pair of numerals recorded apart (`XXXPairOfNumeralsEqualsPair`, a note on R-1380, the open row that holds its cause); ways not taken: a new row (R-1380 holds the cause), asserting `asDebugString` (the class's text, not the range's bounds).
8. R-996: the last key of the order the providing type's name, for the same declaration met at two instances; the order given to `laterSupertraitBridges`, `tupleElementsMethods` and `overrideBridges` too; `dumpOverloadedMethodChaining` left, which chooses among a type's own declarations.
9. R-996's test a program's own tie, which the rules refuse and the checker accepts; ways not taken: a JUnit test of the bridge pass alone (no such seam), a test that one draw passes (no test of the row). NEW-D-1 filed with no reproducer.
10. R-1130 closed by eight runs, no bisect (the curator's list).

## 11. Defects and their homes

- R-641, R-957, R-962, R-1280, R-996's tie: home 1, fixed, each with its plain test (section 2).
- R-1329: home 1, fixed earlier (run 2), its test added.
- R-1130: no defect today; closed by its runs (section 1).
- R-996's remaining byte order: home 3, its whole new line, no reproducer (no program observes it).
- NEW-D-1, the checker's Meet Rule for dotted methods at a tuple parameter beside its elements: home 2 by the rule, but no gated test can be green while it shows (a compiled refusal test is red while the compile passes): the ledger row alone, reproducer none, the probe in its notes.
- The checker's refusal of `r.left.get = (0,0)` under the one library: home 2, `one_library_tests/XXXPairOfNumeralsEqualsPair` (the refusal as an `XXX` compile test), its cause R-1380's (a note).
- Way 2's plain access as written: no defect of the tree; fixed in this rung's code before it landed (section 1).

## 12. Commands worked out

- The probe of ties: `CodeGen.java` with a print, compiled by `javac -cp "$(FORTRESS_LIBRARY=one bin/fortress_classpath | tail -1)" -d SCRATCH`, then `java $JAVA_FLAGS -Dfortress.caches=PRIVATE -cp "SCRATCH:CP" com.sun.fortress.Shell junit one_library_tests/OneLibraryComponents.test` from `ProjectFortress/`, with `FORTRESS_LIBRARY=one FORTRESS_CACHES=PRIVATE`: the compile of the fourteen components through an instrumented code generator without a build.
- The two draws: a cold compile under `JAVA_FLAGS="... -XX:+UnlockExperimentalVMOptions -XX:hashCode=0"` beside the default, the program touched before each compile (removing its jar alone makes `compile` write nothing).
- Classes compared beyond their methods' order: `javap -p -c`, `#n` indices blanked, each class's method blocks sorted, compared.
