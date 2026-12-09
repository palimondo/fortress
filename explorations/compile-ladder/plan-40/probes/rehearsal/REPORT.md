<!-- The report of probe A for climb batch 40, 2026-12-08 to 09: the Fable C5 compiled on the one library in a scratch tree seeded from climb batch 39's base build, past batch 39's walls by local hacks, to one training step that prints walk's values; the walls met behind them in order, each with its cause, its row or a draft row, and its fix's shape; C4's quick check to its first wall; and what the next planner should take first. Nothing of it lands; the hacks are the patches beside this report. -->

# Probe A: the walls behind climb batch 39, rehearsed on the Fable C5

**The answer.** With hacks for climb batch 39's walls and for nine walls met behind them, one training step of the Fable C5 runs compiled on the one library and prints walk's values to the last digit: the loader, the step on document 0 (loss and gradient), Adam, and the step on document 1 (section 4). Behind batch 39's walls stand, in the order met: an overloaded function passed as a value (R-448); the loader's `File` under the checker (R-1172, then `FileSupport`'s own component, probe B's); R-1173 reached through the library's `List`, so every compiled list that grows dies; R-1278's cast at a trait's static parameters; a generic method redeclared under another name for its size parameter (draft D1); R-1279; R-1300 on the library's own `CompactFullRange2D`; and a plain narrowing bridge that a later supertrait does not pass on (draft D2). C4's quick check stops first at the checker on C4's own text (F-58), so the full C5 quick check, which imports C4, was not run; a driver of its C5 half was (`programs/C5Step.fss`).

## 1. How it was run

- **The tree.** `/home/user/fortress-rehearsal40`, seeded detached by `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base39 /home/user/fortress-rehearsal40 -` at `690f0eaa69`. Every edit of the original tree is in `rehearsal-40.patch`; each hack's own diff is a `hack-R-N.patch` beside it (split from a `git diff -U0`, so apply each with `git apply --unidiff-zero`; each applies alone to `690f0eaa69`, checked with `git apply --check`).
- **The programs.** The Fable C5's running form as `explorations/run-c5/fable/walk.sh` lays it out, in the tree's `tmp/c5c/w/src`: `src/` (`MicroGpt`, `MicroGptData`), `lib/` (`ArrayAlgebra`), `check/MicroGptQuick.fss`, C4's `FlatArrays`, `FlatData`, `MicroGptFlat` and C5's `AdamC4`, with `../../apl` and `../../run-c` linked to the tree's. C5's files were taken from `main` at `9821c0b8e0` (unchanged since `63ff20b50b` but for a comment of the check). The program hacks are `c5-programs.patch` and `c4-programs.patch`.
- **The driver.** `MicroGptQuick` imports C4's components, which the checker refuses (section 5), so the run used `programs/C5Step.fss`: the check's C5 half without C4: `Gpt⟦16,16,4,4,27⟧`, `θ0()`, `step` on document 0, `adam`, `step` on document 1, each printed as sums and two entries. Walk's reference is the same driver on the base build's code with the unhacked C5 files: `old-fortress.sh /home/user/fortress-base39 <tree>/tmp/old-caches C5Step.fss`, 39.5 s, exit 0.
- **Each cycle.** After a Java edit: `ant compileAll` (it started both caches folders again, empty), then the one library's fourteen components by `explorations/compile-ladder/plan-34/probes/lib14.sh <tree>` (all `rc=0` on every cycle; `FortressLibrary` 140 to 246 s). Then, in the program folder with `FORTRESS_LIBRARY=one`, `bin/fortress compile` on `ArrayAlgebra`, `MicroGptData`, `MicroGpt`, `C5Step` in turn, `bin/fortress link C5Step`, `bin/fortress run C5Step`. Six build cycles in all.
- **The machine.** 4 CPUs (Intel Xeon @ 2.10 GHz), OpenJDK 25, `FORTRESS_THREADS=1`, everything under `nice -n 19`, one JVM of mine at a time. Climb batch 39 ran beside the probe: the load rose from 0.7 to 15. No time here is a measurement.
- **The verifier** was on in every run (`bin/fortress run` leaves it on).

## 2. Climb batch 39's walls, hacked before the first run

