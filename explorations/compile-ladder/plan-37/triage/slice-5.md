<!-- The open rows of the gap ledger's sections 8, 9, 10 and 11, "Generators, reductions and ranges", "Arrays, vectors and matrices", "Strings, maps and printing" and "Parallelism, exceptions and control flow", sorted by the size of their fix, for the batch that clears the small defects, 2026-11-29, by the brief `explorations/compile-ladder/plan-37/triage/brief.md`. -->

# Sections 8 to 11 of the gap ledger, sorted by the size of the fix

The four sections hold 104 open rows (`ledger.py section TITLE`, statuses `NEGATIVE-VERIFIED`, `NEGATIVE-BOUNDED`, `CONTESTED`), read at `f9d6b40514`: 25 in section 8, 27 in section 9, 18 in section 10, 34 in section 11. Counts: small 17, medium 29, large 32, decision 15, goes 10, stale 1.

How the classes are used here. `decision` holds the `CONTESTED` rows, the rows whose text names an open question of the curator, and three rows (111, 141, 293) whose behaviour the specification or the api states, so that only a ruling on whether the row is a defect at all moves them. A design limit of the library that no ruling settles and that needs new types or new protocol is `large`. `goes` is used only where the switch-over's library already holds the repair; where the one library has the same gap (rows 82, 514's strided half), the row is not `goes`. Line numbers are those of `f9d6b40514`.

Runs made for this table, under walk on the main tree's build at `f9d6b40514` (`FORTRESS_THREADS=1`), each program the row's own reproducer in a few lines, in the tree's gitignored `tmp/`:

