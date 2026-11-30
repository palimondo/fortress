<!-- Whether leaving out the bounds check of the native arrays' subscripts was part of the team's performance story, what the check that `b465ba04a` put back (gap-ledger row 932) costs on each path and in microGPT's two programs, and the ways to the library's error without a double check, with a recommendation, written 2026-11-30 for the curator's question on that commit. -->
<!-- Read at `main` `0709a71d63` (no source cited here changed by `014c211ce0`, the head when written), whose build (`ProjectFortress/build/implementation.stamp`, 02:59) and one-library jars (`default_repository/caches-one/bytecode_cache/`, 02:10, after the fix's sources at 02:00) hold `b465ba04a`. Runs: two small programs compiled with `FORTRESS_LIBRARY=one` against a private copy of `caches-one`, and the same two against a second private copy into which a scratch copy of `NativeArray.fss` with the team's four subscript lines was compiled; one run with C2's inlining log; `javap` of both `NativeArray.jar`s and of the probe's jar. Both programs are in appendix A. No tracked file was changed; no build, suite or gate was run. Machine: 4 CPUs, Intel Xeon @ 2.10 GHz (2100 MHz), OpenJDK 25.0.4.1, `FORTRESS_THREADS=1`, `-Xmx4g -Xss64m`; other batches' suites were running throughout, load average 3.86 at the one-run pair and 25 to 27 at the alternating runs, so every time below is under load. -->

# The native arrays' bounds check: the team's intent, its cost, and the ways

## 1. The question, and the short answer

The curator asked, of `b465ba04a`: "Wasn't leaving the bounds check [out] an important part of the performance story, because access patterns could or should be proven once, statically, using the type's `nat` dimensions?"

- **The team did not leave the check out for speed, by any record.** From 2007 to October 2011 the three native arrays inherited the library's checked subscript. Guy Steele added the unchecked subscripts on 2011-10-04, in a commit that redid the desugaring of subscripts and assignments and says nothing of bounds or speed (`fc1937ae0b`). At that time `NativeArray` was a native component that only walk ran: the compiled path had no arrays but its `ZZ32Vector` and `StringVector`.
- **The curator's idea is the team's design, but in another place.** Since 2008 the team's array library checks the subscript of every array through `ReadableArray`'s `opr[i:I]:E = get(offset(i))`, the native arrays' too until 2011, and documents `get` and `put` as "0-based non-bounds-checked indexing". The library itself calls `get` and `put` wherever the index is in bounds by construction: in its generators over the array's own indices, and where shared `nat` sizes prove it, as in `Vector`'s `+`, `-`, `pmul` and `dot` and `Matrix`'s product. The specification states the same split for its lowest-level sequence: a run-time `IndexOutOfBounds` for a run-time index, a static check for a static one (`Specification/advanced-lib/binary.tex:236-243`).
- **The fix costs microGPT nothing in its steps.** Every array in microGPT's hot loops is a `Vector`, a `Matrix` or a view of one, whose subscript was always checked and never reaches the changed lines. The changed lines run only at load, about 18,600 times a run. In a compiled loop of reads of a native array, C2 inlines the whole check, and the checked and unchecked forms differ by less than the noise of a shared machine.
- **Recommendation: keep the fix as it landed** (section 5). Way 1, the team's unchecked subscript with the JVM's error turned into the library's error, would also be right and would save a few compares. But the double check it removes is the same one that every `Vector` and `Matrix` pays. If the double check matters, the remedy is the JIT, once the code generator unboxes integers and counts loops, or the library's own `get` idiom (section 4.2), not a change in `NativeArray.fss`.

## 2. The team's intent

### 2.1 The history of the three subscripts

The file began as `ProjectFortress/test_library_native/NativeArray.fss` (Jan-Willem Maessen, 2007), and moved to `ProjectFortress/LibraryBuiltin/` in `1d2680d4d4` (2008-03-24). Two cautions about the history:

- `git log --follow -p` of the file up to `a874948ac` lists 164 commits, most of them adding the whole file again, because the conversion cut the parent links (`references/records.md`, "The repository's history").
- The versions were therefore found by comparing blob hashes commit by commit.

Seven distinct blobs exist. Only the last one, `472715e766`, brought in by `fc1937ae0b` and kept to `a874948ac`, has a subscript of its own:

    $ for c in 1d2680d4d4 f8ea508e23 3538182134 fdb5300356 e5c78b3c57 2f8b4331ad fc1937ae0b; do \
        echo "=== $c $(git show -s --format='%ad %an %s' --date=short $c | cut -c1-300)"; \
        git show $c:ProjectFortress/LibraryBuiltin/NativeArray.fss | grep -n 'opr \['; done
    === 1d2680d4d4 2008-03-24 jmaessen Massive library reorganization: ...
    === f8ea508e23 2008-05-16 jmaessen Fiddled a little bit with array implementations to avoid CAS ...
    (four more headers, to 2f8b4331ad 2011-02-02 chf Updated Copyright notices; no line under any of the six)
    === fc1937ae0b 2011-10-04 Guy Steele Completely redid assignment and subscripting desugaring; ...
    19:  opr [i:ZZ32]:T = self.get(i)
    22:  opr [i:ZZ32] := (v:T) : () = self.put(i,v)
    33:  opr [i:ZZ32]:T = self.get(i)
    44:  opr [i:ZZ32]:RR64 = self.get(i)

The 2007 versions have no subscript either (`9645d6c054` to `304de7811b`, under `test_library_native/`), so the three arrays inherited `ReadableArray`'s `opr[i:I]:E = get(offset(i))` and `Array`'s `opr[i:I]:=(v:E):() = put(offset(i),v)`. The checked forms are in the library at `1d2680d4d4` (2008-03-24, line 1023) and at `a874948ac` (`Library/FortressLibrary.fss:1817`, `:1889`). Maessen's commit messages of that time are about checking and simplicity: "Made PrimitiveArray always 0-based (big simplifications!)" (`14fbc5ebaa`, 2007-10-09), and "As with ordinary arrays, we check for repeated initialization, and for access to uninitialized elements, signaling an error in both cases" (`eee07d7d53`, 2007-11-15).

`fc1937ae0b`'s message reads, in full: "Completely redid assignment and subscripting desugaring; they now occur after disambiguation but before type checking. This required changing the expected results for a few tests." Its diff renames walk's subscript method from `"[]"` to `"_[_]"` and its assignment from `"[]="` to `"_[_]:="` (`interpreter/evaluator/Evaluator.java` and `LHSEvaluator.java` in that commit), and adds the four lines above beside the glue bindings. It adds no comment to `NativeArray.fss`. The same commit adds the `PREFIX_SUM` block "related to arrays and the MCKPE benchmark", over `Array[\ZZ32,ZZ32\]`, which the team's `array1` built as a `Vector` at a number type (`git show a874948ac:Library/FortressLibrary.fss`, lines 2240-2243), whose subscript stayed checked. The commit does not say why the native objects needed their own subscripts. I did not run the team's tree to see whether the inherited subscript still dispatched on a native object after the rename. So the reason is not established, and nothing in the commit points to speed.

What the unchecked subscript did in the team's walk: `get` was the glue `PrimitiveArray$get` over an `AtomicArray`, `(FValue) v.get(i)` (`git show a874948ac:ProjectFortress/src/com/sun/fortress/interpreter/glue/prim/PrimitiveArray.java`), which indexes a Java array (`interpreter/evaluator/transactions/AtomicArray.java:48-53`). An index out of bounds was therefore Java's `ArrayIndexOutOfBoundsException`, the defect of row 932.

### 2.2 The design of the team's array library

The api and the component state the split in the team's own words, both at `a874948ac` and today:

- `ReadableArray`: `opr[i:I]:E = get(offset(i))` (`Library/FortressLibrary.fss:2384`; team `:1817`). `(** 0-based non-bounds-checked indexing **) get(i:I): E` (`:2396`; api `Library/FortressLibrary.fsi:1561`). `(** Convert from base()-based indexing to 0-based indexing, performing bounds checking. **) offset(i:I): I` (`:2400-2402`; api `:1565-1567`).
- `Array`: `(** 0-based non-bounds-checked indexing **) put(i:I, e:E)`, and `opr[i:I]:=(v:E):() = put(offset(i),v)` (`:2455-2457`).
- `ReadableArray1`: `(* Offset converts from b0 indexing to 0 indexing, bounds checking en route *)`. Its body is `r = i - b0; if NOT (0 <= r < s0) then oops(1, b0, s0, i) end; r` (`:2622-2628`; team `:2035-2040`). `oops` calls `fail`, which raises `FailCalled` (`:2139-2142`, `:54-57`).
- `Array3`: "And get and put are 0-indexed without bounds checks." (`:3368`; api `:1984`).

The library calls the unchecked pair wherever the index is in bounds by construction. Two kinds of site:

- **The array's own indices.** `indexValuePairs` and `generator` map `get` over `zeroIndices()` (`:2375-2378`), and `generate` and `seq` go through `generator` (`:2392-2394`). `tabulate`, `fill` and `assign` call `init0` and `put` over `zeroIndices()` (`:2568-2583`). `Array1`'s `copy`, `freeze`, `map` and `ivmap` call `get(i-b0)` over the replica's `tabulate` (`:2723-2734`).
- **Shared `nat` sizes.** `Vector[\T,s0\]`'s `+`, `-` and `pmul` call `v.get(i)` on the other operand `v: Vector[\T,s0\]`, whose type has the same `s0`. Its `dot` does the same over `self.indexValuePairs` (`:2795-2804`; team `:2193-2201`). `Matrix`'s `+`, `-` and `pmul` do the same (`:3123-3130`; team `:2501-2503`). `mul[\nat s2\](other: Matrix[\T,s1,s2\])` reads `get(a,b) other.get(b,c)` and writes `res.put(...)`, the shared `s1` proving both (`:3131-3165`; team `:2511`, `:2529`).

The higher arrays hold a native array and read it through `get`, never through its subscript:

- `__DefaultVector`: `get(i) = mem.get(i)` (`:2807-2813`).
- `__DefaultArray2` and `__DefaultMatrix`: `mem.get(i s1 + j)` (`:3030-3036`, `:3204-3210`).
- `__DefaultArray3`: `mem.get(ofs(t))` (`:3434-3442`).
- `__SimpleSubArray1`: `arr.get(index(i))` (`:2754-2760`).
- `List`'s `ArrayList`: `underlying.get(...)` (`Library/List.fss:259-309`).

So in the team's design the check sits in the subscript, `opr[]`, and the proof sits in the library's choice of `get`, made by hand where the index comes from the array's own range or from a size the types share. That is the curator's "proven once, statically, from the `nat` dimensions", done by the library's authors and not by a compiler pass. No compiler pass for it is in the tree: `grep -rli 'bounds check\|range check' ProjectFortress/src/com/sun/fortress/compiler ProjectFortress/src/com/sun/fortress/scala_src` finds only a numeral's range, in `CoercionOracle.scala:695` (section 4.2).

### 2.3 The team's one compiled array

The compiled path of 2011-2012 had no `Array` (row 305). Its only arrays were the prelude's `ZZ32Vector` and `StringVector`, added by Christine Flood and Guy Steele for the knapsack and MCKPE work (`explorations/compiler-probes/vectors/vectors.md` §5). `ZZ32Vector`'s `opr[i:ZZ32]: ZZ32 = getValue(i)` is a Java helper over `val[i-lower_x]` (`git show a874948ac:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`, the trait at line 1021; `FZZ32Vector.java:64-68`), which the class's own comment calls "kind of a kludge" (`:14`).

So that stop-gap left the checking to the JVM. By reading, and not run, its 2-D form `val[(i-lower_x)*dim_y + (j-lower_y)]` does not check a column on its own, so a column past the end reads the next row's element without any error. The switch-over deletes the prelude (`references/compiler.md`), so this is no model for the one library's arrays.

### 2.4 What the specification says

- **For arrays, the specification says nothing about an index out of bounds.** Section "Array Expressions" says how an array is indexed and that "By default, arrays are indexed from 0" (`Specification/basic/expressions/aggregate.tex:142-146`), and nothing more. No `.tex` file outside the two below names `IndexOutOfBounds`, or says "out of bounds" or "bounds check" (`grep -rn -i 'out of bounds\|IndexOutOfBounds\|bounds check' Specification --include=*.tex`).
- **The lowest-level sequence**, `LinearSequence` in "Memory Sequences and Binary Words", is in the part that opens with the note "The APIs in this part may not be correct; they are not tested" (`Specification/advanced-lib/advanced-lib.tex:15`). It reads: "Subscripting returns element j of this linear sequence. Indexing is zero-origin; an IndexOutOfBounds is thrown unless 0≤j<n, where n is the length of the linear sequence. If the subscript is a static expression, then its validity is checked statically, and no exception will occur at run time." (`Specification/advanced-lib/binary.tex:236-243`). The two overloads it documents are `opr [j: IndexInt]: T throws { IndexOutOfBounds }` and `opr [\nat k\] [j: IntegerStatic[\k\]]: T where { k < n }` (`:236-237`). The range subscript, `update` and `HeapSequence` say the same (`:250-260`, `:267-275`, `:295-298`, `:309-333`).
- **The FAQ** asks "how to take advantage of the static bounds checking offered by the language", and answers with a wiki URL (`Specification/appendices/FAQ.tex:55-57`) that the record has not read (`explorations/coordinator/map/design-intent-sources.md:149`).

So the specification's rule is the team's split again: a check at run time for an index known only at run time, and a static proof, with no run-time check, only for a static subscript. It names `IndexOutOfBounds` as the exception. The library's arrays raise `FailCalled` through `oops`, while its strings and ranges raise `IndexOutOfBounds` (`Library/FortressLibrary.fss:4630-4638`, `Library/RangeInternals.fss:135-173`; P-52). The fix follows the arrays. No decision says which an array should raise (question 2, section 6).

The papers under `Papers/` and the map's notes say nothing of array bounds: `grep -rli 'bounds check\|array bounds\|out of bounds\|IndexOutOfBounds' Papers research explorations/coordinator/map` prints nothing. The only line on sizes is the map's: "Value-level type parameters exist so that sizes live in types" (`design-intent-sources.md:101`, citing `Specification/preliminaries/intro/nutshell.tex:85-86`).

## 3. What the fix costs, by path

### 3.1 Which subscripts go through the changed lines

The changed lines are `NativeArray.fss:17` and `:19` (`PrimitiveArray`'s read and write), `:29` (`PrimImmutableArray`'s read) and `:39` (`PrimImmutableRR64Array`'s read). A subscript reaches them only where the value subscripted is one of the three objects:

| Value | Made by | Its subscript | Changed? |
|---|---|---|---|
| 1-D array of a non-number type | `array[\E\](n)`, `array1[\E,n\]()` (`FortressLibrary.fss:2490`, `:2845-2856`, the `else` arm), `primitiveArray` (`:2544-2546`) | `PrimitiveArray`'s own | yes |
| 1-D immutable array, any type | `immutableArray[\E\](n)`, `immutableArray1` (`:2507-2520`, `:2860-2861`), `primitiveImmutableArray` (`:2548-2551`) | `PrimImmutableArray`'s own | yes |
| a varargs parameter | `__immutableFactory1` (`:2832-2838`), through `immutableArray1` | `PrimImmutableArray`'s own | yes, at `xs[i]`; a generator over it calls `get` |
| `PrimImmutableRR64Array` | no factory chooses it (F-333) | its own | yes |
| `Vector` (1-D, the eight number types) | `array1` at a number type, `vector` (`:2845-2856`, `:2864`) | `ReadableArray`'s, `get(offset(i))` (`:2384`), then `mem.get` | no: checked since 2008 |
| `Matrix`, `Array2` of any type | `array2`, `matrix`, `array[\E\](x,y)` (`:3241-3263`) | `ReadableArray`'s, then `mem.get(i s1 + j)` | no |
| `Array3` | `array3` | the same, then `mem.get(ofs(t))` | no |
| a slice, `a[r]`, `subarray` | `__SimpleSubArray1`, `__ImmutableSubArray1` (`:2754-2781`) | `ReadableArray`'s, then `arr.get(index(i))` | no |
| a program's own view (`PView`, `RowView`, ...) | extends `Vector` or `Matrix` | `ReadableArray`'s, then the view's `get` | no |

The rule is the same for every higher array. It pays its own `offset` once, and the JVM's check below it, and never the native subscript's check, because it calls the native array's `get`.

Counted per access after the fix:

- **A native array's read** is checked twice: Fortress's `offset`, then the JVM's check in `VarHandle.getVolatile` (`FortressArrayStore.java:47`, which the stack in 3.3 shows is `Preconditions.checkIndex`). Before the fix it was checked once.
- **A native array's write** is checked three times: `offset`, then `FortressArrayStore.checkIndex` (`:40-43`, `:53`), then the VarHandle's own check. Before the fix it was checked twice.
- **A `Vector`'s read and write** pay two and three today, and paid the same before. The fix did not touch them.

### 3.2 microGPT's reads and writes

Every array of the two programs' steps is a `Vector` or `Matrix` of `RR64` or `ZZ32`, or a view of one:

- the constructors `vec`, `zeros`, `keys` and `mat`, `array[\RR64\](...)` and `array[\ZZ32\](...)` (`explorations/run-c4/src/FlatArrays.fss:14-17`; `explorations/apl/mg/FlatArrays2.fss:12-15`);
- the corpus's `tokm` and `len` (`run-c4/src/FlatData.fss:121-123`; `apl/mg/FlatData2.fss:124-126`).

So no read or write of either step reaches a changed line. The hot sites by kind:

| Kind | Sites | Path | Check |
|---|---|---|---|
| a subscript of a vector or matrix inside a closure | `e b[i]`, `e / b[i]` (`FlatArrays.fss:25-26`; `FlatArrays2.fss:22-31`); `d[i]` in `Diag` (`FlatArrays.fss:37`, `:42`); `m[i,j]` in rank-3 `+` (`:136`); `m[ks[i], j]`, `ks[i]`, `m[i, ks[i]]` (`:171-178`); `out[off + i nc + j] := m[i,j]` (`:185`); `tokm[b[r DIV blk], ...]`, `len[...]` (`FlatData.fss:106-117`); `AplMg.fss:14-33` | `ReadableArray`'s subscript | Fortress `offset` + JVM, as before the fix |
| a generator or reduction | `map`, `ivmap`, `tabulate`, `fill`, `assign` (the row lift's `row(out, i).assign(...)`, `FlatArrays.fss:145`), `DOT`/`dot`, the matrix product `mul`, `SUM [m <- ms]`, `seq(ms)` (`:181-183`), `BIG MAX`, `∑` | `get`/`put`/`init0` over the array's own indices | JVM only |
| a native array's subscript | `out[i] := g.readLine()` in `readLines` (`FlatData.fss:77`; `FlatData2.fss:80`); `names[d]` in `loadCorpus` (`FlatData.fss:122-123`; `FlatData2.fss:125-126`) | the changed lines | Fortress `offset` + JVM, new |

The last row runs once a run, at load. `readLines` writes one element a line: 2,000 lines of the corpus and 214 lines of the nine weight files (`wc -l explorations/apl/reference/dzaima/docs.txt explorations/apl/reference/dzaima/w/*.txt`: 2000 and 214). `loadCorpus` reads `names[d]` once a document for the inner range, once a character in the body, and once a document in `keys`. The corpus has 14,349 bytes, 12,349 of them characters, so the reads number about 2,000 + 12,349 + 2,000. That makes about 2,200 writes and 16,300 reads a run go through the fix's check, and none in a step. `loadParams` reads `readLines`'s result with `seq(...)`, a generator, so through `get` (`FlatData.fss:97`).

Under walk the cost does not count (P-29). On the compiled path neither program runs yet (3.5).

### 3.3 What a subscript compiles to, before and after

The fixed `NativeArray.jar` (the one library's, in `default_repository/caches-one`) and one compiled from a scratch copy with the team's four lines differ, in `javap -c -p` of `PrimitiveArray⟦T,s0⟧`, only in the bodies of `_[_]♙` and `_[_]:=♙`. The constant-pool numbers, and the order in which the generated dispatch method for `_[_](Any)` tests its arguments' types, also differ. The two bodies, with the class names shortened:

```
// after (b465ba04a): opr [i:ZZ32]:T = self.get(offset(i))
public T \=_\{_\}♙(FZZ32);
   0: aload_0
   1: aload_0
   2: aload_1
   3: invokevirtual offset:(FZZ32)FZZ32
   6: invokevirtual get:(FZZ32)LT;
   9: areturn
// before (the team's): opr [i:ZZ32]:T = self.get(i)
public T \=_\{_\}♙(FZZ32);
   0: aload_0
   1: aload_1
   2: invokevirtual get:(FZZ32)LT;
   5: areturn
```

The write is the same with `put`. `offset` is `ReadableArray1⟦T,0,s0⟧$DefaultTraitMethods.offset`, an 86-byte body over boxed `ZZ32`. The arrays primer lists it layer by layer (`explorations/reviews/arrays-primer-2026-11-17.md` §7, layer 3): `-`, `<=`, `<`, `AND` and `NOT`, with `b0` and `s0` written in as constants, and four new boxes. Below `get`, both forms run the same frames down to the store. A compiled out-of-bounds read with the team's form shows the frames, in `BoundsErr` (appendix A) compiled against the scratch copy:

```
Caused by: java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 2
    at jdk.internal.util.Preconditions.checkIndex(Preconditions.java:302)
    at java.lang.invoke.VarHandleReferences$Array.getVolatile(VarHandleReferences.java:604)
    at com.sun.fortress.compiler.runtimeValues.FortressArrayStore.get(FortressArrayStore.java:47)
    at com.sun.fortress.nativeHelpers.arrayOps.get(arrayOps.java:20)
    ...
    at NativeArray$\=PrimitiveArray?...FBoolean,2?.\=_\{_\}?(.../old/NativeArray.fss:17)
    at BoundsErr.run(.../old/BoundsErr.fss:14)
```

Run against the fixed jars, the same program prints:

```
FAIL: Index of dimension 1 out of bounds; got 5 which is not in 0#2
native a[5]: FailCalled
FAIL: Index of dimension 1 out of bounds; got 5 which is not in 0#2
native a[5] := true: FailCalled
FAIL: Index of dimension 1 out of bounds; got 5 which is not in 0#2
vector v[5]: FailCalled
REACHED
```

The run then dies at its last line, `a.get(5)`, with the Java exception above, which no `catch` sees. Row 932 says "under walk", but the team's lines end a compiled run in the same way, and the fix repairs both paths. No compiled test holds this (section 6, "For FACTS").

**What C2 makes of it.** One run of `BoundsProbe` with `-XX:+UnlockDiagnosticVMOptions -XX:+PrintCompilation -XX:+PrintInlining` shows the tier-4 compile of the native read loop's body, `BoundsProbe$fn@15.apply`. Every call of the check, and every call of the read below it, is marked "inline (hot)":

- the check: `_[_]`, `_[_]♙`, both `offset` frames, `FortressLibrary::-` with `simpleIntArith.intOverflowingSub`, `<=` and `<` (mangled `\^=` and `\^` in the log) with `simpleIntArith.intLT`, `AND`, `prefix NOT`, and each `FZZ32.make` with its constructors down to `Object::<init>`;
- the read: `get`, `get♙`, `JavaArrayStore`'s springboard, the wrapper, `arrayOps.get` and `FortressArrayStore.get` with `getVolatile`, down to `Preconditions::checkIndex (intrinsic)`.

The range's `loop♙`, in its own tier-4 compiles, then inlines that body. So the check's temporary boxes are candidates for escape analysis (F-301), and both checks end up as compares in one compiled loop. The range keeps its index in a mutable cell (primer §8; row 641), so the loop has no `int` induction variable. By my reading of HotSpot, which this run does not test, C2's elimination of range checks, which needs one, does not apply: each element pays both compares. I did not read the assembly.

### 3.4 The measurement

`BoundsProbe` (appendix A) is one program that times, in one JVM, over 4096 elements × 1000 repetitions each:

- a native `Array1[\Boolean,0,4096\]` read by `a[i]`, the fixed line, beside `a.get(i)`, the call the team's line made;
- the same array written by `a[i] := true` beside `a.put(i, true)`;
- a `Vector` read by `v[i]` beside `v.get(i)`; the fix did not change these.

Each pair runs in one order in even rounds and the other in odd rounds, for 12 rounds. The loop bodies call exactly those interface methods (`javap` of the probe's closures: `Array1⟦FBoolean,0,4096⟧._[_]` against `.get`, and `_[_]:=` against `.put`).

The one-run pair, at load 3.86 (machine in the header):

```
$ FORTRESS_LIBRARY=one FORTRESS_CACHES=<private copy of caches-one> bin/fortress run BoundsProbe
round 6 sub-first: native a[i] 61858 us, a.get(i) 62419 us, a[i] := x 93375 us, a.put(i,x) 89720 us, vector v[i] 83739 us, v.get(i) 81705 us
round 7 get-first: native a[i] 89345 us, a.get(i) 59509 us, a[i] := x 121958 us, a.put(i,x) 108424 us, vector v[i] 105411 us, v.get(i) 117523 us
round 8 sub-first: native a[i] 57052 us, a.get(i) 62643 us, a[i] := x 94266 us, a.put(i,x) 110179 us, vector v[i] 88077 us, v.get(i) 86625 us
```

Over rounds 2 to 11, per element:

| | median | fastest round |
|---|---|---|
| native `a[i]` (checked) | 19.3 ns | 57.1 ms |
| native `a.get(i)` (unchecked) | 15.6 ns | 59.0 ms |
| native `a[i] := x` | 24.9 ns | 71.0 ms |
| native `a.put(i, x)` | 27.4 ns | 89.7 ms |
| vector `v[i]` | 21.6 ns | 82.6 ms |
| vector `v.get(i)` | 28.0 ns | 81.7 ms |

The spread within one form, 57 to 100 ms for `a[i]`, is ten times any difference between the forms. The checked write is faster than the unchecked one by the median, and the checked vector read is faster than its `get`. These differences are noise, not a cost of the check, and by its fastest round the checked read is the quicker.

The same program then ran four times, alternating the fixed jar and the team's form compiled into a second private caches folder. The load was 25 to 27 on 4 CPUs, from other batches' suites, so the result is only an order of magnitude. The medians of rounds 2 to 11 were:

```
new native a[i] 17.9 | a.get(i) 16.4 | a[i] := x 25.3 | a.put(i,x) 24.4 ns/elt
old native a[i] 18.6 | a.get(i) 16.0 | a[i] := x 22.2 | a.put(i,x) 22.9 ns/elt
new native a[i] 21.2 | a.get(i) 18.7 | a[i] := x 24.8 | a.put(i,x) 24.8 ns/elt
old native a[i] 14.0 | a.get(i) 14.9 | a[i] := x 20.9 | a.put(i,x) 24.0 ns/elt
```

**What this shows.** On today's compiled path, a read or write of a native array costs 15 to 25 ns. That is 30 to 50 cycles at 2.1 GHz, against about 1 ns for a `double[]` loop in Java (F-358). The fix's check is inside that and below this machine's noise. The rest of the time is the boxed accumulator in its cell, the transaction checks on every access to a mutable variable (row 641), and the closure per index (primer §9). One more cause of noise: all four loops share the range's `loop♙`, which C2 compiles with whichever closure its type profile holds, and deoptimises for the others ("made not entrant: uncommon trap" in the log). So the pair cannot resolve a few nanoseconds.

### 3.5 What cannot be measured yet, and why

- **microGPT compiled.** Both programs size their arrays at run time through `reflect` (`FlatArrays.fss:14-17` → `array[\RR64\](n)` → `__arr1(..., reflect(x))`, `FortressLibrary.fss:2490`, `:2497-2498`), which runs only under walk, also after the switch-over (`references/revival-changes.md`, "A size known only at run time comes from `reflect`"). And the checker stopped C4 "mostly on its arrays without sizes" (primer §9).
- **The check once integers are unboxed.** Unboxing is decision B (P-85), and no code generator unboxes yet (F-11). With unboxed `ZZ32`, `offset` would be two compares against a constant `s0`, beside the JVM's `checkIndex`. Whether C2 then merges or hoists them depends on the range's loop becoming a counted `int` loop. Nothing runs in that form today.
- **A clean timing.** Other batches' suites ran throughout. A pair at low load would narrow the bound, not change the conclusion that the check is a small part of a 15-25 ns access.

## 4. The ways to the right error without the double check

### 4.1 Way 1: the team's unchecked subscript, with the JVM's error turned into the library's

**What it changes.**

- **`NativeArray.fss`.** Lines 17, 19, 29 and 39 go back to `self.get(i)` and `self.put(i,v)`.
- **The compiled path.** The helpers of `nativeHelpers/arrayOps.java:19-41` (`get`, `put`, `init`, `getRR64`, `initRR64`) raise the library's error when the index is outside the store. A helper can already raise `FailCalled` with a message: `Utility.makeFortressException("FailCalled", msg)` builds it through the object's constructor over the library's `String` (`compiler/runtimeValues/Utility.java:58-84`), as `nativeHelpers/runtime.java:52-62` does for `spawn`. The helper composes the library's message, "Index of dimension 1 out of bounds; got i which is not in 0#n", from the index and the store's length, which for the three base-0 arrays equal the array's own bounds.
- **The compiled read inside `atomic`.** `FortressArrayStore.get` would need the `checkIndex` that `put` and `init` have (`FortressArrayStore.java:40-43`, `:53`, `:61`). Without it, inside `atomic` a bad index reaches the transaction's slot read, `ELEMENT.getVolatile(array, index)` (`runtimeSystem/Transaction.java:45`), under the read set's lock (`:220-226`).
- **Walk.** Walk never calls these helpers: its loader answers each `arrayOps` name with walk's own `ArrayOps$<name>` (F-333, F-299; `interpreter/glue/prim/ArrayOps.java:31-72`). So walk's `get`, `put`, `init` and the `RR64` pair must raise it themselves. Walk has no Java code that builds a `FailCalled` with a message today. The loader's mapping of a helper's raise builds only an exception object without fields, by name (`interpreter/glue/StaticNativeApp.java:273-282`). A new step would apply the library's `FailCalled` constructor, or its `fail`, to the message.

**What it costs.** Nothing on the hot path. The JVM checks anyway, and a check or `try` that does not fire costs nothing measurable. A write keeps the store's own `checkIndex`.

**What it touches.** Four lines of `NativeArray.fss` and three Java files, the two helper classes and the store, an edit of natives to test on both paths (`references/compiler.md`, "Natives"):

- walk's `NativeArraySubscriptBoundsWalk` keeps `load_exception_contains=FailCalled`, but its `load_err_contains` reads the `FAIL:` line that the library's `fail` prints before it throws (`FortressLibrary.fss:54-57`). A helper that throws `FailCalled` itself prints no such line, so the key or the helper changes;
- a new compiled test in `one_library_tests/`, of the shape of `BoundsErr`;
- a case in `ArrayStoreJUTest` for the read inside a transaction.

**What the curator's idea asks of it.** Nothing is proven. Each access keeps exactly one check, the JVM's, which C2 may remove only in a counted loop.

**What it gives up.** The library's rule that the subscript checks the array's own bounds. For these three base-0 objects whose store has the array's length, the store's bounds are the array's bounds. That is why way 1 is correct here, and why it is correct nowhere else: a slice or a shifted array maps its index into a larger store, so only `offset` can see its bounds. Way 1 is a special case for three objects.

### 4.2 Way 2: a check that the static sizes, the code generator or the JIT remove

The check stays where the team put it, so the error is the library's everywhere. The cost goes away where the index is proven, by one of three hands:

- **The JIT.** Today C2 already inlines the whole check in a hot loop (3.3). Once the code generator unboxes `ZZ32` (decision B, P-85) and the range's loop counts an `int` instead of a boxed cell (primer §8; row 641), `0 <= r < s0` is two compares against a class constant. The JVM's own check is the intrinsic `Preconditions.checkIndex` (3.3's stack). By my reading of HotSpot, not measured, C2 can then hoist or eliminate both in a counted loop over the array's range, and must keep them for a data-dependent index. The cost is nothing beyond the unboxing that P-17 requires anyway, and it touches nothing in the library.
- **The code generator.** It could rewrite `a[i]` to `a.get(i - b0)` where `i` is bound by a generator over `a.indices`, `a.bounds` or `0#|a|`, with `a` immutable and its `b0` and `s0` static. No such pass exists. The types carry no index refined by a size, nothing like `Fin n`: `a.indices` is a `CompactFullRange[\ZZ32\]` without a size. The specification's static subscript, `opr [\nat k\][j: IntegerStatic[\k\]] where { k < n }` (`binary.tex:236-237`), covers only a subscript written as a static expression, which no loop has. The cost is a new analysis in the code generator, and it touches the checker or the desugarer.
- **The library and the program, in the team's way.** Write `get` and `put` where the index is in bounds by construction, as the library already does (2.2). The model has such sites. In `FlatArrays2`, `×` and `/` take `a: Vector[\T,s\]` and `b: Vector[\T,s\]` and read `b[i]` for `i` from `a`'s `ivmap` (`explorations/apl/mg/FlatArrays2.fss:22-31`). The shared `s` proves `b[i]` in bounds, so `b.get(i)` would be the library's own idiom, as `Vector`'s `+` writes it. C4's `FlatArrays` declares the same operators over `Array[\RR64,I\]` without sizes (`run-c4/src/FlatArrays.fss:25-26`), where nothing proves it. Either is a model line, and P-29 holds the programs from edits for speed until microGPT runs compiled.

**Where an access can be proven from the `nat` sizes, and where a run-time check stays:**

| Access | Proven? | Who removes the check |
|---|---|---|
| a generator, reduction or bulk method over the array's own range: `map`, `ivmap`, `tabulate`, `fill`, `assign`, `indexValuePairs`, `seq(a)`, `SUM [x <- a]`, `DOT` | yes, by construction | the library already calls `get` (2.2) |
| another array whose type shares the size: `Vector`'s `+`, `-`, `pmul`, `dot`, `Matrix`'s `+`, `-`, product; the model's `FlatArrays2` `×`, `/` | yes, by the shared `nat` | the library calls `get`; the model writes `b[i]` |
| a program's `for i <- a.indices do ... a[i]`, or `0#|a|` | yes, by the range | nobody today: the types do not carry it; the JIT, once unboxed and counted |
| a constant subscript, `a[3]` against `Array1[\T,0,4\]` | yes, statically | the specification's `IntegerStatic` overload, not in the library |
| a data-dependent index: a token id `m[ks[i], j]`, `tokm[b[r DIV blk], ...]` (`FlatArrays.fss:171`, `FlatData.fss:113`), `v[i MOD |v|]` (`AplMg.fss:33`) | no | the run-time check stays; the JVM's stays under every way |
| an index from outside: a file, a user's number | no | the run-time check stays |

### 4.3 Way 3: the fix as it landed

The three objects subscript through `offset`, as every other array does. The check is the same double check (Fortress and JVM) that `Vector`, `Matrix`, `Array2`, `Array3` and slices have had since 2008.

- **What it costs.** On microGPT: nothing in a step, and about 18,600 checks at load (3.2). On a compiled loop of a native array: below this machine's noise (3.4). Under walk: not counted (P-29).
- **What it touches.** Four lines of `NativeArray.fss`, and the walk test `tests/NativeArraySubscriptBoundsWalk`.
- **What the curator's idea asks.** The same as way 2. The proof belongs to the library's `get` idiom and, later, to the JIT, so the fix's check is paid only where nothing proves the index.

## 5. Recommendation

**Keep `b465ba04a` as it landed**: `ProjectFortress/LibraryBuiltin/NativeArray.fss:17` `opr [i:ZZ32]:T = self.get(offset(i))`, `:19` `opr [i:ZZ32] := (v:T) : () = self.put(offset(i), v)`, `:29` and `:39` the same reads. No test changes: `tests/NativeArraySubscriptBoundsWalk.fss` and `.test` stay as they are.

The reasons:

1. It restores the team's own array design of 2007 to 2011, the checked subscript of `ReadableArray` with the proof in the library's `get`. The four lines that dropped the check came in a desugaring commit, without a stated reason, in a component that only walk ran (2.1, 2.2).
2. It costs microGPT nothing where microGPT spends its time, and costs nothing measurable on a compiled loop of native-array reads (3.2, 3.4).
3. It gives the library's error on both paths, where the team's lines end a compiled run too with a Java exception that no `catch` sees (3.3).
4. The curator's idea, a proof once from the sizes, is already how the library works where it matters. Its general form waits on unboxing and counted loops, which make the remaining check cheap for every array, not only these three (4.2). Way 1 would save the Fortress check on three objects that microGPT's steps never subscript. It would cost edits of three Java files, a walk mechanism that does not exist yet, and a special case of the library's rule.

**What it gives up.** A program that subscripts a 1-D non-number array, an immutable array or a varargs parameter in a hot loop pays the Fortress check beside the JVM's. Until integers are unboxed that is a few inlined calls over boxes that escape analysis may remove (F-301, F-302). The measured cost is under the noise. On a quieter machine or in a tighter loop it may show as a few nanoseconds an access.

**If the curator prefers way 1**, the exact lines are those of 4.1: `NativeArray.fss:17`, `:19`, `:29` and `:39` back to the team's, `arrayOps.java:19-41`, `FortressArrayStore.java:45-47`, and walk's `ArrayOps.java:31-72`. `NativeArraySubscriptBoundsWalk.test`'s `load_err_contains` key changes, and a one-library compiled test and an `ArrayStoreJUTest` case come in. **If he prefers to take the fix back**, row 932 reopens and F-415 becomes false. `NativeArraySubscriptBoundsWalk` then turns red: walk ends with 'Index 5 out of bounds for length 2' (the rung's first form, `compile-ladder/rung-library-arrays-strings/REPORT.md` §1.8). It would become an `XXX` test that names the row.

## 6. Findings, decisions, and what goes to the record

**Defects.** None new measured. Row 932's defect also showed on the compiled path with the team's lines, so its claim "under walk" is narrower than the defect was (3.3). The row is closed, so this is a note, not a reopening. One more, by reading only and not run: the prelude's `ZZ32Vector` does not check a 2-D column on its own (2.3). The switch-over deletes the prelude, and no row holds it.

**Sentences of the specification made false.** None: no change.

**Decisions.**

1. **The "before" form.** I compiled a scratch copy of `NativeArray.fss` with exactly the team's four lines into a second private caches folder, and nothing in the tree. The alternatives were to read the bytecode only, or to build the team's lines in a worktree. The brief asked for a measurement where a small program could show one, and allowed no build beyond what `bin/fortress` needs, so the scratch compile was the least that gives the team's form its real bytecode.
2. **The one-run pair.** I took `a[i]` beside `a.get(i)` in one JVM as the pair, since `get(i)` is exactly the call the team's subscript made. The pair differs from the team's form only by the one-line forwarding frame `_[_]♙`, which C2 inlines (3.3). The before-and-after jars ran as a check, in separate runs.
3. **The recommendation of section 5.** It rests on the record's P-17, P-29 and P-84, and on no decision of the curator about a subscript's bounds check: none exists. The only POSITIONS entry that names a bounds check is P-52, on `narrowToRange` (`grep -n -i 'bounds check' explorations/coordinator/POSITIONS.md`).

**For FACTS** (the brief did not let me write FACTS):

- **The team's subscripts.** The native arrays' unchecked subscripts came in `fc1937ae0b` (Steele, 2011-10-04), a commit on subscript desugaring that gives no reason. Before it, from 2007, the three arrays inherited the checked subscript `get(offset(i))`. The team's array library documents `get` and `put` as "0-based non-bounds-checked" and calls them where the array's own range or shared `nat` sizes prove the index. For the work: the unchecked subscript is not the team's performance design, and the proof by sizes is the library's `get` idiom. No test; the command: the blob comparison of 2.1. Detail: this note, section 2.
- **Row 932 on the compiled path.** With the team's subscript lines, a native array's subscript out of bounds ends a compiled one-library run with Java's `ArrayIndexOutOfBoundsException`, raised in the store's `VarHandle` (`FortressArrayStore.java:47`), which no `catch` sees. With `b465ba04a` it raises `FailCalled`, which a `catch` sees. For the work: the fix repaired both paths. No compiled test holds it. `BoundsErr` (appendix A) shows it: three `FailCalled` lines, then `REACHED`, then the Java exception at `a.get(5)`. A `one_library_tests/` test of the first three lines would hold it. Detail: section 3.3.
- **The cost of the check.** In a compiled one-library loop of reads of a native `Array1`, C2 inlines the whole bounds check and the store's `Preconditions.checkIndex` into the loop. The checked `a[i]` and the unchecked `a.get(i)` differed by less than the run's noise: medians 19.3 and 15.6 ns an element, fastest rounds 57.1 and 59.0 ms for 4.1 million reads, at load 3.9 on 4 CPUs. For the work: on today's boxed path the check is not a measurable part of an array access. No test; the command and output are in 3.4. Detail: sections 3.3 and 3.4.
- **microGPT.** No read or write of either program's step reaches the native arrays' subscripts. About 2,200 writes and 16,300 reads at load do, in `readLines` and `loadCorpus`. No test; the reading of 3.2.

**Commands worked out.**

- **A compiled one-library run in a private caches folder.** `cp -a default_repository/caches-one <scratch>/caches`, then, from the program's folder, `FORTRESS_LIBRARY=one FORTRESS_CACHES=<scratch>/caches bin/fortress compile P.fss` and `... bin/fortress run P`. A small program compiles in about 12 s and runs in about 4 s.
- **A library component's other form.** Put the edited copy of `NativeArray.fss` in the scratch folder, which the source path searches first, and run `bin/fortress compile NativeArray.fss` there with the second caches folder (22 s). The api is still found in `LibraryBuiltin/`.
- **Reading a Fortress jar.** Its entries use backslashes, so `unzip` makes folders of them. Extract one class with Python's `zipfile` to a plain name, then run `javap -c -p` with `LC_ALL=C.UTF-8`.
- **C2's inlining log of a compiled run.** `JAVA_FLAGS="... -XX:+UnlockDiagnosticVMOptions -XX:+PrintCompilation -XX:+PrintInlining" bin/fortress run P`. `bin/run` passes `JAVA_FLAGS` to the run's JVM. The log was 32,000 lines; grep it for the method.

**Questions for the curator** (decisions not taken):

1. **Keep, replace, or take back `b465ba04a`.**
   - (a) Keep it as it landed. This is the recommendation; no test changes.
   - (b) Way 1: the team's lines, with `arrayOps` and walk's `ArrayOps` raising `FailCalled`. It touches three Java files (the two helper classes and the store), a walk mechanism that does not exist yet, the walk test's `load_err_contains` key, and new compiled tests.
   - (c) Take it back. Row 932 reopens as an `XXX` test, and F-415 is false.

   Evidence: sections 2 to 4.
2. **The exception an array subscript out of bounds raises.** The library's arrays raise `FailCalled` through `oops` (`FortressLibrary.fss:2139-2142`), which the fix follows. Its strings and ranges raise `IndexOutOfBounds` (`:4630-4638`, `RangeInternals.fss:135-173`, P-52). The specification's only text names `IndexOutOfBounds`, for `LinearSequence`, in a part it calls untested (`binary.tex:236-243`, `advanced-lib.tex:15`). No decision covers it.
   - (a) Leave the arrays' `FailCalled`.
   - (b) Make `oops` raise `IndexOutOfBounds[\ZZ32\]`, as strings do. That changes F-415 and the walk test's keys.

## Appendix A. The two programs

`BoundsProbe.fss`, compiled and run as in "Commands worked out":

```
component BoundsProbe
export Executable

nativeSub(a: Array1[\Boolean,0,4096\], reps: ZZ32): ZZ32 = do
  acc: ZZ32 := 0
  for r <- seq(0#reps) do
    for i <- seq(0#4096) do if a[i] then acc := acc + 1 end end
  end
  acc
end
(* nativeGet: the same with a.get(i); nativeSubW: a[i] := true; nativePutW: a.put(i, true);
   vectorSub and vectorGet: acc := acc + v[i] and acc := acc + v.get(i) over
   v: Array1[\ZZ32,0,4096\] *)

us(t: ZZ64): String = (t DIV 1000).asString

run(): () = do
  a = array1[\Boolean, 4096\]()      (* a PrimitiveArray: Boolean is no number type *)
  w = array1[\Boolean, 4096\]()
  v = array1[\ZZ32, 4096\]()         (* a __DefaultVector *)
  for i <- seq(0#4096) do a[i] := (i MOD 2 = 0); w[i] := false; v[i] := i MOD 2 end
  reps: ZZ32 = 1000
  for k <- seq(0#12) do
    (* even k: each pair checked-first; odd k: unchecked-first; each loop timed by nanoTime;
       the four sums asserted equal; one line printed per round *)
  end
  println("PASS")
end

end
```

`BoundsErr.fss`, whole but for its three-line header comment, so its line 14 in the stack of 3.3 is the `r1` line here:

```
component BoundsErr
export Executable

run(): () = do
  a = array1[\Boolean, 2\]()
  a[0] := true
  a[1] := false
  v = array1[\ZZ32, 2\]()
  v[0] := 1
  v[1] := 2
  r1: String = try if a[5] then "true" else "false" end catch e FailCalled => "FailCalled" end
  println("native a[5]: " || r1)
  r2: String = try do a[5] := true; "wrote" end catch e FailCalled => "FailCalled" end
  println("native a[5] := true: " || r2)
  r3: String = try v[5].asString catch e FailCalled => "FailCalled" end
  println("vector v[5]: " || r3)
  println("REACHED")
  r4: String = try if a.get(5) then "true" else "false" end catch e FailCalled => "FailCalled" end
  println("native a.get(5): " || r4)
end

end
```
