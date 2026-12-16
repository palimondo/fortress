<!-- The skeptic's review of the determinism fix (R-1484) on the curator's three criteria: no slowdown (measured), not the smallest change (the member sort and the orphan loop's sort dropped, commit 6445e57a9b), correct (dispatch order unchanged, the kept subset a superset, output invariant across hash modes at every site fixed). -->
# The determinism fix, reviewed by its skeptic (2026-12-16)

Brief: the coordinator's skeptic brief of 2026-12-16: review branch `fix-deterministic-compile` (`110942a17c`, base `3bd0dea8a6`, worktree `/home/user/fortress-det`) on three criteria only (speed, smallest change, correctness), decide the member-order sort, fix a fault on the branch, add no test, do not land or push the branch. The worker's report: `explorations/compile-ladder/fix-deterministic-compile/REPORT.md`. A read-only reviewer's notes, sent by the coordinator during the work: `evidence/fable-review.md` beside this file.

**The branch's final commit: `6445e57a9b`** (on `110942a17c`; not pushed, not landed; worktree clean). It removes two parts of the worker's commit and changes nothing else. Line numbers below are of `6445e57a9b` unless marked otherwise.

## Verdicts

| criterion | verdict |
|---|---|
| 1. Could it slow the compiler down? | No. The added sorts cost 29.5 ms in a 128 s cold compile of `FortressLibrary` at `110942a17c` (0.02 %), 2.7 ms after `6445e57a9b`. |
| 2. Is it the smallest change that does the job? | Not at `110942a17c`. Two parts fix no variation that any run shows, and the rest of the fix or the language already excludes it: the member-order sort (the worker's own question) and the sort of the orphan search's loop. Both dropped in `6445e57a9b`; the outputs stay byte-identical. The rest is needed, each part shown by a probe. |
| 3. Is it correct? | Yes. Every dispatch method tests its arms in the base's order, most specific first; at a shared signature the kept dispatch is a superset of the other; every class that the fix changes behaves as a class that the base writes; the output no longer varies with the hash mode at any site fixed. |

## 1. Speed

From the code: `split` makes the same `fLessSpecThanG` calls as at the base (`compiler/OverloadSet.java:454`, `:518`) and one `TopSort.prioritized` (`:468`), moved ahead of the subset loop; it adds one `IdentityHashMap` of counts (`:442`, `:462`, `:493`). Site 2 adds a linear scan (`:2617-2624`); site 4 a sort of the overridden-not-provided list (`compiler/codegen/CodeGen.java:1299-1323`), the sort that `overrideBridges` already made (`:1424`); site 3 a sort of each class's orphans (`CodeGen.java:6102-6116`).

The code left one doubt: two of the worker's sorts ran over every type or every set, one of them comparing `Functional.toString` on name ties. So I timed each added sort in an instrumented copy of `110942a17c`'s two classes (timers summed and printed at JVM exit; compiled into a scratch folder ahead of the build on the class path, never in the tree), on one cold compile of `FortressLibrary` under the one library:

| added at `110942a17c` | calls | items | ms |
|---|---|---|---|
| the orphan loop's sort, `inWrittenOrder(toConsider)` (dropped) | 217 | 5,105 | 20.8 |
| the member sort, `inMemberOrder` (dropped) | 348 | 1,563 | 6.0 |
| `overriddenNotProvided` with its sort (site 4) | 344 | | 1.9 |
| site 2's pick | 96 | | 0.8 |
| for scale: the existing `dumpMethodChaining` sort | 127 | 3,265 | 7.1 |

```
instr FortressLibrary exit=0 secs=128.341026943 jar=1957990
SKEPTIC site3 sort (new): calls 217 items 5105 ms 20.831718 | chaining sort (existing): calls 127 items 3265 ms 7.0881 | overriddenNotProvided (site 4): calls 344 ms 1.907428 | inMemberOrder (1a): calls 348 items 1563 ms 5.962063 | site2 pick: calls 96 ms 0.791092
```

Its jar equals the uninstrumented fix's (`jars differing 0`). Machine: 4 CPUs, Intel Xeon @ 2.10GHz, cpu family 6, model 207, 2100 MHz, booted 2026-12-16 01:05:03, load 0.2 at start, nothing else running, JDK 25.0.5.1, `FORTRESS_THREADS=1`. An instrumented run, not a timed comparison; no wall-time pair was taken, since 30 ms is far below a compile's noise. The orphans' emission sort was not timed: a few orphans per class.

## 2. The smallest change

### The member-order sort (site 1a): dropped

The worker's question (REPORT, "Decisions"). At `110942a17c` every overload set's constructor sorted its members into a `LinkedHashSet` (`110942a17c`: `OverloadSet.java:336`, `:352-370`).

- R-1484 does not need it. The subsets are now made in `specificFirst` order (`OverloadSet.java:491`), and `TopSort.prioritized` keeps its waiting items in a `BASet` ordered by `ARM_ORDER` (`useful/TopSort.java:94`, `:105`), which tells every two arms apart or stops (`OverloadSet.java:395-415`). So `specificFirst` depends on the edges and `ARM_ORDER` alone, never on the order of the set. The counts `i` are per item (`:462`, `:493`).
- Its other loops changed no byte in any run, the worker's or mine. With the sort removed, every output equals `110942a17c`'s byte for byte (section 3, table). What it guarded, read in code, no run shows it: the joins of `getRange` and `overloadedParamType` (`:688`, `:1000`); `getExceptions` (`:1023`), a `HashSet<Type>` ordered by the types' structural hashes, in which the members' order counts only within one bucket; `memberWithSignature` (`:2474`), a first match, read only for a partly assumed call of a top-level set (`CodeGen.java:8699`). Two members of one JVM signature in a top-level set stop the compile before it: a varargs function beside a plain one of the same parameter types (probe `VarSig`) gives "Likely bug in static analysis, apparently malformed overload set not rejected" from `split`, on the base build.
- Alternatives: keep it (insurance for those reads, about 25 lines and a sort of every set); drop it (taken). No decision of the curator covers it.

`MEMBER_ORDER` itself stays, moved into `TraitOrObjectFactory` (`OverloadSet.java:2600`), its one remaining user (site 2).

### The orphan loop's sort (half of site 3): dropped

At `110942a17c` the search for orphaned functional methods iterated a type's inherited methods through `inWrittenOrder` (`110942a17c`: `CodeGen.java:583`). Now it iterates them as at the base (`CodeGen.java:580`).

- Probe `OrphanTwo` shows the other half, the order in which the component class writes the orphans; that sort stays (`CodeGen.java:6102-6116`). Its two orphans have different names, so the loop's order decides nothing there.
- The loop's order decides only which of two candidates with equivalent parameter types stays (`:601`, `:610`). An orphan is written as a forwarder to the class's dotted method by name (`:6142`, `:6145`), not as the kept declaration's body. Equivalent candidates have one self type, so they come from one trait instance (two different supertraits give two self types: probe `OrphanSameNoCall` keeps both orphans). From one instance they are one declaration, or two of different names, which the relation (`IndexedRelation`, a `HashMap` by name: plt's `CollectUtil.hashMapFactory`) orders by the names' structural hashes, not by identity.
- Runs: probe `OrphanOneTraitNoCall` (`opr OP(self, y: ZZ32): ZZ32` and `opr OQ(self, y: ZZ32): ZZ32` in `Baz[\opr OP, opr OQ\]`, `object Bar extends Baz[\DOT, DOT\]`) and `OrphanRetNoCall` (the same with `OQ` answering `String`), which the compiled path accepts: on the base build, the default and `-XX:hashCode=0,1,2,3,4` give one jar each; the fix gives the same jar under the default, `=1` and `=3` (`jars differing 0` in every pair). With a call `Bar DOT 3` the compile stops in `split` (the message above). Walk refuses two supertraits' `DOT` at one domain at load: 'Invalid overloading of DOT in Bar: Bar provides the functional methods DOT(self, ZZ32) of Baz[\DOT\] and DOT(self, ZZ32) of Qux[\DOT\], whose parameter types are unrelated ...' (probe `OrphanSame`).
- The read-only reviewer advised keeping this half, because "which body the orphan carries follows the identity order" (`evidence/fable-review.md`, section 1, "whether the checker admits such a pair I did not verify"). The forwarder carries no body, and the runs above show no identity dependence.

### What stays, each needed

| site | change | shown varying on the base build (default / `=0` / `=3`) |
|---|---|---|
| 1, R-1484 | subsets keyed in `specificFirst` order (`OverloadSet.java:442-527`) | RangeInternals, the worker's base compiles, counted by me (`javap -c -p`, `instanceof`) in CompactFullRange2D, CompactFullRange3D, StridedFullRange2D, StridedFullRange3D: default `21 19 19 21`, `=3` `19 19 21 19`; the fix `21 21 21 21` |
| 2 | the set's naming member by `MEMBER_ORDER` (`:2600-2624`) | `MixedSelf` (my runs on `/home/user/fortress-base42`, the base's code): `MixedSelf$V$DefaultTraitMethods` differs default against `=0` and `=3` |
| 3 | the orphans written in a sorted order (`CodeGen.java:6102-6116`) | `OrphanTwo`: `OrphanTwo.class` differs default against `=3` |
| 4 | an inherited declaration forwarded to the first override by place (`CodeGen.java:1299-1323`) | `TwoOverrides`: `TwoOverrides$O.class` differs default against `=3` |

