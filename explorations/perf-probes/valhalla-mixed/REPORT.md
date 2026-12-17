<!-- The Valhalla probe of value classes whose fields are narrower than an `int` or mix kinds, run on 2026-12-17 on JDK 28 EA Build 28 for P-196: what the JVM lays out flat in arrays, in fields and across calls that are not inlined, at what element sizes and limits, which of its flat layouts tear when tasks write one element at once, and what a loop over one field costs, with what each finding means for the representation design's one array per kind against whole elements and for the store's seam (P-193). -->

# The Valhalla probe of sub-word and mixed-kind value classes (JDK 28 EA), 2026-12-17

## 1. For the curator

The earlier probe measured `CC64`, two `double`s (F-530 to F-533; `perf-probes/valhalla-ea/REPORT.md`); this one measures the rest of P-196's set: value classes of `byte`, `short`, `char` and `boolean` fields, alone and beside wider ones, and value classes whose fields mix kinds, such as `(double, double, int, boolean)`, the overview's example (`reviews/value-types-overview-2026-12-17.md`, section 3). All layouts below are the JVM's own reports (`-XX:+PrintValueLayout`, `-XX:+PrintFlatArrayLayout`, `-XX:+PrintFieldLayout`, `jdk.internal.value.ValueClass.isFlatArray`), and the bytes an element are what the array's creation allocated.

**What the JVM lays out flat, in an array** (bytes an element; "refs" is an array of 4-byte references, each to a heap buffer):

| fields | payload | plain `V[]` | null-restricted (internal API) | one array per kind (the design) |
|---|---|---|---|---|
| `byte` or `boolean` | 1 | 2 (flat, null marker) | 1 | 1 |
| `short` or `char` | 2 | 4 | 2 | 2 |
| `int` or `float` | 4 | 8 | 4 | 4 |
| `long` or `double` | 8 | refs | 8 | 8 |
| `byte, byte` | 2 | 4 | 2 | 2 |
| `byte, short` | 3 | 4 | 4 | 3 |
| `byte, int` / `int, boolean` | 5 | 8 | 8 | 5 |
| `int, short, byte` | 7 | 8 | 8 | 7 |
| four `short`s | 8 | refs | 8 | 8 |
| `int, int, boolean` | 9 | refs | refs; 16 non-atomic only | 9 |
| `double, boolean` | 9 | refs | refs; 16 non-atomic only | 9 |
| `double, int, boolean` | 13 | refs | refs; 16 non-atomic only | 13 |
| `double, double, int, boolean` | 21 | refs (32-byte buffers) | refs; **32** non-atomic only | 21 |
| three `double`s | 24 | (not run) | 32 non-atomic only | 24 |

- **Sub-word fields are packed, and a sub-word class alone is as dense as its primitive array, but only null-restricted.** A plain array adds a null-marker byte to each element and rounds up, so a `byte` class takes 2 bytes an element and a `short` class 4. This confirms by run what the overview inferred (its section 2.8).
- **Every flat element is a power of two in bytes.** The JVM rounds the element to the next power of two: 21 bytes to 32, 24 to 32, 40 to 64, 1,032 to 2,048 (section 3.5). One array per kind holds exactly the payload, so it is never larger, and up to 1.8 times smaller here (`double, boolean`: 9 against 16).
- **Atomic flat storage stops at 8 bytes, the null marker included.** A plain array is flat only for a payload of at most 7 bytes, and a null-restricted atomic array for at most 8. Above that, a class is flat only if it consents to non-atomic storage with the internal `@LooselyConsistentValue`, and only in the internal null-restricted array. Without consent, the null-restricted factories quietly give an array of references.
- **The JVM reorders fields, largest first, and puts the null marker in the first hole or at the end** (section 3.4). Declaration order is not kept: `(boolean, double, byte, int, short)` is laid out `d, i, s, z, b`.
- **As a field.** In an identity class, a plain value field is flat only when it fits 8 bytes with its null marker, as in an array, and a `volatile` one never; a null-restricted field must be written before `super()` or the class fails verification, and is then flat at any size if its class consents to non-atomic storage. In a value class, a value field is flat at any size, each with its own null marker, up to a budget of 1,024 bytes a class (section 3.6).
- **The calling convention scalarizes them all.** Across a call that C2 does not inline, the sub-word and mixed classes allocate 0 bytes a call, a nested `(CC64, ZZ32, Boolean)` included; with the convention off, one buffer a call (section 4).
- **Tearing** (section 5). Every non-atomic flat layout tore under a racing write, from a 2-byte `(byte, byte)` element up: 16 to 57 % of reads saw a value that no task wrote. The atomic flat layouts (8 bytes or fewer), a mutable field of an identity class, and an array of references tore in none of about 5.9 billion reads. The design's one array per kind tore too (57 to 81 % of reads with one writer), as document 3 expects (its section 4.3).
- **A loop over one field** (section 6). Summing the `int` field of a flat `(double, double, int, boolean)` array took 11.4 ms for ten passes over 2^20 elements, against 1.5 ms over an `int[]`, the design's array of that kind. A `byte` class in a null-restricted flat array summed as fast as a `byte[]` (0.7 against 0.9 ms); in a plain array it took 5.3 ms.

