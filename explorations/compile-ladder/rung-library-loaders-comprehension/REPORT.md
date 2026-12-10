# Rung Y, climb batch 40, run 1: the library's loaders, its list comprehension and its own declarations

- problem: the planner's probe B found C5's loader refused at its import of `File`, with six more causes behind it in `File` and `FileSupport` (`explorations/compile-ladder/plan-40/probes/loaders/REPORT.md:43-57`); the gate's compiled list met R-1352 at `tests/simpleBig.fss` (ledger R-1352, `explorations/fortress-gap-ledger.md:719`).
- spec: a getter is invoked with the field access syntax only (`Specification/basic/traits.tex:556`); a list comprehension gives its body's values in the generators' order (`Specification/basic/expressions/comprehensions.tex:89-99`); the Meet Rule (`Specification/advanced/overloading.tex`, "Meet Rule", `:259`, for dotted methods `:417-425`).
- precedent: `Writer.fsi`'s object that restates no inherited member (`Library/Writer.fsi:20`); `SimpleMappedIndexed`'s own `map` at its own type beside two inherited ones (`Library/FortressLibrary.fss:4088-4089`); `Vector`'s own functional `+` (`Library/FortressLibrary.fss:2804-2805`).
- deviation: R-1342's `Vector` half lands for the vector-first `+` and `-` only, where fork Y1 names all eight (`Library/FortressLibrary.fsi:1790-1791`); `StringPieces`'s `javaSubstr` line is respelled as the subscript `[2:]`, since `FlatString`'s api does not export `javaSubstr` (`Library/FlatString.fsi:15-22`); R-1419's line keeps the row's form `fail("" || x)`, under which the checker still refuses the loop by R-747's mechanism (`ProjectFortress/tests/maybeTest.fss:36`).
- historical: `Library/File.fsi`, `Library/FileSupport.fsi`, `Library/FileSupport.fss`, `Library/CovariantCollection.fss`, `Library/FortressLibrary.fss`, `Library/FortressLibrary.fsi`, `ProjectFortress/tests/maybeTest.fss`, `ProjectFortress/tests/naturalsTest.fss` (each at `a874948ac`).

One launch worked this rung. The worktree was seeded by `seed-worktree.sh` (exit 0) from the base build `/home/user/fortress-base40` (`f7f7f7edc4`, whose code equals the base `206b7614a0`; they differ only under `explorations/`, `.claude/` and `docs/`). No Java or Scala changed, so no build ran; the one library's components were compiled by `one_library_tests/OneLibraryComponents.test` in each `junit.sh` call that needed them.

## 1. What changed, row by row