Site 1's form is the smallest of the ways: keeping the old loop and preferring the larger subset at a collision needs a tie rule for unordered members, which is `ARM_ORDER` again; the worker's form reuses the sort that `split` already made. Site 4's `hiddenByPlace` shares `overrideBridges`' existing sort rather than copying it.

## 3. Correctness

**Dispatch order.** A dispatch method tests its arms in `specificDispatchOrder` (`OverloadSet.java:619`), taken from `specificFirst`. `specificFirst` is computed as at the base: the same edges, from each more specific member to the less (`:454-458`), the same `TopSort.prioritized(..., ARM_ORDER)` call (`:468`), now before the subset loop instead of after it. That loop reads no edge and no predecessor count. So every dispatch method tests from the most specific declaration to the least, in the base's order. Run: `ant testOnly -DtestPattern=OrderJUTest` (ClosureTableOrder 5, DispatchInferenceOrder 1, DispatchOrder 6, ForwarderOrder 4, GenericFinderOrder 1, NarrowingBridgeOrder 2, PartialOrder 4): every class `Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`.

**The subset at a shared signature.** `prioritized` emits a more specific member g before a less specific f, so f's subset is put last and stays (`:527`); it holds every member at or below f, g's among them (`:518`). A call at that signature dispatches over the larger set, most specific first. In R-1484's classes both forms call the same two bodies; in CompactFullRange3D, the class whose 21-arm form no base run of mine drew, the dispatch `narrowToRange(Range)FullRange` reads, `javap -c -p`:

```
fix:   instanceof OpenRange -> #388; instanceof OpenRange -> #388; instanceof Range -> #394; else #394
base:  instanceof OpenRange -> #388; else #394          (default hashes)
```

**No program behaves differently.** Each class that the fix changes equals a class that the base build writes in some hash mode (the probes: `MixedSelf` equals the base's `=0` and `=3`, `OrphanTwo` the base's `=3`, `TwoOverrides` the base's default and `=0`), or calls the same bodies (RangeInternals, above). Runs: `MixedSelf` prints `1`, `2`, `TwoOverrides` `1`, on the fix and on two base draws each; `OrphanTwo` prints `1` and then dies with `AbstractMethodError` on all three (REPORT, section 5). The one library compiled by `OneLibraryComponents.test` at `6445e57a9b`'s code against the base build's stored jars (`/home/user/fortress-base42`, the tree path normalised in each class's Utf8 constants): 14 jars, every entry the same but `RangeInternals$CompactFullRange2D`, `$CompactFullRange3D`, `$StridedFullRange2D`, the three whose stored form was 19 `instanceof` (stored `19 19 19 21`, the fix `21 21 21 21`).

**The output no longer varies at the sites fixed**, `6445e57a9b`'s classes (scratch copy, then the real build), each compiled alone in a JVM of its own against a copy of the caches, compared by jar entry:

| compiled | across modes | against `110942a17c` |
|---|---|---|
| RangeInternals (271 classes) | default, `=0`, `=3`: `jars differing 0` | `0` |
| FortressLibrary (1,575) | default, `=3`: `0` | `0` (and `0` against the base) |
| CompilerBuiltin (241) | default, `=3`: `0` | `0` |
| compiler_tests sample, the worker's 53 jars (1,109 classes) | default against `=3`: only `XXXOverloadedFnValueCaptured` (site 6, the checker, outside this fix) | `0` |
| MixedSelf, OrphanTwo, TwoOverrides | default, `=0`, `=3`: `0` each | `0` each |

Suites on the real build of `6445e57a9b`'s code (`ant compileAll` `BUILD SUCCESSFUL`, then the library order): the order unit tests above; `ONE_JVM=1 junit.sh skeptic ProjectFortress/compiler_tests` over the worker's 47 `.test` files with `OverloadedFnValueCapturedLink.test`: `OK (85 tests)`; `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test`: `OK (14 tests)`. The tracks are left to the gate. The runs printed tree `39fb1d4376`, this commit's first message; the amend changed only the message (`git diff 39fb1d4376 6445e57a9b` is empty).

