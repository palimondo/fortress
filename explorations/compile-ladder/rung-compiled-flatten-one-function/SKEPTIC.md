# Rung K1: the skeptic's check

One launch of the skeptic worked this rung, on the worker's head `f639cc6d63` (code `dd28658a3a`).
Its commits: `fe497d2bea`, `07fcbfecd4`, `cb6b4b8012`, `ec48ad367a`, all corrections of the report,
the record and the tests; none changes code, so the head returned runs `dd28658a3a`'s code, which the
skeptic's byte oracle ran. Verdict: **approved**: K1 is a consolidation that changes no class file of
the corpus, with no fix contested.

## What was checked

1. **The stages.** None ran. The diff changes no file of the checker (no `scala_src/`, no generated
   checker code); its code paths are the code generator, `NamingCzar` and the class loader, which the
   section names (STAGE_BLIND). The distance stage's CodeGen anchors are untouched:
   `python3 explorations/coordinator/tools/distance/shadow-patch.py ProjectFortress/src/com/sun/fortress <scratch>`
   printed `shadow sources written to ...`, exit 0, and no hunk of `git diff -U0 2350a5d511 dd28658a3a`
   in CodeGen.java falls in the constructor's loop (CodeGen.java:562-623) or `forComponent`'s
   declarations (:3109-3219).
