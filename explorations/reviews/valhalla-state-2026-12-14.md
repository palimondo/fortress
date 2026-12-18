<!-- The state of Project Valhalla on 2026-12-14, read from its primary sources, and what it means for the representation program (P-191, P-192): what JDK 28's value objects give, what stays deferred (null-restricted flat storage, specialized generics), whether early-access experiments can run from this container, and the smallest probe that would test the curator's "Valhalla ships and Fortress is at the forefront" against an early-access build. Written on 2026-12-14 by an Opus research probe for the curator's question of that day, from `main` at `e188e9ab72`; it refreshes section 9 of `reviews/speed-roadmap-2026-11-20.md` and its evidence `C-jvm-state.md` §4. Web pages were read on 2026-12-14 over the container's proxy (curl; WebFetch was refused with 403 by openjdk.org). Two runs of the tree were made, read-only: the stored CC64 program with the verifier's log, and the same program with two class files raised to version 51 in a scratch copy of the caches. Nothing of the tree was changed. Marks: "(read in source)" is a claim read in OpenJDK's code with no run here; "(inferred)" is this note's reasoning; "(speculation)" is a guess about the future. Paths are under `explorations/` unless they start with `Library/`, `ProjectFortress/` or `Specification/`; Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. -->

# The state of Valhalla, and what it means for Fortress (2026-12-14)

## 1. For the curator

**The state, in five lines.**

1. Value objects (JEP 401) and strict fields (JEP 539) are integrated in JDK 28 as a **first preview**. JDK 28 has been in Rampdown Phase One since 2026-12-03 and ships on 2027-03-09 [S3, S4, S5].
2. JDK 28 **flattens** a value object into an array or a mutable field only if its fields plus a null flag fit in **64 bits**. A `double` and its flag do not fit, so an array of `RR64` boxes or of `CC64` stays an array of pointers. **Scalarization**, fields carried in registers across calls, has no size limit, but it happens only in C2 and only where the descriptor names the concrete value class [S1, S6, S20].
3. **Null-restricted and non-atomic flat storage** is a draft with no target. It would give flat 128-bit `CC64` arrays. Its prototype of January 2026 is "not the final version" [S7, S12].
4. **Specialized generics** (the "Parametric JVM") have no JEP and no date. Their last design note dates from April 2021. JEP 401 itself says that a field of generic type `T` "is not flattenable", and that where a parameter of a value class type "is reliably scalarizable", "a parameter of type Object or T is not" [S1, S2, S10, S14].
5. The project promises "a steady stream of enhancements across multiple JDK releases" and gives no date for leaving preview. Valhalla has taken 12 years and 8 months from its approval (2014-07-07) to its first preview in a release (2027-03-09). Specialized generics have now waited 12.5 years [S2, S15, S17].

**The verdict on the mapping: a convergent path, and ahead of Java in one layer.**

- The representation program and Valhalla solve the same problem in the same shape:
  - a flat layout chosen by type;
  - fields passed as scalars;
  - equality by bits;
  - a zero for a type that consents to one;
  - indivisible large values unless a type opts out.
  Section 6 shows each of these with its sources.
- **The loader's stamping is not reinvention.** It is the layer that the JVM does not give and will not give soon. A stamped generic class already names the concrete value class in its descriptors: `PrimitiveArray⟦CC64,2048⟧.get` answers `LCC64MandelbrotStored$CC64;` (measured, section 5). That is exactly what JEP 401 requires before it will scalarize, and Java's own erased `Box<T>` cannot have it. So stamping is what would let Valhalla's optimizations reach Fortress's generic code at all.
- Valhalla could later replace only **the payload-and-box layer** beneath the table and store seam:
  - multi-slot entries and the carrier, by C2's scalarized calling convention;
  - flat fields in value objects;
  - one day, the multi-slot store, by a null-restricted, loosely consistent flat array.
- It replaces nothing of the table, the trigger, the store of one-slot types, the transactions, the sizes or walk.
- So building the nine batches now is not wasted work. Waiting for Valhalla would wait on dates that the project itself does not give.

**Can we start now? Yes, from this container.**

- jdk.java.net/28 serves an early-access build, Build 28 of 2026-12-10, which includes JEP 401.
- Its 244 MB Linux tarball answered `200 OK` over the proxy (section 4.1).
- No network change is needed.

**The proposed first experiment.** E0 to E2 in section 8, about 1 to 1.5 rungs, with no change to the tree.

- In Java on the EA build, compare these layouts of `CC64` on the stored Mandelbrot kernel:
  - an identity `CC64[]`;
  - a value `CC64[]`;
  - a null-restricted, loosely consistent flat array, made through the JDK's internal API;
  - our interleaved `double[]`.
- For each, measure the layout, the allocation in each pass and the time, and run an orbit that is not inlined to test scalarization.
- Then turn the compiled `CC64` class, and the one superclass in its way, into value classes, and run `CC64MandelbrotStored` on JDK 28 with `--enable-preview`.

**A finding on the way, which does not wait for Valhalla.**

- Every class file of the compiled path that this note measured is version 50.0, and the class files do carry stack-map tables.
- Seven classes of the one library's number objects fail the JVM's type-checking verifier. HotSpot then falls back to the old verifier. The JVM specification allows that fallback at version 50.0 and at no other version.
- Raised to version 51, `ZZ32` fails to load with `VerifyError: Bad return type` (section 5.2).
- So no version raise is possible until these frames are fixed: not stage 6's, not M9's, and not one for `invokedynamic`. The cause, read in the code, is the class writer's fallback to `java/lang/Object` (`compiler/codegen/ManglingClassWriter.java:39-55`).
- The skill's sentence that the rewriting "keeps no stack-map frames" (`fortress-repo/references/compiler.md:101`) gives the wrong reason.

## 2. What the record held, and what this note refreshes

- Speed roadmap §9 (2026-11-20) planned stage 6: JDK 25 through stage 5, then a probe branch on JDK 28's preview, landed only if a probe shows the boxes gone. It held as unverified one secondary source's doubt that value classes leave preview by JDK 29 (`reviews/speed-roadmap-2026-11-20.md:253-284`).
- Its evidence, `C-jvm-state.md` §4, read JEP 401 at its 2026-08-07 text. It inferred that an array of a value class of two floats or two doubles is not flattened in JDK 28.
- This note confirms that inference from HotSpot's code (section 3.2) and extends it: one `double` with its null flag does not fit either.
- The JDK 29 doubt stays unverified. No primary source gives a date for leaving preview (section 3.7).
- PLAN phase 6 keeps the Valhalla stage open behind "one seam ... so a later store — pooled, off-heap or Valhalla's — is a table and store swap, not a language change" (`coordinator/PLAN.md:142`). P-192 and P-191 fix the representation program. Its rungs and nine batches are in `representation-design/00-rungs.md`. Section 6 tests PLAN's sentence layer by layer.

## 3. The state today, from the project's own sources

### 3.1 JEP 401 and JEP 539: integrated in JDK 28, first preview

