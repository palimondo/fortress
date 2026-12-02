<!-- The claims of the 4 FACTS entries of the section "The harness and the gate" that the sorting map's refresh of 2026-12-02 read again (changed or added since 2026-11-24, F-175, and the seven that the map kept whole across subjects), each with its kind, its role, its subject and its fate, in the form of the claims files of 2026-11-24 (`brief-claims.md`) with the body characterization taken in; written at base 274357bd3, judging each claim by the re-sort's rules of 2026-12-01. -->

# Claims refreshed: the section "The harness and the gate"

Conventions. Each claim is `cN · kind · role · subject · sentence → fate`. The kind is the claims files' (property, defect, history, plan, choice, detail, tests, pointer), the claim's kind at the base; where it was another on 2026-11-24, both are given. The role is the job the sentence does for its entry, one of the experiment's six parts of an entry body: claim, condition, mechanism, requirement (what the claim means for the work), evidence or history; a role other than claim names the claim it serves ("of c1"). The fate: stays; moves to F-n (a head claim with the claims that serve it, or a merge); is copied to F-n as well; is cut (the reader does not need it; the history keeps it); or is gone at the base. A defect keeps its bare verdict with its row's number, and its description goes to the row ("R-n"). A claim kept word for word from 2026-11-24 keeps its number and its sentence; a claim new at the base takes the next number. "Overlap" gives the search for each new claim; for the claims kept from 2026-11-24 the overlap of the claims file of that day stands. Ledger rows are cited `R-N`.

## F-106, "The native-wrapper generator wraps every public, protected and package method, static or ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-harness.md): F-106 · rewritten in place: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · out: history 6; detail 5 · defects: R-368 (3).
- Now: F-106 · stays as it is: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · defects: R-368 (3) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · The native-wrapper generator wraps every public, protected and package method, static or instance, of a class that `import java` names. → stays
  - c2 · property · claim · the code generator: builtinPrimitive bodies and native wrappers · It skips private methods, constructors, static initializers and every method with a Java `byte`, `short` or array type. → stays
  - c3 · defect · claim · the code generator: builtinPrimitive bodies and native wrappers · A wrapped method with a type that has no Fortress counterpart makes it refuse the whole import (R-368). → stays; description to R-368
  - c4 · property · requirement of c1 · the code generator: builtinPrimitive bodies and native wrappers · So a method of a helper class that a library component names in `import java` needs a signature that maps to Fortress, unless it is private or skipped. → stays
  - c5 · detail · condition of c4 · the code generator: builtinPrimitive bodies and native wrappers · A class that no `import java` names is not bound, as `systemHelper.setFinalStatic` shows. → stays
  - c6 · history · evidence of c1, c2, c3 · the code generator: builtinPrimitive bodies and native wrappers · The refusal of the whole import was observed in a rebuild; the skips are read in `FortressMethodAdapter.visitMethod` and `SignatureParser.unsayable`, and `NativeHelperPrivateUnmappedCompiled` gates the skip of a private method. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-harness.md`, F-106; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: which methods the native-wrapper generator wraps and skips, and its refusal of the whole import (c1 to c3); the body serves it.

## F-109, "Two gated walk tests are refused by the compiler against its prelude until the ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-harness.md): F-109 · split: keeps "the code generator: what it refuses against the one library" (owner F-34) · parts: "the gate: step 7, the interpreter's suite compiled" (5) to F-97 · out: detail 4 · check: false today.
- Now: F-109 · stays as it is: "the code generator: what it refuses against the one library" (owner F-34) · check: false today · check: see its claims file · refreshed (was split).
- Claims:
  - c1 · property · claim · the code generator: what it refuses against the one library · Two gated walk tests are refused by the compiler until the switch-over. → stays
  - c2 · property · condition of c1 · the code generator: what it refuses against the one library · `CoercionRedispatchRungC.fss` writes `SUM[\ZZ32\]`, an approved test line, and the prelude's `SUM` takes no static argument. → stays
  - c3 · property · condition of c1 · the code generator: what it refuses against the one library · `expTest.fss` writes `QQ`'s getter, `(1/256).asRR64`, and the prelude declares `asRR64()` on `ZZ32` and `NN32` only. → stays
  - c4 · detail · requirement of c1 · the code generator: what it refuses against the one library · Walk's gated runs need both spellings. → stays
  - c5 · property · requirement of c1 · the code generator: what it refuses against the one library · Both files are in the list of the gate's step 7 under the one library. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-harness.md`, F-109; a claim new at the base names its overlaps in its sentence.
