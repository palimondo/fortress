<!-- Whether a compiled call of an api function can itself reach the exporting component's own declarations at run time, as walk does, with no forwarder method and no change of the export rule (item 616, R-1098), answered on 2026-12-07 from `main` at `14ce42e55` by reading the checker, the code generator, the dispatch paper and git, and by seven probes compiled against the one library with private caches, three of them with the caller's class rewritten by hand into the call that such a change would emit. -->

# Can a compiled call reach the component's own declarations? (item 616, R-1098)

The question, from the brief: an api declares `println(a: Number)`, its component declares the name only at `println(a: Any)`; the export check accepts it, and a compiled `println(3)` of another component names `println(fortress.FortressLibrary$Number)`, which the component's class lacks, and dies with `NoSuchMethodError`. Can the compiled call itself reach the component's own declarations at run time, as walk does, so that neither a forwarder method nor a change of the export rule is needed? P-181 says: "A compiled call dispatches over every visible declaration of the name that its arguments can reach, whichever component declares it, as walk does". The facts before this note: `explorations/reviews/export-rule-616-evidence-2026-12-06.md` (here "the evidence file") and `explorations/reviews/export-rule-616-probes-2026-12-07.md`.

Each claim below is marked **run** (a probe of this note, its command and output beside the claim, its program in section 7) or **read** (the code, the paper or git, cited, with no run showing it).

## The answer

1. **How a call names an api function.** The checker chooses one declaration among the call's statically applicable candidates and types the call by its arrow; it keeps beside it only the candidates whose domain lies below that one's (`STypesUtil.scala:1184-1262`). With one kept, the code generator names the api's class, the plain name and the chosen declaration's own descriptor (`CodeGen.java:4588-4612`, `:1780-1790`): `println(k)` for `k: ZZ32` names `fortress/FortressLibrary.println:(Lfortress/FortressLibrary$Number;)` (run, P1). With several kept (F-406's case), the call names an overload method `f{...}` that the caller's own class holds, whose arms name each kept declaration's method at its own descriptor, the api's declaration for an imported name (`OverloadSet.java:2803-2828`; run, P7). No call names the exporting component's dispatch method for a declaration that the component lacks.
2. **What the component's class holds.** For each name and arity with several declarations of its own, one public static dispatch method per declaration that has others below it, under the plain name and **that declaration's own descriptor**, testing the arguments most specific first; the declaration's body moves to the name with the tag `♙` (`OverloadSet.java:378-521`, `:2138-2259`; `CodeGen.java:4301-4306`). `FortressLibrary` holds `println(Lfortress/AnyType$Any;)`, which tests `FortressLibrary$String` and calls `println(String)`, else `println♙(Any)` (run, P1's `javap`). So any call that names `println(Any)` already reaches the component's own declarations at run time: `println(a)` for `a: Any = 3` prints (run, P1), and P3's `pick(o)` runs the component's unexported `pick(x: String)` (run).
3. **The change and its cost.** Yes, the call itself can reach them: at a call whose chosen api declaration `d` the export check's cover drops, name instead the uncovered api declaration `w` above it, whose header the export check guarantees in the component, and cast the result to `d`'s return type where the two differ. The component's method at `w`'s header is its dispatch method over its own declarations below `w`, which by the Meet Rule runs what walk runs. The caller's class rewritten by hand into exactly that call prints what walk prints: `println(k)`, `println(b)` and the `pick` form (run, P2, P3). It needs no forwarder, no change of the export rule, nothing of the component, and only the api at the caller, so separate compilation holds. Its cost: the same retargeting at every site that names an api declaration's method: the direct call, the arms of a caller's overload method, a function reference's closure (blocked today by R-448), and rung D of climb batch 38 once built. A forwarder in the component covers the direct call, references and rung D's arms at one site; the arms' renaming of their principal member, a defect of its own (section 5), needs mending either way. Speed: a dispatch method of two declarations is 27 bytes, and HotSpot inlines it with its arm into the calling loop, "inline (hot)" (run, P5); 2×10^7 calls through it took 535 to 665 ms against 525 to 693 ms direct, no difference beyond the noise (run, smoke timing). It keeps P-181's run-time choice and the paper's deferral and confluence (`Papers/Dispatch/body.tick:830-833`, `:949-970`); it departs, as the forwarder does, from the paper's linking text, which binds a call to a definition of the declaration's own signature (`:1025-1026`, `:2110-2113`). Neither way closes a gap that P4 shows: the cover accepts a covering declaration whose return type is wider than the covered one's, and the retargeted call then dies with `ClassCastException` where walk reports the type error (run, P4).
4. **The team's history.** The team never made a call name a covering declaration (read). Its design from 2009 is the callee's dispatch method at the principal declaration's own header ("External (through API) references to f, must invoke the overloaded function", `15da8c5c0`, 2010-11-22). The call names the api declaration's plain name at its own descriptor since `0132bb60b` (2009-12-22), unchanged to `a874948ac`. Its one plan for an api name the component lacks was a forwarding wrapper in the component, a stub comment since 2009-10-27 (`CodeGen.java:8900-8907`). The cover that lets a wider declaration satisfy the api came on 2012-02-22 (`06b72ca72`) and touched no file of the code generator. The 2009 api-name wrappers (`b2563fe0e`) renamed at one descriptor and never reached a wider declaration (the evidence file, 5.4).

## Setup