- JEP 401, "Value Objects (Preview)": Status Integrated, Release 28, created 2020-08-13, updated 2026-08-07. It is "a preview language and VM feature" [S1].
- JEP 539, "Strict Field Initialization in the JVM (Preview)": Integrated, Release 28, updated 2026-08-07 [S8].
- The Valhalla page's entry of August 2026: "JEP 401 ... and JEP 539 ... are now integrated and will be included in JDK 28! Try out value objects today with an early-access JDK 28 build" [S2].
- The JDK 28 page, updated 2026-12-03, says the release is "in Rampdown Phase One. The overall feature set is frozen." Its schedule:
  - Rampdown Phase Two, 2027-01-14;
  - Release Candidate, 2027-02-04;
  - General Availability, 2027-03-09.
  Its features include 401, 539 and 548, the Vector API in its thirteenth incubator [S3].
- So JDK 28 is the first preview round, with no earlier preview in a release.
- Before integration, the project published EA builds from its own branch:
  - `26-jep401ea2`, announced 2025-10-27 as one that "fully implements JEP 401" [S18];
  - `27-jep401ea3+1-1`, of 2026-03-11, "based on an incomplete version of JDK 27" [S5].
  Mainline JDK 28 EA builds now supersede them (section 4.1).
- Under `--enable-preview` the JDK's own wrappers (`Integer`, `Double`, …), `Optional` and the `java.time` classes become value classes. Without it they "behave just as they did in JDK 27" [S1].

### 3.2 Flattening: what happens today, at which sizes, and when it tears

**What JEP 401 promises** [S1, 2026-08-07]:

- "A flattened reference must always be read and written atomically ... On common hardware architectures, this limits the size of mutable fields that store flattened references to no more than 64 bits."
- "The fields of a value class, by contrast, do not have this atomicity limitation."
- Flattening and scalarization "are optimizations, not language features. You cannot directly control them".

**What the project's own performance page adds** [S6, 2026-08-07]:

- "value objects with 64 bits or more of field data cannot normally be flattened";
- "Variables that are polymorphic ... cannot be flattened and are not typically scalarized. This includes variables in generic APIs ... Future work will allow generic code to be optimized for each instantiation that uses a different value class type."

**What HotSpot does in the `jdk28` stabilization branch** (read in source at its head `ef828cf7fb`; no run here) [S20]. HotSpot computes up to four flat layouts for a concrete value class (`classfile/fieldLayoutBuilder.cpp:1190-1272`):

| layout | when HotSpot offers it | size rule |
|---|---|---|
| null-free, non-atomic | the class is not required to be atomic (it opts out with `@LooselyConsistentValue`), or it is "naturally atomic", which means one field and no inherited fields (`:1191-1197`, `:1206-1209`) | the payload, any size |
| null-free, atomic | always computed | the payload rounded up to a power of two must be at most `MAX_ATOMIC_OP_SIZE` = `sizeof(uint64_t)`, 8 bytes (`fieldLayoutBuilder.hpp:55`; `.cpp:1212-1217`) |
| nullable, atomic | the default for a plain `V[]` and for a mutable `V` field | the payload plus a null marker byte, rounded up to a power of two, at most 8 bytes (`:1265-1271`); disabled outright for `java.lang.Double` and `java.lang.Long` (`:1219-1227`, JDK-8382361) |
| nullable, non-atomic | only for a strict final field, in a container that is itself atomic (`:92-98`) | the payload plus the marker, any size |

What follows for Fortress's types, as plain JDK 28 value classes in a plain array (inferred from the table):

| our type | payload | nullable atomic layout | flat in a plain `V[]`? |
|---|---|---|---|
| `ZZ32`, `NN32`, `RR32`, `Char`, `Boolean` | 4 bytes or fewer | 5 bytes, rounded to 8 | yes |
| `RR64`, `ZZ64`, `NN64` | 8 bytes | 9 bytes, rounded to 16 | **no** |
| `CC64(re: RR64, im: RR64)` | 16 bytes | 17 bytes | **no** |
| `CC64` with `@LooselyConsistentValue`, in a null-restricted array | 16 bytes | (null-free, non-atomic) | yes, by internal API only (below) |

Correction, measured on 2026-12-17 (`perf-probes/valhalla-mixed/REPORT.md`, "3.2 Sub-word fields alone"): the first row holds for the 4-byte payloads only. By the same rule, the payload and its null marker rounded up to a power of two, a one-`boolean` value class takes 2 bytes a nullable atomic element, and a one-`short` or one-`char` class 4.

**The internal back door.**

- JDK 28 carries the null-restricted machinery as internal API:
  - `jdk.internal.value.ValueClass.newNullRestrictedNonAtomicArray(Class, int, Object initVal)` and its atomic and nullable siblings (`ValueClass.java:123-145`);
  - the annotations `@jdk.internal.vm.annotation.NullRestricted` (for fields) and `@LooselyConsistentValue` (for classes) [S20].
- The class-file parser honours both annotations without the privilege check that it applies to the other internal annotations (`classFileParser.cpp:2010-2017`, against `:1921-1924`).
- Their Javadoc says that they are "only for internal JDK code for experimental purposes and should not affect user-observable outcomes."
- So an experiment can reach a flat 128-bit `CC64` array on JDK 28. A product cannot (inferred).

**Tearing.**

- By default nothing tears: every flat layout of a class that has not opted out is atomic, or it is not used.
- The null-restricted draft names the opt-out "non-atomic updates". Its example: `Point p = ps[0]; // may be (2.0, 1.0), among other possibilities` [S7].

**The switches.** The `jdk28` branch has the diagnostic flags `UseArrayFlattening`, `UseFieldFlattening`, `UseNullableAtomicValueFlattening` and `UseNullableNonAtomicValueFlattening`, and the experimental flags `UseNullFreeAtomicValueFlattening` and `UseNullFreeNonAtomicValueFlattening`. All default to true. It also has `PrintFlatArrayLayout`, `PrintValueLayout` and `PrintFieldLayout` (`runtime/globals.hpp:810-846`) [S20].

### 3.3 Scalarization and the calling convention

- JEP 401: "Unlike reference flattening, reference scalarization is not constrained by the size of the data." Also: "A parameter of type LocalDate is reliably scalarizable, while a parameter of type Object or T is not" [S1].
- The performance page: "Scalarization does not happen until C2 compilation. During the warmup phase, value objects are allocated on the heap" [S6].
- In the `jdk28` branch, `ValueTypePassFieldsAsArgs` ("Pass each value type field as an argument at calls") and `ValueTypeReturnedAsFields` ("Return fields instead of a value type reference") default to true on x86-64 and AArch64 (`globals.hpp:1968-1972`; `cpu/x86/globals_x86.hpp:89-90`; `cpu/aarch64/globals_aarch64.hpp:70-71`) [S20].
- Class files that name value classes in their descriptors list them in a new `LoadableDescriptors` attribute, so that the JVM loads them "early enough to set up flattened fields and scalarized method parameters" [S1, S13].

### 3.4 Null-restricted types and nullness

- The JEP draft "Null-Restricted Value Class Types (Preview)" is still a Draft: created 2023-09-22, updated 2026-05-28, no release [S7]. It adds:
  - `V!`, which excludes null;
  - `implicit` constructors, which consent to a zero instance;
  - `LooselyConsistentValue`, which consents to non-atomic flat storage.
  Its performance model: "a `Point!` ... can be expected to directly occupy 128 bits in fields and array components" [S7].