| row | commit | the change, by file and member |
|---|---|---|
| R-1172 | `c4e77175c7` | `Library/FileSupport.fsi`: `ReadStream.characters():Generator[\Char\]` (`:100`), `abstract` on `Closeable.close`, `FileStream.fileName`, `Consumable.consume`, `whenUnconsumed`, `ReadStream.eof`, `ready`, `uncheckedReadLine`, `uncheckedReadChar`, `uncheckedRead`. `Library/File.fsi`: `FileReadStream` is `extends { ReadStream, FileStream }` with no members (`:19-23`). `Library/FileSupport.fss`: `eofCheckedReadChar():Char`; `eof` and `ready` read without `()` at the ten sites of `lines`, `chunks`, `FileGenerator.generate`, `FileGenerator.loop`, `SeqFileGenerator.generate` and `.loop`; `FileGenerator.loop`'s pair as `do bu[0#i].loop(f) also do go((2 n) MAX up) end`; `SeqFileGenerator.seq(self): SequentialGenerator[\S\]`. Probe B's patch, applied unchanged. |
| R-1352 | `eb5aa76666` | `Library/CovariantCollection.fss`, `covariantCompr`: the `Comprehension`'s third argument is `fn (a: T): AnyCovColl => Singleton[\T\](a)` in place of `CVSingleton` (`:156-157`); `CVSingleton` stays (`:152`), as `tests/CovCollTest.fss:58`, `:66` call it. |
| R-1383 | `319c8e3144` | `Library/FortressLibrary.fss`: `MappedGenerator.reverse` answers `MappedGenerator[\E,F\]` (`:4055`); `SimpleMappedIndexed` declares `getter reverse(): SimpleMappedIndexed[\E,F,I\] = SimpleMappedIndexed[\E,F,I\](self.g.reverse, self.f)` (`:4080`). Neither is in the api. |
| R-1342, in part | `670f24f305` | trait `Vector`: `opr +(self, other: T): Vector[\T,s0\]` and `opr -(self, other: T): Vector[\T,s0\]`, in the api (`Library/FortressLibrary.fsi:1790-1791`) and the component (`Library/FortressLibrary.fss:2809-2810`), each built by `vector[\T,s0\]().tabulate(...)`, as `Matrix`'s `rmul` and `lmul` are (`:3201-3210`), since the skeptic's fix (`SKEPTIC.md`; the worker's commit cast `map`'s result, as `Vector`'s unary `-` does, which raised `CastError` at a program's own number type); the api's comment on the scalar extension block says so (`.fsi:2869-2874`). C5's vocabulary drops `opr +⟦nat n⟧(a: Vector⟦RR64,n⟧, x: RR64)` and `opr -⟦nat n⟧(...)` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:21-22` and `.fsi:22-23` at the base). |
| R-1356 | none | traced, not small: section 5. |
| R-1377, R-1397, R-1398, R-1419 | `9ba7585988` | five walk tests respelled at their static types: section 6. |
| R-96 (side effect) | `eb5aa76666`, `ae9ccb91fe` | `tests/CovariantCollectionArmsWalk.fss` gains a list and a map comprehension of matrices of two sizes: section 3. |
| R-825 (side effect) | `eb5aa76666` | `tests/OpenParameterListComprehensionWalk.fss`'s two `CastError` assertions assert the elements: section 3. |

## 2. R-1172: `File` against `FileSupport`

The patch applied to this base with `git apply --check` (`explorations/compile-ladder/plan-40/probes/loaders/loaders.patch`, five files). The test is probe B's, `one_library_tests/OneLibraryFileRead` (link, run, `run_out_contains=PASS`), applied first alone.

The failing run, on the base's library, before the library part was applied:

    echo "Expected failure: the link of OneLibraryFileRead reports R-1172's static error, ..."
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh y1172base ProjectFortress/one_library_tests OneLibraryFileRead.test

    the return type of FileReadStream->Generator[\Char\] @ Library/File.fsi:84:5-90:8 should be a subtype of the
        return type of FileSupport.ReadStream->Generator[\String\] @ Library/FileSupport.fsi:100:5-106:8
    File OneLibraryFileRead.fss has 1 error.
    Tests run: 2,  Failures: 2,  Errors: 0

The passing run, the same command after the patch's library part (label `y1172fix`):

    . link ProjectFortress/one_library_tests/OneLibraryFileRead  OK (time = 15245ms)
    . run ProjectFortress/one_library_tests/OneLibraryFileRead (1433ms) PASS
    OK (2 tests)

The link builds `File` and `FileSupport` through every stage of the checker, so both read no error (F-290's counts, 1 and 24, go to 0). The eleven walk tests that import `File` or `FileSupport` pass on the patch, as probe B reported: `explorations/compile-ladder/rung-inference-walk/harness-one.sh` on `CovCollTest`, `FileConversion`, `FileReadWrite`, `FileWriteStreamParallelWalk`, `LongStringTests`, `NativeHelperReaderWalk`, `NativeHelperWriterWalk`, `WordCountSmall`, `WriterCharSupplementaryWalk`, `XXXReaderCharSupplementaryWalk`, `XXXnonBooleanCond`: 'OK (11 tests)', the two `XXX` tests 'OK Saw expected exception'.

The parallel file generator, once, compiled under the one library (`tmp/` program: write 25 lines, then `n = SUM[\ZZ32\][l <- FileReadStream(p).lines()] 1`), at one thread and at four:

    FORTRESS_LIBRARY=one bin/fortress compile FileLinesSum.fss ; FORTRESS_LIBRARY=one bin/fortress run FileLinesSum
    parallel lines counted: 25
    PASS
    run-rc=0   (and run4-rc=0 with FORTRESS_THREADS=4, the same two lines)

## 3. R-1352: the comprehension's singletons

The test: `one_library_tests/XXXOneLibraryListComprehension` promoted to `OneLibraryListComprehension` (`git mv` of the `.fss` and the `.test`; the `component` line and `OneLibraryListComprehensionLink.test`'s `tests=` renamed; the `REACHED` line removed; the run test now `link`, `run`, `run_out_contains=PASS`, as `compiler_tests/NatRtTask` was promoted).

The failing run, with `Library/CovariantCollection.fss`, `List.fss` and `FortressLibrary.fss` the base's:

    echo "Expected failure: the link case passes; the run case of OneLibraryListComprehension is red: the run dies with CastError at upward's cast ..."
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh y1352base ProjectFortress/one_library_tests OneLibraryListComprehensionLink.test OneLibraryListComprehension.test

    FortressException: class fortress.FortressLibrary$CastError with string Cast error
    Failed to satisfy run_out_contains; expected
    Tests run: 3,  Failures: 1,  Errors: 0

The passing run, after the edit, with `OneLibraryComponents.test` first (label `y1352fix`):

    . run ProjectFortress/one_library_tests/OneLibraryListComprehension (2409ms) PASS
    OK (17 tests)

`tests/simpleBig.fss`, compiled once under the one library: it compiles (rc 0) and runs, printing its three lists, `<|2, 3, 4, 4, 5, 6, ...|>`, and `45`, `45`, `100`, `45`, `0`, `145.0`, `605`, `605`, rc 0; no line holds "fail".

Walk makes the same singletons at the comprehension's `T`. Of the 48 walk tests that write a list or set comprehension, with `CovCollTest`, 49 in one `harness-one.sh` call, one changed its verdict: `tests/OpenParameterListComprehensionWalk.fss`, 'FAIL: ... a list comprehension written at the open type parameter ends in CastError'. Its case is R-825's (CONTESTED): `copyOf(xs)` for a list whose element type nothing fixed, and `xs[0:2:2]`, now answer their elements, 3 and 2, where they raised `CastError`: the singletons are `Singleton[\OPEN\]`, so `upward` meets its `Singleton` and `Append` arms and casts nothing to a collection at the open type. A probe of R-96's case found it cleared too: a list and a map comprehension of matrices of two sizes, which raised 'Singleton[\__DefaultMatrix[\RR64,2,3\]\] APPCOV Singleton[\__DefaultMatrix[\RR64,4,3\]\] have no common supertype!' on the old code (`old-fortress.sh`, walk), hold two each on the new. So the two tests change: `OpenParameterListComprehensionWalk`'s two assertions, before and after:

    before: assert(castErrorOf(fn () => copyOf(xs)), true, "a list comprehension written at the open type parameter ends in CastError, ...")
    after:  assert(|copyOf(xs)|, 3, "a list comprehension written at the open type parameter answers an element for each of its generator's three")
    before: assert(castErrorOf(fn () => xs[0:2:2]), true, "the list of the open element type at 0:2:2, stride 2, ... ends in CastError")
    after:  assert(|xs[0:2:2]|, 2, "the list of the open element type at 0:2:2, stride 2, ... answers its elements at 0 and 2")

with its unused helper `castErrorOf` and its comment line; and `CovariantCollectionArmsWalk` gains `ms = <| (if i = 0 then m23 else m43 end) | i <- 0#2 |>` with two assertions and `mp = { i |-> ... | i <- 0#2 }` with one, and `import Map.{...}`. Both tests failed on the base's library through the harness, the library file restored to the base's for the run (`git checkout` of `Library/CovariantCollection.fss`, then the fix re-applied):

    echo "Expected failure: both walk tests red: CovariantCollectionArmsWalk with 'FAIL: Singleton[...] APPCOV Singleton[...] have no common supertype!', OpenParameterListComprehensionWalk with CastError ..."
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/.../h3 ProjectFortress/tests/CovariantCollectionArmsWalk.fss ProjectFortress/tests/OpenParameterListComprehensionWalk.fss

    FortressException: CastError
    FAIL: Singleton[\__DefaultMatrix[\RR64,2,3\]\] APPCOV Singleton[\__DefaultMatrix[\RR64,4,3\]\] have no common supertype!
    Tests run: 2,  Failures: 2,  Errors: 0