Each hack follows the cause that the batch's record gives (`CLIMB-BATCH-39.md`, section 9 and the rungs G, P and S). They went in together before the first compiled run, so this run does not show which of them C5 needs alone. By reading, C5 reaches each: every `Matrix` (R-1054 at load), `out[i,j] :=` in `rows` (R-1234), `m[i,j]` in `each`, `pick`, `row` and the products of `Diag` and `Select` (R-1171), `BIG MAX z` and `∑ e` in `sm` and `∑ vm` in `step` (R-1169), and a vector's or a matrix's `+`, `-` and `⊙` (`pmul`), which call `ivmap` on `self` (R-643).

| row | hack | patch |
|---|---|---|
| R-1054 | `OverloadSet.generateCall`: where a dotted method's dispatch takes a member's one tuple parameter as one value, the arm tests that value as the tuple and calls the member at the boxed tuple's descriptor (the base tests locals 0 and 1 and loads locals 1 and 2, `OverloadSet.java:1468-1485`, `:1527`) | `hack-R-1054.patch` |
| R-1234, R-1170 | the library: `Vector` and `Matrix` list `Array1` and `Array2` first in their `extends` clauses, so their classes extend those classes and inherit the tuple-joining bridges and the generic narrowing finders (`AnyVector` and `AnyMatrix` declare nothing) | `hack-R-1170-R-1234.patch` |
| R-1171 | `CodeGen.callTakesTupleBoxed`: a declaration at separate elements keeps a call's elements apart only where it can take the call's domain; at the base, `Array2`'s `opr[_:TrivialOpenRange, i1:ZZ32]` made `m[i,j]` call `_{_}(FZZ32, FZZ32)`, which no class has (`CodeGen.java:7957-7983`) | `hack-R-1171.patch` |
| R-1169 | `CodeGen.forOpExpr`: an operand `()` goes through `evalArg`, which pushes nothing (`CodeGen.java:6090-6099`) | `hack-R-1169.patch` |
| R-643 | `forMethodInvocation`'s generic branch names the finder from the one generic declaration of the method, `new FnNameInfo(declaration, its api)`, as `generateGenericMethod` does, in place of the overloading schema (`CodeGen.java:7856`) | `hack-R-643.patch` |
| R-1173 | attempted in the code generator, not passed: section 6. C5 meets R-1173 only through `List` (wall 4), and a program hack passes it | `hack-R-1173.patch` |

## 3. The walls behind, in the order met

### Wall 1: an overloaded function passed as a value (R-448)

- **Program, stage, message.** `ArrayAlgebra`, the code generator: `IndexOutOfBoundsException: Index 0 out of bounds for length 0` at `OverloadSet.join` ← `getRange` ← `getSignature` ← `CodeGen.resolveMethodAndSignature` ← `forFnRef`, in a generic function's body. The site is `signum⟦nat r, nat c⟧(a) = each(signum, a)` (`lib/ArrayAlgebra.fss:28`), where `signum` has a plain and a generic declaration.
- **Cause.** R-448's: `forFnRef`'s non-generic branch chooses the overload set's signature by `paramCount`, which only an application sets; for a reference passed as an argument, `getRange` skips every arrow and `join` gets an empty list.
- **Row.** R-448 (NEGATIVE-VERIFIED). This is its argument form inside a generic function, beside a generic declaration of the name.
- **Fix's shape.** Choose the member by the receiving arrow type's domain, `each`'s `RR64 → RR64`, where no application sets `paramCount`. Less than a rung; it belongs with the code generator's other reference rows (R-1009, R-1012).
- **Hack.** A lambda, `each(fn (e: RR64): RR64 ⇒ signum(e), a)`, the row's workaround (`c5-programs.patch`).

### Wall 2: `File` against `FileSupport` under the checker (R-1172)

- **Program, stage, message.** `MicroGptData`, the checker: 'For characters, the return type of FileReadStream->Generator[\Char\] @ Library/File.fsi:84:5-90:8 should be a subtype of the return type of FileSupport.ReadStream->Generator[\String\] @ Library/FileSupport.fsi:100:5-106:8'.
- **Cause, row, fix.** R-1172's own; probe B (`plan-40/probes/loaders`) prototypes its fix.
- **Hack.** `Library/FileSupport.fsi:100` answers `Generator[\Char\]`, as the component already does (`FileSupport.fss:120`) (`hack-R-1172.patch`).

### Wall 3: `FileSupport`'s component under the checker, at `link`

