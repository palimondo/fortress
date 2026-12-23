<!-- The adversarial review of colliding JVM names, area of the class loader and the run time: each site where distinct instances or declarations share one JVM name or cache key, with its probe and its run. -->

# Colliding JVM names: the class loader and the run time

Area: `runtimeSystem/InstantiatingClassloader.java`, `Instantiater.java`, `MethodInstantiater.java`, `RTHelpers.java`, `RttiTupleMap.java`, and the descriptors in `compiler/runtimeValues/RTTI*.java`. Paths below are under `ProjectFortress/src/com/sun/fortress/` unless they start with `explorations/`. Line numbers are at `abc2778730`.

Runs were made in a worktree seeded from `/home/user/fortress-base42` (8b74a844c4, the same code as `abc2778730`), with `FORTRESS_THREADS=1`. Each probe was compiled and run on the compiler's prelude and again with `FORTRESS_LIBRARY=one`; both gave the same result. Each was also run under walk. Probes are in `explorations/reviews/jvm-name-collisions-2026-12-17/probes/`.

The run time keeps two caches of instances of generic code, and neither checks a hit against the instance that the caller wants. Both are keyed by a number made from the static arguments. Two instances that get one number share one entry, and the second caller gets the first caller's instance. The loader's own map from class names to classes is exact, but its stamping of a template writes methods without checking that distinct declarations stay distinct.

## Site 1. A generic method's instance cache is keyed by a 64-bit hash of its static arguments' text

Where. The call site computes `MagicNumbers.hashStringLong` of the text of its static arguments, with the static type of the receiver first (`compiler/codegen/CodeGen.java:9242`; at load time for symbolic arguments, `runtimeSystem/MethodInstantiater.java:232`). The finder that the code generator writes returns the table's entry for that number if there is one (`compiler/codegen/CodeGen.java:4023-4100`, the `get` at `:4064`). On a miss, `RTHelpers.loadClosureClass(long, BAlongTree, String)` loads the class that it wants and then still returns the table's entry for the number if another thread put one (`runtimeSystem/RTHelpers.java:128-155`, the `get` at `:136`). There is one table for each generic method, and the class name is never compared.

Kind: wrong result.

Probe: `probes/LoaderMethodHash.fss`. An object `Holder` has `pick[\X\](): Any = Marker[\X\]`. The program calls `pick` at two object types, `Tvouafossg深` and `Tybrndbggz靯`. The names were found by `probes/HashCollide.java` in under a second: the texts `⟦LoaderMethodHash$Holder,LoaderMethodHash$Tvouafossg深⟧` and `⟦LoaderMethodHash$Holder,LoaderMethodHash$Tybrndbggz靯⟧` both hash to 8097432090069901467. `javap -c -p` of the program's class shows `ldc2_w ... long 8097432090069901467l` before both calls.

    $ bin/fortress compile LoaderMethodHash.fss && bin/fortress run LoaderMethodHash
    pick[Tvouafossg深] gives Marker[Tvouafossg深]
    pick[Tybrndbggz靯] gives Marker[Tvouafossg深]
    WRONG: the second call ran the first call's instance

    $ bin/fortress LoaderMethodHash.fss          # walk
    pick[Tvouafossg深] gives Marker[Tvouafossg深]
    pick[Tybrndbggz靯] gives Marker[Tybrndbggz靯]
    RIGHT

The hash is not strong. Each step multiplies the state by a constant and adds the next character's product into the low 32 bits only (`useful/MagicNumbers.java:470-494`). So two states that agree in their high 32 bits after the multiplication can be made equal by the choice of one last character. `HashCollide` hashes a million random names up to their last character, and pairs the states by those 32 bits. For a pair, it solves for the two last characters. It needs one free character from a large set, here a CJK or Hangul letter, which Fortress identifiers allow (`parser/Unicode.rats:19`). With ASCII names alone, a collision costs a generic search of about 2^32 hashes.