- Tree: `main` at `14ce42e55`, not edited. The build `ProjectFortress/build/implementation.stamp` `b067f5bb3ac5…` (2026-11-30 07:49); the source commits after it are `a2fdc0b4b` (four lines of `LibraryBuiltin/NativeArray.fss`) and `a02c7396a` (citations in comments), neither in the code that this note runs.
- Compiled runs: `FORTRESS_LIBRARY=one`, private caches `tmp/probe-616/caches`, a copy of `default_repository/caches-one` (same stamp, the one library's fourteen jars). Walk runs: an empty private caches folder `tmp/probe-616/caches-walk`. Every call set up as the `fortress-repo` skill's build part says; `FORTRESS_THREADS=1`.
- Machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu MHz 2100.000; load 0.95 at the timing's start and 1.20 at its end; openjdk 25.0.4.1; no other run of this note beside it.
- The hand rewrite (P2, P3, P4): `Retarget`, a 50-line ASM program in scratch (whole text in section 7), which copies a compiled caller's jar and changes, in its class, the descriptor of each named `INVOKESTATIC`, adding a `CHECKCAST` to the old return type where the two differ. It changes the caller's bytes only: it stands for the code generator's change, which is not built.

## 1. How a compiled call names an api function (item 1)

### 1.1 The checker's choice (read)

- The candidates of a call are the declarations applicable to its arguments' static types, by subtyping or by coercion (`typedApplicationOfChecked`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:908-1100`, `candidatesOf` `:960`, `:1089`).
- `rewriteApplicand` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1222-1262`) types the reference by the most specific candidate's arrow (`addType(..., bestArrow)`) and keeps as its overloadings only the candidates that `isDynamicallyApplicable` passes (`:1184-1215`): those whose domain is a subtype of the best one's (`:1209-1211`). A candidate's domain holds the argument's static type, so what stays beside the best is a tie or a declaration reached by coercion (F-406), never a declaration that only the run-time type reaches. R-1141 records the same from the other side.
- `OverloadRewriteVisitor.forFnRefOnly` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadRewriteVisitor.java:100-147`): one overloading left, and the reference takes that declaration's unambiguous name (`:134-141`); several, and it takes a new name `f{...}`, for which the caller gets a `_RewriteFnOverloadDecl` (`:112-133`).

### 1.2 The code generator (read)