- On 2026-01-13 Dan Smith announced a `bworld` branch, which prototypes `!` types with run-time null checks: "of course this is not the final version of the feature. Nor is it perfectly aligned with earlier JEP drafts" [S12].
- The general nullness-markers draft (JEP 8303099, updated 2025-07-24) now sits on the project's "Legacy" page [S9, S16].
- Since November 2026 a `[prim]` line of javac changes, "First stub at teaching javac about primitive class declarations" (2026-11-19), runs on valhalla-dev. No JEP names it yet [S19].
- On the specification list, an EG meeting on 2026-12-02 "can review current plans for followup features to value objects". No minutes are online [S12].

### 3.5 Specialized generics: deferred, with no JEP

- "Parametric JVM, specializing and optimizing generic class and method parameterizations at run time" is the last of the five feature sets on the project page, with no JEP in its table [S2].
- Its design note is "The Saga of the Parametric VM", John Rose and the Valhalla team, "June 2020 to April 2021 (ver-0.41)". The design leaves the verifier unchanged and carries specialization in "linkage selectors" and "specialization anchors" in the constant pool [S10].
- JEP 218, "Generics over Primitive Types" (created 2014-06-06, Candidate, updated 2017-10-17), now sits on the Legacy page [S11, S16]. JEP 401's "Future Work" still names it: "JEP 218 ... (with revisions), will allow generic classes and methods to specialize field, array, and local variable layouts when parameterized by value class types" [S1].
- Oracle's deck to the JCP Executive Committee, 2026-03-20, slide "What's Next?": "Future language work: ... generic reification; Future VM work: performance tuning, developer tooling, new layouts & techniques, generic specialization" [S14].
- The answer to the brief's question: **specialized generics are neither shipped nor previewing, and no JEP schedules them.**

### 3.6 The Vector API

- JEP 548, "Vector API (Thirteenth Incubator)", is Completed for Release 28 and updated 2026-12-03 [S21].
- It "will continue to incubate until we adopt the necessary preview features of Project Valhalla", and "We expect ultimately to declare vector classes as value classes."
- It also says: "When Project Valhalla eventually introduces more capable generics, then the current design will seem awkward, and will likely need changing."

### 3.7 The release outlook, as the project states it

- "The anticipated Valhalla language and performance features will not be delivered all at once, but through a steady stream of enhancements across multiple JDK releases" [S2].
- No primary source gives a release in which value objects leave preview. JDK 29's page (updated 2026-12-03) lists no JEP yet. Its EA Build 2 is out (2026-12-10) [S22].
- The roadmap's secondary claim stays unverified: that the language architect called a JDK 29 exit from preview "optimistic".
- (Speculation:) JDK 29 is the next long-term release (September 2027). Value objects are likely still to be a preview there, or to have just left it. Null-restricted storage and specialized generics lie beyond it.

### 3.8 The slippage history

| date | event | source |
|---|---|---|
| 2014-04 | "State of the Values", by John Rose, Brian Goetz and Guy Steele: "Codes like a class, works like an int!" | S15 |
| 2014-06-06 | JEP 218, generics over primitive types, created | S11 |
| 2014-07-07 | Project Valhalla approved (22 yes, 0 veto) | S17 |
| 2014-12 | "State of the Specialization" | S15 |
| 2016 to 2018 | Minimal Value Types, Template Classes, Value Type Hygiene, L-World (now legacy) | S16 |
| 2020-08-13 | JEP 401 created | S1 |
| 2021-04 | last revision of the Parametric VM design | S10 |
| 2023-09-22 | null-restricted draft created | S7 |
| 2026-03-20 | JEP 401 "currently Submitted" (the JCP deck) | S14 |
| 2026-08 | JEP 401 and JEP 539 integrated for JDK 28 | S2 |
| 2026-12-14 | specialized generics: no JEP; null-restricted storage: draft, no target | S2, S7 |
| 2027-03-09 | JDK 28 GA, the first preview in a release | S3 |

- From approval to the first preview in a release: 12 years and 8 months.
- Specialized generics: 12.5 years since JEP 218, and still unscheduled.
- Guy Steele, an author of the Fortress specification (`Specification/fortress/fortress.tex:147`), co-wrote "State of the Values", the design note with which Valhalla began (April 2014) [S15]. Fortress's `value object` ("A value object cannot have mutable fields", `Specification/basic/objects.tex:35`) and Valhalla's value class are one idea, on two time scales.

## 4. Can we start now

### 4.1 The builds, and whether this container reaches them

Commands of 2026-12-14, over the proxy:

    $ curl -sS -o jdk28.html -w '%{http_code} %{size_download}\n' https://jdk.java.net/28/
    200 8398                      # "Build 28 (2026/12/10)"
    $ curl -sS -I https://download.java.net/java/early_access/jdk28/28/GPL/openjdk-28-ea+28_linux-x64_bin.tar.gz
    HTTP/1.1 200 OK
    Content-Length: 244032667
    Last-Modified: Thu, 10 Dec 2026 18:23:39 GMT
    $ curl -sS https://download.java.net/java/early_access/jdk28/28/GPL/openjdk-28-ea+28_linux-x64_bin.tar.gz.sha256
    f5a9ad11616217b0a5da48437b330a613c7cae7b263365fc48ae068feedd7133

- The page jdk.java.net/valhalla (build `27-jep401ea3+1-1`, 2026-03-11) and jdk.java.net/29 (Build 2, 2026-12-10) answered too.
- **Nothing in the network policy stands in the way.** The tarball was not downloaded: the brief asked for one curl of the page.
- **This is open-source development of the kind the curator asks about.**
  - The Valhalla page asks for exactly this: "The greatest help can be provided by those who try out published implementations and can share their experiences with real-world code bases" [S2].
  - Feedback goes to valhalla-dev. Its archive moved from pipermail, which stops on 2026-03-02, to HyperKitty at `mail.openjdk.org/archives/list/valhalla-dev@openjdk.org/`.
- Caveats, from the EA page: "Early-access (EA) functionality might never make it into a general-availability (GA) release" and "might be changed or removed at any time" [S4, S5].

### 4.2 What a class must become to be a value class under the preview

Each item is from the JVMS changes of JEP 401 and JEP 539 [S8, S13], set against our class files as measured in section 5:

1. **Version 72.65535.** "A class file with version number 72.65535 depends on the preview features of Java SE 28. Such a class file may be loaded only when ... preview features are enabled." Also: "A class file with version number M.65535, where 56 ≤ M < 72 ... may not be loaded, regardless of whether preview features are enabled" (JVMS 28 §4.1) [S13a].
   - So a preview class file is pinned to one JDK.
   - The loader writes its classes at run time, so it can stamp them with the running JVM's version (inferred).
   - The code generator's cached jars cannot follow it: a JDK upgrade makes every cached preview jar unloadable. The cache key would have to carry the JDK version (inferred).
   - Today all our classes are 50.0 (section 5.1).
2. **The flags.** The `ACC_IDENTITY` flag (the old `ACC_SUPER`, 0x0020) must be clear, and the class `ACC_FINAL` or `ACC_ABSTRACT`. "If the ACC_IDENTITY flag of a class is not set, the class is a value class" [S13].
   - Our code generator sets `ACC_SUPER` on every class: compiled `CC64` is `(0x0031) ACC_PUBLIC, ACC_FINAL, ACC_SUPER` (section 5.3).
   - A value class's superclass must be `Object` or an abstract value class, since "if an identity class has a subclass, that subclass is also an identity class" [S13].
   - Compiled `CC64` extends `fortress.FortressBuiltin$Object$DefaultTraitMethods`. The library's `RR64` class extends the payload class `FRR64`, which extends `FValue` (F-388; `compiler/runtimeValues/FRR64.java:22`, `FValue.java:14`).
   - All three superclasses would become abstract value classes. JEP 401 shows the same move for `Number`, whose identity subclasses remain legal [S1].