and pass after: 'OK (2 tests)'. The map case, added after, failed on the old code under walk (`old-fortress.sh ... CovariantCollectionArmsWalk.fss`, rc 1, the same 'have no common supertype!' at the list case before it) and passes through the harness: 'OK (1 test)'.

## 4. R-1383: a mapped array's reverse

The row has no reproducer, and no program observes the defect: three probes, under walk and compiled under the one library, read `a.map[\ZZ32\](fn (x: ZZ32): ZZ32 => x + 1).reverse` through the map's own type, `Generator[\ZZ32\]` and `Indexed[\ZZ32,ZZ32\]`; each ran `Indexed`'s `reverse`, an `Indexed`, generating `41, 31, 21, 11`. The tests are therefore pins of the elements, written as the section gives them: `tests/MappedArrayReverseWalk.fss` and `one_library_tests/OneLibraryMappedArrayReverse` (link, run), each asserting through `BIG ||` the order `" 41 31 21 11"` and the size 4 through the three static types. Run on the base's `FortressLibrary` first, they pass:

    echo "Expected failure: none: R-1383 is in the library's declarations, which neither path refuses (R-1073), ..."
    harness-one.sh .../h4 ProjectFortress/tests/MappedArrayReverseWalk.fss ; FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh y1383base ProjectFortress/one_library_tests OneLibraryMappedArrayReverse.test
    OK (1 test)
    . run ProjectFortress/one_library_tests/OneLibraryMappedArrayReverse (1951ms) PASS

After the edit, the checker accepts `FortressLibrary` (`OneLibraryComponents.test`, 'compile ... Library/FortressLibrary OK (time = 166244ms)') and both pass (label `y1383fix`: 'OK (18 tests)'; walk 'OK (1 test)'); the count stage and the distance stage read 0 (section 8).

On the way, a probe met another defect: compiled under the one library, a `for` loop over `seq(a.reverse)` for an array dies, 'NoSuchMethodError: FVoid Arrow⟦☃,☃⟧.apply(FVoid)', in the default seq's `generate` at `R = ()` (`Library/FortressLibrary.fss:4288-4294`), where a `SUM` over the same generator gives 5 and walk runs the loop (4001). Its cause is R-339's. Its expected failure is `one_library_tests/XXXOneLibraryLoopOverDefaultSeq` with `OneLibraryLoopOverDefaultSeqLink.test`, seen green ('REACHED', then 'Saw expected failure (Exit code != 0)') and red once with the loop replaced by `u := 301` ('Did not see expected failure', 'Tests run: 2,  Failures: 1'), then restored.

## 5. R-1342 and R-1356: a `Vector` and a matrix at a number

**R-1342.** The test: `one_library_tests/XXXSizedScalarExtensionVectorChecked` splits, as only part of the fix lands. `SizedScalarExtensionVectorChecked` (the renamed files, `compile` only, as `SizedScalarExtensionChecked`) binds `v + one` and `v - one` at `Vector[\RR64,3\]`; `XXXSizedVectorNumberFirstMinMaxChecked` keeps the six other bindings, with the old `compile_err_contains`. On the base's api (the `Vector` edit taken out, `FortressLibrary.fsi` equal to the base's):

    echo "Expected failure: SizedScalarExtensionVectorChecked's compile red: 'Right-hand side has type Array[\RR64,ZZ32\], but declared type is Vector[\RR64,3\].' at its line 9; XXXSizedVectorNumberFirstMinMaxChecked green ..."
    FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh y1342base2 ProjectFortress/one_library_tests SizedScalarExtensionVectorChecked.test XXXSizedVectorNumberFirstMinMaxChecked.test
    ProjectFortress/one_library_tests/SizedScalarExtensionVectorChecked.fss:9:25:
        Right-hand side has type Array[\RR64,ZZ32\], but declared type is Vector[\RR64,3\].
    Tests run: 2,  Failures: 1,  Errors: 0