- row 44: `SUM[ u <- seq(n) ] u` over an `array[\Vector[\RR64,2\]\](2)` of `[1.0 2.0]` and `[3.0 4.0]` printed `vector SUM: [0#2][ 4.0 6.0 ]`; over an `array[\Array[\RR64,ZZ32\]\](2)` of `fill(1.0)` and `fill(2.0)` arrays, `array SUM: [0#2][ 3.0 3.0 ]`.
- row 109: `u.pmul(u)` for `u: Matrix[\RR64,2,2\]`: 'Cannot find definition for method pmul given receiver __DefaultMatrix[\RR64,2,2\]'.
- row 111: `for ch <- "abcde" do print(ch) end` printed `abcde`; over the 26 letters, `qrstuvwxyzabcdefghijklmnop`.
- row 141: `|"a b  c".split()|` printed `0 pieces`.
- row 56: `m[0, 0#2]` on a `Matrix[\RR64,2,2\]`: 'Failed to find any matching overload, args = (0: ZZ32,CompactFullParScalarRange)'.
- row 659: `(((0,0)#).every(-1,1)).asDebugString`: 'shouldn't happen: combine2D of non-uniform ranges ...4,3,2,1,0] and [0,1,2,3,4...'. (A bounded `(0,0)#(3,3)` gives `StridedFullRange2D(2,0, 0,2, -1,1)`: the row is about the open range only.)
- row 1022: `a: ZZ32[4] = [27 16 27]` then `println(a[1])` in `run()` printed `16`.
- row 1024: `var t: ZZ32[2] = [5 6]`, then `t := u`: 'Cannot assign to immutable t'.
- row 35: `m^T`: 'Operator postfix ^T is not defined.'

## The table

| row, subject | paths | class | fix; test | checked in the code (small) | row's text |
|---|---|---|---|---|---|
| 39, single-declaration big operator | walk | large | the nullary `BigOperator` protocol against the specification's form: a design | | |
| 40, one nullary big-operator declaration per name | walk | large | follows row 39's protocol | | |
| 42, `except { opr SUM }` a syntax error | both (parser) | medium | add `SUM`/`PROD` (and U+2211, U+220F) to the import `SimpleName` in `parser/Identifier.rats`, and map the name to the declaration that `SUM` names (`BIG +`); none | | |
| 44, `SUM` sealed by `Number` | walk | stale | | | wrong: `opr SUM[\T extends AdditiveGroup[\T\]\]` (`Library/FortressLibrary.fss:3710-3713`); both sums of the run above work |
| 100, `ZeroIndexed` carrier must define `opr[r: Range]` | walk | medium | document the abstract subscript in `DelegatedIndexed`'s comment (`Library/FortressLibrary.fsi`), or give `ZeroIndexed` a body, which needs a generic zero-based view; none | | too wide: the refusal itself is walk's correct check of an uncovered abstract method (P-147); only the documentation is short |
| 101, `BIG CUP` of `Set` and `Map` collide | walk | large | follows row 40's protocol | | |
| 221, a matrix generates all cells (`+/,m`) | walk | large | a rank-aware reduction design | | its APL reproducer no longer runs, as it says |
| 436, empty `SUM` over a user group casts `0` | walk | medium | `HasIdentity` (P-78) in `additiveIdentity`/`multiplicativeIdentity` (`Library/FortressLibrary.fss:3649-3680`); `XXXEmptyGroupSumRungF` | | line numbers old (`:3663`, `:3680` now) |
| 453, prelude range splits at `lo+hi` | compiled | goes | the switch-over (P-38); `XXXSeqMidpointRungO`, `XXXSeqHashBoundsRungO` | | |
| 458, `ANDCOND` of relational predicates not relational | walk | large | one generic `ANDCOND` lacks the element type; the removed overload needs an exclusion the checker refuses | | |
| 479, prelude `IN` on ranges always false | compiled | goes | the one library's `IN` (P-38); `XXXRangeInRungJ` | | |
| 481, prelude range `=` is identity | compiled | goes | the one library's `=`; `XXXRangeEqRungJ` | | |
| 514, no strided range compiled | compiled | goes | the prelude half goes; what remains is row 661; `XXXStridedRangeRungT` | | |
| 522, strided range overflows at construction | walk | medium | three places in `Library/RangeInternals.fss`: `imposeStride` sign before distance, `ScalarRange.check()` divisibility without `l-r`, `StridedFullScalarRange.size` split at zero; `XXXStridedSpanWalk` | | |
| 603, `SimpleMappedSeqIndexed.reverse` is `Indexed`'s | walk | small | declare `getter reverse(): Indexed[\F,I\] = SimpleMappedIndexed[\E,F,I\](g0.reverse, f0)` in `SimpleMappedSeqIndexed`; no `XXX` test | `Library/FortressLibrary.fss:4574-4590` has no `reverse`; its parallel twin `SimpleMappedIndexed` (`:4026`) gets `MappedGenerator`'s (`:4010`); `Indexed.reverse` answers `Indexed[\E,I\]` (`.fsi:1425`), so `g0.reverse` fits; add the getter to the api's object (`.fsi:2564-2577`) too. Changes `tests/RangeDeclarations.fss:58`, which pins `SimpleReversedIndexed(mapped(seq(0,2,4,6)))` | lines old (`:4319` now `:4574`) |
| 609, implicit `:b:c` completed from `b` | walk | medium | complete `:b:c` from the left end of the axis in `narrowToRange`/intersection for `RightScalarRange` (`Library/RangeInternals.fss:848-880`); the function to change is not one place; `XXXSubscriptImplicitStridedRange` | | |
| 659, mixed-sign strided range of rank 2 | walk | large | a new range kind of rank 2 and 3 | | precise: the open `(0,0)#` only |
| 661, one library's strided range is no generator | compiled (one library) | large | the team's subtyping comment on `opr :` (`Library/FortressLibrary.fsi`); a design | | |
| 663, open-parameter tuple dispatch | walk | decision | F-143's reading; `OpenTupleDispatchWalk` | | |
| 674, the api's `(bounds())[r]` advice reads positions | walk | small | rewrite the advice to `self.bounds.narrowToRange(r)` in the two comments; a documentation edit, no test (`tests-writing.md`) | `Library/FortressLibrary.fsi:1446` and `Library/FortressLibrary.fss:2253` hold the advice text. `RangeSubscriptPositions.fss` asserts range-subscript behaviour, which does not change | lines old (`:1336`, `:2022`) |
| 716, empty unwritten reduction at its bound | walk | large | needs static types under walk (P-12) | | |
| 719, comprehension over long `seq` overflows the stack | walk | medium | balance the sequential join or make `CVReduction`'s `cata` iterative (`Library/CovariantCollection.fss:138-149`); none | | |
| 799, `AnyList`'s `addLeft`/`addRight` | walk | decision | review-queue item 188 | | |
| 824, pure list strided subscript at run-time types | walk | small | write `<\|[\E\] self[i] \| i <- r \|>`, as `List.fss:151` does; `XXXPureListStridedSubscriptObjectsWalk` | `Library/PureList.fss:73` is `<\| self[i] \| i <- r \|>` inside `opr [n:Range[\ZZ32\]]` (`:68-75`). `PureListStridedSubscriptWalk` asserts element types that do not change | |
| 1008, reduction at a method's declared type | walk | large | needs static types under walk | | |
| 35, no matrix `^T`, power, norm | walk | medium | three new operators on `Matrix` in `Library/FortressLibrary.fsi`/`.fss`; none | | lines old (`Matrix` at `.fsi:1893`) |
| 49, untyped array literal | walk | medium | compute the join of the element types in `LHSEvaluator.forLValue` and build at it; `XXXArrayLiteralArgRungC` | | |
| 50, array comprehensions | both | large | disambiguator, evaluator and a library big operator | | |
| 53, user ring element in `Vector` | walk | large | the bound `{ Number, MultiplicativeRing }` (F-151) against a ring element: a design | | |
| 54, slices are not `Vector`/`Matrix` | walk | large | view types below `Vector`/`Matrix` | | |
| 56, pair-of-ranges and mixed matrix subscripts commented out | walk | medium | restore the commented blocks in `Array2` after finding why they were commented; none | | confirmed by the run above; lines old |
| 58, bare `RR64` cannot scale a user-element vector | walk | large | a mixed scalar type in the scaling overloads | | |
| 104, literal to runtime-sized array type leaves variable unbound | walk | medium | an arm for `Array[\E,I\]` in `LHSEvaluator.forLValue`'s chain (`interpreter/evaluator/LHSEvaluator.java:211-230`); none | | |
| 106, single-row/column block paste fails extent check | walk | medium | initialize `extentSums` to `-1` in `IUOTuple.finish`, then check the sums at `:139`; the sentinel meets the later sum, and row 107 then shows; none | | |
| 107, non-square block grid transposed | walk | medium | remove the swap in `IndexedArrayWrapper` (`:54`, `:79`) together with the `natParams` swap in `LHSEvaluator.libraryArray` (`:134-139`); none | | |
| 108, matrix unpasting | both (parser) | large | specified as not yet supported | | |
| 109, `Matrix` has no `pmul` | walk | small | add `pmul(v: Matrix[\T,s0,s1\]): Matrix[\T,s0,s1\] = cast[\Matrix[\T,s0,s1\]\](ivmap[\T\](fn (i:(ZZ32,ZZ32),e:T):T => e v.get(i)))` to `trait Matrix`, and its header to the api's `trait Matrix`; dotted only, so no new overload; no test | `Library/FortressLibrary.fss:3112-3128` (`Matrix`'s `+`, `-`, `scale` in `ivmap` form) and `Vector`'s `pmul` at `:2801-2802`; api `Matrix` at `.fsi:1893`, `Vector.pmul` at `.fsi:1781`. No test asserts the error. The count stage checks the new header | lines old (`.fsi:1757-1770`) |
| 169, rank-2 assignment of a vector into a row | walk | medium | an `_[_,_]:=` over an index and a range in `Array2`; none | | |
| 199, APL nested arrays on a flat carrier | walk (explorations) | large | a new carrier for the APL base | | |
| 254, mismatched `DOT` not catchable | walk | large | a failed dispatch as a catchable exception | | |
| 292, rank 3 has no algebra | walk | large | the trade in `Array3`'s comment | | |
| 293, no elementwise `×` on `Vector`/`Matrix` | walk | decision | by design (the exclusions at `.fsi:1647`, `:1759`); a ruling on whether it is a defect | | |
| 294, user carrier loses its type through products | walk | large | `replica` in every allocating operation | | |
| 466, second init of an element ignored | both | medium | make `init0` raise where `init00` answers false without breaking a failed transaction's re-init (`LibraryBuiltin/NativeArray.fss:21-24`, `:31-34`); `ArrayInitOnceWalk` pins today | | class says `(prelude)`, but `NativeArray` is walk's library |
| 729, `array1` at `Number` gives a plain array | walk | decision | PLAN L.worker.1 | | |
| 798, no `ReadableArray2` | walk | medium | add `ReadableArray2` beside `ReadableArray1` (P-88); none | | |
| 808, shifted `Array2` slice reads wrong elements | walk | small | `index(on0 - b0, on1 - b1)` in `SubArray2.subarray`; `XXXArray2ShiftedSlice` | `Library/FortressLibrary.fss:3083` is `(o0', o1') = index(on0 - bo0, on1 - bo1)`, in `SubArray2` (`:3066`); `b0`, `b1` are the object's static parameters. The `Array1.shift` half of the row (a `Col`/`Row`, `:3093`, `:3104`) is what the row says the same fix covers; the worker checks it in the test | line old (`:2828` now `:3083`) |
| 932, raw Java exception on a native array's out-of-bounds subscript | walk | small | subscript through `offset`: `opr [i:ZZ32]:T = self.get(offset(i))` and `self.put(offset(i), v)`, in both objects; no test | `ProjectFortress/LibraryBuiltin/NativeArray.fss:17`, `:19` (`PrimitiveArray`) and `:29` (`PrimImmutableArray`) call `get`/`put` directly; `offset` is `ReadableArray1`'s (`Library/FortressLibrary.fss:2624-2628`), base 0. `PrimImmutableRR64Array` (`:39`) has the same form, which the row does not name. Adds a bounds test to every subscript of these arrays; time the model if the planner cares | |
| 1022, block array literal of wrong size bound | walk | small | after `libraryArray`, refuse where `!outerType.typeMatch(theArray)`, with the message of `BuildEnvironments.forVarDecl4` (`interpreter/evaluator/BuildEnvironments.java:796-806`); `XXXBlockArrayLiteralSize` | `interpreter/evaluator/LHSEvaluator.java:203-205`: `theArray = libraryArray(...)`, then `evaluator.e.putValue(s, theArray)` with no check; confirmed by the run above | line `:204-206` now `:203-205` |
| 1024, `var` array literal in a block bound immutable | walk | small | at the same line, `if (mutable) evaluator.e.putVariable(s, theArray, outerType) else putValue`; `XXXArrayLiteralLocalVar` | `LHSEvaluator.java:205` is `putValue`; `mutable` is read at `:173`; the non-paste arm uses `putVariable` (`:247-250`); confirmed by the run above | |
| 1025, array literal assigned is not built | walk | medium | build the paste at the variable's type in walk's assignment (`Evaluator.forAssignment`/`ALHSEvaluator`); `XXXArrayLiteralAssigned` | | |
| 1105, array literal inside a typed tuple binding | walk | medium | build a paste at an array element type in `Coercions.coerceTuple` (`interpreter/evaluator/values/Coercions.java:317-334`); `XXXTypedTupleArrayLiteralWalk` | | |
| 141, `String.split()` is no tokenizer | walk | decision | the api documents it (`.fsi`); a tokenizer is new api; a ruling on whether the row is a defect | | |
| 321, prelude `toString` recursion | compiled | goes | the prelude's `Object` goes (P-37); `XXXFortToStringRungS` | | |
| 363, `asDebugString` differs between paths | compiled | goes | the prelude's `Object` goes; the one library's `asDebugString` is walk's | | |
| 369, tuple rendered with `,` | both | medium | `","` to `", "` in the five `opr \|\|` on tuples (`Library/FortressLibrary.fss:4680-4688`) and a seven-element arm; the edit is small, but about 32 test files hold tuple strings, unmeasured; `XXXTupleSeparatorRungS`, `XXXTupleSevenRungS` | | lines old (`:4425-4433` now `:4680-4688`) |
| 374, a function value cannot be printed | both | decision | the compiled half turns on `types-vals-vars.tex` against `objects.tex`, as the row says; `XXXFnRenderRungS` | | |
| 607, `FlatString.rangeContains` first occurrence only | walk | small | `BIG ∨ [i ← self.bounds[r]] (self.get(i) = c)`, the curator's choice (`rung-string-slips/JUDGE.md` section 2); no `XXX` test | `Library/FlatString.fss:115` is `self.javaIndexOf(c) ∈ self.bounds[r]`. Changes `tests/StringPieces.fss:74` and `:75`, which pin `false` | line `:117` now `:115` |
| 846, glue gets a non-flat string's type text | walk | medium | flatten in `Util.SS2B`/`S2V` (`interpreter/glue/prim/Util.java:254`, `:286`); `NativeGlueNonFlatStringWalk` pins today | | |
| 857, `char` takes out-of-range code points | walk | decision | which exception to raise, open (the row) | | |
| 872, `Char.asString` past U+FFFF keeps 16 bits | both | small | `new String(Character.toChars(x))` where `Character.isValidCodePoint(x)`, else today's form (row 857 lets `char(-1)` exist); `FChar.getString` likewise; test `CharAsStringSupplementaryWalk` pins today | `nativeHelpers/simpleChar.java:16-19` is `Character.toString((char)x)`, named by walk's `Char.asString` (`LibraryBuiltin/FortressBuiltin.fss:405-407`) and by the prelude's; `interpreter/evaluator/values/FChar.java:100-102` is `String.valueOf((char) val)`. Changes `tests/CharAsStringSupplementaryWalk.fss:6-7` | walk's `asString` is no longer the glue `Char$ToString`: it binds `simpleChar.charToString` |
| 896, `getProperty("")` raises a Java exception | walk | medium | test the name in `stringOps.getProperty` (`nativeHelpers/stringOps.java:81-83`) and answer the default or a library exception; which one is unstated; none | | |
| 904, `System.out` helpers write `?` for non-ASCII | both | medium | one UTF-8 `PrintStream` for `nativeHelpers/simplePrintln.java`, or `stdout.encoding` in the launchers; interleaving with walk's `stdOut` to settle; none | | |
| 912, strings index by 16-bit units | both | large | a string model by code point | | |
| 913, string order by units | both | decision | contested in the row | | |
| 914, `upto`/`beyond` past U+FFFF | both | large | rests on row 912's model; the compiled half goes with the prelude | | |
| 915, `\|\|` with a `Char` past U+FFFF | both | small | `s + new String(Character.toChars(c))` (guarded as row 872) in `nativeConcatenateChar`; compiled half follows row 872's helper; none | `nativeHelpers/simpleConcatenate.java:20-22` is `s + String.valueOf((char) c)`, bound by `flatConcat(self, b:Char)` (`Library/FlatString.fss:94-95`) | its main text cites the glue `FlatString$Concat`; the binding is `nativeConcatenateChar` now, as its last note says |
| 927, `Writer` writes a supplementary `Char` as 16 bits | walk | small | `w.write(new String(Character.toChars(c)))`, guarded as row 872, through `FortressBufferedWriter.write(String)` (`:47`); `XXXWriterCharSupplementaryWalk` | `nativeHelpers/fileOps.java:105-107`: `jbwWriteChar` calls `w.write(c)`, the `int` form (`compiler/runtimeValues/FortressBufferedWriter.java:38-45`) | |
| 931, reader splits a supplementary character | walk | medium | read a second unit after a high surrogate in `jbrRead`/`FortressBufferedReader.read` and answer the code point; `XXXReaderCharSupplementaryWalk` | | |
| 965, prelude `\|\|` with a `Character` first | compiled | goes | P-37; `XXXCharacterBeforeStringConcatenationCompiled` | | |
| 59, unguarded `acc := acc + c` loses updates; reduction variables | both | large | reduction variables are unbuilt | | |
| 82, compiled `spawn` has no methods | compiled | large | the one library's `Thread` natives raise "spawn is not compiled yet" compiled (`RuntimeOwnOperationsCompiled`): compiled spawn is to build | | not `goes`: the one library does not compile it either |
| 111, `for c <- s` is parallel | walk | decision | specified; a ruling on whether the row is a defect | | too strong: five letters now print in order at one thread, the 26 letters rotated (run above) |
| 265, APL frame stack races | walk (explorations) | large | the APL base's design (row 245) | | |
| 322, `atomic`/`try`/`label` as a later argument fails verification | compiled | medium | spill the operand stack before the block in `CodeGen.forAtomicBlock`, `forTry`, `forLabel`; `XXXAtomicBlockLaterArgument` | | |
| 340, `typecase` body with coerced clauses crashes codegen | compiled | large | many shapes of unlike stacks at ASM's `Frame.merge` | | |
| 352, no throws-clause check | both | large | a check in the checker | | |
| 353, no `tryatomic` codegen | compiled | medium | `CodeGen.forTryAtomicExpr` after `forAtomicBlock`; `XXXTryAtomicCodegenRungB` | | |
| 365, `if` of two object types fails verification | compiled | large | the place that returns the joined `Object` uncast is not located | | |
| 460, `typecase` narrowing; binding form | both | decision | PLAN, parked, judge-review.1 | | |
| 463, `__cond`/`__whileCond` missing compiled | compiled | goes | the one library declares both (`Library/FortressLibrary.fss:1270-1275`); `XXXIfGeneratorClause`, `XXXWhileGeneratorClause` | | wrong: its "Fix: declare both in `Library/CompilerLibrary.fss`" breaks "The library route" (P-38) |
| 480, `case` guard of a type variable picks `=` | compiled (one library) | medium | answer a `VarType` through its bounds, a union through all members, an intersection through any, in `isContainsSubtype` (`scala_src/typechecker/impls/Functionals.scala:2079-2086`); the bound lookup in the checker's environment not seen; none | | lines old (`:1396-1402` now `:2079-2086`) |
| 482, extremum `case` not implemented | compiled | large | `TotalOperatorOrder` in neither library, then `CaseExprDesugarer` | | |
| 498, pattern name in a `typecase` clause unbound | both | large | the specification defers patterns to the pattern-matching proposal | | |
| 526, `try` as a later operand fails verification | compiled | medium | as row 322, in `CodeGen.forTry`; `XXXTryOperandRungE` | | |
| 640, forked recursion overflows a worker's stack | compiled | large | stack size per worker, unmeasured frames | | |
| 746, walk's `if` takes a `Maybe` | walk | decision | F-239: a default awaiting the curator's review | | |
| 876, compiled `drandom` depends on schedule | compiled | decision | contested in the row | | |
| 938, a spawned thread that throws never becomes ready | walk | small | in `SpawnTask.compute`, catch the exception, keep it, set `resultIsReady`; `result()` rethrows it, `waitForResult()` returns; no test, and a failing test spins, so the worker writes it to stop by itself | `interpreter/evaluator/tasks/SpawnTask.java:30-39` sets `resultIsReady` only after `functionInvocation` returns; `result()` and `waitForResult()` (`:56-68`) spin on it. The specification's note says deferred exceptions are not yet supported; the row reads it as `val` throwing | |
| 948, compiled `atomic` not atomic against plain writes | compiled | large | the STM's plain-write protocol | | |
| 952, `tryatomic` inside `atomic` is plain code | walk | medium | run the body as a nested transaction in `Evaluator.forTryAtomicExpr` (`:211-214`); `tests/nestedTransactions3.fss` asserts the flattening and changes | | |
| 953, prelude `ZZ32Vector` outside the transaction | compiled | goes | the prelude goes; P-169 for P-84's unboxed stores | | |
| 982, prelude reductions do not fork | compiled | goes | the analyzer's test of the prelude's paths goes with the files | | |
| 983, a task captures numeral coercion parameters | compiled | medium | filter static-parameter names out of `FreeVariables.forId` (`compiler/codegen/FreeVariables.java:98`); none | | |
| 984, nested compiled `atomic` against an outer write | compiled | large | the STM's write-set validation | | |
| 985, walk's nested `atomic` reads not kept | walk | large | transfer a nested transaction's reads to its parent in `ValueNode` | | |
| 987, parallelism analyzer counts by declaration order | compiled | decision | the row's open question, the curator's | | |
| 1040, a `catch Exception` takes an exit | walk | medium | drop the `LabelException` arm of `Evaluator.forTry` (`interpreter/evaluator/Evaluator.java:1453-1456`) for an exit to a live label; row 1041's walk behaviour rests on that arm; `XXXExitThroughCatchWalk` | | |
| 1041, exit after its label completed | both | decision | contested in the row | | |
| 1042, which evaluation of a label an exit leaves | both | decision | contested in the row | | |
| 1065, `(first, ZZ32)` binds the whole selector | walk | small | the same fix as row 1068 | in `Evaluator.forTypecase` (`Evaluator.java:1517-1569`), `ids.size() == 1` (`:1532`) binds the one name to the whole value, which is this row's cause. Changes `tests/TypecaseTupleArmMixedBinderWalk.fss`, which pins today | wrong: "where walk's `Evaluator.forTypecase` binds it is not traced": it is the single-name branch at `:1532-1541` |
| 1068, type-only element in a tuple pattern | walk | small | in `forTypecase`, where the pattern is a tuple of several bindings and the value an `FTuple`, bind each `PlainPattern` to the element at its position and skip each `TypePattern`; `XXXTypecaseTypeOnlyElementWalk` | `Evaluator.java:1530-1563`: `collectIds` (`:1480-1495`) drops positions; one name takes the whole value (`:1532-1541`), several pair from the first (`:1543-1560`). `getType` (`:1497-1515`) already walks the bindings by position | line `:1530-1551` still right |
| 1110, `exit` out of `tryatomic` wrapped | walk | small | add `catch (RuntimeException re) { throw re; }` before `catch (Exception e)` in `forTryAtomicExpr`, as `forAtomicExpr` has (`:196-198`); `XXXExitOutOfTryAtomicWalk` | `interpreter/evaluator/Evaluator.java:229-231` is `catch (Exception e) { throw new RuntimeException(e); }` after the `AbortedException` arm (`:224-228`) | |
| 1111, exception out of `tryatomic` wrapped | walk | small | the same edit as row 1110; `XXXThrowOutOfTryAtomicWalk` | the same lines | |