- Checks: false today; settled at the base: both files are in step 7's list under the one library, and the opening says "against its prelude".
- Shape: one subject. Title: two gated walk tests are refused against the prelude until the switch-over, for spellings the prelude lacks (c1); the body serves it.
- Note: c5 says what the refusal means for the gate, so it stays with c1 and no longer moves to F-97.

## F-114, "`ant testSpecData` runs 130 of the specification's 135 extracted examples under walk, as ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-harness.md): F-114 · split: keeps "the harness: the specification's examples" (owner) · parts: "walk: static-argument inference" (4) to F-141 · check: false today, unsettled.
- Now: F-114 · rewritten in place: "the harness: the specification's examples" (owner) · defects: R-424 (4) · check: false today, unsettled, to investigate · check: see its claims file · refreshed (was split).
- Claims:
  - c1 · property · claim · the harness: the specification's examples · `ant testSpecData` runs 130 of the specification's 135 extracted examples under walk, as a gate step, and all 130 pass. → stays
  - c2 · property · condition of c1 · the harness: the specification's examples · `SpecDataJUTest` runs `basic`, `preliminaries` and `advanced`, not `library/`'s five, and `testFast` excludes it. → stays
  - c3 · pointer · requirement of c1 · the harness: the specification's examples · It builds P-124. → stays
  - c4 · property · condition of c1 · the harness: the specification's examples · Five examples write no static argument on a generic big operator with an F-bound and pass only because walk leaves it open (F-143; R-424 fixed). → stays; description to R-424
  - c5 · pointer · evidence of c1 · the harness: the specification's examples · The count and time are in the last gate's `summary.txt`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-harness.md`, F-114; a claim new at the base names its overlaps in its sentence.
- Checks: false today; unsettled, to investigate; settled at the base: the counts 135 and five. Open: whether the five examples of c4 pass by walk's open parameter or by F-228's join.
- Shape: one subject. Title: `testSpecData` runs 130 of the 135 examples under walk, and all pass (c1); the body serves it.
- Note: c4 limits c1's "all pass" (five pass only because walk leaves a parameter open), so it stays and no longer moves to F-141.

## F-383, "Walk's harness counts a static error that a phase after the parse raises before the run ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-harness.md): F-383 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102).
- Now: F-383 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102) · defects: R-1160 (2) · refreshed.
- Claims:
  - c1 · property · claim · the harness: XXX tests and refusals at load · Walk's harness counts a static error that a phase after the parse raises before the run as a refusal at load, so a walk `.test` whose `load_` keys expect one passes on it; a refusal of the parser's syntax check is reported 'Failed after load'. → stays
  - c2 · tests · mechanism of c1 · the harness: XXX tests and refusals at load · `InterpreterTest.thrownAtLoad` counts a `StaticError` in the cause chain or a frame of `Driver.evalComponent`; the syntax check's refusal reaches it as a `ProgramError` of the parse (R-1160). → stays; description to R-1160
  - c3 · property · claim · the harness: XXX tests and refusals at load · A compiled refusal test is still `XXX`-named: a plain compile test is red whenever the compile reports errors. → stays
  - c4 · property · requirement of c1 · the harness: XXX tests and refusals at load · So no plain walk test asserts such a refusal; a compiled test does, as `XXXObjectMethodAfterObjectExpr.test`. → stays
  - c5 · property · claim · the harness: XXX tests and refusals at load · A failure that the library raises with `fail` prints `FAIL:` before it throws, and the harness fails a plain test whose output holds `FAIL`; so a walk test asserts such a failure only as a stop at load, with `load_exception_contains=FailCalled`. → stays
  - c6 · tests · evidence of c1 · the harness: XXX tests and refusals at load · Test `tests/TypecaseUndefinedArmWalk.test`. → stays
  - c7 · pointer · evidence of c1, c5 · the harness: XXX tests and refusals at load · Detail in the `rung-typecase-unbound-arm` and `rung-library-arrays-strings` reports. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-harness.md`, F-383; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: what walk's harness counts as a refusal at load, and how a refusal or a library failure is asserted (c1, c3, c5); the body serves it.
