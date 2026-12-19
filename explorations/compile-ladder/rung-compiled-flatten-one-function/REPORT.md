# Rung K1: tuple spreading as one function, and descriptors chosen by role

- problem: the six implementations of tuple spreading and ~107 call lines choosing a descriptor's form by flags, explorations/reviews/compiler-architecture-review-2026-12-14.md:71
- spec: none: `grep -rniE 'JVM descriptor|method descriptor|tuple.{0,30}(spread|flatten)|(spread|flatten).{0,30}tuple|one JVM parameter' Specification --include=*.tex` prints nothing
- precedent: the table's flatten function, explorations/representation-design/01-table-and-codegen.md:228, and the loader's own string-level spread that it reproduces, Instantiater.visitMethod at the base, ProjectFortress/src/com/sun/fortress/runtimeSystem/Instantiater.java:136 (2350a5d511)
- deviation: Flatten computes today's tuple spreading, not the design's unboxed entries (fork X4), ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:1
- deviation: three call lines whose position holds one value keep the PARAMETERS role, the answer they gave, ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:686
- deviation: generateCall's arm conditions still read the member's one parameter's type, ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1557
- historical: compiler/NamingCzar.java, compiler/NamingCzarJUTest.java, compiler/OverloadSet.java, compiler/codegen/CodeGen.java, compiler/codegen/VarCodeGen.java, compiler/nativeInterface/FortressMethodAdapter.java, runtimeSystem/Instantiater.java, runtimeSystem/InstantiationMap.java, runtimeSystem/InstantiationMapJUTest.java, runtimeSystem/MethodInstantiater.java, all under ProjectFortress/src/com/sun/fortress/, ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java:1

One launch worked this rung. Branch `wip/rung-compiled-flatten-one-function`, nine commits on
2350a5d511, the code's last `dd28658a3a`. Machine: 4 CPUs, booted 2026-12-19 06:20 UTC, JDK
25.0.5.1. No timing is taken.

## 1. What changed and why