## The `small` rows by the file that their fix edits

- `Library/FortressLibrary.fss` and `.fsi`: 603 (`SimpleMappedSeqIndexed.reverse`), 109 (`Matrix.pmul`), 674 (the advice comment, both files), 808 (`SubArray2.subarray`, `.fss` only).
- `Library/PureList.fss`: 824.
- `Library/FlatString.fss`: 607.
- `ProjectFortress/LibraryBuiltin/NativeArray.fss`: 932.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java`: 1022, 1024 (one place, `:203-205`).
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/Evaluator.java`: 1065 and 1068 (`forTypecase`, one fix); 1110 and 1111 (`forTryAtomicExpr`, one edit).
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/tasks/SpawnTask.java`: 938.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleChar.java` and `interpreter/evaluator/values/FChar.java`: 872.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleConcatenate.java`: 915.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/fileOps.java`: 927.

A native edit (872, 915, 927) is a Java edit that both paths run: test it on both (`compiler.md`, "Natives").

## The `stale` rows

- 44: `opr SUM` is `[\T extends AdditiveGroup[\T\]\]` (`Library/FortressLibrary.fss:3710-3713`), no longer `[\T extends Number\]`; under walk at `f9d6b40514` a `SUM` over an array of `Vector[\RR64,2\]` printed `[0#2][ 4.0 6.0 ]` and over an array of `Array[\RR64,ZZ32\]` printed `[0#2][ 3.0 3.0 ]` (runs above). Its reproducer `explorations/apl/rung-1/r14_nested.fss` uses `fill` with a function, which `tabulate` replaced (row 221).