After (label `y1342fix`, with `OneLibraryComponents`, `SizedScalarExtensionChecked` and `OneLibraryRunVectorSum`): '. compile ProjectFortress/one_library_tests/SizedScalarExtensionVectorChecked  OK', the `XXX` 'Saw expected failure', 'OK (19 tests)'.

The eight as functional methods of trait `Vector` (fork Y1) were tried first under walk, with `tests/SizedScalarExtensionWalk.fss` through the harness:

- with all eight, walk refused the library at load: 'Overloading of MAX[\T extends ... StandardMax[\T\],I ...\](x:Array[\T,I\],y:T) ... and Vector[...].MAX(self:Vector[\T,s0\],other:T) ... fails the Meet Rule';
- with `+` and `-` only, both orders: '... Vector[...].+(other:T,self:Vector[\T,s0\]) ... and AdditiveGroup[...].+(self:(AdditiveGroup[\T\] & {T}),other:T) ... at least one pair of parameters must have excluding types';
- with the vector-first `+` and `-`: 'OK (1 test)'.

Two minimal programs show the two refusals apart from the library: a generic trait's `opr +(other: T, self)` beside `AdditiveGroup`'s `+`, which walk refuses and `FORTRESS_LIBRARY=one fortress typecheck` accepts (rc 0): a valid pair, since a number `T` extends `AdditiveGroup[\T\]` and the trait excludes every multiplicative ring; new row NEW-Y-1, its expected failure `tests/XXXGenericTraitNumberFirstOperatorWalk.fss`. And a generic trait's `MIN(self, other: T) where { T extends StandardMin[\T\] }` beside a generic `MIN[\T extends { Number, StandardMin[\T\] }\](b: Box[\T\], y: T)`, which both paths refuse: the checker 'Invalid overloading of MIN in component WhereMinProbe', walk 'fails the Meet Rule'. The text reads each static parameter within its bound (`Specification/advanced/overloading.tex:582-588`), and a `where` condition bounds only a declaration's own static parameters, so the refusal is the rule's answer, and `tests/TraitConditionBesideGenericOperatorWalk.fss` with its `.test` (`load_exception_contains=fails the Meet Rule`) asserts it. So `MIN` and `MAX` at a `Vector` have no form within fork Y1 (a fork for the curator, below), and the number-first `+` and `-` wait for NEW-Y-1. What landed covers C5's two vocabulary lines, which go.

`tests/SizedScalarExtensionWalk.fss` compiled once under the one library: 6 errors, 'Could not check call to operator +' at `:10`, `-` at `:14`, `MIN` at `:16`, `:18`, `MAX` at `:20`, `:22`; its `:8` and `:12`, a vector plus or minus a number, pass.