Reach. Every compiled call of a generic method goes through such a finder, with written or inferred static arguments. microGPT's programs and their vocabularies call generic methods, as `t.map[\RR64\](...)` and `matrix[\RR64,s,s2\]()` in C4's `explorations/run-c4/src/FlatArrays.fss:26` and `:42`. By chance, a collision among K instances of one method has a probability of about K²/2^65, so no ordinary program meets it. Nothing in the language bounds it, and the answer is wrong with no error. The representation work does not change these keys: they are texts of Fortress types, not JVM descriptors.

## Site 2. A dispatch method's generic arm keeps its instances by a sum of serial numbers

Where. `RTHelpers.loadClosureClass(BAlongTree, String, RTTI[])` keys an instance by the sum, over the static arguments, of each descriptor's serial number times `MagicNumbers.a(place)` (`runtimeSystem/RTHelpers.java:160-182`, the sum at `:164`). A hit is returned at `:168` without a check. Serial numbers come from one global counter, in the order in which descriptors are made (`compiler/runtimeValues/RTTI.java:20`, `:34`, `:50`). The callers are a dispatch method's generic arm, one table for each generic declaration (`compiler/OverloadSet.java:1886-1944`), and a call at an opened size, one table for each call (`compiler/codegen/CodeGen.java:10179`).

Kind: crash. Every place where a static argument varies also varies the class of an argument. So the wrong instance's `apply` casts an argument to another class and fails. I found no form that gives a wrong value without a cast first.

Probe: `probes/LoaderSumKey.fss`. Twenty objects `O0` to `O19` get their descriptors made in order, by calls of a generic `touch[\A\](a: Box[\A\])` beside `touch(a: Any)`. Then `pick[\A, B, C, D, E, F\](a: Box[\A\], ..., f: Box[\F\])` beside a plain `pick` at six `Any` parameters is called at (O2, O9, O0, O0, O0, O2) and then at (O0, O0, O19, O19, O3, O0). The arguments are held as `Any`, so that the dispatch method instantiates the generic declaration when the call runs. `probes/SumKeyRelations.py` finds, by LLL, the vector d = (2, 9, -19, -19, -3, 2) with the sum of d[i] times a(i) equal to 0. The two calls' serial numbers differ by a multiple of d. With a copy of `RTHelpers` that prints each key, put first on the class path of one run, the descriptors of O0 to O19 have serial numbers 1, 3, 5, up to 39, and both calls have the key 47025946774:

    SUMKEY 47025946774 MISS args 5:LoaderSumKey$O2 19:LoaderSumKey$O9 1:LoaderSumKey$O0 1:LoaderSumKey$O0 1:LoaderSumKey$O0 5:LoaderSumKey$O2
    SUMKEY 47025946774 HIT LoaderSumKey⚙$\=pick⟦LoaderSumKey\%O2,LoaderSumKey\%O9,...⟧... args 1:LoaderSumKey$O0 1:LoaderSumKey$O0 39:...

The run with the tree's own code:

    $ bin/fortress compile LoaderSumKey.fss && bin/fortress run LoaderSumKey
    first call done
    Caused by: java.lang.ClassCastException: class LoaderSumKey$\=Box⟦LoaderSumKey\%O0⟧ cannot be cast to class LoaderSumKey$\=Box⟦LoaderSumKey\%O2⟧ ...
        at \=AbstractArrow⟦Tuple⟦LoaderSumKey\%Box⟦LoaderSumKey\%O2⟧,...⟧.apply(Unknown Source)

    $ bin/fortress LoaderSumKey.fss              # walk
    first call done
    RIGHT

The sum is injective in practice for one or two static arguments. The shortest relation that LLL finds has largest entry 31347 for three arguments, 393 for four, 116 for five, 19 for six and 14 for seven. Serial numbers follow the order in which descriptors are made. So whether two instances collide varies with the library, with the program's earlier work, and, with more than one thread, from run to run.