- **Program, stage, message.** `bin/fortress link C5Step`, which compiles the components that implement the imported apis, among them `File` and `FileSupport`, which are not among the one library's fourteen. The checker refuses `Library/FileSupport.fss` with 22 errors, as 'Function body has type ZZ32, but declared return type is Char.' (`:50`), 'No such method FileSupport.ReadStream.eof.' (`:105`, and nine more sites), 'Non-last expression in a block has type ((), ()), but it must have () type.' (`:207`), 'Function body has type SeqFileGenerator[\S\], but declared return type is SequentialGenerator[\String\].' (`:236`).
- **Cause, row.** F-290's count of `FileSupport` (24 outside the distance); probe B's brief names it. No row of its own.
- **Fix's shape.** Probe B's; with wall 2, the loader's whole path.
- **Hack.** `MicroGptData.lines` reads through the library's own `makeJavaBufferedReader` and `JavaBufferedReader.readLine`/`eof` (`Library/FortressLibrary.fss:2092-2101`, `:2109-2110`), as `FileSupport.lines()` reads, and imports no `File` (`c5-programs.patch`). The loader then runs compiled and gives walk's sum, `4.289341802239116`.

### Wall 4: R-1173 through the library's `List`

- **Program, stage, message.** `C5Step`, the run, in `MicroGptData.lines` building its list: 'NoClassDefFoundError: n#94$RTTIc' at `AbstractArrow⟦…NatReflect%N⟦n#94⟧⟧,NativeArray%PrimImmutableArray⟦String,n#94⟧⟧.<clinit>`, from `primitiveImmutableArray⟦String⟧`, from `ArrayList.enlargeRight`, from `addRight` (`Library/List.fss:322`, `:354`).
- **Cause.** R-1173's: `primitiveImmutableArray[\E\](x) = __piarr(__thrower[\E\], reflect(x))` (`Library/FortressLibrary.fss:2557-2558`) opens the size, and its name reaches the classes of the call. `List`'s `ArrayList` makes every larger store this way (`List.fss:193`, `:213`, `:221`, `:302`, `:322`, `:333`), so a list that grows past its first store dies, and so does a comprehension, through `concat`.
- **Reproduced on the base's code**, without a hack: `programs/ListGrow.fss`, forty `addRight`s on `emptyList[\ZZ32\]()`, compiled with `FORTRESS_LIBRARY=one` through `old-fortress.sh /home/user/fortress-base39 <tree>/tmp/old-caches-one` (a copy of the base build's `caches-one`): compile exit 0, run 'NoClassDefFoundError: n#94$RTTIc'.
- **Row.** R-1173. Its row names `array[\ZZ32\](20000)`, `XXXNatOpenRun` and `size(reflect(t))`, not `List`: a note for it (section 8).
- **Fix's shape.** Rung S's step 2, which then reaches every list, not only the vocabulary's `array`; section 6 gives what that fix also needs.
- **Hack.** `MicroGptData` keeps its lines in a cons list of its own, `Lines` with `NoLines` and `MoreLines(hd, tl, n)`, and `Corpus` holds one (`c5-programs.patch`).

### Wall 5: R-1278's cast, at a trait's static parameters

- **Program, stage, message.** `C5Step`, the run, at `load`'s `seq(names)` over its varargs: 'ClassCastException: class SimpleMappedSeqGenerator⟦FZZ32,String⟧ cannot be cast to class SimpleMappedSeqGenerator⟦String,F⟧', in the dispatcher `seq⟦String⟧`.
- **Cause.** The dispatcher of the functional method `seq` is instantiated at its own `E`; its arm for `MappedGenerator[\E,F\]`'s `seq(self): SimpleMappedSeqGenerator[\E,F\]` (`Library/FortressLibrary.fss:4028`) casts the arm's answer to that return type (`OverloadSet.java:1867-1868`), whose `E` and `F` are the trait's: the loader writes the dispatcher's `E` for the trait's `E` and leaves `F`.
- **Row.** R-1278's cast (`APPCOV`'s arm at its own static parameters); here the parameters are the arm's trait's. Rung P's step 2 takes R-1278: its test should hold this form too (section 8).
- **Fix's shape.** Rung P's: where the arm's return type names the arm's or its trait's static parameters, cast to the dispatcher's range.
- **Hack.** That cast, in `OverloadSet.generateCall` (`hack-R-1278.patch`).