3. **Strict fields.** Every field of a value class is `final` and `ACC_STRICT_INIT` (0x0800) [S8].
   - Each must be set "before the super() constructor is invoked". "Violating any of these constraints causes bytecode verification to fail."
   - A jump target inside that prologue needs the new `early_larval_frame` (frame type 246) in the `StackMapTable` where its set of unset fields differs from the previous frame's. Otherwise the frame is "implicitly restricted, with unset fields inferred as whatever fields were unset in the previous frame" [S8].
   - (Inferred:) a code generator that computes every field into locals and then writes them all in straight code before `super()` needs no such frame.
4. **`LoadableDescriptors`.** Every class whose descriptors name a value class should list it. Otherwise "a JVM may not know that V is a value class" when it lays out fields and calling conventions [S1].
   - This touches the loader's own classes, stamped and synthesised, since they name `CC64` concretely (section 5.3).
   - The JVM preloads the listed classes. That meets the loader's rule that its pass must not load a class while it runs (`representation-design/02-loader-pass.md`, section 2.2). (Inferred, not tested.)
5. **The verifier, without fallback.**
   - JVMS 28 §4.10.1: "If, and only if, a class file's version number equals 50.0, then if the type checking fails, a Java Virtual Machine implementation may choose to attempt to perform verification by type inference" [S13a].
   - Seven of our classes need that fallback today (section 5.2). At 72.65535 they would throw `VerifyError`.
   - This is the first precondition, and it holds on JDK 25 as well.
6. **The toolchain.**
   - The loader rewrites classes with the bundled ASM 9.10.1, whose `ClassReader` refuses any major version above 71 (`asm-9.10.1-sources.jar`, `ClassReader.java:198-201`). It knows no early-larval frame.
   - ASM 9.11.1 (2026-10-17) knows `V28`, but by default it still refuses version 72 with a nonzero minor: `major == Opcodes.V28 && readShort(classFileOffset + 4) != 0` (its `ClassReader.java:200-201`). It has no early-larval frame either.
   - The JDK's own `java.lang.classfile` API supports both: "supports the ACC_STRICT_INIT access flag on fields and early_larval_frame entries in StackMapTable attributes" [S8].
   - So a Valhalla backend means a newer ASM, or a move to the class-file API (inferred).
   - The build itself would need JDK 28 with `--enable-preview` for the payload classes' Java sources.

## 5. What the tree's class files are today (measured)

### 5.1 Version 50.0 everywhere, with stack-map tables

The setup lines of `fortress-repo/references/build-and-caches.md`, then a compiled run of the stored stress program. The loader's stamped classes were saved by the `fortress.bytecodes.expanded.directory` property (`runtimeSystem/InstantiatingClassloader.java:83-88`, read through `repository/ProjectProperties.java:219`):

    $ cd explorations/cc64-stress
    $ JAVA_FLAGS="... -Dfortress.bytecodes.expanded.directory=$X -Xlog:verification=info:file=$X/verif.log" \
        FORTRESS_LIBRARY=one ../../bin/fortress run CC64MandelbrotStored
    totals 19046 19046 19046; sum of z.re -470.30029335429936
    PASS

A count of the class files' version and stack-map tables (a 10-line Python reader, `zipfile` over each jar):

    expanded.jar (stamped by the loader in this run):        classes 894  versions {(50, 0): 894}  with StackMapTable 232
    caches-one/.../fortress.FortressLibrary.jar (codegen):   classes 1575 versions {(50, 0): 1575} with StackMapTable 456
    caches-one/.../CC64MandelbrotStored.jar (codegen):       classes 64   versions {(50, 0): 64}   with StackMapTable 5

- The jars were compiled on 2026-12-12 and 2026-12-13. The class writer last changed on 2026-11-10 (`git log` of `ManglingClassWriter.java`).
- The tables are written by ASM's `COMPUTE_FRAMES`, which every writer of the loader and the code generator uses (`InstantiatingClassloader.java:479` and others; `CodeGen.java:490` and others).

### 5.2 Seven classes fail the type checker and fall back; at version 51 one fails to load

The verifier's log of the same run:

    $ grep -c 'Verifying class' verif.log ; grep 'Verifying class' verif.log | grep -c '⟦'
    1078
    559                                   # stamped classes: all 559 "with new format", none failed over
    $ grep 'Fail over' verif.log
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$ZZ
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$ZZ32
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$RR64
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$ZZ64
    ... Fail over class verification to old verifier for: fortress.FortressBuiltin$NN32
    ... Fail over class verification to old verifier for: fortress.FortressLibrary$NN64
    ... Fail over class verification to old verifier for: fortress.FortressBuiltin$RR32