The goal: tuple spreading (F-378), a declaration's one parameter of a tuple type passed as its
elements, one JVM parameter each, is decided by one string-level function that both layers call,
and each call line that chose a descriptor's form by flags names the role of its position; no
class file changes. No Fortress program can observe the goal (no behaviour changes), so no test
comes first (P-102 and the curator's rulings of 2026-12-16 for a consolidation); the proof is the
byte oracle across two builds (section 3) and the guard (section 2).

**The new function.** `runtimeSystem/Flatten.java` (125 lines), a run-time class that imports
only `java.util` and its own package (`Naming`, `InstantiationMap`): no class of the checker, none
of `nodes`, so the class loader loads it (document 1, section 2.5, the run-time core's rule).
Its members:

- `Flatten.Role`, one enumerated value per position, each with three properties (descriptor
  form or internal name; a tuple spread or boxed; a special type as its trait's interface):
  `PARAMETERS` (a declaration's parameters: one tuple parameter is its elements), `ELEMENT` (one
  parameter among several, an argument, a tuple's element), `RESULT`, `LOCAL`, `FIELD`,
  `CAST_TARGET` (a class that a cast or an instance test names), `CLASS` (an owner, a type's
  class, a type in a key), `INTERFACE` (an interface position), `METHOD` (an arrow as a
  method's descriptor). Flatten.java:22-58.
- `isTupleName(String)`, `tupleElements(String)`, `spread(String)`: the elements of a boxed
  tuple `Tuple⟦E1,...,En⟧`, and their descriptors concatenated, the spread form.
- `tupleParameter(String desc)`, `spreadParameter(String desc)`: the boxed tuple that is a method
  descriptor's one parameter, and the descriptor with it spread.
- `parameterCount(String desc)`: a descriptor's JVM parameters, oxford brackets skipped.

**The six places and the factory's spread, before and after** (each place one commit, in the
mission's order; base line numbers at 2350a5d511, head at dd28658a3a):

| place | before | after |
|---|---|---|
| 1 NamingCzar (61514bfcc5) | `jvmTypeDesc`'s `forTupleType` spread by `jvmTypeDescs`, its own walk over the elements (NamingCzar.java:1641, :1567-1576); the splice variant boxed each element by its own loop (:1160-1191); `jvmSignatureFor`'s domain through the 2-arg default and each other parameter through `jvmBoxedTypeDesc` (:1068, :1115, :1140); `jvmMethodDesc`, a second visitor (:1723-1783); `extendsClauseToInterfaces` computed `s1` and `s2` and chose (:908-915) | `forTupleType` answers `Flatten.spread(makeTupleDescriptor(...))` (NamingCzar.java:1571-1575, `Flatten.spread(res)` at :1573); the splice variant takes the domain's elements from `Flatten.tupleElements` (:1150-1158, `Flatten.tupleElements` at :1153); `jvmSignatureFor` names PARAMETERS, RESULT and ELEMENT (:1040-1041, :1049, :1096, :1121); a new entry `jvmTypeDesc(type, ifNone, Flatten.Role)` (:1515-1529, the role at :1522); `extendsClauseToInterfaces` one answer, the INTERFACE role's (:898); `jvmTypeDescs`, the Option overload and `jvmTypeDescForGeneratedTaskInit` (no caller; a seventh walk that spread each free variable) deleted |
| 2 CodeGen's bridges and the factory (c4beb29ac3) | `tupleElementsBridge` walked the tuple type's elements for each getter and cast (CodeGen.java:1051-1061); `tupleElementsMethods` computed the elements' descriptor by the splice variant over the tuple and loaded `tuple.getElements().size()` locals (:1590-1606); the factory tested `numParams == 1 && ... instanceof TupleType` (:6274-6280) | `tupleElementsBridge` calls `pushTupleElements(mv, tupleName)`, a new emitter that reads the elements by `Flatten.tupleElements` (CodeGen.java:1052, :1063-1080); `tupleElementsMethods` takes `Flatten.spreadParameter(boxedSig)` and its `parameterCount` (:1601, :1611); the factory's count is `Flatten.parameterCount(sig)` |
| 3 OverloadSet (ae1f20ace0) | `dispatchArgCount` by `NamingCzar.parseArgs(Naming.mangleMethodSignature(...)).size()` (OverloadSet.java:1535-1536); its own `pushTupleElements` over the tuple type (:2044-2055) | `Flatten.parameterCount(getSignature(...))` (OverloadSet.java:1538); `CodeGen.pushTupleElements(mv, fullname)` (:2003); the private copy deleted |
| 4 Instantiater.visitMethod (a8abae41b2) | substring, `split(";")`, `extractStringParameters` and a join, twice (Instantiater.java:150-186) | `Flatten.tupleParameter` finds the stamped tuple, `Flatten.spreadParameter` and `Flatten.tupleElements` give the method and the bridge (Instantiater.java:139-152) |
| 5 InstantiationMap (27f28da093) | the flag `unwrap_expanded_tuples_in_arrows` threaded through eight methods, overridden to false at :234 and :343, so mVIO's arrow branch never ran | flag, default and branch deleted; a comment states the rule left (InstantiationMap.java:21-26); mVIO's unused `tag` parameter deleted |
| 6 visitField and visitFieldInsn (6b671398ef) | two closure fields where the flagged translations differ (Instantiater.java:113-124; MethodInstantiater.java:77-90, "This is a hack"), never, since the flag was dead | one field, one translation (`getFieldDesc(s)`); `getFieldDesc(s, flag)` deleted |

**The call lines by role** (dd28658a3a, commit "step 4"). Counted by
`grep -h '\bFN(' compiler/codegen/CodeGen.java compiler/OverloadSet.java compiler/codegen/VarCodeGen.java compiler/nativeInterface/FortressMethodAdapter.java | grep -v '^\s*//' | wc -l`
in the base build and in the worktree:

| function | base | head |
|---|---|---|
| jvmTypeDesc | 51 (40 with a boolean flag) | 102 (0 with a flag) |
| jvmBoxedTypeDesc | 23 | 0 |
| jvmBoxedTypeName | 22 | 0 |
| jvmTypeDescAsTrait | 5 | 0 |
| jvmMethodDesc | 5 | 0 |
| jvmSignatureFor | 42 | 41 |

The 102 by role: CAST_TARGET 28, CLASS 25, FIELD 13, RESULT 12, PARAMETERS 9, INTERFACE 5,
METHOD 5, ELEMENT 4, LOCAL 1 (`grep -oh 'Flatten.Role.[A-Z_]*' ... | sort | uniq -c`). NamingCzar's
own: CLASS 5, ELEMENT 6, RESULT 3, INTERFACE 1, METHOD 1, PARAMETERS 1. Every boolean form and
wrapper is deleted, so no call can pass a flag. The `jvmSignatureFor` calls pass no flag: each
names a domain and a range, and jvmSignatureFor names PARAMETERS, ELEMENT and RESULT inside; its
splice variant's `spliceAt` is a position, `-1` none.

Each role was checked against the old flags of its line (the skeptic's
`probes/skeptic/rolecheck.py` beside this report pairs each base call with its head call through
the diff). 31 lines of the four files differ in a flag, each where that flag changes no answer:
an arrow type (`forArrowType` ignores the boxed flag) at 12 lines; a trait type at 7 (the five
INTERFACE lines' `toTrait`, twice, `tt`, twice, and `best._3()`, CodeGen's RTTI `t`, OverloadSet's
RTTI `t`); a receiver, an owner cast, a varargs array type, exception types, a static parameter's
bound in `parameterTypesAtInstance` (CodeGen.java:1648), a foreign Java type's Fortress type and a
`CHECKCAST` guarded by `!(fortressType instanceof TupleType)` at 7; `tupleElementsMethods`' two
tuples (CodeGen.java:1587, :1592), whose old flags asked for a class name and whose PARAMETERS
asks for a descriptor, a difference that a spread tuple's elements, each written `L...;` either
way, do not show; the two StringVector owners, whose `descToInternal(jvmTypeDesc(t))` became `jvmTypeDesc(t, CLASS)` (`descToInternal`,
left without a caller, deleted); `parameterTypesAtInstance`'s key (CodeGen.java:1651), whose
non-tuple part reads `LX;` for `X` and is compared only with another such key (CodeGen.java:1484,
:1492), so equality is unchanged. The three reserved lines below keep their old flags.

**The fold of jvmMethodDesc.** The METHOD role answers `jvmSignatureFor(t.getDomain(),
t.getRange())` for an arrow `t`, which equals the clone's `forArrowType` answer term for term
(both: `""` for a void domain, else the domain spread; the range boxed). The clone's other
answers (a trait type without its static arguments, a tuple spread twice deep, `Any`) are
reached by no caller: each of its five callers passes a statically typed `ArrowType`
(CodeGen.java:2340 `at`, :2477 `arrow` under `instanceof ArrowType`, :3440 `arrow`, :5394
`taken`, :10512 `ty`). METHOD on a non-arrow throws a CompilerError. No role keeps the clone's
non-arrow answers; they changed for no input that any call passes (point reached, section 7).

## 2. The guard

`tests/OverloadSingleParamUnbounded.fss` renamed `tests/DispatchArgumentShape.fss` by `git mv`,
its component line with it, and A14 (`shaped`, three domains), A13 (`trait AtTuple[\T\]` and
`object PairBody extends AtTuple[\(ZZ32, ZZ32)\]`; `byCount` at a pair and a triple) and A15
(`opr OTIMES` prefix at a pair and infix) written into it, each declaration returning its label
and each call's label asserted. Commit `4937c1795f`, the branch's first, touches only that file.

- Base, walk: `explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-compiled-flatten-one-function/h1 ProjectFortress/tests/DispatchArgumentShape.fss`
  printed `# harness-one 2026-12-19T06:37:56Z; tree 2350a5d511; ...`, `PASS`, `OK (1 test)`.
- Base, compiled on the one library: `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-compiled-flatten-one-function/guard-list.tsv - tmp/.../guard-suite-base tmp/.../guard-out-base`
  over a list holding `tests/DispatchArgumentShape.fss	one`: `LISTED	1	PASS 1	FAIL 0	LEAVES 0	GONE 0`.
- Each later commit, compiled the same way after its build: 61514bfcc5, c4beb29ac3, ae1f20ace0,
  a8abae41b2, 27f28da093, 6b671398ef and dd28658a3a each `tests/DispatchArgumentShape.fss	one	listed	PASS`.
  A13's instance at a pair runs place 4, the loader's method at the tuple's elements.
- Final code, walk: the same harness command printed `tree dd28658a3a`, `PASS`, `OK (1 test)`.

## 3. The byte oracle

The oracle of the architecture review, section 3.1, run by `oracle/oracle.sh <side> <tree> <work-dir>`
beside this report, with the review's `jarcmp.py` and the negative control's `negctl.py` there
(committed by the skeptic); `<tree>` is the base build on the base side and this worktree on the
head side, so that each side compiles its own tree's library (SKEPTIC.md, "The byte oracle"):
for each side every cache in a folder of its own that starts empty, so both compile cold; the
base side runs the batch's base build through `old-fortress.sh`, the head side this worktree's
`bin/fortress` at dd28658a3a. Each side: the library order's five prelude components;
`FORTRESS_LIBRARY=one ... junit ProjectFortress/one_library_tests/OneLibraryComponents.test`;
`CC64Mandelbrot` and `CC64MandelbrotStored` compiled cold against a copy of that folder; the three
quick checks laid out as `mg-compiled.sh` lays them out (fixed folder names). The two stress
programs and the three quick checks ran at `FORTRESS_THREADS=1` with
`-Dfortress.bytecodes.expanded.directory=<dir>` and `-Xlog:verification=info:file=<file>`.

- Paths: no compared file holds a tree's path (a check of every jar's class bytes and every
  wrapper class for `/home/user`: "base: 243 jars and class files, 0 hold /home/user", the same
  for head), since each class's SourceFile is the source's base name (F-354). No replacement
  was needed, so neither of the brief's two ways was used.
- Each side printed `OK (14 tests)` for the one library, a PASS line for each stress program
  and an `-- ALL PASS` line for each quick check; `Fail over lines: 0`, `VerifyError lines: 0`.
- `python3 -I jarcmp.py base head` (the review's appendix, verbatim):
  `TOTAL jars 243, entries 32835, classes 25548, jars differing 0`, exit 0. By part: the
  prelude's five jars, 583 entries, 476 classes; the one library's fourteen, 3,321 entries,
  2,196 classes; 17 to 19 native wrappers per folder; the stamped `expanded.jar`s 314
  (CC64Mandelbrot), 887 (CC64MandelbrotStored), 3,380, 3,628 and 2,763 classes (the three quick
  checks), each `same`. RangeInternals' 271 classes are among the compared (`same RangeInternals.jar: 291 entries (271 classes)`).
- The Fail over lists: both empty (`cat <side>/verif/*.verif | grep -c 'Fail over'`: 0 and 0).
- Negative control: `negctl.py` copied the head's CC64MandelbrotStored `expanded.jar` with one
  bit flipped in its first class; `jarcmp.py neg/a neg/b` printed
  `DIFFER expanded.jar: 887 entries (887 classes), 1 differ` and `jars differing 1`, exit 1.
- No class differed at any point, so F-354's ladder was not climbed.

Verdict: zero class files differ. The skeptic runs the oracle again on the head it receives.

## 4. Where it belongs, and the precedent

The design puts the flatten in the table's run-time core (document 1, sections 2.5 and 4.1) and
fork X4 puts K1's function in a new class of `runtimeSystem/`: `NamingCzar`, the compile-time
front, cannot be loaded by the loader without the checker's classes. The precedent searched:
the loader already spread a tuple at string level (Instantiater.visitMethod at the base), and
`LoopChunk` is a run-time class whose one decision both layers read; Flatten follows both. The
review's six places were found again by their symbols; a seventh walk turned up,
`NamingCzar.jvmTypeDescForGeneratedTaskInit`, which spread each free variable's tuple and had no
caller (deleted).

## 5. Decisions

1. **The roles as one enum in Flatten**, values PARAMETERS, ELEMENT, RESULT, LOCAL, FIELD,
   CAST_TARGET, CLASS, INTERFACE, METHOD, each carrying its form. Ways not taken: one method per
   role in NamingCzar (fork X4 leaves the choice; the enum lets the run-time core name the roles
   that C1 takes into the table); four roles by form only (VALUE, CLASS, PARAMETERS, INTERFACE),
   which would leave C2a to re-read every VALUE line to tell a result from a field from a local,
   the positions whose unboxed forms differ (document 1, section 4.1).
2. **The code generator's spread goes through the tuple's boxed name**:
   `Flatten.spread(makeTupleDescriptor(t))`. Equal to the old element walk for every element kind:
   a trait (`makeBoxedTraitName` is the CLASS form), a variable, an arrow, a union, an
   intersection, a nested tuple, `Bottom` (`java/lang/Object` both ways), `Any`
   (`fortress/AnyType$Any` both ways) and `()` (`Naming.internalToDesc` maps the snowman to
   `FVoid`, NamingCzar's `descFortressVoid`). The one difference, INTERFACE on a tuple, is
   reached by no call (each INTERFACE call passes a trait type). Way not taken: the walk over the
   nodes kept, which is the copy the rung removes.
3. **Flatten splits a tuple at its matching bracket**, where the loader used
   `templateClosingRightOxford`; the two agree unless an element's name holds the heavy X or
   cross, which mark method and closure-schema names only (Naming.java:203-204; NamingCzar.java's
   `genericMethodName`, CodeGen's closure names). Way not taken: `templateClosingRightOxford`,
   which reads past a name's own marks.
4. **One element emitter for both tuple arms**, `CodeGen.pushTupleElements(mv, tupleName)`,
   replacing `tupleElementsBridge`'s loop and `OverloadSet.pushTupleElements`, two copies of the
   same instructions. It lives in CodeGen, a file of the rung, not in `InstantiatingClassloader`,
   a file outside the rung's list. Way not taken: each keeps its own loop over the nodes.
5. **The three reserved lines keep PARAMETERS** (section 7). Way not taken: RESULT and FIELD,
   their positions' roles, which box a tuple where the line spreads it today, a change of answer.
6. **The dispatch method's parameters keep PARAMETERS per joined type** (OverloadSet.java:957,
   :969), today's answer: with one parameter this is the review's exception, a dispatch whose
   joined type is no tuple taking the tuple whole; with several, a joined tuple spreads among
   them, read in the code and shown by no run. Way not taken: ELEMENT for several parameters.
7. **generateCall's arm conditions stay** on the member's one parameter's type
   (OverloadSet.java:1557, :1569): they decide which arm tests a tuple, by the rule that
   PARAMETERS applies. Way not taken: reading the member's descriptor through Flatten, which
   would compute each member's descriptor again inside the dispatch.
8. **InstantiationMap's dead flag deleted, not named**: no code ran under it, so the rule left
   ("no spreading inside an arrow") is the translation's only behaviour, stated in a comment
   (InstantiationMap.java:21-26). Way not taken: a role value that no code reads.
9. **No path replacement in the oracle**: no compared file holds a path (section 3). Ways not
   taken: rewriting the constant pool, or compiling from a seeded copy at the base build's
   path length, which the brief offers where paths differ.
10. **The guard per commit**: each commit built and the guard run compiled on the one library;
    walk's half run on the base and on the final code only, since no commit changes walk's code.

## 6. Programs run old against new

The oracle's programs (section 3), each on the base build and on dd28658a3a: the five prelude
components, the fourteen one-library components, CC64Mandelbrot, CC64MandelbrotStored,
MicroGptFlatQuick, MicroGptAplQuick, MicroGptQuick; and the guard (section 2). Two probes on the
base's code under the prelude, to see whether a tuple range reaches OverloadSet.getSignature:
`TupleRangeOverload` (`pr` at ZZ32 and String, each `: (ZZ32, ZZ32)`) and `TupleRangeOverload2`
(`pr` at ZZ32 and Object, called at Object): both printed `9` and `END`; the dispatch method
`pr?` returns the boxed tuple, from its principal member. The tuple range of a set with no
principal member was not reached.

## 7. Points to report

- **The new function**: `ProjectFortress/src/com/sun/fortress/runtimeSystem/Flatten.java:14`,
  `public final class Flatten`; `Flatten.Role` (:22-58); `isTupleName`, `tupleElements`,
  `spread`, `tupleParameter`, `spreadParameter`, `parameterCount`; imports `java.util.ArrayList`
  and `java.util.List` only, so no class of the checker or of nodes.
- **The six places and the factory**: the table of section 1.
- **The call lines by role, before and after**: section 1, counted by the grep given there.
- **The fold of jvmMethodDesc** (a reserved point reached in its letter): the clone's answers at a
  non-arrow type change (to a CompilerError) and no role keeps them; no caller passes one
  (CodeGen.java:2340, :2477, :3440, :5394, :10512, each an `ArrowType`). Reversible.
- **Three call lines that keep a role other than their position's** (reserved: a call line whose
  role would change an answer, left as it gave it): OverloadSet.java:687 and :749, a dispatch's
  result, and CodeGen.java:8408, an imported top-level variable's field in `forVarRef`; each
  spreads a tuple as PARAMETERS do and says so in a comment. At a tuple type the spread form puts
  two types where one belongs, so the probable answer there is a refused descriptor; the skeptic's
  run shows it for the imported variable, the importer's class refused at load on the base and at
  the head alike (NEW-K1-1, `compiler_tests/XXXImportedTupleVariableCompiled.test`); no run shows
  it for the dispatch's result. The step-4 commit message names the third line's method
  `forVarDeclPrePass`; it is `forVarRef` (CodeGen.java:8377). Reversible.
- **The byte oracle**: section 3. 243 jars, 32,835 entries, 25,548 classes, 0 differing; no path
  replacement needed; Fail over lists empty both sides; each program PASS; negative control
  caught.
- **Class files that differed**: none at any point.
- **The drift check's places**: the new decision site is `Flatten` (the flatten of document 1,
  section 4.1, a named site). Every role replaces flags at a line that already chose a form; no
  line chooses a form where it chose none. `CodeGen.pushTupleElements` is an emitter of one
  existing sequence that two copies held; it spreads no descriptor. Lines that still pass a
  flag to a descriptor function: none; the three lines above name PARAMETERS where their position
  holds one value, and the jvmSignatureFor splice variant takes a position (`spliceAt`), not a
  flag. A search of `ProjectFortress/src` for a second spread of `Tuple⟦` names finds
  `InstantiatingClassloader.stringListToTuple` and `toJvmSig` (they make a tuple from its
  elements, the inverse) and `RTHelpers`'s use of `templateClosingRightOxford` for a closure's
  static parameters, neither a spread.
- **The guard**: section 2; commit `4937c1795f`, alone, which lands alone if the rest does not.
- **CodeGen.java's text that the distance stage anchors**: untouched.
  `python3 explorations/coordinator/tools/distance/shadow-patch.py ProjectFortress/src/com/sun/fortress tmp/.../shadow`
  on the head printed `shadow sources written to ...` (each anchor asserted), and
  `git diff 2350a5d511 HEAD -- .../CodeGen.java | grep -c 'some_traits\|topLevelOverloads\|for (Decl d : x.getDecls())'` printed 0.
- **Open rows that cite an edited file** (`ledger.py find --open --all --cites FILE`): 6 for
  NamingCzar (R-320, R-365, R-339, R-845, R-995, R-1495), 36 for CodeGen, 13 for OverloadSet,
  2 for FortressMethodAdapter (R-368, R-1250), 1 for Instantiater (R-1056), 3 for
  MethodInstantiater (R-408, R-446, R-1483), none for VarCodeGen and InstantiationMap. Each
  stays: K1 changes no behaviour, and the oracle shows no class of the corpus changed. The
  rows of tuple spreading stay as they were: R-1055 (an object's one pair value parameter),
  R-1056 (a generic operator at a pair), R-1310 (a more specific declaration of another number
  of parameters); their fixes are the later rungs' (P-180; fork X3).
- **Files edited, for STAGE_BLIND**: ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java,
  compiler/NamingCzarJUTest.java, compiler/OverloadSet.java, compiler/codegen/CodeGen.java,
  compiler/codegen/VarCodeGen.java, compiler/nativeInterface/FortressMethodAdapter.java,
  runtimeSystem/Flatten.java (new), runtimeSystem/Instantiater.java,
  runtimeSystem/InstantiationMap.java, runtimeSystem/InstantiationMapJUTest.java,
  runtimeSystem/MethodInstantiater.java; ProjectFortress/tests/DispatchArgumentShape.fss (from
  OverloadSingleParamUnbounded.fss). Beyond the files named: the two unit tests,
  NamingCzarJUTest.java (its two calls name a role) and InstantiationMapJUTest.java (its six
  calls drop the deleted flag); each run green after its commit (`ant testOnly -DtestPattern=...`:
  `Tests run: 3, Failures: 0, Errors: 0`).

## 8. The stages, the suites, step 7

The stages: none. Every edit is in the code generator and the class loader (the list above),
which neither the count stage nor the distance stage reads differently: the distance stage's
CodeGen anchors are untouched (section 7), and no file of the checker changed. No whole suite:
the edit is of the code generator and the runtime, whose whole tracks are the gate's
(`tests-running.md`), and the oracle compares every class of the corpus. Step 10, the suite on
the compiled path: K1 changes no behaviour, so no program outside step 7's list can pass by it;
no list was run, and step 7's list needs no edit (the guard's old name leaves as gone and its new
name is tried).

## 9. Sentences made false

Specification: none (the grep of the provenance line). Appendix I and the `\note` boxes name no
descriptor. No ledger row closes, so no `~<row>` search applies. FACTS that change: F-354 and
F-521 (record.md); F-378 gains its function's name.

## 10. Defects

- Read in the code, no run shows it: OverloadSet.getSignature (OverloadSet.java:687, :749) gives
  a one-value position the spread form, so a tuple range of an overload set without a principal
  member would get a descriptor with two types at one position. The probes of section 6 did not
  reach it. No row: no run shows it (records.md, "Writing to the record").
- Measured by the skeptic's run, on the base and at the head alike, under the prelude and the one
  library: CodeGen.forVarRef (CodeGen.java:8408) gives an imported top-level variable of a tuple
  type the spread form, and the importer's class is refused as it loads, 'ClassFormatError: Field
  "ONLY" in class XXXImportedTupleVariableCompiled has illegal signature
  "Lcom/sun/fortress/compiler/runtimeValues/FZZ32;Lcom/sun/fortress/compiler/runtimeValues/FZZ32;"';
  walk prints PASS. Its homes: the expected failure
  `ProjectFortress/compiler_tests/XXXImportedTupleVariableCompiled.test`, with its link file
  `ImportedTupleVariableCompiledLink.test` and its exporter `ImportedTupleVariableApi`, and the
  row NEW-K1-1 (record.md); variables.tex, section "Top-Level Variable Declarations", settles its
  answer.
- Read in the code, no run shows it: with several parameters, the dispatch method's descriptor
  spreads a parameter whose joined type is a tuple (OverloadSet.java:957, :969), where each
  member's own method boxes it (ELEMENT). No row, for the same reason.

## 11. Commands worked out

- The oracle's driver, `oracle.sh <base|head> <tree> <work-dir>`, and `negctl.py`, in `oracle/`
  beside this report with the review's `jarcmp.py`, verbatim; the base side's `<tree>` is the base
  build itself.