### Wall 6: a generic method redeclared under another name for its size (draft D1)

- **Program, stage, message.** `C5Step`, the run, at the step's first product, `tok wte` (`src/MicroGpt.fss:42`): 'ClassCastException: class __DefaultMatrix⟦FRR64,16,16⟧ cannot be cast to class Matrix⟦FRR64,16,s⟧', in `ArrayAlgebra⚙$Select☝mul⟦Matrix⟦FRR64,16,27⟧,16,16,27⟧✉$…Arrow⟦Tuple⟦☝,Matrix⟦FRR64,c,s2⟧⟧,Matrix⟦FRR64,r,s2⟧⟧`.
- **Cause, as far as traced.** `Select⟦nat r, nat c⟧`'s `mul⟦nat s⟧` (`lib/ArrayAlgebra.fss:45`) redeclares `Matrix`'s `mul[\ nat s2 \]` (`Library/FortressLibrary.fss:3140`) at the same parameter types. Its closure class is named with `Matrix`'s schema, which names the size `s2`, and the body names it `s`, which the loader never fills: the cast's target keeps `s`. Renaming `Select`'s and `Diag`'s parameter to `s2` passes the wall, which supports the reading. A reduction with a generic trait and a generic object of my own (`programs/GenMethodRename2.fss`) runs on the base's code (`size 6`, as walk), so a further condition of C5's case, such as the trait between (`ReadOnly`) or the call through the library's juxtaposition, is not found.
- **Row.** None: draft D1 (section 8). R-1230 holds the code generator's refusal of an `override` with static parameters; this form has no `override` and compiles.
- **Fix's shape.** Name the closure's parameters by the redeclaring method's own names, or rename them in its body to the overridden schema's; about one rung, after a reduction.
- **Hack.** `Select.mul` and `Diag.mul` name their size `s2` (`c5-programs.patch`).

### Wall 7: a tuple named `ConcreteTuple` from its run-time type (R-1279)

- **Program, stage, message.** `C5Step`, the run, at the step's last line, `flat⟦s⟧(…)`, over its varargs of matrices: 'ClassCastException: class SimpleMappedIndexed⟦FZZ32,Array⟦FRR64,Tuple⟦FZZ32,FZZ32⟧⟧,FZZ32⟧ cannot be cast to class MappedGenerator⟦FZZ32,Array⟦FRR64,ConcreteTuple⟦FZZ32,FZZ32⟧⟧⟧' in `seq`'s dispatcher; with `seq` replaced by index loops, the same at `|ms|`, in `DelegatedIndexed`'s `|_|`.
- **Cause.** R-1279's: a dispatcher that infers a static argument from a run-time type names a tuple by `TupleRTTI.className()`, `ConcreteTuple⟦…⟧` (`compiler/runtimeValues/TupleRTTI.java:44`), where the code generator names the type `Tuple⟦…⟧`; `RTHelpers.loadClosureClass` builds the closure's class name from it (`runtimeSystem/RTHelpers.java:174-175`).
- **Row.** R-1279 (NEGATIVE-BOUNDED): met here on the one library's arrays of matrices, a note for it.
- **Fix's shape.** The tuple's static-argument name `Tuple⟦…⟧`; one line and its test, a part of a rung.
- **Hack.** `TupleRTTI.className()` writes `Naming.TUPLE_TAG` (`hack-R-1279.patch`).

### Wall 8: R-1300 on the library's own `CompactFullRange2D`

- **Program, stage, message.** `C5Step`, the run, at `flat`'s `seq(m)` of a matrix: 'IllegalMonitorStateException' at `RangeInternals$CompactFullRange2D$RTTIc.lazyInit`, from its `DelegatedIndexed__1` getter, which the dispatcher `seq⟦Tuple⟦FZZ32,FZZ32⟧⟧` calls.
- **Cause, as far as traced.** R-1300's form: `CompactFullRange2D` (`Library/RangeInternals.fss:1392`) extends a generic trait at a tuple, and a generic dispatch reads that static argument. The `lazyInit` that `CodeGen` writes (`CodeGen.java:6656-6730`) wraps its initialisation in a handler of `Throwable` that stores the exception in local 0, prints it with `InstantiatingClassloader.eep`, and falls through to `monitorexit` on local 0. Here nothing was printed, so no exception reached that handler; where the monitor state goes wrong is not traced.
- **Row.** R-1300 (NEGATIVE-VERIFIED, "not traced"): its program's form is in the one library itself, on every `seq` of a matrix; a note for it.
- **Fix's shape.** Trace first; the handler's store into local 0 is a defect to remove in any case, since it turns any exception of the initialisation into this one. About one rung.
- **Hack.** `flat` reads each matrix by index loops over `m.bounds.upper` (`c5-programs.patch`).