Reach. C4's vocabulary declares overloaded generic operators with up to three static parameters (`explorations/run-c4/src/FlatArrays.fss:22-26`). A call reaches the generic arm only where its static types leave the choice to the run. A collision at three arguments needs serial numbers about 31,000 apart, so microGPT's programs do not meet it as they stand. The representation work does not touch this key.

## Site 3. Stamping an instance at a tuple writes a second method at the elements without a check

Where. `Instantiater.visitMethod` (`runtimeSystem/Instantiater.java:137-208`). Where a method's one parameter has a type parameter's type and the instance puts a tuple there, the stamp also writes a method at the tuple's elements that calls the original (`:189`). In a class, it writes this method without looking at the methods already written. Only an interface's element methods are checked against the set `written` (`:83`).

Kind: crash. The two declarations do coincide at this instance in the language too, so this is not a collision that only the JVM makes. The fault is where the refusal comes: the checker accepts the declarations and the instance, and the loader fails with a JVM error.

Probe: `probes/LoaderTupleDuplicate.fss`. `object Q[\T\]` declares `m(x: T)` and `m(a: ZZ32, b: ZZ32)`, and the program makes `Q[\(ZZ32, ZZ32)\]`.

    $ bin/fortress compile LoaderTupleDuplicate.fss && bin/fortress run LoaderTupleDuplicate
    Q[String] made: generic
    java.lang.ClassFormatError: Duplicate method name "m" with signature "(Lcom.sun.fortress.compiler.runtimeValues.FZZ32;Lcom.sun.fortress.compiler.runtimeValues.FZZ32;)Lfortress.CompilerBuiltin$String;" in class file LoaderTupleDuplicate$\=Q⟦Tuple⟦...FZZ32,...FZZ32⟧⟧

    $ bin/fortress LoaderTupleDuplicate.fss      # walk
    Q[String] made: generic
    ... Overloading of m(a:FortressLibrary.ZZ32,b:FortressLibrary.ZZ32) ... and m(x:T) ... fails because their parameter lists have the same types

The checker refuses the same shape at sizes, `m(v: V[\n\])` beside `m(v: V[\3\])`, 'Invalid overloading of m in object Q' (a trial run, not kept). It accepts the shape at a tuple.

Reach. Not microGPT's programs. The representation work could reach the stamp's lack of a check, which is the point of this site. The stamp turns Fortress types into JVM descriptors by substituting text, and nothing checks that the declarations of a template stay distinct after it. Once value types are flattened to their fields' JVM types (P-191, P-192), two declarations with distinct Fortress domains can get one descriptor in an instance. An example is `m(x: T)` beside `m(r: RR64)` in `Q[\T extends V\]`, where `V` is a value object of one `RR64` field. That is a ClassFormatError for a valid program. No run shows it yet: a run after the flattening lands would.

## Site 4. Stamping renames an operator method by an `opr` static argument

Where. `Instantiater.visitMethod` renames each method by the instance's `opr` arguments (`runtimeSystem/Instantiater.java:140`, `oprs.getMethodName`), with no check against the class's other methods.

Kind: suspicion. Probe: `probes/LoaderOprMethod.fss`, an object `Q[\opr ODOT\]` with `opr ODOT` and `opr +` at one domain, made at `Q[\+\]`. Today the compiled checker crashes before code generation (ledger R-1366): 'ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id' at `SNodeUtil.scala:197`. Walk refuses the instance when it is made: '... fails because their parameter lists have the same types'. Once R-1366 is fixed, a run of this probe would show whether the stamp writes two methods `+` at one descriptor. Reading the stamp, I expect a ClassFormatError. Not reached by microGPT's programs.

## Site 5. Union forwarders

Where. `InstantiatingClassloader.instantiateUnion` (`runtimeSystem/InstantiatingClassloader.java:1974-2105`) intersects the interfaces of a union's members in a `HashSet<Class>` (`:1987`). It reads each interface's `getDeclaredMethods` (`:2015`), and keeps the last method seen for each name and descriptor (`:2036`).