**What it means, in short** (section 7):
- The JVM's flat arrays are whole elements, padded to a power of two, and atomic only up to 8 bytes. For mixed kinds this is a different layout from the design's one array per kind, larger in bytes and slower in a loop over one field. So the earlier probe's "like-for-like swap" behind the store's helpers holds for `CC64` (16 bytes, one kind) but not for a mixed-kind type: a later JVM store would change the bytes and the loops' speed, still behind the same seam.
- Above 8 bytes, the JVM has the design's choice and no third way: references with a heap buffer for each element, or non-atomic flat storage that tears. So document 3's check M1', or the curator's answer to A4, is needed whichever store holds a multi-slot element.
- At 8 bytes or fewer, the JVM gives a whole multi-slot element indivisible storage with no check, which one array per kind cannot give. That is one new option for A4, for the curator (the questions at the end).
- P-196's `byte` and `short` kinds as `byte[]` and `short[]` stores equal the best the JVM gives for a sub-word value class, and beat what its public API gives.

## 2. Setup, machine and method

- **The JDK.** The earlier report's build, from its URL, with the same checksum (its section 3.1):

      $ curl -sS --fail -o openjdk-28-ea+28_linux-x64_bin.tar.gz -w '%{http_code} %{size_download} %{time_total}\n' https://download.java.net/java/early_access/jdk28/28/GPL/openjdk-28-ea+28_linux-x64_bin.tar.gz
      200 244032667 1.777626
      $ sha256sum openjdk-28-ea+28_linux-x64_bin.tar.gz
      f5a9ad11616217b0a5da48437b330a613c7cae7b263365fc48ae068feedd7133

  Extracted to `tmp/jdk28/jdk-28/`; `java --version` printed `OpenJDK 64-Bit Server VM (build 28-ea+28-2339, mixed mode, sharing)`. It was deleted at the end.
- **The machine.** `nproc` 4; `model name: Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu family: 6`, `model: 207`, `cpu MHz: 2100.000`; boot 2026-12-17 08:12:26. This is not the earlier probe's host (model 173, 2,300 MHz), so no timing here sets beside its timings.
- **Load.** 0.11 at boot. Other sessions' work ran beside parts of the runs: a Scala compiler of another tree (`/home/user/fortress-alias`) at about 270 % of a core during the first timed series, and another JVM at about 110 % at the end of the second. The 1-minute load was 1.36 at the calls' start, 1.80 at the tearing runs' start, 3.31 at the first timed series' start, and 2.06 to 4.30 over the second.
- **Run settings.** `--enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED`; javac also `--source 28 --add-exports java.base/jdk.internal.vm.annotation=ALL-UNNAMED`. G1, the JDK's defaults otherwise: compact object headers on (the earlier report, section 2), so an array's header is 16 bytes. The container's `_JAVA_OPTIONS` was left as found; it unlocks diagnostic options only after the command line, so the layout printers need `-XX:+UnlockDiagnosticVMOptions` before them. Timed and tearing JVMs ran under `nice -n 19`, one at a time. No Fortress program ran, so `FORTRESS_THREADS` does not apply.
- **Bytes an element.** `ThreadMXBean.getCurrentThreadAllocatedBytes` around one creation of an array of 2^20 elements (2^16 in `ML2`), less the 16-byte header, divided by the length. Every figure came out a whole number.
- **HotSpot's source, read.** `src/hotspot/share/classfile/fieldLayoutBuilder.cpp` and `src/hotspot/share/oops/flatArrayKlass.cpp` at the tag `jdk-28+28` of `openjdk/jdk`, fetched from `raw.githubusercontent.com`, to explain what the runs show. Lines below cite that tag. Claims marked "(read in source)" have no run behind them.
- **The tree.** Nothing of the original tree was changed; of it, only the specification's memory-model chapter was read. Written by an Opus probe worker for the coordinator, from `main` at `7bce26dd40`; other agents' record commits landed beside it.

## 3. Layouts

### 3.1 The layouts, and when each exists