### Wall 9: a narrowing bridge that a later supertrait does not pass on (draft D2)

- **Program, stage, message.** `C5Step`, the run, at `adam`'s `m[:] := β1 m + (1 - β1) g` (`src/MicroGpt.fss:70`): 'AbstractMethodError: Receiver class __DefaultVector⟦FRR64,4192⟧ does not define or inherit an implementation of the resolved method abstract Indexed⟦FRR64,FZZ32⟧ \=_\{_\}(TrivialOpenRange)', from `Array`'s `opr[r:Range[\I\]]:=`, whose body reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2468-2469`).
- **Cause.** R-1170's and R-1234's cause, for a plain narrowing bridge: `ReadableArray`'s class holds `Indexed _{_}(TrivialOpenRange)`, and `Array`'s holds `ReadableArray _{_}(TrivialOpenRange)` (javap of the jar), but `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }` (`:2610-2611`), so `Array1`'s class extends `Indexed1`'s, and neither bridge reaches `Vector`'s. The library reorder of section 2 does not reach it.
- **Reproduced on the base's code**, without a hack: `programs/WholeAssign.fss`, `v[:] := w` on two `Vector[\RR64,3\]`, compiled with `FORTRESS_LIBRARY=one` through `old-fortress.sh`: the same 'AbstractMethodError'; walk prints `v[0] 2.0`.
- **Row.** None: draft D2 (section 8).
- **Fix's shape.** Rung G's forwarding through each supertrait that a class does not extend (its steps 3 and 4), extended from the generic narrowing finders and the tuple-joining bridges to the plain narrowing bridges (`narrowingBridges`, which its Files list names). Within rung G if it is briefed so; else one rung.
- **Hack.** `adam` computes each right-hand side as a vector and assigns its elements by a loop (`c5-programs.patch`; model lines 70 and 71 of the scratch copy).

## 4. How far the run got

Past wall 9 the driver runs to its end, exit 0, and prints walk's lines. Compiled on the final scratch tree, then walk on the base's code, both with `FORTRESS_THREADS=1`:

    loader: params 4192 sum 4.289341802239116 abs 269.73691981194645
    step 1 loss 3.365966947584851
    step 1 gradient sum -1.0199786713230343 abs 44.60259310986733 g[0] 0.0 g[4191] -0.002523065400316255
    Adam: theta sum 4.069264256348957 abs 270.53974334346765 m abs 6.6903889664801 v abs 0.04251130769099712
    step 2 loss 3.4242727838717717
    step 2 gradient sum -0.9480028131840583 abs 41.39736306599763

`diff` of the two outputs, without walk's `time` lines, prints nothing. The step's loss is C5's report's, `3.365966947584851`, and the second step's is its second loss. The compiled run took 16 to 19 s of wall time, walk's 39.5 s; the machine was loaded and the compiled run includes the loader's class making, so this is no measurement.

## 5. C4's quick check

C4's `FlatArrays` stops at the checker on its own text, before any wall of the code generator: 'Ill-formed type: Array[\RR64,I\] The static argument I does not satisfy the corresponding bound Index.' at each `[\I\]` of its api (P-156; 17 errors on the api). With `I extends Index` written in scratch at its seven declarations, and `MultiplicativeRing[\T\]` beside `gather`'s `Number` (`c4-programs.patch`), seven sites remain, F-58's: `Diag`'s body 'Function body has type Array2[\RR64,0,s,0,s2\], but declared return type is Matrix[\RR64,s,s2\]' (`FlatArrays.fss:42`), `plane` (`:131`), `row` (`:145`, `:151`), `row3` (`:157`, `:163`), 'Array[\RR64,(ZZ32, ZZ32)\] has no getter called sizes' (`:184`). These are the ladder's wall 8, which the sized spellings pass. C4 was not run further: past them, by reading, it meets walls 2 and 3 in `FlatData`'s `FileReadStream` (its scratch copy reads through `JavaBufferedReader`, as C5's), R-1173 at every `vec`, `zeros`, `keys` and `mat`, which make their arrays at sizes known at run time, and R-1054's form in `Array3`. The full C5 quick check imports C4, so it waits on the same.

## 6. R-1173's run-time instance, attempted

The hack (`hack-R-1173.patch`) follows rung S's fork S1: at a call of a generic function whose static arguments hold an opened size, `emitFnApp` stores the arguments in locals, reads the size's RTTI off the argument `N[\n#k\]` that carries it (`getRTTI`, then the static-parameter getter of `N`'s RTTI interface), loads the callee's closure with `RTHelpers.loadClosureClass` on a fresh `BAlongTree`, applies it through the `Object` arrow, and casts the answer to its nearest supertype that names no opened size. It took the six factories `__arr1`, `__arr2`, `__arr3`, `__imm1`, `__parr` and `__piarr`, each cast to the factory's own result, `Array[\E,…\]` or `ImmutableArray[\E,ZZ32\]`. `ListGrow` then stopped twice:

1. 'NumberFormatException: For input string: "n#94"' in `MethodInstantiater.visitMethodInsn` (`runtimeSystem/MethodInstantiater.java:234`, the size read as a value): `evalArg` casts the argument `reflect(x)` to its parameter type `N[\n#94\]`, which instantiates `N` at the opened size. The arguments must be evaluated at a type without the opened size; the second form does so.
2. 'NoClassDefFoundError: E$RTTIc': a generic function's body cannot name its own type parameter's RTTI as `E$RTTIc`; the loader fills a parameter in a class name between oxford brackets, not there.

So rung S's step 2 needs, beside its brief: the call's arguments at types that name no opened size, and the RTTIs of the enclosing generic's own type parameters in its body (from its instance, or read off an argument whose type holds them, as `__thrower[\E\]`'s arrow does). C5 needs neither once its lines are not a `List`; C4 needs both.