Kind: bytes only, in memory. The forwarder names whichever interface it met last, then calls it with `invokeinterface` by name and descriptor. The receiver class has one method of that name and descriptor, so the same method runs whichever interface is named. The union classes are made at load and not written to disk, unless `fortress.bytecodes.expanded.directory` or the expanded jar is set. No run can show a difference. Read; no probe.

## Site 6. The order in which component classes are initialised

Where. `InstantiatingClassloader.componentClasses` (`runtimeSystem/InstantiatingClassloader.java:185-219`) lists a program's components breadth-first, in the order in which the classes of each jar name them in their constant pools. `FortressExecutable.initializeInRootTask` initialises them in that order (`runtimeSystem/FortressExecutable.java:117-118`). A component class's static initialiser fills each numeral's place by the program's own coercion, which it calls in place (`compiler/codegen/CodeGen.java:9684-9689`; read).

Kind: suspicion, order only. The order follows the code generator's emission order, not a rule of the language. Given one compile, it is reproducible. A run would show it with two imported components, each with a numeral coercion that prints. The compiled output would follow the constant-pool order of the main class, and walk's would follow evaluation. Not reached by microGPT's programs, which have no printing coercions.

## Checked, not sites

- The descriptor factory of a generic type keeps its descriptors in a `RttiTupleMap`, keyed by the identities of the argument descriptors (`runtimeSystem/RttiTupleMap.java:92-104`). It pushes `null` for each `opr` argument (`runtimeSystem/InstantiatingClassloader.java:2843-2885`). That is not a collision: the descriptor class itself is named by its `opr` arguments (`runtimeSystem/MethodInstantiater.java:126`), so each operator instance has its own table. Read.
- An instance's class name is built from each argument descriptor's `className()` (`runtimeSystem/RTHelpers.java:18-53`; `compiler/runtimeValues/RTTI.java:55`, `TupleRTTI`, `ArrowRTTI`, `RTTIsize`). A size's text starts with a digit or a minus sign, and no Fortress name does (`MethodInstantiater.isSizeLiteral`, `:160`). A tuple's and an arrow's names agree where the language's types agree: one tuple parameter and several parameters, and `()` and no parameter. Sizes are folded to numerals before a name is made (`runtimeSystem/Naming.java:1253-1272`). The loader keeps one class per name (`InstantiatingClassloader.java:257-266`). I found no two distinct types with one name. Read.
- A size's descriptor is kept by its text (`compiler/runtimeValues/RTTIsize.java:24-33`): one per text. Read.
- Serial numbers are no longer repeated across threads: the counter is an `AtomicLong` (`compiler/runtimeValues/RTTI.java:20`; ledger R-415, FIXED).

Seen in passing, in another area: three generic methods of one object that differ only in their bounds stop code generation with 'duplicate entry: BoundsTrial⚙$H☝m⟦⟧✉$\=✚Arrow⟦Tuple⟦☝,X⟧,fortress\|CompilerBuiltin\%String⟧.class'. This is the method form of ledger R-1212, which codegen-dispatch.md and generated-names.md also cite. A function value of an overloaded name dispatched the same on both paths in a trial.

## Decisions

- To read serial numbers and keys, I put a copy of `RTHelpers.java` that prints each key first on the class path of one run, in my worktree's `tmp/`. Every result quoted as the tree's own comes from a run without that copy. No decision of the curator covers instrumented runs.
- For the hash collision, I let the last character of each name be a CJK or Hangul letter, which the grammar allows. An ASCII-only collision would need about 2^32 hashes and would show nothing more.

## For FACTS