**R-1356, traced.** `tests/XXXMatrixScalarOwnNumberType.fss` under walk raises `CastError` at `Library/FortressLibrary.fss:3317`, the sized `+`'s cast. A probe at `Nm` prints:

    matrix factory at Nm is a Matrix: true
    array2 at Nm is a Matrix: false
    m.map at Nm is a Matrix: false
    matrix().tabulate at Nm is a Matrix: true with t[0,0] = 7
    CastError ... Library/FortressLibrary.fss:3135:9-86   (m + m, Matrix's own +)

So `map` and `ivmap` build by `replica`, `Array2`'s `__builtinFactory2` (`:3015-3016`), which reaches `array2`'s typecase (`:3252-3263`), a plain array at `Nm`; every site that casts their result to `Matrix` raises: `Matrix`'s `+`, both `-`, `scale` and `pmul` (`:3135-3141`) and the sized eight (`:3317-3345`); `Vector`'s five (`:2804-2808`, `:2811-2813`) are the same form (seven at the worker's head; its `+` and `-` with a number build by `tabulate` since the skeptic's fix). The test asserts `+` (a sized declaration) and `DOT` (through `scale`, a trait method). A repair confined to the sized declarations, building each at `T` by `matrix[\T,n,m\]().tabulate(...)`, clears the test's `+` only; with `scale` it is nine rewrites off the library's map-and-cast form and leaves `m + m`, `-m` and `pmul` raising, which the row's claim covers. The one-site repair is the `replica`, at the matrix's own element type, which stands where `array2` decides a plain array (R-729, CONTESTED). By the section's rule the row is reported: its new line is in `record.md`.

## 6. The five tests that the static rules refuse

Each was checked with `FORTRESS_LIBRARY=one fortress typecheck` before (the old code, `old-fortress.sh ... typecheck tests/X.fss`, the files equal to the base's) and after (this tree), and run under walk after through the harness ('OK (5 tests)').

| test | before | after |
|---|---|---|
| `AnyListElementTypeWalk` | 1 error, `:13` 'Could not check call to operator \|_\|' | 0 |
| `ExportAlignedMembersWalk` | 2: `:49` 'Ambiguous call to function truncate' (R-1396), `:121` 'ZeroIndexed[\(Char, Char)\] has no getter called generator' | 1: `:49` (R-1396, rung N's) |
| `StringPieces` | 7: `:45` 'String has no getter called first', `:46` second, `:104` 'Could not check call to function shouldRaise', `:106` 'No such method String.javaSubstr.', `:116`, `:117` 'Could not check call to function flatConcat', `:147` shouldRaise | 0 |
| `maybeTest` | 4: `:21` `__cond`, `:22`, `:24` (R-747), `:36` 'Could not check method invocation Nothing[\ZZ32\].loop', '[\T\]String->T is not applicable to an argument of type ZZ32' | 4: `:21`, `:22`, `:24` (R-747), `:36` 'ZZ32->()->() is not applicable to any type of the form _->_' |
| `naturalsTest` | the same 4 | the same 4 |

At `:36` the `ZZ32` argument is gone; the loop's body now ends in `fail`'s result, which the checker types at `Any` where the loop takes `()`: R-747's mechanism, which its new line records.

Lines changed, before and after (each value checked kept):

- `AnyListElementTypeWalk.fss:13`: `assert(|c|, 3, "|| keeps every element")` → `typecase c of l: List[\Object\] => assert(|l|, 3, "|| keeps every element") else => assert(false, "|| of a list of ZZ32 and a list of String is a list of Object") end`.
- `ExportAlignedMembersWalk.fss:121`: `assert(inOrder(zz.generator), "(a,w),(b,x),(c,y),", "the zip's generator, DelegatedIndexed's, generates its pairs in order")` → `assert(inOrder(zz), "(a,w),(b,x),(c,y),", "the zip, through its declared type ZeroIndexed, generates its pairs in order")`, the row's form.
- `StringPieces.fss:1`, its comment: "... called under walk through the declarations the compiled checker could not type ..." → "... called through their declarations at the static types that the compiled checker reads ...".
- `StringPieces.fss:45-46`: `assert(cs.first, a, ...)`, `assert(cs.second, b, ...)` → the same two inside `typecase cs of c: CatString => do ... end else => assert(false, "two twenty-character strings concatenate into a CatString") end`, on `c`.
- `StringPieces.fss:104`, `:147`: `shouldRaise[\IndexOutOfBounds[\ZZ32\]\](fn () => flat[2#5])`, `(fn () => EmptyString.get(0))` → `(fn (): () => ignore(flat[2#5]))`, `(fn (): () => ignore(EmptyString.get(0)))`; `shouldRaise` takes `()->()` (`Library/FortressLibrary.fsi:259`).
- `StringPieces.fss:106`: `assert("abcdef".javaSubstr(2), "cdef", "the Java substring of abcdef from 2 is cdef")` → `assert("abcdef"[2:], "cdef", "abcdef from 2, its Java substring, is cdef")`: `javaSubstr` is the component's method only (`Library/FlatString.fss:87-89`), which no typecase reaches; the subscript calls it (`:64`).
- `StringPieces.fss:116-117`: `flatConcat("ab", "cd")`, `flatConcat("ab", 'c')` → the same two on `x` and `y` inside `typecase ("ab", "cd") of (x: FlatString, y: FlatString) => do ... end else => assert(false, "the literals ab and cd are flat strings") end`.
- `maybeTest.fss:38`, `naturalsTest.fss:38`: `fail(x)` → `fail("" || x)`, the row's form.

## 7. Where the fixes belong, and the precedents

- R-1172: the library's api and component (`Library/`), as probe B placed them; the precedents are its: `Writer.fsi:20` for an api object over a trait that declares its members, R-633's fix (`b872d65a1`) for getters called with `()`, `RangeInternals.fss:1343-1347` and `CovariantCollection.fss:58-61` for a parallel pair of `()` calls, `Stream.fsi:20-29` for `abstract` on the same traits' members.
- R-1352: `covariantCompr` is the one site that every collection's comprehension takes (`List.fss:177`, `PureList.fss:101`, `Set.fss:110`, `Map.fss:192`, `IntMap.fss:733`, `PrefixMap.fss:414`, `PrefixSet.fss:410`); its first argument already closes over `T` (`fn xs => unwrap(upward(Empty[\T\],xs))`), the form the new third argument follows. Ways: (a) a function expression at `T` in `covariantCompr`, taken; (b) a private generic `cvSingleton[\T\](a: T)` passed as `cvSingleton[\T\]`, not taken, since a compiled reference to a generic function at a written static argument is the form R-1012 and R-1009 limit; (c) `CVSingleton`'s parameter at a `T`, not taken, since `CovCollTest` calls it at `Any`.
- R-1383: the two declarations themselves. Precedent: `SimpleMappedIndexed`'s `map` answers `SimpleMappedIndexed[\E,G,I\]` beside `MappedGenerator`'s `map`, which answers the trait `MappedGenerator[\E,G\]` (`Library/FortressLibrary.fss:4060-4061`, `:4088-4089`): one other site in the file, the same pair one member over. Ways: (a) the trait answers its own type and the object redeclares at its own, taken; (b) `SimpleMappedIndexed` declaring `reverse` at `Indexed[\F,I\]` alone, not taken: not below `SimpleMappedGenerator[\E,F\]`, so still at no meet; (c) `SimpleMappedIndexed` extending `SimpleMappedGenerator`, impossible, an object.
- R-1342: functional methods of trait `Vector` (fork Y1, the record's settled reading), as `Vector`'s own `opr +(self, v:Vector[\T,s0\])` is; the body is `Vector`'s own unary `-`'s form. Ways not taken: top-level sized declarations, which the checker's positional rule refuses (F-75); the eight as methods, which walk refuses (section 5).

`explorations/coordinator/map/spec-to-implementation.md` and `modules-and-phases.md` place each of these in the library, walk's and the compiled path's shared source; no phase changed.

## 8. The stages

Both ran once, on `9ba7585988`, whose library is the final tree's: the commits after it, `ae9ccb91fe` and this record's, change a walk test and `explorations/` only.

The count stage (`explorations/coordinator/tools/checker-count/run.sh tmp/.../checker-count-postedit.txt tmp/.../cc-post`): `#total 0`, `#locations 0`, `#crash none`; `diff explorations/compile-ladder/climb-batch-39d/gate/checker-count.txt` against it prints nothing.

The distance stage (`explorations/coordinator/tools/distance/run.sh tmp/.../distance-postedit.txt tmp/.../dist-post`, 251 s): `#total 0`, every `#kind` 0, `#crash none`, `#shadow every shadow edit matched the tracked sources`. `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-39d/gate/distance.txt tmp/.../distance-postedit.txt` prints:

    DISTANCE SAME   0

No site moved: `dist-post/errors.tsv` and `explorations/compile-ladder/gate/distance-sites.tsv` both hold only their header line.

The edit does not change the compiled checker, so the checker's time section does not apply.

## 9. The compiled suite, microGPT under walk, the whole tracks

**The compiled suite.** The list, written after the last edit of code, `tmp/rung-library-loaders-comprehension/suite-candidates.tsv`: 68 programs, each once under each library (decision 10). The run:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-library-loaders-comprehension/suite-candidates.tsv - tmp/rung-library-loaders-comprehension/suite tmp/rung-library-loaders-comprehension/suite-out
    LISTED	136	PASS 6	FAIL 130	LEAVES 0	GONE 0
    tests/UnwrittenComprehensionDeclaredTypeWalk.fss	one	listed	PASS
    tests/simpleBig.fss	one	listed	PASS

Six pass under the one library and join `explorations/compile-ladder/gate/suite-compiled.tsv`, each under `one`: `tests/MappedArrayReverseWalk.fss`, `tests/UnwrittenComprehensionDeclaredTypeWalk.fss`, `tests/UnwrittenSequentialReductionWalk.fss`, `tests/bigEncloserCall.fss`, `tests/importBig.fss`, `tests/simpleBig.fss`. None passes under the prelude. Of the rest under the one library, 44 stop at a static error of their own and 18 at run time; among these, `AnyListElementTypeWalk` and `StringPieces` now compile and die at run, 'NoClassDefFoundError' and 'ClassCastException', walls of the code generator and the run time beyond this rung; and the programs that import `File` die at `FileSupport`'s first class ('NoClassDefFoundError: FileSupport$ReadStream', `NativeHelperReaderWalk`), since the suite's driver compiles a program without linking a library component outside the fourteen (its header, ledger R-1284), where `OneLibraryFileRead` links. No listed program of the gate's list is touched by this run: the gate's step 7 runs those.

**MicroGPT under walk**, on the final library (`670f24f305` and later; C5's vocabulary without its two lines):

    explorations/coordinator/tools/mg-run.sh <tree>/tmp/mg y
    MicroGptAplQuick.txt: VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS rc=0 secs=253
    MicroGptFlatQuick.txt: VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS rc=0 secs=241
    MicroGptQuick.txt: VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS rc=0 secs=233

**The whole tracks**, on the final code (`ae9ccb91fe`; the later commits change `explorations/` only), one at a time:

    ant testSystem
    [junit] Tests run: 249, Failures: 0, Errors: 0, Skipped: 0   (and 246, 257, 253: 1,005 in four shards)
    BUILD SUCCESSFUL
    Total time: 13 minutes 21 seconds

    ant testQuick
    [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0   (and 263, 2071: the othercompiler, library and compiler tracks)
    BUILD SUCCESSFUL
    Total time: 17 minutes 5 seconds

    ant testOneLibrary
    [junit] Tests run: 175, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 523.762 sec
    BUILD SUCCESSFUL
    Total time: 8 minutes 48 seconds

In `testOneLibrary`, this rung's tests: 'link ... OneLibraryFileRead OK', 'run ... OneLibraryFileRead (2152ms) Passed', 'run ... OneLibraryListComprehension (2277ms) Passed', 'run ... OneLibraryMappedArrayReverse (2059ms) Passed', 'compile ... SizedScalarExtensionVectorChecked OK', 'compile ... XXXSizedVectorNumberFirstMinMaxChecked Saw expected failure', and `XXXOneLibraryLoopOverDefaultSeq`'s run 'REACHED' then its expected failure. The demos are the gather's (decision 11). The specification's examples (`ant testSpecData`) are the gate's.

## 10. What the specification settles, and sentences made false

- A getter is invoked with the field access syntax only (`Specification/basic/traits.tex:556`): R-1172's ten sites, and R-1360's walk half for run 2's rung W.
- A list comprehension gives its body's values in the generators' order (`Specification/basic/expressions/comprehensions.tex:89-99`): R-1352's answer, walk's, now compiled.
- The Meet Rule (`Specification/advanced/overloading.tex`, "Meet Rule", `:259`, for dotted methods `:417-425`), with each static parameter read within its bound (`:582-588`): R-1383's two getters at no meet; and the refusal of `MIN` and `MAX` under a method condition beside the generic block (section 5).
- `grep -rn '~1172\b\|~1352\b\|~1383\b\|~1342\b\|~1356\b' Specification --include=*.tex` prints nothing, and so does the same grep for 1377, 1397, 1398, 1419, 96 and 825. `grep -rn 'FileReadStream\|FileSupport\|ReadStream' Specification --include=*.tex` prints nothing: the library chapters' api listings are generated from the `.fsi` files at build time (`Specification/library/apis/`, not in the tree), so they follow the api with no sentence to change. The scalar extension's prose: no sentence of `Specification/` names the library's `Vector` scalar operators.

Sentences of the specification that this change makes false: none.

## 11. Old against new

Each program below ran on the old code (`explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40 <tree>/tmp/old-caches ...`, or the tree with the library file restored to the base's, as each section says) and on the new:

| program | old | new |
|---|---|---|
| `OneLibraryFileRead` (link, run) | link refused, R-1172's message | PASS |
| `OneLibraryListComprehension` (run) | `CastError` | PASS |
| `CovariantCollectionArmsWalk` (walk) | 'have no common supertype!' | PASS |
| `OpenParameterListComprehensionWalk` (walk, new assertions) | `CastError` | PASS |
| R-96's list and map probes (walk) | 'have no common supertype!' | 2 and 2 |
| `SizedScalarExtensionVectorChecked` (compile) | 'Right-hand side has type Array[\RR64,ZZ32\] ...' | compiles |
| the five tests (`fortress typecheck`, one library) | 1, 2, 7, 4, 4 errors | 0, 1, 0, 4, 4 (section 6) |
| `MappedArrayReverseWalk`, `OneLibraryMappedArrayReverse` | PASS | PASS |

## 12. Points to report reached

- Each row's fix as made, by file and member: section 1's table (`Library/FileSupport.fsi:100`, `Library/File.fsi:19-23`, `Library/FileSupport.fss`, `Library/CovariantCollection.fss:156-157`, `Library/FortressLibrary.fss:4055`, `:4080`, `Library/FortressLibrary.fsi:1790-1791`).
- Each test, failing on the base and passing after; each expected failure promoted: `XXXOneLibraryListComprehension` → `OneLibraryListComprehension` (with `OneLibraryListComprehensionLink.test` renamed inside); `XXXSizedScalarExtensionVectorChecked` → `SizedScalarExtensionVectorChecked`, its six unfixed bindings kept as `XXXSizedVectorNumberFirstMinMaxChecked`. `OneLibraryFileRead` red then green; `MappedArrayReverseWalk` and `OneLibraryMappedArrayReverse` green on both (section 4); new: `XXXOneLibraryLoopOverDefaultSeq` with its link (R-339), `XXXGenericTraitNumberFirstOperatorWalk` (NEW-Y-1), `TraitConditionBesideGenericOperatorWalk` (the rule).
- Each line of a test whose asserted value or spelling changed: section 6's list; `OpenParameterListComprehensionWalk.fss:17-18` (section 3); `CovariantCollectionArmsWalk.fss`, cases added (section 3).
- Each line of C5's vocabulary that R-1342's `Vector` half removes, before and after: `explorations/run-c5/fable/lib/ArrayAlgebra.fss:21` `opr +⟦nat n⟧(a: Vector⟦RR64,n⟧, x: RR64): Vector⟦RR64,n⟧ = each(fn e ⇒ e + x, a)` and `:22` `opr -⟦nat n⟧(a: Vector⟦RR64,n⟧, x: RR64): Vector⟦RR64,n⟧ = each(fn e ⇒ e - x, a)`, with their api lines `ArrayAlgebra.fsi:22-23`, removed; after, none: the library's `Vector` `+` and `-` take those calls. No model line changed.
- Each row that turned out not to be small: R-1342's number-first `+` and `-` and its `MIN` and `MAX` (section 5), R-1356 (section 5); their whole new lines in `record.md`.
- The count's and the distance's tables after the change, against the last landed gate's: equal, 0 and 0 (section 8).
- Each open row that cites a file edited, beyond the section's, and why it stays: `record.md`, "Open rows that cite a file this rung edited and stay"; and two that this rung's fix clears beyond its section, R-96 and R-825, proposed for closing (section 3; fork X3 says the rung fixes no row beyond its section's: these were not chosen, they follow from R-1352's fix, and their tests had to move with it).
- Each sentence of the specification made false: none (section 10).
- A reserved point: a program of the walk suite that changes its verdict besides this rung's tests and the five: `tests/OpenParameterListComprehensionWalk.fss`, green on the base, red under R-1352's fix as it stood, green with its two assertions respelled (section 3).

## 13. Decisions, each with the ways not taken

1. R-1172 by probe B's patch, applied unchanged (fork Y1). Not taken: restating `FileReadStream`'s members in the component's order; probe B's question 2, which the batch record settles by `Writer.fsi`'s form.
2. R-1352 by a function expression at `T` in `covariantCompr` (section 7, ways b and c not taken). Kept `CVSingleton` for `CovCollTest`.
3. R-825's and R-96's tests moved with R-1352's fix: `OpenParameterListComprehensionWalk`'s two `CastError` assertions became the elements' counts, and `CovariantCollectionArmsWalk` gained R-96's cases. Not taken: (a) a fix form that keeps walk's old singletons at the element's run-time type, as `CVSingleton(a: Any)` under walk gives, which would leave the compiled path's `Any` too, since one library serves both; (b) leaving the test red, which the gate refuses. Evidence: section 3.
4. R-1383's tests as pins, which pass on the base too, since no program observes the defect (section 4). Not taken: reporting the row as having no test.
5. R-1342: the vector-first `+` and `-` only. Not taken: all eight (walk refuses two kinds of pair, section 5); none (C5's two lines need the vector-first two, and they load and check). The test split rather than kept whole: the plain test asserts what holds, the expected failure what does not.
6. R-1356 reported, not fixed (section 5). Not taken: nine rewrites in the sized declarations and `scale`, which clear the test but leave the row's other operations raising; a `replica` at the element type, beside R-729's contested factories.
7. `StringPieces`'s `javaSubstr` line as the subscript `[2:]`, the value kept; not taken: exporting `javaSubstr` from `FlatString.fsi`, an api change beyond the section.
8. R-1419's line as the row's `fail("" || x)`; not taken: `fail[\()\]("" || x)`, R-747's workaround, which P-180 drops; the remaining refusal at `:36` is R-747's.
9. `ExportAlignedMembersWalk:121` by the row's form, `inOrder(zz)`; not taken: a typecase at `DelegatedIndexed`, since `:117` already reads a `String`'s `generator`.
10. The suite's candidates: the 59 programs of `tests/` outside the gate's list that write a list or set comprehension, import `File`, or call `.reverse`, and the eight walk tests this rung changed, less the `XXX` ones, each under both libraries.
11. The demos are not run here: the brief gives them to the gather on the merged tree.

## 14. Defects and their homes

- R-1172, R-1352, R-1383 (with no observing program), R-1342's vector-first half, R-1377, R-1397, R-1398, R-1419, R-96, R-825: home 1, the change repairs each; the test that closes each is in `record.md`.
- R-1342's number-first `+` and `-` and its `MIN` and `MAX`: home 2, `one_library_tests/XXXSizedVectorNumberFirstMinMaxChecked`, the row rewritten.
- NEW-Y-1, walk's refusal of a generic trait's number-first operator beside `AdditiveGroup`'s: home 2, `tests/XXXGenericTraitNumberFirstOperatorWalk.fss`, a new row.
- A `for` over the default seq compiled at `R = ()`, R-339's cause: home 2, `one_library_tests/XXXOneLibraryLoopOverDefaultSeq` (shown red once on a deliberate fix), R-339 rewritten with it as the reproducer.
- R-1356: home 2 as it stands, `tests/XXXMatrixScalarOwnNumberType.fss`, the row rewritten with the trace.
- R-747's new site, `maybeTest.fss:36` and `naturalsTest.fss:36`: the row's existing home, its new line in `record.md`.
- The refusal of `MIN` and `MAX` under a method condition beside the generic block: no defect, the rule's answer; asserted by `tests/TraitConditionBesideGenericOperatorWalk.fss`.
- The first R-1383 probe's observation that `ReversedIndexed`'s subscript reads the original's index (`r[0]` of the reversed mapped array printed 11, its first element; `opr[i:I] : E = self.g[i]`, `Library/FortressLibrary.fss:4254`), where `Indexed`'s doc comment says the reversed object is back to front from its lower bound (`:2232-2234`): read in the code and seen in a probe's print, not asserted; no row filed, a question for the record's next pass (the doc comment speaks of generation order or of subscripts, which it does not settle).

## 15. For the curator

- Fork: R-1342's `MIN` and `MAX` at a `Vector`. The record's way, functional methods under a method condition, is refused on both paths by the rule (section 5). Ways: (a) a trait that declares the two with `T` bounded by `StandardMin` and `StandardMax`, which `Vector` extends under a conditional `extends` entry (the third built `where` form), with walk's conditional extension R-774 beside it; (b) keep them unsized at a `Vector` (today). Evidence: `tests/TraitConditionBesideGenericOperatorWalk.fss`; `Specification/advanced/overloading.tex:582-588`.
- Fork: an `Indexed`'s `reverse` and its subscript. `Indexed`'s doc comment says "the reversed object from the lower bound to the upper bound is the original object from upper to lower" (`Library/FortressLibrary.fss:2232-2234`), and `ReversedIndexed`'s subscript reads the original's index (`opr[i:I] : E = self.g[i]`, `:4254`), so the reverse of a four-element array answers its first element at index 0 while it generates its last first (section 4's first probe, under walk and compiled). Readings: (a) the comment speaks of generation order, and the subscript is right; (b) it speaks of the subscripts too, and `ReversedIndexed`'s subscript should read `self.g[upper + lower - i]`. Not explored further here; no test pins either.
- Fork: R-1356's repair. Ways: (a) each of the eighteen casting sites (twenty at the worker's head) built at `T` by `matrix[\T,n,m\]()` or `vector[\T,n\]()` and `tabulate`; (b) `__DefaultMatrix`'s and `__DefaultVector`'s `replica` at their own element type; (c) the factories, R-729's contested question. Evidence: section 5's probe.

## For FACTS

In `record.md`, "FACTS.md": two new entries, the file loaders and the comprehension's singletons, and five sentences of F-450, F-443, F-119, F-264 and F-290 with the words that make them true.

## Commands worked out

- The candidate list for the compiled suite: section 13, decision 10; written by a script in `tmp/` from `explorations/compile-ladder/gate/suite-compiled.tsv` and `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`.
- A walk test's failing run on the base's library, when the tree holds the fix and the suite's other runs do not read the tree at that moment: `git diff <file> > tmp/x.patch && git checkout -- <file>`, the harness run, then `git apply tmp/x.patch`.

## Rules for the skills

- A `junit.sh` call with `FORTRESS_LIBRARY=one` compiles into `default_repository/caches-one`, which its `clean` step does not touch (it cleans `default_repository/caches`); a changed one-library component needs `OneLibraryComponents.test` first in the same call, which recompiles only the changed ones (166 s for `FortressLibrary`).
- A test program that writes a file leaves it beside `ProjectFortress/`: `OneLibraryFileRead.out` is ignored by git, `tests/FileReadWrite.fss`'s `testFile.txt` is not; remove it after a harness run.