`-XX:+PrintValueLayout` prints, for every value class, its fields with offsets and five layouts as size/alignment in bytes, `-/-` where the layout does not exist. For `(double, double, int, boolean)`, without and with consent to non-atomic storage (`layouts/ML.java`'s `VDDIZ` and `LDDIZ`):

    Layout of class ML$VDDIZ
     @8 REGULAR 8/8 "re" D
     @16 REGULAR 8/8 "im" D
     @24 REGULAR 4/4 "n" I
     @28 REGULAR 1/1 "f" Z
     @29 NULL_MARKER 1/1
    Instance size = 32 bytes
    BUFFERED layout: 22/8
    NULL_FREE_NON_ATOMIC_FLAT layout: -/-
    NULL_FREE_ATOMIC_FLAT layout: -/-
    NULLABLE_ATOMIC_FLAT layout: -/-
    NULLABLE_NON_ATOMIC_FLAT layout: 22/8
    (LDDIZ: the same, but NULL_FREE_NON_ATOMIC_FLAT layout: 21/8)

The rules, as the runs show them and HotSpot's source states them:
- **Null-free, non-atomic**: the payload, any size, only for a class that does not have to be atomic (`@LooselyConsistentValue`) or is naturally atomic, one field (`fieldLayoutBuilder.cpp:1190-1209`).
- **Null-free, atomic**: the payload rounded up to a power of two, at most 8 bytes (`:1212-1217`).
- **Nullable, atomic**, the plain array's and the mutable field's: the payload with a null-marker byte, rounded up to a power of two, at most 8 bytes (`:1265-1271`). So a payload of at most 7 bytes.
- **Nullable, non-atomic**: the payload with its marker, any size; only for a strict final field in a container that is itself atomic (`:92-98`).

### 3.2 Sub-word fields alone

From `ML`'s run with the printers (`layouts/run-layouts.sh`), the class `VB(byte b)`, then the program's own lines for two of its four arrays (abridged and joined, as `layouts/summarize.py` prints them):

    @8 REGULAR 1/1 "b" B
    @9 NULL_MARKER 1/1
    NULL_FREE_NON_ATOMIC_FLAT layout: 1/1   NULL_FREE_ATOMIC_FLAT layout: 1/1   NULLABLE_ATOMIC_FLAT layout: 2/2
    array class: NULLABLE_ATOMIC_FLAT, element size 2      array class: NULL_FREE_NON_ATOMIC_FLAT, element size 1
    plain           flat=true atomic=true nullRestricted=false 2.00 B/elem
    nrAtomic        flat=true atomic=true nullRestricted=true 1.00 B/elem

- `VS(short)` and `VC(char)`: plain 4.00, null-restricted 2.00 B/elem. `VZ(boolean)`: 2.00 and 1.00. `VI(int)` and `VF(float)`: 8.00 and 4.00. `VJ(long)` and `VD(double)`: plain `flat=false`, 4.00 (references); null-restricted 8.00.
- So a sub-word class needs the internal null-restricted array to be as dense as `byte[]`, `short[]` or `boolean[]`; its plain array is twice as large.
- The single-field classes are naturally atomic: their null-restricted arrays print `NULL_FREE_NON_ATOMIC_FLAT` and answer `isAtomicArray` true.

### 3.3 Sub-word fields beside wider ones, and mixed kinds

The program's lines, plain array then null-restricted atomic array (`ML`, `run-layouts.sh`; abridged, two lines joined into one):

    == VBS [byte, short]         plain flat=true 4.00 B/elem    nrAtomic flat=true 4.00 B/elem
    == VBI [byte, int]           plain flat=true 8.00 B/elem    nrAtomic flat=true 8.00 B/elem
    == VISB [int, short, byte]   plain flat=true 8.00 B/elem    nrAtomic flat=true 8.00 B/elem
    == VSSSS [short x 4]         plain flat=false 4.00 B/elem   nrAtomic flat=true 8.00 B/elem
    == VIIZ [int, int, boolean]  plain flat=false 4.00 B/elem   nrAtomic flat=false 4.00 B/elem
    == VDZ [double, boolean]     plain flat=false 4.00 B/elem   nrAtomic flat=false 4.00 B/elem
    == VDDIZ [double, double, int, boolean]   plain flat=false   nrAtomic flat=false   nrNonAtomic flat=false 4.00 B/elem
    == LDDIZ (the same, consenting)           nrNonAtomic flat=true atomic=false 32.00 B/elem

and the JVM's line for `LDDIZ`'s flat array:

    Flat Type Array: [LML$LDDIZ;
     - layout kind: NULL_FREE_NON_ATOMIC_FLAT
     - array properties: NULL_RESTRICTED NON_ATOMIC
     - element size 32 aligned layout size 32

- Every class of 9 bytes or more is flat only by consent and the internal factory: `LIIZ`, `LDZ`, `LDB` and `LDI` at 16 bytes, `LDIZ` at 16, `LDDIZ` at 32, `LZDBIS` (16-byte payload) at 16.
- A class that has not consented gets references from `newNullRestrictedNonAtomicArray`, with no error: `VDDIZ`'s line above.
- A nested `(CC64, ZZ32, Boolean)` written with value fields, `VNDD(VDD c, VI n, VZ f)`, is 25 bytes buffered, since each nested field keeps its own null marker (section 3.6), against 22 for the same fields written flat; it is flat in no array.

### 3.4 Order, padding and the null marker

    Layout of class ML$VZDBIS      (declared: boolean z, double d, byte b, int i, short s)
     @8 REGULAR 8/8 "d" D
     @16 REGULAR 4/4 "i" I
     @20 REGULAR 2/2 "s" S
     @22 REGULAR 1/1 "z" Z
     @23 REGULAR 1/1 "b" B
     @24 NULL_MARKER 1/1

- The fields are sorted by decreasing size (`fieldLayoutBuilder.cpp:229-231`, `:985`), so declaration order is kept only among fields of one size.
- The null marker goes into the first hole of the layout, or after the last field (`:1236-1260`). `VNDD` shows the hole: `@25 FLAT 2/1 "f"`, `@27 NULL_MARKER 1/1`, `@28 FLAT 5/4 "n"`.
- No padding inside a payload except for alignment: `VISB` is 7 bytes, `i` at +0, `s` at +4, `b` at +6, marker at +7.

### 3.5 Element size: always a power of two

`layouts/ML2.java`, consenting classes in null-restricted non-atomic arrays:

    == LB3 payload 3 bytes      nrNonAtomic flat=true atomic=false 4.00 B/elem
    == LS3 payload 6 bytes      nrNonAtomic flat=true atomic=false 8.00 B/elem
    == LDDD payload 24 bytes    nrNonAtomic flat=true atomic=false 32.00 B/elem
    == LD5 payload 40 bytes     nrNonAtomic flat=true atomic=false 64.00 B/elem
    == LD9 payload 72 bytes     nrNonAtomic flat=true atomic=false 128.00 B/elem
    == LD17 payload 136 bytes   nrNonAtomic flat=true atomic=false 256.00 B/elem
    == LX1032 payload 1032 bytes nrNonAtomic flat=true atomic=false 2048.00 B/elem

    Flat Type Array: [LML2$LDDD;  - layout kind: NULL_FREE_NON_ATOMIC_FLAT  - element size 32 aligned layout size 32

- The cause is the array's layout helper, which stores the element size as a power of two: `int esize = log2i_exact(round_up_power_of_2(vk->layout_size_in_bytes(fl.layout_kind())));` (`flatArrayKlass.cpp:157`, read in source).
- No size limit showed up to a 2,048-byte element. The atomic arrays of every class above 8 bytes are references (`nrAtomic flat=false`).

### 3.6 As a field of an identity class, or of a value class

`-XX:+PrintFieldLayout`, `ML`'s holder classes:

    == HMut (mutable fields)
     @8 FLAT 8/8 "isb" LML$VISB; NULLABLE_ATOMIC_FLAT
     @20 FLAT 4/4 "bb" LML$VBB; NULLABLE_ATOMIC_FLAT
     @24 FLAT 2/2 "b" LML$VB; NULLABLE_ATOMIC_FLAT
     @28 REGULAR 4/4 "ssss" LML$VSSSS;
     @40 REGULAR 4/4 "ddiz" LML$VDDIZ;
     @44 REGULAR 4/4 "lddiz" LML$LDDIZ;
    == HVol (volatile fields)
     @8 REGULAR 4/4 "b" LML$VB;
     @12 REGULAR 4/4 "isb" LML$VISB;
    == HNR (@NullRestricted final fields, written before super())
     @8 FLAT 21/8 "lddiz" LML$LDDIZ; NULL_FREE_NON_ATOMIC_FLAT
     @29 FLAT 1/1 "b" LML$VB; NULL_FREE_NON_ATOMIC_FLAT
     @32 FLAT 16/8 "ldd" LML$LDD; NULL_FREE_NON_ATOMIC_FLAT
     @48 FLAT 8/8 "isb" LML$VISB; NULL_FREE_ATOMIC_FLAT
     @56 REGULAR 4/4 "ddiz" LML$VDDIZ;

- **Identity class, mutable or final field:** flat only in the nullable atomic layout, so a payload of at most 7 bytes; `final` changes nothing (`HFin`: `isb` and `b` flat, `ddiz` and `lddiz` references). `volatile` stops flattening (`HVol`; `fieldLayoutBuilder.cpp:60`).
- **`@NullRestricted`** needs a strict field. With the fields written after `super()`, as javac writes a plain constructor, the class does not load:

      HNR0: java.lang.VerifyError: All strict fields must be initialized before super(): 3 field(s) in ML$HNR0

  Written before `super()` (a flexible constructor body), the class loads, and a consenting class of any size is flat, non-atomic (`lddiz`, `ldd`); a non-consenting one of more than 8 bytes stays a reference (`ddiz`); one of 8 bytes or fewer is flat and atomic (`isb`).
- **Value class, strict final field:** flat at any size in the nullable non-atomic layout, each with its own null marker, inside an atomic container (`VBOX`: `@8 FLAT 22/8 "x" LML$VDDIZ; NULLABLE_NON_ATOMIC_FLAT`). A `@NullRestricted` field of a non-consenting class over 8 bytes is a reference there too (`VNDDnr`: `@12 REGULAR 4/4 "c" LML$VDD;`), and in a consenting container a nullable value field is a reference (`LNDD`: `@8 REGULAR 4/4 "c" LML$VDD;`).
- **Budget.** A class flattens at most 1,024 bytes of value fields (`FlatteningBudget`, `fieldLayoutBuilder.cpp:114-129`). `ML2`'s `LX1536`, three null-restricted 512-byte fields: `@8 FLAT 512/8 "a"`, `@520 FLAT 512/8 "b"`, `@1032 REGULAR 4/4 "c"`.

### 3.7 The switches

- **Flags** (`-XX:+PrintFlagsFinal` with `--enable-preview`; all true by default): `UseArrayFlattening`, `UseFieldFlattening`, `UseNullableAtomicValueFlattening`, `UseNullableNonAtomicValueFlattening` (diagnostic), `UseNullFreeAtomicValueFlattening`, `UseNullFreeNonAtomicValueFlattening` (experimental); also `FlatteningBudget = 1024` (experimental) and `FlatArrayElementMaxOops = 4` (diagnostic). Switched off one at a time (`run-layouts.sh`):

      -XX:-UseNullableAtomicValueFlattening   VB plain flat=false 4.00 B/elem;  VB nrAtomic flat=true 1.00 B/elem
      -XX:-UseNullFreeAtomicValueFlattening   VISB nrAtomic flat=false 4.00 B/elem;  VB nrAtomic flat=true 1.00 (naturally atomic)
      -XX:-UseArrayFlattening                 every array flat=false, 4.00 B/elem

- **Annotations**, both internal to `java.base` and honoured on application classes: `@jdk.internal.vm.annotation.LooselyConsistentValue` on a class (consent to non-atomic storage), `@jdk.internal.vm.annotation.NullRestricted` on a strict field. Their Javadoc: "should only be used by internal JDK classes for experimental purposes and should not affect user-observable outcomes."
- **Factories**: `jdk.internal.value.ValueClass.newNullRestrictedAtomicArray`, `newNullRestrictedNonAtomicArray`, `newNullableAtomicArray`; `isFlatArray`, `isAtomicArray`, `isNullRestrictedArray` answer at run time.

## 4. Across a call that is not inlined

`calls/Calls.java`, run by `calls/run-calls.sh`: one static step method a kernel, kept out of line by `-XX:CompileCommand=dontinline,Calls::step*`, a million calls a round with the value carried round the loop through the call's argument and result; the last of 30 rounds:

| kernel | fields | convention on | convention off |
|---|---|---|---|
| `B` | `byte` | 0 bytes a call, 4.2 ns | 16 bytes, 5.4 ns |
| `BB` | `byte, byte` | 0, 2.2 ns | 16, 3.9 ns |
| `SZ` | `short, boolean` | 0, 4.2 ns | 16, 6.0 ns |
| `ISB` | `int, short, byte` | 0, 7.0 ns | 16, 4.1 ns |
| `DDIZ` | `double, double, int, boolean` | 0, 4.8 ns | 32, 23.8 ns |
| `ZDBIS` | `boolean, double, byte, int, short` | 0, 6.4 ns | 32, 22.6 ns |
| `NDD` | `(CC64, ZZ32, Boolean)` with value fields | 0, 6.9 ns | 40, 26.5 ns |
| `IDDIZ` | identity class, the control | 32, 8.2 ns | 32, 17.8 ns |

    DDIZ round 29: 0 bytes, 0.00 bytes/call, 4.75 ns/call
    DDIZ round 29: 32000032 bytes, 32.00 bytes/call, 23.82 ns/call      (-XX:-ValueTypePassFieldsAsArgs -XX:-ValueTypeReturnedAsFields)
                                  @ 495   Calls::stepDDIZ (43 bytes)   failed to inline: disallowed by CompileCommand

- Every value class passes and returns as its fields, whatever its kinds, sub-word and nested included: 0 bytes a call in C2. With the convention off, each call allocates one buffer of the class's instance size (16, 32 or 40 bytes), the result's (inferred: the argument is the previous call's buffer). The identity control allocates one 32-byte object a call either way.
- The nanoseconds are one process each, beside other work, and are not kept. One oddity is not traced: `ISB` ran slower with the convention on (7.0 ns) than off (4.1 ns).

## 5. Tearing

`tear/Tear.java`, run by `tear/run-tear.sh` (2,000 ms a run, two rounds): element 0 of each layout is written with A, every field positive, and B, every field negative; readers read the element whole and count each read that is neither. Mode `1w`: one writer alternates A and B, three readers. Mode `2w`: two writers, one of A and one of B, two readers.

| layout | element | torn, `1w` (two runs) | torn, `2w` (two runs) |
|---|---|---|---|
| `naDDIZ` non-atomic flat | 32 bytes | 16.0 %, 56.9 % | 0.013 %, 0.39 % |
| `naDD` non-atomic flat, `CC64`'s shape | 16 | 16.2 %, 19.5 % | 24.3 %, 0.079 % |
| `naDIZ` non-atomic flat | 16 | 17.5 %, 33.5 % | 22.3 %, 0.60 % |
| `naISB` non-atomic flat | 8 | 16.0 %, 23.7 % | 0.12 %, 0.12 % |
| `naBB` non-atomic flat | 2 | 16.2 %, 21.5 % | 0.093 %, 1.5 % |
| `aISB` null-restricted atomic flat | 8 | 0, 0 | 0, 0 |
| `pISB` plain array, nullable atomic flat | 8 | 0, 0 | 0, 0 |
| `pBB` plain array, nullable atomic flat | 4 | 0, 0 | 0, 0 |
| `pDDIZ` plain array of references | 4 | 0, 0 | 0, 0 |
| `fISB` mutable field of an identity class, flat | 8 | 0, 0 | 0, 0 |
| `kDDIZ` the design: `double[2n]`, `int[n]`, `boolean[n]` | 21 | 75.5 %, 80.5 % | 50.2 %, 25.8 % |
| `kISB` the design: `int[n]`, `short[n]`, `byte[n]` | 7 | 64.2 %, 57.0 % | 39.1 %, 3.8 % |

    naBB 1w: flat=true atomic=false; reads 452123756, torn 73022320 (16.2%), writes 135977754, final element B
    aISB 1w: flat=true atomic=true; reads 428860646, torn 0 (0.00%), writes 778776994, final element B
    pDDIZ 2w: flat=false atomic=true; reads 130980383, torn 0 (0.00%), writes 253475247, final element B
    kDDIZ 2w: double[2n], int[n], boolean[n]; reads 24180249, torn 6240657 (25.8%), writes 30160545, final element torn

- The non-atomic flat layouts copy an element field by field: even a 2-byte element tears. So consenting with `@LooselyConsistentValue` gives up indivisibility at every size, not only above 8 bytes.
- The layouts that tore in no read: 5,908,459,383 reads over the five, in both modes and both rounds. A run that shows none does not prove that none can happen.
- Racing writes leave a mixed value stored: the last `kDDIZ 2w` run ended with element 0 torn. The specification forbids every torn read, a large value object included (`Specification/basic/memory-model.tex:252-256`; `:118-125`).

## 6. A loop over one field

`loop/Loop.java`, run by `loop/run-loop.sh`: a sample is ten passes of a sum over 2^20 elements, each pass checked against the expected sum; 300 samples a process, 50 dropped, the per-process p10 by `perf-probes/bench-stats.py`. Two series: three processes a kernel while another session compiled beside them, then five processes a kernel (load 2.06 to 4.30, another session's JVM beside its end):

| kernel | the array | p10, ms, median (range), 5 processes | first series, 3 processes |
|---|---|---|---|
| `naN` | `int` field of a non-atomic flat `(double, double, int, boolean)` array, 32-byte elements | 11.4 (11.1 to 12.0) | 11.8 |
| `refN` | the same field, plain array of references | 13.0 (12.8 to 14.4) | 13.9 |
| `kN` | `int[]`, the design's array of the `int` kind | 1.5 (1.2 to 1.7) | 1.4 |
| `naRe` | first `double` field of the flat array | 11.8 (11.0 to 12.1) | 11.3 |
| `kRe` | `double[2N]`, every other slot, the design's interleaved array of the `double` kind | 26.7 (7.9 to 26.9) | 26.8 (7.6 to 27.3) |
| `pRe` | `double[N]`, planar | 7.7 (7.7 to 7.8) | 7.8 |
| `pB` | `byte` class, plain array, 2-byte elements | 5.3 (5.2 to 6.5) | 5.3 |
| `nrB` | `byte` class, null-restricted array, 1-byte elements | 0.7 (0.7 to 0.8) | 0.8 |
| `kB` | `byte[]` | 0.9 (0.9 to 1.0) | 0.9 |
| `pS` | `short` field of `(int, short, byte)`, plain array, 8-byte elements | 8.4 (8.1 to 10.9) | 8.6 |
| `kS` | `short[]` | 1.1 (0.8 to 1.2) | 0.9 |

    across processes, per-process p10:
      naN sweep: 5 processes, median 11.4 ms, range 11.1 to 12.0 ms (8.3 %)
      kN sweep: 5 processes, median 1.5 ms, range 1.2 to 1.7 ms (39.1 %)
      nrB sweep: 5 processes, median 0.7 ms, range 0.7 to 0.8 ms (6.8 %)
      kB sweep: 5 processes, median 0.9 ms, range 0.9 to 1.0 ms (8.0 %)

- **An integer field: the field's own array is 7.6 times faster** than the whole-element flat array (`kN` against `naN`, `kS` against `pS`; 8.4 and 9.6 times in the first series). It reads a quarter or less of the bytes, and the integer sum over a primitive array is the loop that C2 can vectorise (inferred; no assembly read).
- **A `double` field summed in order** is bound by the adds, not the bytes: planar 7.7 ms, the flat array's stride of 32 bytes 11.8 ms.
- **The design's interleaved `double[2N]`, read at stride 2, is bimodal:** 26.7 ms in four processes of five and and in six more runs taken with `-XX:+PrintCompilation` to look for the cause (all six slow, so no fast run's compilations could be compared), 7.9 ms in one; the first series showed the same. The cause is not traced. It concerns the design's own layout, not Valhalla's, and it is the case that document 2 marks as interleaving's cost, "a reduction over one field reads every w-th slot" (`representation-design/02-loader-pass.md`, section 4.2), which rung L4b is to measure.
- **A one-field `byte` class** in the null-restricted flat array runs as fast as `byte[]`; in a plain array, with its null marker, 6 times slower than `byte[]`.
- Timing is secondary here: one boot, other sessions' work beside both series, three and five processes.

## 7. What it means for the design and the seam

Each point cites the finding it rests on; what follows from it is inferred unless marked.

**One array per kind against whole elements.**
1. **Bytes.** The JVM's whole elements are the payload rounded up to a power of two, plus a null-marker byte when nullable (sections 3.3, 3.5). One array per kind (`representation-design/03-store-and-semantics.md`, section 2.2) holds exactly the payload. So the design's store is never larger for any measured class, and is 1.5 times smaller for the overview's example (21 bytes against 32).
2. **A loop over one field.** One array per kind is a dense primitive array for each kind of width 1, which ran 7.6 times faster than the JVM's whole-element arrays for integer fields (section 6). For a kind of width 2 or more, the stride question of document 2, section 4.2, stays, now with the bimodal `double[2N]` measurement.
3. **Whole-element reads and writes.** The JVM's whole elements keep a 21-byte element in one 32-byte slot; the design's touch one place in each kind's array. No run here measured a whole-element kernel of mixed kinds. The earlier probe's kernel was of one kind (F-530).
4. **Indivisibility.**
   - Above 8 bytes, the JVM offers what the design offers: an array of references to heap buffers, atomic by publication, at 4 bytes plus one buffer an element (a 32-byte buffer for the example's 21 bytes of fields: section 3.1); or flat storage that tears (section 5). It has no flat atomic layout there (section 3.1). So neither store avoids document 3's M1' for a whole read against a commit, or the curator's answer to A4 for racing writes.
   - At 8 bytes or fewer, the JVM gives a whole multi-slot element indivisible flat storage with no check (`aISB`, `pISB`, `pBB`: no torn read). One array per kind splits such an element over several arrays and tears (`kISB`: 57 to 64 % of reads with one writer). That is a property the per-kind design does not have and a whole-element `long[]` store would have (inferred: one 64-bit access an element). It is an option for A4 (the questions).
5. **Field order.** The JVM reorders by size (section 3.4); the design keeps the table's order of slots within each kind. P-193 makes either unobservable, and the overview's decision 2, ordered typed slots and no packed offsets in the record, lets any store compute its own offsets. Nothing here asks the table to change.

**The store's seam (P-193).**
6. The earlier probe's reading that a JVM flat `CC64` array "can replace the store behind the helpers alone" as the same interleaved layout (`representation-design/00-rungs.md`, L4b's note; `perf-probes/valhalla-ea/REPORT.md`, section 5.1) holds for a one-kind element whose payload is a power of two, `CC64` at 16 bytes. For three `double`s (24 bytes to 32) or mixed kinds, a JVM store would change the bytes an element and the loops' speed. It would still sit behind the same helpers, keyed by store and logical index (`03-store-and-semantics.md`, section 3.2), so the seam holds; only "like for like" does not.
7. M1' lives in the store's helpers (`03-store-and-semantics.md`, section 2.5, item 3). Since a JVM non-atomic flat store tears like the per-kind store (section 5), the check stays with whichever store holds a multi-slot element over 8 bytes. A JVM atomic store of 8 bytes or fewer would not need it.

**The calling convention.** Rung C4's note says that C4, the carrier, is the first rung a Valhalla backend deletes (`00-rungs.md:58`). Section 4 widens F-531 to every kind the table will hold, `byte` and `short` included, and to a nested value type: the JVM's convention would do C4's work for all of them.

**P-196's `byte` and `short` kinds.** A `byte[]` or `short[]` store is as dense and as fast as the JVM's best for a sub-word value class (its internal null-restricted array) and twice as dense as a plain value array, and 6 times faster in a loop than one (sections 3.2, 6). Nothing here argues against the kinds that P-196 decides.

**Ruled out.** P-190 rules out none of the options below: each is a rule by representation for every program, and none names a library function. P-193 rules out any store whose layout a program could observe or that gives a program a store's identity; no option below does either. A layout that bakes the JVM's internal API (`@LooselyConsistentValue`, `ValueClass`) into the language's semantics would tie them to one store and break the specification's indivisibility (section 5); P-193 rules that out as a semantics, though not as a store behind the seam.

## Defects

- None in the tree: nothing of the tree ran.
- **A correction of the record's reading, not a defect.** The Valhalla review's table gives `Boolean`, with `ZZ32`, `RR32` and `Char`, a nullable atomic element of "5 bytes, rounded to 8" (`reviews/valhalla-state-2026-12-14.md`, the table after `fieldLayoutBuilder.cpp`'s). Measured: a one-`boolean` class takes 2 bytes (section 3.2); the 8 is right for the 4-byte ones.

## Sentences of the specification made false

None. Nothing was changed.

## Decisions

No decision of the curator covers these.
- **The same JDK build as the earlier probe**, so that its findings and these compare; checked by checksum.
- **Value records, not hand-written value classes**, for brevity: a value record is a value class whose fields are its components, in declaration order (the layout prints show them so).
- **The internal factories and annotations**, as the earlier probe used them, since a plain array is the only public form and shows little above 7 bytes.
- **Bytes an element by allocation, not by layout lines alone**, so that every number is the JVM's own count; the layout lines confirm each (sections 3.2 to 3.5).
- **Tearing with values whose every field differs**, so that a read mixing any two fields counts, and with one element under contention, to make tearing as likely as possible. Both modes are outside the specification's discipline for unsynchronized writes, but the specification's indivisibility binds every read (`memory-model.tex:252-256`).
- **The design's per-kind layout in the tearing and loop runs**, as the comparison the brief asks for.
- **The timed series kept though other sessions' work ran beside them**, since they agree with each other and timing is secondary; the machine is named with the loads.
- **HotSpot's source read from GitHub**, to explain the power-of-two rounding and the field rules that the runs show; each such claim is marked.

## Points to report

The brief's points, all reached:
- **Sub-word and mixed classes, alone and beside wider ones, in each array form, as fields and across calls:** sections 3.2 to 3.6 and 4.
- **Reordering, padding, packing, the size limits, the null marker, atomicity, and the flags and annotations:** sections 3.1 and 3.4 to 3.7.
- **Tearing for each flat layout:** section 5.
- **A loop over one field against the design's layout, with the machine named:** sections 2 and 6.
- **What each finding means for one array per kind against whole elements, and for the seam:** section 7; options in the questions.

## For FACTS

1. **On JDK 28 EA, a value class's flat array element is its layout rounded up to a power of two, and a flat layout over 8 bytes exists only non-atomic, by the class's consent through the internal `@LooselyConsistentValue`, in the internal null-restricted array; so `(double, double, int, boolean)` takes 32 bytes an element against 21 in one array per kind, and a plain array of it holds references.**
   - Limits: JDK 28 EA `28-ea+28-2339`, `--enable-preview`; Java classes, not Fortress; compact headers on.
   - The choice a later worker would get wrong: taking the JVM's whole-element flat array as the design's layout for a mixed or three-`double` type, as it is for `CC64` (F-530).
   - Evidence: `perf-probes/valhalla-mixed/layouts/run-layouts.sh` at `7bce26dd40`: `PrintFlatArrayLayout`'s `element size 32 aligned layout size 32` and the allocation per element; `flatArrayKlass.cpp:157` at `jdk-28+28` (read in source). Detail: this report, sections 3.3 and 3.5.
2. **On JDK 28 EA, a one-field `byte`, `short`, `char` or `boolean` value class is as dense as its primitive array only in the internal null-restricted array; a plain array of it takes twice the bytes, with a null-marker byte an element, and a loop over a plain `byte`-class array ran 6 times slower than over `byte[]`, where the null-restricted one ran as fast.**
   - Limits: as 1; the loop timed on one boot with other work beside it, 5 and 3 processes.
   - The choice a later worker would get wrong: expecting a Valhalla `Byte` class in a public array to equal P-196's `byte[]` store.
   - Evidence: sections 3.2 and 6 (`ML`, `Loop` kernels `pB`, `nrB`, `kB`). Detail: those sections.
3. **On JDK 28 EA, every non-atomic flat array layout tears when a task writes an element that others read or write, from a 2-byte element up (16 to 57 % of reads with one writer); the atomic flat layouts (8 bytes or fewer), a flat mutable field of an identity class, and an array of references showed no torn read in about 5.9 billion; and one array per kind tears (57 to 81 %).**
   - Limits: one element under contention, 2-second runs, two rounds, four threads; a run without a torn read proves no absence.
   - The choice a later worker would get wrong: storing a Fortress value type in a JVM non-atomic flat array without document 3's check, or reading a JVM atomic flat element as needing one.
   - Evidence: `perf-probes/valhalla-mixed/tear/run-tear.sh`, section 5's lines. Detail: section 5.
4. **On JDK 28 EA, C2 passes and returns value classes of `byte`, `short`, `boolean` and mixed fields, and a value class with value fields, as their fields across a call it does not inline: 0 bytes a call; with the convention off, one buffer of the instance size a call.** This widens F-531 to every kind.
   - Limits: one process a kernel, 30 rounds of a million calls.
   - Evidence: `calls/run-calls.sh`, section 4, with `PrintInlining`'s "failed to inline: disallowed by CompileCommand". Detail: section 4.
5. **On JDK 28 EA, a value field of an identity class is flat only in the nullable atomic layout (a payload of at most 7 bytes), never when `volatile`; a `@NullRestricted` field must be written before `super()` (otherwise `VerifyError: All strict fields must be initialized before super()`); in a value class a strict value field is flat at any size with its own null marker, up to 1,024 bytes of flat fields a class; and the JVM orders fields by decreasing size, the null marker in the first hole.**
   - Limits: as 1.
   - The choice a later worker would get wrong: reading the table's slot order as the JVM's, or expecting a mutable multi-slot field to be flat and atomic on the JVM.
   - Evidence: section 3.6's `PrintFieldLayout` lines; `fieldLayoutBuilder.cpp:60`, `:114-129`, `:229-231`, `:1236-1260` (read in source). Detail: sections 3.4 and 3.6.
6. **In Java on JDK 28 EA, summing every other slot of a `double[2N]` ran at 26.7 ms for ten passes of 2^20 in most processes and 7.9 ms in some (planar `double[N]` 7.7 ms); summing an `int` field from its own `int[]` was 7.6 times faster than from a whole-element flat array of `(double, double, int, boolean)`.**
   - Limits: one boot, other sessions' work beside; the bimodality's cause not traced.
   - The choice a later worker would get wrong: timing the interleaved layout's field loop in one process.
   - Evidence: `loop/run-loop.sh`, section 6. Detail: section 6.

## Commands

- **The layout printers need the unlock first on this container:** `java -XX:+UnlockDiagnosticVMOptions -XX:+PrintValueLayout -XX:+PrintFlatArrayLayout -XX:+PrintFieldLayout …`; without it the JVM refuses: "Error: VM option 'PrintValueLayout' is diagnostic and must be enabled via -XX:+UnlockDiagnosticVMOptions." The container's `_JAVA_OPTIONS` unlocks only after the command line.
- **The experimental flattening flags** need `-XX:+UnlockExperimentalVMOptions`.
- **A `@NullRestricted` field in Java source** is written in a flexible constructor body, before `super();`.
- **`layouts/summarize.py`** turns a run of `ML` under the printers into one block a class: fields with offsets, the five layouts, the null marker, the flat array classes, and the program's own lines.
- The other commands are the earlier report's ("Commands"), and each script's header.

## Rules for the skills

- **A layout printer's lines and a Java program's lines interleave out of order in one output file** (the JVM's `tty` and `System.out` buffer apart). Parse the JVM's lines by class name, not by position (seen in `ml-print.txt`).

## Questions for the curator

These are decisions not taken; the reader of this note brings them.

1. **A4, with one more option: multi-slot elements of at most 64 bits.** A4 asks what happens when racing writes tear a multi-slot element (`reviews/representation-design-review-2026-12-13.md`, A4; `PLAN.md:133`). This probe measured that the JVM gives elements of 8 bytes or fewer flat indivisible storage with no check, and that one array per kind tears them (sections 5 and 7, item 4). Such elements are common in P-196's set: `(ZZ32, Boolean)`, two `ZZ16`, eight `NN8`, two `RR32`.
   - Ways:
     - (a) As designed: one array per kind for every multi-slot type; M1' for a whole read against a commit, and A4's answer for racing writes, at every size.
     - (b) An element of at most 8 bytes in one `long` slot of a `long[]`, its fields packed by the store, read and written by one 64-bit access: indivisible against commits and racing writes, as the JVM's atomic flat layout is; one array per kind above 8 bytes. Its cost: a shift and a mask at each field access, and a loop over one field reads 8 bytes an element (the JVM's 8-byte form ran 7.6 times slower than `short[]` in section 6). It reopens document 2's choice against bit conversion (`02-loader-pass.md`, section 4.2), there made for one array of mixed kinds at any size.
     - (c) Leave it to a Valhalla backend, which gives (b)'s indivisibility to value classes of at most 8 bytes, in plain arrays only up to 7 bytes, and at 8 only through internal API on JDK 28.
   - P-190 and P-193 rule out none of them: each is a rule by representation behind the store's seam. The layout itself is the coordinator's to confirm (`02-loader-pass.md:212`); what is his is A4, whose options (b) adds to.
2. **No other.** Nothing here changes P-84, P-192, P-193 or P-196. Section 7, item 6 refines the earlier probe's "like-for-like swap" for L4b's note, which is the coordinator's.

## Files

- `layouts/ML.java`: 50 value records, sub-word, mixed, reordered, nested and consenting, in four array forms, and the holder classes.
- `layouts/ML2.java`: element size against payload, and the flattening budget (generated records).
- `layouts/summarize.py`: the summary of a printed run.
- `layouts/run-layouts.sh`: both programs under the printers, and three flags switched off.
- `calls/Calls.java`, `calls/run-calls.sh`: the calling convention, on and off.
- `tear/Tear.java`, `tear/run-tear.sh`: tearing, twelve layouts, two modes.
- `loop/Loop.java`, `loop/run-loop.sh`: a loop over one field, eleven kernels.
- The JDK and every output under `tmp/` (gitignored), re-made by the scripts.
