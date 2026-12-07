<!-- The review's four probes on item 616 (R-1098), run on 2026-12-07 in a worktree seeded from `main` at `aa41be33d` with private caches: the six api prints struck, compiled against the one library and run, and under walk; the exact export check over the compiler's prelude, the one library's fourteen components and the compiler-test components with their own api; and R-1098's `pick` form under that check. -->

# The probes on item 616 (R-1098): the six api prints struck, and the exact export check

The probes are those of Fable 5.1's review, `explorations/reviews/evidence/export-rule-616/fable-review-2026-12-07.md`, "Probes before the ask", run as stated except where a section says otherwise. The evidence file they complete is `explorations/reviews/export-rule-616-evidence-2026-12-06.md`. Nothing of `main`'s tree and none of the shared caches was changed; the worktree and its scratch were removed afterwards.

## Setup

- Base build: a clean worktree at `aa41be33d`, built by `ant compileAll`, the library order and a walk run (`fortress-repo` skill, worktrees part); the worktree seeded from it, detached, by `explorations/coordinator/tools/seed-worktree.sh <base-build> <worktree> -`. Every call set up as the skill's build part says; JDK 25.0.4.1; 4 CPUs.
- Every run used a private caches folder of its own under the worktree's `tmp/`, made empty or copied from the worktree's seeded caches; `FORTRESS_CACHES` and `-Dfortress.caches` both name it.
- The six struck (probes 1 and 2, and probe 3's second one-library run), in the worktree only:

  ```diff
  --- a/Library/FortressLibrary.fsi
  +++ b/Library/FortressLibrary.fsi
  @@ -2732,12 +2732,6 @@ println(a: String): ()
   errorPrint(a: String):()
   errorPrintln(a: String): ()
   
  -print(a:Number):()
  -println(a:Number):()
  -errorPrintln(a:Number):()
  -print(a:Boolean):()
  -println(a:Boolean):()
  -errorPrintln(a:Boolean):()
   print(a:Any):()
   println(a:Any):()
   errorPrint(a:Any):()
  ```

- The exact export check (probes 3 and 4): the uncovered filter at `ExportChecker.scala:279` and `:282` dropped, so that each api function declaration needs a component declaration with an equal header (`existsMatching`, `:431-437`). A copy of the file with this change was compiled alone into a scratch class folder, `EX`, put first on the class path (`java -cp "$CP" scala.tools.nsc.Main -classpath "$CP" -d $EX -encoding UTF-8 -nowarn ExportChecker.scala`, `CP` from `bin/fortress_classpath`); the build was not touched.

  ```diff
  @@ -276,10 +276,10 @@
           // f should be in this component
           if ( fnsInComp.firstSet.contains(f) ) {
             val overloadingInAPI =
  -            uncoveredDeclarations(overloadingChecker, toSet(fnsInAPI.matchFirst(f)))
  +            toSet(fnsInAPI.matchFirst(f)).collect { case SDeclaredFunction(fd) => fd }
             val compFns = toSet(fnsInComp.matchFirst(f))
             val overloadingInComp =
  -            uncoveredDeclarations(overloadingChecker, compFns)
  +            compFns.collect { case SDeclaredFunction(fd) => fd }
  ```

  Probe 4 shows that the class folder took effect: the same compile refuses under it and passes without it.

## Probe 1: the six struck, compiled against the one library and run

The fourteen components of the one library compiled with the six struck and the check as on `main`, in `OneLibraryComponents.test`'s order, into an empty private folder: each `java ... -Dfortress.caches=$C -cp "$CP" com.sun.fortress.Shell compile <component>.fss` from `ProjectFortress/one_library_tests`, with `FORTRESS_LIBRARY=one`; all fourteen exit 0 and write their fourteen jars, `fortress.FortressLibrary.jar` among them. So the component passes the check as on `main` once the api lacks the six.

Each program then compiled (`Shell compile P.fss`) and ran (`bin/fortress run P`) against those jars; `javap -c -cp $C/bytecode_cache/P.jar P` gives the declarations that its class calls.

| Program (whole text below) | The print it calls, by `javap` | Output |
|---|---|---|
| `OneLibraryHalf.fss`, `println(q)` for `q: QQ = 1/2` | `println:(Lfortress/AnyType$Any;)` | `REACHED`, `1/2`, exit 0 |
| `PrInt`, `println(k)` for `k: ZZ32 = 5` | `println:(Lfortress/AnyType$Any;)` | `5`, exit 0 |
| `PrBool`, `println(b)` for `b: Boolean = (3 < 4)` | `println:(Lfortress/AnyType$Any;)` | `true`, exit 0 |
| `PrLit`, `println(3)` | `println:(Lfortress/AnyType$Any;)` | `3`, exit 0 |
| `PrAny`, `println(a)` for `a: Any = 7` | `println:(Lfortress/AnyType$Any;)` | `7`, exit 0 |
| `PrOwn`, `println(x)` for `x: Byte`, a program's `value object Byte(b: ZZ32) extends Number` with `getter asString(): String = "Byte " b` | `println:(Lfortress/AnyType$Any;)` | `Byte 7`, exit 0 |
| `PrRest` (added: the other four of the six), `print(k)`, `print(b)`, `errorPrintln(k)`, `errorPrintln(b)` | `print:(Lfortress/AnyType$Any;)` twice, `errorPrintln:(Lfortress/AnyType$Any;)` twice | `5true` on standard output, `5` and `true` on standard error, exit 0 |
| `ProjectFortress/tests/printTests.fss` | none: the compile stops | 'Error trying to close method scope' (below) |
| `printTestsBound` (added: `printTests.fss` with each tuple bound first) | `print:()`, `print:(Lfortress/FortressLibrary$String;)`, `print:(Lfortress/AnyType$Any;)` six times, and the same for `println` | `Hello1(1,2)(1,2,3)`, then 'AbstractMethodError' at the four-element tuple, exit 1 (R-1263) |

The four forms are the probe note's own programs of 2026-12-05, reused as written. That note measured them on `main` at `6895901c3`: `PrInt`, `PrBool` and `PrLit` died with 'NoSuchMethodError', and `PrAny` printed `7`. The old code here reproduces `PrInt`'s death (below).

```
$ FORTRESS_LIBRARY=one ... Shell compile OneLibraryHalf.fss; bin/fortress run OneLibraryHalf
REACHED
1/2
$ javap -c -cp $C/bytecode_cache/OneLibraryHalf.jar OneLibraryHalf | grep -o 'Method fortress/FortressLibrary\.println:([^)]*)'
Method fortress/FortressLibrary.println:(Lfortress/AnyType$Any;)
Method fortress/FortressLibrary.println:(Lfortress/FortressLibrary$String;)
```

```
$ FORTRESS_LIBRARY=one ... Shell compile PrOwn.fss; bin/fortress run PrOwn
REACHED
Byte 7
AFTER-OWN
```

So every number, the boolean and a program's own type below `Number` reach `println(a:Any)`, whose body `println("" a)` prints them: `"" q` prints the half compiled, and `"" x` uses the program's own `asString`. The output equals walk's (probe 2).

**`printTests.fss` as stated does not compile.** The run stops in the code generator at its tuple arguments, `print ((1,2))` and the rest, each a tuple expression at a parameter of type `Any`: R-1080, which holds with or without the six (its notes: 'The same on the base's code'):

```
$ FORTRESS_LIBRARY=one ... Shell compile printTests.fss
Exception in thread "main" java.lang.Error:
.../printTests.fss:18:11-36:4: Error trying to close method scope.
,     INVOKESTATIC fortress/FortressLibrary.print (Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
```

The listing that the error prints shows `print 1` already naming `print(Any)`. In its place ran `printTestsBound`, the same calls with each tuple bound first to a variable of type `Any`, as R-1080's notes advise. Its pairs and triples print through `print(a:Any)`, as under walk; at the four-element tuple the run dies:

```
$ FORTRESS_LIBRARY=one ... Shell compile printTestsBound.fss; bin/fortress run printTestsBound
Hello1(1,2)(1,2,3)java.lang.AbstractMethodError
Caused by: java.lang.AbstractMethodError: Receiver class FlatString$FlatString does not define or inherit an implementation of the resolved method 'abstract fortress.FortressLibrary$String ||?0(\=Tuple?fortress\|AnyType\%Any,fortress\|AnyType\%Any,fortress\|AnyType\%Any,fortress\|AnyType\%Any?)' of interface fortress.FortressLibrary$String.
```

That death does not come from the strike: the call is `print(a:Any)` on a value of static type `Any` with or without the six, and the same program's core, `PrTuple4` (`t: Any = (1, 2, 3, 4)`, `println(t)`), dies alike on the old code (below). The one library's component declares `String`'s `||` at tuples of four, five and six elements (`Library/FortressLibrary.fss:4695-4700`), and its api only at `()`, pairs and triples (`Library/FortressLibrary.fsi:2653-2655`), so `FlatString`, compiled against the api, lacks them (R-1263, R-1264).

**The old code, for comparison** (the base build, the six present: `explorations/coordinator/tools/old-fortress.sh <base-build> <private-caches> ...` with `FORTRESS_LIBRARY=one`, the fourteen compiled first into the empty private folder, each exit 0):

```
$ old-fortress.sh ... compile PrInt.fss; old-fortress.sh ... run PrInt
REACHED
Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FVoid fortress.FortressLibrary.println(fortress.FortressLibrary$Number)'
$ old-fortress.sh ... compile PrTuple4.fss; old-fortress.sh ... run PrTuple4
REACHED
Caused by: java.lang.AbstractMethodError: Receiver class FlatString$FlatString does not define or inherit an implementation of the resolved method 'abstract fortress.FortressLibrary$String ||?0(\=Tuple?...
```

## Probe 2: the six struck, under walk

Run as stated, without the whole suite: the skill's tests-running part asks for one only after an edit of the Java or Scala of the checker, of walk, of a shared phase or of a native helper, and leaves an edit of the library to the edit's own tests.

The programs of the interpreter suite that print a number or a boolean: the 57 files of `ProjectFortress/tests/` that the probe note's classifier found (its "sure" list, `printTests.fss` and `NumberPrintTest.fss` among them), with their 36 `.test` files, through the harness in one JVM, the cache cold, in the worktree with the six struck:

```
$ COLD_CACHE=1 explorations/compile-ladder/rung-inference-walk/harness-one.sh <scratch> <the 57 .fss and 36 .test files>
# harness-one 2026-12-07T00:27:59Z; tree aa41be33d; nproc=4; load 4.86 3.85 2.56; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=4; cache empty
. interpret tmp/p2h/tests/printTests
Hello1(1,2)(1,2,3)(1,2,3,4)(1,2,3,4,5)(1,2,3,4,5,6)
OK (57 tests)
```

Nine programs run directly under walk on the old code (the base build, by `old-fortress.sh`, the six present) and on the worktree (the six struck), each with a private cache, their standard output and error compared byte for byte: `printTests`, `NumberPrintTest`, `PrInt`, `PrBool`, `PrLit`, `PrRest`, `PrOwn`, `OneLibraryHalf` and `PrTuple4`. Every pair exits 0 and is the same:

```
$ old-fortress.sh <base-build> <old-caches> printTests.fss > printTests.old.out; FORTRESS_CACHES=<new-caches> bin/fortress printTests.fss > printTests.new.out; cmp ...
old printTests rc=0
new printTests rc=0
same printTests (110 bytes)
same PrTuple4 (31 bytes)
```

Walk prints `PrTuple4`'s tuple, `(1,2,3,4)`, where the compiled run dies. So walk does not change with the six struck, as R-841 predicts: walk binds an exported function by its name alone (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildApiEnvironment.java:28-55`).

## Probe 3: the exact export check

### The compiler's prelude first

The library order into an empty private folder, with the exact check first on the class path, from `ProjectFortress`: `java ... -Dfortress.caches=$C -cp "$EX:$CP" com.sun.fortress.Shell compile <X>.fss` for `LibraryBuiltin/AnyType`, `LibraryBuiltin/CompilerBuiltin`, `../Library/CompilerLibrary`, `../Library/CompilerAlgebra` and `../Library/CompilerSystem`. Each exits 0, prints nothing and writes its jar:

```
=== LibraryBuiltin/CompilerBuiltin 00:20:29
=== exit 0 00:20:44
=== ../Library/CompilerLibrary 00:20:44
=== exit 0 00:20:53
-rw-r--r--  1 root root 263250 Dec  7 00:20 fortress.CompilerBuiltin.jar
```

So the exact check refuses nothing of the prelude's three components and `CompilerSystem`, and asks no repair of the prelude's text (P-38).

### The one library's fourteen components

With the six present, `FortressLibrary` alone, `FORTRESS_LIBRARY=one`, an empty private folder, from `ProjectFortress/one_library_tests`: `java ... -cp "$EX:$CP" com.sun.fortress.Shell typecheck ../../Library/FortressLibrary.fss`. It refuses the six and nothing else:

```
    Component FortressLibrary exports API FortressLibrary
    but does not define all declarations in FortressLibrary.
    Missing declarations: {print(a:Number):() at .../Library/FortressLibrary.fsi:2735:1-18,
                           println(a:Number):() at .../Library/FortressLibrary.fsi:2736:1-21,
    ...                    errorPrintln(a:Boolean):() at .../Library/FortressLibrary.fsi:2740:1-26}
```

The listing names the six lines, `:2735` to `:2740`, and no seventh. With the six struck, all fourteen, in `OneLibraryComponents.test`'s order, each `typecheck` under the exact check into one empty private folder: each exits 0 and prints nothing.

```
=== exact one ../../Library/FortressLibrary.fss 00:27:34
=== exit 0 00:29:06
=== exact one ../../Library/OneShotFlag.fss 00:30:51
=== exit 0 00:30:53
```

### The compiler-test components with their own api

Every component of a gated compiled test folder that has an api of its own name: 64 in `compiler_tests/` and 5 in `other_compiler_tests/` (`library_tests/` and `one_library_tests/` have none; the 16 apis of `parser_tests/` have no component of their name). Each `typecheck`ed from its own folder against the prelude, in a copy of the prelude caches above, once under the exact check and once under the check as on `main`. Every one of the 69 gives the same exit code and the same output under both:

```
ApiPostfixExponentOpCompiledApi.fss exact 0  | plain 0
XXXExportOperatorHeader.fss exact 255 DNDA | plain 255 DNDA
XXXExportSetOfDeclarations.fss exact 255 DNDA | plain 255 DNDA
DIFFER: []
```

(`DNDA`: the output holds 'does not define all declarations'.) 51 pass under both. 18 are refused under both: 5 by a function's missing declaration (`ExportBoolStaticArgDiffers`, `XXXExportOperatorFunctionalMethod`, `XXXExportOperatorHeader`, `XXXExportOperatorStaticParamName`, `XXXExportSetOfDeclarations`), 8 by a trait's or object's ('The following declarations in API ... are not matched'), and 5 before the export check, by their api's type hierarchy or `comprises` clause (`Compiled10.pAPI`, `Compiled2.e`, `Compiled5.bp`, `Compiled5.bq`, `Compiled5.y`).

So beyond the six, the exact check refuses nothing in the components that it reached.

### What the probe does not reach

- The five test components above that stop before the export check.
- Names that `isCheckedName` and `isDeclarationName` skip (`ExportChecker.scala:274-275`), and an api variable of arrow type, which the check still compares with `coverOverloading` (`:250-251`); the change touches only the top-level functions.
- The one library's components beyond the fourteen, which the brief does not name (the probe note of 2026-12-05 ran 26 of them in its own way).
- Trait and object members, which the check already matches header for header (`equalListMembers`, `ExportChecker.scala:844-871`); it never compares a component's extra member with the api's overloads (R-1264).

## Probe 4: R-1098's `pick` form against the prelude, under the exact check

R-1098's notes: "an api `pick(x: ZZ32)` and `pick(x: Object)`, a component `pick(x: Object)`, `pick(3)` dies; walk prints 1". Written as three files in a scratch folder:

```
api CoveredApi

pick(x: ZZ32): ZZ32
pick(x: Object): ZZ32

end
```

```
component CoveredApi
export CoveredApi

pick(x: Object): ZZ32 = 1

end
```

```
component CoveredUse
import CoveredApi.{ pick }
export Executable

run(): () = do
  println("REACHED")
  println(pick(3))
end

end
```

Against a copy of the prelude caches of probe 3, under the exact check: the component is refused, the run-time death replaced by this refusal.

```
$ java ... -cp "$EX:$CP" com.sun.fortress.Shell compile CoveredApi.fss
/.../CoveredApi.fss:1:11-20:
    Component CoveredApi exports API CoveredApi
    but does not define all declarations in CoveredApi.
    Missing declarations: {pick(x:ZZ32):ZZ32 at /.../CoveredApi.fsi:3:1-19}
File CoveredApi.fss has 1 error.
```

Under the check as on `main`, in another copy: both compile, exit 0, and the run dies; under walk, the program prints 1.

```
$ java ... -cp "$CP" com.sun.fortress.Shell compile CoveredApi.fss; ... compile CoveredUse.fss; bin/fortress run CoveredUse
REACHED
Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FZZ32 CoveredApi.pick(com.sun.fortress.compiler.runtimeValues.FZZ32)'
$ bin/fortress CoveredUse.fss
REACHED
1
```

A test for way (d) would take this form: `CoveredApi` with `compile` and `compile_err_contains=does not define all declarations in CoveredApi`.

## The programs

The probe note's four forms, reused: `PrInt`, `PrBool`, `PrLit` and `PrAny`, each `run()` printing `REACHED`, then the form, then `AFTER-...`, as the table above gives them. `OneLibraryHalf.fss` is `ProjectFortress/one_library_tests/OneLibraryHalf.fss`, and `printTests.fss` is `ProjectFortress/tests/printTests.fss`, each copied unchanged. The others, whole:

```
component PrOwn
export Executable

(* A program's own number type, below Number, with its own asString. *)
value object Byte(b: ZZ32) extends Number
  getter asString(): String = "Byte " b
end

run(): () = do
  println("REACHED")
  x: Byte = Byte(7)
  println(x)
  println("AFTER-OWN")
end

end
```

```
component PrRest
export Executable

(* The other four of the six: print and errorPrintln of a ZZ32 and of a Boolean. *)
run(): () = do
  println("REACHED")
  k: ZZ32 = 5
  b: Boolean = (3 < 4)
  print(k)
  print(b)
  println()
  errorPrintln(k)
  errorPrintln(b)
  println("AFTER-REST")
end

end
```

```
component PrTuple4
export Executable

(* A four-element tuple printed through println at Any. *)
run(): () = do
  println("REACHED")
  t: Any = (1, 2, 3, 4)
  println(t)
  println("AFTER-TUPLE4")
end

end
```

`printTestsBound` is `printTests.fss` renamed, with `t2: Any = (1,2)` to `t6: Any = (1, 2, 3, 4, 5, 6)` bound at the top of `run()`, and `print t2` to `print t6` and `println t2` to `println t6` in place of the tuple calls.

## Defects

- **R-1263, new**: compiled against the one library, `||` of a `String` and a tuple of four, five or six elements dies, 'AbstractMethodError' at `FlatString`, so `println(t)` for `t: Any = (1, 2, 3, 4)` dies; walk prints `(1,2,3,4)`. On the old code too (probe 1). Its record: a deferred defect that the specification settles, so a gated `XXX` test in the change that next edits the library; this probe edits no file of the original tree.
- **R-1264, new**: the compiled export check accepts a component's trait that overloads an exported member with a member that its api does not export, which `source-code.tex:423-428` forbids; `FortressLibrary`'s `String` is such a trait, and the component passes the check (probe 3). Its record as R-1263's.
- R-1080, met by `printTests.fss` (probe 1); no new row.
- R-1098, reproduced on the old code at `aa41be33d` (`PrInt`, probe 1); with the six struck, the one library's cases print.