## 7. What the next planner should take first

1. **Climb batch 39's six code-generator walls, as briefed**, with two widenings that this run shows are needed for one step of C5: rung G's forwarding must also carry the plain narrowing bridges (draft D2: every whole-array assignment `v[:] := e` dies without it), and rung P's R-1278 cast must cover an arm whose return type names its trait's static parameters (wall 5: every `seq` of an array of strings).
2. **R-1279 and R-1300 together**, one runtime rung: R-1279 is one line and its test; R-1300 is on every `seq` of a matrix and needs a trace first, starting from `lazyInit`'s handler. Both stand on C5's step as written.
3. **R-1173's step with lists in its tests** (section 6), since every compiled list that grows meets it, and C4 meets it at every array.
4. **The loader**: R-1172 and `FileSupport`'s component, probe B's.
5. **D1**, after a reduction; and R-448, small, with the reference rows.

With 1 and 2 landed, C5's step needs only the program hacks for the loader (4), the lists (3), D1 and R-448. C4 needs, before any of these, its own text at its sizes (F-58).

## 8. Draft rows (no row filed)

- **D1.** On the compiled path, against the one library, an object's generic method that redeclares its trait's generic method under another name for its own size parameter keeps that name unfilled in its closure, so the run dies with a cast to a class that names it: `Select⟦r,c⟧`'s `mul⟦nat s⟧` beside `Matrix`'s `mul[\nat s2\]`, called through `Matrix`'s juxtaposition, 'ClassCastException: … __DefaultMatrix⟦FRR64,16,16⟧ cannot be cast to class … Matrix⟦FRR64,16,s⟧'; renaming to `s2` runs. Status NEGATIVE-BOUNDED; class implementation gap (codegen); reproducer the Fable C5 with `programs/C5Step.fss` on the scratch tree, behind R-1054 on the base; not reduced (`programs/GenMethodRename2.fss` runs). Siblings R-1230, R-627.
- **D2.** On the compiled path, against the one library, `v[:] := w` on two vectors dies, 'AbstractMethodError: Receiver class __DefaultVector⟦FRR64,3⟧ does not define or inherit … Indexed⟦FRR64,FZZ32⟧ \=_\{_\}(TrivialOpenRange)': the narrowing bridges that `ReadableArray`'s and `Array`'s classes hold do not reach `Array1`'s class, which extends `Indexed1`'s; walk prints `v[0] 2.0`. Status NEGATIVE-VERIFIED; class implementation gap (codegen); reproducer `programs/WholeAssign.fss` (base `690f0eaa69`, `old-fortress.sh`, `FORTRESS_LIBRARY=one`). Siblings R-1170, R-1234, R-1280.
- **Notes for rows.** R-1173: a compiled `List` that grows dies alike, through `ArrayList`'s `primitiveImmutableArray` (`programs/ListGrow.fss`, base, 'n#94$RTTIc'). R-1278: the same cast where the arm's return type names its trait's parameters, `MappedGenerator`'s `seq(self)` under `seq⟦String⟧`. R-1279: met by `seq` and `|_|` over an array of matrices at `Tuple⟦FZZ32,FZZ32⟧`. R-1300: met in the one library's own `CompactFullRange2D` at `seq(m)` of any matrix. R-448: met as an argument in a generic function beside a generic declaration of the name.