- A compiled generic method's instances are cached in a table for each method, keyed only by `MagicNumbers.hashStringLong` of the text of its static arguments, the receiver's static type first. A hit is returned without a check against the instance wanted (`compiler/codegen/CodeGen.java:4064`, `runtimeSystem/RTHelpers.java:136`). Limits: both libraries; a collision needs two texts with one 64-bit hash, made on purpose with one free Unicode letter in each name. Defect: no ledger row yet; `probes/LoaderMethodHash.fss` shows it. A later worker would get wrong that this cache is exact. Section "Site 1" of this report.
- A dispatch method's generic arm and a call at an opened size cache instances by the sum of each argument descriptor's serial number times a constant for its place. A hit is returned without a check (`runtimeSystem/RTHelpers.java:160-182`). Limits: six static arguments collide at serial numbers within 19 of each other, three only at about 31,000. A collision is a `ClassCastException` in every form tried. Defect: no ledger row yet; `probes/LoaderSumKey.fss` shows it. Section "Site 2".
- The class loader's stamp writes, in a class instantiated at a tuple, a method at the tuple's elements without checking the class's other methods (`runtimeSystem/Instantiater.java:189`). Defect: no ledger row yet; `probes/LoaderTupleDuplicate.fss` shows a `ClassFormatError` where walk refuses the instance. Section "Site 3".

## Commands

- `java -cp ProjectFortress/build:<dir> HashCollide '<prefix>' '<suffix>' <name length> <names> <seed>`, compiled from `probes/HashCollide.java`, with a UTF-8 locale (`LC_ALL=C.UTF-8`, `-Dsun.jnu.encoding=UTF-8`). It prints pairs of names whose static-argument texts share one `hashStringLong`. `java ... HashCollide check S...` prints each text's hash.
- `python3 -I probes/SumKeyRelations.py` prints, for each number of static arguments, a short vector that the closure key's constants send to 0.
- An instrumented run of a compiled program: `java -Xss64m -Dfile.encoding=UTF-8 -cp "<scratch classes>:$(bin/run_classpath | tail -1)" com.sun.fortress.runtimeSystem.MainWrapper P`, from the program's folder. This is what `bin/run` does, with a scratch folder first on the class path.

## Rules for the skills

- A call whose static types fix a generic declaration's static arguments is instantiated by name at compile time, and does not reach a dispatch method's generic arm. To probe the arm, declare a plain overload whose parameters are `Any`, and pass the arguments held as `Any`, as `compiler_tests/GenericBesidePlainStatic.fss` does. With parameter types that `Any` meets, such as a bare type parameter, the checker instantiates at `Any` instead. Evidence: the first two forms of `LoaderSumKey.fss` never called `loadClosureClass`, as the instrumented run showed.

## Questions for the curator

None.

## Findings, most serious first

1. Wrong result: a generic method's instance cache is keyed by a 64-bit hash of its static arguments' text, with no check on a hit. Two built names make the second call run the first call's instance, on both libraries (`probes/LoaderMethodHash.fss`; `CodeGen.java:4064`, `:9242`; `RTHelpers.java:136`).
2. Crash: a dispatch method's generic arm keys instances by a sum of serial numbers, with no check on a hit. Six static arguments whose descriptors' serial numbers lie within 19 of each other collide, and the run dies with a `ClassCastException` (`probes/LoaderSumKey.fss`; `RTHelpers.java:160-182`).
3. Crash: stamping an instance at a tuple writes a duplicate method, so the JVM refuses the class where walk refuses the instance (`probes/LoaderTupleDuplicate.fss`; `Instantiater.java:189`). The stamp has no check that a template's declarations stay distinct, so flattened value types (P-191, P-192) can collide there.
4. Suspicion: stamping by an `opr` argument can name two operator methods alike, behind R-1366 (`probes/LoaderOprMethod.fss`; `Instantiater.java:140`).
5. Suspicion, order only: component classes are initialised in constant-pool order (`InstantiatingClassloader.java:185-219`).
6. Bytes only, in memory: union forwarders name the last interface seen in a hash set (`InstantiatingClassloader.java:1987-2036`).