The same program, with `FortressLibrary$ZZ32` and `$RR64` raised to major version 51 by two bytes, in a scratch copy of `caches-one` (`FORTRESS_CACHES` and `-Dfortress.caches` pointing at the copy):

    Exception in thread "main" java.lang.Error: No factory make of the type ZZ32
    Caused by: java.lang.VerifyError: Bad return type
      Location:
        fortress/FortressLibrary$ZZ32.|_|☞0♙()Lcom/sun/fortress/compiler/runtimeValues/FZZ32; @22: areturn
      Reason:
        Type 'java/lang/Object' (current frame, stack[0]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FZZ32' (from method signature)
        same_locals_1_stack_item_frame(@22,Object[#150])

- The method is the absolute value's wrapper. Its two branches push `this` (`ZZ32`) and the result of `prefix -` (`FZZ32`), and join at bci 22 (`javap -c -v` of the class).
- Its frame there says `java/lang/Object`. The join of the two is `FZZ32`.
- **The cause, read in the code:** ASM asks the writer for the common superclass of two types. `ManglingClassWriter`'s writer answers `java/lang/Object` whenever ASM's own lookup throws, which it does for a class that is not loadable from the writer's class loader. The team's comment there: "That said, it still feels wrong" (`compiler/codegen/ManglingClassWriter.java:39-55`).
- At version 50.0 HotSpot hides this by its fallback. The specification permits the fallback at that version alone (section 4.2, item 5).
- Limits:
  - one program, on the one library;
  - the other library's classes and other programs were not logged;
  - the stamped classes of this run passed the type checker, but only those that this program loads.

### 5.3 What a stamped class names: the concrete value class

A reader of the class files' descriptors (Python, over `expanded.jar` of section 5.1):

    == NativeArray$=PrimitiveArray⟦CC64MandelbrotStored%CC64,2048⟧.class
      F %mem    Lcom/sun/fortress/compiler/runtimeValues/FJavaArrayStore;
      M get     (Lcom/sun/fortress/compiler/runtimeValues/FZZ32;)LCC64MandelbrotStored$CC64;
      M _{_}:=  (LCC64MandelbrotStored$CC64;Lcom/sun/fortress/compiler/runtimeValues/FZZ32;)L.../FVoid;
    == =Arrow⟦Tuple⟦FZZ32,FZZ32⟧,FZZ32⟧.class
      M apply   (L.../FZZ32;L.../FZZ32;)L.../FZZ32;

and `javap -p -v` of the compiled `CC64`:

    public final class CC64MandelbrotStored$CC64 extends fortress.FortressBuiltin$Object$DefaultTraitMethods
        implements fortress.FortressBuiltin$Object, com.sun.fortress.compiler.runtimeValues.ValueObjectMark
      flags: (0x0031) ACC_PUBLIC, ACC_FINAL, ACC_SUPER
      public final com.sun.fortress.compiler.runtimeValues.FRR64 %re;
      public final com.sun.fortress.compiler.runtimeValues.FRR64 %im;

- The loader's stamping writes the concrete class `CC64` into the stamped array's `get` and `put`. This agrees with F-18, which shows `LT;` becoming `LFRR64;`.
- A Java `Box<T>` erases the same position to `Object`. JEP 401 says that `Object` and `T` are not reliably scalarizable (section 3.3).
- The store field is still the boxed `FJavaArrayStore`, and `CC64`'s fields are still boxes (`FRR64`). The representation program's rungs L4b and C6 change those two.

## 6. The mapping: what Valhalla subsumes, helps or ignores, layer by layer

"Subsume": a Valhalla backend could delete our rung's work behind the seam. "Help": it makes our rung's output faster or simpler. "Ignore": nothing in Valhalla touches the layer. For each layer, "JDK 28" means the integrated preview, and "drafts" means the null-restricted JEP and specialized generics, which have no target.

| layer (rungs of `00-rungs.md`) | JDK 28 preview | drafts, no target | verdict |
|---|---|---|---|
| **The table** (C1): types to layouts, the recursive rule, the record `re:D;im:D` | nothing: the JVM decides layouts silently, "at its discretion" [S1], and cannot be asked for the descriptors that we generate | nothing | **ignore; the table stays.** It gains one column later, "this flat type's value class", read from the same record (inferred) |
| **One-slot entries and the native-binding template** (C2a, C10, P-191) | nothing beyond today: a `D` entry is already a primitive. Our descriptors name the *abstract* payload class (`FRR64`), and HotSpot flattens and scalarizes concrete value classes only (`fieldLayoutBuilder.cpp:1205`, "Flat layouts are only for concrete value classes"; [S1] "a specific value class") | nothing | **ignore; C2a stays** |
| **Multi-slot entries and the carrier** (C2b, C4) | **does the same work, in C2:** with `CC64` a value class, a descriptor `(LCC64;)LCC64;` is scalarized both ways (`ValueTypePassFieldsAsArgs`, `ValueTypeReturnedAsFields` default true; read in source, E1 of section 8 tests it). It does not do it in the interpreter or C1, where "value objects are allocated on the heap" [S6] | — | **subsume (later).** C4's carrier is the first rung that a Valhalla backend would delete. On JDK 25 nothing replaces it |
| **Static choice and dispatch** (C3) | nothing: multiple dispatch is ours | nothing | **ignore** |
| **Closures and arrows** (C5) | helps where an arrow's stamped descriptor names a concrete value class (section 5.3 shows the loader writes such descriptors) | — | **help** |
| **Fields** (C6) | **does the same work:** "The fields of a value class ... do not have this atomicity limitation" [S1]. A value object nested in a value object is flat at any size. A strict final field of an identity class may take the nullable non-atomic layout at any size (`fieldLayoutBuilder.cpp:92-98`, read in source) | — | **subsume the nested case**, a field whose type is a multi-slot value object, if C6 emits the value-class shape: final fields of primitive or concrete value-class type, set before `super()` (section 7). A field of a one-slot type stays a primitive either way |
| **Cells and `var` fields** (C7a) | nothing for 128-bit: a mutable field is flat only at 64 bits or fewer | `LooselyConsistentValue` would flatten it, at the price of tearing | **ignore.** The specification's indivisibility needs our cell (section 6.2) |
| **Task captures, tuple classes** (C7b) | helps: the loader's synthesised tuple classes are value types by the specification, and could be value classes (inferred) | — | **help** |
| **The loader's trigger and stamping** (L1, LT, L2a, L3a) | **gives nothing; stamping is what lets Valhalla reach generic code at all** (section 5.3) | Parametric JVM: none scheduled [S2, S14] | **ours, permanently for the planning horizon.** Not reinvention: the curator's reading holds (section 6.1) |
| **Multi-slot values in stamped code, stamped fields** (L2b, L3b) | does the same work once the stamped descriptor names `CC64` and the field is strict and final (inferred from the two rows above) | — | **subsume (later)**, through stamping |
| **The one-slot store** (SA, S1's one-slot part, L4a) | **worse than ours:** an `RR64` box with its null flag is 9 bytes, over the 8-byte atomic limit, so a plain `RR64[]` stays pointers (section 3.2). Nullable `Double` layouts are switched off outright | a `Double!`-like null-restricted 8-byte layout would equal our `double[]`; the draft itself says primitives give "equivalent or slightly better performance" [S7] | **ignore; P-84's `double[]` stays** |
| **The multi-slot store** (L4b) | no flat 128-bit array in the language; an experiment can reach one through internal API (section 3.2) | `CC64!` with `LooselyConsistentValue` "can be expected to directly occupy 128 bits ... in array components" [S7]: the interleaved layout of document 3 | **subsume (much later)** behind the store class, if the curator's A1 and A4 answers allow it (section 6.2) |
| **Transactions over elements** (S1's `ElementSlot`, validation by bits) | nothing: the JVM has no transactional memory. Its value `==` compares "primitive-typed fields [by] the same bit patterns" [S1], which is our validation's sameness (doc 3, §3.2; F-326) | nothing | **ignore**; `==` on value objects could serve as the bit comparison (inferred) |
| **`SEQV`** (C9, optional) | `if_acmpeq` on value objects compares by bits and recursively [S1, S13], which is F-326's rule for value objects | — | **subsume** C9 |
| **Sizes in types** (F-129, F8i) | nothing: Java has no value-level type parameters | the Parametric VM's "linkage selector" could carry "any amount of mail" [S10] (speculation that sizes could ride it) | **ignore; ours** |
| **Views, bounds checks** (V7, F8l, F8i) | nothing | nothing | **ignore** |
| **Walk** | nothing of consequence: walk's values are its own Java objects, and walk is not the speed target (inferred) | — | **ignore** |

### 6.1 The curator's reading, verified

> "if specialized generics remain deferred, Java's own generic code still boxes value objects behind erased type variables — which would mean our loader stamping is NOT reinvention but exactly the piece the JVM does not give, and Valhalla replaces only the payload-and-box layer beneath it."

**It holds**, on these sources:

- JEP 401: "A field with a generic type T usually has erased type Object, and so behaves at run time just like an Object-typed field: `record Box<T>(T field) { } // field is not flattenable`". Also: "a parameter of type Object or T is not [reliably scalarizable]. (If the method call can be inlined, however, a JIT may be able to skip the assignment and heap allocation completely.)" [S1, 2026-08-07]
- The performance page: polymorphic variables "cannot be flattened and are not typically scalarized. This includes variables in generic APIs ... Future work will allow generic code to be optimized for each instantiation" [S6, 2026-08-07].
- Section 3.5: no JEP for specialization, and the project's own deck lists it as future VM work [S14, 2026-03-20].
- Section 5.3, measured: our stamped classes already have the per-instantiation descriptors that Java lacks.

Two qualifications:

1. Stamping and Valhalla are not alternatives. Stamping produces the concrete descriptors. Valhalla then scalarizes and flattens through them. Without stamping, Valhalla would give Fortress's library code, which is generic (`representation-design/02-loader-pass.md`, its opening), only what it gives Java's `Box<T>`: nothing beyond what inlining finds.
2. Valhalla replaces the payload-and-box layer only for **multi-slot** types, and only in C2-compiled code. For one-slot types our primitive layer is already at or beyond what JDK 28 or the drafts give (the store row above).

### 6.2 Where the semantics converge: the curator's open questions A1 and A4 decide the swap

- **Indivisibility.** The specification says: "Any read or write to a location is indivisible ... indivisibility holds for a mutable location containing a large value object." It names the easiest mechanism: "boxing and copying" (`Specification/basic/memory-model.tex:240-256`).
  - JDK 28 does exactly this by default. Atomic flattening up to 64 bits, and above that "the JVM would choose — silently ... a reference layout" [S1], which is boxing and copying.
  - The two designs chose the same default: indivisible large values, at the cost of a box. Steele is an author of the one and a co-author of the note with which the other began (section 3.8).
- **A4, racing writes of a multi-slot element** (`reviews/representation-design-review-2026-12-13.md`, A4), is open. It now has a JVM consequence:
  - If the curator keeps indivisibility for racing programs (options ii or iii), no JVM flat array can ever hold `CC64` on common hardware. Its atomic limit is 64 bits [S1, S20]. Our own store with its check (document 3, M1') stays for good.
  - If he accepts the departure for programs outside the discipline (option i), that is exactly `LooselyConsistentValue`'s contract: "Users ... are responsible for maintaining the integrity of their data" [S7]. A later backend could hand `CC64` arrays to the JVM.
- **A1, a never-written element** (the same review, A1; peers in `reviews/uninit-read-peers-2026-12-14.md`), is open. Valhalla's null-restricted arrays read the class's "zero instance ... setting each of the class's instance fields to its own default value", and only where the class consents with an `implicit` constructor [S7].
  - A Fortress rule "zero by the type's rule" (way 3 of that note) maps onto it.
  - A rule that raises on an unwritten read needs a written flag. In a JVM flat array, that flag is the nullable layout, which brings back the null marker and with it the 64-bit atomic limit (inferred).

## 7. The convergence test: what should bend now, and what must not wait

### 7.1 What should bend in the nine batches, at little or no cost now

1. **Fix the frames before any rung that needs a newer class-file version** (section 5.2). This is M9 of the roadmap, with its answer now in hand.
   - The cause is one method, `ManglingClassWriter`'s common-superclass fallback. One way to fix it: answer from the compiler's own knowledge of the generated hierarchy (F-18's template classes, `NamingCzar`), not by loading.
   - The fix pays on JDK 25 too: version 69 opens `invokedynamic`, which TW's Way 5 wanted. It does not wait for Valhalla.
   - It is the coordinator's to place. It touches the code generator and the loader, not P-192's rules.
2. **C6 (flat fields, batch B4): emit a value object's class in the shape of a Java value class.**
   - Fields that are `final` and of primitive or concrete value-object type, written in straight code before `super()`, with no branch between the writes. This is the strict-initialization shape of JEP 539 [S8].
   - Code at version 50 can already write fields of its own class before `super()`. The verifier has always allowed that on `uninitializedThis` (inferred from how javac compiles inner classes; no run here).
   - With this shape, turning `CC64` into a value class is a matter of flags and version, not code.
   - The same shape lets a strict final field of a stamped identity class take HotSpot's nullable non-atomic layout (section 3.2).
3. **Keep every multi-slot access inside the store's helpers** (document 2, §4.1, item 4; document 3, §9). Generated code and kernels must never index the `double[]` with `2i + o`.
   - V7's views protocol (B7) answers "its store, offset and strides". It should state strides in elements, not slots.
   - Then swapping L4b's interleaved `double[]` for a JVM flat `CC64![]` changes the helpers and nothing else (inferred).
4. **Keep the carrier rung (C4, B4) small, and measured on its own.** It is the rung that a Valhalla backend would delete first (section 6). It is still needed on JDK 25, where nothing replaces it.
5. **Name the superclass problem early.** A value object's class extends the generated `Object$DefaultTraitMethods`, and the number objects extend the abstract payload classes `F<T>` over `FValue` (section 5.3; F-388).
   - Both can become abstract value classes, as `Number` does in JEP 401 [S1], provided they hold no mutable state and set their fields strictly.
   - A rung that adds a field to them should know this (inferred).

None of these changes P-192's rules or the order of the batches.

### 7.2 What must not wait for Valhalla

- **Everything in the nine batches.** The pieces of Valhalla that would replace our work are:
  - flat 128-bit arrays and null-free storage, a draft since 2023 with no target and a prototype "not the final version" [S7, S12];
  - specialized generics, which have no JEP 12.5 years after JEP 218 [S11, S14].
- The one piece that ships, JDK 28's preview, is pinned to one JDK by its class-file version [S13a]. It flattens neither microGPT's `RR64` arrays, which hold its numbers, nor `CC64`'s (section 3.2). A `ZZ32` value class would flatten, but at 8 bytes an element, twice an `int[]` (inferred from section 3.2).
- The project needed 12 years and 8 months from approval to a first preview (section 3.8). The Vector API is in its thirteenth incubation, waiting on the same project [S21].
- So "waiting until the JVM caught up" has no date to wait for.
- (Speculation:) The curator's picture can still come true: Valhalla ships, and Fortress uses all of it. It comes true by building now, behind the seams that section 7.1 keeps clean, so that each Valhalla release becomes a swap beneath a working Fortress.

## 8. The first experiment, sized

Goal: test the dream's two claims on the EA build. (a) The JVM can hold `CC64` flat and pass it in registers. (b) A Fortress `CC64` class can become a Java value class with little work. Nothing of the tree changes. A probe folder under `perf-probes/` holds the programs and the report.

**Preconditions.**
- The coordinator launches it as a probe.
- About 0.6 GB of scratch disk: a 244 MB tarball and the unpacked JDK (estimate). Check it against the `cloud-container` skill's allowance.
- A quiet machine for the timings, named as `fortress-repo/references/records.md` asks.
- The EA build pinned by its sha256 (section 4.1).
- For the internal API: `--add-exports java.base/jdk.internal.value=ALL-UNNAMED --add-exports java.base/jdk.internal.vm.annotation=ALL-UNNAMED`.

**The rungs.**

| rung | what | measures | size |
|---|---|---|---|
| **E0** | Fetch JDK 28 EA Build 28; check its checksum; `java --enable-preview -XX:+UnlockDiagnosticVMOptions -XX:+PrintFlatArrayLayout` on a 5-line `value record`, to see the layout printer work | the build runs here | 0.1 |
| **E1** | A Java program with the stored Mandelbrot kernel of `cc64-stress/CC64MandelbrotStored.fss` (32 × 64 grid, cap 64) over **five layouts of `CC64`**: (a) identity `record CC64(double re, double im)` in `CC64[]`, today's shape; (b) `value record CC64` in a plain `CC64[]`, expected pointers; (c) `value record CC64` with `@LooselyConsistentValue` in `ValueClass.newNullRestrictedNonAtomicArray`, expected flat; (d) one interleaved `double[]`, L4b's layout; (e) two planar `double[]`. Also an `RR64`-shaped `value record R(double v)` in a plain array, against `double[]`, to confirm P-84's store. Also the arithmetic form, `orbit` kept out of line by `-XX:CompileCommand=dontinline`, with identity and value `CC64` | for each: `PrintFlatArrayLayout` and `ValueClass.isFlatArray`; bytes allocated per pass (`com.sun.management.ThreadMXBean.getCurrentThreadAllocatedBytes`); time per pass after warm-up, interleaved forks, against the boxed baseline of `cc64-stress/REPORT.md` §6 (a different program, so only within E1's own pairs) | 0.5 |
| **E2** | The Fortress class, by hand. From the saved stamped classes and the compiled `CC64` (section 5): with JDK 28's `java.lang.classfile`, turn `CC64` and its superclass `Object$DefaultTraitMethods` into a final value class and an abstract value class (flags, 72.65535, strict final fields set before `super()`); add `LoadableDescriptors` to the stamped `PrimitiveArray⟦CC64,…⟧`; run `CC64MandelbrotStored` on the EA build with `--enable-preview` | whether it loads, verifies and passes its asserts; what else refuses, by name. The seven frame failures of §5.2 should not appear, since those classes stay at version 50, but any class raised to 72 must not be one of them | 0.5 to 1 |
| E3 (later) | The same through the code generator and the loader: C6's shape, the version, `LoadableDescriptors` and the frames fix | — | after the frames fix |

**What it decides.**
- Whether L4b's own `CC64` store is a permanent part of the design or a bridge to a JVM flat array, given the A4 answer.
- Whether C6's strict-field shape (section 7.1, item 2) is worth stating in B4's brief.
- Whether the roadmap's JDK decision, (a) JDK 25 through stage 5 and then (c) a probe branch on JDK 28, stands. Nothing found here argues against it.
- (Speculation, the expected outcome:) (b) shows pointers and allocation in E1's stored passes; (c) and (d) show neither; the out-of-line `orbit` allocates with identity `CC64` and not with value `CC64`; E2 refuses first at the `ACC_SUPER` flag and the superclass.

## Defects

- **Seven of the one library's number classes fail the JVM's type-checking verifier and load only through HotSpot's fallback, which the JVMS allows at version 50.0 alone.**
  - The classes: `fortress.FortressLibrary$ZZ`, `$ZZ32`, `$RR64`, `$ZZ64`, `$NN64`, `fortress.FortressBuiltin$NN32`, `$RR32`.
  - Shown by a run (section 5.2): the verification log at version 50, and `VerifyError: Bad return type` at version 51.
  - The cause, read in the code: `compiler/codegen/ManglingClassWriter.java:39-55` answers `java/lang/Object` for a common superclass that ASM cannot load.
  - No program fails today. Each of these classes pays the old verifier at load, and no version raise is possible until they are fixed.
  - Draft row, not added (the brief allows only this report and INDEX). Class: implementation gap (codegen). Reproducer: the two commands of section 5.2. Ledger search: `ledger-find:verifier` and `ledger-find:frames` hold only R-526, R-1070, R-407 and R-1166, other gaps.

## Sentences of the specification made false

None. Nothing was changed.

## Decisions

- **Not downloading the EA build.** The brief asked for one curl of the page. I also asked for the tarball's headers (a HEAD request) and its checksum, which shows that the download host serves the file, not only the page. The alternative was a full download and an E0 run, which the brief did not ask for.
- **HotSpot's source as a primary source for the layout rules.** JEP 401 says "on common hardware" and "at the discretion of the JVM". I read the `jdk28` branch at `ef828cf7fb` (2026-12-14) for the exact rules (section 3.2), marked "read in source", since nothing here runs JDK 28. The alternative was the JEP's words alone, which do not settle the `RR64` case. The roadmap had left that case as "probably".
- **Two runs of the tree to settle the frames question.** The brief's claim, "our class loader emits version-50 files with no stack maps", came from `compiler.md:101`. The roadmap held it open as M9's. I answered it with a read-only run and a two-byte version patch in a scratch copy of the caches. The alternative was to restate it unverified.
- **The verdict's wording, "convergent, and ahead in one layer".** The brief offered "pipe dream, convergent path, or already-ahead". The evidence fits "convergent" for the payload layers and "ahead" for specialization (section 6.1), so I named both. No decision of the curator covers the wording.

## Points to report

The brief's five items, all reached:
- the state (section 3);
- whether we can start (section 4);
- the mapping (section 6), with the curator's reading verified (section 6.1);
- the convergence test (section 7), with the slippage history (section 3.8);
- the first experiment (section 8).

## For FACTS

1. **The compiled path writes its class files at version 50.0 with stack-map tables, and seven classes of the one library's number objects fail the type-checking verifier, loading only through the fallback that the JVMS allows at version 50.0.**
   - Limits:
     - one program (`CC64MandelbrotStored` on the one library);
     - the 559 stamped classes that it loaded passed the type checker, and other programs' stamped classes were not logged;
     - the compiler's prelude library was not logged.
   - The choice a later worker would get wrong: raising `JVM_BYTECODE_VERSION` (`runtimeSystem/InstantiatingClassloader.java:78`) for M9, stage 6 or `invokedynamic` without fixing the frames. `ZZ32` then fails with `VerifyError: Bad return type`.
   - The defect: the draft row under "Defects". By reading, its cause is `compiler/codegen/ManglingClassWriter.java:39-55`.
   - Evidence, by run: the commands and output of section 5.1 and 5.2, at `e188e9ab72`, JDK 25.0.5.1.
   - The version is the one constant `JVM_BYTECODE_VERSION` (`runtimeSystem/InstantiatingClassloader.java:78`), which the code generator and the loader read at 23 places outside comments (by grep); every class measured is 50.0.
   - Detail: this note, section 5.
2. None other. Section 3's facts are about OpenJDK, not about the tree. Section 5.3 restates F-18 for a program's own value object, `CC64`. If wanted, it can extend F-18's limits: a stamped class names the concrete value-object class in its descriptors.

## Commands

- `-Dfortress.bytecodes.expanded.directory=DIR` in `JAVA_FLAGS` of `fortress run` writes every class that the loader stamps into `DIR/expanded.jar`. It is read by `ProjectProperties` as a property, environment variable or configuration entry (`InstantiatingClassloader.java:83-88`).
- `-Xlog:verification=info:file=F` in `JAVA_FLAGS`, then `grep 'Fail over' F`, lists the classes that need the old verifier.
- A private copy of a caches folder, with `FORTRESS_CACHES=$Q` and `-Dfortress.caches=$Q`, runs a program from altered jars without touching `default_repository/` (`bin/run_classpath`).
- On JDK 28 EA: `-XX:+UnlockDiagnosticVMOptions -XX:+PrintFlatArrayLayout -XX:+PrintValueLayout` print the layouts (`globals.hpp:810-818`, the `jdk28` branch).

## Rules for the skills

- `fortress-repo/references/compiler.md:101` says that the loader's classes "stay at version 1.6, because this rewriting keeps no stack-map frames". The rule stands; the reason is wrong.
  - The classes carry frames (section 5.1). Some of the code generator's frames are wrong at a join, and version 50.0 alone lets HotSpot fall back (section 5.2).
  - Proposed text: "The emitted class files stay at version 50 (1.6). At that version HotSpot falls back to the old verifier where a frame is wrong. At 51 or above, seven of the one library's number classes fail with `VerifyError` (the class writer's common-superclass fallback, `ManglingClassWriter.java:39-55`). Do not raise the version before the frames are fixed."
- For research agents: WebFetch receives 403 from openjdk.org. `curl` over the proxy reads the same pages.
- For research agents: the OpenJDK mailing-list archives moved in March 2026 from pipermail, which stops on 2026-03-02, to HyperKitty at `https://mail.openjdk.org/archives/list/<list>@openjdk.org/YYYY/M/`. Thread titles are in the month pages' HTML.
- In a fresh shell of this container `JAVA_HOME` is JDK 21, and `bin/fortress run` then fails with `UnsupportedClassVersionError`. The skill's setup lines are needed even for a run alone (seen in this session).

## Questions for the curator

These are decisions not taken; the reader of this note brings them.

1. **The frames fix, and its place.**
   - Ways: (a) a rung of its own before any version raise, in the coordinator's plan, test first with a JUnit test that loads `ZZ32` at version 51; (b) leave it until stage 6.
   - Evidence: section 5.2. The fix pays on JDK 25 too, so (a) is this note's recommendation. It is the coordinator's to place unless it touches a decision of his.
2. **A4 now has a JVM consequence** (section 6.2). Indivisibility for racing programs keeps `CC64` arrays in our store for good. Accepting the departure lets a later backend use `LooselyConsistentValue`. No new question: an input to A4.
3. **A1 maps onto Valhalla's zero instance** (section 6.2): an input to A1, beside `reviews/uninit-read-peers-2026-12-14.md`.
4. **The EA experiment** (section 8).
   - Ways: run E0 to E2 now as a probe (about 1 to 1.5 rungs, about 0.6 GB of disk); or after the nine batches.
   - Evidence: section 4.1 shows it can run here. Its result bears on L4b and C6 in B4 and B8, so before B4 is when it informs most.
5. **The roadmap's JDK decision** (`reviews/speed-roadmap-2026-11-20.md`, section 9, "The JDK"): (a) JDK 25 through stage 5, then (c) a probe branch on JDK 28.
   - Nothing found here argues against it.
   - One addition: a JDK 28 preview branch is pinned to JDK 28 by its class-file version, so it must move to JDK 29's preview in September 2027 or stop (JVMS 28 §4.1).

## Sources

Read on 2026-12-14. A date in brackets is the page's own "updated" date, or its publication date.

- S1. JEP 401, "Value Objects (Preview)", https://openjdk.org/jeps/401 [updated 2026-08-07].
- S2. Project Valhalla, https://openjdk.org/projects/valhalla/ [page stamp 2026-08-08; "What's New: August 2026"].
- S3. JDK 28, https://openjdk.org/projects/jdk/28/ [last update 2026-12-03].
- S4. JDK 28 early-access builds, https://jdk.java.net/28/ [Build 28, 2026-12-10]; the tarball's HEAD and `.sha256` at download.java.net.
- S5. Valhalla early-access builds, https://jdk.java.net/valhalla/ [Build 27-jep401ea3+1-1, 2026-03-11].
- S6. Value Objects (performance notes), https://openjdk.org/projects/valhalla/value-objects [stamp 2026-08-07].
- S7. JEP draft 8316779, "Null-Restricted Value Class Types (Preview)", https://openjdk.org/jeps/8316779 [Draft; created 2023-09-22, updated 2026-05-28].
- S8. JEP 539, "Strict Field Initialization in the JVM (Preview)", https://openjdk.org/jeps/539 [Integrated, Release 28; updated 2026-08-07].
- S9. JEP draft 8303099, "Null-Restricted and Nullable Types (Preview)", https://openjdk.org/jeps/8303099 [Draft; updated 2025-07-24].
- S10. "The Saga of the Parametric VM", https://openjdk.org/projects/valhalla/design-notes/parametric-vm/parametric-vm [June 2020 to April 2021, ver-0.41].
- S11. JEP 218, "Generics over Primitive Types", https://openjdk.org/jeps/218 [Candidate; created 2014-06-06, updated 2017-10-17].
- S12. valhalla-spec-experts:
  - Dan Smith, "Prototyping null checks", https://mail.openjdk.org/pipermail/valhalla-spec-experts/2026-January/002554.html [2026-01-13];
  - "Refreshed EA release" [2026-03-26];
  - "EG meeting, 2026-12-02" [2026-12-02], in https://mail.openjdk.org/archives/list/valhalla-spec-experts@openjdk.org/.
- S13. JVMS changes for value objects, https://download.java.net/java/early_access/jdk28/docs/specs/value-objects-jvms.html [revision history to July 2026].
- S13a. JVMS, Java SE 28 EA, chapter 4 (§4.1 versions; §4.10.1 fallback), https://download.java.net/java/early_access/jdk28/docs/specs/jvms/jvms-4.html.
- S14. Dan Smith, "Value Classes and Objects in Java", Oracle, to the JCP EC, https://jcp.org/aboutJava/communityprocess/ec-public/materials/2026-03-20/Value_Classes_JCP.pdf [2026-03-20], slides 2 and 26.
- S15. "State of the Values", Rose, Goetz, Steele, https://cr.openjdk.org/~jrose/values/values.html [April 2014]; "State of the Specialization", Goetz, https://cr.openjdk.org/~briangoetz/valhalla/specialization.html [December 2014].
- S16. Legacy Valhalla links, https://openjdk.org/projects/valhalla/legacy [stamp 2026-08-07].
- S17. Brian Goetz, "Result: New Project: Valhalla", https://mail.openjdk.org/pipermail/discuss/2014-July/003491.html [2014-07-07].
- S18. Dan Smith, "Try Out JEP 401 Value Classes and Objects", https://inside.java/2025/10/27/try-jep-401-value-classes/ [2025-10-27].
- S19. valhalla-dev, November and December 2026 thread lists, https://mail.openjdk.org/archives/list/valhalla-dev@openjdk.org/2026/11/ and `/2026/12/`; Vicente Romero, "RFR: 8397706: [prim] implement primitive class declarations" [2026-11-19].
- S20. OpenJDK source, branch `jdk28` at `ef828cf7fb`, from https://raw.githubusercontent.com/openjdk/jdk/jdk28/:
  - `src/hotspot/share/runtime/globals.hpp`;
  - `src/hotspot/cpu/x86/globals_x86.hpp`;
  - `src/hotspot/cpu/aarch64/globals_aarch64.hpp`;
  - `src/hotspot/share/classfile/fieldLayoutBuilder.cpp`;
  - `src/hotspot/share/classfile/fieldLayoutBuilder.hpp`;
  - `src/hotspot/share/classfile/classFileParser.cpp`;
  - `src/java.base/share/classes/jdk/internal/value/ValueClass.java`;
  - `src/java.base/share/classes/jdk/internal/vm/annotation/{NullRestricted,LooselyConsistentValue}.java`.
- S21. JEP 548, "Vector API (Thirteenth Incubator)", https://openjdk.org/jeps/548 [Completed, Release 28; updated 2026-12-03].
- S22. JDK 29, https://openjdk.org/projects/jdk/29/ [2026-12-03]; JDK 29 EA, https://jdk.java.net/29/ [Build 2, 2026-12-10].
- ASM: the bundled `ProjectFortress/third_party/asm/asm-9.10.1-sources.jar`; ASM 9.11.1 sources from https://repo1.maven.org/maven2/org/ow2/asm/asm/9.11.1/ [directory dated 2026-10-17].