## 9. For the record

- **Defects.** Walls 1 to 9 above, by their rows and drafts. Read in the code and not run alone: the `lazyInit` handler's store of the exception into local 0 before `monitorexit` on local 0 (`CodeGen.java:6714-6726`), which would replace any exception of an RTTI's initialisation with 'IllegalMonitorStateException'; no run shows it.
- **Sentences of the specification made false.** None: nothing lands.
- **Decisions.** (1) The driver `C5Step` in place of `MicroGptQuick`, which imports C4; alternative, C4 rewritten at its sizes, too large for the probe. (2) Program hacks where the cause is outside batch 39 and a workaround on record or a plain rewrite passes it (walls 1, 3, 4, 6, 8, 9); tree hacks where the hack is at the cause (walls 2, 5, 7). (3) R-1173 attempted and left after two forms, since C5 passes it in its own text.
- **For FACTS.**
  - The Fable C5's training step (`step` on one document, `adam`, the next `step`) runs compiled against the one library and prints walk's values to the last digit, on `690f0eaa69` with the hacks of `rehearsal-40.patch` and `c5-programs.patch`. Limits: the driver `C5Step`, not the quick check; batch 1; one thread; one run. Without them it stops at batch 39's walls and at walls 1 to 9. Evidence: section 4's run and its `diff`; no test checks it. Detail: sections 2 to 4.
  - A compiled program against the one library that grows a `List` dies at R-1173 ('NoClassDefFoundError: n#94$RTTIc'), through `ArrayList`'s `primitiveImmutableArray`; walk runs it. Evidence: `programs/ListGrow.fss` on the base's code. Detail: section 3, wall 4.
- **Commands.** The one-library compile and run of the base's code: copy the base build's `default_repository/caches-one` to `<tree>/tmp/old-caches-one`, then `FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base39 <tree>/tmp/old-caches-one compile P.fss` and `… run P`. Per-hack patches: `git diff -U0`, cut at each hack's marker, applied with `git apply --unidiff-zero`.
- **Rules for the skills.** (1) `bin/fortress link P` compiles the library components that `P` imports and that have no jar, and again those whose sources changed: after an edit of `FortressLibrary.fss` it recompiled it, 189 s. (2) Deleting a program's jar before a compile left no jar and exit 0 (R-757's form); touching the source made one. (3) In `javap` of the jars, set `LC_ALL=C.UTF-8`, or the class names' oxford brackets do not match.
- **Questions for the curator.** None.

## 10. Files

- `rehearsal-40.patch`: the scratch tree's whole diff of the original tree. `hack-R-1054.patch`, `hack-R-1169.patch`, `hack-R-1170-R-1234.patch`, `hack-R-1171.patch`, `hack-R-643.patch` (batch 39's walls); `hack-R-1172.patch`, `hack-R-1278.patch`, `hack-R-1279.patch` (walls 2, 5 and 7); `hack-R-1173.patch` (section 6, not passing).
- `c5-programs.patch`: the hacks in C5's `ArrayAlgebra`, `MicroGptData` and `MicroGpt` (walls 1, 3, 4, 6, 8, 9). `c4-programs.patch`: C4's index bounds, `gather`'s bound and `FlatData`'s reader.
- `programs/C5Step.fss` (the driver), `programs/ListGrow.fss` (wall 4 on the base), `programs/WholeAssign.fss` (D2 on the base), `programs/GenMethodRename2.fss` (D1's reduction, which runs).