- `CodeGen.forFunctionalRef` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4449`) takes the arrow from the reference's type (`:4453`; at a call it is always an `ArrowType`, the best candidate's), and the class and method from `functionalRefToPackageClassAndMethod` (`:4588-4640`). For a name of an api it rebuilds the name from the api and the original name and asks `NamingCzar.idToPackageClassAndName` (`:4602-4609`; `NamingCzar.java:1964`): the api's class and the plain name. The link step renames the class to the component's where the names differ (F-22).
- It then calls `callStaticSingleOrOverloaded` (`:4568`, `:1758`), and `resolveMethodAndSignature` (`:1780-1800`) takes the descriptor of that arrow: `signature = NamingCzar.jvmMethodDesc(arrow, component.getName())` (`:1790`). Its other branch, an intersection type (`:1792-1796`), is reached by a function reference, not by a call (section 3.3).
- The two methods are the team's, unchanged: their text at `a874948ac` and on `main` hashes alike.

  ```
  $ git show a874948ac:ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java | awk '/private Pair<String, String> functionalRefToPackageClassAndMethod/,/^    }$/' | md5sum
  d964723effd646ed9c261b0065b1f45e  -
  $ awk '/private Pair<String, String> functionalRefToPackageClassAndMethod/,/^    }$/' ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java | md5sum
  d964723effd646ed9c261b0065b1f45e  -
  ```

  and `resolveMethodAndSignature` alike (`da8f704a2057ef540aca12b96b00521c` both).

### 1.3 Measured: what P1's calls name (run)

P1, `DwPrint`, prints a string, an `Any`, a `String`, a `Boolean` and a `ZZ32`. The calls that its class names, in order:

```
$ javap -c -cp $C/bytecode_cache/DwPrint.jar DwPrint | grep -o 'Method fortress/FortressLibrary\.println:([^)]*)[^ ]*'
Method fortress/FortressLibrary.println:(Lfortress/FortressLibrary$String;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
Method fortress/FortressLibrary.println:(Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
Method fortress/FortressLibrary.println:(Lfortress/FortressLibrary$String;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
Method fortress/FortressLibrary.println:(Lcom/sun/fortress/compiler/runtimeValues/FBoolean;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
Method fortress/FortressLibrary.println:(Lfortress/FortressLibrary$Number;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
Method fortress/FortressLibrary.println:(Lfortress/FortressLibrary$String;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
$ bin/fortress run DwPrint
REACHED
3
str
Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FVoid fortress.FortressLibrary.println(com.sun.fortress.compiler.runtimeValues.FBoolean)'
```

Each call names the declaration that the checker chose, at its own descriptor: `println(a)` for `a: Any` names `println(Any)` and prints; `println(b)` names the api's `println(Boolean)` and dies (R-1098, reproduced at `14ce42e55`).

### 1.4 The cases that already reach a dispatch method

- **The callee's own dispatch method, named by a declaration's header (run).** Whenever the chosen declaration has others below it in its own component, the component's method at its header is the component's dispatch method (section 2). So P1's `println(a)` and P3's `pick(o)` and `pick(p)` reach one: P3 prints `pick(o: Object = "s") = 2`, the component's unexported `pick(x: String)`. The call names a declaration; the dispatch happens in the callee.
- **F-406's overload method in the caller (run, P7).** Where the checker leaves several declarations, `CodeGen.for_RewriteFnOverloadDecl` (`:8729-8810`) writes into the caller's own class an `OverloadSet.AmongApis` over them (`:8786`), the declarations of an imported name taken from the api's index (`:8754-8759`), and the call names it (`:8794`, `forwardToPrincipal` `:8818-8840` for a call at another arrow). Its arms (`AmongApis.invokeParticularMethod`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2803-2828`) name each declaration's method in its owner's class at its own descriptor: the api's declaration for an imported name. At the set's principal member they name the owner's renamed body, `♙`, because the test reads the caller's own set (`:2821-2823`). P7's caller class, for `q(NarrowOf(1))` with an api's `q(x: Wide)` and `q(x: Any)`:

  ```
  $ javap -p -c -cp $C/bytecode_cache/CovSetUse.jar CovSetUse | grep 'CovSet\.'
        11: invokestatic  #73   // Method CovSet.q:(LCovSet$Wide;)Lfortress/FortressLibrary$String;
        19: invokestatic  #78   // Method CovSet."q?":(Lfortress/AnyType$Any;)Lfortress/FortressLibrary$String;
  ```

  (`javap` prints the tag `♙`, written `"\u2659"` at `Naming.java:1215`, as `?`.) So the one case that writes a dispatch method at the call dispatches over the api's headers, not over the component's declarations, and its principal arm bypasses the component's dispatch method: a defect (section 5).

No case names, for a declaration that the component lacks, a method that the component has.

## 2. What the component's class holds for an overloaded name (item 2)

### 2.1 Read

- The code generator collects the component's own functions (`augmentedFunctions.addAll(ci.functions())`, `CodeGen.java:487`) and keeps each name with several declarations, by number of parameters (`sizePartitionedOverloads`, `:570`, `:8933-8951`).
- `forComponent` calls `generateTopLevelOverloads` first (`:2292`, `:8857-8931`). For each name and arity, it makes an `OverloadSet.Local` and `split(true)` (`OverloadSet.java:378-494`): a declaration more general than every other is the set's principal member (`:425-428`); one with only some others below it is the principal member of a subset of itself and those (`:429-450`). Each such set is keyed by the name and the principal member's descriptor (`compute_overload_name`, `:521`). The team's comment on the subset (`:432-436`): "f will be the principal member of the overloaded function that results. External (through API) references to f, must invoke the overloaded function."
- `generateAnOverloadDefinition(s2, cw)` (`CodeGen.java:8892`; `OverloadSet.java:2138-2259`) writes, for each set with a principal member, a `public static` method named by the plain name (`s2 = NamingCzar.apiAndMethodToMethod(api_name, s)`, `CodeGen.java:8889`), at the principal member's own descriptor (`getSignature`, `OverloadSet.java:622-625`), whose body tests the arguments' run-time types most specific first (`generateCall`). A set without a principal member writes nothing (`:2160`).
- The declaration's own body, whose name and descriptor the dispatch method takes, moves to the name with `Naming.NON_OVERLOADED_TAG`, `"\u2659"` (`nonCollidingSingleName`, `CodeGen.java:4301-4306`; `Naming.java:1215`).

### 2.2 Measured (run)

The one library's component, from the copied caches:

```
$ javap -p -cp $C/bytecode_cache/fortress.FortressLibrary.jar fortress.FortressLibrary | grep -n 'println'
248:  public static com.sun.fortress.compiler.runtimeValues.FVoid println(fortress.AnyType$Any);
765:  public static com.sun.fortress.compiler.runtimeValues.FVoid println(fortress.FortressLibrary$String);
769:  public static com.sun.fortress.compiler.runtimeValues.FVoid println?(fortress.AnyType$Any);
773:  public static com.sun.fortress.compiler.runtimeValues.FVoid println();
$ javap -p -c ... fortress.FortressLibrary    (the method println(fortress.AnyType$Any))
         0: aload_0
         1: instanceof    #69                 // class fortress/FortressLibrary$String
         4: ifeq          15
         7: aload_0
         8: checkcast     #69                 // class fortress/FortressLibrary$String
        11: invokestatic  #155                // Method println:(Lfortress/FortressLibrary$String;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
        14: areturn
        15: aload_0
        16: checkcast     #13                 // class fortress/AnyType$Any
        19: invokestatic  #158                // Method "println?":(Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
        22: areturn
```

(`printlnWithThread` lines left out.) `println♙(Any)` is the body `println("" a)`. P3's component, `pick(x: Object)` beside its own `pick(x: String)`, holds the same form: `pick(fortress.FortressBuiltin$Object)` tests `FortressLibrary$String`, else calls `pick♙(Object)`, which answers 1.

So the dispatch method of an overloaded name has the plain name and the descriptor of the widest declaration of its set, the declaration that the export check requires at the api's header when the api declares it; a call at that header reaches the component's own declarations below it, exported or not.

## 3. The change that reaches the component's declarations, and its cost (item 3)

### 3.1 The change (design, read)

At a call whose chosen declaration `d` is an api declaration that the api's cover drops, by the export check's own rule (`coveredBy`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:613-621`: `oracle.lteq(f, g) && !oracle.lteq(g, f) && oracle.satisfiesReturnTypeRule(f, g)`), the code generator names an uncovered api declaration `w` with `d` below it, and casts the result to `d`'s return type where the two descriptors differ, as `forwardToPrincipal` casts (`CodeGen.java:8836`). The checker's choice and the call's type stay `d`'s.

Why it reaches the component's own declarations, and the same one as walk:

- The export check asks, for every uncovered api declaration, a component declaration with an equal header (`ExportChecker.scala:279-290`, `existsMatching` `:431-437`). So every component that passes it has a method at `w`'s header: its dispatch method over its declarations below `w`, or `w`'s body where none lies below (section 2).
- For an argument `v` in `d`'s domain, `w` applies too. The component's own set passed the overloading check, so the most specific of its declarations that apply to `v` lies below every one of them that applies, `w` among them; the dispatch method at `w` holds it and, testing most specific first, runs it. Walk binds the api's name to the component's whole overload set (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/BuildApiEnvironment.java:35`) and runs the same declaration. This is the paper's confluence argument: "if *m1* has more than one choice, the choice does not matter, thanks to the Meet Rule" (`Papers/Dispatch/body.tick:956`).
- The cover is a fact of the api alone, so a caller compiled against the api names a header that every component passing the check has: separate compilation holds, and nothing of the component is read.
- Where several uncovered declarations lie above `d`, each gives the same run, by the same argument; a fixed choice keeps the class's bytes stable.

### 3.2 The change made by hand: walk's output (run)

P2: P1's caller class with its two narrow calls renamed to `println(Lfortress/AnyType$Any;)`, nothing else changed:

```
$ java -cp $ASM:tool Retarget DwPrint.orig.jar $C/bytecode_cache/DwPrint.jar DwPrint fortress/FortressLibrary println "(Lfortress/AnyType\$Any;)$V" "(Lfortress/FortressLibrary\$Number;)$V" "(Lcom/sun/fortress/compiler/runtimeValues/FBoolean;)$V"
retarget println(Lcom/sun/fortress/compiler/runtimeValues/FBoolean;)Lcom/sun/fortress/compiler/runtimeValues/FVoid; -> println(Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
retarget println(Lfortress/FortressLibrary$Number;)Lcom/sun/fortress/compiler/runtimeValues/FVoid; -> println(Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
calls retargeted: 2
$ bin/fortress run DwPrint                 $ bin/fortress DwPrint.fss   (walk)
REACHED                                    REACHED
3                                          3
str                                        str
true                                       true
5                                          5
AFTER                                      AFTER
```

P3: R-1098's `pick` form with a narrower declaration that the api does not export. The api declares `pick(x: ZZ32)` and `pick(x: Object)`; the component declares `pick(x: Object): ZZ32 = 1` and `pick(x: String): ZZ32 = 2`. As compiled, `pick(k)` for `k: ZZ32` dies, 'NoSuchMethodError: ... CoveredApi.pick(com.sun.fortress.compiler.runtimeValues.FZZ32)'. With that one call renamed to `pick(Lfortress/FortressBuiltin$Object;)`:

```
$ bin/fortress run CoveredUse              $ bin/fortress CoveredUse.fss   (walk)
REACHED                                    REACHED
pick(o: Object = "s") = 2                  pick(o: Object = "s") = 2
pick(p: Object = 7) = 1                    pick(p: Object = 7) = 1
pick(k: ZZ32 = 3) = 1                      pick(k: ZZ32 = 3) = 1
AFTER                                      AFTER
```

The rewritten classes load and run under the JVM's default verification, which checks every class that a loader other than the boot loader defines (the caller's class here comes from `InstantiatingClassloader`, as P4's message shows).

### 3.3 Where the code generator would change (read; sized, not built)

1. **The direct call:** `forFunctionalRef` and `resolveMethodAndSignature` (`CodeGen.java:4449-4568`, `:1780-1800`). For a reference to a name of an api, with an `ArrowType` and no static arguments: the api's declarations of the name (`env.api(a).functions().matchFirst(...)`, as `:8757-8758` reads them), the cover by the export check's rule (best moved to one helper that both read, so that the check and the call cannot drift), the choice of `w`, `INVOKESTATIC` at `w`'s descriptor, and the cast (`InstantiatingClassloader.generalizedCastTo`). The code generator already builds an `OverloadingOracle` (`CodeGen.java:508`). Its limits are the forwarder's: a tuple parameter is one JVM parameter per element (F-378), so where `d` takes a tuple and `w` takes `Any` the two descriptors differ in length (`forwardToPrincipal` refuses the same, `:8825`); a generic declaration is called through a template class named by its schema; varargs; a functional method, which is an instance method of its trait's class. The export check's filter of names (`ExportChecker.scala:274-275`) bounds where the guarantee holds.
2. **The arms of a caller's overload method:** `AmongApis.invokeParticularMethod` (`OverloadSet.java:2803-2828`). An arm for a covered api declaration names `w`; and the principal arm's renaming to `♙` must not apply to another component's member (P7, section 5).
3. **A reference to the function as a value:** the closure class that the class loader makes from a `…$ENVELOPE$<arrow>` name calls the method at that arrow's descriptor (`CodeGen.java:4423-4442`). To call `w`'s method from a closure of `d`'s arrow, the name must carry both, a change of the class loader's naming. Today the code generator stops first: `pr: Number -> () = println` crashes it, 'IndexOutOfBoundsException' in `OverloadSet.join` from `resolveMethodAndSignature` (run, P6: R-448, which the ledger holds), where walk prints 3.
4. **Rung D of climb batch 38 (planned, not run).** It builds "the overload set of a call over every visible declaration of the name whose domain its argument types can reach, the unit's own and every import's, and dispatch over it at the call" (`explorations/coordinator/CLIMB-BATCH-38.md:909`). By reading: its arms would name the api's declarations as today's arms do, so `println(a)` at `a: Any = 3`, which prints today because it names `println(Any)`, would reach a `println(Number)` arm at run time and die, unless its arms name `w` as item 2 does.

The forwarder of way (b) (the evidence file, 7.4) is one public static method in the exporting component's class for each covered api declaration (six in the one library), at one site (`CodeGen.forComponent`, `:2294`). It serves forms 1, 3 and 4 above at once, because each keeps naming `d`'s header, and it serves callers compiled before it; form 2's renaming of the principal arm is a defect of its own (section 5), which either way must mend. The call-site way writes no method, but carries the same logic into every site that names an api declaration's method, and into the class loader for references.

### 3.4 The return type: a gap that neither way closes (run, P4)

The cover asks only that the covered declaration's return type lie below the covering one's (`satisfiesReturnTypeRule(f, g)`, `ExportChecker.scala:617`). So it accepts an api `f(x: ZZ32): ZZ32` and `f(x: Object): Object` met by a component's `f(x: Object): Object = "str"`. A call typed `ZZ32` can then get a string:

```
$ bin/fortress compile NarrowRet.fss ; bin/fortress compile NarrowRetUse.fss       (both exit 0)
$ bin/fortress run NarrowRetUse
REACHED
Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FZZ32 NarrowRet.f(com.sun.fortress.compiler.runtimeValues.FZZ32)'
$ java ... Retarget ... NarrowRet f "(Lfortress/FortressBuiltin\$Object;)Lfortress/FortressBuiltin\$Object;" "(Lcom/sun/fortress/compiler/runtimeValues/FZZ32;)Lcom/sun/fortress/compiler/runtimeValues/FZZ32;"
cast to Lcom/sun/fortress/compiler/runtimeValues/FZZ32;
$ bin/fortress run NarrowRetUse
REACHED
Caused by: java.lang.ClassCastException: class FlatString$FlatString cannot be cast to class com.sun.fortress.compiler.runtimeValues.FZZ32 ...
$ bin/fortress NarrowRetUse.fss   (walk)
REACHED
com.sun.fortress.exceptions.ProgramError: .../NarrowRetUse.fss:8:3-10:
RHS expression type String is not assignable to LHS type ZZ32
```

The text's rule asks each satisfying declaration's return type to be a subtype of the exported one's (`Specification/basic/components/source-code.tex:356-361`), which refuses this component; the team note (`:364-369`) says nothing of return types. A forwarder at `d`'s descriptor needs the same cast and fails alike. So whichever way builds the note's rule, its check needs a return clause as well; for the one library's six prints, all at `()`, no case arises.

### 3.5 The call's speed (run, P5)

P5 calls, in a loop of 2×10^7, an imported `viaDispatch(o)`, whose component method at `(Object)` is a dispatch method over `viaDispatch(x: Object)` and `viaDispatch(x: String)`, and an imported `direct(o)`, a single declaration. The caller names `SpeedApi.viaDispatch:(Lfortress/FortressBuiltin$Object;)` and `SpeedApi.direct:(Lfortress/FortressBuiltin$Object;)`. With `-XX:+UnlockDiagnosticVMOptions -XX:+PrintCompilation -XX:+PrintInlining`, C2's compile of each loop (tier 4, on-stack replacement):

```
2279 1344 %     4       SpeedUse::loopDirect @ 70 (257 bytes)
                              @ 133   SpeedApi::direct (5 bytes)   inline (hot)
2795 1345 %     4       SpeedUse::loopDispatch @ 70 (257 bytes)
                              @ 133   SpeedApi::viaDispatch (27 bytes)   inline (hot)
                                @ 19   SpeedApi::viaDispatch\u2659 (5 bytes)   inline (hot)
```

The dispatch method and the body that it calls are both inlined into the loop. Timings, three runs, each loop twice per run, ms for 2×10^7 calls (a smoke figure: the loop's boxing and `var` cells dominate it):

| run | direct | dispatch | direct | dispatch |
|---|---|---|---|---|
| 1 | 693 | 665 | 609 | 538 |
| 2 | 653 | 595 | 525 | 573 |
| 3 | 600 | 535 | 535 | 557 |

No difference beyond the noise. By this JDK's defaults (`java -XX:+PrintFlagsFinal -version`: `MaxInlineSize = 35`, `FreqInlineSize = 325`), a dispatch method of two declarations, 27 bytes, is inlined even where cold; one with more arms only where hot: P7b's dispatch method of three declarations is 42 bytes. The designers expected this: after inlining, the entry methods give "a not unreasonable implementation of the dispatch process as an executable discrimination tree. This is exactly the sort of thing one would expect from, say, a competent Java compiler" (`Papers/Dispatch/body.tick:2226-2230`). Against the forwarder (read, not built): the forwarder adds one frame of about 5 bytes, `direct`'s size here, inlined the same way; the call-site way enters the dispatch method directly.

### 3.6 Against P-181 and the dispatch paper (read)

- **P-181.** Its sentence on a compiled call asks which declarations the call dispatches over, "as walk does". The change gives walk's choice among the exporting component's declarations (P2, P3): the callee's half. The caller's half, another component's more specific declaration visible at the call, is R-1141's, which rung D builds; the change composes with it (3.3, item 4). The static stage stays an optimisation, as P-181's ground says (`Papers/Dispatch/body.tick:247-250`): the checker's choice and type stand, and only the JVM method named moves up to the header that the component is bound to have.
- **The paper, its run-time model.** "every function definition and every method definition is, in effect, required to defer (that is, possibly dispatch) to other functions or methods that are accessible within that component, applicable to the arguments received, and more specific than the function or method actually called" (`:830-833`); "It does not suffice to simply merge overload sets; we want a model that will preserve the structure of per-component accessibility" (`:869-871`). Its implementation rewrites each definition into an entry that defers down the lattice (`:962-970`), and a call into the entry of the statically most specific definition in its component, `C$f$k$entry` (`:1855-1866`). The component's dispatch methods are those entries; the change makes `w`'s entry "the function actually called".
- **The paper, its linking.** Its source language asks a component that exports an api to "provide a (concrete) definition corresponding to every declaration appearing in the API" (`:1025-1026`), and its link step binds an api's declaration to "the method definition ... within component D that has the same signature" (`:2110-2113`; for functions, the name's api prefix becomes the component's, `:2102-2106`). It has no place for an api declaration met only by a wider definition. The call-site way and the forwarder both extend it there, the first at the call, the second in the component; the exact header of way (d) follows it. The paper is dated 2011-04-07 in git (`08206debe`, gls, "Dispatch paper"), before the wider cover of 2012-02-22.

## 4. Whether the team did this or planned it (item 4, read)

| Date | Commit | What |
|---|---|---|
| 2009-04-29 | `4a66fd100` dr2chase | `class AmongApis`: overload sets whose members may come from several apis (`git log -S'class AmongApis'`, oldest). |
| 2009-06-15 | `9ee9bd1cd` dr2chase, "Fixed top-level overload naming" | The principal member and its subsets: "This overloaded function may have a member whose signature matches the overloaded function's signature"; "those can be referenced by name (the signature of the principal member)"; the body renamed by `mangleAwayFromOverload`, then `"$SINGLE"`. The renaming test was in `Local.invokeParticularMethod` (`if (getOverloadSubsets().containsKey(sig))`); by `52b62ecde`'s parent (2010-02) it stands in `AmongApis`, as on `main`. |
| 2009-07-10 | `7a75564c4` dr2chase | `nonCollidingSingleName`'s comment: "the overloaded name "wins" because if it is exported, this one is not" (`CodeGen.java:4294-4295` on `main`). |
| 2009-10-27 | `b2563fe0e` dr2chase | Wrappers under the api declarations' unambiguous names, each at its declaration's own descriptor, calling the plain name: a renaming, never a wider declaration (the evidence file, 5.4). The two stubs "Need wrappers for the API, too." and, after the component's dispatch method is written, "Need to check if the overloaded function happens to match a name in an API that this component exports; if so, generate a forwarding wrapper from the ????" (`CodeGen.java:2294`, `:8900-8907`). |
| 2009-12-22 | `0132bb60b` dr2chase | The wrappers switched off; `functionalRefToPackageClassAndMethod` names an api function by the api and its original name (its first form of `:4602-4609`, with the commented "Substitute" trace): the call names the plain name at the chosen declaration's descriptor ever since. |
| 2010-11-22 | `15da8c5c0` dr2chase | "f will be the principal member of the overloaded function that results. External (through API) references to f, must invoke the overloaded function." (`OverloadSet.java:432-436`). |
| 2010-11-24 | `0916f53c6` dr2chase | "Overloads are now dispatched using most-to-least-specific ordering". |
| 2011-04-07 | `08206debe` gls | The dispatch paper's text, the deferral model and the linking quoted in 3.6. |
| 2011-05-05 | `37ed23063` David Chase | The empty `generateUnambiguousWrappersForApi` call removed; the stub comments kept. Its "indirecting methods" are dotted methods' forwarders between traits and objects (its diff), not api names. |
| 2011-05-26 | `e84b3969b` David Chase | "Overloaded functions need to be compiled for the non-singleton subsets if the overloaded function is exported (i.e., is not specific to a use site in a component)." (`OverloadSet.java:271-276`). |
| 2012-02-22 | `06b72ca72` Guy Steele, "Numerous typechecker fixes" | The export check's cover that keeps the widest declarations (the evidence file, 5.2). Its stat lists Scala of the checker, `NodeFactory.java`, `FortressAstToConcrete.java` and tests; no file of the code generator or the runtime. |

Checks:

```
$ git grep -n -i 'coverOverloading\|uncovered\|covering' a874948ac -- ProjectFortress/src/com/sun/fortress/compiler/ ProjectFortress/src/com/sun/fortress/runtimeSystem/
(nothing)
$ git show a874948ac:ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java | awk '/static public class AmongApis extends OverloadSet/,/closureClassNameForGenericOverloadArm\(/' | md5sum
8920e822d561679f535225f903984a9f  -        (the same on main: the arms are the team's)
```

So the team's code never read the cover outside the checker, never named a covering declaration at a call, and left the one plan for an api name without an equal-header definition as a forwarding wrapper in the component, unwritten. The design that the call-site way builds on, a call at a declaration's header reaching the callee's dispatch method, is the team's from 2009-2010; and its 2011 paper states the deferral model that makes the retargeted call run walk's declaration.

## 5. Defects and findings

- **New, run (P7, P7b): a caller's overload method skips, or misses, another component's dispatch method.** Where the checker leaves a call several declarations of an imported name, the overload method that the code generator writes into the caller calls the set's principal member at its owner's renamed body `♙` (`OverloadSet.java:2821-2823`, the test reads the caller's own set). P7b, a component with `q(x: Wide)`, `q(x: Any)` and an unexported `q(x: Narrow)`: compiled `q(NarrowOf(1))` prints `q(Any)`, walk `q(Narrow)`. P7, a component with `q(x: Any)` alone (the api's `q(x: Wide)` covered): compiled 'NoSuchMethodError: ... CovSet.q♙(fortress.AnyType$Any)', walk `q(Any)`. No row holds it (`ledger-find:invokeParticularMethod`, `mangleAwayFromOverload`, `principal member`: none). Candidate row, checked by `ledger.py check --rows` (only its `?` number fails):

  ```
  | ? | a caller's overload method, written where the checker leaves a call several declarations, calls another component's member at its renamed body, not its dispatch method: a narrower declaration of that component never runs, and where it has none the call dies, 'NoSuchMethodError' | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | none | export rule 616 dispatch-way probe | siblings: R-1141, R-1098. `OverloadSet.AmongApis.invokeParticularMethod` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2821-2823` at 14ce42e55) tests its own set's key and names the owner's `q♙`. `q(NarrowOf(1))`, an api's `q(x: Wide)` and `q(x: Any)`, `Narrow` coercing to `Wide`: compiled `q(Any)`, walk `q(Narrow)`, for a component with an unexported `q(x: Narrow)`; with `q(x: Any)` alone, 'NoSuchMethodError: ... CovSet.q♙(fortress.AnyType$Any)', walk `q(Any)`. The designers' deferral: `Papers/Dispatch/body.tick:830-833`. Probes: `explorations/reviews/export-rule-616-dispatch-way-2026-12-07.md`, P7. |
  ```

  Its status leans on the paper and P-181, since the specification is silent on deferral within a component.
- **New, run (P4): the cover accepts a covering declaration with a wider return type** (3.4). Candidate row, checked alike:

  ```
  | ? | the compiled export check accepts an api function met only by a wider declaration whose return type is wider than the api declaration's: api `f(x: ZZ32): ZZ32` and `f(x: Object): Object`, met by `f(x: Object): Object = "str"`; a call typed `ZZ32` can get a `String` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/components/source-code.tex`, "Export Statements" | none | export rule 616 dispatch-way probe | siblings: R-1098, R-834. `uncoveredDeclarations` drops `f(x: ZZ32)` as covered, asking only `satisfiesReturnTypeRule(f, g)`, the narrow return below the wide (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:613-621` at 14ce42e55); the text asks each satisfying return type below the exported one (`source-code.tex:356-361`). `n: ZZ32 = f(k)`: compiled 'NoSuchMethodError' (R-1098), 'ClassCastException' with the call retargeted to `f(Object)` and cast; walk 'RHS expression type String is not assignable to LHS type ZZ32'. Probe: `explorations/reviews/export-rule-616-dispatch-way-2026-12-07.md`, P4. |
  ```

  Whether it is a row of its own or part of R-1098's question (which rule, and the note's rule with what return clause) is the coordinator's to judge.
- **Met, no new row:** R-1098 at `14ce42e55` (P1, P3, P4); R-448, a reference to an overloaded name as a value crashes the code generator (P6).
- **Read, no run shows it:** rung D's dispatch at the call, as planned, would extend R-1098's death to calls that print today (3.3, item 4).
- **Sentences of the specification made false:** none; nothing was changed. A fix of R-1098 by any way makes false the two Appendix I sentences that describe it (`Specification/appendices/changes.tex:4095-4100`, `:6592-6597`; the evidence file, section 9).

## 6. What stays unmeasured

- The code generator's change itself: not built. P2 and P3 rewrite only the caller's bytes, for top-level functions without static parameters at equal JVM arities; the tuple, generic, varargs and functional-method cases, the arms of a caller's overload method, and references are not run.
- The compile-time cost of computing the api's cover at each call of an api function with several declarations (a memo per api, name and arity would bound it).
- The speed where a dispatch method's `instanceof` profile is shared by many callers, as `FortressLibrary.println(Any)`'s is, and the speed of `println` itself (I/O-bound); P5's timings are a smoke figure of one loop shape.
- The forwarder: designed in the probe of 2026-12-05 (the evidence file, 7.4), not built here; its inlining is read, not measured.
- Rung D's interaction: read from its plan only.

## 7. The programs and the tool

Every compiled run: from the program's folder, `FORTRESS_LIBRARY=one FORTRESS_CACHES=$C ../../../bin/fortress compile X.fss` then `../../../bin/fortress run X`, with `C=<tree>/tmp/probe-616/caches`; every walk run: `FORTRESS_CACHES=<tree>/tmp/probe-616/caches-walk ../../../bin/fortress X.fss`; the rewrite: `java -cp ProjectFortress/third_party/asm/asm-9.10.1.jar:<tool> Retarget <orig.jar> $C/bytecode_cache/X.jar X <owner> <name> <to> <from>...`, with the compiled jar first copied aside. `V` is `Lcom/sun/fortress/compiler/runtimeValues/FVoid;`.

**P1, P2 (`DwPrint.fss`):**

```
component DwPrint
export Executable

(* The api's println at four static argument types, the Number one last. *)
run(): () = do
  println("REACHED")
  a: Any = 3
  println(a)
  s: String = "str"
  println(s)
  b: Boolean = (3 < 4)
  println(b)
  k: ZZ32 = 5
  println(k)
  println("AFTER")
end

end
```

**P3 (`CoveredApi.fsi`, `CoveredApi.fss`, `CoveredUse.fss`):**

```
api CoveredApi

pick(x: ZZ32): ZZ32
pick(x: Object): ZZ32

end
```

```
component CoveredApi
export CoveredApi

(* pick(x: ZZ32) of the api is met only by the wider pick(x: Object);
   pick(x: String) is the component's own, not exported. *)
pick(x: Object): ZZ32 = 1
pick(x: String): ZZ32 = 2

end
```

```
component CoveredUse
import CoveredApi.{ pick }
export Executable

run(): () = do
  println("REACHED")
  o: Object = "s"
  println("pick(o: Object = \"s\") = " pick(o))
  p: Object = 7
  println("pick(p: Object = 7) = " pick(p))
  k: ZZ32 = 3
  println("pick(k: ZZ32 = 3) = " pick(k))
  println("AFTER")
end

end
```

As compiled, `CoveredUse` names `CoveredApi.pick:(Lfortress/FortressBuiltin$Object;)` twice and `CoveredApi.pick:(Lcom/sun/fortress/compiler/runtimeValues/FZZ32;)` once; P3's rewrite renames the last to the first.

**P4 (`NarrowRet.fsi`, `NarrowRet.fss`, `NarrowRetUse.fss`):**

```
api NarrowRet

f(x: ZZ32): ZZ32
f(x: Object): Object

end
```

```
component NarrowRet
export NarrowRet

(* The api's f(x: ZZ32): ZZ32 is met only by this wider declaration,
   whose result is not a ZZ32. *)
f(x: Object): Object = "str"

end
```

```
component NarrowRetUse
import NarrowRet.{ f }
export Executable

run(): () = do
  println("REACHED")
  k: ZZ32 = 3
  n: ZZ32 = f(k)
  println("n = " n)
  println("AFTER")
end

end
```

**P5 (`SpeedApi.fsi`, `SpeedApi.fss`, `SpeedUse.fss`):**

```
api SpeedApi

viaDispatch(x: Object): ZZ32
direct(x: Object): ZZ32

end
```

```
component SpeedApi
export SpeedApi

(* viaDispatch has a narrower declaration below it in the component, so its
   method at (Object) is the component's dispatch method; direct has none. *)
viaDispatch(x: Object): ZZ32 = 1
viaDispatch(x: String): ZZ32 = 2
direct(x: Object): ZZ32 = 1

end
```

```
component SpeedUse
import SpeedApi.{ viaDispatch, direct }
export Executable

loopDispatch(o: Object, n: ZZ32): ZZ32 = do
  var acc: ZZ32 = 0
  var i: ZZ32 = 0
  while i < n do
    acc := acc + viaDispatch(o)
    i := i + 1
  end
  acc
end

loopDirect(o: Object, n: ZZ32): ZZ32 = do
  var acc: ZZ32 = 0
  var i: ZZ32 = 0
  while i < n do
    acc := acc + direct(o)
    i := i + 1
  end
  acc
end

run(): () = do
  o: Object = 7
  n: ZZ32 = 20000000
  t0 = nanoTime()
  a = loopDirect(o, n)
  t1 = nanoTime()
  b = loopDispatch(o, n)
  t2 = nanoTime()
  c = loopDirect(o, n)
  t3 = nanoTime()
  d = loopDispatch(o, n)
  t4 = nanoTime()
  println("direct " a " ms " ((t1 - t0) DIV 1000000))
  println("dispatch " b " ms " ((t2 - t1) DIV 1000000))
  println("direct " c " ms " ((t3 - t2) DIV 1000000))
  println("dispatch " d " ms " ((t4 - t3) DIV 1000000))
end

end
```

The inlining run set `JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=<tree>/tmp -XX:+UnlockDiagnosticVMOptions -XX:+PrintCompilation -XX:+PrintInlining"`, which `bin/run` passes to the JVM.

**P6 (`DwRef.fss`):** `run()` prints `REACHED`, binds `pr: Number -> () = println`, calls `pr(3)` and prints `AFTER`. The compile stops in `OverloadSet.join` (`OverloadSet.java:652`) from `CodeGen.resolveMethodAndSignature` (`:1797`) and `forFnRef` (`:4421`), 'IndexOutOfBoundsException: Index 0 out of bounds for length 0'; walk prints `REACHED`, `3`, `AFTER`.

**P7 and P7b (`CovSet.fsi`, `CovSet.fss`, `CovSetUse.fss`):**

```
api CovSet

trait Wide excludes { Narrow }
  coerce(x: Narrow)
end
trait Narrow excludes { Wide }
end
object WideOf(b: ZZ32) extends Wide end
object NarrowOf(s: ZZ32) extends Narrow end

q(x: Wide): String
q(x: Any): String

end
```

P7's component (P7b's differs only in its comment and its `q` lines, given after it):

```
component CovSet
export CovSet

trait Wide excludes { Narrow }
  coerce(x: Narrow) = WideOf(0)
end
trait Narrow excludes { Wide }
end
object WideOf(b: ZZ32) extends Wide end
object NarrowOf(s: ZZ32) extends Narrow end

(* The api's q(x: Wide) is met only by this wider declaration. *)
q(x: Any): String = "q(Any)"

end
```

P7b's `q` lines: `q(x: Wide): String = "q(Wide)"`, `q(x: Any): String = "q(Any)"` and `q(x: Narrow): String = "q(Narrow)"`.

```
component CovSetUse
import CovSet.{ ... }
export Executable

(* q(Any) takes the argument without coercion, q(Wide) by a coercion, so the
   checker leaves the call both declarations (F-406's form, across components). *)
run(): () = do
  println("REACHED")
  println(q(NarrowOf(1)))
  println("AFTER")
end

end
```

P7b's component class holds `q(fortress.AnyType$Any)` testing `CovSet$Narrow`, then `CovSet$Wide`, else calling `q♙(Any)`: the dispatch method that the caller's principal arm passes by.

**`Retarget.java`** (compiled with `javac -cp ProjectFortress/third_party/asm/asm-9.10.1.jar`):

```java
import java.io.*;
import java.util.*;
import java.util.jar.*;
import org.objectweb.asm.*;

/**
 * Probe tool, not the code generator: copies a jar, rewriting in one class each
 * INVOKESTATIC of owner.name whose descriptor is in the given list to the
 * descriptor `to`, so that the call names another declaration's method, and
 * casts the result to the old return type where the two differ.
 * Usage: Retarget in.jar out.jar Class owner name to from1 [from2 ...]
 */
public class Retarget {
    public static void main(String[] a) throws Exception {
        String in = a[0], out = a[1], cls = a[2] + ".class", owner = a[3], name = a[4], to = a[5];
        Set<String> from = new HashSet<String>(Arrays.asList(a).subList(6, a.length));
        int[] count = {0};
        try (JarInputStream jin = new JarInputStream(new FileInputStream(in));
             JarOutputStream jout = new JarOutputStream(new FileOutputStream(out))) {
            JarEntry e;
            while ((e = jin.getNextJarEntry()) != null) {
                byte[] b = jin.readAllBytes();
                if (e.getName().equals(cls)) {
                    ClassReader cr = new ClassReader(b);
                    ClassWriter cw = new ClassWriter(0);
                    cr.accept(new ClassVisitor(Opcodes.ASM9, cw) {
                        public MethodVisitor visitMethod(int acc, String n, String d, String s, String[] x) {
                            return new MethodVisitor(Opcodes.ASM9, super.visitMethod(acc, n, d, s, x)) {
                                public void visitMethodInsn(int op, String o, String mn, String md, boolean itf) {
                                    if (op == Opcodes.INVOKESTATIC && o.equals(owner) && mn.equals(name) && from.contains(md)) {
                                        System.out.println("retarget " + mn + md + " -> " + mn + to);
                                        String oldRet = md.substring(md.indexOf(')') + 1);
                                        md = to; count[0]++;
                                        super.visitMethodInsn(op, o, mn, md, itf);
                                        String newRet = to.substring(to.indexOf(')') + 1);
                                        if (!oldRet.equals(newRet) && oldRet.startsWith("L")) {
                                            System.out.println("cast to " + oldRet);
                                            super.visitTypeInsn(Opcodes.CHECKCAST, oldRet.substring(1, oldRet.length() - 1));
                                        }
                                        return;
                                    }
                                    super.visitMethodInsn(op, o, mn, md, itf);
                                }
                            };
                        }
                    }, 0);
                    b = cw.toByteArray();
                }
                jout.putNextEntry(new JarEntry(e.getName()));
                jout.write(b);
                jout.closeEntry();
            }
        }
        System.out.println("calls retargeted: " + count[0]);
    }
}
```

P2 and P3 ran an earlier copy without the cast; their old and new return types are the same, so the two copies write the same bytes for them.