## The rows whose text is wrong or too wide

- 44: its cause is gone (stale, above).
- 100: too wide: walk's refusal is the correct check of an uncovered abstract method; only `DelegatedIndexed`'s documentation is short.
- 111: "at one thread it silently prints the string backwards": `"abcde"` now prints in order at one thread; 26 letters print rotated.
- 463: its "Fix: declare both in `Library/CompilerLibrary.fss`" goes against "The library route" (P-38); the one library already declares both.
- 466: its class says `(prelude)`; `NativeArray` is walk's library.
- 872: it names walk's glue `Char$ToString` for `asString`; walk's `Char.asString` binds `simpleChar.charToString` (`LibraryBuiltin/FortressBuiltin.fss:405-407`).
- 915: its main text names the glue `FlatString$Concat`; the binding is `simpleConcatenate.nativeConcatenateChar` (`Library/FlatString.fss:94-95`), as its last note says.
- 1065: "where walk's `Evaluator.forTypecase` binds it is not traced": the single-name branch at `Evaluator.java:1532-1541` binds it.
- 82: it reads as a prelude gap, but the one library's `Thread` does not compile either, so the switch-over does not close it.
- Old line numbers, the code unchanged: 109, 369, 436, 480, 603, 607, 674, 808, 1022, 35.