## What I changed and why

Commit `6445e57a9b` on `fix-deterministic-compile`, edits of the original tree (the code generator), 22 lines added and 36 removed against `110942a17c`:

- `OverloadSet.java`: the constructor holds the set as given again; `inMemberOrder` and the `LinkedHashSet` import go; `MEMBER_ORDER` moves into `TraitOrObjectFactory`, its one user, with its comment cut to that use.
- `CodeGen.java`: the orphan search iterates `toConsider` as at the base.

Why: criterion 2, section 2. No test, at the curator's word.

## Defects

Found beside the review, as evidence for section 2; none fixed, no row written (the brief writes this file only):

- **Two traits through which an object inherits one opr-parameterised method** (`trait L extends Baz[\BOXTIMES\]`, `trait R extends Baz[\BOXTIMES\]`, `object Bar extends { L, R }`, probe `OrphanDiamondB`): on the base build and the fix the code generator stops, 'CompilerError: Two arms of a dispatch method that their order cannot tell apart: OrphanDiamondB..R.?(self:Baz[\?\], y:ZZ32):ZZ32 and OrphanDiamondB..L.?(...)' (`OverloadSet.java:415`). Walk stops too: 'InterpreterBug: ** bug! Expect all oprefs to be top level ?'. No ledger row found (`ledger-find:Two arms`, `ledger-find:orphaned`, `ledger-find:opr diamond`).
- **A varargs function beside a plain one at the same parameter types** (`f(x: ZZ32...)`, `f(a: ZZ32, b: ZZ32)`, a call at two arguments, probe `VarSig`): the code generator stops in `split`, 'Likely bug in static analysis, apparently malformed overload set not rejected'. Base build; walk not run. No row found (`ledger-find:malformed overload`).
- Probe `OrphanSame` (two supertraits' opr methods at one operator, with a call): the compiled checker crashes, R-1366; walk refuses it at load (quoted in section 2).

## Decisions

- **The member sort dropped**, section 2; alternatives and evidence there. No decision of the curator covers it.
- **The orphan loop's sort dropped**, against the read-only reviewer's advice; section 2.
- **My commit amended once, unpushed**, to state the orphan evidence precisely in its message; code unchanged.

## For FACTS

1. **The determinism fix needs no order of an overload set's members** (on the branch, `6445e57a9b`; amends the worker's hand-over 1, whose "holds an overload set's members in one order" no longer holds). Limits: `split` keys its subsets in `specificFirst`, which `TopSort.prioritized` makes from the edges and `ARM_ORDER` alone; the loops that still read the members' order (the joins, `getExceptions`, `memberWithSignature`) changed no byte in any run. The choice a later worker would get wrong: adding a member sort to make `split` deterministic. Evidence: section 2 and the table of section 3. Detail: this file, section 2.

## Commands

- Every compile above, as the worker's report gives it (REPORT, "Commands", first item): a fresh copy of the tree's caches (`caches-one` for the one library), the component's own jar and analysed entries removed, then from `ProjectFortress/` `java $(grep -v '^#' ../bin/fortress_jvm_flags) -Xmx4g -Xss64m -Dfortress.caches=$P [-Dfortress.library=one] [-XX:+UnlockExperimentalVMOptions -XX:hashCode=N] -cp "[CLASSES:]$(../bin/fortress_classpath | tail -1)" com.sun.fortress.Shell compile <SRC>`, with `FORTRESS_CACHES=$P`; for the base, the same with `FORTRESS_HOME=/home/user/fortress-base42` and its class path. Jars compared entry by entry by SHA-256 (the worker's `jarcmp.py`, REPORT's appendix reference).
- Instrumented timing: copy the class's source into a scratch folder, add `System.nanoTime` sums around the code to time and a shutdown hook that prints them, `javac -cp "$(bin/fortress_classpath | tail -1)" -d <scratch>/classes`, and compile with `<scratch>/classes` first on the class path, as `compiler.md`, "Testing an edit here", gives for an edit.
- Comparing jars of two trees: a class names its source by absolute path, so compare after replacing one tree's path by the other's in each Utf8 constant of the constant pool (javap cannot load the classes whose names hold `⟦⟧`).

## Rules for the skills

- Jars compiled in two trees differ in every class by the tree's path; compare them with the path normalised in the constant pool, or compile both in one tree.