2. **The goal and a test first.** No Fortress program can observe a consolidation's goal; none is owed
   (the curator's rulings of 2026-12-16, CLIMB-BATCH-42.md, "The rulings on tests written first").
   What shows the goal met is the byte oracle, run again by the skeptic (below), and the guard. The
   guard is no test first; its runs are in the worker's logs: base, walk, `# harness-one
   2026-12-19T06:37:56Z; tree 2350a5d511; ...`, `PASS`, `OK (1 test)`; final code, walk, `tree
   dd28658a3a`, `PASS`, `OK (1 test)`; compiled on the one library by
   `explorations/coordinator/tools/suite-compiled/run.sh`, `LISTED 1 PASS 1 FAIL 0` on the base and
   `tests/DispatchArgumentShape.fss one listed PASS` after each of the seven code commits' builds.
3. **The diff, line by line.** `probes/skeptic/rolecheck.py` pairs each base call of a descriptor
   function with its head call through the diff: `same 77 differ 38`. Of the 38, 31 are in CodeGen,
   OverloadSet, VarCodeGen and FortressMethodAdapter and 7 in NamingCzar, each a flag that gives no
   other answer for the type the line passes: `boxed` at an arrow, a trait, a bound, a receiver or an
   owner (only `forTupleType` reads it); `asInterface` gained by the five INTERFACE lines, whose
   `jvmTypeDescAsTrait` already had it; `withLSemi` at `tupleElementsMethods`' two tuples
   (CodeGen.java:1587, :1592), whose spread elements are written `L...;` either way, and at
   `parameterTypesAtInstance`'s key (:1651), compared only with another such key (:1492, :1500). The
   lines that no pairing reaches were read: `extendsClauseToInterfaces` (NamingCzar.java:898) gives
   for a carried parent `makeInnerClassName(api, id, "")`, the old `s1`, since no carried type has
   static arguments (`specialFortressTypes`, NamingCzar.java:587-618), and for any other trait the old `s2`; the
   splice variant's elements (:1150-1158) are `makeBoxedTypeName` of each, the old
   `jvmTypeDesc(p, true, true)` for every kind (trait, arrow, union, intersection, variable, nested
   tuple, `()` through `Naming.internalToDesc`'s snowman, `Bottom`, `Any`); `forTupleType`'s spread
   (:1571-1575) the same; `Flatten.spreadParameter(boxedSig)` the old `elementsSig`;
   `Flatten.parameterCount` the old `parseArgs(mangleMethodSignature(...)).size()` for every
   descriptor that `jvmTypeDesc` writes; `Instantiater.visitMethod`'s new conditions the old ones for
   every stamped name, since no generated type name holds `;` (`instantiatedGenericDecoration`,
   NamingCzar.java:2107-2127, writes none); `InstantiationMap`'s flag was dead, each path setting it
   false before any read (2350a5d511: InstantiationMap.java:234, :343), so the closure field's second
   form and `MethodInstantiater`'s branch never ran; the METHOD role is `jvmMethodDesc`'s
   `forArrowType` term for term, and its five callers each pass an `ArrowType` (CodeGen.java:2340,
   :2477, :3440, :5391, :10511). Every boolean form and wrapper is deleted: `grep -h '\bjvmTypeDesc('`
   over the four files, `grep -c 'true\|false'`, prints 40 at the base and 0 at the head.
4. **Where it belongs.** `runtimeSystem/Flatten` is fork X4's place; it reuses the loader's own
   splitter, `InstantiationMap.extractStringParameters`, and `Naming.internalToDesc`, and reaches no
   class of the checker or of `nodes`: its imports are `java.util`; `Naming` and `InstantiationMap`
   import `useful`, ASM and `compiler/nativeInterface/SignatureParser`, which imports only `Naming`,
   `java.util` and ASM.
5. **The guard.** Its three cases are the section's (A14 as `shaped`, A13 as `AtTuple`/`PairBody`
   and `byCount`, A15 as `OTIMES`), each declaration returning its label and each call's label
   asserted; one comment line, the file named by its family. The checker accepts its overloadings:
   `FORTRESS_LIBRARY=one ... bin/fortress typecheck DispatchArgumentShape.fss` with the head's build
   printed nothing, exit 0. The rename is a delete and an add to git (22 lines kept of 54).
6. **The skeptic's programs** (below): the byte oracle again, and a differential of 101 compiled tests
   and five programs of the skeptic's, old code against new.
7. **The three homes.** The report's two defects read in the code: the spread form at a one-value
   position, CodeGen.java:8408 measured now (NEW-K1-1, below) and OverloadSet.java:687, :749 shown by
   no run; the dispatch descriptor's joined tuple among several parameters (OverloadSet.java:957,
   :969), shown by no run.
8. **The ledger.** `ledger.py find --open --all --cites` gives 6, 36, 13, 0, 2, 1, 0 and 3 open rows
   for NamingCzar, CodeGen, OverloadSet, VarCodeGen, FortressMethodAdapter, Instantiater,
   InstantiationMap and MethodInstantiater, as the report says; none closes, since nothing a program
   does changes. R-1055 (an object's one pair value parameter, the factory's spread) and R-1056 (a
   generic operator applied to a pair: the call spreads the pair, the instance takes it boxed) are
   the rows of tuple spreading's sites; R-1056 is the call side deciding apart from the callee's
   descriptor, the drift check's finding below.
9. **The report.** Its provenance lines open where they say (review :71, the heading of section 1.2;
   design document 1 :228, the heading of section 4.1; Instantiater.java:136 at 2350a5d511,
   `visitMethod`). The specification grep prints nothing, so no sentence is made false. No whole
   suite is owed: no checker, walk or shared phase changed. Its corrections are below.
10. **Competing declarations.** `class Flatten`, `enum Role` and `pushTupleElements` are declared once
    in `ProjectFortress/src`, and no test names them.
11. **The failure mode.** The fold turns a quiet answer into a loud one: METHOD at a non-arrow is a
    `CompilerError` where the clone answered, reached by no caller. One loud failure turns quiet:
    `Flatten.parameterCount` counts a character that the old count's
    `mangleMethodSignature` refused with an `Error`; every descriptor counted is `jvmTypeDesc`'s, which
    writes no such character, and the oracle and the differential compare equal.
12. **The curator's three criteria**, below.

## The byte oracle

The architecture review's oracle (section 3.1), by the worker's driver, unchanged, now
`oracle/oracle.sh` beside the report, each side's caches starting empty:
`oracle.sh base /home/user/fortress-base42b <work>` and
`oracle.sh head /home/user/fortress-compiled-flatten-one-function <work>`, then
`python3 -I oracle/jarcmp.py base head`:

    base one-library exit=0 210s
    OK (14 tests)
    base verif Fail over lines: 0
    base VerifyError lines: 0
    TOTAL jars 243, entries 32835, classes 25548, jars differing 0

The head side printed the same lines (`head one-library exit=0 244s`). Each side printed a PASS line
for each stress program and an `-- ALL PASS` line for each quick check. Every class is compared,
RangeInternals' 271 among them (`same one/bytecode_cache/RangeInternals.jar: 291 entries (271
classes), 0 differ`), and the five stamped `expanded.jar`s, `same exp/CC64MandelbrotStored/expanded.jar:
887 entries (887 classes), 0 differ`. The 25,548 classes count the one library's 2,196 once in each
of the six caches folders that hold them: 3,472 compiled, 10,972 stamped, 124 native wrappers. No
path is replaced: `grep -rl '/home/user'` over each side's jars and wrapper classes lists none, so the
brief's two ways were not needed. The skeptic's head side equals the worker's byte for byte
(`jarcmp.py oracle/head skeptic/oracle/head`: `jars differing 0`).

Negative control: `negctl.py head/one/bytecode_cache/fortress.FortressLibrary.jar neg/b/...`, then
`jarcmp.py neg/a neg/b`:

    DIFFER fortress.FortressLibrary.jar: 2539 entries (1575 classes), 1 differ, 0 in one only
    TOTAL jars 1, entries 2539, classes 1575, jars differing 1

exit 1.

**A run that differed, and why.** The skeptic's first base side passed the K1 worktree as `<tree>`,
so the base build's code compiled the worktree's library sources, byte-identical to its own, while
the source path found their apis in the base build. It differed from the proper base side in 31 of
243 jars (`jarcmp.py base-mixed base`: `jars differing 31`), the head side in the same 31. The ladder,
for two classes: `javap -c -p`, constant-pool indices blanked, shows `List$minSize` writing `44`
through a numeral coercion place, `getstatic List."\=numeral\%coercion\%0"`, where the proper compile
writes `ldc 44` and `FZZ32.make`, and `CompilerLibrary$NN32_MAX` the same. The library's own number
types, read through another tree's apis, were not taken for the built-in ones; the cause was not
looked for. It is not K1's: the proper base side, rerun with the base build as its `<tree>`, equals
the head. The rule it gives, under "Rules for the skills".

## The differential

`probes/skeptic/diff.sh <side> <tree> <skeptic-dir>`, on each side from that side's oracle folders,
at one thread:

- **101 compiled tests** of `compiler_tests` that write a tuple type, varargs or a typecase
  (`probes/skeptic/difflist.txt`), in one `junit` JVM: `Tests run: 235, Failures: 3, Errors: 0` on
  both sides, the same three, each a run-only file whose `...Link.test` the list omits
  (`InferDependentBound.test`: `tests=InferDependentBound run run_out_contains=PASS`, `Could not load
  InferDependentBound`). Their jars: `jarcmp.py diff/base/tests diff/head/tests`, `TOTAL jars 120,
  entries 2562, classes 2091, jars differing 0`.
- **The skeptic's programs.** `SkTupleSites` (a generic object stamped at a pair, a method defined at a
  pair's elements through the trait, a generic function at a pair, an overload's tuple arm beside a
  string and a `ZZ32`, a functional method at a pair, a mixed pair, top-level tuple bindings, a
  function expression at a pair, a tuple of calls capturing a pair, a typecase at a pair): walk
  `PASS`; compiled `PASS` on both sides under the prelude and the one library, at `FORTRESS_THREADS=1`
  and `=4`. `SkVarargs` (one library: three values, one tuple as the arguments): `PASS` both sides.
  `SkVarargsObject`: refused by both sides at compile, `Varargs parameters of objects are not
  allowed.`, as walk refuses it, so the factory's count never meets a varargs object. Their jars,
  `TOTAL jars 27, ... jars differing 0` (prelude) and `TOTAL jars 35, ... jars differing 0` (one
  library); their stamped classes, 38, 266 and 402, `jars differing 0` each.
- **`SkTupleVarExport` and `SkTupleVarImport`**, an imported top-level variable of a tuple type,
  CodeGen.java:8408's reserved line: walk `REACHED`, `PASS` on both codes; compiled, on both sides
  and under both libraries, `java.lang.ClassFormatError: Field "ONLY" in class SkTupleVarImport has
  illegal signature "Lcom/sun/fortress/compiler/runtimeValues/FZZ32;Lcom/sun/fortress/compiler/runtimeValues/FZZ32;"`.
  A defect that K1 keeps, not one it makes: NEW-K1-1.

## The drift check

The sites the diff adds or widens:

- **`runtimeSystem/Flatten`** (Flatten.java:14), the flatten of document 1, section 4.1, a named
  site, where the six places' spreading now sits.
- **`Flatten.Role` at 102 call lines** of the four files, each replacing flags at a line that
  already chose a form; the pairing above shows each role giving its line's old answer, so no line
  chooses a form where it chose none.
- **`CodeGen.pushTupleElements`** (CodeGen.java:1068), one emitter of the sequence that
  `tupleElementsBridge` and `OverloadSet.pushTupleElements` each wrote; it spreads no descriptor.
- **`NamingCzar.jvmTypeDesc(type, ifNone, role)`** (NamingCzar.java:1515-1529), the role's entry.

Call lines that still pass a flag to a descriptor function: none (above). Lines that name a role
other than their position's, with the worker's reason, the answer each gave kept: OverloadSet.java:687
and :749, a dispatch's result; CodeGen.java:8408, an imported variable's field, now measured
(NEW-K1-1).

The search of `ProjectFortress/src` for what `Flatten` decides, that a declaration's lone tuple
parameter travels as its elements, finds other places that decide it by their own tests of the
syntax tree and ask `Flatten` nothing:

- the callee's binding of its parameters, `CodeGen.addParams` (CodeGen.java:4353), and its count,
  `generateFunctionalBody` (:4214-4219);
- the dispatch method's arm conditions, `OverloadSet.generateCall` (OverloadSet.java:1557, :1569),
  which the worker kept (its decision 7);
- the call's spread of a tuple-typed argument, `evalArg` (CodeGen.java:9435), which `forOpExpr`
  reaches by its own test (:7065-7067); R-1056 is this site disagreeing with a generic callee.

Each is a finding. The first and third are declarations outside the section's places, reported for
the batch after, the rung not widened. The second is inside place 3, but its move is not small: the
conditions send a lone `()` or varargs tuple parameter to `element_arms`, an answer that no role
gives, so a move through the roles would change those dispatches; it is reported for the batch after
with the others. Two places that read a tuple's elements decide something else: `evalVarargsArgs`
(CodeGen.java:9261-9284), a tuple argument's elements as a varargs call's arguments, and
`NamingCzar.makeTupleElementDescriptors`, the elements' names for a pattern's binding of a boxed
tuple, which spreads no parameter.

## The corrections

No program can observe a correction's goal; what shows each right is the tree it cites.

- `fe497d2bea`: REPORT.md cited the oracle's driver, its negative control and the role check by files
  of the rung's scratch; the driver (unchanged), `jarcmp.py` (the review's appendix, verbatim) and
  `negctl.py` are now in `oracle/`, and `rolecheck.py` in `probes/skeptic/`. Section 1 said 31 lines
  differ "each only where its type cannot be a tuple", with categories summing to 33; it now gives
  rolecheck's 31 with the two tuple lines.
- `07fcbfecd4`: record.md said that Flatten alone decides tuple spreading; its finding, FACTS entry
  and Revival change now name the three kinds of site above as limits. The F-354 replacement's
  "the same 25,548 classes" now says what the count holds. F-354's "wherever the source sits" is
  narrowed by the mixed run.
- `cb6b4b8012`: the imported tuple variable's homes (tests-writing.md, "How a defect is recorded",
  item 2: variables.tex, section "Top-Level Variable Declarations", settles the answer):
  `ProjectFortress/compiler_tests/XXXImportedTupleVariableCompiled.test` with
  `ImportedTupleVariableCompiledLink.test` and its exporter `ImportedTupleVariableApi`, and the row
  NEW-K1-1 in record.md. Through the harness at the head,
  `bin/fortress junit compiler_tests/ImportedTupleVariableCompiledLink.test compiler_tests/XXXImportedTupleVariableCompiled.test`:

      Caused by: java.lang.ClassFormatError: Field "ONLY" in class XXXImportedTupleVariableCompiled has illegal signature "L...FZZ32;L...FZZ32;"
      Saw expected failure (Exit code != 0)
      OK (2 tests)

  and, with `(a, b) = corner` changed for one run to `(a, b) = (5, 6)`:

      Failed to satisfy run_out_does_not_contain; expected
      Tests run: 2,  Failures: 1,  Errors: 0

- `ec48ad367a`: the differential's programs, its driver and its list, in `probes/skeptic/`.

Contested: none.

## The curator's three criteria

- **Needless cost.** None that counts. `forTupleType` now builds the tuple's name and splits it
  where it walked the elements, one linear pass more per spread descriptor at compile time.
  `Instantiater.visitMethod` calls `Flatten.tupleParameter` for every stamped method, also where the
  descriptor did not change, where the old code tested `desc.equals(newDesc)` first: a substring and
  three character tests per method. No search grew.
- **The smallest change.** Code lines +347 -481 (`git diff --numstat 2350a5d511 dd28658a3a --
  ProjectFortress/src`), the 125 of `Flatten.java` among the added; every wrapper, the clone, the
  dead flag, the dead closure branch, `descToInternal`, `jvmTypeDescs` and
  `jvmTypeDescForGeneratedTaskInit` deleted. The enum of nine roles is more than four forms, a
  choice fork X4 leaves to the worker and its decision 1 argues.
- **Correct.** The oracle compares every class of the corpus equal, the differential every class of
  101 compiled tests and the skeptic's programs, old code against new; the reading of item 3 covers
  each line that the corpus does not reach.

## Rules for the skills

- In a byte oracle across two builds, each side compiles its own tree's library: `FORTRESS_HOME` and
  the library sources one tree. The base build's code compiling another tree's identical library
  sources gave 31 of 243 jars otherwise (above). The worker's driver does so when its base side is
  given the base build as `<tree>`.
- Comparing two trees' class files needs no path replacement while no class holds a path: check with
  `grep -rl '/home/user'` over the jars and wrapper classes before choosing a replacement.

## Verdict

**Approved.** The rung is a consolidation that changes no class file of the corpus, its proof run
twice, and the record now says what the function does not yet hold.
